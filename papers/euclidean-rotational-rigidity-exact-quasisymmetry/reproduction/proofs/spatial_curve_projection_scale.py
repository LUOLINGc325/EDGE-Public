from flint import fmpq_mpoly_ctx,fmpq
from functools import reduce
from math import gcd,lcm

r=fmpq_mpoly_ctx.get(('M','G','A','K','H','O','U'));vs=r.gens();M,G,X,K,H,O,U=vs;one=r.constant(1);zero=r.constant(0)
def trans(p):
    vals=[]
    for e,c in p.to_dict().items():
        assert not any(e[i] for i in range(len(e)) if i not in (1,2,7,8,9,12,14,15)),e
        n=int(e[1]-e[2]+e[7]-e[8]-e[9]-2*e[12]-2*e[14]-2*e[15])
        vals.append((n,(int(e[8]),int(e[14]),int(e[7]),int(e[9]),int(e[12]),int(e[15])),c))
    m=min(n for n,e,c in vals)
    assert all((n-m)%3==0 for n,e,c in vals)
    return prim(r.from_dict({e+((n-m)//3,):c for n,e,c in vals}))
def prim(p):
    if not p:return p
    arr=list(p.to_dict().values());n=reduce(gcd,(int(v.p) for v in arr),0);d=reduce(lcm,(int(v.q) for v in arr),1)
    return p*fmpq(d,n)
def sub(p,k,el):
    im=list(vs);im[k]=el
    return p.compose(*im)
def solve(p,k):
    c=p.derivative(k);assert c.is_constant() and c
    v=safe(p,k,c);assert not sub(p,k,v)
    return v
def safe(p,k,c):
    return -(p-c*vs[k])/c
def equations(mode,raw):
    quantities={k:trans(v) for k,v in raw.items() if k.startswith('o') or k.startswith(mode)}
    for j in range(1,5):
        if mode!='j':quantities['j%d'%j]=quantities.pop(mode+str(j))
    k1=solve(quantities.pop('j1'),3)
    reduced={k:prim(sub(v,3,k1)) for k,v in quantities.items()}
    scale=solve(reduced.pop('orig2'),6)
    return {k:prim(sub(v,6,scale)) for k,v in reduced.items()},scale
