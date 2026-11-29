# 预约队列的双尺度重交通

对应[公开论文](paper.md)。

## 中文导读：非无记忆连续极值、独立峰龄与周期中心

### 研究解决了什么问题

设系统每隔一个时间单位安排一位顾客，每位顾客都会迟到，迟到时间相互独立。顾客实际到达后，带来一个单位的工作量；服务器每单位时间能处理 $1+\varepsilon$ 单位工作。当额外容量 $\varepsilon$ 逐渐降到零时，队列越来越接近满负荷。

本研究给出这个系统的工作量增长规律，并进一步区分两个不同的随机尺度：当前还有多少预约者没有到达，会形成较大的工作量波动；历史上造成拥堵的极端迟到组合，会形成更细的极值波动。若只在整数时刻查看队列，会遗漏两次预约之间的峰值，无法直接得到本文的精细极限。

这是一项精确模型中的理论结果。它没有包含随机服务量、多服务器、提前到达、预约优化或真实业务数据估计。

### 统一模型和记号

预约时刻为所有整数 $j$，实际到达时刻为 $j+\xi_j$。工作量 $W_\varepsilon(0)$ 指相位零、即预约时刻的待处理工作总量。记

$$
L(t)=\#\{j\le t:j+\xi_j \gt t\},\qquad H(t)=L(t)+\{t\}.
$$

$L(t)$ 是“已经预约、但仍未到达”的人数，$\{t\}$ 是距离上个预约时刻的时间。它们与工作量有精确关系：

$$
M_\varepsilon:=W_\varepsilon(0)+L(0)
 =\sup_{s\le0}\{H(s)+\varepsilon s\}.
$$

右侧考察整个过去。更早的峰值会受到 $\varepsilon|s|$ 的惩罚，反映额外容量对旧拥堵的消化。这个迟到池表示是已有文献的工具，本文明确归属，不把它当作新发现。[1–3]

### 结论一：一般迟到尾部下的增长尺度

若迟到分布满足

$$
-\log\Pr(\xi \gt x)\sim\beta x^\alpha,\qquad \alpha,\beta \gt 0,
$$

则定义

$$
A_\varepsilon=
 \left[\frac{\alpha+1}{\beta}\log\frac1\varepsilon\right]^{1/(\alpha+1)},
$$

有

$$
\mathbb E\left|W_\varepsilon(0)/A_\varepsilon-1\right|^p\longrightarrow0
 \quad(p \gt 0).
$$

证明不要求迟到分布有密度，因此允许带原子的分布以及零迟到。结论不仅是概率收敛，还包含任意正阶的上述 $L^p$ 收敛。它依赖精确的对数尾假设，不能仅凭“尾部比较轻”套用。

### 结论二：一整类非无记忆分布的精细联合极限

写迟到生存函数为 $\Pr(\xi \gt t)=e^{-\phi(t)}$。这里要求累计危险函数 $\phi$ 在非负半轴上连续可微、严格递增、凸，且 $\phi(0)=0$、$\phi'(t)/\phi(t)\to0$。凸性表示“已经迟到得越久，再持续迟到的倾向不会增加”。这些是迟到分布本身的条件；池尾部、时间依赖控制和 Poisson 极限都需要证明，不能放进假设。

令 $\ell=\lim_{t\to\infty}\phi'(t)$。它可以是有限正数，也可以无穷大。定义常数：有限时

$$
C_\ell=\prod_{j\ge1}(1-e^{-\ell j}),
$$

无穷时取 $C_\infty=1$。对 $x=k+r$、$k=\lfloor x\rfloor$、$r=\{x\}$，定义

$$
I_\phi(x)=\sum_{j=0}^{k-1}\phi(j+r).
$$

中心 $b_\varepsilon \gt 1$ 由唯一方程确定：

$$
I_\phi(b_\varepsilon)+\log\bigl[\phi(b_\varepsilon)C_\ell\bigr]
 =\log(1/\varepsilon).
$$

把精细波动的逆尺度记为 $a_\varepsilon=\phi(b_\varepsilon)$，把创造最大修正工作量的历史峰年龄记为 $\tau_\varepsilon$。本文证明

$$
\bigl(a_\varepsilon[M_\varepsilon-b_\varepsilon],\,
       \varepsilon a_\varepsilon\tau_\varepsilon,\,L(0)\bigr)
 \Rightarrow(G,E,L_*).
$$

其中 $G$ 是标准 Gumbel 变量，$E$ 是均值为 1 的指数变量，$L_*$ 与当前迟到人数同分布，三者相互独立。这是分布收敛及渐近独立，不是逐条样本路径上的精确随机分解。同时有 $W_\varepsilon(0)-b_\varepsilon\Rightarrow-L_*$：工作量本身的较大波动取决于当前迟到状态，补回该状态后才看到更细的普适极值波动。

