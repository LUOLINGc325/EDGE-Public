#!/usr/bin/env python3
"""Quadrature checks and scientific figures; no simulation data are inferred."""
from pathlib import Path
import json
import math
import platform
import numpy as np
import scipy
from scipy.integrate import quad
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]


def integrals(q, lower=0.0):
    I, eI = quad(lambda z: 1.0/(1+q(z)**2), lower, 1,
                 epsabs=2e-12, epsrel=2e-12, limit=300)
    J, eJ = quad(lambda z: q(z)/(1+q(z)**2), lower, 1,
                 epsabs=2e-12, epsrel=2e-12, limit=300)
    return I, J, max(eI, eJ)


def smooth_plateau(z, eps=0.125):
    # Stable evaluation of [h(z+eps)-h(eps-z)]/[h(z+eps)+h(eps-z)].
    if z >= eps:
        return 1.0
    if z <= -eps:
        return -1.0
    return math.tanh(0.5*(1/(eps-z)-1/(eps+z)))


def run():
    linear = []
    for A in [0.0, 0.1, 0.5, 1.0, 2.0, 5.0]:
        I, J, err = integrals(lambda z: A*z)
        Ie = math.atan(A)/A if A else 1.0
        Je = math.log1p(A*A)/(2*A) if A else 0.0
        assert max(abs(I-Ie), abs(J-Je)) < 2e-11
        ratio = 1+(J/I)**2
        assert ratio <= 1+A*A+1e-10
        assert (ratio > 1) == (A > 0)
        linear.append({"A": A, "I": I, "J": J, "ratio": ratio,
                       "quadrature_error_estimate": err,
                       "analytic_max_abs_error": max(abs(I-Ie), abs(J-Je))})

    saturation = []
    for eps in [0.5, 0.2, 0.1, 0.05, 0.02, 0.01]:
        I, J, err = integrals(lambda z: math.tanh(z/eps))
        ratio = 1+(J/I)**2
        assert 1 < ratio < 2
        saturation.append({"epsilon": eps, "ratio_A1": ratio,
                           "gap_to_sharp_bound": 2-ratio,
                           "quadrature_error_estimate": err})
    # Convergence is proved by dominated convergence in the manuscript;
    # these finite observations do not establish its rate or monotonicity.
    assert saturation[-1]["gap_to_sharp_bound"] < saturation[0]["gap_to_sharp_bound"]

    delta = 0.25
    I, J, err = integrals(smooth_plateau)
    Ia, Ja, erra = integrals(smooth_plateau, delta)
    before = 2/I
    after = 2*Ia/(Ia*Ia+Ja*Ja)
    saving = 1-after/before
    assert abs(after-8/3) < 1e-11
    assert before >= 32/9 and saving >= 1/4
    lipschitz = {"before": 64/(14+math.pi), "after": 8/3,
                 "saving": (10-math.pi)/24}
    assert lipschitz["saving"] > 2/7
    smooth = {"A": 1, "delta": delta, "epsilon": 0.125,
              "before": before, "after": after, "saving": saving,
              "proved_saving_lower_bound": 0.25,
              "quadrature_error_estimate": max(err, erra)}

    results = {"schema": "odd-obstacle-quadrature-checks-v1", "status": "PASS",
               "method": "scipy.integrate.quad, double precision",
               "scope": "analytic one-dimensional profiles; not experimental or CFD data",
               "environment": {"python": platform.python_version(),
                               "numpy": np.__version__, "scipy": scipy.__version__,
                               "matplotlib": matplotlib.__version__},
               "linear_profiles": linear, "tanh_approximation": saturation,
               "smooth_positive_thickness": smooth,
               "lipschitz_positive_thickness": lipschitz}
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results" / "numeric_checks.json").write_text(json.dumps(results, indent=2)+"\n")

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "figure.dpi": 150, "savefig.dpi": 180,
                         "axes.labelcolor": "#22303c", "text.color": "#22303c"})
    blue, orange, gray = "#176b91", "#bd5b20", "#697784"
    figs = ROOT / "figures"
    figs.mkdir(exist_ok=True)
    fig, ax = plt.subplots(1, 2, figsize=(9.0, 3.5), constrained_layout=True)
    z = np.linspace(-1, 1, 501)
    ax[0].plot(z, z, color=blue, linewidth=2.3, label=r"$U_x$ (both experiments)")
    ax[0].plot(z, 1-np.abs(z), color=orange, linewidth=2.3, label=r"$U_y$ before")
    ax[0].plot(z, np.zeros_like(z), color=gray, linewidth=1.7, linestyle="--", label=r"$U_y$ after")
    ax[0].axvline(0, color=gray, linewidth=1, alpha=.45)
    ax[0].set(xlabel=r"Height $z$", ylabel="Velocity", title="A. Exact sharp example, A = 1")
    ax[0].legend(frameon=False, fontsize=8, loc="upper left")
    ax[0].grid(alpha=.16)
    As = np.linspace(0, 3, 301)
    ax[1].plot(As, As**2/(1+As**2), color=blue, linewidth=2.3, label="Sharp all-constraint bound")
    Js_over_I = np.divide(np.log1p(As**2), 2*np.arctan(As), out=np.zeros_like(As), where=As!=0)
    ax[1].plot(As, Js_over_I**2/(1+Js_over_I**2), color=orange, linewidth=2.1, label=r"Smooth profile $q(z)=Az$")
    ax[1].set(xlabel=r"Relative odd-viscosity bound $A$", ylabel="Relative wall-power saving",
              title="B. Exact theory, two moving walls", ylim=(0, 1))
    ax[1].legend(frameon=False, fontsize=8, loc="lower right")
    ax[1].grid(alpha=.16)
    fig.savefig(figs / "sharp_bound.png")
    fig.savefig(figs / "sharp_bound.pdf", metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7.5, 3.0), constrained_layout=True)
    zs = np.linspace(-1, 1, 1001)
    qs = np.array([smooth_plateau(float(x)) for x in zs])
    ax.axvspan(-.25, .25, color="#dce5e9", label=r"Inserted stationary solid: $|z|\leq 1/4$")
    ax.plot(zs, qs, color=blue, linewidth=2.3, label=r"Smooth $q_\infty(z)$ before insertion")
    ax.axvline(-.125, color=gray, linewidth=.9, linestyle=":")
    ax.axvline(.125, color=gray, linewidth=.9, linestyle=":")
    ax.set(xlabel=r"Height $z$", ylabel=r"Ratio $q(z)$", ylim=(-1.2, 1.7),
           title="A finite solid removes the smooth transition region")
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    ax.grid(alpha=.16)
    fig.savefig(figs / "smooth_obstacle.png")
    fig.savefig(figs / "smooth_obstacle.pdf", metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)

    def gmax(p, A):
        A = np.asarray(A)
        if p <= .5:
            return p*(1+A*A)
        return np.where((2*p-1)*A*A <= 1,
                        p*(1+A*A)/(1+(2*p-1)**2*A*A), 1+(1-p)*A*A)

    fig, ax = plt.subplots(1, 2, figsize=(9.0, 3.5), constrained_layout=True)
    aa = np.linspace(0, 3, 500)
    for pp, color in zip([.25, .5, .8, .95], [gray, "#568d70", blue, orange]):
        ax[0].plot(aa, gmax(pp, aa), color=color, linewidth=2, label=f"p = {pp:g}")
    ax[0].axhline(1, color="#323b43", linestyle=":", linewidth=1.2)
    ax[0].set(xlabel=r"Odd-viscosity bound $A$", ylabel=r"Maximum gain $G_{\max}$",
              title="A. Best admissible profile at a fixed position")
    ax[0].legend(frameon=False, fontsize=8, ncol=2)
    ax[0].grid(alpha=.16)
    ps = np.linspace(.1, .99, 500)
    threshold = np.empty_like(ps)
    mask = ps <= .5
    threshold[mask] = np.sqrt((1-ps[mask])/ps[mask])
    threshold[~mask] = 1/np.sqrt(4*ps[~mask]-1)
    ax[1].fill_between(ps, threshold, 3.5, color="#dcebf0", label="Strict reduction possible")
    ax[1].plot(ps, threshold, color=blue, linewidth=2.2, label="Reduction threshold")
    ps2 = np.linspace(.501, .99, 300)
    ax[1].plot(ps2, 1/np.sqrt(2*ps2-1), color=orange, linewidth=1.8,
               linestyle="--", label="Unequal-layer branch begins")
    ax[1].axhline(1/math.sqrt(3), color=gray, linestyle=":", linewidth=1)
    ax[1].set(xlabel=r"Retained fluid fraction $p$", ylabel=r"Odd-viscosity bound $A$",
              title="B. Single moving wall: exact phase boundary", xlim=(.1, .99), ylim=(0, 3.2))
    ax[1].legend(frameon=False, fontsize=8, loc="upper right")
    ax[1].grid(alpha=.16)
    fig.savefig(figs / "fixed_position.png")
    fig.savefig(figs / "fixed_position.pdf", metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    print("PASS: quadrature/analytic checks; smooth positive-thickness saving = "
          f"{saving:.12f}; figures generated")


if __name__ == "__main__":
    run()
