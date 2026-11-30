"""Rule out the half-power offset by the original curl rows through order eleven."""
from collections import defaultdict
from functools import lru_cache

import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

from spatial_curve_infinity_offset import characteristic_pair, profile_names


jet = fmpq_mpoly_ctx.get(("x","B","sg",*(f"u{j}" for j in range(4)),
                          *(f"v{j}" for j in range(4)),*profile_names))
x, B, sign, *variables = jet.gens()
profiles = variables[8:]


@lru_cache(None)
def scaled():
    rows = []
    for raw,height in zip(characteristic_pair(),(4,5,7)):
        terms = defaultdict(fmpq)
        for e,val in raw.to_dict().items():
            if any(e[12+profile_names.index(k)] for k in ("m","h03")):
                continue
            weight = 2*(e[0]-e[1])+e[2]
            weight += sum((1+2*j)*e[3+j]+(-4+2*j)*e[7+j] for j in range(4))
            terms[(2*height-7-weight,e[2],e[11],*e[3:11],*e[12:])] += val
        terms = {e:val for e,val in terms.items() if val}
        assert min(e[0] for e in terms)>=0
        images = list(jet.gens())
        A,k1 = (profiles[profile_names.index(k)] for k in ("A","k1"))
        images[11+profile_names.index("h12")] = A*k1+fmpq(3,2)
        poly = jet.from_dict(terms).compose(*images)
        assert poly.derivative(11+profile_names.index("k2"))==poly.derivative(11+profile_names.index("P2"))
        rows.append(poly)
    return rows


def matrix(r,C,i):
    return (-i*r*(r**2+25*r+142)/84,8*C*r*(r+4),
            i*r*(r-1)*(r**2+7*r+136)/84,8*C*(r**3+9*r**2-10*r+42),
            i*r*(r-3)*(r-1)*(3*r+77)/14,48*C*(r**3+3*r**2-46*r+21))


def indicial():
    C,r,U,V = sp.symbols("C r U V")
    i = sp.I
    def jets(power,value,shift=0):
        return [value*i**j*sp.prod(power+2*k-shift for k in range(j)) for j in range(4)]
    image = (0,2*C,i,*jets(1,C),*jets(-4,i/336),*sp.symbols(" ".join(profile_names)))
    direction = (0,U,0,*jets(1,(1-r)*U/2,r),*jets(-4,V,r),*([0]*len(profile_names)))
    def at_origin(poly):
        return sum((sp.Rational(str(c))*sp.prod(v**int(n) for v,n in zip(image,e) if n)
                    for e,c in poly.to_dict().items() if e[0]==0),sp.Integer(0))
    linear = []
    for row in scaled():
        assert sp.expand(at_origin(row))==0
        linear.extend(sp.factor(sum(at_origin(row.derivative(j))*v.diff(sym)
                                   for j,v in enumerate(direction) if v!=0)) for sym in (U,V))
    assert all(sp.expand(v-w)==0 for v,w in zip(linear,matrix(r,C,i)))
    a,b,c,d,e,f = linear
    minors = [sp.factor(v) for v in (a*d-b*c,a*f-b*e,c*f-d*e)]
    divisor = sp.factor(sp.gcd_list(minors)/(C*r))
    assert divisor.is_number and divisor!=0


coeffs = fmpq_mpoly_ctx.get(("sg","C","iC",*profile_names))
i,C,iC,*parameters = coeffs.gens()
zero,one = coeffs.constant(0),coeffs.constant(1)
A = parameters[profile_names.index("A")]


def reduce(f):
    return (f % (i**2+1)) % (C*iC-1)


def invert_monomial(p):
    terms = p.to_dict()
    assert len(terms)==1
    e,co = next(iter(terms.items()))
    assert not any(e[3:])
    inv = reduce((-i)**int(e[0])*iC**int(e[1])*C**int(e[2])/co)
    assert reduce(inv*p)==one
    return inv


