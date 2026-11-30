from reduce_sy import *
from math import gcd,lcm
from flint import fmpq
def pr(f):
 if not f:return f
 cf=f.coeffs();return f/fmpq(gcd(*(int(x.p) for x in cf)),lcm(*(int(x.q)for x in cf)))
def start(which):
 all0=[rows_of('weak',i) for i in range(3)]
 labels=[k+str(j) for k,ls in zip('DFT',all0) for j in range(len(ls))]
 f0=[p for pp in all0 for p in pp];ggidx=C.names().index('g')
 qp={'minusone':-1,'minustwo':-2,'minusthree':-3}.get(which)
 units=[h,h-1,h+1,r-1,r,u,h*h*r+1]
 if qp is not None:
  im=list(C.gens());im[C.names().index('u')]=one*qp
  f0=[f.compose(*im) for f in f0]
 if which in ('generic','minusthree'):
  us=u if qp is None else one*qp;N=2*(us+2)**2*(1-h*h);D=h*(r-1)*(4+9*us)
  for v in [4+9*us,us+1,us+2]:
   if any(v.degrees()):units.append(v)
  f0=[evaluate(f,ggidx,N,D) for f in f0]
 else:units.append(g)
 if which=='generic':units.append(u+3)
 def clean(f):
  if not f:return f
  for v in units:
   while not(f%v):f=f/v
  return pr(f)
 f0=[clean(f) for f in f0]
 for key,refs in [('H',['D4']),('K',['D3','D1','D0','D2']),('k',['D2','D0','D1','D3']),('h22',['F6']),('h04',['F5']),('q2',['F4']),('h40',['T10','T9','T0'])]:
  idx=C.names().index(key)
  for name in refs:
   f=f0[labels.index(name)]
   if not f or f.degrees()[idx]!=1:continue
   den=f.derivative(idx)
   du=clean(den)
   if len(du)!=1 or any(du.degrees()): print('alternate pivot',which,key,name,small(du),flush=True);continue
   num=C.gen(idx)*den-f
   f0=[clean(evaluate(p,idx,num,den)) if p and p.degrees()[idx] else p for p in f0]
   print('pivot',which,key,name,flush=True);break
  else:print('no pivot',which,key,flush=True)
 for name,f in zip(labels,f0):
  if not f:continue
  print(which,name,len(f),list(f.degrees())[2:9],flush=True)
  path=Path('ws_'+which+'_'+name+'.dat')
  with path.open('w')as fh:
   for e,c in f.to_dict().items():fh.write(' '.join(map(str,e))+' '+str(c)+'\n')
if __name__=='__main__':start(sys.argv[1])
