"""Shear-pole equations at zero inverse curvature for any constant Frenet torsion."""
from functools import lru_cache
from math import factorial, prod

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

from planar_axis_certificate import ConstantTorsionSection, names as physical_names, normalized, planar_rows


profiles = physical_names[9:physical_names.index("tau")+1]
labels = ["v","e",*["u"+str(j) for j in range(7)],"q",*profiles]
ring = fmpq_mpoly_ctx.get(tuple(labels))
v,e,*data = ring.gens()
us,q = data[:7],data[7]
u,u1,u2 = us[:3]
A,m,k1,k2,P2,h30,h12,h03,h40,h22,h13,h04,tau = data[8:]
nil,one = ring.constant(0),ring.constant(1)
L0,L1 = 1+A*v*v,2*(m-tau)*v**4
L = L0+L1*e+e**2*v**6


def physical_polynomials(rows=None):
    out = []
    if rows is None:
        rows = planar_rows(ConstantTorsionSection)
    for terms,weight,mv,mz in zip(normalized(rows),(4,5),(2,4),(1,2)):
        equation = nil
        for shift,wp,js,pr,c in terms:
            assert not any(pr[len(profiles):])
            degree = sum((j+1)*n for j,n in enumerate(js))
            radial = weight-shift-wp-degree
            power = mv+2*(radial+mz)-wp-degree
            assert power >= 0 and radial+mz >= 0
            term = ring.constant(c)*v**power*e**(radial+mz)
            for variable,n in zip([*us[:6],*data[8:]],js+pr[:len(profiles)]):
                if n:
                    term *= variable**n
            equation += term
        out.append(equation)
    return out


def zero_and_first(first,second):
    """Full e-linear coefficient, with no truncation in v or in the unknown shear jet u."""
    at_zero = lambda f: f.subs({"e":0})
    base = at_zero(first)
    assert base.derivative(3) == 1
    j0 = -(base-u1)

    def deriv(f):
        return L0*v*f.derivative(0)+(L0*u-j0)*f.derivative(2)

    jets = [u,j0]
    for j in range(1,5):
        jets.append((j+1)*L0*jets[-1]-deriv(jets[-1]))
    substitutions = list(ring.gens())
    for j,y in enumerate(jets):
        substitutions[2+j] = y
    def on_graph(f):
        return at_zero(f).compose(*substitutions)
    assert not on_graph(second)
    j1 = -on_graph(first.derivative(1))
    corrections = [nil,j1]
    for j in range(1,5):
        y,d = jets[j],corrections[-1]
        de = deriv(d)-2*(L0+u)*d+L1*v*y.derivative(0)+(L1*u-j1)*y.derivative(2)
        corrections.append((j+1)*(L0*d+L1*y)-de)
    linear = on_graph(second.derivative(1))+sum((on_graph(second.derivative(2+j))*d
                                                for j,d in enumerate(corrections)),nil)
    assert all(key[0]>=4 for key in linear.to_dict())
    conic = linear/v**4
    assert all(key[0]+key[2]<=2 for key in conic.to_dict())
    assert conic.derivative(2).derivative(2) == -16*(m-tau)
    assert conic.derivative(2).subs({"u0":0,"v":0}) == 26*m-18*tau
    assert conic.derivative(2).derivative(0) == 3*h03
    assert conic.derivative(0).subs({"u0":0,"v":0,"h03":0}) == 6*h13
    assert j0.derivative(0).subs({"v":0}) == -12*A*h03
    return j0,j1,conic


def second_at_origin(first,second,j0):
    def cut(f):
        return ring.from_dict({k:c for k,c in f.to_dict().items() if k[0]<=4 and k[1]<=2})

    def evaluate(row,j1):
        def deriv(f):
            return cut(L*v*f.derivative(0)-2*(L+u)*e*f.derivative(1)+(L*u-j1)*f.derivative(2))
        jets = [u,j1]
        for j in range(1,5):
            jets.append(cut((j+1)*L*jets[-1]-deriv(jets[-1])))

        @lru_cache(None)
        def monomial(exponents):
            if not any(exponents):
                return one
            j = next(j for j,n in enumerate(exponents) if n)
            tail = list(exponents)
            tail[j] -= 1
            return cut(jets[j]*monomial(tuple(tail)))

        result = nil
        for key,c in cut(row).to_dict().items():
            coefficient = ring.from_dict({key[:2]+(0,)*7+key[9:]:c})
            result += cut(coefficient*monomial(key[2:8]))
        return cut(result)

    graph = j0
    for order in (1,2):
        error = evaluate(first,graph)
        assert all(key[1]>=order for key in error.to_dict())
        graph -= ring.from_dict({k:c for k,c in error.to_dict().items() if k[1]==order})
    assert not evaluate(first,graph)
    return ring.from_dict({(0,0)+k[2:]:c for k,c in evaluate(second,graph).to_dict().items()
                           if k[:2]==(4,2)})


def fourth_order_reduction(first, second):
    """Cancel the Euler consequences of F1 through order three in v."""
    def cut(poly):
        return ring.from_dict({key:c for key,c in poly.to_dict().items() if key[0]<=4})

    inverse = 1-A*v*v+(A*A-2*(m-tau)*e)*v**4
    def euler(poly):
        value = v*poly.derivative(0)-2*(1+inverse*u)*e*poly.derivative(1)
        return cut(value+sum((((j+1)*us[j]-inverse*us[j+1])*poly.derivative(2+j)
                              for j in range(6)),nil))

    df = euler(first)
    jets = (first,df,euler(df))
    low = (1-10*u/3+4*u**2/3-2*u1/3,-2+4*u/3,one/3)
    high = (5*one/3-8*u/3,-3+4*u/3,2*one/3)
    raw = cut(second-sum(((a+A*v*v*b)*row for a,b,row in zip(low,high,jets)),nil))
    assert all(key[0]==4 for key in raw.to_dict())
    return raw/v**4


