"""Upper weights by the total size of the fragments at least .05."""
from cuts_tilt import *
from flint import acb,acb_series
import time
low=F('.05')
span=100
M=170
assert int(Y/low)==5 and (N-1+5*(span-1))//span<M
def inputs():
    v=[arb(0)]*N
    for i in range(int(low/step),int(limit/step)+1):
        a=max(i*step,low)
        b=min((i+1)*step,limit)
        if b>a:v[i]=A(b/a).log()
    d=series(v).exp()
    r=step/low
    # The 0 bin uses the Dickman integral up to 2.9 and a constant upper bound after.
    W=[]
    y=arb(0)
    for j in range(N):
        if (j+1)*r<F('2.9'):
            x=cumulative(A((j+1)*r))/A(r)
            W.append(x-y)
            y=x
        else:W.append(arb(1))
    return [d[i] for i in range(N)],W
p,W=inputs()
cuts=[(F('.23740'),X),(X,Y),(F('.25020'),X),(F('.27152'),Y)]
indices=[[i for i in range(N) if (i+36)*step>l and i*step<h] for l,h in cuts]
start=indices[0][0]
def calc(k):
    z=[acb(0,2*arb.pi()*(k*i%M)/M).exp() for i in range(M)]
    q=acb(0)
    w=[]
    for j in range(N):
        if j:q+=z[(j+span-1)//span]*p[j]
        w.append(q+W[j])
    def cv(x):return acb_series(list(x),prec=N)
    B=[cv(x*y*z for x,y,z in zip(G[0],A,w)) for A in G]
    X=B[0]
    T=X**34
    R=X*T
    Z=[T*b for b in B]
    m=[acb(0)]*N
    for i in range(5):
        for j in range(i,5):
            if not i:a=R*B[j]*(36 if j else 1)
            else:
                d=cv(x*y*z for x,y,z in zip(G[i],G[j],w))
                a=36*(R*d+35*Z[i]*B[j])
            for r in range(start,N):
                m[r]+=37*(1 if i==j else 2)*a[r]*e[i][r]*e[j][r]
    h=1 if k==0 or 2*k==M else 2
    out=[]
    for idx in indices:
        y=sum(m[j] for j in idx)*h/(M*den)
        u=[]
        for a in z:
            x=(y*a.conjugate()).real
            v=int((x*10**28).upper().ceil().unique_fmpz())
            assert x*10**28<arb(v+1) and x*10**28>arb(v-10)
            u.append(v+1)
        out.append(u)
    return out
if __name__=='__main__':
    vals=[[0]*M for i in cuts]
    with ProcessPoolExecutor(max_workers=int(os.getenv('NUM_WORKERS','3')),mp_context=get_context('fork')) as pool:
        for k,r in enumerate(pool.map(calc,range(1+M//2))):
            print(k,flush=True)
            for i in range(len(cuts)):
                for j in range(M):vals[i][j]+=r[i][j]
    with open('shift_large.txt','w') as f:
        for row in vals:
            assert min(row)>=0
            print(*row,file=f)
