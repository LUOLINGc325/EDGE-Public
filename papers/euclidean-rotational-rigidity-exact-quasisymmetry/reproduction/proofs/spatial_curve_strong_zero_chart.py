"""Unit-pivot elimination in the square-root curvature chart."""
from collections import defaultdict
from functools import lru_cache
from math import prod
from flint import fmpq
import sys
import spatial_curve_polar_faces as p
from spatial_curve_zero_norm import sources,profile_names
from spatial_contact_certificate import torsion_index
import sympy as s
y,W=p.y,p.u;L,M=p.L,p.M;r=p.ring;zero,one=p.zero,p.one;A=p.A
Q=y*W-L[0]
def diff(f,cut):
    rates=[y*Q,y*(A+W*W-y**4+2*y*y*M[0]),*(L[j+1]+(j+1)*Q*L[j] for j in range(3)),zero,*(M[j+1]+j*Q*M[j] for j in range(3)),zero]
    return cut(sum((f.derivative(i)*v for i,v in enumerate(rates) if v),zero))
@lru_cache(None)
def rows():
    d,_,f,T=sources();rows=[]
    for raw,ht in ((d,4),(f,4),(T,8)):
        tr=defaultdict(fmpq)
        for (zz,ww,ll,mm,j),v in raw[1].items():
            ey=ht+2*zz-ll-j;assert ey>=0
            for ex,co in v.items():
                e=tuple(map(int,ex));tr[(ey,ww,*e[3:7],*e[torsion_index:torsion_index+4],*e[9:torsion_index])]+=co
        rows.append(r.from_dict({a:b for a,b in tr.items() if b}))
    return rows
def elim(n):
    cut=lambda f:f%y**(n+1)
    d,f,T=map(cut,rows());dd=diff(d,cut)
    a,b=dd.derivative(5),dd.derivative(9);c,e=f.derivative(5),f.derivative(9)
    h,k=T.derivative(5),T.derivative(9)
    de=cut(a*e-b*c)
    v=cut(de*T-cut(h*e-k*c)*dd-cut(a*k-b*h)*f)
    assert not v.derivative(5) and not v.derivative(9)
    piv=d.derivative(4);back=cut(piv*L[2]-d)
    degree=int(v.degrees()[4]);out=zero
    for j in range(degree+1):out=cut(out+cut(p.coefficient(v,4,j)*cut(back**j))*cut(piv**(degree-j)))
    return out,piv,de
