"""Exact elimination and real-root isolation for degree-two curvature."""
from flint import fmpq_poly, fmpz_mpoly_ctx
import sympy as sp
from curve_degree_two_reduction import reduced_rows


def scaled_coefficients():
    A, e, m, r, s, U = sp.symbols("A e m r s U")
    ctx = fmpz_mpoly_ctx.get(("s", "r"))
    output = []
    for f in reduced_rows():
        unscaled = sp.sympify(str(f).replace("^", "**"))
        expanded = sp.Poly(unscaled.subs({A: e**2*s, m: e*r}), e)
        exps = sorted(j[0] for j in expanded.monoms())
        assert exps in ([0, 3, 6], [1, 4, 7])
        scaled = sum(expanded.nth(j)*U**((j-exps[0])//3) for j in exps)
        primitive = sp.Poly(scaled, U, s, r).clear_denoms()[1].primitive()[1]
        coeffs = sp.Poly(primitive.as_expr(), U).all_coeffs()
        output.append([ctx.from_dict({k:int(v) for k,v in sp.Poly(p,s,r).terms()}) for p in coeffs])
    return output


def main():
    rows = scaled_coefficients()
    a,b,c = rows[0]
    d,e,l = rows[1]
    h,j,k = rows[2]
    assert c == 143 and l == -99
    f0, f1 = c*d-l*a, c*e-l*b
    g0, g1 = c*h-k*a, c*j-k*b
    H, K = g0*f1-g1*f0, a*f1**2-b*f0*f1+c*f0**2
    resultant = H.resultant(K, "s")
    factors = resultant.factor()[1]
    shape = sorted((int(f.degrees()[1]), int(power)) for f, power in factors)
    assert shape == [(1,2), (1,18), (7,2), (24,1)]
    print("r-resultant irreducible factors (degree, multiplicity)", shape, flush=True)
    for factor, _ in factors:
        coeffs = {int(mon[1]):int(v) for mon,v in factor.to_dict().items()}
        mod = fmpq_poly([coeffs.get(i,0) for i in range(1+max(coeffs))])
        degree = mod.degree()
        zero, one = fmpq_poly([]), fmpq_poly([1])
        rv = fmpq_poly([0,1]) % mod

        def inverse(v):
            gcd, coeff, _ = v.xgcd(mod)
            assert gcd.degree() == 0
            return (coeff/gcd[0]) % mod

        def group(poly):
            blocks = {}
            for (i,j0), c0 in poly.to_dict().items():
                i,j0 = int(i),int(j0)
                blocks[i] = blocks.get(i,zero)+fmpq_poly([0]*j0+[int(c0)])
            return [blocks.get(i,zero)%mod for i in range(int(poly.degrees()[0])+1)]

        def trim(poly):
            while poly and not poly[-1]:
                poly.pop()
            return poly

        def remainder(lhs, rhs):
            lhs = trim(list(lhs))
            pivot = inverse(rhs[-1])
            while len(lhs) >= len(rhs):
                multiple = (lhs[-1]*pivot) % mod
                shift = len(lhs)-len(rhs)
                for index, v in enumerate(rhs):
                    lhs[index+shift] = (lhs[index+shift]-multiple*v) % mod
                trim(lhs)
            return lhs

        x, y = trim(group(H)), trim(group(K))
        while y:
            x, y = y, remainder(x,y)
        pivot = inverse(x[-1])
        fiber = [(v*pivot)%mod for v in x]
        if degree == 1 and rv == -one:
            assert fiber == [zero,zero,zero,one]
            assert group(a)[0] == zero and group(b)[0] == zero and group(c)[0] == 143
            print("r=-1: fiber gcd s^3, original polynomial 143", flush=True)
            continue
        assert len(fiber) == 2
        sv = -fiber[0]

        def eval_s(poly):
            val = zero
            for v in reversed(group(poly)):
                val = (val*sv+v) % mod
            return val

        v0,v1,w0,w1 = map(eval_s,(f0,f1,g0,g1))
        Y = (-v0*inverse(v1))%mod if v1 else (-w0*inverse(w1))%mod
        original = [(eval_s(v)+eval_s(w)*Y+eval_s(z)*Y**2)%mod for v,w,z in rows]
        if degree == 1:
            assert rv == zero and Y == zero
            print("r=0: reciprocal scale forced zero", flush=True)
            continue
        if degree == 7:
            assert any(original)
            print("degree 7: a nonzero original remainder", flush=True)
            continue
        assert degree == 24 and not any(original) and Y
        r = sp.symbols("r")
        f = sp.Poly(sum(sp.Rational(str(v))*r**i for i,v in enumerate(mod.coeffs())), r)
        intervals = f.intervals(eps=sp.Rational(1,10**180))
        ranges = [(-737,-736),(-147,-146),(-16,-15),(-14,-13)]
        assert len(intervals) == len(ranges)
        for ((left,right),multiplicity),(lower,upper) in zip(intervals,ranges):
            assert multiplicity == 1
            low = high = sp.Rational(0)
            for v in reversed(sv.coeffs()):
                products = (low*left, low*right, high*left, high*right)
                value = sp.Rational(str(v))
                low,high = min(products)+value,max(products)+value
            assert sp.Rational(lower,1000) < low <= high < sp.Rational(upper,1000) < 0
        print("All degree-24 real roots have A/e^2 in", ranges, "/1000", flush=True)


if __name__ == "__main__":
    main()
