"""Exact common-flux symbol and the constant-eigenvalue obstruction for a transverse rank-one axis."""
from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

from orthogonal_axis_certificate import Disk, physical_curl_rows


def verify_homogeneous_symbol():
    u, v = sp.symbols("u v")
    a, b, c, A, S = sp.symbols("a b c A S")
    G = sp.Matrix([[a,b],[b,c]])
    M = G.adjugate()
    J = sp.Matrix([[0,-1],[1,0]])
    L = sp.Matrix([[0,S],[-A,0]])
    connection = sp.Matrix(2,2,sp.symbols("g0:4"))
    psi, psi_s, phi = [sp.Function(f)(u,v) for f in ("psi","psi_s","phi")]
    point = sp.Matrix([u,v])
    direction = L*point

    def gradient(f):
        return sp.Matrix([f.diff(u),f.diff(v)])

    displacement = J*gradient(psi)
    derivative = displacement.jacobian((u,v))
    covector = (G*(J*gradient(psi_s)+derivative*direction+connection*displacement)
                +derivative.T*G*(connection+L)*point-G*J*gradient(phi))
    effective = psi_s+gradient(psi).dot(direction)-phi
    assert sp.expand(covector[1].diff(u)-covector[0].diff(v)
                     -sp.trace(M*sp.hessian(effective,(u,v)))) == 0
    ell, ell_s = sp.symbols("ell ell_s")
    for order in range(2,9):
        free = ell_s*u**(order+1)/(order+1)+S*ell*v*u**order
        actual = sp.trace(M*sp.hessian(free,(u,v)))
        mixed = order*(order-1)*S*M[0,0]*ell
        pure = order*M[0,0]*ell_s+2*order*S*M[0,1]*ell
        assert sp.expand(actual-mixed*u**(order-2)*v-pure*u**(order-1)) == 0


def verify_delayed_common_kernel_slot():
    # A degree-d disk polynomial is x**d times a polynomial in t=v/x.
    t, j = sp.symbols("t j")
    A, C, D, b, ell = sp.symbols("A C D b ell", nonzero=True)
    h30, h21, ell_s = sp.symbols("h30 h21 ell_s")
    m0, m1, m2, m0_s, n0, n0_s = sp.symbols("m0 m1 m2 m0_s n0 n0_s")

    def gradient(polynomial, degree):
        v_derivative = sp.diff(polynomial, t)
        return sp.Matrix([degree*polynomial-t*v_derivative, v_derivative])

    def bracket(first, first_degree, second, second_degree):
        components = [first.dot(gradient(second[i], second_degree))
                      -second.dot(gradient(first[i], first_degree)) for i in range(2)]
        return sp.Matrix(components)

    def hamiltonian(polynomial, degree):
        dx, dv = gradient(polynomial, degree)
        return sp.Matrix([dv, -dx])

    linear = hamiltonian(A/2, 2)
    quadratic = hamiltonian(h30+h21*t+D*t**2, 3)
    old = sp.Matrix([-2*b, ell+2*j*b*t])
    first = sp.Matrix([0, ell_s])+bracket(linear, 1, old, j)
    assert sp.expand(first[0]) == 0
    assert sp.expand(first[1]-ell_s+2*A*(j+1)*b) == 0
    next_x = m0+m1*t+m2*t**2
    next_v = n0-(j+1)*m0*t-j*m1*t**2/2-(j-1)*m2*t**3/3
    assert sp.expand(gradient(next_x, j+1)[0]+gradient(next_v, j+1)[1]) == 0
    rest = (sp.Matrix([m0_s, n0_s-(j+1)*m0_s*t+ell_s])
            +bracket(linear, 1, sp.Matrix([next_x, next_v]), j+1)
            +bracket(quadratic, 2, old, j))
    assert sp.Poly(rest[0], t).degree() <= 1 and sp.Poly(rest[1], t).degree() <= 2
    highest = sp.Poly(rest[1], t).nth(2)
    assert sp.expand(highest-A*j*m2-2*j*(2*j-1)*b*D) == 0
    assert sp.expand(highest.subs({A:2*C, m2:-j*b*D/C})-2*j*(j-1)*b*D) == 0
    gxx, gxv, gvv, f0, f1, f2 = sp.symbols("gxx gxv gvv f0 f1 f2")
    perturbation = rest+hamiltonian(f0+f1*t+f2*t**2, j+2)
    covector = sp.Matrix([[gxx,gxv],[gxv,gvv]])*perturbation
    curl = gradient(covector[1], j+1)[0]-gradient(covector[0], j+1)[1]
    assert sp.expand(sp.Poly(curl, t).nth(2)-(j-1)*gvv*(highest-j*f2)) == 0
    # After the two profile combinations are removed, w^x_(j+1) has
    # a constant pure-x coefficient and w^v_j=ell*x**j. Its own next
    # mixed curl is the response to varying ell in a centered disk.
    centered = {b:0, m1:0, m2:0, m0_s:0, f2:0}
    mixed = sp.Poly(curl.subs(centered), t).nth(1)
    assert sp.expand(mixed-j*(j+1)*gvv*(2*D*ell-f1)) == 0


