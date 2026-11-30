"""Exact Frenet drifts for rank-one magnetic axes with a common transverse kernel."""
from flint import fmpq, fmpq_mpoly_ctx


names = ('r', 'ir', 'p', 't', 's', 'L', 'L1', 'L2', 'L3', 'L4', 'L5',
         'm', 'e', 'a0', 'c20', 'p2', 'c30', 'c21', 'c12', 'c03', 'lam', 'ell')
ring = fmpq_mpoly_ctx.get(names)
r, ir, p, t, tilt, speed, *tail = ring.gens()
l1, l2, l3, l4, l5, m, e, a0, c20, p2, c30, c21, c12, c03, lam, ell = tail
one, zero = ring.constant(1), ring.constant(0)
radius_relation = r*ir-1
z, tau = ir*ir/4, m+t
H = z+p*p+t*t
C = 2*m
directions = [-p*r, p*ir, -z+t*speed, -p*speed, -e-2*r*r*t,
              l1, l2, l3, l4, l5]


def reduce(value):
    return value % radius_relation


def differentiate(value, ell_derivative=zero):
    result = sum((value.derivative(i)*direction for i, direction in enumerate(directions)), zero)
    return reduce(result + value.derivative(len(names)-1)*ell_derivative)


class Disk(dict):
    """A transverse polynomial through degree three, with exact meridional coefficients."""
    degree_limit = 3
    coefficient_zero = zero
    simplify = staticmethod(reduce)

    @staticmethod
    def coefficient(value):
        return ring.constant(value) if isinstance(value, (int, fmpq)) else value

    @classmethod
    def constant(cls, value):
        if isinstance(value,cls):
            return value
        value = cls.coefficient(value)
        return cls({(0,0): value}) if value else cls()

    def __add__(self, other):
        result = type(self)(self)
        for key, value in self.constant(other).items():
            total = result.get(key, self.coefficient_zero) + value
            if total:
                result[key] = total
            else:
                result.pop(key, None)
        return result

    __radd__ = __add__

    def __neg__(self):
        return type(self)({key: -value for key, value in self.items()})

    def __sub__(self, other):
        return self + (-self.constant(other))

    def __rsub__(self, other):
        return self.constant(other) + (-self)

    def __mul__(self, other):
        result = {}
        for (i,j), a in self.items():
            for (k,l), b in self.constant(other).items():
                if i+j+k+l <= self.degree_limit:
                    key = i+k, j+l
                    result[key] = result.get(key, self.coefficient_zero) + a*b
        return type(self)({key: value for key, item in result.items() if (value := self.simplify(item))})

    __rmul__ = __mul__

    def homogeneous(self, n):
        return type(self)({key: value for key, value in self.items() if sum(key)==n})

    def partial(self, coordinate):
        return type(self)({(i-(coordinate==0), j-(coordinate==1)): value*(i,j)[coordinate]
                           for (i,j), value in self.items() if (i,j)[coordinate]})

    def primitive(self, coordinate):
        return type(self)({(i+(coordinate==0), j+(coordinate==1)): value/(1+(i,j)[coordinate])
                           for (i,j), value in self.items()})

    def along_axis(self, ell_derivative):
        return Disk({key: deriv for key, value in self.items()
                     if (deriv := differentiate(value, ell_derivative))})


def scalar(value):
    return Disk.constant(value)


u, v = Disk({(1,0):one}), Disk({(0,1):one})


def dot(a, b):
    return sum((x*y for x,y in zip(a,b)), type(a[0])())


def cross(a, b):
    return tuple(a[(i+1)%3]*b[(i+2)%3] - a[(i+2)%3]*b[(i+1)%3] for i in range(3))


def partial(field, coordinate):
    return tuple(x.partial(coordinate) for x in field)


