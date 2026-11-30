from strong_project import *
import time
def high(name,R=P,p=None):
 out={}
 for line in Path('strong_chart3_'+name+'.dat').read_text().splitlines():
  z=line.split();c=fmpq(z[-1]);co=int(c.p)*pow(int(c.q),-1,p)%p if p else c
  out[tuple(map(int,z[:-1]))]=co
 return R.from_dict(out)
def go(mod=False):
 p=32003 if mod else None
 if p:
  from flint import nmod_mpoly_ctx
  S=nmod_mpoly_ctx.get(('M','s','d'),p)
 else:S=P
 def conv(f):
  if not p:return f
  return S.from_dict({e:int(c.p)*pow(int(c.q),-1,p)%p for e,c in f.to_dict().items()})
 eps=S.gens()[2];fs=decode();Bfs=fac(fs['D0'].resultant(fs['D1'],0));a=conv(fs['D0'])
 for ff,n in Bfs:
  b=conv(ff);print('base',small(ff),flush=True);gc=None
  for which in ['T9','T8','T7']:
   t=high(which,S,p);print('start',which,flush=True)
   rr=a.resultant(t,0);print('first',len(rr),list(rr.degrees()),flush=True)
   if rr% b==0:print('entire',flush=True);continue
   v=b.resultant(rr,1);print('second',len(v),list(v.degrees()),flush=True)
   gc=v if gc is None else gc.gcd(v)
   print('gcd',gc.degrees()[2],[(str(f) if len(f)<9 else 'deg'+str(f.degrees()[2]),m) for f,m in gc.factor()[1]] if p or gc.degrees()[2]<150 else '',flush=True)
if __name__=='__main__':go(len(sys.argv)>1)
