"""Exact elimination of the shear from two orders of the Euclidean curl on a given axis."""
from functools import lru_cache

import sympy as sp
from flint import fmpq

from planar_axis_certificate import AlgebraicTorsionSection, names, planar_rows


@lru_cache(maxsize=1)
def raw_equilibrium_rows():
    return planar_rows(AlgebraicTorsionSection)


def transport_conditions(rows, parameter, forcing):
    """Only the lowest nonzero physical row needs an arclength derivative."""
    nonzero = [row for row in rows if not row.is_zero]
    if not nonzero:
        raise ValueError("The finite-root test needs at least one nonzero curl polynomial")
    first = nonzero[0].sqf_part().monic()
    shear = first.gens[0]
    f = first.as_expr()
    lie = sp.diff(f,parameter)+(shear**2+forcing)*sp.diff(f,shear)
    return first,[sp.Poly(lie,shear,domain=first.domain),*nonzero[1:]]


def invariant_shear_factor(rows, parameter, forcing):
    """Select all common algebraic roots transported by w'=w**2+forcing."""
    factor,conditions = transport_conditions(rows,parameter,forcing)
    for row in conditions:
        factor = factor.gcd(row)
    return factor.monic()


def curl_gram_at(rows, parameter, forcing, point):
    """Uniform real point test, including multiple roots of the lowest row."""
    nonzero = [row for row in rows if not row.is_zero]
    if not nonzero:
        raise ValueError("The point test needs a nonzero lowest curl polynomial")
    first = nonzero[0].monic()
    d = first.degree()
    if not d:
        return sp.eye(1)
    companion = sp.zeros(d)
    for j in range(d-1):
        companion[j+1,j] = 1
    for j in range(d):
        companion[j,d-1] = -first.nth(j).subs(parameter,point)
    shear = first.gens[0]
    conditions = nonzero[1:]
    current = first.as_expr()
    for _ in range(d):
        current = sp.diff(current,parameter)+(shear**2+forcing)*sp.diff(current,shear)
        conditions.append(sp.Poly(current,shear,domain=first.domain))
    gram = sp.zeros(d)
    for row in conditions:
        value = sp.zeros(d)
        for coefficient in row.all_coeffs():
            value = value*companion+coefficient.subs(parameter,point)*sp.eye(d)
        gram += value.T*value
    return gram


def rational_axis_rows(parameter, curvature, torsion, profiles):
    """Evaluate the physical polynomials exactly for rational functions of arclength.

    The low flux and current coefficients are rational constants. Missing coefficients
    are zero in this specialization. The theorem uses variable curvature ordinary arcs.
    Constant curvature and constant torsion are also supported as a control.
    """
    low_names = names[9:names.index("tau")]
    if profiles.keys()-set(low_names):
        raise ValueError("Unknown low-profile coefficient")
    low = {key:fmpq(str(profiles.get(key,0))) for key in low_names}
    value = {key:sp.Rational(str(v)) for key,v in low.items()}
    shear = sp.Symbol("w")
    z = sp.cancel(1/(4*curvature**2))
    p = sp.cancel(-sp.diff(curvature,parameter)/curvature)
    ts = [sp.sympify(torsion)]
    if p == 0 and ts[0].diff(parameter) != 0:
        raise ValueError("The varying-torsion chart requires nonconstant curvature")
    for _ in range(6):
        ts.append(sp.cancel(-ts[-1].diff(parameter)/(2*p)) if p!=0 else sp.S.Zero)
    jets = [p]
    for _ in range(5):
        jets.append(jets[-1].diff(parameter))
    values = [1/(2*curvature),2*curvature,shear,*jets,
              *[value[key] for key in low_names],*ts]
    domain = sp.QQ.frac_field(parameter)
    equations = []
    for raw in raw_equilibrium_rows():
        reduced = raw.subs(low)
        coefficients = {}
        for key,coef in reduced.to_dict().items():
            w_degree = key[2]
            term = sp.Rational(str(coef))*sp.prod(v**n for j,(v,n) in enumerate(zip(values,key))
                                                  if j!=2 and n)
            coefficients[w_degree] = coefficients.get(w_degree,0)+term
        expression = sum(sp.cancel(v)*shear**j for j,v in coefficients.items())
        equations.append(sp.Poly(expression,shear,domain=domain))
    forcing = value["A"]+2*(value["m"]-ts[0])*z+z*z
    return equations,sp.cancel(forcing)


if __name__ == "__main__":
    s,w = sp.symbols("s w")
    domain = sp.QQ.frac_field(s)
    # A nontransported root must be removed even if it is common to every initial row.
    shared = (w-s)**2*(w-s-1)
    formal = [sp.Poly(shared*f,w,domain=domain) for f in (1,w+3,s*w+1)]
    assert invariant_shear_factor(formal,s,1-s*s).as_expr() == w-s
    assert len(curl_gram_at(formal,s,1-s*s,2).nullspace()) == 2
    triple = [sp.Poly((w-s-1)**3,w,domain=domain)]*3
    assert invariant_shear_factor(triple,s,1-s*s).degree() == 0
    assert curl_gram_at(triple,s,1-s*s,2).det() != 0

    # The circular finite-pressure control is rescaled to S=1 by length factor two.
    profiles = dict(A=4,m=sp.Rational(-5,2),k1=-1,k2=-1,h30=-52,h40=1702,h12=26,h22=-9)
    circle,potential = rational_axis_rows(s,sp.Rational(1,2),0,profiles)
    assert potential == 0 and all(row.eval(0)==0 for row in circle)
    assert invariant_shear_factor(circle,s,potential).as_expr() == w
    assert curl_gram_at(circle,s,potential,1).det() == 0

    spatial,potential = rational_axis_rows(s,1/(2*s),s,profiles)
    assert spatial[0].LC() == -64/s and spatial[0].degree() == 3
    assert invariant_shear_factor(spatial,s,potential).as_expr() == 1
    assert curl_gram_at(spatial,s,potential,1).det() != 0
    print("Single-derivative shear elimination, exact circular control and a varying-torsion rejection verified.")
