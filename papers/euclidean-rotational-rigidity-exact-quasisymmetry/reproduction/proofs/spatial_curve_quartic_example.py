import sympy as s

def check():
 zeta,d,e,om,a,m=s.symbols('x d e o a m',nonzero=True,real=True)
 v=s.symbols('v');v2=e**2-(zeta-d)**2;z=zeta**2;w=-(zeta+d)*v
 def red(expr):
  p,q=s.fraction(s.cancel(expr));assert not q.has(v);return s.cancel(s.rem(p,v*v-v2,v)/q)
 def X(expr):return red(om*(1+a*zeta/d)*(-v*expr.diff(zeta)+(zeta-d)*expr.diff(v)))
 p=X(z)/(2*z);A=d*d*(d*d-e*e)+om*e*e
 # alpha chosen by the condition that M has no pole at x=0
 sub={a:2*d*d*(e*e-om)/(om*e*e)}
 tau=m+d*d+e*e/2+om+om*a*(zeta/d-1);M=z+m-tau;L=red(w-p)
 assert red((X(w)-A-w*w+z*z-2*z*M).subs(sub))==0
 J=red(L*L+M*M).subs(sub);T=red((w*w+z*z+A)/(2*z))
 J=s.factor(J);print('T0',s.factor(T),'J upper & lower',s.degree(s.fraction(J)[0],zeta)-s.degree(s.fraction(J)[1],zeta),s.factor(s.limit(z*J,zeta,0)),flush=True)
 assert s.degree(s.fraction(J)[0],zeta)<=s.degree(s.fraction(J)[1],zeta)
 assert s.cancel(s.limit(z*J,zeta,0)-om*om*(e*e-d*d))==0
 assert s.cancel(s.limit(z*T,zeta,0)-om*e*e/2)==0
if __name__=='__main__':check()
