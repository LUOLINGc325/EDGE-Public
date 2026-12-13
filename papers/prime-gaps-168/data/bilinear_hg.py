"""Rational verification of the two bilinear parameter domains."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict

assert __debug__
zero=F(0)
half=F(1,2)
def ff(words):
    return tuple(map(F,words.split()))
def show(a):
    return f'{str(a):>23}   {float(a): .12f}'
eps=F('1e-9')
spare=F('.0000004')
u=F('1e-6')
def check_support():
    print('Large fragments: max total, max T(v)+v')
    cap,X,Y,eta=ff('.130655 .25828 .27960 .27987')
    eta/=16420
    for name,table,top in [
        ('H',[(51,143),(55,135),(58,129),(67,119),(83,112)], F('.4195')),
        ('G',[(58,117),(67,111),(83,104)],F('.3987'))]:
        vals=[]
        for i,j in table:
            a,b=((100*k+5)*eta for k in (i,j))
            h=min(a,cap)
            one=max(3*cap,5*(a+b)/4,h+b+min(h,b/2),4*max(Y,a+cap)/3)
            assert one<=top and a+b<=F('.334')
            vals.append((a+b,one))
            if name=='G':
                assert a+Y+F('1.66')/20<=F('.52494')
                assert b+X+F('1.34')/20<=F('.52494')
        print(name,*(show(max(v)) for v in zip(*vals)))
    omega,delta,sigma=ff('.005001 .01266 .1001')
    assert (F('.53788')+F('.0000504')-F('.499999'))/3 <delta
    assert half+2*omega>F('.510') and half-sigma<F('.4')
    a,b=54*omega+15*delta+5*sigma,68*omega+14*delta
    print('Polymath LHS',show(a),show(b))
    assert max(a,b)<1

def verify(name,range_p,g0,lower_intercept,large_bound,extended=False):
    """Nested affine endpoints parameterize each region by a cube.
    The only kinks are max in the lower gamma (split in p) and
    convex positive parts in the RAW costs. A separately convex function
    on each such cube has its maximum at a corner. We never intersect
    with the extra H>=1 or product feasibility restrictions, enlarging
    the upper-bound domain.
    """
    p0,p1=range_p
    split=half+(g0-lower_intercept)/4
    pivots=sorted({p0,p1} | ({split} if p0<split<p1 else set()))
    s0=F('.51999') if extended else F('.4999999')
    retreat=F('.0002') if extended else 2*u
    kappa=z=F('.0001') if extended else u
    maxcost=defaultdict(lambda:F(-10))
    minroom=defaultdict(lambda:F(10))
    witnesses={}
    count=0
    for p in pivots:
      for s,G in product((s0,p+spare),(max(g0,lower_intercept+4*(p-half)),half)):
        D=p+F('.0000504')-s
        delta=2*D/3+u
        rd=D/3+3*u
        if extended:
            delta=rd=F('.5382')-s
        assert D>=F('.00005') and delta>=rd
        assert delta>2*D/3 and rd>D/3+retreat
        E0=-z
        E2=8*s-2*G-F('3.5')+4*rd+(kappa+z)/2+delta
        E1=E2+kappa+delta-z
        Eosc=20*s-5*G-F('8.5')+10*rd+F('3.5')*kappa+F('1.5')*z+6*delta
        weak=20*s-5*G-F('8.5')+16*delta+F('3.5')*kappa+F('1.5')*z
        assert Eosc<=weak
        for rho in (G-rd,G-3*retreat/4):
          A=1-G-rho-kappa
          room={
              'A kernel - large bound':G-retreat-large_bound,
              's - kernel target':s-G+retreat,
              'width transfer':delta-2*D/3,
              'rho lower pad':rd-D/3-retreat,
              'A* lower':A,'A* upper':2*(s-rho)-A,
              '1 - log(RQ^2)':1-2*s+G-rd,
              'log(N/q0)':2*G-s-rd,
              'log(Delta)':2-4*s+G-2*rd-z-delta,
              'log(R/D*)':4*s-2+z,
              'row lengths':4+G-8*s-4*rd-2*kappa-3*delta,
          }
          for k,v in room.items():
              minroom[k]=min(v,minroom[k])
              assert v>10*eps,(name,k,v)
          # cg=log_x(g) can be 0 in worst case: its coefficients in
          # raw exponents are nonpositive, also inside max for log J.
          cg=zero
          for b,a in product((zero,s-rho),(zero,delta)):
            for nu in (-delta-b,b):
              count+=1
              sigma=A-b+nu
              P=2*(s-rho-b)-sigma
              raw=[]
              for epsilon in (zero,eps):
                h=epsilon+rho+2*(s-rho)-b-(1-G)
                de=G-2*b-2*h-z-a
                m=b+rho-de+sigma+2*P-cg
                beta=max(zero,h-P)
                J=max(zero,h+P+b+de-cg-G)
                assert de>0 and rho-de>0 and de-b-h-P-J>0
                # Use the primitive expressions in (4.36), with the
                # density allowance from (4.32); w1=1 for the upper bound.
                exact=(
                    de+beta+2*h-3*b-cg-G,
                    m/2+J+beta+2*h-F('3.5')*b-cg-G,
                    m/2+beta+2*h-F('2.5')*b-cg-G,
                    F('1.5')*m+J+h+P+2*beta-F('3.5')*b-cg-de-G,
                )
                raw.append([v+epsilon for v in exact])
                assert h-2*b-P<=-kappa-b+epsilon
                assert de>=room['log(Delta)']-2*epsilon
                assert rho-de>=room['log(R/D*)']
                assert de-b-h-P-J>=room['row lengths']-4*epsilon
                assert rho+2*(s-rho)<=1-room['1 - log(RQ^2)']
              for j,bound in enumerate((E0,E1,E2,Eosc)):
                  assert raw[0][j]<=bound
                  assert raw[1][j]<=raw[0][j]+9*eps
              for k,v in {
                  'E0':E0,'E1':E1,'E2':E2,'Eosc':Eosc,'Eosc relaxed':weak,
                  'det=0 incl eps':h-2*b-P,
                  **{f'raw[{j}] incl eps':v for j,v in enumerate(raw[1])},
              }.items():
                  assert v<-10*eps,(name,k,v)
                  if v>maxcost[k]:
                      maxcost[k]=v
                      witnesses[k]=p,s,G
    print('\n',name,count,'nested endpoints. p split at',*pivots)
    for k,v in minroom.items():print('min',k.ljust(23),show(v))
    for k,v in maxcost.items():print('max',k.ljust(23),show(v))
    print('Eosc maximizer (p,s,gamma) =', *witnesses['Eosc'])
    return maxcost['Eosc']

if __name__=='__main__':
    check_support()
    a=verify('H',ff('.529860 .53788'),F('.41960'),F('.300115'),F('.4195'))
    b=verify('G',ff('.52494 .529860'),F('.4'),F('.30014'),F('.3987'))
    c=verify('long only',ff('.529860 .53788'),F('.45351'),F('0'),F('.4195'),True)
    assert a==-F(478,3000000) and b==-F(853,3000000) and c==-F('.0043284')
    print('All exact parameter checks passed.')
