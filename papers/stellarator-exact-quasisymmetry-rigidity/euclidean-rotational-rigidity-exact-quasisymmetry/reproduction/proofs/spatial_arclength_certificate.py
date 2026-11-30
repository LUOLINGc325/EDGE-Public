"""Physical arclength symbols and complex characteristics with independent Frenet torsion."""
from math import prod

import sympy as sp

from planar_axis_certificate import (
    A, Section, a, derivative, ia, m, names, p, p1, p2, p3, planar_rows, relation,
    ring, tau, torsions, w, zero,
)


def arclength(poly):
    offset = names.index("tau")
    higher = sum((v*poly.derivative(offset+j) for j,v in enumerate(torsions[1:])),zero)
    return (derivative(poly,tau,False)+higher) % relation


class SpatialSection(Section):
    twist = tau

    def axis(self):
        return type(self)({k:v for k,c in self.items() if (v:=arclength(c))})


def reduced_rows(rows=None):
    D,V,U = planar_rows(SpatialSection) if rows is None else rows
    first = arclength(D)
    second = arclength(first)
    Vhat = (V-ia**2*second/3) % relation
    F = (Vhat-ia**2*w*first/3) % relation
    h = (-13*a*a+5*ia**2*w*w+2*ia**2*A-8*m+14*tau)/3
    T = (U+ia**2*w*arclength(second)/3+w*arclength(Vhat)-h*second) % relation
    return D,F,T


