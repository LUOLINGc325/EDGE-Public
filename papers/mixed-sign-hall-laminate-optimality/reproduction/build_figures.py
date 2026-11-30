"""Generate the paper's comparison figure from exact certificate data."""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "results/dual_exact_certificate.json").read_text())
qfloat = lambda text: float(Fraction(text))
family = data["robust_family"]
intercept = qfloat(family["A33_intercept"])
slope = qfloat(family["A33_slope"])
hall = qfloat(data["A33"])

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                     "axes.titlesize": 12, "axes.labelsize": 10,
                     "axes.spines.top": False, "axes.spines.right": False,
                     "pdf.fonttype": 42, "ps.fonttype": 42})
fig, (left, right) = plt.subplots(1, 2, figsize=(10.2, 4.1))
fig.subplots_adjust(left=0.075, right=0.98, bottom=0.18, top=0.87, wspace=0.29)
navy, red, teal = "#1D3F61", "#B23B35", "#227A80"

x = np.geomspace(1, 1800, 1600)
t = (x - 1) / 1799
axial = (-1 + 8641 * t) / x**2
transverse = (-1 + (1 + 1800 / 375) * t) / x
left.axhspan(-1, 1, color=navy, alpha=0.045)
left.semilogx(x, axial, color=navy, lw=1.8, label="Rank-one: axial")
left.semilogx(x, transverse, color=teal, lw=1.5, ls="--", label="Rank-one: transverse")
left.axhline(1, color="#7C858E", lw=0.8, ls=":")
left.axhline(-1, color="#7C858E", lw=0.8, ls=":")
left.axhline(hall, color=red, lw=1.8, label="Four-step: fixed $A_{33}$")
left.set(xlim=(1, 1800), ylim=(-1.21, 1.14),
         xlabel="Rank-one mean conductivity $x=1+1799t$",
         ylabel="Directional Hall coefficient",
         title="(a) Complete simple-laminate comparison")
left.set_xticks([1, 10, 100, 1800], labels=["1", "10", "100", "1800"])
left.legend(loc="upper right", frameon=True, facecolor="white", edgecolor="white",
            framealpha=0.95, fontsize=8.6)

h = np.linspace(qfloat(family["high_hall_interval"][0]),
                qfloat(family["high_hall_interval"][1]), 300)
magnitude = -(intercept + slope * h)
right.fill_between(1000*h, 1, magnitude, color=red, alpha=0.09)
right.plot(1000*h, magnitude, color=red, lw=2, label="Four-step $|A_{33}|$")
right.axhline(1, color=navy, lw=1.5, label="Entire rank-one optimum")
right.axhline(1.075, color="#7C858E", lw=1, ls=":", label="Uniform 7.5% margin")
right.plot([1000/375], [-hall], "o", color=red, ms=5)
right.annotate("Exact instance\n11.029% above optimum", (1000/375, -hall),
               xytext=(2.505, 1.119), color=red, fontsize=8.8,
               arrowprops={"arrowstyle": "-", "color": red, "lw": 0.8})
right.set(xlim=(2.497, 2.678), ylim=(0.989, 1.137),
          xlabel="Positive phase Hall coefficient $1000h$",
          ylabel="Absolute Hall coefficient",
          title="(b) Explicit stable material interval")
right.legend(loc="lower right", bbox_to_anchor=(0.99, 0.07), frameon=True,
             facecolor="white", edgecolor="white", framealpha=0.95, fontsize=8.3)
right.set_xticks([2.50, 2.55, 2.60, 2.65])
for axis in (left, right):
    axis.grid(axis="y", color="#DCE1E5", alpha=0.65, linewidth=0.55)
    axis.set_axisbelow(True)

(ROOT / "figures").mkdir(exist_ok=True)
for suffix in ("png", "pdf"):
    fig.savefig(ROOT / f"figures/hall_comparison.{suffix}", dpi=180,
                metadata={"Creator": "Matplotlib exact-certificate visualization"})
print("Generated figures/hall_comparison.png and .pdf")
