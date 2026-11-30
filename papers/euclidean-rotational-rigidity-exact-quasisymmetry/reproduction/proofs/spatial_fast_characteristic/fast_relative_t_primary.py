"""Identify the shear-first toric wall with the physically derived comparable boundary."""
from fast_universal_physical import eliminate
from spatial_characteristic_shear_chart import formal,through,E,iz,sigma,reduce
from flint import fmpq_mpoly_ctx,fmpq
from collections import defaultdict
R=fmpq_mpoly_ctx.get(('t','k','u','v','i'))
t,k,u,v,i=R.gens()
def proj(p,finite):
 out=defaultdict(fmpq)
 for ee,c in p.to_dict().items():
  e=list(map(int,ee));b,f,n,h=e[2],e[6],e[7],e[8];j=e[0]-e[1]
  if finite:
   wt=3*f+4*n+2*h-2*b-j
   assert wt>=0
   if wt:continue
   assert f==b==j and n==h==0
  else:
   assert j==0 and not any(e[6:9])
  assert not any(e[10:])
  ii=b+e[9];out[(b,e[3],e[4],e[5],ii%2)]+=c*(-1)**(ii//2)
 return R.from_dict(out)%(i*i+1)
def mul(a,b):return a*b%(i*i+1)
def audit():
 old=eliminate();U,V,C=formal(2)
 cold=[proj(through(U,0),False),proj(through(V,0),False),proj(reduce(-sigma*iz*C//(64*E*E)),False)]
 for ind,(n,d) in enumerate(old):
  a,b=proj(n,True),proj(d,True);g=mul(cold[ind],b)
  if ind<2:assert a==g
  else:
   ratio=a//g
   assert a==mul(ratio,g) and len(ratio)==1 and all(not n for n in list(next(iter(ratio.to_dict()))[:4]))
   print('terminal relative scalar',ratio,flush=True)
 print('all three physical shear-first rows equal the regular comparable characteristic system',flush=True)
if __name__=='__main__':audit()
