from weak_det import *
from functools import lru_cache
from math import prod,gcd,lcm
P=fmpq_mpoly_ctx.get(('M','v','d','u','b'));m,v,d,uq,b=P.gens();one=P.constant(1);zero=P.constant(0)
def prn(f):
 if not f:return f
 cs=f.coeffs();return f/fmpq(gcd(*(int(c.p)for c in cs)),lcm(*(int(c.q)for c in cs)))
def convert(f):
 # r=(1-v)/(1-d), and m_orig=h M, g=h*g0 with g0=b(1-d)^2/[d(d-v)]
 mp=f.to_dict();M1=max(e[2] for e in mp);G1=max(e[4] for e in mp)
 @lru_cache(None)
 def pp(j,k):
  return (1-v)**j*(1-d)**(M1-j+2*k)*(d*(d-v))**(G1-k)
 z=sum((c*m**int(e[0])*uq**int(e[1])*d**int(e[3])*b**int(e[4])*pp(int(e[2]),int(e[4])) for e,c in mp.items()),zero)
 return simplify(z)
units=(d,d-1,v,d-v,1-v,uq,uq+1,uq+2,uq+3,9*uq+4,b)
def simplify(f):
 if not f:return f
 for z in units:
  while not(f%z):f=f/z
 return prn(f)
def ext(ws):
 return {k:convert(vv) for k,vv in load(ws).items()}
def cm(f,i):return P.from_dict({(0,*e[1:]):c for e,c in f.to_dict().items() if e[0]==i})
def linear(A,B):
 f=cm(A,2)*cm(B,1)-cm(B,2)*cm(A,1);g=cm(A,2)*cm(B,0)-cm(B,2)*cm(A,0);G=prn(f.gcd(g))
 return G,f/G,g/G
def subst(f,L,K):
 n=int(f.degrees()[0]);return sum((cm(f,i)*(-K)**i*L**(n-i)for i in range(n+1)),zero)
def outline(f):return [(str(q) if len(q)<24 else (len(q),list(q.degrees())),k) for q,k in f.factor()[1]]
def save(ws,k,f):Path('wk_'+ws+'_'+k+'.dat').write_text(str(prn(f)))
def go(ws):
 fs=ext(ws);a=fs['D0'];b0=fs['D1'];G,L,K=linear(a,b0)
 print('base',outline(a.resultant(b0,0)),flush=True);print('G',outline(G),'L',outline(L),'K',outline(K),flush=True)
 for k,f in [('G',G),('L',L),('K',K)]:save(ws,k,f)
 for k in ['D0','T9','T8','T7','T6','T4','T3']:
  s0=simplify(subst(fs[k],L,K));print(k,'specialized',outline(s0),flush=True)
  save(ws,k,s0)
if __name__=='__main__':go(sys.argv[1])
