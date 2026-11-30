"""Check the curl in the joint large-curvature and large-energy chart."""
from collections import defaultdict

import sympy as sp

from common_kernel_algebraic import (
    A, a0, e, f, h, lam, m, mixed_drift, monomials, p, p1, p2, t, t1, t2, w, z,
)


def leading_primitive(x, y, v, j, n):
    """The physical primitive multiplied by z/W³, with v=t/W and x=d/z."""
    ratio = (1+y*y)*v*v/x
    return (x*(j+(1-x)*v)*n-(1+x*y*v)*j*j-2*v*(4*x+1+x*y*v)*j-1
            +y*v*(2-x)-x*(4*x+10)*v*v-x*(6*x*x-37*x+1)*ratio
            +2*y*v*x*x*(x+1)**2*ratio)/x**2


def original_chart():
    x, y, v, j, n, s, g = sp.symbols("x y v j n s g")
    c03, c12 = sp.symbols("c03 c12")
    theta = 1+y*y
    omega = e*h*v*v*s*s+h*g*v*v*s/2
    bt = (1-y*j-2*y*(1+x)*v)/x
    bp = (y+j+(1+2*x-y*y)*v)/x
    field = {x: 2-2*y*v*(1+x), y: theta*(j+(1+2*x)*v)/x, v: v*(bt-omega),
             j: n-6*v-2*y*v*j+3*h*y*v*v*s*g/2+3*c03*(1+x)*v*v*s*s/(2*f)-omega*j,
             s: -s*bt, g: -2*y*v*g}

    def along(value):
        return sum(value.diff(variable)*speed for variable, speed in field.items())

    cp = along(bp)+(bt+omega)*bp
    ct = along(bt)+(bt+omega)*bt
    raw, source = mixed_drift()
    raw -= 3*(e*f*f-8*lam)*w**3-9*c03*e*w*w

    def scaled_layers(row, power):
        # z/W**power times the raw row. Convert g to x*s²/theta before cancellations.
        levels = defaultdict(list)
        for powers, coeff in monomials(row, (z,p,p1,p2,t,t1,t2,w)).items():
            zi, pi, ui, vi, ti, ut, vt, wi = powers
            if coeff.expand() == 0:
                continue
            torsion = pi+ui+vi+ti+ut+vt
            shear = ui+2*vi+ut+2*vt+wi
            assert shear <= power
            order = power-shear-torsion-2*(zi+1)
            term = coeff*v**(power-shear)*(theta/x)**(zi+1)*y**pi*bp**ui*cp**vi*bt**ut*ct**vt/h**wi
            for (ds, dg), value in sp.Poly(term, s, g).terms():
                levels[order+ds+2*dg].append(value*(x/theta)**dg)
        result = {}
        for order, terms in sorted(levels.items()):
            value = sp.factor(sp.cancel(sum(terms)))
            if value == 0:
                continue
            num, den = sp.fraction(value)
            poles = 0
            while sp.rem(den, theta, y) == 0:
                den = sp.cancel(den/theta)
                poles += 1
            assert not den.has(y) and order >= 2*poles
            # Each denominator theta can therefore be absorbed by s²/theta=g/x.
            result[order] = value
        return result

    levels = scaled_layers(raw, 3)
    shift = -3*(2*A*f+a0*e*f+4*c12)/(2*f)
    assert sorted(levels) == list(range(6))
    assert sp.cancel(levels[0]-leading_primitive(x,y,v,j,n)-shift*theta*v*v/x) == 0
    assert sp.cancel(levels[1]+m*v*n).subs(v, 0) == 0
    assert sp.cancel((levels[1]+m*v*n).diff(v).subs(v, 0)) == 0
    for order, row in levels.items():
        for (vi, ji, ni), coeff in sp.Poly(row, v,j,n).terms():
            assert vi+ji+2*ni <= 3
            if order >= 2:
                assert vi >= 2

    # At B=0 in the slow chart, retain exactly the order-epsilon and order-epsilon*g pieces.
    Z, D, P, T, J, N, B = sp.symbols("Z D P T J N B")
    change = {x:D/Z, y:P/T, v:T/B, j:J/(Z*B), n:N/(Z*B*B)}
    def at_zero(value):
        return sp.cancel(value.subs(change, simultaneous=True)*B**3/Z).subs(B, 0)

    first = at_zero(levels[1])/T
    assert sp.cancel(first-(2*m*P*J/Z**2+2*(a0-4*m)*P*(J+2*T*(D+Z))/(Z*D)-m*N/Z**2)) == 0
    # In s³/((1+y²)), only the numerator at y=±i contributes to epsilon*g.
    coeff = sp.cancel(levels[3]*theta)
    num, den = sp.fraction(coeff)
    coeff = sp.rem(num, theta, y)/den
    shear = at_zero(coeff)/(T*D)
    assert sp.cancel(shear-h*P*(2*J+(D+2*Z)*T)/(Z**2*D)) == 0

    source_levels = scaled_layers(source, 4)
    for order, source_row in source_levels.items():
        for (vi, ji, ni), coeff in sp.Poly(source_row, v,j,n).terms():
            assert vi >= 2 and vi+ji+2*ni <= 4
            if vi+ji+2*ni == 4:
                den = sp.fraction(sp.cancel(coeff))[1]
                poles = 0
                while sp.rem(den, theta, y) == 0:
                    den = sp.cancel(den/theta)
                    poles += 1
                # Only weight four survives at B=0. This includes the physical source
                # itself when checking the four linearized Taylor coefficients.
                assert order-2*poles >= 2
    return levels, source_levels


