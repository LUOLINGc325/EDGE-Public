"""Necessary balances of a fast torsion pole from the three original physical rows."""

from collections import defaultdict

from flint import fmpq, fmpq_mpoly_ctx

from spatial_contact_certificate import physical_strain_rows
from spatial_null_contact_jets import physical_row
from spatial_null_first_correction import equivalent_rows


ring = fmpq_mpoly_ctx.get(("W","L","r","B","d","P","V","chi","A","m","k1","H03","h04",
                           "E","delta","c","j","f"))
W,L,r,B,d,P,V,chi,A,m,k1,H03,h04,E,delta,c,j,f = variables = ring.gens()
zero, one = ring.constant(0), ring.constant(1)
MAX_DELTA = 3


def truncate(poly, degree=MAX_DELTA):
    return ring.from_dict({powers:v for powers,v in poly.to_dict().items() if powers[14] <= degree})


def replace(poly, images, degree=MAX_DELTA):
    return truncate(poly.compose(*(images.get(i,v) for i,v in enumerate(variables))),degree)


def along(poly, rates, degree=MAX_DELTA):
    return truncate(sum((poly.derivative(i)*rate for i,rate in enumerate(rates) if rate),zero),degree)


def normalized_rows(degree, quadratic_only):
    """Retain the leading rows and the two characteristic forcings at t=N=0.

    The fast time factor is delta*E. The quadratic forcing k and the cubic
    forcing s enter through P=e^2*k/delta and V=e*s/delta, with e=delta*E.
    """
    base = (W,L,one,zero,r,B,d,c,j,f,one,one)
    full = base + (A,m,k1,2+chi/2+A*k1-2*A*m,H03,h04)
    reference = base + (zero,one,zero,zero,zero,zero)
    rows = []
    for raw,height,phase,max_order in zip(equivalent_rows(physical_strain_rows()),
                                          (4,5,7),(0,1,1),(2,3,4)):
        frame = physical_row(raw,height,phase)
        groups = defaultdict(dict)
        for powers,value in frame.to_dict().items():
            if powers[3] or (powers[10],powers[11]) not in ((0,0),(1,0),(1,1)):
                continue
            assert not powers[2]
            jet_order = (powers[4]+powers[5]+2*(powers[6]+powers[7])
                         +3*(powers[8]+powers[9]))
            groups[powers[10],powers[11],max_order-jet_order][powers] = value

        row = zero
        for (forced,third,deficit),terms in groups.items():
            cost = 2-third if forced else 0
            power = deficit-cost
            if power+forced > degree or (quadratic_only and third):
                continue
            # The entire pure quadratic row is eta times its m=1 reference.
            images = reference if forced and not third else full
            band = frame.context().from_dict(terms).compose(*images)
            if not band:
                continue
            assert power >= 0
            forcing = (V if third else P) if forced else one
            time_factor = one if quadratic_only else E**power
            row += forcing*delta**(power+forced)*time_factor*band
        rows.append(row)
    return rows


def physical_remainders(degree=MAX_DELTA, quadratic_only=False):
    radial_row, angular_row, last_row = normalized_rows(degree,quadratic_only)
    scale = delta if quadratic_only else delta*E
    dx = 2*scale*(W-L)
    rates = [scale*(W*W+1+2*L)-W*dx, L*(r-B-dx),zero,
             d-2*r*B-dx*B,zero,-2*r*P,(-2*r-dx)*V]
    assert radial_row.derivative(15) == -16 and angular_row.derivative(17) == 16
    radial = (radial_row+16*c)/16
    rates[2] = truncate(radial-r*r-B*B-r*dx,degree)
    third = truncate(along(radial,rates,degree)+(2*dx+r)*radial+B*d,degree)
    jets = {15:radial,16:third,17:zero}
    angular = -replace(angular_row,jets,degree)/16
    rates[4] = truncate(angular-B*radial-r*d-2*dx*d,degree)
    jets[17] = angular
    result = [-replace(last_row,jets,degree)/32]
    for _ in range(3):
        result.append(along(result[-1],rates,degree))
    return result


def check_simple_translation(constraints):
    """Evaluate the second-order compatibility after solving the first three equations."""
    local = fmpq_mpoly_ctx.get(("q",))
    q, = local.gens()
    sample = [local.constant(0) for _ in variables]
    sample[:6] = [local.constant(2),local.constant(1),local.constant(1),
                  -1+fmpq(2443,480)*q+fmpq(694708217,353894400)*q*q,
                  fmpq(673,80)*q-fmpq(11467913,11796480)*q*q,
                  fmpq(-4,45)-fmpq(145669,103680)*q]
    sample[13],sample[14] = local.constant(1),q
    residues = []
    for row,degree in zip(constraints,(4,4,5,6)):
        unforced = replace(row,{6:zero,13:one})
        assert all(not unforced.derivative(i) for i in range(7,13))
        assert all(a[2]+a[3]+2*a[4]+a[5]+a[14] == degree
                   for a in unforced.to_dict())
        residues.append(row.compose(*sample) % q**3)
    assert residues == [0,0,0,fmpq(214448,45)*q*q]


def verify():
    rows = physical_remainders()
    straight = {3:-r,4:zero,14:zero}
    rotation = {2:zero,4:zero,14:zero}

    def line(poly):
        return replace(poly,straight)

    R = rows[0]
    piv_d, piv_b, source = (line(R.derivative(i)) for i in (4,3,14))
    assert piv_d == -4*r*r and piv_b == 8*r**3
    angular_pivots, variations, rotation_jacobian = [], [], []
    U = W+1
    rotating_root = {2:zero,3:3*P*U/2,4:zero,13:one,14:zero}
    assert replace(R.derivative(14),rotating_root) == -27*P**3*U**3/4
    constraints = [R]
    for n in range(3):
        remainder, unused = divmod(rows[n+1]+(8+2*n)*r*rows[n],delta)
        constraints.append(remainder)
        assert not unused and not line(remainder)
        if n == 0:
            assert replace(remainder,rotation) == L*B**3*(2*B*E-3*U*P)/2
        assert not replace(remainder,rotating_root)
        rotation_jacobian.append([replace(remainder.derivative(i),rotating_root) for i in (2,3,4)])
        normal_d = line(remainder.derivative(4))
        angular_pivots.append(piv_d*line(remainder.derivative(3))-piv_b*normal_d)
        variations.append(piv_d*line(remainder.derivative(14))-source*normal_d)

    assert angular_pivots[0] == -128*L*r**4*(4*r*E-U*P)
    for slope in angular_pivots+variations:
        assert not (replace(slope,{13:one,6:zero}) % (4*r-U*P))
    determinant = angular_pivots[0]*variations[1]-angular_pivots[1]*variations[0]
    assert determinant == 1536*L**3*r**8*(4*r*E-U*P)**2*(4*r*E+15*U*P)
    third = angular_pivots[0]*variations[2]-angular_pivots[2]*variations[0]
    assert third == -4*r*determinant
    a,b,c = rotation_jacobian
    angular_det = (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])
                   +a[2]*(b[0]*c[1]-b[1]*c[0]))
    assert angular_det == 177147*P**11*L**2*U**11/512
    check_simple_translation(constraints)


if __name__ == "__main__":
    verify()
    print("Fast contact balances, the rotation obstruction, and the simple translation obstruction verified.")
