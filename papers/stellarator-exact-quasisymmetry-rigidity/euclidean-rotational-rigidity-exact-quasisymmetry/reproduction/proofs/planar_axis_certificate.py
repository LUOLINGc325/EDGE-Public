"""Exact physical curl and algebraic-axis obstruction for arbitrary planar transverse profiles."""
from functools import lru_cache
from math import factorial

from flint import fmpq, fmpq_mpoly_ctx
import sympy as sp

from orthogonal_axis_certificate import Disk, physical_curl_rows


names = ("a ia w p p1 p2 p3 p4 p5 A m k1 k2 P2 h30 h12 h03 h40 h22 h13 h04 "
         "tau tau1 tau2 tau3 tau4 tau5 tau6").split()
ring = fmpq_mpoly_ctx.get(tuple(names))
a, ia, w, p, p1, p2, p3, p4, p5, A, m, k1, k2, P2, h30, h12, h03, h40, h22, h13, h04, *torsions = ring.gens()
tau = torsions[0]
one, zero = ring.constant(1), ring.constant(0)
relation = a*ia-1


def derivative(poly,twist,variable_twist):
    directions = ((0,a*p),(1,-ia*p),(2,A+2*(m-twist)*a*a+a**4+w*w),
                  (3,p1),(4,p2),(5,p3),(6,p4),(7,p5))
    value = sum((poly.derivative(j)*v for j,v in directions),zero)
    if variable_twist:
        offset = names.index("tau")
        value -= 2*p*sum((v*poly.derivative(offset+j) for j,v in enumerate(torsions[1:])),zero)
    return value % relation


class Section(Disk):
    degree_limit = 4
    coefficient_zero = zero
    simplify = staticmethod(lambda f: f % relation)
    twist = zero
    variable_twist = False

    @staticmethod
    def coefficient(value):
        return ring.constant(value) if isinstance(value,(int,fmpq)) else value

    def axis(self):
        return type(self)({k:v for k,f in self.items() if (v:=derivative(f,self.twist,self.variable_twist))})


class ConstantTorsionSection(Section):
    twist = tau


class AlgebraicTorsionSection(ConstantTorsionSection):
    # tau_j=(x*d/dx)^j tau for x=1/a^2.
    variable_twist = True


def planar_rows(section=Section):
    profiles = (A,zero,one,m,k1,k2,P2,h30,zero,h12,h03,h40,zero,h22,h13,h04)
    return physical_curl_rows(section,profiles,(ia/2,zero,section.twist),(a,zero,ia),
                              a*a,first_height=w*ia)


def finite_time_symbol(rows, section):
    """Eliminate the fourth arclength derivative without dividing by w-p."""
    first, second, third = rows
    def ds(poly):
        return derivative(poly, section.twist, section.variable_twist)

    reduced = (second - ia**2 * ds(ds(first))/3) % relation
    for row, order in ((first, 2), (reduced, 3)):
        assert max(sum(j*n for j,n in enumerate(key[3:9])) for key in row.to_dict()) == order
    assert first.derivative(5) == 16*(w-p)
    assert first.derivative(4).derivative(4) == -32
    expected = 16*(a*a+m-section.twist) + 16*ia**2*w*(w-p)/3
    assert not (reduced.derivative(6)-expected) % relation
    h = (-13*a*a+5*ia**2*w*w+2*ia**2*A-8*m+14*section.twist)/3
    twice = ds(ds(first))
    last = (third+ia**2*w*ds(twice)/3+w*ds(reduced)-h*twice) % relation
    fourth_order = -32*a*a*(p1*p3+p2*p2)
    remainder = (last-fourth_order) % relation
    assert max(sum(j*n for j,n in enumerate(key[3:9])) for key in remainder.to_dict()) == 3
    # At a possible ramification value, the remaining p''' coefficient is independent of p'.
    if section.variable_twist:
        collision = list(ring.gens())
        collision[2] = p
        collision[names.index("tau")] = a*a+m
        slope = remainder.derivative(6).compose(*collision)
        assert not (slope-32*a*a*(p*p+A-a**4)) % relation
        collision[4] = p*p+A-a**4
        assert not (first.derivative(4).compose(*collision)-ia**2) % relation


