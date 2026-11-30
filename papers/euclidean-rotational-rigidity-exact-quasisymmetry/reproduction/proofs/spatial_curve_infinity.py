"""Exact Newton faces for algebraic spatial phase curves at z=infinity."""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction

from flint import fmpq_mpoly_ctx
import sympy as sp

from planar_axis_certificate import ia, names, relation, w as physical_w
from spatial_contact_certificate import physical_strain_rows, torsion_index
from spatial_null_first_correction import equivalent_rows
from spatial_vertical_transport import characteristic_rows, profile_names


def face(groups, weight, interior, vertices, rays=()):
    """Certify a maximal affine weight over a polygon or an unbounded cone."""
    heights = {key: weight(key, *interior) for key in groups}
    best = max(heights.values())
    active = [key for key, height in heights.items() if height == best]
    first = active[0]
    for key in groups:
        for v in vertices:
            assert weight(key, *v) <= weight(first, *v)
        for a, b in rays:
            x, y = interior
            assert weight(key, x+a, y+b)-heights[key] <= weight(first, x+a, y+b)-best
    return active


def physical_exponents(e):
    return ((e[0]-e[1])//2, e[2], sum(e[3:7]), sum(e[torsion_index:torsion_index+4]),
            sum(j*(e[3+j]+e[torsion_index+j]) for j in range(4)))


@lru_cache(None)
def grouped_rows(characteristic, corrected, degenerate):
    raw = characteristic_rows() if characteristic else equivalent_rows(physical_strain_rows())
    d, f, third = raw
    if corrected:
        if characteristic:
            z, iz, w, *_ = d.context().gens()
            f = (f+5*iz*w*w*d/3) % (z*iz-1)
        else:
            f = (f+5*ia*ia*physical_w**2*d/3) % relation
    result = []
    for row in (d,f,third):
        groups = defaultdict(dict)
        for powers, coefficient in (row if characteristic else row % relation).to_dict().items():
            e = tuple(map(int, powers))
            offset = 12 if characteristic else 9
            if degenerate and any(e[offset+profile_names.index(k)] for k in ('m','h03')):
                continue
            if characteristic:
                key = (e[0]-e[1],e[2],sum(e[3:7]),sum(e[7:11]),
                       sum(j*(e[3+j]+e[7+j]) for j in range(4)))
            else:
                key = physical_exponents(e)
            groups[key][e] = coefficient
        result.append((row.context(), groups))
    return result


ring = fmpq_mpoly_ctx.get(('alpha','gamma','b','c','a','sigma','Z','iZ',*profile_names))
alpha,gamma,b,c,a,sigma,Z,iZ,*profile = ring.gens()
one,zero = ring.constant(1),ring.constant(0)


def reduced(value):
    return (value % (sigma*sigma+1)) % (Z*iZ-1)


def derivative_jets(terms, scale, step):
    """Differentiate C z^d with an Euler derivation of growth step."""
    values = [zero]*4
    for coeff, exponent in terms:
        value = coeff
        for j in range(4):
            values[j] += value
            value = value * scale * (exponent+j*step)
    return values


def evaluate(source, indices, images, with_Z=False):
    ctx, groups = source
    val = zero
    for key in indices:
        factor = (Z if key[0]>=0 else iZ)**abs(key[0]) if with_Z else one
        val += factor * ctx.from_dict(groups[key]).compose(*images)
    return reduced(val)


def initial_primary(source, weight, point, rays, left, right):
    active = face(source[1], weight, point, [(1,1)], rays)
    L = derivative_jets(left,2*c,gamma)
    M = derivative_jets(right,2*c,gamma)
    images = (one,one,b,*L,zero,zero,*profile,*M,zero,zero,zero)
    return evaluate(source,active,images)


