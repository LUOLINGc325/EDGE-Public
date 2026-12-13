"""Full-generator spectral diagnostics for the corona model.

Numerical continuation solves the full symmetric-generator spectral projection
condition directly. Finite checks support, but do not substitute for, the proofs.
Run from any directory with Python, NumPy, SciPy and SymPy installed.
"""
from pathlib import Path
import hashlib
import json
import numpy as np
import sympy as sp
from scipy.optimize import root

HERE = Path(__file__).resolve().parent
BASE = HERE.parent


def laplacian(n, edges):
    out = np.zeros((n, n))
    for i, j, c in edges:
        out[i, i] += c
        out[j, j] += c
        out[i, j] -= c
        out[j, i] -= c
    return out


def spectrum(pi, edges):
    L = laplacian(len(pi), edges)
    S = L / np.sqrt(pi[:, None] * pi[None, :])
    return np.linalg.eigh(S)


def block_basis(pi, modules):
    out = np.zeros((len(pi), len(modules)))
    for i, module in enumerate(modules):
        out[module, i] = np.sqrt(pi[module] / np.sum(pi[module]))
    return out


def solve_spectral_branch(pi, delta, modules, edge_builder, scales0, ts):
    """Tune all but the last positive scale using the actual slow projector."""
    k = len(modules)
    E = block_basis(pi, modules)
    target = delta / np.sqrt(pi)
    chi = np.linalg.norm(target)
    out = []
    for t in ts:
        def unpack(log_scales):
            return np.r_[np.exp(log_scales), scales0[-1]]

        def residual(log_scales):
            _, V = spectrum(pi, edge_builder(unpack(log_scales), t))
            projected = V[:, :k] @ (V[:, :k].T @ target)
            return (E.T @ projected)[:-1] / t

        fit = root(residual, np.log(scales0[:-1]), tol=1e-10)
        scales = unpack(fit.x)
        edges = edge_builder(scales, t)
        ev, V = spectrum(pi, edges)
        P = V[:, :k] @ V[:, :k].T
        leak = np.linalg.norm(P @ target) / chi
        if leak > 1e-10 or np.min(scales) <= 0 or ev[k] <= ev[k - 1]:
            raise AssertionError((t, leak, scales, ev))
        out.append(dict(t=float(t), scales=scales.tolist(),
                        scipy_root_success=bool(fit.success),
                        relative_slow_leakage=float(leak),
                        a=float(ev[k - 1]), b=float(ev[k]),
                        ratio=float(ev[k] / ev[k - 1]),
                        projector_distance=float(np.linalg.norm(P - E @ E.T, 2)),
                        activity=float(2 * sum(c for _, _, c in edges))))
    return out


