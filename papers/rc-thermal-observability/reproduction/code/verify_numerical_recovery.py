#!/usr/bin/env python3
"""New numerical implementation after loss of the original execution workspace.

This is NOT a byte restoration of verify_numerical.py or its original results.
Finite floating-point diagnostics do not establish the universal theorems.
All samples, including numerical uncertainty, are retained in the JSON output.

Conventions: k_B = T_0 = 1; x = C^(1/2) V; H = C^(-1/2) G C^(-1/2).
There is one electrical ground vertex 0.  Each base tree has exactly one
ground resistor; the extra cycle edge may add another resistor to that same
ground.  This permits a simple unicyclic graph also for n = 2 dynamic nodes.
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import heapq
import json
from pathlib import Path
import platform
import sys
import time

import numpy as np
import scipy
from scipy import linalg


IMPLEMENTATION = "rc-numerical-recovery-new-implementation-v1"
TOLERANCES = {
    "relative_eigenvalue_gap": 1.0e-10,
    "normalized_modal_port_coupling": 1.0e-10,
    "map_relative_singular_value": 1.0e-10,
    "relative_residual": 1.0e-9,
    "null_relative_residual": 1.0e-10,
    "mixed_sign_component": 1.0e-10,
    "positive_entropy": 1.0e-12,
}
TINY = np.finfo(np.float64).tiny


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False)


def relative_norm(error, scale):
    return float(linalg.norm(error) / max(float(linalg.norm(scale)), TINY))


def dynamic_tree(n, rng):
    """Uniform labelled tree on dynamic vertices, using a uniform Prufer word."""
    word = rng.integers(1, n + 1, size=n - 2).tolist()
    degrees = [0] + [1] * n
    for vertex in word:
        degrees[vertex] += 1
    leaves = [vertex for vertex in range(1, n + 1) if degrees[vertex] == 1]
    heapq.heapify(leaves)
    edges = []
    for vertex in word:
        leaf = heapq.heappop(leaves)
        edges.append(tuple(sorted((leaf, vertex))))
        degrees[leaf] -= 1
        degrees[vertex] -= 1
        if degrees[vertex] == 1:
            heapq.heappush(leaves, vertex)
    edges.append(tuple(sorted((heapq.heappop(leaves), heapq.heappop(leaves)))))
    edges.append((0, int(rng.integers(1, n + 1))))
    return sorted(edges)


def paired_hardware(n, rng):
    edges = dynamic_tree(n, rng)
    capacitances = rng.integers(1, 8, size=n).tolist()
    conductances = rng.integers(1, 8, size=n).tolist()
    tree = sorted((a, b, int(g)) for (a, b), g in zip(edges, conductances))
    present = set(edges)
    absent = [(a, b) for a in range(n + 1) for b in range(a + 1, n + 1)
              if (a, b) not in present]
    a, b = absent[int(rng.integers(0, len(absent)))]
    cycle = sorted([*tree, (a, b, int(rng.integers(1, 8)))])
    return capacitances, tree, cycle


def matrices(n, capacitances, edges, port):
    incidence = np.zeros((n, len(edges)), dtype=float)
    for j, (a, b, _) in enumerate(edges):
        if a:
            incidence[a - 1, j] = 1.0
        if b:
            incidence[b - 1, j] = -1.0
    inverse_sqrt_c = 1.0 / np.sqrt(np.asarray(capacitances, dtype=float))
    bath_vectors = inverse_sqrt_c[:, None] * incidence
    conductances = np.asarray([edge[2] for edge in edges], dtype=float)
    h = (bath_vectors * conductances[None, :]) @ bath_vectors.T
    c = np.zeros(n)
    c[port - 1] = inverse_sqrt_c[port - 1]
    return h, c, bath_vectors, conductances


def covariance_basis(h, bath_vectors, conductances):
    """Solve each H S_e + S_e H = 2 g_e v_e v_e^T in a symmetric eigenbasis."""
    eigenvalues, eigenvectors = linalg.eigh(h, check_finite=True)
    if eigenvalues[0] <= 0:
        raise FloatingPointError("Grounded positive graph lost numerical positive definiteness")
    denominator = eigenvalues[:, None] + eigenvalues[None, :]
    transformed = eigenvectors.T @ bath_vectors
    covariances = []
    residuals = []
    for j, g in enumerate(conductances):
        spectral = 2.0 * g * np.outer(transformed[:, j], transformed[:, j]) / denominator
        covariance = eigenvectors @ spectral @ eigenvectors.T
        forcing = 2.0 * g * np.outer(bath_vectors[:, j], bath_vectors[:, j])
        residuals.append(relative_norm(h @ covariance + covariance @ h - forcing, forcing))
        covariances.append(covariance)
    return eigenvalues, eigenvectors, np.asarray(covariances), residuals


def heat_diagnostics(temperatures, covariance, basis, bath_vectors, conductances):
    m = len(temperatures)
    v_norms_squared = np.sum(bath_vectors * bath_vectors, axis=0)
    local_variances = np.sum(bath_vectors * (covariance @ bath_vectors), axis=0)
    heat = conductances * (temperatures * v_norms_squared - local_variances)
    coupling = np.empty((m, m))
    for f in range(m):
        coupling[:, f] = conductances * np.sum(bath_vectors * (basis[f] @ bath_vectors), axis=0)
    differences = temperatures[:, None] - temperatures[None, :]
    heat_pairwise = np.sum(coupling * differences, axis=1)
    entropy = float(-np.sum(heat / temperatures))
    entropy_pairwise = float(0.5 * np.sum(
        coupling * differences**2 / (temperatures[:, None] * temperatures[None, :])))
    heat_scale = max(float(np.sum(np.abs(heat))), TINY)
    entropy_scale = max(abs(entropy), abs(entropy_pairwise), TINY)
    residuals = {
        "energy_balance_absolute": float(abs(np.sum(heat))),
        "energy_balance_relative_to_total_absolute_heat": float(abs(np.sum(heat)) / heat_scale),
        "heat_pairwise_relative": relative_norm(heat - heat_pairwise, heat),
        "heat_kernel_symmetry_relative": relative_norm(coupling - coupling.T, coupling),
        "heat_kernel_row_sum_relative": relative_norm(
            np.sum(coupling, axis=1) - conductances * v_norms_squared,
            conductances * v_norms_squared),
        "entropy_pairwise_absolute": abs(entropy - entropy_pairwise),
        "entropy_pairwise_relative": abs(entropy - entropy_pairwise) / entropy_scale,
    }
    return {
        "heat_into_circuit_by_bath": heat.tolist(),
        "physical_bath_entropy_production": entropy,
        "pairwise_entropy_production": entropy_pairwise,
        "minimum_heat_kernel_entry": float(np.min(coupling)),
        "total_absolute_heat": float(np.sum(np.abs(heat))),
        "residuals": residuals,
    }


def diagnose(n, index, kind, capacitances, edges, port=1):
    h, c, bath_vectors, conductances = matrices(n, capacitances, edges, port)
    eigenvalues, eigenvectors, basis, lyapunov_residuals = covariance_basis(h, bath_vectors, conductances)
    modal_c = eigenvectors.T @ c
    gap_ratio = float(np.min(np.diff(eigenvalues)) / eigenvalues[-1])
    coupling_ratio = float(np.min(np.abs(modal_c)) / linalg.norm(c))
    observable = (gap_ratio > TOLERANCES["relative_eigenvalue_gap"] and
                  coupling_ratio > TOLERANCES["normalized_modal_port_coupling"])
    port_map = np.column_stack([covariance @ c for covariance in basis])
    singular_values = linalg.svdvals(port_map)
    singular_ratio = float(singular_values[-1] / singular_values[0])
    numerical_rank = int(np.sum(singular_values > TOLERANCES["map_relative_singular_value"] * singular_values[0]))
    equilibrium = np.sum(basis, axis=0)
    equilibrium_forcing = 2.0 * (bath_vectors * conductances[None, :]) @ bath_vectors.T
    scipy_equilibrium = linalg.solve_continuous_lyapunov(h, equilibrium_forcing)
    residuals = {
        "bath_lyapunov_relative_by_edge": lyapunov_residuals,
        "bath_lyapunov_relative_max": max(lyapunov_residuals),
        "equilibrium_identity_relative": relative_norm(equilibrium - np.eye(n), np.eye(n)),
        "equilibrium_scipy_crosscheck_relative": relative_norm(equilibrium - scipy_equilibrium, np.eye(n)),
        "equilibrium_map_identity_relative": relative_norm(port_map @ np.ones(len(edges)) - c, c),
    }
    unresolved = []
    if not observable:
        unresolved.append("modal_observability_not_resolved_at_declared_tolerances")
    if max(value for key, value in residuals.items() if not isinstance(value, list)) > TOLERANCES["relative_residual"]:
        unresolved.append("base_lyapunov_or_equilibrium_residual")
    result = {
        "sample_id": f"n{n:02d}-pair{index:03d}-{kind}",
        "n_dynamic_nodes": n,
        "kind": kind,
        "port_dynamic_vertex": port,
        "capacitances": capacitances,
        "edges_u_v_conductance": [list(edge) for edge in edges],
        "ground_resistor_count": sum(a == 0 or b == 0 for a, b, _ in edges),
        "eigenvalues": eigenvalues.tolist(),
        "observability": {
            "numerically_confirmed": observable,
            "relative_minimum_eigenvalue_gap": gap_ratio,
            "minimum_modal_port_coupling_over_port_norm": coupling_ratio,
            "normalized_modal_port_couplings": (np.abs(modal_c) / linalg.norm(c)).tolist(),
        },
        "map_rank_at_declared_tolerance": numerical_rank,
        "map_singular_values": singular_values.tolist(),
        "map_minimum_singular_ratio": singular_ratio,
        "residuals": residuals,
    }
    if kind == "tree":
        if numerical_rank != n:
            unresolved.append("temperature_map_rank_not_resolved_at_declared_tolerance")
        result["tree_full_rank_numerically_confirmed"] = observable and numerical_rank == n and not unresolved
    else:
        # For an n by (n+1) matrix full_matrices=True supplies an actual right-null
        # candidate, even when rank detection is unresolved.  Check its residual.
        _, _, right = linalg.svd(port_map, full_matrices=True)
        direction = right[-1].copy()
        pivot = int(np.argmax(np.abs(direction)))
        direction /= abs(direction[pivot])
        if direction[pivot] < 0:
            direction *= -1.0
        temperatures = np.ones(len(edges)) + 0.5 * direction
        covariance = np.einsum("e,eij->ij", temperatures, basis)
        delta_covariance = covariance - np.eye(n)
        forcing = 2.0 * (bath_vectors * (conductances * temperatures)[None, :]) @ bath_vectors.T
        scipy_covariance = linalg.solve_continuous_lyapunov(h, forcing)
        null_relative = relative_norm(port_map @ direction, linalg.norm(port_map) * direction)
        delta_port = delta_covariance @ c
        times = np.concatenate(([0.0], np.geomspace(1.0e-3 / eigenvalues[-1], 20.0 / eigenvalues[0], 20)))
        covariance_errors = [float(abs(np.sum(modal_c * np.exp(-eigenvalues * t) *
                                              (eigenvectors.T @ delta_port))) / np.dot(c, c)) for t in times]
        frequencies = np.concatenate(([0.0], np.geomspace(1.0e-4 * eigenvalues[0], 1.0e4 * eigenvalues[-1], 20)))
        spectral_errors = []
        transformed_baths = eigenvectors.T @ bath_vectors
        for omega in frequencies:
            transfers = (modal_c / (eigenvalues + 1j * omega)) @ transformed_baths
            measured = float(2.0 * np.sum(conductances * temperatures * np.abs(transfers)**2))
            equilibrium_psd = float(2.0 * np.sum(modal_c**2 * eigenvalues / (eigenvalues**2 + omega**2)))
            spectral_errors.append(abs(measured - equilibrium_psd) / max(equilibrium_psd, TINY))
        cycle_residuals = {
            "map_null_relative": null_relative,
            "same_port_covariance_vector_relative": relative_norm(delta_port, c),
            "covariance_scipy_crosscheck_relative": relative_norm(covariance - scipy_covariance, covariance),
            "perturbed_lyapunov_relative": relative_norm(h @ covariance + covariance @ h - forcing, forcing),
            "sampled_port_covariance_relative_max": max(covariance_errors),
            "sampled_port_psd_relative_max": max(spectral_errors),
        }
        physical = heat_diagnostics(temperatures, covariance, basis, bath_vectors, conductances)
        mixed = (float(np.min(direction)) < -TOLERANCES["mixed_sign_component"] and
                 float(np.max(direction)) > TOLERANCES["mixed_sign_component"])
        if not mixed:
            unresolved.append("null_direction_mixed_sign_not_resolved")
        if null_relative > TOLERANCES["null_relative_residual"]:
            unresolved.append("null_direction_residual")
        if max(cycle_residuals.values()) > TOLERANCES["relative_residual"]:
            unresolved.append("perturbed_covariance_or_spectrum_residual")
        physical_relative = [value for name, value in physical["residuals"].items() if "relative" in name]
        if max(physical_relative) > TOLERANCES["relative_residual"]:
            unresolved.append("physical_heat_or_entropy_identity_residual")
        if physical["physical_bath_entropy_production"] <= TOLERANCES["positive_entropy"]:
            unresolved.append("strict_positive_physical_entropy_not_resolved")
        if float(np.min(temperatures)) <= 0:
            raise FloatingPointError("Constructed a nonpositive bath temperature")
        result["cycle_perturbation"] = {
            "normalized_null_direction": direction.tolist(),
            "null_direction_has_resolved_mixed_sign": mixed,
            "perturbation_amplitude": 0.5,
            "temperatures": temperatures.tolist(),
            "minimum_temperature": float(np.min(temperatures)),
            "covariance_minimum_eigenvalue": float(linalg.eigvalsh(covariance)[0]),
            "delta_covariance_frobenius_norm": float(linalg.norm(delta_covariance)),
            "residuals": cycle_residuals,
            "sampled_port_covariance": {"times": times.tolist(), "relative_errors": covariance_errors},
            "sampled_port_psd": {"angular_frequencies": frequencies.tolist(), "relative_errors": spectral_errors},
            "physical_bath_heat_and_entropy": physical,
        }
        result["cycle_same_port_positive_entropy_numerically_confirmed"] = observable and not unresolved
    result["status"] = "numerically_confirmed" if not unresolved else "numerically_unresolved"
    result["unresolved_reasons"] = unresolved
    return result


def summarise(samples):
    output = {}
    for kind in ("tree", "cycle"):
        rows = [row for row in samples if row["kind"] == kind]
        observed = [row for row in rows if row["observability"]["numerically_confirmed"]]
        confirmed = [row for row in rows if row["status"] == "numerically_confirmed"]
        summary = {
            "sample_count": len(rows),
            "status_counts": dict(Counter(row["status"] for row in rows)),
            "observability_confirmed_count": len(observed),
            "observability_unresolved_count": len(rows) - len(observed),
            "unresolved_reason_counts": dict(Counter(reason for row in rows for reason in row["unresolved_reasons"])),
            "minimum_map_singular_ratio_all_samples": min(row["map_minimum_singular_ratio"] for row in rows),
            "minimum_map_singular_ratio_observability_confirmed": min((row["map_minimum_singular_ratio"] for row in observed), default=None),
            "maximum_bath_lyapunov_relative_residual": max(row["residuals"]["bath_lyapunov_relative_max"] for row in rows),
            "maximum_equilibrium_scipy_crosscheck_relative_residual": max(row["residuals"]["equilibrium_scipy_crosscheck_relative"] for row in rows),
            "per_n": {str(n): dict(Counter(row["status"] for row in rows if row["n_dynamic_nodes"] == n))
                      for n in sorted({row["n_dynamic_nodes"] for row in rows})},
        }
        if kind == "cycle":
            summary["minimum_positive_entropy_confirmed_samples"] = min((row["cycle_perturbation"]["physical_bath_heat_and_entropy"]["physical_bath_entropy_production"] for row in confirmed), default=None)
            summary["maximum_same_port_covariance_vector_relative_residual"] = max(row["cycle_perturbation"]["residuals"]["same_port_covariance_vector_relative"] for row in rows)
            summary["maximum_map_null_relative_residual"] = max(row["cycle_perturbation"]["residuals"]["map_null_relative"] for row in rows)
            summary["maximum_sampled_port_psd_relative_residual"] = max(row["cycle_perturbation"]["residuals"]["sampled_port_psd_relative_max"] for row in rows)
            summary["maximum_entropy_pairwise_relative_residual"] = max(row["cycle_perturbation"]["physical_bath_heat_and_entropy"]["residuals"]["entropy_pairwise_relative"] for row in rows)
        output[kind] = summary
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).resolve().parents[1] / "results" / "numerical_recovery.json")
    parser.add_argument("--seed", type=int, default=341592)
    parser.add_argument("--per-size", type=int, default=200)
    parser.add_argument("--n-min", type=int, default=2)
    parser.add_argument("--n-max", type=int, default=9)
    args = parser.parse_args()
    if not 2 <= args.n_min <= args.n_max or args.per_size < 1:
        parser.error("require 2 <= n-min <= n-max and per-size >= 1")
    start = time.perf_counter()
    rng = np.random.Generator(np.random.PCG64(args.seed))
    samples = []
    for n in range(args.n_min, args.n_max + 1):
        for index in range(1, args.per_size + 1):
            capacitances, tree, cycle = paired_hardware(n, rng)
            for kind, edges in (("tree", tree), ("cycle", cycle)):
                samples.append(diagnose(n, index, kind, capacitances, edges))
    configuration = {
        "seed": args.seed, "generator": "numpy.random.Generator(PCG64)",
        "n_dynamic_nodes": list(range(args.n_min, args.n_max + 1)),
        "paired_tree_cycle_samples_per_n": args.per_size,
        "port_dynamic_vertex": 1, "k_B": 1.0, "equilibrium_temperature": 1.0,
        "capacitance_and_conductance_distribution": "independent uniform integers 1 through 7 inclusive",
        "tree_sampling": "uniform labelled dynamic tree via Prufer word; one ground edge to a uniformly chosen dynamic vertex",
        "cycle_sampling": "same capacitances and tree conductances; add one uniformly selected missing simple edge on vertices 0..n, with fresh conductance",
        "ground_convention": "one electrical ground vertex; exactly one ground resistor in each base tree; cycle addition may add a second ground resistor",
        "observability_test": "symmetric-eigenbasis PBH criterion: resolved simple eigenvalue gaps and all modal port couplings exceed the stated tolerances",
        "map_definition": "column e = S_e c, where H S_e + S_e H = 2 g_e v_e v_e^T",
        "rank_rule": "count singular values strictly greater than map_relative_singular_value times the largest singular value",
        "covariance_solver": "scipy.linalg.eigh symmetric eigenbasis; independent scipy.linalg.solve_continuous_lyapunov total-covariance cross-check",
        "physical_entropy_definition": "sigma = -sum_e P_e/T_e, P_e = g_e (T_e ||v_e||^2 - v_e^T S v_e); k_B=1",
        "tolerances": TOLERANCES,
    }
    payload = {"configuration": configuration, "summary": summarise(samples), "samples": samples}
    report = {
        "implementation": IMPLEMENTATION,
        "provenance": {
            "status": "new_implementation_after_original_workspace_loss",
            "original_script_name": "verify_numerical.py",
            "original_script_bytes_restored": False,
            "original_result_bytes_restored": False,
            "original_script_sha256": None,
            "original_result_sha256": None,
            "original_hash_note": "Original script/result bytes and independently checkable original numerical-file hashes were not available to this implementation. No original byte identity is asserted.",
            "old_rng_sequence_or_old_sample_counts_reproduced": False,
            "mathematical_audit_changed": False,
            "interpretation": "Finite floating-point diagnostics only. Numerically unresolved samples are retained, neither counted as confirmations nor asserted to be counterexamples. These runs do not prove the universal theorems or certify exact path equality.",
        },
        "runtime": {
            "generated_at_utc": datetime.now(timezone.utc).isoformat(),
            "python": sys.version,
            "numpy": np.__version__, "scipy": scipy.__version__,
            "platform": platform.platform(),
            "elapsed_seconds": time.perf_counter() - start,
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        },
        "deterministic_payload_sha256": hashlib.sha256(canonical(payload).encode("utf-8")).hexdigest(),
        **payload,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_name(args.output.name + ".tmp")
    temporary.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    temporary.replace(args.output)
    print(json.dumps({"output": str(args.output), "script_sha256": report["runtime"]["script_sha256"],
                      "deterministic_payload_sha256": report["deterministic_payload_sha256"],
                      "summary": report["summary"]}, ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
