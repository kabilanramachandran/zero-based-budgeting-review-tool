# Results — Zero-Based Budgeting Review Tool

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Items scored:** 10
- **Average weighted score:** 69.09
- **Top item:** Consultants
- **Top score:** 78.92
- **Bottom item:** Software licences
- **Bottom score:** 54.63
- **Leading (80+):** 0
- **Weak (<50):** 0
- **Average necessity_score:** 72.65
- **Average efficiency_score:** 61.82
- **Average risk_if_cut_score:** 77.32
- **Average alternatives_score:** 64.34

## Interpretation

- Weights: necessity_score 35%, efficiency_score 30%, risk_if_cut_score 20%, alternatives_score 15% (documented so reviewers can challenge them).
- Improvement priority: Software licences — start with its lowest pillar rather than the total score.
- Scores are sample inputs for method demonstration; a live version would evidence each pillar before scoring.

Full detail: `outputs/summary.csv`.
