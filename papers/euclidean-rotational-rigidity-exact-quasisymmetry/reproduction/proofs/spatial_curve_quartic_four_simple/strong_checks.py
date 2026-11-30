from strong_linear import *
from symmetric_rows import shear_rows
from inspect_cur import readtxt, R as shape, slices
def check():
 _,labels,rows=shear_rows()
 for f in rows:
  for e in f.to_dict():
   if e[labels.index('h13')]:
    assert not e[labels.index('h03')]
    assert (e[1]+sum((1+j)*e[2+j]+j*e[6+j] for j in range(4)))%2==1
 h=shape.gen(2);r=shape.gen(3);u=shape.gen(4);G=shape.gen(9)
 F=readtxt('strong_D.poly',shape);s1=slices(F,1)
 assert s1[3]==-12*G*(1+(h*h-1)*u)*(h-1)**2*(h+1)**2*(r-1)**3*h**3
 coeff=s1[1]
 # At A=0 substitute u=1/(1-h^2), clear the linear denominator.
 ua=shape.from_dict({tuple(0 if i==4 else j for i,j in enumerate(e)):cc for e,cc in coeff.to_dict().items() if e[4]})
 ub=coeff-u*ua
 raw=ub*(1-h*h)+ua
 exp=-12*G*h**3*(r-1)**4*(h**4*r-h**4+2*h*h*r+3*h*h+r)*(1-h*h)
 assert raw==exp
 A,B,gc,l,k=lin();bases=fac(A.resultant(B,0));assert sorted((int(f.degrees()[1]),int(f.degrees()[2]),n) for f,n in bases)==[(3,4,2),(12,17,1)]
 b2=next(f for f,n in bases if n==2)
 for q in (*units,b2):
  while not(gc%q):gc=gc/q
 assert len(gc)==1 and not any(gc.degrees())
 for source in ['T9','T8']:
  from strong_candidates import pol
  assert pol(source).degree()=={'T9':940,'T8':1064}[source]
  assert pol('B2'+source).degree()=={'T9':321,'T8':353}[source]
 print('Physical odd coefficients, safe denominators, finite branching and elimination degrees verified.')
if __name__=='__main__':check()
