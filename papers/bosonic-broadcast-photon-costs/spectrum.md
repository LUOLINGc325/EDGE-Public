# 小热扩散的共用低惊奇谱

[返回正文](paper.md) · [附录目录](README.md)

本附录取 $v_B/\eta_B=v_C/\eta_C=b_0$，沿用[正文](paper.md)的行记号。$T=\log(\eta_B/\eta_C)$，$\eta_t=\eta_B e^{-t}$，$a_t=\eta_t(x+b_0)$，$s=\sqrt{\log n/n}$。

承接 [反序噪声](order.md) 中的 $\rho=\rho_{t,u}$、条件态 $\rho_Y$ 和固定内区间 I。这里 $\Delta_t=\partial_u v_t(u)=O(s)$。目标是在内部某候选 $t_n$，把 L 的高接受低惊奇阈值传到 H。

## 1　带任意有界谱权的分数平方

令 $\mathcal K=L^2(p;{\cal H})$，其中 $\mathcal H$ 是 n 模空间，$\Psi:\mathcal K\to{\cal H}$ 由 $\Psi^\dagger g(Y)=\sqrt{\rho_Y}\,g$ 定义，故 $\Psi\Psi^\dagger=\rho$、$\|\Psi\|_2=1$。令 $M_j$ 在 $\mathcal K$ 上乘 $\mu_{j,Y}$，于是
$\|\sum_j M_j^\dagger M_j\|_\infty=O(n)$。把 [反序噪声§3](order.md) 的均方界写成

$$
 B_j=a_j+(a+z)Z_j,\quad
 E_j=B_j\Psi-\Psi M_j,\quad C_j=B_j^\dagger\Psi-\Psi M_j^\dagger,\qquad
 \int_{t,u,z}\sum_j(\|E_j\|_2^2+\|C_j\|_2^2)=o(n)                  \tag{Q1}
$$

对固定内谱区间 $z\in[\varepsilon,1-\varepsilon]$ 成立。公共分数可先用均态谱的有限投影压缩，利用 [微分与连续性](translation-calculus.md) 取加权 Hilbert–Schmidt 极限，不需要 $Z_j$ 是有界算子。所有 $Z_j\Psi$、$Z_j^\dagger\Psi$ 的平方范数和在内谱区间为 $O(n)$，由环境的 $N$ 上界及 $z,1-z$ 离零。后续交叉项可按 t,u,z 积分后用 Cauchy–Schwarz。

把 $Z_j\Psi$ 换成 $(\Psi M_j-a_j\Psi)/(a+z)$。由 (Q1) 差的 Gram 和在迹范积分意义下是 $o(n)$。展开后的首项 $\Psi^\dagger N_{\mathrm{tot}}\Psi$，由 反序噪声 (R3) 第一式等于
$n(a+\eta_t d)\Psi^\dagger\Psi+o_{\|\cdot\|_1}(n)$。交叉项
$\sum_j\Psi^\dagger a_j^\dagger\Psi M_j$ 等于
$n\eta_t d\Psi^\dagger\Psi+o_{\|\cdot\|_1}(n)$。为此逐标签把
$\sum_j a_j^\dagger\Psi M_j$ 看作 $a^\dagger(\mu_Y)\sqrt{\rho_Y}$ 的列，再替换为 $\|\mu_Y\|^2\sqrt{\rho_Y}$。反序噪声 (R3) 第三式及对易项，给所需 $o(n)$ 的 Hilbert–Schmidt 误差，乘 $\Psi^\dagger$ 不变阶。另外 $\|\mu_Y\|^2$ 可由 (R3) 第二式换为 $n\eta_td$。另一交叉项取伴随。

最后的二次项有

$$
 \sum_j M_j^\dagger\Psi^\dagger\Psi M_j
       =\Psi^\dagger\Psi\sum_j M_j^\dagger M_j+o_{\|\cdot\|_1}(n)
       =n\eta_td\Psi^\dagger\Psi+o_{\|\cdot\|_1}(n).
$$

第一次交换的差是 $-\sum_j E_j^\dagger\Psi M_j+\Psi^\dagger\sum_j C_jM_j$。第一项用
$(\sum\|E_j\|_2^2)^{1/2}(\sum\|\Psi M_j\|_2^2)^{1/2}$，第二项用
$\|\Psi\|_2 (\sum\|C_j\|_2^2)^{1/2}\|\sum M_j^\dagger M_j\|_\infty^{1/2}$。按积分，两项均 $o(n)$。第二次换为常数由振幅集中。故

$$
 \sum_j(Z_j\Psi)^\dagger(Z_j\Psi)
       =\frac{na}{(a+z)^2}\Psi^\dagger\Psi+o_{\|\cdot\|_1}(n).
