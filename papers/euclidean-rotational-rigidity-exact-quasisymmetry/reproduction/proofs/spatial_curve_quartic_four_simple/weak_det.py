from shape_base import *
from pathlib import Path
def load(ws):
 fs={p.stem.split('_')[-1]:read(p) for p in Path('.').glob('ws_'+ws+'_*.dat')}
 out={}
 for k,f in fs.items():
  assert len(parity(f,1,0,1))==1
  par=next(iter(parity(f,1,0,1)));w={}
  for e,c in f.to_dict().items():
   assert all(e[i]==0 for i in (0,1,6,7,8,9,10,11,12,13,14))
   ex=(e[5],e[4],e[3],(e[2]+e[5]+e[15]-par)//2,e[15]);w[ex]=w.get(ex,0)+c
  out[k]=stripunit(Q.from_dict(w))
 return out
def cof(f,j):return coeff(f,0,j)
def calc(ws):
 fs=load(ws);a=fs.get('D0');b=fs.get('D1');print('keys',list(fs),flush=True)
 if not a or not b:return
 def det(z):
  am=[cof(a,i)for i in range(3)];bm=[cof(b,i)for i in range(3)]
  return sum(((am[(i+1)%3]*bm[(i+2)%3]-am[(i+2)%3]*bm[(i+1)%3])*cof(z,i) for i in range(3)),Q.constant(0))
 for k in ['D0','D1','F7','F3','F2','F1','F0','T11','T9']:
  if k not in fs:continue
  f=fs[k];j=int(f.degrees()[0]);z=det(f) if j<=2 and (k.startswith('F') or k.startswith('T')) else (a.resultant(b,0) if k=='D0' else (f if k=='F7' else None))
  if z is None:continue
  print(k,'deg M',j,'det',[(str(p) if len(p)<22 else (len(p),list(p.degrees())[1:]),n) for p,n in z.factor()[1]] if z else 'zero',flush=True)
if __name__=='__main__':calc(sys.argv[1])
