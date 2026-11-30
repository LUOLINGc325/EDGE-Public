"""Exact critical jets after all seventh-order real-profile constraints."""
from flint import fmpq,fmpq_mpoly_ctx
from math import prod
from collections import defaultdict
from corners import parse
from pathlib import Path
import spatial_curve_polar_faces as f
import sys,os
from functools import lru_cache
ns='x c A m d H M0 k2 P2 h40 h50 h41 h32 h23 h14 h05 u v amp'.split()
R=fmpq_mpoly_ctx.get(tuple(ns));G=R.gens()
x,c,A,m,d,H,M0,k2,P2,h40,h50,h41,h32,h23,h14,h05,u,v,amp=G
Q=fmpq
Z0={'z1':Q(-1,36),'z2':Q(5,2332),'coupled':Q(-3711,231616)}
mode=sys.argv[1];Z=Z0[mode];C=Q(-119795,3711)
top=int(sys.argv[2])if len(sys.argv)>2 else 2
one=R.constant(1);zero=R.constant(0);xx=x**(top+1)
def red(p):
 return (p%xx)%(c**2-C) if mode=='coupled' else p%xx
def dot(a,b):return red(a*b)
def scalarinv(p):
 if p.is_constant():return one/p
 conj=p-2*c*p.derivative(1);h=red(p*conj)
 assert h.is_constant() and h
 return conj/h
def at(p,i):
 return R.from_dict({(0,*es[1:]):co for es,co in p.to_dict().items()if es[0]==i})
def iv(s):
 t=one
 for _ in range((top+1).bit_length()):t=dot(t,2-dot(s,t))
 return t
def state(a,b):
 eu=lambda p:x*p.derivative(0)
 U=red(1+A*x*x+2*x**3*Z*dot(a,a)*b-x**6*Z**2*dot(a,a)**2)
 l0=red(1+dot(U,1+dot(eu(a),iv(a))))
 ll=[l0];nn=[b]
 for j in range(8):
  ll.append(dot(U,(j+1)*ll[-1]-eu(ll[-1])))
  nn.append(dot(U,(j+1)*nn[-1]-eu(nn[-1])))
 return ll,nn
def raw_data(p,shift):
 rows=[]
 for e,co in p.to_dict().items():
  i=int(e[0])-shift
  if i<0:continue
  if i>top:continue
  rows.append((i,int(e[1])+sum(map(int,e[6:10])),[*map(int,e[2:6]),0,0,0,0,0],[*map(int,e[6:10]),0,0,0,0,0],[*map(int,e[10:]),0,0,0,0,0,0],co))
 return rows
def fourth_data(ps,shift):
 return [(e[0]-shift,e[1]-e[2],e[3:12],e[12:21],e[21:],Q(str(co))) for e,co in ps if shift<=e[0]<=shift+top]
def comp(rows,pro):
 # The common t0 parity of an equation is a harmless nonzero constant.
 parity={j%2 for _,j,*_ in rows};assert len(parity)==1,parity
 parity=next(iter(parity));groups={}
 for i,j,l,n,p,c0 in rows:
  co=c0*Z**((j-parity)//2)*prod(v**h for v,h in zip(pro,p)if h)
  key=(i,j,tuple(l),tuple(n));groups[key]=groups.get(key,zero)+co
 return [(i,j,es,ns,red(c0))for (i,j,es,ns),c0 in groups.items()if c0]
def ev(data,a,b,r):
 ls,ns=state(a,b);ainv=iv(a)
 @lru_cache(None)
 def powr(j,k):
  if k==0:return one
  if j==0:q=a if k>0 else ainv
  elif j<=9:q=ls[j-1]
  else:q=ns[j-10]
  return dot(q,powr(j,k-1 if k>0 else k+1))
 res=zero
 for n0,j,es,ms,cf in data:
  if n0>r:continue
  p=dot(cf,powr(0,j))
  for t0,h in enumerate((*es,*ms),1):
   if h:p=dot(p,powr(t0,h))
   if not p:break
  if p:res+=at(p,r-n0)
 return red(res)
def profiles():
 dd=d if mode!='coupled' else -Q(39487673,2601414)*m
 k=dd+2*m;hh=H-A*A*dd
 if mode=='z1':h04=(-36*A*dd**2-115*k+360*m-112*M0)/216
 elif mode=='z2':h04=(-2332*A*dd**2+3715*k-16872*m-34608*M0)/13992
 else:h04=(-318448904*A*dd**2+6348623855*k-19241031048*m)/1910693424
 hs=-80*Z if mode!='coupled' else -Q(145,16)
 h12=one*hs+A*dd
 if mode!='coupled':
  h22=3*H*dd+6*A*h04-(240*Z+Q(1,2))*A*dd+6288*Z**2+18*Z-Q(1,2)
 else:h22=3*H*dd+6*A*h04-Q(443,16)*A*dd+Q(2433,16)*Z+Q(66565,1024)
 return [A,m,k,k2,P2,hh,h12,zero,h40,h22,zero,h04,h50,h41,h32,h23,h14,h05]
def run():
 pr=profiles();rows=f.rows('strong')
 D,F=[comp(raw_data(p,0),pr)for p in rows[:2]]
 V=f.residue('strong',rows,lambda p:p%f.y**(7+top),8 if mode=='coupled' else 4)
 T=comp(raw_data(V,6),pr);Q0=comp(fourth_data(parse(),6),pr)
 aa=one;bb=c if mode=='coupled' else zero
 for i in range(top+1):
  if i:
   ds,fs=ev(D,aa+u*x**i,bb+v*x**i,i),ev(F,aa+u*x**i,bb+v*x**i,i)
   al,be,ga,de=ds.derivative(16),ds.derivative(17),fs.derivative(16),fs.derivative(17)
   b1=al*u+be*v-ds;b2=ga*u+de*v-fs
   den=red(al*de-be*ga)
   if not den:
    print('resonance',i,'forcing',b1,b2,flush=True)
    assert not b1.derivative(16) and not b1.derivative(17)
    if mode=='z1' and i==5:
     # D fixes the radial coefficient, F has no new angular coefficient.
     vi=amp;ui=red((b1-be*vi)*scalarinv(al))
     back=red(ga*ui+de*vi-b2)
     print('remaining resonance condition',back,flush=True)
    else:raise ValueError('unhandled resonance')
   else:
    val=scalarinv(den)
    ui=red((b1*de-be*b2)*val);vi=red((al*b2-ga*b1)*val)
   images=list(G);images[16]=ui;images[17]=vi
   assert not red(ds.compose(*images)) and not red(fs.compose(*images))
   aa+=ui*x**i;bb+=vi*x**i
   print('jet',i,'radial/angular supports',len(ui),len(vi),flush=True)
  for key,p in [('T',T),('Q',Q0)]:
   co=ev(p,aa,bb,i)
   if i<2:assert not co
   print(key,i,len(co),str(co.factor())if len(co)<=50 else str(co.degrees()),flush=True)
   if i>=2:
    with Path('jet_'+mode+'_'+key+str(i)+'.raw').open('w')as dst:dst.write(str(co))
if __name__=='__main__':run()
