"""Exploratory Horn LPs for fixed-order dynamic mass; numerical solver, not proof."""
from functools import lru_cache
from itertools import combinations
from fractions import Fraction
import json, sys, time
import numpy as np
from scipy.optimize import linprog

@lru_cache(None)
def horn(n, r):
    subs=list(combinations(range(1,n+1),r))
    bysum={}
    for s in subs: bysum.setdefault(sum(s),[]).append(s)
    triples=[]
    shift=r*(r+1)//2
    previous=[(p,horn(r,p)) for p in range(1,r)]
    for i in subs:
      for j in subs:
       for k in bysum.get(sum(i)+sum(j)-shift,[]):
        good=True
        for p, tests in previous:
         b=p*(p+1)//2
         for f,g,h in tests:
          if sum(i[x-1] for x in f)+sum(j[x-1] for x in g)>sum(k[x-1] for x in h)+b:
           good=False;break
         if not good:break
        if good:triples.append((i,j,k))
    return tuple(triples)

def dyck(n,maxheight):
 def rec(w,p,z,h):
  if p==n and z==n:
   yield tuple(w);return
  if p<n and h<maxheight:yield from rec(w+[1],p+1,z,h+1)
  if z<p:yield from rec(w+[-1],p,z+1,h-1)
 return rec([],0,0,0)

def matrices(word,n,d,k,triples,beta_input=None):
    # Gap g[j] is distance from event j to j+1, first event at zero.
    L=2*n-1
    event=np.zeros((2*n,L),dtype=int)
    for i in range(1,2*n):event[i,:i]=1
    p=[i for i,v in enumerate(word) if v==1][::-1]
    z=[i for i,v in enumerate(word) if v==-1][::-1]
    xp=event[p];yz=event[z]
    beta=np.array([1]*d+[0]*(n-d) if beta_input is None else beta_input)
    rows=[];rhs=[]
    # Duplicate projected inequalities are collapsed exactly.
    seen={}
    for I,J,K in triples:
      a=sum(yz[i-1] for i in K)-sum(xp[i-1] for i in I)
      b=sum(beta[i-1] for i in J)
      tup=tuple(map(int,a))
      if tup not in seen or b<seen[tup]:seen[tup]=b.item() if hasattr(b,'item') else b
    for a,b in seen.items():rows.append(a);rhs.append(b)
    trace=sum(yz)-sum(xp)
    heights=np.cumsum(word)[:-1]
    assert np.array_equal(trace,heights)
    target=(heights>=k).astype(int)
    return np.array(rows,dtype=int),np.array(rhs),trace,target,p,z

def capacity(n,d,k,stop_at_upper=False):
    t=time.time(); triples=[t for r in range(1,n) for t in horn(n,r)]
    result={'N':n,'d':d,'k':k,'horn_triples':len(triples),'best':None,'words':0,'feasible':0,'optimizers':[]}
    for wi,w in enumerate(dyck(n,d)):
      A,b,tr,c,p,z=matrices(w,n,d,k,triples)
      sol=linprog(-c,A_ub=A,b_ub=b,A_eq=[tr],b_eq=[d],bounds=(0,None),method='highs')
      result['words']+=1
      if not sol.success:continue
      result['feasible']+=1
      v=-sol.fun
      if result['best'] is None or v>result['best']+1e-8:
       result['best']=v
       ev=np.r_[0,np.cumsum(sol.x)]
       result['optimizers']=[{'word':''.join('p' if q==1 else 'z' for q in w),'gaps':[str(Fraction(float(q)).limit_denominator(100000)) for q in sol.x],'p':[str(Fraction(float(ev[q])).limit_denominator(100000)) for q in p[::-1]],'z':[str(Fraction(float(ev[q])).limit_denominator(100000)) for q in z[::-1]],'upper_violation':float(max(A@sol.x-b)),'equality_error':float(abs(tr@sol.x-d))}]
       print(json.dumps({'progress':{'N':n,'d':d,'k':k,'word':wi,'value':v}}),flush=True)
      if stop_at_upper and v>=d/k-1e-8:break
    result['seconds']=time.time()-t
    return result

if __name__=='__main__':
    n,d,k=map(int,sys.argv[1:4])
    r=capacity(n,d,k,'--first-saturation' in sys.argv)
    print(json.dumps(r,indent=2))
    if '--output' in sys.argv:
      from pathlib import Path
      output = Path(sys.argv[sys.argv.index('--output')+1])
      output.parent.mkdir(parents=True, exist_ok=True)
      output.write_text(json.dumps(r,indent=2)+'\n')
