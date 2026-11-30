"""Necessary profile constraints at complex zero curvature of a closed equilibrium axis."""
from collections import defaultdict
from functools import lru_cache

from flint import fmpq

from planar_axis_certificate import AlgebraicTorsionSection, finite_time_symbol, names, normalized, planar_rows
from planar_orbit_certificate import OrbitExpansion, ordinary_poles_and_zero_bounds


def regular_torsion_expansion(tables):
    """Insert the general Taylor series in sqrt(x) through degree ten."""
    coefficients = 11
    cutoff = 12
    offset = names[9:].index("tau")
    assert all(shift or not any(prof[offset:]) for terms in tables for shift,_,_,prof,_ in terms)
    assert all(wp+sum((j+1)*n for j,n in enumerate(jets))<=4
               for _,wp,jets,_,_ in tables[0])

    @lru_cache(None)
    def coefficient_monomials(powers):
        if not any(powers):
            return {(0,(0,)*coefficients):1}
        j = next(j for j,n in enumerate(powers) if n)
        rest = list(powers)
        rest[j] -= 1
        result = defaultdict(int)
        for (shift,indices),multiplier in coefficient_monomials(tuple(rest)).items():
            for k in range(coefficients):
                if (j and not k) or shift+k>cutoff:
                    continue
                key = list(indices)
                key[k] += 1
                result[shift+k,tuple(key)] += multiplier*fmpq(k,2)**j
        return result

    expanded = []
    for row in tables:
        accumulator = defaultdict(lambda:fmpq(0))
        for shift,wp,jets,prof,c in row:
            for (increment,indices),n in coefficient_monomials(prof[offset:]).items():
                if 2*shift+increment <= cutoff:
                    key = 2*shift+increment,wp,jets,prof[:offset]+indices
                    accumulator[key] += c*n
        expanded.append([(*key,c) for key,c in accumulator.items() if c])
    extras = tuple("tau"+str(k) for k in range(7,coefficients))
    orbit = OrbitExpansion(expanded,constant_torsion=True,root_order=2,extra_profiles=extras)
    orbit.torsion_tail = tuple(orbit.ring.gens()[orbit.ring.names().index("tau"+str(k))]
                               for k in range(1,coefficients))
    return orbit


def profile_conditions(expansion):
    """Return the three profile equations on the branch x*w -> +i."""
    o = expansion
    base = o.ring.names().index("Y0")
    b,b1 = o.ys[:2]
    ii,m,A,t = o.i,o.m,o.A,o.twist
    tau_base = o.ring.names().index("tau")
    tau_jets = o.ring.gens()[tau_base:tau_base+7]
    k1,k2,P2,h12,h03,h30,h13,h22,h04 = [
        o.ring.gens()[o.ring.names().index(k)]
        for k in ("k1","k2","P2","h12","h03","h30","h13","h22","h04")
    ]

    def euler(f):
        return sum((y*f.derivative(start+j) for start,jets in ((base,o.ys),(tau_base,tau_jets))
                    for j,y in enumerate(jets[1:])),o.zero)

    boundary = {str(v):0 for v in (*o.ys[1:],*tau_jets[1:])}
    def constant(f):
        return f.subs(boundary) % o.relation

    rows = o.evaluate((0,1,2),6,{1:b+ii*(m-t)},1,o.one,
                      lambda f,k:k*f+euler(f))
    for row,order in zip(rows,(3,4,5)):
        assert not any(row[:order])
    F,F1 = rows[0][3:5]
    F0 = constant(F)
    assert F0.derivative(base).derivative(base).derivative(base) == 48*ii
    assert F0.derivative(o.ring.names().index("h12")) == -8
    V_coeff = ((10*ii*b-3*k1+22*(m-t))/3,-32*ii*b/3)
    U_coeff = ((16*A+20*b*b+32*b*b1+64*ii*b*m-88*ii*b*t+18*ii*h03+12*t*t)/3
               +16*ii*b*tau_jets[1],
               (48*b*b-80*b*b1-64*ii*b*m+112*ii*b*t)/3,-80*b*b/3)
    eqs = [F0]
    fifth = rows[1][5]-V_coeff[0]*F1-V_coeff[1]*(F1+euler(F1))
    power = o.gap
    directions = list(o.ring.gens())
    for j in range(len(o.ys)):
        directions[base+j] = (-power)**j
    def principal(f,degree):
        terms = {}
        for k,c in f.to_dict().items():
            weight = sum(k[base:base+len(o.ys)])
            assert weight <= degree
            if weight == degree:
                terms[k] = c
        return o.ring.from_dict(terms).compose(*directions) % o.relation
    assert principal(F,3) == 8*ii*(2*power-1)*(12*power-1)
    assert principal(fifth,5) == 8*ii*(2*power-1)*(2880*power**3-288*power**2-38*power-11)/3
    for j,coeff in enumerate((V_coeff,U_coeff),1):
        order = (4,5)[j-1]
        leading = rows[j][order]
        derivative = F
        for c in coeff:
            leading -= c*derivative
            derivative = euler(derivative)
        assert not leading % o.relation
        # E(x f)=x(f+E f), and all positive Euler jets vanish at the constant limit.
        eqs.append(constant(rows[j][order+1]-sum(coeff,o.zero)*F1))
    for eq in eqs:
        assert not eq.derivative(o.ring.names().index("h40"))
    # These bounds permit eliminating even an unknown complex value of limiting torsion.
    sub = list(o.ring.gens())
    sub[o.ring.names().index("h12")] = (F0+8*h12)/8
    for eq,degree in zip(eqs,(3,5,6)):
        reduced = eq.compose(*sub) % o.relation
        assert all(k[base]+k[tau_base]<=degree for k in reduced.to_dict())
    assert all(k[base]+k[tau_base]<=3 for k in F0.to_dict())
    expected_cubic = (8*ii*b**3+(24*t-8*m)*b*b+(8*ii*A+24*h03+16*ii*m*t-24*ii*t*t)*b
                      +8*A*(k1-m+t)+24*ii*h03*(m-t)-8*h12+8*(m-t)*t*t+15)
    assert not (F0-expected_cubic) % o.relation
    expected = [
        (o.zero,o.zero,o.zero,o.zero,o.zero,o.zero),
        (-o.one/2,-o.one/2,6*ii,o.zero,-36*o.one,24*(m-t-ii*b)),
        (o.zero,o.zero,12*(b+ii*(m-t)),-8*o.one,24*(ii*b+k1-m+t),o.zero)
    ]
    for eq,coefs in zip(eqs,expected):
        for variable,c in zip((P2,k2,h13,h22,h30,h04),coefs):
            assert not (eq.derivative(o.ring.names().index(str(variable)))-c) % o.relation
    return eqs


def verify():
    raw = planar_rows(AlgebraicTorsionSection)
    finite_time_symbol(raw, AlgebraicTorsionSection)
    tables = normalized(raw)
    ordinary_poles_and_zero_bounds(tables)
    profile_conditions(OrbitExpansion(tables,constant_torsion=True))
    orbit = regular_torsion_expansion(tables)
    orbit.check_branch(6,3,9)
    orbit.check_branch(6,3,15,exceptional=True)
    print("Torsion regular in curvature: both pole branches excluded and the three profile equations verified.")


if __name__ == "__main__":
    verify()
