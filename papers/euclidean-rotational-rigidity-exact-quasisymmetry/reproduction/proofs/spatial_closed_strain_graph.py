"""The two physical curl rows on the rising and falling parts of a closed curvature orbit."""

from collections import defaultdict

from flint import fmpq, fmpq_mpoly_ctx, fmpq_poly, nmod_mat

from planar_axis_certificate import names
from spatial_contact_certificate import physical_strain_rows, torsion_index


profile_names = names[9:torsion_index]
ring = fmpq_mpoly_ctx.get(("z","iz","p","P","b","q","u","v","j","k",*profile_names))
variables = ring.gens()
z,iz,p,P,b,q,u,v,j,k = variables[:10]
profile = dict(zip(profile_names,variables[10:]))
A,m = profile["A"],profile["m"]
chi = -2*A*profile["k1"]+4*A*m+2*profile["h12"]-4
zero,one = ring.constant(0),ring.constant(1)


def reduce_relations(poly):
    """Use z*iz=1 and p^2=P without dividing by the curvature speed."""
    terms = {}
    for key,coef in poly.to_dict().items():
        powers = list(key)
        shared = min(powers[0],powers[1])
        powers[0] -= shared
        powers[1] -= shared
        powers[3] += powers[2]//2
        powers[2] %= 2
        key = tuple(powers)
        terms[key] = terms.get(key,0)+coef
    return ring.from_dict(terms)


def substitute(poly, replacements):
    return poly.compose(*(replacements.get(i,value) for i,value in enumerate(variables)))


