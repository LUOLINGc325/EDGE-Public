#!/usr/bin/env python3
"""Finite diagnostics for the network criteria; never universal proof."""
from __future__ import annotations
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json
import sys


def connected(n, edges):
    reached = {0}
    while True:
        nxt = reached | {j for i,j in edges if i in reached} | {i for i,j in edges if j in reached}
        if nxt == reached:
            return len(reached) == n
        reached = nxt


def component(n, edges, start):
    reached = {start}
    while True:
        nxt = reached | {j for i,j in edges if i in reached} | {i for i,j in edges if j in reached}
        if nxt == reached:
            return reached
        reached = nxt


def act(n, pi, edges, c, x):
    y = [Q(0) for _ in range(n)]
    for (i,j),w in zip(edges,c):
        d = w*(x[i]-x[j])
        y[i] += d/pi[i]
        y[j] -= d/pi[j]
    return y


def repair_edges(n, edges, e):
    u,v=e
    neigh_u={j if i==u else i for i,j in edges if u in (i,j)}
    neigh_v={j if i==v else i for i,j in edges if v in (i,j)}
    common=(neigh_u & neigh_v)-{u,v}
    out=[]
    for f in edges:
        i,j=f
        if f==e or (i not in e and j not in e):
            out.append(f)
        elif (i in e and j in common) or (j in e and i in common):
            out.append(f)
    return out,common


def rational_suite():
    result={'connected_labeled_graphs':0,'edge_cases':0,'equilibrium_cases':0,
            'connected_eigenrepair_constructions':0,'bridge_voltage_identities':0,
            'bridge_repair_disconnections':0,'four_cycle_spectral_identities':0}
    for n in range(2,6):
        universe=list(combinations(range(n),2))
        for mask in range(1,1<<len(universe)):
            edges=[e for j,e in enumerate(universe) if mask>>j&1]
            if not connected(n,edges):
                continue
            result['connected_labeled_graphs']+=1
            for e in edges:
                result['edge_cases']+=1
                u,v=e
                repaired,common=repair_edges(n,edges,e)
                is_bridge=not connected(n,[f for f in edges if f!=e])
                if is_bridge and n>=3:
                    assert not connected(n,repaired)
                    result['bridge_repair_disconnections']+=1
                for weights in ([1]*n,list(range(1,n+1))):
                    pi=[Q(w,sum(weights)) for w in weights]
                    a=pi[v]/2
                    h=[Q(0) for _ in range(n)]
                    h[u]=a/pi[u]; h[v]=-a/pi[v]
                    result['equilibrium_cases']+=1
                    if connected(n,repaired):
                        raw=[]
                        for f in edges:
                            i,j=f
                            if f==e:
                                raw.append(Q(1))
                            elif i not in e and j not in e:
                                raw.append(Q(1))
                            elif u in f and (j if i==u else i) in common:
                                raw.append(pi[u])
                            elif v in f and (j if i==v else i) in common:
                                raw.append(pi[v])
                            else:
                                raw.append(Q(0))
                        c=[w/(2*sum(raw)) for w in raw]
                        support=[f for f,w in zip(edges,c) if w>0]
                        assert connected(n,support)
                        assert set(support)==set(repaired)
                        y=act(n,pi,edges,c,h)
                        lam=y[u]/h[u]
                        assert lam>0 and y==[lam*x for x in h]
                        assert sum(c)==Q(1,2)
                        result['connected_eigenrepair_constructions']+=1
                    if is_bridge:
                        subset=component(n,[f for f in edges if f!=e],u)
                        mass=sum(pi[i] for i in subset)
                        s=[Q(int(i in subset))-mass for i in range(n)]
                        c=[Q(k+1, len(edges)*(len(edges)+1)) for k in range(len(edges))]
                        assert sum(c)==Q(1,2)
                        y=act(n,pi,edges,c,s)
                        ce=c[edges.index(e)]
                        assert h==[a*z/ce for z in y]
                        result['bridge_voltage_identities']+=1
    n=4; pi=[Q(1,4)]*4
    edges=[(0,1),(1,2),(2,3),(0,3)]
    for k in range(1,20):
        b=Q(k,20)
        rates=[1-b,b,1-b,b]
        c=[r/4 for r in rates]
        vectors=[([1,1,1,1],0),([1,1,-1,-1],2*b),
                 ([1,-1,-1,1],2-2*b),([1,-1,1,-1],2)]
        for x,lam in vectors:
            x=list(map(Q,x))
            assert act(n,pi,edges,c,x)==[lam*z for z in x]
            result['four_cycle_spectral_identities']+=1
    return result