def primary():
    rows = grouped_rows(False,False,False)
    def weight_shear(k,x,y):
        z,w,l,m,j = k
        return z+(w+l)*x+m*(2*x-1)+j*y
    def weight_curvature(k,x,y):
        z,w,l,m,j = k
        return z+w*x+l*y+m*(x+y-1)+j*y
    val = initial_primary(rows[0],weight_shear,(2,1),[(1,1),(0,-1)],
                          [(b,alpha)],[(-b*b/2,2*alpha-1)])
    assert val == -b**6
    val = initial_primary(rows[0],weight_curvature,(2,3),[(1,1),(0,1)],
                          [(-c,gamma)],[(alpha*c*b,alpha+gamma-1)])
    assert val == -64*alpha**2*(alpha+gamma-1)*(2*alpha+3*gamma-1)*b*b*c**4
    # The remaining alpha<=1<gamma cases have w,z=o(p), and
    # M/p tends to 0 or b. All terms with 1/z have strictly lower weight.
    ctx, groups = rows[0]
    for zz,ww,ll,mm,j in groups:
        assert max(zz,0)+ww+ll+mm+j <= 4
    top = [k for k in groups if k[0]==k[1]==0 and sum(k[2:])==4]
    L = derivative_jets([(-c,gamma)],2*c,gamma)
    M = derivative_jets([(b*c,gamma)],2*c,gamma)
    val = evaluate((ctx,groups),top,(one,one,b,*L,zero,zero,*profile,*M,zero,zero,zero))
    assert val == -64*c**4*gamma*(3*gamma+1)*(b*b+1)
    diag = [initial_primary(src,weight_shear,(2,2),[(1,1)],
                [(b,alpha),(-c,gamma)],[(alpha*c*b,alpha+gamma-1),(-b*b/2,2*alpha-1)])
            for src in rows]
    al,bb = sp.symbols('alpha b')
    idx = (al,al,bb,1,*([1]*(len(ring.gens())-4)))
    values = [sp.factor(sum(sp.Rational(str(v))*sp.prod(x**int(n) for x,n in zip(idx,e) if n)
                            for e,v in poly.to_dict().items())) for poly in diag]
    values = [sp.cancel(v/(bb**sp.Poly(v,bb).terms()[-1][0][0]*(2*al-bb)**2)) for v in values]
    eliminate = [sp.resultant(values[0],v,bb) for v in values[1:]]
    assert sp.Poly(sp.gcd_list(eliminate),al).monic() == sp.Poly((al-sp.Rational(1,2))**2*(al-sp.Rational(1,5))*(al-sp.Rational(4,9)),al)


def shear_face(source, point, vertices, rays=(), null=False):
    def weight(k,lam,mu):
        zz,ww,ll,mm,j = k
        return zz*lam+ww+ll+mm*mu+j
    active = face(source[1],weight,point,vertices,rays)
    d = 1-alpha/2
    main = derivative_jets([(-sigma*d if null else d,one)],one,one)
    small = derivative_jets([(a,gamma)],one,one)
    images = ((one,one,one,*main,*small,sigma,*profile) if null else
              (one,one,one,*main,zero,zero,*profile,*small,zero,zero,zero))
    return evaluate(source,active,images,True)


def specialize(poly, **values):
    return reduced(poly.compose(*(values.get(k,v) for k,v in zip(ring.names(),ring.gens()))))


def shear():
    half = Fraction(1,2)
    row = grouped_rows(False,False,False)[0]
    pure = shear_face(row,(half,0),[(0,1),(1,1)],[(0,-1)])
    assert pure == -5*alpha*(alpha-2)**2
    tie = specialize(shear_face(row,(half,1),[(0,1),(1,1)]),gamma=one)
    assert tie == -20*alpha*(a*a+(1-alpha/2)**2)
    above = shear_face(row,(half,Fraction(5,4)),[(0,1),(0,2),(1,1)])
    assert above == -4*a*a*(4*gamma+1)*(alpha+2*gamma-2)
    H = 4*alpha**2*gamma+6*alpha**2+6*alpha*gamma**2-5*alpha*gamma-39*alpha-2*gamma**3-25*gamma**2-18*gamma+81
    first = 4*(2*gamma+3)*(alpha-2)*(alpha+gamma-1)*a
    second = 4*sigma*(alpha-2)*a*H
    eta = profile[profile_names.index('m')]**2+3*sigma*profile[profile_names.index('h03')]
    for degenerate in (False,True):
        sources = grouped_rows(True,True,degenerate)[:2]
        lower = -2 if degenerate else -1
        vertices = [(0,-1),(1,lower),(1,1),(0,1)]
        v = [shear_face(src,(half,0),vertices,null=True) for src in sources]
        assert v == [first,second]
        assert specialize(H,gamma=1-alpha)==4*(alpha-3)*(alpha**2-4*alpha-3)
        assert specialize(H,gamma=-3*one/2)==-9*(4*alpha-13)/2
        below = [shear_face(src,(half,-3),[(0,-1),(1,lower)],[(0,-1)],True) for src in sources]
        if degenerate:
            h = 2*profile[profile_names.index('A')]*profile[profile_names.index('k1')]-2*profile[profile_names.index('h12')]
            assert below[0] == -iZ*(alpha+h+2)
            assert below[1] == -sigma*iZ*(alpha-2)*(2*alpha**2-2*alpha+6*h+17)/2
        else:
            tied = [specialize(shear_face(src,(half,-1),[(0,-1),(1,-1)],null=True),gamma=-one) for src in sources]
            assert below[0] == 4*(alpha-2)*eta
            assert tied[0] == 4*(alpha-2)*(a*(alpha-2)+eta)
            # Substituting the D-equation a=-eta/(alpha-2) in F clears its only denominator.
            f0 = specialize(tied[1],a=zero)
            f1 = tied[1].derivative(4)
            remainder = reduced((alpha-2)*f0-eta*f1)
            assert remainder == reduced(112*sigma*eta*(alpha-2)*(alpha-3))


if __name__=='__main__':
    primary()
    shear()
    print('Verified the primary infinity cones, resultants and characteristic shear faces.')
