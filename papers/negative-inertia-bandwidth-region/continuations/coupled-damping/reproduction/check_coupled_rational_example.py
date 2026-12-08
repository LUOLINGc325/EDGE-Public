"""Exact rational certificate for the coupled-damping counterexample.

This checks a finite mathematical witness; it is not a Lean proof or a global
numerical substitute for the arguments in research/coupled_damping.md.
"""
import json
import sympy as s

K = s.diag(s.Rational(1, 16), s.Integer(16))
D = s.diag(s.Rational(1, 4), s.Integer(4))
Z = s.Matrix([[16, 4], [4, 1]]) / 17  # zz^T
W = s.eye(2) - Z                    # ww^T
assert Z * Z == Z and W * W == W and Z * W == s.zeros(2)
assert s.trace(Z) == 1 and s.trace(W) == 1
assert D * D == K
assert s.trace(Z * K) == 1
assert s.trace(Z * D) == s.Rational(8, 17)
assert K.det() > 0 and K[0, 0] > 0

omega = s.Rational(7, 5)
t = s.Integer(1000)
C = D + t * W
assert C[0, 0] > 0 and C.det() > 0
assert C - D == t * W
assert (C - D).det() == 0 and s.trace(C - D) > 0
assert K * C != C * K
Q = K - omega**2 * s.eye(2) - s.I * omega * C
assert Q.det() != 0
response = s.factor(4 + 3 * omega**2 * s.trace(Z * Q.inv()))
real_response = s.factor(s.re(response))
assert real_response == -s.Rational(9304148944852991, 78782431469677009)
assert real_response < 0

Q0 = K - omega**2 * s.eye(2) - s.I * omega * D
baseline = s.factor(s.re(4 + 3 * omega**2 * s.trace(Z * Q0.inv())))
assert baseline == s.Rational(102135072481, 85063842481)
assert baseline > 1

# Projection-cost equality at kappa=256.
kappa = s.Rational(256)
effective = s.Rational(8, 17)
g = 2 * kappa**s.Rational(1, 4) / (s.sqrt(kappa) + 1)
assert s.simplify(g - effective) == 0
assert s.simplify((1/effective+s.sqrt(1/effective**2-1))**4-kappa) == 0

print(json.dumps({
    "status": "PASS",
    "method": "exact SymPy rational arithmetic",
    "stiffness_condition_number": str(kappa),
    "matrix_floor": "C >= sqrt(K)",
    "projected_relative_damping": str(effective),
    "endpoint": "4",
    "finite_coupling_damper": str(t),
    "frequency": str(omega),
    "baseline_real_response": str(baseline),
    "coupled_real_response": str(real_response),
    "negative_response_witness_verified": True,
    "projection_contrast_equality_verified": True,
    "lean_verification": False,
    "global_mathematical_audit": False
}, indent=2))
