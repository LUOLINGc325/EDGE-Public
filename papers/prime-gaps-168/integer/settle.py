"""Apply signed cost arithmetic to regenerated fixed point rows. Run in integer/."""
from fractions import Fraction as F
from math import isqrt,ceil,floor
from pathlib import Path
import sys
from test_rates import bound,root,I,eta,N,X,Y,V,D
from test_moment import validate
from test_abel import bounds
assert __debug__
def decimal(x,d=22,upper=False):
    n=(ceil if upper else floor)(x*10**d)
    return ('-' if n<0 else '')+str(abs(n)//10**d)+'.'+str(abs(n)%10**d).zfill(d)
L=32768
E=1<<88
eps=F(1,E)
rho=F(2,10**19)
alpha=(1+rho)**15-1
A=F('.051')
B=F('1.001')
assert alpha<F('3.01e-18')
# Unnormalized 2-norm divided by sqrt L, 15 levels. Include input rounding.
r=F('4e-18')
# The y input has one extra twiddle before the FFT.
for R in (A,B):
    assert ((1+rho)**16-1)*R+(1+rho)**16*(12+3*15)*182*eps<r*R
assert alpha*15+(1+rho)**15*(1+3*15)*149*eps+149*182*2*eps<F('8e-17')
errXY=A*B*(2*r+r*r)+3*eps
errShift=errXY+alpha*(A*B+errXY)+3*(1+alpha)*eps+2*eps
assert errShift<F('7e-19')
e1=30000*(F("7e-19")*(1+rho)+3*eps)+16*rho
e1+=rho+15000*100*eps
dk=F('3e-14')
assert e1+alpha*(17+e1)+3*L*(1+alpha)*eps<dk
assert 2*16*359*F('8e-17')<F('1e-12')
assert 37*dk*(1+dk)**36 < F('1.2e-12')
assert 2*(1+dk)*dk+dk**2 < F('1e-10')
from dyadic import B as Interval
assert all(v<Interval(".314") for v in bounds)
poly=list(map(int,Path('test_poly.txt').read_text().split()))
assert len(poly)==43
validate(poly)
keys=[(k,s) for k in range(-2,21) for s in ([1] if k<=0 else [1,-1])]
rows=[list(map(int,r.split())) for r in Path(sys.argv[1]).read_text().splitlines()]
assert len(rows)==43
total=F(0);cost=[F(0)]*4
for (k,s),row in zip(keys,rows):
    assert (k,s)==tuple(row[:2]) and len(row)==7
    x,y,W,m,b2=(F(t,E) for t in row[2:])
    assert 0<m<F('.39')**2 and 0<W and 0<b2<512
    R=F(isqrt((m*10**24).__floor__())+1,10**12)+dk
    assert (R-dk)**2>m
    if k<=0:
        c=F(poly[{0:2,-1:0,-2:1}[k]],10**10);h=F(0)
    else:c,h=F(poly[k+2],2*10**10),F(poly[k+22],2*10**10)
    total+=c*x+h*y
    a=F('.937' if k>=0 else '.983')
    fees=[F('1.2e-12')*W,F('1e-12')*a**35,F(300000*359*L,E),
          225*(2140*R**35+L*F('.314')**35)]
    for j,fee in enumerate(fees):cost[j]+=(abs(c)+abs(h))*fee
print('moment center >=',decimal(total))
for j,t in enumerate(cost):print(('kernels','coefficients','fixed products','tails')[j],'<=',decimal(t,upper=True))
k=(total-sum(cost))/(I+F(2,D))
j=sum(F(v-2,D)/(I+F(2,D)) for v in V)-bound(X,(N+36)*eta)
assert j>1+F(4400162947670,10**15)
assert root(bound(Y,(N+36)*eta)*bound(F('.22'),X)*F('3.5'))<F(4945419242,10**15)
bills=[4945419242,4129400126,75145391488,2212872889164,182760937517,64082158652,104593645242,514500085387,65468536971]
assert sum(bills)==3228498463789
margin=4400162947670+floor(k*10**15)-843792896960-2*sum(bills)
print('k >=',decimal(k))
print('net x 10^15 >=',margin)
assert margin==14790209668>14416809448
