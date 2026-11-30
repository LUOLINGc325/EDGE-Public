"""Remaining six-sheeted, finite-strain, all-bounded-zero rational clock."""
from sympy.polys.fields import field
from sympy import QQ
from flint import fmpz_poly
from math import lcm,gcd
from itertools import permutations
def gcd_all(v):
    g=fmpz_poly([])
    for f in v:g=g.gcd(f)
    return g
def determinant(mat):
    n=len(mat); ret=fmpz_poly([])
    for perm in permutations(range(n)):
        f=fmpz_poly([(-1)**sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))])
        for i,j in enumerate(perm):f*=mat[i][j]
        ret+=f
    return ret
K,r=field("r",QQ)
a=(r*r+1)/(6*r); h=4*r/(1-r*r)
def coeff(f):
    a=[c for c in f.values()]
    d=1
    for c in a:d=lcm(d,int(c.denominator))
    return fmpz_poly([int(f.get((j,),0)*d) for j in range(f.degree()+1)])
def row(u):
    U=K(u);W=U**2
    n=a+r*W;d=1+a*r*W;nn=W+a*r;dd=a*W+r
    h0=d-U*n;h1=dd-U*nn
    dh0=2*a*r*U-n-2*r*U**2
    dh1=2*a*U-nn-2*U**2
    sk=h1/h0
    ld=dh1/h1-dh0/h0
    psi=(d*dd-U**2*n*nn)/(h0*h1)
    z=U*W*(1-a*a)*(r*r-1)/(h0*h1)
    ell=h*(sk-1/sk)/2
    M=h*(sk+1/sk)/2
    S=2*U*h*h*ld
    bb=-8*psi*ell*h*h-4*h*h+z*(24*h*h*M+8*S)-16*z*z*h*h
    vv=8*psi*ell+4-8*z*M
    mm=-16*h*h*z
    base=(-3*(psi**2+1+psi*ell)+2*U*M*ld)/z-10*M+3*z
    rr=[bb,vv,mm,K(1),base]
    den=K(1)
    for f in rr:den*=K(f.denom)
    prod=[f*den for f in rr]
    assert all(z.denom.degree()==0 for z in prod)
    ff=[z.numer.mul_ground(1/z.denom.LC) for z in prod]
    # Multiplying by the specialized possible-pole polynomial retains all its fibers.
    common=coeff((h0*h1).numer)
    sc=1
    for f in ff:
        for c in f.values():sc=lcm(sc,int(c.denominator))
    ret=[fmpz_poly([int(f.get((j,),0)*sc) for j in range(f.degree()+1)])*common for f in ff]
    return ret
def clean(f):
    if not f:return f
    u=fmpz_poly([0,1])
    for t in (u,1-u*u,36*u*u-(u*u+1)**2):
        while True:
            g=f.gcd(t)
            if g.degree()<1:break
            f=f//g
    return f//f.content()
def main():
    rows=[];gg=fmpz_poly([])
    for j in range(1,13):
        row0=row(j)
        factor=gcd_all(row0)
        allowed=factor//clean(factor)
        rows.append([f//allowed for f in row0])
        if j<4:continue
        m4=rows[-4:]
        cs=[(-1)**i*determinant([rr[:i]+rr[i+1:] for rr in m4]) for i in range(5)]
        assert not cs[4]
        g=clean(gcd_all(cs[:4]))
        if g:gg=gg.gcd(g)
        print(j,'augmented four-minor gcd degree',g.degree(),'gcd',gg.degree(),flush=True)
        if gg.degree()==0:break
    print('residual',gg,flush=True)
    assert gg==fmpz_poly([1,0,2,0,1])
if __name__=='__main__':main()
