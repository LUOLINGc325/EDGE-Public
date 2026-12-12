# Reproducing the finite checks

The finite calculations check constructions, boundary cases, and selected algebraic conditions. The general conclusions use the written proofs in the [manuscript](../paper.md). Run the commands in a copy if you want to preserve the supplied result files.

| Scope | Command | Expected reference output |
| --- | --- | --- |
| Part Y and the Part Z boundary construction | `node verify_constructions.js` | [construction_results.json](construction_results.json) |
| Part Y recognition and finite order witnesses | `python3 general_diameter_checks.py` | [general_diameter_checks.json](general_diameter_checks.json) |
| Part G finite template | `python3 general_template_enum.py` | [general_template_enum.json](general_template_enum.json) |
| Part T finite tree template | `python3 tree_template_enum.py` | [tree_template_results.json](tree_template_results.json) |
| Part IV small integer-scale cases | `python3 scaled_small_e_exact.py` | [scaled_small_e_exact.json](scaled_small_e_exact.json) |
| Part II integer-programming diagnostics | `python3 scale_dt_milp.py` | [scale_dt_milp_results.json](scale_dt_milp_results.json) |
| Appendix R median and contact-rank diagnostics | `python3 appendix-r/code/verify_median_rank.py` | [median_rank_checks.json](appendix-r/results/median_rank_checks.json) |
| Appendix R three-layer diagnostics | `python3 appendix-r/code/research_three_layer.py` | [research_three_layer.json](appendix-r/results/research_three_layer.json) |
| Appendix R tree and double-star diagnostics | `python3 appendix-r/code/research_tree_compatibility.py` | [research_tree_compatibility.json](appendix-r/results/research_tree_compatibility.json) |

The Python programs use the standard library except for `scale_dt_milp.py`, which requires NumPy and SciPy. The JavaScript checker uses Node.js with no additional dependencies. Compare its output with the supplied reference JSON.
