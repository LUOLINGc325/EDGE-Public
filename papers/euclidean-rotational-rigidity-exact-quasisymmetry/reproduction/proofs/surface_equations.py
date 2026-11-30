"""Exact checks for the normal flux motion and a sheared, mirror-trapping control surface."""
import sympy as sym


def check_normal_motion():
    b,q,k,kp,gamma,L,m,N,ell,lap = sym.symbols("b q k kp gamma L m N ell lap", nonzero=True)
    T,U = sym.Matrix([1,0]),sym.Matrix([0,1])
    B,H = b*T,k/b*T+q/b*U
    shape_B = b*(L*T+m*U)
    normal_cross_current = gamma*q/b*T-(kp*b+gamma*k/b)*U
    tangential_coefficient = -(b*b*kp+gamma*k+2*b*b*m)/q**2
    commutator = (gamma/b**2-2*L/q)*B+tangential_coefficient*(H-k*B/b**2)
    assert ((normal_cross_current-2*shape_B)/q-commutator).applyfunc(sym.simplify)==sym.zeros(2,1)

    M = sym.Matrix(2,2,sym.symbols("a0:4"))
    full_derivative = M.row_join(shape_B-normal_cross_current)
    full_derivative = full_derivative.col_join(shape_B.T.row_join(sym.Matrix([[-ell]])))
    normal_hessian = sym.trace(full_derivative**2)-lap+(L+N)*b**2*L
    potential = normal_hessian-3*shape_B.dot(shape_B)+2*shape_B.dot(normal_cross_current)
    intrinsic = ell**2+sym.trace(M**2)-lap+b**2*(L*N-m*m)
    assert sym.expand(potential-intrinsic)==0
    theta,tlogq,omega = sym.symbols("theta tlogq omega")
    transverse = sym.Matrix([[theta+tlogq,m-omega],[m,-tlogq]])
    divergence = sym.trace(transverse**2)-theta**2
    squares = ((theta+2*tlogq)**2+(2*m-omega)**2-theta**2-omega**2)/2
    assert sym.expand(divergence-squares)==0


def check_axis_return():
    a, ap, twist, shear, sigma, k0 = sym.symbols("a ap twist shear sigma k0", nonzero=True)
    # Columns correspond to the flux-Hessian eigenvector e and to b=T cross e.
    deriv = sym.Matrix([[-ap/a, -twist], [shear+twist, ap/a]])
    connection = sym.Matrix([[0, -twist], [twist, 0]])
    flux_term = sym.Matrix([[0, 0], [2*sigma*a**2/k0, 0]])
    scale = sym.diag(a, 1/a)
    transformed = (sym.diag(ap, -ap/a**2)+scale*(deriv+flux_term-connection))*scale.inv()
    assert transformed.applyfunc(sym.simplify) == sym.Matrix([[0, 0], [shear/a**2+2*sigma/k0, 0]])
    zero_limit = (deriv+flux_term).subs({ap: 0, shear: -2*sigma*a**2/k0})
    assert (zero_limit+zero_limit.T).applyfunc(sym.simplify) == sym.zeros(2)


def check_trapped_surface():
    R,Z = sym.symbols("R", positive=True),sym.symbols("Z", real=True)
    x = R**2-4
    y = Z-x/2
    phi = x**2+y**2
    grad_squared = phi.diff(R)**2+phi.diff(Z)**2
    energy = (100-4*phi+grad_squared)/R**2
    def field(expr):
        return (-phi.diff(Z)*expr.diff(R)+phi.diff(R)*expr.diff(Z))/R
    assert sym.expand(phi.diff(R,2)-phi.diff(R)/R+phi.diff(Z,2)-10*R**2-2)==0
    assert sym.expand(field(x)+4*y)==sym.expand(field(y)-4*x)==0
    for sign,E,q_sq in [(1,sym.Rational(176,5),80),(-1,sym.Integer(48),48)]:
        point = {R:sym.sqrt(4+sign),Z:sym.Rational(sign,2)}
        assert energy.subs(point)==E
        assert grad_squared.subs(point)==q_sq


if __name__=="__main__":
    check_normal_motion()
    check_axis_return()
    check_trapped_surface()
    print("Normal commutator, axis return, intrinsic Jacobi potential and exact sheared torus verified.")
