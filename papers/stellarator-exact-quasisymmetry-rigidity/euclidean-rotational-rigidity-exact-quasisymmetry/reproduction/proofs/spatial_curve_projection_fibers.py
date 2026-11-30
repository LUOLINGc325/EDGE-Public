from flint import fmpq_mpoly_ctx
import spatial_curve_projection_scale as unique

r=fmpq_mpoly_ctx.get(('v','s','a','h','o'))
v,s,a,h,o=r.gens();gg=r.gens();z=r.constant(0);one=r.constant(1)
def prim(p):return unique.prim(p)
def val(p,ww=0,oo=0):
    data=[]
    for e,c in p.to_dict().items():
        n=int(e[0]+e[1]-e[2]+ww*e[4]+oo*e[5]);q=(int(e[0]),int(e[2]),int(e[4]),int(e[5]))
        data.append((n,q,c))
    base=min(n for n,q,c in data)
    if not all((n-base)%2==0 for n,q,c in data):return None
    return prim(r.from_dict({(q[0],(n-base)//2,*q[1:]):c for n,q,c in data}))
def plug(poly,k,p,q):
    if not poly:return poly
    if not poly.degrees()[k]:return poly
    d=int(poly.degrees()[k]);data={}
    for e,c in poly.to_dict().items():
        j=int(e[k]);w=tuple(e[:k])+(0,)+tuple(e[k+1:])
        data.setdefault(j,{})[w]=c
    return prim(sum((r.from_dict(data[j])*p**j*q**(d-j) for j in data),z))
def factor(p):
    c,arr=p.factor()
    return [(str(g) if len(g)<12 else ('n%d'%len(g)),int(d)) for g,d in arr]
def trim(p,d):
    if not p:return p
    a=p.gcd(d)
    while not a.is_constant():
        p=p//a;a=p.gcd(d)
    return prim(p)