def normalized(rows):
    assert rows[0].derivative(5) == 16*(w-p)
    assert rows[0].derivative(4).derivative(4) == -32
    assert rows[0].derivative(2).derivative(2).derivative(2) == -384*p
    # Substituting p'' and its derivatives into V3 cannot leave a (p')^4 term.
    highest = zero
    for key,value in rows[1].to_dict().items():
        jets = key[4:9]
        degree = sum(j*n for j,n in enumerate(jets,1))
        assert degree <= 4
        if degree == 4:
            rest = ring.from_dict({key[:4]+(0,)*5+key[9:]:value})
            gap = 4-sum(j*n for j,n in enumerate(jets))
            highest += rest*(p-w)**gap*(-1)**jets[1]*3**jets[2]*(-15)**jets[3]
    assert not highest % relation

    result = []
    for weight,row in zip((4,5,7),rows):
        terms = []
        for key,value in row.to_dict().items():
            assert (key[0]-key[1]) % 2 == 0
            jet_degree = sum((j+1)*n for j,n in enumerate(key[3:9]))
            shift = weight-(key[0]-key[1])//2-key[2]-jet_degree
            assert shift >= 0
            terms.append((int(shift),int(key[2]),tuple(map(int,key[3:9])),
                          tuple(map(int,key[9:])),value))
        result.append(terms)
    return result


def boundary_rows(tables):
    # All rational functions for the limiting flow have powers of P-W as denominators.
    W,P,Z = sp.symbols("W P Z")
    zs = (P,Z,*sp.symbols("Z2:6"))
    equations = []
    for idx,terms in enumerate(tables):
        bounds = [max((sum((j+1)*n for j,n in enumerate(js))
                       for shift,_,js,_,_ in terms if bool(shift)==part),default=0)
                  for part in (False,True)]
        assert bounds[0] <= (4,6,7)[idx] and bounds[1] <= (2,4,6)[idx]
        expr = 0
        for shift,wp,js,profiles,value in terms:
            if shift:
                continue
            assert not any(profiles)
            expr += sp.Rational(str(value))*W**wp*sp.prod(z**n for z,n in zip(zs,js))
        equations.append(expr)
    slope = equations[0].diff(zs[2])
    assert sp.expand(slope-16*(W-P)) == 0
    third = sp.cancel(-equations[0].subs(zs[2],0)/slope)
    dw,dp,dz = 1+W*W-2*P*W, Z-2*P*P, sp.cancel(third-4*P*Z)
    divided = [P,Z,third]
    for j in range(2,5):
        q = divided[-1]
        divided.append(sp.cancel(dw*q.diff(W)+dp*q.diff(P)+dz*q.diff(Z)+2*(j+1)*P*q))
    rows = [sp.factor(f.subs(dict(zip(zs[2:],divided[2:])),simultaneous=True))
            for f in equations[1:]]

    polynomials = fmpq_mpoly_ctx.get(("w","p","z"))
    ww,pp,_ = polynomials.gens()

    def convert(expr):
        return polynomials.from_dict({k:fmpq(str(v)) for k,v in sp.Poly(expr,W,P,Z).terms()})

    F,G = [convert(sp.fraction(f)[0]) for f in rows]
    nom,den = sp.fraction(dz)
    velocity = tuple(map(convert,(den*dw,den*dp,nom)))

    def flow(poly):
        return sum((v*poly.derivative(j) for j,v in enumerate(velocity)),polynomials.constant(0))

    projection = F.resultant(G,2)
    assert projection and F.degrees()[2] == 3
    for extra in (flow(F),flow(G)):
        projection = projection.gcd(F.resultant(extra,2))
    expected = (pp-ww)**4*((pp-ww)**2+1)
    assert projection / projection.leading_coefficient() == expected
    Q = sp.Symbol("Q")
    limits = []
    for poly,weight in zip(rows,(4,6)):
        num,den = sp.fraction(poly)
        high = sp.Poly(num.subs(Z,Q*P**2),P)
        bottom = sp.Poly(den,P)
        assert high.degree()-bottom.degree() == weight
        limits.append(sp.factor(high.LC()/bottom.LC()))
    assert sp.degree(sp.gcd(*limits),Q) == 0
    characteristic = equations[0].subs({P:W,Z:W**2+1},simultaneous=True)
    assert sp.expand(characteristic+24*(6*W**2+1)) == 0
    # At the representative W=0, the +i root is simple as a simultaneous root in P,Z.
    jac = sp.Matrix(rows).jacobian([P,Z]).subs({W:0,P:sp.I,Z:-1}).det()
    assert jac != 0
    return equations,zs,W


