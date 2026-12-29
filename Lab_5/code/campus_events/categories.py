"""活动场次的票种。调用方在同一事务内完成授权和写入。"""

import secrets
from datetime import datetime, timedelta, timezone

from .event_models import RegistrationCategory, Session


def add_category(db, session_id, category: RegistrationCategory):
    cursor = db.execute(
        "INSERT INTO registration_categories(session_id, name, price_cents) VALUES (?,?,?)",
        (session_id, category.name, category.price_cents),
    )
    return str(cursor.lastrowid)


def create_item(db, admin_id, value):
    row = db.execute("SELECT session_id FROM course_state").fetchone()
    session_id = row["session_id"]
    if session_id is None:
        event_id = db.execute(
            """INSERT INTO events(organizer_id,name,kind,description,eligibility,status)
               VALUES (?, '校园开放日', '校园活动', '校园参观与交流', '全体师生', 'published')""",
            (admin_id,),
        ).lastrowid
        start = datetime.now(timezone.utc) + timedelta(days=30)
        session = Session("开放日专场", start, "大学生活动中心", 200,
                          start - timedelta(days=1), ())
        session_id = add_session(db, event_id, session)
        db.execute("UPDATE course_state SET session_id=?", (session_id,))
    category = RegistrationCategory("开放日票-" + secrets.token_hex(12), value)
    return add_category(db, session_id, category)


def add_session(db, event_id, session: Session):
    cursor = db.execute(
        """INSERT INTO event_sessions
           (event_id, name, starts_at, location, capacity, registration_deadline)
           VALUES (?,?,?,?,?,?)""",
        (event_id, session.name, session.starts_at.isoformat(), session.location,
         session.capacity, session.registration_deadline.isoformat()),
    )
    for category in session.categories:
        add_category(db, cursor.lastrowid, category)
    return cursor.lastrowid


def items(db, method, item_id, value=None):
    scope = "session_id=(SELECT session_id FROM course_state)"
    if item_id is None:
        rows = db.execute(f"SELECT id,price_cents FROM registration_categories WHERE {scope}")
        return {"items": [{"id": str(r["id"]), "value": r["price_cents"]} for r in rows]}

    # Compare text exactly so that 01 cannot refer to 1.
    where = f"{scope} AND CAST(id AS TEXT)=?"
    if method == "DELETE":
        count = db.execute(f"DELETE FROM registration_categories WHERE {where}", (item_id,)).rowcount
        return {} if count else None
    if method == "PATCH":
        db.execute(f"UPDATE registration_categories SET price_cents=? WHERE {where}",
                   (value, item_id))
    row = db.execute(f"SELECT price_cents FROM registration_categories WHERE {where}",
                     (item_id,)).fetchone()
    return {"id": item_id, "value": row[0]} if row else None
