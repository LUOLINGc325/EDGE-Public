"""Puiseux and pole certificates for an algebraic planar axis in the Euclidean equilibrium."""
from functools import lru_cache
from math import factorial

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

from planar_axis_certificate import ConstantTorsionSection, names, normalized, planar_rows


def ordinary_poles_and_zero_bounds(tables):
    r, h, w = sp.symbols("r h w")
    physical = []
    for shift,wp,js,prof,value in tables[0]:
        jet_weight = sum((j+1)*n for j,n in enumerate(js))
        radial = 4-shift-wp-jet_weight
        physical.append((radial,wp,js,prof,sp.Rational(str(value)),jet_weight))
    pure_w = bounded_w = singular_w = zero_bounded = zero_singular = 0
    for radial,wp,js,prof,value,d in physical:
        order = sum(j*n for j,n in enumerate(js))
        count = sum(js)
        assert wp+d <= 4 and order <= 2
        assert radial >= -1 and (radial != -1 or wp+d <= 2)
        factors = sp.prod(sp.ff(r,j)**n for j,n in enumerate(js))
        if wp+d == 4 and count <= 1:
            assert not any(prof) and radial == 0
            if count:
                singular_w += value*(-1)**wp*factors
            else:
                pure_w += value*(-1)**wp
        if order == 2 and count == 2:
            assert wp == 0 and not any(prof) and radial == 0
            bounded_w += value*factors
        if radial == 0 and d == 4:
            assert not any(prof)
            zero_bounded += value*sp.prod((h**j*factorial(j))**n for j,n in enumerate(js))
        if radial == 0 and wp+d == 4:
            assert not any(prof)
            zero_singular += value*h**wp*sp.prod((h**j*factorial(j))**n for j,n in enumerate(js))
    assert sp.expand(pure_w) == 0
    assert sp.expand(bounded_w+16*r*(2*r-1)) == 0
    assert sp.expand(singular_w+8*(2*r**2-r-8)) == 0
    assert sp.expand(zero_bounded+16*h*(3*h+2)) == 0
    assert sp.expand(zero_singular+40*h*(h-1)**2) == 0

    # Evaluate the unscaled shear and its derivatives at the two ends of the W chart.
    finite = []
    for i,terms in enumerate(tables[:2]):
        constant = unbounded = 0
        P = (1+w*w)/(2*w)
        weights = [wp+sum((j+1)*n for j,n in enumerate(js)) for _,wp,js,_,_ in terms]
        top = max(weights)
        for (shift,wp,js,prof,value),degree in zip(terms,weights):
            if shift:
                assert degree <= top
                continue
            assert not any(prof)
            val = sp.Rational(str(value))
            constant += val*w**wp*sp.prod((2**j*factorial(j)*P**(j+1))**n for j,n in enumerate(js))
            if degree == top:
                unbounded += val*sp.prod((factorial(j)*h)**n for j,n in enumerate(js))
        finite.append(sp.factor(constant))
        if i == 0:
            assert sp.expand(unbounded+40*h*(h-1)**2) == 0
    d1, d2 = [sp.fraction(v)[0] for v in finite]
    assert sp.expand(sp.monic(sp.gcd(d1,d2),w)-(w*w+1)**3) == 0


