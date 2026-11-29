# 中文导读

对应[公开论文](paper.zh.md)。

## 摘要

对未知分布的在线共形预测，取漏报目标 $\alpha=1/2$ 和累计误差走廊 $[-\sqrt t/2,\sqrt t/2]$。设 $C_*=\lim_{T\to\infty}M_T/\sqrt T$ 为最优最坏风险首项。本文给出严格区间

$$
 1.03457\le C_*\le 1.05114 .
$$

梯度网格用于构造候选价值函数。对每个时空单元作向外整数舍入，计算 Bellman 残差上下界。最后用反射扩散验证，同时计入初值失配、有限时域尾部与控幅截断。

## 1. 固定区间控制问题

Gui、Barber、Ma [1] 提出在线覆盖约束问题。同仓库的变分极限与抛物求值稿 [2, 3] 把临界首项归结为反射控制。本文使用这两项结论。记 $\sigma=\sqrt{\alpha(1-\alpha)}=1/2$。将过程的空间和控制分别除以 $\sigma$，走廊变成 $[-1,1]$，无量纲的截断控制限制为 $|v|\le 4$。

令 $g(v)=\mathbb E|Z-v|$，其中 $Z$ 为标准正态，$g_0=\sqrt{2/\pi}$，
$h(p)=\min_{|v|\le4}(g(v)+pv)$。这里 $h$ 始终指控幅为 4 的函数。
设 $w(r,x)$ 为起点 $x$、时域 $r$ 的截断最优值。状态过程满足

$$
 dX_s=(v_s-X_s/2)\,ds+dB_s+dL_s-dU_s .
$$

$L,U$ 只在各自边界增长。费用为 $\int_0^r e^{s/2}g(v_s)\,ds+\int_0^r e^{s/2}(dL_s+dU_s)$。
相应 Bellman 方程为

$$
 w_r=\tfrac12 w_{xx}-\tfrac x2 w_x+\tfrac12 w+h(w_x),\quad
 w_x(r,\pm1)=\pm1,\quad w(0,x)=0 .
$$

写 $\widehat C_4=\lim_{r\to\infty}e^{-r/2}w(r,0)$。由 [3]，
$0\le \widehat C_4-C_*/\sigma\le2(g(4)-4)\le2e^{-8}$。
最后一步来自 $g(v)=g_0 e^{-v^2/2}+v(2\Phi(v)-1)$ 对 $v\ge0$ 成立。

为控制有限时域误差，令 $\overline w(r)$ 为 $w(r,\cdot)$ 对截断标准正态密度的平均。
[3] 给出

$$
 \widehat C_4-e^{-R/2}\overline w(R)
 =e^{-R/2}\widehat c_{\mathrm{K}}
  +\int_R^\infty e^{-r/2}\overline{h(w_x(r,\cdot))}\,dr .
$$

其中 $\widehat c_{\mathrm{K}}=e^{-1/2}/\int_0^1 e^{-x^2/2}\,dx\le1$。梯度解奇对称，且在半区间非负，绝对值至多 1。因此 $0\le\overline w(R)-w(R,0)\le1$。由 $0\le h(p)\le g_0\le1$（$|p|\le1$），得

$$
 0\le \widehat C_4-e^{-R/2}w(R,0)\le4e^{-R/2}.
 \qquad\text{(1)}
$$

## 2. 由候选梯度得到价值上下界

取半区间上任意连续分片双线性函数 $P(r,x)$，$0\le P\le1$，左端为 0，右端为 1，然后延拓成奇函数。令

$$
 \Psi(r,x)=\int_0^x P(r,y)\,dy,\qquad
 \mathcal Q=\tfrac12P_x-\tfrac x2P+\tfrac12\Psi+h(P)-\Psi_r.
$$

在每个时间单元内，设常数 $q^-,q^+$ 分别对该时间单元内所有空间单元中的 $\mathcal Q$ 给出上下界。因 $\mathcal Q$ 为偶函数，核对半区间即可。
令 $a_\pm'=a_\pm/2+q^\pm$，$a_-(0)=-\max_x\Psi(0,x)$，$a_+(0)=0$。于是候选函数 $V_\pm=a_\pm+\Psi$ 具有原问题的边界斜率，初值分别不大于和不小于零。

对 $e^{s/2}V_\pm(R-s,X_s)$ 作 Itô 展开，并加回费用。边界反射项抵消，剩余的漂移除以 $e^{s/2}$ 为

$$
 \mathcal Q-q^\pm+g(v)+vP-h(P).
$$

对于下界，任意可行控制使此项非负。对于上界，选取 $v$ 为 $h(P)$ 的唯一极小点，使第二组项为零，第一组项非正。该反馈有界且对状态 Lipschitz。一般化 Itô 公式适用，因为时间分片有限，空间一阶导连续而二阶导在每片内有界；连续扩散的占用时间公式保证每个空间分割点的 Lebesgue 占时为零，也包括反射边界。可对空间导数平滑后取极限，反射项由一阶导的一致收敛保持。终值不等式和鞅均值为零给出 $V_-(R,0)\le w(R,0)\le V_+(R,0)$。因此

