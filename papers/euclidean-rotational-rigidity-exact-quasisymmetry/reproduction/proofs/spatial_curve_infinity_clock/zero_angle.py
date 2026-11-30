"""Order-two entry and index of the double vanishing isotropic strains."""
from fourth_rows import *
from math import prod
from itertools import combinations

def bilinear(f,a,b):
    gp=range(2,2+jets);gv=range(2+jets,2+2*jets)
    ans=sp.S.Zero
    for ee,cc in f.to_dict().items():
        if sum(ee[k] for k in gp)!=1 or sum(ee[k] for k in gv)!=1:continue
        assert not ee[1] and not any(ee[2+2*jets:])
        ea=sum(j*ee[2+j] for j in range(jets))
        eb=sum(j*ee[2+jets+j] for j in range(jets))
        ans+=sp.Rational(int(cc.p),int(cc.q))*i0**ee[0]*a**ea*b**eb
    return sp.expand(ans)

def support_near_origin():
    a,b=sp.symbols('a b')
    d,t=physical()[0],physical()[2]
    def signature(f):
        return {(sum(e[2:2+jets]),sum(e[2+jets:2+2*jets])) for e in f.to_dict()}
    assert signature(d.at(0))=={(0,0),(1,1)}
    assert signature(t.at(-6))=={(1,1)}
    assert (0,0) not in signature(t.at(-4))
    assert sp.expand(bilinear(d.at(0),a,b)-16*(2*(a+b)**2+6*a+7*b+4))==0
    assert sp.expand(bilinear(t.at(-6),a,1-a)+128*(a-1)*(a+1)*(a+2))==0
    print('Two angular orders in (0,1) are excluded, including a+b=1.',flush=True)

def one_sided_support():
    gp=range(2,2+jets);gv=range(2+jets,2+2*jets)
    killed,free=(gp,gv) if chart=='W' else (gv,gp)
    for j,k in enumerate((2,0,-4,-4,-6)):
        ro=physical()[j]
        for d in range(ro.lo,k+1):
            for e in ro.at(d).to_dict():
                assert any(e[b] for b in killed) or not any(e[b] for b in free)
    print(chart+' support has no pure opposite jet in any low coefficient.',flush=True)

def deepest():
    get=lambda k:syms[names.index(k)]
    D=sp.Symbol('D');A=get('A');k1=get('k1')
    result=[]
    for j,k in enumerate((4,2,-2,-2,-4,-8)):
        row=physical()[j]
        for z in range(row.lo,k):
            low=row.at(z)
            if not low:continue
            assert all(not any(e[2:2+2*jets]) for e in low.to_dict())
            if z==k-4:
                assert j==0
                hh=sp.expand(center(low).diff(get('H')).subs(h12,D+A*k1)-4*i0*(D-2))
                assert not hh
            else:assert z>k-4
        a,b=[sp.expand(w.subs(h12,D+A*k1)) for w in ind(row.at(k))]
        if j==0:
            a=sp.expand((r+2)*a)
            b=sp.expand((r+2)*b-4*i0*(D-2))
        cols=[a.coeff(Vq),a.coeff(D),a.subs({Vq:0,D:0}),
              b.coeff(Pq),b.coeff(D),b.subs({Pq:0,D:0})]
        assert not sp.expand(a-cols[0]*Vq-cols[1]*D-cols[2])
        assert not sp.expand(b-cols[3]*Pq-cols[4]*D-cols[5])
        assert set().union(*(c.free_symbols for c in cols))<={r}
        result.append([sp.factor(c) for c in cols])
    mat=sp.polys.matrices.DomainMatrix.from_Matrix(sp.Matrix(result))
    det=sp.factor(mat.domain.to_sympy(mat.det()))
    octic=4*r**8-14*r**7-120*r**6+132*r**5-234*r**4-1485*r**3+1523*r**2-946*r-192
    expected=2**36*i0*r*(r-1)*(r+1)**3*(r+2)**2*(r+3)**2*octic/9
    assert sp.cancel(det-expected)==0 and not sp.polys.polytools.ground_roots(octic)
    print('Both strains O(x^2): the six physical rows have full angular rank at every '
          'positive nonintegral rational index. All infinity points have holomorphic arclength vector field.',flush=True)

def angular_entry():
    C=sp.Symbol('C');m=syms[names.index('m')];h03=syms[names.index('h03')]
    d,upper=leading(0,0),leading(1,-2)
    def cc(f):return sp.expand(f.subs(h03,(C-i0*m**2)/3))
    b0=cc(ind(d)[1])/8
    b1=cc(ind(upper)[1])/(-32*r/3)
    assert sp.cancel(b0-(-C+Pq*(4*r**2+14*r+8)))==0
    assert sp.cancel(b1-(r+3)*b0+12*Pq*(r*r+7*r+3))==0
    assert sp.expand(ind(d)[0]-32*Vq*(r+1)*(r+2))==0
    # At U=0 there is no dependence on the other jet at this weight.
    for f in (d,upper):
        for e in f.to_dict():
            if any(e[2:2+jets]):assert any(e[2+jets:2+2*jets])
    print('The two one-sided first slope tests force entry into the appropriate second-order chart.',flush=True)
