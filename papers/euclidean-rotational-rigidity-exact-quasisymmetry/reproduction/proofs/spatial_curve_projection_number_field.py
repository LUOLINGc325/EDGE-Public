import spatial_curve_projection_fibers as c
from flint import fmpq_poly
def coef(p,k,j):
    return c.r.from_dict({tuple(e[:k])+(0,)+tuple(e[k+1:]):x for e,x in p.to_dict().items() if e[k]==j})
def to(p):
    if not p:return fmpq_poly()
    assert all(not any(e[1:]) for e in p.to_dict())
    return fmpq_poly([p.to_dict().get((j,0,0,0,0),0) for j in range(p.degrees()[0]+1)])
def arr(p,g):
    return [to(coef(p,1,j))%g for j in range(max(0,p.degrees()[1]+1))]
def from_poly(p):
    return c.r.from_dict({(i,0,0,0,0):v for i,v in enumerate(p.coeffs()) if v})
def mono(P,g):
    P=list(P)
    while P and not P[-1]:P.pop()
    if not P:return []
    a,x,y=P[-1].xgcd(g);assert a.degree()==0
    return [(z*x)%g for z in P]
def rem(P,Q,g):
    Q=mono(Q,g);P=mono(P,g)
    while len(P)>=len(Q):
        v=P[-1];j=len(P)-len(Q);P=[(a-(v*Q[k-j] if k>=j else 0))%g for k,a in enumerate(P)]
        while P and not P[-1]:P.pop()
    return mono(P,g)
def gcd(P,Q,g):
    P,Q=mono(P,g),mono(Q,g)
    while Q:P,Q=Q,rem(P,Q,g)
    return P
def check(rows,g):
    gg=to(g);U,W=rows[:2]
    print('before degrees',U.degrees()[1],W.degrees()[1],flush=True)
    G=gcd(arr(U,gg),arr(W,gg),gg)
    for z in rows[2:]:G=gcd(G,arr(z,gg),gg)
    print('seventh-degree exceptional field, fiber gcd degree',len(G)-1,flush=True)
    return G
def inspect(g,gm,an,ad,us,rows):
    from flint import fmpq_poly as poly
    import sympy as sy
    g=to(g);x=poly([0,1]);S=-gm[0]
    def ev(p):
        v=poly()
        for z in reversed(arr(p,g)):v=(v*S+z)%g
        return v
    def inv(p):return p.xgcd(g)[1]%g
    A=ev(an)*inv(ev(ad))%g
    out=poly()
    for e,q in us.to_dict().items():
        n=(int(e[0]+e[1]-e[2])-1)//2
        assert n>=0
        out=(out+q*(x**int(e[0])%g)*(S**n%g)*(A**int(e[2])%g))%g
    print('U/G zero?',out.is_zero(),'A zero?',A.is_zero(),flush=True)
    print('check sub',*[ev(p).is_zero() for p in rows],flush=True)
    return out.is_zero()