def torsion_pole_symbols(raw,reduced):
    t0 = names.index("tau")
    Z,C,P,B,W = sp.symbols("z c P b W",nonzero=True)
    params = sp.symbols(" ".join(names[9:t0]))

    def weight(key,pweight,tweight):
        return (key[2]+sum((pweight+j)*n for j,n in enumerate(key[3:9]))+
                sum((tweight+j)*n for j,n in enumerate(key[t0:])))

    def coefficient(key,co):
        return (sp.Rational(str(co))*Z**((key[0]-key[1])//2)*
                prod(y**n for y,n in zip(params,key[9:t0]) if n))

    double = []
    for row,degree in zip(raw[:2],(6,8)):
        terms = row.to_dict()
        assert max(weight(k,1,2) for k in terms)==degree
        result = 0
        for k,co in terms.items():
            if weight(k,1,2)==degree and not any(k[3:9]):
                result += coefficient(k,co)*W**k[2]*prod(((-1)**j*sp.factorial(j+1)*C)**n
                                                         for j,n in enumerate(k[t0:]) if n)
        double.append(sp.Poly(sp.cancel(result.subs(C,W*(W+1)/(2*Z))),W))
    gcd = double[0].gcd(double[1]).monic().as_expr()
    assert not sp.expand(gcd-W**2*(W+1)**2)
    terms = raw[0].to_dict()
    for pw,tw,limit in ((1,1,4),(1,2,6),(0,sp.Rational(1,2),3),(0,2,6)):
        assert max(weight(k,pw,tw) for k in terms if any(k[3:9])) <= limit
    heavy = {k:co for k,co in terms.items() if k[2]+2*sum(k[t0:])==6}
    assert max(k[2]+2*sum(k[t0:]) for k in terms)==6
    assert ring.from_dict(heavy) == -8*tau**2*(3*tau*a**2-w**2)

    effective = (reduced[1]+5*ia**2*w*w*raw[0]/3) % relation
    H = sp.symbols("h")
    mixed = []
    for row,low,high in ((raw[0],2,4),(effective,4,5)):
        data = row.to_dict()
        assert max(weight(k,-1,0) for k in data)==low
        assert max(weight(k,1,1) for k in data)==high
        edge = [0,0]
        level,p_linear,t_linear = 0,0,0
        for k,co in data.items():
            if weight(k,1,1)!=high:
                continue
            count = sum(k[3:9])
            base = coefficient(k,co)
            if weight(k,-1,0)==low:
                assert count<=1
                edge[count] += (base*prod((P*sp.rf(H,j))**n for j,n in enumerate(k[3:9]) if n)*
                                prod((C*sp.rf(B,j))**n for j,n in enumerate(k[t0:]) if n))
            base *= prod((C*sp.factorial(j))**n for j,n in enumerate(k[t0:]) if n)
            if count==0:
                level += base
                t_linear += base*sum(n*sp.rf(H,j)/(C*sp.factorial(j)) for j,n in enumerate(k[t0:]) if n)
            elif count==1:
                order = next(j for j,n in enumerate(k[3:9]) if n)
                p_linear += base*sp.rf(H,order)
        mixed.append((edge,sp.expand(level),sp.expand(p_linear.subs(C,sp.I)),sp.expand(t_linear.subs(C,sp.I))))
    (weak_d,level_d,pd,td),(weak_f,level_f,pf,tf) = mixed
    assert not sp.expand(weak_d[0]+8*C*C*(B-1)*(4*B+1))
    assert not sp.expand(weak_d[1]-8*P*(2*H*H+H-8))
    assert not sp.expand(weak_f[0]+8*C*(2*B+7)*(B*B+5*B-4)) and not weak_f[1]
    assert not level_d and not sp.expand(level_f+144*C*(C*C+1))
    assert not sp.expand(pd-8*(H-1)*(2*H+3)) and not sp.expand(td+sp.I*pd)
    assert not sp.expand(pf-sp.I*tf)
    bounded = []
    for row,cut in ((raw[0],2),(effective,4)):
        value = 0
        for k,co in row.to_dict().items():
            if weight(k,-1,0)==cut and not any(k[t0+1:]):
                value += coefficient(k,co)*C**k[t0]*prod((P*sp.rf(-1,j))**n for j,n in enumerate(k[3:9]) if n)
        bounded.append(value)
    assert not sp.expand(sp.diff(bounded[0],P)+56)
    assert not sp.expand(bounded[1]+16*(-14*C+27*params[1]+51*Z))

    def finite_w_weight(k,order):
        return weight(k,order,order)-k[2]

    assert max(finite_w_weight(k,0) for k in terms)==2
    assert max(finite_w_weight(k,1) for k in terms)==4
    joint = {k:co for k,co in terms.items() if finite_w_weight(k,0)==2 and finite_w_weight(k,1)==4}
    assert ring.from_dict(joint)==-16*(p*p2+tau*torsions[2]+p1**2+torsions[1]**2)

    initial,next_term = [C],[B]
    for j in range(6):
        initial.append((j+1)*initial[j])
        next_term.append(j*next_term[j]-2*Z*C*(j+1)*initial[j])
    first = []
    for row,degree in zip(reduced[:2],(4,6)):
        assert max(weight(k,0,1) for k in row.to_dict() if any(k[3:9])) == degree-1
        level,slope = 0,0
        for k,co in row.to_dict().items():
            gap = degree-weight(k,0,1)
            assert gap>=0
            if gap>1 or any(k[4:9]):
                continue
            val = coefficient(k,co)*P**k[3]*prod(q**n for q,n in zip(initial,k[t0:]) if n)
            if gap:
                slope += val
            else:
                level += val
                slope += val*(sum(n*h/q for n,h,q in zip(k[t0:],next_term,initial) if n)-P*(k[0]-k[1]))
        assert not sp.expand(level)
        first.append(slope)
    assert not sp.cancel(first[1]+5*first[0]/(3*Z)+144*C*(C*C+1))
    assert not sp.expand(first[0].subs({C:sp.I,B:params[1]+Z-sp.I*P},simultaneous=True))


def null_shear_pole_obstruction(rows):
    """Check finite and infinite shear after tau=m+i(p-H)+r, H=w+i*z."""
    t0 = names.index("tau")
    unit = torsions[-1]
    props = list(ring.gens())
    z = a*a

    def reduce_complex(poly):
        return (poly % (unit*unit+1)) % relation

    def ds(poly):
        directions = [(0,a*p),(1,-ia*p),(2,A+w*w-2*z*tau)]
        directions.extend((3+j,v) for j,v in enumerate(props[4:9]))
        directions.extend((t0+j,v) for j,v in enumerate(torsions[1:6]))
        return reduce_complex(sum((v*poly.derivative(j) for j,v in directions),zero))

    props[2] = w-unit*z
    props[t0] = m+unit*(p-w)+tau
    for j in range(1,4):
        props[t0+j] = ds(props[t0+j-1])
    Z,H,b,h,c,d = sp.symbols("z H b h c d",nonzero=True)
    params = sp.symbols(" ".join(names[9:t0]))
    transformed = []
    for row,order in zip(rows[:2],(2,3)):
        assert not row.derivative(len(names)-1)
        physical = reduce_complex(row.compose(*props))
        transformed.append(physical)
        groups = {}
        for k,co in physical.to_dict().items():
            point = (sum(k[3:9]),sum(k[t0:-1]),
                     sum(j*n for j,n in enumerate(k[3:9]))+sum(j*n for j,n in enumerate(k[t0:-1])))
            groups.setdefault(point,[]).append((k,co))
        corners = ((0,-1),(0,0),(1,-1),(1,1))
        for B,R in corners:
            assert max(P*B+T*R+J for P,T,J in groups)==B+R+order
        interior = [u for u in groups if all(u[0]*B+u[1]*R+u[2]==B+R+order for B,R in corners)]
        bottom = [u for u in groups if all(u[0]*B-u[1]+u[2]==B-1+order for B in (0,1))]
        assert set(interior)=={(1,1,order)} and set(bottom)=={(1,0,order-1),(1,1,order)}

        def initial(point):
            val = 0
            for k,co in groups[point]:
                base = (sp.Rational(str(co))*sp.I**k[-1]*Z**((k[0]-k[1])//2)*H**k[2]*
                        prod(q**n for q,n in zip(params,k[9:t0]) if n))
                val += (base*prod((c*(-1)**j*sp.rf(b,j))**n for j,n in enumerate(k[3:9]) if n)*
                        prod((d*(-1)**j*sp.rf(h,j))**n for j,n in enumerate(k[t0:-1]) if n))
            return sp.factor(val)

        mixed = initial((1,1,order))
        single = initial((1,0,order-1))
        if order==2:
            assert not sp.expand(mixed+16*sp.I*c*d*(b+h)*(b+h+1))
            assert not sp.expand(single+b*c/Z)
        else:
            assert not sp.expand(mixed-16*c*d*(b-h)*(b+h+1)*(b+h+2))
            assert not sp.expand(single+sp.I*b*c*(b+1)/Z)

    effective = reduce_complex(transformed[1]+5*ia**2*props[2]**2*transformed[0]/3)
    bases, correction = [], []
    for row,order in ((transformed[0],2),(effective,3)):
        coefficients = [0,0]
        p_forcing = 0
        found = False
        for k,co in row.to_dict().items():
            pc,tc = sum(k[3:9]),sum(k[t0:-1])
            j = k[2]+sum(l*n for l,n in enumerate(k[3:9]))+sum(l*n for l,n in enumerate(k[t0:-1]))
            assert pc-tc+j<=order and pc+tc+j<=order+2
            if pc>1 or j+pc-tc!=order:
                continue
            assert tc<=1
            base = (sp.Rational(str(co))*sp.I**k[-1]*Z**((k[0]-k[1])//2)*
                    prod(q**n for q,n in zip(params,k[9:t0]) if n))
            if pc:
                pj = next(l for l,n in enumerate(k[3:9]) if n)
                p_forcing += (base*sp.rf(b,pj)*
                              prod((d*sp.rf(-1,l))**n for l,n in enumerate(k[t0:-1]) if n))
                continue
            coefficients[tc] += base*prod((d*sp.rf(h,l))**n for l,n in enumerate(k[t0:-1]) if n)
            found |= bool(tc)
        assert found
        if order==2:
            assert not sp.expand(coefficients[1]-8*sp.I*d*(h-1)*(2*h+3))
        else:
            assert not sp.expand(coefficients[1]+8*d*(2*h**3+25*h**2+18*h-81))
        initial = coefficients[0]+coefficients[1].subs(h,-1)
        bases.append(initial)
        correction.append((coefficients[1].subs({d:1,h:b-2}),p_forcing+2*Z*sp.diff(initial,Z)/(b-1)))
    ap,mp,kp,_,_,_,hp,h3 = params[:8]
    profile = 1008*h3*Z+sp.I*(64*ap*kp-128*ap*mp-64*hp+336*mp**2*Z+59)
    assert not sp.expand(Z*(bases[1]-38*sp.I*bases[0])-profile)
    K = sp.symbols("K")
    at_pole = {h3:-sp.I*K/(1008*Z)-sp.I*mp**2/3,hp:ap*kp-2*ap*mp+(59-K)/64,
               d:5*sp.I*(K+21)/(10752*Z)}
    assert not sp.cancel(bases[0].subs(at_pole,simultaneous=True))
    (dr,dp),(fr,fp) = correction
    det = dr*fp.subs(at_pole,simultaneous=True)-fr*dp.subs(at_pole,simultaneous=True)
    denom = 20*b**4+40*b**3-213*b*b-82*b+907
    numer = -20*b**4-168*b**3+469*b*b+1266*b-1547
    assert not sp.cancel(84*Z*(b-1)*det-(b-3)*(b+1)*(K*denom-21*numer))
    slope = sp.Poly(sp.diff(numer,b)*denom-numer*sp.diff(denom,b),b)
    assert slope.eval(0)>0 and slope.count_roots(0,1)==0


def projected_jet_identities():
    """Highest weights of the ordinary jet equations and the norm at a double zero."""
    alpha,beta,eta,y = sp.symbols("alpha beta eta y")
    gamma = alpha**2+beta**2
    radial_third = 3*(alpha*gamma+beta*eta)
    transverse_third = alpha*eta-beta*gamma
    quartic = alpha*radial_third+beta*transverse_third+gamma**2+eta**2
    assert not sp.expand(quartic-(eta+2*alpha*beta)**2-4*alpha**4)
    alpha_prime = -alpha**2-beta**2+gamma+2*alpha**2
    beta_prime = eta+2*alpha*beta
    eta_prime = beta*gamma-alpha*eta+transverse_third+2*alpha*eta
    y_prime = eta_prime+2*(alpha_prime*beta+alpha*beta_prime)
    assert not sp.expand(y_prime-4*alpha*(eta+2*alpha*beta))
    discriminant = -4*alpha**4
    assert not sp.expand(8*alpha*discriminant-sp.diff(discriminant,alpha)*alpha_prime)

    ell,delta,c_star,k = sp.symbols("ell delta c_star k")
    c = c_star+delta*ell+ell**2
    e,transverse = -(delta+3*ell)*c,-(delta+ell)*k
    k_squared = ell*e-c**2
    scaled_fourth = -(delta+4*ell)*e+3*(c**2+k**2)
    scaled_constraint = (ell*scaled_fourth-3*(c*e+k*transverse)).expand().subs(k**2,k_squared)
    assert not sp.expand(scaled_constraint-2*ell*c*(3*c_star-delta**2-delta*ell))


def verify():
    raw = planar_rows(SpatialSection)
    D,F,T = reduced_rows(raw)
    torsion_pole_symbols(raw,(D,F,T))
    null_shear_pole_obstruction((D,F))
    t0 = names.index("tau")
    t1,t2,t3 = torsions[1:4]
    L,M = w-p,a*a+m-tau

    def top(poly,n):
        terms = {}
        for key,c in poly.to_dict().items():
            weight = sum(j*e for start in (3,t0) for j,e in enumerate(key[start:start+6]))
            assert weight <= n
            assert not any(key[7:9]) and not any(key[t0+4:])
            if weight == n:
                terms[key] = c
        return ring.from_dict(terms)

    assert top(D,2) == 16*(L*p2+M*t2-p1**2-t1**2)
    assert top(F,3) == 16*(M*p3-L*t3+p1*t2-p2*t1)
    quartic = (-a*a*(p1*p3+p2**2+t1*t3+t2**2)+4*t1*(L*p3+M*t3)+
               2*t2*(L*p2+M*t2)-12*p1*p2*t1-14*t1**2*t2-2*p1**2*t2)
    assert top(T,4) == 32*quartic

    dual = list(ring.gens())
    dual[2],dual[t0] = p,a*a+m
    ell,n = A+p*p-a**4-p1,2*a*a*p-t1
    for row,j,expected in ((D,1,(ia**2+32*ell,32*n)),
                           (F,2,(16*n,-ia**2-16*ell)),(T,3,(32*a*a*ell,32*a*a*n))):
        for k,value in zip((3+j,t0+j),expected):
            assert not (row.derivative(k).compose(*dual)-value) % relation
    prime = arclength(D)
    assert prime.derivative(6)==16*L and prime.derivative(t0+3)==16*M
    assert F.derivative(6)==16*M and F.derivative(t0+3)==-16*L
    assert not (prime.derivative(5).compose(*dual)-ia**2-48*ell) % relation
    assert not (prime.derivative(t0+2)-48*(2*a*a*p-t1)-24*a*a*L+(8*p+40*L)*M) % relation
    assert all(sum(key[j] for j in (5,6,t0+2,t0+3))<=1 for row in (prime,F) for key in row.to_dict())
    assert all(sum(key[j] for j in (6,t0+3))<=1 and sum(key[j] for j in (5,t0+2))<=2
               for key in T.to_dict())
    projected_jet_identities()

    variables = sp.symbols(" ".join(names))
    z,b = sp.symbols("z M",nonzero=True)
    I = sp.I
    P,Y,twist1 = (variables[j] for j in (3,4,t0+1))
    Ap,mp = variables[9:11]
    null_w = P+I*b
    special = {2:null_w,t0:z+mp-b}

    def null_value(poly):
        terms = []
        for key,c in poly.to_dict().items():
            assert (key[0]-key[1])%2 == 0
            terms.append(sp.Rational(str(c))*z**((key[0]-key[1])//2)*
                         prod(special.get(j,variables[j])**key[j] for j in range(2,len(key)) if key[j]))
        return sum(terms)

    mu1 = Ap+(P+I*(b-z))**2-Y+I*twist1
    for row,j,expected in ((D,1,1/z+32*mu1),(F,2,I*(1/z+16*mu1)),(T,3,32*z*mu1)):
        projected = null_value(row.derivative(3+j))-I*null_value(row.derivative(t0+j))
        assert not sp.expand(projected-expected)

    assert not (D.derivative(t0+1)-(32*(2*a*a*p-t1)+24*a*a*L-(8*p+40*L)*M)) % relation
    conic = list(ring.gens())
    conic[t0],conic[t0+1] = a*a+m,zero
    physical_linear = D.derivative(t0+1).compose(*conic)/16
    # At M=0, the other contributions to the lambda coefficient are -2*z'-2*z*L+z*j_w.
    assert not (physical_linear-4*a*a*p-2*a*a*L+a*a*L/2) % relation
    r,ell0,d,alpha = sp.symbols("r ell d alpha", nonzero=True)
    order = 2*r-1
    x0 = -16*(r-1)*ell0
    first = order*(x0+16*(order+1)*ell0)*alpha-16*(r*(r-1)+r*r)*d*d
    last = (ell0*order*(order-1)*(order-2)*alpha-
            (r*r*(r-1)*(r-2)+r*r*(r-1)**2)*d*d)
    assert not sp.cancel(sp.solve(first,alpha)[0]-r*d*d/(ell0*(r+1)))
    assert not sp.cancel(sp.solve(last,alpha)[0]-r*r*d*d/(2*ell0*(2*r-1)))
    assert not sp.expand(2*(2*r-1)-r*(r+1)+(r-2)*(r-1))
    print("Free torsion: physical symbols, finite ramification, real strain rank and torsion pole balances verified.")


if __name__ == "__main__":
    verify()