def raw_drift_rows(u,v,longitudinal,action,target,*,radius,curvature,torsion,shear,
                   nilpotent,kernel_quartic,free_quadratic):
    """Recover the two curl rows from the covector and determinant of the embedding."""
    beta_v = target.primitive(0)
    ell_derivative = u.coefficient_zero
    F = (type(u)(), u*radius, (u*shear+v)*curvature)

    def axis_tangent():
        longitudinal_component, normal, binormal = F
        return (1+longitudinal_component.along_axis(ell_derivative)-normal*curvature,
                normal.along_axis(ell_derivative)+longitudinal_component*curvature-binormal*torsion,
                binormal.along_axis(ell_derivative)+normal*torsion)

    def field():
        fs = axis_tangent()
        return tuple(longitudinal*x + 4*kernel_quartic*(v*v*v)*y + nilpotent*u*z1
                     for x,y,z1 in zip(fs, partial(F,0), partial(F,1))), fs

    def curl_error(order):
        B, _ = field()
        return (dot(partial(B,0),partial(F,1))-dot(partial(B,1),partial(F,0))-target).homogeneous(order-1)

    for order in (2,3):
        B,_ = field()
        radial = tuple(u*x+v*y for x,y in zip(partial(F,0), partial(F,1)))
        tangent = (v*beta_v-dot(B,radial)).homogeneous(order)*fmpq(1,order)
        F = F[0]+tangent, F[1], F[2]
        B,fs = field()
        first = (dot(B,fs)-action).homogeneous(order)*fmpq(1,2)
        F = F[0], F[1]+first*radius, F[2]+first*(shear*curvature)
        jac = dot(axis_tangent(),cross(partial(F,0),partial(F,1)))
        F = F[0], F[1], F[2]-jac.homogeneous(order-1).primitive(1)*curvature
        error = curl_error(order)
        if order==2:
            lower = error
            ell_derivative = u.simplify(-radius*radius*lower.get((1,0),u.coefficient_zero)/2)
            F = F[0], F[1], F[2]+(u*u)*(curvature*free_quadratic)
            assert curl_error(2) == type(u)({k:a for k,a in lower.items() if k!=(1,0)})
    return lower,error


def verify_two_drifts():
    cubic = c30*(u*u*u)+c21*(u*u*v)+c12*(u*v*v)+c03*(v*v*v)
    longitudinal = 1+2*u+c20*(u*u)+cubic
    potential = -e*(u*u)*fmpq(1,2)
    action = 1+a0*potential
    target = C+(longitudinal-1)*a0+potential*p2
    lower,error = raw_drift_rows(u,v,longitudinal,action,target,radius=r,curvature=ir,
                                 torsion=tau,shear=tilt,nilpotent=e,kernel_quartic=lam,
                                 free_quadratic=ell)
    assert reduce(r*r*lower.get((1,0),zero).derivative(names.index('c20'))) == -3*e
    assert not lower.get((0,1),zero)
    assert reduce(r*r*error.get((2,0),zero).derivative(names.index('c30'))) == -6*e

    J = (p*p+t*t)*speed-2*H*t
    ell_f = -(differentiate(t)+2*p*tau)
    h1 = differentiate(p)+p*p-tau*tau
    g = 1+r*r*(-differentiate(p)+p*p+3*tau*tau-4*m*tau)
    xi = 2*a0-2*C
    drift = reduce(2*p*(p+differentiate(g)-2*t*ell_f*r*r)
                   +2*t*(C-xi/2+differentiate(ell_f*r*r)-2*t*h1*r*r)+2*z*g)
    w = -tilt
    q1,q2,q3 = e*c21/2,e*c12/2,e*c03/2
    Q1 = q1+2*q2*w+3*q3*w*w+4*lam*w**3
    Q2 = 2*q2+6*q3*w+12*lam*w*w
    Q3 = 6*q3+24*lam*w
    expected_vv = reduce(4*(differentiate(differentiate(J))-z*Q2-3*lam*r*r))
    expected_uv = reduce(2*tilt*expected_vv+4*(differentiate(drift)
                         -4*r*r*t*differentiate(J)-6*z*Q1-r*r*Q3/4))
    assert reduce(error.get((0,2),zero)-expected_vv) == zero
    assert reduce(error.get((1,1),zero)-expected_uv) == zero
    denominator = 2*z*(p*p+t*t)
    independent = (J**2+2*(z*t-(p*p+t*t)*m)*J
                   +denominator*((4*m-xi)*t+7*H/2-3*m*m/2)
                   +2*(p*p+t*t)*(H*m*m-H**2))
    assert reduce(denominator*drift-independent) == zero
    print("Both complete rank-one Frenet drifts and the rational first-order reduction are polynomial identities.")


