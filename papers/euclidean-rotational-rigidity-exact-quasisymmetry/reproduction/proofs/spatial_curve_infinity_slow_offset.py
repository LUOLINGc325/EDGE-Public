"""Exclude an unbounded shear offset when p/z tends to zero at z=infinity."""
from collections import defaultdict
from functools import lru_cache
from math import comb, factorial

from flint import fmpq_mpoly_ctx

from spatial_vertical_transport import characteristic_rows, profile_names


jet = fmpq_mpoly_ctx.get(("q","t","sg",*(f"pjet{j}" for j in range(4)),
                          *(f"njet{j}" for j in range(4)),*profile_names))
q,t,sg,*coord = jet.gens()
ps,ks,parameters = coord[:4],coord[4:8],coord[8:]
A = parameters[profile_names.index("A")]
zero,one = jet.constant(0),jet.constant(1)
speed = 1+t*t*(A+2*sg*ks[0])


def reduce(f):
    return f % (sg*sg+1)


def differentiate(f):
    rates = [q*(speed-2*ps[0]),-t*speed,zero]
    rates.extend([ps[j+1]-(j+1)*speed*ps[j] for j in range(3)]+[zero])
    rates.extend([ks[j+1]-j*speed*ks[j] for j in range(3)]+[zero])
    return reduce(sum((f.derivative(j)*v for j,v in enumerate(rates) if v),zero))


def normalized_jets(value,direction):
    values = [value]
    for j in range(3):
        values.append(reduce(differentiate(values[-1])+(2*direction*ps[0]+j*speed)*values[-1]))
    return values


@lru_cache(None)
def physical():
    """Substitute z=1/(qt), w=(i+q)/(qt), n=qtK before clearing common powers."""
    m = normalized_jets(1+sg*q*(ps[0]-1)+sg*q*q*t*t*ks[0],1)
    n = normalized_jets(ks[0],-1)
    images = (*m,*n,sg,*parameters)

    @lru_cache(None)
    def monomial(key):
        if not any(key):
            return one
        j = next(j for j,v in enumerate(key) if v)
        prev = (*key[:j],key[j]-1,*key[j+1:])
        return reduce(monomial(prev)*images[j])

    rows = []
    for raw,h,q_factor in zip(characteristic_rows(),(4,5,7),(3,4,5)):
        groups = defaultdict(lambda: defaultdict(int))
        for e,c in raw.to_dict().items():
            zp,w,mj,nj = e[0]-e[1],int(e[2]),e[3:7],e[7:11]
            power_q = h-zp-w-sum(mj)+sum(nj)
            power_t = h-zp-w-sum((j+1)*v for j,v in enumerate(mj))+sum((1-j)*v for j,v in enumerate(nj))
            for j in range(w+1):
                phase = e[11]+w-j
                key = (*mj,*nj,phase%2,*e[12:])
                groups[power_q+j,power_t][key] += c*comb(w,j)*(-1)**(phase//2)
        row = zero
        for (pq,pt),terms in groups.items():
            assert min(pq,pt)>=0
            row += q**pq*t**pt*sum((c*monomial(e) for e,c in terms.items() if c),zero)
        row = reduce(row)
        assert min(e[0] for e in row.to_dict())==q_factor and min(e[1] for e in row.to_dict())==2
        rows.append(row/(q**q_factor*t*t))
    return rows


def cubic_charts(row):
    """For m=h03=0, set k_j=t*v_j, divide the entire equation by t."""
    terms = defaultdict(int)
    for e,c in row.to_dict().items():
        if any(e[11+profile_names.index(k)] for k in ("m","h03")):
            continue
        power = e[1]+sum(e[7:11])-1
        assert power>=0
        terms[(e[0],power,*e[2:])] += c
    return jet.from_dict(terms)


out = fmpq_mpoly_ctx.get(("q","t","sg",*(f"pjet{j}" for j in range(7)),"K",*profile_names))
Q,T,I,*variables = out.gens()
G,K,pr = variables[:7],variables[7],variables[8:]
O,Z = out.constant(1),out.constant(0)
am,mass,h03,k1,h12 = [pr[profile_names.index(key)] for key in ("A","m","h03","k1","h12")]


def normalize(f,n):
    return (f % Q**(n+1)) % (I*I+1)


def section(rows,cubic):
    """Eliminate the rate of K (or K/t) q-adically to first order including all t powers."""
    U = 1+T*T*(am+2*I*(T if cubic else O)*K)
    def delta(f,S,n):
        rates = (Q*(U-2*G[0]),-T*U,Z,*[G[j+1]-(j+1)*U*G[j] for j in range(6)],Z,S)
        return normalize(sum((f.derivative(j)*v for j,v in enumerate(rates) if v),Z),n)

    def evaluate(row,S,n):
        k = [K, S-U*K if cubic else S]
        for j in (1,2):
            k.append(normalize(delta(k[-1],S,n)+(j-int(cubic))*U*k[-1],n))
        values = (O,T,I,*G[:4],*k,*pr)
        @lru_cache(None)
        def monomial(key):
            if not any(key):
                return O
            j = next(j for j,v in enumerate(key) if v)
            prev = (*key[:j],key[j]-1,*key[j+1:])
            return normalize(monomial(prev)*values[j],n)
        pre = sum((c*Q**int(e[0])*monomial((0,*e[1:])) for e,c in row.to_dict().items() if e[0]<=n),Z)
        return normalize(pre,n)

    S = Z
    D,F,last = rows
    # At q=0 the first row has constant pivot -48 on the rate, for arbitrary t.
    assert (D%q).derivative(8)==-48
    assert not (D%q).derivative(9) and not (D%q).derivative(10)
    for degree in range(2):
        residual = evaluate(D,S,degree)
        assert not residual % Q**degree
        S = normalize(S+residual/48,degree)
    assert not evaluate(D,S,1)
    remainders = [evaluate(f,S,1) for f in (F,last)]
    assert all(not f%Q for f in remainders)
    r0 = S%Q%T
    k0 = ((-8*am*k1+8*h12-15)/64 if cubic else (I*mass**2-3*h03)/2)
    assert r0.derivative(10)==(4 if cubic else 1)*O/3
    values = (Z,Z,I,*[factorial(j)*G[0] for j in range(7)],k0,*pr)
    assert not normalize(r0.compose(*values),0)
    flat = [(row/Q)%T for row in remainders]
    if not cubic:
        assert flat[0]==(-64*I*mass**2+1472*K+192*h03)/3
    return [normalize(row.compose(*values),0) for row in flat]


def verify():
    rows = physical()
    # At t=0 every term of the degenerate system contains a K-jet.
    degenerate_rows = [cubic_charts(row) for row in rows]
    f,_ = section(rows,False)
    assert f==224*I*mass**2-672*h03
    f,g = section(degenerate_rows,True)
    assert f==40*(h12-am*k1)-68 and g==I*(152*(h12-am*k1)-263)
    assert 68*152!=263*40
    print("The quadratic force and incompatible cubic residues verified from the three physical rows.")


if __name__=="__main__":
    verify()
