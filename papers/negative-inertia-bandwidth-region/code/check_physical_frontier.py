"""Independent finite diagnostics for the relative-damping continuation.
These are regression checks and finite witnesses, not proofs or Lean verification.
"""
import json, math
from pathlib import Path
from fractions import Fraction
import numpy as np
import sympy as sp

def q(d, y):
    return (1+(d*d-1)*y)/((1-y)**2+d*d*y)

def cap_width(a, d):
    if d >= 1-a**-.5:
        return 0.0
    return math.acosh((a+1-a*d*d)/(2*math.sqrt(a)))

def interval_coverage(intervals, k):
    breaks=sorted(set(t for lr in intervals for t in lr))
    return sum(b-a for a,b in zip(breaks,breaks[1:])
               if sum(l<(a+b)/2<r for l,r in intervals)>=k)

def run():
    checks={}
    x,d,a=sp.symbols("x d a",positive=True)
    den=(1-x)**2+d*d*x
    kern=(1+(d*d-1)*x)/den
    c=(1-d)**2/(d*(2-d))
    assert sp.factor(kern+c-((1-d)*x-1)**2/(d*(2-d)*den))==0
    assert sp.factor(den*(1+(a-1)*kern)-(x*x+(a*d*d-a-1)*x+a))==0
    checks["exact_symbolic_identities"]=2
    assert q(Fraction(1,4),Fraction(4,3))==Fraction(-9,7)
    assert 1+3*q(Fraction(1,4),Fraction(4,3))==Fraction(-20,7)
    assert 1+3*q(Fraction(1,2),Fraction(2))==0
    checks["exact_rational_extrema"]=3

    rng=np.random.default_rng(20261130)
    err=0.0
    psd_min=math.inf
    passivity_min=math.inf
    for _ in range(120):
        dim=int(rng.integers(1,7))
        n=int(rng.integers(dim,dim+7))
        v=rng.normal(size=(n,dim))
        p=np.exp(rng.uniform(-3,3,size=n))
        floor=float(rng.uniform(.05,1.2))
        dl=floor+rng.uniform(0,1.5,size=n)
        gamma=dl*np.sqrt(p)
        omega=float(np.exp(rng.uniform(-2,2)))
        ko=np.diag(p-1j*gamma*omega)
        lower=ko-omega*omega*np.eye(n)
        # Independent full dynamic-stiffness Schur complement.
        host=-omega*omega*np.eye(dim)+v.T@ko@v
        coupling=-v.T@ko
        schur=host-coupling@np.linalg.solve(lower,coupling.T)
        direct=-schur/(omega*omega)
        formula=np.eye(dim)+v.T@np.diag((p-1j*gamma*omega)/(p-omega*omega-1j*gamma*omega))@v
        err=max(err,float(np.max(np.abs(direct-formula))))
        assert np.allclose(direct,formula,rtol=2e-9,atol=2e-10)
        cf=(1-floor)**2/(floor*(2-floor)) if floor<1 else 0.0
        gap=np.real(direct)-np.eye(dim)+cf*v.T@v
        mineig=float(np.linalg.eigvalsh(gap)[0])
        psd_min=min(psd_min,mineig)
        assert mineig>=-1e-8
        mineig_im=float(np.linalg.eigvalsh(np.imag(direct))[0])
        passivity_min=min(passivity_min,mineig_im)
        assert mineig_im>=-1e-9
    checks["full_energy_elimination_random_models"]=120
    checks["max_elimination_error"]=err
    checks["minimum_Loewner_gap_eigenvalue"]=psd_min
    checks["minimum_imaginary_part_eigenvalue"]=passivity_min

    arrangements=0
    for dim in range(1,16):
        for k in range(1,dim+1):
            lam=4.0
            eta=.3
            ae=(lam+eta)/(1+eta)
            dd=.2
            w=cap_width(ae,dd)
            # Exact interval endpoints from physical poles; all attainable.
            slots=[(i//k)*3*w for i in range(dim)]
            if dim%k:
                for i in range(k*(dim//k),dim):
                    slots[i]=(dim//k+1)*3*w
            ints=[(s,s+w) for s in slots]
            got=interval_coverage(ints,k)
            assert abs(got-(dim//k)*w)<1e-10
            # Random larger damping gives intervals no longer than w.
            for repeat in range(4):
                starts=rng.normal(size=dim)*w*2
                ddvec=dd+rng.uniform(0,.3,size=dim)
                lengths=[cap_width(ae,dd_i) for dd_i in ddvec]
                random_ints=[(float(s),float(s+li)) for s,li in zip(starts,lengths) if li>0]
                cov=interval_coverage(random_ints,k) if random_ints else 0
                assert cov<=(dim//k)*w+1e-10
                arrangements+=1
            arrangements+=1
    checks["interval_attainment_and_random_checks"]=arrangements
    checks["example_lambda4_delta_quarter_width"]=cap_width(4.0,.25)
    checks["example_lambda4_critical_delta"]=1-.5
    return {"status":"PASS","kind":"finite_diagnostic_not_universal_proof","checks":checks}

if __name__=="__main__":
    result=run()
    print(json.dumps(result,indent=2))
    output = Path(__file__).resolve().parents[1] / "results" / "physical_frontier_check_results.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(result,indent=2)+"\n",encoding="utf-8")

