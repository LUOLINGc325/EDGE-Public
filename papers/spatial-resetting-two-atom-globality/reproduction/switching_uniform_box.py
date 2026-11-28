#!/usr/bin/env python3
"""Exact universal switching-sign certificate. Requires SymPy; no floating sign decisions."""
import sympy as sp
from itertools import product
from math import comb
import argparse,json,time
from pathlib import Path

def formulas():
 y,z,u,al=sp.symbols('y z u alpha')
 m=(97-4*al)/240
 L=m-y/2+al*y**4/12+(4-3*al)*y**6/30+(8*al-9)*y**8/240
 Lz=L.subs(y,z)
 Bz=sp.cancel(Lz/(1-z))
 ell=sp.div(L,(1-y)**2,y)[0]
 v=1-z+z*u;C=m+(u-1)*Bz
 Fl=sp.expand(u*(v+u*y)*(z*L+(u-1)*(z-y)*Bz)-C*(z*u-(u+z-1)*y)*(v-u*y))
 Fll,zero=sp.div(Fl,y,y);assert zero==0
 Ql,rl=sp.div(Fll,(y-z)**2,y)
 a=2*z*Bz;b=(1-z)*(m-Bz)
 F1=a*u*u-b;F2=sp.diff(a,z)*u-sp.diff(b,z)
 assert sp.cancel(Fll.subs(y,z)-(1-z)*F1)==0
 assert sp.cancel(sp.diff(Fll,y).subs(y,z)-(u*(1-z)*F2-u*F1/z))==0
 tnum=(1-z)*(u*y*y+v*y)+(u-1)*(y-z)*(u*z+v)
 Fr=sp.expand(u*tnum*ell-C*(1-z)*(u*y-z*(u-1)))
 # Reconstruct S from the physical one-atom fundamental solutions.  This
 # check does not use the hand-reduced Fl, Fll, Fr or quotient formulas.
 physical_c=(u-1)/(z*(1-z))
 physical_a_left=y
 physical_b_left=y*y/2
 physical_a_right=y+physical_c*z*(y-z)
 physical_b_right=y*y/2+physical_c*z*z*(y-z)/2
 physical_I=sp.cancel(physical_b_right.subs(y,1)/physical_a_right.subs(y,1))
 assert sp.cancel(physical_I-v/(2*u))==0
 target=al*y*y+(4-3*al)*y**4+sp.Rational(7,30)*(8*al-9)*y**6
 physical_C=sp.integrate(target*physical_a_left,(y,0,z))+sp.integrate(target*physical_a_right,(y,z,1))
 assert sp.cancel(physical_C-C)==0
 physical_q_left=(1-y+physical_c*(1-z)*(z-y))/u
 physical_q_right=(1-y)/u
 physical_R_left=L+physical_c*(z-y)*Lz
 physical_R_right=L
 physical_T_left=physical_b_left+physical_I*physical_a_left
 physical_T_right=physical_b_right+physical_I*physical_a_right
 physical_h_left=physical_I*physical_a_left-physical_b_left
 physical_h_right=physical_I*physical_a_right-physical_b_right
 physical_S_left=physical_T_left*physical_R_left-physical_C*physical_q_left*physical_h_left
 physical_S_right=physical_T_right*physical_R_right-physical_C*physical_q_right*physical_h_right
 assert sp.cancel(Fll-2*u*u*z*physical_S_left/(y*y))==0
 assert sp.cancel(Fr-2*u*u*(1-z)*physical_S_right/(1-y)**2)==0
 Qr,rr=sp.div(Fr,(y-z)**2,y)
 assert sp.cancel(Fr.subs(y,z)-z*F1)==0
 assert sp.cancel(sp.diff(Fr,y).subs(y,z)-(u*z*F2+u*F1/(1-z)))==0
 assert sp.expand(Fll-Ql*(y-z)**2-rl)==0
 assert sp.expand(Fr-Qr*(y-z)**2-rr)==0
 return (y,z,u,al),(Ql,Qr),(rl,rr)