def strong_pole_parameter(first, reduced):
    """Recover the joint resonance polynomial, including its constant-torsion correction."""
    exponent, endpoint = sp.symbols("r E", nonzero=True)
    constants = dict(zip(profiles,sp.symbols(" ".join(profiles))))
    jets = [-factorial(j) for j in range(6)]
    variations = [-exponent/2]
    for j in range(1,6):
        variations.append((j-exponent)*variations[-1])

    def at_endpoint(poly):
        result = 0
        for key,c in poly.to_dict().items():
            if key[0]:
                continue
            value = sp.Rational(str(c))*endpoint**key[1]
            value *= prod(a**n for a,n in zip(jets,key[2:8]) if n)
            value *= prod(a**n for a,n in zip(constants.values(),key[10:]) if n)
            result += value
        return sp.factor(result)

    def variation(poly):
        return (endpoint*at_endpoint(poly.derivative(1))+
                sum(delta*at_endpoint(poly.derivative(2+j)) for j,delta in enumerate(variations)))

    h, h4, mass = (constants[k] for k in ("h12","h04","m"))
    sub = {h:constants["A"]*(constants["k1"]-2*mass)-80*endpoint}
    assert not at_endpoint(first).subs(sub).expand()
    characteristic = 32*endpoint*exponent**2-80*endpoint*exponent-160*endpoint-exponent
    assert not sp.expand(variation(first).subs(sub)+(exponent+2)*characteristic/2)
    constraint = at_endpoint(reduced).subs(sub).expand()
    assert constraint.diff(h4) == -12*endpoint
    sub[h4] = sp.solve(constraint,h4)[0]
    residual = variation(reduced).subs(sub,simultaneous=True)
    residual = residual.subs(endpoint,sp.solve(characteristic,endpoint)[0])
    polynomial = 2*exponent**4-9*exponent**3-74*exponent**2+125*exponent+356
    twist = constants["tau"]
    numerator = (mass-twist)*polynomial-24*twist*(exponent+2)
    assert not sp.cancel(residual-exponent**2*numerator/(64*(2*exponent**2-5*exponent-10)**2))
    assert sp.Poly(polynomial,exponent).ground_roots() == {}
    lower_bound = sp.Poly(polynomial+144*(exponent+2),exponent)
    assert lower_bound.eval(0)>0 and lower_bound.count_roots(0,sp.oo)==0

    Q = 2*exponent**2-5*exponent-10
    weak = -1-5*exponent/Q
    weak_ratio = -(20*weak**2-58*weak+11)/(6*(weak-1))
    strong_ratio = polynomial/(24*(exponent+2))
    obstruction = (16*exponent**7-132*exponent**6-432*exponent**5+2591*exponent**4+
                   2570*exponent**3-10915*exponent**2-5350*exponent+10800)
    denominator = 24*(exponent+2)*Q*(4*exponent**2-5*exponent-20)
    assert not sp.cancel(weak_ratio-strong_ratio+exponent*obstruction/denominator)
    assert [int(obstruction.subs(exponent,j))%7 for j in range(7)] == [6,2,3,2,5,6,3]


def phase_curve_degree(rows):
    """Bound the polynomial degrees on the chart eta*z*(w-p)=1 for every real profile."""
    def degree(key, jet_weights):
        assert (key[0]-key[1])%2 == 0
        radial = (key[0]-key[1])//2
        return max(radial,-2*radial)+key[2]+sum(n*v for n,v in zip(key[3:9],jet_weights))

    rest = max(degree(k,(1,1,0,0,0,0)) for k in rows[0].to_dict() if not any(k[5:9]))
    vector_degree = max(5,2+rest)
    jets = [1]+[1+(j-1)*(vector_degree-1) for j in range(1,6)]
    residual_degrees = [max(degree(k,jets) for k in row.to_dict()) for row in rows[1:]]
    assert (rest,vector_degree,residual_degrees) == (4,6,[19,25])
    bound = 3
    for _ in range(3):
        bound *= max(*residual_degrees,bound+vector_degree-1)
    assert bound == 36030000


def verify():
    rows = planar_rows(ConstantTorsionSection)
    phase_curve_degree(rows)
    first,second = physical_polynomials(rows)
    pole = first.subs({"v":0,"u0":-1,"u1":-1,"u2":-2})
    assert pole == 2*h12-2*A*k1+4*A*m+160*e
    strong_pole_parameter(first,fourth_order_reduction(first,second))
    j0,j1,conic = zero_and_first(first,second)
    quadratic = second_at_origin(first,second,j0)
    sub = list(ring.gens())
    sub[0],sub[2] = nil,q
    sub[labels.index("h12")] = A*k1-2*A*m+1+q
    def at_q(f):
        return f.compose(*sub)
    assert at_q(j0) == q
    assert at_q(j1) == 40*q*(q-1)**2
    leading = at_q(conic)
    assert leading.derivative(labels.index("h04")) == -12
    sub[labels.index("h04")] = (leading+12*h04)/12
    change = quadratic+20*(u-1)**2*conic.derivative(2)
    assert at_q(change) == -8*(q-1)*((m-tau)*(20*q*q-58*q+11)+6*tau*(q-1))
    print("Constant torsion: pole laws, disjoint resonances and uniform phase-curve degree verified.")


if __name__ == "__main__":
    verify()