def rational_algebra():
    R = sp.Rational
    alpha = sp.Matrix([R(1, 10), R(1, 8), R(3, 20)])
    beta = sp.Matrix([R(1, 5), R(1, 8), R(3, 10)])
    d = sp.Matrix([R(1, 50), R(1, 32), R(1, 50)])
    m = alpha + beta
    M, DA = sp.diag(*m), sp.diag(*alpha)
    T = sp.diag(*(beta[i] / m[i] for i in range(3)))
    W = sp.diag(*(alpha[i] * beta[i] / m[i] for i in range(3)))
    h = DA.inv() * d
    L = sp.zeros(3)
    for i, j, weight in [(0, 1, R(2, 7)), (1, 2, R(1, 3)), (0, 2, R(3, 11))]:
        L[i, i] += weight
        L[j, j] += weight
        L[i, j] -= weight
        L[j, i] -= weight
    t = sp.Symbol('t')
    nu = sp.Matrix(sp.symbols('nu0:3', positive=True))
    DN = sp.diag(*nu)
    pair_c = W * nu
    LF = sp.zeros(6)
    for i in range(3):
        LF[i, i] += pair_c[i]
        LF[i + 3, i + 3] += pair_c[i]
        LF[i, i + 3] -= pair_c[i]
        LF[i + 3, i] -= pair_c[i]
    LF[:3, :3] += t * L
    PI = sp.diag(*list(alpha), *list(beta))
    change = sp.eye(3).row_join(T).col_join(sp.eye(3).row_join(-DA * M.inv()))
    A00, A01 = M.inv() * L, M.inv() * L * T
    A10, A11 = DA.inv() * L, DA.inv() * L * T
    expected = (t * A00).row_join(t * A01).col_join(
        (t * A10).row_join(DN + t * A11))
    exact_block_identity = all(sp.simplify(x) == 0 for x in
                               change.inv() * PI.inv() * LF * change - expected)
    nu0 = h
    Y0 = -sp.diag(*nu0).inv() * A10
    w = sp.Matrix([1 / x for x in h])
    q = M.inv() * L * w
    nudot = sp.Matrix([(q[i] - q[2]) / w[i] for i in range(3)])
    Ydot = -sp.diag(*nu0).inv() * (sp.diag(*nudot) * Y0 + A11 * Y0 - Y0 * A00)
    exact_derivative_cancellation = all(sp.simplify(x) == 0 for x in Ydot.T * d)
    exact_initial_cancellation = Y0.T * d == sp.zeros(3, 1)
    grounded_det = sp.factor((L[:2, :2] * sp.diag(*w[:2])).det())
    private_nu = sp.Matrix([R(1, 3), R(2, 5), R(3, 7)])
    ratios = sp.Matrix([h[i] / private_nu[i] for i in range(3)])
    z = (m.T * ratios)[0]
    cc = W * private_nu
    u = sp.Matrix([z] * 3 + [z - d[i] / cc[i] for i in range(3)])
    g = sp.Matrix([d[i] / alpha[i] for i in range(3)] +
                  [-d[i] / beta[i] for i in range(3)])
    substitutions = dict(zip(nu, private_nu)) | {t: R(1, 13)}
    poisson_residual = PI.inv() * LF.subs(substitutions) * u - g
    variance = sum(m[i] * (ratios[i] - z) ** 2 for i in range(3))
    fluctuation = sum(alpha[i] * m[i] / beta[i] * ratios[i] ** 2 for i in range(3))
    exact_poisson = poisson_residual == sp.zeros(6, 1)
    exact_norm = sp.simplify((u.T * PI * u)[0] - variance - fluctuation) == 0
    assert all([exact_block_identity, exact_derivative_cancellation,
                exact_initial_cancellation, exact_poisson, exact_norm, grounded_det > 0])
    return dict(exact_block_identity=exact_block_identity,
                exact_initial_cancellation=exact_initial_cancellation,
                exact_derivative_cancellation=exact_derivative_cancellation,
                exact_poisson_equation=exact_poisson,
                exact_poisson_norm_decomposition=exact_norm,
                grounded_jacobian_determinant=str(grounded_det),
                predicted_scale_derivative=[float(v) for v in nudot])


def corona_checks():
    alpha = np.array([.1, .125, .15])
    beta = np.array([.2, .125, .3])
    d = np.array([.02, 1 / 32, .02])
    pi, delta = np.r_[alpha, beta], np.r_[d, -d]
    m, h = alpha + beta, d / alpha
    gamma = 2 * alpha * beta / m
    Gh = gamma @ h
    core = [(0, 1, 2 / 7), (1, 2, 1 / 3), (0, 2, 3 / 11)]
    modules = [[i, i + 3] for i in range(3)]
    def edges(scales, t):
        return [(i, i + 3, gamma[i] * scales[i] / 2) for i in range(3)] + [
            (i, j, t * c) for i, j, c in core]
    rows = solve_spectral_branch(pi, delta, modules, edges, h,
                                [1e-4, 1e-5, 1e-6])
    cap = np.minimum(alpha, beta)
    Acrit = Gh * min(2 * cap / (gamma * h))
    A0, beta_b = .5 * Acrit, 2.
    K = 25 / (2 * min(pi))
    chi = np.linalg.norm(delta / np.sqrt(pi))
    threshold = K * max(1., chi * np.sqrt(max(pi)) / min(d))
    for row in rows:
        factor = A0 / row['activity']
        e = edges(np.array(row['scales']), row['t'])
        cs = np.array([c * factor for _, _, c in e])
        caps = np.array([min(pi[i], pi[j]) for i, j, _ in e])
        row['activity_normalized_fast_rate'] = factor * row['b']
        row['limiting_fast_rate'] = A0 * min(h) / Gh
        row['max_edge_cap_utilization'] = float(max(cs / caps))
        row['barrier_span'] = float(np.log(max(cs) / min(cs)) / beta_b)
        row['scale_derivative_quotient'] = ((np.array(row['scales']) - h) / row['t']).tolist()
        row['partition_bound_holds'] = bool(row['projector_distance'] <= K / row['ratio'])
        if row['ratio'] > threshold:
            upper = A0 / Gh * (min(h) / (1 - K / row['ratio']) +
                              2 * K * chi / (row['ratio'] * np.sqrt(min(m))))
            row['finite_ratio_upper_bound'] = float(upper)
            row['finite_ratio_upper_bound_holds'] = bool(factor * row['b'] <= upper)
        assert row['partition_bound_holds'] and row['max_edge_cap_utilization'] < 1
    slopes = [(rows[j + 1]['barrier_span'] - rows[j]['barrier_span']) /
              np.log(rows[j + 1]['ratio'] / rows[j]['ratio']) for j in range(2)]
    return dict(activity=A0, physical_activity_threshold=Acrit,
                finite_ratio_threshold=threshold, beta_b=beta_b,
                observed_barrier_span_slopes=slopes,
                expected_asymptotic_slope=1 / beta_b, rows=rows)


