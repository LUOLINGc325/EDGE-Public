"""Exact physical elimination and validated Euclidean period of the quartic.

Run with the product's associated algebra-lib and symbolic-lib in PYTHONPATH.
"""
from flint import arb, ctx, fmpq
import sympy as sp
from spatial_curve_period_rows import quartic_rows, coefficient


def physical_polynomials():
    ring, (D, F) = quartic_rows('strong linear')
    symbol = dict(zip(ring.names(), sp.symbols(' '.join(ring.names()))))
    b, r, j, q, m, h12, k1, h03 = [symbol[n] for n in ('b','r','j','q','m','h12','k1','h03')]
    t, v, h, k = sp.symbols('t v h k')
    sub = {q:2*(1-t), j:t*r, m:b*v, k1:b*k, h12:b**3*h}
    def coeff(row, parity, power):
        return sp.sympify(str(coefficient(row,parity,power)).replace('^','**'), locals=symbol)
    assert sp.factor(coeff(D,1,3).subs(sub, simultaneous=True)) == 12*b**3*h03*(r+2)
    def normalized(row, power, weight):
        value = sp.cancel(coeff(row,0,power).subs({h03:0, **sub}, simultaneous=True)/b**weight)
        value = sp.factor(value.subs(b**-3,16*t*t*r*r*(1-r)))
        assert not value.has(b)
        return value
    d1,d3,d4 = [normalized(D,i,5) for i in (1,3,4)]
    a1 = sp.factor((2*d1+r*d4)/r)
    a2 = sp.factor((2*(t-1)*d4-d3)/(2*r))
    c = sp.factor(normalized(F,-1,6)/(-16*r**3*t**3*(r-1)))
    assert not (a1.has(k,h) or a2.has(k,h) or c.has(v,h,k))
    expected_c = ((10*r*r-4*r-24)*t*t+(-13*r*r-20*r+36)*t-6*r*r+18*r-12)
    assert sp.expand(c-expected_c) == 0
    for branch,highest,expected in [('strong quadratic',5,-8*r*r),('weak quadratic',4,-2*r*r)]:
        _, (quad_D,_) = quartic_rows(branch)
        leading = sp.simplify(coeff(quad_D,0,highest)/b**5)
        assert leading == expected
    print('two quadratic branches, leading D',-8*r*r,-2*r*r)
    return r,t,v,a1,a2,c


def ball_value(poly,variables,values):
    total = arb(0)
    for exponents,co in sp.Poly(poly,*variables).terms():
        term = arb(fmpq(int(co.p),int(co.q)))
        for value,n in zip(values,exponents):
            term *= value**n
        total += term
    return total


def isolate():
    r,t,v,a1,a2,c = physical_polynomials()
    v_res = sp.subresultants(a1,a2,v)
    t_res = sp.subresultants(v_res[-1],c,t)
    assert sp.degree(v_res[-2],v) == sp.degree(t_res[-2],t) == 1
    univariate = sp.Poly(t_res[-1],r).primitive()[1]
    factors = sp.factor_list(univariate.as_expr())[1]
    assert len(factors)==2 and all(n==1 for f,n in factors)
    u = next(f for f,n in factors if sp.degree(f,r)>1)
    assert sp.degree(u,r)==27 and sp.cancel(univariate.as_expr()/((r-1)*u)).is_constant()
    polynomial = sp.Poly(u,r)
    intervals = polynomial.intervals(eps=sp.Rational(1,10**95))
    boxes = [ab for ab,n in intervals if 0<ab[0]<ab[1]<1]
    assert len(boxes)==polynomial.count_roots(0,1)==2
    print('eliminant factors, real radii', [sp.degree(f,r) for f,n in factors], len(boxes))
    def ratio(subresultant,variable,inputs,values):
        leading,constant = sp.Poly(subresultant,variable).all_coeffs()
        den = ball_value(leading,inputs,values)
        assert den.abs_lower()>0
        return -ball_value(constant,inputs,values)/den
    for lo,hi in boxes:
        mid = (lo+hi)/2
        radius = (hi-lo)/2
        rb = arb(fmpq(int(mid.p),int(mid.q)),arb(fmpq(int(radius.p),int(radius.q))))
        tb = ratio(t_res[-2],t,[r],[rb])
        vb = ratio(v_res[-2],v,[r,t],[rb,tb])
        yield rb,tb,vb


def period(r,t,v,n=8192):
    j,q = r*t,2*(1-t)
    sq = r.sqrt()
    c = 2*j*(1-r).sqrt()
    offset = v+1+r/2-q
    assert j>0 and q>0
    P = 2*arb.pi()
    h = P/n
    D0,D1,D2 = 0,0,0
    A,X,Y,Z = 1,0,0,0
    for i in range(n):
        x = 1+sq*(h*(2*i+1)/2).cos()
        H = j+q*x
        ax,az = 1+offset/H,c/(x*H)
        norm = (ax*ax+az*az).sqrt()
        scale = (h*norm/2).sin()/norm
        a,u,w = (h*norm/2).cos(),ax*scale,az*scale
        ds = h/H
        D0 += ds*(1-2*(Y*Y+Z*Z))
        D1 += ds*2*(X*Y+A*Z)
        D2 += ds*2*(X*Z-A*Y)
        A,X,Y,Z = A*a-X*u-Z*w, A*u+a*X+Y*w, a*Y+Z*u-X*w, A*w+a*Z-Y*u
    score = X*D0+Y*D1+Z*D2
    xmin = 1-sq
    hmin = j+q*xmin
    gmax = 1/hmin
    gprime = q*sq/hmin**2
    kmax = c/(xmin*hmin)
    omax = 1+abs(offset)/hmin+kmax
    oprime = abs(offset)*gprime+kmax*sq*(1/xmin+q/hmin)
    error = P*h*(gmax*(3*P*oprime/4+omax)+gprime/2)
    assert score.abs_lower()>error.abs_upper()
    print('r,t,v',*[z.str(12) for z in (r,t,v)])
    print('quaternion vector dot displacement',score.str(15),'full discretization error',error.str(12))
    print('rigorous signed interval',(score+arb(0,error.abs_upper())).str(4))


if __name__=='__main__':
    ctx.prec=500
    for box in isolate():
        period(*box)
