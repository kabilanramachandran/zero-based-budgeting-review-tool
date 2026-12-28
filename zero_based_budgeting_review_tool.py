#!/usr/bin/env python3
"""Zero-Based Budgeting Review Tool

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python zero_based_budgeting_review_tool.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Zero-Based Budgeting Review Tool", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_zero_based_budgeting_review_tool():
    df = load_data()

    score_cols = ["necessity_score", "efficiency_score", "risk_if_cut_score", "alternatives_score"]
    weights = [0.35, 0.30, 0.20, 0.15]
    df["weighted_score"] = sum(df[c] * w for c, w in zip(score_cols, weights))
    df["grade"] = pd.cut(df["weighted_score"], [0, 50, 65, 80, 100],
                         labels=["Weak", "Developing", "Strong", "Leading"], include_lowest=True)
    df = df.sort_values("weighted_score", ascending=False)
    metrics = {
        "Items scored": int(len(df)),
        "Average weighted score": round(float(df["weighted_score"].mean()), 2),
        "Top item": str(df.iloc[0]["cost_line"]),
        "Top score": round(float(df.iloc[0]["weighted_score"]), 2),
        "Bottom item": str(df.iloc[-1]["cost_line"]),
        "Bottom score": round(float(df.iloc[-1]["weighted_score"]), 2),
        "Leading (80+)": int((df["grade"] == "Leading").sum()),
        "Weak (<50)": int((df["grade"] == "Weak").sum()),
    }
    for c in score_cols:
        metrics[f"Average {c}"] = round(float(df[c].mean()), 2)
    summary = df[["cost_line"] + score_cols + ["weighted_score", "grade"]].round(2)
    notes = [
        "Weights: " + ", ".join(f"{c} {int(w*100)}%" for c, w in zip(score_cols, weights)) + " (documented so reviewers can challenge them).",
        f"Improvement priority: {df.iloc[-1]['cost_line']} — start with its lowest pillar rather than the total score.",
        "Scores are sample inputs for method demonstration; a live version would evidence each pillar before scoring.",
    ]

    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_zero_based_budgeting_review_tool()
    write_outputs(_metrics, _summary, _notes)
