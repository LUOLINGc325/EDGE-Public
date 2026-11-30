"""Exact elimination in a regular fibre of the spatial magnetic-axis equations."""

from functools import lru_cache
from math import prod

from flint import nmod_mat, nmod_mpoly_ctx

from planar_axis_certificate import names, relation, ring as physical_ring, torsions
from spatial_arclength_certificate import arclength, reduced_rows


PRIME = 1009
ring = nmod_mpoly_ctx.get(("q", "u", "v"), PRIME)
q, u, v = ring.gens()


def evaluate(row, images):
    @lru_cache(None)
    def power(index, exponent):
        return images[index] ** exponent

    result = ring.constant(0)
    for key, coefficient in row.to_dict().items():
        scalar = int(coefficient.numerator) * pow(int(coefficient.denominator), -1, PRIME)
        factors = []
        for index, raw_exponent in enumerate(key):
            exponent = int(raw_exponent)
            if not exponent:
                continue
            if isinstance(images[index], int):
                scalar = scalar * pow(images[index], exponent, PRIME) % PRIME
                if not scalar:
                    break
            else:
                factors.append(power(index, exponent))
        if scalar:
            result += scalar * prod(factors)
    return result


def physical_prolongations():
    rows = reduced_rows()
    null_directions(rows)
    first, second, constraint = rows
    radial = arclength(first)
    systems = [(radial, second, constraint)]
    for _ in range(3):
        systems.append(tuple(map(arclength, systems[-1])))
    return first, systems


def null_directions(rows):
    start = names.index("tau")
    unit = torsions[-1]

    def reduce_complex(poly):
        return (poly % (unit*unit+1)) % relation

    def dot(poly):
        return reduce_complex(poly.derivative(3)+unit*poly.derivative(start))

    def pure_first_derivatives(row, degree):
        terms = {}
        for key, coefficient in row.to_dict().items():
            if key[4]+key[start+1]!=degree or any(key[5:9]) or any(key[start+2:]):
                continue
            image = list(key)
            image[-1] += image[start+1]
            image[4] = image[start+1] = 0
            k = tuple(image)
            terms[k] = terms.get(k, 0)+coefficient
        return reduce_complex(physical_ring.from_dict(terms))

    b, c, g = (pure_first_derivatives(row, j)/f for row, j, f in zip(rows, (1,2,3), (16,16,32)))
    assert not reduce_complex(g-4*unit*dot(b))
    assert not reduce_complex(dot(dot(b))-unit*dot(c))


def fibre_norms(first, systems, profiles):
    # a=1, w=2, p=1, tau=1+m. Thus V=(1,0) before differentiating.
    start = names.index("tau")
    images = [0] * len(names)
    images[:5] = [1, 1, 2, 1, u]
    images[9:start] = profiles
    images[start:start+3] = [1+profiles[1], v, q]
    inverse = pow(16, -1, PRIME)
    images[5] = -inverse * evaluate(first, images)
    residuals = []
    for index, (radial, transverse, constraint) in enumerate(systems):
        next_p = -inverse * evaluate(radial, images)
        extra = 0
        if index<3:
            images[6+index] = next_p
        else:
            # Arclength in the base ring ends at p5. Restore the missing p6 term of T'''.
            # The p6 coefficient in the transverse equation is zero at V=(1,0).
            extra = next_p * evaluate(systems[2][2].derivative(8), images)
        images[start+3+index] = inverse * evaluate(transverse, images)
        residuals.append(evaluate(constraint, images)+extra)
    equation = residuals[0]
    assert equation.degrees()[0] == 2
    norms = [equation.resultant(other, 0) for other in residuals[1:]]
    return norms


def top_form(poly):
    degree = poly.total_degree()
    return ring.from_dict({k:c for k,c in poly.to_dict().items() if sum(k)==degree})


def projective_gradient(poly, root):
    degree = poly.total_degree()
    angular, radial = 0, 0
    for key, coefficient in poly.to_dict().items():
        a,b = map(int, key[1:])
        if a+b==degree and a:
            angular += int(coefficient)*a*pow(root, a-1, PRIME)
        if a+b==degree-1:
            radial += int(coefficient)*pow(root, a, PRIME)
    return angular % PRIME, radial % PRIME


def curvature_leading_form(row, degree):
    start = names.index("tau")
    terms = {}
    for key,coefficient in row.to_dict().items():
        jets = sum((j+1)*n for j,n in enumerate(key[3:9]))
        jets += sum((j+1)*n for j,n in enumerate(key[start:]))
        weight = key[0]-key[1]+2*(key[2]+jets)
        assert weight<=2*degree
        if weight==2*degree:
            assert not any(key[9:start])
            terms[key] = coefficient
    return physical_ring.from_dict(terms)


def check_empty_fibre(norms, jacobians):
    one, two, three = norms
    assert [f.total_degree() for f in norms] == [8, 10, 12]
    assert one.gcd(two) == ring.constant(1)
    assert top_form(one).gcd(top_form(two)) == u*u+v*v
    for root, expected in zip((469,540),jacobians):
        angular1,radial1 = projective_gradient(one,root)
        angular2,radial2 = projective_gradient(two,root)
        assert (root*root+1) % PRIME == 0
        assert (angular1*radial2-angular2*radial1) % PRIME == expected
    eliminants = [f.resultant(g,1) for f,g in ((one,two),(one,three),(two,three))]
    assert eliminants[0].gcd(eliminants[1]).gcd(eliminants[2]) == ring.constant(1)


def configuration_minor(norms):
    """Choose one minor that defines a nonzero relation for every fixed profile."""
    degree = 28
    indices = [(i,j) for i in range(degree+1) for j in range(degree-i+1)
               if (i,j) not in ((0,degree),(1,degree-1))]
    index = {term:n for n,term in enumerate(indices)}
    columns = []
    for norm in norms:
        shift = degree-int(norm.total_degree())
        coeffs = [(int(k[1]),int(k[2]),int(c)) for k,c in norm.to_dict().items()]
        for i in range(shift+1):
            for j in range(shift-i+1):
                column = [0]*len(indices)
                for a,b,c in coeffs:
                    target = index.get((i+a,j+b))
                    if target is not None:
                        column[target] = c
                columns.append(column)
    matrix = nmod_mat(len(indices),len(columns),[x for values in zip(*columns) for x in values],PRIME)
    reduced,rank = matrix.rref()
    assert (matrix.nrows(),matrix.ncols(),rank)==(433,574,433)
    pivots = [next(j for j in range(matrix.ncols()) if reduced[i,j]) for i in range(rank)]
    minor = nmod_mat(rank,rank,[matrix[i,j] for i in range(rank) for j in pivots],PRIME)
    assert int(minor.det())==32
    return pivots


def verify():
    first, systems = physical_prolongations()
    for profiles in ([0]*12, [2, 1, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]):
        check_empty_fibre(fibre_norms(first, systems, profiles), (599,346))
    leading = curvature_leading_form(first,4)
    leading_systems = [tuple(curvature_leading_form(row,degree+j) for row,degree in zip(system,(5,5,7)))
                       for j,system in enumerate(systems)]
    norms = fibre_norms(leading, leading_systems, [0]*12)
    check_empty_fibre(norms, (811,105))
    configuration_minor(norms)
    print("Free spatial axis: profile-independent physical limit has empty generic configuration fibre.")


if __name__ == "__main__":
    verify()
