"""Generate the fixed-positive-background figure from the reproduced CSV."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from positive_background import Model

root = Path(__file__).resolve().parent
with (root / "positive_background_results.csv").open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

budgets = np.linspace(0.001, 1, 200)
adaptive = [Model(energy=float(e)).rates()[0] for e in budgets]
independent = [Model(energy=float(e)).rates()[1] for e in budgets]
vacuum = Model(energy=0).rates()[0]
right_limit = Model(energy=0).rates(right_limit=True)[0]
fig, (ax, bx) = plt.subplots(1, 2, figsize=(8.6, 3.25), layout="constrained")
ax.plot(np.r_[0, budgets], [right_limit, *adaptive], label="Optimal adaptive", color="#236583")
ax.plot(np.r_[0, budgets], [vacuum, *independent], label="Independent", color="#a85430")
ax.scatter([0], [right_limit], facecolors="white", edgecolors="#236583", zorder=4)
ax.scatter([0], [vacuum], color="#236583", zorder=4)
ax.set(xlabel="Mean budget E", ylabel="Asymptotic exponent per call", xlim=(-0.05, 1.02))
ax.legend(frameon=False, loc="lower right")
for key, label, color, style in (
    ("iid_bayes_error", "Independent", "#a85430", "-"),
    ("centered_threshold_bayes_error", "Centered threshold", "#236583", "-"),
    ("moving_threshold_bayes_error", "Moving threshold", "#557943", "--"),
):
    bx.plot([int(row["calls"]) for row in rows], [float(row[key]) for row in rows],
            label=label, color=color, linestyle=style)
lp = [row for row in rows if row["optimal_bayes_error_lp"]]
bx.scatter([int(row["calls"]) for row in lp], [float(row["optimal_bayes_error_lp"]) for row in lp],
           marker="x", color="#222222", label="Finite LP optimum", zorder=4)
bx.set(xscale="log", yscale="log", xlabel="Calls M", ylabel="Equal-prior error")
bx.legend(frameon=False)
for axes in (ax, bx):
    axes.spines[["right", "top"]].set_visible(False)
    axes.grid(alpha=0.16)
fig.savefig(root / "positive-background-figure.pdf")
