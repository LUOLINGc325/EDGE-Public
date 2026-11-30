from inspect_cur import *
import sympy as sp
F=readtxt('strong_D.poly',R);sh,sr,su=sp.symbols('h r u')
sy={n:sp.Symbol(n) for n in R.names()};sy.update({'G':1})
for f in slices(F,1)[:2]:
 a=sp.sympify(str(f).replace('^','**'),locals=sy)
 print(sp.factor(a.subs(su,1/(1-sh**2))),flush=True)
