"""Finite-parameter slow shear and bounded-shear charts in the actual physical rows."""
from collections import defaultdict
from flint import fmpq, fmpq_mpoly_ctx
from spatial_curve_zero_norm import sources,profile_names
from spatial_contact_certificate import torsion_index

ring=fmpq_mpoly_ctx.get(tuple(['y','u']+['l%d'%j for j in range(4)]+['m%d'%j for j in range(4)]+list(profile_names)))
generators=ring.gens()
y,u=generators[:2]; L=generators[2:6];M=generators[6:10];params=generators[10:]
profile=dict(zip(profile_names,params));A=params[0];zero=ring.constant(0);one=ring.constant(1)
K=profile['h03']*(A*profile['k1']-2*A*profile['m']+3*profile['h12'])-profile['h13']

def coefficient(p,slot,n):
    return ring.from_dict({tuple(e[:slot])+(0,)+tuple(e[slot+1:]):v for e,v in p.to_dict().items() if int(e[slot])==n})

def rows(mode):
    answer=[]
    d,_,f,t=sources()
    for raw in (d,f,t):
        terms=defaultdict(fmpq)
        for (zz,ww,ll,mm,j),group in raw[1].items():
            if mode=='strong':exp=(2*zz-ww-ll-mm-j,2*zz-mm)
            elif mode=='weak':exp=(2*zz-ww-ll-j,zz)
            elif mode=='finite':exp=(2*zz-mm,ww)
            else:raise ValueError(mode)
            for ex,c in group.items():
                e=tuple(map(int,ex));terms[(*exp,*e[3:7],*e[torsion_index:torsion_index+4],*e[9:torsion_index])]+=c
        terms={e:v for e,v in terms.items() if v}
        a,b=(min(e[j] for e in terms) for j in (0,1))
        if mode=='finite':b=0
        answer.append(ring.from_dict({(e[0]-a,e[1]-b,*e[2:]):v for e,v in terms.items()}))
    return answer

def residue(mode,src,cut,slot,degree=None):
    d,f,t=map(cut,src)
    if mode=='finite':
        p=u-L[0]
        rates=[p*y,A+u*u-y**4+2*y*M[0],*L[1:],zero,*(M[j+1]+p*M[j] for j in range(3)),zero]
    else:
        G=one-L[0]
        if mode=='strong':
            U=one+A*y*y-y**6*u**4+2*y**3*u*M[0]
            ru=(U+G)*u
            m=[M[j+1]+(G-j*U)*M[j] for j in range(3)]
        else:
            U=one+A*y*y-y**6*u**2+2*y**4*u*M[0]
            ru=2*(U+G)*u
            m=[M[j+1]-j*U*M[j] for j in range(3)]
        rates=[-U*y,ru,*(L[j+1]-(j+1)*U*L[j] for j in range(3)),zero,*m,zero]
    dd=cut(sum((d.derivative(i)*v for i,v in enumerate(rates) if v),zero))
    a,b=dd.derivative(5),dd.derivative(9);c,e=f.derivative(5),f.derivative(9)
    h,k=t.derivative(5),t.derivative(9)
    det=cut(a*e-b*c)
    v=cut(det*t-cut(h*e-k*c)*dd-cut(a*k-b*h)*f)
    assert not v.derivative(5) and not v.derivative(9)
    piv=d.derivative(slot);back=cut(piv*generators[slot]-d);assert not back.derivative(slot)
    actual=int(v.degrees()[slot]);degree=actual if degree is None else degree;assert actual<=degree
    return cut(sum((cut(coefficient(v,slot,i)*cut(back**i))*cut(piv**(degree-i)) for i in range(degree+1)),zero))
