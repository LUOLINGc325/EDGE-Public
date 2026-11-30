"""Elliptic residues from fixed strong/critical centres directly in the first two curl rows."""
import sys
from functools import lru_cache
from flint import fmpq as Q,fmpq_mpoly_ctx
import spatial_curve_polar_faces as f
mode=sys.argv[1];K=int(sys.argv[2]) if len(sys.argv)>2 else 3
Z,hS={'weak1':(Q(-1,36),Q(20,9)),'weak2':(Q(5,2332),Q(-100,583)),'coupled':(Q(-3711,231616),Q(-145,16))}[mode]
R=fmpq_mpoly_ctx.get(tuple('A a m u c D N h40 k2 P2'.split()));A,a,m,u,c,D,N,h40,k2,P2=R.gens();zero,one=R.constant(0),R.constant(1);c2=(Q(29,64)/Z-4) if mode=='coupled' else 0;c0=c if mode=='coupled' else zero
h30=A*(-24*A*u-20*hS+29)/24
if mode=='coupled':
 h04=-(6385984*A*u*u-3192992*m-123728440*u+1279717841*a)/38315904;v0=m+Q(50028219,5587736)*a
 h22=3*A*A*u*u+6*A*h04-Q(443,16)*A*u+3*h30*u+Q(2433,16)*Z+Q(66565,1024)
elif mode=='weak1':
 h04=-(1728*A*u*u-864*m+5520*u+67*a)/10368;v0=m-Q(11,96)*a
else:
 h04=-(40221104704*A*u*u-20110552352*m-64074358480*u+362101695761*a)/241326628224;v0=m+Q(66337401,34494944)*a
if mode!='coupled':h22=3*A*A*u*u+6*A*h04+(-240*Z-Q(1,2))*A*u+3*h30*u+6288*Z**2+18*Z-Q(1,2)
profile=[A,m,u+2*m,k2,P2,h30,hS+A*u,zero,h40,h22,zero,h04]
relA=A*a-1;relc=c*c-c2
def cut(p):return (p%relA)%relc
profile=list(map(cut,profile))
def times(a,b):return cut(a*b)
def plus(*s):return [cut(sum(li,zero)) for li in zip(*s)]
def mul(a,b):return [cut(sum((a[j]*b[i-j] for j in range(i+1)),zero)) for i in range(min(len(a),len(b)))]
def fac(a,C):return [cut(h*C) for h in a]
def shift(a,j):return [zero]*j+a[:len(a)-j] if j else a
def X(a):return [xi*i for i,xi in enumerate(a)]
def inv(a):
 assert a[0]==one;b=[one]
 for i in range(1,len(a)):b.append(-cut(sum((a[j]*b[i-j] for j in range(1,i+1)),zero)))
 return b
def pow1(a,t):
 ze=zero;oo=[one]+[ze]*(len(a)-1);pt=oo;no=a[:];no[0]=ze;out=oo;bn=Q(1)
 for j in range(1,len(a)):pt=mul(pt,no);bn=bn*(t-j+1)/j;out=plus(out,fac(pt,bn))
 return out
def pown(a,t):
 if t==0:return [one]+[zero]*(len(a)-1)
 if t==1:return a
 b=pown(a,t//2);h=mul(b,b);return mul(h,a) if t%2 else h
raw=f.rows('strong')[:2]
rows=[]
for rr in raw:
 pp=[];pat=None
 for e,co in rr.to_dict().items():
  e=tuple(map(int,e));y,u1=e[:2];
  if y>K:continue
  u1+=sum(e[6:10]);
  if pat is None:pat=u1%2
  assert u1%2==pat
  val=R.constant(co*Z**((u1-pat)//2))
  for v,k in zip(profile,e[10:]):
   if k:val=times(val,v**k)
  if val:pp.append((y,u1,e[2:10],val))
 rows.append(pp)
raw_eta=[one];raw_n=[c0]
for j in range(1,K+1):
 et=raw_eta+[D];mn=raw_n+[N];oo=[one]+[zero]*j;tt=j+1; U=plus(oo,shift(fac(oo,A),2)[:tt],shift(fac(mul(et,mn),2*Z),3)[:tt]) if j>=3 else ([one,zero,A][:tt]);li=plus(oo,mul(U,plus(oo,fac(mul(X(et),inv(et)),Q(1,2)))))
 LL=[li];MM=[mn]
 for t in range(3):
  for J in (LL,MM):J.append(mul(U,plus(fac(J[-1],t+1),fac(X(J[-1]),-1))))
 assert len(li)==tt
 @lru_cache(None)
 def shape(z,ex):
  ans=pow1(et,Q(z,2))
  for s,idx in zip(LL+MM,ex):
   if idx:ans=mul(ans,pown(s,idx))
  return ans
 rr=[]
 for pp in rows:
  val=cut(sum((co*shape(z,ex)[j-y] for y,z,ex,co in pp if y<=j),zero));rr.append(val)
 a1,b1=rr[0].derivative(5),rr[0].derivative(6);a2,b2=rr[1].derivative(5),rr[1].derivative(6);r1=cut(-rr[0]+a1*D+b1*N);r2=cut(-rr[1]+a2*D+b2*N)
 assert not any(p and (p.degrees()[5]>0 or p.degrees()[6]>0) for p in (a1,b1,a2,b2,r1,r2));de=cut(times(a1,b2)-times(a2,b1));assert de.is_constant() and de
 den=de.to_dict()[(0,)*len(R.gens())];raw_eta.append(cut((b2*r1-b1*r2)/den));raw_n.append(cut((a1*r2-a2*r1)/den));print('jets',j,'nterms',len(raw_eta[-1]),len(raw_n[-1]),flush=True)
O=[one]+[zero]*K;U=plus(O,shift(fac(O,A),2),shift(fac(mul(raw_eta,raw_n),2*Z),3));coeff=inv(mul(raw_eta,U));R1=-coeff[2]/Z;R2=2-mul(raw_n,coeff)[3]/Z;eq=cut(8*A*R2+(1-8*A*v0)*R1);print('R1',R1,'R2',R2,'COMBO',eq,sep='\n',flush=True)
