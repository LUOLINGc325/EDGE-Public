"""High-precision diagnostics and exact finite witnesses for the new precision law.

The asymptotic theorem is proved in the manuscript. Grid maxima below are only
diagnostics; the displayed factorial bound is the continuum analytic bound.
"""
from pathlib import Path
import json
import math
import mpmath as mp
import sympy as sp

mp.mp.dps=110
OUT=Path(__file__).resolve().parents[1]/'results'/'observation_checks.json'
checks=[]
def check(name, condition, kind='high_precision_diagnostic'):
    ok=bool(condition); checks.append({'name':name,'passed':ok,'kind':kind})
    if not ok: raise AssertionError(name)

A=mp.mpf(1)/2; B=mp.mpf(1); c=(A+B)/2; d=(B-A)/2
Z=c*c+d*d/2; omega=mp.mpf(1); eta=mp.mpf(1)/4
z=(1j*omega-c)/d
zeta=min([z+mp.sqrt(z*z-1),z-mp.sqrt(z*z-1)],key=abs)
C=-2*zeta/(d*(1-zeta*zeta)); qz=abs(zeta); kappa=-mp.log(qz)
star=-omega**4*abs(C)*mp.im(zeta)/(Z*(1+qz))
E=lambda f:mp.quad(lambda th:f(c+d*mp.cos(th),th),[0,mp.pi/4,mp.pi/2,3*mp.pi/4,mp.pi])/mp.pi
r=E(lambda x,th:x**4/(x*x+omega**2))/Z
k=E(lambda x,th:omega**2*x**3/(x*x+omega**2))/Z

for n in [3,4,6,10,16,24,32]:
    H=C*zeta**n; H1=C*zeta**(n+1); norm=abs(H)+abs(H1)
    p=lambda th:(mp.im(H1)*mp.cos(n*th)-mp.im(H)*mp.cos((n+1)*th))/norm
    h_direct=E(lambda x,th:mp.cos(n*th)/(x-1j*omega))
    check(f'Cauchy coefficient n={n}',abs(h_direct-H)<mp.mpf('1e-75')*max(abs(H),mp.mpf('1e-50')))
    for j in [-2,-1,0]:
        val=E(lambda x,th:x**(j+2)*p(th))/Z
        check(f'exactly preserved moment diagnostic n={n}, power={j}',abs(val)<mp.mpf('1e-85'))
    f=E(lambda x,th:x**4/(x*x+omega**2)*p(th))/Z
    g=E(lambda x,th:omega**2*x**3/(x*x+omega**2)*p(th))/Z
    check(f'frequency preservation n={n}',abs(f)<mp.mpf('1e-85'))
    check(f'exact geometric stiffness n={n}',abs(g-star*qz**n)<mp.mpf('1e-75')*star*qz**n)
    check(f'positive stiffness orientation n={n}',g>0)

def observed_cos_mode(n,u):
    # Independent closed integral via modified Bessel functions, from expanding x^2.
    v=d*u
    f=(c*c+d*d/2)*mp.besseli(n,v)-c*d*(mp.besseli(n-1,v)+mp.besseli(n+1,v))
    f+=d*d/4*(mp.besseli(n-2,v)+mp.besseli(n+2,v))
    return mp.exp(-c*u)*((-1)**n)*f/Z

table=[]
L=mp.mpf(2)
for n in [6,12,24,48,96]:
    H=C*zeta**n;H1=C*zeta**(n+1);norm=abs(H)+abs(H1)
    def diff(u):
        return 2*eta*(mp.im(H1)*observed_cos_mode(n,u)-mp.im(H)*observed_cos_mode(n+1,u))/norm
    vals=[abs(diff(L*j/80)) for j in range(81)]
    grid=max(vals)
    continuous_bound=2*eta*(L*B)**(n-2)/mp.factorial(n-2)
    finite_bound=2*(L*B)**(n-2)/mp.factorial(n-2)
    rho=eta*star*qz**n
    check(f'81-point diagnostic below continuum bound n={n}',grid<=continuous_bound)
    table.append({'n':n,'rho':mp.nstr(rho,32),'sampled_data_difference':mp.nstr(grid,32),
                  'continuous_pair_bound':mp.nstr(continuous_bound,32),
                  'finite_cubature_bound':mp.nstr(finite_bound,32),
                  'log_precision_ratio':mp.nstr(mp.log(1/finite_bound)/(mp.log(1/rho)*mp.log(mp.log(1/rho))),24)})

# Two genuinely finite exact rational examples. Each example fixes its own
# parameters; these examples alone are NOT a common-class asymptotic sequence.
finite=[]
for n in [6,10]:
    count=n+4
    xs=[sp.Rational(1,2)+sp.Rational(j,2*(count-1)) for j in range(count)]
    funcs=[lambda x,j=j:x**j for j in range(n-2)]
    funcs += [lambda x:1/x,lambda x:1/x**2,lambda x:x*x/(x*x+1)]
    mat=sp.Matrix([[f(x) for x in xs] for f in funcs])
    G=sp.Matrix([[x/(x*x+1) for x in xs]])
    candidate=next(v for v in mat.nullspace() if (G*v)[0]!=0)
    if (G*candidate)[0]<0: candidate=-candidate
    delta=candidate/(2*count*max(abs(v) for v in candidate))
    plus=[sp.Rational(1,count)+v for v in delta]
    minus=[sp.Rational(1,count)-v for v in delta]
    check(f'finite positive weights n={n}',all(v>0 for v in plus+minus),'exact_rational')
    check(f'finite moment and frequency annihilation n={n}',mat*delta==sp.zeros(mat.rows,1),'exact_rational')
    stiffness_margin=(G*delta)[0]
    check(f'finite positive margin n={n}',stiffness_margin>0,'exact_rational')
    kbase=sum(G[0,j] for j in range(count))/count
    rbase=sum(x*x/(x*x+1) for x in xs)/count
    tb=sum(1/x for x in xs)/count; sb=sum(1/x**2 for x in xs)/count
    finite.append({'n':n,'atom_count':count,'frequency':1,'T':str(tb),'S':str(sb),
                   'r':str(rbase),'k':str(kbase),'rho':str(stiffness_margin),
                   'rates':[str(x) for x in xs],
                   'plus_weights':[str(x) for x in plus],
                   'minus_weights':[str(x) for x in minus]})

summary={'scope':'High-precision integral diagnostics; exact rational finite witnesses; no Lean or continuum numerical proof.',
         'mpmath_decimal_precision':mp.mp.dps,'all_checks_passed':all(x['passed'] for x in checks),
         'assertion_count':len(checks),'exact_finite_witness_count':len(finite),
         'reference_example':{'support_tau':[1,2],'T':'24/19','S':'32/19','r':mp.nstr(r,40),'k_m0':mp.nstr(k,40),
                              'omega':1,'zeta_real':mp.nstr(mp.re(zeta),40),'zeta_imag':mp.nstr(mp.im(zeta),40),
                              'kappa':mp.nstr(kappa,40),'sharp_common_frequency_coefficient':mp.nstr(1/kappa,40),
                              'A_star':mp.nstr(star,40)},
         'asymptotic_diagnostics':table,'finite_rational_witnesses':finite,'checks':checks}
OUT.parent.mkdir(parents=True,exist_ok=True)
OUT.write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps({k:summary[k] for k in ['assertion_count','all_checks_passed','exact_finite_witness_count']}))
