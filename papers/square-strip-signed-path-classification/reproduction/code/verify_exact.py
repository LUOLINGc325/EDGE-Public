#!/usr/bin/env python3
"""Exact integer checks for the square-M2 angular compatibility model.

No floating-point rank decisions or proof-assistant claims are made here.
The direct matrix uses all alpha/beta variables and the published face/corner
equations.  The reduced solver is implemented separately from that matrix.
"""
from __future__ import annotations

import argparse
from collections import Counter
from functools import reduce
from itertools import product
from math import gcd
import hashlib
import json
from pathlib import Path
import random
import sys

NAMES = ("NE", "SE", "SW", "NW")
E = (1, 1, -1, -1)
N = (1, -1, -1, 1)
T = tuple(e*n for e,n in zip(E,N))
U = tuple(1+2*n for n in N)
V = tuple(1-2*n for n in N)
LEFT = tuple(1-2*e for e in E)
RIGHT = tuple(1+2*e for e in E)


def primitive(row):
    g = reduce(gcd, row, 0)
    if g:
        row = [x//g for x in row]
        if next(x for x in row if x) < 0:
            row = [-x for x in row]
    return row


def rank(rows, ncols):
    """Exact rank over Q by integer row operations with gcd normalization."""
    basis = {}
    for original in rows:
        row = primitive(list(original))
        for col in range(ncols):
            if not row[col]:
                continue
            if col not in basis:
                basis[col] = row
                break
            p = basis[col]
            a, b = p[col], row[col]
            row = primitive([a*x-b*y for x,y in zip(row,p)])
    return len(basis)


def dot(row, vec):
    return sum(x*y for x,y in zip(row,vec))


def direct_matrix(C, periodic=True, twist=1):
    """All original equations; periodic=True means normalized CRS strip."""
    h,w = len(C),len(C[0])
    q=h*w
    rows=[]
    def equation(terms):
        row=[0]*(2*q)
        for j,i,a,b in terms:
            k=j*w+i
            row[k]+=a
            row[q+k]+=b
        if any(row): rows.append(row)
    for j in range(h):
        for i in range(w if periodic else w-1):
            ni=(i+1)%w
            s=twist if i+1==w else 1
            equation([(j,i,1,RIGHT[C[j][i]]),
                      (j,ni,s,s*LEFT[C[j][ni]])])
    for j in range(h-1):
        for i in range(w):
            equation([(j,i,-1,V[C[j][i]]),
                      (j+1,i,-1,U[C[j+1][i]])])
    if periodic:
        for i in range(w):
            equation([(0,i,-1,U[C[0][i]])])
            ni=(i+1)%w
            s=twist if i+1==w else 1
            equation([(h-1,i,-1,V[C[h-1][i]]),
                      (h-1,ni,-s,s*V[C[h-1][ni]])])
    for seam in range(0 if periodic else 1,h+1 if periodic else h):
        for i in range(w if periodic else w-1):
            ni=(i+1)%w
            s=twist if i+1==w else 1
            terms=[]
            if seam>0:
                terms.extend([(seam-1,i,0,int(C[seam-1][i]==1)),
                              (seam-1,ni,0,s*int(C[seam-1][ni]==2))])
            if seam<h:
                terms.extend([(seam,i,0,int(C[seam][i]==0)),
                              (seam,ni,0,s*int(C[seam][ni]==3))])
            equation(terms)
    return rows


def reduced_strip(C):
    h,w=len(C),len(C[0])
    rows=[]
    for seam in range(h+1):
        for i in range(w):
            ni=(i+1)%w
            row=[0]*h
            if seam:
                row[seam-1]=-int(C[seam-1][i]==1)+int(C[seam-1][ni]==2)
            if seam<h:
                row[seam]=int(C[seam][i]==0)-int(C[seam][ni]==3)
            if any(row): rows.append(row)
    return rows


def signed_path(rows,h):
    adj=[[] for _ in range(h)]
    pins=set()
    for row in rows:
        nz=[(j,x) for j,x in enumerate(row) if x]
        if len(nz)==1:
            pins.add(nz[0][0])
        elif len(nz)==2:
            (j,a),(k,b)=nz
            assert k==j+1 and abs(a)==abs(b)==1
            s=-a*b
            adj[j].append((k,s)); adj[k].append((j,s))
        else: assert not nz
    seen=set(); basis=[]; components=[]
    for start in range(h):
        if start in seen: continue
        signs={start:1}; stack=[start]; seen.add(start); dead=False
        while stack:
            j=stack.pop()
            dead |= j in pins
            for k,s in adj[j]:
                wanted=s*signs[j]
                if k in signs: dead |= signs[k]!=wanted
                else:
                    signs[k]=wanted; seen.add(k); stack.append(k)
        component={"rows":[j+1 for j in sorted(signs)],"live":not dead,
                   "signs":[signs[j] for j in sorted(signs)]}
        components.append(component)
        if not dead:
            vec=[signs.get(j,0) for j in range(h)]
            basis.append(vec)
    return basis,components


def reconstruct_strip(C,rho):
    h,w=len(C),len(C[0]); alpha=[]; beta=[]; prev=[0]*w
    for j in range(h):
        for i in range(w):
            c=C[j][i]; b=T[c]*rho[j]
            alpha.append(prev[i]+U[c]*b); beta.append(b)
            prev[i]=-prev[i]-4*E[c]*rho[j]
    return alpha+beta


def check_strip(C, antiperiodic=False):
    h,w=len(C),len(C[0])
    M=direct_matrix(C); R=reduced_strip(C)
    basis,components=signed_path(R,h)
    nullity=2*h*w-rank(M,2*h*w)
    assert nullity==h-rank(R,h)==len(basis), (C,nullity,basis)
    for rho in basis:
        x=reconstruct_strip(C,rho)
        assert all(dot(r,x)==0 for r in M), (C,rho)
        if w%2:
            assert all(-x[(h-1)*w+i]+V[C[h-1][i]]*x[h*w+(h-1)*w+i]==0 for i in range(w))
    if antiperiodic:
        A=direct_matrix(C,twist=-1)
        assert rank(A,2*h*w)==2*h*w, C
    return nullity,components


def rectangle_potentials(C,z):
    h,w=len(C),len(C[0])
    x=[0]+list(z[:w-1]); y=list(z[w-1:w-1+h])
    return [[T[C[j][i]]*(x[i]+y[j]) for i in range(w)] for j in range(h)]


def reduced_rectangle(C):
    h,w=len(C),len(C[0]); k=h+w-1
    rows=[]
    for j in range(h-1):
        for i in range(w-1):
            row=[]
            for s in range(k):
                z=[int(t==s) for t in range(k)]
                b=rectangle_potentials(C,z)
                row.append(int(C[j][i]==1)*b[j][i]+int(C[j][i+1]==2)*b[j][i+1]
                           +int(C[j+1][i]==0)*b[j+1][i]+int(C[j+1][i+1]==3)*b[j+1][i+1])
            if any(row): rows.append(row)
    return rows


def reconstruct_rectangle(C,z,gamma):
    h,w=len(C),len(C[0]); beta=rectangle_potentials(C,z)
    a=[[0]*w for _ in range(h)]; a[0][0]=gamma
    for i in range(w-1):
        a[0][i+1]=-a[0][i]-RIGHT[C[0][i]]*beta[0][i]-LEFT[C[0][i+1]]*beta[0][i+1]
    for j in range(h-1):
        for i in range(w):
            a[j+1][i]=-a[j][i]+V[C[j][i]]*beta[j][i]+U[C[j+1][i]]*beta[j+1][i]
    return [x for r in a for x in r]+[x for r in beta for x in r]


def check_rectangle(C, kernel=False):
    h,w=len(C),len(C[0]); k=h+w-1
    M=direct_matrix(C,periodic=False); R=reduced_rectangle(C)
    nullity=2*h*w-rank(M,2*h*w)
    reduced=k-rank(R,k)
    assert nullity==1+reduced<=h+w,(C,nullity,reduced)
    if kernel:
        import sympy as sp
        K=sp.Matrix(R).reshape(len(R),k) if R else sp.zeros(0,k)
        for vec in K.nullspace():
            z=list(vec); a=reconstruct_rectangle(C,z,0)
            assert all(dot(r,a)==0 for r in M)
        a=reconstruct_rectangle(C,[0]*k,1)
        assert all(dot(r,a)==0 for r in M)
    return nullity


def plaquette_identity():
    count=0
    for A,B,C,D in product(range(4),repeat=4):
        q=[1+E[A]-N[A],1-E[B]-N[B],1+E[C]+N[C],1-E[D]+N[D]]
        J=[int(A==1),int(B==2),int(C==0),int(D==3)]
        assert [q[i]-4*J[i] for i in range(4)]==[T[A],-T[B],-T[C],T[D]]
        count+=1
    return count


def main():
    p=argparse.ArgumentParser();p.add_argument('--output',required=True)
    p.add_argument('--stage',choices=['strip','all'],default='all')
    args=p.parse_args(); rng=random.Random(20261129)
    report={"arithmetic":"exact integers over Q; gcd-normalized elimination",
            "seed":20261129,"stage":args.stage,"plaquette_orientations":plaquette_identity(),
            "exhaustive_strip":[],"sampled_strip":[],"antiperiodic_cases":0}
    for h,w in [(1,1),(1,2),(1,3),(1,4),(2,1),(2,2),(2,3),(3,1)]:
        hist=Counter()
        for config in product(range(4),repeat=h*w):
            C=[list(config[j*w:(j+1)*w]) for j in range(h)]
            n,_=check_strip(C,antiperiodic=h*w<=4)
            hist[n]+=1
            if h*w<=4: report['antiperiodic_cases']+=1
        report['exhaustive_strip'].append({"width":h,"period":w,"cases":4**(h*w),"nullity_counts":dict(hist)})
        print('strip exhaustive',h,w,4**(h*w),flush=True)
    for h,w in [(3,3),(4,4),(5,6),(6,7)]:
        hist=Counter()
        for _ in range(40):
            C=[[rng.randrange(4) for i in range(w)] for j in range(h)]
            n,_=check_strip(C,antiperiodic=True); hist[n]+=1
            report['antiperiodic_cases']+=1
        report['sampled_strip'].append({"width":h,"period":w,"cases":40,"nullity_counts":dict(hist)})
        print('strip sampled',h,w,40,flush=True)
    examples={
        'independent_rows':[[0,3]*3 for _ in range(6)],
        'four_corner_vertex':[[1,1,1,2],[0,0,0,3]],
        'all_NE':[[0]*5 for _ in range(5)],
    }
    examples['one_orientation_defect']=[r[:] for r in examples['independent_rows']]
    examples['one_orientation_defect'][2][0]=1
    report['examples']={}
    for name,C in examples.items():
        n,comps=check_strip(C,antiperiodic=True)
        R=reduced_strip(C); basis,_=signed_path(R,len(C))
        report['examples'][name]={"orientations":[[NAMES[c] for c in r] for r in C],
            "nullity":n,"components":comps,"row_basis":basis,
            "reconstructed_basis":[reconstruct_strip(C,v) for v in basis]}
    if args.stage=='all':
        report['exhaustive_rectangles']=[];report['sampled_rectangles']=[]
        for h,w in [(1,1),(1,3),(2,2),(2,3),(3,1)]:
            hist=Counter()
            for config in product(range(4),repeat=h*w):
                C=[list(config[j*w:(j+1)*w]) for j in range(h)]
                n=check_rectangle(C);hist[n]+=1
            report['exhaustive_rectangles'].append({"rows":h,"columns":w,"cases":4**(h*w),"nullity_counts":dict(hist)})
            print('rectangle exhaustive',h,w,4**(h*w),flush=True)
        for h,w in [(3,3),(4,5),(5,6),(6,7)]:
            hist=Counter()
            for _ in range(30):
                C=[[rng.randrange(4) for i in range(w)] for j in range(h)]
                n=check_rectangle(C,kernel=True);hist[n]+=1
            report['sampled_rectangles'].append({"rows":h,"columns":w,"cases":30,"nullity_counts":dict(hist)})
            print('rectangle sampled',h,w,30,flush=True)
        report['sharp_rectangles']=[]
        for h,w in [(1,1),(2,2),(3,4),(4,5),(6,7),(8,10)]:
            C=[[((1,2),(0,3))[j%2][i%2] for i in range(w)] for j in range(h)]
            n=check_rectangle(C,kernel=True)
            assert n==h+w
            report['sharp_rectangles'].append({"rows":h,"columns":w,"nullity":n})
    report['status']='passed'
    report['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report['python']=sys.version.split()[0]
    Path(args.output).parent.mkdir(parents=True,exist_ok=True)
    Path(args.output).write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print('ALL EXACT CHECKS PASSED',flush=True)


if __name__=='__main__':main()
