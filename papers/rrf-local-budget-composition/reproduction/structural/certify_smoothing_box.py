import sympy as sp,json
from pathlib import Path
from math import comb
r,q,z=sp.symbols('r q z',real=True);R=sp.Rational
k1,k2,c,A2,r2,c2=R(709,50),R(123,20),R(146,25),R(227,50),R(47,250),R(15,4)
lo,hi,clo,chi=R(1,50),R(47,100),R(367,100),R(339,50);cross=clo*hi/chi
coupling=c*c/A2;d2=r2+(k2-c2)/A2;e2=k2*r2/A2;eps=R(1,100000)

def conditions(gain):
 d1=k1+r-gain;e1=k1*r
 b=d1+d2;cc=d1*d2+e1+e2-coupling;d=d1*e2+d2*e1-coupling*(r+r2);e=(k1*k2-c*c)*r*r2/A2
 return {'b':b,'c':cc,'d':d,'e_over_r':sp.cancel(e/r),'delta2':b*cc-d,'delta3':b*cc*d-d*d-b*b*e}

def bernstein2(expr,var1,l1,h1,var2,l2,h2):
 t,u=sp.symbols('t u')
 p=sp.Poly(sp.expand(expr.subs({var1:l1+(h1-l1)*t,var2:l2+(h2-l2)*u},simultaneous=True)),t,u);n,m=p.degree(t),p.degree(u)
 cs={(i,j):p.coeff_monomial(t**i*u**j) for i in range(n+1) for j in range(m+1)}
 return [[sp.factor(sum(cs[k,l]*R(comb(i,k),comb(n,k))*R(comb(j,l),comb(m,l)) for k in range(i+1) for l in range(j+1))) for j in range(m+1)]for i in range(n+1)]

def cover(expr,left,right,depth=0):
 co=bernstein2(expr,r,left,right,q,1-eps,1+eps);mn=min(v for row in co for v in row)
 if mn>0:return [{'interval':[str(left),str(right)],'r_degree':len(co)-1,'q_degree':len(co[0])-1,'minimum':str(mn),'coefficients':[[str(v)for v in row]for row in co]}]
 if depth>=20:raise RuntimeError(('FAILED',left,right,mn))
 mid=(left+right)/2
 return cover(expr,left,mid,depth+1)+cover(expr,mid,right,depth+1)

pure=[]
for name,gain,left,right in [('low',clo*r/lo,R(0),lo),('plateau',clo,lo,cross),('rise',chi*r/hi,cross,hi),('high',chi,hi,None)]:
 cc={}
 for key,expr in conditions(q*gain).items():
  expr=sp.factor(expr)
  if right is not None:checkexpr=expr;l=left;h=right
  else:
   t=sp.symbols('t');n=sp.Poly(expr,r).degree()
   checkexpr=sp.Poly(sp.cancel((1-t)**n*expr.subs(r,left+t/(1-t))),t).as_expr().subs(t,r);l=R(0);h=R(1)
  cc[key]={'polynomial':str(expr),'cover':cover(checkexpr,l,h)}
 pure.append({'segment':name,'gain':str(gain),'interval':[str(left),str(right)],'conditions':cc})

s=sp.symbols('s');p=R(1,10)
q1=(s+k1)*(s+lo)*(s+hi)-s*(p*q*clo*(s+hi)+(1-p)*z*chi*(s+lo))
q2=s*s+d2*s+e2
P=sp.Poly(sp.expand(q1*q2-coupling*(s+lo)*(s+hi)*(s+r2)),s)
co=P.all_coeffs();assert co[0]==1
_,b,cc,d,e,f=co
H=sp.Matrix([[b,d,f,0],[1,cc,e,0],[0,b,d,f],[0,1,cc,e]])
expressions={'leading_b':b,'constant_f':f,'Delta2':b*cc-d,'Delta3':H[:3,:3].det(),'minus_Delta4':-H.det()}
mixed={}
for name,expr in expressions.items():
 B=bernstein2(sp.expand(expr),q,1-eps,1+eps,z,1-eps,1+eps);mn=min(v for row in B for v in row);assert mn>0,(name,mn)
 mixed[name]={'polynomial':str(sp.factor(expr)),'minimum_bernstein_coefficient':str(mn),'coefficients':[[str(v)for v in row]for row in B]}

out={'kind':'exact_uniform_multiplicative_perturbation_certificate','amplitude_multiplier_interval':[str(1-eps),str(1+eps)],'pure_all_r_conditions':pure,'mixed_independent_endpoint_multipliers':mixed,'mixed_routh_signs':['+','+','+','+','-','+'],'mixed_RHP_roots':2,'smoothing':'log-Gaussian std 1/1000000 has relative multiplier in this interval by the global 1-Lipschitz log-amplitude bound','uniform_hurwitz_decay_rate_claimed':False}
Path(__file__).with_name('SMOOTHING_BOX_CERTIFICATE.json').write_text(json.dumps(out,indent=2)+'\n')
summary={'pure_tensor_Bernstein_boxes':sum(len(p['cover'])for c in pure for p in c['conditions'].values()),'pure_inequalities':24,'mixed_sign_polynomials':list(mixed),'multiplier_interval':out['amplitude_multiplier_interval'],'mixed_RHP_roots':2}
print(json.dumps(summary,indent=2))