$$

用 $Z_j^\dagger$ 时以 $a_j^\dagger$ 展开，$N_{\rm tot}$ 换成 $N_{\rm tot}+n$，其它两交叉方和共轭交换同样处理，系数 a 换为 $a+1$。由极分解 $\Psi=\sqrt\rho\,V$，可乘任意谱权 $h(\rho)$、$\|h\|\le1$，得到

$$
 \operatorname{Tr}\rho h(\rho)\sum_j[(1-z)Z_j^\dagger Z_j+z Z_jZ_j^\dagger]
       =\frac{n}{a+z}\operatorname{Tr}\rho h(\rho)+o(n)              \tag{Q2}
$$

在 t,u,z 的积分绝对误差意义下，统一于 h。对丢掉的 z 两端，用正温环境上界 $N_\rho(z)\le C$，整个**带权**原平方和为 $nN_\rho(z)$，故积出 $O(\varepsilon n)$。先令 n 大再 $\varepsilon$ 小，(Q2) 适用于全谱 z 区间的积分。

## 2　低惊奇的扩散微分

记 $b=ns$、$D=D(t,u)=n g(v_t(u)+\eta_t x_B')$。取光滑非增 $F:\mathbb R\to[0,1]$，在 $x\le-\kappa'$ 等于 1，在 $x\ge-\kappa'/2$ 等于 0。令

$$
 J(t,u)=\operatorname{Tr}\rho\, F((-\log\rho-D)/b).
$$

在 L，反序噪声 §1 给 $J(t,0)=1-o(1)$ 一致于 t。固定 t 对加噪量 v 作导数，$\partial_v\rho=\mathscr L_D\rho$ 为对称扩散。令 $\lambda_i$ 为 $\rho$ 本征值，$d_{ij}=\sum_\ell|\langle j|a_\ell|i\rangle|^2$、$\nu=(1-z)\lambda_i+z\lambda_j$。则

$$
 \partial_v J=
 \frac1b\sum_{i,j}d_{ij}(\lambda_i-\lambda_j)^2
     \int_0^1
       \frac{[F'-F''/b]((-\log\nu-D)/b)}{\nu}\,dz
 -\frac{D'_v}{b}\operatorname{Tr}\rho F'((-\log\rho-D)/b).           \tag{Q3}
$$

直接地，$\lambda F((-\log\lambda-D)/b)$ 的 $\lambda$ 二导是
$-(F'-F''/b)/(b\lambda)$。在正反成对的扩散跳率上用差商积分即得第一项，显式 D 依赖给第二项。小本征值处该谱函数恒零，每个固定 n 可按 [微分与连续性](translation-calculus.md) 的正热下界、有限能量矩和谱截断使用迹导数。这里的谱函数还可在 $[0,1]$ 作一阶导一致的多项式逼近，令多项式在 0 取零，使其迹收敛。迹类导数上界后即可交换。扩散的绝对谱和由 $N_\rho(z)$ 的积分控制。均态经的是正热标量通道，条件短位移和有限载荷保留固定 n 的解析尾。

将第一项中的 $F''/b$ 丢掉代价 $O(n/b^2)$。把 $F'((-\log\nu-D)/b)$ 替换为

$$
 \frac{(1-z)\lambda_i F'((-\log\lambda_i-D)/b)
                         +z\lambda_jF'((-\log\lambda_j-D)/b)}{\nu}.
$$

逐项误差至多 $C(1+|\log z|+|\log(1-z)|)/b$，由 $F'$ 的 Lipschitz 界和
$x|\log x|$ 在 $[0,1]$ 有界，及 $\lambda_i/\nu\le1/(1-z)$、$\lambda_j/\nu\le1/z$。正温 $N_\rho(z)\le C$ 使总体误差 $O(n/b^2)$。替换后正是 (Q2) 取 $h(\rho)=F'((-\log\rho-D)/b)$ 后对 z 积分并除 b，等于
$n\ell_a\,\operatorname{Tr}\rho F'/b+o(n/b)$，误差在 t,u 的 L¹。因 $x_B'=x+O(s)$、$v_t(u)=v_t+O(s)$，$D'_v=n\ell_a+O(ns)$，两主项抵消。乘 $\Delta_t=O(s)$ 从 u=0 积至 1，有

$$
 \int_I|J(t,1)-J(t,0)|\,dt=o(1).
$$

剩余 $O(n/b^2)$ 乘 s 也是 $o(1)$。因此选内部 $t_n$ 使 H 的 $J(t_n,1)\to1$。由 F 支撑，H 在惊奇 $\le D(t_n,1)-\kappa'ns/2$ 的谱投影高接受。返回 [反序噪声§1](order.md) 即排除 (R1)。
