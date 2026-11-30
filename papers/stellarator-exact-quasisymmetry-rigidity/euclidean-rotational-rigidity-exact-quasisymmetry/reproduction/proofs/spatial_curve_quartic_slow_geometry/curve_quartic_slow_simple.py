"""Two slow coupled poles and four simple infinity points on an actual rational orbit."""
from collections import defaultdict
from flint import fmpq_mpoly_ctx
from spatial_contact_certificate import physical_strain_rows,torsion_index
from planar_axis_certificate import names
R=fmpq_mpoly_ctx.get(("s","c","y","g","t","n","a","H","l","h03"))
s,c,y,g,t,n,a,H,l,h03=R.gens()
O=R.constant(1);zero=R.constant(0)
e=1-y;d=g*g-1
F=e*c*c+2*g*c+g*g+y
V=-2-t*c;W=t*F+g*(1+y)+e*c
A=1-t*t-3*g*t
def norm(f):return f%(s*s+c*c-1)
def D(f):return norm(V*(-s*f.derivative("c")+c*f.derivative("s")))
def fields():
    # x=(f,Fpower,dpower,kpower,qpower) represents q^qpower k^kpower f/F^Fpower/d^dpower.
    z=(d,1,0,1,1);iz=(F,0,1,-1,-1)
    w=(s*W,1,0,0,1)
    p=s*V*(e*c+g)
    L=(s*W-p,1,0,0,1)
    T=norm(F*D(s*W)-s*W*D(F)-(s*W)**2-A*F**2+y*d*d)
    M=(T/2,1,1,-1,1)
    def X(ff):
        f,j,i,h,q=ff
        return (norm(F*D(f)-j*f*D(F)),j+1,i,h,q+1)
    imgs=[w]
    for f in [L]:
        for j in range(4):imgs.append(f);f=X(f)
    imgs+=[(zero,0,0,0,0)]*2
    def par(f,h,q):return (f,0,0,h,q)
    prof={"A":par(A,0,2),"m":par(n,1,1),"k1":par(a+2*n,1,1),"h30":par(H,1,5),
          "h12":par(A*a-145*l/16,1,3),"h03":par(h03,0,2)}
    imgs += [prof.get(x,par(zero,0,0)) for x in names[9:torsion_index]]
    f=M
    for j in range(4):imgs.append(f);f=X(f)
    terms=[]
    for mon,cf in physical_strain_rows()[0].to_dict().items():
        u=(mon[0]-mon[1])//2
        A0=z if u>=0 else iz;r=abs(u)
        f0=cf*A0[0]**r;j,i,h,q=[int(v*r) for v in A0[1:]]
        for x,r in zip(imgs,mon[2:]):
            if r:
                f0=norm(f0*x[0]**int(r))
                j+=int(x[1]*r);i+=int(x[2]*r);h+=int(x[3]*r);q+=int(x[4]*r)
        if not f0:continue
        # Odd terms in s vanish from the even part. h03 occurs only there.
        even=f0 % s
        if not even:continue
        assert q in (1,4) and not even.derivative("h03")
        if q==1:even*=l;h+=1
        assert h%2==0
        terms.append((even,j,i,-h//2))
    ex=[max(z[h] for z in terms) for h in range(1,4)]
    sum0=sum(f*F**(ex[0]-j)*d**(ex[1]-i)*y**(ex[2]-h) for f,j,i,h in terms)
    for f in [F,d,y]:
        while not(sum0%f):sum0=sum0//f
    bands=defaultdict(dict)
    for mon,cf in sum0.to_dict().items():bands[mon[1]][(0,0,*mon[2:])]=cf
    return {j:R.from_dict(z) for j,z in bands.items()},sum0
if __name__=='__main__':
    from pathlib import Path
    b,_=fields()
    Path("curve_quartic_slow_simple.out").write_text("\n".join(str(j)+" "+str(f) for j,f in sorted(b.items()))+"\n")
    for j,f in sorted(b.items()):print(j,len(f.to_dict()),str(f)[:100],flush=True)
