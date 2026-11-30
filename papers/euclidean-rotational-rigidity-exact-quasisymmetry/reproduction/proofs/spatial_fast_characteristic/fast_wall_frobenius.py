"""Exact formal leaf through the fast characteristic centre, retaining selected leading variables."""
from fast_universal_physical import data,profile,GCTX
from finite_singular import sg
from flint import fmpq_mpoly_ctx,fmpq
from functools import lru_cache
from pathlib import Path
import os,sys,sympy as S
from collections import defaultdict
ctx=fmpq_mpoly_ctx.get(('d','c','Q','G','A','B','i'));d,c,Q,G,A,B,i=ctx.gens();O=ctx.constant(1);Z=ctx.constant(0)
def red(p):return p%(i*i+1)
def cv(a,b,n):return [red(sum((a[j]*b[k-j] for j in range(max(0,k-len(b)+1),min(k+1,len(a))) if a[j] and b[k-j]),Z)) for k in range(n+1)]
def inv(a,n):
 c=a[0];ic=c.compose(d,globals()['c'],Q,G,A,B,-i);cc=red(c*ic);assert cc.is_constant();ic/=next(iter(cc.to_dict().values()));s=[ic]
 for k in range(1,n+1):s.append(red(-ic*sum((a[j]*s[k-j] for j in range(1,min(k+1,len(a))) if a[j] and s[k-j]),Z)))
 return s
def emit(p,case):
 terms=defaultdict(lambda:Z)
 for m,cc in p.to_dict().items():
  if any(m[j+3] and n not in case for j,n in enumerate('qgab')):continue
  if any(m[8:]):
   assert 'g' in case and 'a' in case,(case,m)
   ph=tuple(map(int,m[8:]));hi=tuple(str(y) for y in profile).index('h12')
   hh=tuple(str(y) for y in profile).index('h22')
   if sum(ph)!=ph[hi]+ph[hh]:continue
   if 'q' in case:
    assert os.getenv('FFNORMAL')=='a' and 'b' not in case
    cc*=A**ph[hi]*B**ph[hh]
   else:cc*=Q**ph[hi]
  idx=tuple((j,int(e)) for j,e in enumerate(m[:7]) if e);terms[idx]+=cc*i**int(m[7])
 return [(a,red(x)) for a,x in terms.items() if x]
