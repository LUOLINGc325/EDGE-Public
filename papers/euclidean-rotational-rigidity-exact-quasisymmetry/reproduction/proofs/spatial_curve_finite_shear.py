"""Physical curl rows at a finite nonzero Z with bounded torsion and infinite w."""
from collections import defaultdict
from functools import lru_cache
from math import prod

from flint import fmpq, fmpq_mpoly_ctx
from planar_axis_certificate import ia, relation, w
from spatial_arclength_certificate import reduced_rows
from spatial_contact_certificate import torsion_index

# y=Z/w, R=z/Z, p=Z y P, torsion=Z T. Profile weights appear below.
profile_names = "u A m k Q H g h04 h13 h22 h40 b r".split()
ctx = fmpq_mpoly_ctx.get(tuple(profile_names))
generators = ctx.gens()
u, A, m, k, Q, H, g, h04, h13, h22, h40, b, indicial_index = generators
zero, one = ctx.constant(0), ctx.constant(1)
heights = (2, 4, 6)
weights = (4, 5, 7)
physical_profile_weights = (2, 1, 1, 2, 2, 5, 3, 2, 8, 6, 5, 4)


def physical_rows():
    D, F, T = reduced_rows()
    F = (F + 5 * ia**2 * w**2 * D / 3) % relation
    result = []
    profile = (A, m, k, Q, zero, H, b, g, h40, h22, h13, h04)
    for row, height, weight in zip((D, F, T), heights, weights):
        # Independently verify that k2 and P2 occur only as a sum. Indices
        # 12 and 13 in the physical ring are k2 and P2.
        assert row.derivative(12) == row.derivative(13)
        terms = defaultdict(lambda: zero)
        for powers, coefficient in row.to_dict().items():
            e = list(map(int, powers))
            assert (e[0] - e[1]) % 2 == 0
            z_power = (e[0] - e[1]) // 2
            pp, tt, constants = e[3:9], e[torsion_index:], e[9:torsion_index]
            pole = e[2] + sum((j - 1)*n for j, n in enumerate(pp)) + sum(j*n for j, n in enumerate(tt))
            gap = height - pole
            deficit = weight - z_power - e[2]
            deficit -= sum((j + 1)*n for jet in (pp, tt) for j, n in enumerate(jet))
            deficit -= sum(a*n for a, n in zip(physical_profile_weights, constants))
            assert gap >= 0 and deficit >= 0 and deficit % 3 == 0
            # This parity check proves that all odd integral orders vanish
            # in the background when g=h13=0, irrespective of the other data.
            assert gap % 2 == 0 or constants[7] or constants[10]
            pattern = tuple((j, n) for j, n in enumerate(pp + tt) if n)
            base = fmpq(coefficient) * u**(deficit//3)
            base *= prod(c**n for c, n in zip(profile, constants) if n)
            terms[(gap, z_power, pattern)] += base
        result.append([(gap, z, p, v) for (gap, z, p), v in terms.items() if v])
    return result


def substitute(v, index, image):
    if v.degrees()[index] <= 0:
        return v
    images = list(generators)
    images[index] = image
    return v.compose(*images)


def replace(rows, index, image):
    return [[(gap, z, p, q) for gap, z, p, v in row if (q := substitute(v, index, image))]
            for row in rows]


def diag(n):
    return 8*(2*n*n+3*n-7), 8*(2*n-7)*(n*n-5*n-4)


class Expansions:
    """Compute the specified coefficient in Q[profiles][[y,v]], v=a*y^(7/2)."""

    def __init__(self, max_y, max_v, P, T, mass):
        self.index = [(i, j) for j in range(max_y + 1) for i in range(max_v + 1)]
        self.unit = {(0, 0): one}
        self.je = P, T
        self.R = self.unit.copy()
        self.K = self.unit.copy()
        self.Rinv = self.unit.copy()
        # K E(R)=-2 y^2 R P and K=1+y^2(A+R^2+2R(m-T)).
        for i, j in self.index:
            if (i, j) == (0, 0):
                continue
            if j >= 2:
                h = (i, j-2)
                self.K[(i, j)] = ((A if h == (0, 0) else zero)
                                   + self.coeff(self.R, self.R, *h)
                                   + 2*mass*self.R.get(h, zero)
                                   - 2*self.coeff(self.R, T, *h))
                rhs = -2*self.coeff(self.R, P, *h)
                for (a, n), z in self.K.items():
                    if (a, n) != (0, 0) and a <= i and n <= j:
                        rhs -= z * self.ord(i-a, j-n) * self.R.get((i-a, j-n), zero)
                self.R[(i, j)] = rhs / self.ord(i, j)
            self.Rinv[(i, j)] = -self.coeff(self.R, self.Rinv, i, j)
        self.jets = []
        for data, start, length in ((P, 1, 6), (T, 0, 7)):
            self.jets.append(data)
            for n in range(length - 1):
                shifted = {key: (n-start-self.ord(*key))*v for key, v in data.items()}
                data = self.mul(self.K, shifted)
                self.jets.append(data)

    @staticmethod
    def ord(i, j):
        return j + fmpq(7*i, 2)

    @staticmethod
    def coeff(a, b, i, j):
        return sum((v*b.get((i-k,j-n), zero) for (k,n),v in a.items()
                    if k<=i and n<=j and v), zero)

    def mul(self, a, b):
        return {key:z for key in self.index if (z:=self.coeff(a,b,*key))}

    def evaluate(self, row, i, j):
        @lru_cache(None)
        def zpower(z):
            if z==0:
                return self.unit
            return self.mul(self.R if z>0 else self.Rinv, zpower(z-(1 if z>0 else -1)))

        @lru_cache(None)
        def product(z, pattern):
            if not pattern:
                return zpower(z)
            k, m = pattern[-1]
            rest = pattern[:-1] + (((k,m-1),) if m>1 else ())
            return self.mul(product(z, rest), self.jets[k])
        return sum((c*product(z, pat).get((i, j-gap),zero)
                    for gap,z,pat,c in row if gap<=j),zero)


class Coefficients:
    def __init__(self, rows):
        self.rows = rows
        self.P, self.T = {}, {}
        self.mass = m

    def at(self, row, i, j):
        table = Expansions(j, i, self.P, self.T, self.mass)
        return table.evaluate(self.rows[row], i, j)

    def solve(self, i, j):
        key = (i, j)
        dp, ft = diag(Expansions.ord(i, j))
        if ft:
            self.T[key] = -self.at(1, *key) / ft
        else:
            assert key == (1,0) and not self.at(1,*key)
            self.T[key] = one
        self.P[key] = -self.at(0, *key) / dp
        pack = Expansions(j, i, self.P, self.T, self.mass)
        assert not pack.evaluate(self.rows[0], i, j) and not pack.evaluate(self.rows[1], i, j)
        return pack.evaluate(self.rows[2], i, j)

    def impose(self, index, image):
        self.rows = replace(self.rows, index, image)
        self.P = {p:substitute(q,index,image) for p,q in self.P.items()}
        self.T = {p:substitute(q,index,image) for p,q in self.T.items()}
        self.mass = substitute(self.mass,index,image)

    def eliminate(self, v, index, wanted):
        coefficient = v.derivative(index)
        assert coefficient == wanted
        image = -(v-generators[index]*wanted)/wanted
        assert not substitute(v, index, image)
        self.impose(index, image)


def verify_indicial(row, P0, T0, column):
    base, increments = [], []
    for gamma, value, n, k in ((1,P0,6,0), (0,T0,7,1)):
        original, variation = value, one
        for j in range(n):
            base.append(original)
            increments.append(variation if k==column else zero)
            original *= j-gamma
            variation *= j-gamma-indicial_index
    value = zero
    for gap, z, pattern, coefficient in row:
        if gap:
            continue
        for j, (index, exponent) in enumerate(pattern):
            if increments[index]:
                product = prod(base[k]**(h-(j==l)) for l,(k,h) in enumerate(pattern))
                value += coefficient*exponent*increments[index]*product
    return value


def check():
    rows = physical_rows()
    jet = Coefficients(rows)
    assert not jet.solve(0,0)
    assert jet.T[(0,0)] == 3*(17+9*m)/14
    dp, ft = diag(indicial_index)
    assert verify_indicial(rows[0],jet.P[(0,0)],jet.T[(0,0)],0)==dp
    assert verify_indicial(rows[1],jet.P[(0,0)],jet.T[(0,0)],0)==zero
    assert verify_indicial(rows[1],jet.P[(0,0)],jet.T[(0,0)],1)==ft
    assert not jet.solve(0,1)
    c2 = jet.solve(0,2)
    assert 343*c2==(377600+25600*m-120736*A-28800*m*m+36848*A*m-18424*A*k+18424*b-28028*u)
    jet.eliminate(c2,11,fmpq(18424,343))
    assert jet.P[(0,0)]==(-4900*A+35354+16516*m+666*m*m+343*u)/18424
    c3 = jet.solve(0,3)
    assert 2303*c3==3*(g*(1076236*A+18424*A*k-36848*A*m-4241728-692992*m+21600*m*m+21021*u)-4606*h13)
    jet.eliminate(c3,8,fmpq(-6))
    print("D_P(r), F_P(r), F_T(r) verified. T_2, T_3 verified.",flush=True)
    for j in range(4):
        v = jet.solve(1,j)
        expected=(zero,zero,fmpq(45,196)*(2795*m+5204),-fmpq(5409,94)*g)[j]
        assert v==expected
    print("T_[a y^(7/2+j)] for j=0,1,2,3: 0, 0, 45(2795m+5204)/196, -5409g/94.",flush=True)

    # Eliminate the surviving ramified case in the cheap rectangle v^2 y^2.
    ram = Coefficients(jet.rows)
    ram.P,ram.T=jet.P.copy(),jet.T.copy()
    ram.impose(2,ctx.constant(fmpq(-5204,2795)))
    ram.impose(6,zero)
    for j in range(3):
        assert ram.solve(2,j)==(zero if j<2 else ctx.constant(fmpq(-50760,7)))
    print("T_[a^2 y^(7+j)] on the remaining branch for j=0,1,2: 0, 0, -50760/7.",flush=True)

    # Four successive equations determining physical coefficients. At order 5
    # keep g free. Only its explicitly factored multiple is used.
    c4 = jet.solve(0,4)
    jet.eliminate(c4,9,fmpq(6))
    c5 = jet.solve(0,5)
    assert c5%g==zero and c5.derivative(7)==-fmpq(24374952,806050)*g
    c6 = jet.solve(0,6)
    assert c6.derivative(10)==-12
    print("T_4 derivative in h22 = 6. T_5 divisible by g and derivative in h04 = -24374952 g / 806050. T_6 derivative in h40 = -12.",flush=True)

    # If the two distinct real-coefficient polynomials below share two roots,
    # the Elimination formula for their pair has a strictly negative discriminant.
    import sympy as s
    z,m0,A0,k0,b0,g0,h0,q=s.symbols('z m A k h12 g h13 q')
    C=377600*z**3+25600*m0*z**2-(120736*A0+28800*m0**2)*z+36848*A0*m0-18424*A0*k0+18424*b0-28028
    B=g0*(1076236*A0*z+18424*A0*k0-36848*A0*m0-4241728*z**3-692992*m0*z**2+21600*m0**2*z+21021)-4606*h0
    E=-627746*A0*z*g0-422639*A0*g0*k0+845278*A0*g0*m0-908800*z*z*g0*m0-676800*z*g0*m0*m0+463939*g0*b0-658658*g0-10325*h0
    assert s.expand(s.rem(B,C,z)-s.Rational(658,1475)*E)==0
    total=-(627746*A0+676800*m0**2)/(908800*m0)
    third=-s.Rational(4,59)*m0-total
    product=-(120736*A0+28800*m0**2)/377600-total*third
    positive=98516260129*q*q+111508824000*q+79616640000
    assert s.factor(((total**2-4*product)/m0**2).subs(A0,q*m0*m0)+3*positive/206479360000)==0
    assert s.discriminant(positive,q)<0
    print("Remainder quadratic and strict negative discriminant for two roots when m*g != 0 verified.",flush=True)


if __name__ == "__main__":
    check()