def variable_curvature_rows():
    """Generate the original curl slots and the common-kernel mixed drift for arbitrary profiles."""
    labels = "r ir p p1 p2 p3 p4 p5 t t1 t2 t3 t4 t5 w e f m a0 A kp c30 c21 c12 c03 lam ell".split()
    coeffs = fmpq_mpoly_ctx.get(tuple(labels))
    (r,ir,p,p1,p2,p3,p4,p5,t,t1,t2,t3,t4,t5,w,e,f,m,a0,A,kp,
     c30,c21,c12,c03,lam,ell) = coeffs.gens()
    unit,zero = coeffs.constant(1),coeffs.constant(0)
    directions = (-p*r,p*ir,p1,p2,p3,p4,p5,zero,t1,t2,t3,t4,t5,zero,e+2*r*r*t)
    radius_relation = r*ir-1
    ell_index = labels.index("ell")

    def reduce(expr):
        return expr % radius_relation

    def deriv(expr,ell_prime=zero):
        return reduce(sum((expr.derivative(i)*d for i,d in enumerate(directions)),
                          expr.derivative(ell_index)*ell_prime))

    class VariableCurvatureDisk(Disk):
        coefficient_zero = zero
        simplify = staticmethod(reduce)
        coefficient = staticmethod(lambda x: coeffs.constant(x) if isinstance(x,(int,fmpq)) else x)

        def along_axis(self,ell_prime):
            return type(self)({key:d for key,expr in self.items() if (d:=deriv(expr,ell_prime))})

    u,v = VariableCurvatureDisk({(1,0):unit}),VariableCurvatureDisk({(0,1):unit})
    cubic = c30*(u*u*u)+c21*(u*u*v)+c12*(u*v*v)+c03*(v*v*v)
    longitudinal = 1+2*u+A*(u*u)+f*(v*v)+cubic
    phi = -e*(u*u)*fmpq(1,2)
    lower,higher = raw_drift_rows(u,v,longitudinal,1+a0*phi,2*m+a0*(longitudinal-1)+kp*phi,
                                  radius=r,curvature=ir,torsion=m+t,shear=-w,
                                  nilpotent=e,kernel_quartic=lam,free_quadratic=ell)
    z = ir*ir/4
    H = p*p+t*t+z
    constraint = reduce(deriv(H)-2*e*f*z*w)
    G = reduce(r*r*(higher[(1,1)]+2*w*higher[(0,2)])-6*e*f*ell+3*e*c21
               +16*r**4*deriv(deriv(constraint))/3)
    psi = reduce(-r*r*lower[(1,0)]/2)
    return labels, coeffs, reduce, deriv, lower, higher, G, psi


def verify_variable_energy():
    import sympy as sym

    labels, coeffs, reduce, deriv, lower, higher, G, psi = variable_curvature_rows()
    (r,ir,p,p1,p2,p3,p4,p5,t,t1,t2,t3,t4,t5,w,e,f,m,a0,A,kp,
     c30,c21,c12,c03,lam,ell) = coeffs.gens()
    z = ir*ir/4
    H = p*p+t*t+z
    constraint = reduce(deriv(H)-2*e*f*z*w)
    assert reduce(lower[(0,1)]-4*constraint)==0
    J = t*p1-p*t1-(2*H-z)*t
    corrected_derivative = deriv(J)+3*e*f*(w*ir*ir*t-p)/2
    alpha = e*c12/4-e*f*(fmpq(25,16)-e*m/2-e*a0/16-A/8)
    right = (3*(lam-e*f*f/8)*(r*r+ir*ir*w*w)+alpha*ir*ir
             +3*e*c03*ir*ir*w/4+e*e*f*ir*ir*t/2+e*f*(H-m*m)/4)
    # The unreduced residual also contains these exact prolongations of the lower equation.
    prolongation = ir*ir*w*deriv(deriv(constraint))/6+(ir*ir*e/2-2*m)*deriv(constraint)
    assert reduce(higher[(0,2)]/4-deriv(corrected_derivative)+right-prolongation)==0
    print("variable-curvature third curl drift verified for all meridional jets and profiles")

    def partial(expr,label):
        return expr.derivative(labels.index(label))
    assert all(not partial(G,label) for label in ("ell","c21","p3","t3","p4","t4"))
    for label in ("p2","t2"):
        for other in ("p2","t2"):
            assert not partial(partial(G,label),other)
            assert not partial(partial(psi,label),other)
    d = p*p+t*t
    numerator = reduce(t*partial(G,"p2")-p*partial(G,"t2"))
    assert reduce(numerator-16*r**4*(J+z*t-(t+m)*d))==0
    assert reduce(t*partial(numerator,"p1")-p*partial(numerator,"t1")-16*r**4*d)==0
    weights = {labels.index(key):value for key,value in (("p1",1),("t1",1),("p2",2),("t2",2))}
    def weight(power):
        return sum(power[i]*value for i,value in weights.items())
    high_terms = coeffs.from_dict({power:c for power,c in G.to_dict().items() if weight(power)>=3})
    assert high_terms==16*r**4*(p1*p2+t1*t2)
    assert max(weight(power) for power in psi.to_dict())<=2
    print("mixed curl elimination and the positive quadratic coefficient of J prime verified")

    symbols = sym.symbols(labels)
    symbolic = dict(zip(labels,symbols))
    t,t1,t2,t3,w,e,f,m,a0,A,c12,c03,lam = (
        symbolic[key] for key in "t t1 t2 t3 w e f m a0 A c12 c03 lam".split())
    constant_axis = {symbolic[key]:0 for key in ("p","p1","p2","p3","p4","p5")}
    constant_axis.update({symbolic["r"]:1,symbolic["ir"]:1})
    invariant = sym.symbols("invariant")
    drift = sum(sym.Rational(str(c))*sym.prod(x**n for x,n in zip(symbols,powers))
                for powers,c in higher[(0,2)].to_dict().items()).subs(constant_axis)
    speed_squared = invariant/t**2+e**2*f/4+e*f*t/3
    drift = drift.subs({w:4*t*t1/(e*f),t2:speed_squared.diff(t)/2,
                        t3:t1*speed_squared.diff(t,2)/2}).expand()
    drift = sym.Poly(drift,t1).rem(sym.Poly(t1**2-speed_squared,t1)).as_expr()
    constant = (-A*e*f/2+24*invariant/e-192*invariant*lam/(e**2*f**2)
                -a0*e**2*f/4-c12*e-2*e**2*f*m+3*e*f**2/2+e*f*m**2+35*e*f/6-12*lam)
    expected = (invariant/t**3+constant-2*e**2*f*t+(5*e*f-48*lam/f)*t**2
                +(8*f-64*lam/(e*f))*t**3-12*c03*t*t1/f)
    assert sym.expand(drift-expected)==0
    print("constant-curvature drift with arbitrary profiles and arbitrary first integral verified")


