from fractions import Fraction as Q
from itertools import product,combinations
I=Q('1e-6')
lo,hi=map(Q,['.52986','.53788'])
def M(j,p):
    return [Q('.129603')-(p-Q('.530'))*71/26,Q('.114998')-(p-Q('.53528'))*35/11,Q('.129261')-(p-Q('.530'))*903/359][j-1]
def cap(j,s,m):
    return [s/2-3*I,(7-11*s-5*m-32*I)/2,7-11*s-7*m-32*I][j-1]
def T(i,s,t,v0,d3):
    u=s-v0;k=1-s-v0-t;h=u-v0
    J=[2*t-k-2*h,2*t-v0-2*h,t-k-h,2*t-k-h+(k-u)/2]+[a+b for a,b in product([t,2*t+(-u+d3-6*t/7)/3],[(v0-2*k)/3,(k+u-v0)/3])]
    return 6-12*s+3*v0-2*t-J[i-1]
def V(j,p,m):
    return cap(j,p+Q('.0000004'),m)-(Q(50,3)+1)*I
def f(i,j,p,m):
    return T(i,p+Q('.0000004'),m,V(j,p,m),(Q(200,3)+1)*I)
g=Q('.0000004')
p2=Q('.529892')
m0=Q('.129532')
assert M(3,p2)>m0
assert min(M(j,hi) for j in [1,2,3])>Q('.106')
assert M(3,lo)<Q('.1301')
assert Q('.51')/2-3*I==Q('.254997')
assert (hi+Q('.0000504')-Q('.51'))/3+I<Q('.013')
for p in [lo,hi]:
    for j in (2,3): assert cap(j,p+g,M(3,p))>Q('.26')
    assert 1-(M(3,p)+Q('3.5')*(p+g))/2>Q('.0039')
    for j in range(1,4): assert V(j,p,M(3,p))-2*M(3,p)>Q('.0024')
assert Q('.255')-Q('.136')-Q('.1301')*6/7>Q('.007')
assert 1-Q('.1301')-Q('1.5')*(hi+g)>Q('.063')
from pathlib import Path
import re
text=Path(__file__).with_name('parameters.md').read_text()
rows=re.findall(r'^\|([5-8])\|([1-3])\|([1-3])\|([0-9]+)\|([0-9]+)\|$',text,re.M)
assert len(rows)==12 and len({(r[0],r[1]) for r in rows})==12
for row in rows:
    i,j,k,b,c=map(int,row)
    r=min(f(i,j,p,M(k,p)) for p in (lo,hi))/I
    z=min(f(i,j,p,m0) for p in (lo,p2))/I
    print(i,j,k,r,z,r//1,z//1,('OK' if (b,c)==(r//1,z//1) else 'check'))
    assert r>=28 and z>=32 and (b,c)==(r//1,z//1)
assert M(2,hi)==min(M(j,hi) for j in range(1,4))
assert V(1,hi,M(2,hi))==min(V(j,hi,M(2,hi)) for j in range(1,4))
assert f(5,1,hi,M(2,hi))==28*I
s=Q('.5293595')
v=Q('.26467675')
assert Q('.51')<=s<=lo+g and v==cap(1,s,m0)==cap(2,s,m0)<=cap(3,s,m0)
assert T(1,s,m0,v,4*(lo+Q('.0000504')-s)/3+I)==32*I
print('both minima attained',28*I/12,32*I/12)
