"""Formal y=1/(w-sigma*z) jets at lambda=-1."""
from collections import defaultdict
from functools import lru_cache
from math import prod
import spatial_curve_zero_fast_chart as C
from flint import fmpq,fmpq_mpoly_ctx
pro='A m k1 k2 P2 h30 h12 h03 h40 h22 h13 h04'.split()
ctx=fmpq_mpoly_ctx.get(tuple(['i','B','Ib','r','x','y','v']+pro))
G=ctx.gens();s,B,Ib,r,x,y,v=G[:7];pr=list(G[7:]);z=ctx.constant(0);one=ctx.constant(1)
def red(pol):
    return (pol%(s*s+1))%(B*Ib-1)
def laur(n):return (B if n>=0 else Ib)**abs(n)
A,m,k,_,_,H,b,g,*_=pr
pr[6]=k*A-2*A*m-fmpq(7,16)
pr[10]=g*(A*k-2*A*m+3*pr[6])-18*B
def mul(X,Y,n):return [red(sum((X[k]*Y[j-k] for k in range(j+1)),z)) for j in range(n+1)]
class Series:
    def __init__(self,R,M,N,n):
        U=[one]+[z]*n
        self.R=R;self.n=n
        self.Ri=[one]+[z]*n
        G=[one-s*M[0]]+[-s*q for q in M[1:]]
        RN=mul(R,N,n)
        for k in range(1,n+1):
            self.Ri[k]=red(-sum((R[j]*self.Ri[k-j] for j in range(1,k+1)),z))
            U[k]=(A if k==2 else z)+(2*s*RN[k-3] if k>=3 else z)
            G[k]+= -Ib*N[k-1]+(s*B*R[k-2] if k>=2 else z)
        self.kin=red(sum((U[k]*(n-k+1)*R[n-k]+2*G[k]*R[n-k] for k in range(n+1)),z))
        jets=[]
        for d,degree in ((M,-1),(N,0)):
            jets.append(d)
            for j in range(3):
                d=mul(U,[q*(j-degree-k) for k,q in enumerate(d)],n);jets.append(d)
        self.J=jets
    def row(self,row):
        n=self.n
        @lru_cache(None)
        def fun(e,pat):
            if not pat:
                if not e:return [one]+[z]*n
                return mul(self.R if e>0 else self.Ri,fun(e-(1 if e>0 else -1),()),n)
            j,k=pat[-1];tail=pat[:-1]+(((j,k-1),) if k>1 else ())
            return mul(self.J[j],fun(e,tail),n)
        return red(sum((co*fun(e,pat)[n-gap] for gap,e,pat,co in row if gap<=n),z))
def ind(row):
    # Formal single variation (R,M,N)=(1,M0,N0)+(x,y,v)*ycoord^r.
    bas=[];dif=[]
    for degree,q,d in ((-1,-3*s/2,y),(0,ctx.constant(fmpq(5,192)),v)):
        for k in range(4):
            bas.append(q);dif.append(d);q=red(q*(k-degree));d=red(d*(k-degree-r))
    t=z
    for gap,e,pat,a in row:
        if gap:continue
        t+=a*e*x*prod(bas[j]**k for j,k in pat)
        for i,(j,k) in enumerate(pat):
            t+=a*k*dif[j]*prod(bas[l]**(p-(i==q)) for q,(l,p) in enumerate(pat))
    return red(t)
