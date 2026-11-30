# 任意多障碍势流的 Appellian 环量严格凸性与定量误差界

2026-11-29
由多模型协作研究系统持续产出

## 摘要

对有限个互不相交、允许非凸的光滑平面障碍，给定固定均匀远场、不可压、无旋且壁面无穿透的正则经典势流族。本文证明：稳态约化 Appellian 关于全部障碍环量的 Hessian，恰是全纯速度乘积导数的实 Gram 型。因此整个环量空间上的四次泛函严格凸、强制，并具有唯一全局极小点。这补上 Gonzalez–Taha（JFM 941, A58, 2022）指出的凸性证明缺口，并推广到多障碍系统。进一步给出精确 Bregman 余项、统一最优的四次误差系数、非零来流的全局强凸性，以及单障碍只依赖来流和对数容量的显式 Hessian 下界。一个具有负曲率边界段的精确共形算例展示了全局正性机制。结论针对给定势流族上的约化数学优化，不单独证明真实流动的环量选择规律。

## 1. 问题、文献与贡献

Gonzalez 与 Taha [1, §5.2, A58-12] 对圆滑翼型的数值实例观察到环量方向凸性，并将严格证明留作后续问题；该文还提出多个翼型的联合环量优化。原文没有正式提出覆盖一切几何的全称猜想。本文从其明确的凸性缺口出发，证明一个适用于任意有限个正则障碍的统一定理。

固定速度场而变分瞬时加速度的 Gauss 投影，与改变稳态速度场环量的约化四次优化，是两个数学对象。[2, §3.2] 强调这一区别，[3] 给出有关物理解释的另一方讨论。本文不依赖对该争论的裁决；[6,7] 的题录与摘要仅用于定位讨论背景。

新结果的主核是多障碍混合边界—域内能量恒等式及其 Hessian 表达。严格凸性、唯一极小解和定量界均由这一结构推出。全纯表示、调和环量基、Green 公式、壁面曲率联系与圆柱算例属于经典基础，不能单独计作原创。[4, §2] 提供单位环量调和基及衰减的经典背景；[8] 研究边界曲率与压力的关系。本文以实际给定的正则势流族为输入，不重新证明一般外部 Neumann 问题的存在理论。

## 2. 精确模型与定义

设 $m\ge1$，$K_1,\ldots,K_m$ 是两两不交的有界闭 Jordan 障碍物，各边界是 $C^3$ 正则简单闭曲线，流体域


$$
\Omega=\mathbb C\setminus\bigcup_{j=1}^m K_j
$$


连通。每条固体边界沿逆时针弧长 $s$ 参数化，单位切向满足 $|T_j|=1$ 和 $T'_j=i\kappa_jT_j$。流体域的外法向为 $n_j=iT_j$，指向固体内部。凸圆的 $\kappa=1/R$ 为正，非凸部分允许 $\kappa<0$。

复速度约定为 $w=u_x-iu_y$。给定 $w_0,h_1,\ldots,h_m$，它们在 $\Omega$ 全纯，在每个有界闭截断域上 $C^2$ 到边界，并满足下列输入条件。

1. 壁面无穿透：$w_0T_j$ 与每个 $h_iT_j$ 在边界上都是实数。
2. 固定远场：$w_0\to V\in\mathbb C$，$h_i\to0$。
3. 每个场 $q$ 均满足 $q=q_\infty+O(r^{-1})$、$q'=O(r^{-2})$、$q''=O(r^{-3})$，其中 $r=|z|\to\infty$，估计对角度一致。
4. 单位环量归一化：

$$
\oint_{\partial K_j}\operatorname{Re}(h_i\,dz)=\delta_{ij},
   \qquad
   \oint_{\partial K_j}\operatorname{Re}(w_0\,dz)=0.
$$

5. 当 $V=0$ 时取 $w_0=0$。

