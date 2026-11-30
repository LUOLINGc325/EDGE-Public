"""A finite w,p, z=0 torsion pole with nonzero zJ has two extra real profile constraints."""
from math import prod
import sympy as s
import spatial_curve_polar_faces as p
def check():
    r,b,u,c=s.symbols('r b u c');pr=list(s.symbols(' '.join(p.profile_names)))
    _,_,_,_,_,H,h,g,hh,e,k,d=pr
    pr[0]=-b*b;dd=-u-4*(4*u-1)*r
    pr[5]=b*b*(dd-4*b*g+2*h-2)/2
    W=p.residue('finite',p.rows('finite'),lambda v:v%p.y**5,8)
    assert set(e[0] for e in W.to_dict())=={4}
    vals=[1,b,b*(1-u),0,0,0]+[c*(-b*u)**j for j in range(4)]+pr
    out=s.expand(sum(s.Rational(str(q))*prod(v**int(j) for v,j in zip(vals,exp) if j) for exp,q in W.to_dict().items()))
    out=s.rem(out,c*c-r,c)
    a1=s.expand(out.subs(u,1)/(32768*r*r));a2=s.cancel(out.subs(r,(4-9*u)/8)/(384*(9*u-4)**2))
    v1=(324*b**4*g**2-72*b**4*d-288*b**3*g*h+864*b**3*g*r+216*b**3*g+48*b**3*k+
        48*b*b*h*h-288*b*b*h*r-72*b*b*h-24*b*b*e+560*b*b*r*r+280*b*b*r+35*b*b+24*hh)
    v2=(432*b**4*g**2-96*b**4*d-384*b**3*g*h-1728*b**3*g*u*u+1296*b**3*g*u+64*b**3*k+
        64*b*b*h*h+576*b*b*h*u*u-432*b*b*h*u-32*b*b*e+
        1296*b*b*u**4-1944*b*b*u**3+897*b*b*u*u-208*b*b*u+64*b*b+32*hh)
    assert s.expand(a1-v1)==0 and s.expand(a2-v2)==0
    print('Two leading fourth-order equations, with unit h40 and pure-imaginary h13 coefficients, verified.')
if __name__=='__main__':check()
