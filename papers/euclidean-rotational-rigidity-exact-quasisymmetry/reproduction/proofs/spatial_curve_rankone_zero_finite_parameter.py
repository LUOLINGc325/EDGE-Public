"""Rank-one flux minimum, finite shear and finite parameter at z=0."""
from math import prod
import sympy as s
import spatial_curve_polar_faces as f


def check():
    c,n,q=s.symbols('c n q')
    params=list(s.symbols(' '.join(f.profile_names)))
    params[0]=params[5]=0
    h,g,H,E=params[6:10]
    raw=f.rows('finite')
    V=f.residue('finite',raw,lambda p:p%f.y**9,8)
    def support(e):
        return int(e[0]),sum(map(int,e[6:10]))
    def at(p,where,angular):
        vals=[1,0,-c,0,0,0,*angular,*params]
        return s.factor(sum(s.Rational(str(v))*prod(x**int(k) for x,k in zip(vals,e) if k)
                            for e,v in p.to_dict().items() if where(*support(e))))
    strong=[n*(-c)**j for j in range(4)]
    weak=[(-2*c*q)**j for j in range(4)]
    bounded=[n,0,0,0]
    # The displayed face is present as a polynomial before limiting the jets.
    for e in V.to_dict():
        i,j=support(e);assert i>=4 and i+j>=8
    for e in raw[1].to_dict():
        i,j=support(e);assert i+j>=1
    data=[(at(raw[1],lambda i,j:i==0,strong),-9*c*c*n),
          (at(V,lambda i,j:i==4,strong),98304*n**4*(256*c*c*n**4+68*c*c*n*n+c*c+8*H)),
          (at(raw[1],lambda i,j:i==0 and j==1,weak),4*c*c*(q-2)*(q+1)),
          (at(V,lambda i,j:(i,j)==(4,4),weak),98304*(c*c+8*H)),
          (at(V,lambda i,j:i+j==8,bounded),98304*n*n*(c*c+8*H)*(c*c+n*n)),
          (at(raw[1],lambda i,j:i+j==1,bounded),-8*c*c*n+3*c*g+6*h-2*E-6)]
    for actual,want in data:
        assert s.expand(actual-want)==0
        print(actual)

if __name__=='__main__':
    check()