环量就是 $\oint u\cdot T\,ds=\oint\operatorname{Re}(w\,dz)$，因此条件4保证 $h_i$ 实线性独立。条件5选取零来流零环量基态。所有定理均针对满足这些条件的给定系统；混合能量恒等式、凸性或强制性没有被列为输入假设。

对于 $\Gamma,\eta\in\mathbb R^m$，记


$$
w_\Gamma=w_0+\sum_i\Gamma_i h_i,\qquad
h_\eta=\sum_i\eta_i h_i.
$$


令 $\rho>0$，定义


$$
S(\Gamma)=\mathcal S(w_\Gamma),\qquad
\mathcal S(w)=\frac{\rho}{2}\int_\Omega |w|^2|w'|^2\,dA
=\frac{\rho}{8}\int_\Omega |(w^2)'|^2\,dA. \tag{2.1}
$$


不可压、无旋条件使复速度全纯；对流加速度的复表示是 $\overline w\,w'$，故其模为 $|w||w'|$。因此 (2.1) 正是稳态对流加速度平方的 Appellian。无穷远的被积函数由 $Cr^{-4}$ 控制，边界附近由正则性保证可积。展开有限个基场即可得到系数有限的实四次多项式，所有参数微分均可逐项进行。

下文的 $L^2$ 范数均取在 $\Omega$，并采用实内积 $\langle A,B\rangle=\operatorname{Re}\int_\Omega A\overline B\,dA$。参数空间使用通常的欧氏范数。

## 3. 边界—域内混合恒等式

### 引理3.1：停滞点处仍有效的壁面公式

若全纯场 $q$ 在固体边界满足 $q=b\overline T$，其中 $b$ 是实 $C^1$ 函数，则


$$
\partial_n|q|^2=2\kappa b^2.
$$


证明。由 $q_s=q'T=(b_s-i\kappa b)\overline T$ 和 $n=iT$，


$$
\partial_n|q|^2
=2\operatorname{Re}(q'n\overline q)
=2\operatorname{Re}(i q_s\overline q)
=2\kappa b^2.
$$


计算没有除以 $b$，所以包括停滞点 $b=0$。对两个壁切向全纯场 $w=v\overline T$、$h=b\overline T$，令 $Q=wh$。对 $|Q|^2=|w|^2|h|^2$ 使用乘积法则，得到


$$
\partial_n|Q|^2=4\kappa v^2b^2. \tag{3.1}
$$


另一方面，全纯性直接给出 $\Delta|Q|^2=4|Q'|^2$。

### 引理3.2：混合曲率型的能量表达

对满足第2节正则性和衰减的两个壁切向全纯场 $w,h$，允许它们各自具有常数远场，有


$$
\sum_{j=1}^m\int_{\partial K_j}\kappa_j v_w^2v_h^2\,ds
=\int_\Omega |(wh)'|^2\,dA. \tag{3.2}
$$


证明。取包围全部障碍的圆 $|z|=R$，在 $\Omega_R=\Omega\cap B_R$ 对 $|Q|^2$ 使用 Green 公式。内边界按流体外法向使用 (3.1)。在外圆上 $Q=Q_\infty+O(R^{-1})$、$Q'=O(R^{-2})$，故


$$
\left|\int_{|z|=R}\partial_r|Q|^2\,ds\right|
\le4\pi R\sup_{|z|=R}|Q||Q'|=O(R^{-1})\longrightarrow0.
$$


若一个因子是环量方向，外圆项还改善为 $O(R^{-2})$。由于 $|Q'|^2$ 可积，截断域积分收敛。把 Green 等式除以4并取极限即得 (3.2)。

取 $h=w$，由 (2.1) 得


$$
\mathcal S(w)=\frac{\rho}{8}
\sum_j\int_{\partial K_j}\kappa_j v_w^4\,ds. \tag{3.3}
$$


曲率允许变号，但真实滑移全纯场满足的混合型仍非负。任意边界实函数不具备这种结构，不能任意代入 (3.2)。

## 4. 严格凸性、强制性与唯一极小解

### 定理4.1：Hessian 的实 Gram 表达

任意 $\Gamma,\eta\in\mathbb R^m$ 满足


$$
D^2S(\Gamma)[\eta,\eta]
=\frac{3\rho}{2}\int_\Omega |(w_\Gamma h_\eta)'|^2\,dA. \tag{4.1}
$$


等价地，


$$
(\nabla^2S(\Gamma))_{ij}
=\frac{3\rho}{2}\operatorname{Re}\int_\Omega
(w_\Gamma h_i)'\overline{(w_\Gamma h_j)'}\,dA. \tag{4.2}
$$


