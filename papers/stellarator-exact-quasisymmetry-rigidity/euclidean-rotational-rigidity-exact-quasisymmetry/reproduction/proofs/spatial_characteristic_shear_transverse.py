"""Exact generic-curvature obstruction at a transverse characteristic shear pole.

All source rows are reconstructed in physical curvature/torsion variables.
"""
from collections import defaultdict
from functools import lru_cache
from math import prod
from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp
from planar_axis_certificate import names, relation, a, ia, w, p, A, m, tau, torsions, ring, zero
from spatial_arclength_certificate import reduced_rows
from spatial_contact_certificate import torsion_index as ti

@lru_cache(None)
def source():
    sign=torsions[-1];gens=list(ring.gens());z=a*a
    def red(q):return (q%(sign*sign+1))%relation
    physD,physF,physT=reduced_rows();physF=(physF+5*ia**2*w*w*physD/3)%relation
    rates=[(0,a*p),(1,-ia*p),(2,A+w*w-2*z*tau),*[(3+j,gens[4+j]) for j in range(5)],*[(ti+j,v) for j,v in enumerate(torsions[1:6])]]
    def D(q):return red(sum((v*q.derivative(j) for j,v in rates),zero))
    sub=gens.copy();sub[2]=w-sign*z;sub[ti]=m+sign*(p-w)+tau
    for i in range(1,4):sub[ti+i]=D(sub[ti+i-1])
    pr=gens.copy();pr[names.index('m')]=zero;pr[names.index('h03')]=zero;pr[names.index('h12')]=A*pr[names.index('k1')]+ring.constant(59)/64
    result=[]
    for row,ht,zmax in zip((physD,physF,physT),(2,3,6),(1,2,4)):
        terms=[]
        for ee,c in red(red(row.compose(*sub)).compose(*pr)).to_dict().items():
            ee=tuple(map(int,ee));b=(ee[0]-ee[1])//2;h=ee[2];pe=ee[3:7];re=ee[ti:ti+4];params=ee[9:ti];sg=ee[-1]
            weight=h+sum((1+j)*n for j,n in enumerate(pe))+sum((j-1)*n for j,n in enumerate(re));assert weight<=ht
            zw=b+h+sum((1+j)*n for j,n in enumerate(pe))+sum((j-2)*n for j,n in enumerate(re));assert zw<=zmax
            if zw==zmax:assert not any(params)
            terms.append((b,h,pe,re,params,sg,zmax-zw,ht-weight,c))
        result.append(terms)
    return result

def indicial():
    q=sp.symbols('q');i=sp.I;cc=5*i/512;pr=sp.symbols(' '.join(names[9:ti]));j0=sp.Symbol('j0');cols=[]
    def falling(q,a):return (-1)**a*prod(q-k for k in range(a))
    for R in source()[:2]:
        pc=rc=0
        for z,h,pe,re,pp,sg,d,gap,c in R:
            if gap:continue
            coef=sp.Rational(str(c))*i**sg*j0**d*prod(v**a for v,a in zip(pr,pp) if a)
            def prodR(thetas):return 0 if any(thetas[2:]) else cc**sum(thetas)*(-1)**thetas[1]
            if sum(pe)==0:
                pc+=coef*prodR(re)*(-2*z)/(q+1)
                for k,n in enumerate(re):
                    if n:
                        remain=list(re);remain[k]-=1;rc+=coef*n*falling(q+2,k)*prodR(remain)
            if sum(pe)==1:
                k=pe.index(1);pc+=coef*falling(q,k)*prodR(re)
        cols.append((sp.factor(pc),sp.factor(rc)))
    return q,cols

N=7
@lru_cache(None)
def leading_source():
    return tuple(tuple(t for t in R if t[6]==0) for R in source()[:2])

def leading_coeff(P,R,order):
    i=sp.I
    def mul(a,b):return [sp.expand(sum(a[j]*b[k-j] for j in range(max(0,k-len(b)+1),min(len(a)-1,k)+1))) for k in range(min(N+1,len(a)+len(b)-1))]
    @lru_cache(None)
    def zn(k):
        c=[sp.S.One]
        for t in range(1,N+1):c.append(sp.expand(-sp.Rational(2*k,t)*sum(P[j]*c[t-j-1] for j in range(min(len(P),t)))))
        return c
    jets=[]
    for x in P,R:
        a=[list(x)]
        for _ in range(3):a.append([-j*v for j,v in enumerate(a[-1]) if j] or [0])
        jets.append(a)
    @lru_cache(None)
    def pack(k,pow1,pow2):
        a=zn(k)
        for js,powers in zip(jets,(pow1,pow2)):
            for arr,h in zip(js,powers):
                for _ in range(h):a=mul(a,arr)
        return a
    res=[]
    for row,ht in zip(leading_source(),(2,3)):
        val=0
        for z,h,pow1,pow2,pp,sg,d,gap,c in row:
            k=order-ht+h
            if k>=0:
                a=pack(z,pow1,pow2);val+=sp.Rational(str(c))*i**sg*(a[k] if k<len(a) else 0)
        res.append(sp.expand(val))
    return res

def verify():
    q,cols=indicial();matrix=sp.Matrix(cols);det=sp.factor(matrix.det());print('indicial',cols,'det=',det,flush=True)
    assert all(v.free_symbols <= {q} for row in cols for v in row)
    c=5*sp.I/512;assert leading_coeff([0],[0,c],0)==[0,0]
    A0=matrix.subs(q,0);b0=sp.Matrix(leading_coeff([0],[0,c],1));sol=list(A0.inv()*(-b0));assert sol==[3767*sp.I/1547, -sp.Rational(39815,594048)]
    A1=matrix.subs(q,1);b1=sp.Matrix(leading_coeff([sol[0]],[0,c,sol[1]],2));assert A1.rank()==1;ob=sp.expand(A1[0,1]*b1[1]-A1[1,1]*b1[0]);assert ob==-sp.Rational(3215670,1547)
    print('zeroth',A0.tolist(),list(b0),sol,'first',A1.tolist(),list(b1),'obstruction',ob,flush=True)
if __name__=='__main__':verify()
