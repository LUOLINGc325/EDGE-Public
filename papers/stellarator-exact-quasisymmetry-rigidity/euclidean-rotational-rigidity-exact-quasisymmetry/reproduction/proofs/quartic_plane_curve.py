"""Three physical curl equations on the bounded-degree quadratic cover of a quartic axis."""
from functools import lru_cache

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

from planar_axis_certificate import Section, finite_time_symbol, normalized, planar_rows


def check_pole_slopes():
    other = sp.Symbol("other",nonzero=True)
    bounded = sp.Integer(-16)
    alpha = -other/(other-bounded)
    beta = -bounded*alpha
    B2,C = -(bounded+other),bounded*other
    assert sp.cancel(alpha+beta/bounded) == 0
    assert sp.cancel(alpha+beta/other) == -1
    assert sp.cancel((1/beta-B2/C)/2) == 1/bounded


def conic_riccati_obstruction():
    y,a,d,k,H,l,h,A,m = sp.symbols("y a d k H l h A m")
    def residual(x,energy,numerator):
        return sp.Poly(-x**2*(energy.diff(y)*numerator+2*energy*numerator.diff(y))
                       +(2*energy*numerator*x-A*x*x-2*m*x-1-energy*numerator**2)*x.diff(y),y)

    x = a*y*y+y+d
    energy = k*(H-y*y)
    assert sp.expand(residual(x,energy,-x+l*y+h).nth(6)+a*a*k*(4*l+1)) == 0
    # At a double zero of x, move the local coordinate origin there. The relation
    # q=-a*v between the two nonconstant energy coefficients comes from x_y=0.
    u,v,L = sp.symbols("u v L")
    x = a*y*y
    square = residual(x,u+v*y-a*v*y*y,-x-y/4+L)
    assert sp.expand(square.nth(1)+2*a*(L*L*u+1)) == 0
    assert sp.expand(square.nth(2)-a*L*(u-2*L*v)) == 0
    assert sp.expand(8*square.nth(4)+a*(-48*L*a*v+12*a*u+v)) == 0
    assert sp.cancel(8*square.nth(4).subs(L,u/(2*v))+a*(v-12*a*u)) == 0


def quartic_conditions(tables, ring, f, x, numerator, profiles):
    """Use a lexicographic ring with y,p first. Return affine Riccati and curl numerators."""
    y,p = ring.gens()[:2]
    relation = y*y-f
    nil,one = ring.constant(0),ring.constant(1)
    def reduce(f):
        return f % relation

    def derivative(f_value):
        return reduce(2*y*f_value.derivative(1)+f.derivative(1)*f_value.derivative(0))

    A,m = profiles[:2]
    K = derivative(x)
    assert K and x
    H = -2*x*p
    DK = derivative(K)
    jet = [p,reduce(H*derivative(p))]
    for j in range(1,5):
        jet.append(reduce(H*(K*derivative(jet[-1])-(2*j-1)*jet[-1]*DK)))
    riccati = reduce(-2*p*x*x*derivative(numerator)
                     +(2*p*x*numerator-A*x*x-2*m*x-1-numerator*numerator)*K)

    bases = (x,K,numerator,*jet)
    @lru_cache(None)
    def monomial(exponents):
        if not any(exponents):
            return one
        j = next(k for k,n in enumerate(exponents) if n)
        tail = list(exponents)
        tail[j] -= 1
        return reduce(bases[j]*monomial(tuple(tail)))

    rows = []
    for weight,table in zip((4,5,7),tables):
        terms = []
        for shift,wp,js,pr,value in table:
            assert not any(pr[len(profiles):])
            factor = ring.constant(value)
            for v,n in zip(profiles,pr):
                if n:
                    factor *= v**n
            if not factor:
                continue
            radius = weight-shift-sum((j+1)*n for j,n in enumerate(js))
            denominator = sum((2*j-1)*n for j,n in enumerate(js) if j)
            terms.append((radius,denominator,wp,js,factor))
        M = max((a[0] for a in terms),default=0)
        N = max((a[1] for a in terms),default=0)
        M = max(0,M)
        row = nil
        for radius,denominator,wp,js,factor in terms:
            key = (M-radius,N-denominator,wp,*js)
            row += factor*monomial(key)
        rows.append((reduce(row),M,N))
    return riccati,rows


def verify():
    ring = fmpq_mpoly_ctx.get(("y","p"))
    y,p = ring.gens()
    f = p**3-p+1
    x = p*p+p+3+y
    numerator = p**3+2*p+(p+1)*y
    values = (1,-1,2,3,1,2,-1,1,3,-2,2,1)
    profiles = [ring.constant(n) for n in values]
    raw = planar_rows()
    finite_time_symbol(raw, Section)
    check_pole_slopes()
    conic_riccati_obstruction()
    tables = normalized(raw)
    riccati,rows = quartic_conditions(tables,ring,f,x,numerator,profiles)
    at = lambda value: fmpq(str(value.subs({"y":1,"p":1})))
    # Independent ordinary Taylor arithmetic on the +sqrt(f) sheet at p=1.
    h = sp.Symbol("h")
    pp = 1+h
    yy = sp.sqrt(pp**3-pp+1).series(h,0,7).removeO()
    xx = pp**2+pp+3+yy
    tt = pp**3+2*pp+(pp+1)*yy
    speed = (-2*xx*pp/xx.diff(h)).series(h,0,6).removeO()
    series = pp
    jets = []
    for j in range(6):
        jets.append(fmpq(str(series.subs(h,0))))
        differentiated = sp.expand(speed*series.diff(h))
        series = sum(differentiated.coeff(h,k)*h**k for k in range(max(0,5-j)))
    x0,t0,kk = at(x),at(numerator),at(2*y*(2*p+1)+3*p*p-1)
    w0 = t0/x0
    dw = fmpq(str((speed*(tt/xx).diff(h)).subs(h,0)))
    assert at(riccati) == kk*x0*x0*(dw-values[0]-2*values[1]/x0-1/x0**2-w0**2)
    for weight,table,(result,M,N) in zip((4,5,7),tables,rows):
        direct = fmpq(0)
        for shift,wp,js,prof,c in table:
            radius = weight-shift-wp-sum((j+1)*n for j,n in enumerate(js))
            term = c*x0**(-radius)*w0**wp
            for v,n in zip(jets,js):
                term *= v**n
            for v,n in zip(values,prof):
                term *= v**n
            direct += term
        assert at(result) == x0**M*kk**N*direct
    print("Quartic candidate excluded: physical curl symbol and both genus-zero and genus-one identities verified.")


if __name__ == "__main__":
    verify()
