"""Positive semidefinite flux excludes the global two-sheeted curvature model."""
from flint import fmpz_poly
from curve_degree_two_real_certificate import scaled_coefficients


def positive_roots(f):
    # Exact signed Euclidean chain for the count of roots on (0,+infinity).
    from flint import fmpq_poly
    q=fmpq_poly(f)
    polys=[q,q.derivative()]
    while True:
        rem=-(polys[-2] % polys[-1])
        if not rem:
            break
        rem=rem/abs(rem.leading_coefficient())
        polys.append(rem)
    def changes(sequence):
        signs=[1 if c>0 else -1 for c in sequence if c!=0]
        return sum(a!=b for a,b in zip(signs,signs[1:]))
    left=changes(p[0] for p in polys)
    right=changes(p.leading_coefficient() for p in polys)
    return left-right


def main():
    import sympy as sp
    rows=scaled_coefficients()
    a,b,c=rows[0]
    d,e,l=rows[1]
    h,j,k=rows[2]
    assert c==143 and l==-99
    f0,f1=c*d-l*a,c*e-l*b
    g0,g1=c*h-k*a,c*j-k*b
    H=g0*f1-g1*f0
    resultants=[]
    for x,y in ((f0,f1),(g0,g1),(f0+g0,f1+g1)):
        K=a*y*y-b*x*y+c*x*x
        resultants.append(H.resultant(K,"r"))
    assert [int(f.degrees()[0]) for f in resultants]==[58,68,68]
    common=resultants[0].gcd(resultants[1]).gcd(resultants[2])
    factors=common.factor()[1]
    ring=common.context()
    ss=ring.gens()[0]
    assert any(f==ss and m==18 for f,m in factors)
    assert any(f==4*ss-1 and m==2 for f,m in factors)
    residual=[f for f,m in factors if f.degrees()[0]==24 and m==1]
    assert len(factors)==3 and len(residual)==1
    D=fmpz_poly([0]*25)
    for (i,j),v in residual[0].to_dict().items():
        assert j==0
        D[int(i)]=int(v)
    assert D[0]!=0 and positive_roots(D)==0
    print("s-resultant degrees 58,68,68, gcd=s^18 (4s-1)^2 F24(s), F24 has no nonnegative root",flush=True)
    s,r,U=sp.symbols("s r U")
    for sv,rv,linear in [(sp.Integer(0),-1,r+1),(sp.Rational(1,4),0,r)]:
        original=[]
        for row in rows:
            coeffs=[sum(sp.Integer(int(val))*sv**int(i)*r**int(j) for (i,j),val in cf.to_dict().items()) for cf in row]
            original.append(coeffs[0]*U**2+coeffs[1]*U+coeffs[2])
        rr=[sp.Poly(sp.resultant(original[i],original[j],U),r) for i,j in ((0,1),(0,2),(1,2))]
        common_r=rr[0].gcd(rr[1]).gcd(rr[2]).monic()
        assert common_r.as_expr().expand()==sp.expand(linear**(6 if sv==0 else 2))
        p,q=[sp.Poly(f.subs(r,rv),U) for f in original[:2]]
        assert p.gcd(q).degree()==0
        print("Special s fiber",str(sv),"requires r",rv,"and two coprime U rows",flush=True)


if __name__=="__main__":
    main()
