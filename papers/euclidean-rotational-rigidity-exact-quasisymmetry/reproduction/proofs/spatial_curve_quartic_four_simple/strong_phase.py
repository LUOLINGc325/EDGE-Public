from flint import fmpq_mpoly_ctx
from functools import lru_cache
from math import prod
import sys
from pathlib import Path
from spatial_curve_period_rows import shear_rows
R=fmpq_mpoly_ctx.get(('y','x','h','r','u','m','k','H','K','G'))
y,x,h,r,u,m,k,H,K,G=R.gens();d=h*h;z0=h*(r-1);D=(1-d)*x*x+2*x+1+d*r;E=(1-d)*x+1+d
V=-2+u*(2-(1+d)*r+(1-d)*x);A=1-(1-d)*u;g=16*(1-d)*u*u*h*(r-1)
rel=y*y+x*x-r
def red(f):return f%rel
def theta(f):return red(-y*f.derivative(1)+x*f.derivative(0))
def X(fr):
 num,n=fr
 return red(V*(theta(num)*D-n*num*theta(D))),n+1
def geo():
 w=-y*E;p=V*y*((1-d)*x+1);xd=X((w,1))[0]
 N=red(xd-A*D*D-w*w+z0*z0)
 M=N/2
 return [(z0,1),(w,1),(p,1),(M,1)]
def physics():
 _,labels,raw=shear_rows();base=geo();p=[base[2]];M=[base[3]]
 for i in range(3):p.append(X(p[-1]));M.append(X(M[-1]))
 imgs=[base[0],base[1],*p,*M];prof={'A':(A,2),'m':(m,1),'k1':(k,1),'h30':(H,5),'h12':(K,3),'h03':(G,2)}
 for n,row in enumerate(raw[:1]):
  highest=(5,6,9)[n];maxD=0;maxM=max(sum(e[6:10]) for e in row.to_dict())
  for e in row.to_dict():
   maxD=max(maxD,sum(den*e[i] for i,(p,den) in enumerate(imgs)))
  print('maxD',maxD,flush=True)
  parts={}
  for e,c in row.to_dict().items():
   num=R.constant(c);de=0;be=0
   for i,ep in enumerate(e):
    if not ep:continue
    n1=int(ep)
    if i<10:
     pp,d0=imgs[i];num=red(num*pp**n1);de+=d0*n1;be+=(d0)*n1
    else:
     pp,b0=prof[labels[i]];num=red(num*pp**n1);be+=b0*n1
   assert be<=highest and (highest-be)%3==0,(be,e)
   assert maxD>=de
   key=(maxD-de,(highest-be)//3,maxM-sum(e[6:10]))
   parts[key]=parts.get(key,R.constant(0))+num
  out=sum((red(v*D**dd*g**i*z0**jm) for (dd,i,jm),v in parts.items()),R.constant(0))
  while not(out%D):out=out/D;maxD-=1
  print('final D degree',maxD,'terms',len(out),'degree',out.degrees(),flush=True)
  yield out
def go():
 print('M numerator monomials',len(geo()[3][0]),flush=True)
 out=next(physics())
 def co(row,ip,ix):
  return R.from_dict({(0,0,*e[2:]):val for e,val in row.to_dict().items() if e[0]==ip and e[1]==ix})
 for pp in (0,1):
  for j in range(int(out.degrees()[1])+1):
   f=co(out,pp,j)
   if not f:continue
   print(pp,j,len(f),flush=True)
 Path('strong_D.poly').write_text(str(out))
if __name__=='__main__':go()
