# 阅读说明

对应[公开论文](paper.md)。

本导读面向具有随机过程基础的硕士、博士读者，解释主要问题、精确定理与证明结构。全部假设、完整证明和详细文献比对，以同目录英文全文 *Relaxation constraints on entropy skewness in reversible-gated diffusion*（`manuscript.en.md`）为准。

# 1. 问题：均值与噪声之外，还需要什么？

考虑理论化学中的构象门控图景：一个处于平衡态的内部坐标改变受驱动输运的迁移率。内部坐标本身可逆，但它的记忆使输出熵流具有相关增量。问题是：已知平均耗散和长期噪声，能否限制熵流的第三累积量？答案是，这两项信息不足；加入门控弛豫速率，才得到可达到极限的锐界。

这里必须区分三个量。第三累积量为
$\kappa_3(S_t)=\mathbb E(S_t-\mathbb ES_t)^3$；长期速率为
$C_3=\lim_{t\to\infty}\kappa_3(S_t)/t$；通常所说的标准偏度则是

$$
\operatorname{Skew}(S_t)=
\frac{\kappa_3(S_t)}{\kappa_2(S_t)^{3/2}}.
$$

第三累积量与标准偏度同号，但数值、量纲和长期标度不同。

| 符号 | 含义 |
|---|---|
| $\sigma=C_1 \gt 0$ | 平均熵产生速率 |
| $W=C_2-2\sigma \gt 0$ | 门控贡献的额外长期方差速率 |
| $\gamma \gt 0$ | 自主可逆门控生成元的实际 $L^2$ 谱隙 |
| $\lambda \gt 0$ | 特定活动量本征模式的衰减率，通常可大于 $\gamma$ |

谱隙意味着所有均值为零的门控观测量满足
$\|P_tu\|_2\le e^{-\gamma t}\|u\|_2$。仅测得一个观测量指数衰减，一般不能据此认定全谱隙。

从数据角度，$\sigma$ 来自均值斜率，$W$ 来自长期方差斜率扣除 $2\sigma$。二者压缩了统计信息，却没有指定记忆如何分布在不同时间尺度上。$\gamma$ 则约束最慢扰动的回归。主定理说明需要补充哪种弛豫信息，并不声称只凭一条熵流记录就能辨识隐藏门控的谱隙。

# 2. 模型与随机时钟

设 $Y_t$ 是从不变分布 $\pi$ 出发的保守可逆 Markov 门控，活动量满足
$0 \lt  a_{\min}\le a\le a_{\max} \lt  \infty$。取独立 Brownian 噪声，令圆周上的受驱动坐标具有连续提升

$$
dX_t=a(Y_t)dt+\sqrt{2a(Y_t)}\,dB_t,
\qquad \sigma=\mathbb E_\pi a.
$$

坐标初态均匀，所有变量在时间反演下为偶变量。按温度和驱动力归一化后，总稳态路径熵是 $S_t=X_t-X_0$，包括绕圈数。门控的路径律可逆，驱动坐标的正反路径似然比为 $e^{S_t}$；因此这里研究的是完整熵产生。

门控可逆并不意味着逐路径热交换恒为零。用势能表示时，其介质熵与系统熵的端点项相互抵消；单取其中一项便不是本文的总熵。圆周坐标同样必须采用连续提升，直接相减两个模圆周位置会漏掉绕圈贡献。

定义随机时钟 $A_t=\int_0^t a(Y_s)ds$，则

$$
S_t\mid Y_{[0,t]}\sim N(A_t,2A_t),
\qquad K_{S_t}(z)=K_{A_t}(z+z^2).
$$

于是

$$
\kappa_1=\sigma t,\qquad
\kappa_2=2\sigma t+\operatorname{Var}A_t,\qquad
\kappa_3=6\operatorname{Var}A_t+\kappa_3(A_t).
\tag{1}
$$

时钟的不对称波动可以压过正的方差项。负第三累积量仍满足详细涨落定理
$p_t(s)=e^sp_t(-s)$，以及
$K_{S_t}(z)\ge\sigma t(z+z^2)$。解析函数之间的整体大小关系不要求各阶 Taylor 系数分别同序。

正平均熵指定平均耗散的方向，并不规定围绕均值的尾部不对称性。慢门控使迁移率在较长区间保持相近值，活动量的非对称分布因而可以积累为时钟的三阶相关。白噪声输出的独立增量假设在此失效，所以其累积量限制 [8] 不能直接用于这种相关输出。

