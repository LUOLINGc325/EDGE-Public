"""A regular polynomial consequence and the single resonance at a rank-one finite center."""
from collections import defaultdict
from math import prod
from flint import fmpq
import sympy as s
import spatial_curve_polar_faces as f
from spatial_curve_zero_norm import sources
from spatial_contact_certificate import torsion_index


def physical_rows():
    d,_,g,t=sources(degenerate=True)
    res=[]
    for raw,offset in ((d,1),(g,1),(t,2)):
        co=defaultdict(fmpq)
        for (zz,ww,ll,mm,j),group in raw[1].items():
            assert zz+offset>=0
            for ep,c in group.items():
                e=tuple(map(int,ep))
                co[zz+offset,ww,*e[3:7],*e[torsion_index:torsion_index+4],*e[9:torsion_index]]+=c
        res.append(f.ring.from_dict({e:v for e,v in co.items() if v}))
    return res


def regularized_rows():
    z,w=f.y,f.u
    d,F,T=physical_rows()
    L,M=f.L,f.M
    p=w-L[0]
    rates=[2*z*p,w*w-z*z+2*z*M[0],*L[1:],f.zero,*M[1:],f.zero]
    dd=sum((d.derivative(i)*v for i,v in enumerate(rates) if v),f.zero)
    B=-2*w**3+fmpq(2,3)*w*w*L[0]
    C=4*w**4-fmpq(26,3)*w**3*L[0]+fmpq(4,3)*w*w*L[0]**2
    R=T-B*dd-C*d
    assert not R%z
    return d,F,R//z


def check():
    d,F,R=regularized_rows()
    z,w=f.y,f.u; L,M=f.L,f.M
    src=list(f.generators)
    src[0]=src[1]=f.zero
    for j in (3,4,5):src[j]=f.zero
    assert R.compose(*src)==-fmpq(3,2)*L[0]**2-12*f.profile['h40']
    c,n,Y,r=s.symbols('c n Y r',nonzero=True)
    pr=list(s.symbols(' '.join(f.profile_names)))
    A,m,k,k2,P,h30,h,g,H,E,h13,q4=pr
    def ev(row,vals):
        return sum(s.Rational(str(a))*prod(u**int(j) for u,j in zip(vals,e) if j)
                   for e,a in row.to_dict().items())
    vals=[0,0,-c,0,0,0,n,0,0,0,*pr]
    pivP=-sum((2*c*r)**j*ev(d.derivative(2+j),vals) for j in range(4))
    pivM=sum((2*c*r)**j*ev(F.derivative(6+j),vals) for j in range(4))
    assert s.expand(pivP-2*c*r)==0 and s.expand(pivM-4*c*c*(r+2)*(r-1))==0
    assert all(not ev(d.derivative(6+j),vals) for j in range(4))
    print('regular third center',R.compose(*src),'pivots',s.factor(pivP),s.factor(pivM),flush=True)
    # The x-linear strip, x=z and Y=xi*z. On x=0, p=c, M=n+Y and w=0.
    vals=[0,0,-c,0,0,0,n+Y,*[(2*c)**i*Y for i in [1,2,3]],*pr]
    W=(n+Y/2)/c
    for row in (d,R):
        assert all(not ev(row.derivative(6+j),vals) for j in range(4))
    def strip(row,B):
        jets=[B]
        for j in range(3):jets.append(2*c*s.expand(jets[-1]+Y*s.diff(jets[-1],Y)))
        return s.expand(ev(row.derivative(0),vals)+W*ev(row.derivative(1),vals)+
                        sum(v*ev(row.derivative(2+i),vals) for i,v in enumerate(jets)))
    rhs=s.Poly(strip(d,0),Y)
    first=sum(co*Y**i[0]/(2*c*(1+i[0])) for i,co in rhs.terms())
    assert not strip(d,first)
    result=s.Poly(strip(R,first),Y)
    assert result.degree()==2 and result.nth(2)==-72*c*c
    E0=(-8*c*c*n+3*c*g+6*h-6)/2
    R1=-8*c**4+8*c*c*m*m+24*c*c*n*n-3*h*k+12*h*m+(1-h)*n+6*k-22*m
    assert s.expand(result.nth(0).subs(E,E0)-R1)==0
    print('resonance square',result.nth(2),'first condition',s.factor(R1),flush=True)
    witness=s.factor(R1.subs({h:0,m:0,k:0,n:s.Rational(3,32),c*c:-8},simultaneous=True))
    assert witness and not witness.free_symbols
    print('symmetric witness finite-center obstruction',witness,flush=True)

if __name__=='__main__':check()
