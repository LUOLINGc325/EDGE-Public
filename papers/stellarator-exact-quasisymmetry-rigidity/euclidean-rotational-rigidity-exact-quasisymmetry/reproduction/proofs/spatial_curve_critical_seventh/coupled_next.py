"""The coupled critical centre at its next nonzero ordinary order."""
from critical_next import *
c=s.symbols('C0');Z=-s.Rational(3711,231616);C=-s.Rational(119795,3711);a=s.sqrt(Z)
def rr(x):
 p,d=s.fraction(s.cancel(x));p=s.rem(p,c*c-C,c);d=s.rem(d,c*c-C,c)
 if d.has(c):
  conj=d.subs(c,-c);p=s.rem(p*conj,c*c-C,c);d=s.rem(d*conj,c*c-C,c)
 return s.factor(p/d)
def main():
 raw=f.rows('strong')
 V=f.residue('strong',raw,lambda p:p%f.y**8,8)
 hh12=-s.Rational(145,16)+A*(k-2*m)
 hh22=(3*A*A*(k-2*m)**2-9*A*h03*h03+6*A*h04-s.Rational(443,16)*A*(k-2*m)
       +3*h30*(k-2*m)+s.Rational(2433,16)*Z+s.Rational(66565,1024))
 pr=pr0.copy();pr[6]=hh12;pr[9]=hh22;pr[10]=h03*(A*k-2*A*m+3*hh12)
 vs=[1,a,2,2,4,12,*[a*c*factorial(j)for j in range(4)],*pr]
 dv={2:u,**{6+j:a*c*factorial(j)*u for j in range(4)}};dv[6]+=a*v
 def ev(p,ix,minex=0):
  return rr(sum(val_jet(e,s.Rational(str(cc)),1,a,vs,dv,ix)for e,cc in p.to_dict().items()if int(e[0])>=minex))
 d,ff=ev(raw[0],1),ev(raw[1],1)
 d0=d.subs({u:0,v:0});f0=ff.subs({u:0,v:0})
 a0,b=d.diff(u),d.diff(v);p,q=ff.diff(u),ff.diff(v);den=rr(a0*q-p*b)
 assert den!=0;ss={u:rr((b*f0-q*d0)/den),v:rr((p*d0-a0*f0)/den)}
 print('inversion',den,'D',rr(d.subs(ss)),'F',rr(ff.subs(ss)),flush=True)
 prr=parse()
 phys=[1,a,1/a,*[2*factorial(j)for j in range(9)],*[c*factorial(j)for j in range(9)],*pr,*s.symbols('h50 h41 h32 h23 h14 h05')]
 dp={3:u,12:v,2:-u/a}
 t7=rr(ev(V,7,6).subs(ss))
 f7=rr(rr(sum(val_jet(e,co,1,a,phys,dp,7)for e,co in prr if e[0]>=6)).subs(ss))
 all_primitive=[]
 for j,z in enumerate((t7,f7)):
  scales=[];primitive=[]
  for i in (0,1):
   aa,bb=s.fraction(s.cancel(z));poly=s.Poly(s.expand(aa).coeff(c,i),*pr0)
   _,poly=poly.clear_denoms();_,poly=poly.primitive()
   primitive.append(poly.as_expr())
   scale=s.cancel(s.expand(aa).coeff(c,i)/poly.as_expr())
   assert scale and not scale.free_symbols and not bb.has(c)
   scales.append(scale)
   print('co',j,i,s.factor(poly.as_expr()),flush=True)
  assert s.cancel(scales[0]/scales[1]).is_real
  all_primitive.append(primitive)
 H=A**2*(k-2*m)+h30
 real1=3990628848096*H-16759916816351*A
 real2=55868803873344*H-254200719815689*A
 assert s.expand(all_primitive[0][0]+h03*real1)==0
 assert s.expand(all_primitive[1][0]+h03*real2)==0
 assert s.expand(real2-14*real1)==-19561884386775*A
 im1,im2=all_primitive[0][1],all_primitive[1][1]
 rest=s.factor(im1*1429880456-im2*318448904)
 ratio=s.cancel(rest/(2601414*k+34284845*m))
 assert ratio.is_Rational and ratio
 print('Two real rows force A*h03=0; two imaginary rows force 2601414*k+34284845*m=0.',flush=True)
if __name__=='__main__':main()
