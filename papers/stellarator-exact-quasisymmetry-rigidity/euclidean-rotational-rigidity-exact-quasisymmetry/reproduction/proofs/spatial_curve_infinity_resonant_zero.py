"""Weak-curvature resonance when both physical strains vanish at the center."""
from collections import defaultdict
from functools import lru_cache

import sympy as sp

from spatial_curve_infinity_resonant_time import H, M, V, one, physical_rows, pjets, kjets
from spatial_curve_infinity_resonant_time import profile_names, reduce, ring, sigma, strain_jets, to_sympy, x


def verify():
    # Use v=L+sigma*M (P jets) and u=L-sigma*M (K jets).
    v, u = M, V
    slope = sigma+x*(H-(v+u)/2)
    rows = physical_rows(strain_jets(-sigma*(v-u)/2, slope), strain_jets(u, slope), 0, 0)
    a, b, C, U, V0, delta, r = sp.symbols("a b C U V0 delta r")
    m, g, h, A, k, h0 = sp.symbols("m h03 h12 A k1 H")
    I = sp.I
    index = {name:13+profile_names.index(name) for name in ("m","h03")}
    nodes = []
    for row in rows:
        by_weight = defaultdict(dict)
        for e,coef in row.to_dict().items():
            by_weight[e[0],sum(e[3:8]),sum(e[8:13])][e] = coef
        nodes.append(by_weight)
    typical = [{(0,1,1),(1,0,1),(2,0,0)},
               {(0,1,1),(1,0,1),(2,1,0),(3,0,0)},
               {(0,1,1),(1,0,1),(2,1,0),(3,0,0)}]
    special = [{(0,1,1),(2,0,0)}, {(0,1,1),(2,0,1),(2,1,0),(3,0,0)},
               {(0,1,1),(2,0,1),(2,1,0),(4,0,0)}]
    for j,groups in enumerate(nodes):
        zero_profile = {t for t,col in groups.items() if any(not any(e[i] for i in index.values()) for e in col)}
        for support,expected in ((set(groups),typical[j]),(zero_profile,special[j])):
            minimal = {t for t in support if not any(q!=t and all(k<=l for k,l in zip(q,t)) for q in support)}
            assert minimal==expected

    powers=list(ring.gens())
    powers[0]=one
    for j in range(5):
        powers[3+j]=pjets[1]**j
        powers[8+j]=kjets[1]**j

    @lru_cache(None)
    def face(j, xp, vp, up):
        raw=ring.from_dict(nodes[j].get((xp,vp,up),{}))
        return to_sympy(reduce(raw.compose(*powers))).subs(dict(zip(sp.symbols("P1 K1"),(a,b))))

    f=[face(j,0,1,1) for j in range(3)]
    xu=[sp.cancel(face(j,1,0,1)/(3*g+I*m*m)) for j in range(3)]
    assert all(not (s.free_symbols-{b}) for s in xu)
    elimination=sp.factor(sp.resultant(f[1],sp.cancel(f[2]/(b-1)),b))
    positive=128*a**4+592*a**3+880*a**2+587*a+324
    assert sp.expand(elimination+2147483648*(a-1)*(a+1)**2*positive)==0
    assert sp.expand(f[1].subs(b,1)-64*a*(a-1)*(a+1))==0

    # a<1, b>=2, also allowing the order of u to be greater than two.
    hvalue=A*k-2*A*m+3*h0*g-I*h0*m*m+sp.Rational(17,8)-delta/8
    first=[sp.expand((U*f[j].subs(b,2)+face(j,2,1,0)).subs(h,hvalue)) for j in range(3)]
    def matrix(equations,var1,var2):
        return sp.Matrix([[q.coeff(var1),q.coeff(var2),q.subs({var1:0,var2:0})] for q in equations])
    mat=matrix(first,U,delta)
    assert sp.simplify(mat*sp.Matrix([U,delta,1])-sp.Matrix(first))==sp.zeros(3,1)
    assert sp.Poly(mat.det(),a).monic().as_expr()==sp.expand(a*(a+1)**2*(a**2-3*a+1))

    # a=1, b<1. The first and third rows already have independent columns.
    mat=sp.Matrix([[f[j].subs(a,1),xu[j]] for j in range(3)])
    assert sp.expand(mat[[0,2],:].det()-1024*(b-1)**2*(2*b*b-4*b+15))==0

    # b<1, a>=2. The x^b correction to the shear offset H equals -u/b.
    cent=face(0,2,0,0).subs({m:0,g:0})
    last=[]
    for j in range(3):
        q=V0*f[j].subs(a,2)+face(j,2,0,1).subs({m:0,g:0})
        if j==0:
            q-=cent.diff(h0)/b
        last.append(sp.expand(q.subs(h,delta+A*k)))
    mat=matrix(last,V0,delta)
    assert sp.simplify(mat*sp.Matrix([V0,delta,1])-sp.Matrix(last))==sp.zeros(3,1)
    expected=-1024*(b-1)*(b+2)*(2*b+1)*(4*b**3-30*b*b+21*b+9)/b
    assert sp.cancel(mat.det()-expected)==0

    # After u=xU, v=xV a perturbation in v is multiplied by lim(u/x).
    mat=sp.Matrix([[f[j].subs({a:1+r,b:1}),
                    V0*f[j].subs({a:1,b:1+r})+C*xu[j].subs(b,1+r)] for j in range(3)])
    common=-2048*r*(r+1)*(r+2)
    x1=-C+2*V0*(r*r+1)
    x2=-C+V0*(14*r-18)
    expected=[common*x1,common*r*x2,common*2*r*r*x2]
    for pair,expr in zip(((0,1),(0,2),(1,2)),expected):
        assert sp.expand(mat[list(pair),:].det()-expr)==0
    assert sp.expand(x1-x2-2*V0*(r-2)*(r-5))==0
    print("Both circular strains are O(1/z). The regular nonzero first-order centers have integral series.")


if __name__=="__main__":
    verify()
