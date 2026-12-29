"""Check the web activity editor's exact conversion of yuan to cents."""

import unittest

from campus_events.event_input import SQLITE_MAX_INTEGER
from campus_events.event_models import EventError
from campus_events.web.forms import event_draft


class WebPriceTest(unittest.TestCase):
    def amount(self, price):
        fields = {
            "name": "摄影课", "kind": "讲座",
            "sessions": [{
                "name": "第一场", "location": "报告厅", "capacity": "1",
                "starts_at": "2027-03-14T14:00", "registration_deadline": "2027-03-14T13:00",
                "categories": [{"name": "普通票", "price": price}],
            }],
        }
        return event_draft(fields).sessions[0].categories[0].price_cents

    def test_fractional_cent_cannot_disappear_through_decimal_rounding(self):
        with self.assertRaisesRegex(EventError, "两位小数"):
            self.amount("0.2900000000000000000000000000001")

    def test_exact_cents_and_sqlite_range(self):
        for text, cents in (
            ("0", 0), ("0.2900000000000000000000000000000", 29),
            ("12.50", 1250), ("92233720368547758.07", SQLITE_MAX_INTEGER),
        ):
            with self.subTest(text=text):
                self.assertEqual(self.amount(text), cents)
        with self.assertRaisesRegex(EventError, "支持范围"):
            self.amount("92233720368547758.08")
