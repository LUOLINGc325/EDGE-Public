"""Combine global elliptic point counts with a physical eighth-order compatibility row."""
import sympy as s
from pathlib import Path
A,a,m,t,b,N=s.symbols('A a m t b N');v,Md=s.symbols('v Md');qq=s.Rational
for k,z,hs in [('weak1',-qq(1,36),qq(20,9)),('weak2',qq(5,2332),-qq(100,583)),('coupled',-qq(3711,231616),-qq(145,16))]:
 lines=Path('mixed_series_'+k+'.log').read_text().splitlines();read=lambda key:s.sympify(lines[lines.index(key)+1].replace('^','**'),locals={'A':A,'a':a,'m':m});cv=lambda f:s.factor(s.expand((f*A*A).subs({a:1/A,m:t/A})).subs(A**3,b));R=cv(read('R1'));C=cv(read('COMBO'));H=A*(-20*hs+29)/24
 if k=='weak1':
  h04=-(1728*A*v*v-864*m+5520*v+67/A)/10368;M0=-(36*A*v*v+216*h04+115*(v+2*m)-360*m)/112
  hist=-3663*A-5346*H-131*M0**2+510*M0*m-379*m*m
 elif k=='weak2':
  h04=-(40221104704*A*v*v-20110552352*m-64074358480*v+362101695761/A)/241326628224;M0=-(2332*A*v*v+13992*h04-3715*(v+2*m)+16872*m)/34608
  hist=169919436*A-238400360*H-49718085*M0**2+54587950*M0*m-4869865*m*m
 else:
  hist=1135146277265147265089955441843*A-172857134640744536750469798624*H+9552075869459249143960000420*m*m
 hist=cv(hist);bs=s.solve(hist,b)[0];C0=s.Poly(s.fraction(s.factor(C.subs(b,bs)))[0],t).primitive()[1];r=s.factor((R-8*b*N).subs(b,bs));R0=s.primitive(s.fraction(r)[0])[1];print(k,'H',s.factor(hist),'M0',s.factor(M0) if k!='coupled' else None,flush=True)
 while C0.gcd(s.Poly(bs,t)).degree()>0:C0=C0.exquo(C0.gcd(s.Poly(bs,t)))
 result=s.Poly(s.resultant(C0.as_expr(),R0,t),N).primitive()[1];print(k,'T factors',[(x.degree(),e) for x,e in C0.factor_list()[1]],'count factors',[(x.degree(),e) for x,e in result.factor_list()[1]],'rational counts',result.ground_roots(),flush=True)
 print('result',str(result.as_expr())[:180],flush=True)

 assert result.degree()=={'weak1':2,'weak2':2,'coupled':3}[k] and result.is_irreducible and not result.ground_roots()
 assert s.Poly(hist,b).degree()==1 and not s.Poly(hist,b).LC().has(t)

 for prime in s.primerange(2,100):
  mod=s.Poly(result.as_expr(),N,modulus=prime)
  if mod.degree()==result.degree() and mod.is_irreducible:
   print('irreducible reduction',prime,mod.monic().as_expr(),flush=True);break
 else:raise AssertionError('no small irreducible reduction')
