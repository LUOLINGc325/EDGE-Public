"""The first raw physical row for double infinity on the rational quartic phase."""
from flint import fmpq_mpoly_ctx
from spatial_contact_certificate import physical_strain_rows,torsion_index
from planar_axis_certificate import names
R=fmpq_mpoly_ctx.get(("v","x","ix","k","ik","t","n","a","H","d","l"))
v,x,ix,k,ik,t,n,a,H,d,l=R.gens()
def norm(A):
    return ((A%(v*v+x*x-2*x+k*k))%(x*ix-1))%(k*ik-1)
def fields():
    V=(t-2)-t*x
    A=1-(1-k*k)*(t*t+3*t)
    def Y(f):
        return norm(V*(-v*f.derivative("x")+v*ix*ix*f.derivative("ix")+(x-1)*f.derivative("v")))
    z=k**3*ix**2;iz=ik**3*x**2
    w=v*(t+ix+k*k*ix**2)
    p=v*((t-2)*ix-t)
    L=norm(w-p)
    M=norm((Y(w)-w*w-A+z*z)*iz/2)
    lam=-(5*k*k*t-4*k*k-t+4)*ik**3/2
    fixed=lam*x+(4*k*k*t+k*k+2*t-7)*ik/2-k*(t-2)*ix+k**3*ix**2
    assert norm(fixed-M)==0
    assert norm(Y(z)-2*z*p)==0
    jets=[]
    for f in (L,M):
        tmp=[(f,1)]
        for j in range(3):tmp.append((Y(tmp[-1][0]),j+2))
        jets.extend(tmp)
    prof={"A":(A,2),"m":(n,1),"k1":(a,1),"h12":(d,3),"h30":(H,5)}
    imgs=[(w,1),*jets[:4],(R.constant(0),0),(R.constant(0),0),
          *(prof.get(name,(R.constant(0),0)) for name in names[9:torsion_index]),*jets[4:]]
    D=R.constant(0)
    for mon,cf in physical_strain_rows()[0].to_dict().items():
        assert (mon[0]-mon[1])%2==0
        j=(mon[0]-mon[1])//2;e=j
        term=(z if j>=0 else iz)**abs(j)
        for i,powr in enumerate(mon[2:]):
            if powr:
                f,h=imgs[i]; term=norm(term*f**int(powr));e+=h*powr
        if not term:continue
        assert e in (1,4),(e,term)
        D+=cf*(l if e==1 else 1)*term
    D=norm(D)
    bands={}
    for mon,cf in D.to_dict().items():
        assert mon[0]==0
        j=mon[1]-mon[2]
        bands.setdefault(j,{})[(0,0,0,*mon[3:])]=cf
    return {j:R.from_dict(c) for j,c in bands.items()},norm(lam),norm(k**3*(lam**2-4*t*t))

if __name__=='__main__':
    from pathlib import Path
    b,lam,dc=fields()
    Path("curve_quartic_slow_double.out").write_text("\n".join(str(j)+" "+str(f) for j,f in sorted(b.items()))+"\n")
    for j,f in sorted(b.items()):print(j,len(f.to_dict()),str(f)[:160])
    print("M1",lam,"zJ/b³",dc)
