"""Physical rows on the four-sheeted rational phase having half-period reciprocal curvature."""
from flint import fmpq_mpoly_ctx
from spatial_contact_certificate import physical_strain_rows, torsion_index
from planar_axis_certificate import names


def fields(want="D"):
    R=fmpq_mpoly_ctx.get(("v","u","q","iq","k","ik","t",*names[9:torsion_index]))
    v,u,q,iq,k,ik,t,*pr=R.gens()
    zero,one=R.constant(0),R.constant(1)
    h=k*k-1; P=k*k-h*u*u
    def norm(a):
        return ((a%(v*v+u*u-1))%(q*iq-1))%(k*ik-1)
    def powr(x,n):
        return norm(x[0]**int(n)),x[1]*int(n)
    def prod(x,y):
        return norm(x[0]*y[0]),x[1]+y[1]
    def add(x,y):
        z=max(x[1],y[1])
        return norm(x[0]*P**(z-x[1])+y[0]*P**(z-y[1])),z
    def sub(x,y):return add(x,(-y[0],y[1]))
    def Y(f):return norm(q*(t*u-2)*(v*f.derivative("u")-u*f.derivative("v")))
    def X(x):return norm(P*Y(x[0])-x[1]*x[0]*Y(P)),x[1]+1
    z=q*k,1; iz=iq*ik*P,0
    w=q*v*(t*P+h*u),1
    p=q*v*h*u*(t*u-2),1
    A=q*q*(1-t*t)
    L=sub(w,p)
    M=prod(add(sub(sub(X(w),powr(w,2)),(A,0)),powr(z,2)),(iz[0]/2,0))
    jets=[]
    for f in (L,M):
        tmp=[f]
        for j in range(3):tmp.append(X(tmp[-1]))
        jets.extend(tmp)
    imgs=(w,*jets[:4],(zero,0),(zero,0),*((A if str(p0)=="A" else p0,0) for p0 in pr),*jets[4:])
    out={}
    for name,f in zip("DFT",physical_strain_rows()):
        if name not in want:continue
        cols={}
        for mon,c in f.to_dict().items():
            assert (mon[0]-mon[1])%2==0
            a=(mon[0]-mon[1])//2
            term=powr(z if a>=0 else iz,abs(a))
            for i,r in enumerate(mon[2:]):
                if r:term=prod(term,powr(imgs[i],r))
            cf,exp=term
            cols[exp]=cols.get(exp,zero)+c*cf
        den=max(cols)
        f=norm(sum(P**(den-e)*cf for e,cf in cols.items()))
        assert f
        while not(f%P):f=f//P
        bands={}
        for mon,cf in f.to_dict().items():
            bands.setdefault((int(mon[0]),int(mon[1])),{})[(0,0,*mon[2:])]=cf
        out[name]={key:R.from_dict(cf) for key,cf in bands.items()}
    return out

if __name__=="__main__":
    import sys
    from pathlib import Path
    rs=fields(sys.argv[1] if len(sys.argv)>1 else "D")
    out=[]
    for n,b in rs.items():
        print(n,[(k,len(v.to_dict())) for k,v in sorted(b.items())],flush=True)
        for k,f in sorted(b.items()):out.append(str((n,*k))+" "+str(f))
    Path("curve_quartic_slow_half_"+(sys.argv[1] if len(sys.argv)>1 else "D")+".out").write_text("\n".join(out)+"\n")
