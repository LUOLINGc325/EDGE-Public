"""Exact rational verification, using the integer output of thermal.cpp."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
from weights import weights
import sys
if not __debug__:raise RuntimeError("Run without -O")
def exp_bounds(x,k=100):
    s=sum(x**i/factorial(i) for i in range(k+1))
    assert 0<x<k+2
    return s,s+x**(k+1)/factorial(k+1)/(1-x/(k+2))
def Q(x):return F(x,10**6)
lo=exp_bounds(F(84),245)[0]
tail=F(84**193,factorial(193))/lo/(1-F(84,194))
d=193*191*F(244,2**56)+488*tail
assert d < F(2,10**10) and sum(weights())<=2**56
centers={6:(8945303,346734,939987),8:(3741281,567167,984108),10:(2327547,721090,1002613)}
a=F(700741,500000)
data=(Path(sys.argv[1]) if len(sys.argv)>1 else Path('thermal.txt')).read_text().splitlines()
assert len(data)==3
for n,line in zip([6,8,10],data):
    length,count,*nums=map(int,line.split())
    assert length==n and count=={6:52,8:266,10:1652}[n] and len(nums)==3
    L,U=exp_bounds((F(3,2)-a)*n*F(21,2))
    assert U<40000
    for num,z in zip(nums,centers[n]):
        w=F(num,2**112)
        assert 0<w<F(1,16)
        pad=d*(F(1,2)+d)
        assert Q(z-10)<L*(w-pad) and U*(w+pad)<Q(z+10)
    print(n,"three thermal enclosures verified")
I,O,N={},{},{}
for n,(z,p,c) in centers.items():
    I[n]=Q(z+3*p+8*c)/12
    O[n]=Q(z+3*p-4*c)/12
    N[n]=Q(z-p)/4
u,v=F(100245,100000),F(88643,100000)
i,o,h=map(Q,[1042655,40041,401625])
for m,c,e,x in [(I,-2,10,u),(N,-25,100,v)]:
    assert c+e*x*x>0
    assert c*c*m[6]+2*c*e*m[8]+e*e*m[10]+Q(10)*(abs(c)+e)**2<x**6*(c+e*x*x)**2
assert I[10]+Q(10)<i and O[10]+Q(10)<o and N[10]+Q(10)<h
assert u**10<i<2*u**10 and v**10<h<2*v**10
def bounds(k):
    j=k//10
    A=u**k+(i-u**10)**j
    B=o**j
    C=v**k+(h-v**10)**j
    return A+2*B+3*C,A+2*B
m,p=bounds(30)
q=bounds(120)[0]
D,E,T,J,R=[F(x) for x in ['1.450','1.202','1.225','1.264','.0684']]
assert m**5<D**2 and p**5<E**2 and 1<q and (q-1)**5<R**2
assert (D+11*E)/12<=T and (D+3*E)/4<=J
r0,r1,r2=map(F,['.88','.99','.998'])
assert D*r0**3<1 and D<2*r0
def rem(t):
    return max(x*x+y*y/F(2)+(D-t-x-y)**2/3 for x,y in [(0,0),(T-t,0),(T-t,J-T),(0,J-t)])
assert list(map(rem,[r0,r1,r2]))==list(map(F,[".1359",".0721",".068404"]))
assert (1+rem(r2)/r2**2)**2<1/F(".8756") and (1+R)**2<1/F(".8760")
assert F(".8756")*(1-F(4*60*105,4*10**8))>F(7,8) and F(".8760")*(1-F(8*60*105,4*10**8))>F(7,8)
assert r1**4+rem(r0)**2<1 and r2**4+rem(r1)**2<1
assert (1+rem(r2)/r2**2)**2<F(8,7) and (1+R)**2<F(8,7)
assert sum(F(8,7)**i for i in [1,2,3])**2/2<F(79,10)
print("Filters, interpolation constants, both seed estimates and the bootstrap constant verified")
