from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path
from itertools import permutations
from flint import fmpq,fmpq_mpoly_ctx

from frac import Rat,R
A,m,k1,P,H,h04=map(Rat,R.gens());z=Rat(0);o=Rat(1)
def red(x):return x

def inv(x):return o/x

def mat3(a):
    i,j,k=a
    X=[[j[1]*k[2]-j[2]*k[1],i[2]*k[1]-i[1]*k[2],i[1]*j[2]-i[2]*j[1]],
       [j[2]*k[0]-j[0]*k[2],i[0]*k[2]-i[2]*k[0],i[2]*j[0]-i[0]*j[2]],
       [j[0]*k[1]-j[1]*k[0],i[1]*k[0]-i[0]*k[1],i[0]*j[1]-i[1]*j[0]]]
    det=red(sum((x*y[0] for x,y in zip(i,X)),z));print('det',det)
    assert not (det+(P-1)*fmpq(460759347,1024))
    idet=inv(det);return [[red(x*idet) for x in row] for row in X]

def parse(rows):
    out=[]
    prof=(A,m,k1,(41+16*A*k1-32*A*m-P)/16,H,h04)
    @lru_cache(None)
    def shape(ex):
        a=o
        for j,n in enumerate(ex): a*=prof[j]**n
        return a
    for row in rows:
        pol=defaultdict(lambda:z)
        for e,c in row: pol[tuple(e[:5])]+=shape(tuple(e[5:]))*fmpq(c)
        out.append({k:v for k,v in pol.items() if v})
    return out

def series_mul(f,g,limit):
    out=defaultdict(lambda:z)
    for (a,b),v in f.items():
        for (c,d),w in g.items():
            if a+c+2*(b+d)<=limit:out[a+c,b+d]+=v*w
    return {k:red(v) for k,v in out.items() if v}

def coefficient_block(rows,values,degree):
    @lru_cache(None)
    def mon(ex):
        if not any(ex):return {(0,0):o}
        j=next(i for i,t in enumerate(ex) if t);e=list(ex);e[j]-=1
        return series_mul(mon(tuple(e)),values[j],degree)
    out=[]
    for row in rows:
        sol=defaultdict(lambda:z)
        for ex,c in row.items():
            for key,v in mon(ex).items():
                if key[0]+2*key[1]==degree:sol[key]+=c*v
        out.append({k:red(c) for k,c in sol.items() if red(c)})
    return out

def lift(rows,order=6):
    cols=(2,3,1)
    jac=[[r.get(tuple(int(i==k) for i in range(5)),z) for k in cols] for r in rows];sol=mat3(jac[:3]);
    vals=[{(1,0):o},{},{},{},{(0,1):o}];rema=[{} for row in rows[3:]]
    for degree in range(0,order+1):
        raw=coefficient_block(rows,vals,degree)
        for b in range(degree//2+1):
            key=(degree-2*b,b);vs=[rr.get(key,z) for rr in raw];
            corr=[-red(sum((x*y for x,y in zip(block,vs)),z)) for block in sol]
            for c,i in zip(corr,cols):
                if c:vals[i][key]=c
            for j,rem in enumerate(rema,start=3):
                v=red(vs[j]+sum((x*y for x,y in zip(corr,jac[j])),z))
                if v:rem[key]=v
    assert all(b for val in [*vals[1:4],*rema] for a,b in val)
    assert all(a+2*b>=3 for a,b in vals[1]);
    rema=[{(a,b-1):v for (a,b),v in rem.items()} for rem in rema]
    block=rema[0];assert not block.get((0,0)) and not block.get((1,0));der=inv(block[0,1]);assert not (block[0,1]-fmpq(2849175,78608));print('H3/q,q=',block[0,1], 'H3/q,aa=',block.get((2,0)));ys={};
    def comp(val,n):
        @lru_cache(None)
        def ypow(b,n):
            if b==0:return o if n==0 else z
            return red(sum((v*ypow(b-1,n-i) for i,v in ys.items() if i<=n),z))
        return red(sum((v*ypow(b,n-a) for (a,b),v in val.items() if a<=n),z))
    for n in range(2,order-1): ys[n]=-red(comp(block,n)*der)
    allobs=[[comp(rem,n) for n in range(order-1)] for rem in rema];
    print('q/a^2',ys.get(2),'E/aq',vals[1].get((1,1)),flush=True)
    return allobs
