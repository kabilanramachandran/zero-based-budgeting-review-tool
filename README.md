# Zero-Based Budgeting Review Tool

**Weighted scoring of cost lines on necessity, efficiency, risk and alternatives to target ZBB reviews.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: FP&A & Forecasting · Tools: Python, pandas

![Zero-Based Budgeting Review Tool — dashboard summary from sample data](outputs/dashboard.png)
*Dashboard computed from this project's synthetic sample data by running the code — KPI cards, chart and detail view. Not real company results.*

![Zero-Based Budgeting Review Tool — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Sample-run outcomes

| Metric | Sample value |
|---|---:|
| Items scored | 10 |
| Average weighted score | 69.09 |
| Top item | Consultants |
| Top score | 78.92 |
| Bottom item | Software licences |
| Bottom score | 54.63 |

> **Insight:** Weights: necessity_score 35%, efficiency_score 30%, risk_if_cut_score 20%, alternatives_score 15% (documented so reviewers can challenge them).

## Context
Incremental budgets protect historic spend that nobody would approve from zero today.

## How the analysis runs
1. Score each item on four documented pillars.
2. Apply published weights and grade bands.
3. Rank and identify the improvement priority.

## What you can hire me to build
This project demonstrates FP&A models that connect drivers to cash — and variance commentary your managers will actually read. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

If your close, forecast or reporting needs this treatment, talk to me via **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python zero_based_budgeting_review_tool.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (10 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `zero_based_budgeting_review_tool.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
FP&A, Forecasting, Scenario analysis, Management reporting · Python, pandas

## Limitations
Built to show method, not to run a live ledger: connect real ERP extracts, add approvals and access control before operational use.

---
Related projects: [rolling-forecast-13-week-cashflow](https://github.com/kabilanramachandran/rolling-forecast-13-week-cashflow) · [scenario-planning-revenue-sensitivity](https://github.com/kabilanramachandran/scenario-planning-revenue-sensitivity)
