"""Independent finite-instance diagnostics for the kinetic sensitivity theorem.

Exact star identities use SymPy. Random-path checks compare analytic derivatives
against independent finite differences of eigenvectors. Samples are diagnostics,
not proofs of the general results. Run from any working directory.
"""
from pathlib import Path
import json
import numpy as np
import sympy as sp

BASE = Path(__file__).resolve().parents[1]


def matrix(pi, edges, c):
    b = []
    for i, j in edges:
        v = np.zeros(len(pi))
        v[i], v[j] = 1 / np.sqrt(pi[i]), -1 / np.sqrt(pi[j])
        b.append(v)
    b = np.array(b)
    return (b.T * c) @ b, b


def run():
    A = sp.Matrix([[4, -1, -1, -2], [-1, 1, 0, 0],
                   [-1, 0, 1, 0], [-2, 0, 0, 2]])
    x = sp.symbols('x')
    u = sp.Matrix([1, 1, 1, -3])
    w = u / 2
    y = (A - sp.eye(4)) * w
    h = sp.Matrix([0, 1, -1, 0])
    exact = {
        'star_characteristic': sp.factor(A.charpoly(x).as_expr())
            == x * (x - 1) * (x*x - 7*x + 8),
        'strong_orthogonality': (h.T * y)[0] == 0,
        'normalization': sum(y) == 0,
        'resolvent_vector': y == sp.Matrix([sp.Rational(7, 2),
             sp.Rational(-1, 2), sp.Rational(-1, 2), sp.Rational(-5, 2)]),
        'all_edge_products_zero': all(
            (h[i]-h[j])*(u[i]-u[j]) == 0 for i,j in [(0,1),(0,2),(0,3)]),
        'simple_gap': (7-sp.sqrt(17))/2 > 1,
    }
    exact = {k: bool(v) for k, v in exact.items()}
    rng = np.random.default_rng(20261129)
    samples = []
    eps = 1e-6
    for n in range(3, 10):
        for _ in range(30):
            pi = rng.uniform(.5, 2, n); pi /= pi.sum()
            c = rng.uniform(.25, 2, n-1)
            edges = [(i, i+1) for i in range(n-1)]
            S, b = matrix(pi, edges, c)
            ev, V = np.linalg.eigh(S)
            h = V[:, 1]
            if (h / np.sqrt(pi))[-1] < (h / np.sqrt(pi))[0]:
                h = -h
            yy = rng.normal(size=n)
            yy -= np.sqrt(pi) * np.dot(np.sqrt(pi), yy)
            yy -= h * np.dot(h, yy)
            yy /= np.linalg.norm(yy)
            coeff = V[:, 2:].T @ yy
            w = V[:, 2:] @ (coeff / (ev[2:] - ev[1]))
            analytic = -c * (b @ h) * (b @ w)
            numeric = []
            for e in range(n-1):
                vals = []
                for sign in [1, -1]:
                    cc = c.copy(); cc[e] *= 1 + sign*eps
                    SS, _ = matrix(pi, edges, cc)
                    _, VV = np.linalg.eigh(SS)
                    hh = VV[:, 1]
                    if hh @ h < 0: hh = -hh
                    vals.append(hh @ yy)
                numeric.append((vals[0]-vals[1])/(2*eps))
            kappa = np.abs(analytic).sum()
            exact_floor = 4*ev[1]*pi[0]*pi[-1]/(ev[-1]-ev[1])
            box_floor = 8*c.min()*pi[0]*pi[-1]*pi.min()/((n-1)**2*c.max())
            err = float(np.max(np.abs(analytic-np.array(numeric))))
            samples.append({'n':n, 'derivative_absolute_error':err,
                            'kappa':float(kappa),'spectral_floor':float(exact_floor),
                            'box_floor':float(box_floor),
                            'scaling_derivative':float(analytic.sum()),
                            'all_pass':bool(err<2e-7 and kappa+1e-10>=exact_floor
                                and exact_floor+1e-10>=box_floor
                                and abs(analytic.sum())<1e-9)})
    report = {
        'arithmetic_scope':'symbolic exact star plus floating point random diagnostics',
        'general_theorems_proved_by_sampling':False,
        'seed':20261129, 'exact_checks':exact,
        'random_path_samples':len(samples),
        'all_samples_pass':all(s['all_pass'] for s in samples),
        'max_finite_difference_absolute_error':max(s['derivative_absolute_error'] for s in samples),
        'minimum_kappa_to_spectral_floor':min(s['kappa']/s['spectral_floor'] for s in samples),
        'samples':samples,
    }
    dest=BASE/'results'/'sensitivity_checks.json'
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='samples'},indent=2))
    if not all(exact.values()) or not report['all_samples_pass']:
        raise SystemExit(1)


if __name__=='__main__':
    run()
