"""Plot the ECB deposit rate and euro-area HICP inflation from official CSV data."""

import argparse
import csv
import io
import math
from datetime import date
from pathlib import Path
from urllib.parse import urlencode
from urllib.error import URLError
from urllib.request import urlopen

BASE = "https://data-api.ecb.europa.eu/service/data/"
RATE = "FM/D.U2.EUR.4F.KR.DFR.LEV"
HICP = "HICP/M.U2.N.000000.4D0.ANR"
START = date(2021, 1, 1)


def parse_csv(text, monthly=False):
    reader = csv.DictReader(io.StringIO(text.lstrip("\ufeff")))
    if not {"TIME_PERIOD", "OBS_VALUE"}.issubset(reader.fieldnames or []):
        raise ValueError("Unexpected ECB CSV columns")
    values = {}
    for row in reader:
        if not (row["OBS_VALUE"] or "").strip():
            continue
        period = date.fromisoformat(row["TIME_PERIOD"] + ("-01" if monthly else ""))
        value = float(row["OBS_VALUE"])
        if period in values or not math.isfinite(value):
            raise ValueError(f"Duplicate or invalid observation: {period}")
        values[period] = value
    if not values:
        raise ValueError("No observations")
    return sorted(values.items())


def load(series, start, end, monthly=False):
    fmt = "%Y-%m" if monthly else "%Y-%m-%d"
    args = urlencode({"startPeriod": start.strftime(fmt), "endPeriod": end.strftime(fmt), "format": "csvdata"})
    with urlopen(f"{BASE}{series}?{args}", timeout=25) as response:
        return parse_csv(response.read().decode("utf-8-sig"), monthly)


def compress_rate(rows):
    """Keep the first observation, rate change dates, and the final observation."""
    moves = [rows[0]] + [b for a, b in zip(rows, rows[1:]) if a[1] != b[1]]
    if moves[-1] != rows[-1]:
        moves.append(rows[-1])
    return moves


def render(rates, prices):
    x0, width = 98, 790
    end = max(rates[-1][0], prices[-1][0])
    span = max(1, (end - START).days)
    x = lambda day: x0 + (day - START).days / span * width
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="650" viewBox="0 0 960 650" role="img" aria-labelledby="title desc">',
        '<title id="title">Euro area: policy rate and inflation</title>',
        '<desc id="desc">Two aligned time-series charts since 2021: ECB deposit rate and annual HICP inflation.</desc>',
        '<rect width="960" height="650" fill="#f3f6f9"/>',
        '<g font-family="system-ui, sans-serif" fill="#17283c">',
        '<text x="64" y="55" font-size="35" font-weight="700">Euro area: policy rate and inflation</text>',
        '<text x="65" y="85" fill="#465a72" font-size="16">Two views on the same timeline • observations since January 2021</text>',
    ]
    for rows, top, color, label, stepped, tick_step in [
        (compress_rate(rates), 110, "#12678a", "ECB deposit facility rate (% per year)", True, 1),
        (prices, 350, "#a64127", "Headline HICP inflation (% vs. same month last year)", False, 2),
    ]:
        low = min(0, math.floor(min(v for _, v in rows) / tick_step) * tick_step)
        high = max(low + tick_step, math.ceil(max(v for _, v in rows) / tick_step) * tick_step)
        y = lambda val: top + 55 + (high - val) / (high - low) * 132
        svg.append(f'<rect x="64" y="{top}" width="848" height="221" rx="13" fill="white"/>')
        svg.append(f'<text x="84" y="{top+30}" font-size="17" font-weight="700">{label}</text>')
        for value in range(low, high + 1, tick_step):
            svg.append(f'<path d="M{x0} {y(value):.1f}H{x0+width}" stroke="#dbe4ed"/>')
            svg.append(f'<text x="89" y="{y(value)+4:.1f}" font-size="11" text-anchor="end">{value}</text>')
        for year in range(START.year, end.year + 1):
            pos = x(date(year, 1, 1))
            svg.append(f'<path d="M{pos:.1f} {top+55}V{top+187}" stroke="#e9eef4"/>')
            svg.append(f'<text x="{pos:.1f}" y="{top+207}" font-size="11" text-anchor="middle">{year}</text>')
        d0, v0 = rows[0]
        path = [f"M{x(d0):.1f} {y(v0):.1f}"]
        for day, value in rows[1:]:
            path.append(f"H{x(day):.1f}V{y(value):.1f}" if stepped else f"L{x(day):.1f} {y(value):.1f}")
        svg.append(f'<path d="{" ".join(path)}" fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round"/>')
    svg += [
        '<text x="65" y="608" font-size="14">Sources: ECB statistics (deposit rate); Eurostat (HICP), via ECB Data Portal.</text>',
        f'<text x="65" y="630" font-size="13" fill="#465a72">Last observations: rate {rates[-1][0]}; HICP {prices[-1][0]:%Y-%m}. Descriptive, not causal.</text>',
        '</g></svg>',
    ]
    return "\n".join(svg) + "\n"


def observations(rates, prices):
    inf_peak = max(prices, key=lambda row: row[1])
    rate_peak = max(rates, key=lambda row: row[1])
    moves = [(p, v) for (p, v), (_, previous) in zip(rates[1:], rates) if v != previous]
    latest_move = moves[-1] if moves else rates[0]
    return [
        f"HICP peak: {inf_peak[1]:g}% in {inf_peak[0]:%Y-%m}; highest deposit rate first reached: {rate_peak[1]:g}% on {rate_peak[0]}.",
        f"Latest deposit-rate change in this sample: {latest_move[0]}, to {latest_move[1]:g}% (based on observation dates)."
        if moves else "No deposit-rate change in this sample.",
        f"Latest observations: HICP {prices[-1][1]:g}% in {prices[-1][0]:%Y-%m}; deposit rate {rates[-1][1]:g}% on {rates[-1][0]}.",
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--end", type=date.fromisoformat, default=date.today())
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("euro-area.svg"))
    parser.add_argument("--rate-csv", type=Path, help="Read a saved official daily rate CSV")
    parser.add_argument("--hicp-csv", type=Path, help="Read a saved official monthly HICP CSV")
    args = parser.parse_args()
    if args.end < START:
        parser.error("--end must be on or after 2021-01-01")
    try:
        rates = parse_csv(args.rate_csv.read_text(encoding="utf-8-sig")) if args.rate_csv else load(RATE, START, args.end)
        prices = (parse_csv(args.hicp_csv.read_text(encoding="utf-8-sig"), monthly=True)
                  if args.hicp_csv else load(HICP, START, args.end, monthly=True))
        rates = [(d, v) for d, v in rates if START <= d <= args.end]
        prices = [(d, v) for d, v in prices if START <= d <= args.end]
        if not rates or not prices:
            raise ValueError("Both series must have observations in the requested period")
    except (OSError, URLError, ValueError) as error:
        parser.exit(1, f"Could not load data: {error}\n")
    args.output.write_text(render(rates, prices), encoding="utf-8")
    print(*observations(rates, prices), sep="\n")


if __name__ == "__main__":
    main()
