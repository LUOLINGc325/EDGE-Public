"""Exact jets with c squared equal to -1/16, for Q=ap and M."""
from collections import defaultdict
from functools import lru_cache
from math import prod
from flint import fmpq,fmpq_mpoly_ctx
import sympy as s
from spatial_curve_zero_norm import profile_names
pro=list(profile_names); names=['c','W0','M0','r']+['u%d'%j for j in range(1,8)]+['v%d'%j for j in range(1,8)]+pro
C=fmpq_mpoly_ctx.get(tuple(names));G=C.gens();c,W0,M0,r=G[:4];U=G[4:11];V=G[11:18];pars=G[18:];zero=C.constant(0);one=C.constant(1);rel=c*c+fmpq(1,16)
def red(x):return x%rel
def tr(forms):return s.sympify(str(forms).replace('^','**'),locals=dict(zip(names,s.symbols(' '.join(names)))))
def mul(a,b,N):return [red(sum((a[j]*b[k-j] for j in range(k+1)),zero)) for k in range(N+1)]
class series:
    def __init__(self,N,q,M):
        W=[W0]+[zero]*N
        for j in range(1,N+1):
            W[j]=red(-16*c*((pars[0] if j==1 else zero)+sum((W[k]*W[j-1-k] for k in range(j)),zero)-(one if j==5 else zero)
                             +(2*M[j-3] if j>=3 else zero)-sum((q[k]*(j-k)*W[j-k] for k in range(1,j)),zero))/j)
        L=[-q[j]+(W[j-1] if j else zero) for j in range(N+1)]
        self.J=[W]
        for d,nu in ((L,-1),(M,0)):
            self.J.append(d)
            for j in range(3):
                d=mul(q,[t*(nu+k-j) for k,t in enumerate(d)],N)
                self.J.append(d)
        self.N=N
    def v(self,rr,n):
        @lru_cache(None)
        def term(w,p):
            if w:return mul(self.J[0],term(w-1,p),self.N)
            if not p:return [one]+[zero]*self.N
            k,e=p[-1];pat=p[:-1]+(((k,e-1),) if e>1 else ())
            return mul(self.J[1+k],term(0,pat),self.N)
        return red(sum((b*term(w,p)[n-g] for g,w,p,b in rr if g<=n),zero))
