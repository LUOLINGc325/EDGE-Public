"""The two strict slow rank-one zero branches both require z asymptotic to Z/w^4."""
from math import prod,factorial
import sympy as s
import spatial_curve_polar_faces as f


def check():
    A,m,k,_,_,h30,h,g,H,E,h13,h04=f.params
    ig=list(f.generators);ig[10]=ig[15]=f.zero;ig[20]=3*h*g
    y,t=f.y,f.u;L,M=f.L,f.M
    raw=f.rows('weak')
    D=f.coefficient(raw[0].compose(*ig),1,0)
    assert D==3*L[0]-L[1]+2*h-4
    VV=f.residue('weak',raw,lambda p:p%t**6,4,2).compose(*ig)
    W=f.coefficient(VV,1,5);ii=list(f.generators);ii[3]=D+L[1]
    W=W.compose(*ii);unit=y**6*L[0]**2*(L[0]**2+y*y*M[0]**2)
    assert not W%unit
    G=W//unit
    assert G-G%y==786432*y*y*H
    print('bounded block',G-G%y,flush=True)
    raw=f.rows('strong')
    V=f.residue('strong',raw,lambda p:p%t**5,8)
    rows=[f.coefficient(a.compose(*ig),1,d) for a,d in zip(raw[:2]+[V],[0,0,4])]
    assert not rows[2]%y**6
    rows[2]=rows[2]//y**6
    assert all(not (p-p%y) for p in rows[:2])
    assert rows[2]-rows[2]%y==786432*y*y*M[0]**4*H
    l,r,n=s.symbols('l r n')
    pr=list(s.symbols(' '.join(f.profile_names)))
    den=5*l-6;jj=9*l*l-28*l+24
    N2=-jj/(16*den);pr[6]=-l*(3*l-4)*(6*l-17)/(4*den)
    L0=[(1-l/2)*factorial(i) for i in range(4)]
    N0=[n*prod(-l/2+j for j in range(i)) for i in range(4)]
    vals=[0,0,*L0,*N0,*pr]
    def red(expr):
        p,d=s.fraction(s.cancel(expr));return s.factor(s.rem(p,n*n-N2,n)/d)
    def at(p):
        return sum(s.Rational(str(c))*prod(v**int(k) for v,k in zip(vals,e) if k)
                   for e,c in p.to_dict().items())
    mat=[]
    for p in rows[:2]:
        a=b=0;mi,mj=0,1
        for i in range(4):
            a+=at(p.derivative(2+i))*prod(h-r for h in range(1,i+1))+at(p.derivative(6+i))*mi
            b+=at(p.derivative(6+i))*mj
            mi,mj=(-l/2+i-r)*mi+N0[i],(-l/2+i-r)*mj
        mat.append([red(a),red(b)])
    det=red((mat[0][0]*mat[1][1]-mat[0][1]*mat[1][0]).subs(r,2))
    Q=540*l**5-2337*l**4+3256*l**3-960*l*l-960*l+384
    assert s.cancel(det*den**2/(-3*Q))==1
    assert all(c<0 for c in s.Poly(Q.subs(l,-2-l),l).all_coeffs())
    assert pr[6].subs(l,-4)==-s.Rational(328,13)
    print('coupled block',rows[2]-rows[2]%y,'order two determinant',det,flush=True)
    # The ordinary critical M=o(w) center is a proper graph even on h03=h13=0.
    V=f.residue('strong',raw,lambda p:p%y**7,4).compose(*ig)
    vals=[1,t,2,2,4,12,0,0,0,0,*f.params]
    for a in range(len(vals)):vals[a]=f.ring.constant(vals[a]) if isinstance(vals[a],int) else vals[a]
    vals[16]=-80*t*t
    base=f.coefficient(V,0,6).compose(*vals)
    slope=base.derivative(19)
    assert slope and slope==f.coefficient(slope,1,min(e[1] for e in slope.to_dict()))*t**min(e[1] for e in slope.to_dict())
    print('critical center h22 pivot',slope,flush=True)

if __name__=='__main__':check()
