from euler_chart import *
import sympy as sp
i0=sp.I
r,pi,nu,sigma0=sp.symbols('r pi nu sigma')
syms=sp.symbols(' '.join(names))
Pq,Vq,h12=(syms[names.index(k)] for k in ('P0','V0','h12'))
def center(f):
    ans=sp.S.Zero
    for e,c in f.to_dict().items():
        if any(e[3:2+jets]) or any(e[3+jets:2+2*jets]):continue
        coeff=sp.Rational(int(c.p),int(c.q))
        ans+=coeff*sp.prod(s**int(v) for s,v in zip(syms,e) if v)
    return ans.subs(syms[0],i0)
def ind(f):
    return [sum(r**j*center(f.derivative(k+j)) for j in range(jets))
            for k in (2,2+jets)]

def other_slope():
    lower,higher=leading(0,-2),leading(3,-8)
    cen=center(lower); h=sp.cancel(-cen.subs(h12,0)/cen.diff(h12))
    sub={Pq:3*i0/(2*(4-r)),Vq:-i0*(r-1)*(4-r)/(48*(r-2)*(r+2))}
    assert not sp.cancel(center(higher).subs(h12,h).subs(sub))
    mat=sp.Matrix([[sp.factor(entry.subs(h12,h).subs(sub))
                    for entry in ind(row)] for row in (lower,higher)])
    expected=-139968*i0*r*(r-3)**2*(r-1)*(r+1)*(2*r-5)/((r-4)**7*(r+2))
    assert sp.cancel(mat.det()-expected)==0
    print("P different from 0 and sigma: every infinity point is simple.",flush=True)

def nonzero_resonant_strain():
    lower,upper,higher=leading(0,0),leading(1,-2),leading(3,-6)
    cen=center(upper);h=sp.cancel(-cen.subs(h12,0)/cen.diff(h12))
    get=lambda k:syms[names.index(k)]
    assert not sp.expand(h-(get('A')*(get('k1')-2*get('m'))
             +3*get('H')*get('h03')-i0*get('H')*get('m')**2+4*i0*Vq+sp.Rational(17,8)))
    sub={Vq:-i0/16,r:sp.Rational(1,2)}
    mat=sp.Matrix([[sp.factor(entry.subs(h12,h).subs(sub))
                    for entry in ind(row)] for row in (lower,higher)])
    assert mat==sp.Matrix([[12,288*i0*Pq],[32*i0,-6528*Pq]])
    assert mat.det()==-69120*Pq
    print("P=sigma with nonzero limiting second strain: every infinity point is simple.",flush=True)
