# 不变分布的 Fourier 变换与有理半单点展开

[正文](paper.md) · [离线 HTML](paper.html) · [中文导读](guide.zh.md) · [核验范围](verification.json) · [论文组目录](../README.md)

第二册　在李代数上控制模共轭有界支撑的不变分布。先排除无穷远驻相，再证明固定紧盒上的有限维性。结合有理收缩方向，以一张由代数表示给出的局部图提取幂零轨道系数，并把单位元处的展开传到任意有理半单点。

一般线性群上的矩阵版允许任意域特征。推广要分别检查根微分、配对与中央化子光滑性。第六、七章采用代数表示给出的非退化迹型。此处零锥以底域余特征能否收缩来定义。统一邻域要固定群侧的层或 Lie 侧的频率尺度。有限维分离本身没有给出任意输入的统一枚举算法。

[有限复算程序](reproduction/root_pairings.py)仅核对五个例外型的根数、Cartan 行列式与配对的素因子。在本册目录用 Python 3.11 或更高版本运行 `python3 -I reproduction/root_pairings.py`，预期输出为 `Killing pairings checked in the five exceptional types`。

这组研究预印稿使用生成式人工智能辅助推导、复核与编排，未经外部同行评议，未完成全文形式化验证。结论和新颖性仍待独立核验。
