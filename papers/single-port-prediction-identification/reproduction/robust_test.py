"""Small finite checks for the three-state stability argument. Run with Python and NumPy.

The simulated acquisition charges only the chosen settings. Separate diagnostic
computations inspect the true matrix and enumerate tiny full grids. In particular,
a perturbed true block stands in for a reference fit. This is a check of the
identities, sampling and error accounting, not a feasible-set solver or a proof.
"""
from itertools import product
from collections import Counter
import json
import numpy as np

SEED = 362150
NOISE = 1.e-12
TOL = 1.e-12
rng = np.random.default_rng(SEED)
stats = Counter()
maxima = Counter()


def peak(key, value):
    maxima[key] = max(maxima[key], float(value))


def sup(x):
    return np.max(np.abs(x), initial=0.)


def rebase(S, e):
    D = np.diag(np.sqrt(1 - abs(e)**2))
    return -np.diag(e.conj()) + D @ S @ np.linalg.solve(np.eye(len(e)) - e[:, None]*S, D)


def operations(S, Z):
    """Each row in Z includes a dummy zero load for the root."""
    W = np.linalg.solve(np.eye(len(S)) - Z[:, :, None]*S, np.eye(len(S))[:, 0, None])[..., 0]
    V = W @ S.T
    return W, V, V[:, 0]


def squared(W):
    i, j = np.triu_indices(W.shape[1])
    return W[:, i]*W[:, j]


def select(F):
    """Local row-volume maximization. Check its norming certificate directly."""
    # Column scaling and orthogonalization preserve the space of sampled functions.
    U, s, _ = np.linalg.svd(F/np.max(abs(F), axis=0), full_matrices=False)
    assert s[-1] > 1.e-11*s[0]
    G = U.copy()
    rows = []
    for _ in range(U.shape[1]):
        k = np.argmax(np.linalg.norm(G, axis=1))
        rows.append(int(k))
        v = G[k]/np.linalg.norm(G[k])
        G -= np.outer(G @ v.conj(), v)
    for _ in range(1000):
        C = np.linalg.solve(U[rows].T, U.T).T
        i, j = np.unravel_index(np.argmax(abs(C)), C.shape)
        if abs(C[i, j]) <= 1+1.e-10:
            break
        rows[j] = int(i)
        stats["volume_exchanges"] += 1
    else:
        raise AssertionError("Volume exchange did not converge")
    assert sup(C) <= 1+1.e-9
    assert sup(C @ F[rows] - F) <= 1.e-10*max(1., sup(F))
    peak("max_interpolation_coefficient", sup(C))
    return rows, C


def reference(S, Z):
    """Construct a small weighted perturbation for an algebraic stress test."""
    _, v, _ = operations(S, Z)
    alpha = np.max(abs(v), axis=0)
    alpha[0] = 1.
    assert min(alpha) > 1.e-9
    d = S.shape[0]
    H = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
    H += H.T.copy()
    scale = min(alpha)/alpha
    E = 2.e-4*np.outer(scale, scale)*H/np.linalg.norm(H, 2)
    A = S + E
    assert np.linalg.norm(A, 2) < 1
    return A


def check_reset(A, S, Z, charge):
    """Check the Jacobian, exact second-order remainder and selected-row bound."""
    W, V, fa = operations(A, Z)
    _, _, fs = operations(S, Z)
    D = S - A
    # All transposes in this identity are bilinear, even for complex examples.
    DW = W @ D.T
    jac = np.sum(W*DW, axis=1)
    tail = np.linalg.solve(np.eye(len(S)) - Z[:, :, None]*S, (Z*DW)[..., None])[..., 0]
    rem = np.sum(DW*tail, axis=1)
    error = sup(fs-fa-jac-rem)
    assert error <= TOL
    peak("resolvent_identity_error", error)
    alpha = np.max(abs(V), axis=0)
    alpha[0] = 1.
    lam = min(alpha)
    delta = sup(D*np.outer(alpha, alpha))
    radius = sup(Z)
    bound = len(A)**3*radius/(1-radius)*delta**2/lam**2
    assert sup(rem) <= bound + TOL
    peak("remainder_to_analytic_bound", sup(rem)/bound)
    peak("weighted_discrepancy_over_grid_error", delta/sup(fs-fa))
    rows, C = select(squared(W))
    for k in rows:
        charge(k)
    assert sup(jac-C @ jac[rows]) <= TOL
    norm = np.max(np.sum(abs(C), axis=1))
    assert sup(fs-fa) <= norm*sup((fs-fa)[rows]) + (norm+1)*sup(rem) + TOL
    stats["jacobian_resets"] += 1
    stats["reset_grid_values_checked"] += len(Z)