这项推广的关键在于去掉无记忆性。条件于具体仍未到达的预约标签，凸性给出

$$
\Pr(\xi-v \gt d\mid\xi \gt v)
 =e^{-[\phi(v+d)-\phi(v)]}\le e^{-\phi(d)}.
$$

因此可以控制旧迟到者在未来继续留下的数量，而无需把仅记录人数的池过程假定为 Markov 过程。再结合独立预约输入的截断、连续上穿网格和统一的相位估计，得到真实的 Poisson 计数极限。固定阈值的年龄点过程也有明确的 Laplace 泛函极限。

两个具体例子说明这一推广改变了什么。

- 非指数的有限危险率模型 $\phi(t)=\beta t-\eta(1-e^{-t})$、$0 \lt \eta \lt \beta$，具有与速率 $\beta$ 的指数分布相同的极限危险率及 $C_\beta$，但中心与纯指数中心之差趋于 $\eta/\beta$。这个非零常数远大于精细 Gumbel 波动，说明不能只用极限危险率替换整个迟到分布。
- Weibull 模型 $\phi(t)=\beta t^\alpha$、$\alpha \gt 1$，具有逆尺度 $a_\varepsilon=\beta b_\varepsilon^\alpha$。形状 $\alpha=2$ 时，$I_\phi$ 有包含第三 Bernoulli 多项式周期项的显式三次公式；完整日历项仍影响精细中心。

该定理并不覆盖所有递增危险率分布。例如 $\phi(t)=e^t-1$ 不满足 $\phi'/\phi\to0$。形状小于 1 的 Weibull 分布仍适用上一节的一阶定理，但本文没有证明其精细联合极限。

### 指数迟到的显式特例

设迟到时间服从固定速率 $\beta \gt 0$ 的指数分布。令

$$
q=e^{-\beta},\quad C_q=\prod_{j\ge1}(1-q^j),
$$

$$
I(x)=\frac\beta2\left[x(x-1)+\{x\}(1-\{x\})\right].
$$

用以下唯一方程确定中心 $b_\varepsilon \gt 1$：

$$
I(b_\varepsilon)+\log(\beta b_\varepsilon C_q)
 =\log(1/\varepsilon).
$$

当 $\varepsilon\to0$ 时，$b_\varepsilon\sim\sqrt{2\log(1/\varepsilon)/\beta}$。本文证明联合极限

$$
\left(\beta b_\varepsilon[M_\varepsilon-b_\varepsilon],\,L(0)\right)
 \Rightarrow (G,L_*),
$$

其中 $\Pr(G\le z)=\exp(-e^{-z})$，$L_*$ 与当前迟到人数同分布，二者独立。同时，真正可观察的工作量满足

$$
W_\varepsilon(0)-b_\varepsilon\Rightarrow -L_*.
$$

所以，工作量本身首先出现的是数量级为 1 的当前状态波动；补回当前迟到人数后，才看到数量级为 $1/b_\varepsilon$ 的 Gumbel 波动。这里是分布收敛和渐近独立，不能当成每条样本路径都满足的精确随机分解。

### 为什么不能省掉周期项

中心方程中的 $\{b\}(1-\{b\})$ 看起来很小，但它恰好影响精细极限的中心。如果删掉该项，以平滑方程得到另一个中心 $c_\varepsilon$，沿着 $\{c_\varepsilon\}\to r$ 的任意子序列，会得到

$$
\beta c_\varepsilon(M_\varepsilon-c_\varepsilon)
 \Rightarrow G-\frac\beta2r(1-r).
$$

整数相位子序列不偏移，半整数子序列偏移 $-\beta/8$。因此，省略周期项后不存在统一的标准 Gumbel 极限。证明同时处理了中心跨越整数的情形。

### 历史峰值来自多远的过去

以真实到达前的左极限定义历史最高点，记它距观察时刻的年龄为 $\tau_\varepsilon$。本文从不相交年龄窗口的联合极值出发，证明

$$
\left(\beta b_\varepsilon(M_\varepsilon-b_\varepsilon),\,
 \varepsilon\beta b_\varepsilon\tau_\varepsilon,\,L(0)\right)
 \Rightarrow(G,E,L_*),
$$

其中 $E$ 服从速率为 1 的指数分布，三者相互独立。因此，创造当前极端工作量的历史峰，其典型年龄尺度为 $1/(\varepsilon\beta b_\varepsilon)$。这里的年龄有明确的峰值定义；本文没有将其直接认作忙期年龄，也没有声称已证明完整标记点过程的拓扑收敛。

