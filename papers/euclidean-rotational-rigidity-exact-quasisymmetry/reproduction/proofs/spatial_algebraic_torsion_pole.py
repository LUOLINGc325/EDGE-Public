"""The bounded-torsion shear pole over a generic finite curvature."""
from functools import lru_cache
from math import prod
import sympy as s
from flint import fmpq as Q, fmpq_poly as Poly
from spatial_arclength_certificate import reduced_rows
from spatial_contact_certificate import torsion_index, grading
from planar_axis_certificate import names,ia,w,relation

def verify():
    D,F,_=reduced_rows()
    F=(F+5*ia*ia*w*w*D/3)%relation
    pair=(D,F);h=(2,4);tf=torsion_index
    def degree(e):return int(e[2])+sum((j-1)*int(n) for j,n in enumerate(e[3:9]))+sum(j*int(n) for j,n in enumerate(e[tf:]))
    z,P,T,n=s.symbols('z P T n')
    profile=s.symbols(' '.join(names[9:tf])); lookup=dict(zip(names[9:tf],profile))
    def maxface(row,k,change):
        out=0
        for e,v in row.to_dict().items():
            d=degree(e);assert d<=k
            if d!=k:continue
            a=s.Rational(str(v))*z**(int(e[0]-e[1])//2)*prod(q**int(x) for q,x in zip(profile,e[9:tf]) if x)
            pj=[P,-P,0,0,0,0];tj=[T,0,0,0,0,0,0]
            if not change:
                a*=prod(q**int(x) for q,x in zip(pj,e[3:9]) if x)*prod(q**int(x) for q,x in zip(tj,e[tf:]) if x)
            else:
                a*=prod(q**int(x) for q,x in zip(tj,e[tf:]) if x)
                a*=sum(int(ex)*s.rf(-1-n,j)*prod(pj[k]**(int(ev)-(k==j)) for k,ev in enumerate(e[3:9]) if ev) for j,ex in enumerate(e[3:9]) if ex)
            out+=a
        return s.factor(out)
    f0=maxface(F,4,False);t0=(27*lookup['m']+51*z)/14
    print('initial',f0,t0,maxface(D,2,True),flush=True)
    assert s.expand(f0.subs(T,t0))==0 and s.expand(maxface(D,2,True)-8*(2*n*n+3*n-7))==0
    x=Poly([0,1]);one=Poly([1]);mod=x**14
    cut=lambda q:q%mod
    def inv(fn):
        j=one/fn[0]
        for _ in range(5):j=cut(j*(2-cut(fn*j)))
        return j
    hom=[]
    for row,hgt in zip(pair,(4,5)):
        terms=[]
        for e,v in row.to_dict().items():
            a=grading(e)[2]//2
            assert a<=hgt
            if a==hgt:terms.append((e,v))
        hom.append(terms)
    def coeff(P1,P2,P3):
        p=Poly([0,P1,P2,P3]);slope=Q(51,14);z0=one
        for _ in range(6):
            ac=cut(one+x*x*(1-2*slope)*z0*z0);z0=one+cut(-2*z0*p*inv(ac)).integral()
        ac=cut(one+x*x*(1-2*slope)*z0*z0);zi=inv(z0);jets=[]
        for q in (p,slope*z0):
            sq=[q]
            for _ in range(4):sq.append(cut(-ac*sq[-1].derivative()))
            jets.append(sq)
        out=[]
        for row,ht in zip(hom,(2,4)):
            ranks=[Q(0)]*3
            for e,cc in row:
                ze=int(e[0]-e[1])//2
                vv=(z0 if ze>=0 else zi)**abs(ze)
                for raw,seq in zip((e[3:9],e[tf:]),jets):
                    for ex,q in zip(raw,seq):
                        if ex:vv=cut(vv*q**int(ex))
                for j in range(3):
                    idx=j-ht+int(e[2])
                    if idx>=0:ranks[j]+=cc*vv[idx]
            out.append(ranks)
        return out
    p1=Q(3637,1372)
    a=coeff(p1,0,0);b=coeff(p1,1,0);c=coeff(p1,0,1)
    print('homogeneous D,F after the forced torsion slope',a,flush=True)
    assert a[0][:2]==[0,0] and a[1][:2]==[0,0] and a[1][2]!=0
    assert c[1]==a[1] and b[0][1]!=0
if __name__=='__main__':verify()
