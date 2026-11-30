"""Original first physical row on the strong germ forced by the global rational Gram quartic."""
from flint import fmpq_mpoly_ctx, fmpq as Q
from pathlib import Path
import sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 9
branch=sys.argv[2] if len(sys.argv)>2 else 'generic'
R=fmpq_mpoly_ctx.get(('k','t','v','j','m','h','d'))
k,t,v,j,m,h,d=R.gens();zero=R.constant(0);one=R.constant(1)
rel=t*t+2
# k=b^-3, t=T*/b, v=M_strong/b, j=J*/b², m=m_phys/b, d=(k1-2m_phys)/b.
if branch=='generic':j=4*rel;c=-2*rel
else:c=zero
LIMIT=N+12
def norm(a):
    return a%rel if branch=='isotropic' else a
class S(dict):
    @staticmethod
    def constant(a):
        if isinstance(a,S):return a
        return S({0:a}) if a else S()
    def __add__(a,b):
        out=S(a)
        for i,z in S.constant(b).items():
            v=out.get(i,zero)+z
            if v:out[i]=v
            elif i in out:del out[i]
        return out
    __radd__=__add__
    def __neg__(a):return S({i:-z for i,z in a.items()})
    def __sub__(a,b):return a+(-S.constant(b))
    def __rsub__(a,b):return S.constant(b)-a
    def __mul__(a,b):
        out={}
        for i,v in a.items():
            for j,w in S.constant(b).items():
                if i+j<=LIMIT:out[i+j]=out.get(i+j,zero)+v*w
        out={i:norm(v) for i,v in out.items()};return S({i:v for i,v in out.items() if v})
    __rmul__=__mul__
    def __pow__(a,n):
        if n==0:return S.constant(one)
        if n==1:return a
        p=a**(n//2);return p*p*a if n%2 else p*p
    def der(a):return S({i-1:i*z for i,z in a.items() if i})
    def inv(a):
        ii=min(a);c=a[ii];assert c.is_constant();ci=1/Q(str(c));out=S({-ii:R.constant(ci)})
        for j0 in range(1,LIMIT+abs(ii)+1):
            out[j0-ii]=norm(-sum((a.get(ii+j,zero)*out.get(j0-ii-j,zero) for j in range(1,j0+1)),zero)*ci)
        return S({i:v for i,v in out.items() if v})
x=S({1:one});oneS=S.constant(one);Y=S({-1:-4*one});H=Y-4
T=k*t+H**2*Q(1,2);C=k*c-H*k*Q(1,4)+H**2*v*Q(1,2);J=j+H+H**2*Q(1,16);RT=T*T+2*k*k
VQ=(RT*J-C*C)*4*H.inv()**2*x**4*Q(1,16)
assert VQ[0]==one and 1 not in VQ
Qx=S({0:one})
for i in range(1,LIMIT+1):
    val=norm((VQ.get(i,zero)-sum((Qx.get(a,zero)*Qx.get(i-a,zero) for a in range(1,i)),zero))/2)
    if val:Qx[i]=val
X=lambda f:Qx*f.der()
dT=X(T)*Q(1,2);iR=RT.inv();iT=T.inv();W=S({0:one});Z=S();M=S();WW=S()
# W_i uses solutions M,Z and W of lower order. Cauchy iterations suffice across two z-powers.
for i in range(N+6):
    WW=W*W
    Z=(WW-2+Z*Z)*iT*(k/2)
    M=(dT*k*W+C*(T-Z*k))*iR
    rhs=WW-2-Z*Z+2*Z*M
    wi=norm((rhs.get(i,zero)-sum((a*W.get(a,zero)*Qx.get(i-a+1,zero) for a in range(1,i+1)),zero))/(i+1))
    if wi:W[i+1]=wi
L=(dT*(T-Z*k)-C*k*W)*iR
assert all(not val for i,val in ((W-L)*Z-X(Z)*Q(1,2)).items() if i<=4)
# Multiplying the original zD/b² by k makes every coefficient polynomial over Q.
Z2=Z*Z;XJ=X(J);XL=X(L);XM=X(M)
D=k*((2*h-4)*W**2+3*W*L-XL-2*(h-Q(9,4)))
D+=Z*(8*W*L*(J-m*m)+4*W*XJ+16*L*XJ-8*X(XJ)+8*(J-m*m))
D+=k*Z*(2*m-d+(18-8*h)*M)
D+=Z2*(-16*m*J+8*(3*J-m*m)*M+8*(L*XM-M*XL)+k*(2*h-4))-16*Z2*Z*J
print('strong quartic',branch,flush=True)
path=Path(__file__).parent/f'constraints_{branch}.txt'
assert 1 in D
with path.open('w') as stream:
    for i in range(-3,N+1):
        z=D.get(i,zero)
        if not z:continue
        e=min(p[0] for p in z.to_dict());z=z//(k**e)
        if i==1:
            expected=5*k*t/48+k*v/12-2*v*v/3+7*j/6-m*m/2-4*h+Q(11,3)
            assert z==norm(expected)
        print(i,len(z.to_dict()), 'lead k',e, str(z) if i<3 else '',flush=True)
        print(i,str(z),file=stream)
