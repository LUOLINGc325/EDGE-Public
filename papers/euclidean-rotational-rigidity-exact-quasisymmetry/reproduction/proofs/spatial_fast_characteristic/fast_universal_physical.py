"""Regular charts at a characteristic slow-shear point with unbounded W."""
from pathlib import Path
import os,sys
import spatial_vertical_transport as physical_source
prod=Path(physical_source.__file__).resolve().parent
sys.path.insert(0,str(prod/'spatial_finite_characteristic'))
from finite_corner_system import eliminate
from spatial_vertical_transport import ring,variables,profile
from flint import fmpq_mpoly_ctx,fmpq
from collections import defaultdict
from functools import lru_cache
pers={str(k):k for k in profile}
Lam=(2*pers['A']*pers['m']-pers['A']*pers['k1']-3*pers['h12'])*pers['h03']+pers['h13']
GCTX=fmpq_mpoly_ctx.get(('k','u','v','q','g','a','b','i',*[str(p) for p in profile]))
def cut(q):
 gr=defaultdict(dict)
 for ex,c in q.to_dict().items():
  m=list(map(int,ex));b,f,n,h=m[2],m[6],m[7],m[8];j=m[0]-m[1];t=f+2*n+h-j;la=f-b
  if t<0:n-=t;h-=t;la+=2*t;t=0
  B=0
  if la<0:
   assert (b,t,la,h)==(3,0,-1,2) and n>=1
   la=0;b=0;h=0;n-=1;B=1
  key=(m[3],m[4],m[5],n,h,b,B,t,la)
  for y in range(9):m[y]=0
  d=gr[key];s=tuple(m);d[s]=d.get(s,0)+c
 out=defaultdict(fmpq);full=defaultdict(dict)
 for key,d in gr.items():
  expr=ring.from_dict(d)
  if key[6]:
   v=expr//Lam;assert expr==v*Lam;expr=v
  full[key]=expr
  if key[-2:]!=(0,0):continue
  for mm,c in expr.to_dict().items():
   assert not any(mm[10:13])
   kk=(*key[:7],int(mm[9]),*map(int,mm[13:]));out[kk]+=c
 return GCTX.from_dict(out),full
@lru_cache(None)
def data():
 raw=eliminate();return [(cut(n)[0],cut(d)[0]) for n,d in raw]
def main():
 for j,row in enumerate(data()):
  for h,p in enumerate(row):
   ex=p.degrees();print(j,h,'terms',len(p),'geometry',ex[:8],'profiles',[(str(s),o) for s,o in zip(profile,ex[8:]) if o],flush=True)
if __name__=='__main__':main()
