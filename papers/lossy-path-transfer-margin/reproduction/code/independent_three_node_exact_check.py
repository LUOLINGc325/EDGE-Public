"""Exact rational enclosures for the author's three-node seed radicals.
Independent reviewer code; uses integer square roots, not floating-point certification.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import hashlib
import json

PRECISION = 60
SCALE = 10 ** PRECISION

def bracket(value):
    return value if isinstance(value, tuple) else (F(value), F(value))

def add(x, y):
    a, b = bracket(x)
    c, d = bracket(y)
    return a + c, b + d

def neg(x):
    a, b = bracket(x)
    return -b, -a

def sub(x, y):
    return add(x, neg(y))

def mul(x, y):
    a, b = bracket(x)
    c, d = bracket(y)
    candidates = [a*c, a*d, b*c, b*d]
    return min(candidates), max(candidates)

def div(x, y):
    a, b = bracket(y)
    assert not a <= 0 <= b
    return mul(x, (1/b, 1/a))

def sqrt_endpoint(x):
    assert x >= 0
    k = isqrt((x.numerator * SCALE * SCALE) // x.denominator)
    lo, hi = F(k, SCALE), F(k + 1, SCALE)
    assert lo * lo <= x < hi * hi
    return lo, hi

def sqrt_box(x):
    a, b = bracket(x)
    return sqrt_endpoint(a)[0], sqrt_endpoint(b)[1]

def lt(x, y):
    return bracket(x)[1] < bracket(y)[0]

def string_bounds(x):
    a, b = bracket(x)
    return {"lower_numerator": a.numerator, "lower_denominator": a.denominator,
            "upper_numerator": b.numerator, "upper_denominator": b.denominator,
            "approximate_midpoint": float((a + b) / 2)}

sq2, sq3, sq5, sq6, sq9999 = (sqrt_box(F(n)) for n in [2, 3, 5, 6, 9999])
cosdelta = div(sq3, 2)
cosbound = div(add(1, sq5), 4)
alpha = div(sub(add(mul(97, sq3), sq9999), 100), 200)
beta = div(sub(add(mul(103, sq3), sq9999), 100), 200)
uminus = div(sub(sub(sq9999, sq3), 100), 200)
uplus = div(sub(add(sq9999, sq3), 100), 200)

def e(c, sign, u):
    radical = sqrt_box(sub(1, mul(c, c)))
    return add(sub(sub(cosdelta, div(c, 2)), mul(sign, mul(cosdelta, radical))), u)

ends = [e(alpha, 1, uminus), e(beta, 1, uplus), e(beta, -1, uplus), e(alpha, -1, uminus)]
bad = add(sub(cosdelta, div(beta, 2)), uplus)

assert lt(cosbound, alpha) and lt(alpha, cosdelta) and lt(cosdelta, beta) and lt(beta, 1)
assert lt(ends[0], 0) and lt(0, ends[1])
assert lt(ends[1], bad) and lt(bad, ends[2])
assert lt(ends[2], cosdelta) and lt(cosdelta, ends[3])

sin15 = div(sub(sq6, sq2), 4)
cos15 = div(add(sq6, sq2), 4)
wplus = add(mul(div(mul(3, sq3), 2), sin15), div(sub(cos15, 1), 2))
wminus = add(neg(mul(div(mul(3, sq3), 2), sin15)), div(sub(cos15, 1), 2))
assert lt(wminus, sub(cosbound, cosdelta))
assert lt(sub(1, cosdelta), wplus)

ROOT = Path(__file__).resolve().parents[1]
root = ROOT / "results"
report = {
    "nature": "exact rational enclosure checks of explicit radical statements; not a final manuscript audit or value review",
    "source_sha256": hashlib.sha256((ROOT.parent / "paper.md").read_bytes()).hexdigest(),
    "decimal_precision_for_root_brackets": PRECISION,
    "assertions_passed": ["wide-box W image covers full cosine interval", "cos(pi/5)<alpha<cos(delta)<beta<1",
        "first transfer interval contains zero strictly", "fixed bad transfer lies strictly between the intervals",
        "second transfer interval contains sqrt(3)/2 strictly"],
    "alpha": string_bounds(alpha), "beta": string_bounds(beta),
    "transfer_interval_endpoints": [string_bounds(x) for x in ends],
    "bad_transfer": string_bounds(bad),
    "good_nonzero_transfer": string_bounds(cosdelta),
    "wide_W_endpoints": [string_bounds(wminus), string_bounds(wplus)],
}
(root / "independent_three_node_exact_check.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({k: report[k] for k in ["source_sha256", "assertions_passed"]}, indent=2))
print("endpoint approximate midpoints", [x["approximate_midpoint"] for x in report["transfer_interval_endpoints"]])
print("bad approximate midpoint", report["bad_transfer"]["approximate_midpoint"])
