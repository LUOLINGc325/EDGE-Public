from fast_universal_physical import data
from finite_mixed_variation import *
from finite_mixed_invariant import inv

from pathlib import Path
def exceptional():
 row=data()[2][0];f=row.derivative(6)
 co=[G.constant(0),G.constant(0)]
 for m,c in f.to_dict().items():
  assert sum(m)==m[3]+m[7],m
  d=int(m[3]+m[7]);co[d%2]+=c*int((-1)**(d//2))*rr.n**int(m[3])
 assert not co[1]
 print('exceptional raw',co[0].factor(),flush=True)
 return F(co[0])
def source_w(raw):
 nprof=len(profile_names);wk=(1,)+(0,)*nprof;blank=(0,)*(nprof+1);sf=[]
 for j,((n,den),ph) in enumerate(zip(raw,(1,0,1))):
  vals=part(n,1).get(wk,(R.constant(0),R.constant(0)));bv=vals[1-ph];s=evaluate(bv)*(-1 if ph==1 else 1)
  if j<2:s/=evaluate(part(den,0)[blank][ph])
  sf.append(s)
 qw=2*X/X.der(1);force=[q-zz.der(1)*qw for zz,q in zip((K,Y,V),(F(),sf[0],sf[1]))]
 return sf[2],force
def col(J,c,cc,force,rate):
 basis,piv=gauss([c[:3]+[cc]])
 for _ in range(2):
  arr=basis[-1];N=[adv(arr[j],0)+sum((arr[k]*J[k][j] for k in range(3)),F()) for j in range(3)];N.append(adv(arr[3],0)+rate*arr[3]+sum((z*w for z,w in zip(arr[:3],force)),F()));basis,piv=gauss([*basis,N])
 sol=[F() for _ in range(3)]
 for j,row in zip(piv[::-1],basis[::-1]):sol[j]=-row[3]-sum((z*w for z,w in zip(row[:3],sol)),F())
 return [adv(t,0)+rate*t-sum((x*y for x,y in zip(tr,sol)),F())-f for t,tr,f in zip(sol,J,force)]
def main():
 J,c=setup()
 rb=col(J,c,exceptional(),[F()]*3,4+4*rr-5*K-Y)
 rw=col(J,c,*source_w(eliminate()),-K)
 print('sizes',[(len(z.n),len(z.d)) for z in (rb[0],rw[0])],flush=True)
 dd=[rw[0]*rb[j]-rw[j]*rb[0] for j in (1,2)]
 assert not any(dd)
 if not any(dd):
  y=rw[0]/rb[0];dy=adv(y,0)-(4+4*rr-4*K-Y)*y;dd.append(dy);print('lag has',len(dy.n),len(dy.d),flush=True)
 nums=[p.n for p in dd if p];assert nums
 a=nums[0]
 for o in nums[1:]:a=a.gcd(o)
 print('invariant rank-defect factors',inv(a).factor(),flush=True)
 allowed=(pp.n,rr.n,rr.n+2)
 def assoc(q,a):return not q%a and not a%q
 def permitted(f,allowed):
  return all(any(assoc(q,a) for a in allowed) for q,e in inv(f).factor()[1])
 Delta=pp.n**2-2*pp.n+2*rr.n*(rr.n+2)
 assert permitted(a,allowed) and permitted(rb[0].n,(Delta,)) and permitted(rb[0].d,(rr.n,rr.n+2))
 print('B inverse factors',inv(rb[0].n).factor(),inv(rb[0].d).factor(),flush=True)
if __name__=='__main__':main()
