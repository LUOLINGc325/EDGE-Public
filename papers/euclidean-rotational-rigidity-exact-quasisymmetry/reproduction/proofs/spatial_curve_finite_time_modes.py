from flint import fmpq,fmpq_mpoly_ctx
from functools import lru_cache
from math import prod
from spatial_curve_zero_norm import sources,profile_names
from spatial_contact_certificate import torsion_index
P=fmpq_mpoly_ctx.get(tuple(['z','iz','w','t']+list(profile_names)))
G=P.gens();Z,IZ,W,T=G[:4];pp=G[4:];par=dict(zip(profile_names,pp));A=par['A'];M=(Z-(A+W*W)*IZ)/2
zero=P.constant(0);one=P.constant(1);red=lambda p:p%(Z*IZ-1)
@lru_cache(None)
def wp(n):return (Z if n>=0 else IZ)**abs(n)
def run():
    vals=[];mat=[]
    for idx,(_,groups) in enumerate(sources()):
        if idx==2:continue
        value=zero;v0=zero;v1=zero
        for (zz,ww,ll,mm,rt), terms in groups.items():
            for ex,co in terms.items():
                e=tuple(map(int,ex));l=e[3:7];m=e[torsion_index:torsion_index+4];n=sum(l[1:])+sum(m[1:])
                if n>1:continue
                pro=co*prod(a**i for a,i in zip(pp,e[9:torsion_index]) if i)
                Wtot=ww+l[0];fac=wp(zz)*pro
                if n==0:
                    b= W**Wtot*M**m[0];v=fac*b;value+=v
                    v0+=zz*wp(zz-1)*b*pro
                    if ww:v1+=ww*fac*W**(Wtot-1)*M**m[0]
                for side,powers in enumerate((l,m)):
                    for j,p in enumerate(powers):
                        if not p or (n and not j):continue
                        b=fac*p*W**(Wtot-int(not side and not j))*M**(m[0]-int(bool(side) and not j))*T**j
                        if side:
                            v0+=b*(Z-M)*IZ;v1+=b*(T-2*W)*IZ/2
                        else:
                            v0-=b*T*IZ/2;v1+=b
        vals.append(red(value));mat.append([red(v0),red(v1)])
    minors=[red(mat[i][0]*mat[k][1]-mat[i][1]*mat[k][0]) for i,k in ((0,1),(0,2),(1,2))]
    degrees=[v.degrees()[3] for v in minors]
    assert degrees==[7,7,8]
    print('degrees before stationary reduction',degrees,flush=True)
    img=list(G);seed=dict(A=1,m=2,k1=3,P2=0,k2=4,h03=2,h04=1,h12=5,h13=6)
    img[:3]=[one,one,one]
    for k,v in seed.items():img[4+list(profile_names).index(k)]=P.constant(v)
    for i,k in enumerate(('h30','h22','h40')):
        slot=4+list(profile_names).index(k);mul=vals[i].derivative(slot);den=mul.compose(*img)
        assert den.is_constant();img[slot]=-(vals[i]-G[slot]*mul).compose(*img)/den.leading_coefficient()
    s=[a.compose(*img) for a in minors]
    assert [v.degrees()[3] for v in s]==degrees
    assert all(s[i].gcd(s[k])==1 for i,k in ((0,1),(0,2),(1,2)))
    print('calibrated',[img[4+list(profile_names).index(k)] for k in ('h30','h22','h40')],flush=True)
    print('degrees specialized',[v.degrees()[3] for v in s],'pairwise gcd',[s[i].gcd(s[j]) for i,j in ((0,1),(0,2),(1,2))],flush=True)
    print('matrix',[[p.compose(*img) for p in row] for row in mat],flush=True)
if __name__=='__main__':run()
