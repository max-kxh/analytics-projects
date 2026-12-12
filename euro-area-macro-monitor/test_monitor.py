import unittest
import xml.etree.ElementTree as ET
from datetime import date

from monitor import compress_rate, parse_csv, render


class MonitorTests(unittest.TestCase):
    def setUp(self):
        self.rate = parse_csv("TIME_PERIOD,OBS_VALUE\n2021-01-01,-0.5\n2021-01-02,-0.5\n2022-07-27,0\n2022-07-28,0\n")
        self.hicp = parse_csv("TIME_PERIOD,OBS_VALUE\n2021-01,0.9\n2021-02,\n2021-03,1.3\n", monthly=True)

    def test_compresses_plateaus_but_keeps_final_date(self):
        self.assertEqual([d.day for d, _ in compress_rate(self.rate)], [1, 27, 28])

    def test_monthly_period_and_missing_value(self):
        self.assertEqual(self.hicp, [(date(2021, 1, 1), 0.9), (date(2021, 3, 1), 1.3)])

    def test_duplicate_period_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_csv("TIME_PERIOD,OBS_VALUE\n2021-01,1\n2021-01,2\n", monthly=True)

    def test_accessible_svg_is_valid_xml(self):
        root = ET.fromstring(render(self.rate, self.hicp))
        self.assertEqual(root.attrib["role"], "img")
        self.assertIn("Euro area", root[0].text)
