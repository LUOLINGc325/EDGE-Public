from math import factorial,prod
import sympy as s
import spatial_curve_polar_faces as f
n=s.symbols('n')
pr=list(s.symbols(' '.join(f.profile_names)))
A,m,k,_,_,h30,h,g,h40,h22,h13,h04=pr
def run():
 r,t=s.symbols('r t');raw=f.rows('strong');V=f.residue('strong',raw,lambda p:p%f.y**7,8)
 u=t*t;RR=s.Rational(29,64)-4*u
 p1=pr[:];p1[6]=-s.Rational(145,16)+A*pr[2]-2*A*m;p1[10]=g*(A*pr[2]-2*A*m+3*p1[6])
 vals=[1,t,2,2,4,12,n,n,2*n,6*n]+p1
 def red(q):
  a,b=s.fraction(s.cancel(q));return s.factor(s.rem(a,n*n-RR,n)/b)
 def ev(p,i):
  return red(sum(s.Rational(str(c))*prod(v**int(k) for v,k in zip(vals,e) if k) for e,c in p.to_dict().items() if int(e[0])==i))
 cols=[]
 for j,(p,i) in enumerate(zip(raw[:2]+[V],[0,0,6])):
  base=ev(p,i);assert (j==2 or base==0)
  aa=sum(ev(p.derivative(2+k),i)*prod(h-r for h in range(1,k+1)) for k in range(4))
  cc=0;vv=1;b2=0
  for k in range(4):
   v=ev(p.derivative(6+k),i);aa+=v*cc;b2+=v*vv
   cc,vv=(1+k-r)*cc+n*factorial(k),(1+k-r)*vv
  q=red(t*ev(p.derivative(1),i)+r*aa)
  if j==2:
   h22sol=s.solve(base,h22)[0];q=red(q.subs(h22,h22sol));b2=red(b2.subs(h22,h22sol))
   assert s.cancel(s.diff(h22sol,t)/(2*t))==s.Rational(2433,16)
  cols.append([q,red(b2)])
 def minor(i,j):
  return red(cols[i][0]*cols[j][1]-cols[j][0]*cols[i][1])
 Z=s.symbols('Z')
 A0=s.cancel(64*minor(0,1)/(r*(r+2))).subs(t**2,Z)
 B0=s.cancel(-2*minor(0,2)/(87*n*t**4*(r+2)*(256*t*t-29))).subs(t**2,Z)
 res=s.factor(s.resultant(A0,B0,Z))
 Q=180960*r**6-1674080*r**5-8419716*r**4+99480228*r**3-121968808*r*r-370578741*r+189445545
 assert s.cancel(res/((r+3)*Q))==64 and s.Poly(Q,r).is_irreducible
 print('residue center h22 solved, coefficient of Z',s.Rational(2433,16))
 print('positive rational index resultant',res,'sextic irreducible',s.Poly(Q,r).is_irreducible)
if __name__=='__main__':run()
