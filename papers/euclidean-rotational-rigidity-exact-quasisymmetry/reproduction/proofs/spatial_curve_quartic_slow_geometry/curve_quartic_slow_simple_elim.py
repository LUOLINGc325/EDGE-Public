from itertools import permutations
from math import lcm,gcd
from flint import fmpz_mpoly_ctx,fmpq_mpoly_ctx,fmpq
from curve_quartic_slow_simple import fields
Q=fmpq_mpoly_ctx.get(("G","u")); G,u=Q.gens()
Z=fmpq(3711,231616); K=4+fmpq(29,64)/Z
y=u*u/K
d=G-1;e=1-y;E=(4-2*u)*G+2*u-y-3
unit=[G,d,e,u,E,G-e]
R=fmpz_mpoly_ctx.get(("G","u"))
def integer(ff):
    den=1
    for f in ff:
        for c in f.to_dict().values():den=lcm(den,int(c.denominator))
    coeff=0
    for f in ff:
        for c in f.to_dict().values():coeff=gcd(coeff,int(c*den))
    if coeff==0:return [R.constant(0) for f in ff]
    return [R.from_dict({m:int(c*den)//coeff for m,c in f.to_dict().items()}) for f in ff]
def clean(ff):
    if not any(ff):return ff
    for h in unit:
        while not any(f%h for f in ff):ff=[f//h for f in ff]
    return ff
def rows():
    b,_=fields(); out={}
    for j,f in sorted(b.items()):
        v=f.to_dict()
        maxex=max(int(m[4]+2*m[8]) for m in v)
        cols=[Q.constant(0) for i in range(5)]
        for m,cf in v.items():
            _,_,Y,g,t,n,a,H,l,h03=map(int,m)
            assert not h03 and (g+t-j)%2==0
            assert n+a+H<=1 or (n==2 and a==0 and H==0)
            col=0 if n==2 else 1 if n else 2 if a else 3 if H else 4
            cols[col]+=cf*y**Y*G**((g+t)//2)*(4*e)**t*(16*G*d*e/Z)**l*E**(maxex-t-2*l)
        out[j]=integer(clean(cols))
    return out
def det(rows):
    n=len(rows);ret=R.constant(0)
    for a in permutations(range(n)):
        q=R.constant((-1)**sum(a[i]>a[j] for i in range(n) for j in range(i+1,n)))
        for i,j in enumerate(a):
            if not rows[i][j]:break
            q*=rows[i][j]
        else:ret+=q
    return ret
if __name__=='__main__':
    from pathlib import Path
    b=rows();out=[]
    for j,col in b.items():
        print(j,[(f.degrees(),len(f.to_dict())) if f else '-' for f in col],flush=True)
        for i,f in enumerate(col):out.append(f"{j} {i} {f}")
    Path("curve_quartic_slow_simple_mtx.out").write_text("\n".join(out)+"\n")