# 3. 主定理：固定实际谱隙的锐界

**定理。** 在上述稳态、有界严格正活动量及可逆谱隙条件下，各阶速率
$C_n=\lim_{t\to\infty}\kappa_n(S_t)/t$，$n=1,2,3$，存在。对于非恒定活动量，

$$
C_1=\sigma,\qquad C_2=2\sigma+W,
\qquad
\boxed{C_3\ge
6W+\frac{3W^2}{2\sigma}-\frac{3\sigma W}{\gamma}.}
\tag{2}
$$

每个严格正模型实际取严格不等号。但对任意指定的 $\sigma,W,\gamma \gt 0$，右侧都是精确下确界；在固定闭环面上的光滑扩散中即可逼近，并且每个成员的三项约束都精确成立。

因而，在固定约束的模型类中，存在负 $C_3$ 的充要条件是

$$
\boxed{\gamma \lt  \frac{2\sigma^2}{4\sigma+W}.}
\tag{3}
$$

这是长期速率的存在性相图：条件成立时有模型可实现负值，并非该区间内每个模型都取负值。边界上各严格正模型仍有 $C_3 \gt 0$，但下确界为零。

## 两步证明

**第一步：把动态相关积分化为 Poisson 方程。** 令

$$
g=a-\sigma,\qquad h=(-L)^{-1}g
=\int_0^\infty P_sg\,ds,\qquad
W=2\langle g,h\rangle.
$$

可逆性与 Markov 性给出三时相关
$\mathbb E[g(Y_0)g(Y_u)g(Y_{u+v})] =\langle P_ug,gP_vg\rangle$。谱隙控制积分尾部；积分六种时间排序，再用式（1），得到

$$
C_3=6W+6\mathbb E[gh^2].
\tag{4}
$$

**第二步：结合正活动量与弛豫约束。** 因 $\mathbb Eh=0$ 且 $-Lh=g$，有

$$
\mathbb E[ah^2]\ge\frac{(\mathbb E[ah])^2}{\mathbb Ea}
=\frac{W^2}{4\sigma},\qquad
\mathbb E[h^2]\le\frac{\langle h,-Lh\rangle}{\gamma}
=\frac{W}{2\gamma}.
$$

将 $\mathbb E[gh^2]=\mathbb E[ah^2]-\sigma\mathbb E[h^2]$ 代入式（4）即得结论。若加权 Cauchy 不等式取等，严格正性迫使 $h$ 为常数，从而 $W=0$；这解释了非平凡模型为何只能逼近锐界。

这两步没有要求活动量是本征函数。一般情况下，$h$ 汇集全部弛豫模式，不能用活动量的瞬时第三中心矩替代 $\mathbb E[gh^2]$。只有在单模情形中，$h=g/\lambda$，动态三阶量才简化成瞬时第三矩的时间缩放。

# 4. 单模活动量的全部时间曲线

若进一步有 $P_tg=e^{-\lambda t}g$，记
$v=\mathbb Eg^2$、$m_3=\mathbb Eg^3$、$W=2v/\lambda$，并定义

$$
f(x)=x-1+e^{-x},\quad
j(x)=x-2+(x+2)e^{-x},\quad
q=-\frac{m_3}{2v\lambda}.
$$

全部有限时间曲线为

$$
\begin{aligned}
\kappa_1(S_t)&=\sigma t,\\
\kappa_2(S_t)&=2\sigma t+\frac W\lambda f(\lambda t),\\
\kappa_3(S_t)&=\frac{6W}\lambda
\big[f(\lambda t)-qj(\lambda t)\big].
\end{aligned}
\tag{5}
$$

标准偏度由上述第三式除以第二式的 $3/2$ 次幂得到。关键是 $j/f$ 在正半轴上从零严格增至一：其导数分子的精确表达式为
$e^{-x}(2\cosh x-2-x^2) \gt 0$。因此：

- $q\le1$：所有正时间的第三累积量均为正。
- $q \gt 1$：恰有一次从正到负的变号，变号时刻满足 $f(\lambda t)=qj(\lambda t)$。例如 $q=2$ 时，$\lambda t\approx2.1491258$。

长期有 $C_3=6W(1-q)$。当 $q\ne1$ 时，标准偏度按 $t^{-1/2}$ 衰减，系数为 $C_3/(2\sigma+W)^{3/2}$；在临界值 $q=1$，第三累积量趋于正数 $6W/\lambda$，标准偏度则按 $t^{-3/2}$ 衰减。这也说明零长期速率不等于有限时间第三累积量恒为零。

