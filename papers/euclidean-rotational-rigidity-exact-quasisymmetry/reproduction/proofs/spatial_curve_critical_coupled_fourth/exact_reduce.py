"""A complete reduced differential fourth row in the bounded-M/w scale."""
import sys,os,pickle,gzip
from lower_normal import *
def get():
 D,F=lower();pK=list(gen);pK[idx('h13')]=h03*(A*k-2*A*m+3*h12)
 def K(p):return red(p.compose(*pK))
 D,F=K(D),K(F);C=[]
 band,rawD=read('2_1_0')
 assert band==-4 and red(D-t*t*K(rawD))==0
 df=D;ff=F
 for j in range(3,7):
  df=theta(df)
  if j>3:ff=theta(ff)
  a,b,c,e=df.derivative(3+j),df.derivative(12+j),ff.derivative(3+j),ff.derivative(12+j)
  den=red(a*e-b*c)
  assert den==-256*t**4*J
  x=red(a*l[j]+b*n[j]-df);v=red(c*l[j]+e*n[j]-ff)
  pn=red(e*x-b*v);qn=red(a*v-c*x)
  # Every pseudo-pair has a common unit monomial in t. Cancel before substitution.
  while all(not(p%t) for p in [den,pn,qn]):den=den/t;pn=pn/t;qn=qn/t
  assert den == -256*t**2*J
  C.append((pn,qn,den))
 band,pp=read('4_0_3');pp=K(pp)
 for j in reversed(range(3,7)):
  pp=substitute_pair(pp,3+j,12+j,*C[j-3])
  while pp and not(pp%J):pp=pp/J
  pp=strip(pp)
  print('eliminated',j,len(pp),'degree y',pp.degrees()[0],flush=True)
 a=D.derivative(5);p0=a*l[2]-D
 assert a==-16*t*t*l[0] and not p0.derivative(5)
 assert all(not pp.derivative(i) for i in (*range(6,12),*range(15,21)))
 pp=substitute_pair(pp,5,11,p0,z0,a)
 while pp and not(pp%J):pp=pp/J
 while pp and not(pp%l[0]):pp=pp/l[0]
 pp=strip(pp)
 assert len(pp)==11749 and int(min(e[0]for e in pp.to_dict()))==6
 print('all bands',stats(pp),flush=True)
 with gzip.open('strict_normal.dat.gz','wt')as s:
  for e,c in pp.to_dict().items():s.write(' '.join(map(str,e))+' '+str(c)+'\n')
 print('saved',len(pp),flush=True)
if __name__=='__main__':get()
