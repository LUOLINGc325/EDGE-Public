"""Independent finite checks for G1/G2; no novelty or final-audit claim."""
from __future__ import annotations
import hashlib
import itertools
import json
import math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent


def reversal(a: np.ndarray) -> float:
    return float((np.trace(np.linalg.solve(a.T, a)).real-len(a))/2)


def phase_cost(matrix: np.ndarray, phase: np.ndarray) -> float:
    d = np.exp(1j*phase)
    return reversal(np.conj(d)[:, None]*matrix*d[None, :])


def circular_cut_integer_variance(residues: np.ndarray, denominator: int):
    """Exact numerator of variance: (m sum y_i^2-(sum y_i)^2)/(m D^2)."""
    candidates=[]
    m=len(residues)
    for cut in np.unique(residues):
        lifted=residues+denominator*(residues<cut)
        numerator=int(m*np.sum(lifted*lifted)-np.sum(lifted)**2)
        candidates.append((numerator, lifted))
    return min(candidates, key=lambda pair:pair[0])


def main():
    rng=np.random.default_rng(816203)
    denominator=24
    counts={2:100,3:100,4:100,5:100,6:60,7:20,8:8}
    cut_rows=[]
    failed=[]
    bound_error=0.0
    direct_zero_cost_error=0.0
    for m,random_count in counts.items():
        lifts=np.array([(0,*tail) for tail in
                        itertools.product(range(-2,3),repeat=m-1)],dtype=np.int64)
        deterministic=[np.zeros(m,dtype=np.int64),
                       np.array([0]*(m-1)+[denominator//2],dtype=np.int64),
                       np.floor(np.arange(m)*denominator/m).astype(np.int64),
                       np.array([0]*(m//2)+[denominator-1]*(m-m//2),dtype=np.int64)]
        cases=deterministic+[rng.integers(0,denominator,size=m,dtype=np.int64)
                             for _ in range(random_count)]
        for case_number,residues in enumerate(cases):
            best,chosen=circular_cut_integer_variance(residues,denominator)
            y=residues[None,:]+denominator*lifts
            numerators=m*np.sum(y*y,axis=1)-np.sum(y,axis=1)**2
            exhaustive=int(numerators.min())
            if best!=exhaustive:
                failed.append({"m":m,"case":case_number,"residues":residues.tolist(),
                               "cut":best,"exhaustive":exhaustive})
            action=math.pi/denominator*(chosen-float(chosen.mean()))
            # Stronger necessary coordinate optimality; diagnostic only.
            bound_error=max(bound_error,
                float(np.max(np.abs(action)))-math.pi/2*(1-1/m))
            rho=.35
            real=(1-rho)*np.eye(m)+rho*np.ones((m,m))
            original_phase=math.pi/denominator*residues
            d=np.exp(1j*original_phase)
            matrix=d[:,None]*real*np.conj(d)[None,:]
            direct_zero_cost_error=max(direct_zero_cost_error,
                                      abs(phase_cost(matrix,action)))
        cut_rows.append({"component_size":m,"rational_cases":len(cases),
                         "lift_options_per_case":len(lifts),
                         "exact_integer_comparisons":True})

    reduction_cases=0
    resource_increase=0.0
    phase_invariance_error=0.0
    projection_error=0.0
    for n in range(2,10):
        for _ in range(60):
            z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            matrix=z@z.conj().T+np.eye(n)
            original=rng.uniform(-10*math.pi,10*math.pi,size=n)
            centered=original-original.mean()
            wrapped=(centered+math.pi/2)%math.pi-math.pi/2
            reduced=wrapped-wrapped.mean()
            old_q=2*float(np.sum(centered**2))
            new_q=2*float(np.sum(reduced**2))
            resource_increase=max(resource_increase,new_q-old_q)
            phase_invariance_error=max(phase_invariance_error,
                abs(phase_cost(matrix,original)-phase_cost(matrix,reduced)))
            pairwise=2/n*sum((original[i]-original[j])**2
                            for i in range(n) for j in range(i+1,n))
            projection_error=max(projection_error,abs(pairwise-old_q))
            reduction_cases+=1

    # Explicit two-component graph test; independent offsets must be free.
    residues=np.array([0,9,17,2,15,23],dtype=np.int64)
    groups=[np.array([0,1,2]),np.array([3,4]),np.array([5])]
    phase=math.pi/denominator*residues
    real=np.zeros((6,6))
    action=np.zeros(6)
    critical=0.0
    for group in groups:
        m=len(group)
        real[np.ix_(group,group)]=.6*np.eye(m)+.4*np.ones((m,m))
        numerator,chosen=circular_cut_integer_variance(residues[group],denominator)
        action[group]=math.pi/denominator*(chosen-chosen.mean())
        critical+=2*math.pi**2*numerator/(m*denominator**2)
    d=np.exp(1j*phase)
    matrix=d[:,None]*real*np.conj(d)[None,:]
    component_check={
        "component_sizes":[len(x) for x in groups],
        "formula_critical_energy":critical,
        "constructed_action_energy":2*float(np.sum(action**2)),
        "constructed_action_cost":phase_cost(matrix,action),
        "global_center":float(action.mean()),
    }
    module=HERE.parent.parent/'paper.md'
    report={
        "manuscript_sha256":hashlib.sha256(module.read_bytes()).hexdigest(),
        "scope":"Independent formative finite diagnostics; no continuum or final-audit certificate.",
        "cut_comparisons":cut_rows,
        "total_rational_cut_cases":sum(r['rational_cases'] for r in cut_rows),
        "failed_cut_cases":failed,
        "max_centered_coordinate_bound_violation":bound_error,
        "max_constructed_zero_cost_error":direct_zero_cost_error,
        "phase_reduction_cases":reduction_cases,
        "max_resource_increase":resource_increase,
        "max_cost_invariance_error":phase_invariance_error,
        "max_pairwise_projection_identity_error":projection_error,
        "disconnected_graph_check":component_check,
        "lean_executed":False,
        "final_audit":False,
    }
    (HERE/'multichannel_diagnostics.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
