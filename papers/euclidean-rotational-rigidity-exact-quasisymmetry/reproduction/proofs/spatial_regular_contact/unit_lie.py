from collections import defaultdict
from pathlib import Path
import json
import sys
from flint import fmpq
import unit_field as B

def band(g):
    out=[{} for i in range(B.order+1)]
    for e,c in g.to_dict().items():out[B.weight(e)][e]=c
    return [B.ctx.from_dict(p) for p in out]

def evolve(field,res,last=6):
    fs=[band(f) for f in field]
    yield res
    for j in range(1,last+1):
        nextrow=[B.zero]*(B.order+1)
        for n,g in enumerate(band(res)):
            if not g: continue
            for i,parts in enumerate(fs):
                dg=g.derivative(i)
                if not dg:continue
                m=n-(B.wt[i-4] if i>=4 else 0)
                for k in range(max(0,-m),min(B.order,B.order-m)+1):
                    if parts[k]:nextrow[m+k]+=dg*parts[k]
        res=sum((B.red(g) for g in nextrow),B.zero)
        print('Lie',j,len(res),flush=True)
        yield res

def sample(g,w,l):
    D=4*l+w-1; coeffs=defaultdict(lambda:fmpq(0))
    for e,c in g.to_dict().items():
        coeffs[tuple(map(int,e[4:]))]+=c*fmpq(l)**int(e[0]-e[1])*fmpq(D)**int(e[2]-e[3]);
    return [[list(k),str(c)] for k,c in coeffs.items() if c]
