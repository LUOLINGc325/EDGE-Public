"""Exact normal and binormal equations, with independent fourth-order physical jet checks."""
from math import factorial

import sympy as sym
from flint import ctx, fmpq as Q, fmpq_series as S

from rankone_drift_certificate import Disk, cross, partial


def verify_elliptic_family():
    q,p,m,b,a,H,mu = sym.symbols('q p m b a H mu')
    K=H-b*b
    g=m+b
    z=1/q
    y=q/4
    t=b+a*q
    tau=g+a*q
    relation=K-z-2*a*b*q-a*a*q*q

    def reduced(expr):
        numerator,denominator=sym.cancel(expr).as_numer_denom()
        return sym.factor(sym.rem(numerator,p*p-relation,p)/denominator)

    def ss(expr):
        return reduced(sym.diff(expr,q)*(-2*p*q)+sym.diff(expr,p)*(-z+2*a*q*t))

    l = -ss(tau)-2*p*tau
    h1=ss(p)+p*p-tau*tau
    L=reduced(1+y*(-ss(p)+p*p+3*tau*tau-4*m*tau))
    assert reduced(l+2*g*p)==0
    assert reduced(ss(h1+2*z)+2*g*ss(tau))==0
    assert reduced(L-1-(K+3*g*g-4*m*g)*q/4-g*a*q*q/2)==0
    Nq=-2*q*L
    Np=p+ss(L)-2*t*y*l
    Ntau=2*m+ss(y*l)-2*t*y*h1
    g1=m+g/2
    a1=3*a+g*K-b*(K-g*g)/2
    H1=(4*m-2*mu)*b+(7*H-3*m*m)/2
    F=(4*m+2*g-2*mu)*a+H*(g*g-K)
    assert reduced(Ntau-a*Nq-g1-a1*q)==0
    assert reduced(2*p*Np+2*t*(Ntau-mu)+2*z*L-H1-F*q)==0
    # Components of U_s in the Frenet basis, with the last two divided by curvature.
    tangent = 2*z + b*b - H - g*g
    assert reduced(ss(tangent)-4*z*p)==0
    assert reduced(tangent+ss(p)+p*p-tau*(tau-2*g))==0
    assert reduced(2*p*(tau-g)+ss(tau))==0
    print('both binormal laws and both normal derivatives verified on the whole elliptic family')


def series(value):
    return value if isinstance(value, S) else S([value], prec=ctx.cap)


def verify_physical_coordinates():
    a,v = sym.symbols("a v")
    phi = sym.Function("phi")(a,v)
    h = sym.Function("h")(a,v)
    k = sym.Function("k")(phi)
    pressure = sym.Function("P")(phi)
    energy = a-2*pressure
    ka, kv = k.diff(a), k.diff(v)
    ba, bv = phi.diff(v)/k, -phi.diff(a)/k
    B = sym.Matrix([energy/k-h*ba, ba, bv])
    H = sym.Matrix([1,0,0])
    disk_curl = -(kv*h+k*h.diff(v))/k
    current = sym.Matrix([disk_curl,kv/k,-ka/k])
    gradient_phi = sym.Matrix([0,phi.diff(a),phi.diff(v)])
    assert (k*H.cross(B)-gradient_phi).applyfunc(sym.simplify) == sym.zeros(3,1)
    constraint = {h.diff(v): -energy*k.diff(phi)/k-pressure.diff(phi)}
    error = current-k.diff(phi)*B-pressure.diff(phi)*H
    assert error.subs(constraint).applyfunc(sym.simplify) == sym.zeros(3,1)
    assert sym.simplify((k*ba).diff(a)+(k*bv).diff(v)) == 0


