from unit_chart import *
import sys,os
from functools import lru_cache
from flint import fmpq_mpoly_ctx
from finite_singular import sg
from itertools import combinations
Q=fmpq_mpoly_ctx.get(('a','c','d','e','f','P','B'));free=Q.gens();aa,cc,dd,ee,ff,PP,BB=free;one=Q.constant(1);zero=Q.constant(0)
# State v,k,x,t,E and normalized Euler scalar b/b0 (unit even if b0=0).
H=x-4*E-t/2+x*t*(p-2+b);G=[f.compose(v,H,k,x,t,E,p,b) for f in [F[0],F[2],F[3],F[4],F[5]]];Gc=C.compose(v,H,k,x,t,E,p,b)
cent={'half':([0,-1,0,0,-fmpq(1,4)],1),'zero':([0,-2,0,0,0],2)}
def poly_rows(fs):
 out=[]
 for f in fs:
  seq=[]
  for mon,co in f.to_dict().items():
   e0,eh,ek,ex,et,ee,ep,eb=map(int,mon);assert not eh;ss=[e0,ek,ex,et,ee,eb];seq.append((tuple((i,j) for i,j in enumerate(ss) if j),co*PP**ep*BB**eb))
  out.append(seq)
 return out
def mul(a,b,n):
 return [sum((a[j]*b[k-j] for j in range(max(0,k-len(b)+1),min(k+1,len(a))) if a[j] and b[k-j]),zero) for k in range(n+1)]
def jets(st,n,rows):
 @lru_cache(None)
 def pw(i,j):
  if j==1:return st[i][:n+1]
  return mul(pw(i,j//2),pw(i,j-j//2),n)
 @lru_cache(None)
 def mon(m):
  if not m:return [one]+[zero]*n
  if len(m)==1:return pw(*m[0])
  return mul(mon(m[:-1]),pw(*m[-1]),n)
 return [sum((co*mon(m)[n] for m,co in row),zero) for row in rows]
def fl(q):return fmpq(str(q))
def mat(case):
 s,nu=cent[case];cen=(O*s[0],Z,O*s[1],O*s[2],O*s[3],O*s[4],p,b)
 mat=[]
 for f in G+[Gc]:
  vals=[f.derivative(j).compose(*cen) for j in (0,2,3,4,5)];assert all(a.is_constant() for a in vals),vals
  mat.append([S.Rational(str(a)) for a in vals]);assert not f.compose(*cen)
 return S.Matrix(mat[:-1]),S.Matrix([mat[-1]])
def calc(case,N):
 bs,nu=cent[case];J,L=mat(case);print(case,'eigen',J.eigenvals(),flush=True);rows=poly_rows(G+[Gc]);st=[[one*u] for u in bs]+[[one]];freeidx=0;cons=[]
 for n in range(1,N+1):
  for k0 in st:k0.append(zero)
  v0=jets(st,n,rows);M=(nu*n*S.eye(5)-J).col_join(L);rhs=v0[:-1]+[-v0[-1]]
  if n==1:M=M.col_join(S.Matrix([[0,0,0,1,0]]));rhs.append(one)
  order=[0,1,3,4,2];sel=[order[j] for j in M[:,order].rref()[1]];pivs=list(M[:,sel].T.rref()[1]);null=[j for j in range(5) if j not in sel]
  for j in null:
   st[j][n]=free[freeidx];print('free',n,j,free[freeidx],flush=True);freeidx+=1;assert freeidx<=5
  rhs=[v0-sum((fl(M[jj,j])*st[j][n] for j in null),zero) for jj,v0 in enumerate(rhs)];IW=M.extract(pivs,sel).inv()
  for j,pos in enumerate(sel):st[pos][n]=sum((fl(IW[j,l])*rhs[row] for l,row in enumerate(pivs)),zero)
  for j,row in enumerate(rhs):
   diff=row-sum((fl(M[j,l])*st[l][n] for l in sel),zero)
   if diff:cons.append(diff/diff.leading_coefficient())
  st[5][n]=2*mul(st[3],st[5],n)[n]/(n*nu)
 p=st[2][1]*(st[4][1] if case=='zero' else one);assert p
 vs=[str(q) for j,q in enumerate(Q.gens()) if any(a.degrees()[j]>0 for a in [p]+cons)]+['iv'];src='ring R=0,('+','.join(vs)+'),dp;option(redSB);ideal I='+','.join(map(str,cons))+',iv*('+str(p)+')-1;ideal J=std(I);J;quit;';Path('comparable-series-'+case+'.sing').write_text(src);print('constraints',[(len(c),tuple(c.degrees())) for c in cons],flush=True)
 if not os.getenv('CNOGB'):print(sg(src),flush=True)
 return st,cons