def rooted_module_checks():
    pi = np.array([4, 3, 5, 2, 4, 6, 1, 3, 2], dtype=float) / 30
    delta = np.array([.02, -.02, .025, -.01, -.015, .03, -.004, -.011, -.015])
    modules = [[0, 1], [2, 3, 4], [5, 6, 7, 8]]
    roots = [0, 2, 5]
    internal = [[(0, 1, .2)], [(2, 3, .1), (3, 4, .3)],
                [(5, 6, .12), (6, 7, .2), (7, 8, .15), (8, 5, .4), (6, 8, .17)]]
    core = [(0, 2, .3), (2, 5, .5), (0, 5, .2)]
    potentials, v = [], []
    for module, edgelist in zip(modules, internal):
        mapping = {vertex: i for i, vertex in enumerate(module)}
        Li = laplacian(len(module), [(mapping[i], mapping[j], c) for i, j, c in edgelist])
        weights = pi[module]
        system = np.block([[Li, weights[:, None]], [weights[None, :], np.zeros((1, 1))]])
        u = np.linalg.solve(system, np.r_[delta[module], 0])[:-1]
        assert u[0] > 0 and np.argmax(u) == 0 and abs(weights @ u) < 1e-14
        potentials.append(u.tolist())
        v.append(u[0])
    def edges(scales, t):
        return [(i, j, c * scales[m]) for m, group in enumerate(internal) for i, j, c in group] + [
            (i, j, c * t) for i, j, c in core]
    rows = solve_spectral_branch(pi, delta, modules, edges, np.array(v), [1e-5, 1e-6])
    return dict(module_sizes=[2, 3, 4], internal_poisson_potentials=potentials,
                positive_port_potentials=v, rows=rows)


def gibbs_checks():
    R = sp.Rational
    theta = [R(1, 10), R(1, 5), R(3, 10)]
    tau = 1 / (2 * sum(1 / (1 + x * x) for x in theta))
    alpha = [tau * (1 + x) / (1 + x * x) for x in theta]
    beta = [tau * (1 - x) / (1 + x * x) for x in theta]
    pi = alpha + beta
    assert sum(pi) == 1 and sum(x * x for x in pi) == tau and len(set(pi)) == 6
    assert all(alpha[i] ** 2 / tau - alpha[i] == beta[i] - beta[i] ** 2 / tau > 0 for i in range(3))
    pairs = [[(1 + x) / (1 + x * x), (1 - x) / (1 + x * x)] for x in [R(1, 10), R(1, 4)]]
    u, v = R(2, 5), R(3, 5)
    x = (1 + sp.sqrt(1 + 4 * (u * (1 - u) + v * (1 - v)))) / 2
    odd_modules = pairs + [[x, u, v]]
    for module in odd_modules:
        assert sp.simplify(sum(a * a for a in module) - sum(module)) == 0
    odd_values = sum(odd_modules, [])
    assert len(set(odd_values)) == 7
    return dict(even_rational_gibbs_identity=True, even_distinct_masses=True,
                odd_seven_state_block_gibbs_identity=True, odd_distinct_masses=True)


def main():
    files = ['paper.md']
    result = dict(status='PASS_FINITE_DIAGNOSTICS_ONLY',
                  method='Exact rational identities plus full-generator spectral-projector continuation.',
                  source_sha256={p: hashlib.sha256((BASE / p).read_bytes()).hexdigest() for p in files},
                  rational_algebra=rational_algebra(), corona=corona_checks(),
                  general_rooted_modules=rooted_module_checks(), gibbs=gibbs_checks(),
                  limits='Finite diagnostics do not establish the universal analytic, all-rate, physical impossibility, or novelty claims.')
    destination = HERE / 'independent_corona_checks.json'
    destination.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(dict(status=result['status'], destination=str(destination),
                         corona_max_relative_leakage=max(x['relative_slow_leakage'] for x in result['corona']['rows']),
                         module_max_relative_leakage=max(x['relative_slow_leakage'] for x in result['general_rooted_modules']['rows']),
                         barrier_span_slopes=result['corona']['observed_barrier_span_slopes']), indent=2))


if __name__ == '__main__':
    main()
