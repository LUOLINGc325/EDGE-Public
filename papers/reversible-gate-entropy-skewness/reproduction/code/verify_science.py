#!/usr/bin/env python3
"""Reproduce algebraic certificates, independent diagnostics, and Figure 1.

Run from any directory with Python 3.12 and the installed packages:
    python cases/reversible-gate-entropy-skewness/code/verify_science.py

Formula sources are Sections 2--8 of manuscript/manuscript.en.md. This script
does not prove the infinite-dimensional or path-space theorems. Exact symbolic
identities, rational parameter certificates, and numerical diagnostics are
reported separately. No simulation, fitting, or unrecorded random input is used.

The sphere calculation evolves moments with the full joint generator rather
than reusing the correlation derivation. The finite-chain diagnostic obtains
cumulant rates a second way from the full tilted characteristic polynomial.
"""

from __future__ import annotations

import csv
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import platform

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
import sympy as sp


CASE = Path(__file__).resolve().parents[1]
SEED = 20261128
mp.mp.dps = 90
CHECKS: dict[str, dict] = {}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def zero(expression: sp.Expr, name: str) -> None:
    result = sp.simplify(sp.expand_trig(expression))
    require(result == 0, f"Symbolic identity failed: {name}: {result}")


def record(name: str, method: str, **details) -> None:
    CHECKS[name] = {"status": "verified", "method": method, **details}


def rational(x) -> str:
    return str(sp.Rational(x))


def mp_number(x) -> mp.mpf:
    x = F(x)
    return mp.mpf(x.numerator) / x.denominator


def mp_string(x) -> str:
    return mp.nstr(x, 45)


def rate_bound(sigma, excess, gap):
    return 6 * excess + 3 * excess**2 / (2 * sigma) - 3 * sigma * excess / gap