def lift_at_isotropic_root(tables, *, constant_torsion=False, variable_torsion=False):
    # A smooth formal graph on the dominant complex branch has
    # P=W+i+i*m*x+x^2 u(W)+O(x^3). Inspect the W-jet of the original three rows.
    cutoff = 3
    spatial = constant_torsion or variable_torsion
    jet_order = (5 if spatial else cutoff)+5
    labels = ["i","x","W",*names[9:],*["u"+str(j) for j in range(jet_order+1)]]
    ctx = fmpq_mpoly_ctx.get(tuple(labels))
    ii,x,ww,*data = ctx.gens()
    profiles = data[:len(names[9:])]
    coeffs = data[len(names[9:]):]
    mm,aa = profiles[1],profiles[0]
    unit,nil = ctx.constant(1),ctx.constant(0)
    twist_index = names[9:].index("tau")
    tt = profiles[twist_index] if spatial else nil

    def trim(f,xorder,wdegree):
        f = f % (ii*ii+1)
        return ctx.from_dict({k:c for k,c in f.to_dict().items()
                              if k[1]<=xorder and k[2]<=wdegree})

    def residuals(p_series,xorder,wdegree,exceptional=False):
        # Differentiating the initial W-polynomial can cost at most five powers.
        local_profiles = list(profiles)
        if exceptional:
            for key in ("m","h03"):
                local_profiles[names[9:].index(key)] = nil
        velocity = 1+ww**2-2*p_series*ww+2*(local_profiles[1]-tt)*x+aa*x**2
        jets = [p_series]
        for j in range(5):
            v = jets[-1]
            euler = x*v.derivative(1)
            if variable_torsion:
                lhs = labels.index("tau")
                euler += sum((t*v.derivative(lhs+j) for j,t in enumerate(profiles[twist_index+1:])),nil)
            jets.append(trim(-2*p_series*euler+velocity*v.derivative(2)
                             +2*(j+1)*p_series*v,xorder,wdegree+4-j))

        @lru_cache(None)
        def monomial(key):
            if not any(key):
                return unit
            j = next(j for j,n in enumerate(key) if n)
            remaining = list(key)
            remaining[j] -= 1
            return trim(jets[j]*monomial(tuple(remaining)),xorder,wdegree)

        out = []
        for terms in tables:
            row = nil
            for shift,wp,js,prof,value in terms:
                if shift>xorder:
                    continue
                factor = ctx.constant(value)*x**shift*ww**wp
                for var,n in zip(local_profiles,prof):
                    if n:
                        factor *= var**n
                row += factor*monomial(js)
            out.append(trim(row,xorder,wdegree))
        return out

    first = ww+ii+ii*(mm-tt)*x
    # Degree in W is at most max(wp + sum((j+1) js[j])) in these two coefficients.
    degree = max(wp+sum((j+1)*n for j,n in enumerate(js))
                 for row in tables for shift,wp,js,_,_ in row if shift<=1)
    assert not any(residuals(first,1,degree))
    u = sum((v*ww**j for j,v in enumerate(coeffs)),nil)
    rows = residuals(first+x*x*u,2,cutoff)
    def coefficients(rows,order,degree):
        equations = []
        for row in rows:
            parts = [{} for _ in range(degree+1)]
            for key,val in row.to_dict().items():
                assert key[1] == order
                mon = key[3:]
                terms = parts[key[2]]
                terms[mon] = terms.get(mon,0)+sp.I**key[0]*sp.Rational(str(val))
            equations.extend(parts)
        return equations

    equations = coefficients(rows,2,cutoff)
    monomials = {key for row in equations for key in row}
    unknown = sorted(key for key in monomials if any(key[len(profiles):]))
    assert all(sum(key)==1 for key in unknown)
    h_key = tuple(int(n=="h03") for n in labels[3:])
    m_key = tuple(2*int(n=="m") for n in labels[3:])
    assert monomials-set(unknown) == {h_key,m_key}
    matrix = sp.Matrix([[row.get(key,0) for key in [*unknown,h_key,m_key]] for row in equations])
    reduced,pivots = matrix.rref()
    assert matrix.shape==(12,10) and len(unknown)==8
    assert pivots==tuple(range(9))
    assert tuple(reduced[8,:]) == (0,)*8+(1,sp.I/3)

    if spatial:
        # Real profiles force m=h03=0. The first two coefficients of the unique
        # graph are then exact through x^2 for every W, before taking W-jets.
        second = ww+ii-ii*tt*x
        degree = max(wp+sum((j+1)*n for j,n in enumerate(js))
                     for row in tables for shift,wp,js,_,_ in row if shift<=2)
        assert not any(residuals(second,2,degree,exceptional=True))
        rows = residuals(second+x**3*u,3,5,exceptional=True)
        if variable_torsion:
            # At the finite branch of the torsion, every positive Euler derivative
            # vanishes. The trial has just been checked *before* this specialization.
            rows = [row.subs(dict.fromkeys(names[names.index("tau")+1:],0)) for row in rows]
        equations = coefficients(rows,3,5)
        monomials = {key for row in equations for key in row}
        variable = sorted(key for key in monomials if any(key[len(profiles):]))
        fixed = sorted(monomials-set(variable))
        assert all(sum(key)==1 for key in variable)
        assert fixed[0] == (0,)*len(fixed[0])
        order = variable+fixed
        matrix = sp.Matrix([[row.get(key,0) for key in order] for row in equations])
        reduced,_ = matrix.rref()
        assert matrix.shape == (18,13) and len(variable) == 10
        impossible = [int(k==len(variable)) for k in range(len(order))]
        assert impossible in reduced.tolist()


