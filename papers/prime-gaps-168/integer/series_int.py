"""Truncated real/complex series with integer polynomial centers + uniform coefficient bounds."""
from dyadic import B,Z,cast,pair,P,S,ceildiv
from flint import fmpz_poly as Poly
N=16384
def convolution_exp(w):
    # c0=1, j*cj = sum_{i=1}^j i*w_i*c_{j-i}. Nonnegative input.
    assert len(w)==N and w[0].l==w[0].h==0
    def solve(f,up):
        v=[0]*N
        def rec(l,r):
            if r-l<=56:
                for j in range(l,r):
                    if j==0:v[j]=S;continue
                    x=v[j]+sum(v[i]*f[j-i] for i in range(l,j))
                    v[j]=ceildiv(x,j*S) if up else x//(j*S)
                return
            m=(l+r)//2
            rec(l,m)
            p=Poly(v[l:m]).mul_low(Poly(f[:r-l]),r-l)
            for j in range(m,r):v[j]+=int(p[j-l])
            rec(m,r)
        rec(0,N);return v
    a=solve([i*max(0,x.l) for i,x in enumerate(w)],False)
    b=solve([i*x.h for i,x in enumerate(w)],True)
    # Lower clipping requires a provably nonnegative w.
    assert all(x.l>=0 for x in w)
    return [pair(x,y) for x,y in zip(a,b)]
def pack(v):
    a=[];e=0
    for z in v:
        x=cast(z);a.append(x.l);e=max(e,x.h-x.l)
    return Poly(a),e
def new(a,b,e):
    o=Series.__new__(Series)
    o.a=a;o.b=b;o.e=e;o.v=None;o._mass=None
    return o
def mass(a):return sum(abs(int(x)) for x in a)
def step(a):
    # exact coefficient-wise floor division by the positive dyadic denominator
    return Poly([int(x) >> P for x in a])
def conv(a,b):return a.mul_low(b,N)
class Series:
    def __init__(self,v,prec=N):
        assert len(v)==N and prec==N
        self.a,self.e=pack(v)
        self.b=None;self._mass=None
        self.v=v if v[0].l==v[0].h==0 else None
    def __getitem__(self,j):
        assert 0<=j<N
        a=int(self.a[j]);e=self.e
        r=pair(a-e,a+e)
        if self.b is None:return r
        b=int(self.b[j]);return Z(r,pair(b-e,b+e))
    def exp(self):
        assert self.v is not None and self.b is None
        return Series(convolution_exp(self.v))
    def one(self):
        if self._mass is None:
            self._mass=mass(self.a)+(0 if self.b is None else mass(self.b))
        return self._mass
    def __add__(x,y):
        assert (x.b is None)==(y.b is None)
        return new(x.a+y.a,None if x.b is None else x.b+y.b,x.e+y.e)
    def __mul__(x,y):
        if type(y)==int:
            return new(x.a*y,None if x.b is None else x.b*y,x.e*abs(y))
        assert (x.b is None)==(y.b is None)
        e=ceildiv(x.one()*y.e+y.one()*x.e+N*x.e*y.e,S)
        a=conv(x.a,y.a)
        if x.b is None:return new(step(a),None,e+1)
        b=conv(x.b,y.b)
        c=conv(x.a+x.b,y.a+y.b)-a-b
        return new(step(a-b),step(c),e+2)
    __rmul__=__mul__
    def __pow__(x,d):
        assert type(d)==int and d>0
        if d==1:return x
        b=x**(d//2);r=b*b
        return r*x if d%2 else r
def complex_series(v,prec=N):
    assert len(v)==N and prec==N
    a,e=pack([z.real for z in v])
    b,f=pack([z.imag for z in v])
    return new(a,b,e+f)