def verify_disk_curl():
    x,v = sym.symbols("x v")
    phi = sym.Function("phi")(x,v)
    k = sym.Function("k")(phi)
    length,theta_x,theta_v,sxx,sxv,svv = [
        sym.Function(name)(x,v) for name in ("L","tx","tv","Sxx","Sxv","Svv")
    ]
    q,h = phi.diff(x),phi.diff(v)
    c = k/length-theta_x*h+theta_v*q
    beta_x = k*theta_x+sxx*h-sxv*q
    beta_v = k*theta_v+sxv*h-svv*q
    flux_div = (svv*q-sxv*h).diff(x)+(sxx*h-sxv*q).diff(v)
    omega = theta_v.diff(x)-theta_x.diff(v)
    assert sym.expand(beta_v.diff(x)-beta_x.diff(v)-k.diff(phi)*c
                      +flux_div-k*omega+k*k.diff(phi)/length)==0

    s = sym.symbols("s")
    curvature,eta,torsion = [sym.Function(n)(s) for n in ("curvature","eta","torsion")]
    lam = sym.symbols("lambda")
    A = sym.Matrix([1,0,0])
    W = sym.Matrix([lam,1/(2*curvature),curvature*eta])
    V = sym.Matrix([0,0,2*curvature])
    connection = sym.Matrix([[0,-curvature,0],[curvature,0,-torsion],[0,torsion,0]])
    Ws,Vs = W.diff(s)+connection*W, V.diff(s)+connection*V
    s_xx,s_xv,s_vv = W.dot(W)-A.dot(W)**2, W.dot(V), V.dot(V)
    axis_row = sym.Matrix([s_vv,-2*s_xv,s_xx])/curvature**2
    expected = sym.Matrix([4,-4*eta,eta**2+1/(4*curvature**4)])
    assert (axis_row-expected).applyfunc(sym.simplify)==sym.zeros(3,1)
    assert sym.simplify(Ws.dot(V)-Vs.dot(W)-2*torsion-2*curvature**2*eta.diff(s))==0
    print("disk curl, all three transverse Hessian coefficients and the axis twist verified")


def verify_degenerate_flux_examples():
    q,z,axis_squared,d0,d2 = sym.symbols("q z axis_squared d0 d2")
    for order in (2,3,4):
        midplane = (q-axis_squared)**(2*order)
        terms = [midplane, (d0+d2*q-4*q*midplane.diff(q,2))/2]
        for j in range(1,2*order-1):
            terms.append(-4*q*terms[-1].diff(q,2)/((2*j+2)*(2*j+1)))
        psi = sum(term*z**(2*j) for j,term in enumerate(terms))
        assert sym.expand(4*q*psi.diff(q,2)+psi.diff(z,2)-d0-d2*q)==0
        assert sym.expand(psi.diff(z,2).subs({q:axis_squared,z:0})-d0-d2*axis_squared)==0
    print("three degenerate flux centres satisfy the full axisymmetric equilibrium exactly")


class JetDisk(Disk):
    """Transverse polynomials with rational arclength Taylor series for coefficients."""
    degree_limit = 4
    coefficient_zero = Q(0)
    coefficient = staticmethod(series)
    simplify = staticmethod(lambda value: value)

    def arclength(self):
        return JetDisk({key: value.derivative() for key, value in self.items()})


def add(*vectors):
    return tuple(sum(terms, JetDisk()) for terms in zip(*vectors))


def mul(vector, factor):
    return tuple(component*factor for component in vector)


def dot(left, right):
    return sum((x*y for x,y in zip(left,right)), JetDisk())


