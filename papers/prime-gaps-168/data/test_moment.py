"""Check stored moments, rigorous lower minorant, finite-precision and tail radii."""
from pathlib import Path
from fractions import Fraction as F
from flint import ctx,arb,acb
import sys
from test_abel import L,C,S,delta
assert __debug__
def ar(x):return arb(x.numerator)/x.denominator
def validate(Q):
    N=(len(Q)-3)//2
    assert 1<=N<=20 and len(Q)==2*N+3
    p=(arb("4.25")*L*delta).exp()
    assert Q[0]<0 and 3*Q[0]*p+2*Q[1]<0
    theta=[acb(0,2*arb.pi()*j/L).exp() for j in range(L)]
    for j in range(L):
        x=(arb("4.25")*j*delta).exp()
        y=arb(Q[2])
        for k in range(1,N+1):
            z=theta[j*k%L]
            y+=z.real*Q[k+2]+z.imag*Q[k+2+N]
        assert y+x*x*(Q[1]+x*Q[0])<(10**10*x**4 if j<=S else 0)
        assert y+(x*p)**2*(Q[1]+x*p*Q[0])<0
    print('all residues and period copies OK')
def bound(M,Q):
    N=(len(Q)-3)//2
    assert len(M)==3+2*N
    total=fee=F(0)
    for i,(k,re,im,d,ms,bn,tot) in enumerate(M):
        assert k==([-2,-1,0][i] if i<3 else 1+(i-3)//2)
        assert 0<d<235 and 0<ms<F('.39')**2 and 0<bn<226 and tot>0
        r=F(int(float(ms)**.5*10000)+1,10000)
        assert (r-F('1e-12'))**2>ms
        a=F('.983') if k<0 else F('.937')
        e=F('3e-11')*d+F('1e-10')*a**35+256*(2140*r**35+L*F('.319')**35)
        if i<3:
            c,h=Q[[1,0,2][i]],0
        else:
            c,h=F(Q[int(k)+2],2),F(Q[int(k)+N+2],2)
        total+=c*re+h*im
        fee+=(abs(c)+abs(h))*e
    print('center radius',float(total/10**10),float(fee/10**10))
    return (total-fee)/10**10
def check(mom,pol):
    M=[list(map(F,l.split())) for l in Path(mom).read_text().splitlines()]
    Q=list(map(int,Path(pol).read_text().split()))
    validate(Q)
    ell=bound(M,Q)
    print('projection',ar(ell))
    return ell
