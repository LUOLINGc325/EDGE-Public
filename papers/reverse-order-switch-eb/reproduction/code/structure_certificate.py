#!/usr/bin/env python3
"""Independent exact finite certificates for the structural continuation.

This is not a machine proof of the general theorem. It certifies the displayed
rational examples, the n=3 PPT boundary and one uniform-tail matrix inequality.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path

import sympy as S

I2 = S.eye(2)
I4 = S.eye(4)
sx = S.Matrix([[0, 1], [1, 0]])
sy = S.Matrix([[0, -S.I], [S.I, 0]])
sz = S.diag(1, -1)
paulis = [sx, sy, sz]
F = S.Matrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]])


def simp(m):
    return m.applyfunc(S.simplify)


def tensor(a, b):
    return S.kronecker_product(a, b)


def choi_from_liouville(m):
    out = S.zeros(4)
    for a, i, b, j in itertools.product(range(2), repeat=4):
        out[2*a+i, 2*b+j] = m[2*a+b, 2*i+j] / 2
    return simp(out)


def choi_from_reverse_transfer(m):
    out = S.zeros(4)
    for a, i, b, j in itertools.product(range(2), repeat=4):
        out[2*a+i, 2*b+j] = m[2*a+j, 2*i+b] / 2
    return simp(out)


def partial_transpose(m):
    out = S.zeros(4)
    for a, i, b, j in itertools.product(range(2), repeat=4):
        out[2*a+i, 2*b+j] = m[2*a+j, 2*b+i]
    return simp(out)


def principal_minors(m):
    return [S.simplify(m.extract(ids, ids).det())
            for r in range(1, m.rows+1)
            for ids in itertools.combinations(range(m.rows), r)]


def linear_kernel_dim(kraus_span, sign):
    blocks = [tensor(k, I2) - sign*tensor(I2, k) for k in kraus_span]
    return 4 - S.Matrix.vstack(*blocks).rank()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=Path(__file__).resolve().parents[1]/'results'/'structure_certificate.json')
    args = parser.parse_args()
    checks = []

    def record(name, ok, **evidence):
        checks.append({'name': name, 'passed': bool(ok), **evidence})
        if not ok:
            raise AssertionError(name)

    # Same Choi spectrum and ordinary mixing singular values; distinct lifetime.
    W = (3*I2 + 4*S.I*sz)/5
    span = [p*W for p in paulis]
    A = simp(sum((tensor(k, k.H)/3 for k in span), S.zeros(4)))
    L = simp(sum((tensor(k, S.conjugate(k))/3 for k in span), S.zeros(4)))
    J = choi_from_liouville(L)
    record('input_dressing_unitary', simp(W.H*W) == I2)
    record('same_singular_choi_spectrum', J.eigenvals() == {S.Rational(0): 1, S.Rational(1, 3): 3}, eigenvalues={str(k): v for k, v in J.eigenvals().items()})
    record('both_linear_kernels_trivial', linear_kernel_dim(span, 1) == 0 and linear_kernel_dim(span, -1) == 0,
           plus_dim=linear_kernel_dim(span, 1), minus_dim=linear_kernel_dim(span, -1))
    record('exact_transfer_expression', simp(A - (2*F-tensor(W, W.H))/3) == S.zeros(4))
    z = S.symbols('z')
    expected_poly = (z-S.Rational(1, 3))**2*(z*z-S.Rational(14, 75)*z-S.Rational(1, 3))
    record('exact_transfer_characteristic_polynomial', S.expand(A.charpoly(z).as_expr()-expected_poly) == 0,
           characteristic_polynomial=str(S.factor(expected_poly)))
    record('transfer_operator_norm_one', set((A.H*A).eigenvals()) == {S.Rational(1), S.Rational(1, 9)},
           squared_singular_values={str(k): v for k, v in (A.H*A).eigenvals().items()})
    a4_frobenius_squared = simp((A**4).H*(A**4)).trace()
    record('simple_scalar_uniform_tail_certificate', a4_frobenius_squared == S.Rational(29623151692, 533935546875) and a4_frobenius_squared < S.Rational(59, 250)**2,
           A4_frobenius_norm_squared=str(a4_frobenius_squared), strict_frobenius_upper='59/250',
           resulting_branch_PPT_lower_bound='13/9000 for every n>=4')
    tail = simp(S.Rational(23, 100)**2*I4 - (A**4).H*(A**4))
    tmins = principal_minors(tail)
    record('uniform_tail_norm_A4_at_most_23_over_100', all(v > 0 for v in tmins),
           all_principal_minors=[str(v) for v in tmins])
    record('tail_margin_exact', S.Rational(1, 2)*(S.Rational(1, 4)-S.Rational(23, 100)-S.Rational(1, 90)) == S.Rational(1, 225),
           branch_PPT_lower_bound='1/225 for every n>=4')
    record('reset_frobenius_tail_bound', S.Rational(3, 4*81*81) < S.Rational(1, 90**2),
           inequality='sqrt(3)/(2*81) < 1/90')
    for n in (2, 3):
        cn = choi_from_liouville(L**n)
        rn = choi_from_reverse_transfer(A**n)
        for sign in (1, -1):
            branch = simp((cn+sign*rn)/2)
            ppt = partial_transpose(branch)
            record(f'n{n}_branch{sign}_hermitian', ppt == ppt.H)
            if n == 3:
                mins = principal_minors(ppt)
                record(f'n3_branch{sign}_positive_partial_transpose', all(v >= 0 for v in mins),
                       all_principal_minors=[str(v) for v in mins])
            elif sign == -1:
                val = -S.Rational(7, 225)
                record('n2_minus_has_negative_exact_eigenvalue', (ppt-val*I4).det() == 0,
                       negative_eigenvalue=str(val), eigenvector=[str(v) for v in (ppt-val*I4).nullspace()[0]])

    # Original rank-three Pauli persistent channel: one scalar kernel, same spectra.
    record('persistent_pauli_intertwiner_dimensions', linear_kernel_dim(paulis, 1) == 0 and linear_kernel_dim(paulis, -1) == 1,
           plus_dim=linear_kernel_dim(paulis, 1), minus_dim=linear_kernel_dim(paulis, -1))
    record('persistent_pauli_skew_intertwiner', all(simp(k*sy + sy*k.T) == S.zeros(2) for k in paulis) and sy.T == -sy)

    # Nonunital rational rank-two example.
    a, b, c, d = S.Rational(3, 5), S.Rational(12, 13), S.Rational(5, 13), S.Rational(4, 5)
    k1, k2 = S.diag(a, b), S.Matrix([[0, c], [d, 0]])
    XX = S.diag(c, d)
    sigma = S.diag(c*c, d*d)/(c*c+d*d)
    channel = lambda y: simp(k1*y*k1.H+k2*y*k2.H)
    record('nonunital_example_TP', simp(k1.H*k1+k2.H*k2) == I2)
    record('nonunital_example_not_unital', channel(I2) != I2)
    record('nonunital_example_stationary_state', channel(sigma) == sigma,
           stationary_diagonal=[str(sigma[0, 0]), str(sigma[1, 1])])
    eigs = [1-c*c-d*d, a*b+c*d, a*b-c*d]
    record('nonunital_example_primitive_spectrum', all(abs(e) < 1 for e in eigs), nontrivial_eigenvalues=[str(e) for e in eigs])
    record('nonunital_example_symmetric_intertwiner', all(simp(k*XX-XX*k.T) == S.zeros(2) for k in (k1, k2)) and XX.T == XX)
    record('nonunital_example_intertwiner_dimensions', linear_kernel_dim([k1, k2], 1) == 1 and linear_kernel_dim([k1, k2], -1) == 0,
           plus_dim=linear_kernel_dim([k1, k2], 1), minus_dim=linear_kernel_dim([k1, k2], -1))
    an = tensor(k1, k1.H)+tensor(k2, k2.H)
    ln = tensor(k1, S.conjugate(k1))+tensor(k2, S.conjugate(k2))
    record('nonunital_exact_transfer_similarity', simp(an-tensor(XX,I2)*ln.T*tensor(XX.inv(),I2)) == S.zeros(4))
    for n in (2, 3, 4, 5):
        cn = choi_from_liouville(ln**n)
        rn = choi_from_reverse_transfer(an**n)
        filt = tensor(XX.inv(), I2)
        hn = simp(filt*cn*filt.H)
        rnf = simp(filt*rn*filt.H)
        record(f'nonunital_n{n}_exact_filtered_cross', rnf == simp(hn*F) and simp(hn*F-F*hn) == S.zeros(4))
        anti = simp(hn*(I4-F)/2)
        record(f'nonunital_n{n}_nonzero_antisymmetric_branch', anti.trace() > 0 and simp(F*anti+anti) == S.zeros(4),
               filtered_branch_trace=str(anti.trace()))

    # A dimension-three check of the other reflection sign product.
    # The Werner-Holevo channel is established prior work; its use is illustrative.
    dim = 3
    Id = S.eye(dim)
    Fd = S.zeros(dim*dim)
    for i, j in itertools.product(range(dim), repeat=2):
        Fd[dim*i+j, dim*j+i] = 1
    vi = S.Matrix([1 if i == j else 0 for i, j in itertools.product(range(dim), repeat=2)])
    Phi = vi*vi.T/dim
    g = []
    for i, j in itertools.combinations(range(dim), 2):
        h = S.zeros(dim)
        h[i, j], h[j, i] = 1, -1
        g.append(h)
    Ld = sum((tensor(h, h)/(dim-1) for h in g), S.zeros(dim*dim))
    Ad = sum((tensor(h, h.H)/(dim-1) for h in g), S.zeros(dim*dim))
    record('qutrit_Werner_Holevo_TP_unital', sum((h.H*h/(dim-1) for h in g), S.zeros(dim)) == Id
           and sum((h*h.H/(dim-1) for h in g), S.zeros(dim)) == Id)
    record('qutrit_Werner_Holevo_antisymmetric_gauge', all(h == -h.T for h in g), lambda_sign=-1, eta_sign=1)
    record('qutrit_Werner_Holevo_primitive_spectrum', Ld.eigenvals() == {S.Integer(1): 1, S.Rational(1, 2): 3, S.Rational(-1, 2): 5},
           eigenvalues={str(k): v for k, v in Ld.eigenvals().items()})
    record('qutrit_Werner_Holevo_transfer_formula', Ad == (Fd-dim*Phi)/(dim-1))
    record('qutrit_Werner_Holevo_transfer_peripheral_unique', Ad.eigenvals() == {S.Integer(-1): 1, S.Rational(-1, 2): 3, S.Rational(1, 2): 5},
           eigenvalues={str(k): v for k, v in Ad.eigenvals().items()})
    e = S.symbols('epsilon', real=True)
    Areg = (1-e)*Ad + e*Fd/dim
    record('qutrit_reset_exact_peripheral_eigenvalue', simp(Areg*vi-(-1+S.Rational(4, 3)*e)*vi) == S.zeros(dim*dim, 1),
           exact_eigenvalue='-1+4 epsilon/3', magnitude_derivative_coefficient='4/3')
    dplus = S.Matrix.vstack(*[tensor(h, Id)-tensor(Id, h) for h in g])
    dminus = S.Matrix.vstack(*[tensor(h, Id)+tensor(Id, h) for h in g])
    record('qutrit_Werner_Holevo_two_kernel_dimensions', dim*dim-dplus.rank() == 0 and dim*dim-dminus.rank() == 1,
           plus_dim=dim*dim-dplus.rank(), minus_dim=dim*dim-dminus.rank())

    out = {'kind': 'independent_exact_finite_certificate', 'arithmetic': 'SymPy exact rational/complex algebra',
           'general_theorem_proved_by_this_script': False, 'checks': checks,
           'checks_total': len(checks), 'checks_passed': sum(x['passed'] for x in checks),
           'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           'scope': ['same-spectrum singular rank-three exact lifetime-three example', 'exact general intertwiner/filter identities on one nonunital rational primitive example',
                     'qutrit Werner-Holevo second sign sector and exact reset spectral derivative']}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({'checks_total': out['checks_total'], 'checks_passed': out['checks_passed'], 'output': str(args.output)}))


if __name__ == '__main__':
    main()
