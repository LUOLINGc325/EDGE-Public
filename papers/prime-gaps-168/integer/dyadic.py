"""Outward intervals using Python integers only. One common denominator."""
from math import isqrt
from fractions import Fraction as F
from functools import lru_cache
assert __debug__
P=312
S=1<<P
def pair(a,b):
    assert type(a)==type(b)==int and a<=b
    z=B.__new__(B);z.l=a;z.h=b
    return z
def cast(x):return x if isinstance(x,B) else B(x)
def ceildiv(x,d):return -((-x)//d)
class B:
    __slots__=('l','h')
    def __init__(self,x=0):
        if type(x) is int:self.l=self.h=x<<P
        elif isinstance(x,B):self.l,self.h=x.l,x.h
        else:
            y=F(x)*S
            self.l=y.numerator//y.denominator;self.h=ceildiv(y.numerator,y.denominator)
    def __repr__(self):return f'[{self.l},{self.h}]/{S}'
    def __add__(a,b):
        b=cast(b);return pair(a.l+b.l,a.h+b.h)
    __radd__=__add__
    def __neg__(a):return pair(-a.h,-a.l)
    def __sub__(a,b):
        b=cast(b);return pair(a.l-b.h,a.h-b.l)
    def __rsub__(a,b):return cast(b)-a
    def __mul__(a,b):
        if type(b)==int:
            return pair(a.l*b,a.h*b) if b>=0 else pair(a.h*b,a.l*b)
        if isinstance(b,Z):return b*a
        b=cast(b)
        if a.l>=0 and b.l>=0:return pair((a.l*b.l)>>P,-((-a.h*b.h)>>P))
        x=a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h
        return pair(min(x)>>P,-((-max(x))>>P))
    __rmul__=__mul__
    def __truediv__(a,b):
        if type(b)==int and b>0:return pair(a.l//b,ceildiv(a.h,b))
        b=cast(b)
        if b.h<0:return (-a)/(-b)
        assert b.l>0
        return pair((a.l*S)//(b.h if a.l>=0 else b.l),ceildiv(a.h*S,b.l if a.h>=0 else b.h))
    def __rtruediv__(a,b):return cast(b)/a
    def __pow__(a,n):
        assert type(n)==int and n>=0
        if n==0:return B(1)
        t=a**(n//2);r=t*t
        return r*a if n%2 else r
    def __abs__(a):return pair(max(a.l,-a.h,0),max(a.h,-a.l))
    def __gt__(a,b):return a.l>cast(b).h
    def __ge__(a,b):return a.l>=cast(b).h
    def __lt__(a,b):return a.h<cast(b).l
    def __le__(a,b):return a.h<=cast(b).l
    def sqrt(a):
        assert a.l>=0
        return pair(isqrt(a.l*S),isqrt(a.h*S)+1)
    def log(a):return pair(logpoint(a.l).l,logpoint(a.h).h)
    def exp(a):return pair(exppoint(a.l).l,exppoint(a.h).h)
    def sin(a):return trig(a)[1]
    def cos(a):return trig(a)[0]
    def polylog(a,k):
        assert k==2 and a.l>=-2*S and a.h<=0
        # Li_2(-y) = -Li_2(y/(1+y)) - log(1+y)^2/2
        t=-a/(1-a)
        return -pair(dilog(t.l).l,dilog(t.h).h)-(1-a).log()**2/2
    @staticmethod
    def pi():return PI
    def upper(a):return pair(a.h,a.h)
    def lower(a):return pair(a.l,a.l)
    def ceil(a):return pair(ceildiv(a.l,S)*S,ceildiv(a.h,S)*S)
    def floor(a):return pair((a.l//S)*S,(a.h//S)*S)
    def unique_fmpz(a):
        assert ceildiv(a.l,S)==a.h//S
        return a.h//S
    def is_finite(a):return a.l<=a.h

def arctan_inv(k):
    p=k;v=0;n=0
    while p<=S:
        v+=((-1 if n%2 else 1)*S)//(p*(2*n+1))
        n+=1;p*=k*k
    return pair(v-1,v+n+1)
PI=16*arctan_inv(5)-4*arctan_inv(239)
def local_log(n,d):
    assert 0<=3*n<=d
    a=S*n//d;u=n*n;v=d*d;j=1;s=0
    while a>2:
        s+=a//j;j+=2
        a=(a*u)//v
    return pair(2*s,2*s+4*j+12)
LN2=local_log(1,3)
@lru_cache(60000)
def logpoint(x):
    assert x>0
    n=x.bit_length()-1-P
    d=1<<(n+P)
    return local_log(x-d,x+d)+n*LN2
def dilog(x):
    assert 0<=x<=S*3//4
    a=x;v=0;k=1
    while a>3:
        v+=a//(k*k)
        a=a*x>>P;k+=1
    return pair(v,v+5*k+32)
def exp_small(x):
    assert abs(x)<=S//16
    a=S;v=S;k=0
    while abs(a)>2:
        k+=1;a=a*x//(S*k);v+=a
    return pair(v-2*k-4,v+2*k+4)
@lru_cache(100000)
def exppoint(x):
    j=max(0,abs(x).bit_length()-P+4)
    a=exp_small(x>>j)
    if x%(1<<j):a=pair(a.l,exp_small(ceildiv(x,1<<j)).h)
    for _ in range(j):a=a*a
    return a
def trig(a):
    assert abs(a)<=8
    x=a/128;y=-x*x
    c=B(1);s=x;u=c;v=s
    for k in range(1,120):
        u=u*y/(2*k*(2*k-1))
        v=v*y/(2*k*(2*k+1))
        c+=u;s+=v
        if max(abs(u).h,abs(v).h)<=2:break
    else:raise ArithmeticError
    c+=pair(-2,2);s+=pair(-2,2)
    for j in range(7):c,s=c*c-s*s,2*c*s
    return c,s
class Z:
    __slots__=('real','imag')
    def __init__(self,r=0,i=0):
        self.real,self.imag=cast(r),cast(i)
    def __add__(z,w):
        if not isinstance(w,Z):w=Z(w)
        return Z(z.real+w.real,z.imag+w.imag)
    __radd__=__add__
    def __neg__(z):return Z(-z.real,-z.imag)
    def __sub__(z,w):return z+(-w)
    def __rsub__(z,w):return (-z)+w
    def __mul__(z,w):
        if not isinstance(w,Z):return Z(z.real*w,z.imag*w)
        return Z(z.real*w.real-z.imag*w.imag,z.real*w.imag+z.imag*w.real)
    __rmul__=__mul__
    def __truediv__(z,b):return Z(z.real/b,z.imag/b)
    def conjugate(z):return Z(z.real,-z.imag)
    def exp(z):return Z(*trig(z.imag))*z.real.exp()
    def __abs__(z):return (abs(z.real)**2+abs(z.imag)**2).sqrt()
    def __pow__(z,n):
        assert type(n)==int and n>=0
        if n==0:return Z(1)
        t=z**(n//2);r=t*t
        return r*z if n%2 else r