def symbolic_certificates() -> None:
    x, u, z = sp.symbols("x u z", real=True)
    f = x - 1 + sp.exp(-x)
    j = x - 2 + (x + 2) * sp.exp(-x)
    zero(sp.integrate((x-u)*sp.exp(-u), (u, 0, x)) - f, "f integral")
    zero(sp.integrate((x-u)*u*sp.exp(-u), (u, 0, x)) - j, "j integral")
    zero(sp.diff(f, x, 2) - sp.exp(-x), "f second derivative")
    zero(sp.diff(j, x, 2) - x*sp.exp(-x), "j second derivative")
    numerator = sp.exp(-x)*(2*sp.cosh(x)-2-x*x)
    zero((sp.diff(j,x)*f-j*sp.diff(f,x)-numerator).rewrite(sp.exp),
         "derivative numerator of j/f")
    zero(f-j-(1-(x+1)*sp.exp(-x)), "f-j")
    require(sp.limit(j/f, x, 0) == 0, "j/f at zero")
    require(sp.limit(j/f, x, sp.oo) == 1, "j/f at infinity")
    # A rational lower Taylor sum certifies exp(2)>7, hence (f-2j)(2)>0.
    exp2_lower = sum(sp.Rational(2)**k/sp.factorial(k) for k in range(6))
    require(exp2_lower > 7, "exp(2) certificate")
    zero((f-2*j).subs(x, 3) + 9*sp.exp(-3), "negative endpoint at x=3")
    crossing = mp.findroot(lambda v: 3-v-(2*v+3)*mp.exp(-v), (2, 3))
    record("finite_time_functions", "exact symbolic identities and rational endpoint certificate",
           equations="(5.2)--(5.4)",
           f_second_derivative="exp(-x)", j_second_derivative="x*exp(-x)",
           ratio_derivative_numerator="exp(-x)*(2*cosh(x)-2-x^2)",
           ratio_limits=[0,1], exp2_taylor_lower_bound=str(exp2_lower),
           q2_root_bracket=[2,3], q2_root_90_digit_evaluation=mp_string(crossing),
           scope="The manuscript supplies the analytic positivity argument; sampled curves do not prove uniqueness.")

    c1, c2, c3 = sp.symbols("c1 c2 c3")
    clock_argument = z+z*z
    composed = c1*clock_argument+c2*clock_argument**2/2+c3*clock_argument**3/6
    for order, expected in [(1,c1),(2,2*c1+c2),(3,6*c2+c3)]:
        zero(sp.diff(composed,z,order).subs(z,0)-expected, f"Gaussian clock order {order}")
    record("gaussian_clock_factors", "symbolic CGF composition", equations="(2.4)--(2.5)",
           derivatives=["c1", "2*c1+c2", "6*c2+c3"])

    y = 1-z*z
    average = lambda expression: sp.integrate(sp.expand(expression),(z,-1,1))/2
    mean = average(y)
    variance = average((y-mean)**2)
    third = average((y-mean)**3)
    require((mean,variance,third)==(sp.Rational(2,3),sp.Rational(4,45),sp.Rational(-16,945)),
            "sphere stationary moments")
    sphere_laplace = lambda expression: (1-z*z)*sp.diff(expression,z,2)-2*z*sp.diff(expression,z)
    zero(sphere_laplace(y-mean)+6*(y-mean), "quadratic sphere mode")
    zero(sphere_laplace(z)+2*z, "linear sphere mode")
    record("sphere_moments_and_modes", "exact polynomial integration and generator action",
           equations="Section 8", mean=str(mean), variance=str(variance), third_centered_moment=str(third),
           activity_decay_over_epsilon=6, linear_sphere_mode_decay_over_epsilon=2,
           scope="The calculation explicitly distinguishes the activity eigenvalue from a slower gate mode.")

    theta = sp.symbols("theta", real=True)
    lam, sigma, excess, amplitude = sp.symbols("lambda sigma W b", positive=True)
    rho = (1+sp.cos(theta)/2)/(2*sp.pi)
    diffusion = lam*(7+2*sp.cos(theta))/(8+4*sp.cos(theta))
    drift = -lam*sp.sin(theta)/(4+2*sp.cos(theta))
    centered = sp.cos(theta)-sp.Rational(1,4)
    zero(sp.diff(diffusion*rho,theta)-drift*rho, "torus zero gate current")
    zero(diffusion*sp.diff(centered,theta,2)+drift*sp.diff(centered,theta)+lam*centered,
         "torus eigenfunction")
    moments = [sp.simplify(sp.integrate(centered**k*rho,(theta,-sp.pi,sp.pi))) for k in (1,2,3)]
    require(moments==[0,sp.Rational(7,16),sp.Rational(-5,32)], "torus moments")
    cosine = sp.symbols("cosine", real=True)
    k_ratio = (7+2*cosine)/(8+4*cosine)
    zero(sp.diff(k_ratio,cosine)+12/(8+4*cosine)**2, "torus ellipticity monotonicity")
    slow_lam = 7*amplitude**2/(8*excess)
    v = 7*amplitude**2/16
    m3 = -5*amplitude**3/32
    zero(2*v/slow_lam-excess, "torus exact W")
    zero(12*v/slow_lam+6*m3/slow_lam**2-(6*excess-60*excess**2/(49*amplitude)),
         "torus divergence coefficient")
    record("explicit_torus_generator", "symbolic stationary current, eigenfunction, integrals, and rate reduction",
           equations="(7.1)--(7.2)", centered_moments=list(map(str,moments)),
           diffusivity_over_lambda_range=["3/4","5/4"],
           activity_minimum="sigma-5*b/4", third_rate="6*W-60*W^2/(49*b)",
           scope="No numerical or symbolic assertion identifies lambda with the full gate gap.")

    R, h = sp.symbols("R h", positive=True)
    M = (1-R)/(1+R)
    mu = M-h
    r_squared = 1-h*h
    w = (1+r_squared)/2-mu*mu
    zero(1-M*M-R*(1+M)**2, "Poisson extremal moment relation")
    zero(w-R*(1+mu)**2-(2*h-(sp.Rational(3,2)+R)*h*h), "Poisson activity positivity")
    mu_symbol, r_symbol = sp.symbols("mu r", real=True)
    raw2=(1+r_symbol**2)/2
    raw3=mu_symbol*(3+r_symbol**2)/4
    centered3=raw3-3*mu_symbol*raw2+2*mu_symbol**3
    zero(centered3-(2*mu_symbol**3-mu_symbol*(3+5*r_symbol**2)/4), "Poisson third moment")
    zero(sp.cos(theta)**2-(1+sp.cos(2*theta))/2, "Poisson Fourier second moment")
    zero(sp.cos(theta)**3-(3*sp.cos(theta)+sp.cos(3*theta))/4, "Poisson Fourier third moment")
    # At h=0, sqrt(v/w)=sigma*(1+R)/2, using v=sigma^2*R and R>0.
    b_limit=sigma*(1+R)/2
    zero(b_limit**2*(1-M*M)-sigma**2*R, "Poisson limiting amplitude")
    zero(b_limit**3*(2*M**3-2*M)-sigma**3*R*(R-1), "Poisson sharp third-moment limit")
    rational_examples=[]
    for rv in map(sp.Rational, ["1/100","1/10","1","10","100"]):
        mv=sp.simplify(M.subs(R,rv))
        h0=min((1-abs(mv))/4,1/(3+2*rv))
        hv=h0/2
        muv=mv-hv
        r2v=1-hv*hv
        wv=(1+r2v)/2-muv*muv
        activity_margin=wv-rv*(1+muv)**2
        require(0<hv<h0 and muv*muv<r2v<1 and wv>0 and activity_margin>0,
                "Poisson rational admissibility")
        rational_examples.append({"R":str(rv),"h0":str(h0),"h":str(hv),
                                  "r_squared_minus_mu_squared":str(r2v-muv*muv),
                                  "squared_activity_positivity_margin":str(activity_margin)})
    record("poisson_smooth_family", "symbolic identities plus exact rational admissibility examples",
           equations="(6.7)--(6.11)", positivity_identity="w-R*(1+mu)^2=2*h-(3/2+R)*h^2",
           limit="v^2/sigma-sigma*v", rational_examples=rational_examples,
           scope="The general parameter interval and smooth inverse-generator argument are analytical, not grid tests.")

    d, concentration, v, gamma = sp.symbols("d s v gamma", positive=True)
    p=d*d/(d*d+v*(concentration+1))
    b=d/p
    zero(b*p-d, "Jacobi mean")
    zero(b*b*p*(1-p)/(concentration+1)-v, "Jacobi variance")
    beta_third=2*(1-2*p)*b**3*p*(1-p)/((concentration+1)*(concentration+2))
    reduced_third=2*v*(v*(concentration+1)-d*d)/(d*(concentration+2))
    zero(beta_third-reduced_third, "Jacobi third moment reduction")
    zero(sp.limit(reduced_third,concentration,0).subs(d,sigma)-(v*v/sigma-sigma*v),
         "Jacobi sharpness limit")
    n, yy, alpha=sp.symbols("n y alpha", positive=True)
    gen=gamma/concentration*(yy*(1-yy)*sp.diff(yy**n,yy,2)+(alpha-concentration*yy)*sp.diff(yy**n,yy))
    expected=gamma/concentration*(n*(n-1+alpha)*yy**(n-1)-n*(n+concentration-1)*yy**n)
    zero(gen-expected, "Jacobi polynomial generator leading coefficient")
    zero(gamma/concentration*n*(n+concentration-1)-gamma-gamma/concentration*(n-1)*(n+concentration),
         "Jacobi separation above first eigenvalue")
    record("jacobi_constraints_and_limit", "symbolic mean, variance, third moment, and polynomial generator",
           equations="(4.1)--(4.5)", centered_third="2*v*(v*(s+1)-d^2)/(d*(s+2)), d=sigma-r",
           limit="v^2/sigma-sigma*v", eigenvalue="gamma*n*(n+s-1)/s",
           scope="Completeness and the conservative boundary realization are established in the manuscript, not by this algebra.")

    delta=sp.Rational(1,16)
    epsilon=sp.Rational(1,2**36)
    horizon=sp.Integer(2**20)
    gate_term=2*sp.Rational(4,45)*(6*epsilon)*horizon/delta**2
    noise_term=16*sp.Rational(4,3)/(delta**2*horizon)
    square_margin=sp.Rational(13,48)-sp.Rational(13,25)**2
    below=sp.Rational(12,25)+gate_term+noise_term
    require(gate_term==sp.Rational(1,240) and noise_term==sp.Rational(1,192), "occupation error terms")
    require(square_margin>0 and below==sp.Rational(783,1600), "occupation rational bound")
    above=1-below
    require(above==sp.Rational(817,1600)>sp.Rational(1,2), "occupation strict margin")
    record("occupation_certificate", "exact rational arithmetic", equations="(8.2)--(8.7)",
           epsilon=str(epsilon), horizon=str(horizon), delta=str(delta),
           gate_error=str(gate_term), gaussian_error=str(noise_term),
           sqrt_comparison_squared_margin=str(square_margin),
           strict_below_fraction_upper_bound=str(below), strict_above_fraction_lower_bound=str(above),
           margin_above_one_half=str(above-sp.Rational(1,2)),
           scope="This certifies constants in the analytical occupation proof; it is not a trajectory Monte Carlo estimate.")


