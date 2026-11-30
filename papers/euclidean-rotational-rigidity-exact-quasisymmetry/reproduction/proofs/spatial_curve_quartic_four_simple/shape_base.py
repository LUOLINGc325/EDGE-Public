from sy_shapes import *
from flint import fmpq,fmpq_mpoly_ctx
Q=fmpq_mpoly_ctx.get(('M','u','r','d','g'));M,U,Rt,d,gg=Q.gens()
def strong_convert(f):
 pars=parity(f,1,0,0); assert len(pars)==1
 par=next(iter(pars));out={}
 for e,co in f.to_dict().items():
  assert all(e[i]==0 for i in (0,1,6,7,8,9,10,11,12,13,14,15));hpow=(e[2]+e[5]-par)//2;ee=(e[5],e[4],e[3],hpow,0);out[ee]=out.get(ee,0)+co
 return Q.from_dict(out)
def stripunit(f,more=()):
 us=[U,Rt,Rt-1,d,d-1,*more]
 if not f:return f
 for a in us:
  while not(f%a):f=f/a
 return f
def coeff(f,idx,exp):
 return Q.from_dict({(*e[:idx],0,*e[idx+1:]):co for e,co in f.to_dict().items() if e[idx]==exp})
def desc(f): return str(f) if len(f)<16 else str((len(f),list(f.degrees())[:4]))
def strong_fs(n):
 fs=files('strong',n)
 return {k:stripunit(strong_convert(f)) for k,f in fs.items()}
if __name__=='__main__':
 fs=strong_fs(2)
 for key in sorted(fs):
  f=fs[key];print(key,desc(f) if key=='F7' else [(str(a) if len(a)<15 else desc(a),n) for a,n in coeff(f,0,2).factor()[1]],flush=True)