def verify_gram_semicircle():
    import sympy as sym

    b,Y,R,a,f,mu,c = sym.symbols("b Y R a f mu c", nonzero=True)
    e = a*R
    sine,cosine = (b-1/b)/2,(b+1/b)/2
    w,kappa2 = R*(mu+sine/cosine),cosine/R
    p,t = Y*sine/(2*cosine),(Y/cosine-a*cosine)/2
    H = p*p+t*t+kappa2/4
    U = a*a*sine*sine+cosine/R
    F = 2*e*f*(mu*cosine+sine)
    u_slope = b*U.diff(b)
    acceleration = (F-u_slope*Y)/(2*(Y-a))
    def along_axis(expr):
        return b*Y*expr.diff(b)+acceleration*expr.diff(Y)
    assert sym.cancel((w-R*mu)**2+1/kappa2**2-R**2)==0
    assert sym.cancel(along_axis(kappa2)-2*p*kappa2)==0
    assert sym.cancel(along_axis(w)-e-2*t/kappa2)==0
    assert sym.cancel(4*H-(Y-a)**2-U)==0
    assert sym.cancel(4*along_axis(H)-F)==0
    assert sym.cancel(t*p.diff(Y)-p*t.diff(Y)+a*sine/4)==0
    assert sym.simplify(sym.limit(F/b,b,sym.oo)-e*f*(mu+1))==0
    assert sym.simplify(sym.limit(u_slope/b**2,b,sym.oo)-a*a/2)==0
    slow_force = (e*e*f*kappa2*t/2+e*f*H/4).subs(Y,c/b)
    assert sym.simplify(sym.limit(slow_force/b**2,b,sym.oo)+3*e**3*f/(64*R**2))==0
    print("Gram semicircle equations and the nonzero slow-branch force coefficient verified")


