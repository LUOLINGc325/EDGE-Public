import sympy as s
from pathlib import Path
A,a,m,t,b,u=s.symbols('A a m t b u');q=s.Rational;u=-q(39487673,2601414)*m;k=u+2*m;strong=-(6385984*A*u*u-3192992*m-123728440*u+1279717841/A)/38315904;seventh=(-318448904*A*u*u+6348623855*k-19241031048*m)/1910693424
fix=s.solve(s.cancel(A*(strong-seventh)).subs(m,t/A),t)[0];print('t',fix)
lines=Path('mixed_series_coupled.log').read_text().splitlines();r=lambda label:s.factor(s.expand(A**2*s.sympify(lines[lines.index(label)+1].replace('^','**'),locals={'a':1/A,'A':A,'m':t/A})).subs(A**3,b).subs(t,fix));bv=s.solve(r('COMBO'),b)[0];count=s.factor(r('R1').subs(b,bv)/(8*bv));print('b',bv,'N',count,'integer',count.is_integer)
assert bv>0 and not count.is_integer
