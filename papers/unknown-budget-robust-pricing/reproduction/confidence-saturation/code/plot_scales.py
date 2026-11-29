#!/usr/bin/env python3
"""Plot the analytic confidence-saturation scale, without algorithm simulation."""

from __future__ import annotations

import json
from pathlib import Path
import platform

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    case_dir = Path(__file__).resolve().parents[1]
    figure_dir = case_dir / "figures"
    results_dir = case_dir / "results"
    figure_dir.mkdir(parents=True, exist_ok=True)
    results_dir.mkdir(parents=True, exist_ok=True)

    lower, upper, points, dpi = 1e-7, 1e4, 1600, 160
    x = np.geomspace(lower, upper, points)
    exact = x * np.log1p(1.0 / x)
    small = np.geomspace(lower, 1.0, 1000)
    large = np.geomspace(1.0, upper, 400)

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.labelsize": 11,
        "axes.titlesize": 13,
        "axes.linewidth": 0.8,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "savefig.facecolor": "white",
    })
    fig, ax = plt.subplots(figsize=(7.35, 4.65))
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.205, top=0.88)

    small_line, = ax.plot(
        small, small * (1.0 + np.log(1.0 / small)),
        color="#202A35", linewidth=1.25, linestyle=(0, (6, 4)),
        label=r"$x[1+\log(1/x)]$, $x\leq 1$", zorder=2,
    )
    large_line, = ax.plot(
        large, np.ones_like(large), color="#7C8792", linewidth=1.3,
        linestyle=(0, (3, 3)), label=r"$1$, $x\geq 1$", zorder=2,
    )
    exact_line, = ax.plot(
        x, exact, color="#0B4B83", linewidth=2.45,
        label=r"Exact scale: $x\log(1+1/x)$", zorder=3,
    )
    ax.axvline(1.0, color="#B6BEC6", linewidth=0.9,
               linestyle=(0, (2, 4)), zorder=1)
    ax.annotate(
        r"$L=T$", xy=(1.0, np.log(2.0)), xytext=(1.4, 0.13),
        color="#43515F", fontsize=9,
        arrowprops={"arrowstyle": "-", "color": "#9AA6B1", "lw": 0.8},
    )
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(lower, upper)
    ax.set_ylim(1e-6, 1.8)
    ax.set_xlabel(r"Confidence-to-horizon ratio  $x=L/T$,  $L=\log(1/\delta)$", labelpad=8)
    ax.set_ylabel(r"Normalized scale  $F(T,L)/T$", labelpad=8)
    ax.set_title("Confidence-cost saturation", loc="left", pad=12, fontweight="semibold")
    ax.grid(which="major", color="#DEE4EA", linewidth=0.6)
    ax.grid(which="minor", axis="y", color="#EEF1F4", linewidth=0.4)
    ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(which="both", direction="out", color="#697786")
    ax.legend(
        handles=[exact_line, small_line, large_line], loc="upper left",
        frameon=True, facecolor="white", edgecolor="#D6DDE4",
        framealpha=0.97, fontsize=9, handlelength=3.1, borderpad=0.8,
    )
    fig.text(
        0.115, 0.055,
        "Analytic scale only: no algorithm simulation and no exact minimax constant are shown.",
        ha="left", va="center", fontsize=8.5, color="#52606D",
    )

    pdf_path = figure_dir / "confidence_saturation.pdf"
    png_path = figure_dir / "confidence_saturation.png"
    fig.savefig(pdf_path, metadata={
        "Title": "Confidence-cost saturation",
        "Subject": "Exact normalized analytic scale x log(1+1/x); not an algorithm experiment or a minimax constant.",
        "Creator": "code/plot_scales.py",
    })
    fig.savefig(png_path, dpi=dpi)
    plt.close(fig)

    metadata = {
        "schema_version": 1,
        "figure": "confidence_saturation",
        "script": "code/plot_scales.py",
        "outputs": ["figures/confidence_saturation.pdf", "figures/confidence_saturation.png"],
        "kind": "scientific_plot_of_exact_analytic_scale",
        "definitions": {
            "L": "ln(1/delta)", "x": "L/T",
            "F": "L * ln(1 + T/L)",
            "normalized_curve": "F/T = x * ln(1 + 1/x)",
        },
        "comparisons": [
            {"function": "x * (1 + ln(1/x))", "domain": "1e-7 <= x <= 1"},
            {"function": "1", "domain": "1 <= x <= 1e4"},
        ],
        "parameters": {
            "x_min": lower, "x_max": upper, "exact_curve_points": points,
            "small_x_comparison_points": 1000, "large_x_comparison_points": 400,
            "x_scale": "log", "y_scale": "log", "y_limits": [1e-6, 1.8],
            "figure_inches": [7.35, 4.65], "png_dpi": dpi,
            "numeric_dtype": "float64", "stable_evaluation": "numpy.log1p(1/x)",
        },
        "software": {
            "python": platform.python_version(), "numpy": np.__version__,
            "matplotlib": matplotlib.__version__, "backend": "Agg",
        },
        "interpretation": {
            "exact_normalized_scale": True,
            "algorithm_simulation": False,
            "exact_optimal_constant_claimed": False,
            "new_empirical_validation_claimed": False,
            "scope": "The plot illustrates the proven rate scale and its small- and large-ratio comparisons.",
        },
    }
    (results_dir / "figure_metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({"outputs": metadata["outputs"], "png_dpi": dpi}, ensure_ascii=False))


if __name__ == "__main__":
    main()
