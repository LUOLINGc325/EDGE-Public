#!/usr/bin/env python3
"""Original scientific orientation diagrams for the strip classification.

These are orientation/constraint schematics, not geometric deformations.
The displayed dimensions are checked over the rational numbers against the
explicit reduced corner equations.  The original angular-matrix checks are
recorded separately in verify_exact.py and exact-strip-initial.json.

Run:
    python strip_figures.py

Outputs in the case figures directory:
    strip-designs.pdf
    strip-designs.png
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
from matplotlib.colors import to_rgb


OUT = Path(__file__).resolve().parents[1] / "figures"
OUT.mkdir(parents=True, exist_ok=True)

COLORS = (
    "#0072B2",  # blue
    "#009E73",  # green
    "#E69F00",  # orange
    "#AA5599",  # purple
    "#D55E00",  # vermillion
    "#2696AE",  # cyan
)
INK = "#202A35"
MUTED = "#526172"
GRID = "#8391A0"
PIN = "#7C858D"
DEFECT = "#AC2833"
FOUR = "#9C6112"


def tint(color: str, amount: float = 0.13) -> tuple[float, float, float]:
    return tuple((1 - amount) + amount * x for x in to_rgb(color))


def reduced_equations(cells: list[list[str]]) -> list[list[int]]:
    """All top, internal, and bottom corner equations; periodic columns."""
    width, period = len(cells), len(cells[0])
    result = []
    for seam in range(width + 1):
        for col in range(period):
            nxt = (col + 1) % period
            row = [0] * width
            if seam:
                row[seam - 1] = (
                    -int(cells[seam - 1][col] == "SE")
                    + int(cells[seam - 1][nxt] == "SW")
                )
            if seam < width:
                row[seam] = (
                    int(cells[seam][col] == "NE")
                    - int(cells[seam][nxt] == "NW")
                )
            if any(row):
                result.append(row)
    return result


def rational_rank(rows: list[list[int]], cols: int) -> int:
    """Small exact elimination, used only to verify plotted dimensions."""
    a = [[Fraction(v) for v in row] for row in rows]
    pivot_row = 0
    for col in range(cols):
        pivot = next(
            (r for r in range(pivot_row, len(a)) if a[r][col]), None
        )
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        divisor = a[pivot_row][col]
        a[pivot_row] = [x / divisor for x in a[pivot_row]]
        for r in range(pivot_row + 1, len(a)):
            factor = a[r][col]
            if factor:
                a[r] = [
                    x - factor * y for x, y in zip(a[r], a[pivot_row])
                ]
        pivot_row += 1
        if pivot_row == len(a):
            break
    return pivot_row


def validate(cells, basis, expected_dimension):
    rows = reduced_equations(cells)
    dimension = len(cells) - rational_rank(rows, len(cells))
    assert dimension == expected_dimension
    assert len(basis) == dimension
    assert rational_rank(basis, len(cells)) == dimension
    assert all(
        sum(a * b for a, b in zip(row, vector)) == 0
        for row in rows
        for vector in basis
    )
    return dimension


def selected_corner(col, row, orientation, inset=0.14):
    x = col + (1 - inset if "E" in orientation else inset)
    y = row + (inset if "N" in orientation else 1 - inset)
    return x, y


def draw_cell(ax, x, y, orientation, color, pinned=False, changed=False):
    fill = tint(PIN if pinned else color, 0.12 if pinned else 0.14)
    cell = Rectangle(
        (x, y), 1, 1, facecolor=fill, edgecolor=GRID, linewidth=0.75,
        hatch="///" if pinned else None, zorder=1,
    )
    ax.add_patch(cell)
    ax.text(
        x + 0.5, y + 0.54, orientation, ha="center", va="center",
        fontsize=8.5, color=PIN if pinned else MUTED, zorder=4,
    )
    cx, cy = selected_corner(x, y, orientation)
    marker_color = DEFECT if changed else PIN if pinned else color
    ax.add_patch(
        Circle(
            (cx, cy), 0.073, facecolor=marker_color, edgecolor="white",
            linewidth=0.55, zorder=6,
        )
    )
    if changed:
        ax.add_patch(
            Rectangle(
                (x + 0.015, y + 0.015), 0.97, 0.97, fill=False,
                edgecolor=DEFECT, linewidth=2.05, zorder=7,
            )
        )


def draw_strip(ax, cells, colors, pinned_rows=(), changed_cell=None,
               linked=False):
    width, period = len(cells), len(cells[0])
    pins = set(pinned_rows)
    for row, entries in enumerate(cells):
        for col, orientation in enumerate(entries):
            draw_cell(
                ax, col, row, orientation, colors[row],
                pinned=row in pins, changed=(row, col) == changed_cell,
            )
    ax.add_patch(
        Rectangle((0, 0), period, width, fill=False,
                  edgecolor=INK, linewidth=1.1, zorder=5)
    )
    for col in range(period):
        ax.text(
            col + 0.5, -0.20, str(col + 1), ha="center", va="bottom",
            fontsize=8, color=MUTED,
        )
    for row in range(width):
        ax.text(
            -0.25, row + 0.5, str(row + 1), ha="right", va="center",
            fontsize=8, color=MUTED,
        )
    ax.text(-0.38, -0.20, "row", ha="right", va="bottom",
            fontsize=7.7, color=MUTED)

    # The paired arrows identify periodic repetition; they are not motions.
    ax.annotate(
        "", xy=(period - 0.08, -0.54), xytext=(0.08, -0.54),
        arrowprops=dict(arrowstyle="<->", color=MUTED, linewidth=0.8),
    )
    ax.text(
        period / 2, -0.66, f"horizontal period $L={period}$",
        ha="center", va="bottom", fontsize=8.8, color=MUTED,
    )

    node_x = period + 0.48
    if linked:
        ax.plot([node_x, node_x], [0.5, width - 0.5],
                color=colors[0], linewidth=2.0, zorder=3)
        ax.text(
            node_x + 0.22, 1.0, "$+1$", ha="left", va="center",
            fontsize=8.5, color=colors[0],
        )
    for row in range(width):
        pinned = row in pins
        color = PIN if pinned else colors[row]
        ax.add_patch(
            Circle(
                (node_x, row + 0.5), 0.115,
                facecolor="white" if pinned else tint(color, 0.2),
                edgecolor=color, linewidth=1.3, zorder=5,
            )
        )
        if pinned:
            ax.plot(
                [node_x - 0.065, node_x + 0.065],
                [row + 0.435, row + 0.565],
                color=PIN, linewidth=1.25, zorder=6,
            )
            ax.plot(
                [node_x - 0.065, node_x + 0.065],
                [row + 0.565, row + 0.435],
                color=PIN, linewidth=1.25, zorder=6,
            )
            label = rf"$\rho_{{{row + 1}}}=0$"
        elif linked:
            label = rf"$\rho_{{{row + 1}}}=\lambda$"
        else:
            label = rf"$\rho_{{{row + 1}}}=\lambda_{{{row + 1}}}$"
        ax.text(
            node_x + 0.22, row + 0.5, label,
            ha="left", va="center", fontsize=9.0, color=color,
        )
    return node_x


def setup_axis(ax):
    ax.set_xlim(-0.62, 8.62)
    ax.set_ylim(7.10, -0.95)
    ax.set_aspect("equal", adjustable="box")
    ax.axis("off")


def main():
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "mathtext.fontset": "dejavusans",
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "hatch.linewidth": 0.45,
        "savefig.facecolor": "white",
    })

    independent = [["NE", "NW"] * 3 for _ in range(6)]
    defect = [row.copy() for row in independent]
    defect[2][0] = "SE"
    four_corner = [
        ["SE", "SE", "SE", "SW"],
        ["NE", "NE", "NE", "NW"],
    ]
    unit_basis = [[int(j == k) for j in range(6)] for k in range(6)]
    dimensions = (
        validate(independent, unit_basis, 6),
        validate(defect, [v for k, v in enumerate(unit_basis) if k != 2], 5),
        validate(four_corner, [[1, 1]], 1),
    )

    fig = plt.figure(figsize=(15.8, 8.0), facecolor="white")
    fig.text(
        0.035, 0.946,
        "Strip compatibility: orientation diagrams",
        fontsize=20, fontweight="bold", color=INK, ha="left",
    )
    fig.text(
        0.035, 0.903,
        "Selected corners and exact row constraints — not deformed geometry",
        fontsize=11.5, color=MUTED, ha="left",
    )

    rects = [
        [0.030, 0.240, 0.310, 0.545],
        [0.355, 0.240, 0.310, 0.545],
        [0.680, 0.240, 0.300, 0.545],
    ]
    axes = [fig.add_axes(rect) for rect in rects]
    for ax in axes:
        setup_axis(ax)

    headers = [
        ("(a) Independent rows", "6 × 6 strip  ·  dimension 6"),
        ("(b) One orientation changed", "6 × 6 strip  ·  dimension 5"),
        ("(c) A four-corner vertex", "2 × 4 strip  ·  dimension 1"),
    ]
    for rect, (title, subtitle) in zip(rects, headers):
        fig.text(rect[0] + 0.008, 0.846, title, fontsize=13.2,
                 fontweight="bold", color=INK)
        fig.text(rect[0] + 0.008, 0.813, subtitle, fontsize=10.4,
                 color=MUTED)

    draw_strip(axes[0], independent, COLORS)
    draw_strip(axes[1], defect, COLORS, pinned_rows=(2,),
               changed_cell=(2, 0))
    draw_strip(axes[2], four_corner, [COLORS[0], COLORS[0]], linked=True)

    axes[0].text(
        0, 6.53, r"$\rho_1,\ldots,\rho_6$ are independent.",
        fontsize=9.7, color=INK, va="top",
    )
    axes[1].text(
        0, 6.53,
        r"Row 3, column 1: NE $\rightarrow$ SE; $\rho_3=0$.",
        fontsize=9.3, color=INK, va="top",
    )

    ax = axes[2]
    # For this particular pattern the four incidences occur at (x,y)=(3,1).
    ax.add_patch(
        Circle((3, 1), 0.31, fill=False, edgecolor=FOUR,
               linewidth=1.5, zorder=8)
    )
    ax.text(
        0, 2.40, "Both rows belong to one live component.",
        fontsize=9.4, color=INK, va="top",
    )
    ax.text(
        0, 3.14, "Magnified corner incidence",
        fontsize=9.8, fontweight="bold", color=INK, va="bottom",
    )
    origin_x, origin_y = 0.65, 3.58
    closeup = [["SE", "SW"], ["NE", "NW"]]
    for j in range(2):
        for i in range(2):
            draw_cell(ax, origin_x + i, origin_y + j,
                      closeup[j][i], COLORS[0])
    ax.add_patch(
        Circle(
            (origin_x + 1, origin_y + 1), 0.31, fill=False,
            edgecolor=FOUR, linewidth=1.4, zorder=8,
        )
    )
    ax.text(
        3.15, 3.92,
        "Four selected corners\nat one shared vertex",
        fontsize=9.5, color=FOUR, va="top", linespacing=1.5,
    )
    ax.text(
        3.15, 4.85,
        r"$-\rho_1+\rho_1=0$" "\n"
        r"$+\rho_2-\rho_2=0$",
        fontsize=10.2, color=INK, va="top", linespacing=1.6,
    )
    ax.text(
        0, 6.03,
        r"Here $a=b=0$: no added row constraint.",
        fontsize=9.7, color=INK, va="top",
    )
    ax.text(
        0, 6.53,
        r"Other vertices impose $\rho_2=\rho_1$.",
        fontsize=9.7, color=INK, va="top",
    )

    fig.add_artist(
        plt.Line2D([0.035, 0.965], [0.223, 0.223],
                   transform=fig.transFigure, color="#D4DCE4", lw=0.8)
    )
    fig.text(
        0.035, 0.186,
        "Reading the diagrams",
        fontsize=10.4, fontweight="bold", color=INK,
    )
    fig.text(
        0.035, 0.152,
        "A dot marks each cell’s selected corner (slightly inset for visibility). "
        "Letters give the orientation; colored fills identify independent live row components.",
        fontsize=9.4, color=MUTED,
    )
    fig.text(
        0.035, 0.121,
        "Hatching and × mark a pinned row. The red frame marks the single changed cell. "
        "The brown ring marks four incidences of one shared vertex.",
        fontsize=9.4, color=MUTED,
    )
    fig.text(
        0.035, 0.079,
        r"Full embedded-strip constraints: $\beta=0$ in both exterior CRS regions; "
        r"the upper CRS amplitude is fixed to zero. "
        r"$\beta_{i,j}=\tau(c_{i,j})\rho_j$, with "
        r"$\tau(\mathrm{NE})=\tau(\mathrm{SW})=+1$ and "
        r"$\tau(\mathrm{SE})=\tau(\mathrm{NW})=-1$.",
        fontsize=9.1, color=MUTED,
    )
    fig.text(
        0.035, 0.041,
        "Dimensions refer to the fixed-top angular mode space. "
        "Colors do not encode a chosen amplitude or a physical displacement field.",
        fontsize=9.1, color=MUTED,
    )

    stem = OUT / "strip-designs"
    fig.savefig(
        stem.with_suffix(".pdf"),
        metadata={
            "Title": "Strip compatibility: orientation diagrams",
            "Subject": "Exact row constraints; not deformed geometry",
            "Creator": "strip_figures.py / Matplotlib",
        },
    )
    fig.savefig(stem.with_suffix(".png"), dpi=220)
    plt.close(fig)
    print(
        "Verified reduced dimensions: "
        + ", ".join(map(str, dimensions))
        + "\nSaved strip-designs.pdf and strip-designs.png"
    )


if __name__ == "__main__":
    main()
