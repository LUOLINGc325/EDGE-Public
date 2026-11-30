"""First physical strain row after the hypothesis J in the algebraic curvature field."""
from spatial_contact_certificate import physical_strain_rows,torsion_index
from planar_axis_certificate import names
from flint import fmpq_mpoly_ctx
from functools import lru_cache

P=fmpq_mpoly_ctx.get(('z','iz','w','L','M','K','K1','o','o1',*names[9:torsion_index]))
z,iz,w,L,M,K,K1,o,o1,*pp=P.gens()
one=P.constant(1);zero=P.constant(0);prof=dict(zip(names[9:torsion_index],pp))
A=prof['A'];J=L*L+M*M;s=w-L;r=K*s
dz=2*z*s;dw=w*w+A-z*z+2*z*M
XL=r*L-o*M;XM=r*M+o*L;Xr=2*K1*s*s+K*(dw-XL)
XXL=(Xr+r*r-o*o)*L-(2*o*r+o1)*M;XXM=(Xr+r*r-o*o)*M+(2*o*r+o1)*L
def red(f):return f%(z*iz-1)
@lru_cache(None)
def row():
    res=zero
    for m,c in physical_strain_rows()[0].to_dict().items():
        a=int(m[0]-m[1]);assert a%2==0
        t=c*(z if a>=0 else iz)**abs(a//2)*w**int(m[2])
        for g,e in zip((L,XL,XXL),m[3:6]):t*=g**int(e)
        for g,e in zip((M,XM,XXM),m[torsion_index:torsion_index+3]):t*=g**int(e)
        for g,e in zip(pp,m[9:torsion_index]):t*=g**int(e)
        res+=t
    return red(res)
def main():
    D=row();assert D.degrees()[7:9]==(1,0)
    pivot=8*z*J+(iz-16*J*K)*M
    assert red(D.derivative(7)-pivot)==0
    chi=-2*A*prof['k1']+4*A*prof['m']+2*prof['h12']-4
    B2=chi*iz-8*J*K-32*J*(K1+K*K)
    assert red(D.derivative(2).derivative(2)/2-B2)==0
    # Modulo J=L^2+M^2, the angular-independent part only has degree 2 in (L,M,w).
    Q=fmpq_mpoly_ctx.get(('l','n','j','z','iz','w','K','K1','o','o1',*names[9:torsion_index]))
    l,n,j,Z,IZ,W,kk,kk1,O,O1,*qq=Q.gens()
    images=(Z,IZ,W,l,n,kk,kk1,O,O1,*qq)
    rem=D.compose(*images)%(l*l+n*n-j)
    geom=[sum(m[i] for i in (0,1,5)) for m,c in rem.to_dict().items() if not m[8]]
    assert max(geom)<=2
    print('angular pivot 8zJ + (1/z-16EJ)M; w^2 coefficient chi/z-8EJ-32E^2J; nonangular numerator total fiber degree',max(geom),flush=True)
if __name__=='__main__':main()
