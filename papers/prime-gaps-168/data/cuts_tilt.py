"""Tilt the small-fragment mass, keeping the true single-piece ceiling."""
from test_gram import *
from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
import os
def setup():
    f=list(zip(*H))
    b=[series(reversed(x)) for x in f]
    z=[series(x*y*eta.sqrt() for x,y in zip(wt,A)) for A in G]
    u=[a*z[0] for a in b]
    for j in range(1,5):u[0]+=z[j]*b[j]
    return [[a[N-1-r] for r in range(N)] for a in u]
e=setup()
step=F(27987,100000*16420)
limit=F('.130655')
X=F('.25828')
Y=F('.27960')
den=arb('1.25110471078178')
def A(x):return arb(x.numerator)/x.denominator
def masses(l,B):
    b=A(B*step/l)
    top=b.exp()
    Z=[arb(0)]*N
    for i in range(int(l/step),1+int(limit/step)):
        a=max(step*i,l)
        v=min(step*(i+1),limit)
        if v>a:Z[i]=top*A(v/a).log()
    t=series(Z).exp()
    r=(-b).exp()
    w=(1-r)/b
    v=[]
    for j in range(N):
        v.append(w)
        w*=r
    P=t*series(v)
    return [P[i] for i in range(N)]
def angular(w,start=0):
    B=[series(x*y*z for x,y,z in zip(G[0],A,w)) for A in G]
    X=B[0]
    T=X**34
    R=X*T
    m=[arb(0)]*N
    for i in range(5):
        for j in range(i,5):
            if not i:a=R*B[j]*(36 if j else 1)
            else:
                d=series(x*y*z for x,y,z in zip(G[i],G[j],w))
                a=36*(R*d+35*T*B[i]*B[j])
            for r in range(start,N):
                m[r]+=37*(1 if i==j else 2)*a[r]*e[i][r]*e[j][r]
    return m
ceilg=F('.26143')
def price(task):
    kind,lo,hi,B=task
    l=F(lo);u=F(hi)
    if kind=='I':first=max(0,int((ceilg-u)/step)-36)
    elif kind=='E':first=int(X/step)-36
    else:first=int(F('.22')/step)-36
    m=angular(masses(l,B),first)
    total=arb(0)
    for j in range(first,N):
        a,b=j*step,(j+36)*step
        if kind=='I':
            if a>X:continue
            h=min(b,X)-ceilg+u
        elif kind=='J':
            if a>X:continue
            h=min(u/2-F('.0005'),min(b,X)-2*l)
        else:
            if a>Y:continue
            h=min(u/2-F('.002'),min(b,Y)-2*l)
        if h<=0:continue
        total+=m[j]*A(B*h/l).exp()
    val=total/den
    v=max(1,int((val*10**23).upper().ceil().unique_fmpz()))
    assert val<=arb(v)/10**23+arb('1e-25')
    return kind,lo,hi,B,v
def tasks():
    pts='0.00315 .006 .010 .016 .022 .028 .034 .040 .045 .050 .055 .060 .065 .070 .075 .080 .084 .087144'.split()
    args=[(12 if F(l)>=F('.070') else 16) for l in pts[:-1]]
    I=[('I',l,u,b) for l,u,b in zip(pts,pts[1:],args)]
    pts='.004 .008 .014 .022 .030 .040 .050 .060 .070 .075 .080 .085 .090 .095 .100 .105 .110 .115 .130655'.split()
    E=[('E',l,u,24 if F(l)<F('.10') else 18) for l,u in zip(pts,pts[1:])]
    pts=['.001','.002']+pts
    J=[('J',l,u,24 if F(l)<F('.095') else 18) for l,u in zip(pts,pts[1:])]
    return I+E+J
if __name__=='__main__':
    total={'I':0,'E':0,'J':0}
    with ProcessPoolExecutor(max_workers=int(os.getenv('NUM_WORKERS','3')),mp_context=get_context('fork')) as pool:
        for rec in pool.map(price,tasks()):
            print(*rec,flush=True)
            total[rec[0]]+=rec[-1]
    print(total)
