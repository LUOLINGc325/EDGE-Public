"""Extract the diagonal j-adic obstruction from the three physical strain rows."""
from collections import defaultdict
from functools import lru_cache
from flint import fmpq_mpoly_ctx, fmpq
from spatial_vertical_transport import physical_chart, profile_names, variables as old_vars, reduce as old_reduce
import os, sys, time
from pathlib import Path

depth=int(os.getenv('DIAG_N','4'))
active_params=os.getenv('DIAG_PROF','none')
paramnames=[] if active_params=='none' else list(profile_names) if active_params=='all' else active_params.split(',')
jet_names=('g','a','d','b')
size=depth+1
ring=fmpq_mpoly_ctx.get(('e','I',*(s+str(k) for s in jet_names for k in range(size)),*paramnames))
vs=ring.gens(); E,I=vs[:2]; O=ring.constant(1); Z=ring.constant(0)
u0 = {s:2+t*size for t,s in enumerate(jet_names)}
H0,Y0,D0,B0=(vs[j] for j in u0.values())
para={n:vs[2+len(jet_names)*size+j] for j,n in enumerate(paramnames)}
F=(E,E-1,H0)
mi=I*I+1

def red(p):return p%mi if p.degrees()[1]>1 else p
@lru_cache(None)
def fact(n,k):return F[n]**k

def times_factors(p,powers):
    for i,a in enumerate(powers):
        if a:p*=fact(i,a)
    return p

class Q:
    __slots__=('p','d')
    def __init__(self,p=0,d=(0,0,0)):
        if isinstance(p,Q):self.p,self.d=p.p,p.d;return
        if not hasattr(p,'to_dict'):p=ring.constant(p)
        p=red(p)
        D=list(d)
        if not p:self.p,self.d=p,(0,0,0);return
        for i in range(3):
            while D[i]>0:
                t,r=divmod(p,F[i])
                if r:break
                p=t;D[i]-=1
        self.p,self.d=p,tuple(D)
    def __bool__(self):return bool(self.p)
    def __add__(self,x):
        if not isinstance(x,Q):x=Q(x)
        if not self:return x
        if not x:return self
        den=tuple(map(max,self.d,x.d));p=times_factors(self.p,[v-a for v,a in zip(den,self.d)])+times_factors(x.p,[v-a for v,a in zip(den,x.d)]);return Q(p,den)
    __radd__=__add__
    def __neg__(self):return Q(-self.p,self.d)
    def __sub__(self,x):return self+(-x if isinstance(x,Q) else Q(-x))
    def __rsub__(self,x):return -self+x
    def __mul__(self,x):
        if not isinstance(x,Q):x=Q(x)
        if not self or not x:return ZERO
        return Q(self.p*x.p,tuple(a+b for a,b in zip(self.d,x.d)))
    __rmul__=__mul__
    def __pow__(self,n):return Q(self.p**n,tuple(a*n for a in self.d))
    def scale(self,c):return Q(self.p*c,self.d)
    def divs(self,i,k=1):
        d=list(self.d);d[i]+=k;return Q(self.p,tuple(d))
    def grad(self):
        r=self.p.derivative(0)*E
        for j in u0.values():
            for t in range(size-1):
                r+=self.p.derivative(j+t)*vs[j+t+1]
        ret=Q(r,self.d)
        if self.d[0]:ret-=self.scale(self.d[0])
        if self.d[1]:ret-=(self*E).scale(self.d[1]).divs(1)
        if self.d[2]:ret-=(self*vs[u0['g']+1]).scale(self.d[2]).divs(2)
        return ret
ZERO=Q(0);ONE=Q(1);ef=Q(E); ii=Q(I)
@lru_cache(None)
def raw():
    oz,oiz,ow,ok,ou,ov,oE,oN,oH,sg,*rest=old_vars
    sub=list(old_vars);sub[0],sub[1],sub[2],sub[6],sub[7]=oiz,oz,sg*oiz+ow,oz*oE,oz*oz*oN
    loc=(2,3,4,5,7,8,10,11,12)
    parts=[]
    for R in physical_chart(lambda *_:True):
        q=old_reduce(R.compose(*sub));group=defaultdict(lambda:Z)
        for a,co in q.to_dict().items():
            n=a[0]-a[1]
            if n>depth:continue
            val=co*I**a[9]*E**a[6]
            for p,k in zip(profile_names,a[13:]):
                if k:val*=para.get(p,Z)**k
            if val:group[n,tuple(a[j] for j in loc)]+=val
        parts.append([(n,tuple((i,j) for i,j in enumerate(v) if j),Q(c)) for (n,v),c in group.items() if c]);
    return parts

