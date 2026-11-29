# 研究回答了什么问题

对应[公开论文](paper.md)。

本项目选择超导方向，研究一类由双约瑟夫森结构成支路的静态二极管阵列。研究问题是：**在总约瑟夫森能量固定时，把反向临界电流压得越来越小，最多还能保留多少正向临界电流？**

已有研究提供了这类支路的电流核、相位与权重设计方法，以及提高整流不对称性的构造。本项目把总资源固定，并对所有有限、非负权重、任意相位的同参数阵列建立统一上界，再给出具有匹配渐近行为的构造。比较对象与查新边界见英文稿第1.3节及项目查新记录。[B23, S22, H23, V25]

最核心的结果是：在这个明确限定的理想模型中，**固定的不平衡与完全平衡存在截然不同的资源代价**。只要各支路内部保留任意固定非零不平衡，逼近理想整流时，可保留电流按指数尺度衰减；完全平衡时则只有线性衰减，并且线性首项系数可以精确确定。

# 模型与符号

每条支路含两个正约瑟夫森能量 $E_1,E_2$，其共同参数为

$$\tau=\frac{4E_1E_2}{(E_1+E_2)^2},\qquad 0 \lt \tau\le1.$$

所有支路具有相同的 $\tau$；支路数量、总能量中的占比和相位偏移可以自由选择。设总能量为 $E_\Sigma$，把它归一化为1。单条支路的无量纲电流为

$$f_\tau(x)=\frac{\tau\sin x}{4\sqrt{1-\tau\sin^2(x/2)}}\qquad(0 \lt \tau \lt 1).$$

有限阵列电流是这些相移函数的非负加权平均：

$$g(x)=\sum_{j=1}^{m}w_j f_\tau(x-\alpha_j),\qquad
w_j\ge0,\quad\sum_jw_j=1.$$

物理电流等于 $E_\Sigma g/\bar\Phi$，其中 $\bar\Phi=\hbar/(2e)$。对非零阵列电流，令

$$A=\sup g,\quad B=-\inf g,\quad
d_\mu=\frac{B}{A},\quad\eta=\frac{A-B}{A+B}=\frac{1-d_\mu}{1+d_\mu}.$$

这里 $A,B \gt 0$，实际反向与正向比值记作 $d_\mu$。整流效率 $\eta$ 指临界电流的不对称性，不是热力学效率。优化时给定容许上限 $0 \lt \delta \lt 1$，要求 $d_\mu=B/A\le\delta$；比值恰等于上限时，$\eta=(1-\delta)/(1+\delta)$。

记 $\mathcal A_\tau(\delta)$ 为满足该上限的有限阵列中，正向归一化电流的上确界。这个优化值未必由某一个有限阵列取得。证明下界时使用了连续测度构造，稿件证明其所需性能能够由有限阵列在保持比值约束的同时逼近；没有声称已求出所有有限 $\delta$ 下的精确最优设计。

# 结果一：固定不平衡产生指数代价

对任意固定 $0 \lt \tau \lt 1$，定义

$$q=\frac{1-\sqrt{1-\tau}}{1+\sqrt{1-\tau}},\qquad
\kappa=-\log q=\operatorname{arcosh}(2/\tau-1).$$

英文稿定理2.1给出

$$\boxed{\lim_{\delta\downarrow0}\delta\log\mathcal A_\tau(\delta)=-\kappa.}$$

这表示

$$\mathcal A_\tau(\delta)=\exp\!\left[-\frac{\kappa+o(1)}{\delta}\right].$$

这是**对数尺度的精确首项**；不能把它读成所有有限 $\delta$ 下均有精确等式 $\mathcal A_\tau=e^{-\kappa/\delta}$，也没有在此确定指数前的精确乘法常数。

若各支路共同的内部能量比为 $r=E_1/E_2\ne1$，则 $\kappa=|\log r|$。因此，不平衡程度直接决定指数中的系数。英文稿同时给出所有 $0 \lt \delta \lt 1$ 有效的显式下界和可选整数参数上界：

$$\frac{(1-q)^2}{32}q^{\lceil1/\delta\rceil+1}
\le\mathcal A_\tau(\delta)
\le\inf_{\substack{N\in\mathbb N,\ N\ge1\\N\delta \lt 1}}
\frac{(N+1)q^{N+1}}{(1-N\delta)(1-q^2)^{3/2}}.$$

上界约束所有允许的非负权重阵列，下界来自确实可以用有限阵列逼近并保持约束的构造。

# 结果二：完全平衡的精确线性首项

完全平衡 $E_1=E_2$ 对应 $\tau=1$。此时单支路能量存在尖点，电流核按右连续约定处理跳跃。对相同资源归一化，定理2.2证明

$$\boxed{\lim_{\delta\downarrow0}\frac{\mathcal A_1(\delta)}{\delta}=2.}$$

更具体地，当 $0 \lt \delta \lt 1/(\sqrt2\pi)$ 时，

$$\frac{2\delta}{(1+\delta)^2+2\pi^2\delta^2}
\le\mathcal A_1(\delta)
\le\frac{2\delta}{1-2\pi^2\delta^2}.$$

下界对全部 $0 \lt \delta \lt 1$ 有效；该分式上界只在上述较小区间使用。另有全域上界 $\mathcal A_1\le1/2$。

