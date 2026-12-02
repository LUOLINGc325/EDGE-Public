"""Exact centre-Jensen decision for a fixed rational homogeneous Poisson law.

The mathematical algorithm terminates without a work cap. Its fixed-configuration
complexity is polynomial in the *numerical degree*, not its binary length, with
a large exponent. A user-supplied subset cap returns INCONCLUSIVE, never PASS.
The --demo suite is deliberately small; no full K5 decision is claimed.
"""
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import factorial, lcm
from pathlib import Path
import argparse
import json

def solve(rows, rhs, nvars, require_unique=False):
    a = [[F(v) for v in row] + [F(b)] for row, b in zip(rows, rhs)]
    rank = 0
    pivots = []
    for col in range(nvars):
        p = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if p is None:
            continue
        a[rank], a[p] = a[p], a[rank]
        pivot = a[rank][col]
        a[rank] = [v/pivot for v in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][col]:
                factor = a[i][col]
                a[i] = [x-factor*y for x, y in zip(a[i], a[rank])]
        pivots.append(col)
        rank += 1
    if any(all(not v for v in row[:nvars]) and row[nvars] for row in a):
        return None, rank
    if require_unique and rank < nvars:
        return None, rank
    x = [F(0)]*nvars
    for i, col in enumerate(pivots):
        x[col] = a[i][nvars]
    return x, rank

def coefficient_tables(columns, weights, last_degree):
    dim = len(columns[0])
    powers = [{(0,)*dim: F(1)}]
    for q in range(1, last_degree+1):
        new = defaultdict(F)
        for z, value in powers[-1].items():
            for col, weight in zip(columns, weights):
                new[tuple(x+y for x, y in zip(z, col))] += value*weight
        powers.append(dict(new))
    return [{z:v/factorial(q) for z,v in table.items()} for q,table in enumerate(powers)]

def decide(columns, weights, target, degree, max_subsets=None):
    columns = [tuple(map(int, col)) for col in columns]
    weights = [F(w) for w in weights]
    target = tuple(map(int, target))
    dim = len(target)
    if not columns or any(len(c) != dim for c in columns):
        raise ValueError("Nonempty equal-dimension columns are required")
    if len(weights) != len(columns) or any(w <= 0 for w in weights):
        raise ValueError("Every column needs a positive rational weight")
    grading, rank = solve(columns, [1]*len(columns), dim)
    if grading is None:
        raise ValueError("Columns do not admit a common degree-one linear functional")
    if sum(x*y for x, y in zip(grading, target)) != degree:
        raise ValueError("The supplied target degree does not equal the grading")
    initial = coefficient_tables(columns, weights, degree+1)
    if target not in initial[degree]:
        raise ValueError("Target is not in the semigroup support")
    centre_c = initial[degree][target]
    kd = sum(w*centre_c/initial[degree+1][tuple(x+y for x,y in zip(target,c))]
             for c,w in zip(columns,weights))
    assert kd <= len(columns)*(degree+1)
    cutoff = max(degree+2, (kd.numerator+kd.denominator-1)//kd.denominator)
    while F(factorial(cutoff)) < kd**cutoff:
        cutoff += 1
    assert cutoff <= 3*len(columns)*(degree+1)
    tables = coefficient_tables(columns, weights, cutoff-1)
    coefficients = {z:v for table in tables for z,v in table.items()}
    points = sorted(coefficients)
    examined = 0
    vertices = 0
    base = {"target":list(target), "degree":degree,
            "rank":rank, "columns":[list(c) for c in columns],
            "weights":[str(w) for w in weights],
            "K_d":str(kd), "cutoff_exclusive":cutoff,
            "universal_cutoff_exclusive":3*len(columns)*(degree+1),
            "finite_points":len(points),
            "tail_initial_factorial_test":F(factorial(cutoff))>=kd**cutoff,
            "scope":"one fixed centre; all comparison points of every degree",
            "full_K5_Jensen_proved":False,
            "arithmetic":"exact integers and Fraction; no logarithm oracle"}
    for size in range(1, rank+2):
        for support in combinations(points, size):
            if max_subsets is not None and examined >= max_subsets:
                return dict(base, status="INCONCLUSIVE_work_cap",
                            subsets_examined=examined, vertices_examined=vertices)
            examined += 1
            if any(not min(z[i] for z in support)<=target[i]<=max(z[i] for z in support)
                   for i in range(dim)):
                continue
            matrix = [[1]*size] + [[z[i] for z in support] for i in range(dim)]
            alpha, _ = solve(matrix, [1]+list(target), size, require_unique=True)
            if alpha is None or any(a<=0 for a in alpha):
                continue
            vertices += 1
            denominator = lcm(*(a.denominator for a in alpha))
            integers = [int(a*denominator) for a in alpha]
            lhs = centre_c**denominator
            rhs = F(1)
            for z, exponent in zip(support, integers):
                rhs *= coefficients[z]**exponent
            if lhs < rhs:
                return dict(base, status="FAIL_exact_Jensen_witness",
                            subsets_examined=examined, vertices_examined=vertices,
                            witness={"support":[list(z) for z in support],
                                     "integer_weights":integers,
                                     "denominator":denominator,
                                     "coefficients":[str(coefficients[z]) for z in support],
                                     "centre_coefficient":str(centre_c),
                                     "left_rational":str(lhs), "right_rational":str(rhs)})
    return dict(base, status="PASS_all_vertices_and_infinite_tail",
                subsets_examined=examined, vertices_examined=vertices)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path,
                        help="JSON: columns, weights, target, degree; optional max_subsets")
    parser.add_argument("--output", type=Path)
    args=parser.parse_args()
    if args.input:
        job=json.loads(args.input.read_text())
        result=decide(**job)
    else:
        examples=[
            {"columns":[[1]],"weights":["1"],"target":[2],"degree":2},
            {"columns":[[1],[1]],"weights":["2","3"],"target":[2],"degree":2},
            {"columns":[[1,0],[0,1]],"weights":["2","3"],"target":[1,0],"degree":1},
            {"columns":[[1,0],[1,2],[1,1]],"weights":["10","10","1"],
             "target":[1,1],"degree":1},
        ]
        outputs=[decide(**job) for job in examples]
        assert all(o["status"]=="PASS_all_vertices_and_infinite_tail" for o in outputs[:3])
        assert outputs[3]["status"]=="FAIL_exact_Jensen_witness"
        capped=decide(**examples[2],max_subsets=1)
        assert capped["status"]=="INCONCLUSIVE_work_cap"
        result={"status":"PASS_exact_decider_demonstrations",
                "not_a_complete_K5_run":True,
                "examples":outputs,"work_cap_negative_control":capped}
    result["script_sha256"]=sha256(Path(__file__).read_bytes()).hexdigest()
    output=args.output or Path(__file__).with_name("finite_decider_demo_result.json")
    output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))

if __name__=="__main__":
    main()
