"""For A>0 and h03=0, a nonzero h13 excludes every bounded or weak finite-p strain."""
from math import prod
import sympy as s
import spatial_curve_polar_faces as f
from spatial_curve_zero_norm import sources
from spatial_contact_certificate import torsion_index


def check():
    b,u,v,q=s.symbols('b u v q')
    pr=list(s.symbols(' '.join(f.profile_names)))
    _,m,k,_,_,_,h,g,h40,h22,h13,h04=pr
    pr[0]=-b*b;pr[5]=b*b*(-u/2+h-1);pr[7]=0
    H=(-72*b**4*h04+48*b**3*h13+48*b**2*h**2-24*b**2*h*u-48*b**2*h-
       24*b**2*h22+3*b**2*u**2+20*b**2*u+12*b**2+24*h40)
    raw=f.rows('finite')
    V=f.residue('finite',raw,lambda p:p%f.y**9,8)
    def indices(e):return int(e[0]),sum(map(int,e[6:10]))
    assert all(i>=4 and i+j>=8 for i,j in map(indices,V.to_dict()))
    def face(vals,keep):
        return s.factor(sum(s.Rational(str(c))*prod(a**int(i) for a,i in zip(vals,e) if i)
                            for e,c in V.to_dict().items() if keep(*indices(e))))
    base=[1,b,b*(1-u),0,0,0]
    weak=face(base+[(-2*b*u*q)**j for j in range(4)]+pr,lambda i,j:i==4 and j==4)
    assert s.expand(weak-32768*H)==0
    finite=face(base+[v,0,0,0]+pr,lambda i,j:i+j==8)
    assert s.expand(finite-32768*v*v*(v*v+b*b*(u-1)**2)*H)==0
    groups=sources()[2][1]
    assert min(j[0] for j in groups)==-1
    vals=[b*(1-u),0,0,0,v,0,0,0]
    F=sum(s.Rational(str(c))*b**ww*prod(a**int(j) for a,j in zip(
        vals+pr,tuple(e[3:7])+tuple(e[torsion_index:torsion_index+4])+tuple(e[9:torsion_index])) if j)
          for (zz,ww,_,_,_),items in groups.items() if zz==-1 for e,c in items.items())
    assert s.expand(F-(-8*b*b*v*u*u+12*b*b*v*u-4*b*b*v+8*b*b*u*m-
           3*b*b*u*k-4*b*b*m+b*b*k-12*b*b*h04+6*b*h13+6*h-2*h22-6))==0
    assert s.expand((H-H.subs(b,-b))/2-48*b**3*h13)==0
    assert s.expand((F-F.subs(b,-b))/2-6*b*h13)==0
    print('weak total face',weak)
    print('bounded total face',s.factor(finite))
    print('bounded raw z F2 origin',s.expand(F),flush=True)


if __name__=='__main__':
    check()
