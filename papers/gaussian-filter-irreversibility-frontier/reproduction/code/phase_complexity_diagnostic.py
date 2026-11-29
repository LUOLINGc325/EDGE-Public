"""Finite diagnostics for phase_complexity.md; not proof of the general theorems."""
import itertools
import json
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.optimize import root


def construction(n, edges):
    d = n + len(edges)
    q = sp.zeros(d)
    for k, (u, v) in enumerate(edges):
        b = sp.zeros(d, 1)
        for j in (u, v, n + k):
            b[j] = 1
        q += b * b.T
    a = sp.zeros(d)
    for i in range(d):
        for j in range(i + 1, d):
            if q[i, j]:
                a[i, j], a[j, i] = sp.I, -sp.I
    return q, a


def colouring(n, edges):
    for c in itertools.product(range(3), repeat=n - 1):
        candidate = (0,) + c
        if all(candidate[u] != candidate[v] for u, v in edges):
            return candidate
    return None


def exact_checks():
    cases = {
        "edge": (2, [(0, 1)]),
        "triangle": (3, [(0, 1), (1, 2), (0, 2)]),
        "five_cycle": (5, [(i, (i + 1) % 5) for i in range(5)]),
        "diamond": (4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]),
        "K4": (4, list(itertools.combinations(range(4), 2))),
    }
    reports = []
    zeta = (-1 + sp.sqrt(3) * sp.I) / 2
    for name, (n, edges) in cases.items():
        q, a = construction(n, edges)
        d = q.rows
        diagq = sp.diag(*q.diagonal())
        aa = a * a
        leading = sp.diag(*aa.diagonal()) - a.multiply_elementwise(a)
        assert a == a.conjugate().T
        assert q.trace() == 3 * len(edges)
        assert leading == q + diagq
        assert all(x in (0, 1) for i in range(d) for j in range(i + 1, d) for x in [q[i, j]])
        row_bound = max(sum(abs(a[i, j]) for j in range(d)) for i in range(d))
        assert row_bound <= 8
        col = colouring(n, edges)
        if col is not None:
            colours = list(col)
            for u, v in edges:
                colours.append(next(k for k in range(3) if k != col[u] and k != col[v]))
            z = sp.Matrix([sp.expand(zeta**k) for k in colours])
            assert sp.simplify((z.conjugate().T * q * z)[0]) == 0
        remainder_bounds = []
        for t in (sp.Rational(1, 100), sp.Rational(-1, 100)):
            c = sp.eye(d) + t * a
            inverse = c.inv()
            m = c.multiply_elementwise(inverse)
            rem = m - sp.eye(d) - t*t*leading
            # |Re x|+|Im x| is an exact rational upper bound on |x|.
            row_l1 = max(sum(abs(sp.re(rem[i,j])) + abs(sp.im(rem[i,j])) for j in range(d)) for i in range(d))
            # The analytical lemma bounds the actual row sum; for this finite
            # diagnostic the stronger L1-component bound happens to fit too.
            theorem_bound = 2 * abs(t)**3 * row_bound**3 / (1 - abs(t)*row_bound)
            assert row_l1 <= theorem_bound
            assert m == m.conjugate().T
            assert c.det() > 0
            remainder_bounds.append({
                "t": str(t), "exact_rational_component_row_bound": str(row_l1),
                "theorem_operator_bound": str(theorem_bound),
            })
        rho = sp.Rational(1, 1000)
        eps = rho / (2**20*d*n*n)
        b = eps*eps / (1024*n*n)
        assert 1024*d*eps**3 <= b
        assert 8*eps < rho
        assert rho*rho/(2**51*d**8) <= b/2
        reports.append({"name": name, "n": n, "m": len(edges), "d": d,
                        "three_colourable_exact_enumeration": col is not None,
                        "remainder_diagnostics": remainder_bounds,
                        "hardness_epsilon": str(eps), "promise_half_gap_b": str(b)})
    return reports


def analytic_branch_diagnostics():
    rng = np.random.default_rng(71931)
    reports = []
    for d in (3, 4, 6):
        edges = [(i, j) for i in range(d) for j in range(i+1, d)
                 if (i+j) % 3 != 0]
        q = np.zeros((d,d), dtype=complex)
        for i,j in edges:
            q[i,j] = rng.uniform(.2, 1.0) + 1j*rng.uniform(-1, 1)
            q[j,i] = q[i,j].conjugate()
        initial = np.array([np.sqrt(-q[i,j]+0j) for i,j in edges])
        def unpack(x):
            a = np.zeros((d,d), dtype=complex)
            for k,(i,j) in enumerate(edges):
                a[i,j] = x[2*k] + 1j*x[2*k+1]
                a[j,i] = a[i,j].conjugate()
            return a
        x0 = np.ravel(np.column_stack((initial.real, initial.imag)))
        for t in (.01, -.01):
            def fun(x):
                c = np.eye(d) + t*unpack(x)
                mc = c*np.linalg.inv(c)
                residual = np.array([mc[i,j]/(t*t)-q[i,j] for i,j in edges])
                return np.ravel(np.column_stack((residual.real, residual.imag)))
            solved = root(fun, x0, tol=1e-11)
            residual = float(np.max(np.abs(fun(solved.x))))
            c = np.eye(d) + t*unpack(solved.x)
            assert residual < 1e-8
            assert np.linalg.eigvalsh(c).min() > .8
            reports.append({"d": d,"t": t,"active_edges":len(edges),
                            "scaled_offdiagonal_residual":residual,
                            "minimum_eigenvalue":float(np.linalg.eigvalsh(c).min()),
                            "root_solver_success":bool(solved.success)})
    return reports


if __name__ == "__main__":
    output = Path(__file__).with_name("phase_complexity_diagnostic.json")
    result = {
        "status": "finite_diagnostics_passed",
        "scope": "Exact rational finite matrices and numerical local branches only; no global theorem or NP-hardness is inferred from these diagnostics.",
        "exact_cases": exact_checks(),
        "analytic_branch_numerics": analytic_branch_diagnostics(),
    }
    output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"output":str(output), "exact_cases":len(result["exact_cases"]),
                      "numerical_branch_cases":len(result["analytic_branch_numerics"]),"status":result["status"]}))
