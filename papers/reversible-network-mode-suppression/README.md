# \#593 Exact mode suppression and preparation costs in reversible networks

[论文正文](paper.md) · [离线阅读版](paper.html) · [中文导读](guide.zh.md) · [核验范围](verification.json)

研究消除慢模的资源代价。谱结论本身不能推出冷热轨迹会在有限时间内交叉。

多模型协作研究稿。本文提供书面证明，未作全文 Lean 形式化，未经过外部同行评议。

## 复算材料 / Supporting material

使用 Python 3.10 或更新版本，数值测试还需 NumPy、SciPy 和 SymPy。运行各脚本会在脚本目录生成 JSON 文件。

- [code/exact_resources_check.py](code/exact_resources_check.py)
- [code/multimode_diagnostics.py](code/multimode_diagnostics.py)
- [code/independent_corona_checks.py](code/independent_corona_checks.py)
- [code/independent_tree_checks.py](code/independent_tree_checks.py)
