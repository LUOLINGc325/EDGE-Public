"""Common profile fixed by a bounded-shear double zero and a stationary torsion pole."""
from functools import lru_cache
from math import prod
import sympy as sy
import spatial_curve_strong_zero_contact as contact

A, m, k, v, h, H, h04, h22, h40, b_s = sy.symbols('A m k v h H h04 h22 h40 B_s')
chi, R = sy.symbols('chi R')


@lru_cache(None)
def physical_centres():
    js = contact.js
    parameters = dict(A=A, k1=k+2*m, m=m, h12=h+A*k, h03=0, h13=0,
                      h30=H-A*A*k, h04=h04, h22=h22, h40=h40)
    values = [sy.Symbol(str(g)) for g in js.G]
    for name, position in zip(js.pro, js.pars):
        values[js.G.index(position)] = parameters.get(name, sy.Symbol(name))
    values[js.G.index(js.W0)] = b_s
    values[js.G.index(js.U[0])] = 0
    values[js.G.index(js.M0)] = v
    solved = {}
    for key, data in zip((H, h04, h22, h40), contact.profile_constraints()):
        row = sum(sy.Rational(str(c))*prod(x**int(j) for x,j in zip(values,e) if j)
                  for e,c in data.to_dict().items())
        row = sy.factor(sy.rem(row, b_s*b_s+A/2, b_s))
        if key == h04:
            row = sy.cancel(row/b_s)
        row = sy.factor(row.subs(solved, simultaneous=True))
        root = sy.solve(row, key)
        assert len(root) == 1 and sy.factor(row.subs(key,root[0])) == 0
        solved[key] = sy.factor(root[0])
    assert solved[H] == -A*(20*h-29)/24
    return solved


def shared_centre(c, residue):
    """Return h* and A(v_s-m), retaining the exceptional primary denominator."""
    data = physical_centres()
    hs = 3*c + 12*(4*c-1)*residue - sy.Rational(5,4)
    h12 = h+A*k
    first = (-72*A*A*h04-48*A*h12*h12+288*A*h12*R+72*A*h12+24*A*h22
             -560*A*R*R-280*A*R-35*A+24*h40)
    second = (-96*A*A*h04-64*A*h12*h12-576*A*h12*chi**2+432*A*h12*chi+32*A*h22
              -1296*A*chi**4+1944*A*chi**3-897*A*chi**2+208*A*chi-64*A+32*h40)
    row = first if c == 1 else second
    J = sy.Symbol('J')
    row = sy.factor(row.subs(data,simultaneous=True).subs({h:hs,chi:c,R:residue,v:m+J/A}))
    root = sy.factor(sy.solve(row,J)[0])
    if c == 1:
        expected = (-45952*R**2+2656*R-9)/(12*(144*R-5))
        assert sy.factor(root-expected) == 0
        assert sy.factor((-45952*R**2+2656*R-9).subs(R,sy.Rational(5,144))) == sy.Rational(4507,162)
    else:
        expected = {sy.Rational(2,3):sy.Rational(1721,348),
                    sy.Rational(7,16):sy.Rational(427855,281856)}
        assert root == expected[c]
    return hs,root
