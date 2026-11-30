import spatial_curve_zero_fast_chart as C
import sympy as s
from math import prod
q,Z,N,H=s.symbols('q Z N H')
P=list(s.symbols(' '.join(C.profile_names)));A,m,k,_,_,h30,h12,g,h40,h22,h13,h04=P
def val(p,order=0):
    vals=[q,0,s.I]+[-s.I*s.factorial(j) for j in range(4)]+[N,-N,0,0]+P
    r=s.expand(sum(s.Rational(str(c))*prod(v**int(j) for v,j in zip(vals,e) if j) for e,c in p.to_dict().items()))
    r=r.subs(h12,H+A*k-2*A*m)
    # convert q^2 to z; all results at a fixed t-power have common parity.
    u=s.Poly(r,q);z=next(iter(u.terms()))[0][0]%2 if r else 0
    assert all(k[0]%2==z for k,c in u.terms())
    return s.factor(sum(c*Z**(k[0]//2) for k,c in u.terms()))
def run():
    D,F,T=C.rows()
    C.cut=lambda p:(p%C.t**3)%(C.sg*C.sg+1)
    R=C.elimin(C.cut(D),C.cut(F),C.cut(T))
    D0,F0=map(lambda p:val(C.coefficient(p,1,0)),(D,F))
    print('D0,F0',D0,F0,flush=True)
    sol=s.solve((D0,F0),(N,H),dict=True)[0];print('sol',sol,flush=True)
    print('support',len(R),set(int(e[1]) for e in R.to_dict()),flush=True)
    R2=val(C.coefficient(R,1,2));V=s.factor(R2.subs(sol));eta=m**2+3*s.I*g
    assert s.cancel(sol[H]-s.Rational(59,64)-s.Rational(21,4)*Z*eta)==0
    assert s.cancel(sol[N]-s.Rational(5,512)+s.Rational(5,32)*Z*eta)==0
    assert set(int(e[1]) for e in R.to_dict())=={2}
    assert s.cancel(V-s.Rational(15,2)*Z**3*(1-16*Z*eta)*(185-912*Z*eta))==0
    print('The finite simultaneous shear-torsion poles require h*=5/4 or 151/76.',flush=True)
if __name__=='__main__':run()
