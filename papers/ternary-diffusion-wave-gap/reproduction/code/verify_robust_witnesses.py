"""Exact algebra used in the open-neighborhood corollary.

This verifies the strict witness identities, not the topological argument.
Run from the case directory: python code/verify_robust_witnesses.py
"""
from pathlib import Path
import json
import sympy as sp

L, G, delta = sp.symbols('L G delta', real=True)
J = sp.Matrix([[1, -L, 5*L], [L, 1, 0], [-1, 0, -L]])
half = sp.Rational(1, 2)
z_stat = sp.diag(2*L**2, half, half)
stationary_sign = sp.factor((z_stat-J).det())
assert sp.expand(stationary_sign-(sp.Rational(1, 4)-2*L)) == 0

# L=2G+2 gives an explicit separation margin for every G>1.
large_L_margin = sp.expand(((2*L-1)**2-8*G*L).subs(L, 2*G+2))
assert large_L_margin == 8*G+9

# At a strictly growing witness, a common positive damping shift reduces
# contrast and moves the spectral abscissa to zero by exact scalar shift.
contrast_drop = sp.factor(8*L-(4*L+delta)/(half+delta))
assert sp.factor(contrast_drop-(8*L-1)*delta/(half+delta)) == 0

result = {
    'kind': 'exact_algebraic_reproduction_not_Lean',
    'stationary_strict_sign': str(stationary_sign),
    'L_choice': '2*G+2',
    'stationary_lower_bound_minus_G_wave_bound': str(large_L_margin),
    'strict_contrast_drop': str(contrast_drop),
    'assumptions_for_strict_signs': ['G>1', 'L>=3', 'delta>0'],
    'scope': 'The uniform compactness and neighborhood proof is analytic in Corollary 6.',
    'all_assertions_passed': True,
}
output = Path(__file__).resolve().parents[1]/'results/robust_witnesses.json'
output.write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps({'output':str(output), 'all_assertions_passed':True}))
