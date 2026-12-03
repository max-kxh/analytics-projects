import math
import unittest

from macro_cycle_demo import log_growth, ols_line, output_gap, synthetic_series


class MacroCycleTests(unittest.TestCase):
    def test_constant_log_growth(self):
        series = [100 * math.exp(0.005 * i) for i in range(10)]
        for value in log_growth(series, 4) + log_growth(series, 1, 400):
            self.assertAlmostEqual(value, 2.0)

    def test_quadratic_trend_has_no_gap(self):
        series = [100 * math.exp(0.004 * i + 0.00003 * i * i) for i in range(20)]
        self.assertLess(max(map(abs, output_gap(series))), 1e-10)

    def test_illustrative_association(self):
        _, _, output, unemployment = synthetic_series()
        self.assertLess(ols_line(output_gap(output), unemployment)[1], 0)
