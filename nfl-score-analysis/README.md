# NFL-Style Score Analysis with pandas

This follow-up to a Data Literacy CSV exercise turns American-football scorelines into a small, reproducible analysis. It checks score fields, drops invalid rows and exact duplicates, rejects conflicting game IDs, and separates ties from decisive games when calculating the home win share.

| Metric | Synthetic example |
|---|---:|
| Games | 8 |
| Home wins / away wins / ties | 5 / 2 / 1 |
| Home win share excluding ties | 71.4% |
| Mean home score minus away score | +1.8 points |
| Games decided by 1–8 points | 4 |

These are **invented game scores**, not NFL results, and provide no evidence for a real home-field advantage. No course dataset or solutions are included. A separate CSV can be supplied with `--csv`; its columns must be `game_id,home_score,away_score`.

Run inside this directory (Python 3 and pandas 2.x):

```sh
python3 -m pip install -r requirements.txt
python3 score_analysis.py
python3 -m unittest -v
```

**Origin and contribution:** Maximilian Koch's Data Literacy exercise started with loading and previewing an NFL CSV. The cleaning logic, summary, synthetic example and tests are a new Codex-assisted portfolio extension, not an original course submission.
