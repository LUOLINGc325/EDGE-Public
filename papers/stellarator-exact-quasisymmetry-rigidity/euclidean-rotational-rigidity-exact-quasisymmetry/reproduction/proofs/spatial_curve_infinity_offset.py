"""Newton faces for a sublinear shear offset or strain at a zero-curvature point."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache

import sympy as sp
from flint import fmpq_mpoly_ctx

from spatial_vertical_transport import characteristic_rows, profile_names


jets = fmpq_mpoly_ctx.get(("z", "iz", "H", *(f"u{j}" for j in range(4)),
                           *(f"v{j}" for j in range(4)), "sg", *profile_names))


@lru_cache(None)
def characteristic_pair():
    """The two strain coordinates are u=L-iM and v=L+iM. Write w=iz+H."""
    z, iz, H, *tail = jets.gens()
    us, vs, sign, profiles = tail[:4], tail[4:8], tail[8], tail[9:]
    images = (z, iz, sign*z+H, *[-sign*(v-u)/2 for u,v in zip(us,vs)], *us, sign, *profiles)
    return [((row.compose(*images) % (sign**2+1)) % (z*iz-1)) for row in characteristic_rows()]


@lru_cache(None)
def groups(first, degenerate):
    rows = []
    for raw in characteristic_pair():
        parts = defaultdict(dict)
        for e, coefficient in raw.to_dict().items():
            if degenerate and any(e[12+profile_names.index(k)] for k in ("m","h03")):
                continue
            u, v = e[3:7], e[7:11]
            base = int(e[0]-e[1]+sum(j*(u[j]+v[j]) for j in range(4)))
            degrees = (sum(u)+e[2],sum(v)) if first else (sum(v),sum(u))
            parts[(base,*map(int,degrees))][e] = coefficient
        rows.append(parts)
    return rows


def support(first, degenerate, transition):
    """Every exponent on both open cones, their common wall and b=-a is checked."""
    F = Fraction
    alpha = transition
    high_vertices = [(0,0),(0,-alpha),(1,-alpha),(1,-1)]
    for parts,height in zip(groups(first,degenerate),(4,5,7)):
        mixed, linear = (height-2,1,1),(height-2-alpha,1,0)
        def weight(k,a,b):
            return k[0]+a*k[1]+b*k[2]
        def face(a,b):
            top = max(weight(k,a,b) for k in parts)
            return {k for k in parts if weight(k,a,b)==top}
        for a,b in high_vertices:
            assert all(weight(k,a,b)<=weight(mixed,a,b) for k in parts)
        for a in (0,1):
            assert all(weight(k,a,-alpha)<=weight(linear,a,-alpha) and k[2]>=0 for k in parts)
        assert face(F(1,3),-F(1,3))=={mixed}
        assert face(F(1,3),-F(2,3))=={mixed}
        assert face(F(1,3),-alpha)=={mixed,linear}
        assert face(F(1,3),-alpha-1)=={linear}


coefs = fmpq_mpoly_ctx.get(("sg","a","ia","b","d","H",*profile_names))
i,a,ia,b,d,H,*profile = coefs.gens()
one,zero = coefs.constant(1),coefs.constant(0)
mass,h03,h12,A,k1 = [profile[profile_names.index(k)] for k in ("m","h03","h12","A","k1")]


def reduce(f):
    return (f % (i*i+1)) % (a*ia-1)


def band(first,degenerate,mixed):
    """Normalize the larger strain's coefficient to one. Its power is a."""
    alpha = 1 if first and not degenerate else 2
    def signed_jets(power,amplitude):
        out = []
        for j in range(4):
            out.append(amplitude)
            amplitude = reduce(2*i*(power+j)*amplitude)
        return out
    left,right = signed_jets(a,one),signed_jets(b,d)
    if not first:
        left,right = right,left
    images = (one,one,ia if first else H,*left,*right,i,*profile)

    @lru_cache(None)
    def monomial(key):
        if not any(key):
            return one
        j = next(j for j,k in enumerate(key) if k)
        prev = (*key[:j],key[j]-1,*key[j+1:])
        return reduce(monomial(prev)*images[j])

    out = []
    for parts,height in zip(groups(first,degenerate),(4,5,7)):
        key = (height-2,1,1) if mixed else (height-2-alpha,1,0)
        out.append(reduce(sum((c*monomial(e) for e,c in parts[key].items()),zero)))
    return out


def replace(poly,images):
    return reduce(poly.compose(*(images.get(name,k) for name,k in zip(coefs.names(),coefs.gens()))))


def sym(poly):
    sa,sb,sd,sh = sp.symbols("a b d h")
    images = [sp.I,sa,1/sa,sb,sd,0]+[sh if k=="h12" else 0 for k in profile_names]
    assert all(not e[5] and all(not e[6+j] or k=="h12" for j,k in enumerate(profile_names)) for e in poly.to_dict())
    return sp.together(sum(sp.Rational(str(c))*sp.prod(v**int(n) for v,n in zip(images,e) if n)
                           for e,c in poly.to_dict().items()))


def verify():
    for first,deg,alpha in ((True,False,1),(True,True,2),(False,False,2),(False,True,2)):
        support(first,deg,alpha)
    sa,sb,sd,sh,inv = sp.symbols("a b d h inv")
    def ideal(rows,variables,target,unit=1):
        polys = [sym(f).as_numer_denom()[0] for f in rows]
        gb = sp.groebner(polys+[inv*sa*unit-1],inv,*variables,extension=sp.I)
        assert gb.reduce(sp.expand(target))[1]==0

    for first in (True,False):
        mix = band(first,False,True)
        ideal([replace(f,{"d":one}) for f in mix],(sb,sa),sa+(1 if first else -1))
        pure = band(first,False,False)
        degenerate = [replace(f,{"h12":A*k1+2+h12/2}) for f in band(first,True,False)]
        if first:
            eta = 3*h03+i*mass**2
            simple = [replace(f,{"m":zero,"h03":one/3}) for f in pure]
            assert all(reduce(f-eta*g)==0 for f,g in zip(pure,simple))
            assert simple[0]==-8
            at_one = [replace(f,{"b":-one})+g for f,g in zip(mix,simple)]
            ideal(at_one,(sd,sa),sa+1,sd)
            ideal(degenerate,(sh,sa),sp.Integer(1))
            at_two = [replace(f,{"b":-2*one})+g for f,g in zip(mix,degenerate)]
            cubic = 4*sa**3+30*sa**2+21*sa-9
            ideal(at_two,(sh,sd,sa),(sa-2)*(sa+1)*(2*sa-1)*cubic,sd)
            assert not sp.polys.polytools.ground_roots(cubic,sa)
            half = [sym(f).subs(sa,sp.Rational(1,2)) for f in at_two]
            assert sp.solve(half,(sh,sd),dict=True)==[{sh:-1,sd:sp.I/336}]
        else:
            effective = 2*h12-2*A*k1+4*A*mass-6*H*h03+2*i*H*mass**2-4
            assert all(reduce(f-replace(g,{"h12":effective}))==0 for f,g in zip(pure,degenerate))
            ideal(degenerate,(sh,sa),sa-1)
            at_two = [replace(f,{"b":-2*one})+g for f,g in zip(mix,degenerate)]
            ideal(at_two,(sh,sd,sa),(sa-1)*(sa**2+3*sa+1),sd)
    print("All four Newton support cones and both characteristic growth orientations verified.")


if __name__=="__main__":
    verify()
