# 联合隐私与通信约束下的完全交互假设检验：中文概览

对应[公开论文](supplement.research-extension.md)。

## 问题与主要推进

设每位用户各持有一个观测，系统要在两个已知分布之间作出判断。不同用户的观测在每个假设下相互独立，但协调者可以根据已公开的消息调整提问顺序，并反复询问同一用户。问题是：当每人只能发送有限比特、同时需要保护原始数据时，这种完全交互能否提高检验能力？反复询问使用的是同一份数据，不能视为不断获得新的独立样本。

本文把仅有通信限制的精确结论推进到**每人累计比特上限与完整交互记录的纯隐私约束同时成立**的情形。用户 $i$ 在任一路径上最多发送 $b_i$ 比特；固定其他人的输入、改变该用户输入时，任何可观察记录事件的概率至多变化 $e^{\varepsilon_i}$ 倍。隐私直接约束包括公开随机种子的完整记录，不要求逐轮隐私参数之和受限，因而允许不能用简单逐轮相加表达的协议。

对 $0 \lt \lambda \lt 1$，亲和度 $B_\lambda(P,Q)=\sum_yP(y)^\lambda Q(y)^{1-\lambda}$ 衡量两个分布的接近程度，是本文优化的信息指标；较小的值不等同于每一种决策风险都较小。核心定理给出：所有合法交互协议的最小亲和度，**恰等于各用户最优本地亲和度的乘积**。本地优化同时保留隐私限制和至多 $2^{b_i}$ 个输出；各人独立使用最优本地机制即可达到等号。结论允许有限或可数输入、零概率、异质资源、提前停止和任意回访。

有限隐私进一步使输出似然比一致有界，从而得到所有正阶 Rényi 散度、包括 KL 散度的精确可加最优值。 取消隐私时，原有全阶结论仍要求有限输入及严格正概率，不能直接沿用可数输入版本。

## 从信息恒等式到可实现性能

考虑相同分布及相同资源的用户，记 $d_\alpha$ 为一个合法本地机制所能达到的最大 Rényi 散度。要求假设 $Q$ 下误接受 $P$ 的概率不超过 $e^{-nr}$，并令 $S_n(r)$ 为假设 $P$ 下接受 $P$ 的最大概率。有限隐私下，

$$
\lim_{n\to\infty}-\frac1n\log S_n(r)
=\sup_{\alpha \gt 1}\frac{\alpha-1}{\alpha}(r-d_\alpha).
$$

这描述了要求过高的误报衰减速度时，正确接受概率如何趋于零；不是第一类错误本身的衰减指数。固定任意非退化的第一类错误容忍度，最优第二类错误指数恰为 $d_1$，即 Stein 阈值。预先分配用户使用至多两个固定本地机制，可任意逼近上述强逆指数；本地机制族有限时可精确达到。文中无隐私的三值量化例子表明，重复同一确定性量化器未必足够。这一指数变换和两机制设计原理继承自 Hayashi 的信道判别理论[6]，此处的推进是覆盖同一观测被任意回访的联合资源模型。

有限样本方面，先验中较小的概率为 $0 \lt \pi\le1/2$。若目标贝叶斯错误率满足 $0 \lt \delta\le\pi/16$，任何使用 $n$ 个样本的成功交互检验，均可由至多 $\lceil8n/3\rceil\le3n$ 个新独立样本替代；所有用户独立使用同一个隐私机制，每人的隐私与比特限制保持不变。三倍是这一误差范围内的上界，并非精确样本比值。

| 比较对象 | 已证明的结论 | 需保留的区别 |
| --- | --- | --- |
| 固定阶亲和度、有限隐私下的全阶散度 | 独立本地机制达到完全交互最优值 | 最优机制可以随阶数变化 |
| 强逆功效指数与 Stein 阈值 | 精确公式及预定非交互设计 | 一般隐私机制族的两机制方案保证任意精度逼近 |
| 小误差样本复杂度 | $\delta\le\pi/16$ 时替代样本数至多三倍 | 使用额外的新独立样本 |
| 固定样本贝叶斯风险 | 交互可以严格改善 | 不存在由上述恒等式推出的普遍统计实验等价 |

## 精确反例与适用边界

两位用户各观察三值数据，取 $P=(1,3,6)/10$、$Q=(3,4,3)/10$，等先验、每人一比特、$\varepsilon=\log5$。枚举二元输出隐私信道的全部极点，得到非交互最优风险为 $59/150=354/900$；根据第一位用户报告选择第二位用户问题的合法协议，风险为 $353/900$，严格改善 $1/900$。这是可验证的交互见证，未断言其达到交互最优值。因此，信息最优值相同不意味着所有先验及损失下的风险相同，也没有解决无限制回访模型的对称贝叶斯错误指数。

另一补充结果以非负对偶证书，把亲和度乘积界推广到满足局部乘积分解的归一化信道，即使不要求因果实现；该结果仅限有限输入的纯隐私模型，没有输出数上限，也没有全阶结论。 局部分解不可删除：在 $\varepsilon=\log2$ 的两用户例子中，直接读取全部数据的中心化机制取得亲和度 $\sqrt3/2 \lt 8/9$，突破局部协议的界。

已有研究给出非交互联合约束检验[1]、局部隐私下的交互与非交互同阶样本复杂度[2]、二值原始输入的普遍随机响应最优性[3]，以及阶梯机制和精确单用户优化[4,5]。本文的实质推进是保留每人两类资源的精确完全交互信息界及其操作后果，并明确回答完全交互问题[7]中这一特定模型分支。

## 主要文献与原始来源

1. Pensia 等，*Simple Binary Hypothesis Testing under Local Differential Privacy and Communication Constraints*，2025。[作者全文](https://arxiv.org/pdf/2301.03566)
2. Joseph 等，*The Role of Interactivity in Local Differential Privacy*，2019。[作者全文](https://arxiv.org/pdf/1904.03564)
3. Kairouz、Oh、Viswanath，*Differentially Private Multi-party Computation: Optimality of Non-Interactive Randomized Response*，2014。[原始预印本](https://arxiv.org/pdf/1407.1546)
4. Kairouz、Oh、Viswanath，*Extremal Mechanisms for Local Differential Privacy*，2016。[JMLR 正式全文](https://www.jmlr.org/papers/volume17/15-135/15-135.pdf)
5. *Sort, Partition, Randomize: Optimal Binary Hypothesis Testing under Local Differential Privacy*，2026。[原始预印本](https://arxiv.org/html/2606.07443v1)
6. Hayashi，*Discrimination of Two Channels by Adaptive Methods and Its Application to Quantum System*，2009。[作者全文](https://arxiv.org/html/0804.0686v1)；[正式 DOI](https://doi.org/10.1109/TIT.2009.2023726)
7. Kazemi、Pensia、Jog，*The Sample Complexity of Distributed Simple Binary Hypothesis Testing under Information Constraints*，2026 年修订版。[作者全文](https://arxiv.org/html/2506.13686v2)
