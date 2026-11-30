"""Exact compatibility tests for conic Morse axes and a resonant round axis."""
import sympy as sp
from flint import fmpq
import characteristic_certificate as cc


class Conic:
    """Gram metrics with w²=2Az−Vz²−1, in the original transverse frame."""
    def __init__(self, V):
        self.V = V
        self.h11 = cc.scalar(2*cc.A)-cc.z*V
        self.inverse_z = cc.inverse_z
        self.rotation = (cc.scalar(cc.C)-cc.z*(cc.n*(1-V)))/2

    def derivative(self, value):
        terms = cc.Series()
        for (i,j,l,q), coefficient in value.items():
            if l:
                terms += cc.monomial(i,j,l-1,q,2*cc.n*l*coefficient)*cc.cross_term
            if q:
                terms += cc.monomial(i,j,l,0,2*cc.n*coefficient)*(cc.scalar(cc.A)-cc.z*self.V)
        return terms

    def dot(self, x, y):
        return (x[0]*y[0]+x[1]*(self.h11*y[1]+cc.cross_term*y[2])
                +x[2]*(cc.cross_term*y[1]+cc.z*y[2]))

    def arclength(self, x):
        tangent, first, second = x
        return (self.derivative(tangent)-first,
                self.derivative(first)+cc.z*tangent+cc.n*second
                -self.rotation*(cc.cross_term*first+cc.z*second),
                self.derivative(second)-cc.cross_term*tangent-cc.n*self.V*first
                +self.rotation*(self.h11*first+cc.cross_term*second))


def check_conic():
    V = cc.quartic[4]
    frame = Conic(V)
    previous = cc.Series.cross_square
    cc.Series.cross_square = (-cc.one, 2*cc.A, -V)
    try:
        rows = cc.residuals(3, cc.p, cc.homogeneous([cc.a,cc.b,cc.d]),
                            cc.homogeneous([cc.e,cc.f,cc.g,cc.zero]), cc.k,cc.w,frame=frame)
        sec = rows[2].get((1,0,2,0),cc.zero)
        third = rows[3].get((0,2,3,0),cc.zero)
        assert sec == -cc.n**3*(V-1)**2*(39*V-4)/2
        assert third == cc.n**5*(V-1)**2*(-39*V**2+515*V-56)/12
    finally:
        cc.Series.cross_square = previous


class RoundVariation:
    """Dual-number variation about z=2, w=0. The coefficient of epsilon grows as exp(xs)."""
    def __init__(self, dz, dw, x):
        self.x = x
        eps = cc.monomial(0,0,1,0)
        self.z = 2+eps*dz
        self.w = eps*dw
        self.inverse_z = cc.scalar(fmpq(1,2))-eps*(dz/4)
        self.G11 = self.inverse_z
        gram_prime = [[eps*(-dz*x/4), eps*(dw*x)], [eps*(dw*x), eps*(dz*x)]]
        rotation = -eps*(3*dz/4)
        gram_prime[0][1] -= rotation
        gram_prime[1][0] += rotation
        self.connection = [[gram_prime[0][j] for j in range(2)],
                           [gram_prime[1][j]/4 for j in range(2)]]

    @staticmethod
    def linear(value):
        return cc.Series({key: term for key, term in value.items() if key[2]<=1})

    def derivative(self, value):
        return cc.Series({key: term*self.x for key, term in value.items() if key[2]==1})

    def dot(self, x, y):
        return self.linear(x[0]*y[0]+x[1]*(self.G11*y[1]+self.w*y[2])
                           +x[2]*(self.w*y[1]+self.z*y[2]))

    def arclength(self, x):
        tangent, first, second = x
        return tuple(self.linear(v) for v in (
            self.derivative(tangent)-first,
            self.derivative(first)+self.z*tangent+self.connection[0][0]*first+self.connection[0][1]*second,
            self.derivative(second)-self.w*tangent+self.connection[1][0]*first+self.connection[1][1]*second))


def rational(rows):
    return [cc.ring.constant(fmpq(a,b)) for a,b in rows]


