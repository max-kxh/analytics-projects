"""Inflation, output gaps and unemployment using invented quarterly data."""

import csv
import math
import sys
from statistics import mean


def log_growth(values, lag, scale=100):
    """Return scaled log differences; values must be strictly positive."""
    if not 0 < lag < len(values):
        raise ValueError('lag must be between 1 and len(values) - 1')
    logs = [math.log(value) for value in values]
    return [scale * (logs[t] - logs[t - lag]) for t in range(lag, len(logs))]


def ols_line(x, y):
    """Return intercept and slope of a simple least-squares regression."""
    if len(x) != len(y) or len(x) < 2:
        raise ValueError('paired samples with at least two observations required')
    x_mean, y_mean = mean(x), mean(y)
    ss_x = sum((value - x_mean) ** 2 for value in x)
    if ss_x == 0:
        raise ValueError('predictor must vary')
    slope = sum((a - x_mean) * (b - y_mean) for a, b in zip(x, y)) / ss_x
    return y_mean - slope * x_mean, slope


def output_gap(real_output):
    """Demeaned log deviations from an OLS quadratic trend, times 100."""
    t = [i - (len(real_output) - 1) / 2 for i in range(len(real_output))]
    squared = [value * value for value in t]
    y = [math.log(value) for value in real_output]
    # On a symmetric index, t is orthogonal to the intercept and t squared.
    _, linear = ols_line(t, y)
    level, curvature = ols_line(squared, y)
    return [100 * (obs - level - linear * i - curvature * i * i) for i, obs in zip(t, y)]


def synthetic_series():
    """Return two price indexes, real output and unemployment for 40 quarters."""
    t = range(40)
    core_log = [0.005 * i + 0.003 * math.sin(i / 3) for i in t]
    headline = [100 * math.exp(v + 0.012 * math.sin(i / 2)) for i, v in enumerate(core_log)]
    core = [100 * math.exp(v) for v in core_log]
    cycle = [0.017 * math.sin(i / 2.8) for i in t]
    output = [100 * math.exp(0.004 * i + 0.00003 * i * i + g) for i, g in enumerate(cycle)]
    unemployment = [5.5 - 35 * g + 0.12 * math.cos(i / 4) for i, g in enumerate(cycle)]
    return headline, core, output, unemployment


def main():
    headline, core, output, unemployment = synthetic_series()
    headline_yoy, core_yoy = log_growth(headline, 4), log_growth(core, 4)
    headline_qoq = log_growth(headline, 1, 400)
    gap = output_gap(output)
    _, slope = ols_line(gap, unemployment)
    writer = csv.writer(sys.stdout)
    writer.writerow(['quarter', 'headline_yoy_log_pct', 'core_yoy_log_pct',
                     'headline_annualized_qoq_log_pct', 'output_gap_log_pct',
                     'unemployment_pct'])
    for i in range(4, len(output)):
        row = (headline_yoy[i-4], core_yoy[i-4], headline_qoq[i-1], gap[i], unemployment[i])
        writer.writerow([f'{2020 + i // 4}Q{i % 4 + 1}', *(f'{value:.4f}' for value in row)])
    print(f'Illustrative unemployment/output gap slope: {slope:.3f}', file=sys.stderr)


if __name__ == '__main__':
    main()
