#!/usr/bin/env python3
"""Exact finite diagnostics for the rare-detection normalized inverse.

These finite examples do not certify the uniform probabilistic theorem.
"""
import argparse
import json
from pathlib import Path
import random
import sympy as s


def run():
    records = []
    scalar_equalities = 0
    for n, pairs in [(3, [(0, 1)]), (4, [(0, 1), (2, 3)])]:
        m = n - 1 if n == 3 else n
        for seed in range(4):
            rng = random.Random(100 * n + seed)
            Q = s.zeros(n)
            for i in range(n):
                for j in range(n):
                    if i != j:
                        Q[i, j] = s.Rational(rng.randint(5, 15), 10)
                Q[i, i] = -sum(Q[i, j] for j in range(n) if j != i)
            b = s.zeros(n)
            B = s.zeros(n)
            for i, j in pairs:
                for u, v in [(i, j), (j, i)]:
                    b[u, v] = s.Rational(rng.randint(5, 10), 10)
                    B[u, v] = b[u, v] * Q[u, v]
            delta = B * s.ones(n, 1)
            D = s.diag(*list(delta[:m]))
            P = D.inv() * B[:m, :m]
            for eps in [s.Rational(0), s.Rational(1, 1000), s.Rational(1, 10), s.Rational(1, 2)]:
                H = Q - eps * B
                ss = [s.Rational(1), s.Rational(3)]
                Fbar = [((x*s.eye(n) - H).inv()[:m, :m]) * D for x in ss]
                G = [F.inv() for F in Fbar]
                if m == n:
                    dd = s.Matrix([ss[0] / (sum(G[0][i, j] for j in range(m)) - eps) for i in range(m)])
                    DD = s.diag(*list(dd))
                    QQ = ss[0]*s.eye(n) - DD*G[0] + eps*DD*P
                else:
                    one = s.ones(m, 1)
                    rr = [(GG * one - eps*one)/x for GG, x in zip(G, ss)]
                    zz = rr[0] - rr[1]
                    vv = s.Matrix([(G[1]-G[0])[(j+1) % m, j] / zz[(j+1) % m] for j in range(m)])
                    cc = sum(vv)
                    gap = ss[1]-ss[0]
                    dd = s.Matrix([1/(rr[0][i]-zz[i]*(ss[1]+cc)/gap) for i in range(m)])
                    DD = s.diag(*list(dd))
                    uu = s.Matrix([dd[i]*zz[i]*(ss[0]+cc)*(ss[1]+cc)/gap for i in range(m)])
                    CC = ss[0]*s.eye(m)-DD*G[0]-uu*vv.T/(ss[0]+cc)
                    QQ = s.zeros(n)
                    QQ[:m, :m] = CC + eps*DD*P
                    QQ[:m, m] = uu
                    QQ[m, :m] = vv.T
                    QQ[m, m] = -cc
                assert QQ == Q
                scalar_equalities += n*n
                for i, j in pairs:
                    for u, v in [(i,j),(j,i)]:
                        assert dd[u] * P[u, v] / QQ[u, v] == b[u, v]
                        scalar_equalities += 1
                records.append({"n":n,"blind_states":n-m,"seed":seed,"epsilon":str(eps),"generator_and_relative_efficiency_recovered":True})
    return {"status":"passed","arithmetic":"exact rational / SymPy","models_checked":len(records),"scalar_equalities":scalar_equalities,"epsilon_zero_is_algebraic_extension_only":True,"scope":"Finite identity diagnostics; does not prove uniform derivative bounds or statistical concentration.","records":records}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    out = run()
    payload = json.dumps(out, indent=2) + "\n"
    if args.output:
        args.output.write_text(payload)
    print(json.dumps({k:v for k,v in out.items() if k!="records"}))
