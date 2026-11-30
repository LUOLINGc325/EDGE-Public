"""Initial system after deg(j,H,N,e)=(-1,1,2,3/2)."""
from finite_corner_system import eliminate
from spatial_vertical_transport import variables as vs, ring, reduce, one, zero, k,u,v,N,H,z,E,sigma as i
from functools import lru_cache
from pathlib import Path
import sys
def compact(q):
    A={}
    for pp,c in q.to_dict().items():
        f,n,h=map(int,pp[6:9]);t=int(pp[0]-pp[1]);wt=3*f+4*n+2*h-2*t
        assert wt>=0
        if wt:continue
        assert f%2==0
        p=list(pp);p[0]=p[1]=p[6]=0;p[7]=n+f//2;p[8]=h+f//2
        a=tuple(p);A[a]=A.get(a,0)+c
    return ring.from_dict(A)
@lru_cache(None)
def full():return [(compact(n),compact(d)) for n,d in eliminate()]
def convert(p,keys):return reduce(p.compose(*(keys.get(j,x) for j,x in enumerate(vs))))
def main():
    rows=full()
    for tag,cor in [('H',{7:zero}),('N',{8:zero}),('full',{})]:
        for label,(p,q) in zip(('U','V','C'),rows):
            p,q=convert(p,cor),convert(q,cor);norm=(q if len(q)==1 else p if len(p)==1 else None)
            if tag=='H':
                pp=p//q if q in (one,-one) else p
            else:pp=p
            print(tag,label,'terms',len(p),len(q),'deg',p.degrees()[3:10],'parameters',[(vs[i],p.degrees()[i]) for i in (2,*range(13,len(vs))) if p.degrees()[i]],flush=True)
            Path('corner-%s-%s-num.json'%(tag,label)).write_text(str([(tuple(map(int,m)),str(c)) for m,c in p.to_dict().items()]))
            Path('corner-%s-%s-den.json'%(tag,label)).write_text(str([(tuple(map(int,m)),str(c)) for m,c in q.to_dict().items()]))
            if tag=='H':print(' ',p/q if q.is_constant() else q,flush=True)
if __name__=='__main__':main()
