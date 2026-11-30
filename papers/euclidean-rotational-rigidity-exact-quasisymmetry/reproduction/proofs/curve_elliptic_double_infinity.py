"""Remaining two-double poles of an elliptic curvature coordinate, including nonsquare z."""
from curve_elliptic_nonsquare import *
def main():
    K=p*p+q*q
    zsecond=zj(X(X(z)))
    assert s.factor(zsecond.as_expr()-4*c*d*K/b**2)==0
    ms=zj(M2);ds=zj(X(M2))
    a0=s.solve(ms.coeff_monomial(1),A)[0];e0=s.solve(ms.coeff_monomial(R),E)[0]
    assert s.factor(e0-c*K/(b*f*q))==0
    d0=-b*b/(32*c*K)
    assert s.factor(ds.coeff_monomial(1).subs({E:e0,d:d0})-b*f/(8*q))==0
    print('elliptic noneven curvature: zero velocities force Ef nonzero, derivative common residual bf/(8q)',flush=True)
    y,yy,j,e,H0,H1,r0,C,f0=s.symbols('y yy j e H0 H1 r0 C f0',nonzero=True)
    zz=C*(y*y-r0*r0);D=zz*(H0+H1*zz);wv=e+f0*y+j*yy
    def xe(form):return s.rem(yy*s.diff(form,y)+s.diff(D,y)*s.diff(form,yy)/2,yy*yy-D,yy)
    N=xe(wv)-wv*wv-A+zz*zz
    def ends(form):return s.Poly(s.rem(s.expand(form.subs(yy,0)),y*y-r0*r0,y),y)
    assert s.factor(ends(N).nth(1)-j*C*H0+2*e*f0)==0
    assert s.factor(ends(xe(N)).nth(0)+2*f0*j*C*H0*r0**2)==0
    print('elliptic even curvature with two distinct roots: incompatible zeroth and derivative conditions',flush=True)
if __name__=='__main__':main()
