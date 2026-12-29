"""Boundary tests for the event configuration shared by CLI and web."""

import unittest
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

from campus_events.event_input import SQLITE_MAX_INTEGER, parse_draft, read_draft
from campus_events.event_models import EventError


class EventInputTest(unittest.TestCase):
    def setUp(self):
        self.slot = {
            "name": "第一场",
            "location": "报告厅",
            "capacity": 1,
            "starts_at": "2027-03-14T14:00:00+08:00",
            "registration_deadline": "2027-03-14T13:00:00+08:00",
            "categories": [{"name": "普通票", "price_cents": 0}],
        }
        self.source = {"name": "  摄影课  ", "kind": "讲座", "sessions": [self.slot]}

    def test_valid_draft_trims_name_and_normalizes_time(self):
        draft = parse_draft(self.source)
        self.assertEqual(draft.name, "摄影课")
        self.assertEqual(draft.sessions[0].starts_at.isoformat(), "2027-03-14T06:00:00+00:00")
        self.assertEqual(draft.sessions[0].categories[0].price_cents, 0)

    def test_incomplete_draft_is_allowed(self):
        self.assertEqual(parse_draft({"name": "活动", "kind": "讲座"}).sessions, ())

    def test_non_object_root(self):
        with self.assertRaisesRegex(EventError, "JSON 对象"):
            parse_draft([])

    def test_blank_required_name(self):
        self.source["name"] = " "
        with self.assertRaisesRegex(EventError, "不能为空"):
            parse_draft(self.source)

    def test_unknown_string_field(self):
        self.source["city"] = "南京"
        with self.assertRaisesRegex(EventError, "未知字段.*city"):
            parse_draft(self.source)

    def test_non_text_field_key(self):
        self.source[0] = "多余字段"
        with self.assertRaisesRegex(EventError, "字段名必须是文本"):
            parse_draft(self.source)

    def test_zero_capacity(self):
        self.slot["capacity"] = 0
        with self.assertRaisesRegex(EventError, "capacity"):
            parse_draft(self.source)

    def test_boolean_is_not_capacity(self):
        self.slot["capacity"] = True
        with self.assertRaisesRegex(EventError, "capacity"):
            parse_draft(self.source)

    def test_sqlite_maximum_integer(self):
        self.slot["capacity"] = SQLITE_MAX_INTEGER
        self.slot["categories"][0]["price_cents"] = SQLITE_MAX_INTEGER
        session = parse_draft(self.source).sessions[0]
        self.assertEqual(session.capacity, SQLITE_MAX_INTEGER)
        self.assertEqual(session.categories[0].price_cents, SQLITE_MAX_INTEGER)

    def test_capacity_one_past_sqlite_maximum(self):
        self.slot["capacity"] = SQLITE_MAX_INTEGER + 1
        with self.assertRaisesRegex(EventError, "capacity"):
            parse_draft(self.source)

    def test_pricing_below_zero(self):
        self.slot["categories"][0]["price_cents"] = -1
        with self.assertRaisesRegex(EventError, "price_cents"):
            parse_draft(self.source)

    def test_deadline_equal_to_start(self):
        self.slot["registration_deadline"] = self.slot["starts_at"]
        with self.assertRaisesRegex(EventError, "早于"):
            parse_draft(self.source)

    def test_start_without_timezone(self):
        self.slot["starts_at"] = "2027-03-14T14:00:00"
        with self.assertRaisesRegex(EventError, "带时区"):
            parse_draft(self.source)

    def test_duplicate_session_names(self):
        self.source["sessions"].append(deepcopy(self.slot))
        with self.assertRaisesRegex(EventError, "场次名称不能重复"):
            parse_draft(self.source)

    def test_duplicate_category_names(self):
        self.slot["categories"].append(deepcopy(self.slot["categories"][0]))
        with self.assertRaisesRegex(EventError, "报名类别名称不能重复"):
            parse_draft(self.source)

    def test_non_array_categories(self):
        self.slot["categories"] = {}
        with self.assertRaisesRegex(EventError, "categories 必须是数组"):
            parse_draft(self.source)

    def test_read_invalid_utf8(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "event.json"
            path.write_bytes(bytes([255]))
            with self.assertRaisesRegex(EventError, "UTF-8"):
                read_draft(path)

    def test_read_invalid_json(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "event.json"
            path.write_text("{", encoding="utf-8")
            with self.assertRaisesRegex(EventError, "JSON 格式错误"):
                read_draft(path)


if __name__ == "__main__":
    unittest.main()
