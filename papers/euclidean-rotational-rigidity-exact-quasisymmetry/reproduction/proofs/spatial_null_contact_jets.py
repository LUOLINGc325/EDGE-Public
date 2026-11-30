"""Physical curvature-scale equations near the regular null family, through weight six."""

from collections import defaultdict
from math import comb

from flint import fmpq_mpoly_ctx

from planar_axis_certificate import names, relation, ring as physical
from spatial_contact_certificate import physical_strain_rows, torsion_index
from spatial_null_first_correction import equivalent_rows, framed
from spatial_null_valuation_certificate import weight_part


ORDER = 6
PROFILES = ("A", "m", "k1", "h12", "H03", "h04")
PARAM_NAMES = ("A", "m", "k1", "h12", "h03", "h04")
WEIGHTS = (1, 2, 2, 2, 2, 3)
chart = fmpq_mpoly_ctx.get(("L","iL","D","iD","h","E","u","v","q","N",*PROFILES))
L, iL, D, iD, h, E, u, v, q, N, A, m, k1, h12, H03, h04 = chart.gens()
zero, one = chart.constant(0), chart.constant(1)
frame = fmpq_mpoly_ctx.get(("W","L","iL","N","rho","beta","d","c","j","f","h","E",*PROFILES))


def weight(exponents):
    return sum(a*b for a,b in zip(WEIGHTS,exponents[4:10]))


def truncate(poly):
    """Reduce reciprocal pairs and retain the weighted normal jet."""
    terms = {}
    for exponents,c in poly.to_dict().items():
        if weight(exponents) > ORDER:
            continue
        e = list(exponents)
        for j in (0,2):
            shared = min(e[j],e[j+1])
            e[j] -= shared
            e[j+1] -= shared
        key = tuple(e)
        terms[key] = terms.get(key,0)+c
    return chart.from_dict(terms)


def weights_at_null(dist):
    """Return (binomial index, E power, h power, N power, inverse-2L power)."""
    if dist < 2:
        for n in range((ORDER-2*dist)//3+1):
            yield n,dist,0,n,0
        return
    if 1+2*(dist-2) <= ORDER:
        yield 0,dist-2,1,0,0
    for n in range((ORDER-2*dist)//3+1):
        for j in range(1,n+2):
            yield j,dist,0,n,n+2-j


def physical_row(raw, height, phase):
    """Extend P/J using its value at N=0, then set x=1 and epsilon=sigma*E."""
    real, imag = {}, {}
    raw = raw % relation
    for dist in range(5):
        groups = defaultdict(dict)
        for exponents,c in weight_part(raw,height-dist).to_dict().items():
            e = list(exponents)
            profile = tuple(e[9:torsion_index])
            e[9:torsion_index] = [0]*len(profile)
            groups[profile][tuple(e)] = c
        for profile,group in groups.items():
            factors = dict(zip(names[9:torsion_index],profile))
            pex = tuple(factors[key] for key in PARAM_NAMES)
            numerator,pad = framed(physical.from_dict(group),dist<2)
            parts = ({},{})
            for j, ep, hp, np, inverse in weights_at_null(dist):
                for a,c in numerator.to_dict().items():
                    if a[3] < j:
                        continue
                    # M=sigma*(L-N), omega=-sigma*beta, d_phys=-sigma*d, h03=sigma*H03.
                    power = -int(a[0])+pad+int(a[3]-a[5]-a[8]-a[10])+phase+ep+factors["h03"]
                    key = (a[1],a[2]+a[3]-j,inverse,np,a[4],a[5],a[8],a[7],a[9],a[10],hp,ep)+pex
                    value = c*comb(int(a[3]),j)*(-1)**((power//2+j) % 2)/2**inverse
                    part = parts[power % 2]
                    part[key] = part.get(key,0)+value
            for target,part in zip((real,imag),parts):
                for key,c in part.items():
                    if c:
                        assert all(not n or name in PARAM_NAMES for name,n in factors.items())
                        target[key] = target.get(key,0)+c
    assert not frame.from_dict(imag)
    return frame.from_dict(real)


def substitute_jets(row, base, jets):
    """Collect the three highest jet powers before making polynomial substitutions."""
    groups = defaultdict(dict)
    for exponents,c in row.to_dict().items():
        e = list(exponents)
        powers = tuple(e[7:10])
        e[7:10] = [0,0,0]
        groups[powers][tuple(e)] = c
    total = zero
    for powers,terms in groups.items():
        if any(n and not z for n,z in zip(powers,jets)):
            continue
        result = truncate(frame.from_dict(terms).compose(*base))
        for j,n in enumerate(powers):
            for _ in range(int(n)):
                result = truncate(result*jets[j])
        total += result
    return truncate(total)


def projected_system():
    W = D+1-4*L
    rho0 = L*(W+1)*iD*((m*m+3*H03)*h-1)
    beta0 = rho0+2*(L+1)
    angle0 = 4*(rho0*(L+1)-L*(L+1)+W-L)
    rho,beta,angle = rho0+u,beta0+v,angle0+q
    base = (W,L,iL,N,rho,beta,angle,zero,zero,zero,h,E,A,m,k1,h12,H03,h04)
    rows = [physical_row(raw,ht,phase) for raw,ht,phase
            in zip(equivalent_rows(physical_strain_rows()),(4,5,7),(0,1,1))]
    assert rows[0].derivative(7) == -16 and rows[1].derivative(9) == 16

    dx = 2*(W-L)
    dl = rho*L-beta*(L-N)-L*dx
    dw = W*W+1+2*(L-N)-A*E*E-W*dx
    dD = 4*dl+dw
    flow = [truncate(p) for p in
            (dl,-iL*iL*dl,dD,-iD*iD*dD,-2*rho*h,-dx*E,zero,zero,zero,(rho+beta-dx)*N)]

    def along(poly):
        return truncate(sum((poly.derivative(i)*f for i,f in enumerate(flow) if f),zero))

    radial = substitute_jets(rows[0],base,(zero,zero,zero))/16
    assert not radial.derivative(8)
    flow[6] = truncate(radial-rho*rho-beta*beta-rho*dx-along(rho0))
    flow[7] = truncate(angle-2*rho*beta-beta*dx-along(beta0))
    third = truncate(along(radial)+(2*dx+rho)*radial+beta*angle)
    angular = -substitute_jets(rows[1],base,(radial,third,zero))/16
    flow[8] = truncate(angular-beta*radial-rho*angle-2*dx*angle-along(angle0))
    residual = -substitute_jets(rows[2],base,(radial,third,angular))/32
    for i,f in enumerate(flow[4:]):
        assert all(weight(e)>=WEIGHTS[i] for e in f.to_dict())
    return flow,residual


def physical_constraints():
    """Projective arclength derivatives preserve the normal filtration."""
    def bands(poly):
        parts = [{} for _ in range(ORDER+1)]
        for e,c in poly.to_dict().items():
            parts[weight(e)][e] = c
        return [chart.from_dict(part) for part in parts]

    flow, residual = projected_system()
    speeds = [bands(f) for f in flow]
    rows = [residual]
    for _ in range(5):
        out = [zero]*(ORDER+1)
        for w,g in enumerate(bands(rows[-1])):
            for i,parts in enumerate(speeds):
                derivative = g.derivative(i)
                if not derivative:
                    continue
                degree = w-(WEIGHTS[i-4] if i>=4 else 0)
                for j,f in enumerate(parts):
                    if f and degree+j<=ORDER:
                        out[degree+j] += derivative*f
        rows.append(sum((truncate(p) for p in out),zero))
    return rows
