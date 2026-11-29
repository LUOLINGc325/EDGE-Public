# 隐私输入模型如何改变 bandit 学习的最优代价

对应[公开论文](supplement.research-extension.md)。

## 中文导读

2026 年 11 月 26 日

### 一、研究问题与主要结论

随机多臂 bandit 的学习者每轮先选择动作，再收到该动作对应的奖励。本研究公开完整动作序列，比较两种隐私实验。

**View 隐私**把奖励序列预先固定，检查改变一个奖励是否显著改变动作序列的分布。**Table 隐私**预先固定每轮各动作的潜在奖励；动作选中哪一列，就读取该列，再检查改变一个完整奖励行的影响。

两种实验的定义来自 Azize–Basu 的 SaTML 2024 工作。它们在纯隐私下等价，在允许加性误差时不等价。本稿进一步研究：在同一个学习任务上，允许使用各自满足隐私约束的**所有算法**，其最优学习代价是否仍然相同？

令 $T$ 为总轮数，固定 $\beta \gt 1$，令加性隐私预算为 $\delta_T=T^{-\beta}$，乘性参数为 $\varepsilon=0$。对完整两臂 Bernoulli 环境类，以及全部取值于 $[0,1]$ 的两臂随机奖励分布类，本稿证明：

| 隐私约束 | 最优最坏情形遗憾 | 含义 |
| :--- | :--- | :--- |
| View-$(0,T^{-\beta})$ | $\Theta_\beta(\sqrt{T\log T})$ | 能够以次线性遗憾学习 |
| Table-$(0,T^{-\beta})$ | $\sim T/2$ | 最优策略仍承担线性遗憾 |

遗憾是最优动作期望奖励减去所选动作期望奖励的累计期望。$\Theta_\beta$ 的常数可依赖固定的 $\beta$；本稿没有给出其精确渐近常数。两侧使用相同任务类、动作披露协议和隐私预算，只有隐私输入实验不同。英文稿 Theorem 1 给出完整陈述。

### 二、为什么 View 约束下仍能学习

给定 $T\ge2$、$0 \lt \delta\le1$，两臂算法在探索阶段独立、等概率选择 $A_i\in\{0,1\}$，计算

$$
X_i=(2A_i-1)(2R_i-1),\qquad S_n=\sum_{i=1}^nX_i.
$$

设 $L=\log(4T/\delta)$、$b_n=\sqrt{2nL}$。当 $|S_n|$ 首次越过 $b_n$ 时，算法按照符号选择余下轮次使用的动作。

在任意预先固定的奖励流中，动作的随机符号使每个 $X_i$ 的均值为零。由集中不等式，整个时段内触发的概率至多 $\delta/2$。完整动作分布因此与一个完全忽略奖励的公共参考分布相距至多 $\delta/2$；任意两条固定流的分布距离至多 $\delta$。

在真实随机 bandit 中，奖励分布由动作选择，故

$$
\mathbb E X_i=\mu_1-\mu_0.
$$

同一统计量携带可学习的持续信号。英文稿 Lemmas 3–4 给出完整轨迹隐私及有限常数遗憾上界，不要求预先知道奖励差距。

这不意味着 Table 隐私成立。Table 实验保留了动作对奖励的选择关系，能够检测固定奖励流实验遗漏的反馈效应。

### 三、匹配下界如何排除更好的 View 算法

上界展示一个可行算法；确定最优数量级还需要限制所有满足 View 隐私的因果算法。

取 $1\le n \lt T$，将前 $n$ 个公平奖励与前 $n+1$ 个动作的联合分布记为 $J$，把两者边缘相乘的辅助分布记为 $I$。View 隐私与超立方体相邻路径推出

$$
\operatorname{TV}(J,I)\le n\delta/2.
$$

随后将两个测度同时乘上对称 Bernoulli 环境的似然，并分别按因果顺序及乘积分布计算矩。Hölder 不等式给出两个真实环境动作轨迹的距离上界

$$
\operatorname{TV}(\Pi_+,\Pi_-)
\le\sqrt{2n\delta(1+\gamma^2)^n}.
$$

两环境的最优臂相反，均值差满足 $0 \lt \gamma\le1/2$。对 $T\ge2$ 选择合适的 $\gamma$，使算法无法很快区分它们，即得到

$$
\mathfrak R_{\mathrm V}
\ge\frac T4\min\left\{\frac12,
\sqrt{\frac{\log(1/(8T\delta))}{T}}\right\},
\qquad 0 \lt \delta \lt \frac1{8T}.
$$

当 $\delta=T^{-\beta}$、固定 $\beta \gt 1$ 时，下界与上界的 $\sqrt{T\log T}$ 数量级一致。下界环境的奖励均值位于区间内部，并非只靠确定性奖励的端点现象。证明见英文稿 Lemmas 5–6 和 Theorem 7。

### 四、其他完成的精确结果

**两点确定性任务。** 一个动作恒给奖励一，另一个恒给零，但哪一个最优未知。对 $0\le\delta\le1$，Table 最优遗憾精确等于

$$
\frac12\sum_{j=0}^{T-1}(1-j\delta)_+.
$$

