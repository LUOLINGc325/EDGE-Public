"""Directly verify reflection and uniqueness of the common regular part at opposite strong shears."""
from spatial_contact_certificate import physical_strain_rows,torsion_index
import spatial_curve_strong_zero_series as j
from spatial_curve_strong_zero_contact import profile_constraints
from spatial_curve_strong_zero_high_shape import shape
for row in physical_strain_rows():
    nm=row.context().names()
    for ex,coeff in row.to_dict().items():
        if ex[nm.index('h03')] or ex[nm.index('h13')]:continue
        parity=ex[nm.index('w')]+sum((i+1)*ex[nm.index('p' if i==0 else 'p'+str(i))] for i in range(6))+sum(i*ex[torsion_index+i] for i in range(7))
        assert not parity%2
G=j.G;b=j.W0;names=dict(zip(j.pro,j.pars));img=list(G)
for v,w in [(j.U[0],j.zero),(names['A'],-2*b*b),(names['h03'],j.zero),(names['h13'],j.zero)]:img[G.index(v)]=w
flip=list(G);flip[G.index(b)]=-b
cx=profile_constraints();e=j.red(cx[0].compose(*img));f=j.red(cx[2].compose(*img));assert j.red(f.derivative(G.index(j.M0))-2*e)==4*b*b
assert j.red(e-e.compose(*flip))==0 and j.red(f-f.compose(*flip))==0
ss=j.red(shape(3)[0].compose(*img));assert ss.derivative(G.index(j.U[1]))==640*b
assert j.red(ss+ss.compose(*flip))==0
print('v and q2 unique and the same at both strong signs from the original center and S3')
