"""Comparable shear, vanishing Euler first integral, one sign. Run from a clean directory."""
from pathlib import Path
import sympy as S
from norm_equal_divisor_certificate import certify as previous
from norm_equal_euler_jet import coefs,ns,as_,n,I
from norm_equal_y_boundary import face,J,iz,m,h as hp,chi
from norm_equal_full_primary import rawfull,symbolic
from norm_equal_euler_first import main as first, u as fvU,C as fvC,y as fvy
from norm_equal_euler_jet import main as euler_exports
def sign_normal():
    u=symu=S.symbols('u');fs=coefs('F');zeta=S.symbols('q');n0=n-4*zeta/(1+16*u)
    jj=[n0]
    for i in range(3):jj.append(n0*zeta*S.diff(jj[-1],zeta))
    shifts=[S.diff(v,zeta).subs(zeta,0) for v in jj]
    base={a:0 for a in (*ns[1:],*as_[1:])};base[as_[0]]=-n
    gj,gi,g0,gc=[fs[k] for k in ((1,0,0,0,0,0,0),(0,1,0,1,0,0,0),(0,1,0,0,0,0,0),(0,0,1,0,0,0,0))]
    shape=u*gj+chi*gi+g0;cs=2*((16*n-4)*u+n-1)
    diff=sum(shifts[i]*(shape.diff(ns[i])-shape.diff(as_[i])) for i in range(4)).subs(base)+gc.subs(base)
    N=128*n**3*u+8*n**3-320*n*n*u-32*n*n-96*n*u+25*n+512*u-1
    assert S.cancel(diff.subs(chi,cs)/I-4*N/((n-1)*(16*u+1)))==0
    F=128*n*n*u+8*n*n-64*n*u-16*n-256*u+5
    Q=32*n**3-216*n**2+378*n-185
    assert S.gcd(S.resultant(F,N,u),(2*n-1)*Q).is_number
    assert S.gcd(N.subs(u,0),8*n*n-16*n+5).is_number
    print('two signs exclude every regular z=0 endpoint',flush=True)
