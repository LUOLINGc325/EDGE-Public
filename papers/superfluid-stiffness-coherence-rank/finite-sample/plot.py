"""Plot the predeclared finite-box observables from the three preserved acquisitions."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

root = Path(__file__).resolve().parent
measurements = {}
for name in ("grid.json", "extended-grid.json", "warm-grid.json"):
    for point in json.loads((root / name).read_text()):
        if not point["g"]:
            continue
        for row in point["rows"]:
            key = (point["g"], point["L"], row["layout"])
            if name == "extended-grid.json" and key[1:] == (256, "aligned"):
                continue
            measurements[key] = row["observables"]

plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "none", "svg.hashsalt": "crossed-grid",
                     "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
fig, axs = plt.subplots(1, 2, figsize=(8.8, 3.8), layout="constrained")
levels = (32, 64, 128, 256)
colors = {"aligned": "#12546a", "shifted": "#b84f27"}
styles = {1/64: ("o", "-"), 1/256: ("s", "--")}
for g in styles:
    marker, line = styles[g]
    for layout in colors:
        for ax, name in zip(axs, ("susceptibility", "xi_over_L")):
            data = [measurements[g, size, layout][name] for size in levels]
            ax.errorbar(levels, [d["mean"] for d in data], yerr=[d["se"] for d in data],
                        color=colors[layout], marker=marker, linestyle=line,
                        linewidth=1.7, markersize=5, capsize=2.5, elinewidth=1)
for ax in axs:
    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.set_xticks(levels, list(map(str, levels)))
    ax.set_xlabel("Linear size L")
    ax.grid(axis="y", alpha=0.19, linewidth=0.75)
axs[0].set_ylabel("Zero-wavevector structure factor $Q_1$")
axs[1].set_ylabel(r"Second-moment length $\xi_L/L$")
axs[0].set_title("Uniform phase response", loc="left", fontsize=11)
axs[1].set_title("Spatial coherence", loc="left", fontsize=11)
layout_handles = [Line2D([0], [0], color=colors[layout], lw=2, label=layout.capitalize()) for layout in colors]
g_handles = [Line2D([0], [0], color="#383838", lw=1.4, marker=mark,
                     linestyle=ls, label="g = 1/" + str(round(1/g))) for g,(mark,ls) in styles.items()]
axs[0].legend(handles=layout_handles, loc="upper left", frameon=False, fontsize=9)
axs[1].legend(handles=g_handles, loc="lower left", frameon=False, fontsize=9)
fig.savefig(root / "matched-observables.svg", metadata={"Date": None})
fig.savefig(root / "matched-observables.png", dpi=175)
