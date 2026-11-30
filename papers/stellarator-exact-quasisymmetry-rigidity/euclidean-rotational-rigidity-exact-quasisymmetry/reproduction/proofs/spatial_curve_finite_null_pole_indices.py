from math import prod,factorial
from functools import lru_cache
import spatial_curve_zero_fast_chart as C
from flint import fmpq_mpoly_ctx,fmpq
import sympy as s
pro=C.profile_names
rt=fmpq_mpoly_ctx.get(tuple(['i','q','iq','r','X','Y','V']+list(pro)))
g=rt.gens();sg,q,iq,r,x,v,n=g[:7];p0=g[7:];zero=rt.constant(0);one=rt.constant(1)
def red(p):return (p%(sg*sg+1))%(q*iq-1)
@lru_cache(None)
def get_rows():
    d,f,t=C.rows();C.cut=lambda p:(p%C.t**3)%(C.sg*C.sg+1)
    V=C.elimin(C.cut(d),C.cut(f),C.cut(t))
    return (C.coefficient(d,1,0),C.coefficient(f,1,0),C.coefficient(V,1,2))
def matrix(k,hh,nn):
    D=get_rows()
    pr=list(p0);A,m,k1=pr[:3]
    pr[7]=sg*(m*m-k*iq**2)/3;pr[6]=hh+A*k1-2*A*m
    mb=[-sg*factorial(j) for j in range(4)];nb=[rt.constant(nn),rt.constant(-nn),zero,zero]
    mv=[sg*v];nv=[n]
    for i in range(3):
        mv.append(mv[-1]*(1-r+i));nv.append(nv[-1]*(-1-r+i))
    center=[q,zero,sg,*mb,*nb,*pr]
    variation=[q*x/2,zero,zero,*mv,*(a+b*x for a,b in zip(nv,nb))]
    rows=[[r,rt.constant(2),zero]]
    for row in D:
        out=zero
        for e,co in row.to_dict().items():
            for j,pow0 in enumerate(e[:11]):
                if not pow0 or not variation[j]:continue
                val=prod(a**int(p-int(i==j)) for i,(a,p) in enumerate(zip(center,e)) if p)
                out+=co*int(pow0)*val*variation[j]
        out=red(out);rows.append([out.derivative(i) for i in (4,5,6)])
    return rows
def sym(p):
    names=s.symbols('i q iq r X Y V '+' '.join(pro))
    return s.factor(sum(s.Rational(str(c))*prod(a**int(n) for a,n in zip(names,e) if n) for e,c in p.to_dict().items()))
def minors(M):
    ds=[]
    for omit in (3,2,1,0):
        a,b,c=[v for j,v in enumerate(M) if j!=omit]
        ds.append(red(a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])))
    return ds
def run():
    for k,hh,nn in ((fmpq(1,16),fmpq(5,4),0),(fmpq(185,912),fmpq(151,76),fmpq(-5,228))):
        M=matrix(k,hh,nn);print('branch',hh,flush=True)
        for j,row in enumerate(M):print(j,*map(sym,row),flush=True)
        D=minors(M);print('minors',*[sym(p) for p in D],flush=True)
        reduced=[]
        for polynomial in D:
            terms=list(polynomial.to_dict())
            degrees={e[:3] for e in terms}
            assert len(degrees)==1 and all(not any(e[4:]) for e in terms)
            core=s.Poly(sum(s.Rational(str(co))*s.Symbol('r')**int(e[3]) for e,co in polynomial.to_dict().items()),s.Symbol('r'))
            reduced.append(core)
        gcd=reduced[0]
        for core in reduced[1:]:gcd=gcd.gcd(core)
        assert gcd.degree()==0
        print('All three-column rank drops excluded for any nonzero q.',flush=True)
if __name__=='__main__':run()