def fast_section():
    x, y, v, j, n, s, a = sp.symbols("x y v j n s a")
    for root in (sp.I, -sp.I):
        alpha = (1-y*root)/x
        def tangential(value):
            return 2*value.diff(x)+(1+y*y)*root*value.diff(y)/x-s*alpha*value.diff(s)

        def first_variation(row):
            cj, cn, cv = row
            return tuple(sp.cancel(value) for value in (
                tangential(cj), tangential(cn)+cj,
                tangential(cv)+(-6-2*y*root)*cj+a*s*cn+alpha*cv))

        row = (-2*root/x**2, root/x, (2*y-2*(4*x+1)*root)/x**2)
        first = first_variation(row)
        second = first_variation(first)
        third = first_variation(second)
        assert sp.cancel(second[2]+6*first[2]/x) == 0
        assert sp.cancel(third[2]-48*first[2]/x**2) == 0

    q = sp.I
    field = {x:2-2*q*v*(1+x), v:v*(1-q*j-2*q*v*(1+x))/x,
             j:n-6*v-2*q*v*j, n:-2*q*v*n}

    def step(value):
        expr = sp.Poly(sum(value.diff(var)*speed for var, speed in field.items())-2*q*v*value, v)
        return sum(expr.nth(i)*v**i for i in range(3))

    first = step(leading_primitive(x,q,v,j,n))
    second = step(first)
    third = step(second)
    rows = [first, sp.cancel((second+6*first/x)/v), sp.cancel((third-48*first/x**2)/v)]
    matrix = sp.Matrix(rows).jacobian([j,n,v]).subs({x:1,j:q,n:0,v:0})
    assert sp.expand(matrix.det()) == 24576*sp.I


