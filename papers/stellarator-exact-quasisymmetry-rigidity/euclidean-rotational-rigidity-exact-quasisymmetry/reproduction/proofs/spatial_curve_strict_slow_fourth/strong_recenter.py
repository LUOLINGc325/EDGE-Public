"""Reintroduce the radial jet and solve the original D by its strong-centre unit N0."""
from corners import parse
from lower_normal import *
from collections import Counter
def toS(vals):return S.from_dict({tuple(e):fmpq(str(v))for e,v in vals})
def run():
 rows=parse();ed={}
 for e,c in rows:
  power=e[1]-e[2]-sum(e[12:21])+4;e[1]=power;e[2]=0
  assert power>=0
  ed[tuple(e)]=ed.get(tuple(e),0)+fmpq(str(c))
 pp=S.from_dict(ed)
 D=f.rows('strong')[0];ds={}
 for e,c in D.to_dict().items():ds[(*e[:2],0,*e[2:6],0,0,0,0,0,*e[6:10],0,0,0,0,0,*e[10:],0,0,0,0,0,0)]=c
 D=S.from_dict(ds)
 piv=D.derivative(14);print('D pivot',piv,flush=True);back=piv*n[2]-D
 assert not back.derivative(14) and piv==-16*n[0]
 pp=substitute_pair(pp,14,20,back,z0,piv)
 while pp and not(pp%n[0]):pp=pp/n[0]
 c=min(int(e[1])for e in pp.to_dict());pp=pp/t**c
 assert c==2 and len(pp)==12019 and min(e[0]for e in pp.to_dict())==6
 print('new t shift',c,'degree',len(pp),'low corner',[(k,len([e for e in pp.to_dict()if e[0]==6 and e[1]==k]))for k in [0,1,2]],flush=True)
 with gzip.open('strict_strong.dat.gz','wt')as out:
  for e,c in pp.to_dict().items():out.write(' '.join(map(str,e))+' '+str(c)+'\n')
 from corners import geom,lam
 v,h,cc,red0=geom('strong');hh=v[21+9]
 t0=[(e,c)for e,c in pp.to_dict().items()if e[0]==6 and e[1]==0]
 import sympy as sp
 val=sum(sp.Rational(str(c))*prod(z**int(j)for j,z in zip(e,v)if j)for e,c in t0)
 ans=red0(val.subs(hh,h))
 expected=2**30*(lam-4)*(lam-2)**2*(3*lam-4)*(9*lam**2-28*lam+24)**3*(80*lam**4-538*lam**3+1367*lam**2-1560*lam+672)/(5*lam-6)**5
 assert sp.cancel(ans-expected)==0
 print('strong corner',ans,flush=True)
if __name__=='__main__':run()
