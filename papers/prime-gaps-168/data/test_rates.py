"""Fixed radial test and one common slot estimate for the 18 ordinary columns."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from math import ceil, floor, factorial, comb, isqrt
from functools import lru_cache
assert __debug__
here=Path(__file__).resolve().parent
eta=F(27987,100000*16420)
S=10**18
D=10**30
H=10**32
N=16384
C=F('.130655')
X=F('.25828')
Y=F('.27960')
move=F('.004')
def data(s,key):
    a=(here/s).read_bytes()
    assert sha256(a).hexdigest()==key
    return a.decode()
raw=data('test_rates.txt','e0708a9cb92200b5619c9906c1f5e8c1eff0de789a833adb553109d8c3488779')
E,K,marks,sn,end=[list(map(F,u.split())) for u in raw.splitlines()]
assert len(E)==184 and len(K)==183 and sum(K)==285987144733773453087
assert len(marks)==61 and len(end)==18 and max(marks)==F('.446')
assert E[0]-move==F('.25026') and E[-1]-move==X and end[-1]+move==Y
A=[F(floor(10**8/(1+k/(S*5))),10**8)for k in K]
@lru_cache(None)
def cdf(t):
    if t<=0:return 0
    if t>=36:return H
    n,d=t.as_integer_ratio()
    a=sum((-1)**j*comb(36,j)*(n-j*d)**36 for j in range(int(t)+1))
    return ceil(F(a*H,factorial(36)*d**36))
# At most two coordinates can cross the Dickman cutoff in a contributing cell.
assert 3*(C-eta)>(N+36)*eta
assert (1+5*eta/C)**2<F('1.00131')
def mass():
    g=list(map(int,data('test_gram.txt','9cba7d1ce5de0d39ae54889135d3c92d1bb9188e362d555f35a3da7cd864f082').split()))
    assert len(g)==N+1 and min(g)>=-1
    return F(g[0],D),[u+2 for u in g[1:]]
I,V=mass()
@lru_cache(None)
def tail(p):
    x=p/eta
    a=max(0,int(x)-36);b=min(N,int(x)+1)
    return F(H*sum(V[b:])+sum((H-cdf(x-r)+1)*V[r] for r in range(a,b)),H)
def bound(p,q):
    if p==q:return F(0)
    assert p<q
    # Each CDF is rounded upward to one unit. Add a spare endpoint unit on the whole measure.
    return (tail(p)-tail(q)+F(4*sum(V),H))*F('1.00131')/D/I
def rd(x,t=15):
    n=ceil(x*10**t)
    a,b=divmod(abs(n),10**t)
    return ('-' if n<0 else '')+f'{a}.{b:0{t}d}'
def root(x):
    b=10**18
    z=F(1+isqrt(int(b*b*x)),b)
    assert z*z>x
    return z

def slot(v):
    return 4*v-F('.665')
