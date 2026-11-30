from functools import lru_cache
from pathlib import Path
from flint import fmpq_mpoly_ctx
import sys
from spatial_curve_period_rows import shear_rows
from math import gcd,lcm
from flint import fmpq
names=('y','x','h','r','t','m','k','H','K','g','h04','h22','ee','h40','h13')
C=fmpq_mpoly_ctx.get(names);y,x,h,r,t,m,k,H,K,g,h04,h22,ee,h40,h13=C.gens();one=C.constant(1);zero=C.constant(0)
d=h*h;rel=x*x+y*y-r;z0=h*(r-1-t*t)
def red(f):return f%rel
D=red((x+1)**2+d*(y+t)**2)
w=red(d*(x-1)*(y+t)-(y-t)*(x+1))
def angle(f):return red(-y*f.derivative(1)+x*f.derivative(0))
def build(q,n):
 def X(fr):
  num,n=fr
  return red(q*(angle(num)*D-n*num*angle(D))),n+1
 p=[(-q*angle(D)/2,1)]
 M=[(red(X((w,1))[0]-D*D-w*w+z0*z0)/2,1)]
 for ii in range(3):p.append(X(p[-1]));M.append(X(M[-1]))
 imgs=[(z0,1),(w,1),*p,*M]
 G=-3*(1-d)*t/2 if q==-1 else zero # denominator z0
 prof={'A':(one,2),'m':(m,1),'k1':(k,1),'h30':(H,5),'h12':(K,3),'h03':(G,2),
        'h04':(h04,4),'h22':(h22,6),'P2':(ee,5),'h40':(h40,8),'h13':(h13,5),'k2':(zero,5)}
 _,labels,raw=shear_rows();row=raw[n];terms=row.to_dict()
 maxD=max(sum(e[i]*a[1] for i,a in enumerate(imgs)) for e in terms)
 maxM=max(sum(e[6:10])+e[labels.index('h03')] for e in terms)
 @lru_cache(None)
 def mp(es):
  if not es:return one
  i,n=es[-1];return red(mp(es[:-1])*red(imgs[i][0]**n))
 parts={}
 for e,c in terms.items():
  if e[labels.index('k2')]:continue
  num=mp(tuple((i,int(e[i]))for i in range(10)if e[i]));de=sum(e[i]*z[1]for i,z in enumerate(imgs));be=de
  pf=one
  for i in range(10,len(e)):
   if e[i]:f,p=prof[labels[i]];pf*=f**int(e[i]);be+=e[i]*p
  if not pf:continue
  hi=(5,6,9)[n];assert hi>=be and (hi-be)%3==0,(hi,be,e)
  j=(maxD-de,(hi-be)//3,maxM-sum(e[6:10])-e[labels.index('h03')])
  parts[j]=parts.get(j,zero)+num*pf*c
 out=sum((red(f*red(D**int(a))*g**int(b)*z0**int(c)) for (a,b,c),f in parts.items()),zero)
 # Division by D is in the circle coordinate ring. Use D times conjugate in y.
 Dbar=D.compose(*[-y,*C.gens()[1:]]);Dnorm=red(D*Dbar)
 while True:
  cand=red(out*Dbar)
  if cand%Dnorm:break
  out=cand/Dnorm;maxD-=1
 for un in [h,h-1,h+1,r,r-1-t*t,t,g]:
  while not(out%un):out=out/un
 print('raw',q,n,'pole',maxD,len(out),list(out.degrees())[:7],flush=True)
 with Path('asym_'+str(-q)+'_'+str(n)+'.dat').open('w')as fh:
  for e,c in out.to_dict().items():fh.write(' '.join(map(str,e))+' '+str(c)+'\n')
if __name__=='__main__':build(int(sys.argv[1]),int(sys.argv[2]))
