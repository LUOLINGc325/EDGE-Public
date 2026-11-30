"""Indicial quartic at a pole of L when z,w,torsion are held generic."""
from flint import fmpq_mpoly_ctx
from spatial_contact_certificate import physical_strain_rows, ring, torsion_index
from planar_axis_certificate import names


def geometry_weight(exponents):
    return sum((j+1)*exponents[3+j]+j*exponents[torsion_index+j] for j in range(4))


def excess_weight(exponents):
    return sum(j*exponents[3+j]+max(j-1,0)*exponents[torsion_index+j] for j in range(4))


def verify():
    D, _, T = physical_strain_rows()
    g = ring.gens()
    fast = ring.from_dict({e:a for e,a in D.to_dict().items()
                           if (geometry_weight(e),excess_weight(e))==(4,2)})
    assert max(excess_weight(e) for e in D.to_dict()) == 2
    assert fast == -16*(g[3]*g[5]+g[4]**2)
    top = []
    for raw, height in [(D,4),(T,6)]:
        assert max(geometry_weight(e) for e in raw.to_dict()) == height
        top.append(ring.from_dict({e:a for e,a in raw.to_dict().items()
                                   if geometry_weight(e)==height}))
    assert top[0] == 32*g[3]**2*g[4] - 16*(g[3]*g[5]+g[4]**2)
    dest = fmpq_mpoly_ctx.get(('a','ia','w','c','q','q1','q2','q3',*names[9:torsion_index]))
    a,ia,w,c,q,q1,q2,q3,*profiles = dest.gens()
    d = 2*c-3*c*c
    l2=2*c-c*c
    l3=(2-2*c)*d+3*c*l2
    zero,one = dest.constant(0),dest.constant(1)
    images = [a,ia,w,one,c,l2,l3,zero,zero,*profiles,q,q1,q2,q3,zero,zero,zero]
    assert top[0].compose(*images) == 0
    quartic = 4*c**4-c**3+22*c-8
    assert top[1].compose(*images) == -32*a*a*quartic
    assert quartic.compose(*(zero for _ in images[:len(dest.gens())])) == -8
    vals=[zero]*len(dest.gens()); vals[3]=2*one/3
    assert quartic.compose(*vals) == 580*one/81
    print('Fast D, slow D and T checked. The quartic gives -8 and 580/81 at the stationary values.')


if __name__=='__main__':
    verify()
