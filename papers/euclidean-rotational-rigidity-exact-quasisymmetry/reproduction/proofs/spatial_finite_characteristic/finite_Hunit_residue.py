"""Characteristic-zero classification of the bounded finite norm residue, with no divisions by shape variables."""
from finite_Hbounded import field,R,x,k,u,v,O,Z
from finite_singular import sg
from flint import fmpq_mpoly_ctx
from functools import lru_cache

@lru_cache(None)
def shapes():
    U,V,C=field();axis=(x,k-2,x+u-k+2,v-k*(k-2))
    P=fmpq_mpoly_ctx.get(('p','h','a','x'));p,h,a,X=P.gens();zero=P.constant(0)
    cast=lambda f:P.from_dict({(m[3],m[2],m[1],m[0]):q for m,q in f.compose(*axis).to_dict().items()})
    c=cast(C)/(-2**39)
    rates=((4-X-2*a-2*h)*p+2*a*h,h*(4-a-X-h),p+2*a-a*a,X*(2-X-h))
    physical=(x*(2-k-u),v,U,V);d=lambda f:sum((f.derivative(i)*y for i,y in enumerate(physical)),Z)
    assert [cast(d(f)) for f in (v+k*(k+2),k+u-x,k+2,x)]==list(rates)
    der=lambda f:sum((b*f.derivative(j) for j,b in enumerate(rates)),zero)
    part=lambda f,n:P.from_dict({(0,*m[1:]):q for m,q in f.to_dict().items() if m[0]==n})
    assert part(c,2)==1 and c.degrees()[0]==2
    c0,c1=part(c,0),part(c,1);rows=[]
    for j in range(4):
        z=(der(rows[-1]) if rows else der(c))%c
        assert z.degrees()[0]==1
        rows.append(z)
    ab=[(part(z,0),part(z,1)) for z in rows]
    N=[bb*bb-c1*aa*bb+c0*aa*aa for bb,aa in ab]
    m=lambda i,j:ab[i][1]*ab[j][0]-ab[j][1]*ab[i][0]
    return P,p,h,a,X,c,rows,N,m

def go():
    P,p,h,a,X,c,rows,N,m=shapes();zero=P.constant(0);one=P.constant(1)
    R1=N[0].resultant(m(0,1),2);R2=N[0].resultant(m(0,2),2)
    common=R1.gcd(R2);decomp=common.factor()[1];hpower=[n for g,n in decomp if g==h]
    assert hpower==[6] and len(decomp)==2
    F,n=next((g,n) for g,n in decomp if g!=h)
    assert n==2 and F.degrees()==(0,8,0,11)
    bef=F.leading_coefficient();F=F/bef
    def cmod(z,pi):
        return int(z.numerator)*pow(int(z.denominator),-1,pi)%pi
    witnessed=None
    for prime in (101,1009):
        for t in range(1,12):
            f=F.compose(zero,h,zero,one*t)
            for hv in range(1,prime):
                if sum(cmod(q,prime)*pow(hv,m[1],prime) for m,q in f.to_dict().items())%prime:continue
                axis=(zero,one*hv,a,one*t)
                lhs=N[1].compose(*axis);rhs=m(1,2).compose(*axis);res=lhs.resultant(rhs,2)
                if lhs.degrees()[2]!=N[1].degrees()[2] or rhs.degrees()[2]!=m(1,2).degrees()[2]:continue
                val=cmod(res.leading_coefficient(),prime) if res else 0
                if val:witnessed=(prime,t,hv,val);break
            if witnessed:break
        if witnessed:break
    assert witnessed==(101,1,41,61),witnessed
    print('projected gcd exponents h^6 F^2, F irreducible; witness (prime,x,h,resultant)',witnessed,flush=True)
    zero_h=lambda f:f.compose(p,zero,a,X)
    gcd=zero_h(N[0]).gcd(zero_h(N[1])).gcd(zero_h(m(0,1))).gcd(zero_h(m(0,2)))
    print('at h=0 necessary factors',gcd.factor()[1],flush=True)
    assert gcd==a*(a-X)*(2*a-X)/2,gcd
    test=gcd
    for f in (a,a-X,2*a-X,X,X-2):
        while not (test%f):test=test//f
    assert test.is_constant(),test
    # For x constant and nonzero, dx=0 forces u=2-k. The original Lie rows preserve that equality.
    U,V,C=field();rate=(x*(2-k-u),v,U,V);D=lambda f:sum((b*f.derivative(i) for i,b in enumerate(rate)),Z)
    tests=[];g=k+u-2
    for j in range(6):
        tests.append(C.compose(x,k,2-k,v));C=D(C)
        if j<4:tests.append(g.compose(x,k,2-k,v));g=D(g)
    raw='ring R=0,(v,k,x),dp;option(redSB);ideal I='+','.join(str(z) for z in tests if z)+';ideal B=std(I);reduce(v,B);reduce((x-2)^2,B);reduce((k*(k+1)*(k+2))^2,B);quit;'
    ans=sg(raw);assert ans.rstrip().splitlines()[-3:]==['0','0','0'],ans
    print('static x=2, v=0, k=0,-1,-2',flush=True)
if __name__=='__main__':go()
