"""Linear conic test in the full divergent-W chart, including its independent exceptional profile."""
from fast_universal_physical import eliminate
import finite_conic_normal as loc
from spatial_vertical_transport import ring,variables,profile
from collections import defaultdict
from functools import lru_cache
from flint import fmpq
import sympy as S
i=loc.i;Z=loc.Z;O=loc.O
def convert(p):
 grouped=defaultdict(dict)
 for ex,c in p.to_dict().items():
  m=list(map(int,ex));w,f,n,h=m[2],m[6],m[7],m[8];j=m[0]-m[1]
  z=f+2*n-j;la=f+2*h-w;P=max(-z,0);la-=2*P;z=max(z,0)
  B=0
  if la<0:
   assert (z,la,w,P)==(0,-1,3,2)
   B=1;w=P=la=0
  key=(m[3],m[4],m[5],n-h,w,B,z,la,P)
  for ix in range(9):m[ix]=0
  d=grouped[key];mon=tuple(m);d[mon]=d.get(mon,0)+c
 ans=[];mind=0
 pers={str(k):k for k in profile}
 Lam=(2*pers['A']*pers['m']-pers['A']*pers['k1']-3*pers['h12'])*pers['h03']+pers['h13']
 for key,poly in grouped.items():
  expr=ring.from_dict(poly)
  if key[5]:
   raw=expr//Lam;assert raw*Lam==expr;expr=raw
  if any(key[6:]) or sum(key[4:6])>1:continue
  co=Z
  for m,c in expr.to_dict().items():
   assert not any(m[10:]),(key,str(expr))
   co+=c*i**int(m[9])
  if co:ans.append((key[:6],loc.red(co)));mind=min(mind,key[3])
 return ans,mind
@lru_cache(None)
def source():
 out=[]
 for p,q in eliminate():
  a,aa=convert(p);b,bb=convert(q);ofs=-min(aa,bb)
  def pack(rr):return [(tuple((j,e+(ofs if j==3 else 0)) for j,e in enumerate(m) if e+(ofs if j==3 else 0)),co) for m,co in rr]
  out.append((pack(a),pack(b)))
 return out
def calculation():
 q0=7-i
 st=[[-56*i+loc.ed*loc.K],[-8+loc.ed*loc.U],[loc.cst(7120)+loc.ed*loc.V],[q0],[loc.ed*loc.T],[loc.ed*loc.L]]
 source0=source();cs=[]
 for n in range(6):
  ev=loc.jexp(n,st);du,dv,cons=(ev(*row) for row in source0);cs.append(cons[n])
  if n==5:break
  k,u,v,q,us,B=st
  def cv(a,b):return loc.conv(a,b,n)
  def add(*a):return [loc.red(sum(z,Z)) for z in zip(*a)]
  def sc(a,f):return [loc.red(z*f) for z in a]
  cb=lambda c:[loc.cst(c)]+[Z]*n
  uq=cv(q,add(u,sc(k,-1)));den=loc.inverse(uq,n)
  # Rows involving fast amplitudes only need the central log-rates to first order.
  # delta log W has zero central value, delta log z=2*i*(q+i).
  rr=[v,du,dv,None,sc(cv(us,k),-1),cv(B,add(sc(k,-6),sc(q,-4*i),cb(4)))]
  for l,rate in enumerate(rr):
   if l==3:st[l].append(O if n==0 else Z);continue
   st[l].append(cv(den,rate)[n]/(n+1))
 xs=S.symbols('K U V T L');ed=S.Symbol('d')
 rows=[loc.spoly(p).expand().coeff(ed) for p in cs];mat,_=S.linear_eq_to_matrix(rows,xs)
 print('rank shapes and both geometric columns',mat.rank(),flush=True)
 print('first shape rank',mat[:3,:3].rank(),flush=True)
 rem=mat[3:,3:]-mat[3:,:3]*mat[:3,:3].inv()*mat[:3,3:]
 assert rem.rank()==2
 assert mat.rank()==5
if __name__=='__main__':calculation()
