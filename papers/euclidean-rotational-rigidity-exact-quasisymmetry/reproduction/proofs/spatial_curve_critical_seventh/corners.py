"""Two-variable corner of the complete fourth residue in weak and strong strict slow charts."""
from math import factorial,prod
from fractions import Fraction
from collections import Counter
from pathlib import Path
import gzip,os
import sympy as s
import spatial_curve_polar_faces as f
from lower_normal import ns
lam,n=s.symbols('lambda n');A,m,k,k2,P2,h30,h12,h03,h40,h22,h13,h04,h50,h41,h32,h23,h14,h05=s.symbols(' '.join(ns[21:]))
pr0=[A,m,k,k2,P2,h30,h12,h03,h40,h22,h13,h04]
def parse():
 with gzip.open('strict_normal.dat.gz','rt')as st:
  return [(list(map(int,line.split()[:-1])),s.Rational(line.split()[-1]))for line in st]
def geom(mode):
 g=-lam/2;pr=list(pr0);rr=-(9*lam**2-28*lam+24)/(16*(5*lam-6))
 hs=((16*lam-8)*rr+lam+2)/2 if mode=='strong' else 1+lam/2
 pr[6]=s.factor(hs)+A*(k-2*m);pr[10]=h03*(A*k-2*A*m+3*pr[6])
 L=[(1+g)*factorial(j) for j in range(9)]
 N=([n*prod(g+i for i in range(j)) for j in range(9)] if mode=='strong' else [n]+[s.Integer(0)]*8)
 def mod(expr):
  a,b=s.fraction(s.cancel(expr))
  return s.factor(s.rem(a,n*n-rr,n)/b) if mode=='strong' else s.factor(a/b)
 vals=[1,1,*L[:4],*N[:4],*pr]
 def at(first,iy,it):
  return mod(sum(s.Rational(str(c))*prod(v**int(k) for v,k in zip(vals,e)if k) for e,c in first.to_dict().items() if e[0]==iy and e[1]==it))
 raw=f.rows(mode)
 p=f.residue(mode,raw,lambda p:(p%f.y**7)%f.u**7,8 if mode=='strong' else 4)
 vc=at(p,6,4 if mode=='strong' else 5);hh=s.factor(s.solve(vc,h22)[0])
 if mode=='weak':
  cc=s.factor(s.solve(at(raw[1],0,0),n)[0])
 else:cc=n
 return [1,1,1,*L,*N,*pr,*[h50,h41,h32,h23,h14,h05]],hh,cc,mod
