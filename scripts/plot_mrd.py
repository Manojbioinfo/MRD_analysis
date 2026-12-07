#!/usr/bin/env python3
"""Plot fabricated AML MRD trajectories and baseline-relative log reductions."""
from pathlib import Path
import csv
import math
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "synthetic_mrd.csv"
OUTPUT = ROOT / "results" / "synthetic_mrd_kinetics.png"

def main():
    with INPUT.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    cases = {}
    for row in rows:
        cases.setdefault(row["case_id"], []).append(row)
    for values in cases.values():
        values.sort(key=lambda r: int(r["day_from_baseline"]))
    fig, axes = plt.subplots(1, 2, figsize=(12, 5), constrained_layout=True)
    colors = ["#176B87", "#D16B3D", "#56824A"]
    for (case_id, values), color in zip(sorted(cases.items()), colors):
        days = [int(r["day_from_baseline"]) for r in values]
        levels = [float(r["mrd_percent"]) for r in values]
        baseline = levels[0]
        reductions = [math.log10(baseline / x) if x > 0 else float("nan") for x in levels]
        axes[0].plot(days, levels, marker="o", linewidth=2, color=color, label=case_id)
        axes[1].plot(days, reductions, marker="o", linewidth=2, color=color, label=case_id)
    axes[0].set_yscale("log")
    axes[0].set(title="Synthetic MRD fraction", xlabel="Days from synthetic baseline", ylabel="MRD (%) — log scale")
    axes[1].set(title="Baseline-relative decline", xlabel="Days from synthetic baseline", ylabel="log10 reduction (baseline/current)")
    for ax in axes:
        ax.grid(True, which="both", alpha=0.25)
        ax.legend(fontsize=8)
    fig.suptitle("FABRICATED TEACHING DATA — not for clinical use", fontsize=13, fontweight="bold")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, dpi=160)
    plt.close(fig)
    print(f"Wrote plot for {len(cases)} synthetic cases: {OUTPUT}")

if __name__ == "__main__":
    main()
