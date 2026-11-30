"""Exact Newton faces when the trace is constant and the flux Hessian has rank one."""
from collections import defaultdict
from functools import lru_cache

from flint import fmpq_mpoly_ctx

from planar_axis_certificate import relation
from spatial_contact_certificate import physical_strain_rows, torsion_index
from spatial_null_first_correction import equivalent_rows
from spatial_vertical_transport import profile_names

ring = fmpq_mpoly_ctx.get(("d", "c", "a", *profile_names))
d, c, a, *profiles = ring.gens()
zero, one = ring.constant(0), ring.constant(1)


def leading_jets(coefficient, exponent):
    jets = [coefficient]
    for order in range(3):
        jets.append(-d*c*(exponent+order*(1-a))*jets[-1])
    return jets


def trace_faces():
    images = (d, *leading_jets(d*c, 1-a), *leading_jets(-d**2*c/2, -a), *profiles)

    @lru_cache(None)
    def image(powers):
        if not any(powers):
            return one
        j = next(i for i, power in enumerate(powers) if power)
        previous = list(powers)
        previous[j] -= 1
        return image(tuple(previous))*images[j]

    faces = []
    for row in equivalent_rows(physical_strain_rows())[:2]:
        terms = defaultdict(list)
        for powers, coefficient in (row % relation).to_dict().items():
            k = tuple(map(int, powers))
            if any(k[9+profile_names.index(name)] for name in ("A", "h30")):
                continue
            shear = k[2]
            lj, mj = k[3:7], k[torsion_index:torsion_index+4]
            q = k[0]-k[1]+shear+sum((j+1)*l+j*m for j,(l,m) in enumerate(zip(lj,mj)))
            b = -sum((j+1)*(l+m) for j,(l,m) in enumerate(zip(lj,mj)))
            powers = (shear, *lj, *mj, *k[9:torsion_index])
            terms[q,b].append((coefficient, powers))
        faces.append(terms)

    def value(rows, keys):
        return sum((coefficient*image(powers) for key in keys for coefficient,powers in rows[key]),zero)

    first, second = faces
    # Linear weights attain their extreme differences at one of the two endpoints.
    assert all(q >= 0 and q+b >= -2 for q,b in first)
    assert {key for key in first if key[0] == 0 and sum(key) == -2} == {(0,-2)}
    assert value(first, [(0,-2)]) == d**2*c**2*(1-a)
    bottom = min(q+b for q,b in second)
    assert {key for key in second if sum(key) == bottom} == {(0,-3),(2,-5)}
    last = value(second, [(0,-3),(2,-5)]).subs({"a": 1})
    assert last == 9*d**4*c**3/2
    print("0<a<1: first-row residue d²c²(1-a); a=1: second-row residue 9d⁴c³/2", flush=True)

def constant_ratio_rows():
    """Extract Laurent coefficients on w²=2Ez−z²−A with the exact arclength derivative."""
    source = fmpq_mpoly_ctx.get(("w", "z", "iz", "E", "f", *profile_names))
    w, z, iz, energy, ratio, *parameters = source.gens()
    data = dict(zip(profile_names, parameters))
    A, m, k1, h12, h03, h13, h30 = [data[k] for k in ("A","m","k1","h12","h03","h13","h30")]
    conic = w**2-2*energy*z+z**2+A

    def reduce(poly):
        return (poly % conic) % (z*iz-1)

    def jets(base):
        values = [base]
        for _ in range(3):
            b = values[-1]
            values.append(reduce(2*(1-ratio)*(z*w*b.derivative(1)-iz*w*b.derivative(2)
                                               +z*(energy-z)*b.derivative(0))))
        return values

    images = (w, *jets(ratio*w), *jets(ratio*(z-energy)), *parameters)

    @lru_cache(None)
    def image(powers):
        if not any(powers):
            return source.constant(1)
        j = next(i for i, power in enumerate(powers) if power)
        previous = list(powers)
        previous[j] -= 1
        return reduce(image(tuple(previous))*images[j])

    rows = []
    for raw in equivalent_rows(physical_strain_rows())[:2]:
        poly = source.constant(0)
        for powers, coeff in (raw % relation).to_dict().items():
            k = tuple(map(int, powers))
            exponent, parity = divmod(k[0]-k[1],2)
            assert not parity
            product = image((k[2], *k[3:7], *k[torsion_index:torsion_index+4], *k[9:torsion_index]))
            poly += coeff*(z if exponent >= 0 else iz)**abs(exponent)*product
        groups = defaultdict(dict)
        for powers, coeff in reduce(poly).to_dict().items():
            key = (int(powers[0]), int(powers[1]-powers[2]))
            groups[key][(0,0,0,*powers[3:])] = coeff
        rows.append({key:source.from_dict(v) for key,v in groups.items()})

    first, second = rows
    assert first[1,-1] == 12*A*h03
    assert first[0,-1] == -3*A*ratio-6*A*h12+9*A-6*h30
    assert second[1,-1].subs({"h03":0}) == 6*h13
    cubic = (-8*energy*(energy*ratio+m)**2+8*A*(energy*ratio**2+2*ratio*m+k1-2*m)
             -2*ratio-8*h12+17)
    assert first[0,1] == ratio*cubic
    print("Positive Hessian: h03=h13=0, fixed strain ratio, at most three candidate energies.")


if __name__ == "__main__":
    trace_faces()
    constant_ratio_rows()
