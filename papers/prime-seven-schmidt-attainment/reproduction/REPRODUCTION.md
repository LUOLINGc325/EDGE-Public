# Reproduction guide

The accompanying scripts provide finite checks for the written proof. Run them with Python 3 from this directory. The scripts use NumPy and SymPy. Some optional comparisons use SciPy.

| Calculation | Program | Recorded results |
| --- | --- | --- |
| Hessian identities and scalar bounds | [verify_hessian_bounds.py](verify_hessian_bounds.py) | [hessian_bounds_exact.json](hessian_bounds_exact.json) |
| Finite support and cube checks | [check.py](check.py) | [checks.json](checks.json) |
| Local Weyl expansions | [verify_local.py](verify_local.py) | [local_certificate.json](local_certificate.json) |
| Monomial enumeration | [verify_monomial.py](verify_monomial.py) | [monomial_certificate.json](monomial_certificate.json) |
| One-spike identities | [verify_one_spike.py](verify_one_spike.py) | [one_spike_certificate.json](one_spike_certificate.json) |
| Exact reflection bound in dimension seven | [verify_reflection_bound_exact.py](verify_reflection_bound_exact.py) | [reflection_bound_exact.json](reflection_bound_exact.json) |
| Exact reflection bound in dimension five | [verify_reflection_bound_d5_exact.py](verify_reflection_bound_d5_exact.py) | [reflection_bound_d5_exact.json](reflection_bound_d5_exact.json) |
| Resource identities | [verify_resource_identities.py](verify_resource_identities.py) | [resource_identities_exact.json](resource_identities_exact.json) |
| Coefficient comparisons | [check_coefficient_bridges.py](check_coefficient_bridges.py) | [coefficient_bridge_checks.json](coefficient_bridge_checks.json) |


The main manuscript states the scope and assumptions for each calculation. Its general conclusions are established by the written proofs.

Run [reflection_certificate.py](reflection_certificate.py) to generate the numerical reflection matrices before running the coefficient comparisons. The comparisons import [one_outlier_coefficients.py](one_outlier_coefficients.py).
