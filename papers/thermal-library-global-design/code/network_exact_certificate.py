"""Exact rational certificate for the Wheatstone extremizer.

The exponential factors are eliminated analytically in network.md.  All
numbers below are exact. This finite certificate is not a numerical proof
of the general graph/domain theorem.
"""
from fractions import Fraction as F
from pathlib import Path
import json

def build_certificate():
    count = 0
    def check(test):
        nonlocal count
        assert test
        count += 1
    edges = [(0, 2), (2, 1), (0, 3), (3, 1), (2, 3)]
    conductances = list(map(F, [1, 4, 3, 1, 5]))
    potential = [F(1), F(0), F(24, 65), F(35, 65)]
    boundary_current = [F(0) for _ in potential]
    for (i, j), c in zip(edges, conductances):
        flow = c * (potential[i] - potential[j])
        boundary_current[i] += flow
        boundary_current[j] -= flow
    check(boundary_current[2] == 0)
    check(boundary_current[3] == 0)
    check(boundary_current[0] == F(131, 65))
    check(boundary_current[1] == -F(131, 65))

    threshold = F(1, 2)
    segments = []
    cuts = []
    for index, ((i, j), c) in enumerate(zip(edges, conductances)):
        hi, hj = potential[i], potential[j]
        if (hi-threshold)*(hj-threshold) < 0:
            fraction = (hi-threshold)/(hi-hj)
            check(0 < fraction < 1)
            check(hi + fraction*(hj-hi) == threshold)
            k = len(potential)
            potential.append(threshold)
            segments.append((i, k, c/fraction))
            segments.append((k, j, c/(1-fraction)))
            cuts.append(dict(edge=index, nodes=[i,j], fraction=str(fraction)))
        else:
            segments.append((i, j, c))
    check(len(cuts) == 3)
    check(cuts[0]["fraction"] == "65/82")
    check(cuts[1]["fraction"] == "1/14")
    check(cuts[2]["fraction"] == "17/22")

    f_balance = [F(0) for _ in potential]
    r_balance = [F(0) for _ in potential]
    segment_records = []
    for i, j, c in segments:
        hi, hj = potential[i], potential[j]
        midpoint = (hi+hj)/2
        # The values are alpha times the material primitive. They follow
        # from U=P_f^{-1}((2/alpha)H), V=P_r^{-1}((1/alpha)(1-H)).
        if midpoint > threshold:
            phase = "plus"
            f_i, f_j = 2*hi, 2*hj
            r_i, r_j = F(3,2)-hi, F(3,2)-hj
            check(min(hi,hj) >= threshold)
        else:
            phase = "minus"
            f_i, f_j = 2*hi-2, 2*hj-2
            r_i, r_j = -F(1,2)-hi, -F(1,2)-hj
            check(max(hi,hj) <= threshold)
        ff = c*(f_i-f_j)
        rf = c*(r_i-r_j)
        check(ff == 2*c*(hi-hj))
        check(rf == -c*(hi-hj))
        f_balance[i] += ff; f_balance[j] -= ff
        r_balance[i] += rf; r_balance[j] -= rf
        segment_records.append(dict(nodes=[i,j], conductance=str(c),phase=phase,
                                    alpha_times_forward_flow=str(ff),
                                    alpha_times_reverse_flow=str(rf)))
    for i in range(2,len(potential)):
        check(f_balance[i] == 0)
        check(r_balance[i] == 0)
    check(f_balance[0] == F(262,65))
    check(f_balance[1] == -F(262,65))
    check(r_balance[0] == -F(131,65))
    check(r_balance[1] == F(131,65))
    check(f_balance[0]/r_balance[1] == 2)
    return dict(status="PASS", exact_assertions=count,
                method="fractions.Fraction; no numerical root finding",
                reference_potential=[str(x) for x in potential[:4]],
                reference_effective_conductance="131/65",
                alpha="2*log(2)", temperature_interval=[0,1],
                cuts=cuts, segments=segment_records,
                alpha_times_forward_current="262/65",
                alpha_times_reverse_current="131/65",
                exact_diodicity="2", universal_theorem_proved_by_finite_check=False)

if __name__ == "__main__":
    result=build_certificate()
    target=Path(__file__).resolve().parents[1]/"results"/"network_exact_certificate.json"
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
