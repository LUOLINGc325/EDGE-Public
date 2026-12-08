#!/usr/bin/env python3
"""Independent exact checks of the RC sensing/capacitance-access theorem.

Finite exact certificates support, but do not prove, the arbitrary-graph theorem.
This script uses an independent SymPy implementation; no floating point ranks.
"""
from __future__ import annotations
import hashlib
import itertools
import json
import pathlib
import time
import sympy as s


def connected(n, edges):
    seen = {0}
    while True:
        more = seen | {v for u, v in edges if u in seen} | {u for u, v in edges if v in seen}
        if more == seen:
            return len(seen) == n
        seen = more


def circuit(n, edges, weighted=True):
    gstar = s.Rational(3, 2)
    G = s.zeros(n)
    G[0, 0] = gstar
    sources = []
    for k, (u, v) in enumerate(edges):
        b = s.zeros(n, 1)
        b[u], b[v] = 1, -1
        g = s.Rational(1 + (k + 2*u + v) % 5) if weighted else s.Integer(1)
        Q = g*b*b.T
        G += Q
        sources.append(Q)
    return G, sources, gstar


def configurations(n, ports):
    hidden = [i for i in range(n) if i not in ports]
    tuners = hidden[:-1]
    base = s.ones(n, 1)
    configs = [base]
    for i in tuners:
        for step in (1, 2):
            c = base.copy(); c[i] += step; configs.append(c)
    for i, j in itertools.combinations(tuners, 2):
        c = base.copy(); c[i] += 1; c[j] += 1; configs.append(c)
    assert len(configs) == max(1, len(hidden)*(len(hidden)+1)//2)
    assert all(value in (1, 2, 3) for c in configs for value in c)
    return configs


def limit_matrix(G, sources, ports, configs):
    inv = G.inv()
    Ws = [inv*Q*inv for Q in sources]
    assert all(W[:, 0] == s.zeros(G.rows, 1) for W in Ws)
    observed = [i for i in ports if i != 0]
    rows = []
    for c in configs:
        for i, j in itertools.combinations_with_replacement(observed, 2):
            rows.append([W[i, j] for W in Ws])
        for i in observed:
            rows.append([(W*c)[i] for W in Ws])
        rows.append([(c.T*W*c)[0] for W in Ws])
    return s.Matrix(rows)


def finite_matrix(G, sources, ports, configs, gstar, omega):
    observed = [i for i in ports if i != 0]
    rows = []
    for c in configs:
        R = (G + s.I*omega*s.diag(*c)).inv()
        spectra = [R*Q*R.conjugate().T for Q in sources]
        for i, j in itertools.combinations_with_replacement(observed, 2):
            rows.append([s.simplify(s.re(S[i, j])) for S in spectra])
        for i in observed:
            rows.append([s.simplify(-gstar*s.im(S[0, i])/omega) for S in spectra])
        rows.append([s.simplify(gstar**2*s.re(S[0, 0])/omega**2) for S in spectra])
    return s.Matrix(rows)


def run():
    started = time.monotonic()
    graphs = 0; port_cases = 0; ranks = []
    for n in range(2, 5):
        possible = list(itertools.combinations(range(n), 2))
        for mask in range(1, 1 << len(possible)):
            edges = [e for i, e in enumerate(possible) if (mask >> i) & 1]
            if not connected(n, edges):
                continue
            graphs += 1
            G, sources, gstar = circuit(n, edges)
            for pmask in range(1 << (n-1)):
                ports = [0] + [i+1 for i in range(n-1) if (pmask >> i) & 1]
                A = limit_matrix(G, sources, ports, configurations(n, ports))
                rank = A.rank()
                assert rank == len(edges), (n, edges, ports, rank)
                port_cases += 1
        ranks.append({'n': n, 'cumulative_graphs': graphs, 'cumulative_port_cases': port_cases})

    finite_cases = []
    examples = [
        (2, [(0, 1)]),
        (3, list(itertools.combinations(range(3), 2))),
        (4, [(0,1),(1,2),(2,3)]),
        (4, [(0,1),(1,2),(2,3),(0,3)]),
        (4, [(0,1),(0,2),(0,3)]),
        (4, list(itertools.combinations(range(4), 2))),
        (5, [(0,2),(0,3),(1,2),(1,3),(2,3),(2,4)]),
    ]
    for n, edges in examples:
        G, sources, gstar = circuit(n, edges)
        for ports in ([0], list(range(min(2, n))), list(range(n))):
            configs = configurations(n, ports)
            A = finite_matrix(G, sources, ports, configs, gstar, s.Rational(1,101))
            assert A.rank() == len(edges)
            # Noise contributions are generated from explicit source matrices.
            T = s.Matrix([1 + s.Rational(i, 7) for i in range(len(edges))])
            data = A*T
            rows = list(A.T.rref()[1])
            B = A[rows, :]
            reconstructed = B.inv()*data[rows, :]
            assert reconstructed == T
            finite_cases.append({'n':n, 'edges':len(edges), 'ports':ports,
                                 'configurations':len(configs), 'rank':len(edges),
                                 'frequency':'1/101', 'exact_reconstruction':True})

    # Complete-graph obstruction: the SAME bath perturbation survives all
    # tuning outside two unmeasured, untuned vertices, at all frequencies.
    n = 4; edges = list(itertools.combinations(range(n), 2))
    G, sources, gstar = circuit(n, edges)
    u, v = 2, 3
    b = s.zeros(n, 1); b[u], b[v] = 1, -1
    M = b*b.T
    a, c, omega = s.symbols('a c omega', positive=True, real=True)
    C = s.diag(a, c, 2, 3)
    DQ = (G*C.inv()*M + M*C.inv()*G)/2
    assert DQ.diff(a) == s.zeros(n) and DQ.diff(c) == s.zeros(n)
    assert DQ*s.ones(n,1) == s.zeros(n,1)
    assert DQ != s.zeros(n)
    # Clear both resolvents: this matrix identity proves all-frequency zero.
    identity = (G+s.I*omega*C)*C.inv()*M + M*C.inv()*(G-s.I*omega*C)
    assert s.simplify(identity - 2*DQ) == s.zeros(n)
    assert M[:,0] == s.zeros(n,1)
    theta = []
    for Q, (i,j) in zip(sources, edges):
        theta.append(s.cancel(DQ[i,j]/Q[i,j]))
    assert sum((t*Q for t,Q in zip(theta,sources)), s.zeros(n)) == DQ
    for aa, cc, w in [(1,1,s.Rational(1,3)), (4,5,s.Rational(7,4))]:
        R = (G+s.I*w*s.diag(aa,cc,2,3)).inv()
        assert s.simplify((R*DQ*R.conjugate().T)[0,0]) == 0

    # Port-only loading changes the complete spectrum by an invertible
    # known congruence, for an explicit nonuniform positive-temperature case.
    P = [0,1]; E = s.eye(n)[:,P]
    C0 = s.diag(1,2,3,4); delta = s.diag(2,3); w=s.Rational(2,5)
    R0=(G+s.I*w*C0).inv()
    R1=(G+s.I*w*(C0+E*delta*E.T)).inv()
    F=(s.eye(len(P))+s.I*w*(E.T*R0*E)*delta).inv()
    assert s.simplify(E.T*R1-F*E.T*R0) == s.zeros(len(P),n)
    Q=sum(((i+1)*q for i,q in enumerate(sources)),gstar*s.eye(n)[:,0]*s.eye(n)[0,:])
    S0=E.T*R0*Q*R0.conjugate().T*E
    S1=E.T*R1*Q*R1.conjugate().T*E
    assert s.simplify(S1-F*S0*F.conjugate().T)==s.zeros(len(P))

    return {'status':'PASS', 'arithmetic':'exact SymPy integer/rational/complex',
            'sympy_version':s.__version__,
            'connected_labelled_graphs_checked':graphs,
            'graph_port_combinations_checked':port_cases,
            'limit_rank_summary':ranks,
            'finite_positive_frequency_cases':finite_cases,
            'uniform_blind_direction':{'complete_graph_vertices':n,
                'untuned_unmeasured_vertices':[u,v], 'bath_direction':list(map(str,theta)),
                'symbolic_all_frequency_identity':True,
                'independent_of_other_capacitances':True},
            'port_loading_congruence_exact_check':True,
            'scope':'Finite verification supports but does not replace the general proofs. No Lean execution.',
            'elapsed_seconds':round(time.monotonic()-started,3)}


if __name__ == '__main__':
    result=run()
    result['source_sha256']=hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
    target=pathlib.Path(__file__).resolve().parent/'sensor-tuner-frontier.json'
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(result,ensure_ascii=False))
