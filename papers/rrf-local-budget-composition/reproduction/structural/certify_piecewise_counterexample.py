import sympy as sp,json
from pathlib import Path
from fractions import Fraction
from math import comb
r=sp.symbols('r',real=True)
R=sp.Rational
k1,k2,c,A2,r2,c2=R(709,50),R(123,20),R(146,25),R(227,50),R(47,250),R(15,4)
lo,hi,clo,chi=R(1,50),R(47,100),R(367,100),R(339,50)
cross=clo*hi/chi
coupling=c*c/A2;d2=r2+(k2-c2)/A2;e2=k2*r2/A2

def pure_conditions(gain):
 d1=k1+r-gain;e1=k1*r
 b=d1+d2;cc=d1*d2+e1+e2-coupling;d=d1*e2+d2*e1-coupling*(r+r2);e=(k1*k2-c*c)*r*r2/A2
 return {'coefficient_b':b,'coefficient_c':cc,'coefficient_d':d,'coefficient_e_over_r':sp.cancel(e/r),'routh_delta2':b*cc-d,'routh_delta3':b*cc*d-d*d-b*b*e}

def bernstein(expr,left,right):
 t=sp.symbols('t');p=sp.Poly(sp.expand(expr.subs(r,left+(right-left)*t)),t);n=p.degree();cs=[p.nth(i) for i in range(n+1)]
 return [sp.factor(sum(cs[k]*R(comb(i,k),comb(n,k)) for k in range(i+1))) for i in range(n+1)]

def cover(expr,left,right,depth=0):
 coeff=bernstein(expr,left,right)
 if min(coeff)>0:
  return [{'interval':[str(left),str(right)],'degree':len(coeff)-1,'minimum_bernstein_coefficient':str(min(coeff)),'bernstein_coefficients':list(map(str,coeff))}]
 if depth>=18:
  raise RuntimeError(('NO POSITIVE CERTIFICATE',sp.factor(expr),left,right,coeff))
 mid=(left+right)/2
 return cover(expr,left,mid,depth+1)+cover(expr,mid,right,depth+1)

segments=[('low',clo*r/lo,R(0),lo),('plateau',clo,lo,cross),('rise',chi*r/hi,cross,hi),('high',chi,hi,None)]
certs=[]
for name,gain,left,right in segments:
 conditions=pure_conditions(gain);cc={}
 for key,expr in conditions.items():
  expr=sp.factor(expr)
  if right is not None:cov=cover(expr,left,right)
  else:
   # Map [hi,infinity) to t in [0,1). Reuse variable r for t.
   degree=sp.Poly(expr,r).degree();t=sp.symbols('t')
   mapped=sp.Poly(sp.cancel((1-t)**degree*expr.subs(r,left+t/(1-t))),t).as_expr().subs(t,r)
   cov=cover(mapped,R(0),R(1))
  cc[key]={'polynomial':str(expr),'positive_cover':cov}
 certs.append({'segment':name,'gain':str(gain),'interval':[str(left),str(right) if right is not None else 'infinity'],'conditions':cc})

s=sp.symbols('s');p=R(1,10)
q1=(s+k1)*(s+lo)*(s+hi)-s*(p*clo*(s+hi)+(1-p)*chi*(s+lo))
q2=s*s+d2*s+e2
mixed=sp.Poly(sp.expand(q1*q2-coupling*(s+lo)*(s+hi)*(s+r2)),s)
cs=mixed.all_coeffs();n=mixed.degree();width=(n+2)//2
row0=cs[0::2]+[R(0)]*(width-len(cs[0::2]));row1=cs[1::2]+[R(0)]*(width-len(cs[1::2]));rows=[row0,row1]
while len(rows)<n+1:
 a,b=rows[-2],rows[-1]
 assert b[0]!=0
 new=[sp.factor((b[0]*a[j+1]-a[0]*b[j+1])/b[0]) for j in range(width-1)]+[R(0)]
 rows.append(new)
first=[row[0] for row in rows];signs=[1 if q>0 else -1 if q<0 else 0 for q in first]
assert 0 not in signs
changes=sum(x!=y for x,y in zip(signs,signs[1:]))
assert changes==2
out={'kind':'exact_rational_algebra_and_routh_bernstein_certificate','network':{'K':[[str(k1),str(-c)],[str(-c),str(k2)]],'A':['1',str(A2)],'site2_rate':str(r2),'site2_gain':str(c2),'ground_springs':[str(k1-c),str(k2-c)],'K_determinant':str(k1*k2-c*c)},'amplitude':{'breakpoints':[str(lo),str(cross),str(hi)],'levels':[str(clo),str(chi)],'formula':'clo*r/lo; clo; chi*r/hi; chi','regularity':'continuous piecewise linear; smooth counterexample obtained by separate stability-preserving log-coordinate smoothing argument'},'pure_certificates':certs,'mixed':{'rates':[str(lo),str(hi)],'weights':[str(p),str(1-p)],'gains':[str(clo),str(chi)],'characteristic_polynomial':str(mixed.as_expr()),'routh_table':[[str(q) for q in row] for row in rows],'first_column_signs':signs,'right_half_plane_roots_count':changes,'all_characteristic_coefficients_positive':all(x>0 for x in cs)},'every_positive_pure_rate_hurwitz':True,'mixed_system_strictly_unstable':True,'lean_executed':False}
Path(__file__).with_name('PIECEWISE_COUNTEREXAMPLE_CERTIFICATE.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'pure_inequalities':len(certs)*6,'bernstein_intervals':sum(len(x['positive_cover']) for c in certs for x in c['conditions'].values()),'routh_first_column_signs':signs,'RHP_roots':changes,'breakpoints':[str(lo),str(cross),str(hi)],'polynomial':str(mixed.as_expr())},indent=2))
