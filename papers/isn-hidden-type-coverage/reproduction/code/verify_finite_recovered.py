#!/usr/bin/env python3
"""Exact finite-witness reproduction, NEW RECOVERY EDITION.

This independent implementation covers the finite certificates listed below.

Python >= 3.10; standard library only. All numerical work uses Fraction.
It verifies the three displayed finite pairs, exact transfer numerators,
minimality determinants, low-degree Hurwitz conditions, positive operating
points, and one explicitly specified nonidentity diagonal-noise example.
It also computes rational Lyapunov and LDL^T certificates.

It does not replace the proofs for arbitrary dimension, all positive Q/leaks,
continuous angle intervals, or stochastic path laws.

Run:
    python code/verify_finite_recovered.py
    python code/verify_finite_recovered.py --output results/recovered_exact.json
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import permutations
import json
from pathlib import Path

MANUSCRIPT_SHA256 = "903bf45f62fd77f6d018b49a150cb994f528b01a375e739bf2a3503978d7c906"
CHECKS: list[str] = []


def check(name: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(name)
    CHECKS.append(name)


def matrix(rows):
    return [[F(x) for x in row] for row in rows]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def add(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def mm(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def mv(a, v):
    return [sum((x * y for x, y in zip(row, v)), F(0)) for row in a]


def principal(a, indices):
    return [[a[i][j] for j in indices] for i in indices]


def det(a):
    n = len(a)
    if n == 0:
        return F(1)
    work = [row[:] for row in a]
    answer = F(1)
    for k in range(n):
        pivot = next((i for i in range(k, n) if work[i][k]), None)
        if pivot is None:
            return F(0)
        if pivot != k:
            work[k], work[pivot] = work[pivot], work[k]
            answer = -answer
        d = work[k][k]
        answer *= d
        for i in range(k + 1, n):
            ratio = work[i][k] / d
            for j in range(k + 1, n):
                work[i][j] -= ratio * work[k][j]
            work[i][k] = F(0)
    return answer


def charpoly(a):
    """Descending coefficients, via Faddeev--LeVerrier over Q."""
    n = len(a)
    b = eye(n)
    coefficients = [F(1)]
    for k in range(1, n + 1):
        b = mm(a, b)
        c = -sum((b[i][i] for i in range(n)), F(0)) / k
        coefficients.append(c)
        b = add(b, scale(c, eye(n)))
    return coefficients


def poly_trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return tuple(p)


def poly_add(p, q):
    r = [F(0)] * max(len(p), len(q))
    for i, value in enumerate(p):
        r[i] += value
    for i, value in enumerate(q):
        r[i] += value
    return poly_trim(r)


def poly_mul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return poly_trim(r)


def poly_scale(c, p):
    return poly_trim([c * x for x in p])


def poly_det(a):
    """Ascending polynomial coefficients; finite Leibniz formula."""
    n = len(a)
    result = (F(0),)
    for perm in permutations(range(n)):
        inversions = sum(perm[i] > perm[j] for i in range(n) for j in range(i + 1, n))
        term = (F(-1 if inversions % 2 else 1),)
        for i in range(n):
            term = poly_mul(term, a[i][perm[i]])
        result = poly_add(result, term)
    return result


def z_minus_a(a):
    n = len(a)
    return [[poly_trim([-a[i][j], F(i == j)]) for j in range(n)] for i in range(n)]


def transfer_numerators(a, ports):
    """Adjugate entries: G_ij = cofactor_(j,i)(zI-A) / det(zI-A)."""
    zmat = z_minus_a(a)
    n = len(a)
    output = []
    for i in ports:
        row = []
        for j in ports:
            minor = [[zmat[r][c] for c in range(n) if c != i]
                     for r in range(n) if r != j]
            row.append(poly_scale(F(-1 if (i + j) % 2 else 1), poly_det(minor)))
        output.append(row)
    return output


def controllability(a, port):
    n = len(a)
    v = [F(i == port) for i in range(n)]
    columns = []
    for _ in range(n):
        columns.append(v)
        v = mv(a, v)
    return transpose(columns)


def observability(a, port):
    return transpose(controllability(transpose(a), port))


def hurwitz_low_degree(coefficients):
    """The polynomial is monic, with real descending coefficients."""
    n = len(coefficients) - 1
    if coefficients[0] != 1 or not all(x > 0 for x in coefficients[1:]):
        return False
    if n in (1, 2):
        return True
    if n == 3:
        _, a, b, c = coefficients
        return a * b > c
    if n == 4:
        _, a, b, c, d = coefficients
        return a * b > c and a * b * c > c * c + a * a * d
    raise ValueError("This finite verifier only uses degrees 1--4.")


def strict_dale(a, excitatory, zero_self=False):
    n = len(a)
    w = add(a, eye(n))
    for i in range(n):
        for j in range(n):
            if zero_self and i == j:
                if w[i][j] != 0:
                    return False
            elif (w[i][j] > 0) != (j in excitatory) or w[i][j] == 0:
                return False
    return True


def fixes_port(t, p):
    n = len(t)
    basis = [F(i == p) for i in range(n)]
    return [t[i][p] for i in range(n)] == basis and t[p] == basis


def linear_solve(a, rhs):
    n = len(a)
    work = [a[i][:] + [rhs[i]] for i in range(n)]
    for k in range(n):
        pivot = next((i for i in range(k, n) if work[i][k]), None)
        if pivot is None:
            raise ArithmeticError("Singular exact linear system")
        work[k], work[pivot] = work[pivot], work[k]
        d = work[k][k]
        work[k] = [x / d for x in work[k]]
        for i in range(n):
            if i != k:
                ratio = work[i][k]
                work[i] = [x - ratio * y for x, y in zip(work[i], work[k])]
    return [work[i][-1] for i in range(n)]


def lyapunov(a):
    """Solve A^T P + P A = -I over Q, without assuming P symmetric."""
    n = len(a)
    operator, rhs = [], []
    for i in range(n):
        for j in range(n):
            row = [F(0)] * (n * n)
            for k in range(n):
                row[k * n + j] += a[k][i]
                row[i * n + k] += a[k][j]
            operator.append(row)
            rhs.append(F(-1 if i == j else 0))
    values = linear_solve(operator, rhs)
    return [values[i * n:(i + 1) * n] for i in range(n)]


def ldlt(p):
    n = len(p)
    l, diagonal = eye(n), [F(0)] * n
    for i in range(n):
        diagonal[i] = p[i][i] - sum((l[i][k] ** 2 * diagonal[k] for k in range(i)), F(0))
        if diagonal[i] == 0:
            raise ArithmeticError("Zero LDL pivot")
        for j in range(i + 1, n):
            l[j][i] = (p[j][i] - sum((l[j][k] * l[i][k] * diagonal[k]
                                      for k in range(i)), F(0))) / diagonal[i]
    return l, diagonal


T3 = matrix([["12/13", "5/13", 0], ["-5/13", "12/13", 0], [0, 0, 1]])
U4 = matrix([["12/13", 0, "5/13", 0], [0, 1, 0, 0],
             ["-5/13", 0, "12/13", 0], [0, 0, 0, 1]])
SEEDS = [
    dict(
        name="three_inhibitory_observed",
        a0=matrix([["-1/2", -1, -1], [4, -2, -1], [1, -1, -2]]),
        a1=matrix([["58/169", "-334/169", "-17/13"],
                   ["511/169", "-961/338", "-7/13"], ["7/13", "-17/13", -2]]),
        transform=T3, excitatory=[0], ports=[[2]], zero_self=False,
        charpoly=[F(1), F("9/2"), F(10), F("13/2")],
        kdet=F("7/2"), odet=F("-7/2"),
        scalar_numerator=(F(5), F("5/2"), F(1)),
        r0=[F(1), F(3), F(3)], r1=[F("27/13"), F("31/13"), F(3)],
        b0=[F("13/2"), F(5), F(8)], b1=[F("103/13"), F("55/26"), F(8)],
    ),
    dict(
        name="three_excitatory_observed",
        a0=matrix([["-1/2", -1, "1/10"], [4, -2, "1/10"],
                   ["1/10", "-1/10", "-1/2"]]),
        a1=matrix([["58/169", "-334/169", "17/130"],
                   ["511/169", "-961/338", "7/130"],
                   ["7/130", "-17/130", "-1/2"]]),
        transform=T3, excitatory=[0, 2], ports=[[2]], zero_self=False,
        charpoly=[F(1), F(3), F("25/4"), F("507/200")],
        kdet=F("7/200"), odet=F("-7/200"),
        scalar_numerator=(F(5), F("5/2"), F(1)),
    ),
    dict(
        name="four_zero_self",
        a0=matrix([[-1, "1/2", -3, -1], ["1/2", -1, "-1/10", -1],
                   [3, 8, -1, -1], [1, 1, "-1/10", -1]]),
        a1=matrix([[-1, "46/13", -3, "-17/13"],
                   ["11/26", -1, "-37/130", -1],
                   [3, "187/26", -1, "-7/13"],
                   ["23/26", 1, "-31/65", -1]]),
        transform=U4, excitatory=[0, 1], ports=[[3], [1, 3]], zero_self=True,
        charpoly=[F(1), F(4), F("349/20"), F("717/20"), F("193/40")],
        kdet=F("-13137/40"), odet=F("3697/80"),
        scalar_numerator=(F("227/10"), F("251/20"), F(3), F(1)),
        r0=[F(1), F(1), F(1), F(20)],
        r1=[F("17/13"), F(1), F("7/13"), F(20)],
        b0=[F("47/2"), F("103/5"), F(10), F("181/10")],
        b1=[F("332/13"), F("103/5"), F("5/26"), F("181/10")],
    ),
]


def verify_seed(seed):
    name = seed["name"]
    a0, a1, t = seed["a0"], seed["a1"], seed["transform"]
    n, e = len(a0), seed["excitatory"]
    check(name + ".orthogonal", mm(t, transpose(t)) == eye(n))
    check(name + ".conjugate_exact", mm(mm(t, a0), transpose(t)) == a1)

    certificates = []
    for side, a in enumerate((a0, a1)):
        label = name + "." + str(side)
        check(label + ".dale", strict_dale(a, e, seed["zero_self"]))
        coeffs = charpoly(a)
        check(label + ".characteristic_polynomial", coeffs == seed["charpoly"])
        check(label + ".polynomial_determinant_independent_formula",
              poly_det(z_minus_a(a)) == tuple(reversed(coeffs)))
        check(label + ".hurwitz_conditions", hurwitz_low_degree(coeffs))
        anchor = seed["ports"][0][0]
        check(label + ".controllable", det(controllability(a, anchor)) != 0)
        check(label + ".observable", det(observability(a, anchor)) != 0)
        p = lyapunov(a)
        l, d = ldlt(p)
        diag = [[d[i] if i == j else F(0) for j in range(n)] for i in range(n)]
        check(label + ".lyapunov_equation", add(mm(transpose(a), p), mm(p, a)) == scale(F(-1), eye(n)))
        check(label + ".lyapunov_symmetric", p == transpose(p))
        check(label + ".ldlt_factorization", mm(mm(l, diag), transpose(l)) == p)
        check(label + ".ldlt_positive", all(x > 0 for x in d))
        certificates.append(dict(side=side, lyapunov_P=p, ldl_L=l, ldl_diagonal=d))

    e0, e1 = principal(a0, e), principal(a1, e)
    check(name + ".E0_hurwitz", hurwitz_low_degree(charpoly(e0)))
    check(name + ".E1_positive_real_root_certificate",
          e1[0][0] > 0 if len(e) == 1 else det(e1) < 0)
    anchor = seed["ports"][0][0]
    check(name + ".exact_controllability_det", det(controllability(a0, anchor)) == seed["kdet"])
    check(name + ".exact_observability_det", det(observability(a0, anchor)) == seed["odet"])
    check(name + ".scalar_transfer_numerator",
          transfer_numerators(a0, [anchor])[0][0] == seed["scalar_numerator"])

    transfer_records = []
    for ports in seed["ports"]:
        check(name + ".fixed_ports_" + str(ports), all(fixes_port(t, p) for p in ports))
        nums0, nums1 = transfer_numerators(a0, ports), transfer_numerators(a1, ports)
        check(name + ".full_transfer_numerators_" + str(ports), nums0 == nums1)
        transfer_records.append(dict(ports_zero_based=ports, numerators_ascending=nums0,
                                     denominator_ascending=tuple(reversed(seed["charpoly"]))))

    # This is ONE finite calibrated-noise example, not the universal-Q proof.
    diagonal = [F(i + 1) for i in range(n)]
    D = [[diagonal[i] if i == j else F(0) for j in range(n)] for i in range(n)]
    Di = [[1 / diagonal[i] if i == j else F(0) for j in range(n)] for i in range(n)]
    Q = mm(D, D)
    S = mm(mm(D, t), Di)
    a0q, a1q = mm(mm(D, a0), Di), mm(mm(D, a1), Di)
    Si = mm(mm(D, transpose(t)), Di)
    check(name + ".nonidentity_Q_preserved", mm(mm(S, Q), transpose(S)) == Q)
    check(name + ".scaled_pair_conjugacy", mm(mm(S, a0q), Si) == a1q)
    check(name + ".scaled_dale0", strict_dale(a0q, e, seed["zero_self"]))
    check(name + ".scaled_dale1", strict_dale(a1q, e, seed["zero_self"]))
    check(name + ".scaled_ports_fixed", all(fixes_port(S, p) for ports in seed["ports"] for p in ports))

    if "r0" in seed:
        r0, r1, b0, b1 = (seed[k] for k in ("r0", "r1", "b0", "b1"))
        check(name + ".positive_rates_drives", all(x > 0 for v in (r0, r1, b0, b1) for x in v))
        check(name + ".baseline_rotation", mv(t, r0) == r1)
        check(name + ".drive0", [-x for x in mv(a0, r0)] == b0)
        check(name + ".drive1", [-x for x in mv(a1, r1)] == b1)
        check(name + ".drive_rotation", mv(t, b0) == b1)
        check(name + ".same_observed_baselines", all(r0[p] == r1[p] for ports in seed["ports"] for p in ports))

    return dict(name=name, characteristic_polynomial_descending=seed["charpoly"],
                E0=e0, E1=e1, transfer=transfer_records,
                lyapunov_certificates=certificates, finite_noise_example_Q=Q)


def serializable(obj):
    if isinstance(obj, F):
        return str(obj)
    if isinstance(obj, dict):
        return {k: serializable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [serializable(x) for x in obj]
    return obj


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default = Path(__file__).resolve().parent.parent / "results" / "recovered_exact_certificates.json"
    parser.add_argument("--output", type=Path, default=default)
    args = parser.parse_args()
    CHECKS.clear()
    examples = [verify_seed(seed) for seed in SEEDS]
    check("three_inhibitory_observed.static_gain",
          SEEDS[0]["scalar_numerator"][0] / SEEDS[0]["charpoly"][-1] == F("10/13"))
    p = SEEDS[2]["charpoly"]
    _, a, b, c, d = p
    check("four_zero_self.delta2", a * b - c == F("679/20"))
    check("four_zero_self.delta3", a * b * c - c * c - a * a * d == F("455963/400"))
    report = dict(
        edition="new-recovery-finite-verifier-v1",
        manuscript_sha256=MANUSCRIPT_SHA256,
        status="passed",
        exact_arithmetic="fractions.Fraction",
        executed_check_count=len(CHECKS),
        named_checks=CHECKS,
        examples=examples,
        limitation="Finite witnesses only; not the lost historical 620-check suite and not a proof of general theorems.",
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(serializable(report), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "passed", "executed_check_count": len(CHECKS),
                      "output": str(args.output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