$$
 -\max_x\Psi(0,x)+\int_0^R e^{-r/2}q^-(r)\,dr
 \le e^{-R/2}w(R,0)
 \le \int_0^R e^{-r/2}q^+(r)\,dr .
 \qquad\text{(2)}
$$

## 3. 时空单元的残差界

设空间单元宽度为 $b=1/N$，时间单元宽度为 $d$。$P$ 的四个角点值记为 $p_{00},p_{01},p_{10},p_{11}$，第一个下标为时间。设 $D_i=p_{i1}-p_{i0}$。
沿当前单元的内部取 $\mathcal Q$ 的四个角点值。角点的 $P_x$ 与 $\Psi_r$ 使用该单元内的导数迹。

写 $\mathcal Q=A+h(P)$。$A$ 对时间是仿射的，对空间是二次的，其空间二阶导为 $-P_x/2-P_{rx}$。故 $A$ 与四角点双线性插值的绝对差至多

$$
 \eta=\frac b8\left[\tfrac12\max(|D_0|,|D_1|)+\frac{|D_1-D_0|}{d}\right].
$$

这来自一维插值误差 $b^2\sup|A_{xx}|/8$。对 $h(P)$，凹性给出它不小于四角点 $h$ 值的双线性插值。记 $\Delta p$ 为四个角点值跨度，$\Delta v$ 为该跨度内极小控制值的任何上界跨度，则此插值缺口至多 $\Delta p\,\Delta v/4$。事实上，若 $Y$ 是双线性权重下的随机角点值，$\mu=\mathbb E Y$，则以 $h'(\mu)$ 为切线分别估计 $Y\le\mu$ 和 $Y\ge\mu$，得到

$$
 h(\mu)-\mathbb E h(Y)\le \Delta v\,\mathbb E(Y-\mu)_+ .
$$

若 $a\le Y\le b'$，凸性把最后的期望上界为 $(b'-\mu)(\mu-a)/(b'-a)\le (b'-a)/4$，跨度为零时缺口为零。
综上，每个单元内 $\mathcal Q$ 的下界为四角点下界的最小值减 $\eta$，上界为四角点上界的最大值加 $\eta+\Delta p\,\Delta v/4$。逐时间层合并空间单元就得到 (2) 所需的 $q^\pm$。

## 4. 有理证书

程序选择 $R=16$、$N=1536$。时间与梯度分别舍入到 $2^{-24}$、$2^{-26}$ 网格。初值行只有右端点为 1，因此 $\max_x\Psi(0,x)=1/(2N)$。候选梯度行由数值求解器提出。网格行一经量化，下列验证只依赖有理算术。

- 令 $J(v)=2\Phi(v)-1$，在从 0 到 4 的 $2^{-10}$ 网格上对 $J(v)$ 和 $g(v)$ 作整数上下舍入。用 Machin 恒等式和反正切交错级数夹住 $\pi$，然后夹住 $g_0$。用指数交错级数构造 $e^{-v^2/2}$ 与 $\int_0^v e^{-y^2/2}\,dy$ 的有理上下界，保留到第 50 项，下一项控制余量。对全部所用指数参数，余项从该处开始单调减小。
- 对 $0\le p\le1$，用单调的 $J$ 表夹住 $v_*=\min(4,J^{-1}(p))$，端点 $p=1$ 按饱和处理。若 $v_-\le v_*\le v_+$，则 $g(v_-)-p v_-$ 是 $h(p)$ 的上界，差距至多 $(v_+-v_-)(p-J(v_-))_+$。这来自目标导数 $J(v)-p$ 单调。负反馈在正半轴为 $-v_*$，网格单元只需查询角点的范围。
- 逐单元核对角点值、插值余量和斜率范围的整数外舍入。按 $2(e^{-r_0/2}-e^{-r_1/2})$ 乘相应时间层的残差区间，指数同样使用有理交错界。这些权重固定为正，带符号乘积按区间端点选取。

复现检查覆盖 1015 个时间单元。程序将 (2) 左端减去 $2e^{-8}$，右端加上 $4e^{-8}$，最后乘 $\sigma=1/2$。证书将结果再向外舍入到 $10^{-5}$，得到 $[103457,105114]/10^5$。
本结果使用 [3] 已证明的解析归约，并额外覆盖该稿留出的时空离散误差。

## 参考文献

1. Yu Gui, Rina Foygel Barber, Cong Ma. *The cost of enforcing long-run coverage: a phase transition in online conformal prediction*. arXiv:2611.21542, 2026. <https://arxiv.org/abs/2611.21542>
2. 本仓库案例《临界在线共形预测的精确渐近变分极限》。
3. 本仓库案例《临界共形预测首项的固定区间抛物方程求值》。
4. Lars Grüne, Peter M. Dower. *Hamiltonian based a posteriori error estimation for Hamilton-Jacobi-Bellman equations*. 2018. <https://epub.uni-bayreuth.de/id/eprint/3578/>
