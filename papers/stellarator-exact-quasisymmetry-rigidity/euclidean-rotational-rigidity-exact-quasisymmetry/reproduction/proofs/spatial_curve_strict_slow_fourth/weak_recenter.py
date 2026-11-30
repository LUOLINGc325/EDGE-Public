"""Resolve the dropping differential order by the weak D pivot for ell_1."""
from corners import parse,geom
from lower_normal import *
def run():
 from collections import Counter
 K=2
 trunc=lambda p:p%(t**K)
 pp0={}
 for e,c in parse():
  nm=sum(e[12:21]);ee=e[0]+nm-6;aa=e[1]-e[2];assert ee>=0 and aa>=0 and aa%2==0
  eta=aa//2
  if eta>=K:continue
  e[0],e[1],e[2]=ee,eta,0;k0=tuple(e);pp0[k0]=pp0.get(k0,0)+fmpq(str(c))
 pp=S.from_dict(pp0);print('source',len(pp),flush=True)
 D=f.rows('weak')[0];ds={}
 for e,c in D.to_dict().items():
  if e[1]>=K:continue
  ds[(*e[:2],0,*e[2:6],0,0,0,0,0,*e[6:10],0,0,0,0,0,*e[10:],0,0,0,0,0,0)]=c
 D=S.from_dict(ds)
 d0=D%t
 assert d0.derivative(4)==-1
 def pieces(poly):
  out={}
  for e,c in poly.to_dict().items():
   ee=list(map(int,e));u=ee[4];ee[4]=0;out.setdefault(u,{})[tuple(ee)]=c
  return {u:S.from_dict(dic) for u,dic in out.items()}
 def calc(terms,h):
  val=z0
  for j in reversed(range(max(terms)+1)):val=trunc(val*h+terms.get(j,z0))
  return val
 disc=pieces(D+l[1]);h=d0+l[1];assert not h.derivative(4)
 for i in range(1,K):h=calc(disc,h)
 assert trunc(calc(pieces(D),h))==0
 pp=calc(pieces(pp),h)
 st=Counter(e[1]for e in pp.to_dict());print('after D by t order',sorted(st.items()),flush=True)
 assert pp and min(st)==1
 a0=min(st);p=S.from_dict({e:c for e,c in pp.to_dict().items()if e[1]==a0})/t**a0
 e0=min(e[0] for e in p.to_dict());print('lowest y in first eta',e0,flush=True)
 if e0:print('full eta/y Newton',sorted((e[0],e[1])for e in pp.to_dict())[:10],flush=True)
 edge=S.from_dict({e:c for e,c in p.to_dict().items()if e[0]==0})
 from corners import geom,lam
 vals,hh,nn,redg=geom('weak')
 import sympy as sp
 pred=sum(sp.Rational(str(c))*prod(z**int(k)for k,z in zip(e,vals)if k)for e,c in edge.to_dict().items())
 ans=redg(pred.subs(vals[30],hh).subs(vals[12],nn))
 assert sp.cancel(ans+sp.Rational(2**32,3)*(lam-2)**8*(2*lam-1))==0
 print('weak corner',ans,flush=True)
 if len(p)<3000:open('weak_edge.raw','w').write(str(p))
if __name__=='__main__':run()