### 证明中真正需要解决的困难

迟到池在不同时刻并不独立。证明先找出连续轨道上穿某一水平的全部可能时刻，再计算对应的高状态概率。短时间间隔内，已有迟到者必须大量同时存活，才能再次出现高点；较长间隔则由旧者存活和新迟到者的尾概率分别控制。这给出反聚集估计。

随后截断足够久以前的预约，使相隔足够远的时间块使用互不相交的迟到变量。截断误差、删除间隔的误差和同块多次高点的误差全部趋于零，才得到稀有上穿的 Poisson 极限。当前迟到池与历史极值的独立性也通过不相交的输入变量证明，没有假设时间反转后过程仍然相同。

### 数值复现说明了什么

交付包含连续事件仿真、固定种子、原始样本、迟到池边缘概率交叉核对及精确网格上的上穿均值计算。以下是 $\beta=1$ 的一次可复现实验：

| 额外容量 $\varepsilon$ | 样本数 | Gumbel 的经验 KS 距离 | 平均缩放峰值年龄 |
|---:|---:|---:|---:|
| 0.01 | 6,000 | 0.124811 | 1.096982 |
| 0.001 | 4,000 | 0.077994 | 1.072796 |
| 0.0001 | 2,000 | 0.051521 | 1.042235 |
| 0.00001 | 800 | 0.038728 | 0.997479 |

KS 距离衡量经验分布与目标分布的最大垂直距离。这组实验中的差距在缩小，但有限负荷偏差仍明显；不同负荷的样本数也不同。仿真只观察有限的历史窗口，不代替无限过去的证明。年龄的极限分布已证明，本实验中的平均值接近 1 不应被写成未经证明的矩收敛定理。

另有四个累计危险函数实例的 90／130 位精度交叉核算，直接用正项伯努利卷积检查高状态概率，并计算完整中心与分段 Laplace 积分。数值舍入与积分误差没有被称为严格区间证书；即使在非常小的额外容量下，某些相位上的 Laplace 近似仍显示数个百分点的偏差。

连续峰值、峰值年龄及上穿均值的复现图

### 与已有研究的关系和查新边界

正式技术比较基准是 Araman–Glynn 的 Operations Research 论文，其研究相同结构队列在临界负荷下的稳定性判据。[1] 本文推进到接近临界时的增长量、连续极值、当前状态与峰值年龄的联合规律。2022 年的 Pareto 一阶重交通律、2018 年的迟到池与 q-乘积公式都已明确归属。[2–3] 仅把 Pareto 尾替换为另一种尾分布，不是本研究价值判断的全部依据。

2026 年 Iksanov–Kotelnikova 已在 Probability Surveys 发表无限伯努利和的精确质量与尾部理论，比较使用完整作者 v2；这些静态结论及 q-乘积不算本文首创。[6] 本项目新增部分定位于由原始迟到分布条件导出的连续依赖过程与联合极限。

2026 年 Della Corte–Mandjes 预印本已取得全文：其主定理和工作量应用研究多个独立流的经验均值、固定时间范围的路径大偏差，极限参数不同。[5] De Turck–Fiems 的出版社摘要和公开附录已检查，但正文 Theorem 2 未取得；这项访问限制仍保留。[4] 因此，只能说在已核验材料中未找到等价的完整结论，不能保证全球首创。

本轮交付后的形式化任务必须保持全文范围，不能把尚待形式化的证明移入额外假设。

### 主要文献

1. Araman–Glynn，Operations Research 73(5):2567–2571；2024 年在线、2025 年卷期。[DOI 10.1287/opre.2023.0039](https://doi.org/10.1287/opre.2023.0039)。
2. Araman–Chen–Glynn–Xia，Queueing Systems 100:61–91 (2022)。[DOI 10.1007/s11134-021-09732-9](https://doi.org/10.1007/s11134-021-09732-9)。
3. Lancia–Guadagni–Ndreca–Scoppola，Mathematical Methods of Operations Research 88:475–493 (2018)。[DOI 10.1007/s00186-018-0643-3](https://doi.org/10.1007/s00186-018-0643-3)。
4. De Turck–Fiems，Queueing Systems 110:39 (2026)。[DOI 10.1007/s11134-026-10000-x](https://doi.org/10.1007/s11134-026-10000-x)。
5. Della Corte–Mandjes，[arXiv:2607.12666](https://arxiv.org/abs/2607.12666) (2026)，已检查 v1 全文。

6. Iksanov–Kotelnikova，Probability Surveys 23:428–483 (2026)。[DOI 10.1214/26-PS40](https://doi.org/10.1214/26-PS40)，比较使用 [arXiv v2 全文](https://arxiv.org/html/2602.08093v2)。
