"""Frobenius at the x=2 continuation of an outer H wall."""
from fast_universal_physical import data,profile
import fast_wall_frobenius as fj
from fast_H_inner_spectrum import time_field
from collections import defaultdict
from functools import lru_cache
from flint import fmpq
import sympy as S,os,sys
from pathlib import Path
Z,O,i=fj.Z,fj.O,fj.i
@lru_cache(None)
def source(case):
 raw=[]
 for n,h in data():
  def proj(p):
   oo=defaultdict(lambda:Z);h12=tuple(str(p) for p in profile).index('h12')
   for m,c in p.to_dict().items():
    q,g,a,b=map(int,m[3:7])
    if any(e and v not in case for e,v in [(q,'q'),(a,'a'),(b,'b')]):continue
    ps=tuple(map(int,m[8:]))
    if any(ps):
     hh=tuple(str(z) for z in profile).index('h22')
     if sum(ps)!=ps[h12]+ps[hh]:continue
    co=c*(-16)**g*i**int(q+g+a+b+m[7])*fj.G**ps[h12]*fj.B**ps[tuple(str(z) for z in profile).index('h22')]
    ex=tuple((j,int(y)) for j,y in enumerate((*m[:3],g,q,a,b)) if y);oo[ex]+=co
   return [(e,fj.red(x)) for e,x in oo.items() if fj.red(x)]
  raw.append((proj(n),proj(h)))
 return raw
@lru_cache(None)
def mat(case,theta):
 ys,field,C0=time_field(case);th=S.Rational(theta);base=dict(zip(ys,[-2+2*th,4-2*th,0,2,0,0,0]))
 J=field.jacobian(ys).subs(base);L=S.Matrix([C0]).jacobian(ys).subs(base)
 assert not any(z.free_symbols for z in list(J)+list(L))
 return J,L,[fmpq(str(base[v])) for v in ys]
def calc(case,h,N=12):
 J,L,bs=mat(case,h);raw=source(case);speed=1 if h=='1/2' else 2
 st=[[k*O] for k in bs];k,u,v,x,q,a,b=st;fr=[fj.d,fj.c];sums=[];tr=[]
 def rec(z,n):
  z=fj.red(z)
  if z:sums.append(z/next(iter(z.to_dict().values())));tr.append(n)
 def cv(l,r,n):return fj.cv(l,r,n)
 for n in range(1,N+1):
  for s in st:s.append(Z)
  for j,amp,co,pts in [(4,fj.Q,[(1,u),(-1,k)],0),(5,fj.A,[(1,a),(-1,k)],0),(6,fj.B,[(4,q),(-1,a),(-5,k),(-1,u)],4)]:
   l=st[j];now=sum((p*cv(l,y,n)[n] for p,y in co),Z)+pts*l[n];mu=J[j,j]
   if n*speed==mu:
    rec(now,n)
    if 'qab'[j-4] in case:l[n]=O if 'qab'[j-4]==os.getenv('HINORM',case[0]) else amp
   elif 'qab'[j-4] in case:l[n]=now/fmpq(str(n*speed-mu))
  ev=fj.jets(n,st,raw)
  aa=[2*O]+[2*q[j]-2*a[j] for j in range(1,n+1)]
  xd=cv(x,[z-t-w for z,t,w in zip(aa,k,u)],n)[n]
  rhs=[v[n],ev(0),ev(1),xd,fj.red(-i*ev(2))]
  M=(n*speed*S.eye(4)-J[:4,:4]).col_join(-L[:,:4])
  piv=list(M.rref()[1]);rows=list(M[:,piv].T.rref()[1]);unp=[j for j in range(4) if j not in piv]
  for j in unp:
   assert fr,(h,case,n,j)
   st[j][n]=fr.pop(0)
  for j in range(5):rhs[j]-=sum((fmpq(str(M[j,o]))*st[o][n] for o in unp),Z)
  ii=M.extract(rows,piv).inv()
  for u0,j in enumerate(piv):st[j][n]=fj.red(sum((fmpq(str(ii[u0,o]))*rhs[m] for o,m in enumerate(rows)),Z))
  for j in range(5):rec(rhs[j]-sum((fmpq(str(M[j,o]))*st[o][n] for o in piv),Z),n)
 return sums,tr
def standard(case,h,rows,ns):
 norm=os.getenv('HINORM',case[0]);ge={'q':'Q','a':'A','b':'B'};cols=['d','c','G']+[ge[s] for s in case if s!=norm]
 product=[ge[s] for s in case if s!=norm];sat=['inv*'+'*'.join(product)+'-1'] if product else []
 if 'q' in case and 'a' in case:cols+=['B']
 if product:cols+=['inv']
 assert not any(any(e[6] for e in x.to_dict()) for x in rows)
 fs=[str(q) for q in rows]+sat
 text='ring R=0,('+','.join(cols)+'),dp;option(redSB);ideal I='+','.join(fs or ['0'])+';ideal J=std(I);size(J);dim(J);J;quit;'
 fn='fast-inner-'+h.replace('/','_')+'-'+case+'.sing';Path(fn).write_text(text);ans=fj.sg(text) if not os.getenv('FNOGB') else 'stored'
 if not os.getenv('FNOGB'):assert 'J[1]=1' in ans,(case,h,ans)
 print('H2',h,case,'nonzero at',ns,'basis',ans.split('details.')[-1].strip(),flush=True)
if __name__=='__main__':
 h=sys.argv[1];n=int(os.getenv('FW','10'))
 for case in sys.argv[2:]:
  rr,ns=calc(case,h,n);standard(case,h,rr,ns)