def diagonal_rank():
    Z,D,P,V,J,N,B,delta,m1,a1,b1,u = sp.symbols("Z D P V J N B delta m1 a1 b1 u")
    d = sp.Symbol("d", nonzero=True)
    states = (Z,D,P,V,J,N,B)
    params = (delta,m1,a1,b1)
    H = D+Z
    vt = (Z*V*B-P*(J+2*H*V))/D
    field = sp.Matrix([2*P*Z, 2*Z*(B-P), (V*vt+delta*Z*(B-P))/P,
                       vt, N-6*Z*B*V-3*b1*P/2, 0, b1*V/(2*Z)])
    primitive = (-D*(J+(Z-D)*V)*N+(Z*B+P*D)*J*J+2*Z*V*(B*(4*D+Z)+P*D)*J
                 -Z**3*B**3+P*Z*Z*(2*Z-D)*B*B+Z*D*(4*D+10*Z)*V*V*B
                 -delta*Z*D*(6*D*D-37*D*Z+Z*Z)*B+2*delta*P*D*D*H*H)/(Z*Z*D*D)
    primitive += (2*m1*P*J/Z**2+2*(a1-4*m1)*P*(J+2*V*H)/(Z*D)-m1*N/Z**2
                  +b1*P*(2*J+(D+2*Z)*V)/(Z**2*D))
    orbit_z = 1+2*u-u*u/d
    orbit = dict(zip(states, (orbit_z,d-2*u+u*u/d,(1-u/d)/orbit_z,
                              (1-u/d)/orbit_z,u/d-1,1/d,0)))
    orbit.update(dict.fromkeys(params, 0))
    assert sp.cancel(primitive.subs(orbit)) == 0

    def coefficients(matrix):
        entries = []
        for expr in matrix:
            num, den = sp.fraction(sp.cancel(expr.subs(orbit)))
            numerator, denominator = sp.Poly(num,u), sp.Poly(den,u)
            series = []
            for k in range(5):
                lower = sum(denominator.nth(i)*series[k-i] for i in range(1,k+1))
                series.append(sp.cancel((numerator.nth(k)-lower)/denominator.nth(0)))
            entries.append(series)
        return [sp.Matrix(matrix.rows,matrix.cols,[row[k] for row in entries]) for k in range(5)]

    jac = coefficients(field.jacobian(states))
    forcing = coefficients(sp.zeros(7,3).row_join(field.jacobian(params)))
    mg = coefficients(sp.Matrix([primitive]).jacobian(states))
    mp = coefficients(sp.zeros(1,3).row_join(sp.Matrix([primitive]).jacobian(params)))
    initial = sp.zeros(7,7)
    initial[4,0] = initial[5,1] = initial[6,2] = 1
    initial[2,3] = d/2
    sensitivity = [initial]
    rows = []
    for i in range(4):
        rhs = forcing[i]+sum((jac[k]*sensitivity[i-k] for k in range(i+1)),sp.zeros(7,7))
        sensitivity.append((rhs/(i+1)).applyfunc(sp.factor))
        rows.append(mp[i+1]+sum((mg[k]*sensitivity[i+1-k] for k in range(i+2)),sp.zeros(1,7)))
    matrix = sp.Matrix.vstack(*rows).applyfunc(sp.factor)
    det = sp.factor(matrix[:,:4].det(method="domain-ge"))
    assert sp.cancel(det-2*(332*d**3+572*d*d+157*d-14)/(3*d**13)) == 0
    assert det.subs(d,1) == 698 and det.subs(d,-1) == -46
    for column in range(4,7):
        assert matrix[:,:3].row_join(matrix[:,column]).det(method="domain-ge") == 0


def leading_identities():
    # At the equal-shear pole the six terms of the mixed numerator have a nonzero sum.
    q = sp.Symbol("q", nonzero=True)
    tau = sp.Symbol("tau", positive=True)
    Z,d,T,J,N = tau,tau*tau,1/(2*q*tau),tau/q,4/q
    numerator = (d*(J+(Z-d)*T)*N-(Z+q*T*d)*J**2-2*Z*T*(4*d+Z+q*T*d)*J-Z**3
                 +q*T*Z**2*(2*Z-d)-Z*d*(4*d+10*Z)*T**2)
    assert sp.expand(numerator.subs(q,sp.I)).coeff(tau,3) == 3


if __name__ == "__main__":
    original_chart()
    fast_section()
    diagonal_rank()
    leading_identities()
    print("PASS  original curl, both scales, 24576i, full determinant at general energy ratio and both endpoint values")