def verify_constant_torsion():
    import sympy as sym

    z, p, v, t, h, e, m, offset, pressure, lam = sym.symbols(
        "z p v t h e m offset pressure lam", nonzero=True)
    d_z, d_p = 2*p*z, v/p
    d_v = (2*p-z/p)*v+h*(t/2+e*z)

    def along(expression):
        return d_z*expression.diff(z)+d_p*expression.diff(p)+d_v*expression.diff(v)

    energy = p**2+t**2+z
    w = (v+p*z)/(h*z)
    assert sym.cancel(along(energy)-2*h*z*w) == 0
    assert sym.cancel(along(w)-e-t/(2*z)) == 0
    rotation = t*(v/p-2*energy+z)
    drift = along(rotation)+6*t*(v+p*z)-3*h*p/2-offset*energy
    residual = z*(along(drift)-4*pressure*z-2*e*h*z*t-h*(energy-m*m)/4)
    residual -= 3*lam*(sym.Rational(1,4)+4*(v+p*z)**2/h**2)
    equation = sym.Poly(residual, v)
    assert equation.degree() == 3 and sym.cancel(equation.nth(3)-3*t*z/p**5) == 0
    assert sym.cancel(equation.as_expr().subs(z,0)+3*lam*(sym.Rational(1,4)+4*v*v/h**2)) == 0
    pole = 4*lam*p**5/(t*h**2)
    assert sym.cancel(pole*(equation.nth(3)/z)+equation.nth(2).subs(z,0)) == 0
    assert sym.cancel(pole*pole.diff(p)/p-80*lam**2*p**8/(t**2*h**4)) == 0
    slope = along(p*p)/d_z
    second = along(slope)/d_z
    assert sym.cancel(2*p*p*second+slope**2+slope-h*e/z-h*t/(2*z*z)) == 0
    print("Constant-torsion drift, three algebraic branches and the curvature pole obstruction verified")


def verify_algebraic_torsion():
    import sympy as sym

    z, p, v, h, e, m, offset, pressure, lam = sym.symbols(
        "z p v h e m offset pressure lam", nonzero=True)
    t, t1, t2, t3 = sym.symbols("t t1 t2 t3")
    energy = p**2+t**2+z
    theta1 = 2*t*t1
    d_p = v/p-theta1
    d_v = (2*p-z/p)*v+h*(t/2+e*z)+z*theta1

    def along(expr):
        return (2*p*(z*expr.diff(z)+t1*expr.diff(t)+t2*expr.diff(t1)+t3*expr.diff(t2))
                +d_p*expr.diff(p)+d_v*expr.diff(v))

    w = (v+p*z)/(h*z)
    assert sym.cancel(along(energy)-2*h*z*w) == 0
    assert sym.cancel(along(w)-e-t/(2*z)) == 0
    rotation = t*d_p-2*p**2*t1-(2*energy-z)*t
    drift = along(rotation)+6*t*(v+p*z)-3*h*p/2-offset*energy
    residual = z*(along(drift)-4*pressure*z-2*e*h*z*t-h*(energy-m**2)/4)
    residual -= 3*lam*(sym.Rational(1,4)+4*(v+p*z)**2/h**2)
    polynomial = sym.Poly(residual, v)
    assert polynomial.degree() == 3
    assert sym.cancel(polynomial.nth(3)-3*t*z/p**5) == 0
    boundary = residual.subs(z,0)
    assert sym.cancel(boundary+3*lam*(sym.Rational(1,4)+4*v*v/h**2)) == 0

    # This identity uses ordinary z derivatives, although the computation uses arclength jets.
    dz = 2*p*z
    y_z = along(p*p)/dz
    theta_z = theta1/z
    expr = 2*p*p*along(y_z+theta_z)/dz+y_z*(y_z+theta_z+1)
    assert sym.cancel(expr-h*e/z-h*t/(2*z*z)) == 0
    print("Variable algebraic torsion, cubic coefficient and the regular-branch obstruction verified")


def verify_simple_zero():
    """Linearize the regular singular shape equations at a common zero of p and t."""
    import sympy as sym

    P, T, z, b, j, r = sym.symbols("P T z b j r")
    d = P**2 + T**2
    energy, rotation = z*(b - P), j + z*T
    shape = sym.Matrix([P*energy + T*rotation, T*energy - P*rotation])/d
    rhs = shape - sym.Matrix([P, T])
    center = {b: P + d/z, j: -z*T}
    assert all(sym.cancel(value.subs(center)) == 0 for value in rhs)
    matrix = rhs.jacobian([P, T]).subs(center)
    trace = sym.factor(matrix.trace())
    determinant = sym.factor(matrix.det())
    assert sym.cancel(trace + 2*z*center[b]/d) == 0
    assert sym.cancel(determinant - z*(z + 2*P)/d) == 0
    assert sym.cancel(trace**2/4 - determinant - 1 + (z*T/d)**2) == 0
    polynomial = (r**2 + 2*r)*b + (2 - r**2)*P + z
    assert sym.cancel(d*(r**2 - trace*r + determinant) - z*polynomial.subs(center)) == 0


if __name__ == '__main__':
    verify_two_drifts()
    verify_variable_energy()
    verify_gram_semicircle()
    verify_constant_torsion()
    verify_algebraic_torsion()
    verify_simple_zero()
