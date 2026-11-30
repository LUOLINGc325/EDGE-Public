from math import factorial,prod
import sympy as s
from spatial_curve_period_rows import shear_rows

ring,labels,rows=shear_rows()
P=s.symbols('P')
B=1+s.I*P
img=[1,s.I,*[P*(2*P)**i*factorial(i) for i in range(4)],*[B*(2*P)**i*factorial(i) for i in range(4)],*s.symbols(' '.join(labels[10:]))]
weight=[1,1,1,2,3,4,1,2,3,4,*[0]*(len(labels)-10)]
der=rows[0].derivative(1).to_dict()
wt=lambda e:sum(int(k)*w for k,w in zip(e,weight))
degree=max(map(wt,der))
lead=sum(s.Rational(str(co))*prod(z**int(k) for z,k in zip(img,e) if k) for e,co in der.items() if wt(e)==degree)
assert s.expand(lead-192*(P-s.I)*(P-s.I/6)*(P+s.I))==0
print(degree,s.factor(lead,extension=s.I))