def conv(a,b,n):return [sum((a[i]*b[k-i] for i in range(max(0,k-len(b)+1),min(k,len(a)-1)+1)),ZERO) for k in range(n+1)]

def rec():
    H=[Q(H0)];W=[Q(Y0)];K=[Q(2*E-2)];U=[Q(2-2*E)];free=[Q(D0),Q(B0)];phys=raw()
    def stmt(n):
        NN=[Q(E*E).divs(2)]
        for t in range(1,n+1):NN.append(-sum((H[i]*NN[t-i] for i in range(1,t+1)),ZERO).divs(2))
        a=[Q(2-2*E)]+[2*ii*ef*W[t-1]-(2*ii*NN[t-2] if t>=2 else ZERO) for t in range(1,n+1)]
        b=[ZERO]+[-a[t]-K[t] for t in range(1,n+1)]
        def der(A):
            ag=[x.grad() for x in A];return [ZERO]+[sum((A[i]*a[k-i]*i for i in range(1,k+1)),ZERO)+sum((ag[i]*b[k-i] for i in range(k)),ZERO) for k in range(1,n+1)]
        v=der(K);du=der(U);vals=(W,K,U,v,NN,H,du,der(v),der(du))
        @lru_cache(None)
        def powers(key):
            if not key:return [ONE]+[ZERO]*n
            if len(key)==1:
                i,q=key[0]
                if q==1:return vals[i]
                return conv(powers(((i,q//2),)),powers(((i,q-q//2),)),n)
            return conv(powers(key[:1]),powers(key[1:]),n)
        def row(j):return sum((v*powers(k)[n-r] for r,k,v in phys[j] if r<=n),ZERO)
        return row,der,a,NN
    for n in range(1,depth+1):
        start=time.time();W.append(ZERO);H.append(ZERO);K.append(ZERO);U.append(free[n-1] if n<=2 else ZERO)
        row,_,_,_=stmt(n);d=row(0);f=row(1);t=row(2)
        dk=Q(-32*I*(E*n-E-n+2));du=Q(-16*I*(2*E*n-E-2*n+4));fk=Q(-64*I*(E-1)*(n-2)*(E*n-E-n+6));fu=Q(32*I*(E-1)*(n-2)*(2*E*n-7*E-2*n-8));tk=Q(768*I*(E-2)*(E-1)**2*(n-3)*(n-2));tu=Q(384*I*(E-2)*(E-1)**2*(E+2)*(n-3)*(n-2));
        if n<=2:
            corr=(-d*ii).scale(fmpq(1,32));corr=corr.divs(0) if n==2 else corr;K[n]=corr
            t=t+tk*corr;f=f+fk*corr;assert not f
        else:
            den=4096*(n-2)**2*(n-1);inv=ONE.scale(fmpq(1,den)).divs(1,3)
            assert not ((dk*fu-du*fk)*inv-1)
            K[n]=(du*f-fu*d)*inv;U[n]=(fk*d-dk*f)*inv
            t=t+tk*K[n]+tu*U[n]
        print('j',n,'K,U,T',len(K[n].p),len(U[n].p),len(t.p),t.d,round(time.time()-start,2),flush=True)
        if os.environ.get('DIAG_JETS'):
            for nm,qq in [('k',K[n]),('u',U[n])]:
                Path(f'jet-{nm}{n}-{active_params}.pydata').write_text(repr((qq.d,[(tuple(map(int,a)),str(c)) for a,c in qq.p.to_dict().items()])))
        if n>=4:
            Path(f'obs{n}-{active_params}.txt').write_text(str(t.p));Path(f'obs{n}-{active_params}.pydata').write_text(repr([(tuple(map(int,a)),str(c)) for a,c in t.p.to_dict().items()])); print('degrees',list(zip(ring.names(),t.p.degrees())),flush=True)
        else:assert not t
        if n==depth:break
        _,der,a,NN=stmt(n)
        Wf=-ii*ef*((Q(para.get('A',0)) if n==1 else ZERO)+conv(W,W,n-1)[n-1])+2*NN[n-1];Hf=-conv(H,[K[i]+U[i] for i in range(n+1)],n)[n]
        W[n]=(Wf-der(W)[n]).scale(fmpq(-1,2*n)).divs(1);H[n]=(Hf-der(H)[n]).scale(fmpq(-1,2*n)).divs(1)
if __name__=='__main__':rec()