def independent_lp_suite():
    """Connected h-eigen feasibility by spanning-tree LP, not repair construction."""
    import numpy as np
    from scipy.optimize import linprog
    cases=[]
    lp_runs=0
    max_residual=0.0
    # All connected labeled graphs through four vertices, plus four distinct
    # five-vertex topologies. Full tree enumeration enforces connectivity.
    graphs=[]
    for n in range(2,5):
        possible=list(combinations(range(n),2))
        for mask in range(1,1<<len(possible)):
            edges=[e for j,e in enumerate(possible) if mask>>j&1]
            if connected(n,edges):
                graphs.append((n,edges))
    graphs += [(5,[(0,1),(1,2),(2,3),(3,4)]),
               (5,[(0,1),(1,2),(2,3),(3,4),(0,4)]),
               (5,list(combinations(range(5),2))),
               (5,[(0,1),(1,2),(0,2),(2,3),(3,4)])]
    for n,edges in graphs:
        edges=sorted(edges)
        m=len(edges)
        trees=[comb for comb in combinations(range(m),n-1)
               if connected(n,[edges[j] for j in comb])]
        for e in edges:
            u,v=e
            h=np.zeros(n); h[u]=1; h[v]=-1
            # Variables are the m conductances, eigenvalue lambda, and
            # a common positive lower bound z for the selected tree edges.
            eq=np.zeros((n+1,m+2)); eq[0,:m]=2
            rhs=np.zeros(n+1); rhs[0]=1
            for j,(x,y) in enumerate(edges):
                d=n*(h[x]-h[y])
                eq[1+x,j]+=d; eq[1+y,j]-=d
            eq[1:,-2]=-h
            objective=np.zeros(m+2); objective[-1]=-1
            connected_found=False
            best_z=0.0
            for tr in trees:
                ub=np.zeros((n-1,m+2))
                for row,j in enumerate(tr):
                    ub[row,j]=-1; ub[row,-1]=1
                sol=linprog(objective,A_ub=ub,b_ub=np.zeros(n-1),
                            A_eq=eq,b_eq=rhs,bounds=[(0,None)]*(m+2),method='highs')
                lp_runs+=1
                if sol.success:
                    max_residual=max(max_residual,float(np.max(np.abs(eq@sol.x-rhs))))
                    best_z=max(best_z,float(sol.x[-1]))
                    if sol.x[-1]>1e-8:
                        connected_found=True
                        break
            expected=connected(n,repair_edges(n,edges,e)[0])
            assert connected_found==expected,(edges,e,best_z,expected)
            cases.append({'n':n,'edges':edges,'dipole_edge':e,
                          'connected_eigen_design':connected_found,'max_observed_tree_floor':best_z})
    return {'graphs':len(graphs),'edge_cases':len(cases),'lp_runs':lp_runs,
            'maximum_equality_residual':max_residual,'all_match_graph_criterion':True,
            'arithmetic':'SciPy HiGHS floating point; finite diagnostic, not exact universal proof',
            'cases':cases}


def main():
    result={'scope':'Finite diagnostics for written theorems; finite examples only',
            'rational':rational_suite(),'independent_spanning_tree_lp':independent_lp_suite()}
    target=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('diagnostics.json')
    target.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='independent_spanning_tree_lp'},indent=2))
    print(json.dumps({k:v for k,v in result['independent_spanning_tree_lp'].items() if k!='cases'},indent=2))


if __name__=='__main__':
    main()
