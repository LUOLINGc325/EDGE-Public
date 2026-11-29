"""Finite transcription checks for the weak-measurement upper theorem.

These are floating-point diagnostics, not a proof of the theorem or a diamond
norm optimizer. All randomized inputs are reproducible from the fixed seed.
"""

import json
from pathlib import Path

import numpy as np
from numpy.polynomial.hermite import hermgauss


def signs(n):
    return np.asarray([[1 if (k >> j) & 1 else -1 for j in range(n)]
                       for k in range(2**n)], dtype=float)


def multiplier(A, T):
    zz = signs(len(T))
    diff = zz[:, None, :] - zz[None, :, :]
    summ = zz[:, None, :] + zz[None, :, :]
    return np.exp(-0.5 * np.einsum('uvi,ij,uvj->uv', diff, A, diff)
                  + 1j * np.einsum('uvi,ij,uvj->uv', summ, T, diff))


def coherent_multiplier(A, T):
    G = A + 1j * (T-T.T)
    ev, Q = np.linalg.eigh(G)
    V = np.diag(np.sqrt(ev)) @ Q.conj().T
    zz = signs(len(T))
    alpha = -1j * (V @ zz.T).T
    h = np.einsum('ui,ij,uj->u', zz, T, zz)
    norms = np.sum(np.abs(alpha)**2, axis=1)
    inner = alpha.conj() @ alpha.T
    # The [z,z'] coefficient contains <alpha_z'|alpha_z>.
    return np.exp(-0.5 * norms[:, None] - 0.5 * norms[None, :]
                  + inner.T + 1j * (h[:, None] - h[None, :]))


def trace_norm_hermitian(A):
    return float(np.abs(np.linalg.eigvalsh((A+A.conj().T)/2)).sum())


def main():
    rng = np.random.default_rng(729114)
    records = []
    max_kernel_error = 0.0
    max_identity_error = 0.0
    min_slack = float('inf')
    state_checks = 0

    for case in range(80):
        n = 2 + case % 5
        T = np.triu(rng.uniform(-0.018, 0.018, size=(n, n)), 1)
        mask = np.ones((n, n), dtype=bool)
        cut = n//2
        mask[:cut, cut:] = False
        T0 = T * mask
        # Include genuinely colored positive covariances in half the cases.
        A = 1.1 * np.eye(n)
        if case % 2:
            h = rng.uniform(-0.015, 0.015, n-1)
            for i in range(n):
                for j in range(i+1, n):
                    A[i, j] = A[j, i] = h[j-i-1]
        A0 = A.copy()
        A0[:cut, cut:] = 0
        A0[cut:, :cut] = 0
        lam = min(np.linalg.eigvalsh(A).min(), np.linalg.eigvalsh(A0).min())
        S = max(np.linalg.norm(T, 2), np.linalg.norm(T0, 2))
        assert lam > 2*S
        a = lam/2
        r = lam/2 - 2*S*S/lam
        R = A-a*np.eye(n)-T.T@T/a
        R0 = A0-a*np.eye(n)-T0.T@T0/a
        assert np.linalg.eigvalsh(R).min() >= r-1e-12
        assert np.linalg.eigvalsh(R0).min() >= r-1e-12

        F, F0 = multiplier(A, T), multiplier(A0, T0)
        coh = coherent_multiplier(A, T)
        kernel_error = float(np.max(np.abs(F-coh)))
        max_kernel_error = max(max_kernel_error, kernel_error)
        assert kernel_error < 2e-13
        assert np.linalg.eigvalsh(F).min() > -1e-12

        zz = signs(n)
        diff = zz[:, None, :] - zz[None, :, :]
        summ = zz[:, None, :] + zz[None, :, :]
        weak = np.exp(-0.5*a*np.sum(diff*diff, axis=2)
                      -0.5/a*np.einsum('uvi,ij,uvj->uv', diff, T.T@T, diff)
                      -0.5*np.einsum('uvi,ij,uvj->uv', diff, R, diff)
                      +1j*np.einsum('uvi,ij,uvj->uv', summ, T, diff))
        identity_error = float(np.max(np.abs(F-weak)))
        max_identity_error = max(max_identity_error, identity_error)
        assert identity_error < 2e-13

        C = T-T0
        kappa2 = float(np.max(np.sum((zz@C)**2, axis=1)))
        frob2 = float(np.sum(C*C))
        assert kappa2 >= frob2-1e-15
        upper2 = 4*kappa2/r + frob2/(a*r) + np.sum((R-R0)**2)/(2*r*r)
        upper = min(2.0, float(np.sqrt(upper2)))
        largest_state_distance = 0.0
        for _ in range(5):
            dim = 2**n
            vec = rng.normal(size=2*dim)+1j*rng.normal(size=2*dim)
            vec /= np.linalg.norm(vec)
            rho = np.outer(vec, vec.conj())
            # An ancillary two-level system is retained.
            out_diff = np.kron(F-F0, np.ones((2, 2))) * rho
            distance = trace_norm_hermitian(out_diff)
            assert distance <= upper+1e-12
            min_slack = min(min_slack, upper-distance)
            largest_state_distance = max(largest_state_distance, distance)
            state_checks += 1
        records.append({'case': case, 'qubits': n, 'colored_noise': bool(case%2),
                        'kernel_error': kernel_error, 'identity_error': identity_error,
                        'upper_bound': upper, 'largest_tested_state_distance': largest_state_distance})

    # Direct Gauss--Hermite integration of the original Kraus density. The
    # Gaussian characteristic function is not substituted for this integral.
    A = 1.1*np.eye(2)
    T = np.array([[0.0, 0.11], [0.0, 0.0]])
    a = 0.55
    R = A-a*np.eye(2)-T.T@T/a
    zlist = signs(2)
    nodes, weights = hermgauss(40)
    xgrid = np.asarray([[x/np.sqrt(2*a), y/np.sqrt(2*a)] for x in nodes for y in nodes])
    wgrid = np.asarray([x*y/np.pi for x in weights for y in weights])
    integrated = np.zeros((4, 4), dtype=complex)
    for u, z in enumerate(zlist):
        for w, zp in enumerate(zlist):
            d, s = z-zp, z+zp
            kraus_factor = np.exp(2*a*xgrid@s-a*np.sum(z*z+zp*zp))
            phase = np.exp(2j*xgrid@(T@d))
            integrated[u, w] = np.sum(wgrid*kraus_factor*phase)*np.exp(-d@R@d/2)
    quadrature_error = float(np.max(np.abs(integrated-multiplier(A, T))))
    assert quadrature_error < 1e-12

    result = {
        'kind': 'finite_transcription_diagnostic_not_formal_verification',
        'seed': 729114,
        'matrix_cases': len(records),
        'random_input_reference_state_checks': state_checks,
        'direct_quadrature_coefficients': 16,
        'maximum_coherent_vs_chronological_kernel_error': max_kernel_error,
        'maximum_weak_measurement_identity_error': max_identity_error,
        'direct_kraus_quadrature_error': quadrature_error,
        'minimum_tested_upper_bound_slack': min_slack,
        'failures': 0,
        'records': records,
    }
    p = Path(__file__).with_name('UPPER_DIAGNOSTICS.json')
    p.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'records'}, indent=2))


if __name__ == '__main__':
    main()
