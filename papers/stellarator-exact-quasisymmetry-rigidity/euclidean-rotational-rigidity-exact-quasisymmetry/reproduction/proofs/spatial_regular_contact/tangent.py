from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq
from itertools import combinations
from functools import lru_cache
import unit_lift as U

K=fmpq_mpoly_ctx.get(('X','Y','Z','A','m','k1','P','H','h04'))
X,Y,Z,A,m,k1,P,H,h04=K.gens();zero=K.constant(0);one=K.constant(1)

def tangent(rows, p=1):
    def mapv(v):
        base=[A,m,k1,K.constant(p),H,h04];return v.num.compose(*base)/v.den.compose(*base)
    rows=[{k:mapv(v) for k,v in row.items()} for row in rows]
    nu=tuple(int(i==2) for i in range(5));nv=tuple(int(i==3) for i in range(5));
    b,c=rows[0][nu],rows[0][nv];d,e=rows[1][nu],rows[1][nv];det=b*e-c*d;assert det.is_constant() and det
    init=(X,Z,zero,zero,Y)
    def left(row,val,n):
        out=zero
        for ex,k in row.items():
            if sum(ex)!=n:continue
            t=k
            for i,expo in enumerate(ex):t*=val[i]**expo
            out+=t
        return out
    def eliminate(v):
        x=(c*v[1]-e*v[0])/det;y=(d*v[0]-b*v[1])/det
        return x,y,[g+row.get(nu,zero)*x+row.get(nv,zero)*y for g,row in zip(v,rows)]
    u,v,linear=eliminate([left(row,init,1) for row in rows]); assert not any(linear)
    first=(X,Z,u,v,Y);u2,v2,res=eliminate([left(row,first,2) for row in rows]);assert not any(res[:2])
    return res[2:]
