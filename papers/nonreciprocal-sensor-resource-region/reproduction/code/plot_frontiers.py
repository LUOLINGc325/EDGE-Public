#!/usr/bin/env python3
"""Reproduce Figure 1 from the analytic frontier, without fitting or simulation."""
from pathlib import Path
import argparse
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def hidden_minimum(s, v):
    a = 1.0 - np.asarray(v)
    b = a + s * v
    return 4 * a * b / (s * v**2) + 2 * a * v / (np.sqrt(b*b + s*v**3) + b)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent / "figures")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    s, v = 1.0, 0.2
    a = 1-v
    h0 = float(hidden_minimum(s, v))
    ratio = np.geomspace(1, 12, 300)
    h = h0 * ratio
    b = v*h - 2*a
    discr = np.maximum(v*h*(v*h-4*a) - 4*a*a*(v+h)/s, 0)
    kplus = (b + np.sqrt(discr))/2
    # Product-of-roots form prevents cancellation on the lower branch.
    kminus = a*a*(1+(v+h)/s)/kplus
    pminus, pplus = 2*(1+kminus), 2*(1+kplus)
    pinf = 2+2*a*a/(s*v)
    vv = np.geomspace(0.006, 0.8, 350)
    hh = hidden_minimum(s, vv)
    p_hidden_optimal = vv*(hh+2)
    p_unlimited_infimum = 2+2*(1-vv)**2/(s*vv)
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.titleweight": "bold", "axes.titlesize": 11,
        "axes.labelsize": 10, "legend.fontsize": 8.5,
        "pdf.fonttype": 42, "savefig.facecolor": "white",
    })
    blue, orange, grey = "#245575", "#BD632F", "#7D858A"
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.9), layout="constrained")
    ax = axes[0]
    ax.fill_between(ratio, pminus, pplus, color=blue, alpha=.14, label="Feasible noise interval")
    ax.plot(ratio, pminus, color=blue, lw=1.8)
    ax.plot(ratio, pplus, color=blue, lw=1.8)
    ax.axhline(pinf, color=orange, ls="--", lw=1.5, label="Infimum as hidden budget diverges")
    ax.plot([1], [v*(h0+2)], "o", color=blue, ms=4)
    ax.annotate("Minimum hidden budget", xy=(1, v*(h0+2)), xytext=(1.28, 28),
                fontsize=8.5, arrowprops={"arrowstyle":"-", "color":grey, "lw":.8})
    ax.set(xscale="log", yscale="log", xlabel=r"Hidden variance $h/\mathcal{H}(s,v)$",
           ylabel=r"Zero-frequency noise $P_0$", title=r"a  Exact interval: $v=0.2,\ s=1$")
    ax.set_xlim(.96, 12.5)
    ax.set_ylim(7.1, 430)
    ax.set_xticks([1,2,4,8,12], ["1","2","4","8","12"])
    ax.legend(loc="upper left", frameon=False, borderpad=.25)
    ax.grid(axis="y", alpha=.15)
    ax = axes[1]
    ax.plot(vv, s*vv*p_hidden_optimal, color=blue, lw=2,
            label=r"At minimum hidden variance $h=\mathcal{H}$")
    ax.plot(vv, s*vv*p_unlimited_infimum, color=orange, lw=2,
            label=r"Infimum with unlimited hidden variance")
    for limit in (2,4):
        ax.axhline(limit, color=grey, ls=":", lw=.8)
    ax.set(xscale="log", xlabel=r"Measured snapshot variance $v$",
           ylabel=r"Scaled averaging-noise coefficient $svP_0$",
           title=r"b  Distinct optimization targets: $s=1$")
    ax.set_xlim(vv[0], vv[-1])
    ax.set_ylim(1.2,4.25)
    ax.legend(loc="lower left", frameon=False, borderpad=.25)
    ax.grid(axis="y", alpha=.15)
    for ext in ("png", "pdf"):
        fig.savefig(args.output / f"resource_tradeoff.{ext}", dpi=220)
    plt.close(fig)
    data = {
        "kind":"analytic-formula-evaluation-not-experimental-data",
        "left_panel":{"v":v,"s":s,"H_min":h0,"P0_infimum":pinf,
                      "h_over_H":ratio.tolist(),"P0_lower":pminus.tolist(),"P0_upper":pplus.tolist()},
        "right_panel":{"s":s,"v":vv.tolist(),
                       "scaled_P0_at_minimum_h":(s*vv*p_hidden_optimal).tolist(),
                       "scaled_P0_unlimited_h_infimum":(s*vv*p_unlimited_infimum).tolist()},
    }
    (args.output / "resource_tradeoff_data.json").write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps({"output":str(args.output),"v":v,"s":s,"H_min":h0,
                      "P0_at_H":v*(h0+2),"P0_infimum_unlimited_h":pinf},indent=2))


if __name__ == "__main__":
    main()