def verify_quadratic_shear():
    s = sp.Symbol("s")
    d = sp.Function("D")(s)
    potential = sp.Function("V")(s)
    w = d.diff(s)/(4*d)+sp.sqrt(d)/2
    equation = 4*d*d.diff(s,2)-5*d.diff(s)**2-4*d**3-16*potential*d**2
    assert sp.simplify(16*d**2*(w.diff(s)-w*w-potential)-equation) == 0


if __name__ == "__main__":
    tables = normalized(planar_rows())
    boundary_rows(tables)
    lift_at_isotropic_root(tables)
    spatial = normalized(planar_rows(ConstantTorsionSection))
    boundary_rows(spatial)
    lift_at_isotropic_root(spatial,constant_torsion=True)
    variable = normalized(planar_rows(AlgebraicTorsionSection))
    count = names.index("tau")-9
    for row,order,power,weighted in zip(variable,(2,4,5),(3,5,7),(9,15,21)):
        assert max(max((j for j,n in enumerate(js) if n),default=0) for _,_,js,_,_ in row) == order
        assert max(max((j for j,n in enumerate(prof[count:]) if n),default=0)
                   for _,_,_,prof,_ in row) == order
        assert max(wp for _,wp,_,_,_ in row) == power
        assert max(3*wp+sum(prof[:count]) for _,wp,_,prof,_ in row) == weighted
    boundary_rows(variable)
    lift_at_isotropic_root(variable,variable_torsion=True)
    verify_quadratic_shear()
    print("Planar and variable algebraic-torsion projections, 12-row and 18-row obstructions verified.")