证明。对 (3.3) 中 $(v_\Gamma+t v_\eta)^4$ 求两次 $t$ 导数，得到 $(3\rho/2)\sum_j\int\kappa_j v_\Gamma^2v_\eta^2$。应用 (3.2) 即得 (4.1)，再实极化得到 (4.2)。

### 引理4.2：零能量刚性

若 $h=h_\eta$ 非零，而 $w$ 是非零的允许场，则 $\int_\Omega |(wh)'|^2\,dA>0$。

证明。若积分为零，连续非负的被积函数在开域处处为零。因此 $(wh)'=0$；由连通性，$wh$ 恒定。由于 $h=O(r^{-1})$ 而 $w$ 有有限远场，常数只能为零。在 $h$ 不为零的一个开圆盘上 $w=0$，全纯恒等定理随即给 $w\equiv0$，矛盾。

### 定理4.3：任意非凸多障碍的严格凸性

对于第2节的每个正则系统，$S$ 在 $\mathbb R^m$ 上严格凸。若 $V\ne0$，其 Hessian 每点正定；若 $V=0$，Hessian 在 $\Gamma\ne0$ 处正定，在原点为零，但 $S$ 仍严格凸。

证明。当 $V\ne0$ 时，$w_\Gamma$ 不可能恒为零；非零 $\eta$ 也由环量归一化给出非零 $h_\eta$，所以 (4.1) 与引理4.2给出正定性。当 $V=0$ 时，$w_\Gamma=h_\Gamma$，它恒零当且仅当 $\Gamma=0$。任意非平凡仿射直线至多经过一次原点，沿线二阶导数处处非负，并在每个非空开区间的某个子区间严格为正。因此一阶导数严格递增，线限制严格凸，结论对任意两个不同环量向量成立。

### 定理4.4：强制性和唯一驻点

$S(\Gamma)\to\infty$ 当 $\|\Gamma\|\to\infty$。因此存在唯一全局极小点 $\Gamma_*$，它也是唯一驻点。

证明。纯环量四次项


$$
P(\eta)=\mathcal S(h_\eta)
=\frac{\rho}{8}\|(h_\eta^2)'\|_2^2
$$


在 $\eta\ne0$ 时严格为正。连续性和单位球紧性给出


$$
b_\Omega=\min_{\|\eta\|=1}P(\eta)>0. \tag{4.3}
$$


完整 $S$ 的最高齐次项是 $P(\Gamma)\ge b_\Omega\|\Gamma\|^4$。其余项至多三次，绝对值可由 $C(1+\|\Gamma\|^3)$ 控制，故 $S$ 强制。有限维连续强制函数达到极小值，严格凸性保证唯一。可微凸函数的驻点恰是全局极小点。零来流时 $\Gamma_*=0$。

## 5. 定量稳定性

### 定理5.1：精确 Bregman 余项与最优四次系数

令 $w=w_\Gamma$、$h=h_\eta$，并记 $X=(wh)'$、$Y=(h^2)'$。则


$$
\begin{aligned}
D_S(\Gamma+\eta,\Gamma)
&:=S(\Gamma+\eta)-S(\Gamma)-DS(\Gamma)[\eta]\\
&=\frac{3\rho}{4}\left\|X+\frac{Y}{3}\right\|_2^2
+\frac{\rho}{24}\|Y\|_2^2\\
&\ge\frac13\,\mathcal S(h_\eta).
\end{aligned} \tag{5.1}
$$


