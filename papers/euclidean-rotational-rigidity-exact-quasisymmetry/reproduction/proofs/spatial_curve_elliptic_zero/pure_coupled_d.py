"""First physical strain row on the real elliptic quartic forced by the coupled zero pair."""
from collections import defaultdict
from flint import fmpq_mpoly_ctx, fmpq as Q
from spatial_contact_certificate import physical_strain_rows,torsion_index
from pathlib import Path
ns='v g G H h T m k h30 h04 h22 h40 k2 P2'.split();R=fmpq_mpoly_ctx.get(tuple(ns));v,g,gi,H,h,T,m,k,h30,h04,h22,h40,k2,P2=R.gens();zero,one=R.constant(0),R.constant(1)
Z=Q(-3711,231616);t2=Q(29,64)-4*Z
rels=(g*gi-1,H*h-1,T*T-t2)
def red(p):
 for q in rels:p=p%q
 return p
def mul(a,b):return red(a*b)
def pw(a,n):
 if n==0:return one
 if n==1:return a
 q=pw(a,n//2);q=mul(q,q);return mul(q,a) if n%2 else q
A=red((2*T*gi+11*H*Z+12*Z*g*g+3*h*h)/3)
x=v*v+H-g*g; N=v+g; P=red(Z*x*x+(-4*Z*g*N-A+H*Z+12*Z*g*g+h*h)*x-h*h*(g-v)**2);P1=P.derivative(0)
Mx=red((x*(P+N*P1/2)-(2*v*N+N*N)*P-A*x*x+1)/2)
assert max(int(e[0]) for e in Mx.to_dict())==3
assert red(Mx.derivative(0).derivative(0).derivative(0)/6-T)==0
# (parity, x denominator, numerator) represents parity factor (Xv)^parity.
def X(F):
 j,q,p=F; d=red(x*p.derivative(0)-2*q*v*p)
 return (1-j,q+1,d if not j else red(P*d+P1*x*p/2))
L=[(1,1,2*v+g)];M=[(0,1,Mx)]
for _ in range(3):L.append(X(L[-1]));M.append(X(M[-1]))
profile={'A':A,'m':m,'k1':k,'k2':k2,'P2':P2,'h30':h30,'h12':red(-Q(145,16)+A*(k-2*m)),'h03':zero,'h40':h40,'h22':h22,'h13':zero,'h04':h04}
D,F,third=physical_strain_rows()
def transform(row):
 im=[(0,0,one)]*len(row.context().names());im[2]=(1,1,N);im[3:7]=L;im[torsion_index:torsion_index+4]=M
 for i,key in enumerate(row.context().names()):
  if key in profile:im[i]=(0,0,profile[key])
 terms=[]
 for ex,c in row.to_dict().items():
  e=tuple(map(int,ex));assert (e[0]-e[1])%2==0
  par=0;den=(e[0]-e[1])//2;prod=R.constant(c)
  for i,j in enumerate(e[2:],2):
   if not j:continue
   b,q,h=im[i];par+=j*b;den+=j*q;prod=mul(prod,pw(h,j))
   if not prod:break
  if prod:terms.append((par%2,den,mul(prod,pw(P,par//2))))
 outs=[]
 for eps in (0,1):
  rr=[(d,p) for parity,d,p in terms if parity==eps]
  if not rr:continue
  dd=max(d for d,p in rr);cached={i:pw(x,dd-i) for i,p in rr};S=red(sum((mul(p,cached[d])for d,p in rr),zero));
  if not S:continue
  es=defaultdict(dict)
  for e,c in S.to_dict().items():es[int(e[0])][(0,*map(int,e[1:]))]=c
  print('row',eps,'den',dd, 'v range',min(es),max(es),'terms',len(S),flush=True)
  outs.append((eps,[R.from_dict(es[j]) for j in range(max(es)+1)]))
 return outs
if __name__=='__main__':
 import sys
 ix=int(sys.argv[1]) if len(sys.argv)>1 else 0
 for eps,rr in transform([D,F,third][ix]):
  dest=Path(__file__).with_name('pure_coupled_row_%s_%s.txt'%(ix,eps));dest.write_text('\n'.join(str(q) for q in rr)+'\n');print(dest,flush=True)
