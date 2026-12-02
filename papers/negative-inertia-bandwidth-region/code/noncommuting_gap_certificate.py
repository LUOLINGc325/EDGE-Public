"""Exact supporting checks for manuscript/paper.en.md, Sections 4-5.

The universal claims are proved analytically in the notes. This script checks
algebraic construction identities and representative combinatorial bookkeeping.
"""

from math import gcd

import sympy as sp


def main() -> None:
    lam, r = sp.symbols("lam r", positive=True)
    a2 = (r - lam) * (r - 1) / (lam - 1)
    c2 = (lam**2 - r) * (r - lam) / (lam - 1)
    identities = {
        "block_trace": lam + lam**2 + a2 + c2 - (1 + lam) * r,
        "block_determinant": lam**3 + lam**2 * a2 + lam * c2 - lam * r**2,
        "endpoint_rank_one_norm": a2 + c2 / lam - (r**2 / lam - lam),
    }
    simplified = {key: sp.factor(value) for key, value in identities.items()}
    assert all(value == 0 for value in simplified.values())
    print("PASS general symbolic construction identities:", simplified)

    dmat = sp.diag(1, 1, 4, 8)
    uvec = sp.Matrix([sp.sqrt(sp.Rational(28, 3)), 0,
                      sp.sqrt(sp.Rational(32, 3)), 0])
    kmat = 4 * dmat + uvec * uvec.T
    vvec = dmat**sp.Rational(-1, 2) * uvec
    gmat = 4 * sp.eye(4) + vvec * vvec.T
    assert kmat.eigenvals() == {sp.Integer(4): 1, sp.Integer(8): 1,
                               sp.Integer(32): 2}
    assert gmat.eigenvals() == {sp.Integer(16): 1, sp.Integer(4): 3}
    print("PASS concrete exact spectra:", kmat.eigenvals(), gmat.eigenvals())

    x = sp.symbols("x")
    determinant_quotient = sp.cancel((kmat - x * sp.eye(4)).det()
                                     / (dmat - x * sp.eye(4)).det())
    assert sp.factor(determinant_quotient - (32 - x)**2 / (1 - x)**2) == 0
    print("PASS exact determinant quotient:", sp.factor(determinant_quotient))

    poles = [1, 1, 4, 8]
    zeros = [4, 8, 32, 32]
    probes = [sp.Rational(1, 2), 2, 6, 16, 64]
    counts = [sum(1 for pole in poles if pole < probe)
              - sum(1 for zero in zeros if zero < probe)
              for probe in probes]
    assert counts == [0, 2, 2, 2, 0]
    print("PASS exact inertia-count differences:", counts)

    checked = 0
    for dimension in range(1, 31):
        for threshold in range(1, dimension + 1):
            cuts = [sp.Rational(j * dimension, threshold)
                    for j in range(1, threshold)]
            fragments = dimension + sum(1 for cut in cuts if cut.q != 1)
            expected = dimension + threshold - gcd(dimension, threshold)
            assert fragments == expected
            checked += 1
    print(f"PASS exact isotropic wrap counts for {checked} (d,k) pairs, d <= 30")


if __name__ == "__main__":
    main()
