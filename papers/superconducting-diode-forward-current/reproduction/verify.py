"""Independent exact arithmetic spot checks. Python 3.10+, standard library.
These are finite examples. They do not replace the continuum proofs.
"""
from fractions import Fraction as Q
import json
from itertools import combinations
from math import isqrt

def square_root(q):
    a,b = isqrt(q.numerator),isqrt(q.denominator)
    assert a*a==q.numerator and b*b==q.denominator
    return Q(a,b)

def envelope(n,ratio):
    # One initial stiffness, increasing by the same high ratio at every join.
    # Expand all energies in the original coordinate; find ALL pairwise
    # intersections independently to check sign, slopes and reappearance.
    wells=[(Q(1,2),Q(0),Q(-1,2))]
    c=Q(1)
    for _ in range(1,n):
        a,b,d=wells[-1]
        x=(((ratio-1)*c-2)/(ratio+1)-b)/(2*a)
        k=2*a*ratio
        wells.append((k/2,-1-k*x,(a*x+b)*x+d+x+k*x*x/2))
        c=2*ratio*(c+1)/(ratio+1)-1
    wells.append((Q(0),)*3)
    roots=set()
    for f,g in combinations(wells,2):
        a,b,d=[s-t for s,t in zip(f,g)]
        disc=b*b-4*a*d
        if disc>=0:
            r=square_root(disc)
            roots.update([(-b+r)/(2*a),(-b-r)/(2*a)])
    roots=sorted(roots)
    intervals=[]
    for x,y in zip(roots,roots[1:]):
        t=(x+y)/2
        i=min(range(n+1),key=lambda j:wells[j][0]*t*t+wells[j][1]*t+wells[j][2])
        if i<n:
            a,b,d=wells[i]
            intervals.append((i,2*a*x+b,2*a*y+b))
    assert sorted(set(i for i,_,_ in intervals))==list(range(n))
    assert min(s for _,s,_ in intervals)==-1
    assert max(s for _,_,s in intervals)==c==2*Q(2*ratio,ratio+1)**(n-1)-1
    return dict(N=n,contrast=ratio**(n-1),R=str(c),eta=str((c-1)/(c+1)))

def wind(m):
    # beta = 1, K=1/(2 log 2); D[k] = 2^(-k^2). Use a rational
    # variant of the theorem's appended coefficient and mass slack.
    D=lambda k:Q(1,2**(k*k))
    t=Q(1,2**(3*m+2))
    v=[Q(1)]*(m+1)+[t]
    P=[sum(x*y for x,y in zip(v,v[k:]))/sum(x*x for x in v) for k in range(m+2)]
    peak=sum(v)**2/sum(x*x for x in v)
    zeta=Q(4,2**m)
    cap=m*D(m)/P[m]
    b=(1-zeta)*cap
    remain=zeta-2*sum(b*P[k]/(k*D(k)) for k in range(1,m+2) if k!=m)
    assert remain>0 and b*P[m]/(m*D(m))==1-zeta
    # Every singular extension on this ray has parameter in [b,cap].
    # Charge all moments after m+1 at unit modulus via geometric tails.
    r=D(m+3)/D(m+2)
    eps=2*D(m+2)*((m+2)/(1-r)+r/(1-r)**2)/b
    z=2*cap*sum(P[k]/k for k in range(1,m+2))+2*D(m+2)/(1-r)
    assert z<1
    A=b*(peak-1-eps)/(1+z)
    R=(peak-1-eps)*(1-z)/((1+eps)*(1+z))
    assert R>m and A>0
    return dict(m=m,at_most_offsets=m+1,
                ratio_slack_floor_dyadic_exponent=(R-m).numerator.bit_length()-(R-m).denominator.bit_length()-1,
                forward_fraction_of_m3Dm_floor_ppm=int(10**6*A/(m**3*D(m))))
if __name__=="__main__":
    print(json.dumps(dict(envelopes=[envelope(n,r) for n in (2,3,5,9) for r in (6,8,16,64)],
                          winding=[wind(m) for m in (6,8,10,12,16,20,32,50)]),indent=2))
