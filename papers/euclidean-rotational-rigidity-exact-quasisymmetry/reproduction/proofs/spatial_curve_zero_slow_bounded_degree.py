"""An integer slope, at most ten, at the bounded-strain slow zero shear pole."""
from math import prod,factorial
import sympy as s
import spatial_curve_polar_faces as f


def check():
    y,t=f.y,f.u;L=f.L[0];M=f.M[0];A=f.A
    z=f.profile
    raw=f.rows('weak')
    img=list(f.generators);img[20]=z['h03']*(A*z['k1']-2*A*z['m']+3*z['h12'])
    def spec(p):return p.compose(*img)
    def coeff(p,i,j):return f.coefficient(f.coefficient(p,0,i),1,j)
    D,F=raw[:2]
    D0=f.coefficient(spec(D),1,0)
    d0=4*A*z['m']-2*A*z['k1']+2*z['h12']-4
    d1=12*A*z['h03']
    d2=4*A*A*z['m']-2*A*A*z['k1']-4*A*z['h12']+5*A-6*z['h30']
    assert D0==3*L-f.L[1]+d0+d1*y+d2*y*y
    boundary=spec(f.residue('weak',raw,lambda p:p%t**6,4,2))
    assert not boundary%t**5
    W=f.coefficient(boundary,1,5)
    ig=list(f.generators);ig[3]=D0+f.L[1]
    W=W.compose(*ig);fact=y**6*L**2*(L**2+y**2*M**2)
    assert not W%fact
    G=W//fact
    assert all(sum(int(e[i]) for i in [0,2])<=2 and not any(e[i] for i in range(3,10))
               for e in G.to_dict())
    assert G.derivative(2).derivative(2)==196608
    assert G.derivative(0).derivative(2)==589824*A*z['h03']
    noodd=list(f.generators);noodd[17]=f.zero
    assert not f.coefficient(G.compose(*noodd),0,1)
    print('full boundary terms',len(G),'degree in (y,L)',max(int(e[0])+int(e[2]) for e in G.to_dict()),flush=True)

    yy=s.symbols('y',nonzero=True);aa,beta,chi,alpha=s.symbols('A beta chi alpha',nonzero=True)
    ell=beta+chi*yy+alpha*(1-(1+aa*yy*yy)**s.Rational(3,2))/yy**2
    residual=(1+aa*yy**2)*yy*s.diff(ell,yy)+(2-aa*yy**2)*ell+(3*aa*alpha-2*beta)-3*chi*yy+aa*beta*yy**2
    assert s.simplify(residual)==0
    h=s.symbols('h')
    a1=-s.Rational(3,8)*alpha*aa**2
    a2=s.Rational(1,16)*alpha*aa**3
    a3=-s.Rational(3,128)*alpha*aa**4
    assert s.expand(a1*a3-2*a2*a2-alpha**2*aa**6/1024)==0
    assert s.expand((2*98304*(-4*aa*h)+589824*aa*h)*a1-73728*alpha*aa**3*h)==0
    # Include t and t² strips at the same pseudo-degree as the exact boundary.
    V=spec(f.residue('weak',raw,lambda p:(p%y**7)%t**7,4,2))
    assert all(int(e[0])>=6 and int(e[1])>=5 for e in V.to_dict())
    lam,r,n=s.symbols('lam r n');pr=list(s.symbols(' '.join(f.profile_names)))
    a,m,k,_,_,h30,h,g,_,h22,_,_=pr
    pr[6]=lam/2+1+a*k-2*a*m
    pr[10]=g*(a*k-2*a*m+3*pr[6])
    l0=1-lam/2;vals=[1,1]+[l0*factorial(j) for j in range(4)]+[n,0,0,0]+pr
    def ev(p):
        return s.factor(sum(s.Rational(str(c))*prod(v**int(i) for v,i in zip(vals,e) if i)
                            for e,c in p.to_dict().items()))
    def jet(p):
        cl=sum(ev(p.derivative(j+2))*prod(k-r for k in range(1,j+1)) for j in range(4))
        cm=sum(ev(p.derivative(j+6))*prod(k-r for k in range(j)) for j in range(4))
        return s.factor(cl),s.factor(cm)
    base=ev(coeff(V,6,5));h22sol=s.solve(base,h22)[0]
    df,ff,vf=[jet(p) for p in (coeff(D,0,0),coeff(F,0,0),coeff(V,6,5))]
    assert df==(r+2,0) and s.expand(ff[1]-(r*r-lam*r-2*lam*lam+7*lam-6))==0
    assert vf[1]==0 and s.expand(ev(coeff(F,0,0)).diff(n)+(2*lam-3)*(lam-2))==0
    Vell=s.factor(vf[0].subs(h22,h22sol))
    dT=ev(coeff(D,0,1));vT=ev(coeff(V,6,6))
    pair=s.factor(((r+2)*vT-dT*Vell).subs(r,-lam-2))
    q=-2048*lam*(lam-2)**5*(lam-1)*(lam**2-8*lam+18)
    assert s.expand(pair-q)==0
    print('radial and torsion pivots',df[0],ff[1],'forcing',pair,flush=True)


if __name__=='__main__':
    check()
