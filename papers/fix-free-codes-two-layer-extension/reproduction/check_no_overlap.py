def exceptional():
 for q in range(2,8):
  for e in (1,2):
   for r in range(1,4):
    if r*q**e>=8: continue
    for d in range(1,5):
     if e==d: continue
     for g in range(1,4):
      a=d+g; b=a+e
      if r>q**(a-2)*(q*q//4): continue
      if any(d%l and l>=2 and q**(l-2)*(q*q//4)>=r and q**(b-l)>=8 for l in (e+d,abs(d-e))): continue
      yield (q,e,r,d,g,a,b,q**b)
from fractions import Fraction as F
def vals(q,e,r,d,g,a,b,N,H):
 t=q**a; D=q**d
 pref=[0]*(q**(b-d));suff=pref.copy()
 mp=[0]*len(pref); ms=mp.copy()
 for w in range(N):
  ph=(w//q**e in H); sh=(w%t in H)
  pref[w//D]+=ph; suff[w%len(pref)]+=ph
  mp[w//D]+=sh; ms[w%len(pref)]+=sh
 C=0;R=0;Ws=0;W1=0
 for w in range(N):
  if (w//q**e in H) or (w%t in H):continue
  C+=1
  p=w//D;s=w%len(pref)
  R+=D-pref[s]-mp[s]+sum((s*D+j)//q**e in H and (s*D+j)%t in H for j in range(D))
  W=mp[s]+ms[p]-pref[s]-suff[p]
  Ws+=W*W; W1+=W
 P=F(C,N); R=F(R,N*D); s=R+1-2*P
 assert W1==0
 E2=F(Ws,N*D*D)
 alpha=F(r,t); h=P+2*alpha-1
 return (s*P*N-2*alpha+h-P*E2/2)/alpha
checked=0
for a in exceptional():
 q,e,r,d,g,l,b,N=a
 if (q,e,r,d,g)==(2,1,1,2,1):
  for m,S in enumerate([(7,),(0,7),(0,5,11),(0,4,7,11),(0,4,5,11,15),(0,4,5,7,8,11),(0,4,5,6,7,8,10),(0,4,5,6,7,8,10,11),(0,4,5,6,7,8,10,11,12)],1):
   assert len(set(S))==m and all(0<=i<16 and i//2!=1 and i%8!=1 for i in S)
   B=sum(all(v//2!=1 and v not in S for v in (w//4,w%16)) for w in range(64))
   C=sum(all(v%8!=1 and v not in S for v in (w//4,w%16)) for w in range(64))
   assert (4*max(B,C)<=(14-m)**2 if m<=6 else B+C<=4*(14-m))
  continue
 H=[w for w in range(q**l) if w//q**(l-1)<q//2 and w//q**(l-1-d)%q>=q//2][:r]
 assert len(H)==r
 value=vals(*a,H)
 print(a,H,value)
 assert value>=0
 checked+=1
print('Verified',checked,'moment bounds and nine direct witnesses.')