证明。沿线的二阶 Taylor 积分余项结合 (4.1) 给出


$$
D_S(\Gamma+\eta,\Gamma)
=\frac{3\rho}{2}\int_0^1(1-t)\|X+tY\|_2^2\,dt.
$$


三个标量积分分别为 $1/2$、$1/6$、$1/12$，展开后配方即为 (5.1)。最后使用 $\mathcal S(h)=\rho\|Y\|_2^2/8$。

当 $\eta\ne0$ 时，等号当且仅当 $w=-h/3$。事实上平方项消失等价于 $((w+h/3)h)'=0$，再由远场衰减和引理4.2的刚性论证得到 $(w+h/3)h=0$，继而 $w=-h/3$。

常数 $1/3$ 在每个固定系统的全部 $\Gamma,\eta$ 上不能提高。零来流取 $w=-h/3$ 即达到。即使 $V\ne0$，固定非零 $h_0$，取 $w=w_0-sh_0/3$、$h=sh_0$。配方平方项为 $O(s^2)$，而 $\mathcal S(h)=s^4\mathcal S(h_0)>0$，故 $D_S(\Gamma+\eta,\Gamma)/\mathcal S(h)$ 在 $s\to\infty$ 时趋于 $1/3$。

这一系数来自凸四次结构的代数，不作为独立的新普适常数主张。这里的作用是给出本 Appellian 的精确余项及可解释的环量误差界。

### 推论5.2：目标函数误差控制环量误差

若 $\delta=S(\Gamma)-S(\Gamma_*)\ge0$，则


$$
\|\Gamma-\Gamma_*\|
\le\left(\frac{3\delta}{b_\Omega}\right)^{1/4}. \tag{5.2}
$$


证明。在 (5.1) 中以 $\Gamma_*$ 为基点，利用 $DS(\Gamma_*)=0$ 与 (4.3)，即得 $\delta\ge b_\Omega\|\Gamma-\Gamma_*\|^4/3$。零来流也适用。

### 定理5.3：非零固定来流的全局强凸性

假设 $V\ne0$。对 $x=(x_0,\ldots,x_m)\in\mathbb R^{m+1}$，令


$$
W_x=x_0w_0+\sum_{i=1}^m x_i h_i,\qquad
\mu_\Omega=
\min_{\|x\|=\|\eta\|=1}\|(W_xh_\eta)'\|_2^2.
$$


则 $\mu_\Omega>0$，且


$$
D^2S(\Gamma)[\eta,\eta]
\ge\frac{3\rho}{2}\mu_\Omega
(1+\|\Gamma\|^2)\|\eta\|^2. \tag{5.3}
$$


特别地，$S$ 具有全局强凸常数 $m_0=3\rho\mu_\Omega/2>0$。

证明。由非零远场和环量归一化，$w_0,h_1,\ldots,h_m$ 实线性独立。单位球积紧，所最小化的函数是系数有限的连续四次型。若其最小值为零，引理4.2会使单位 $x$ 对应的 $W_x$ 或单位 $\eta$ 对应的 $h_\eta$ 恒零，矛盾。双齐次性与 $x=(1,\Gamma)$ 给出 (5.3)。

常数 $\mu_\Omega$ 依赖给定几何、来流基态及参数归一化。本定理证明它严格为正，没有声称已经给出一般多体系统的数值认证算法；几何发生接触或退化时也不保证一致下界。

### 推论5.4：二次误差界与梯度残差界

在定理5.3的条件下，


$$
\|\Gamma-\Gamma_*\|
\le\sqrt{\frac{2\delta}{m_0}},
\qquad
\|\Gamma-\Gamma_*\|
\le\frac{\|\nabla S(\Gamma)\|}{m_0}. \tag{5.4}
$$


