from datetime import date
from decimal import Decimal
import unittest

from ecb_rate import changes, parse


class PolicyRateTests(unittest.TestCase):
    def test_sorts_rows_and_counts_only_changes(self):
        rows = parse("TIME_PERIOD,OBS_VALUE\n2025-01-03,2.25\n2025-01-01,2.50\n2025-01-02,2.50")
        self.assertEqual(changes(rows), [(date(2025, 1, 3), Decimal("-0.25"))])

    def test_rejects_repeated_dates(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            parse("TIME_PERIOD,OBS_VALUE\n2025-01-01,2\n2025-01-01,3")

    def test_rejects_empty_data(self):
        with self.assertRaisesRegex(ValueError, "No observations"):
            parse("TIME_PERIOD,OBS_VALUE\n2025-01-01,")

    def test_rejects_malformed_rate(self):
        with self.assertRaisesRegex(ValueError, "Invalid observation"):
            parse("TIME_PERIOD,OBS_VALUE\n2025-01-01,not-a-rate")