def sphere_generator_cumulants(t, baseline, amplitude, epsilon):
    # Full joint generator G=a(z)(d_s+d_ss)+epsilon[(1-z^2)d_zz-2z d_z].
    # The ten monomials s^m z^(2k), m+k<=3, form a closed moment system.
    basis=[(m,k) for m in range(4) for k in range(4-m)]
    index={term:i for i,term in enumerate(basis)}
    operator=mp.matrix(len(basis))
    initial=mp.matrix(len(basis),1)
    for i,(m,k) in enumerate(basis):
        if m==0:
            initial[i]=mp_number(F(1,2*k+1))
        if k:
            operator[i,index[m,k-1]]+=mp_number(epsilon*2*k*(2*k-1))
            operator[i,i]-=mp_number(epsilon*2*k*(2*k+1))
        for reduction,factor in [(1,m),(2,m*(m-1))]:
            if factor:
                operator[i,index[m-reduction,k]]+=mp_number(factor*(baseline+amplitude))
                operator[i,index[m-reduction,k+1]]-=mp_number(factor*amplitude)
    values=mp.expm(operator*mp_number(t))*initial
    raw=[values[index[j,0]] for j in (1,2,3)]
    return raw[0],raw[1]-raw[0]**2,raw[2]-3*raw[0]*raw[1]+2*raw[0]**3


