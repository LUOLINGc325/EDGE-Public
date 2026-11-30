import sympy as S
from itertools import combinations
from curve_quartic_slow_double_reduce import pick,y,t,L,N,s
def clean(f):
    return S.factor(S.together(f)).as_numer_denom()[0]
def strip(f,g):
    while not f.is_zero and f.rem(g).is_zero:f=f.exquo(g)
    return f
def run(case):
    P=pick(case)
    a=S.Rational(3711,231616) if case=='s' else S.Rational(1,36)
    L0=y*t*t/a
    if case=='s':
        D=4+S.Rational(29,64)/a
        R=((5*y-1)*t+4*(1-y))**2-4*y**3*t*t*D
        Q=[S.Poly(clean(R),t,y)]
    else:Q=[S.Poly((5*y-1)*t+4*(1-y),t,y)]
    for j in (-2,-1,1,3):P[j]=S.cancel(P[j].subs(L,L0))
    Q.append(S.Poly(clean(P[3]),t,y))
    cols=[]
    for j in (-2,-1,1):
        p=S.Poly(clean(P[j]),s,N)
        assert p.total_degree()==1
        cols.append(S.Matrix([p.coeff_monomial(s),p.coeff_monomial(N),p.coeff_monomial(1)]))
    out=[S.Matrix.hstack(*cols).det(method='domain-ge')]
    for c0,c1 in combinations(cols,2):
        a,b,c=c0.cross(c1)
        out.append(a*c-b*b)
    for f in out:Q.append(S.Poly(f,t,y))
    g=None
    for F in Q[1:]:
        rr=Q[0].resultant(F)
        G=S.Poly(rr.as_expr(),y).clear_denoms()[1].primitive()[1]
        G=strip(strip(G,S.Poly(y,y)),S.Poly(y-1,y))
        if g is None:g=G
        else:g=g.gcd(G)
        if g.degree()==0:break
    print(case,'rational y factors from necessary rows',S.factor(g.as_expr()),flush=True)
    assert g.degree()==0 or g.count_roots(0,1)==0
if __name__=='__main__':
    run('w')
    run('s')
