"""Determine the common strain at all additional double zeros and bound their number per sign."""
from math import prod
import sympy as s
import spatial_curve_strong_zero_contact as cc
import spatial_curve_strong_zero_finiteness as finite
import spatial_curve_strong_zero_high_shape as high
import spatial_curve_finite0_strongM_indices as fixed


def common_v():
    A, m, delta, v, h, H, h04, h22, h40, bs = s.symbols('A m delta v h H h04 h22 h40 bs')
    q, r = s.symbols('chi R')
    names = {'A': A, 'k1': delta+2*m, 'm': m, 'h12': h+A*delta, 'h03': 0, 'h13': 0,
             'h30': H-A**2*delta, 'h04': h04, 'h22': h22, 'h40': h40}
    mod = cc.js
    values = [s.Symbol(str(z)) for z in mod.G]
    for name, z in zip(mod.pro, mod.pars):
        values[mod.G.index(z)] = names.get(name, s.Symbol(name))
    values[mod.G.index(mod.W0)] = bs
    values[mod.G.index(mod.U[0])] = 0
    values[mod.G.index(mod.M0)] = v
    sol = {}
    for label, datum in zip([H, h04, h22, h40], cc.profile_constraints()):
        x = sum(s.Rational(str(c))*prod(a**int(j) for a,j in zip(values,e) if j)
                for e,c in datum.to_dict().items())
        x = s.rem(x, bs**2 + A/2, bs)
        if label == h04:
            x = s.cancel(x/bs)
        x = s.factor(x.subs(sol, simultaneous=True))
        assert x.diff(label) != 0 and set(x.diff(label).free_symbols) <= {A}
        sol[label] = s.factor(-x.subs(label, 0)/x.diff(label))
    # The angular zeroth equation of the same fixed center fixes h.
    hvalue=3*q-s.Rational(5,4)+12*(4*q-1)*r
    fixedrow = fixed.eval0(fixed.rows[2]).subs({fixed.pr[7]:0, fixed.pr[10]:0})
    fixedrow = s.factor(fixedrow.subs({fixed.pr[6]:h+A*delta, fixed.pr[8]:h40,
                                      fixed.pr[9]:h22, fixed.pr[11]:h04}))
    def condition(chi, norm):
        n = fixed.a
        p = s.factor(fixedrow.subs(fixed.u,chi).subs(sol, simultaneous=True).subs(h,hvalue)
                     .subs(q,chi))
        num, den = s.fraction(p)
        val=s.factor(s.rem(num,n**2-r,n)/s.rem(den,n**2-r,n))
        val=s.factor(val.subs(fixed.b**2,-A).subs(r,norm))
        assert val.is_polynomial(v) and val.diff(v,2)==0
        return s.factor(val)
    first = condition(1,r)
    multiplier = s.factor(first.diff(v))
    extra = {s.Rational(5,144)}
    assert set(s.solve(multiplier,r)) - {0} == extra
    assert s.factor(first.subs(r,s.Rational(5,144))) != 0
    for chi, norm, difference in [(s.Rational(2,3),-s.Rational(1,4),s.Rational(1721,348)),
                                  (s.Rational(7,16),s.Rational(1,128),s.Rational(427855,281856))]:
        p=condition(chi,norm)
        assert p.diff(v) != 0
        assert s.factor(p.subs(v,m+difference/A))==0
    print('All additional double zeros have one common v; R=5/144 is incompatible.',flush=True)


def count():
    # Each colliding affine jet pair has y,t as its only remaining unknowns after S3.
    rows = dict(zip(range(3,9), high.shape(8)))
    js = cc.js
    xx, yy, tt = js.U[1], js.V[1], js.V[2]
    assert rows[3].derivative(js.G.index(xx)) == 128*(5*js.W0-3*js.U[0])
    assert rows[4].derivative(js.G.index(yy)) == 384*(5*js.pars[1]-js.pars[2]-js.M0)
    weight = (0,0,1,1)
    sq7 = finite.extract(rows[7],weight)[1]
    sq8 = finite.extract(rows[8],weight)[1]
    D,_,_,H = map(js.tr,cc.profile_constraints())
    b,u,v,y,t,c,A,m,k=finite.b,finite.u,finite.v,finite.y,finite.z,finite.c,finite.A,finite.m,finite.k
    def clean(poly):
        p=s.expand(poly);p=s.expand(p-p.coeff(finite.h40)*H/3072)
        p=s.expand(p-p.coeff(finite.h30)*D/24)
        return s.factor(s.rem(p,c*c+s.Rational(1,16),c))
    assert clean(sq7-384*y*(t-(48*b+96*u)*c*y))==0
    assert s.factor(sq8.coeff(t,2)-1344)==0
    curve = sq8.subs({y:1,t:48*b*c,v:5*m-k,u:0}, simultaneous=True)
    obstruction=s.factor(clean(curve).subs(u,0).subs(b*b,-A/2))
    assert s.factor(obstruction+s.Rational(128,5)*s.Rational(1445,2)*A)==0
    print('S7,S8 have no common point at infinity when S4 drops; at most four branches per sign.',flush=True)


if __name__=='__main__':
    common_v()
    count()
