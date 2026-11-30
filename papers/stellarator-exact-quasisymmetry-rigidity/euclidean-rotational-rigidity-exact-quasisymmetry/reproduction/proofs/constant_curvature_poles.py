"""Local shear and Frenet-torsion obstructions on the constant-curvature phase curve."""
from functools import lru_cache
from math import factorial, prod

from flint import fmpq_mpoly_ctx
import sympy as sp

from planar_axis_certificate import names
from spatial_arclength_certificate import reduced_rows


start = names.index("tau")
profiles = names[9:start]
labels = ("v","z","iz","c","b1","b2","b3",*profiles)
ring = fmpq_mpoly_ctx.get(labels)
v,z,iz,*data = ring.gens()
bs,par = data[:4],data[4:]
zero = ring.constant(0)
symbols = sp.symbols(" ".join(labels))
Z,C = symbols[1],symbols[3]
A,m,k1,k2,P2,h30,h12,h03,h40,h22,h13,h04 = symbols[7:]


def physical_terms(row):
    return [(k,sp.Rational(str(co))) for k,co in row.to_dict().items() if not any(k[3:9])]


def base(key,co):
    return co*Z**((key[0]-key[1])//2)*prod(q**n for q,n in zip(symbols[7:],key[9:start]) if n)


def weights(key,shift):
    return key[2]+sum((shift+j)*n for j,n in enumerate(key[start:]))


def series(rows,shift):
    """v=1/w, T=v**shift*tau. Compute the first four normalized Laurent coefficients."""
    def cut(poly):
        return ring.from_dict({k:c for k,c in (poly%(z*iz-1)).to_dict().items() if k[0]<=3})

    series0 = sum((b*v**j for j,b in enumerate(bs)),zero)
    K = 1+(par[0]+2*par[1]*z+z*z)*v**2-2*z*v**(2-shift)*series0
    jets = [series0]
    for j in range(6):
        f = jets[-1]
        jets.append(cut(K*((j+shift)*f-v*f.derivative(0))))

    @lru_cache(None)
    def jet_monomial(indices):
        q = ring.constant(1)
        for f,n in zip(jets,indices):
            if n:
                q = cut(q*f**n)
        return q

    out = []
    for row in rows:
        terms = [(k,c) for k,c in row.to_dict().items() if not any(k[3:9])]
        high = max(weights(k,shift) for k,c in terms)
        S = zero
        for k,c in terms:
            off = high-weights(k,shift)
            if off>3:
                continue
            exponent = (k[0]-k[1])//2
            rad = z**exponent if exponent>=0 else iz**(-exponent)
            coeff = c*rad*prod(q**n for q,n in zip(par,k[9:start]) if n)
            S += cut(v**off*coeff*jet_monomial(k[start:]))
        coefficients = [0]*4
        for k,c in cut(S).to_dict().items():
            coefficients[k[0]] += (sp.Rational(str(c))*Z**(k[1]-k[2])*
                                   prod(q**n for q,n in zip(symbols[3:],k[3:]) if n))
        out.append(coefficients)
    return out


def verify_pole_orders(first):
    terms = physical_terms(first)
    r = sp.symbols("r",positive=True)
    # Distinct affine weights of t=(w-W)^(-r), t'=w'*dt/dw at finite W.
    finite = [(sum((j+1)*n for j,n in enumerate(k[start:])),sum(j*n for j,n in enumerate(k[start:])))
              for k,co in terms]
    assert all(i<=4 and j<=2 for i,j in finite)
    c,W = sp.symbols("c W",nonzero=True)
    jets = [c*(2*Z*c)**j*prod(r+l*(r+1) for l in range(j)) for j in range(7)]
    result = sum(base(k,co)*W**k[2]*prod(u**n for u,n in zip(jets,k[start:]) if n)
                 for (k,co),ij in zip(terms,finite) if ij==(4,2))
    assert not sp.expand(result+64*c**4*r*Z**2*(3*r+1))
    infinite = [(sum(k[start:]),weights(k,0)) for k,co in terms]
    assert all(j<=2 and 2*i+j<=6 for i,j in infinite)
    result = sum(base(k,co)*prod((c*sp.rf(r,j))**n for j,n in enumerate(k[start:]) if n)
                 for (k,co),ij in zip(terms,infinite) if ij==(2,2))
    assert not sp.expand(result+8*c**2*(r-1)*(4*r+1))


def projected(row,shift,initial,delta):
    terms = physical_terms(row)
    high = max(weights(k,shift) for k,co in terms)
    result = 0
    for k,co in terms:
        if weights(k,shift)!=high:
            continue
        ee = k[start:]
        for j,n in enumerate(ee):
            if n:
                result += base(k,co)*n*delta[j]*prod(u**(b-(i==j)) for i,(u,b) in enumerate(zip(initial,ee))
                                                       if b-(i==j))
    return sp.factor(result)


def exceptional_half(rows):
    """Linearize to relative powers 5/2 and 7/2, including the coefficient of v in K."""
    r,c = sp.Rational(5,2),sp.I
    init,first,amplitude,advance,following = [c],[m+Z],[sp.S.One],[sp.S.Zero],[sp.S.One]
    for j in range(6):
        init.append((j+1)*init[j])
        first.append(j*first[j]-2*Z*c*(j+1)*init[j])
        amplitude.append((j+1-r)*amplitude[j])
        advance.append((j-r)*advance[j]-2*Z*c*(j+1-r)*amplitude[j]-2*Z*(j+1)*init[j])
        following.append((j-r)*following[j])
    matrix = []
    for row in rows[:2]:
        terms = physical_terms(row)
        high = max(weights(k,1) for k,co in terms)
        head = projected(row,1,init,following)
        tail = 0
        for k,co in terms:
            gap = high-weights(k,1)
            ee = k[start:]
            if gap>1:
                continue
            factor = base(k,co)*prod(u**n for u,n in zip(init,ee) if n)
            def linear(values):
                return sum(n*d/u for n,d,u in zip(ee,values,init) if n)
            if gap:
                tail += factor*linear(amplitude)
            else:
                cross = sum(n*h*d/u**2 for n,h,d,u in zip(ee,first,amplitude,init) if n)
                tail += factor*(linear(advance)+linear(amplitude)*linear(first)-cross)
        matrix.append([head,sp.factor(tail)])
    assert sp.Matrix(matrix) == sp.Matrix([[-56*sp.I,28*Z],[280*sp.I/(3*Z),sp.Rational(1264,3)]])


def exact_profiles(rows):
    r = sp.symbols("r")
    initial = [factorial(j)*C for j in range(7)]
    delta = [sp.rf(1-r,j) for j in range(7)]
    assert not sp.expand(projected(rows[0],1,initial,delta)+8*C*r*(2*r-5))
    exceptional_half(rows)
    table = series(rows,1)
    b1,b2,b3 = symbols[4:7]
    d,f = (row[1] for row in table[:2])
    assert not sp.cancel((f-f.diff(b1)*d/d.diff(b1))+144*C*(C*C+1))
    sub = {C:sp.I}
    for j,b in enumerate((b1,b2),1):
        eq = table[0][j].subs(sub,simultaneous=True)
        sub[b] = sp.factor(-eq.subs(b,0)/eq.diff(b))
    assert sub[b1] == m+Z
    d,f = [row[3].subs(sub,simultaneous=True) for row in table[:2]]
    result = sp.factor(Z*(f-f.diff(b3)*d/d.diff(b3)))
    assert not sp.expand(result-1008*h03*Z-sp.I*(-64*A*k1+128*A*m+64*h12-336*m*m*Z-59))
    return {h03:0,h12:A*k1-2*A*m+sp.Rational(21,4)*m*m*Z+sp.Rational(59,64)}


def bounded_pole(rows,strong):
    table = series(rows,0)
    q = -Z*table[0][0]/2
    f = -3*Z**2*table[1][0]/2
    assert not sp.expand(f+5*q-24*Z*Z*(27*m-14*C+51*Z))
    endpoint = (27*m+51*Z)/14
    b1 = symbols[4]
    sub = {**strong,C:endpoint}
    for eq,want in zip(table[:2],(-4*b1*(39*m+97*Z)/7,20*b1*(39*m+433*Z)/(21*Z))):
        assert not sp.expand(eq[1].subs(sub,simultaneous=True)-want)
    r,h = sp.symbols("r h")
    initial = [C]+[sp.S.Zero]*6
    delta = [sp.rf(-r,j) for j in range(7)]
    slopes = []
    for row,scale in zip(rows,(8*Z,sp.Rational(8,3),sp.Rational(16,3))):
        slope = projected(row,0,initial,delta).subs(C,endpoint)
        slope = sp.cancel(slope.subs(m,Z*h)/scale)
        assert Z not in slope.free_symbols
        slopes.append(slope)
    resultant = sp.Poly(sp.resultant(slopes[0],slopes[1],h),r).monic()
    assert resultant == sp.Poly((r+2)*(2*r-7)*(2*r-1)*(r*r-5*r-4),r).monic()
    assert sp.factor(slopes[0].subs(r,sp.Rational(1,2))) == sp.Rational(5,2)


def conic(first,strong):
    M,w,R = sp.symbols("M w R")
    def red(poly):
        return sp.rem(poly,w*w+M*M-R,w).expand()
    jets = [Z+m-M]
    for _ in range(6):
        f = jets[-1]
        jets.append(red((2*Z-M)*(M*f.diff(w)-w*f.diff(M))))
    value = sum(base(k,co)*w**k[2]*prod(q**n for q,n in zip(jets,k[start:]) if n)
                for k,co in physical_terms(first))
    eq = sp.Poly(red(value.subs(strong,simultaneous=True).subs(A,Z**2-R)),w,M)
    assert not sp.expand(-32*Z*eq.coeff_monomial(M*M)-(256*R*Z+80*m*m*Z-5))
    assert not sp.expand(-8*eq.coeff_monomial(M)-(-256*R*Z+400*m*m*Z-69))


if __name__ == "__main__":
    rows = reduced_rows()
    verify_pole_orders(rows[0])
    strong = exact_profiles(rows)
    bounded_pole(rows,strong)
    conic(rows[0],strong)
    print("Constant curvature: finite poles, two unique divergent germs, bounded fiber and conic excluded.")