证明。沿连接 $\Gamma_*$ 与 $\Gamma$ 的线段积分 Hessian 下界，分别得到 $\delta\ge m_0\|\Gamma-\Gamma_*\|^2/2$ 和
$\langle\nabla S(\Gamma)-\nabla S(\Gamma_*),\Gamma-\Gamma_*\rangle
\ge m_0\|\Gamma-\Gamma_*\|^2$。再用驻点条件及 Cauchy–Schwarz 不等式。零误差向量直接满足结论，其余情形可除以其范数。二次界与 (5.2) 可以同时使用。

## 6. 单障碍的显式容量界

设只有一个障碍，并给定从单位圆外域到 $\Omega$ 的保向外共形映射


$$
f(\zeta)=c\zeta+a_0+a_1\zeta^{-1}+\cdots,\qquad c>0.
$$


假设 $f$ 在边界具有所需的 $C^3$ 延拓且 $f'\ne0$；$c$ 即该障碍的对数容量。设 $V=Ue^{-i\alpha}$，$U\ge0$，以及 $\gamma=\Gamma/(2\pi)$。标准切向势流写成


$$
w(f(\zeta))=\frac{p(\zeta)}{f'(\zeta)},\qquad
p(\zeta)=cU(e^{-i\alpha}-e^{i\alpha}\zeta^{-2})-i\gamma\zeta^{-1}. \tag{6.1}
$$


在 $\zeta=e^{i\theta}$ 上，$T=i\zeta f'/|f'|$，所以 $wT=a/|f'|$，其中


$$
a(\theta)=\gamma-2cU\sin(\theta-\alpha).
$$


这也直接核实环量为 $2\pi\gamma$。令


$$
H=(f')^{-2}=\sum_{n\ge0}h_n\zeta^{-n},\qquad
W=|H|^2-\frac12\operatorname{Re}(\zeta H'\overline H).
$$


由于 $f'=c+O(\zeta^{-2})$，有 $h_0=c^{-2}$、$h_1=0$。曲率公式
$\kappa=(1+\operatorname{Re}(\zeta f''/f'))/|f'|$
与 (3.3) 给出


$$
S(\gamma)=\frac{\rho}{8}\int_0^{2\pi}Wa^4\,d\theta. \tag{6.2}
$$


### 定理6.1：无需曲率下界的 Hessian 保证

上述单障碍系统满足


$$
S_{\Gamma\Gamma}
\ge\frac{3\rho U^2}{8\pi c^2}
+\frac{3\rho\Gamma^2}{16\pi^3c^4}. \tag{6.3}
$$


证明。采用 Fourier 约定 $g(\theta)=\sum_k g_k e^{-ik\theta}$，令 $N=i\partial_\theta$，于是 $N$ 在第 $k$ 个模式上乘以 $k$，并且 $NH=-\zeta H'$。由于 $a$ 实值，$(Na)a=i a'a$ 为纯虚数，所以


$$
\begin{aligned}
\int_0^{2\pi}Wa^2\,d\theta
&=\int_0^{2\pi}\left(|Ha|^2+
\frac12\operatorname{Re}\big(N(Ha)\overline{Ha}\big)\right)d\theta\\
&=2\pi\sum_{k\ge-1}\left(1+\frac{k}{2}\right)|(Ha)_k|^2.
\end{aligned} \tag{6.4}
$$


边界正则性保证 $Ha$ 及其一阶角导数平方可积，故 Parseval 和上述加权和合法，也可先截断再取极限。$a$ 只含 $-1,0,1$ 三个模式，$H$ 只含非负模式，所以没有 $k<-1$ 的项，全部权重为正。

利用 $h_0=c^{-2}$、$h_1=0$，最低两个系数满足
$|(Ha)_{-1}|=U/c$、$(Ha)_0=\gamma/c^2$，因此


$$
\int_0^{2\pi}Wa^2\,d\theta
\ge\frac{\pi U^2}{c^2}+\frac{2\pi\gamma^2}{c^4}.
$$


由 (6.2) 对 $\gamma$ 求两次导数，再乘 $(2\pi)^{-2}$，得到 (6.3)。该界没有要求 $\kappa\ge0$，也不声称是最优的容量下界。

## 7. 两个解析基准

### 7.1 圆柱的直接校准

单位圆外域取 $V=U\ge0$，


$$
w(z)=U(1-z^{-2})-i\gamma z^{-1}.
$$


边界切向速度是 $\gamma-2U\sin\theta$，逆时针环量为 $2\pi\gamma$。利用 $\int_0^{2\pi}\sin^2\theta\,d\theta=\pi$、
$\int_0^{2\pi}\sin^4\theta\,d\theta=3\pi/4$，得到


$$
S(\gamma)=\frac{\rho\pi}{4}\gamma^4+
3\rho\pi U^2\gamma^2+\frac{3\rho\pi}{2}U^4,
\qquad
S''(\gamma)=3\rho\pi\gamma^2+6\rho\pi U^2. \tag{7.1}
$$


这核对系数、方向和零来流退化，不替代一般几何的证明。

### 7.2 具有负曲率的精确非凸例

取


$$
f(\zeta)=\zeta+\frac13\zeta^{-2}.
$$


对于 $|\zeta_1|,|\zeta_2|\ge1$，
$|\zeta_1^{-2}-\zeta_2^{-2}|\le2|\zeta_1-\zeta_2|$，
故 $|f(\zeta_1)-f(\zeta_2)|\ge|\zeta_1-\zeta_2|/3$，映射单射；又 $f'=1-(2/3)\zeta^{-3}$ 无零点。它给出光滑 Jordan 障碍的外共形映射。在 $\zeta^{-3}=-1$ 的边界点，曲率公式给出


$$
\kappa=\frac{1-6/5}{5/3}=-\frac3{25}<0.
$$


令 $q=2/3$、$r=q^2$。由


$$
H=(1-q\zeta^{-3})^{-2}
=\sum_{n\ge0}(n+1)q^n\zeta^{-3n},
$$


权重 $W$ 仅含三的倍数频率。写成
$W(\theta)=W_0+2W_3\cos3\theta+\cdots$，则


$$
W_0=\frac{1+6r+2r^2}{(1-r)^4}=\frac{26649}{625},
\qquad
W_3=\frac{q(7+11r)}{2(1-r)^4}=\frac{26001}{625}. \tag{7.2}
$$


为直接核验这两个系数，常数项的级数是
$\sum_{n\ge0}(1+3n/2)(n+1)^2r^n$；
第三模式的系数是
$q\sum_{n\ge0}(7/4+3n/2)(n+1)(n+2)r^n$。
分别对 $(1+r)/(1-r)^3$ 和 $2/(1-r)^3$ 使用 $r\partial_r$，即得 (7.2)。

由于 $a^4$ 的频率绝对值至多4，只有 $W_0,W_3$ 参与积分。将 $a=\gamma-2U\sin(\theta-\alpha)$ 展开，式 (6.2) 成为


$$
S=\pi\rho\left[
\frac{W_0}{4}\gamma^4+
3W_0\gamma^2U^2-
2W_3\gamma U^3\sin3\alpha+
\frac32 W_0U^4
\right]. \tag{7.3}
$$


当 $U>0$ 时，最优 $x=\gamma/U$ 是


$$
x^3+6x-\frac{642}{329}\sin3\alpha=0 \tag{7.4}
$$


的唯一实根。该三次式导数为 $3x^2+6>0$，两端极限异号，亦直接验证唯一性。

作为计算诊断，取 $\rho=U=1$、$\gamma=0.7$、$\alpha=\pi/6$。闭式 (7.3) 得 $222.905982627985$；4096 点边界积分得 $222.905982627986$；独立外域面积积分以800个 Simpson 径向区间、2048个角点得 $222.905988802898$，相对差约 $2.77\times10^{-8}$。面积路径直接对


$$
\frac{\rho}{2}\frac{|p|^2|p'f'-pf''|^2}{|f'|^6}\,dA_\zeta
$$


积分，并用 $t=1/|\zeta|$ 把无穷外域化为有限区间，未调用边界能量公式。另60组边界参数检查的最大相对差约 $4.54\times10^{-15}$。这些浮点检查用于发现符号和常数错误，不构成严格误差认证，也不替代解析证明。

## 8. 适用范围及后续问题

本文的定理针对第2节明确给定的正则经典势流族。没有将任意障碍几何的势流存在性证明、任意边界函数的正性或实际流动的环量选择纳入结论。特别是，固定来流下唯一的 Appellian 极小环量，并不意味着从任意初始化出发的 Euler 演化能够改变其 Kelvin 环量并到达这一点。

[5] 研究圆滑尖边极限，且不以有限圆角几何的凸性为前提；这里研究每个固定正则几何。本文没有处理自由涡、非零体涡量、黏性无滑移、三维流、移动壁面、无限障碍族、奇异尖角、障碍接触，或流体域中带极点的复速度。容量界不等于尖角极限的一致控制，多体常数 $\mu_\Omega$ 的有效计算与几何退化规律仍待研究。

有限的公开文献与相关题录检索中，未发现相同的全多体混合 Hessian 定理；这不是全球优先权认证。定量结果中的 $1/3$ 代数系数与经典凸四次结构相容，不单列为普适原理。研究贡献集中于允许非凸多障碍的 Appellian 结构及其完整适定性与稳定性后果。

## 参考文献

[1] C. Gonzalez and H. E. Taha, A variational theory of lift, Journal of Fluid Mechanics 941, A58 (2022). DOI: https://doi.org/10.1017/jfm.2022.348 。官方全文已核查，§5.2为开放来源。

[2] K. Duraisamy, Gauss principle in incompressible flow: a unified variational perspective on pressure and projection, Journal of Fluid Mechanics 1037, R5 (2026). DOI: https://doi.org/10.1017/jfm.2026.11613 。正式元数据及作者全文 https://arxiv.org/html/2510.22925v3 已核查。

[3] H. E. Taha, A Response to “Application of Gauss’s Principle to the Classical Airfoil Lift Problem”, arXiv:2601.06495v1 (2026). https://arxiv.org/html/2601.06495v1 。预印本全文已核查；需区分环量优化与瞬时加速度优化。

[4] D. Iftimie, M. C. Lopes Filho, H. J. Nussenzveig Lopes and F. Sueur, Weak vorticity formulation for the incompressible 2D Euler equations in domains with boundary, arXiv:1305.0905v1 (2013), §2. https://arxiv.org/pdf/1305.0905 。单位环量基、全纯表示与衰减采用其经典背景；其原始构造归属Kikuchi，本文未独立核查Kikuchi全文。

[5] V. Shikunov, Sharp-edge limits of Appellian circulation closure for potential-flow lift (2026), author-uploaded preprint. DOI: https://doi.org/10.13140/RG.2.2.14423.02721 。作者公开全文已核查；不把ResearchGate DOI当作正式期刊发表。

[6] D. A. Peters and R. A. Ormiston, Application of Gauss’s Principle to the Classical Airfoil Lift Problem, AIAA Journal 63(1), 6–21 (2025). DOI: https://doi.org/10.2514/1.J064434 。本项目只核查作者机构题录与摘要，未取得全文，不依赖其未读取证明。

[7] R. A. Ormiston and D. A. Peters, Relationship of Classical Airfoil Theory to Gauss’s Principle and Variational Optimization, AIAA Journal 64(10), 5771–5777 (2026). DOI: https://doi.org/10.2514/1.J066771 。本项目只核查作者机构题录与摘要，未取得全文。

[8] M. Sanchis-Agudo and R. Vinuesa, Pressure as boundary curvature: A variational approach to potential flows, Physics of Fluids 37, 081709 (2025). DOI: https://doi.org/10.1063/5.0286411 。出版商提供的公开全文已核查；一般壁压与曲率联系不是本稿新结论。