def verify_slice_reconstruction():
    metric = sp.Matrix(3,3,lambda i,j: sp.Symbol("g"+"".join(map(str,sorted((i,j))))))
    k, l, slope = sp.symbols("k l slope")
    covector = sp.Matrix([k,l,0])
    velocity = metric*covector
    energy = covector.dot(velocity)
    c, h, minus_q = velocity
    assert sp.expand(energy.diff(k)-2*c) == 0
    assert sp.expand(energy.diff(l)-2*h) == 0
    assert sp.expand((-minus_q).diff(l)-(-minus_q).diff(k)*slope
                     +metric[1,2]-metric[0,2]*slope) == 0
    a1, a2, b, t1, t2 = sp.symbols("a1 a2 b t1 t2", nonzero=True)
    a, tau = sp.Matrix([a1,a2]), sp.Matrix([t1,t2])
    principal = (-tau*a.T).row_join(-b*tau).col_join((-b*tau.T).row_join(sp.Matrix([a.dot(tau)])))
    sym = (sp.eye(2)+2*a*a.T/b**2).row_join(a/b).col_join((a.T/b).row_join(sp.ones(1)))
    assert (sym*principal-(sym*principal).T).applyfunc(sp.expand) == sp.zeros(3)
    assert sym[:2,:2]-sym[:2,2]*sym[2,:2] == sp.eye(2)+a*a.T/b**2


def verify_ordinary_phase():
    u, y, u1, y1, u2, y2 = sp.symbols("u y u1 y1 u2 y2", nonzero=True)

    def derivative(expr):
        return u1*expr.diff(u)+y1*expr.diff(y)+u2*expr.diff(u1)+y2*expr.diff(y1)

    row = sp.Matrix([[1,-2*u,u**2+y**2]])/y
    first = row.applyfunc(derivative)
    determinant = row.col_join(first).col_join(first.applyfunc(derivative)).det()
    expected = 4*(y*(y1*u2-u1*y2)-u1*(u1**2+y1**2))/y**3
    assert sp.cancel(determinant-expected) == 0
    affine = sp.Matrix([[1+u*u,-2*u,1], [2*u*u1,-2*u1,0], [2*u1*u1,0,0]])
    assert sp.expand(affine.det()-4*u1**3) == 0


names = ("y inv S iS p p1 p2 p3 p4 p5 m k1 k2 P2 "
         "h12 h03 h40 h22 h13 h04").split()
ring = fmpq_mpoly_ctx.get(tuple(names))
y, inv, S, iS, p, p1, p2, p3, p4, p5, m, k1, k2, P2, h12, h03, h40, h22, h13, h04 = ring.gens()
one, zero = ring.constant(1),ring.constant(0)
radius_relation = (1+y*y)*inv-1
flux_relation = S*iS-1


def reduce_axis(value):
    return (value % radius_relation) % flux_relation


def arclength(value):
    dirs = ((0,p),(1,-2*y*p*inv**2),(4,p1),(5,p2),(6,p3),(7,p4),(8,p5))
    return reduce_axis(sum((value.derivative(i)*v for i,v in dirs),zero))


class Section(Disk):
    degree_limit = 4
    coefficient_zero = zero
    simplify = staticmethod(reduce_axis)

    @staticmethod
    def coefficient(value):
        return ring.constant(value) if isinstance(value,(int,fmpq)) else value

    def axis(self):
        return type(self)({key: deriv for key,val in self.items() if (deriv := arclength(val))})