def sphere_closed_cumulants(t, baseline, amplitude, epsilon):
    t,baseline,amplitude,epsilon=map(mp_number,(t,baseline,amplitude,epsilon))
    sigma=baseline+2*amplitude/3
    v=4*amplitude**2/45
    third=-16*amplitude**3/945
    lam=6*epsilon
    x=lam*t
    f=x-1+mp.exp(-x)
    j=x-2+(x+2)*mp.exp(-x)
    return sigma*t,2*sigma*t+2*v*f/lam**2,12*v*f/lam**2+6*third*j/lam**3


def sphere_diagnostic() -> None:
    parameter_sets=[
        (F(270),F(5,6),F(1,4),F(1,540)),
        (F(1),F(1),F(1),F(1)),
        (F(7,3),F(2,5),F(3,2),F(1,100)),
        (F(60),F(2,3),F(1,2),F(1,135)),
        (F(2**20),F(1,3),F(1),F(1,2**36)),
    ]
    diagnostics=[]
    for parameters in parameter_sets:
        evolved=sphere_generator_cumulants(*parameters)
        formula=sphere_closed_cumulants(*parameters)
        errors=[abs(a-b) for a,b in zip(evolved,formula)]
        relative=max(error/max(1,abs(value)) for error,value in zip(errors,evolved))
        require(relative<mp.mpf("1e-65"), "sphere moment ODE disagreement")
        diagnostics.append({"parameters":dict(zip(("t","baseline","amplitude","epsilon"),map(str,parameters))),
                            "generator_cumulants":list(map(mp_string,evolved)),
                            "max_absolute_disagreement":mp.nstr(max(errors),12),
                            "max_scaled_disagreement":mp.nstr(relative,12)})
    exact_witness=-mp_number(F(540,7))*(1+68*mp.exp(-3))
    require(abs(sphere_generator_cumulants(*parameter_sets[0])[2]-exact_witness)<mp.mpf("1e-75"),
            "sphere explicit third cumulant witness")
    record("sphere_full_generator_ode", "independent 10-dimensional moment ODE, mpmath matrix exponential",
           working_decimal_digits=90, scaled_tolerance="1e-65", diagnostics=diagnostics,
           exact_negative_witness="-(540/7)*(1+68*exp(-3))",
           scope="Finite numerical corroboration of closed formulas, including the occupation parameter scale; no theorem is inferred from it.")


