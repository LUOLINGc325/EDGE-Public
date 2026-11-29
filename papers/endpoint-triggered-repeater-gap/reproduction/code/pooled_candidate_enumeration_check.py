"""Exact finite diagnostics for the authored seed-selection lemmas.

Compares the parametric-prefix candidate family and the binned-prefix rule
against exhaustive enumeration of every nonempty subset. Fractions are used
throughout. These finite diagnostics do not prove the general theorem.
"""

from fractions import Fraction as F
from functools import cmp_to_key
from itertools import combinations
from pathlib import Path
import json
import random


def scores(a, b, c, subset):
    aa = sum((a[i] for i in subset), F(0))
    bb = sum((b[i] for i in subset), F(0))
    dd = 1 + sum((c[i] for i in subset), F(0))
    return bb / dd, bb * bb / (aa * dd)


def brute(a, b, c):
    n = len(a)
    best_bin, best_pool = F(0), F(0)
    for mask in range(1, 1 << n):
        s = tuple(i for i in range(n) if mask & (1 << i))
        vbin, vpool = scores(a, b, c, s)
        best_bin, best_pool = max(best_bin, vbin), max(best_pool, vpool)
    return best_bin, best_pool


def candidate_opt(a, b, c):
    n = len(a)
    crossings = set()
    for i, j in combinations(range(n), 2):
        den = b[i] * a[j] - b[j] * a[i]
        num = b[j] * c[i] - b[i] * c[j]
        if den:
            root = num / den
            if root > 0:
                crossings.add(root)
    cr = sorted(crossings)
    reps = [F(1)] if not cr else (
        cr + [cr[0] / 2] + [(x + y) / 2 for x, y in zip(cr, cr[1:])]
        + [cr[-1] + 1]
    )
    candidates = set()
    for u in reps:
        def cmp(i, j):
            diff = b[i] * (c[j] + u * a[j]) - b[j] * (c[i] + u * a[i])
            return -1 if diff > 0 else (1 if diff < 0 else (i > j) - (i < j))
        order = sorted(range(n), key=cmp_to_key(cmp))
        for k in range(1, n + 1):
            candidates.add(tuple(sorted(order[:k])))
    best_pool = max(scores(a, b, c, s)[1] for s in candidates)
    order = sorted(range(n), key=lambda i: (-b[i] / c[i], i))
    best_bin = max(scores(a, b, c, order[:k])[0] for k in range(1, n + 1))
    assert len(candidates) <= n * (n * (n - 1) + 1)
    return best_bin, best_pool, len(cr), len(candidates)


def main():
    rng = random.Random(20261129002004)
    instances = []
    for n in range(2, 9):
        for j in range(24):
            a = [F(rng.randrange(1, 21), rng.randrange(1, 13)) for _ in range(n)]
            b = [F(rng.randrange(1, 21), rng.randrange(1, 13)) for _ in range(n)]
            c = [F(rng.randrange(1, 21), rng.randrange(1, 13)) for _ in range(n)]
            instances.append((f"random-n{n}-{j}", a, b, c))
        # Permanently identical ratio functions, with nonidentical item weights.
        a = [F(i + 1) for i in range(n)]
        b = [F(3 * (i + 1)) for i in range(n)]
        c = [F(7 * (i + 1)) for i in range(n)]
        instances.append((f"identical-functions-n{n}", a, b, c))
        # All pair crossings are at the same positive rational value u=1.
        a = [F(i + 1) for i in range(n)]
        b = [F(1) for _ in range(n)]
        c = [F(20 - i - 1) for i in range(n)]
        instances.append((f"multiple-crossing-n{n}", a, b, c))
        # Close but distinct rational crossings, without any floating arithmetic.
        a = [F(i + 1, 1000003) for i in range(n)]
        b = [F(10**7 + i * i, 1000033) for i in range(n)]
        c = [F(10**7 - i, 1000037) for i in range(n)]
        instances.append((f"close-crossing-n{n}", a, b, c))
    # Physical three-link example from the integrated theorem.
    a = [F(1), F(1, 2), F(1)]
    z = [F(3, 2), F(1), F(3, 2)]
    h = [F(7, 3), F(3, 2), F(7, 3)]
    b = [F(1, 2) * zi for zi in z]
    c = [ai * hi for ai, hi in zip(a, h)]
    instances.append(("heterogeneous-path-three", a, b, c))
    assert brute(a, b, c) == (F(24, 77), F(2, 7))
    records = []
    for name, a, b, c in instances:
        eb, ep = brute(a, b, c)
        cb, cp, crossings, candidates = candidate_opt(a, b, c)
        assert eb == cb, (name, "binned", eb, cb)
        assert ep == cp, (name, "pooled", ep, cp)
        records.append({
            "name": name,
            "n": len(a),
            "positive_crossings": crossings,
            "candidate_subsets": candidates,
            "all_nonempty_subsets": (1 << len(a)) - 1,
            "binned_optimum": str(eb),
            "pooled_optimum": str(ep),
            "passed": True,
        })
    out = {
        "status": "PASS",
        "arithmetic": "exact Python fractions.Fraction",
        "instances": len(records),
        "objective_comparisons": 2 * len(records),
        "failures": 0,
        "method": "Candidate prefix rules versus independent exhaustive subset enumeration",
        "scope": "Finite deterministic diagnostics; not a universal theorem or Lean proof",
        "records": records,
    }
    destination = Path(__file__).resolve().parents[1] / "results" / "pooled_candidate_enumeration_check.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: out[k] for k in ("status", "instances", "objective_comparisons", "failures")}))


if __name__ == "__main__":
    main()
