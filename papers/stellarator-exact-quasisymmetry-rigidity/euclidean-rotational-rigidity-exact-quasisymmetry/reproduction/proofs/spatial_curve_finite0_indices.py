from math import prod
import sympy as s
import spatial_curve_finite0_time as h
G=h.gen;P=h.P;z,b,t,u=G[:4];q=G[11];zero=h.zero;one=h.one
def sym(p):
    xs=s.symbols('z b t u L0 L1 L2 L3 M0 M1 M2 r '+' '.join(h.profile_names))
    return sum(s.Rational(str(a))*prod(x**int(i) for x,i in zip(xs,e) if i) for e,a in p.to_dict().items())
def run():
    rows=h.rows();img=list(G);img[0]=zero;img[4:12]=[b*(1-u),zero,zero,zero,b*(u-1)*t,zero,zero,zero]
    ff=rows[1][1].compose(*img);slot=12+list(h.profile_names).index('h22')
    assert ff.derivative(slot)==-2;img[slot]=(ff+2*G[slot])/2
    K=[2*b*(u*q+u-1),2*t,-2*one];mt=[K]
    for _,row in rows:
        a=row.derivative(2).compose(*img)
        p=-sum((row.derivative(4+j).compose(*img)*(2*b*u*q)**j for j in range(4)),zero)
        v=sum((row.derivative(8+j).compose(*img)*(2*b*u*q)**j for j in range(4)),zero)
        mt.append([a,p,v])
    sy=[[s.factor(sym(p)) for p in row] for row in mt]
    rr,bb,uu=s.symbols('r b u')
    mat=s.Matrix(sy)
    factor=4*bb**4*(2*rr*uu-3)*((rr+1)*uu-1)*((2*rr**2+2*rr-4)*uu**2+(6-rr)*uu-2)
    assert s.expand(mat[:3,:].det()-factor)==0
    D=(6-rr)**2+8*(2*rr**2+2*rr-4)
    assert s.expand(D-(17*rr**2+4*rr+4))==0
    assert s.factor(sym(ff).diff(s.symbols('t')) + 4*bb**3*(uu-1)**2*(2*uu-1))==0
    print('finite-strain base slope',-4*bb**3*(uu-1)**2*(2*uu-1))
    print('three-row indicial determinant',factor,'quadratic discriminant',s.factor(D))
if __name__=='__main__':run()
