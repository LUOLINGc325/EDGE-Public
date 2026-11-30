import sympy as S
from curve_quartic_slow_half_reduced import reduce_D

def main():
    n,a,s,H,y,T=S.symbols("n a s H y T")
    F={key:S.sympify(str(f).replace("^","**")) for key,f in reduce_D()}
    def lin(f,g):
        p=S.Poly(f,g)
        assert p.degree()==1 and not(p.nth(1).free_symbols)
        return -p.nth(0)/p.nth(1)
    vals={y:lin(F["P17"],y)}
    assert vals[y]==S.Rational(459,109)
    vals[s]=lin(F["P15"].subs(vals),s)
    vals[n]=lin(F["P13"].subs(vals),n)
    k=S.Poly(F["P12"].subs(vals),T).clear_denoms()[1].primitive()[1]
    h=S.Poly(vals[s]-vals[n]**2,T).clear_denoms()[1].primitive()[1]
    print(vals,k,h,k.gcd(h),flush=True)
    assert k.gcd(h).degree()==0
if __name__=="__main__":main()