def physical_frame_row(raw, images, nil):
    """Apply both strain jet lists to a raw row with z equal to the squared frame scale."""
    terms = {}
    for key,coef in raw.to_dict().items():
        powers = list(key)
        exponent = powers[0]-powers[1]
        assert not exponent%2 and not any(powers[7:9]) and not any(powers[torsion_index+4:])
        powers[:2] = [max(0,exponent//2),max(0,-exponent//2)]
        key = tuple(powers)
        terms[key] = terms.get(key,0)+coef
    padding = [nil]*(len(raw.context().names())-len(images))
    return raw.context().from_dict(terms).compose(*images,*padding)


def graph_rows():
    rate = P+A+(b*b-1)*z*z+2*z*q
    velocities = (2*z*p,-2*iz*p,rate,2*p*rate,zero,2*p*u,2*p*v,2*p*j,2*p*k)

    def derivative(poly):
        return reduce_relations(sum((poly.derivative(i)*speed for i,speed in enumerate(velocities)),zero))

    left,right = [b*z],[q]
    for _ in range(3):
        left.append(derivative(left[-1]))
        right.append(derivative(right[-1]))
    rows = []
    for raw in physical_strain_rows()[:2]:
        images = [z,iz,p+b*z,*left,zero,zero,*variables[10:],*right]
        row = reduce_relations(physical_frame_row(raw,images,zero))
        rows.append((substitute(row,{2:zero}),row.derivative(2)))
    return rows


def curvature_band(poly, weight):
    def degree(a):
        return a[0]-a[1]+2*a[3]+sum(a[5:10])
    terms = poly.to_dict()
    assert all(degree(a)<=weight for a in terms)
    return ring.from_dict({a:c for a,c in terms.items() if degree(a)==weight})


def pole_coefficients(even, second):
    assert even.derivative(3) == (chi*iz-144*b*b*z*z-16*q*u-64*q*v-64*u*u)
    independent = substitute(even,{3:zero})
    upper = ring.from_dict({a:c for a,c in independent.to_dict().items() if sum(a[5:10])>=2})
    assert upper == (24*z*q**3-64*z*q*q*u
                     +(-16*z*z+8*b*b*z*z-16*z*m-4*A)*q*q
                     +(32*z*z-32*b*b*z*z-32*A)*q*u)
    for row,degree,want in ((even,2,4*q*q*(78*q+35*A)),
                            (second,3,8*q**3*(1014*q+451*A)/3)):
        terms = row.to_dict()
        weights = {a:a[0]-a[1]-sum(a[5:10]) for a in terms}
        assert min(weights.values()) == -degree
        band = ring.from_dict({a:c for a,c in terms.items() if weights[a]==-degree})
        assert substitute(band,{0:one,1:one,3:-A-2*q,6:-q,7:q,8:-q,9:q}) == want

    at_linear_infinity = {0:one,1:one,3:2*q-1,4:zero,6:q,7:q,8:q,9:q}
    assert substitute(curvature_band(even,4),at_linear_infinity) == 8*q*q*(20-41*q)
    assert substitute(curvature_band(second,5),at_linear_infinity) == q*q*(1072*q*q-17344*q+8448)/3


def polynomial_sample(poly):
    """Set z=q=1 after Euler differentiation and retain the free first derivative u."""
    coefficients = defaultdict(lambda:fmpq(0))
    for a,value in poly.to_dict().items():
        assert not any(a[2:5]) and not any(a[7:])
        coefficients[int(a[6])] += value
    return fmpq_poly([coefficients[n] for n in range(max(coefficients)+1)])


def algebraicity_at_zero_slope(even, second):
    D = substitute(even,{4:zero,variables.index(profile["h03"]):zero,
                        variables.index(profile["h13"]):zero})
    F = substitute(second,{4:zero,variables.index(profile["h03"]):zero,
                          variables.index(profile["h13"]):zero})
    assert D.derivative(7) == -64*P*q and not F.derivative(7).derivative(7)
    K,remainder = divmod(reduce_relations(F*D.derivative(7)-D*F.derivative(7)),P)
    assert not remainder and not K.derivative(7)
    B,C = K.derivative(3),substitute(K,{3:zero})
    assert K == P*B+C and B.degrees()[6]<=2 and not C.derivative(6)
    D0,D2 = substitute(D,{3:zero}),substitute(D.derivative(3),{7:zero})
    assert D == -64*P*q*v+P*D2+D0 and D2.degrees()[6]<=2
    assert D0.derivative(6) == -32*q*(A-z*z+2*z*q)

    # For a fixed profile the terms of highest curvature weight do not depend on that profile.
    D = curvature_band(D,4)
    K = curvature_band(K,6)
    B,C = K.derivative(3),substitute(K,{3:zero})
    D0,D2 = substitute(D,{3:zero}),substitute(D.derivative(3),{7:zero})
    L = 64*q*C
    V = reduce_relations(C*D2-B*D0)
    force = -z*z+2*z*q

    def field(poly):
        return reduce_relations(L*(z*poly.derivative(0)-iz*poly.derivative(1)+u*poly.derivative(5))
                                +V*poly.derivative(6))

    constraint = reduce_relations(-field(C)*B+C*field(B)+L*C*B-L*force*B*B)
    first,second = polynomial_sample(constraint),polynomial_sample(field(constraint))
    assert polynomial_sample(C) == 12032
    assert first.degree()==3 and second.degree()==5
    first = first/first.leading_coefficient()
    second = second/second.leading_coefficient()
    assert first.gcd(second)==1
    resultant = first.resultant(second)
    assert int(resultant.p)*pow(int(resultant.q),-1,101)%101==95


def unrestricted_zero_strain(rows):
    """Eliminate a general torsion jet without identifying the two signs of p."""
    def cancel_length(poly):
        return substitute(reduce_relations(poly),{3:p*p})

    (even,odd),(second,second_odd) = rows
    odd,second_odd = (substitute(row,{4:zero}) for row in (odd,second_odd))
    for row,small,large in ((odd,-1,1),(second_odd,-2,2)):
        powers = row.to_dict()
        assert all(a[0]-a[1]-sum(a[5:10])>=small for a in powers)
        assert all(a[0]-a[1]+2*a[3]+sum(a[5:10])<=large for a in powers)
    D = cancel_length(substitute(even,{4:zero})+p*odd)
    F = cancel_length(substitute(second,{4:zero})+p*second_odd)
    assert D.derivative(7)==-64*p*p*q
    K,rem = divmod(cancel_length(F*D.derivative(7)-D*F.derivative(7)),p*p)
    assert not rem and not any(K.derivative(i) for i in (7,8,9))
    terms = {}
    # The u slot now represents S=p*Eq, an arclength derivative regular at a turn.
    for powers,coef in K.to_dict().items():
        key = list(powers)
        key[2] -= key[6]
        assert key[2]>=0 and key[2]+key[6]<=2
        terms[tuple(key)] = coef
    conic = ring.from_dict(terms)
    multiplier = 32*q
    force = A-z*z+2*z*q
    independent = substitute(D,{2:zero,6:zero,7:zero})
    assert substitute(D,{2:zero,7:zero}).derivative(6)==-32*q*force
    speeds = {0:2*z*p*multiplier,1:-2*iz*p*multiplier,2:(p*p+force)*multiplier,
              5:2*u*multiplier,6:16*p*q*u-64*u*u+chi*p*p*iz+independent+p*odd}

    def band(poly,degree):
        def weight(a):
            return a[0]-a[1]+a[2]+a[5]+2*a[6]
        terms = poly.to_dict()
        assert all(weight(a)<=degree for a in terms)
        highest = {a:c for a,c in terms.items() if weight(a)==degree}
        assert all(not any(a[7:]) for a in highest)
        return ring.from_dict(highest)

    conic = band(conic,6)
    order = {0:1,1:-1,2:1,5:1,6:2}
    leading = {i:band(speed,order[i]+2) for i,speed in speeds.items()}
    equations = [conic]
    for _ in range(2):
        equations.append(cancel_length(sum((equations[-1].derivative(i)*speed
                                             for i,speed in leading.items()),zero)))

    # At z=q=1, degree-seven homogeneous monomials in p,S,h span a 36-dimensional space.
    # Rank over a prime field gives a full-rank rational minor.
    monomials = [(a,b) for a in range(8) for b in range(8-a)]
    matrix = []
    prime = 1009
    for degree,row in zip((2,3,4),equations):
        sample = substitute(row,{0:one,1:one,5:one})
        terms = {(a[2],a[6]):int(c.p)*pow(int(c.q),-1,prime)%prime for a,c in sample.to_dict().items()}
        assert all(a+b<=degree for a,b in terms)
        for i in range(8-degree):
            for j in range(8-degree-i):
                matrix.append([terms.get((a-i,b-j),0) for a,b in monomials])
    assert len(matrix)==46 and nmod_mat(matrix,prime).rank()==36


def verify():
    rows = graph_rows()
    (even,odd),(second,second_odd) = rows
    assert odd == (88*z**3*b**3+16*z*z*b*(u-q)+8*z*b*q*(q+10*u)-8*z*b*m*m
                   +12*iz*A*profile["h03"]+(2*chi+1)*b+24*q*profile["h03"])
    assert substitute(second_odd,{4:zero,variables.index(profile["h03"]):zero}) == 6*iz*profile["h13"]
    pole_coefficients(even,second)
    algebraicity_at_zero_slope(even,second)
    unrestricted_zero_strain(rows)


if __name__ == "__main__":
    verify()
    print("Physical graph identities, pole obstructions, and the unrestricted 36-dimensional span verified.")
