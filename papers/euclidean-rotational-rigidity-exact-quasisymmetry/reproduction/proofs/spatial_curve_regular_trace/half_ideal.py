"""Compute the fixed half-ratio Gram ideal from the homogeneous physical identities."""
import sympy as s
from certificate_singular import run_singular

# h=r/A, g=A*g_phys, t=A^3, K=A^2*j. All other amplitudes are
# homogeneous after multiplication by a unit power of A. The inverse h
# only occurs after the r=0 component has been treated below.
h, g, t, K = s.symbols('h g t K')
q = -s.Rational(1, 2)
Am, Av, h_profile = s.Rational(35, 12), s.Rational(13, 3), s.Rational(1, 4)
strong_D = (5*g/12 + Av/3 + 4*Av**2/3 - 7*K/3 + Am**2
            + (-4*h_profile+s.Rational(11, 3))*t)
# In the strong chart b^2=-A/2, k=b^-3, and the scaled variables in
# strong_quartic.py are g_phys/b, v/b, j_phys/b^2, m/b. Check the change
# of coordinates directly against its first raw Laurent coefficient.
b = s.symbols('b', nonzero=True)
A = -2*b**2
first_raw = (5*(g/A/b)/(48*b**3) + (Av/A/b)/(12*b**3)
             - 2*(Av/A/b)**2/3 + 7*(K/A**2/b**2)/6 - (Am/A/b)**2/2
             - 4*h_profile+s.Rational(11,3))
assert s.cancel(A**3*first_raw-strong_D.subs(t,A**3)) == 0
K_value = s.solve(strong_D, K)[0]
assert s.expand(1008*K_value - (180*g+15115+1152*t)) == 0

R = g**2-t
T = g+t*h**2/2
U = T**2-t
J = K+t*h-t*h**2/8
C = -2*R-t*h/4+Av*t*h**2/2
# P'(r)=0 after substituting J_f=q^2 R_f and C_f=q R_f in the
# derivative of R_f J_f-C_f^2. The isotropic factor U is retained.
derivative = U*(2*q**2*T*h+1-h/4-2*q*(-s.Rational(1,4)+Av*h))
assert s.expand(12*derivative-U*(6*h*g+3*t*h**3+49*h+9)) == 0
# For r=0, C_f=qR and C_f=-2R give R=0; hence J_f=K=0. The
# constant term of the divided Gram quartic in verify.py remains -1/4.
assert -2-q != 0 and (J-q**2*U).subs(h,0).subs(t,g**2) == K
A0, g0, j0, R0, c0, v0 = s.symbols('A0 g0 j0 R0 c0 v0')
constant_quartic = 4*g0*j0 - R0/(2*A0) - 4*c0*v0 - s.Rational(1,4)
assert constant_quartic.subs({j0:0,R0:0,c0:0}) == -s.Rational(1,4)
print('r=0: R=K=0, constant quartic = -1/4')

constraints = [J-q**2*U, C-q*U, derivative, R*(K-4*R)]
rows = ['inv*h-1']
for constraint in constraints:
    row = s.Poly(constraint.subs(K,K_value), g,t,h, domain=s.QQ).clear_denoms(convert=True)[1]
    rows.append(str(row.primitive()[1].as_expr()).replace('**','^'))
program = ('ring R=0,(inv,h,g,t),dp;\n' + 'ideal I='+','.join(rows)+';\n'
           + 'ideal bas=std(I);\n'
             'if(size(bas)==1 && bas[1]==1) { print("UNIT"); } else {print(bas);}\nquit;')
output = run_singular(program)
assert 'UNIT' in output.splitlines(), output
print('four exact Gram constraints, Q-standard basis = 1')
