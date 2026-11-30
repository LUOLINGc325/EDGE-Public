from collections import defaultdict
from math import prod,comb
from flint import fmpq,fmpq_mpoly_ctx
from spatial_curve_zero_norm import sources,profile_names
from spatial_contact_certificate import torsion_index
P=fmpq_mpoly_ctx.get(tuple(['z','b','t','u']+['L%d'%j for j in range(4)]+['M%d'%j for j in range(4)]+list(profile_names)))
gen=P.gens();z,b,t,u=gen[:4];L=gen[4:8];M=gen[8:12];prof=list(gen[12:]);zero=P.constant(0);one=P.constant(1)
prof[0]=-b*b
prof[5]=b*b*(-2*b*prof[7]+prof[6]-1-u/2)
def rows():
 rr=[]
 for k,(_,groups) in enumerate(sources()):
  if k==1:continue
  R=defaultdict(lambda:zero)
  for (zz,ww,ll,mm,j),target in groups.items():
   for e,c in target.items():
    e=tuple(map(int,e));f=c*prod(a**n for a,n in zip(L+M,e[3:7]+e[torsion_index:torsion_index+4]) if n)*prod(a**n for a,n in zip(prof,e[9:torsion_index]) if n)
    for i in range(ww+1):R[zz+i]+=f*comb(ww,i)*t**i*b**(ww-i)
  lev=min(j for j,p in R.items() if p)
  rr.append((lev,sum((v*z**(j-lev) for j,v in R.items() if v),zero)))
 return rr
def run():
 rr=rows();img=list(gen);img[0]=zero;img[4:12]=[b*(1-u),zero,zero,zero,b*(u-1)*t,zero,zero,zero]
 for j,p in rr:print(j,len(p),p.compose(*img),flush=True)
if __name__=='__main__':run()
