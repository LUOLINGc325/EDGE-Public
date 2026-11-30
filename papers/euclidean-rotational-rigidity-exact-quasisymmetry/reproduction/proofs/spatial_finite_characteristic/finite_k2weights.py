from collections import defaultdict
import ast
from pathlib import Path
from sympy import Rational,factor,I, symbols
from spatial_vertical_transport import profile_names
names=['e','I']+[x+str(n) for x in 'gadb' for n in range(3)]+list(profile_names);vs=symbols(' '.join(names));vs=list(vs);vs[1]=I
qden,qterms=ast.literal_eval(Path('jet-k2-all.pydata').read_text());low=defaultdict(int)
for key,strc in qterms:
    if any(key[i] for i,n in enumerate(names) if n in [x+str(j) for x in 'gadb' for j in (1,2)]):continue
    a=key[0];h=key[2]-qden[2];n=0
    if h<0:n=-h;a-=2*n;h=0
    assert min(a,h,n)>=0
    d=key[8];b=key[11];k=(a,h,n,d,b);w=Rational(3,2)*a+h+2*n+d+2*b
    if w>2:continue
    co=Rational(strc)
    for i,m in enumerate(key):
        if i not in (0,2,8,11):co*=vs[i]**m
    low[k]-=co
for k,v in low.items():print(k,factor(v))
assert {k:factor(v) for k,v in low.items()}=={(0,0,1,0,0):3*I,(0,1,0,1,0):-I/64,(0,2,0,0,0):Rational(1,512),(0,0,0,0,1):-Rational(3,2)}
