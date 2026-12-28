# Zero-Based Budgeting Review Tool

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** FP&A & Forecasting · **Tools:** Python, pandas

## Problem
Incremental budgets protect historic spend that nobody would approve from zero today.

## What this project does
Weighted scoring of cost lines on necessity, efficiency, risk and alternatives to target ZBB reviews.

## Method
1. Score each item on four documented pillars.
2. Apply published weights and grade bands.
3. Rank and identify the improvement priority.

## How to run
```bash
pip install -r requirements.txt
python zero_based_budgeting_review_tool.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (10 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `zero_based_budgeting_review_tool.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
FP&A, Forecasting, Scenario analysis, Management reporting · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Items scored: 10
- Average weighted score: 69.09
- Top item: Consultants
- Top score: 78.92
- Bottom item: Software licences
- Bottom score: 54.63

Full results: `outputs/results.md`.
