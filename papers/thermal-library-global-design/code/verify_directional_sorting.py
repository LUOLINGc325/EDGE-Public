"""Independent numerical diagnostics for Q1; not a proof of universal claims.

The raw Fourier equations are solved using exact exponential primitives and
scalar root finding, not the rearrangement inequality under examination.
"""
from __future__ import annotations
import itertools
import json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq


def primitive(t, slope, scale):
    # Positive constant extension outside [0,1], matching the manuscript.
    if t < 0:
        return scale*t
    core = scale*np.expm1(slope*min(t, 1))/slope if slope else scale*min(t, 1)
    if t > 1:
        core += scale*np.exp(slope)*(t-1)
    return core


def inverse(z, slope, scale):
    total = primitive(1, slope, scale)
    if z < 0:
        return z/scale
    if z > total:
        return 1+(z-total)/(scale*np.exp(slope))
    return np.log1p(slope*z/scale)/slope if slope else z/scale


def endpoint(q, layers, slopes, scales):
    t = 1.0
    for idx, length in layers:
        t = inverse(primitive(t, slopes[idx], scales[idx])-q*length,
                    slopes[idx], scales[idx])
    return t


def current(layers, slopes, scales):
    high = max(scales[i]*np.exp(max(slopes[i], 0)) for i in range(len(slopes)))
    return brentq(lambda q: endpoint(q, layers, slopes, scales), 0, 2*high,
                  xtol=1e-13, rtol=1e-13)


def run():
    rng = np.random.default_rng(20261129)
    groups = []
    total = 0
    for n in (2, 3, 4, 5):
        for repeat in range(4):
            slopes = np.sort(rng.uniform(-2.5, 2.5, n))[::-1]
            scales = np.exp(rng.uniform(-1, 1, n))
            quotas = rng.dirichlet(np.ones(n))
            sorted_layers = [(i, float(quotas[i])) for i in range(n)]
            jf = current(sorted_layers, slopes, scales)
            jr = current(sorted_layers[::-1], slopes, scales)
            count = 0
            min_forward_margin = float('inf')
            min_reverse_margin = float('inf')
            for order in itertools.permutations(range(n)):
                layers = [(i, float(quotas[i])) for i in order]
                f = current(layers, slopes, scales)
                r = current(layers[::-1], slopes, scales)
                assert f <= jf+2e-10
                assert r >= jr-2e-10
                assert max(f/r, r/f) <= jf/jr+2e-9
                min_forward_margin = min(min_forward_margin, jf-f)
                min_reverse_margin = min(min_reverse_margin, r-jr)
                count += 1
            # Fragment each quota and shuffle to test genuine multilayer words.
            for _ in range(16):
                layers = [(i, float(quotas[i]/3)) for i in range(n) for _ in range(3)]
                rng.shuffle(layers)
                f = current(layers, slopes, scales)
                r = current(layers[::-1], slopes, scales)
                assert f <= jf+2e-10 and r >= jr-2e-10
                assert max(f/r, r/f) <= jf/jr+2e-9
                count += 1
            groups.append({'materials':n, 'repeat':repeat, 'architectures':count,
                           'forward_optimum':jf,'reverse_optimum':jr,
                           'sorted_ratio':jf/jr,
                           'min_forward_margin':min_forward_margin,
                           'min_reverse_margin':min_reverse_margin})
            total += count
    # This script does not claim that ordering by a single sampled slope works.
    return {'kind':'finite_floating_point_diagnostic_not_universal_proof',
            'seed':20261129,'groups':groups,'architecture_comparisons':total,
            'directional_and_ratio_assertions':3*total,'passed':True,
            'tolerance_current':2e-10,'tolerance_ratio':2e-9}


if __name__ == '__main__':
    out=Path(__file__).resolve().parents[1]/'results'/'sorting_diagnostic.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    result=run()
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='groups'}))
