# Analytics Projects

Selected learning projects in economics and operations research. These are portfolio adaptations of study and Codex work, not official solutions or graded submissions. The examples, code adaptation and documentation were prepared with Codex assistance. No course datasets, instructor solutions, personal documents or account data are included.

| Project | Question | Run |
| --- | --- | --- |
| ECB deposit-rate tracker | When and by how much did the observed policy rate last change? | `python3 ecb_rate.py --csv synthetic_rates.csv` |
| Income convergence in MATLAB | How does an OLS slope summarize the relationship between initial income and subsequent growth? | Run `income_convergence_demo` in MATLAB. |
| Linear optimization visualizer | How do capacity constraints restrict feasible production, and which vertex maximizes contribution? | `python3 feasible_region.py` |
| Macro cycle in Python | How do quarterly inflation measures differ, and how does unemployment move with the output gap in a synthetic example? | `python3 macro_cycle_demo.py` |
| [Maximum flow in logistics](max-flow-logistics/) | Where does a distribution network bottleneck? | See project README. |
| [NFL-style score analysis with pandas](nfl-score-analysis/) | How do data cleaning and ties affect descriptive score summaries? | See project README. |

## Reproducibility

- The ECB demo uses synthetic rates offline. Without `--csv`, the tracker requests the ECB Data Portal's deposit facility series. Changes are percentage points and observation dates are not necessarily announcement dates. Run `python3 -m unittest -v` for the parser and change-detection tests.
- The MATLAB demo uses fictional economies and calculates annualized growth, OLS coefficients and fitted values without course files or toolboxes. It illustrates the method; the synthetic results provide no empirical evidence. The expected coefficients are 6 and −0.08; MATLAB execution was not verified in the preparation environment.
- The optimization demo uses a fictional two-product example, computes boundary intersections, checks feasibility and writes a standalone SVG. The expected optimum is (3, 3) with a contribution of 21. No Python packages are needed for the Python examples.
- The macro cycle demo is a Codex-assisted adaptation of an existing applied econometrics workflow. It uses generated quarterly series in place of course data, compares headline and core inflation, detrends real output and fits a descriptive Okun-style relationship. The negative association is built into the example; it is not evidence about a real economy. Three additional tests cover transformations, detrending and the synthetic relationship.