class OrbitExpansion:
    """Truncated Puiseux series for the physical shear and curvature jets."""

    def __init__(self, tables, *, constant_torsion=False, root_order=1, extra_profiles=()):
        physical = [*names[9:],*extra_profiles]
        labels = ["i","scale","marker","nu","gap","X",*physical,*["Y"+str(j) for j in range(7)]]
        self.ring = fmpq_mpoly_ctx.get(tuple(labels))
        self.i,self.scale,self.marker,self.nu,self.gap,self.X,*tail = self.ring.gens()
        profiles = tail[:len(physical)]
        self.ys = tail[len(profiles):]
        self.A,self.m = profiles[:2]
        self.zero,self.one = self.ring.constant(0),self.ring.constant(1)
        self.twist = profiles[names[9:].index("tau")] if constant_torsion else self.zero
        self.torsion_tail = ()
        self.root_order = root_order
        self.relation = self.i**2+1
        self.tables = []
        for terms in tables:
            row = []
            for shift,wp,js,prof,value in terms:
                factor = self.ring.constant(value)
                for var,n in zip(profiles,prof):
                    if n:
                        factor *= var**n
                row.append((shift,factor,(wp,*js)))
            self.tables.append(row)

    def product(self,left,right):
        cap = len(left)-1
        accum = [self.zero]*(cap+1)
        for j,a in enumerate(left):
            if a:
                for k,b in enumerate(right[:cap-j+1]):
                    if b:
                        accum[j+k] += a*b
        return [f % self.relation for f in accum]

    def evaluate(self, indices, cap, coefficients, x_degree, x_scale, euler, exceptional=False):
        nil,unit,ii = self.zero,self.one,self.i
        W = [nil]*(cap+1)
        W[0] = ii
        for j,v in coefficients.items():
            if j <= cap:
                W[j] = v
        num = self.product(W,W)
        num[0] += unit
        assert x_degree % self.root_order == 0
        root_degree = x_degree//self.root_order
        radial_scale = x_scale**self.root_order
        if x_scale and x_degree <= cap:
            num[x_degree] += 2*((nil if exceptional else self.m)-self.twist)*radial_scale
            if 2*x_degree <= cap:
                num[2*x_degree] += self.A*radial_scale**2
            for k,coefficient in enumerate(self.torsion_tail,1):
                order = x_degree+k*root_degree
                if order <= cap:
                    num[order] -= 2*coefficient*radial_scale*x_scale**k
        den = [2*(c-euler(c,j)) for j,c in enumerate(W)]
        P = [nil]*(cap+1)
        for j in range(1,cap+1):
            previous = sum((den[k]*P[j-k] for k in range(1,j+1) if den[k] and P[j-k]),nil)
            P[j] = ((-ii/2)*(num[j]-previous)) % self.relation
        jets = [W,P]
        for j in range(5):
            velocity = [2*((j+1)*c-euler(c,k)) for k,c in enumerate(jets[-1])]
            jets.append(self.product(P,velocity))
        tables = [[(shift*root_degree,factor*(x_scale**shift if shift else unit),key)
                   for shift,factor,key in self.tables[j] if shift*root_degree<=cap and (not shift or x_scale)]
                  for j in indices]
        if exceptional:
            for row in tables:
                for j,(shift,factor,key) in enumerate(row):
                    row[j] = shift,factor.subs({"m":0,"h03":0}),key
        return self.contracted_rows(jets,tables)

    def contracted_rows(self,jets,tables):
        cap = len(jets[0])-1
        @lru_cache(None)
        def monomial(key):
            if not any(key):
                return [self.one]+[self.zero]*cap
            j = next(j for j,q in enumerate(key) if q)
            remaining = list(key)
            remaining[j] -= 1
            return self.product(jets[j],monomial(tuple(remaining)))

        result = []
        for table in tables:
            values = [self.zero]*(cap+1)
            for delta,factor,key in table:
                if delta > cap:
                    continue
                for k,value in enumerate(monomial(key)[:cap-delta+1]):
                    if value:
                        values[k+delta] += factor*value
            result.append([v % self.relation for v in values])
        return result

    def leading_and_indicial(self):
        i,X,n,d,b = self.i,self.X,self.nu,self.gap,self.marker
        zeros = self.zero
        offset = self.ring.names().index("Y0")

        def general(value,k):
            v = X*value.derivative(5)
            return v+sum((a*value.derivative(offset+j) for j,a in enumerate(self.ys[1:])),zeros)

        D,V,U = self.evaluate((0,1,2),3,{1:self.ys[0]},1,X,general)
        assert not any(D[:3]) and not any(V) and not any(U)
        def vary(value,k):
            return n*k*value+d*b*value.derivative(2)

        curve = self.evaluate((0,),3,{1:self.one+b},1,zeros,vary)[0][3]

        def coeff_b(expr,degree):
            terms = {}
            for key,val in expr.to_dict().items():
                if key[2] == degree:
                    k = list(key)
                    k[2] = 0
                    terms[tuple(k)] = val
            return self.ring.from_dict(terms)

        assert coeff_b(curve,0) == 8*i*(2*n-1)*(12*n-11)
        remainder = coeff_b(curve,1)-8*i*d*(12*d+48*n-34)
        assert not remainder % ((2*n-1)*(12*n-11))

    def check_branch(self, N, r, last_increment, exceptional=False):
        euler = lambda f,k: f*fmpq(k,N)
        radial_scale = self.scale**self.root_order
        y = {r:self.one}
        for j in range(1,last_increment+1):
            base = self.evaluate((0,),3*r+j,y,N,self.scale,euler,exceptional)[0][-1]
            slope = 8*fmpq(j,N)*(12*fmpq(j,N)+48*fmpq(r,N)-34)
            if not slope:
                assert (N,r,j) == (6,3,5) and not base
                y[r+j] = self.zero if exceptional else self.marker
            elif base:
                y[r+j] = (self.i*base/slope) % self.relation
        if exceptional:
            k1,h12 = [self.ring.gens()[self.ring.names().index(n)] for n in ("k1","h12")]
            V,U = self.evaluate((1,2),27,y,N,self.scale,euler,True)
            assert r+last_increment+1+3*r > 27
            assert not any(V[:24]) and not any(U[:27])
            assert V[24] == radial_scale**3*(40*(h12-self.A*k1)-68)
            assert U[27] == self.i*radial_scale**3*(72*(h12-self.A*k1)-127)
            return
        cap = 21 if N==6 else 55
        # Terms of degree >=4 in x,Y,EY,... have dependence on the unknown tail
        # beginning at its first exponent plus at least three copies of t^r.
        assert (r+last_increment+1)+3*r > cap
        row = self.evaluate((1,),cap,y,N,self.scale,euler)[0]
        if N == 6:
            h03 = self.ring.gens()[self.ring.names().index("h03")]
            assert not any(row[:20])
            assert row[20] == fmpq(3680,9)*self.i*self.marker
            assert row[21] == 224*radial_scale**2*(self.i*self.m**2-3*h03)
        else:
            assert not any(row[:55])
            assert row[55] == fmpq(290,9)*self.i

    def bounded_shear_at_zero(self):
        # a=sqrt(z), q=ap, arclength differentiation is q*d/da.
        tables = []
        for table,weight,shift0 in zip(self.tables,(4,5),(4,8)):
            lower = []
            for shift,factor,key in table:
                wp,*js = key
                degree = sum((j+1)*n for j,n in enumerate(js))
                radial = weight-shift-wp-degree
                exponent = 2*radial+shift0-degree
                assert exponent >= 0
                lower.append((exponent,factor,key))
            tables.append(lower)

        # The lowest D row does not involve the value of the bounded shear.
        q0,q1,q2 = sp.symbols("q0 q1 q2")
        lower = 0
        for exponent,factor,key in tables[0]:
            if exponent:
                continue
            wp,*js = key
            assert not wp and not any(js[3:])
            lower += sp.Rational(str(factor))*sp.prod(v**j for v,j in zip((q0,q1,q2),js))
        assert sp.expand(lower+16*(q0*q2+q1**2+2*q0**2*q1)-q1) == 0
        eta,mark = sp.symbols("eta mark")
        q = sp.I/4+mark
        jets = [q]
        for j in (1,2):
            v = jets[-1]
            jets.append(q*(eta*mark*v.diff(mark)-j*v))
        leading = lower.subs(dict(zip((q0,q1,q2),jets)),simultaneous=True)
        assert sp.expand(leading.diff(mark).subs(mark,0)-sp.I*(eta-1)*(eta-2)/4) == 0

        w0,d,e = self.ys[:3]
        starting = [self.i/4,d,e]
        def rows(coefficients,cap,idx):
            q = (coefficients+[self.zero]*(cap+1))[:cap+1]
            w = [w0]+[self.zero]*cap
            for k in range(1,cap+1):
                source = sum((w[j]*w[k-1-j] for j in range(k)),self.zero)
                source += {1:self.A,3:2*(self.m-self.twist),5:self.one}.get(k,self.zero)
                known = sum((q[j]*(k-j)*w[k-j] for j in range(1,k)),self.zero)
                w[k] = (-4*self.i*(source-known)/k) % self.relation
            jets = [w,q]
            for j in range(5):
                jets.append(self.product(q,[(k-j-1)*v for k,v in enumerate(jets[-1])]))
            return self.contracted_rows(jets,[tables[idx]])[0]

        hindex = self.ring.names().index("h30")
        h30 = self.ring.gens()[hindex]
        condition = rows(starting,2,0)[2]
        assert condition.derivative(hindex) == -6
        replacements = list(self.ring.gens())
        replacements[hindex] = (condition+6*h30)/6
        def reduce_profile(poly):
            return poly.compose(*replacements) % self.relation
        for k in range(3,6):
            raw = reduce_profile(rows(starting+[self.marker],k,0)[k])
            slope = fmpq((k-1)*(k-2),4)
            assert raw.derivative(2) == self.i*slope
            starting.append(self.i*(raw-self.i*slope*self.marker)/slope % self.relation)
        high = [reduce_profile(v) for v in rows(starting,5,1)]
        assert not any(high[:5]) and high[5] == fmpq(3,2)*self.i*d*(self.m-self.twist)


if __name__ == "__main__":
    tables = normalized(planar_rows())
    ordinary_poles_and_zero_bounds(tables)
    expansion = OrbitExpansion(tables)
    expansion.leading_and_indicial()
    expansion.check_branch(6,3,9)
    expansion.check_branch(12,11,11)
    expansion.bounded_shear_at_zero()
    spatial = normalized(planar_rows(ConstantTorsionSection))
    ordinary_poles_and_zero_bounds(spatial)
    general = OrbitExpansion(spatial,constant_torsion=True)
    general.bounded_shear_at_zero()
    general.leading_and_indicial()
    general.check_branch(6,3,9)
    general.check_branch(12,11,11)
    general.check_branch(6,3,15,exceptional=True)
    print("Planar and spatial constant-torsion pole bounds, infinity resonances and exceptional rows verified.")
