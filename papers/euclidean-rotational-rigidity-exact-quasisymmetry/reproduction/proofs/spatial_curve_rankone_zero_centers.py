"""Strong-parameter rank-one center count and a witness on the symmetric K=0 face."""
import sympy as s
import spatial_curve_strong_zero_contact as ct


def check():
    d,g,f,H=map(ct.js.tr,ct.profile_constraints())
    names=dict(zip(ct.js.names,s.symbols(' '.join(ct.js.names))))
    b,u,v,A,m,k,h30,h,g3,H4,E,h13,h04=[names[x] for x in
        ('W0','u1','M0','A','m','k1','h30','h12','h03','h40','h22','h13','h04')]
    t,y=s.symbols('t y')
    raw={A:0,h30:0}
    assert d.subs({**raw,b:0})==4*u**2
    assert H.subs({**raw,b:0,u:0})==3072*H4
    d,g,f,H=[s.expand(p.subs({**raw,u:t*b})) for p in (d,g,f,H)]
    D=s.cancel(d/b**2)
    K=3*g3*h-h13
    C=16*(96*h*h+48*h*t-60*h-96*E+34*t*t-123*t+26)
    assert s.expand(D-(4*t*t-18*t+8*(3-h)))==0
    assert s.expand(H-3072*H4-C*b*b+1536*K*b**3)==0
    print('center ratios',D,'cubic',s.factor(H.coeff(b,3)),'constant',H.coeff(b,0),flush=True)
    # On K=0 the coordinate y=1/b satisfies a monic quadratic after inverting h40.
    F=s.expand((f.diff(v)*g.subs(v,0)-g.diff(v)*f.subs(v,0)).subs(h13,3*g3*h))
    assert not F.has(v)
    degree=s.degree(F,b)
    Q=s.Poly(F,b)
    reversed_poly=sum(Q.nth(j)*y**(degree-j) for j in range(degree+1))
    witness={m:0,k:0,h:0,E:0,g3:0,h04:0,names['k2']:0,names['P2']:0,H4:1}
    d0=D.subs(witness);C0=C.subs(witness);H0=3072*y*y+C0
    spec=s.factor(reversed_poly.subs(witness))
    R=s.resultant(H0,spec,y);gcd=s.Poly(d0,t).gcd(s.Poly(R,t)).monic()
    assert gcd.degree()==0
    assert s.Poly(d0,t).gcd(s.Poly(C0,t)).degree()==0
    print('symmetric witness',spec,'resultant gcd',gcd.as_expr(),flush=True)

if __name__=='__main__':check()
