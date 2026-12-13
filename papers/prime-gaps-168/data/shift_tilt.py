from cuts_tilt import *
first=int(F('.23740')/step)-36
cuts=[(F('.23740'),X),(X,Y),(F('.25020'),X),(F('.27152'),Y)]
indices=[[i for i in range(first,N) if (i+36)*step>l and i*step<h] for l,h in cuts]
def marked(l,h,b):
    w=masses(l,b)
    A1=[arb(0)]*N
    top=A(b*step/l).exp()
    for i in range(int(l/step),1+int(h/step)):
        a=max(step*i,l)
        v=min(step*(i+1),h)
        if v>a:A1[i]=top*A(v/a).log()
    u=series(w)*series(A1)
    v=[u[i] for i in range(N)]
    def products(w):
        return [series(x*y*z for x,y,z in zip(G[0],g,w)) for g in G]
    Q=products(w);V=products(v)
    X=Q[0]
    T=X**33
    W=T*V[0]
    R=X*T
    U=R*X
    m=[arb(0)]*N
    for i in range(5):
        for j in range(i,5):
            if not i:
                a=36*(V[0]*U if not j else V[j]*U+35*W*X*Q[j])
            else:
                d=series(x*y*z for x,y,z in zip(G[i],G[j],w))
                f=series(x*y*z for x,y,z in zip(G[i],G[j],v))
                a=36*(U*f+35*R*(V[i]*Q[j]+V[j]*Q[i]+V[0]*d)+1190*W*Q[i]*Q[j])
            for r in range(first,N):
                m[r]+=37*(1 if i==j else 2)*a[r]*e[i][r]*e[j][r]
    return m
def evaluate(arg):
    left,right,b=arg
    l=F(left,10**6)
    h=F(right,10**6)
    if not left:
        w=[max(A(F(1,b)),(-A(i*step*b/h)).exp()) for i in range(N)]
        m=angular(w,first)
    elif right>left and left>=24000:
        m=marked(l,h,b)
    else:
        m=angular(masses(l,b),first)
    out=[]
    for idx in indices:
        x=sum(m[i] for i in idx)/den
        v=max(1,int((x*10**50).upper().ceil().unique_fmpz()))
        assert x*10**50<arb(v+1)
        out.append(v+1)
    return (*arg,*out)
def tasks():
    yield (0,1000,12)
    pts=[1000,1600,2500,4000,6000,8500,11200,14500,18000,21000,24000,27000,30000,33000,35500,38000,40000,42000,44000,45500,47000,48000,49000,50000,50000]
    for left,right in zip(pts,pts[1:]):
        for b in ([12] if left<8500 else [9,15] if left<24000 else [5,8,12,17]):
            yield (left,right,b)
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=int(os.getenv('NUM_WORKERS','3')),mp_context=get_context('fork')) as pool:
        for rec in pool.map(evaluate,tasks()):
            print(*rec,flush=True)
