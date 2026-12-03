# Analytics Projects

Selected learning projects in economics and operations research. These are portfolio adaptations of study and Codex work, not official solutions or graded submissions. The examples, code adaptation and documentation were prepared with Codex assistance. No course datasets, instructor solutions, personal documents or account data are included.

| Project | Question | Run |
| --- | --- | --- |
| ECB deposit-rate tracker | When and by how much did the observed policy rate last change? | `python3 ecb_rate.py --csv synthetic_rates.csv` |
| Income convergence in MATLAB | How does an OLS slope summarize the relationship between initial income and subsequent growth? | Run `income_convergence_demo` in MATLAB. |
| Linear optimization visualizer | How do capacity constraints restrict feasible production, and which vertex maximizes contribution? | `python3 feasible_region.py` |

## Reproducibility

- The ECB demo uses synthetic rates offline. Without `--csv`, the tracker requests the ECB Data Portal's deposit facility series. Changes are percentage points and observation dates are not necessarily announcement dates. Run `python3 -m unittest -v` for the parser and change-detection tests.
- The MATLAB demo uses fictional economies and calculates annualized growth, OLS coefficients and fitted values without course files or toolboxes. It illustrates the method; the synthetic results provide no empirical evidence. The expected coefficients are 6 and −0.08; MATLAB execution was not verified in the preparation environment.
- The optimization demo uses a fictional two-product example, computes boundary intersections, checks feasibility and writes a standalone SVG. The expected optimum is (3, 3) with a contribution of 21. No Python packages are needed for either Python example.
