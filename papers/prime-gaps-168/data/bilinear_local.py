"""Finite regression tests for joint extraction, colour charts, CRT and (4.31).
These checks use exact integers. They do not replace the uniform proof.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,prod
assert __debug__

def inv(a,m): return pow(a,-1,m)
def crt(pairs):
    v=0; q=1
    for p,a in pairs:
        v+=q*((a-v)*inv(q,p)%p)
        q*=p
    return v%q

def subset(mask,ps):
    return prod(p for k,p in enumerate(ps) if mask>>k&1)

def divisors(n):
    return [j for j in range(1,n+1) if n%j==0]

def check_joint():
    ps=[2,3,5,7]
    full=(1<<len(ps))-1
    tests=0; losses=0
    for q0 in (1,11,11*13):
        for b,r in product(range(full+1),repeat=2):
            if b&r:continue
            q1,q2=subset(b,ps),subset(r,ps)
            c1,c2=q0*q1,q0*q2
            d1,d2=map(divisors,(c1,c2))
            Y=max((F(x,y) for data in (d1,d2) for x,y in zip(data[1:],data[:-1])),default=F(1))
            charts=[chart for chart in range(full+1) if chart&b==b and chart&r==0]
            assert len(charts)*(1<<(b|r).bit_count())==full+1
            for target in sorted({F(1),F(c1*c2),F(c1*c2*4,5),F(c1*c2,3),
                                  F(c1),F(c1*c2*2+1,5),F(c1*c2+1,2)}):
                if target<1:continue
                f1=max(v for v in d1 if v<=target)
                f2=1 if target<=c1 else max(v for v in d2 if c1*v<=target)
                assert target/Y<=f1*f2<=target
                U=(f1//gcd(f1,q0))*(f2//gcd(f2,q0))
                assert q1*q2%U==0 and target/(Y*q0*q0)<=U<=target
                if U<target/(Y*q0):losses+=1
                L=q1*q2//U
                for chart in charts:
                    assert gcd(U*L,subset(chart,ps))==q1
                    assert gcd(U*L,subset(full^chart,ps))==q2
                    tests+=1
    assert losses>0
    print('Joint targets and chart reconstructions:',tests)
    print('Chosen-divisor failures if charging q0 only once:',losses)

def check_crt():
    U=2*3; r1=7; l1=11*13; l2=13*17; w1=19
    g=gcd(l1,l2); seen=Counter()
    for q0,ell,e in product((1,5),(1,-1,5,10),(23,23*29)):
        d=w1*e; r=r1*d; m=q0*r1*U*lcm(l1,l2)
        a0=next(a for a in range(1,10) if gcd(a*(a+ell),q0)==1)
        b2=(1+ell*inv(a0,q0))%q0
        lines=[a for a in range(q0) if gcd(a*(a+ell),q0)==1 and ((b2-1)*a-ell)%q0==0]
        assert 0<len(lines)<=gcd(q0,ell)
        assert sorted((r*a)%q0 for a in lines)==[
             n for n in range(q0) if gcd(n*(n+ell*r),q0)==1 and
                (inv(n,q0)-b2*inv(n+ell*r,q0))%q0==0]
        # U has one blue prime and one red prime. 13 is red on both copies.
        A=crt([(q0,1),(2,1),(3,2),(7,4),(11,3),(13,5),(17,6)])
        B=crt([(q0,0),(2,0),(3,ell*r1),(7,0),(11,0),(13,ell*r1),(17,ell*r1)])
        ad=5
        for lam in (1,-1,2,4,-7,5*7,11**2,11*13*17,-3*5*13,23*4,7*23*29,23*29*13**2):
            Y=w1*lam
            h1=(Y*inv(l2//g,l1//g))%(l1//g)+13*(l1//g)
            h2=(h1*(l2//g)-Y)//(l1//g)
            assert h1*h2 and h1*l2//g-h2*l1//g==Y
            g0=gcd(lam,m//q0); q=m//(q0*g0)
            for t in divisors(gcd(abs(lam),e)):
                E=e//t; u=lam//(t*g0)
                assert gcd(u*g0,q)==1
                for f,j,k in product((1,w1),(0,1,2,5,e-1),range(-4,39)):
                    zeta=inv(f,q0)*w1*r1*a0%q0
                    n=f*(zeta*e+q0*(j*lam+e*k))
                    assert (n-r*a0)%q0==0
                    Bh=(B*(w1//f)+zeta)*inv(q0,m//q0)%(m//q0)
                    v=(k+Bh)*inv(g0*u,q)%q
                    D=E*j+E*E*v
                    units=gcd(n+B*d,m)==1
                    assert units==(gcd(k+Bh,g0)==1 and gcd(D,q)==1)
                    if not units:
                        seen['pole mask excluded']+=1;continue
                    num=A*lam*inv(e*(n+B*d),m)%m
                    phase0=A*lam*inv((m//q0)*f*zeta*e**2,q0)%q0
                    phase=A*inv(f*q0**2*g0*t*D,q)%q
                    assert (F(num,m)-F(phase0,q0)-F(phase,q))%1==0
                    seen['unit (4.31)']+=1
                    if g0>1:seen['removed numerator support']+=1
                    if t>1:seen['Mobius t>1']+=1
                    if gcd(n,d)>1 or gcd(lam,e)>1:continue
                    root=crt([(m,A*inv(n+B*d,m)),(d,ad*inv(n,d))])
                    assert (root*(n+ell*r)-b2)%q0==0
                    if q0>1 and ell%q0:seen['q0 not dividing shift']+=1
                    orig=F(h1*root,q0*r*U*l1)-F(h2*root,q0*r*U*l2)
                    phid=F(ad*Y*inv(m*n,d),d)
                    assert (orig-phid-F(num,m))%1==0
                    j0=n*inv(lam,e)%e
                    assert (phid-F(ad*inv(m*j0,e),e))%1==0
                    seen['CRT (4.23)']+=1
    assert len(seen)==6 and min(seen.values())>0
    print('CRT and masks:',dict(sorted(seen.items())))

def check_gram():
    # Compare all powers of a primitive pth root exactly, modulo
    # 1+z+...+z^(p-1). This checks the signs in Lemma 4.2.
    count=0
    for p in (3,5,7):
        for A in range(1,p):
            for h,nu,v,vp in product(range(p),repeat=4):
                diff=Counter()
                for E,j in product(range(1,p),range(p)):
                    U,V=E*j+E*E*v,E*j+E*E*vp
                    if U%p and V%p:
                        diff[(h*E+nu*j-A*inv(U,p)+A*inv(V,p))%p]+=1
                if v==vp:
                    diff[0]-=(1-p*((h-nu*v)%p==0) if nu else (p-1)*(p*(h==0)-1))
                else:
                    a=vp-v
                    z=A*(h-nu*v)*(h-nu*vp)*inv(a,p)
                    for i,k in product(range(1,p),repeat=2):
                        diff[(i+k+z*inv(i*k,p))%p]-=1
                    for i in range(1,p):
                        diff[(-A*a*inv(i*i,p)+nu*i)%p]+=1
                    diff[0]+=p*(h==0 and nu==0)
                assert len(set(diff[i] for i in range(p)))==1
                count+=1
    print('Exact complete local Fourier entries:',count)

if __name__=='__main__':
    check_joint();check_crt();check_gram()
