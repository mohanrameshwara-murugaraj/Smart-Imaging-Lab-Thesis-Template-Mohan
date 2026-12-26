"""Reproduce the first-slice latency comparison from the 20 controlled runs."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

runs = range(1, 11)
lazy_ms = [1514.40, 1506.18, 1506.88, 1504.32, 1512.48,
           13881.94, 1519.74, 11287.06, 1515.07, 1511.97]
eager_ms = [8350.04, 5711.00, 5726.91, 5687.92, 5779.96,
            6180.07, 6301.91, 6334.59, 6358.03, 6188.86]

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10,
    "axes.labelsize": 11, "legend.fontsize": 10,
    "pdf.fonttype": 42, "axes.spines.top": False,
    "axes.spines.right": False,
})
fig, ax = plt.subplots(figsize=(6.6, 3.65), layout="constrained")
ax.plot(runs, [v/1000 for v in lazy_ms], color="#0072B2", marker="o",
        linewidth=1.6, markersize=5, label="LAZY")
ax.plot(runs, [v/1000 for v in eager_ms], color="#D55E00", marker="s",
        linestyle="--", linewidth=1.6, markersize=4.5, label="EAGER")
ax.set(xlabel="Independent execution", ylabel="First-slice latency (s)",
       xticks=list(runs), ylim=(0, 15.5), yticks=range(0, 16, 3),
       xlim=(0.7, 10.3))
ax.grid(axis="y", alpha=0.25, linewidth=0.7)
ax.set_axisbelow(True)
ax.legend(loc="upper left", frameon=False, ncol=2)
for run in (6, 8):
    y = lazy_ms[run-1]/1000
    ax.annotate(f"{y:.2f} s", (run, y), xytext=(0, 7),
                textcoords="offset points", ha="center",
                color="#005580", fontsize=9)
out = Path(__file__).resolve().parents[1] / "images" / "cuda_cold_start_comparison.pdf"
fig.savefig(out, bbox_inches="tight", pad_inches=0.08)
plt.close(fig)
print(out)
