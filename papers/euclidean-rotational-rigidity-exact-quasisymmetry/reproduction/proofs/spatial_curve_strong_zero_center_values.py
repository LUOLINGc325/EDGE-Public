"""Univariate center equation and a multi-center test for a fixed effective profile."""
import sympy as sp
import spatial_curve_strong_zero_contact as lo

def run():
    d,g,f,H=map(lo.js.tr,lo.profile_constraints())
    sy=sp.symbols(' '.join(lo.js.names));S=dict(zip(lo.js.names,sy))
    b,u,v,A,m,k,h12,h03,h13 = [S[t] for t in ('W0','u1','M0','A','m','k1','h12','h03','h13')]
    hs=h12-A*k+2*A*m
    K=h03*(A*k-2*A*m+3*h12)-h13
    L=sp.expand(H-136*d).coeff(u);B=sp.expand((H-136*d).subs(u,0));D=d.subs(u,0)
    assert sp.expand(L-96*((8*hs+5)*b+24*A*h03))==0
    assert sp.expand(H-136*d-L*u-B)==0 and sp.degree(B,b)<=3
    assert sp.expand(B.coeff(b,3)+1536*K)==0
    assert sp.expand(d-4*u*u+18*b*u-D)==0
    assert sp.expand(D.coeff(b,2)-8*(3-hs))==0
    print('L',sp.factor(L),'B cubic leading',sp.factor(B.coeff(b,3)),flush=True)
    test={'A':1,'m':2,'k1':3,'P2':0,'k2':4,'h12':5,'h03':2,'h04':1,
          'h30':sp.Rational(85,24),'h13':sp.Rational(641,48),'h22':-sp.Rational(129,16),'h40':sp.Rational(3173,128)}
    pr={S[key]:value for key,value in test.items()};l,q,D,d,f,g=[p.subs(pr) for p in (L,B,D,d,f,g)]
    P=sp.Poly(4*q*q+18*b*l*q+D*l*l,b)
    V=sp.expand(f.diff(v)*g.subs(v,0)-g.diff(v)*f.subs(v,0))
    R=sp.Poly(sp.resultant(d,V,u),b)
    common=P.gcd(R)
    print('example degrees',P.degree(),R.degree(),'common center values',sp.factor(common.as_expr()),flush=True)
    assert common.monic().as_expr()==b-1
if __name__=='__main__':run()
