"""Primary angular fractional indicial roots and quadratic compatibility."""
import spatial_curve_polar_faces as f
import sympy as s
from math import prod
from functools import lru_cache
b=s.symbols('b',nonzero=True); rr=s.symbols('r'); J=s.symbols('v')
pr=list(s.symbols(' '.join(f.profile_names)))
pr[0]=-b*b;pr[7]=pr[10]=0
def center(n):
 q=pr.copy();h=q[6];e=q[9];d=q[11]
 q[5]=b*b*(h-s.Rational(3,2)-6*n*n)
 q[8]=3*b**4*d-2*b*b*h*h+12*b*b*h*n*n+3*b*b*h+b*b*e-b*b*(560*n**4+280*n**2+35)/24
 return [0,b,*[0]*4,*[n*(-b)**j for j in range(4)],*q]
def sources():
 D,F,T=f.rows('finite')
 E=f.residue('finite',(D,F,T),lambda p:p%f.y**5,8)
 assert all(e[0]==4 for e in E.to_dict())
 return [f.coefficient(D,0,0),f.coefficient(F,0,0),f.coefficient(E,0,4)]
def derivs(poly,v):
 c=tuple(v)
 @lru_cache(None)
 def mon(e):return prod(g**int(k)for g,k in zip(c,e)if k)
 def eval0(p):return s.factor(sum(s.Rational(str(co))*mon(tuple(e))for e,co in p.to_dict().items()))
 return ([eval0(poly.derivative(i))for i in range(10)],[[eval0(poly.derivative(i).derivative(j))for j in range(10)]for i in range(10)])
def pert(n,r,u,h):
 l=[(0,-b*u,0)];nn=[(n,h,0)]
 for j in range(3):
  _,t,q=l[-1];l.append((0,b*r*t,b*(2*r*q+u*r*t)))
  a,t,q=nn[-1];nn.append((-b*a,b*((r-1)*t-u*a),b*((2*r-1)*q+u*(r-1)*t)))
 ls=[(0,0,0),(b,0,0)]+l+nn
 return [[j[i] for j in ls]for i in [1,2]]
def analyze(n,r):
 ve=center(n);der=[derivs(z,ve)for z in sources()]
 def lines(q,u,d):
  vv,qq=pert(n,q,u,d);out=[];fore=[]
  for g,h in der:
   out.append(s.factor(sum(v*j for v,j in zip(g,vv))))
   fore.append(s.factor(sum(v*j for v,j in zip(g,qq))+sum(h[i][j]*vv[i]*vv[j]/(2 if i==j else 1)for i in range(10)for j in range(i,10))))
  return s.Matrix(out),s.Matrix(fore)
 M=lines(r,1,0)[0].row_join(lines(r,0,1)[0]);print('r',r,'angular',M.applyfunc(s.factor),flush=True)
 mm=s.factor(M.extract([1,2],[0,1]).det());print('last determinant',mm,flush=True)
 for i in range(3):
  x,y=M[i,0],M[i,1]
  if y and (y/b**2).is_number:break
 else:raise AssertionError
 sl=s.factor(-x/y);print('kernel',sl,flush=True)
 sq=lines(r,1,sl)[1];H=lines(2*r,1,0)[0].row_join(lines(2*r,0,1)[0]).row_join(sq)
 h=s.factor(H.det());print('second-order incompatibility',h,flush=True)
if __name__=='__main__':
 analyze(s.I/2,s.Rational(3,5));analyze(s.I/4,s.Rational(3,2))