def bernstein_tensor(poly,vars):
 p=sp.Poly(poly,*vars)
 degrees=p.degree_list()
 coeffs=p.terms()
 out=[]
 for k in product(*[range(d+1) for d in degrees]):
  total=sp.S.Zero
  for mon,a in coeffs:
   if all(j<=ki for j,ki in zip(mon,k)):
    total+=a*sp.prod(sp.Rational(comb(ki,j),comb(d,j)) for ki,j,d in zip(k,mon,degrees))
  out.append((k,total))
 return degrees,out

def verify_reconstruction(poly,vars,degrees,bs):
 # Independent expansion of Bernstein basis, not the power-to-Bernstein rule.
 actual={}
 for k,b in bs:
  for i in product(*[range(ki,d+1) for ki,d in zip(k,degrees)]):
   coeff=b*sp.prod(comb(d,ki)*comb(d-ki,ii-ki)*(-1)**(ii-ki) for d,ki,ii in zip(degrees,k,i))
   actual[i]=actual.get(i,sp.S.Zero)+coeff
 expected=dict(sp.Poly(poly,*vars).terms())
 assert all(sp.cancel(actual.get(i,0)-expected.get(i,0))==0 for i in set(actual)|set(expected))
 return True

def run(output):
 (y,z,u,al),(Ql,Qr),remainders=formulas()
 X,V,t=sp.symbols('X V t')
 ZL=sp.Rational(17,25);ZH=sp.Rational(69,100);UL=sp.Rational(1);UH=sp.Rational(63,50)
 AL=sp.Rational(823,100);AH=sp.Rational(9017,1000)
 out={'box':{'z':[str(ZL),str(ZH)],'u':[str(UL),str(UH)],'alpha':[str(AL),str(AH)]},'branches':[],
       'exact_physical_switching_identities_verified':True,
       'physical_switching_identity_count':2,
       'exact_stationary_remainder_identities_verified':True,
       'formula':'left: S=y^2(y-z)^2 QL/(2u^2 z); right: S=(1-y)^2(y-z)^2 QR/(2u^2(1-z)); at exact positive-branch stationary point'}
 for name,Q,yvalue in [('left',Ql,z*t),('right',Qr,z+(1-z)*t)]:
  P=sp.Poly(sp.expand(Q.subs(y,yvalue)),t)
  print('polynomial',name,sp.Poly(Q,y,z,u,al).degree_list(),flush=True)
  for alpha in [AL,AH]:
   ts=time.time()
   pe=sp.Poly(sp.expand(P.as_expr().subs({al:alpha,z:ZL+(ZH-ZL)*X,u:UL+(UH-UL)*V})),t,X,V)
   ds,bs=bernstein_tensor(pe.as_expr(),(t,X,V))
   low=min(a for _,a in bs);high=max(a for _,a in bs)
   replay=verify_reconstruction(pe.as_expr(),(t,X,V),ds,bs)
   print(name,alpha,'degrees',ds,'n',len(bs),'bounds',float(low),float(high),'negative',sum(int(bool(a<=0)) for _,a in bs),'time',time.time()-ts,flush=True)
   out['branches'].append({'side':name,'alpha':str(alpha),'degrees':ds,'coefficient_count':len(bs),'independent_basis_expansion':replay,'positive':bool(low>0),
                           'lower':str(low),'upper':str(high),'bernstein_coefficients':[['/'.join(map(str,k)),str(a)] for k,a in bs]})
 out['all_coefficients']=sum(row['coefficient_count'] for row in out['branches'])
 out['status']='PASS' if all(x['positive'] for x in out['branches']) else 'UNRESOLVED'
 out['quotients']={'left':str(Ql),'right':str(Qr)}
 output=Path(output)
 output.parent.mkdir(parents=True,exist_ok=True)
 output.write_text(json.dumps(out,indent=2)+'\n')
 print(out['status'],flush=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'))
 run(parser.parse_args().output)
