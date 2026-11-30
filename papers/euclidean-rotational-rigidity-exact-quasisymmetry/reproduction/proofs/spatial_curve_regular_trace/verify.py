"""Principal parts, kinematic Gram identities and the normalized quartic for a rational mixed curve."""
import sympy as s
A, v, q2, b, t = s.symbols('A v q2 b t', nonzero=True)
q=s.I/4
r=q*q*q2/3
z=q*q*t*t+2*q*r*t**4
w=b+A*t/2+b*A*t*t/2
p=1/t+2*r*t/q
# Higher coefficients cannot contribute to the displayed orders.
def coeff(expr, order):
    return s.factor(s.rem(s.series(expr,t,0,1).removeO().expand().coeff(t,order),b*b+A/2,b))
J=(w-p)**2+v*v
T=(w*w+A+z*z)/(2*z)
assert [coeff(T,k) for k in [-2,-1]]==[-4*A,-8*A*b]
assert [coeff(J,k) for k in [-2,-1]]==[1,-2*b]
assert s.simplify(coeff(J+T/(4*A),0)-(v*v-A+2*q*q2))==0
C=(T-z)*v-w*(w-p)
assert [coeff(C,k) for k in [-2,-1]]==[-4*A*v,-b*(8*A*v-1)]
print('strong principal parts and common constant',s.factor(coeff(J+T/(4*A),0)))
w,z,p,M,T,L,d,C=s.symbols('w z p M T L d C')
T0=(w*w+z*z+A)/(2*z); XXz=2*z*p; XXw=w*w+A-z*z+2*z*M
XT=s.factor(T0.diff(w)*XXw+T0.diff(z)*XXz)
S=T0-z;L0=w-p;C0=S*M-w*L0
assert s.simplify(XT/2-(S*L0+w*M))==0
assert s.factor(C0**2+XT**2/4-(T0**2-A)*(L0**2+M**2))==0
I=s.I;f=w+I*z
rhs=(f*f+A)*(1+(C0-I*XT/2)/(T0*T0-A))
assert s.factor(XXw+I*XXz-rhs)==0
print('three exact kinematic Gram and separated angular identities')
h,j,g,c=s.symbols('h j g c');R=g*g-A
T1=g+h*h/2;J1=j+h-h*h/(8*A);C1=c-h/4+v*h*h/2
N=s.Poly(4*((T1*T1-A)*J1-C1*C1),h)
assert s.factor(N.nth(1)-4*(R+c/2))==0
assert s.factor(N.nth(0)-4*(R*j-c*c))==0
P=s.Poly.from_dict({(i-2,):N.nth(i) for i in range(2,7)},h).as_expr()
assert s.expand(P-(-h**4/(8*A)+h**3+(j-g/(2*A)-v*v)*h*h+(4*g+v)*h+4*g*j-R/(2*A)-4*c*v-s.Rational(1,4)))==0
assert s.expand(P.subs(h,h+2*A)).coeff(h,3)==0
print('quartic',s.collect(P,h));print('regular trace branches c=-2R, R(j-4R)=0')
