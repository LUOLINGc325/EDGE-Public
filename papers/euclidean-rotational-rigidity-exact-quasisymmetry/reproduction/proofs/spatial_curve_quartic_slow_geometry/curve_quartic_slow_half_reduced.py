from pathlib import Path
from math import comb
from flint import fmpq_mpoly_ctx
from curve_quartic_slow_half import fields
from fractions import Fraction
R=fmpq_mpoly_ctx.get(("n","a","s","H","y","T"))
n,a,s,H,y,T=R.gens()
from planar_axis_certificate import names
def reduce_D():
    rows=fields("D")["D"]
    def one(j):
        out=R.constant(0)
        for mon,cf in rows[0,j].to_dict().items():
            _,_,q,iq,k,ik,t,*profile=mon
            pro=dict(zip(names[9:],profile))
            assert not any(d for p,d in pro.items() if p not in ("m","k1","h30","h12"))
            m,K,h0,h1=[pro[p] for p in ("m","k1","h30","h12")]
            assert (t-j)%2==0
            if m+K+h0+h1:assert (not h1 and not h0 and (not K or not m)) or (m+K+h1+h0==1)
            B=H**h0*(s if m==2 else n**m)*a**K*T**(t//2)*cf
            qs=q-iq+m+K+2*h0-4;ks=k-ik+m+K
            def powterm(qs,ks):
                assert qs in (-3,0),(qs,ks,j)
                if qs==-3:ks-=1
                assert ks%2==0
                return y**(ks//2+8)*(16*T*(9-y)/29 if qs==-3 else 1)
            if h1:
                out+=(-145*B/16)*powterm(qs,ks)+B*(1-T)*(a-2*n)*powterm(qs+3,ks+1)
            else:out+=B*powterm(qs,ks)
        return out
    def primitive(f):
        if not f: return f
        for base in [y,y-1,T,9-y]:
            while not(f%base):f=f//base
        return f
    out=[]
    for r in (0,1):
        ff=[one(j) for j in range(r,19,2)]
        d=len(ff)-1
        for j,p in enumerate(ff):
            out.append(('u'+str(2*j+r),primitive(p)))
        for l in range(d+1):
            p=sum((-1)**l * ff[j]*comb(j,l)*y**(j-l)*(y-1)**(d-j) for j in range(l,d+1))
            out.append(('P'+str(2*l+r),primitive(p)))
    return out
if __name__=='__main__':
    o=reduce_D()
    Path("curve_quartic_slow_half_reduced.out").write_text("\n".join(k+" "+str(f) for k,f in o)+"\n")
    for k,f in o:
        print(k,len(f.to_dict()),str(f)[:260],flush=True)
