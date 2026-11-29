#!/usr/bin/env python3
"""New independent reconstruction of finite Kron/RL checks.

This is NOT a byte recovery of the lost verify.py.  Exact checks use only the
Python standard library, Fraction-valued complex pairs, direct nodal assembly,
Gaussian elimination, and separately implemented continuant recurrences.
NumPy is used only for explicitly labelled binary64 diagnostics.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path
import platform
import random
import sys
import time

EXPECTED_PAPER_SHA = "c3212b7130371d799233c30ec46e1c21c6ce0dc2ef35d768c1396df919fc3cff"
EXACT_GRAPH_SEED = 202611280731
NUMERIC_GRAPH_SEED = 202611280732
TWOPORT_SEED = 202611280733


@dataclass(frozen=True)
class QC:
    re: F = F(0)
    im: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, "re", F(self.re))
        object.__setattr__(self, "im", F(self.im))

    @staticmethod
    def coerce(x):
        if isinstance(x, QC):
            return x
        if isinstance(x, (int, F)):
            return QC(x)
        raise TypeError(f"Exact arithmetic refuses {type(x).__name__}")

    def __add__(self, other):
        z = QC.coerce(other)
        return QC(self.re + z.re, self.im + z.im)

    __radd__ = __add__

    def __neg__(self):
        return QC(-self.re, -self.im)

    def __sub__(self, other):
        return self + (-QC.coerce(other))

    def __rsub__(self, other):
        return QC.coerce(other) - self

    def __mul__(self, other):
        z = QC.coerce(other)
        return QC(self.re*z.re - self.im*z.im, self.re*z.im + self.im*z.re)

    __rmul__ = __mul__

    def __truediv__(self, other):
        z = QC.coerce(other)
        d = z.re*z.re + z.im*z.im
        if d == 0:
            raise ZeroDivisionError("exact complex zero denominator")
        return QC((self.re*z.re + self.im*z.im)/d,
                  (self.im*z.re - self.re*z.im)/d)

    def __rtruediv__(self, other):
        return QC.coerce(other) / self

    def __pow__(self, n):
        if not isinstance(n, int) or n < 0:
            raise ValueError("only nonnegative integer powers are used")
        out, base = QC(1), self
        while n:
            if n & 1:
                out = out * base
            base = base * base
            n >>= 1
        return out

    def is_zero(self):
        return self.re == 0 and self.im == 0

    def data(self):
        return {"re": str(self.re), "im": str(self.im)}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def graph(name, n, boundary, edges):
    """Fields are actual graph/R/L data; every property is computed below."""
    out = {"id": name, "n": n, "boundary": list(boundary),
           "edges": [(int(u), int(v), F(r), F(l)) for u, v, r, l in edges]}
    require(len(set(boundary)) == len(boundary) >= 2, "distinct boundary vertices")
    require(all(0 <= b < n for b in boundary), "boundary range")
    adj = [set() for _ in range(n)]
    for u, v, r, l in out["edges"]:
        require(0 <= u < n and 0 <= v < n and u != v, "loopless actual edge")
        require(r > 0 and l > 0, "positive physical R,L")
        adj[u].add(v)
        adj[v].add(u)
    visited, todo = set(), [0]
    while todo:
        u = todo.pop()
        if u in visited:
            continue
        visited.add(u)
        todo.extend(adj[u] - visited)
    require(len(visited) == n, "connected actual graph")
    return out


def graph_data(g):
    taus = [l/r for _, _, r, l in g["edges"]]
    return {"id": g["id"], "vertex_count": g["n"], "boundary": g["boundary"],
            "internal_count": g["n"]-len(g["boundary"]),
            "time_constant_ratio": str(max(taus)/min(taus)),
            "edges": [{"u": u, "v": v, "R": str(r), "L": str(l), "tau": str(l/r)}
                      for u, v, r, l in g["edges"]]}


def ratio(g):
    ts = [l/r for _, _, r, l in g["edges"]]
    return max(ts)/min(ts)


def internal(g):
    return [v for v in range(g["n"]) if v not in g["boundary"]]


def nodal_exact(g, s):
    y = [[QC() for _ in range(g["n"])] for _ in range(g["n"])]
    for u, v, r, l in g["edges"]:
        w = QC(1) / (r + s*l)
        y[u][u] += w
        y[v][v] += w
        y[u][v] -= w
        y[v][u] -= w
    return y


def submatrix(a, rows, cols=None):
    cols = rows if cols is None else cols
    return [[a[i][j] for j in cols] for i in rows]


def determinant(a):
    """Independent exact elimination; det(empty)=1."""
    n = len(a)
    b = [list(row) for row in a]
    result = QC(1)
    for k in range(n):
        pivot_row = next((i for i in range(k, n) if not b[i][k].is_zero()), None)
        if pivot_row is None:
            return QC()
        if pivot_row != k:
            b[k], b[pivot_row] = b[pivot_row], b[k]
            result = -result
        pivot = b[k][k]
        result *= pivot
        for i in range(k+1, n):
            factor = b[i][k]/pivot
            b[i][k] = QC()
            for j in range(k+1, n):
                b[i][j] -= factor*b[k][j]
    return result


def solve_many(a, rhs):
    """Exact Gauss-Jordan with nonzero pivot search, multiple RHS columns."""
    n = len(a)
    if n == 0:
        return []
    cols = len(rhs[0])
    aug = [list(a[i]) + list(rhs[i]) for i in range(n)]
    for k in range(n):
        pivot_row = next((i for i in range(k, n) if not aug[i][k].is_zero()), None)
        require(pivot_row is not None, "singular grounded matrix in exact solve")
        aug[k], aug[pivot_row] = aug[pivot_row], aug[k]
        pivot = aug[k][k]
        aug[k] = [x/pivot for x in aug[k]]
        for i in range(n):
            if i == k:
                continue
            factor = aug[i][k]
            if factor.is_zero():
                continue
            aug[i] = [aug[i][j]-factor*aug[k][j] for j in range(n+cols)]
    return [row[n:] for row in aug]


def kron_exact(g, s):
    y, b, it = nodal_exact(g, s), g["boundary"], internal(g)
    k = submatrix(y, b)
    if it:
        x = solve_many(submatrix(y, it), submatrix(y, it, b))
        for ia, a in enumerate(b):
            for ib, _ in enumerate(b):
                k[ia][ib] -= sum((y[a][v]*x[j][ib] for j, v in enumerate(it)), QC())
    return y, k


def comb(m, a, kappa, epsilon, mode):
    require(m >= 1 and a > 0 and kappa >= 1 and epsilon > 0, "comb domain")
    b = a*kappa
    chain = [0] + list(range(2, m+2)) + [1]
    edges = [(u, v, 1/epsilon, b/epsilon) for u, v in zip(chain, chain[1:])]
    if mode == "fan":
        n, boundary = m+3, [0, 1, m+2]
        edges += [(v, m+2, F(1), a) for v in range(2, m+2)]
    elif mode == "tree":
        n, boundary = 2*m+2, [0, 1] + list(range(m+2, 2*m+2))
        edges += [(2+j, m+2+j, F(1), a) for j in range(m)]
    else:
        raise ValueError(mode)
    return graph(f"comb_{mode}_m{m}", n, boundary, edges)


def comb_recurrence(m, a, kappa, epsilon, s):
    yf, ys = 1/(1+s*a), 1/(1+s*a*kappa)
    diag, off = yf + 2*epsilon*ys, epsilon*ys
    p0, p1 = QC(1), diag
    for _ in range(2, m+1):
        p0, p1 = p1, diag*p1-off*off*p0
    det_a = p1 if m else p0
    return (epsilon*ys)**(m+1)/det_a


@lru_cache(maxsize=None)
def trace_recurrence(m, t):
    t = F(t)
    c = 1+2*t
    if m == 0:
        return F(0)
    p0, p1, q0, q1 = F(1), c, F(0), F(1)
    for _ in range(2, m+1):
        p0, p1, q0, q1 = p1, c*p1-t*t*p0, q1, p1+c*q1-t*t*q0
    require(p1 > 0, "positive continuant denominator")
    return q1/p1


def comb_checks():
    records = []
    # A new transparent grid: 32 parameter tuples, each realized as fan and tree.
    for m, kap, eps, s, mode in itertools.product(
        range(1, 5), [F(1), F(3, 2)], [F(1, 10), F(1)],
        [QC(0, 1), QC(1, 2)], ["fan", "tree"]
    ):
        g = comb(m, F(1), kap, eps, mode)
        _, k = kron_exact(g, s)
        direct, rec = -k[0][1], comb_recurrence(m, F(1), kap, eps, s)
        require(direct == rec, f"comb direct/recurrence mismatch: {m,kap,eps,s,mode}")
        criterion = (kap-1)*trace_recurrence(m, eps/kap)
        if criterion <= 1:
            require(direct.re > 0, "safe comb failed strict finite-point check")
        records.append({"m": m, "a": "1", "kappa": str(kap), "epsilon": str(eps),
                        "s": s.data(), "topology": mode, "graph": graph_data(g),
                        "direct_q": direct.data(), "recurrence_q": rec.data(),
                        "criterion_value": str(criterion), "equal": True})
    negatives = []
    for kap, eps, expected in [
        (F(8, 5), F(1, 100), F(-3662569, 13723130491690100)),
        (F(2), F(1, 10), F(-3975257, 9410524638490))
    ]:
        g, s = comb(2, F(1), kap, eps, "fan"), QC(0, 10)
        _, k = kron_exact(g, s)
        q = -k[0][1]
        require(q.re == expected and q.re < 0, "negative certificate mismatch")
        require(q == comb_recurrence(2, F(1), kap, eps, s), "negative recurrence mismatch")
        negatives.append({"m": 2, "a": "1", "kappa": str(kap), "epsilon": str(eps),
                          "s": s.data(), "graph": graph_data(g), "q": q.data(),
                          "expected_real_part": str(expected), "verified": True})
    g = comb(1, F(1), F(2), F(1), "fan")
    inverse_samples = []
    for s in [QC(1), QC(2), QC(3)]:
        _, k = kron_exact(g, s)
        inverse_samples.append((1/(-k[0][1])).re)
    require(inverse_samples == [F(21, 2), F(55, 3), F(105, 4)], "RL witness samples")
    second_difference = inverse_samples[2]-2*inverse_samples[1]+inverse_samples[0]
    require(second_difference == F(1, 12), "RL witness second difference")
    return {"parameter_tuple_count": 32, "direct_network_comparison_count": len(records),
            "grid_is_new_not_recovered_original": True, "records": records,
            "negative_certificates": negatives,
            "single_RL_witness": {"m": 1, "kappa": "2", "epsilon": "1", "a": "1",
                                  "s_values": ["1", "2", "3"],
                                  "inverse_q_values": list(map(str, inverse_samples)),
                                  "second_difference": str(second_difference)}}


def adjacent_checks():
    cases = [("3/2", 5), ("4/3", 7), ("5/4", 9), ("6/5", 11), ("9/8", 18),
             ("11/10", 22), ("16/15", 34), ("21/20", 45), ("31/30", 67),
             ("41/40", 89), ("51/50", 112), ("61/60", 134), ("81/80", 179),
             ("101/100", 224), ("201/200", 447)]
    rows = []
    for kap_string, m in cases:
        kap, t = F(kap_string), 1/F(kap_string)
        delta = kap-1
        safe = delta*trace_recurrence(m-1, t)
        failed = delta*trace_recurrence(m, t)
        require(safe <= 1 < failed, f"adjacent certificate {kap}")
        all_safe = all(delta*trace_recurrence(j, t) <= 1 for j in range(m))
        require(all_safe, f"earlier failure before {m}")
        threshold = 1/delta
        rows.append({"kappa": str(kap), "M": m, "t": str(t),
                     "criterion_at_M_minus_1": str(safe), "criterion_at_M": str(failed),
                     "all_earlier_sizes_checked": m, "all_earlier_sizes_safe": True,
                     "universal_minimum_failure_size": threshold.numerator//threshold.denominator+1})
    require(rows[0]["criterion_at_M_minus_1"] == "1806/1829", "displayed safe fraction")
    require(rows[0]["criterion_at_M"] == "9701/7770", "displayed failed fraction")
    trace_exact = []
    for m, t in [(0, F(1)), (1, F(1, 10)), (2, F(2, 3)), (4, F(1)), (5, F(3, 2))]:
        a = [[QC(1+2*t if i == j else -t if abs(i-j) == 1 else 0)
              for j in range(m)] for i in range(m)]
        inv = solve_many(a, [[QC(int(i == j)) for j in range(m)] for i in range(m)])
        tr = sum((inv[i][i] for i in range(m)), QC())
        expected = trace_recurrence(m, t)
        require(tr == QC(expected), "direct exact inverse trace/recurrence mismatch")
        trace_exact.append({"m": m, "t": str(t), "trace": str(expected), "equal": True})
    return {"certificate_count": len(rows), "certificates": rows,
            "direct_inverse_trace_checks": trace_exact}


def generated_graph(name, n, boundary, rng, kap, extra_probability=0.24, parallel=False):
    endpoints = [(v, rng.randrange(v)) for v in range(1, n)]
    existing = {tuple(sorted(e)) for e in endpoints}
    for u in range(n):
        for v in range(u+1, n):
            if (u, v) not in existing and rng.random() < extra_probability:
                endpoints.append((u, v))
                existing.add((u, v))
    if parallel:
        endpoints.append(endpoints[0])
    edges = []
    for j, (u, v) in enumerate(endpoints):
        r = F(rng.randint(1, 7), rng.randint(1, 4))
        tau = F(1) if j == 0 else kap if j == 1 else 1+(kap-1)*F(rng.randint(0, 8), 8)
        edges.append((u, v, r, r*tau))
    return graph(name, n, boundary, edges)


def exact_fixtures():
    gs = [
        graph("parallel_all_boundary", 3, [0, 1, 2],
              [(0, 1, 1, 1), (0, 1, 2, 3), (1, 2, 3, 2)]),
        graph("chain_all_boundary", 4, [0, 1, 2, 3],
              [(0, 1, 1, 2), (1, 2, 2, 1), (2, 3, 3, 4)]),
        graph("three_boundary_star", 4, [0, 1, 2],
              [(0, 3, 1, 1), (1, 3, 2, 3), (2, 3, 3, 2)]),
        graph("diamond_with_direct_and_parallel", 5, [0, 1, 2],
              [(0, 3, 1, 1), (3, 1, 2, 3), (0, 4, 2, 1), (4, 1, 1, 2),
               (3, 4, 2, 3), (3, 4, 3, 1), (2, 3, 1, 3), (0, 1, 3, 2)]),
        graph("other_boundary_blocks_path", 5, [0, 1, 2],
              [(0, 3, 1, 1), (3, 2, 2, 3), (2, 4, 3, 2), (4, 1, 2, 1)]),
        graph("internal_triangle", 6, [0, 1, 2],
              [(0, 3, 1, 2), (0, 3, 3, 1), (1, 4, 2, 3), (2, 5, 3, 4),
               (3, 4, 1, 1), (4, 5, 2, 1), (5, 3, 1, 3)]),
        graph("off_path_chain", 7, [0, 1, 2],
              [(0, 3, 1, 2), (1, 3, 1, 1), (3, 4, 1, 1), (4, 5, 1, 1),
               (5, 6, 1, 1), (6, 2, 1, 1)]),
    ]
    rng = random.Random(EXACT_GRAPH_SEED)
    gs += [generated_graph("seeded_seven_vertices", 7, [0, 2, 5], rng, F(7, 3), parallel=True),
           generated_graph("seeded_six_vertices", 6, [0, 2, 5], rng, F(5, 2)),
           generated_graph("seeded_twoport", 5, [0, 1], rng, F(11, 3), parallel=True)]
    return gs


def allowed_paths(g, a, b):
    adj = [set() for _ in range(g["n"])]
    for u, v, _, _ in g["edges"]:
        adj[u].add(v)
        adj[v].add(u)
    it = set(internal(g))
    out = []

    def visit(path):
        for v in sorted(adj[path[-1]]):
            if v in path:
                continue
            if v == b:
                out.append(path+[v])
            elif v in it:
                visit(path+[v])
    visit([a])
    return out


def exact_path_checks():
    gs = exact_fixtures()
    points = [QC(), QC(0, 2), QC(F(1, 3), F(3, 2)), QC(2, -1)]
    records, unique_path_terms = [], 0
    for g in gs:
        pairs = list(itertools.combinations(g["boundary"], 2))
        paths_by_pair = {(a, b): allowed_paths(g, a, b) for a, b in pairs}
        unique_path_terms += sum(map(len, paths_by_pair.values()))
        for s in points:
            y, k = kron_exact(g, s)
            it = internal(g)
            det_a = determinant(submatrix(y, it))
            require(not det_a.is_zero(), "proper determinant in exact path check")
            det_cache = {tuple(it): det_a, (): QC(1)}
            for a, b in pairs:
                terms = []
                for path in paths_by_pair[(a, b)]:
                    remain = tuple(v for v in it if v not in path[1:-1])
                    if remain not in det_cache:
                        det_cache[remain] = determinant(submatrix(y, remain))
                    weight = QC(1)
                    for u, v in zip(path, path[1:]):
                        # -Y_uv is the actual sum over all parallel original edges.
                        weight *= -y[u][v]
                    value = weight*det_cache[remain]/det_a
                    terms.append({"path": path, "aggregate_product": weight.data(),
                                  "complement": list(remain),
                                  "complement_determinant": det_cache[remain].data(),
                                  "term": value.data()})
                summed = sum((QC(F(t["term"]["re"]), F(t["term"]["im"])) for t in terms), QC())
                direct = -k[g["boundary"].index(a)][g["boundary"].index(b)]
                require(summed == direct, f"path identity mismatch {g['id'],s,a,b}")
                h = max((len(p)-2 for p in paths_by_pair[(a, b)]), default=None)
                certificate = h is not None and (h == 0 or ratio(g) <= 1+F(1, h))
                if h is None:
                    require(direct.is_zero(), "absent path must give exact zero")
                if certificate:
                    require(direct.re > 0, "path-certified exact finite point positivity")
                records.append({"graph_id": g["id"], "s": s.data(), "a": a, "b": b,
                                "h": h, "path_count": len(terms), "terms": terms,
                                "internal_determinant": det_a.data(), "direct_q": direct.data(),
                                "path_sum": summed.data(), "equal": True,
                                "path_certificate_applies": certificate})
    return {"seed": EXACT_GRAPH_SEED, "fixtures": [graph_data(g) for g in gs],
            "points": [s.data() for s in points], "identity_count": len(records),
            "unique_graph_pair_path_terms": unique_path_terms,
            "evaluated_path_term_count": sum(r["path_count"] for r in records),
            "absent_pair_evaluations": sum(r["h"] is None for r in records),
            "certified_positive_pair_evaluations": sum(r["path_certificate_applies"] for r in records),
            "records": records}


def numeric_kron(np, g, s):
    y = np.zeros((g["n"], g["n"]), dtype=np.complex128)
    for u, v, r, l in g["edges"]:
        w = 1/(float(r)+s*float(l))
        y[u, u] += w
        y[v, v] += w
        y[u, v] -= w
        y[v, u] -= w
    b, it = g["boundary"], internal(g)
    k = y[np.ix_(b, b)].copy()
    cond = 1.0
    if it:
        a = y[np.ix_(it, it)]
        cond = float(np.linalg.cond(a))
        k -= y[np.ix_(b, it)] @ np.linalg.solve(a, y[np.ix_(it, b)])
    return y, k, cond


def numeric_checks():
    try:
        import numpy as np
    except ImportError:
        return {"status": "skipped_numpy_unavailable", "interval_certified": False}
    rng = random.Random(NUMERIC_GRAPH_SEED)
    points = [(F(sig), F(w)) for sig in ["0", "1/5", "2"] for w in ["0", "1/10", "1", "10", "100"]]
    graphs = []
    for i in range(48):
        n = 4+i % 5
        bcount = n if i % 8 == 0 else min(4 if i % 4 == 0 else 3, n)
        b = sorted(rng.sample(range(n), bcount))
        m = n-bcount
        kap = F(100) if m == 0 else [F(1), 1+F(1, m), 1+F(1, 2*m)][i % 3]
        graphs.append(generated_graph(f"numeric_{i:02d}", n, b, rng, kap, parallel=i % 3 == 0))
    records = []
    counts = {"supported_pair_evaluations": 0, "absent_pair_evaluations": 0,
              "strict_positive_resolved": 0, "supported_within_tolerance_not_resolved": 0}
    for g in graphs:
        support = {(a, b): bool(allowed_paths(g, a, b))
                   for a, b in itertools.combinations(g["boundary"], 2)}
        for sig, w in points:
            s = complex(float(sig), float(w))
            _, k, cond = numeric_kron(np, g, s)
            scale = max(1.0, float(np.linalg.norm(k, ord=2)))
            tol = 5e-11*scale*max(1.0, cond/1000)
            hermitian_min = float(np.linalg.eigvalsh((k+k.conj().T)/2).min())
            row_error = float(np.max(np.abs(k.sum(axis=1))))
            sym_error = float(np.max(np.abs(k-k.T)))
            require(hermitian_min >= -tol, "numerical matrix passivity violation")
            require(row_error <= tol and sym_error <= tol, "numerical Laplacian structure")
            pairs = []
            for ia, ib in itertools.combinations(range(len(g["boundary"])), 2):
                a, b = g["boundary"][ia], g["boundary"][ib]
                q = -k[ia, ib]
                present = support[(a, b)]
                if present:
                    counts["supported_pair_evaluations"] += 1
                    require(q.real >= -tol, "numerical certified branch sign violation")
                    if q.real > tol:
                        counts["strict_positive_resolved"] += 1
                    else:
                        counts["supported_within_tolerance_not_resolved"] += 1
                else:
                    counts["absent_pair_evaluations"] += 1
                    require(abs(q) <= tol, "numerical absent branch nonzero")
                pairs.append({"a": a, "b": b, "supported": present,
                              "q_re": float(q.real), "q_im": float(q.imag),
                              "strict_positive_resolved": bool(present and q.real > tol)})
            records.append({"graph_id": g["id"], "s_re": str(sig), "s_im": str(w),
                            "internal_condition_number": cond, "tolerance": tol,
                            "hermitian_part_min_eigenvalue": hermitian_min,
                            "row_sum_error": row_error, "transpose_symmetry_error": sym_error,
                            "pairs": pairs})
    rng2 = random.Random(TWOPORT_SEED)
    two_graphs = []
    for i in range(12):
        n = 3+i % 4
        two_graphs.append(generated_graph(f"twoport_{i:02d}", n, [0, n-1], rng2,
                                         [F(1), F(2), F(10), F(100)][i % 4], parallel=i % 2 == 0))
    two_points = [(F(x), F(y)) for x, y in [("0", "0"), ("0", "1/10"), ("0", "1"),
                  ("0", "10"), ("0", "100"), ("3/10", "0"), ("3/10", "1"), ("2", "10")]]
    two_rows = []
    for g in two_graphs:
        for sig, w in two_points:
            _, k, cond = numeric_kron(np, g, complex(float(sig), float(w)))
            q = -k[0, 1]
            tol = 5e-11*max(1.0, float(np.linalg.norm(k, ord=2)))*max(1.0, cond/1000)
            require(q.real >= -tol, "two-terminal nonnegative real part")
            target = q*np.array([[1, -1], [-1, 1]], dtype=np.complex128)
            err = float(np.max(np.abs(k-target)))
            require(err <= tol, "two-terminal exact matrix form diagnostic")
            two_rows.append({"graph_id": g["id"], "s_re": str(sig), "s_im": str(w),
                             "q_re": float(q.real), "q_im": float(q.imag), "tolerance": tol,
                             "strict_positive_resolved": bool(q.real > tol), "matrix_form_error": err})
    trace_rows = []
    for m, t in [(1, F(1, 10)), (5, F(2, 3)), (22, F(10, 11)), (50, F(5, 4))]:
        tf, c = float(t), 1+2*float(t)
        delta = (1+4*tf)**0.5
        rho = (c-delta)/(c+delta)
        closed = (m+1)/delta*(1+rho**(m+1))/(1-rho**(m+1))-c/delta**2
        exact = float(trace_recurrence(m, t))
        matrix = np.diag(np.full(m, 1+2*tf)) + np.diag(np.full(m-1, -tf), 1) + np.diag(np.full(m-1, -tf), -1)
        direct = float(np.trace(np.linalg.inv(matrix)))
        error = max(abs(closed-exact), abs(direct-exact))
        require(error <= 1e-10*max(1, abs(exact)), "closed trace numeric diagnostic")
        trace_rows.append({"m": m, "t": str(t), "exact_recurrence_float": exact,
                           "closed_formula": closed, "direct_inverse_trace": direct, "max_error": error})
    return {"status": "passed", "arithmetic": "numpy_binary64", "interval_certified": False,
            "numpy_version": np.__version__, "graph_seed": NUMERIC_GRAPH_SEED,
            "twoport_seed": TWOPORT_SEED, "graph_count": len(graphs),
            "frequencies_per_graph": len(points), "graph_frequency_evaluations": len(records),
            "tolerance_rule": "5e-11*max(1,||K||_2)*max(1,cond(Y_II)/1000); cond(empty)=1",
            "counts": counts, "graphs": list(map(graph_data, graphs)), "records": records,
            "twoport_graph_count": len(two_graphs), "twoport_evaluations": len(two_rows),
            "twoport_graphs": list(map(graph_data, two_graphs)), "twoport_records": two_rows,
            "trace_formula_comparisons": trace_rows}


def crosscheck_recovered(path, comb_result, adjacent_result):
    if not path.exists():
        return {"status": "not_available", "path": str(path)}
    old = json.loads(path.read_text(encoding="utf-8"))
    by_key = {(r["m"], r["kappa"], r["epsilon"], r["s"]["re"], r["s"]["im"]): r
              for r in comb_result["records"] if r["topology"] == "fan"}
    matched = 0
    for r in old["direct_kron_vs_recurrence"]:
        key = (r["m"], r["kappa"], r["epsilon"], r["s_re"], r["s_im"])
        require(key in by_key, "recovered comb parameter is absent from reconstruction grid")
        new = by_key[key]["direct_q"]
        require(F(new["re"]) == F(r["re"]) and F(new["im"]) == F(r["im"]), "JS/Python exact q mismatch")
        matched += 1
    adj = {r["kappa"]: r for r in adjacent_result["certificates"]}
    for r in old["adjacent_size_certificates"]:
        new = adj[r["kappa"]]
        require(new["M"] == r["equal_resistance_first_failure"], "JS/Python M mismatch")
        require(F(new["criterion_at_M_minus_1"]) == F(r["safe_at_M_minus_1"]), "JS/Python safe fraction")
        require(F(new["criterion_at_M"]) == F(r["failed_at_M"]), "JS/Python failed fraction")
    for r in old["negative_certificates"]:
        found = next(x for x in comb_result["negative_certificates"] if x["kappa"] == r["kappa"] and x["epsilon"] == r["epsilon"])
        require(F(found["q"]["re"]) == F(r["real_part"]), "JS/Python negative certificate mismatch")
    return {"status": "passed", "input_sha256": sha256(path), "input_filename": path.name,
            "comb_values_compared": matched, "adjacent_certificates_compared": len(old["adjacent_size_certificates"]),
            "negative_certificates_compared": len(old["negative_certificates"]),
            "implementation_independent": "Python code was written without reading the JS implementation; only JSON parameters/results were read."}


def main():
    case = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results-dir", type=Path, default=case/"results")
    parser.add_argument("--skip-numeric", action="store_true")
    args = parser.parse_args()
    started = datetime.now(timezone.utc).isoformat()
    start = time.perf_counter()
    paper = case.parent/"paper.md"
    actual_paper_sha = sha256(paper)
    require(actual_paper_sha == EXPECTED_PAPER_SHA, "frozen manuscript hash changed")
    script_sha = sha256(__file__)
    provenance = {"schema": "kron_rl_new_python_reconstruction_v1",
                  "implementation": "new_independent_Python_not_original_verify_py",
                  "script_sha256": script_sha, "manuscript_sha256": actual_paper_sha,
                  "exact_arithmetic": "stdlib Fraction complex pairs; no float in exact checks"}
    args.results_dir.mkdir(parents=True, exist_ok=True)
    outputs = {}
    for name, fn in [("exact_comb", comb_checks), ("exact_paths", exact_path_checks),
                     ("adjacent_certificates", adjacent_checks)]:
        result = fn()
        outputs[name] = result
        write_json(args.results_dir/f"reconstructed_{name}.json", {**provenance, "status": "passed", **result})
        print(f"completed {name}", flush=True)
    recovered = crosscheck_recovered(case/"results"/"exact_recovered.json", outputs["exact_comb"], outputs["adjacent_certificates"])
    write_json(args.results_dir/"reconstructed_crosscheck.json", {**provenance, **recovered})
    numerical = {"status": "skipped_by_argument"} if args.skip_numeric else numeric_checks()
    write_json(args.results_dir/"reconstructed_numeric.json", {**provenance, **numerical})
    finished = datetime.now(timezone.utc).isoformat()
    result_names = ["exact_comb", "exact_paths", "adjacent_certificates", "crosscheck", "numeric"]
    result_hashes = {f"reconstructed_{name}.json": sha256(args.results_dir/f"reconstructed_{name}.json") for name in result_names}
    summary = {"comb_network_comparisons": len(outputs["exact_comb"]["records"]),
               "negative_certificates": len(outputs["exact_comb"]["negative_certificates"]),
               "exact_path_identities": outputs["exact_paths"]["identity_count"],
               "evaluated_path_terms": outputs["exact_paths"]["evaluated_path_term_count"],
               "unique_graph_pair_path_terms": outputs["exact_paths"]["unique_graph_pair_path_terms"],
               "adjacent_size_certificates": outputs["adjacent_certificates"]["certificate_count"],
               "numeric_status": numerical["status"],
               "numeric_graph_frequency_evaluations": numerical.get("graph_frequency_evaluations", 0),
               "twoport_evaluations": numerical.get("twoport_evaluations", 0)}
    metadata = {**provenance, "status": "passed", "started_utc": started, "finished_utc": finished,
                "elapsed_seconds": time.perf_counter()-start, "python_version": platform.python_version(),
                "python_implementation": platform.python_implementation(), "platform": sys.platform,
                "seeds": {"exact_graphs": EXACT_GRAPH_SEED,
                "numeric_graphs": NUMERIC_GRAPH_SEED, "twoport": TWOPORT_SEED},
                "summary": summary, "output_sha256": result_hashes,
                "limitations": ["This is a new reconstruction, not the original implementation or original instance list.",
                                "New exact general-graph counts intentionally differ from the historical manuscript counts.",
                                "Finite checks do not prove quantified theorems; no Lean verification or device experiment.",
                                "Binary64 diagnostics are not interval certificates; near-zero signs may remain unresolved."]}
    write_json(args.results_dir/"reconstructed_run_metadata.json", metadata)
    print(json.dumps(summary, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
