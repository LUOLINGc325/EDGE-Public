"""The first ordinary coefficients of the full necessary fourth residue at its surviving centres."""
from corners import parse,pr0
from math import prod,factorial
import sympy as s
import spatial_curve_polar_faces as f
from lower_normal import ns
q=pr0
A,m,k,k2,P2,h30,h12,h03,h40,h22,h13,h04=q
u,v=s.symbols('u v')
def val_jet(e,co,ys,ts,vals,dvals,i):
 yy=int(e[0]);nn=i-yy
 if nn not in (0,1):return 0
 es=list(e);es[0]=es[1]=0
 p=co*ts**int(e[1])*prod(w**int(j) for w,j in zip(vals,es)if j)
 if nn==0:return p
 d=p*int(e[1])*u
 for idx in dvals:
  pp=int(es[idx])
  if not pp:continue
  es[idx]-=1
  d+=pp*dvals[idx]*co*ts**int(e[1])*prod(w**int(j)for w,j in zip(vals,es)if j)
  es[idx]+=1
 return d
def run():
 raw=f.rows('strong');V=f.residue('strong',raw,lambda p:p%f.y**8,4)
 rr=parse()
 for Z in [-s.Rational(1,36),s.Rational(5,2332)]:
  t=s.sqrt(Z)
  hh12=-80*Z+A*(k-2*m)
  hh22=3*A*A*(k-2*m)**2-9*A*h03*h03+6*A*h04-(240*Z+s.Rational(1,2))*A*(k-2*m)+3*h30*(k-2*m)+6288*Z*Z+18*Z-s.Rational(1,2)
  pr=pr0.copy();pr[6]=hh12;pr[9]=hh22;pr[10]=h03*(A*k-2*A*m+3*hh12)
  vs=[1,t,2,2,4,12,0,0,0,0,*pr];dv={2:u,6:t*v}
  def ev(p,ix,base=0):
   return s.factor(sum(val_jet(e,s.Rational(str(c)),1,t,vs,dv,ix)for e,c in p.to_dict().items() if int(e[0])>=base))
  s1,s2=ev(raw[0],1),ev(raw[1],1);res=ev(V,7,6)
  ans=s.solve([s1,s2],[u,v],dict=True);assert len(ans)==1
  ss=ans[0];print('Z',Z,'u1',s.factor(ss[u]),'M0',s.factor(ss[v]),'T7',s.factor(res.subs(ss)),flush=True)
  end=s.symbols('h50 h41 h32 h23 h14 h05')
  phys=[1,t,1/t,*[2*factorial(j)for j in range(9)],*[0]*9,*pr,*end];dp={3:u,12:v,2:-u/t}
  new=s.factor(sum(val_jet(e,c,1,t,phys,dp,7)for e,c in rr if e[0]>=6).subs(ss))
  print('Q7',new,flush=True)
  H=A*A*(k-2*m)+h30
  if Z<0:aa,bb,cc,dd=20898,11407,344,-29
  else:aa,bb,cc,dd=8846442,-2959157,3931752,-333851
  assert s.cancel(res.subs(ss)/(h03*(aa*H+bb*A))).is_Rational
  assert s.cancel(new/(h03*(cc*H+dd*A))).is_Rational
  assert aa*dd-bb*cc and new and res.subs(ss)
if __name__=='__main__':run()