def tilted_polynomial_cumulants(generator: sp.Matrix, activity: sp.Matrix):
    # Implicit differentiation of det(ell I - [L+(z+z^2)diag(a)])=0.
    # This route does not use the Poisson equation or the proposed inequality.
    ell,z=sp.symbols("ell z")
    tilted=generator+(z+z*z)*sp.diag(*list(activity))
    characteristic=tilted.charpoly(ell).as_expr()
    at_zero=lambda expression: sp.simplify(expression.subs({ell:0,z:0}))
    derivative=lambda i,j: at_zero(sp.diff(characteristic,ell,i,z,j))
    fl=derivative(1,0)
    require(fl!=0, "simple stationary eigenvalue")
    first=-derivative(0,1)/fl
    second=-(derivative(0,2)+2*derivative(1,1)*first+derivative(2,0)*first**2)/fl
    third=-(derivative(0,3)+3*derivative(1,2)*first+3*derivative(2,1)*first**2+
            derivative(3,0)*first**3+3*(derivative(1,1)+derivative(2,0)*first)*second)/fl
    return tuple(map(sp.simplify,(first,second,third)))


def finite_chain_diagnostic() -> None:
    rng=np.random.default_rng(SEED)
    size=4
    pi=sp.Matrix([sp.Rational(i,10) for i in (1,2,3,4)])
    conductances=sp.zeros(size)
    for i in range(size):
        for j in range(i+1,size):
            conductances[i,j]=conductances[j,i]=sp.Rational(int(rng.integers(1,10)),1000)
    profiles=[("slow_negative_skew_activity",["1/10","2","2","2"],1),
              ("slow_positive_skew_activity",["2","1/10","1/10","1/10"],1),
              ("faster_multilevel_activity",["1/10","7/10","11/10","17/10"],30)]
    results=[]
    for name,values,speed in profiles:
        c=speed*conductances
        generator=sp.zeros(size)
        for i in range(size):
            for j in range(size):
                if i!=j:
                    generator[i,j]=c[i,j]/pi[i]
            generator[i,i]=-sum(generator[i,j] for j in range(size) if j!=i)
        a=sp.Matrix(list(map(sp.Rational,values)))
        sigma=(pi.T*a)[0]
        g=a-sigma*sp.ones(size,1)
        projection=sp.ones(size,1)*pi.T
        h=(-generator+projection).inv()*g
        require((pi.T*h)[0]==0 and -generator*h==g, "Poisson equation exact solution")
        excess=2*(g.T*sp.diag(*list(pi))*h)[0]
        centered_third=sum(pi[i]*g[i]*h[i]**2 for i in range(size))
        poisson_rates=(sigma,2*sigma+excess,6*excess+6*centered_third)
        tilted_rates=tilted_polynomial_cumulants(generator,a)
        require(poisson_rates==tilted_rates, "tilted characteristic polynomial versus Poisson formula")

        # c_ij >= gamma_cert*pi_i*pi_j compares Dirichlet forms with a reset chain.
        gamma_cert=min(c[i,j]/(pi[i]*pi[j]) for i in range(size) for j in range(i+1,size))
        exact_bound=rate_bound(sigma,excess,gamma_cert)
        exact_margin=sp.simplify(poisson_rates[2]-exact_bound)
        require(exact_margin>0, "rational certified gap bound")
        pnum=np.array(list(pi),dtype=float)
        symmetric=-np.diag(np.sqrt(pnum))@np.array(generator,dtype=float)@np.diag(1/np.sqrt(pnum))
        eigenvalues,eigenvectors=np.linalg.eigh(symmetric)
        gap=float(eigenvalues[1])
        weights=(eigenvectors.T@(np.sqrt(pnum)*np.array(list(g),dtype=float)))**2
        active=sum(float(weight)>1e-12 for weight in weights[1:])
        require(active>=2, "diagnostic activity must excite multiple relaxation modes")
        numerical_margin=float(poisson_rates[2])-rate_bound(float(sigma),float(excess),gap)
        require(numerical_margin>-1e-8, "numerical actual-gap diagnostic")
        results.append({"name":name,"speed_factor":speed,"activity":values,
                        "sigma_exact":str(sigma),"W_exact":str(excess),
                        "h_exact":list(map(str,h)),"cumulant_rates_exact":list(map(str,poisson_rates)),
                        "tilted_polynomial_rates_match_exactly":True,
                        "certified_gap_lower_bound":str(gamma_cert),
                        "rational_bound_margin":str(exact_margin),
                        "numerical_actual_gap":gap,"numerical_actual_gap_bound_margin":numerical_margin,
                        "centered_mode_spectral_weights":list(map(float,weights[1:])),
                        "active_nonconstant_modes":int(active)})
    record("finite_reversible_multimode_chain", "exact rational Poisson and full tilted characteristic-polynomial calculations",
           seed=SEED, stationary_probabilities=list(map(str,pi)),
           base_conductance_matrix=[[str(conductances[i,j]) for j in range(size)] for i in range(size)],
           diagnostics=results,
           scope="Finite examples corroborate factors and the multimode implementation; they do not prove the general bound. Numerical actual gaps are labeled separately from rational certified lower bounds.")