已知非负变量矩不等式给出
$m_3\ge v^2/\sigma-\sigma v$，故
$q\le q_{\max}=\sigma/(2\lambda)-W/(4\sigma)$。在光滑单模类中，精确的有限时间下确界是

$$
\boxed{\inf\kappa_3(S_t)=\frac{6W}\lambda
\big[f(\lambda t)-q_{\max}j(\lambda t)\big].}
\tag{6}
$$

同一个模型族同时逼近全部时间的下包络，且整条均值、方差曲线保持不变。若 $q_{\max} \gt 1$，令
$f(x_*)=q_{\max}j(x_*)$、$\tau_*=x_*/\lambda$。所有成员在 $0 \lt  t\le\tau_*$ 均为正；每个 $t \gt \tau_*$ 都有成员实现负值。这个最早变号时间的下确界不可达到。上述完整时间结论依赖单模条件，不能直接推广到一般多模门控。

# 5. 为什么光滑锐性真的固定了实际谱隙？

构造的难点是既精确匹配活动量矩，又排除比活动量更慢的隐藏模式。取光滑正偶密度 $\rho$，记 $\mu=\int\cos\theta\rho$，定义

$$
H(\theta)=\int_0^\theta(\cos u-\mu)\rho(u)du,
\quad K=\frac{\lambda H}{\rho\sin\theta},
\quad L=\rho^{-1}\partial_\theta(K\rho\partial_\theta).
$$

单次变号保证 $H \gt 0$ 于 $(0,\pi)$；端点的奇函数商可光滑延拓，且
$K(0)=\lambda(1-\mu)$、$K(\pi)=\lambda(1+\mu) \gt 0$。于是
$L(\cos\theta-\mu)=-\lambda(\cos\theta-\mu)$。

取 Poisson 核混合
$\rho=pP_r(\theta)+(1-p)P_r(\theta-\pi)$，其中
$P_r=(1-r^2)/[2\pi(1-2r\cos\theta+r^2)]$。令
$R=v/\sigma^2$、$M=(1-R)/(1+R)$，取小参数 $\eta \gt 0$：

$$
r=\sqrt{1-\eta^2},\quad \mu=M-\eta,\quad
p=\tfrac12(1+\mu/r),\quad
w=(1+r^2)/2-\mu^2,\quad
a=\sigma+\sqrt{v/w}(\cos\theta-\mu).
$$

这些选择精确固定均值、方差和本征衰减率。恒等式
$w-R(1+\mu)^2=2\eta-(3/2+R)\eta^2 \gt 0$
保证 $a \gt 0$，而 $\eta\downarrow0$ 时
$m_3\to v^2/\sigma-\sigma v$。

实际谱隙还需要完整谱分析。反射对称性将圆周谱分成区间 Neumann 偶扇区与 Dirichlet 奇扇区。$\cos\theta-\mu$ 在半圆恰有一个零点，Sturm 节点定理 [7] 将其识别为偶扇区第一正模式。奇扇区的加权端点 Cauchy 估计给出

$$
\lambda_{D,1}\ge B_\delta^{-1},\qquad
B_\delta=\int_0^\pi\rho(\theta)
\min\left\{\int_0^\theta\frac{du}{K\rho},
\int_\theta^\pi\frac{du}{K\rho}\right\}d\theta
=O(\delta),\quad \delta=1-r.
$$

故奇扇区最低特征值趋于无穷。对所有充分小参数，整个门控的实际谱隙精确等于 $\lambda$，而非仅在极限上相等。置 $\lambda=\gamma$ 即闭合式（2）的光滑锐性。每个模型均一致椭圆，但整个逼近族不共享统一的椭圆性常数。

静态矩界的等号由含零点的二点活动量律实现，但这并非所要求的光滑正模型。仅写出二态跳跃过程，或者仅把二点律平滑化，都不足以固定动力学谱隙。上述逆构造锁定可观测本征值，扇区估计再排除更慢模式；正是二者共同保证了受约束光滑实现。

# 6. 直接针对期望占时比例的反例

Manikandan 等讨论了一个独立问题：稳态熵流在自身均值上方的期望占时比例是否总小于一半 [1]？第三累积量的符号不能单独回答它。

