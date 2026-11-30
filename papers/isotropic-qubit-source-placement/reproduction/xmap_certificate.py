#!/usr/bin/env python3
"""Exact algebraic certificate for channel_attack.md, equations C12--C17.

Requires SymPy only.  All assertions are exact symbolic identities.
The unit-circle phase is a formal Laurent variable u; conjugation is u -> 1/u.
No trace-preservation relation on p,h,r,t is imposed.  We even keep q and b
independent until the end, using a=q+b, so the identity is slightly stronger
than its physical q+2b=1 specialization.
"""

import json
import time

import sympy as sp


def run():
    started = time.monotonic()
    q, b, p, h, r, t, k, ell, x, y, z, n, w, c = sp.symbols(
        "q b p h r t k ell x y z n w c", real=True
    )
    u = sp.Symbol("u", nonzero=True)
    a = q + b

    # Reconstruct the source and channel from their definitions, not C12.
    ket = sp.Matrix([x, 0, y * u, z])
    bra = sp.Matrix([[x, 0, y / u, z]])
    rho = ket * bra

    def apply_l(block):
        return sp.Matrix(
            [
                [p * block[0, 0] + r * block[1, 1],
                 k * block[0, 1] + ell * block[1, 0]],
                [k * block[1, 0] + ell * block[0, 1],
                 h * block[0, 0] + t * block[1, 1]],
            ]
        )

    one_sided = sp.zeros(4)
    for i in range(2):
        for j in range(2):
            one_sided[2 * i:2 * i + 2, 2 * j:2 * j + 2] = apply_l(
                rho[2 * i:2 * i + 2, 2 * j:2 * j + 2]
            )
    output = q * one_sided + b * sp.kronecker_product(
        sp.eye(2), one_sided[:2, :2] + one_sided[2:, 2:]
    )
    shifted = sp.Matrix(
        4, 4,
        lambda i, j: output[2 * (i // 2) + j % 2,
                            2 * (j // 2) + i % 2]
    ) + n * sp.eye(4)

    print("Constructed map and partial transpose; expanding exact determinant.", flush=True)
    determinant_xyz = sp.Poly(sp.expand(shifted.det(method="domain-ge")), x, y, z)
    assert all(all(exponent % 2 == 0 for exponent in powers)
               for powers, _ in determinant_xyz.terms()), "Odd source powers survived"
    determinant = sp.expand(sum(
        coefficient * (1 - c - w) ** (powers[0] // 2)
        * w ** (powers[1] // 2) * c ** (powers[2] // 2)
        for powers, coefficient in determinant_xyz.terms()
    ))
    polynomial = sp.Poly(determinant, w)
    assert polynomial.degree() == 2, "Unexpected degree in w"

    modulus_a = a * a * k * k + b * b * ell * ell + a * b * k * ell * (u * u + u ** -2)
    modulus_b = b * b * k * k + a * a * ell * ell + a * b * k * ell * (u * u + u ** -2)
    coefficient = c * c * (q * q * h * r - modulus_a) * (q * q * p * t - modulus_b)
    assert sp.cancel(polynomial.coeff_monomial(w ** 2) - coefficient) == 0
    print("Verified degree two and the phase-dependent factorization.", flush=True)

    d00 = a * p * (1 - c) + b * r * c
    d01 = a * h * (1 - c) + b * t * c
    d10 = b * p * (1 - c) + a * r * c
    d11 = b * h * (1 - c) + a * t * c
    endpoint_zero = (
        ((n + d00) * (n + d11) - q * q * ell * ell * c * (1 - c))
        * ((n + d01) * (n + d10) - q * q * k * k * c * (1 - c))
    )
    assert sp.cancel(polynomial.eval(0) - endpoint_zero) == 0

    pc = p * (1 - c) + r * c
    qc = h * (1 - c) + t * c
    trace = pc + qc
    lc_det = pc * qc - c * (1 - c) * (k * k + ell * ell + k * ell * (u * u + u ** -2))
    endpoint_product = (
        (n * n + a * n * trace + a * a * lc_det)
        * (n * n + b * n * trace + b * b * lc_det)
    )
    assert sp.cancel(polynomial.eval(1 - c) - endpoint_product) == 0
    interpolation = (
        (1 - c - w) * endpoint_zero + w * endpoint_product
        - (1 - c) * coefficient * w * (1 - c - w)
    )
    assert sp.cancel((1 - c) * polynomial.as_expr() - interpolation) == 0
    print("Verified both endpoints and full interpolation identity.", flush=True)

    # Check the AM--GM decomposition used at the threshold without radicals:
    # the cross coefficient contains exactly a^2 hr+b^2 pt, and sqrt(hprt)=PH.
    diagonal_product = sp.expand(d01 * d10)
    decomposition = (
        a * b * h * p * (1 - c) ** 2 + a * b * r * t * c ** 2
        + (a * a * h * r + b * b * p * t) * c * (1 - c)
    )
    assert sp.expand(diagonal_product - decomposition) == 0

    result = {
        "status": "PASS",
        "sympy_version": sp.__version__,
        "checks": [
            "source determinant has only even powers of x,y,z",
            "degree in w is exactly two as a symbolic polynomial",
            "C13 leading coefficient including arbitrary complex phase",
            "C15 aligned endpoint",
            "C16 product endpoint",
            "C17 complete interpolation",
            "C23 diagonal-product decomposition",
        ],
        "elapsed_seconds": round(time.monotonic() - started, 3),
    }
    print(json.dumps(result, indent=2), flush=True)
    return result


if __name__ == "__main__":
    from pathlib import Path
    result = run()
    print(json.dumps(result, indent=2))
