"""The angular matrix and the nonzero pure t^2 obstruction for the strict slow polar family."""
from math import factorial,prod
import sympy as s
import spatial_curve_polar_faces as f


def check():
    l,r,n=s.symbols('l r n')
    pr=list(s.symbols(' '.join(f.profile_names)))
    A,m,k=pr[:3];g=pr[7];h22=pr[9]
    den=5*l-6;q=9*l*l-28*l+24
    rr=-q/(16*den)
    hs=((16*l-8)*rr+l+2)/2
    pr[6]=hs+A*k-2*A*m
    pr[10]=g*(A*k-2*A*m+3*pr[6])
    L=[(1-l/2)*factorial(j) for j in range(4)]
    N=[n*prod(-l/2+k for k in range(j)) for j in range(4)]
    vals=[1,1,*L,*N,*pr]
    def red(e):
        p,d=s.fraction(s.cancel(e))
        return s.factor(s.rem(p,n*n-rr,n)/d)
    def ev(p,j,k):
        return red(sum(s.Rational(str(c))*prod(a**int(x) for a,x in zip(vals,e) if x)
                       for e,c in p.to_dict().items() if int(e[0])==j and int(e[1])==k))
    raw=f.rows('strong')
    V=f.residue('strong',raw,lambda p:(p%f.y**8)%f.u**7,8)
    ds=ev(V,6,4);H=s.solve(ds,h22)[0]
    assert not ev(raw[0],0,0) and not ev(raw[1],0,0)
    mat=[];src=[]
    for p,i,j in ((raw[0],0,0),(raw[1],0,0),(V,6,4)):
        assert not ev(p,i,j+1)
        a=b=s.Integer(0);mi=s.Integer(0);mj=s.Integer(1)
        for d0 in range(4):
            a+=ev(p.derivative(2+d0),i,j)*prod(h-r for h in range(1,d0+1))
            dm=ev(p.derivative(6+d0),i,j)
            a+=dm*mi;b+=dm*mj
            mi,mj=(-l/2+d0-r)*mi+N[d0],(-l/2+d0-r)*mj
        mat.append([red(a.subs(h22,H)),red(b.subs(h22,H))])
        src.append(ev(p,i,j+2).subs(h22,H))
    def minor(i,j):
        return red(mat[i][0]*mat[j][1]-mat[i][1]*mat[j][0])
    M=minor(0,1);P=minor(0,2)
    M=s.cancel(M*4*den**2/(-3*(r+2)))
    P=s.cancel(P*den**4/(384*n*(r+2)*q**2))
    R=s.factor(s.resultant(M,P,r))
    c,fac=s.factor_list(R)
    assert sorted(s.degree(p,l) for p,e in fac)==[1,1,5,11]
    for p0,_ in fac:
        cs=s.Poly(p0.subs(l,-l),l).all_coeffs()
        assert all(c>0 for c in cs) or all(c<0 for c in cs)
    print('angular radical degrees',sorted(s.degree(p,l) for p,e in fac),'all nonzero on l<0',flush=True)
    mu=-l-2
    m0=red((mat[0][0]*mat[1][1]-mat[1][0]*mat[0][1]).subs(r,mu))
    m1=red((mat[0][0]*mat[2][1]-mat[2][0]*mat[0][1]).subs(r,mu))
    m2=red((mat[1][0]*mat[2][1]-mat[2][0]*mat[1][1]).subs(r,mu))
    C=red(m0*src[2]-m1*src[1]+m2*src[0])
    Q=5832*l**10-113184*l**9+790326*l**8-2480283*l**7+1833912*l**6+12546160*l**5-48769056*l**4+86186336*l**3-85767552*l**2+46376448*l-10598400
    assert s.cancel(C*den**5/(l*(l-4)*(l-1)*q**2*Q))==-24
    assert s.Poly(Q,l).is_irreducible
    assert s.cancel(hs+l*(3*l-4)*(6*l-17)/(4*den))==0
    print('pure t² source up to units',Q,'irreducible over Q',s.Poly(Q,l).is_irreducible)


if __name__=='__main__':
    check()
