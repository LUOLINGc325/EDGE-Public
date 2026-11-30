import spatial_curve_polar_faces as f
import sympy as s
from math import prod
r,b,u,a=s.symbols('r b u a');pr=list(s.symbols(' '.join(f.profile_names)));pr[0]=-b*b
pr[5]=b*b*(-u/2-2*(4*u-1)*a*a-2*b*pr[7]+pr[6]-1)
phys=f.rows('finite');V=f.residue('finite',phys,lambda v:v%f.y**5,8)
rows=[f.coefficient(phys[0],0,0),f.coefficient(phys[1],0,0),f.coefficient(V,0,4)]
P=b*u; vals=[0,b,b*(1-u),0,0,0]+[a*(-P)**j for j in range(4)]+pr
def eval0(poly):
 return s.expand(sum(s.Rational(str(co))*prod(v**int(n) for v,n in zip(vals,e) if n) for e,co in poly.to_dict().items()))
def matrix():
 out=[]
 for row in rows:
  p=s.Integer(0);v=s.Integer(0);n1=0;n2=1
  for j in range(4):
   p-=eval0(row.derivative(2+j))*(P*r)**j
   d=eval0(row.derivative(6+j));p+=d*n1;v+=d*n2
   n1,n2=P*(r-1)*n1-a*(-P)**j,P*(r-1)*n2
  out.append([s.factor(p),s.factor(v)])
 return out
def run():
    mat=matrix()
    h40=pr[list(f.profile_names).index('h40')]
    base=eval0(rows[2])
    def red(p):
        return s.factor(s.rem(s.expand(p),a*a-(4-9*u)/8,a))
    h=s.solve(red(base),h40)[0]
    mm=s.Matrix([[red(red(v).subs(h40,h)) for v in row] for row in mat])
    A=red(mm[0,0]*mm[1,1]-mm[0,1]*mm[1,0])
    B=red(mm[0,0]*mm[2,1]-mm[0,1]*mm[2,0])
    P=s.cancel(A/(-3*b**3*(r*u-3)))
    Q=s.cancel(B/(6144*a*b**3*(9*u-4)**2*(r*u-3)))
    R3=90*r**3-1189*r**2+3876*r-3456
    R5=35840*r**5-85080*r**4+297135*r**3-349218*r**2-668493*r+557928
    assert s.factor(s.resultant(P,Q,u)/((r-1)**2*R3*R5))==-13824
    assert all(s.Poly(v,r).is_irreducible for v in (R3,R5))
    assert s.factor(s.gcd(P.subs(r,1),Q.subs(r,1))/(2*u-1))==2
    print('branch 2 two angular minors up to units',P,Q)
    print('rational-index resultant',s.factor(s.resultant(P,Q,u)),'r=1 gcd',2*(2*u-1))
    m=s.Matrix([[v.subs(u,1) for v in row] for row in mat[:2]])
    q=s.cancel(m.det()/(b**3*(r-3)))
    U=s.symbols('U')
    coeff=s.rem(q,a*a-U,a)
    assert s.factor(s.discriminant(coeff,U))==64*(2*r-3)**2*(16*r*r-32*r+25)
    print('branch 1 first angular minor',s.factor(m.det()),'quadratic discriminant',s.factor(s.discriminant(coeff,U)))
if __name__=='__main__':run()
