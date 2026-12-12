# Euro Area Macro Monitor

How did inflation and the ECB deposit rate move from 2021 onward? This extends the repository's existing rate tracker with real monthly inflation data and two aligned charts.

![ECB deposit rate and euro-area HICP inflation since January 2021](euro-area.svg)

## What the November 2026 snapshot shows

- **October 2022:** headline inflation reached its sample peak of **10.6%** year on year.
- **September 2023:** the deposit facility rate first reached its sample high of **4.0%**, about 11 months after the inflation peak.
- **November 2026:** the last included inflation reading was **3.7%**. The deposit rate was **2.5%** on 30 November, unchanged since the observed move on 16 September 2026.

Timing alone does not establish a causal effect. These are headline inflation and a nominal policy rate, not core inflation or a real interest rate. The daily rate series is plotted as a step line; monthly HICP points are positioned at the start of their reference month, not at their release date. The panels share the dates, not the vertical scale. The displayed chart is a fixed snapshot and does not update automatically.

## Reproduce the chart

Run inside this directory with Python 3 and internet access, no additional packages required:

```sh
python3 monitor.py --end 2026-11-30
python3 -m unittest -v
```

For downloaded source files, add `--rate-csv path/to/rate.csv --hicp-csv path/to/hicp.csv`.

**Sources (accessed 12 December 2026):** [ECB statistics, deposit facility rate](https://data.ecb.europa.eu/data/datasets/FM/FM.D.U2.EUR.4F.KR.DFR.LEV) and [Eurostat, euro-area headline HICP, via the ECB Data Portal](https://data.ecb.europa.eu/data/datasets/HICP/HICP.M.U2.N.000000.4D0.ANR). Observations are shown as published; source CSVs are retrieved, not redistributed. Code and documentation developed with Codex assistance.