def instance(kind, m):
    n = m+1
    if kind == "chain":
        S = np.diag(.46*np.ones(m, complex), 1)
        S += S.T.copy()
        S[-1, -1] = .07j
    else:
        S = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n))
        S += S.T.copy()
        if kind == "isolated":
            S[-1, :-1] = S[:-1, -1] = 0
        S *= .89/np.linalg.norm(S, 2)
    options = np.tile(np.array([0., .88, -.72], complex), (n, 1))
    if kind == "complex_default":
        angles = rng.uniform(-np.pi, np.pi, (n, 1))
        options *= np.exp(1j*angles)
        options[:, 0] = .19j
    options[0] = 0
    return S, options


def run(kind, m):
    S, options = instance(kind, m)
    e = options[:, 0]
    T = rebase(S, e)
    alts = (options-e[:, None])/(1-e.conj()[:, None]*options)
    n = m+1
    seen = {}
    def read(key):
        if key not in seen:
            original = options[np.arange(n), key]
            value = operations(S, original[None])[2][0]
            transformed = alts[np.arange(n), key]
            assert abs(value-operations(T, transformed[None])[2][0]) < TOL
            seen[key] = value + NOISE*np.exp(1j*rng.uniform(-np.pi, np.pi))
        return seen[key]

    def grid(B):
        # Root is always at coordinate 0, and is never terminated.
        indices = np.zeros((3**(len(B)-1), n), int)
        if len(B) > 1:
            indices[:, B[1:]] = list(product(range(3), repeat=len(B)-1))
        Z = alts[np.arange(n), indices]
        return indices, Z, Z[:, B]

    B = [0]
    left = set(range(1, n))
    while left:
        codes, Z, ZB = grid(B)
        old = T[np.ix_(B, B)]
        A = reference(old, ZB)
        W = operations(A, ZB)[0]
        v = operations(T, Z)[1]
        rows, _ = select(W)
        def amplitude(j, k):
            # Estimate v_j^2 from the two changes of the j-th load.
            key = codes[k].copy()
            base = read(tuple(key))
            key[j] = 1
            p = read(tuple(key))-base
            key[j] = 2
            q = read(tuple(key))-base
            u, t = alts[j, 1:]
            h = (p/u-q/t)/(p-q) if p != q else 0j
            h /= max(1., abs(h))
            y = p*(1/u-h)
            err = abs(y-v[k, j]**2)
            # |p_true/(p_true-q_true)| <= |u|(1+|t|)/|u-t|, with zero handled separately.
            # Projection onto the unit disk cannot increase error from the true diagonal.
            const = 2*(1+1/abs(u)) + 4*abs(u)*(1+abs(t))/abs(u-t)*(1/abs(u)+1/abs(t)+2)
            assert err <= const*NOISE + TOL
            peak("single_change_error_in_noise_units", err/NOISE)
            stats["amplitude_checks"] += 1
            return y

        scores = {j: max(abs(amplitude(j, k)) for k in rows) for j in sorted(left)}
        j = max(scores, key=scores.get)
        if scores[j] < 100*NOISE:
            assert sup(v[:, list(left)]) < TOL
            break
        proxy = W @ T[B, j]
        assert sup(proxy) <= (1+1.e-9)*len(rows)*sup(proxy[rows]) + TOL
        quadratic, L = select(squared(W))
        sampled = np.array([amplitude(j, k) for k in quadratic])
        prediction = L @ sampled
        truth = v[:, j]**2
        proxy_gap = sup(proxy**2-truth)
        discrepancy = sup(sampled-truth[quadratic])
        norm = np.max(np.sum(abs(L), axis=1))
        assert sup(prediction-truth) <= (1+norm)*proxy_gap + norm*discrepancy + TOL
        stats["quadratic_extensions"] += 1
        B.append(j)
        left.remove(j)
        newcodes, _, newZB = grid(B)
        new = T[np.ix_(B, B)]
        newA = reference(new, newZB)
        check_reset(newA, new, newZB, lambda k: read(tuple(newcodes[k])))
    assert sorted(B) == list(range(n-int(kind=="isolated")))
    # Each amplitude query costs at most three readings. Repeated settings are cached.
    bound = sum(3*(b+1)*(m-b)+3*(b+1)*(b+2)//2+(b+2)*(b+3)//2 for b in range(m))
    assert len(seen) <= bound
    peak("max_distinct_acquisition_settings", len(seen))
    peak("max_fraction_of_cubic_budget", len(seen)/bound)
    stats["devices"] += 1
    return len(seen), bound


def main():
    settings = {}
    for m in range(1, 7):
        for kind in ["dense", "complex_default", "chain", "isolated"]:
            count, bound = run(kind, m)
            settings.setdefault(kind, []).append(count)
        settings.setdefault("upper_bound", []).append(bound)
    print(json.dumps(dict(seed=SEED, noise_modulus=NOISE, counts=stats, maxima=maxima,
                          settings_by_hidden_count_1_to_6=settings), indent=2))


if __name__ == "__main__":
    main()
