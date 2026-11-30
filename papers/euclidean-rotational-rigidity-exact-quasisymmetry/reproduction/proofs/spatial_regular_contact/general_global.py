from pathlib import Path
from collections import defaultdict
from itertools import combinations
import json,sys
from flint import fmpq,fmpq_mpoly_ctx
import general_field as F

K=fmpq_mpoly_ctx.get(('L','D','k','A','m','k1','H','h04')); L,D,k,A,m,k1,H,h04=K.gens();z=K.constant(0);o=K.constant(1)
def pack(poly):return [[list(map(int,e)),str(c)] for e,c in poly.to_dict().items()]
def unpack(seq):return K.from_dict({tuple(e):fmpq(c) for e,c in seq});

def clear(poly):
    terms=poly.to_dict(); mins=[min([0,*[e[j]-e[j+1] for e in terms]]) for j in (0,2,4)];out=defaultdict(dict)
    for e,c in terms.items():out[tuple(map(int,e[6:10]))][tuple(int(e[j]-e[j+1]-v) for j,v in zip((0,2,4),mins))+tuple(map(int,e[10:]))]=c
    return {k:K.from_dict(r) for k,r in out.items()}

def det(a,b,c):return a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0]);

def solve(rows):
    cols=[tuple(int(j==i) for j in range(4)) for i in range(4)];lin=[[r.get(c,z) for c in cols] for r in rows];angles=[g[1:] for g in lin];M=angles[:3];di=det(*M);print('initial det terms',len(di),flush=True);v0=[-r[0] for r in lin[:3]]
    nums=[det(*[[v0[t] if j==i else v for j,v in enumerate(row)] for t,row in enumerate(M)]) for i in range(3)];g=di
    for p in nums:g=g.gcd(p)
    base=[p/g for p in [di,*nums]];print('first correction reduced denominator',base[0].factor(),'nums',[(len(p),p.degrees()[:3]) for p in base[1:]],flush=True)
    assert all(not sum((a*b for a,b in zip(v,base)),z) for v in lin)
    return base,angles

def coefficient_data(rows,base):
    qu=[]
    for row in rows:
        h=z
        for ex,p in row.items():
            if sum(ex)!=2:continue
            v=p
            for i,n in enumerate(ex):v*=base[i]**n
            h+=v
        qu.append(h)
    return qu

def normalize(rows,basis,base,angles,qu):
    ia,ib,ic=basis;M=[angles[i] for i in basis];di=det(*M);ans=[]
    for j in range(len(rows)):
        if j in basis:continue
        sv=angles[j]; ds=[di,-det(sv,M[1],M[2]),-det(M[0],sv,M[2]),-det(M[0],M[1],sv)]
        g=di
        for v in ds[1:]:g=g.gcd(v)
        ds=[v/g for v in ds];print('second correction multipliers',basis,j,[len(v) for v in ds],flush=True)
        f=sum((v*qu[i] for v,i in zip(ds,(j,*basis))),z);assert f
        # Divide k,k−1 and L,D; all are units on the actual nonconstant generic orbit.
        for factor in (L,D,k,k-1):
            while not f%factor:f//=factor
        # Every other factor of the pivot is removable only after the pivot is certified generically nonzero.
        while True:
            c=f.gcd(di)
            if c.is_constant():break
            f//=c
        print('normalized',basis,j,len(f),f.degrees()[:3],flush=True)
        ans.append(f/f.leading_coefficient())
    return di,ans


def constraints():
    field, residual = F.build()
    rows = [clear(row) for row in F.evolve(field, residual, 7)]
    base, angles = solve(rows)
    quadratic = coefficient_data(rows, base)
    return normalize(rows, (0, 1, 2), base, angles, quadratic)
