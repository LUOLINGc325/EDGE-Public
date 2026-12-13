"""Finite regression tests; no extrapolation of numerical results."""
from itertools import product,combinations
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import json,hashlib,math
root=Path(__file__).resolve().parent
results={}
for dx in [0,1]:
 n=0
 for y0 in range(4):
  ends={(0,y0),(dx,y0+1)}
  bonds={}
  for x,y in ends:
   for delta in [-1,1]:
    for xx,yy,k in [(x,y+delta,min(y,y+delta)%4),(x+2*delta,y,4)]:
     if (xx,yy) not in ends:
      bonds[((x,y),(xx,yy))]=k
  near=sorted(set(b for a,b in bonds))
  for state in product([-1,1], repeat=len(near)):
   z=dict(zip(near,state))
   z[(0,y0)]=1
   z[(dx,y0+1)]=-1
   c=Counter()
   for (i,j),k in bonds.items():
    c[k]+=z[i]*z[j]*(-1 if k==4 else 1)
   assert abs(c[(y0-1)%4])==abs(c[(y0+1)%4])==1
   n+=1
 results['hop_patterns_dx_'+str(dx)]=n
for V in [4,8,12]:
 for n in range(1,V):
  vec={}
  for config in combinations(range(V),n):
   phase=(-1j)**(sum(config)%4)
   for x in config:
    key=tuple(i for i in config if i!=x)
    a,b=vec.get(key,(0,0))
    vec[key]=(a+phase,b+phase*1j**(x%4))
  def intensity(j):
   return F(sum(round(abs(x[j])**2) for x in vec.values()),math.comb(V,n)*V)
  assert intensity(0)==F(n*(n-1),V*(V-1))
  assert intensity(1)==F(n*(V-n+1),V)
results['phase_tests']=sum(v-1 for v in [4,8,12])
k=F(2,83)
pen=[k-9+480*(k-F(1,1000)),1-k+F(1,1000),250-32-2*k]
assert min(pen)>0
results['penalty_coefficients']=[str(x) for x in pen]
assert F(4,3)*16*F(15,100)**4/(1-F(25,16)*F(15,100))<F(1,8)
results['contour_constant_upper_bound_below_one_eighth']=True
d=json.loads((root/'trimer-results.json').read_text())
cross=d['zeroSourceBiasCrossings']
assert [(x['fromD'],x['toD']) for x in cross]==[(0,1),(1,2),(2,3)]
results['zero_source_crossings']=[round(x['bias'],6) for x in cross]
assert results['zero_source_crossings']==[0.634424,0.847187,2.247316]
print(json.dumps(results,indent=2))
