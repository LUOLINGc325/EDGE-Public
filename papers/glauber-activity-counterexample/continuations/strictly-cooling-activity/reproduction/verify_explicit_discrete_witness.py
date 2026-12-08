"""Certify every count and error bound of the explicit discrete witness.

Standard library only. The base CT bound 287/500 is an analytic input proved
in warm_start_parameter_audit.md and independently backed by
verify_trigger_certificate.py. This script proves the remaining exact finite
integer/rational claims, not by enumerating the enormous state space.
"""
from fractions import Fraction as Q
from pathlib import Path
from math import factorial
import hashlib
import json

ROOT = Path(__file__).resolve().parent


def log5_interval(terms=200):
    z = Q(2, 3)
    lower = 2 * sum((z ** (2*j+1) / Q(2*j+1)
                     for j in range(terms)), Q(0))
    tail = 2*z**(2*terms+1)/(Q(2*terms+1)*(1-z*z))
    return lower, lower+tail


def floor_q(q):
    return q.numerator // q.denominator


def rational_record(q):
    exact = f"{q.numerator}/{q.denominator}"
    return {"numerator": str(q.numerator), "denominator": str(q.denominator),
            "sha256": hashlib.sha256(exact.encode()).hexdigest(),
            "decimal_for_orientation_only": float(q)}


def main():
    m, k, N = 200, 101, 2_020_000
    n0 = N+k*(m+1)+2
    D, a, K0 = 320_000, 32_080_000, 10**13
    epsilon = Q(1, 10**20)
    b0, b1, b2 = Q(1, 10*D), Q(20), Q(10**22)
    B = Q(4*10**13)
    fields = [K0+k*a+k*m*(D+epsilon), K0,
              a+Q(N,k)+m*D, 2*D+epsilon, Q(1)]
    assert all(2*x < B for x in fields)
    assert n0 == 2_040_303

    R = 10**30
    S = R*n0
    W = 30*S
    loglo, loghi = log5_interval()
    assert 1 < loglo < loghi < 2
    C = floor_q(S*loglo)
    assert C == floor_q(S*loghi)
    assert C == 3_283_741_001_053_032_296_599_053_069_859_390_319
    assert Q(C) <= S*loglo < S*loghi < C+1
    L = W+C
    eta, kappa = Q(1, 10**200), Q(1, 10**300)
    assert 0 < b0 < b1+eta
    assert b1+W*eta < b1+1 < b2+eta
    assert b2+(C+1)*eta < b2+1 < 2*b2

    # Operator-norm Euler telescoping and the cold-floor error.
    replica_precise_upper = Q(2*(W+C), R**2)+Q(1,R)
    replica_error = Q(64*n0+1, R)
    assert replica_precise_upper < replica_error

    # Sum of all temperature deviations, including the tested update.
    exact_temperature_upper = B*eta*Q(
        W*(W+1)+C*(C+1)+2*(C+1), 8)
    temperature_error = B*eta*Q((L+2)**2, 4)
    assert exact_temperature_upper < temperature_error
    assert temperature_error < Q(1,10**100)

    # Connected Gibbs and kernel perturbation, no retained product-law claim.
    assert 2*b0*R*kappa < Q(1,2)
    connection_error = 4*b0*R*kappa+(L+1)*2*b2*kappa
    assert connection_error < Q(1,10**230)
    total_error = replica_error+temperature_error+connection_error
    assert total_error < Q(1,1000)
    base_CT_lower = Q(287,500)
    final_lower = base_CT_lower-total_error
    assert final_lower > Q(573,1000) > Q(57,100) > Q(1,2)

    # e^(2/R)<2 is elementary for R>=4 via e^x<=1/(1-x), x<=1/2.
    assert R >= 4
    # The log series is positive; its tail is bounded by the geometric series.
    assert S*(loghi-loglo) < Q(5,10**37)
    data = {
        "schema": "ising-explicit-strict-discrete-witness-v1",
        "construction": "R identical base gadgets joined through a reference-spin path",
        "base_parameters": {"drivers_per_hub":m, "hubs":k, "followers":N,
                            "base_spins":n0, "D":str(D), "a":str(a),
                            "reference_K":str(K0), "epsilon":"1/10^20", "F":"1"},
        "replicas": str(R), "total_spins": str(S),
        "warm_updates": str(W), "cold_pretest_updates": str(C),
        "updates_before_test": str(L), "tested_update_index": str(L+1),
        "cold_count_definition": "floor(total_spins * log(5))",
        "cold_count_floor_certified": True, "log_series_terms":200,
        "log5_lower": rational_record(loglo), "log5_upper": rational_record(loghi),
        "initial_beta": "1/3200000",
        "warm_schedule": "beta_j = 20 + j/10^200, 1 <= j <= warm_updates",
        "cold_schedule": "beta_(warm_updates+j) = 10^22 + j/10^200, 1 <= j <= cold_pretest_updates+1",
        "chain_coupling": "1/10^300", "zero_external_field":True,
        "pairwise_interactions_only":True, "connected_interaction_graph":True,
        "gibbs_initial_law": "Exact Gibbs law of the connected Hamiltonian at initial_beta",
        "uniform_single_spin_attempts":True, "stay_probability_included":True,
        "maximum_base_single_flip_energy_gap_upper_bound":str(B.numerator),
        "replica_TV_error_upper":rational_record(replica_error),
        "strict_temperature_state_and_observable_error_upper":rational_record(temperature_error),
        "connected_Gibbs_and_dynamics_error_upper":rational_record(connection_error),
        "total_bridge_error_upper":rational_record(total_error),
        "base_CT_activity_lower_bound":"287/500",
        "final_discrete_activity_lower_bound":rational_record(final_lower),
        "certified_comparisons":["total_bridge_error < 1/1000",
                                 "final_discrete_activity > 573/1000 > 57/100 > 1/2"],
        "scope":"Exact explicit finite witness with analytic operator/coupling bounds; no exhaustive state enumeration or Lean compilation asserted.",
    }
    out = ROOT/"explicit_discrete_witness.json"
    out.write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps({"passed":True, "total_spins":str(S),
                      "warm_updates":str(W), "cold_pretest_updates":str(C),
                      "tested_update_index":str(L+1),
                      "replica_error":float(replica_error),
                      "temperature_error":float(temperature_error),
                      "connection_error":float(connection_error),
                      "activity_strictly_above":"573/1000"},indent=2))


if __name__ == "__main__":
    main()
