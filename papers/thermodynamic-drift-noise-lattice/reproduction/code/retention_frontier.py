"""Reproduce the monotone shooting frontier and a legal Bernstein approximation.

The theorem is proved in the manuscript. Floating-point output is a numerical
cross-check, not a rigorous enclosure or a replacement for the proof.
Run from any directory: python code/retention_frontier.py
"""
from __future__ import annotations

import json
from pathlib import Path
import platform

import numpy as np
import scipy
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.stats import binom
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]


class Envelope:
    def __init__(self, a: float, b: float):
        assert 0 < a < b
        self.a, self.b = a, b
        self.delta = np.log(b / a)
        self.L = (b - a) / self.delta
        self.I = a + b - 2 * self.L
        self.Fb, self.Gb = self.F(b), self.G(b)

    def F(self, x):
        return x * np.log(x / self.a) - x + self.a

    def G(self, x):
        return x * np.log(self.b / x) + x - self.a * (self.delta + 1)

    def shoot(self, h: float, cells: int):
        x = self.a
        points = [x]
        for _ in range(cells):
            target = self.F(x) + h
            if target > self.Fb:
                return None
            u = brentq(lambda z: self.F(z) - target, x, self.b,
                       xtol=1e-14, rtol=1e-14)
            target = self.G(u) + h
            if target > self.Gb:
                return None
            x = brentq(lambda z: self.G(z) - target, u, self.b,
                       xtol=1e-14, rtol=1e-14)
            points.extend([u, x])
        return points

    def frontier(self, r: int):
        assert r >= 2
        n = r - 1
        lo, hi = 0.0, self.I / n
        for _ in range(70):
            mid = (lo + hi) / 2
            if self.shoot(mid, n) is None:
                hi = mid
            else:
                lo = mid
        points = self.shoot(lo, n)
        # The last down-area has zero derivative at b, so near-endpoint
        # inversion is less accurate in position than it is in area.
        points[-1] = self.b
        h = lo
        areas = []
        for j in range(n):
            s, u, t = points[2*j:2*j+3]
            areas.extend([self.F(u)-self.F(s), self.G(t)-self.G(u)])
        assert self.I / r < h < self.I / n
        assert max(abs(v-h) for v in areas) < 3e-11 * max(1, self.I)
        return {"r": r, "H": float(h), "I_over_r": self.I/r,
                "I_over_r_minus_1": self.I/n,
                "scaled_ratio": n*h/self.I,
                "partition": list(map(float, points)),
                "max_equal_area_residual": float(max(abs(v-h) for v in areas))}


def smootherstep(x):
    z = np.clip((np.asarray(x)+1)/2, 0, 1)
    return z*z*z*(10+z*(-15+6*z))


def make_feedback(env, points, margin=0.015, width=0.015):
    """C2 compact transitions, already sufficient for the density proof."""
    aa, bb = env.a+margin, env.b-margin
    centers = points[1:-1]
    assert all(centers[j+1]-centers[j] > 2*width
               for j in range(len(centers)-1))

    def feedback(x):
        x = np.asarray(x)
        chi = np.ones_like(x, dtype=float)
        for j, center in enumerate(centers):
            chi += (-1 if j % 2 == 0 else 1) * smootherstep((x-center)/width)
        return bb * np.exp(-chi*np.log(bb/aa))
    return feedback


def bernstein_feedback(feedback, m, scale):
    values_u = np.arange(m+1, dtype=float)/m
    values_x = np.empty(m+1)
    values_x[:-1] = scale*values_u[:-1]/(1-values_u[:-1])
    values_x[-1] = 1e10
    values_k = feedback(values_x)
    indices = np.arange(m+1)

    def k(x):
        u = x/(scale+x)
        return float(np.sum(binom.pmf(indices, m, u)*values_k))
    return k, values_k


def roots_and_barriers(k, a, b):
    grid = np.linspace(a, b, 1601)
    vals = np.array([k(x)-x for x in grid])
    roots = []
    for j in range(len(grid)-1):
        if vals[j] == 0:
            roots.append(float(grid[j]))
        elif vals[j]*vals[j+1] < 0:
            roots.append(brentq(lambda x: k(x)-x, grid[j], grid[j+1], xtol=1e-13))
    barriers = []
    for j in range(0, len(roots)-2, 2):
        s, u, t = roots[j:j+3]
        barriers.extend([quad(lambda x: np.log(x/k(x)), s, u, epsabs=2e-12)[0],
                         quad(lambda x: np.log(k(x)/x), u, t, epsabs=2e-12)[0]])
    return roots, barriers