取单位球面上生成元为 $\varepsilon\Delta$ 的平稳 Brownian 门控，令
$Y=1-U_z^2$、$a=1/3+Y$。此时
$\mathbb EY=2/3$、$\operatorname{Var}Y=4/45$、$\sigma=1$，活动量模式衰减率为 $6\varepsilon$，而门控实际谱隙为 $2\varepsilon$。定义

$$
T_+(T)=\frac1T\int_0^T\mathbf1_{\{S_s \gt s\}}ds.
$$

取有限参数 $\varepsilon=2^{-36}$、$T=2^{20}$，可严格证明

$$
\boxed{\mathbb ET_+(T) \gt \frac{817}{1600} \gt \frac12.}
\tag{7}
$$

证明分别控制初始门控、观测期间的门控漂移和高斯噪声。用 $\delta=1/16$ 及积分后的 Chebyshev、高斯尾界，有

$$
\mathbb ET_-(T)
\le1-\sqrt{13/48}+\frac1{240}+\frac1{192}
 \lt  \frac{783}{1600}.
$$

等于均值的占时在期望上为零，故两侧期望比例之和为一。式（7）是**时间比例的期望**，并非多数轨迹的概率，也不解决全局最大值出现时刻的另一猜想。大时间尺度分离提供数学见证，没有赋予它实验参数的含义。

其直观来源是门控初态具有 $\mathbb P(Y_0 \gt 2/3)=1/\sqrt3 \gt 1/2$，尽管均值仍为 $2/3$。较慢门控保持初始漂移偏向，较长观测窗口降低高斯噪声的相对影响。证明使用有限参数的不等式，不需要把冻结门控极限与长时间极限交换。

# 7. 已有工具、候选增量与适用边界

随机扩散率、熵时钟、负熵偏度、加性泛函预解算子展开，以及非负变量的第三矩界，均有先例 [2–6]。本研究的候选增量是：在可逆门控类中确定受 $\sigma,W,\gamma$ 约束的动态下确界；在光滑闭环面上精确保持实际谱隙和统计约束；给出完整有限时间可实现包络，并以独立估计直接反转期望占时结论。它不把已有静态不等式或负偏度现象本身作为首创。

弛豫信息确有必要：光滑门控可在固定 $C_1=\sigma$、$C_2=2\sigma+W$ 时使 $C_3\to-\infty$，同时实际门控谱隙趋零。这一族固定的是长期速率，并不固定整条有限时间方差曲线。

所有结论限定于自主可逆门控、独立驱动噪声、稳态初值和有界正活动量。它们不直接覆盖受驱动坐标的反馈、不可逆隐藏门控、相关噪声、非稳态制备或欠阻尼奇变量；也未给出经过参数标定的具体分子机制。一般谱隙定理只限制长期第三累积量速率，完整受驱动系统的谱隙并未被认定为 $\gamma$。

# 精选参考文献

1. Manikandan 等，*Physical Review Research* **4**, 043067 (2022)，尤其 §III。DOI：[10.1103/PhysRevResearch.4.043067](https://doi.org/10.1103/PhysRevResearch.4.043067)。
2. Wang、Chen，*Physical Review E* **106**, 024112 (2022)。DOI：[10.1103/PhysRevE.106.024112](https://doi.org/10.1103/PhysRevE.106.024112)。
3. Pigolotti 等，*Physical Review Letters* **119**, 140604 (2017)。DOI：[10.1103/PhysRevLett.119.140604](https://doi.org/10.1103/PhysRevLett.119.140604)。
4. Salazar，*Physical Review E* **106**, L042101 (2022)。DOI：[10.1103/PhysRevE.106.L042101](https://doi.org/10.1103/PhysRevE.106.L042101)。
5. Lezaud，*ESAIM: Probability and Statistics* **5**, 183–201 (2001)。DOI：[10.1051/ps:2001108](https://doi.org/10.1051/ps:2001108)。
6. Meer、Weeks，*PLOS ONE* **19**, e0297862 (2024)。DOI：[10.1371/journal.pone.0297862](https://doi.org/10.1371/journal.pone.0297862)。
7. Teschl，*Ordinary Differential Equations and Dynamical Systems*，AMS (2012)，§5.5，定理 5.17。[作者版本](https://radon.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf)。
8. Delvenne、Van Brandt，*Physical Review Letters* **134**, 237101 (2025)。DOI：[10.1103/jqsx-ycjv](https://doi.org/10.1103/jqsx-ycjv)。
