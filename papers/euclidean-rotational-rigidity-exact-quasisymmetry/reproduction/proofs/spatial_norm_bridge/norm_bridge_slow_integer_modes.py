from norm_bridge_slow_integer import *
import norm_bridge_slow_integer as mod
from pathlib import Path
F=fmpq_mpoly_ctx.get(('t','d','mInv','i','D',*names[9:torsion_index]))
t,d,iv,i,dd0,*phys=F.gens();Fz=F.constant(0);pr=dict(zip(names[9:torsion_index],phys));m=pr['m'];C0=m*m
def rem(f):return (f%(i*i+1))%(m*iv-1)
def pull(f,dynamic=True):
    out=Fz
    if not f:return out
    tl=max(m[0]+m[1] for m in f.to_dict());wd=f.degrees()[3]
    for m0,y in f.to_dict().items():
        ll,nn,_,ww,cc,bb,B_,dp,*par=m0;assert not B_
        a=y*t**int(tl-ll-nn)*(t*t+C0)**int(ll)*(t*t-C0)**int(nn)*(-i)**int(nn)/2**int(ll+nn)*C0**int(cc)*iv**int(2*bb)*dd0**int(dp)
        a*= (i*(t+d))**int(ww)*(t-d)**int(wd-ww) if dynamic else i**int(ww)
        for u,p in zip(phys,par):
            if p:a*=u**int(p)
        out+=a
    out=rem(out)
    while out and not out%t:out=out//t
    if dynamic:
        for v in (d,t-d):
            while out and not out%v:out=out//v
    return out
def go(N=2):
    mod.N=N;raw=physical_strain_rows();EJ=-s*J.derivative(2);Pi=rd(8*J+(eps*eps-16*eps*EJ)*n)
    th=mul(-inv(Pi),row(raw[0],2,jets(zero)));u=jets(th);assert not row(raw[0],2,u)
    for q,mx in zip(raw[1:],(3,5)):
        full=row(q,mx,u);assert not cf(full,0) and not cf(full,1);f=cf(full,N)
        for case in (False,True):
            v=pull(f,case);print('band',N,mx,case,flush=True);cols=[]
            if v:
                for j in range(v.degrees()[0]+1):
                    c=F.from_dict({(0,*m[1:]):y for m,y in v.to_dict().items() if m[0]==j})
                    if c:cols.append(c);print('mode',j,len(c),str(c)[:400],flush=True)
            if N==2 and mx==3 and not case:assert cols==[16*i*m*m*(24*dd0+1)]
            if N==2 and mx==5 and case:assert cols==[-128*iv*iv*dd0*dd0]
if __name__=='__main__':go(int(sys.argv[1]) if len(sys.argv)>1 else 2)
