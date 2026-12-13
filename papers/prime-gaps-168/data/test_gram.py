"""Positive radial masses and the ordinary Gram before the null correction."""
from test_profile import *
from flint import arb_series
from hashlib import sha256
ctx.cap=N
def series(v):return arb_series(list(v),prec=N)
def square():
    f=list(zip(*H))
    b=[series(reversed(x)) for x in f]
    z=[series(x*y*eta.sqrt() for x,y in zip(wt,A)) for A in G]
    u=[a*z[0] for a in b]
    for j in range(1,5):u[0]+=z[j]*b[j]
    e=[[a[N-1-r] for r in range(N)] for a in u]
    B=[series(x*y*w for x,y,w in zip(G[0],A,wt)) for A in G]
    X=B[0]
    T=X**34
    R=X*T
    I=arb(0)
    m=[arb(0) for _ in range(N)]
    for i in range(5):
        for j in range(i,5):
            if not i:
                a=R*B[j]*(36 if j else 1)
                h=R*X*B[j]*(37 if j else 1)
            else:
                d=series(x*y*w for x,y,w in zip(G[i],G[j],wt))
                v=B[i]*B[j]
                a=36*(R*d+35*T*v)
                h=37*(X*R*d+36*R*v)
            for r in range(N):
                k=1 if i==j else 2
                I+=k*h[r]*f[i][r]*f[j][r]
                m[r]+=37*k*a[r]*e[i][r]*e[j][r]
    print('I',I)
    print('J',sum(m))
    def isolate(x):
        l=int((x*10**30).lower().floor().unique_fmpz())
        assert arb(l)<=x*10**30 and x*10**30<l+2
        return l
    data=''.join('%d\n'%isolate(x) for x in [I]+m).encode()
    Path('test_gram.txt').write_bytes(data)
    print(sha256(data).hexdigest())
if __name__=='__main__':square()
