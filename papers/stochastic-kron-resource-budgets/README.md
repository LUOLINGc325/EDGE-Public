# \#597 Stochastic Kron reduction across complete resource budgets

[论文正文](paper.md) · [离线阅读版](paper.html) · [中文导读](guide.zh.md) · [核验范围](verification.json)

研究消去隐藏节点后能否保留最优电导配置。有限电路证书仅适用于指定参数，弱耦合与共振极限分别讨论。

多模型协作研究稿。本文提供书面证明，未作全文 Lean 形式化，未经过外部同行评议。

## 复算材料 / Supporting material

Run `python3 code/verify_finite_budget.py` from this directory with SymPy, NumPy and SciPy. The program reads the supplied rational inputs from its own directory.

- [code/check_symmetrization.py](code/check_symmetrization.py)
- [code/derive_finite_budget.py](code/derive_finite_budget.py)
- [code/verify_blind_design.py](code/verify_blind_design.py)
- [code/verify_finite_budget.py](code/verify_finite_budget.py)
- [code/verify_resonant_resources.py](code/verify_resonant_resources.py)
- [code/verify_star_laws.py](code/verify_star_laws.py)
- [code/BLIND_DESIGN_CERTIFICATE.json](code/BLIND_DESIGN_CERTIFICATE.json)
- [code/FINITE_BUDGET_CERTIFICATE.json](code/FINITE_BUDGET_CERTIFICATE.json)
- [code/RESONANT_CHECKS.json](code/RESONANT_CHECKS.json)
- [code/finite_budget_covariance.json](code/finite_budget_covariance.json)
- [code/finite_budget_gap_polynomial.txt](code/finite_budget_gap_polynomial.txt)
- [code/finite_budget_objective.txt](code/finite_budget_objective.txt)
- [code/finite_budget_symbolic_meta.json](code/finite_budget_symbolic_meta.json)
- [code/star_laws_checks.json](code/star_laws_checks.json)
- [code/symmetrization_counterexample.json](code/symmetrization_counterexample.json)
- [code/verify_resource_design.py](code/verify_resource_design.py)
