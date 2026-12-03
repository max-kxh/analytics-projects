"""Summarize ECB policy-rate changes; uses only the Python standard library."""

import argparse
import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from io import StringIO
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import urlopen

BASE_URL = "https://data-api.ecb.europa.eu/service/data/FM/D.U2.EUR.4F.KR.DFR.LEV"


def parse(text):
    reader = csv.DictReader(StringIO(text.lstrip("\ufeff")))
    if not {"TIME_PERIOD", "OBS_VALUE"}.issubset(reader.fieldnames or []):
        raise ValueError("Missing ECB CSV columns")
    rows = {}
    for row in reader:
        if not (row["OBS_VALUE"] or "").strip():
            continue
        day = date.fromisoformat(row["TIME_PERIOD"])
        try:
            value = Decimal(row["OBS_VALUE"])
        except InvalidOperation as error:
            raise ValueError(f"Invalid observation on {day}") from error
        if not value.is_finite() or day in rows:
            raise ValueError(f"Invalid or duplicate observation on {day}")
        rows[day] = value
    if not rows:
        raise ValueError("No observations")
    return sorted(rows.items())


def changes(rows):
    return [(day, value - previous) for (_, previous), (day, value) in zip(rows, rows[1:])
            if value != previous]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--since", type=date.fromisoformat, default=date(2015, 1, 1))
    parser.add_argument("--csv", type=Path, help="Use a locally downloaded ECB CSV")
    args = parser.parse_args()
    url = f"{BASE_URL}?{urlencode({'startPeriod': args.since.isoformat(), 'format': 'csvdata'})}"
    try:
        if args.csv:
            rows = parse(args.csv.read_text(encoding="utf-8-sig"))
        else:
            with urlopen(url, timeout=30) as response:
                rows = parse(response.read().decode("utf-8-sig"))
    except (OSError, URLError, ValueError) as error:
        parser.exit(1, f"Could not load the ECB series: {error}\n")
    rows = [(day, value) for day, value in rows if day >= args.since]
    if not rows:
        parser.exit(1, "No observations in the requested period.\n")
    shifts = changes(rows)
    print(f"{rows[0][0]}: {rows[0][1]} % | {rows[-1][0]}: {rows[-1][1]} %")
    print(f"Observed changes: {len(shifts)}")
    if shifts:
        day, move = shifts[-1]
        print(f"Latest observed change: {day}, {move:+} percentage points")


if __name__ == "__main__":
    main()
