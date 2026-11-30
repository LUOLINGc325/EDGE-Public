"""Paired double poles and nonsquare z on an elliptic phase, global conic coordinates."""
import sympy as s
R,S,x,b,c,d,p,q,f,E,A=s.symbols('R S x b c d p q f E A',nonzero=True)
K=p*p+q*q;G=c*c+2*c*p*x-q*q*x*x
def red(y):
    y=s.rem(y,S*S-G,S);return s.rem(y,R*R-x-d,R)
def X(y):return red((S*s.diff(y,R)+2*R*S*s.diff(y,x)+2*R*(c*p-q*q*x)*s.diff(y,S))/b)
z=c+p*x+S;w=E+f*R-q*x+p*(S+c)/q
M2=red(X(w)-w*w-A+z*z)
def zj(y):return s.Poly(s.factor(y.subs({S:-c,x:0})),R)
if __name__=='__main__':
    ms=zj(M2);ds=zj(X(M2))
    a0=s.solve(ms.coeff_monomial(1),A)[0];e0=s.solve(ms.coeff_monomial(R),E)[0]
    print('zero A,E',a0,e0,flush=True)
    di=-b*b/(32*c*K);ss={E:e0,d:di}
    j0=s.factor(ds.coeff_monomial(1).subs(ss));j1=s.factor(ds.coeff_monomial(R).subs(ss))
    print('second',j0,j1,flush=True)
