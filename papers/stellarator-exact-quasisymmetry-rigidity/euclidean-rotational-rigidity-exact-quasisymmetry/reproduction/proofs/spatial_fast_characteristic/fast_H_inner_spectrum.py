from fast_universal_physical import *
import sympy as S
from fractions import Fraction
def time_field(case):
 ys=S.symbols('k u v x q a b');k,u,v,x,q,a,b=ys;P,H=S.symbols('P H')
 table=(k,u,v,S.I*q,-16*S.I*x,S.I*a,S.I*b,S.I)
 def conv(poly):
  out=0
  for mm,c in poly.to_dict().items():
   m=list(map(int,mm));per=m[8:];h=tuple(str(p) for p in profile).index('h12')
   if any(m[j] and y not in case for j,y in ((3,'q'),(5,'a'),(6,'b'))):continue
   if any(per):
    hh=tuple(str(z) for z in profile).index('h22')
    if sum(per)!=per[h]+per[hh]:continue
   out+=S.Rational(str(c))*P**per[h]*H**(per[tuple(str(z) for z in profile).index("h22")])*S.prod(z**e for z,e in zip(table,m[:8]) if e)
  return S.expand(out)
 U,V,C=[S.cancel(conv(f)/conv(h)) for f,h in data()]
 aa=2+2*q-2*a
 field=(v,U,V,x*(aa-k-u),q*(u-k),a*(a-k),b*(2*aa-5*k-u+3*a))
 return ys,S.Matrix(field),S.cancel(C/S.I)
def spectrum():
 ys,field,C=time_field('qb')
 for h in (S.Rational(0),S.Rational(1,2),S.Rational(1)):
  base=dict(zip(ys,[-2+2*h,4-2*h,0,2,0,0,0]));J=field.jacobian(ys).subs(base);c0=S.Matrix([C]).jacobian(ys).subs(base)
  print('theta',h,'eig',J.eigenvals(),'central shape',J[:4,:4].eigenvals(),'rank free',[(n,(J-n*S.eye(7)).col_join(c0).nullspace().__len__()) for n in J.eigenvals() if n.is_real and n>0],flush=True)
if __name__=='__main__':spectrum()
