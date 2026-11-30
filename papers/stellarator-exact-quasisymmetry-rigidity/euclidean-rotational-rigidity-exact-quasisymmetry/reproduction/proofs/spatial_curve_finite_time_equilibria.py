from flint import fmpq_mpoly_ctx,fmpq
from math import prod
from spatial_curve_zero_norm import sources,profile_names
from spatial_contact_certificate import torsion_index
from functools import lru_cache
import sympy as s
r=fmpq_mpoly_ctx.get(tuple(['z','iz','w']+list(profile_names)))
G=r.gens();z,iz,w=G[:3];P=G[3:];zero=r.constant(0)
A,m,k,_,_,h30,h12,h03,h40,h22,h13,h04=P
M=(z-(w*w+A)*iz)/2
def red(p):return p%(z*iz-1)
def rows():
    out=[]
    for ctx,groups in sources():
        summ=zero
        for (zz,ww,ll,mm,j),terms in groups.items():
            if j:continue
            for e,c in terms.items():
                e=tuple(map(int,e))
                summ+=c*(z if zz>=0 else iz)**abs(zz)*w**(ww+ll)*M**mm*prod(v**i for v,i in zip(P,e[9:torsion_index]) if i)
        out.append(red(summ))
    return out
def run():
    D,F,F2,T=rows()
    keys=(5,9,8)
    for i,(row,k,expected) in enumerate(zip((D,F,T),keys,(-6*iz,-2*iz,-12*iz))):
        assert row.derivative(3+k)==expected
        for j in keys[i+1:]:assert not row.derivative(3+j)
        print(P[k],row.derivative(3+k),'terms',len(row),flush=True)
if __name__=='__main__':run()