def coefficients():
    """Solve the first two physical rows at each degree and retain necessary third rows."""
    rows = scaled()
    B,U,V = [2*C],[C],[i/336]
    images = list(parameters)
    images[profile_names.index("P2")] = zero  # k2 now represents k2+P2 throughout.
    residuals = {}
    for r in range(1,12):
        G = [i]+[B[j-1]-U[j-1]/2-(V[j-6]/2 if j>=6 else zero) for j in range(1,r+1)]
        kinetic = sum((G[j]*(1-r+j)*B[r-j] for j in range(1,r+1)),zero)
        kinetic -= sum((B[j]*B[r-1-j] for j in range(r)),zero)+(A if r==3 else zero)
        B.append(zero)
        U.append(reduce(-i*kinetic/2))
        V.append(zero)

        def jets(weight,initial):
            values = [initial]
            for j in range(3):
                source = values[-1]
                values.append([reduce(sum((G[k]*(weight+2*j-n+k)*source[n-k]
                                           for k in range(n+1)),zero)) for n in range(r+1)])
            return values

        def fixed(v):
            return (v,*([zero]*r))
        coordinates = (fixed(one),B,fixed(i),*jets(1,U),*jets(-4,V),*map(fixed,images))

        @lru_cache(None)
        def coefficient(ex,n):
            if not any(ex):
                return one if n==0 else zero
            j = next(j for j,v in enumerate(ex) if v)
            prev = (*ex[:j],ex[j]-1,*ex[j+1:])
            return reduce(sum((coordinates[j][k]*coefficient(prev,n-k) for k in range(n+1)
                               if coordinates[j][k]),zero))

        obs = [reduce(sum((co*coefficient((0,*e[1:]),r-int(e[0])) for e,co in row.to_dict().items()
                           if e[0]<=r),zero)) for row in rows]
        a,b,c,d,e,f = matrix(r,C,i)
        inv = invert_monomial(reduce(a*d-b*c))
        B[r] = reduce((-d*obs[0]+b*obs[1])*inv)
        U[r] = reduce(U[r]+(1-r)*B[r]/2)
        V[r] = reduce((c*obs[0]-a*obs[1])*inv)
        term = reduce(obs[2]+e*B[r]+f*V[r])

        def impose(name,val):
            pos = 3+profile_names.index(name)
            sub = list(coeffs.gens())
            sub[pos] = val
            for seq in (B,U,V,images):
                for j,old in enumerate(seq):
                    seq[j] = reduce(old.compose(*sub))
            return reduce(term.compose(*sub))

        if r==1:
            assert not term
        if r==2:
            normalized = reduce(-i*iC*term)
            assert normalized.derivative(1)==-fmpq(59565,4802)*C
            assert all(ex[0]==ex[2]==0 and ex[1] in (0,2) for ex in normalized.to_dict())
        if r==3:
            h13 = parameters[profile_names.index("h13")]
            assert term.derivative(3+profile_names.index("h13"))==fmpq(14238,947)*i
            rest = term-fmpq(14238,947)*i*h13
            assert all(ex[0]==0 and (ex[1]-ex[2])%2==0 for ex in rest.to_dict())
            term = impose("h13",zero)
        name = {2:"h04",3:"k2",4:"h30",5:"h22"}.get(r)
        if name:
            index = 3+profile_names.index(name)
            pivot = term.derivative(index)
            value = reduce(-(term-pivot*coeffs.gens()[index])*invert_monomial(pivot))
            assert not impose(name,value)
        elif r in (6,7,8,10,11):
            residuals[r] = term
    return residuals


def elimination(residuals):
    ring = fmpq_mpoly_ctx.get(("y","v","t"))
    y,v,t = ring.gens()
    ia,ik = (3+profile_names.index(k) for k in ("A","k1"))
    terms = {}
    for order,row in residuals.items():
        data = {}
        for e,co in row.to_dict().items():
            assert all(j in (0,1,2,ia,ik) or n==0 for j,n in enumerate(e))
            assert e[0]==(order+1)%2
            gap = order+1-e[1]+e[2]-4*e[ia]-2*e[ik]
            assert gap>=0 and gap%6==0
            key = (int(e[ik]),int(e[ia]),int(gap//6))
            assert key not in data
            data[key] = co
        terms[order] = ring.from_dict(data)
    pivot = terms[6].derivative(2)
    assert pivot.is_constant() and pivot
    value = t-terms[6]/pivot
    polynomials = [terms[j].compose(y,v,value) for j in (7,8,10,11)]
    resultants = [polynomials[0].resultant(poly,1) for poly in polynomials[1:]]
    root = ring.constant(fmpq(-2888,1617))
    assert resultants[0].gcd(resultants[1]).gcd(resultants[2])==y-root
    fibers = [p.compose(root,v,t) for p in polynomials]
    assert fibers[0].gcd(fibers[1])==v
    assert value.compose(root,ring.constant(0),t)==0
    print("The mixed half-power branch forces C^(-6)=0 from the original physical rows.")


if __name__=="__main__":
    indicial()
    elimination(coefficients())