def main():
    out = {"method": "double-precision monotone shooting and Bernstein evaluation",
           "proof_status": "numerical cross-check only; not interval arithmetic",
           "python": platform.python_version(), "numpy": np.__version__,
           "scipy": scipy.__version__, "frontiers": [], "bernstein_example": {}}
    for a, b in [(1., 2.), (1., 4.), (1., 1.1)]:
        e = Envelope(a, b)
        data = [e.frontier(r) for r in [2, 3, 4, 8, 16, 32, 64]]
        assert abs(data[0]["H"]-e.F(e.L)) < 1e-12
        assert all(data[j]["H"] > data[j+1]["H"] for j in range(len(data)-1))
        out["frontiers"].append({"a": a, "b": b, "logarithmic_mean": e.L,
                                 "I": e.I, "rows": data})

    e = Envelope(1., 2.)
    exact = e.frontier(3)
    kstar = make_feedback(e, exact["partition"])
    sm_roots, sm_bars = roots_and_barriers(kstar, e.a, e.b)
    approx = []
    for m in [200, 800, 3200, 12800]:
        k, samples = bernstein_feedback(kstar, m, scale=1.4)
        roots, bars = roots_and_barriers(k, e.a, e.b)
        assert e.a < samples.min() < samples.max() < e.b
        assert min(bars) > 0
        approx.append({"m": m, "roots": roots, "barriers": bars,
                       "observed_root_count": len(roots),
                       "realizes_requested_three_states": len(roots) == 5,
                       "minimum_barrier": min(bars),
                       "fraction_of_three_state_supremum": min(bars)/exact["H"] if len(roots) == 5 else None,
                       "effective_channel_min": float(samples.min()),
                       "effective_channel_max": float(samples.max()),
                       "root_count_status": "grid and bracketing diagnostic, not a root-isolation proof"})
    assert approx[-1]["observed_root_count"] == 5
    out["bernstein_example"] = {"a": e.a, "b": e.b, "r": 3,
         "H_supremum": exact["H"], "limiting_partition": exact["partition"],
         "margin": 0.015, "transition_half_width": 0.015, "coordinate_scale": 1.4,
         "smooth_roots": sm_roots, "smooth_barriers": sm_bars,
         "coefficient_formula": "c_i=binom(m,i)*1.4^(m-i); alpha_i=c_i*kstar(1.4*i/(m-i)), endpoint kstar(infinity)=1.985",
         "approximants": approx}

    (ROOT/"results").mkdir(exist_ok=True)
    (ROOT/"figures").mkdir(exist_ok=True)
    (ROOT/"results"/"retention_frontier.json").write_text(json.dumps(out, indent=2)+"\n")
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 4.0), constrained_layout=True)
    for data in out["frontiers"]:
        rows = data["rows"]
        axes[0].plot([z["r"] for z in rows], [z["scaled_ratio"] for z in rows],
                     'o-', ms=4, label=f'a={data["a"]:g}, b={data["b"]:g}')
    axes[0].axhline(1, color='k', lw=0.9, ls='--')
    axes[0].set(xscale='log', xlabel='Number of stable states r',
                ylabel='(r − 1) Hᵣ / I', title='Exact frontier approaches I / (r − 1)', ylim=(0.65,1.015))
    axes[0].legend(frameon=False, fontsize=8)
    xx=np.linspace(e.a,e.b,900)
    axes[1].plot(xx, kstar(xx), color='#154360', lw=1.6, label='Smooth legal feedback')
    k,_=bernstein_feedback(kstar,12800,1.4)
    axes[1].plot(xx,[k(x) for x in xx], color='#be6b26', lw=1.5, label='Finite order m=12800')
    axes[1].plot(xx,xx,'--',color='gray',lw=1,label='K(x)=x')
    axes[1].set(xlabel='Concentration x',ylabel='Effective feedback K(x)',
                title='Three stable states in the fixed window [1,2]')
    axes[1].legend(frameon=False,fontsize=8)
    fig.savefig(ROOT/"figures"/"capacity_retention.svg")
    fig.savefig(ROOT/"figures"/"capacity_retention.png", dpi=170)
    plt.close(fig)
    print(json.dumps({"status":"passed", "frontier_cases":21,
          "three_state_H":exact["H"], "bernstein_minima":[d["minimum_barrier"] for d in approx],
          "output":"results/retention_frontier.json"}))


if __name__ == "__main__":
    main()
