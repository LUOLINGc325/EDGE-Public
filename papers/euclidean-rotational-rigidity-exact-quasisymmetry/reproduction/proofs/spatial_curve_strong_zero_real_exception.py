"""Eliminate the possible h03=m=k1=0 direction using real conjugation."""
import sympy as s
import spatial_curve_strong_zero_contact as lo

def run():
    d,g,f,H=map(lo.js.tr,lo.profile_constraints())
    p=dict(zip(lo.js.names,s.symbols(' '.join(lo.js.names))))
    b,u,v,A,m,k,h03,h04,h12,h13,h22,h30=[p[n] for n in ('W0','u1','M0','A','m','k1','h03','h04','h12','h13','h22','h30')]
    sub={m:0,k:0,h03:0,v:0,h12:s.Rational(19,8)}
    assert s.expand(d.subs(sub)-(4*u*u-18*b*u+5*b*b+21*A+24*h30))==0
    assert s.expand(f.subs(sub)-(48*b*b*h04-24*b*h13-31*s.Rational(19,8)+8*h22+38))==0
    assert s.expand(g.subs(sub)-((A+b*b)*(384*b*h04-96*h13)+10*b-u))==0
    t,j,x=s.symbols('t j x')
    phi=lambda t:8734*t*t-7469*t+3235
    F=lambda t:(4*t*t-18*t+5)/phi(t)
    G=lambda t:(t-10)**2*phi(t)/(2340-phi(t))**2
    num=lambda a:s.cancel(a).as_numer_denom()[0]
    div=s.factor(num(F(t)-F(j))/(t-j))
    jj=5*(6146*t+4177)/(2*(63668*t-15365))
    assert s.cancel(div.subs(j,jj))==0 and s.degree(div,j)==1
    p2=127336*t*t-61460*t-20885
    p4=45723830861700627460*t**4-80217429040199039820*t**3+55890459905062114541*t**2-23549878767460524710*t+5659229684419681025
    assert s.cancel(num(G(t)-G(jj))/(phi(t)*p2*p4))==-1
    assert s.discriminant(p2,t)>0
    R=8786193537522155258331787767808*x*x+78273777057876360608680928162176*x+1919750815081232116749259579123
    ans=s.Poly(s.resultant(p4,num(G(t)-x),t),x).primitive()[1]
    assert ans==s.Poly(R**2,x).primitive()[1]
    print('real involution',jj,'quadratic real roots',s.discriminant(p2,t)>0,flush=True)
    print('remaining resultant for nonnegative G',R,'all coefficients positive',all(a>0 for a in s.Poly(R,x).all_coeffs()),flush=True)
if __name__=='__main__':run()
