from strong_fibres import *
from flint import fmpq_poly,nmod_mpoly_ctx,nmod_poly
class Extension:
 def __init__(self,f):
  self.f=fmpq_poly(list(f));self.f=self.f/self.f.leading_coefficient()
 def mul(self,a,b):return (a*b)%self.f
 def inv(self,a):
  gg,aa,_=a.xgcd(self.f);assert gg==1
  return aa
 def norm(self,h):
  while h and not h[-1]:h.pop()
  return h
 def normalize(self,h):
  if not h:return []
  v=self.inv(h[-1]);return [self.mul(v,c)for c in h]
 def div(self,a,b):
  a=a[:];b=self.normalize(b);quo=[fmpq_poly() for _ in range(max(0,len(a)+1-len(b)))]
  while len(a)>=len(b):
   n=len(a)-len(b);q=a[-1];quo[n]=q
   for j in range(len(b)):a[n+j]-=self.mul(q,b[j])
   self.norm(a)
  return quo,a
 def gcd(self,a,b):
  while b:a,b=b,self.div(a,b)[1]
  return self.normalize(a)
 def image(self,p):
  out=[[fmpq(0)for _ in range(1+int(p.degrees()[2]))]for _ in range(1+int(p.degrees()[1]))]
  for e,c in p.to_dict().items():out[e[1]][e[2]]=c
  return self.norm([fmpq_poly(a)%self.f for a in out])
 def saturate(self,h,U):
  h=self.normalize(h)
  for u in U:
   while len(h)>1:
    z=self.gcd(h,u)
    if len(z)<=1:break
    h,rem=self.div(h,z);assert not rem
  return self.normalize(h)
def run():
 A,B,G,L,K=lin();Bfs={n:cc for cc,n in fac(A.resultant(B,0))}
 lk=asun(prim_exact(L.resultant(K,1)))
 for name,factor_set,geom in [('B1',pol('T9').gcd(pol('T8'))*lk,Bfs[1]),('B2',pol('B2T9').gcd(pol('B2T8')),Bfs[2])]:
  for p,n in factor_set.factor()[1]:
   if not real(p):continue
   ext=Extension(p);eb=ext.image(geom);E=ext.saturate(eb,[ext.image(z) for z in [*units,s*den*(d0-1)+(d0+1)*num]])
   print('fiber',name,p.degree(),'degree',len(eb)-1,'regular',len(E)-1,flush=True)
   if len(E)==1:continue
   done=False
   for pr in (32003,100003,65537,100019,100043,100049,101,103,107,109,113,127,131,137):
    pp=nmod_poly([int(a)%pr for a in p],pr)
    for val,mul in pp.roots():
     dval=int(val)
     def sq(x):return int(x.p)*pow(int(x.q),-1,pr)%pr
     try: red=[sum(sq(co)*pow(dval,j,pr)for j,co in enumerate(q))%pr for q in E]
     except ValueError:continue
     R=nmod_mpoly_ctx.get(('M','s'),pr);M0,s0=R.gens();eb0=sum((s0**j*c for j,c in enumerate(red)),R.constant(0))
     assert int(eb0.degrees()[1])==len(E)-1
     def im(f):
      mp={}
      for e,c in f.to_dict().items():
       ee=(e[0],e[1]);mp[ee]=(mp.get(ee,0)+sq(c)*pow(dval,int(e[2]),pr))%pr
      return R.from_dict(mp)
     aa,bb=im(A),im(B);g0=eb0
     for key in ['T9','T8','T7','T6','T4','T3']:
      rr=aa.resultant(im(high(key)),0);g0=g0.gcd(rr);rr=bb.resultant(im(high(key)),0);g0=g0.gcd(rr)
      if not any(g0.degrees()):break
     print('  prime',pr,'d',dval,'end degree',g0.degrees()[1],flush=True)
     if not any(g0.degrees()):done=True;break
    if done:break
   assert done
if __name__=='__main__':run()
