from flint import fmpz_poly,fmpq
from pathlib import Path
import sympy as sy
def pol(k):
 arr={}
 for l in Path('strong_exact_'+k+'.dat').read_text().splitlines():
  k,c=l.split();arr[int(k)]=int(c)
 vals=[arr.get(i,0) for i in range(max(arr)+1)];return fmpz_poly(vals)
def go():
 x=sy.symbols('x');q=pol('T9');r=q.gcd(pol('T8')) if Path('strong_exact_T8.dat').exists() else q
 for f,n in r.factor()[1]:
  p=sy.Poly.from_list([int(c) for c in reversed(list(f))],x)
  num=p.count_roots(0,1) if f.degree()<=26 else -1
  print('factor',n,f.degree(),'real',num,str(f) if f.degree()<=25 else '',flush=True)
if __name__=='__main__':go()
