from fast_universal_physical import data,profile
import finite_conic_normal as loc
from collections import defaultdict
from flint import fmpq
from functools import lru_cache
import sympy as S
O,Z,i,ed=loc.O,loc.Z,loc.i,loc.ed
def rawrows(p,qb=False):
 terms=defaultdict(lambda:Z)
 for m,c in p.to_dict().items():
  if (m[4]+m[5] if qb else m[5]+m[6])>loc.deg:continue
  key=tuple((j,int(e)) for j,e in enumerate(m[:7]) if e);co=c*i**int(m[7])
  for d,v in zip(m[8:],loc.pars):
   if d:co*=v**int(d)
  terms[key]+=loc.red(co)
 return [(key,y) for key,y in terms.items() if y]
@lru_cache(None)
def src(qb=False):return [(rawrows(f,qb),rawrows(g,qb)) for f,g in data()]
def run(tag,N=6):
 if tag=='QB':
  r=fmpq(3);q=-r*i;kk=-2+6*r-4*r*r;uu=2-2*r;vv=(6-8*r)*4*r*(1-r)**2
  bb=fmpq(832,3)*q**3*(1-r)**2
  st=[[loc.cst(kk)+ed*loc.K],[loc.cst(uu)+ed*loc.U],[loc.cst(vv)+ed*loc.V],[q],[ed*loc.L],[ed*loc.T],[loc.red(bb)+ed*loc.P]];idx=3
 elif tag.startswith('H'):
  h=fmpq(tag[1:]);st=[[loc.cst(-2+h)+ed*loc.K],[loc.cst(3-h)+ed*loc.U],[loc.cst(h)+ed*loc.V],[ed*loc.P],[-16*i],[ed*loc.T],[ed*loc.L]];idx=4
 else:
  if tag=='M0':k,u,v=-4,5,-18
  else:k,u,v=0,3,0
  st=[[loc.cst(k)+ed*loc.K],[loc.cst(u)+ed*loc.U],[loc.cst(v)+ed*loc.V],[i],[-48*i+ed*loc.P],[ed*loc.T],[ed*loc.L]];idx=3
 cs=[];raw=src(tag=="QB")
 for n in range(N+1):
  ev=loc.jexp(n,st);du,dv,cons=(ev(*row) for row in raw);cs.append(cons[n])
  if n==N:break
  k,u,v,q,g,a,b=st
  def cv(l,r):return loc.conv(l,r,n)
  def sm(l,c):return [loc.red(z*c) for z in l]
  def add(*l):return [loc.red(sum(z,Z)) for z in zip(*l)]
  cc=lambda val:[loc.cst(val)]+[Z]*n
  aa=add(cc(2),sm(q,-2*i),sm(a,2*i))
  rates=[v,du,dv,cv(q,add(u,sm(k,-1))),cv(g,add(aa,sm(k,-1),sm(u,-1))),cv(a,add(sm(a,-i),sm(k,-1))),cv(b,add(sm(aa,2),sm(k,-5),sm(u,-1),sm(a,-3*i)))]
  den=loc.inverse(rates[idx],n)
  for j,rt in enumerate(rates):st[j].append((O if n==0 else Z) if j==idx else cv(rt,den)[n]/(n+1))
 F=S.Matrix([loc.spoly(w).expand().coeff(S.Symbol('d')) for w in cs]);X=S.symbols('K U V P T L' if tag=='QB' else 'K U V T L P');M=F.jacobian(X)
 assert all(y.free_symbols==set() for y in M),(tag,[y.free_symbols for y in M if y.free_symbols][:4])
 ncols=4 if tag=='QB' else 3
 if loc.deg>=2:
  return quadratic(tag,cs,X,M)
 A=M[:,:ncols];cols=list(A.rref()[1]);rows=list(A.T.rref()[1]);print(tag,'shape rank',len(cols),flush=True)
 r=M[:,ncols:]-A[:,cols]*A.extract(rows,cols).inv()*M[rows,ncols:];
 if tag=='QB':
  assert (len(cols),r.rank())==(4,2)
  print('exceptional mixed curve has four shape and two geometric pivots',flush=True);return
 print(' rank U,B,Q(or G) =',r.rank(),'column ranks',[r[:,[0]].rank(),r[:,[1]].rank(),r[:,[2]].rank()],'joint U,B',r[:,:2].rank(),flush=True)
def quadratic(tag,cs,X,M):
 ed=S.Symbol('d');p=S.symbols('P');a=S.symbols('T');B=S.symbols('L')
 shape=list(X[:3]);needed=shape+[B];piv=[list(X).index(z) for z in needed]
 rows=list(M[:,piv].T.rref()[1]);A=M.extract(rows,piv);assert len(rows)==4
 rhs=-M.extract(rows,[3,5])*S.Matrix([a,p]);tmp=A.inv()*rhs;sol=dict(zip(needed,map(S.expand,tmp)));sub=S.Matrix([loc.spoly(z).expand().coeff(ed,2).xreplace(sol).expand() for z in cs]);rem=sub-M[:,piv]*A.inv()*sub.extract(rows,[0])
 vectors=[];pers=list(S.symbols(' '.join(str(v) for v in loc.pars)))
 for j,z in enumerate(rem):
  if j in rows:continue
  zz=S.Poly(S.expand(z),a,p);cc=[S.factor(zz.coeff_monomial(e),extension=S.I) for e in (a*p,a*a,p*p)];assert not cc[2];vectors.append(cc[:2])
 st=S.Matrix(vectors)
 ds=[S.factor(st[0,0]*st[j,1]-st[j,0]*st[0,1],extension=S.I) for j in range(1,st.rows)]
 A0,k1,m0,h12=S.symbols('A k1 m h12');P=S.Symbol('effective_profile')
 dd=[S.Poly(S.expand(q.subs(h12,P+A0*k1-2*A0*m0)),P,extension=S.I) for q in ds]
 assert S.gcd_list([v.as_expr() for v in dd],P,extension=S.I)==1
 print('two independent second-order null-normal columns at every effective profile',tag,flush=True)
if __name__=='__main__':
 import sys
 for tag in sys.argv[1:]:run(tag)
