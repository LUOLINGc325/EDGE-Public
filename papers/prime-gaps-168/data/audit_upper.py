from check_upper import *
from itertools import combinations
def det(m):
    d=1
    for j in range(len(m)):
        if not m[j][j]:
            k=next((k for k in range(j+1,len(m)) if m[k][j]),None)
            if k is None:return F(0)
            m[j],m[k]=m[k],m[j];d=-d
        d*=m[j][j]
        for k in range(j+1,len(m)):
            f=m[k][j]/m[j][j]
            m[k]=[x-f*y for x,y in zip(m[k],m[j])]
    return d
def chk():
    for n,h in [(5,1),(5,4),(5,2),(6,0),(7,0),(7,5),(7,15),(9,0)]:
        b=F('.44134') if n==6 else F('.45174')
        crit=F(3,7)if (n,h)in [(5,1),(5,4),(6,0),(7,0)]else F(4,9)
        p,V=cone(n,h,b)
        q,_=cone(n,h,crit)
        def vl(p):return abs(det(list(p)))/factorial(n-1)
        assert vl(p)==V
        assert len(set(q))==1
        assert sum(vl(p[:j]+[q[0]]+p[j+1:])for j in range(n))==V
        print(n,h,"determinant, inclusion OK")
        if (n,h) in [(5,1),(5,4),(6,0),(7,0)]:
            s=(lambda x:x[-3:]) if n==7 else (lambda x:x[:3])
            P=list(set(s(x)for x in p))
            # projected vertices 3 above and one below
            if len(P)==4:
                d=abs(det([list(x)+[F(1)]for x in P]))/6
                t=7*b/3-1
                ratio=d/({(5,1):F(3,16),(5,4):F(3,16),(6,0):F(3,160),(7,0):F(3,256)}[n,h]*t**3)
                assert ratio<=1
                print(" projection",ratio)
            else:raise AssertionError

import z3 as z3
def rat(a):
    return z3.RealVal(str(a))
def test_shapes(n):
    b=z3.Real("b")
    x=[z3.Real("p%d"%i) for i in range(n)]
    U=F('.44134') if n==6 else F('.45174')
    L=[b<=rat(U),b>=rat(F('.42846')),sum(x)==1,x[0]>=1-2*b,x[-1]<=b]
    L.extend(a<=c for a,c in zip(x,x[1:]))
    for j in range(2,n//2+1):
        for inds in combinations(range(n),j):
            t=sum(x[k] for k in inds)
            L.append(z3.Or(t<=b,t>=1-b))
    if n==6:
        L.extend([sum(x[2:5])<=b,x[-1]+x[0]+x[1]>=1-b])
        types={0:[]}
    elif n==5:
        types={h:[(i,4)for i in range(4-h,4)]for h in (0,1,2,4)}
    elif n==7:
        types={0:[],5:[(i,5,6) for i in range(5)],15:[ij+(6,)for ij in combinations(range(6),2)]}
    else:types={0:[]}
    def shape(S):
        if n==6:return z3.BoolVal(True)
        return z3.And(*[(sum(x[j]for j in J)>=1-b if J in S else sum(x[j]for j in J)<=b)
                 for d in range(2,n//2+1)for J in combinations(range(n),d)])
    def solver(*args):
        t=z3.SolverFor('QF_LRA')
        t.add(*L,*args)
        return t
    assert solver(z3.Not(z3.Or(*[shape(S)for S in types.values()]))).check()==z3.unsat
    for h,S in types.items():
        if n==5 and h==0:continue
        X0={(5,1):(0,1,2,4,3),(5,4):(1,2,3,0,4),(6,0):(2,3,4,0,1,5)}.get((n,h),range(n))
        crit=F(3,7)if (n,h)in [(5,1),(5,4),(6,0),(7,0)]else F(4,9)
        p,V=cone(n,h,U)
        q,_=cone(n,h,crit)
        # Evaluate the affine coordinates in the fixed outer simplex using Cramer's rule.
        def bary(i,u):
            return det(p[:i]+[u]+p[i+1:])/det(list(p))
        cond=[b>=rat(crit)]
        for i in range(n):
            forward=sum(x[j]*rat(bary(i,[F(jj==k)for jj in range(n)]))for k,j in enumerate(X0))
            cond.append(forward>=rat(bary(i,q[0])/(U-crit))*(rat(U)-b))
        s=solver(shape(S))
        assert s.check()==z3.sat
        s.add(z3.Not(z3.And(*cond)))
        assert s.check()==z3.unsat,(n,h,s.model())
        print(n,h,'labels and containment OK')
if __name__=='__main__':
    chk()
    for n in (5,6,7,9):test_shapes(n)

def total():
    H=(0,6,10,12,16,22,28,30,36,40,48,52,58,66,70,72,78,82,90,96,100,106,112,118,120,126,132,136,138,142,148,150,156,160,162,166,168)
    assert len(H)==len(set(H))==37 and max(H)-min(H)==168
    for p in range(2,38):
        if all(p%k for k in range(2,p)):assert len({h%p for h in H})<p
    print('tuple 37, diameter 168, admissible')
if __name__=='__main__':total()
