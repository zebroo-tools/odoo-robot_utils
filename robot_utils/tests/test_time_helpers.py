# Part of Zebroo GmbH. See LICENSE file for full copyright and licensing details (www.zebroo.de/license).
"""Plain unit tests for the date helpers that replaced arrow (no Odoo needed).

Run: python -m unittest discover -s robot_utils/tests -p 'test_*.py'
"""
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "library"))

from tools import shift_datetime, tools  # noqa: E402


class TestShiftDatetime(unittest.TestCase):
    base = datetime(2026, 1, 31, 12, 0, tzinfo=timezone.utc)

    def test_timedelta_units(self):
        self.assertEqual(
            shift_datetime(self.base, days=1, hours=2, minutes=3, seconds=4.0),
            self.base + timedelta(days=1, hours=2, minutes=3, seconds=4),
        )

    def test_month_clamps_to_last_day(self):
        self.assertEqual(
            shift_datetime(self.base, months=1),
            datetime(2026, 2, 28, 12, 0, tzinfo=timezone.utc),
        )

    def test_negative_months_and_years(self):
        self.assertEqual(
            shift_datetime(self.base, years=-1, months=-2),
            datetime(2024, 11, 30, 12, 0, tzinfo=timezone.utc),
        )

    def test_float_months_from_interpret_equals(self):
        self.assertEqual(shift_datetime(self.base, months=2.0).month, 3)

    def test_rejects_unknown_unit(self):
        with self.assertRaises(ValueError):
            shift_datetime(self.base, fortnights=1)

    def test_rejects_fractional_months(self):
        with self.assertRaises(ValueError):
            shift_datetime(self.base, months=1.5)


class TestGetNow(unittest.TestCase):
    def test_returns_aware_utc(self):
        now = tools().get_now()
        self.assertEqual(now.utcoffset(), timedelta(0))

    def test_shiftparams_string(self):
        before = datetime.now(timezone.utc)
        shifted = tools().get_now(shiftparams="days=1\nminutes=30")
        delta = shifted - before
        self.assertGreaterEqual(delta, timedelta(days=1, minutes=30))
        self.assertLess(delta, timedelta(days=1, minutes=31))


if __name__ == "__main__":
    unittest.main()