def stable_f_j(x: float) -> tuple[float,float]:
    if x==0:
        return 0.0,0.0
    # Series at the origin avoid cancellation in the plotted normalized ratio.
    if x<0.05:
        f=sum((-1)**k*x**k/float(sp.factorial(k)) for k in range(2,15))
        j=sum((-1)**(k-1)*(k-2)*x**k/float(sp.factorial(k)) for k in range(3,15))
        return f,j
    return x+np.expm1(-x),x-2+(x+2)*np.exp(-x)


def make_figures_and_samples() -> dict:
    rows=[]
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,
                         "axes.titlesize":11,"axes.labelsize":10,"legend.fontsize":9,
                         "axes.spines.top":False,"axes.spines.right":False,
                         "pdf.fonttype":42,"ps.fonttype":42})
    fig,axes=plt.subplots(1,3,figsize=(13.2,3.9),constrained_layout=True)
    colors=["#2E6F8E","#C78322","#A84452"]
    xs=np.linspace(0,14,421)
    for q,color in zip((0.5,1.0,2.0),colors):
        ys=[]
        for x in xs:
            f,j=stable_f_j(float(x))
            y=1.0 if x==0 else 1-q*j/f
            ys.append(y)
            rows.append({"panel":"A","series":f"q={q:g}","x":float(x),"y":y,
                         "x_quantity":"lambda*t","y_quantity":"kappa3/(6*Var(A))","q":q})
        axes[0].plot(xs,ys,color=color,lw=2,label=fr"$q={q:g}$")
    crossing=float(mp.findroot(lambda x:3-x-(2*x+3)*mp.exp(-x),(2,3)))
    axes[0].scatter([crossing],[0],s=22,color=colors[2],zorder=4)
    axes[0].axhline(0,color="#5C6670",lw=0.8)
    axes[0].set(xlabel=r"Scaled time $x=\lambda t$",ylabel=r"$\kappa_3(S_t)/(6\,\mathrm{Var}(A_t))$",
                title="A  Finite-time sign change",xlim=(0,14),ylim=(-1.05,1.1))
    axes[0].legend(frameon=False,loc="upper right")

    gaps=np.linspace(0.12,1.2,361)
    bounds=rate_bound(1.0,1.0,gaps)
    axes[1].plot(gaps,bounds,color="#315F72",lw=2)
    axes[1].axhline(0,color="#5C6670",lw=0.8)
    axes[1].axvline(0.4,color="#A84452",ls="--",lw=1.2)
    axes[1].axvspan(0.12,0.4,color="#A84452",alpha=0.08)
    axes[1].annotate(r"$\gamma_c=0.4$",xy=(0.4,0),xytext=(0.5,-6),
                     arrowprops={"arrowstyle":"-","color":"#5C6670"},color="#6A333B")
    axes[1].set(xlabel=r"Actual gate gap $\gamma$",ylabel=r"Sharp lower rate $B(1,1,\gamma)$",
                title=r"B  Fixed $\sigma=W=1$",xlim=(0.12,1.2))
    for gap,bound in zip(gaps,bounds):
        rows.append({"panel":"B","series":"sharp_gap_bound","x":float(gap),"y":float(bound),
                     "x_quantity":"gamma","y_quantity":"C3_rate_infimum","sigma":1,"W":1,
                     "gamma":float(gap),"bound":float(bound)})

    sigma=sp.Integer(1)
    excess=sp.Integer(1)
    gamma=sp.Rational(1,5)
    v=gamma*excess/2
    bound=rate_bound(sigma,excess,gamma)
    ns=[2,3,4,6,8,12,16,24,32,48,64,96,128,256,512,1024,2048,4096]
    ys=[]
    samples=[]
    for n in ns:
        r=sp.Rational(1,n)
        concentration=sp.Rational(1,n)
        p=(sigma-r)**2/((sigma-r)**2+v*(concentration+1))
        b=(sigma-r)/p
        alpha=concentration*p
        beta=concentration*(1-p)
        mean=r+b*p
        actual_v=b*b*p*(1-p)/(concentration+1)
        third=2*(1-2*p)*b**3*p*(1-p)/((concentration+1)*(concentration+2))
        rate=6*excess+6*third/gamma**2
        require(mean==sigma and actual_v==v and alpha>0 and beta>0 and rate>bound,
                "exact Jacobi sequence constraints")
        ys.append(float(rate))
        sample={"n":n,"r":str(r),"s":str(concentration),"p":str(p),"alpha":str(alpha),
                "beta":str(beta),"b":str(b),"sigma":str(mean),"variance":str(actual_v),
                "W":str(2*actual_v/gamma),"gamma":str(gamma),"C3":str(rate),
                "margin_above_infimum":str(rate-bound)}
        samples.append(sample)
        rows.append({"panel":"C","series":"continuous_Jacobi_sequence","x":n,"y":float(rate),
                     "x_quantity":"n (r=s=1/n)","y_quantity":"C3_rate","sigma":1,"W":1,
                     "gamma":0.2,"n":n,"r":float(r),"s":float(concentration),"p":float(p),
                     "alpha":float(alpha),"beta":float(beta),"b":float(b),"variance":float(actual_v),
                     "bound":float(bound),"margin":float(rate-bound)})
    axes[2].semilogx(ns,ys,"o-",color="#3D7B65",lw=1.7,ms=3.5)
    axes[2].axhline(float(bound),color="#A84452",ls="--",lw=1.2,label=r"Infimum $B=-7.5$")
    axes[2].axhline(0,color="#5C6670",lw=0.6,alpha=0.6)
    axes[2].set(xlabel=r"Sequence index $n$ ($r=s=1/n$)",ylabel=r"Third cumulant rate $C_3$",
                title=r"C  Jacobi, $\sigma=W=1,\ \gamma=0.2$")
    axes[2].legend(frameon=False,loc="upper right")
    for ax in axes:
        ax.grid(axis="y",color="#D5DCE0",lw=0.55,alpha=0.7)
        ax.set_axisbelow(True)
    fig.savefig(CASE/"figures/frontiers.png",dpi=220,facecolor="white")
    fig.savefig(CASE/"figures/frontiers.pdf",facecolor="white",
                metadata={"Title":"Entropy skewness frontiers in reversible-gated diffusion",
                          "Author":"Collaborative theoretical research",
                          "CreationDate":None,"ModDate":None})
    plt.close(fig)
    fields=["panel","series","x_quantity","y_quantity","x","y","q","sigma","W","gamma",
            "n","r","s","p","alpha","beta","b","variance","bound","margin"]
    with (CASE/"results/frontier_samples.csv").open("w",newline="") as handle:
        writer=csv.DictWriter(handle,fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    record("jacobi_plot_sequence", "exact rational parameters and constraints before plotting",
           sigma="1",W="1",gamma="1/5",infimum=str(bound),samples=samples,
           scope="The plot shows convergence of admissible continuous Jacobi gates. It does not assert boundary ellipticity or a uniform regularity limit.")
    return {"panel_A_normalization":"kappa3(S_t)/(6*Var(A_t)) = 1-q*j(x)/f(x), continuous extension 1 at x=0",
            "panel_B":"B(1,1,gamma)=15/2-3/gamma; negative rates are possible only left of gamma=2/5 in the stated class",
            "panel_C":"sigma=W=1, actual Jacobi gap gamma=1/5, r=s=1/n; exact infimum -15/2",
            "data_rows":len(rows),"data_rows_are_not_test_count":True}


def main() -> None:
    for directory in ("results","figures"):
        (CASE/directory).mkdir(parents=True,exist_ok=True)
    symbolic_certificates()
    sphere_diagnostic()
    finite_chain_diagnostic()
    figure_description=make_figures_and_samples()
    manuscript=CASE.parent/"paper.md"
    output={
        "status":"all_requested_reproduction_checks_completed",
        "scope":"Research-author computation, not an independent final review or formal proof.",
        "source_manuscript":"../paper.md",
        "manuscript_sha256":hashlib.sha256(manuscript.read_bytes()).hexdigest(),
        "seed":SEED,
        "environment":{"python":platform.python_version(),"sympy":sp.__version__,
                       "numpy":np.__version__,"mpmath":mp.__version__,"matplotlib":matplotlib.__version__},
        "checks":CHECKS,
        "figure":figure_description,
        "artifacts":["results/science_checks.json","results/frontier_samples.csv",
                     "figures/frontiers.png","figures/frontiers.pdf"],
        "limitations":["No experimental validation or Monte Carlo trajectory evidence.",
                       "Finite diagnostics do not establish infinite-dimensional theorems.",
                       "Jacobi boundary degeneracy and strict-positive infimum nonattainment remain as stated in the manuscript.",
                       "The observable eigenvalue is not substituted for an unknown full spectral gap."]}
    destination=CASE/"results/science_checks.json"
    destination.write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps({"status":output["status"],"result":str(destination),
                      "figure":str(CASE/"figures/frontiers.png"),
                      "q2_root":CHECKS["finite_time_functions"]["q2_root_90_digit_evaluation"],
                      "occupation_above_lower_bound":"817/1600",
                      "jacobi_infimum":"-15/2"},indent=2))


if __name__=="__main__":
    main()