def jets(n,st,rows):
 @lru_cache(None)
 def power(j,e):
  if e==1:return st[j][:n+1]
  return cv(power(j,e//2),power(j,e-e//2),n)
 @lru_cache(None)
 def mon(m):
  if not m:return [O]+[Z]*n
  if len(m)==1:return power(*m[0])
  return cv(mon(m[:-1]),power(*m[-1]),n)
 def pol(seq):
  out=[Z]*(n+1)
  for m,k in seq:
   for j,val in enumerate(mon(m)):
    if val:out[j]+=k*val
  return [red(v) for v in out]
 return lambda j: cv(pol(rows[j][0]),inv(pol(rows[j][1]),n),n)[n]
def calc(case,N=12):
 raw=[(emit(f,case),emit(g,case)) for f,g in data()]
 st=[[-2*O],[2*O],[Z],[Z],[Z],[Z],[Z]];k,u,v,q,g,a,b=st
 ks,us,vs=S.symbols('k u v');h=ks+us
 ff=(vs,h*(2-ks-h)-vs,-2*h*ks**2-2*h*ks-2*h*vs+4*h-2*ks**3-4*ks**2-4*ks*vs-2*vs)
 J=S.Matrix(ff).jacobian((ks,us,vs)).subs({ks:-2,us:2,vs:0});out=[]
 pc=data()[2][0];vx=GCTX.gens();g0=GCTX.constant(0)
 vcen=[-2+g0,2+g0,g0,g0,g0,g0,g0,vx[7]]+[g0]*len(profile)
 grad=[]
 for w0 in range(3):
  xp=(pc.derivative(w0).compose(*vcen)*vx[7])%(vx[7]**2+1)
  assert xp.is_constant();grad.append(S.Rational(str(next(iter(xp.to_dict().values()),0)))/2**39)
 def record(p):
  p=red(p)
  if p:
   p/=next(iter(p.to_dict().values()));out.append(p)
 for n in range(1,N+1):
  for s in st:s.append(Z)
  def geom(l,center,weights):
   return red(sum((cc*cv(l,z,n)[n] for cc,z in weights),Z)+center*l[n])
  for idx,res,amp,weights in [(3,2,Q,[(1,u),(-1,k)]),(4,1,G,[(-2*i,q),(2*i,a),(-1,k),(-1,u)]),(5,1,A,[(-i,a),(-1,k)]),(6,6,B,[(-4*i,q),(i,a),(-5,k),(-1,u)])]:
   l=st[idx];val=geom(l,0,weights)
   if n==res:
    assert not val
    if 'qgab'[idx-3] in case:l[n]=O if os.getenv("FFNORMAL")=='qgab'[idx-3] else amp
   else:l[n]=val/(2*(n-res))
  ev=jets(n,st,raw);rhs=[v[n],ev(0),ev(1)];M=2*n*S.eye(3)-J
  if n<3:
   rhs.append(red(i*ev(2)/(2**39)));M=M.col_join(S.Matrix([[-ww for ww in grad]]))
   available=[0,2];piv=list(M[:,available].T.rref()[1]);assert len(piv)==2
   u[n]=(d,c)[n-1];rhs=[red(zz-fmpq(str(M[j,1]))*u[n]) for j,zz in enumerate(rhs)]
   IV=M.extract(piv,available).inv()
   for j,ix in enumerate(available):st[ix][n]=red(sum((fmpq(str(IV[j,p]))*rhs[m] for p,m in enumerate(piv)),Z))
   for j in range(4):record(rhs[j]-sum((fmpq(str(M[j,m]))*st[m][n] for m in available),Z))
  else:
   IV=M.inv()
   for j in range(3):st[j][n]=red(sum((fmpq(str(IV[j,m]))*rhs[m] for m in range(3)),Z))
  ev=jets(n,st,raw);record(i*ev(2)/(2**39))
 return out
def ideal(case,rows):
 letters={'q':'Q','g':'G','a':'A','b':'B'};am=[letters[x] for x in case];units=['c','d']+am+['inv'];cc=[str(x) for x in rows]
 if os.getenv('FFNORMAL'):
  no=letters[os.environ['FFNORMAL']];am.remove(no);units.remove(no)
 if 'q' not in case and 'g' in case and 'a' in case:units.insert(2,'Q')
 if 'q' in case and 'g' in case and 'a' in case:units+=['A','B']
 src='ring R=(0,i),('+','.join(units)+'),dp;minpoly=i2+1;option(redSB);ideal I='+','.join(cc+([] if os.getenv('FFNORMAL') else [am[0]+'-1'])+['inv*'+'*'.join(am)+'-1'])+';ideal G0=std(I);size(G0);dim(G0);G0;quit;'
 Path(os.getenv('FSOURCE','fast-wall-'+case+'.sing')).write_text(src);ans='stored' if os.getenv('FNOGB') else sg(src)
 return ans
if __name__=='__main__':
 n=int(os.getenv('FW','12'))
 for case in sys.argv[1:]:
  vals=calc(case,n);output=ideal(case,vals)
  if not os.getenv('FNOGB'):
   if case=='qb':
    assert all(s in output.splitlines() for s in ('G0[1]=832*inv-3','G0[2]=3*B-832','G0[3]=Q-1','G0[4]=d','G0[5]=c+(2*i)'))
   else:assert 'G0[1]=1' in output
  print(case,len(vals),output.split('details.')[-1].strip(),flush=True)
