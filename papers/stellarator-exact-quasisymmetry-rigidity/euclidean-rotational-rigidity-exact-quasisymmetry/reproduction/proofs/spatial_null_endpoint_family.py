"""First physical variation along the entire regular characteristic family."""

from functools import lru_cache
from itertools import combinations

from flint import fmpq_mat, fmpq_mpoly_ctx

from planar_axis_certificate import names, relation
from spatial_contact_certificate import physical_strain_rows, torsion_index
from spatial_null_first_correction import equivalent_rows, resolved_endpoint_rows
from spatial_null_valuation_certificate import at_null, weight_part
from spatial_real_boundary_certificate import det


profile_terms = ((), ("h12",), ("A","k1"), ("A","m"), ("m","m","m"), ("m","h03"))
profiles = ({"m": 1}, {"m": 2}, {"m": 1, "h12": 1}, {"m": 1, "A": 1},
            {"m": 1, "A": 1, "k1": 1}, {"m": 1, "h03": 1})


def verify_source_span(rows):
    """The first-variation force column multiplied by eta is linear in six functions."""
    expected = {tuple(term.count(name) for name in names[9:torsion_index]) for term in profile_terms}
    support = set()
    for row, height in zip(equivalent_rows(rows), (4, 5, 7)):
        for part in at_null(weight_part(row % relation, height-3)):
            support.update(tuple(ex[9:torsion_index]) for ex in part.to_dict())
    assert support == expected
    samples = []
    for profile in profiles:
        values = []
        for term in profile_terms:
            value = 1
            for name in term:
                value *= profile.get(name, 0)
            values.append(value)
        samples.append(values)
    assert abs(fmpq_mat(samples).det()) == 7


def verify_double_factor(rows):
    """Cancel the two pivot columns over Q(i)(W,L) and verify the residual minors mod b²."""
    ring = fmpq_mpoly_ctx.get(("W", "L", "b", "sigma"))
    W, L, b, sigma = ring.gens()
    zero = ring.constant(0)

    def reduced(poly):
        return (poly % (b*b)) % (sigma*sigma+1)

    den, numerator = 4*L+W-1, L*(W+1)
    k = 1+den*b
    rho = numerator*b
    beta = rho+2*(L+1)
    angle = reduced((6*L*L+11*L+2*W*L-3*W-(4*L+1)*rho-4*rho*rho-k*numerator)/2)
    images = (-sigma,sigma,W,L,rho,-sigma*beta,-sigma*angle,k,zero,zero,zero,zero,zero,sigma)
    powers = {}

    def evaluate(poly):
        result = zero
        for exp, coefficient in poly.to_dict().items():
            term = ring.constant(coefficient)
            for j, power in enumerate(exp):
                if power:
                    key = (j, int(power))
                    if key not in powers:
                        powers[key] = reduced(images[j]**int(power))
                    term = reduced(term*powers[key])
                    if not term:
                        break
            result += term
        return reduced(result)

    matrix = [[evaluate(row.derivative(j)) for j in (4,5,6,12)] for row in rows]
    assert reduced(matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0]) % b

    def pivot_minor(j, column):
        a, d, g = matrix[0], matrix[1], matrix[j]
        return reduced((a[0]*d[1]-a[1]*d[0])*g[column]
                       +(a[1]*g[0]-a[0]*g[1])*d[column]
                       +(d[0]*g[1]-d[1]*g[0])*a[column])

    angular, forcing = [], []
    for j in range(2, 6):
        minor = pivot_minor(j, 2)
        assert not minor % b
        angular.append(minor.derivative(2))
        forcing.append(pivot_minor(j, 3) % b)
    assert angular[0]
    assert all(not reduced(angular[0]*f-a*forcing[0]) for a, f in zip(angular[1:], forcing[1:]))


def verify_profile_factor(physical):
    """Compare all fifteen first-variation minors on the entire characteristic family."""
    ring = fmpq_mpoly_ctx.get(("W","L","B"))
    W, L, B = ring.gens()
    zero, one = ring.constant(0), ring.constant(1)
    H = L*(W+1)
    rho = H*B
    forcing = 1+(4*L+W-1)*B
    beta = rho+2*(L+1)
    angle = (6*L*L+11*L+2*W*L-3*W-(4*L+1)*rho-4*rho*rho-forcing*H)/2
    images = (W,L,rho,beta,angle,forcing)

    @lru_cache(None)
    def power(j, exponent):
        return images[j]**exponent

    def evaluate(poly):
        # x=1, Z=-sigma, omega=-sigma*beta and Y=-sigma*angle.
        grouped = {}
        for e,c in poly.to_dict().items():
            if any(e[8:13]):
                continue
            phase = int(e[13]-e[0]+e[1]-e[5]-e[6]) % 4
            key = (tuple(map(int,e[2:8])),phase % 2)
            grouped[key] = grouped.get(key,0)+(-1)**(phase//2)*c
        parts = [zero,zero]
        for (exponents,phase),coeff in grouped.items():
            if coeff:
                term = ring.constant(coeff)
                for j,n in enumerate(exponents):
                    if n:
                        term *= power(j,n)
                parts[phase] += term
        return parts

    base = None
    for profile in profiles:
        rows = resolved_endpoint_rows(physical,profile)
        if base is None:
            angular = [[evaluate(row.derivative(j)) for j in (4,5,6)] for row in rows]
            phases = [next(j for j,value in enumerate(col) if value) for col in angular[0]]
            assert all(not col[1-phase] for row in angular for col,phase in zip(row,phases))
            real_columns = [[col[phase] for col,phase in zip(row,phases)] for row in angular]
            cofactors = {ix:det([real_columns[j] for j in ix],one) for ix in combinations(range(6),3)}

        mass, h03 = profile["m"], profile.get("h03",0)
        source = []
        for row in rows:
            real, imag = evaluate(row.derivative(12))
            source.append((mass**2*real+3*h03*imag, mass**2*imag-3*h03*real))
        if base is None:
            base = source
        A = profile.get("A",0)
        chi = 2*profile.get("h12",0)-2*A*profile.get("k1",0)+4*A*mass-4
        difference = [[41*v-(9-8*chi)*w for v,w in zip(row,base_row)] for row,base_row in zip(source,base)]
        for ix in combinations(range(6),4):
            for phase in range(2):
                minor = sum(((-1)**j*cofactors[ix[:j]+ix[j+1:]]*difference[i][phase]
                             for j,i in enumerate(ix)),zero)
                assert not minor


if __name__ == "__main__":
    physical = physical_strain_rows()
    verify_source_span(physical)
    verify_profile_factor(physical)
    print("All fifteen source minors have the exact profile factor (9-8*chi)/(41*eta).", flush=True)
    for profile in profiles:
        verify_double_factor(resolved_endpoint_rows(physical, profile))
        print("Unit double factor verified symbolically in W,L for", profile, flush=True)
