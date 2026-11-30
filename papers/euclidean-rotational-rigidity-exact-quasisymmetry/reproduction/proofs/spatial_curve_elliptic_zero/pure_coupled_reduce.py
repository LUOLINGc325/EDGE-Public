from pure_coupled_d import *
from math import comb
import sympy as s
import re,sys
D0=0 if len(sys.argv)<2 else int(sys.argv[1]);raw=Path(__file__).with_name('pure_coupled_row_%s_%s.txt'%(D0,0)).read_text().splitlines();V,gs,Gs,Hs,hs,Ts,ms,ks,H30=s.symbols('v g G H h T m k h30');loc=dict(zip(ns,s.symbols(' '.join(ns))));lc={Gs:1/gs,hs:1/Hs};rows=[s.sympify(t,locals=loc) for t in raw]
Bs=Hs-gs*gs
base=[]
for r in range((len(rows)+1)//2):
 for parity in (0,1):
  val=s.expand(sum(comb(j//2,r)*qq*(-Bs)**(j//2-r) for j,qq in enumerate(rows) if j%2==parity and j//2>=r).subs(lc));
  if val!=0:print(r,parity,'terms',len(s.Add.make_args(val)),'params',sorted(map(str,val.free_symbols-{gs,Hs,Ts})),flush=True);base.append((r,parity,val))
  if val!=0 and len(s.Add.make_args(val))<15:print('  ',s.factor(val),flush=True)
# eliminate linear coefficients of D globally: labels h30,k,m,m² (linearized).
params=[H30,ks,ms,s.Symbol('m2')];rowp=[]
for rr,par,val in base:
 val=s.Poly(val,ms);assert val.degree()<=2; val=sum(C*(params[3] if q[0]==2 else ms**q[0]) for q,C in val.terms());v0=val.subs({p:0 for p in params});cc=[val.diff(p) for p in params];assert s.expand(val-v0-sum(a*b for a,b in zip(cc,params)))==0
 rowp.append([*cc,v0]);
 if not any(cc):print('autonomous',rr,par,flush=True)
# write Laurent polynomials after string conversion with cleared units per row (g,H invertible).
labels=['E%d%d'%(a,b) for a,b,c in base]; basefile=Path(__file__).with_name('pure_coupled_linalg.txt');
basefile.write_text('\n'.join(name+' '+ ' | '.join(str(s.factor(x)) for x in row) for name,row in zip(labels,rowp))+'\n')