def horocycle_rows():
    profiles = (zero,zero,S,m,k1,k2,P2,zero,zero,h12,h03,h40,zero,h22,h13,h04)
    connection = (one/2,-y/2,m+(S+p)/2)
    return physical_curl_rows(Section,profiles,connection,(one,y,one),inv*iS)


def exact_degree(rows):
    yy, pp, strength = sp.symbols("y p S",nonzero=True)
    profiles = sp.symbols(names[10:])

    def grouped(row,degrees):
        out = {}
        for key, val in row.to_dict().items():
            exps = key[5:10]
            if sum((j+1)*n for j,n in enumerate(exps)) not in degrees:
                continue
            coeff = (sp.Rational(str(val))*yy**key[0]/(1+yy**2)**key[1]
                     *strength**(key[2]-key[3])*pp**key[4]
                     *sp.prod(v**n for v,n in zip(profiles,key[10:])))
            out[exps] = out.get(exps,0)+coeff
        return {key:sp.factor(f) for key,f in out.items()}

    low = grouped(rows[0],{1,2})
    denominator = low[(0,1,0,0,0)]
    leading = sp.factor(-low[(2,0,0,0,0)]/denominator)
    linear = sp.factor(-low[(1,0,0,0,0)]/denominator)
    assert sp.factor(denominator+4*(pp+strength)/strength) == 0
    assert sp.factor(leading+1/(pp+strength)) == 0
    top, sub = [sp.Integer(1)], [sp.Integer(0)]
    for j in range(1,4):
        a, b = top[-1], sub[-1]
        top.append(sp.factor(a.diff(pp)+j*leading*a))
        sub.append(sp.factor(pp*a.diff(yy)+j*linear*a+b.diff(pp)+(j-1)*leading*b))
    upper = rows[1]
    assert all(sum(j*n for j,n in enumerate(key[4:10])) <= 4 for key in upper.to_dict())
    high, lower = 0, 0
    for key, coeff in grouped(upper,{3,4}).items():
        product = coeff*sp.prod(a**n for a,n in zip(top,key))
        if sum((j+1)*n for j,n in enumerate(key)) == 3:
            lower += product
        else:
            high += product
            lower += product*sum(n*b/a for n,a,b in zip(key,top,sub) if n)
    assert sp.factor(high) == sp.factor(lower) == 0


def boundary_rows(rows):
    # x=1/y, Y=x*p and Z=x*p'. Each pair stores the coefficients through x^1.
    ctx = fmpq_mpoly_ctx.get(tuple(["Y","iY","Z","S","iS",*names[10:]]))
    Y, iY, Z, s, inv_s, *profiles = ctx.gens()
    h40_disk = profiles[names[10:].index("h40")]
    unit, nil = ctx.constant(1),ctx.constant(0)

    def reduce(value):
        return (value % (Y*iY-1)) % (s*inv_s-1)

    def multiply(a,b):
        return reduce(a[0]*b[0]),reduce(a[0]*b[1]+a[1]*b[0])

    tables = []
    for row, maximum in zip(rows,(2,4,3)):
        terms = []
        for key,val in row.to_dict().items():
            shift = maximum-key[0]+2*key[1]-sum(key[4:10])
            assert shift >= 0
            if shift > 1:
                continue
            coeff = val*s**key[2]*inv_s**key[3]
            for var,power in zip(profiles,key[10:]):
                if power:
                    coeff *= var**power
            terms.append((shift,key[4:10],coeff))
        tables.append(terms)

    def evaluate(terms,jets):
        cache = {(0,)*6:(unit,nil)}

        def monomial(exps):
            if exps not in cache:
                j = next(i for i,n in enumerate(exps) if n)
                prev = list(exps)
                prev[j] -= 1
                cache[exps] = multiply(jets[j],monomial(tuple(prev)))
            return cache[exps]

        a,b = nil,nil
        for shift,key,c in terms:
            u,v = monomial(key)
            if shift:
                b += c*u
            else:
                a += c*u
                b += c*v
        return reduce(a),reduce(b)

    jets = [(Y,nil),(Z,nil),(nil,nil)]
    w0 = reduce(evaluate(tables[0],jets)[0]*s*iY/4)
    jets[2] = (w0,nil)
    w1 = reduce(evaluate(tables[0],jets)[1]*s*iY/4)
    jets[2] = (w0,w1)
    assert evaluate(tables[0],jets) == (nil,nil)

    def planar(t):
        return (Z-Y*Y)*(t.derivative(0)-iY**2*t.derivative(1))+(w0-Y*Z)*t.derivative(2)

    for _ in range(3):
        a,b = jets[-1]
        jets.append((reduce(Y*a+planar(a)),reduce(planar(b)+w1*a.derivative(2))))
    (v0,f),(u0,g) = [evaluate(e,jets) for e in tables[1:]]
    assert not v0 and not u0
    monic = Z**2+(16*Y**2+1)*Z/4+4*Y**4-Y**2/4
    assert not reduce(2*Y*f-monic)
    # Remainder in Z over the coefficient field with Y,S invertible.
    for degree in range(max(key[2] for key in g.to_dict()),1,-1):
        leading = ctx.from_dict({key[:2]+(0,)+key[3:]:value for key,value in g.to_dict().items() if key[2]==degree})
        g = reduce(g-leading*Z**(degree-2)*monic)
    target = 3*inv_s*((416*Y**4+64*Y**2+5)*Z+288*Y**6+48*Y**4-12*Y**2-32*s*h40_disk)/8
    assert not reduce(g-target)


