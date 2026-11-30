"""Fourth-order obstruction for the double fast translation when the cubic forcing vanishes."""

from functools import lru_cache

from flint import fmpq, fmpq_mpoly_ctx, fmpq_poly

from spatial_fast_contact_balance import delta, physical_remainders, r, variables


def sample_constraints():
    rows = physical_remainders(degree=5,quadratic_only=True)
    constraints = [rows[0]]
    for j in range(3):
        quotient, remainder = divmod(rows[j+1]+(8+2*j)*r*rows[j],delta)
        assert not remainder
        constraints.append(quotient)
    ring = fmpq_mpoly_ctx.get(("B","d","P","e"))
    B,d,P,e = ring.gens()
    point = [ring.constant(0) for _ in variables]
    point[:6] = [ring.constant(2),ring.constant(1),ring.constant(1),B,d,P]
    point[13],point[14] = ring.constant(1),e
    return [row.compose(*point) for row in constraints]


def verify_tangent(rows):
    ring = fmpq_mpoly_ctx.get(("a","z","e"))
    a,z,e = ring.gens()
    d = 2*a+5*e/2-11*a*e/2+201*e**2/8+3*e*z
    jets = []
    for row in rows[:3]:
        at_line = row.compose(a-1,d,z+fmpq(4,3),e)
        jets.append(ring.from_dict({key:v for key,v in at_line.to_dict().items() if sum(key)<=2}))
    assert jets == [0,(560*a*a-5740*a*e-384*a*z+16187*e*e+1212*e*z)/4,
                    (-304*a*a+2924*a*e+384*a*z-5275*e*e-2364*e*z)/2]


def lift_tangents(rows):
    u = fmpq_poly([0,1])
    zero, one = fmpq_poly([]),fmpq_poly([1])
    cubic = 128*u**3-2652*u**2+18510*u-41501
    assert cubic.gcd(cubic.derivative()) == 1
    terms = [row.to_dict() for row in rows]
    state = [[zero for _ in range(5)] for _ in range(3)]
    state[0][:2] = [-one,u]
    state[2][:2] = [4*one/3,2*u**2/9-22*u/9+341*one/36]

    def coefficient(state, n, selected):
        def multiply(left,right):
            return tuple(sum((left[j]*right[i-j] for j in range(i+1)),zero)%cubic
                         for i in range(n+1))

        @lru_cache(None)
        def power(idx,k):
            if not k:
                return (one,)+(zero,)*n
            if k==1:
                return tuple(state[idx][:n+1])
            return multiply(power(idx,k//2),power(idx,k-k//2))

        @lru_cache(None)
        def monomial(b,d,k):
            return multiply(multiply(power(0,b),power(1,d)),power(2,k))

        return [sum((v*monomial(b,d,k)[n-j] for (b,d,k,j),v in terms[i].items() if j<=n),zero)%cubic
                for i in selected]

    def eliminate_radial(state,n):
        state[1][n] += coefficient(state,n,[0])[0]/4

    for n in (1,2):
        eliminate_radial(state,n)
        assert not any(coefficient(state,n,range(4)))

    for n in (2,3):
        def evaluate_step(a,z):
            trial = [v[:] for v in state]
            trial[0][n] += a
            trial[2][n] += z
            eliminate_radial(trial,n)
            eliminate_radial(trial,n+1)
            return trial,coefficient(trial,n+1,range(1,4))

        _,base = evaluate_step(zero,zero)
        _,perturb_a = evaluate_step(one,zero)
        _,perturb_z = evaluate_step(zero,one)
        a,c = (perturb_a[i]-base[i] for i in (0,1))
        b,d = (perturb_z[i]-base[i] for i in (0,1))
        gcd,inverse,_ = ((a*d-b*c)%cubic).xgcd(cubic)
        assert gcd == 1
        da = (inverse*(b*base[1]-d*base[0]))%cubic
        dz = (inverse*(c*base[0]-a*base[1]))%cubic
        state,values = evaluate_step(da,dz)
        assert not any(values[:2])
        if n==2:
            assert not values[2]
    obstruction = 1013600596*u**2-13340570186*u+39119401879
    assert 131072*values[2] == obstruction
    assert int(cubic.resultant(obstruction))%101 == 41


if __name__ == "__main__":
    rows = sample_constraints()
    verify_tangent(rows)
    lift_tangents(rows)
    print("Double translation: the three simple tangents all fail at fourth order.")
