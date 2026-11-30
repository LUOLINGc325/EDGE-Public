from strong_chart import *
import time
fs=files('strong',4)
for k in ('T8','T9','T7','T6','T3','T4'):
 if k not in fs:continue
 f=stripunit(strong_convert(fs[k]));g=subst(f);print('mapped',k,len(g),list(g.degrees()),flush=True)
 # Skip full multivariate factoring: strip only proved units and rational content.
 cs=g.coeffs();from math import gcd,lcm
 cc=fmpq(gcd(*(int(c.p) for c in cs)),lcm(*(int(c.q) for c in cs)))
 g=g/cc
 with Path('strong_chart3_'+k+'.dat').open('w')as fh:
  for es,c in g.to_dict().items():fh.write(' '.join(map(str,es))+' '+str(c)+'\n')