def no_poles(lower):
    n, coeff, strength = sp.symbols("n c S",nonzero=True)
    leading = [0,0]
    ordinary, exceptional = 0,0
    # Vanishing order at a finite point is computed with y-y0 as parameter.
    alpha = sp.symbols("alpha",positive=True)
    for key,val in lower.to_dict().items():
        deriv = sum(j*b for j,b in enumerate(key[4:10]))
        growth = sum((j+1)*b for j,b in enumerate(key[4:10]))
        a = key[0]-2*key[1]-deriv
        assert a <= 0 and a+growth <= 2 and growth <= 4
        for i,edge in enumerate(((0,2),(-2,4))):
            if (a,growth) != edge:
                continue
            assert not any(key[10:])
            factor = sp.Integer(1)
            for j,power in enumerate(key[4:10]):
                factor *= sp.prod(t*n-t+1 for t in range(1,j+1))**power
            leading[i] += sp.Rational(str(val))*strength**(key[2]-key[3])*coeff**growth*factor
        # Every omitted monomial has lower order for every alpha>0, even at a pole of inv.
        assert growth <= 4 and deriv+key[1] <= 2
        if growth != 4 or deriv+key[1] != 2:
            continue
        assert not any(key[10:]) and key[0]==key[1]
        factor = sp.Rational(str(val))*strength**(key[2]-key[3])*coeff**4
        for j,power in enumerate(key[4:10]):
            factor *= sp.prod(-t*alpha-t+1 for t in range(1,j+1))**power
        if not key[1]:
            ordinary += factor
        exceptional += factor/2**key[1]
    assert sp.expand(leading[0]+(n-1)*coeff**2/strength) == 0
    assert sp.expand(leading[1]+12*n*(n-1)*coeff**4/strength) == 0
    assert sp.expand(ordinary+4*alpha*(3*alpha+1)*coeff**4/strength) == 0
    assert sp.expand(exceptional+4*alpha*(3*alpha+2)*coeff**4/strength) == 0


def circular_control(rows):
    # R0=2, I=2, P_psi=-1; the leading poloidal flux is R**2*Z**2/2.
    values = dict.fromkeys(names,0)
    values.update(inv=1,S=2,iS=fmpq(1,2),m=-1,h12=3,h22=3,h04=-4)
    assert all(not row.subs(values) for row in rows)


if __name__ == "__main__":
    verify_homogeneous_symbol()
    verify_delayed_common_kernel_slot()
    verify_slice_reconstruction()
    verify_ordinary_phase()
    equations = horocycle_rows()
    exact_degree(equations)
    boundary_rows(equations)
    no_poles(equations[0])
    circular_control(equations)
    print("Transverse and delayed curl, pole exclusions, circular control and slice symmetrizer verified.")
