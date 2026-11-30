"""Weight-filtered physical fourth slot modulo the two regular differential equations."""
from pathlib import Path
from functools import lru_cache
from flint import fmpq,fmpq_mpoly_ctx
import gzip,re,sys,os
from math import prod,factorial
import spatial_curve_polar_faces as f
raw_names=('a ia w'.split()+['L'+str(j) for j in range(9)]+['M'+str(j) for j in range(9)]+
       'A m k k2 P2 h30 h12 h03 h40 h22 h13 h04 h50 h41 h32 h23 h14 h05'.split())
ns=['y','t','it',*raw_names[3:]]
S=fmpq_mpoly_ctx.get(tuple(ns));gen=S.gens();y,t,it=gen[:3];l=gen[3:12];n=gen[12:21];pars=gen[21:]
A,m,k,k2,P2,h30,h12,h03,h40,h22,h13,h04,h50,h41,h32,h23,h14,h05=pars
O=S.constant(1);z0=S.constant(0);rt=t*it-1;J=l[0]**2+n[0]**2
cut=int(os.getenv('CUT','7'));yc=y**cut
def red(p):return (p%yc)%rt if p else z0
def times(a,b):return red(a*b)
def idx(k):return ns.index(k)
def read(s):
 raw=Path(os.environ.get('RAWDIR','.'))/('fourthFull_'+s+'.txt.gz')
 z=gzip.open(raw,'rt').read().replace(' - ',' + -');res=[]
 for part in z.split(' + '):
  e=[0]*len(ns);sign=-1 if part[0]=='-'else 1
  if sign==-1:part=part[1:]
  cf=fmpq(sign)
  for mon in part.split('*'):
   if mon[0].isdigit():cf*=fmpq(mon);continue
   kv=mon.split('^');e[raw_names.index(kv[0])]=int(kv[1]) if len(kv)>1 else 1
  a,b,w=e[:3];j=a-b-w-sum((h+1)*(e[3+h]+e[12+h]) for h in range(9))
  e[:3]=[j,a,b];res.append((e,cf))
 v=min(e[0]for e,_ in res);d={}
 for e,co in res:
  e[0]-=v
  if e[0]<cut:d[tuple(e)]=d.get(tuple(e),0)+co
 return v,red(S.from_dict(d))
def lower():
 # The product source multiplies by an extra t-power to regularize the physical Laurent powers.
 rows=f.rows('strong')
 ans=[]
 for p in rows[:2]:
  d={}
  for ee,co in p.to_dict().items():
   e=list(map(int,ee));w=e[0]
   if w>=cut:continue
   v=[0]*len(ns);v[0]=w;v[1]=e[1]+sum(e[6:10]);v[3:7]=e[2:6];v[12:16]=e[6:10];v[21:33]=e[10:]
   d[tuple(v)]=d.get(tuple(v),0)+co
  pp=S.from_dict(d)
  tt=min(int(e[1])for e in pp.to_dict())
  ans.append(pp/(t**tt))
 return ans
U=red(1+A*y*y+2*y**3*t*t*n[0]-y**6*t**4)
vel=[-y*U,t*(U+1-l[0]),-it*(U+1-l[0]),
     *(l[i+1]-(i+1)*U*l[i]for i in range(8)),z0,
     *(n[i+1]-(i+1)*U*n[i]for i in range(8)),z0]
def theta(p):
 return red(sum((p.derivative(j)*r for j,r in enumerate(vel) if r),z0))
def co(p,idx):return p.derivative(idx)
def strip(p):
 if not p:return p
 # Remove t units globally with a Laurent leading convention.
 es=p.to_dict();minv=min(int(e[1])-int(e[2])for e in es);return red(p*(it**minv if minv>=0 else t**(-minv)))
def strf(p):return str(p) if len(p)<10 else str((len(p),p.degrees()[:21]))
def stats(p):
 from collections import Counter
 return sorted(Counter(int(e[0])for e in p.to_dict()).items())
def mulpow(a,b,ex):
 for j in range(ex):a=times(a,b)
 return a
def substitute_pair(p,idx,jdx,pa,pb,den):
 dic={};deg=0
 for e,c in p.to_dict().items():
  k=list(map(int,e));h=(k[idx],k[jdx]);deg=max(deg,sum(h));k[idx]=k[jdx]=0;dic.setdefault(h,{})[tuple(k)]=c
 total=z0
 for (a,b),d in dic.items():
  q=S.from_dict(d)
  q=mulpow(q,pa,a);q=mulpow(q,pb,b);q=mulpow(q,den,deg-a-b);total+=q
 return red(total)
