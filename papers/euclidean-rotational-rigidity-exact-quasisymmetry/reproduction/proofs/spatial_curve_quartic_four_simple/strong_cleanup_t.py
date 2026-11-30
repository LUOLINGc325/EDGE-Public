from sy_shapes import *
from shape_base import *
from math import gcd,lcm
def primitive(f):
 if not f:return f
 cs=list(f.to_dict().values());from flint import fmpq
 content=fmpq(gcd(*(int(c.p)for c in cs)),lcm(*(int(c.q) for c in cs)))
 return f/content
def go(br):
 fs=files(br,3);idx=C.names().index('h40')
 for j in range(12,-1,-1):
  name='T'+str(j)
  if name not in fs or not fs[name].degrees()[idx]:continue
  f=fs[name];den=f.derivative(idx);print(br,name,'h40',small(den),flush=True)
  du=strip(den,br)
  if len(du)!=1 or any(du.degrees()):continue
  numerator=h40*den-f
  for n in ('T0','T1','T2','T3','T4','T5','T6','T7','T8','T9','T10','T11','T12'):
   if n not in fs:continue
   pol=primitive(fs[n]);v=primitive(strip(evaluate(pol,idx,numerator,den),br))
   if not v:continue
   print('clean',n,len(v),flush=True)
   path=Path(br+'_r4_'+n+'.dat')
   with path.open('w')as fh:
    for e,c in v.to_dict().items():fh.write(' '.join(map(str,e))+' '+str(c)+'\n')
  break
if __name__=='__main__':go(sys.argv[1])
