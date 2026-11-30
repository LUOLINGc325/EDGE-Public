"""Actual physical rows at the doubly ramified elliptic shear pole."""
from flint import fmpq_mpoly_ctx
from planar_axis_certificate import names
from spatial_contact_certificate import physical_strain_rows, torsion_index


def rows(want="D"):
    labels=("w","a","ia","k","l",*names[9:torsion_index])
    ring=fmpq_mpoly_ctx.get(labels)
    w,a,ia,k,l,*profiles=ring.gens()
    zero=ring.constant(0); A=profiles[0]
    d=-a**4+k*a*a+l*a-A
    def red(f):return (f%(w*w-d))%(a*ia-1)
    def X(f):return red(w*(a*f.derivative("a")-ia*f.derivative("ia"))+
                         (-2*a**4+k*a*a+l*a/2)*f.derivative("w"))
    jet=[-l*ia/4]
    for j in range(3):jet.append(X(jet[-1]))
    imgs=(a,ia,w,*[zero]*6,*profiles,*jet)
    out={}
    for n,f in zip("DFT",physical_strain_rows()):
        if n not in want:continue
        total=zero
        for m,c in f.to_dict().items():
            term=ring.constant(c)
            for i,r in enumerate(m):
                if r:term=red(term*imgs[i]**int(r))
            total+=term
        bands={}
        for m,c in red(total).to_dict().items():
            key=int(m[0]),int(m[1]-m[2])
            bands.setdefault(key,{})[(0,0,0,*m[3:])]=c
        out[n]={key:ring.from_dict(f) for key,f in bands.items()}
    return out

if __name__=="__main__":
    import sys
    for n,bs in rows(sys.argv[1] if len(sys.argv)>1 else "D").items():
        for key,f in sorted(bs.items()): print(n,key,f)
