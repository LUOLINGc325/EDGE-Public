"""Exact symbolic checks for identities used in the structural-kernel proof.

The analytic arguments and all quantifiers are in STRUCTURAL_KERNEL_THEORY.md.
This script verifies algebraic identities and rational numerical certificates;
it does not substitute floating-point sampling for a universal claim.
"""
from pathlib import Path
import json
import sympy as sp

r, sigma, omega = sp.symbols('r sigma omega', real=True)
a = sp.Function('a')(r)
G = ((sigma+r)**2+omega**2)/a
rhs = (2*(a-(sigma+r)*sp.diff(a,r))**2
       +2*omega**2*sp.diff(a,r)**2
       -((sigma+r)**2+omega**2)*a*sp.diff(a,r,2))
assert sp.simplify(a**3*sp.diff(G,r,2)-rhs) == 0
C0 = 2*(a-r*sp.diff(a,r))**2-r**2*a*sp.diff(a,r,2)
C1 = 2*sp.diff(a,r)**2-a*sp.diff(a,r,2)
assert sp.simplify(rhs.subs(sigma,0)-(C0+omega**2*C1)) == 0

R = sp.Rational
ar = r/(1+r)+3*r**3/(1+r)**3
ap = (10*r**2+2*r+1)/(1+r)**4
E = r**2*(2*r-1)**2/(1+r)**4
app = -2*(2*r-1)*(5*r-1)/(1+r)**5
assert sp.factor(sp.diff(ar,r)-ap)==0
assert sp.factor(ar-r*ap-E)==0
assert sp.factor(sp.diff(ar,r,2)-app)==0
r0=R(1,3);sig0=R(1,225);w0=R(1,100)
Gr=((sig0+r)**2+w0**2)/ar
Gpp=sp.factor(sp.diff(Gr,r,2).subs(r,r0))
J=sp.factor((Gr.subs(r,r0-R(1,100))+Gr.subs(r,r0+R(1,100)))/2-Gr.subs(r,r0))
assert Gpp == -R(3363011,25721250)
assert J == -R(1977590591,302742654926880)
C0val=sp.factor((2*E**2-r**2*ar*app).subs(r,r0))
C1val=sp.factor((2*ap**2-ar*app).subs(r,r0))
assert C0val == -R(113,32768)
assert C1val == R(49599,32768)

k1,k2,c,A2,r2,c2=R(709,50),R(123,20),R(146,25),R(227,50),R(47,250),R(15,4)
g=sp.symbols('g')
d1=k1+r-g;d2=r2+(k2-c2)/A2;e1=k1*r;e2=k2*r2/A2;T=c*c/A2
actual=[d1+d2,d1*d2+e1+e2-T,d1*e2+d2*e1-T*(r+r2),(k1*k2-c*c)*r*r2/A2]
explicit=[r-g+R(422692,28375),R(422692,28375)*r-R(40669,56750)*g+R(4120473,1418750),R(4120473,1418750)*r-R(5781,22700)*g+R(12478829,5675000),R(12478829,5675000)*r]
for x,y in zip(actual,explicit): assert sp.simplify(x-y)==0

lo,hi,L,H=R(1,50),R(47,100),R(367,100),R(339,50)
m=L*hi/H
assert m==R(17249,67800)
assert m/lo>R(7,4) and hi/m>R(7,4)
delta=R(1,1000000)
assert 1-delta>R(99999,100000)
assert 1/(1-delta)<R(100001,100000)
assert 1/(8*delta**2)>2 and 1/(6*delta)>R(1,4)

out={
    'general_derivative_identity':'verified exactly',
    'imaginary_axis_decomposition':'verified exactly',
    'rational_law_derivatives':'verified exactly',
    'negative_G_second_derivative':str(Gpp),
    'negative_two_point_Jensen_gap':str(J),
    'imaginary_axis_C0':str(C0val),
    'imaginary_axis_C1':str(C1val),
    'network_quartic_explicit_coefficients':list(map(str,explicit)),
    'network_positive_springs':[str(k1-c),str(k2-c),str(c)],
    'network_determinant':str(k1*k2-c*c),
    'gaussian_smoothing_delta':str(delta),
    'relative_interval_strict_inclusion':'verified using 1-delta <= exp(-delta), exp(delta) <= (1-delta)^(-1)',
    'corner_distance_ratios':[str(m/lo),str(hi/m)],
    'sampling_used_for_universal_claims':False,
}
Path(__file__).with_name('STRUCTURAL_IDENTITY_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
