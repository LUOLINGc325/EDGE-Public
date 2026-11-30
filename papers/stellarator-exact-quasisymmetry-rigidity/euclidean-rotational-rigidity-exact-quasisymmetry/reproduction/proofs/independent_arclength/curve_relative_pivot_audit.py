"""Independently factor the physical differential pivots before either relative limit."""
from importlib.util import find_spec
from pathlib import Path
import sys
import sympy as s
prod = Path(find_spec('orthogonal_axis_certificate').origin).resolve().parent
sys.path.insert(0,str(prod/'spatial_finite_characteristic'))
import finite_central as f
D,F,_=f.phys()
z,iz,w,k,u,v,E,N,H,sigma,du,dv,ddu,*profile=f.variables
rates=(z*(2-2*E+2*sigma*z*E*w-2*sigma*z*z*N),-iz*(2-2*E+2*sigma*z*E*w-2*sigma*z*z*N),z*(-sigma*E*(profile[0]+w*w)+2*N),v,du,dv,E*(-2+2*E-2*sigma*z*E*w+2*sigma*z*z*N-k),N*(-4+4*E-4*sigma*z*E*w+4*sigma*z*z*N+u-k),-H*(u+k),f.zero,ddu)
DD=f.reduce(sum((D.derivative(j)*g for j,g in enumerate(rates) if g),f.zero))
# Work directly with the three coefficients before fraction substitution. D is linear
# in du, and DD,F are affine in (ddu,dv) before the value of du is inserted.
index=(10,11,12)
di=D.derivative(index[0]);m00=DD.derivative(12);m01=DD.derivative(11)
m10=F.derivative(12);m11=F.derivative(11)
assert m00==di
for p in (di,m00,m01,m10,m11):assert all(not p.derivative(j) for j in index)
q=z*z*N
det=f.reduce(m00*m11-m01*m10)
assert f.reduce(di-16*(q+sigma))==0
assert f.reduce(det+256*sigma*(q+2*sigma))==0
for name,p in [('D',di),('DD,dv by F,ddu',det)]:
    look=s.symbols('z iz N');tr={str(q):q for q in look};tr['sigma']=s.I
    physical=s.factor(s.sympify(str(p).replace('^','**'),locals=tr).subs(look[1],1/look[0]),extension=s.I)
    print(name,physical,flush=True)