def single():
    sy,(V,H,C)=symbolic();v,h,k,x,t,Y,P=sy
    for poly,deg in zip(rawfull(),(3,2,4)):
        assert max(2*mm[0]+mm[1]+mm[2]+mm[4] for mm in poly.to_dict())<=deg
    s,u,rr,l,b,par=S.symbols('s u r l b par')
    tt=1/(1-n);Q=32*n**3-216*n*n+378*n-185
    Ru=-(8*n*n-16*n+5)/(128*n*n-64*n-256)
    cs=2*((16*n-4)*u+n-1)
    sub={v:0,h:-2*tt*n,k:tt,x:-1/(8*u),t:tt,Y:0,P:2+cs/2}
    N=(4-16*n*(1-s))/(1+16*u);A=-N+n*s/u
    dt=tt**2*N;dk=tt**2*N*(1-2*n*s)
    dh=2*tt*A-2*n*dt;dv=2*tt*n*s*dk;dx=1/(8*u*u)
    half=[];cubic=[]
    for poly,rhs in [(V,2*tt*n*s*dv),(C,0)]:
        grads=[S.factor(poly.diff(i).subs(sub)) for i in (v,h,k,x,t)]
        L=S.factor((sum(c*q for c,q in zip(grads,(dv,dh,dk,dx,dt)))-rhs).subs(u,Ru))
        half.append(S.fraction(S.factor(L.subs(n,S.Rational(1,2))))[0])
        mpol=S.rem(S.fraction(L)[0],Q,n);cubic.append(S.resultant(mpol,Q,n))
    assert S.gcd(*half).is_number and S.gcd(*cubic).is_number
    print('both physical normals jointly have no fractional simple-residue motion',flush=True)
    small={k:tt,t:tt,h:2*tt*n*(s-1),v:0,Y:0,P:n+1}
    cx=S.factor(C.subs(small).diff(x));assert S.Abs(S.resultant(S.fraction(cx)[0],8*n*n-16*n+5,n))==2880
    X=S.symbols('X');sub={v:-2*rr*(1+2*rr)*t*t,h:-2*t,k:(1+2*rr)*t,x:X,t:t,Y:0,P:2-3/(2*X)}
    extra=S.factor(S.expand(C.subs(sub,simultaneous=True)).coeff(t,4)-3*(2*rr+1)*(2*rr+3)/4)
    print("fourth-weight difference",extra,flush=True)
    assert extra==0
    q=S.symbols('q')
    fd=face('F',s-1,-I*(2+2*rr-s)).subs({m:0,hp:0,J:q,iz:1,chi:0,n:1-(12-16*s)*q})
    lead=S.cancel(fd.diff(q).subs(q,0)/I)
    assert S.expand(lead.subs(rr,s)+12*(8*s*s+12*s+3))==0
    assert S.expand(lead.subs(s,S.Rational(3,4))+18*(8*rr+5))==0
    print('all three singular base endpoints and full angular weights checked',flush=True)
    ch=cs.subs(u,Ru);eps=S.fraction(S.factor(ch-par))[0];qr=544*par**3-452*par**2-152*par+141
    assert S.cancel(S.resultant(Q,eps,n)/qr).is_number
    assert S.factor(ch.subs(n,S.Rational(1,2)))==-S.Rational(33,32)
    unique=S.subresultants(Q,eps,n)[-2];assert S.degree(unique,n)==1 and S.gcd(unique.diff(n),qr).is_number
    assert S.gcd(qr*(32*par+33),par*(2*par+3)*(2*par*par-3)).is_number
    print('one residue of zJ for each fixed profile',flush=True)
    from contextlib import redirect_stdout
    from io import StringIO
    with redirect_stdout(StringIO()):
        euler_exports();first()
    dd=1+16*u;dz=n-b;js=[n]
    for j in range(3):js.append(S.factor(n*(n-b)*S.diff(js[-1],n)))
    vec={**dict(zip(ns,js)),fvU:u+dd*dz/4,fvC:(l-dd/4)*dz,fvy:0,chi:2*(dd*b-4*u-1)}
    law=S.factor(S.sympify(Path('norm_equal_first_F.raw').read_text()).subs(vec,simultaneous=True)/I)
    G=S.groebner(S.Poly(S.fraction(law)[0],n).all_coeffs(),l,b,u,order='lex')
    a=768*u*u-672*u-5
    assert G.reduce(S.expand((b-1)*a))[1]==0
    assert S.gcd(S.fraction(S.factor(a.subs(u,Ru)))[0],(2*n-1)*Q).is_number
    assert S.groebner([*G,b-1,u],l,b,u,domain=S.QQ).reduce(l-S.Rational(5,112))[1]==0
    tail={v:-12,h:0,k:-5,x:-S.Rational(14,5),t:-1,Y:-S.Rational(23,112),P:2}
    assert C.subs(tail)==S.Rational(93,20)
    # For C0=Gamma !=0 the actual F coefficient is 112i Gamma (2n-3).
    assert S.expand(face('F',0).subs({J:1,iz:0,m:1,hp:0})/I-112*(2*n-3))==0
    assert (2*n-1).subs(n,S.Rational(3,2))*Q.subs(n,S.Rational(3,2))!=0
    # Gamma=C0=0, u>0 needed on a real physical axis. The solution set has x>0.
    theta=S.symbols('theta');xu=S.factor(-1/(8*Ru))
    px=5*theta**3-124*theta**2+900*theta-1632
    assert S.cancel(S.resultant(Q,S.fraction(S.factor(xu-theta))[0],n)/px).is_number
    assert xu.subs(n,S.Rational(1,2))==32 and all(S.Poly(-px.subs(theta,-theta),theta).all_coeffs()[j]>0 for j in range(4))
    print('affine norm nonconstant-slope obstruction and 93/20 residual; constant slopes with real J excluded',flush=True)
if __name__=='__main__':
    previous()
    sign_normal()
    single()