当 $\delta \gt 0$ 时，达到该值的策略事先随机选择一次采样时间，每个时间点的概率至多 $\delta$。它只使用该时刻的奖励，因此任一表行的改变最多以概率 $\delta$ 影响后续动作；$\delta=0$ 时不采样。

对 $0 \lt \delta\le1$，同一任务的 View 最优值位于通用常数宽度的区间内。令

$$
B_T(\delta)=\frac12\min\{T,1+\log_2(1/\delta)\}.
$$

则 $B_T(\delta)-1\le\mathfrak R_{\mathrm V}\le B_T(\delta)+1/2$。在 $\delta=0$ 时，两种隐私约束下的最优遗憾均为 $T/2$。下界使用超立方体上从每个顶点到其反顶点的随机坐标路径，避免逐路径相加造成额外轮数因子。这里没有宣称确定 View 的全部有限时长精确最优值。

**正 $\varepsilon$ 的稳健性。** 对某个固定常数 $c\ge0$，若 $0\le\varepsilon_T\le c/T$ 且 $T\delta_T\to0$，Table 的线性下界仍成立，原 View 算法也满足此预算。结论不延伸到固定正 $\varepsilon$，也没有声称此时 View 下界仍然匹配。

**任意有限臂数。

$$
R_T\le
\left(\sqrt{64L_K+20}+C\right)\sqrt{KT}+2,
\qquad L_K=\log(2K^2T/\delta).
$$

基线应对任意剩余时长 $s$ 满足 $C\sqrt{Ks}$ 遗憾界。经典 MOSS 的 JMLR 2010 定理提供 $C=25$；该已有基线不计为本稿新算法。一般 $K$ 的匹配下界仍未解决。

**任意有限字母表的局部尖锐转换。** 给定 $T\ge2$、$K\ge2$，对已给定、只在第 $j$ 个有效奖励行不同的两个表，令 $\ell$ 为该行实际出现的不同有向非环奖励对数量，$N$ 为其他有效行像集大小之积。若 $\ell N \gt 0$，对每个固定 $\lambda=e^\varepsilon \gt 1$，

$$
E_{d,e}(\lambda,\delta)=\ell N\delta
\quad\text{当}\quad
0\le\delta\le
\frac{\lambda(\lambda-1)}
{(\lambda^2+\lambda+1)\ell N}.
$$

当 $\ell N=0$ 时转换缺陷为零。对 $q\ge2$ 个奖励符号、$K\ge2$ 个动作的通用模型，局部系数为

$$
\min\{K,q(q-1)\}\min(K,q)^{T-2}.
$$

它精确说明动作数增加到何处不再放大局部损失。所示区间是保证等式成立的充分局部区间，未声称为最大区间；通用模型的区间将上述 $\ell N$ 替换为这个通用系数。

### 五、定位与适用边界

SaTML 2024 已建立 View/Table 的定义比较；NeurIPS 2025 已解决纯全局隐私 bandit 的渐近遗憾常数；FORC 2026 已给出持续观测模型的任务分离；PODS 2026 讨论过稀有触发造成弱、强隐私差异的人工例子。本稿增量是**同一标准随机任务中的最优风险分离和匹配下界**，不能重新认领这些已有思想。

Wang–Zhu 的 JMLR 2024 工作已研究近似隐私 bandit 的遗憾，但使用动作相关数据修正规则与环境概率权重；其定义不能直接视为本稿的固定流或固定表实验。英文稿说明各文献边界并给出正式来源。

未解决范围包括：$T\delta$ 接近常数量级时的统一最优率、一般 $K$ 的匹配下界、固定正 $\varepsilon$ 下的最优比较，以及任意误差预算的有限字母表完整前沿。本稿是按时长给定参数的策略族，并非单个随时间自动收紧隐私预算的 anytime 算法。

完整证明以英文稿为准。有理枚举和推导检查用于发现实现或代数错误，不能替代一般数学证明或证明助理内核证书。本稿未声称已获外部期刊或会议接受，有限查新也不构成全球优先权认证。

### 核心参考文献

1. Azize–Basu, *Concentrated Differential Privacy for Bandits*, SaTML 2024. DOI: [10.1109/SaTML59370.2024.00013](https://doi.org/10.1109/SaTML59370.2024.00013).
2. Azize et al., *Optimal Regret of Bandits under Differential Privacy*, NeurIPS 2025. DOI: [10.52202/085713-3839](https://doi.org/10.52202/085713-3839).
3. Bun–Gaboardi–Wagaman, *Separating Oblivious and Adaptive Differential Privacy Under Continual Observation*, FORC 2026. DOI: [10.4230/LIPIcs.FORC.2026.22](https://doi.org/10.4230/LIPIcs.FORC.2026.22).
4. Henzinger–Safavi–Vadhan, *Concurrent Composition for Differentially Private Continual Mechanisms*, PODS 2026. DOI: [10.1145/3801895](https://doi.org/10.1145/3801895).
5. Wang–Zhu, *Optimal Learning Policies for Differential Privacy in Multi-armed Bandits*, JMLR 25(314), 2024. [正式全文](https://jmlr.org/papers/v25/21-1267.html).
6. Audibert–Bubeck, *Regret Bounds and Minimax Policies under Partial Monitoring*, JMLR 11, 2010. [Theorem 24，式 (23)](https://jmlr.org/papers/v11/audibert10a.html).
