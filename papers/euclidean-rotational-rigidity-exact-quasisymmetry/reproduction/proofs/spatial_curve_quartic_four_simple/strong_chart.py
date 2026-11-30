from shape_base import *
from functools import lru_cache
from flint import fmpq
P=fmpq_mpoly_ctx.get(('M','s','d'));m,s,d0=P.gens();one0=P.constant(1);zero0=P.constant(0)
num=-3*(d0+1)**2*(s+1)*(s+2);den=(13*d0*d0+6*d0-3)*s+(22*d0-6)*(d0+1)
units=(s,s+1,s+2,d0,d0-1,d0+1,den,s*den-(d0+1)*num)
@lru_cache(None)
def monomial(k,j,h0,l,i):
 return num**k * den**j * (d0+1)**h0 * s**l * d0**i
def subst(f):
 ex=f.to_dict();lo=min(e[1]-e[2] for e in ex);hi=max(e[1]-e[2] for e in ex);jr=max(e[2] for e in ex)
 g=zero0
 for e,c in ex.items():
  assert e[4]==0
  g+=c*m**int(e[0])*monomial(int(e[1]-e[2]-lo),int(hi-e[1]+e[2]),int(jr-e[2]),int(e[2]),int(e[3]))
 if not g:return g
 for v in units:
  while not(g%v):g=g/v
 return g
def special(f):
 # s=-1 and 9d²+10d-3=0; r=-1/[u(d+1)], u !=0.
 ej=f.to_dict();lo=min(e[1]-e[2] for e in ej);jr=max(e[2] for e in ej)
 return sum((c*m**int(e[0])*d0**int(e[3])*s**int(e[1]-e[2]-lo)*(-1)**int(e[2])*(d0+1)**int(jr-e[2]) for e,c in ej.items()),zero0)%(9*d0**2+10*d0-3)
def prim(p):
 if not p:return p
 content,fs=p.factor()
 return prod((f**n for f,n in fs),start=one0)
def go(n):
 fs=strong_fs(n)
 out={};refs=[]
 for key,f in sorted(fs.items()):
  h=subst(f)
  if not h:continue
  val=prim(h)
  if val in refs:continue
  refs.append(val);out[key]=val
  print(key,len(val),list(val.degrees()),flush=True)
 def save(fs,chart):
  for k,c in fs.items():Path('strong_'+chart+'_'+k+'.txt').write_text(str(c))
 save(out,'chart'+str(n))
 save({k:prim(special(f)) for k,f in fs.items() if k!='F7'},'corner'+str(n))
if __name__=='__main__':go(int(sys.argv[1]))
