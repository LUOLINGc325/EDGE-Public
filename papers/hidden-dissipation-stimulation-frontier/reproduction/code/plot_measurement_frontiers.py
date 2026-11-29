#!/usr/bin/env python3
"""Create three scientific figures from the actual diagnostic result file.

These are floating-point evaluations of analytic formulas. They are not
interval-certified plots or numerical estimates of the full minimax function.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


BASE=Path(__file__).resolve().parents[1]
SOURCE=BASE/"results"/"measurement_checks.json"
DEST=BASE/"figures"
BLUE="#1f5a85"
ORANGE="#be5d26"
INK="#202a35"


def style():
    plt.rcParams.update({
        "font.family":"DejaVu Sans",
        "font.size":9,
        "axes.titlesize":10,
        "axes.labelsize":9,
        "xtick.labelsize":8,
        "ytick.labelsize":8,
        "legend.fontsize":8,
        "axes.spines.top":False,
        "axes.spines.right":False,
        "axes.edgecolor":"#57606b",
        "axes.labelcolor":INK,
        "text.color":INK,
        "xtick.color":INK,
        "ytick.color":INK,
        "mathtext.fontset":"stix",
        "pdf.fonttype":42,
        "ps.fonttype":42,
        "savefig.facecolor":"white",
        "figure.facecolor":"white",
    })


def finish(fig,name,caption,manifest):
    for ax in fig.axes:
        ax.grid(axis="y",alpha=0.16,linewidth=0.6)
        ax.set_axisbelow(True)
    fig.tight_layout(pad=1.3)
    paths=[]
    for suffix in ("pdf","png"):
        path=DEST/f"{name}.{suffix}"
        fig.savefig(path,dpi=220,bbox_inches="tight")
        paths.append({"path":str(path.relative_to(BASE)),
                      "bytes":path.stat().st_size,
                      "sha256":hashlib.sha256(path.read_bytes()).hexdigest()})
    manifest.append({"name":name,"caption":caption,"files":paths})
    plt.close(fig)


def main():
    data=json.loads(SOURCE.read_text())
    if data["summary"]["failed"]:
        raise RuntimeError("Resolve reported numerical diagnostic failures before plotting")
    DEST.mkdir(parents=True,exist_ok=True)
    style()
    manifest=[]

    startup=data["startup_crossover"]
    curve=startup["continuous_curve"]
    fig,ax=plt.subplots(figsize=(6.5,3.65))
    ax.semilogx([r["a"] for r in curve],[r["normalized_cost"] for r in curve],
                color=INK,lw=1.8,label="Characteristic-root formula")
    points=[r for r in startup["kernel_comparisons"] if r["a"]>0]
    bi=startup["beta_infinity"]
    ax.scatter([r["a"] for r in points],
               [1/(r["kernel_norm"]**2*bi**4) for r in points],
               s=24,facecolors="white",edgecolors=BLUE,lw=1.1,zorder=4,
               label="Positive-kernel matrix (384 points)")
    ax.axhline(1,color=BLUE,lw=0.8,ls="--")
    ax.axhline(startup["cost_ratio"],color=ORANGE,lw=0.8,ls="--")
    ax.text(1.6e-5,2.57,"Unknown-offset endpoint: 2.530685",fontsize=8,color=ORANGE)
    ax.text(1.5e2,1.06,"Ordinary double-integration endpoint",fontsize=7.5,color=BLUE,ha="center")
    ax.set(xlabel=r"Startup ratio $a=2\eta\lambda/T$",
           ylabel=r"Leading stimulation-cost coefficient $\beta_a^4/\beta_\infty^4$",
           title="Initial-state uncertainty changes the short-window cost",
           ylim=(0.94,2.72),xlim=(1e-5,1e5))
    ax.legend(loc="center right",frameon=False)
    finish(fig,"startup_constant",
           "No-initial-readout detector-limited startup crossover. The curve is the smallest-root formula for beta_a; open circles are independent positive-kernel matrix norms. Endpoint ratio is 2.5306847021. Finite floating-point diagnostics, not interval-certified values.",manifest)

    seq=data["fast_initialization"]["legal_factor_four_sequence"]
    fig,axes=plt.subplots(1,2,figsize=(8.0,3.4))
    chosen=[r for r in seq if r["t"]>=1e-6]
    axes[0].plot([-np.log10(r["t"]) for r in chosen],
                 [r["asymptotic_coefficient_ratio"] for r in chosen],
                 "o-",color=BLUE,lw=1.6,ms=4)
    axes[0].axhline(4,color=ORANGE,lw=1.0,ls="--",label="Sharp limiting factor 4")
    axes[0].set(xlabel=r"$\log_{10}(1/t)$",ylabel="Startup / initialized coefficient",
                title="A feasible sequence approaches the factor four",ylim=(2.6,4.08))
    axes[0].legend(loc="lower right",frameon=False)
    axes[0].text(1.12,2.72,r"$T=G=1,\;\lambda=t^3,\;\eta=t^{-1},\;s=t$",fontsize=8)
    axes[1].plot([np.log10(r["X"]) for r in seq], [r["a_B"] for r in seq],
                 "s-",color=ORANGE,lw=1.6,ms=3.5)
    axes[1].axhline(1,color=INK,lw=0.8,ls="--")
    axes[1].set(xlabel=r"$\log_{10} X$, where $X=sT/q_*$",
                ylabel=r"Explicit signal factor $a_B(X)$",
                title="The finite uniform guarantee converges",ylim=(0,1.04))
    finish(fig,"fast_initialization",
           "Left: ratio of the two asymptotic sensor coefficients along a strictly feasible joint sequence; it is not a numerical evaluation of finite-parameter minimax budgets. Right: the explicit Eq. (13.1) uniform signal factor, optimized over its cutoff B; finite budget brackets are F <= E <= F/a_B^2. The true budget ratio tends to four as X tends to infinity.",manifest)

    entropy=[r for r in data["resource_exponents"]["entropy_quartic"] if -np.log10(r["s"])>=6]
    duration=data["resource_exponents"]["duration_quartic"]
    fig,axes=plt.subplots(1,2,figsize=(8.0,3.5))
    xx=np.array([-np.log10(r["s"]) for r in entropy])
    lo=np.array([r["normalized_lower_formula"] for r in entropy])
    hi=np.array([r["normalized_upper_formula"] for r in entropy])
    axes[0].fill_between(xx,lo,hi,color=BLUE,alpha=.09)
    axes[0].plot(xx,lo,"o-",color=BLUE,lw=1.5,ms=3,label="Lower formula")
    axes[0].plot(xx,hi,"s-",color=ORANGE,lw=1.5,ms=3,label="Upper formula")
    axes[0].axhline(2/25,color=INK,lw=.8,ls="--",label=r"Limit $2/25$")
    axes[0].set(xlabel=r"$\log_{10}(1/s)$",
                ylabel=r"$s^4\mathcal{E}/[G^2\eta(\kappa^2+k_w^2)z_\varepsilon^2]$",
                title="Quartic entropy-threshold law")
    axes[0].legend(frameon=False,loc="upper right")
    xx=np.array([-np.log10(r["T"]) for r in duration])
    lo=np.array([r["normalized_lower_formula"] for r in duration])
    hi=np.array([r["normalized_upper_formula"] for r in duration])
    axes[1].fill_between(xx,lo,hi,color=BLUE,alpha=.09)
    axes[1].plot(xx,lo,"o-",color=BLUE,lw=1.5,ms=3,label="Lower formula")
    axes[1].plot(xx,hi,"s-",color=ORANGE,lw=1.5,ms=3,label="Upper formula")
    axes[1].axhline(1,color=INK,lw=.8,ls="--",label="Limit 1")
    axes[1].set(xlabel=r"$\log_{10}(1/T)$",
                ylabel=r"$s^2T^4\mathcal{E}/[8\eta z_\varepsilon^2\beta_\infty^4]$",
                title="Quartic short-duration law")
    axes[1].legend(frameon=False,loc="upper right")
    finish(fig,"resource_scaling",
           "Floating-point evaluations of the proved lower and upper formulas in two asymptotic regimes, with no initial-state reading. Left fixes lambda=G=T=1 and eta=0.2. Right fixes lambda=G=1, s=0.1 and eta=0.2, using an 18-function Legendre-Ritz approximation for the short operator norm. Bands show evaluated formulas, not interval-certified numerical brackets or fitted exponents.",manifest)

    record={"kind":"scientific_figures_from_finite_diagnostics",
            "source":str(SOURCE.relative_to(BASE)),
            "source_sha256":hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
            "plot_script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "matplotlib":matplotlib.__version__,"figures":manifest,
            "scientific_boundary":"No general proof, interval certification, or external review is supplied by these plots."}
    path=DEST/"FIGURE_CAPTIONS.json"
    path.write_text(json.dumps(record,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps({"figures":len(manifest),"manifest":str(path),
                      "files":[x["path"] for m in manifest for x in m["files"]]}))


if __name__=="__main__":
    main()