二次研究把最初稿中的线性阶估计推进到精确系数2。证明中使用的正测度逆判据与经典平面凸几何中的曲率测度条件等价，已经明确归属给既有数学工具；它本身不作为独立原创成果。新的主张集中在本资源目标的尖锐定律及有限阵列实现。[HHL14, L97]

# 对资源需求意味着什么

若要求固定正向物理电流 $J \gt 0$，所需总约瑟夫森能量的下确界为

$$E_{\inf}(\delta)=\frac{\bar\Phi J}{\mathcal A_\tau(\delta)}.$$

因此，固定不平衡时

$$\lim_{\delta\downarrow0}\delta\log\frac{E_{\inf}(\delta)}{\bar\Phi J}=\kappa,$$

而完全平衡时

$$\lim_{\delta\downarrow0}\frac{\delta E_{\inf}(\delta)}{\bar\Phi J}=\frac12.$$

这说明提高临界电流不对称性和保持可用正向电流是两个需要同时计算的目标。任意整体放大支路能量可以放大电流，却不能改善单位总资源的最优性能。

| 情形 | 最优归一化正向电流 | 固定目标电流的资源尺度 |
|---|---|---|
| 固定 $0 \lt \tau \lt 1$ | $\exp[-(\kappa+o(1))/\delta]$ | 指数增长，指数系数为 $\kappa$ |
| 精确 $\tau=1$ | $2\delta+o(\delta)$ | $\bar\Phi J/(2\delta)$ 的渐近尺度 |

固定资源下的解析上下界

图中绘制的是英文稿的解析上下界，不是最优值的测量结果。左图取 $q=0.5$（$\tau=8/9$），展示 $\delta\log\mathcal A_\tau(\delta)$ 的界；右图取 $\tau=1$，展示 $\mathcal A_1(\delta)/\delta$ 的界。两图横轴向左时 $\delta$ 变小，双侧界分别趋于 $-\log 2$ 与 $2$；虚线标出相应极限。

表中两行分别在固定参数下取极限，不能直接拼接为 $\tau\to1$ 与 $\delta\to0$ 同时发生时的统一过渡公式。

# 证明的主要环节

指数上界来自一个简单约束：非负的 $N$ 阶三角多项式，最大值不超过均值的 $N+1$ 倍。用等距的 $N+1$ 个点求和即可证明。截去电流的高频尾部后，这个约束把整流比与尾部大小联系起来。

指数下界使用已有的 Fejér 多项式思想，按原始电流核的 Fourier 系数反卷积，再通过足够小的振幅保证设计密度非负。稿件另外证明了密度到有限正权阵列的逼近，并预留严格的比值余量。这一步保证优化对象始终是有限阵列。

平衡端点需要不同处理，因为电流核有跳跃。证明先写出其导数测度与零均值原函数的精确关系，由测度非负性限制电流上升斜率，再通过面积估计得到统一上界。匹配构造是一段上升斜坡加一次向下跳跃。离散化时保留原子部分，只离散有界密度，并给出对所有相位一致的误差控制。

英文稿第3节还提炼了一个一般定理：对连续、实值、均值为零且每个正频率系数均非零的周期核，若 $\lim_{n\to\infty}n^{-1}\log|\widehat f_n|=-\kappa$ 且 $0 \lt \kappa \lt \infty$，则同样的固定资源极限为 $\lim_{\delta\downarrow0}\delta\log\mathcal A_f(\delta)=-\kappa$。

# 适用范围与证据层级

本研究使用静态、经典、可忽略电感和充电能的模型，每条支路始终取静态能量最小解，允许任意有限支路数及自由相位选择。它没有计入相位控制硬件成本，也没有保证无限细分后每条极弱支路在真实器件中仍可采用经典近似。

结论不覆盖任意混合的支路参数、主动驱动、温度与噪声平滑、任意电路网络或实验可实现功率。对真实器件的判断需要重新纳入相应约束。

配套英文稿给出解析证明；复现脚本检查系数、代数恒等式、正权构造和有限阵列误差，并绘制理论界。数值核对用于发现实现和归一化错误，不替代定理证明。内部独立审查的版本与结果见项目审查文件。

** 本项目未申请外部同行评审或公开发布。

# 参考来源

本文方括号标识与配套英文稿一致。完整 DOI、读取版本和逐项差异见 `SOURCES.json` 与 `NOVELTY_AUDIT.md`。

- [B23] Bozkurt 等，*Double-Fourier engineering of Josephson energy-phase relationships applied to diodes*，SciPost Physics 15, 204 (2023)，DOI: 10.21468/SciPostPhys.15.5.204。
- [S22] Seoane Souto、Leijnse、Schrade，*The Josephson diode effect in supercurrent interferometers*，Physical Review Letters 129, 267702 (2022)，DOI: 10.1103/PhysRevLett.129.267702。
- [H23] Haenel、Can，*Superconducting diode from flux biased Josephson junction arrays*，读取 arXiv:2212.02657v1。
- [V25] Hovhannisyan，*Intrinsic nonreciprocity in asymmetric Josephson junctions with non-sinusoidal current-phase relations*，Physical Review Research 7, 023279 (2025)，DOI: 10.1103/v41v-1qjw。
- [HHL14] Harrell、Henrot、Lamboley，*On the local minimizers of the Mahler volume*，arXiv:1104.3663v2，第3.1节。
- [L97] Lonke，*On zonoids whose polars are zonoids*，arXiv:math/9707210v1，导言与第2节。
