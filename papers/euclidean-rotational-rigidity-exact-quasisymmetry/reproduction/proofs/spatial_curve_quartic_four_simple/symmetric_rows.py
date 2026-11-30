from flint import fmpq_mpoly_ctx
from functools import lru_cache
from math import prod
from pathlib import Path
import sys
from spatial_curve_period_rows import shear_rows
names=('y','x','h','r','u','m','k','H','K','G','h04','h22','q2','h40','h13','g')
C=fmpq_mpoly_ctx.get(names)
y,x,h,r,u,m,k,H,K,G,h04,h22,q2,h40,h13,g=C.gens()
one=C.constant(1);zero=C.constant(0);d=h*h;z0=h*(r-1);D=(1-d)*x*x+2*x+1+d*r;E=(1-d)*x+1+d
rel=y*y+x*x-r
def red(f):return f%rel
def theta(f):return red(-y*f.derivative(1)+x*f.derivative(0))
def setup(branch):
 if branch=='strong':
  V=-2+u*(2-(1+d)*r+(1-d)*x);A=1-(1-d)*u;grav=16*(1-d)*u*u*h*(r-1)
 else:
  V=u;A=one;grav=g
 def X(fr):
  num,n=fr
  return red(V*(theta(num)*D-n*num*theta(D))),n+1
 w=-y*E;p=V*y*((1-d)*x+1);xd=X((w,1))[0]
 MM=red(xd-A*D*D-w*w+z0*z0)/2
 p=[(p,1)];M=[(MM,1)]
 for i in range(3):p.append(X(p[-1]));M.append(X(M[-1]))
 imgs=[(z0,1),(w,1),*p,*M]
 prof={'A':(A,2),'m':(m,1),'k1':(k,1),'h30':(H,5),'h12':(K,3),'h03':(G,2),
       'h04':(h04,4),'h22':(h22,6),'P2':(q2,5),'h40':(h40,8),'h13':(h13,5),'k2':(zero,5)}
 return imgs,prof,grav
def engine(branch,rown):
 _,labels,raw=shear_rows();imgs,prof,grav=setup(branch)
 row=raw[rown];terms=row.to_dict()
 # Even D,F,T coefficients suffice after a first physical odd row forces h03=0.
 prot=('H','K')
 maxD=max(sum(fr[1]*e[i] for i,fr in enumerate(imgs)) for e in terms)
 maxM=max(sum(e[6:10]) for e in terms);highest=(5,6,9)[rown]
 @lru_cache(None)
 def geoterm(key):
  if not key:return one
  i,n=key[-1];return red(geoterm(key[:-1])*red(imgs[i][0]**n))
 parts={};cnt=0
 for e,c in terms.items():
  if any(e[i] and labels[i] in ('k2','h03','h13') for i in range(10,len(e))):continue
  num=geoterm(tuple((i,int(e[i])) for i in range(10) if e[i]))
  de=sum(d0*e[i] for i,(_,d0) in enumerate(imgs));be=int(de)
  pf=one
  for i in range(10,len(e)):
   ep=int(e[i])
   if ep:
    pp,b0=prof[labels[i]];pf*=pp**ep;be+=b0*ep
  assert be<=highest and (highest-be)%3==0,(be,e)
  key=(maxD-de,(highest-be)//3,maxM-sum(e[6:10]))
  parts[key]=parts.get(key,zero)+num*pf*c;cnt+=1
 print('used',branch,rown,cnt,'group-size',sum(len(z) for z in parts.values()),flush=True)
 out=sum((red(v*D**int(dd)*grav**i*z0**int(jm)) for (dd,i,jm),v in parts.items()),zero)
 print('sum-size',len(out),flush=True)
 while not(out%D):out=out/D;maxD-=1
 for unit in [h,r-1,1-d,u]:
  while not(out%unit):out=out/unit
 print('final',branch,rown,'pole',maxD,len(out),list(out.degrees())[:6],flush=True)
 path=Path(branch+'_even_'+str(rown)+'.dat')
 with path.open('w') as fh:
  for ex,co in out.to_dict().items():fh.write(' '.join(map(str,ex))+' '+str(co)+'\n')
def read(name):
 from flint import fmpq
 out={}
 for ln in Path(name).read_text().splitlines():
  es=ln.split();out[tuple(map(int,es[:-1]))]=fmpq(es[-1])
 return C.from_dict(out)
if __name__=='__main__':engine(sys.argv[1],int(sys.argv[2]))
