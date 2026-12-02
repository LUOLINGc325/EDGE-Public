"""Final-cutoff variant of the independent exact-event development checker.

Only the cutoff n<N is changed to match the frozen manuscript.
This adaptation is not a separate independent audit.

No claimed universal proof follows from this finite check.
Run from the directory containing this file:
    python check_dyadic_probe_source_review.py
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
from math import sqrt
import json

COUNTERS = {
    "instances": 0,
    "correct_instances": 0,
    "probe_states": 0,
    "probe_threshold_completions": 0,
    "probe_after_prior_attainment": 0,
    "serial_overprediction_errors": 0,
    "serial_underprediction_errors": 0,
    "small_phase_states": 0,
    "ordinary_rr_events": 0,
}
MIN_SLACK = float("inf")
MAX_RATIO = 0.0

def opt(x):
    return sum((len(x)-i)*v for i,v in enumerate(sorted(x)))

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))

def scale(x,p):
    return tuple(p*a for a in x)

def run_exact(x,y,N,beta):
    """Return exact expected segment costs, and maximum correct-path cost."""
    n=len(x)
    lower=min(y)
    bins={}
    for j,v in enumerate(y):
        a=lower
        while 2*a<=v:
            a*=2
        bins.setdefault(a,[]).append(j)
    phases=tuple((a,tuple(sorted(ids,key=lambda j:(y[j],j)))) for a,ids in sorted(bins.items()))
    order=tuple(sorted(range(n),key=lambda j:(y[j],j)))
    first_bad=next((j for j in order if x[j]!=y[j]),None)
    expected_remaining={}
    prior=[]
    for k,(a,ids) in enumerate(phases):
        if all(x[j]==y[j] for j in prior):
            expected_remaining[k]=tuple(j for j in range(n) if j not in prior)
        prior.extend(ids)

    def active(e):
        return tuple(j for j in range(n) if e[j]<x[j])

    def rr(e):
        """Equal-sharing events; do not use the min-kernel closed form."""
        e=list(e)
        cost=F(0)
        while True:
            ids=active(e)
            if not ids:
                return cost
            work=min(x[j]-e[j] for j in ids)
            elapsed=len(ids)*work
            cost+=len(ids)*elapsed
            for j in ids:
                e[j]+=work
            COUNTERS["ordinary_rr_events"]+=1

    def serial(e,ids,small):
        """Return state, segment costs, error flag; all accounting is elapsed area."""
        e=list(e)
        value=[F(0)]*5  # probe, correct large, first large error, small serial, RR
        for j in ids:
            if e[j]>=x[j]:
                continue
            r=min(x[j],y[j])-e[j]
            assert r>=0
            before=len(active(e))
            e[j]+=r
            err=(x[j]!=y[j])
            idx=3 if small else (2 if err else 1)
            value[idx]+=before*r
            if err:
                assert j==first_bad
                if x[j]<y[j]:
                    COUNTERS["serial_overprediction_errors"]+=1
                else:
                    COUNTERS["serial_underprediction_errors"]+=1
                value[4]+=rr(tuple(e))
                return tuple(e),tuple(value),True
            assert e[j]==x[j]
        return tuple(e),tuple(value),False

    @lru_cache(None)
    def solve(k,e):
        ids=active(e)
        if not ids:
            return (F(0),)*5,F(0)
        assert k<len(phases)
        assert ids==expected_remaining[k],(k,ids,expected_remaining.get(k))
        a,these=phases[k]
        if len(ids)<N:
            COUNTERS["small_phase_states"]+=1
            remaining_order=tuple(j for j in order if j in ids)
            _,cost,_=serial(e,remaining_order,True)
            return cost,sum(cost)
        COUNTERS["probe_states"]+=1
        tau=beta*a
        assert all(y[j]>=a>tau for j in ids)
        tiny=sum(x[j]<=tau for j in ids)
        survival_branches=0
        total=(F(0),)*5
        maxcost=F(0)
        conditional_probe=F(0)
        for j in ids:
            new=list(e)
            amount=max(F(0),min(x[j],tau)-new[j])
            if new[j]>0:
                COUNTERS["probe_after_prior_attainment"]+=1
            new[j]+=amount
            here=(len(ids)*amount,F(0),F(0),F(0),F(0))
            conditional_probe+=amount
            if new[j]==x[j]:
                assert x[j]!=y[j] and x[j]<=tau
                if x[j]==tau:
                    COUNTERS["probe_threshold_completions"]+=1
                here=add(here,(F(0),F(0),F(0),F(0),rr(tuple(new))))
                childmax=sum(here)
            else:
                assert x[j]>tau
                survival_branches+=1
                new,cost,err=serial(tuple(new),these,False)
                here=add(here,cost)
                if err:
                    childmax=sum(here)
                else:
                    after,afterm=solve(k+1,new)
                    childmax=sum(here)+afterm
                    here=add(here,after)
            total=add(total,scale(here,F(1,len(ids))))
            maxcost=max(maxcost,childmax)
        assert survival_branches==len(ids)-tiny
        assert conditional_probe<=sum(min(x[j],tau) for j in ids)
        return total,maxcost

    ans,pathmax=solve(0,(F(0),)*n)
    assert all(a>=0 for a in ans)
    return ans,pathmax

def check_one(x,y,N,beta):
    global MIN_SLACK,MAX_RATIO
    seg,pathmax=run_exact(x,y,N,beta)
    q=opt(x)
    assert q>0
    probe,corr,first,small,rr=seg
    k=1-1/sqrt(2)
    # Check separately the proof's four nontrivial accounting budgets.
    budgets=[
        (float(probe),(2+8/(N*k))*float(q)),
        (float(corr),(4+sqrt(2/float(beta)))*float(q)),
        (float(first),2/sqrt(float(beta))*float(q)),
        (float(small),N*float(q)),
        (float(rr),2*float(q)),
    ]
    for actual,bound in budgets:
        assert actual<=bound+1e-10,(x,y,N,beta,actual,bound)
        MIN_SLACK=min(MIN_SLACK,bound-actual)
    bound=(N+8+(sqrt(2)+2)/sqrt(float(beta))+8/(N*k))*float(q)
    expected=sum(seg)
    assert float(expected)<=bound+1e-10
    MAX_RATIO=max(MAX_RATIO,float(expected/q))
    if x==y:
        COUNTERS["correct_instances"]+=1
        assert pathmax<=q*(1+4*beta/N),(x,N,beta,pathmax,q)
        assert rr==0 and first==0
    COUNTERS["instances"]+=1

def main():
    vectors=[
        (F(1),F(1),F(2),F(4)),
        (F(1),F(3,2),F(2),F(3)),
        (F(1),F(1),F(1),F(4),F(16)),
        (F(3,7),F(6,7),F(12,7),F(24,7),F(48,7)),
    ]
    factors=(F(1,4),F(1,2),F(1),F(2))
    for y in vectors:
        for beta in (F(1,4),F(1,2),F(3,4)):
            for N in (2,3):
                for fs in product(factors,repeat=len(y)):
                    x=tuple(a*b for a,b in zip(y,fs))
                    check_one(x,y,N,beta)
    # True-length labels independent of prediction labels, with very small jobs.
    y=(F(1),F(2),F(4),F(8))
    for x in product((F(1,16),F(1,4),F(1),F(16)),repeat=4):
        check_one(x,y,2,F(1,2))
    result={
        "status":"PASS",
        "scope":"Exact finite path enumeration and event accounting only; not a universal proof or formal audit.",
        "counts":COUNTERS,
        "maximum_observed_expected_ratio":MAX_RATIO,
        "minimum_checked_segment_slack":MIN_SLACK,
        "checks":[
            "Fresh uniform sample conditional failure count equals number of unfinished true sizes exceeding cumulative threshold.",
            "Remaining set is deterministic at every reachable bin before the first error.",
            "Completion exactly at a probe threshold causes error before serial continuation.",
            "Repeated probes use cumulative attained service, not an uncharged restart.",
            "Underprediction and overprediction serial errors preserve first-error identity.",
            "Ordinary RR is simulated by completion events on residual service.",
            "Separate probe, correct-serial, first-error, small-tail and residual-RR budgets.",
            "Pathwise consistency on every enumerated correct-input path.",
        ],
    }
    for key in ("probe_threshold_completions","probe_after_prior_attainment","serial_overprediction_errors","serial_underprediction_errors"):
        assert COUNTERS[key]>0,key
    out=Path(__file__).resolve().parents[1]/"results"/"dyadic_final_checks.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))

if __name__=="__main__":
    main()

