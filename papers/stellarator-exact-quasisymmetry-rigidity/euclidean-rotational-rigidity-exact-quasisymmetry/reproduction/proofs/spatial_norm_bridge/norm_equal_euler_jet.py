"""Project true relative rows on the Euler coordinate, before curvature asymptotics."""
import sympy as S
from functools import cache
from norm_equal_y_boundary import raw,chi,c,n,J,iz,I
from pathlib import Path
ns=[n,*S.symbols('n1:5')]
as_=S.symbols('a0:5')
a=as_[0]
def d(f):
    return S.Add(*(S.diff(f,v)*w for grp in (ns,as_) for v,w in zip(grp,grp[1:])))
def reduce(e): return S.factor(S.cancel(e))
def jets():
    k=a/n
    k1=d(k)/n;k2=d(k1)/n
    o=-I*(1-2*ns[1]/(1-n)-a);o1=o+2*d(o);o2=2*o1+2*d(o1)
    return dict(L=1-n,M=-I*(1-n),w=1,K=k,K1=k1,K2=k2,K3=d(k2)/n,o=o,o1=o1,o2=o2)
def to_base(e):
    ee=S.symbols('A m k1 h12 h03')
    A,m,k1,h12,h03=ee
    return S.Poly(S.expand(e.subs(h12,(chi+4-4*A*m+2*A*k1)/2).subs(h03,(c-m*m)/(3*I))),J,iz,c,chi,m,A,k1)
@cache
def coefs(row):
    top=to_base(raw(row));p=jets()
    out={}
    for mon,exp in top.terms():
        q=reduce(exp.xreplace({s:p[str(s)] for s in exp.free_symbols if str(s) in p}))
        if q:out[mon]=q
    return out
def main():
    for row in 'DFT':
        ds=coefs(row)
        print(row,len(ds),flush=True)
        for mon,exp in ds.items():
            print(mon,exp,flush=True)
        pieces=to_base(raw(row)).gens
        full=sum((cf*S.prod(x**k for x,k in zip(pieces,mon)) for mon,cf in ds.items()),S.Integer(0))
        Path('norm_equal_euler_'+row+'.raw').write_text(str(full))
if __name__=='__main__':main()
