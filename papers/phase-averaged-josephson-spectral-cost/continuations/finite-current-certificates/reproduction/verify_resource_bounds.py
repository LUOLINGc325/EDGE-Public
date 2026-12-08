"""Reproduce exact rational and high-precision checks for the CPR manuscript.

The all-waveform theorems are analytic. A sampled curve is never used as an
upper certificate. Exact arithmetic below uses h_k=2**(-k*k), t=log(2).
"""
from __future__ import annotations
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import hashlib
import mpmath as mp

mp.mp.dps = 100
ROOT = Path(__file__).resolve().parent


def sqrt_up(x: F, digits: int = 90) -> F:
    """Exact rational upper enclosure of sqrt(x)."""
    assert x >= 0
    scale = 10**digits
    k = isqrt(x.numerator * scale**2 // x.denominator)
    if F(k*k, scale**2) < x:
        k += 1
    answer = F(k, scale)
    assert answer**2 >= x
    assert answer == 0 or F(max(k-1, 0)**2, scale**2) < x
    return answer


def real(x: F) -> mp.mpf:
    return mp.mpf(x.numerator)/x.denominator


def fraction_record(x: F) -> dict:
    return {'numerator': str(x.numerator), 'denominator': str(x.denominator)}


def exact_case(n: int) -> dict:
    # Cosine coefficient of source is 2 a_k 2^(k^2)/sqrt(S).
    a = [F(n+1-k, n+1) for k in range(1, n+1)]
    S = 2*sum((ak*ak*2**(2*k*k) for k,ak in enumerate(a,1)), F(0))
    source_norm_squared = 2*sum((ak*ak*2**(2*k*k)/S for k,ak in enumerate(a,1)),F(0))
    assert source_norm_squared == 1
    # Counting pairs in |sum_(j=0)^n z^j|^2 verifies each Fourier weight.
    for k,ak in enumerate(a,1):
        pairs = sum(1 for i in range(n+1) for j in range(n+1) if i-j == k)
        assert F(pairs,n+1) == ak
    lower2 = F(n*n,1)/S
    scale2 = F(n*n*(n+1)*(n+1),2*2**(2*n*n))
    E = sum((F((j+1)**2,2**(2*(2*n*j-j*j))) for j in range(1,n)),F(0))
    assert lower2 == scale2/(1+E)
    delta2 = F(2,2**(2*(n+1)**2))/(1-F(1,2**(2*(2*n+3))))
    d_upper = sqrt_up(delta2/lower2)
    epsilon_upper = sqrt_up(2*n*d_upper)
    kappa_upper = sqrt_up(F(2*(n+1)))*epsilon_upper+F(n+1,2)*epsilon_upper**2
    alias_upper2 = F(2*n**4,2**(2*n*n))/(1-F(1,2**(6*n*n)))
    assert lower2 <= alias_upper2
    upper2 = alias_upper2
    sharp_upper2 = None
    if kappa_upper < 1:
        sharp_upper2 = scale2/(1-kappa_upper)**2
        assert lower2 <= sharp_upper2
        upper2 = min(upper2,sharp_upper2)
    return {
        'n':n, 'r':str(F(1,n)), 'eta':str(F(n-1,n+1)),
        'source_norm_squared':fraction_record(source_norm_squared),
        'fejer_lower_squared':fraction_record(lower2),
        'asymptotic_scale_squared':fraction_record(scale2),
        'E_n':fraction_record(E),
        'tail_delta_squared_upper':fraction_record(delta2),
        'kappa_rational_upper':fraction_record(kappa_upper),
        'alias_upper_squared':fraction_record(alias_upper2),
        'sharp_upper_squared':None if sharp_upper2 is None else fraction_record(sharp_upper2),
        'chosen_upper_squared':fraction_record(upper2),
        'lower_display':mp.nstr(mp.sqrt(real(lower2)),22),
        'upper_display':mp.nstr(mp.sqrt(real(upper2)),22),
        'relative_upper_lower_display':mp.nstr(mp.sqrt(real(upper2/lower2)),22),
        'checks':'exact_fraction_assertions_passed'
    }


def bounds(t: mp.mpf,n:int) -> tuple[mp.mpf,mp.mpf,mp.mpf]:
    """Log bounds at r=1/n; universal upper, explicit feasible lower."""
    E = mp.fsum((j+1)**2*mp.exp(-2*t*(2*n*j-j*j)) for j in range(1,n))
    log_scale = mp.log(n*(n+1)/mp.sqrt(2))-t*n*n
    lo = log_scale-mp.log1p(E)/2
    # Every q is a valid phase-grid inequality. No sampled optimization is used.
    candidates=[]
    for q in range(1,n+1):
        denominator=1-mp.mpf(q-1)/n
        candidates.append(mp.log(mp.sqrt(2)*q/denominator)-t*q*q-mp.log1p(-mp.exp(-6*t*q*q))/2)
    hi=min(candidates)
    log_delta=mp.log(2)/2-t*(n+1)**2-mp.log1p(-mp.exp(-2*t*(2*n+3)))/2
    epsilon=mp.sqrt(2*n*mp.exp(log_delta-lo))
    kappa=mp.sqrt(2*(n+1))*epsilon+(n+1)*epsilon*epsilon/2
    if kappa<1:
        hi=min(hi,log_scale-mp.log1p(-kappa))
    assert lo <= hi+mp.mpf('1e-85')
    return lo,hi,log_scale


def make_plots() -> list[dict]:
    import numpy as np
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':180})
    fig,axs=plt.subplots(1,2,figsize=(10.8,4.1),layout='constrained')
    rows=[]
    for ts,color in [('0.02','#2166ac'),('0.05','#b35806'),('0.1','#762a83')]:
        t=mp.mpf(ts)
        ns=range(2,65)
        etas=[];los=[];his=[]
        for n in ns:
            lo,hi,scale=bounds(t,n)
            etas.append((n-1)/(n+1));los.append(float(lo/mp.log(10)));his.append(float(hi/mp.log(10)))
            if n in (5,10,20,40,60):
                rows.append({'t':ts,'phase_std_rad':mp.nstr(mp.sqrt(2*t),12),'n':n,
                    'eta':str(F(n-1,n+1)), 'constructive_lower_A_over_B':mp.nstr(mp.exp(lo),20),
                    'universal_upper_A_over_B':mp.nstr(mp.exp(hi),20),
                    'label':'high_precision_evaluation_of_proved_bounds_not_interval_arithmetic'})
        axs[0].plot(etas,los,color=color,label=f't={ts}')
        axs[0].fill_between(etas,los,his,color=color,alpha=.2)
    axs[0].set(xlabel='Target asymmetry eta = (n-1)/(n+1)',ylabel='log10(forward current / source RMS budget)',ylim=(-100,1.5),title='Proved lower and upper bounds')
    axs[0].legend(frameon=False)
    axs[0].grid(alpha=.15)
    x=np.linspace(-np.pi,np.pi,2401)
    for n,color in [(4,'#2166ac'),(10,'#b35806'),(24,'#762a83')]:
        kernel=np.abs(np.exp(1j*np.outer(np.arange(n+1),x)).sum(axis=0))**2/(n+1)
        y=(kernel-1)/n
        axs[1].plot(x,y,label=f'n={n}',color=color,lw=1.5)
        assert np.max(y)<=1+1e-12 and np.min(y)>=-1/n-1e-12
    axs[1].set(xlabel='Phase (radian)',ylabel='Constructed output / forward peak',title='Fejer output shapes, exact extrema')
    axs[1].legend(frameon=False);axs[1].grid(alpha=.15)
    fig.savefig(ROOT/'resource_frontier.png')
    fig.savefig(ROOT/'resource_frontier.pdf')
    plt.close(fig)
    return rows


def main():
    (ROOT/'results').mkdir(parents=True,exist_ok=True)
    cases=[exact_case(n) for n in range(1,25)]
    exact={'schema_version':1,'model':'h_k=2^(-k^2), B=1, r=1/n',
           'arithmetic':'Python Fraction; integer square-root upper enclosures',
           'proven_scope':'24 finite certificates; does not substitute for the analytic universal theorem',
           'all_passed':True,'cases':cases}
    (ROOT/'exact_certificates.json').write_text(json.dumps(exact,indent=2)+'\n')
    rows=make_plots()
    (ROOT/'finite_parameter_bounds.json').write_text(json.dumps(rows,indent=2)+'\n')
    report={'exact_cases':len(cases),'exact_all_passed':True,'numeric_parameter_cases':len(rows),
            'figure':'resource_frontier.png',
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (ROOT/'run_summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
