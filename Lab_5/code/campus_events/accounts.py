"""公共账号操作。账号、初始化标记和会话共享 SQLite 事务。"""

import hashlib
import re
import secrets

from .access import AuthenticationError, Role, authenticate, hash_password


class ApiError(Exception):
    def __init__(self, status=422, code="INVALID_REQUEST", message="请求参数不符合约定"):
        super().__init__(message)
        self.status = status
        self.code = code


def require(condition):
    if not condition:
        raise ApiError()


def initialize(db):
    db.execute("""CREATE TABLE IF NOT EXISTS course_state(
        singleton INTEGER PRIMARY KEY CHECK(singleton=1),
        admin_id INTEGER NOT NULL REFERENCES users(id),
        session_id INTEGER REFERENCES event_sessions(id))""")
    db.execute("""CREATE TABLE IF NOT EXISTS sessions(
        digest BLOB PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id))""")


def initialized(db):
    return bool(db.execute("SELECT EXISTS(SELECT 1 FROM course_state)").fetchone()[0])


def public(row):
    return dict(id=str(row["id"]), username=row["username"], displayName=row["name"],
                role=row["role"], status=row["status"])


def account(db, uid):
    row = db.execute("SELECT * FROM users WHERE CAST(id AS TEXT)=?", (str(uid),)).fetchone()
    if row is None:
        raise ApiError(404, "NOT_FOUND", "账号不存在")
    return public(row)


def credentials(body):
    username, password = body.get("username"), body.get("password")
    require(isinstance(username, str) and re.fullmatch(r"[a-z][a-z0-9_.-]{2,31}", username))
    require(isinstance(password, str) and 8 <= len(password) <= 128)
    return username, password


def register(db, body, bootstrap=False):
    allowed = {"username", "password"} if bootstrap else {"username", "password", "displayName"}
    require(body.keys() <= allowed)
    username, password = credentials(body)
    name = body.get("displayName", "课程业务管理员" if bootstrap else username)
    require(isinstance(name, str) and 1 <= len(name) <= 80 and name.strip(" "))
    require(not re.search(r"[\x00-\x1f\x7f]", name))
    if bootstrap:
        if initialized(db) or db.execute("SELECT 1 FROM users LIMIT 1").fetchone():
            raise ApiError(409, "ALREADY_INITIALIZED", "管理员已存在")
    elif not initialized(db):
        raise ApiError(409, "NOT_INITIALIZED", "请先初始化管理员")
    if db.execute("SELECT 1 FROM users WHERE username=?", (username,)).fetchone():
        raise ApiError(409, "USERNAME_TAKEN", "用户名已被使用")
    salt = secrets.token_bytes(16)
    role = "admin" if bootstrap else "participant"
    uid = db.execute(
        "INSERT INTO users(username,name,role,password_salt,password_hash) VALUES (?,?,?,?,?)",
        (username, name, role, salt, hash_password(password, salt)),
    ).lastrowid
    if bootstrap:
        db.execute("INSERT INTO course_state(singleton,admin_id) VALUES(1,?)", (uid,))
    return account(db, uid)


def digest(token):
    return hashlib.sha256(token.encode()).digest()


def login(db, body):
    require(body.keys() == {"username", "password"})
    try:
        user = authenticate(db, *credentials(body))
    except AuthenticationError:
        raise ApiError(401, "INVALID_CREDENTIALS", "账号或密码错误，或账号已停用") from None
    token = secrets.token_urlsafe(32)
    db.execute("INSERT INTO sessions VALUES(?,?)", (digest(token), user.id))
    return dict(user=account(db, user.id), tokenType="Bearer", accessToken=token)


def current(db, token):
    row = db.execute(
        """SELECT users.* FROM users JOIN sessions ON users.id=sessions.user_id
           WHERE digest=? AND status='active'""", (digest(token),)
    ).fetchone()
    if row is None:
        raise ApiError(401, "UNAUTHENTICATED", "请提供有效的登录令牌")
    return public(row)


def access_target(db, actor, uid):
    if actor["id"] == uid or uid == str(db.execute("SELECT admin_id FROM course_state").fetchone()[0]):
        raise ApiError(403, "FORBIDDEN", "不能修改本人或初始管理员")
    require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", uid))
    return account(db, uid)


def update_access(db, target, body):
    uid = target["id"]
    require(body.keys() == {"role", "status"})
    role, status = body["role"], body["status"]
    require(role in tuple(Role) and status in ("active", "disabled"))
    if (target["role"], target["status"]) != (role, status):
        db.execute("UPDATE users SET role=?,status=? WHERE id=?", (role, status, uid))
        db.execute("DELETE FROM sessions WHERE user_id=?", (uid,))
    return account(db, uid)
