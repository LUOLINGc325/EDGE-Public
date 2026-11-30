"""All potentially fractional modes and the polar weighted symbols, in characteristic zero."""
from unit_chart import *
ell=S.symbols('ell')
field=S.Matrix([sym(q) for q in F[:6]]);Cfull=sym(C)
cen={V:0,H:2,K:-2,T:0,EE:(X-2)/4}
jac=field.jacobian(vs[:6]).subs(cen)
lin=S.Matrix([Cfull]).jacobian(vs[:6]).subs(cen)
assert S.factor(jac.charpoly(ell).as_expr()-ell*(ell-2)**3*(ell+2)*(ell-X))==0
r=S.Matrix([-2*X*(X+2)/(X-2),-2,-2*(X+2)/(X-2),2,0,1])
assert (jac*r-X*r).applyfunc(S.factor)==S.zeros(6,1)
assert not S.factor((lin*r)[0]-2*(X-8)*(X-4)*(X+2)/(X-2))

# r<1 and z=0 or infinity in the leading finite charts.
mixed0={T:0,V:0}
def at(d):
    return [S.factor(row.subs(mixed0).subs(d)) for row in [sym(F[0]),sym(F[1]),Cfull]]
assert at({X:0,H:-K,EE:K/4})==[0,0,2*(K-2)**2*(K+1)*(K+2)]
assert at({X:0,H:0,EE:0})[0]==-2*K**2*(K+2)
assert not S.factor(at({X:2,H:2,EE:0})[0]+2*K*(K+1)*(K+2))
assert at({K:-2,H:2,EE:(X-2)/4})==[0,0,0]

# z=Z finite nonzero, x,h,k have at most the same pole, v double.
# When x,h are bounded, the same formula specializes to x=h=0.
a,d,g=S.symbols('a d g')
lead=S.Poly(sym(C0).subs({V:a*K**2,H:d*K,X:g*K}),K).LC()
assert not S.factor(lead-(1+a)*(1+a+d*d-g*(d+1)/2))
print('Verified finite-z symbols, mixed stationary rows and observable positive spectrum.')
