"""Independent finite checks of the new boundary examples and the repaired step."""
from itertools import product
from fractions import Fraction as F
from collections import Counter
# At c < 2b the three positions give 12^3 color-labelled assignments.
A = [[1,0,1,1],[0,1,1,1],[0,0,1,0],[0,0,0,1]]
assert sum(A[i%4][j%4] * A[j%4][k%4] for i,j,k in product(range(12),repeat=3))==12**3*3//16
def ok(v,d):
    x=v[::d]
    p=sum(x[:-1])%12
    q=sum(x[1:])%12
    return p<9 and q<9 and p!=q
for b,d in [(2,1),(3,1),(3,2),(4,1),(4,2),(4,3),(5,1)]:
    # Only the first fresh symbol in the selected residue class affects each count.
    good=0
    j=(b-1)//d
    for v in product(range(12),repeat=b):
        if not ok(v,d):continue
        good+=1
        assert sum(ok(v[d:]+tuple(i if l==(j+1)*d-b else 0 for l in range(d)),d) for i in range(12))==8
        assert sum(ok((i,)+(0,)*(d-1)+v[:-d],d) for i in range(12))==8
    assert good*2==12**b
    print(b,d,good)
def binary(v,d):
    if len(v)-d==2:
        l,r=int(v[:2],2),int(v[-2:],2)
        return l<3 and r<3 and not (l==r<2 and v[2]=='0')
    x=[v[i::d] for i in range(3)]
    l,r=[sum((s[sl].count('1')%2)<<i for i,s in enumerate(x)) for sl in [slice(None,-1),slice(1,None)]]
    return l<6 and r<6 and not l==r<4
for b in range(5,14):
    for d in range(3,b-1):
        pool=[v for i in range(2**b) if binary(v:=format(i,'0%db'%b),d)]
        assert len(pool)==2**(b-1)
        inc=Counter(v[d:] for v in pool)
        out=Counter(v[:-d] for v in pool)
        assert all(inc[v[:-d]]+out[v[d:]]-1>2**d for v in pool)
print('binary shifts',45)
# Nonzero variance counterexample in the old Section 4B, then exact repair.
p=[F(3,4),F(1)]; z=F(7,8); A0=F(1,2)
avg=lambda f:sum(f(i) for i in range(2))/2
options=[([F(10,32),F(14,32)],F(5,7)),([F(11,32),F(13,32)],F(2,7))]
assert all(sum(r[i]*w for r,w in options)==F(3,7)*p[i] for i in range(2))
def margins(row,col):
    B=avg(lambda i:(z-col[i])*(p[i]-row[i]))
    Bp=avg(lambda i:(p[i]-col[i])*(z-row[i]))
    return (B+Bp)/2,Bp-B
J0=margins([F(3,7)*v for v in p],[F(3,7)*v for v in p])[0]
tilt=V=repair=F(0)
for col,w in options:
    x=avg(lambda i:p[i]*(col[i]-F(3,7)*p[i]))
    V+=w*x*x
    for row,v in options:
        J,D=margins(row,col)
        tilt+=w*v*(1+6*x)*J
        if col==options[0][0]:
            repair+=v*(J+D*D/2)
assert tilt-J0==-F(3,7)*V!= -F(12,7)*V
assert repair<=A0*A0
print('old bias error verified',V,tilt-J0,'corrected quantity',repair,'upper bound',A0*A0)