class StaticTilt(RoundVariation):
    def __init__(self):
        eps = cc.monomial(0,0,1,0)
        self.x = cc.zero
        self.z = cc.scalar(2)
        self.w = eps
        self.inverse_z = cc.scalar(fmpq(1,2))
        self.G11 = (1+eps*eps)/2
        self.connection = [[cc.Series(),eps*eps/2],[-eps*eps/8,cc.Series()]]

    @staticmethod
    def linear(value):
        return cc.Series({key: term for key,term in value.items() if key[2]<=2})


def check_resonance():
    original = cc.n,cc.inverse_n,cc.C,cc.reduced,cc.Series.order
    cc.n,cc.inverse_n,cc.C = cc.one, cc.one, cc.one*5/2
    cc.reduced = lambda value: value
    cc.Series.order=4
    pressure,c20,c30,c32,nu1,omega = rational([
        (449,36),(-6443,720),(-796074031,2073600),(-151727201,138240),
        (-230761391,57600),(-521685557,32400)])
    x = cc.generators[0]
    xs = cc.variables[0]
    co = cc.quartic
    cubic = cc.homogeneous([c30,cc.zero,c32,cc.zero])
    base = cc.homogeneous([c20,cc.zero,cc.zero])
    inputs = [v for v in cc.variables[-6:]]

    try:
        columns = []
        for dz,dw in ((cc.one,cc.zero),(cc.zero,cc.one)):
            frame = RoundVariation(dz,dw,x)
            data = cc.residuals(4,pressure,base,cubic,nu1,omega,
                                cc.homogeneous(co[:5]),co[5],frame=frame)
            low, high, steady = [], [], []
            for j,(i,k) in ((2,(1,0)),(3,(2,0)),(3,(0,2)),(4,(3,0)),(4,(1,2)),(4,(0,3))):
                current = data[j]
                val = cc.expression(current.get((i,k,1,0),cc.zero))
                constant = cc.expression(current.get((i,k,0,0),cc.zero))
                if j<4:
                    assert constant==0
                    low.append(val)
                else:
                    high.append(val)
                    steady.append(constant)
            columns.append((low,high,steady))

        low = sp.Matrix.hstack(*(sp.Matrix(c[0]) for c in columns))
        minors = [low[[i,j],:].det() for i,j in ((0,1),(0,2),(1,2))]
        gcd = sp.Poly(sp.gcd_list(minors),xs).monic().as_expr()
        assert sp.factor(gcd)==xs*(xs**2+8)
        def harmonic(expr):
            return sp.Poly(expr,xs).rem(sp.Poly(xs**2+8,xs)).as_expr()
        assert all(harmonic(low[i,0]-xs*low[i,1]/8)==0 for i in range(3))
        high = [harmonic(z-xs*w/8) for z,w in zip(columns[0][1],columns[1][1])]
        cv = [k.subs(xs,0) for k in high]
        sv = [-8*k.expand().coeff(xs,1) for k in high]
        def profile_row(expression):
            values = [expression.diff(v) for v in inputs]
            const = expression.subs(dict.fromkeys(inputs,0))
            assert sp.expand(expression-const-sum(a*b for a,b in zip(inputs,values)))==0
            return values+[-const]
        static = columns[0][2]
        rows = [static[0],cv[0],sv[0],static[1],cv[1],static[2],sv[2]]
        matrix = sp.Matrix([profile_row(k) for k in rows])
        print('linear gcd', sp.factor(gcd),'harmonic determinant',matrix.det(),'minor',matrix[:6,:6].det(),flush=True)
        assert matrix.det()==sp.Rational(4947608363379,10240)
        assert matrix[:6,:6].det()==sp.Rational(14175,8)
        tilt = cc.residuals(3,pressure,base,cubic,nu1,omega,frame=StaticTilt())
        D = sp.Matrix([cc.expression(tilt[j].get((i,k,2,0),cc.zero))
                       for j,i,k in ((2,1,0),(3,2,0),(3,0,2))])
        obstruction = sp.Matrix.hstack(low[:,0].subs(xs,0),low[:,1].diff(xs).subs(xs,0),D).det()
        print('constant-tilt obstruction',obstruction,flush=True)
        assert obstruction==-sp.Rational(565026133523688197,622080000)
    finally:
        cc.n,cc.inverse_n,cc.C,cc.reduced,cc.Series.order = original


if __name__=='__main__':
    check_conic()
    check_resonance()