def check_fourth_order(radius,initial_p,a,b,m,e,sig0,A,c30,p2,lam,coefficients):
    ctx.cap = 26
    radius,initial_p,a,b,m,e,sig0,A,c30,p2,lam = map(
        Q,(radius,initial_p,a,b,m,e,sig0,A,c30,p2,lam))
    scalar = JetDisk.constant
    P = JetDisk
    u, v = P({(1,0): series(1)}), P({(0,1): series(1)})
    T = (scalar(1),scalar(0),scalar(0))
    C=2*m
    z0=1/(4*radius**2)
    H=initial_p**2+z0+(b+a/z0)**2
    K=H-b*b
    g=b+m
    mu=2*m+g+H*(g*g-K)/(2*a)
    a0=mu+C
    P0=C-a0
    mu2=P0*(2+e*(a0/2-C))-e*p2/2
    g1=m+g/2
    a1=3*a+g*K-b*(K-g*g)/2
    H1=(4*m-2*mu)*b+(7*H-3*m*m)/2
    F1=((4*mu+2*g1-2*mu2)*a+(4*m+2*g-2*mu)*a1
        +H1*(g*g-K)+H*(2*g*g1-H1+2*b*(g1-mu)))
    data=[[z0],[initial_p],[radius],[sig0]]
    for k in range(ctx.cap-1):
        z,p,r,sigma=[S(c,prec=ctx.cap) for c in data]
        rates=(2*p*z,-z+2*a*(b+a/z)/z,-p*r,-e-(b+a/z)/(2*z))
        for c,right in zip(data,rates):
            c.append(right[k]/(k+1))
    z,p,r,sigma=[S(c,prec=ctx.cap) for c in data]
    tau=g+a/z
    X=(scalar(0),scalar(r),scalar(sigma/r))
    Y=(scalar(0),scalar(0),scalar(1/r))
    embedding=add(mul(X,u),mul(Y,v))
    potential=-(u*u)*(e/2)
    q4=list(map(Q,coefficients))
    powers=[[scalar(1),scalar(1)]]
    for k in range(4):
        powers.append([powers[-1][0]*u, powers[-1][1]*v])
    c4=sum((powers[4-j][0]*powers[j][1]*q4[j] for j in range(5)),P())
    speed=1+2*u+u*u*A+u*u*u*c30+c4
    kfield=1+potential*a0+potential*potential*(lam/2)
    target=C+(speed-1)*a0+potential*(p2+(speed-1)*lam)
    beta_v=P({(i+1,j):coeff/(i+1) for (i,j),coeff in target.items()})

    def fs_at(F):
        x,n,bn=F
        return add(T,(x.arclength()-n*(1/r),n.arclength()+x*(1/r)-bn*tau,bn.arclength()+n*tau))

    def field(F):
        fs=fs_at(F)
        return add(mul(fs,speed),mul(partial(F,1),u*e)),fs

    def residual(F,n):
        vel,_=field(F)
        return (dot(partial(vel,0),partial(F,1))-dot(partial(vel,1),partial(F,0))-target).homogeneous(n-1)

    for n in (2,3,4):
        B,_=field(embedding)
        radial=add(mul(partial(embedding,0),u),mul(partial(embedding,1),v))
        embedding=add(embedding,mul(T,(v*beta_v-dot(B,radial)).homogeneous(n)*Q(1,n)))
        B,fs=field(embedding)
        embedding=add(embedding,mul(X,(dot(B,fs)-kfield).homogeneous(n)*Q(1,2)))
        jac=dot(fs_at(embedding),cross(partial(embedding,0),partial(embedding,1)))
        embedding=add(embedding,mul(Y,-jac.homogeneous(n-1).primitive(1)))
        R=residual(embedding,n)
        if n<4:
            ell=series(n-1)-(r*r*R.get((n-1,0),series(0))/n).integral()
            embedding=add(embedding,mul(Y,P({(n,0):ell})))
            assert all(not term[k] for term in residual(embedding,n).values() for k in range(5))

    w=-sigma
    def derivative_Q(order):
        return sum((w**(j-order)*(q4[j]*e*factorial(j)/(2*factorial(j-order)))
                    for j in range(order,5)),series(0))
    h3=-(4*z)*derivative_Q(3)/3
    h2=-3*(4*z)*derivative_Q(2)-r*r*derivative_Q(4)/2
    h1=2*F1*(1/z).derivative()-12*(4*z)*derivative_Q(1)-r*r*derivative_Q(3)
    val3=R.get((0,3),series(0))
    val2=R.get((1,2),series(0))+3*w*val3
    val1=R.get((2,1),series(0))+2*w*R.get((1,2),series(0))+3*w*w*val3
    for label,value,expected in zip(('v³','uv²','u²v'),(val3,val2,val1),(h3,h2,h1)):
        for i in range(3):
            assert value[i]==expected[i], (label,i,value[i],expected[i],value[i]-expected[i])


if __name__ == '__main__':
    verify_elliptic_family()
    verify_physical_coordinates()
    verify_disk_curl()
    verify_degenerate_flux_examples()
    check_fourth_order(1,2,1,-2,2,3,-1,2,-3,5,1,[3,1,4,2,1])
    check_fourth_order(2,-1,-3,4,3,-1,2,-2,3,1,-1,[1,-2,3,1,-2])
    print("All fourth-order mixed slots match the reference at two rational jets and two derivatives.")
