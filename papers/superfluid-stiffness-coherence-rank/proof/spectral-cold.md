# 周期异构正交线阵的冷侧谱定理

设 $t=k_{\rm B}T$，固定两个正整数 $r,s$。每胞 $(x,y)\in\mathbb Z^2$ 有两个圆转子 $H,V$，所有边的能量为 $-J_e\cos(\theta_z-\theta_{z'})$。写 $a=y\bmod r,\ b=x\bmod s$。从该胞出发向右、向上的同轨边强度分别为 $J^H_{ab}>0,J^V_{ab}>0$，同胞横纵转子间的强度为 $g w_{ab}$，其中 $g>0,\ w_{ab}\ge0$。无外场、无磁通。以下极限中周期、全部强边及 $W=(w_{ab})$ 固定。定义

$$
 \pi_a=1/r,\quad \pi_b=1/s,\quad
 H_a=\Big(\sum_b\pi_b/J^H_{ab}\Big)^{-1},\qquad
 V_b=\Big(\sum_a\pi_a/J^V_{ab}\Big)^{-1},\qquad
 B_{ab}=\sqrt{\pi_aH_a}\ w_{ab}\sqrt{\pi_b V_b}.
 \tag{1}
$$

先固定 $g,t>0$，在自由边界盒穷尽中取
$G(o,z)=\langle\cos(\theta_o-\theta_z)\rangle_{\rm free}$ 和
$\Xi_o(g,t)=\sum_z G(o,z)$。有限盒的 Ginibre 单调性给出与穷尽无关的极限及非负性。令
$t_{\rm coh,o}(g)=\sup\{t>0:\Xi_o(g,t)=\infty\}$，空集取零。类型二部图以 $w_{ab}>0$ 连边。设 $D$ 为有边的连通分量，$B_D$ 为相应子矩阵，$\sigma_D=\|B_D\|_{2\to2}$。分量中的每条行与每条相邻类型的列恰有一个交点，同型的两条行可经一条相邻列相接。沿类型路径重复这一步，整个 $D$ 的物理转子构成一个正键连通片。

**定理。** 对片中任意固定根 $o$，有

$$
 \lim_{g\downarrow0}\frac{t_{\rm coh,o}(g)^2}{2g}=\sigma_D.
 \tag{2}
$$

具体地，固定 $u=g/t^2>0$。若 $2u\sigma_D>1$，则对充分小的 $g>0$，每个这样的根满足 $\Xi_o=\infty$。若 $2u\sigma_D\lt 1$，则片内基本关联有空间一致的指数上界，衰减常数允许依赖已固定的微观参数。孤立类型的每条物理线独立，在任意正温下其关联是沿线 $I_1(J_e/t)/I_0(J_e/t)\lt 1$ 的乘积，故阈值为零。不同片之间的基本关联因独立圆旋转为零。若观测定义为一个完整周期胞中所有根易感性的正权平均，其阈值在有限多个片上取最大，极限为 $\|B\|_{2\to2}$。对恒零 $W$ 同样成立。文中给出两侧严格不等式的结论，临界射线 $2u\sigma_D=1$ 的有限 $g$ 行为并未使用。

## 1　类型、路径时钟与开块压力

固定 $L>0$ 及 $u>0$，沿 $t\downarrow0,\ g=ut^2$ 取

$$
 M=\operatorname{lcm}(r,s),\qquad
 n=12M\lfloor L/(12Mt)\rfloor,\qquad nt\longrightarrow L,\quad
 n(g/t)\longrightarrow \lambda=Lu.
 \tag{3}
$$

取一个 $n\times n$ 真自由方块，只保留 $D$ 中的线。其他分量的独立配分因子在归一化时消去。用 $I=[0,1]$、$u_i=i/(n-1)$ 参数化几何坐标。每条行对应短弧插值的圆路径 $X_j\in E=C(I,S^1)$，每条列对应 $Y_i\in E$。

无交点时所有线独立，每条线由一个 Haar 初角和独立的对称主值角增量构成。强边 $J$ 的单步密度正比于 $\exp[(J/t)\cos\delta]$。用 $1-\cos\delta\ge 2\delta^2/\pi^2$ 支配并在零点作 Laplace 缩放，得 $\mathbb E\delta^2=t/J+o(t)$、$\mathbb E\delta^4=O(t^2)$，在有限种 $J$ 上一致。水平类型 $a$ 的累计方差时钟满足

$$
 \sup_{z\in I}\left|\sum_{i\lt (n-1)z}\mathbb E\delta_i^2-Lz/H_a\right|
 \longrightarrow0.
 \tag{4}
$$

确实，周期序列 $1/J^H_{ab}$ 的任意前缀与其长度乘周期均值之差有一致 $O(1)$ 界。变换初始胞内相位只改变该余数。竖直时钟同理为 $Lz/V_b$。独立中心增量的特征函数乘积与四阶矩界给出实布朗运动在该确定性时钟下的有限维分布。跨 $k\ge1$ 个网格的四阶矩由 $C(kt)^2$ 控制，小于一格的插值用至多两个线性片段得 $C|z-z'|^2$。由此得到路径紧性。取模 $2\pi$，所得参考律 $Q_a^H,Q_b^V$ 从 Haar 起步，生成元分别为 $L\partial_\theta^2/(2H_a)$、$L\partial_\theta^2/(2V_b)$。这是微观非齐次时钟的极限。

分别以本型线数归一化，记

$$
 A_{a,n}=(n\pi_a)^{-1}\sum_{j\equiv a(r)}\delta_{(u_j,X_j)},\qquad
 E_{b,n}=(n\pi_b)^{-1}\sum_{i\equiv b(s)}\delta_{(u_i,Y_i)} .
$$

开块中各取恰为 $n\pi_a,n\pi_b$ 条。任意 $f\in C_b(I\times E)$，该型的归一对数矩母函数在其本型速度下趋于
$\int_I \log\int e^{f(z,X)}\,dQ(X)\,dz$。路径律弱收敛给共同紧集，紧集上一致连续性使得积分对标签的一致收敛成立，再取周期子格的 Riemann 和。对有限多测试函数用可微对数矩母函数的投影大偏差原理。指数紧性也可以直接证明。对每个 $h$ 取路径紧集 $K_h$，使所有有限型参考律落在其外的概率至多 $e^{-h(A+h+4)}$。经验律在外的比例大于 $1/h$ 的概率至多 $2^{n\pi}e^{-n\pi(A+h+4)}$。对 $h$ 求和并令 $A$ 任意大即可。由柱集下界与紧集覆盖上界，得到弱拓扑的好大偏差原理。对偶速率在标签边缘不等于 Lebesgue 概率时为无限，边缘相等时为 $D(\nu\Vert dz\,Q)$。后一等式的一侧来自逐标签熵变分，另一侧来自联合熵变分及 $\int\log\le\log\int$。各型独立，在统一的速度 $n$ 下速率为各型熵按 $\pi$ 的加权和。

设 $h_a(x,y)=\mathbb E_{\nu^y_a}X(x)$、$v_b(x,y)=\mathbb E_{\mu^x_b}Y(y)$，内积积分在 $I^2$ 上，类型分别按 $\pi_a,\pi_b$ 计权。为免类型与坐标混淆，写

$$
 (Wv)_a=\sum_b\pi_b w_{ab}v_b,\qquad
 (W^*h)_b=\sum_a\pi_a w_{ab}h_a .
$$

实微观交点对数权严格等于 $n\,n(g/t)$ 乘以各 $\pi_a\pi_b w_{ab}\iint X(x)\cdot Y(y)\,dA_{a,n}(y,X)dE_{b,n}(x,Y)$ 之和。评价映射有界连续，故开块归一压力的极限是

$$
 \sup_{\nu,\mu}\mathcal F_\lambda,\qquad
 \mathcal F_\lambda=\lambda\langle h,Wv\rangle_H
 -\sum_a\pi_a\int D(\nu_a^y\Vert Q_a^H)dy
 -\sum_b\pi_b\int D(\mu_b^x\Vert Q_b^V)dx .
 \tag{5}
$$

这里压力为 $n^{-1}\log[Z_n(g)/Z_n(0)]$。有界倾斜将上述好速率变为 $\sup\mathcal F_\lambda-\mathcal F_\lambda$，因此最大点存在，最大点集任意固定开邻域外的概率指数小。这一步保留了固定标记的几何标签和物理行列类型。[原开放轨迹引理及熵对偶](open-block-large-deviations.md)

## 2　开块的精确临界谱

令 $C_H$ 在水平类型 $a$ 沿 $x$ 作用，$C_V$ 在竖直类型 $b$ 沿 $y$ 作用。标量核为

$$
 C_a^H(x,x')=\tfrac12e^{-L|x-x'|/(2H_a)},\qquad
 C_b^V(y,y')=\tfrac12e^{-L|y-y'|/(2V_b)} .
$$

它们是零场单分量协方差，在各加权 $L^2$ 空间上非负自伴。定义

$$
 S_L=C_H^{1/2}W C_V^{1/2},\qquad
 \lambda_c(L)=\|S_L\|^{-1},\qquad
 K_L=C_HW C_V W^* .
 \tag{6}
$$

$S_L$ 的每个矩阵元是两个不同方向的一维平方根算子的张量积，故紧。一维算子有连续正定核，因而紧，其谱平方根也紧。$K_L$ 在连续水平场上有核

$$
 p_{ac}(x,y;x',y')=
 \pi_c\sum_b\pi_b w_{ab}w_{cb}\,C_a^H(x,x')C_b^V(y,y').
 \tag{7}
$$

将 $K_L=PQ$ 写成 $P=C_H^{1/2}$、$Q=C_H^{1/2}W C_VW^*$，则 $QP=S_LS_L^*$。乘积的非零谱相同，而 (7) 把 $L^2$ 送入连续场，两空间的非零特征值一致。故 $\rho(K_L)=\|S_L\|^2$。在本分量中，若 $a,c$ 共用某个邻型，(7) 处处严格正。每个 $a$ 也与自身相连。有限类型图连通，故 $K_L$ 的一个固定幂在全部型对、全部闭方块坐标上有严格正的连续核。紧算子的正核 Perron 定理给出代数简单的首根、其余谱模严格更小，以及处处正的首函数 $h_0$。取

$$
 v_0=\lambda_c C_VW^*h_0,\qquad
 \eta=\lambda_c Wv_0,\qquad \zeta=\lambda_c W^*h_0.
 \tag{8}
$$

则 $h_0=C_H\eta,\ v_0=C_V\zeta,\ K_L^*\eta=\lambda_c^{-2}\eta$。所有这些函数在本片每个型的闭方块上有正下界。归一为 $\langle\eta,h_0\rangle_H=1$，随即 $\langle\zeta,v_0\rangle_V=1$。

微观参数如何从这个开块谱恢复，可以独立算出。令 $c_a^H=\|C_a^H\|,\ c_b^V=\|C_b^V\|$ 表示一维范数。Schur 行和给 $c_a^H\lt 2H_a/L,\ c_b^V\lt 2V_b/L$。对每个型对在内积中先用平方根的范数，再对有限型向量取欧氏范数，得到

$$
 L\|S_L\|\le
 \big\|[\,w_{ab}\sqrt{\pi_a\pi_b}\sqrt{Lc_a^H\,Lc_b^V}\,]\big\|
 \lt 2\sigma_D .
$$

其中严格性可由有限多个行和比的共同严格上界得到。核 $L C_a^H$ 经区间外零延拓为近似恒等核，强收敛到 $2H_a I$，竖直类似。端点处的半质量不影响 $L^2$ 强收敛。非负算子一致有界，用多项式一致逼近平方根可将强收敛传至平方根。于是 $L S_L$ 强收敛到 $2\operatorname{diag}(\sqrt H)W\operatorname{diag}(\sqrt V)$，其在加权空间的范数为 $2\sigma_D$。用任意固定归一近极大向量，与行和上界合并得

$$
 L\|S_L\|\longrightarrow 2\sigma_D,\qquad
 \lambda_c(L)/L>1/(2\sigma_D).
 \tag{9}
$$

此处只用强收敛及另证的范数上界。

## 3　用左右首模控制全局熵

对任一型 $Q$，沿线定义 $Y_f=\int_I f(z)\cdot X(z)\,dz$ 和
$\Psi(f)=\log\mathbb E_Q e^{Y_f}$，其单分量协方差记为 $C$。固定 $L$ 和 $\|f\|_1\le M_0$。有限多型可共取 $c>0$，使

$$
 \Psi(f)\le\tfrac12\langle |f|,C|f|\rangle-c\|f\|_1^4 .
 \tag{10}
$$

证明从有序 $2m$ 个时刻展开各余弦。设 $a=L/(2J_{\rm eff})$、间距 $d_j$、字符符号 $\epsilon_j=\pm1$、部分和 $S_j=\sum_{i\le j}\epsilon_i$。Haar 初角只留 $S_{2m}=0$，各项权为 $2^{-2m}\exp[-a\sum_j S_j^2d_j]$ 乘由试场方向给出的单位相位。取绝对值，把所有方向对齐。依次将与栈顶相反的符号配对，否则入栈，每个间隙上跨越的对数等于 $|S_j|$。每个无向配对至多对应 $2^m$ 个符号序列，且 $S_j^2\ge|S_j|$。故每个偶矩受协方差 $C$ 的同向实高斯 Wick 偶矩上界，奇矩为零。在四阶，Wick 四点值减去真实同向值为

$$
 e^{-a(d_1+d_3)}
 \big[\tfrac12e^{-2ad_2}-\tfrac18 e^{-4ad_2}\big]
 \ge \tfrac38 e^{-3a}.
$$

积分给四阶差至少 $(3/8)e^{-3a}\|f\|_1^4$。对指数级数逐项比较再取对数，使用高斯方差 $\le\|f\|_1^2/2$ 即得 (10)。特别地，方向恒定、幅度非负非零的试场具有严格负的四阶累积量。[原四点公式](open-block-bifurcation.md)

现在置 $d_H=\eta/h_0,\ d_V=\zeta/v_0$，逐型逐点取比。这两个函数有正的下、上界。对任一纤维，记 $p=h_0$ 或 $v_0$、$d=d_H$ 或 $d_V$，有 $C(dp)=p$。对称正核及
$2u(z)u(z')\le u(z)^2 p(z')/p(z)+u(z')^2p(z)/p(z')$ 给出

$$
 \langle d|m|,C d|m|\rangle\le\int d|m|^2 .
$$

用 $f=dm$ 试探路径律的熵变分，并用 (10)，得到

$$
 D(\nu\Vert Q)\ge \tfrac12\int d|m|^2
                 +c\left(\int d|m|\right)^4 .
 \tag{11}
$$

这里 $m$ 为该律的向量均值，$|m|\le1$ 保证统一常数。对每一交点用同一个首模比作 Young 估计，

$$
 \lambda_c\langle |h|,W|v|\rangle_H
 \le \tfrac12\left[\langle d_H,|h|^2\rangle_H+
                      \langle d_V,|v|^2\rangle_V\right] .
 \tag{12}
$$

每条 $(a,b)$ 项的两个权恰为 $v_{0,b}/h_{0,a}$ 与 $h_{0,a}/v_{0,b}$，求型和回到 (8)。于是在 $0\le\lambda\le\lambda_c$，(5) 极大值为零，(11) 的严格四阶余量迫使两个均值为零，代回 (5) 得全部条件律等于零场参考律。在 $\lambda\downarrow\lambda_c$ 的上侧，用 $\mathcal F_\lambda\ge0$、(11)–(12)、$|h|,|v|\le1$ 和 Jensen 得所有极大点的
$\|h\|_1+\|v\|_1\le C_L(\lambda-\lambda_c)^{1/4}$。

写 $G_Q(f)(z)=\mathbb E_Q[X(z)e^{Y_f}]/\mathbb E_Qe^{Y_f}$，逐型逐纤维作用记为 $G_H,G_V$。熵变分对一族固定另一族时的唯一等号给出所有极大点的方程

$$
 h=G_H(\lambda Wv),\qquad v=G_V(\lambda W^*h).
 \tag{13}
$$

对应律正是指数倾斜。沿试场线段求导为协方差，因此
$\|G_Q(f)-G_Q(f')\|_\infty\le2\|f-f'\|_1$。水平再竖直各用一次，将两个纤维积分合为面积积分，例如

$$
 |h_a(x,y)|\le4\lambda^2\sum_{b,c}\pi_b\pi_c w_{ab}w_{cb}
                      \int_{I^2}|h_c(s,z)|\,ds\,dz .
$$

竖直有对称界。因此这些极大点在一致范数也趋零。沿路径坐标的均值模连续性由有界倾斜与 $\mathbb E|X(z)-X(z')|\le C_L|z-z'|^{1/2}$ 给出。取各竖直纤维沿 $y$ 的连续代表，第一式把此一致模传到 $h$ 的 $y$ 坐标，沿 $x$ 则由路径律给出。接着第二式给出联合连续的 $v$。两式因连续性延伸到整闭方块。

## 4　双侧四阶累积量与唯一旋转轨道

在 $C(I^2;\mathbb R^2)^{D_H}$ 消去 $v$，写
$\mathcal T(h,\lambda)=h-G_H(\lambda W G_V(\lambda W^*h))$。
此映射在零附近实解析。路径指数的复化幂级数在小球上一致收敛，分母一致靠近一。线性化为 $I-\lambda^2K_L$。用 (8) 的左右特征函数作投影 $Pf=h_0\langle\eta,f\rangle_H$，对两个自旋坐标分别作用。临界处导数在补空间上可逆。对 $(I-P)\mathcal T=0$ 用解析隐函数定理得

$$
 h=h_0 A+w(A,\lambda),\quad Pw=0,\quad
 \|w\|_\infty=O_L(|A|^3),\qquad A\in\mathbb R^2 .
$$

常数项消失因零解始终存在，一次项消失因 $K_L$ 保持主空间，偶次项消失因取反对称。旋转和镜像等变性使约化方程为

$$
 A\big[1-\lambda^2/\lambda_c^2+b(\lambda)|A|^2+O_L(|A|^4)\big]=0 .
 \tag{14}
$$

为计算符号，沿一个固定方向写 $G(f)=Cf+D_3(f,f,f)/6+O(\|f\|_\infty^5)$。对水平标量场 $f$ 记
$\kappa_H(f)=\sum_a\pi_a\int dy\,\operatorname{cum}_4(\int f_a(x,y)\cos\theta_x\,dx;\,Q_a^H)$，竖直同理。逐纤维有 $\langle f,D_3(f,f,f)\rangle=\kappa(f)$。在 $\lambda=\lambda_c$，输入 $\epsilon h_0$ 的两个一阶场依次为 $\epsilon\zeta,\epsilon\eta$。两次三阶项分别为
$\lambda_c C_H W D_{3,V}(\zeta,\zeta,\zeta)/6$ 和
$D_{3,H}(\eta,\eta,\eta)/6$。与 $\eta$ 配对，由 $C_H\eta=h_0,\ \lambda_c W^*h_0=\zeta$，第一项化为 $\kappa_V(\zeta)/6$。补空间的线性项不贡献投影，故

$$
 b(\lambda_c)=-[\kappa_H(\eta)+\kappa_V(\zeta)]/6>0 .
 \tag{15}
$$

严格性来自 (10) 的四点计算及各纤维的正场。于是对 $\lambda_c\lt \lambda\lt \lambda_c+\delta_L$，(14) 有唯一小的正半径，且
$|A|^2=(\lambda^2/\lambda_c^2-1)/b(\lambda_c)+O_L((\lambda-\lambda_c)^2)$。

以 $\epsilon\eta,\epsilon\zeta$ 沿共同单位方向倾斜两族路径作试态，其均值为 $\epsilon h_0,\epsilon v_0$ 加一致 $O(\epsilon^3)$。两族熵各为 $\epsilon^2/2+O(\epsilon^4)$，(5) 总值为 $(\lambda/\lambda_c-1)\epsilon^2+O_{L,\lambda}(\epsilon^4)$。每个固定的临界右邻参数都有正极大值。第 3 节的一致小量控制使所有极大点均落入隐函数邻域，排除了零解和其他全局极大分支。固定方向 $N=A/|A|$ 后，沿此轴的镜像使逐点均值都平行于 $N$。它们的轴向分量是一致的
$|A|h_0+O_L(|A|^3)$ 和 $(\lambda/\lambda_c)|A|v_0+O_L(|A|^3)$。缩小 $\delta_L$ 后，整闭方块、所有活跃型的轴向分量有共同正下界 $m_*(L,\lambda)$。极大路径律由 (13) 唯一确定，全部极大点恰为一条共同旋转轨道。

## 5　指定真端口与三角砖墙

在一个开块中指定 $d$ 条互异的物理轨，每轨一个标记，轨型固定、标签和沿轨时间分别收敛。两个标记可以有相同的极限坐标。先删去一切触及标记轨的交点，该删边态与真态的密度比及其逆受 $\exp[2d\,n(g/t)\max w]$ 控制，故浴经验律仍集中在上述同一轨道。扣除标记使各本型经验律总变差仅为 $O(d/n)$。删边态中标记的参考路径与浴独立。浴旋转不变，故任何极限是该轨道上的唯一 Haar 推前。接回交点后，第 $a$ 型水平标记在标签 $y$ 的额外场趋于 $\lambda\sum_b\pi_b w_{ab}v_b(\cdot,y)$，竖直有对称公式。此处只需浴测度弱收敛及有界连续的带标签评价。先在共同紧集上一致控制再去紧集外质量即可。标记对直接交点的对数权绝对值为 $O(d^2g/t)=o(1)$。接回后的有界倾斜逐标记分解，各归一因子与共同方向无关。给定该 Haar 方向，标记在极限独立并取 (13) 的条件律，包括首末端。对物理标记角 $\theta_i$ 及每个 $q_i\in\{-1,0,1\}$ 得

$$
 M_t(q)=\mathbb E_{\rm block} e^{i\sum_iq_i\theta_i}
 \longrightarrow {\bf1}_{\sum_iq_i=0}\prod_i m_i^{|q_i|},
 \qquad m_i\ge m_* .
 \tag{16}
$$

$d$ 可在 $L,\lambda$ 固定后任取有限值，不要求对 $d$ 一致的收敛速度。

按砖墙将微观平面分割为

$$
 (in+(j\bmod2)n/2,\ jn)+\{0,\ldots,n-1\}^2,\qquad(i,j)\in\mathbb Z^2 .
$$

每块左右各一个邻块，上下各两个邻块，中心图为三角格。选 $D$ 内一个水平类型 $a_*$ 和一个竖直类型 $b_*$。对每一粗邻边只留 $P$ 条跨缝强边，将无量纲强度减到 $1$。因 $J_{\min}/t\ge1$ 对小 $t$ 成立，这是原铁磁图的删边和降强。以下坐标以 $0\le a_*\lt r,\ 0\le b_*\lt s$ 表示剩余类，$1\le h\le P$。

- 粗块 $(i,j)$ 的右缝在全局纵坐标 $jn+n/2+a_*+r(2h+(i\bmod2))$ 放水平边。同一方块两侧用到的行因 $i$ 奇偶不同而互异。
- 粗排 $j$ 的上缝每半段从某个 $qn/2$ 开始，在全局横坐标 $qn/2+n/4+b_*+s(2h+(j\bmod2))$ 放竖直边。相邻半段分离，同一半段上下接口使用相反奇偶的列。
- 每块另取局部 $(n/2+b_*,n/3+a_*,H)$ 为自由探针。该行与左右接缝各行互异。共有 $6P+1$ 个标记，全是不同的轨。

(3) 保证所有偏移的同余相位正确。先定 $P$ 再取 $n$ 大，保证每根轨落在指定的块或半段。每个原内键仅属一块，每条保留跨缝边仅属一对块。每种标记的极限坐标属于固定有限集，(16) 及 $m_*$ 适用于有限种砖型。

选 $0\lt s_0\lt \min(1/2,m_*/2)$。真块端口的归一密度记 $F$，共同角星的端口密度记

$$
 H(\theta)=\int\prod_i[1+2s_0\cos(\theta_i-\phi)]\,d\phi
$$

（圆角积分均用 Haar 概率）。在 (16) 的平衡电荷上取 Fourier 商 $\widehat R(q)=s_0^{\sum|q_i|}/M_t(q)$，其余取零。所得有限多项式一致趋向
$\int\prod_i[1+2(s_0/m_i)\cos(\theta_i-\phi)]\,d\phi\ge(1-2s_0/m_*)^{6P+1}>0$。故小 $t$ 时有概率密度 $R$ 使 $H=F*R$。真块双核 $F(U-V)F(U+V)$ 正定。将两份内部角写成 $r-s,r+s$，每个真边给出 $\exp(2K\cos\ell(U,r)\cos\ell(V,s))$，展开后积分为非负系数乘同函数张量平方之和。同时平移双变量再按 $R$ 平均，故 $F(U-V)H(U+V)$ 也正定。对全网所有块同时作此比较，公共跨缝余弦双核同样正定。乘积及坐标拉回保持正定。两模型的基本余弦角色期望差乘两配分函数，等于全局核在 $\sin(q\cdot U)$ 上二次型的两倍。因此真网关联大于等于星网关联。[多端正核比较 (T1)–(T7)](fourier-port-comparison.md)

每条真接缝与两个星臂串联，端角积分后得到 $1+2c\cos\psi$，其中 $c=s_0^2 I_1(1)/I_0(1)>0$。$P$ 个通道同端并联，则每粗边势权为 $W_P(\psi)=(1+2c\cos\psi)^P$。两个不同块 $B,B'$ 的真探针满足

$$
 G(p_B,p_{B'})\ \ge\ s_0^2\,G^{(1)}_{\Lambda,P}(B,B')
 \tag{17}
$$

对含它们的每个有限粗自由域 $\Lambda$ 成立。这里先对有限网络作正核比较，再由 Ginibre 把删弱图嵌回原固定参数的自由无限体积。

为说明 (17) 排除原图的一致指数界，重述粗模型所用的有限通道论证。$W_P$ 的 Fourier 序列是 $(c,1,c)$ 的 $P$ 次卷积，对称、支撑 $[-P,P]$、无内零且对数凹。其一次与零次系数比等于在密度正比于 $W_P$ 下的 $\cos\psi$ 均值，随 $P\to\infty$ 趋一。固定 $P$ 使该比 $>1/2$。对偶蜂窝高度的势为 $-\log\widehat W_P$，支撑外取 $+\infty$，满足对称凸及 $V(1)\lt V(0)+\log2$。Lammers 的三价周期平面高度定理排除了平移不变的绝对高度 Gibbs 概率。[Lammers，定义 2.3–2.4 与定理 2.5](https://arxiv.org/pdf/2012.09687v3#page=3)

具体地，每条带标签通道可空或容一条有向线。零源时将各点入线与出线均匀匹配成圈。对不同粗点 $b,c'$，抽出两点以外的无向配对，再将 $m$ 条跨两点的线段定向。零源和强度二源的跨段定向数分别为 $\binom m{m/2}$ 与 $\binom m{m/2+1}$，其余段和回圈的因子相同，故二次谐波为 $\mathbb E_0[m/(m+2)]$。同圈访问两点要求 $m\ge2$。又每条通道的齐次边因子 $c z_b^2+z_bz_{c'}+c z_{c'}^2$ 可分解为两个非负系数线性式。其乘积实稳定，抽取其余顶点的平衡系数并将一端置一，余下一元多项式实根非正，Newton 不等式给二次谐波不超过一次谐波平方。因此
$\mathbb P_0(\text{同圈访问 }b,c')\le2[G^{(1)}_{\Lambda,P}(b,c')]^2$。
在单连通粗域外面高度设零，一个面的绝对高度受绕它的线圈对一条东射线的总穿越数控制，每条有非零绕数的圈又跨相反的西射线。射线取横向穿过每条斜粗边的内部，粗边穿越重数至多 $P$。取一东一西交边的下端点，除面旁有限种同端情形，距离为 $j$ 的交边对数 $O(1+j)$。若 (17) 右端受统一粗距离指数上界，则东、西交边双和随距离可求和，给每面与每域一致的高度一阶矩界。零外界穷尽得到逐坐标紧的极限，有限域的离散边界条件核保持 DLR 性。再作格平移的 Følner 平均取极限，产生与 Lammers 定理矛盾的平移不变绝对高度 Gibbs 概率。故 (17) 的真片无统一指数衰减。此推论在 $P,n,g,t$ 都已固定后取无限体积。[真实砖墙与高度估计 (B5)–(B9)](open-block-lattice-comparison.md)

## 6　同一物理片中的任意根

给定固定 $g,t>0$。若某个根 $o$ 的 $\Xi_o$ 有限，取片内任一微观周期代表 $v$。沿正键有限路从 $v$ 到 $o$ 选有向单位流 $f$，使 $\operatorname{div}f=\delta_o-\delta_v$。在包含该路和目标 $z$ 的自由有限盒，记 $C(A)$ 为整数源 $A$ 的 Bessel 配分权除以零源权。对每条路径边，固定 $K_e=J_e/t>0$，

$$
 c_e=\inf_{m\in\mathbb Z}
 \frac{\sqrt{I_{|m+1|}(K_e)I_{|m-1|}(K_e)}}{I_{|m|}(K_e)}>0 .
$$

确实，所有有限项正，且 Bessel 幂级数给 $I_m(K)=(K/2)^m(1+O_K(1/m))/m!$，故该比在两尾趋一。同胞正键在此式用其实际强度 $gw_{ab}/t$。设 $c_f=\prod_{e\in f}c_e>0$。逐边几何平均将任一流与其平移 $\pm f$ 比较，再在源层求和作 Cauchy–Schwarz，得

$$
 C(A+\operatorname{div}f)C(A-\operatorname{div}f)\ge c_f^2 C(A)^2 .
$$

每个角色的归一系数在 $[0,1]$。取 $A=\delta_v-\delta_z$ 并过自由极限，得到 $G(v,z)^2\le c_f^{-2}G(o,z)$。故对片内有限多个周期代表均有 $\sum_z G(v,z)^2\lt \infty$。常数无需在不同 $g,t$ 间一致。[整数源插入的双移证明 (T9)](fourier-port-comparison.md)

以每个代表的物理胞为中心取胞坐标 $\ell^\infty$ 方盒。半径 $R$ 壳层上转子总数 $\le C R$。若所有充分大 $R$ 的有限型代表壳层关联总和均 $\ge\epsilon$，按壳逐次用 Cauchy–Schwarz，有限个代表的平方和至少包含 $\sum_R \epsilon^2/(CR)=\infty$，矛盾。故同一个半径可使各型根到盒边界的关联和均小于某个 $q\lt 1$。本片边界包含于胞壳层，有限自由内盒的关联又受无限关联上界。Lieb–Rivasseau 的任意图切割不等式给 $G(v,z)\le\sum_{b\in\partial S}G_S(v,b)G(b,z)$ 对 $v\in S,z\notin S$ 成立。每步在新根放置其周期代表的平移盒，界 $q$ 迭代 $\lfloor\mathrm{dist}_\infty(v,z)/R\rfloor-1$ 步，得全片统一指数上界。反向含意由二维求和立即成立。由此 (17) 排除每个根的有限易感性，既不需交换两类轴的对称性，也不对断开的片换根。[van Engelenburg 与 Lis，引理 16–17](https://doi.org/10.1007/s00220-022-04550-3)

## 7　热侧、取序与夹逼

这里给出对 (2) 所需的热侧界。固定 $u=g/t^2$。对每个真边记 $R(J_e/t)=I_1(J_e/t)/I_0(J_e/t)$。在整数单源汇流中择一条同向简单路，沿路逐边减一。按路分类后平移为零源流的子集。Bessel 的相邻系数比随阶数不增，故每一使用边的权比至多 $R(J_e/t)$。以所有容许路线的乘积和上界基本关联。以下加宽路线集，以便直接算出临界常数。[基线的流剥离与路线权估计](crossed-array-methods.md)

在每个换轨后的状态保留轨型和当前胞的两种余数。若在水平型 $a$、起点列余数 $b$，先沿 $+$ 或 $-$ 方向直走任意 $\ell\ge0$ 步，再在终点的 $b'$ 切至竖直轨。该项为强边 $R$ 乘积乘 $R(utw_{ab'})$。零步可重复计数，给上界。竖直对称定义。如此得到有限非负转移矩阵 $D_t$。开头也可看成没有先行换轨的出发状态，末尾容许任意一段没有换轨的强行程。强行程的和因几何衰减有限。水平每一方向的一整周期权为

$$
 A_a(t)=\prod_{b=0}^{s-1}R(J^H_{ab}/t)=1-\frac{st}{2H_a}+O(t^2).
$$

这是 $R(K)=1-1/(2K)+O(K^{-2})$ 的展开。到指定终余数的全部行程和为 $(1+O(t))/(1-A_a(t))=2H_a/(st)+O(1)$，两个方向相加。又 $R(utw_{ab'})=utw_{ab'}/2+O(t^3)$，从而水平至竖直该项趋于 $2uH_a\pi_{b'}w_{ab'}$。竖直至水平项趋于 $2uV_b\pi_{a'}w_{a'b}$。极限矩阵的像由仅依轨型的函数构成。限制在此像所在的型子空间上，矩阵为

$$
 2u\begin{pmatrix}0&\operatorname{diag}(H)W\\
                    \operatorname{diag}(V)W^*&0\end{pmatrix}.
$$

这里 $W,W^*$ 使用 (5) 所用的加权内积约定。非零谱在此子空间计算。用对角平方根相似变换后是自伴的二部矩阵，其正首根为 $2u\sigma_D$。因此 $2u\sigma_D\lt 1$ 时，小 $t$ 有 $\rho(D_t)\lt 1$。固定这样的 $t$，将每条行程的步数加换轨步数乘以一个小的正指数权 $e^{\varepsilon(\ell+1)}$，整周期和仍收敛且谱半径连续地保持小于一。对换轨次数求几何矩阵级数，含两端无换轨行程也可求和，得与根型和位置一致的指数关联上界。这一计数容许在同胞连着换轨，对第 8 节多个真实轨种时同样适用。

冷侧取 $L_j\to\infty$，各自独立地取
$\lambda_j=\lambda_c(L_j)+\tfrac12\min(\delta_{L_j},1)$。
由 (9)，$u_j=\lambda_j/L_j>1/(2\sigma_D)$ 且趋于该值，可取下降子列。为每个固定 $j$，依次定 $s_0$、$P$、足够小的 $t$ 与相应 $n$，第 5–6 节已给这一组实际固定参数的无限易感性。给任何 $u>1/(2\sigma_D)$，先选 $u_j\lt u$，对所有充分小 $g>0$ 应用于 $t_j=\sqrt{g/u_j}$。保持同一个 $g$，降到 $t=\sqrt{g/u}$ 时每个铁磁无量纲耦合都增大，故同样无限。热侧取任意 $u\lt 1/(2\sigma_D)$，上一段给 $t=\sqrt{g/u}$ 及其上所有温度的有限性。令两侧 $u$ 逼近，得 (2)。整个论证未要求分岔窗口、端口均值或开块收敛速度对 $L\to\infty$ 一致。

## 8　多种真实轨、可重算的特例与文献边界

若每个 $a$ 型物理行有有限个独立水平轨种 $i$，每个 $b$ 型物理列有有限个独立竖直轨种 $j$，允许各自的强边 $J^H_{ai,b},J^V_{a,bj}>0$ 以及每胞每对真转子的交点权 $gw_{ai,bj}\ge0$。假设沿线强边保持轨种，所有额外键均为所列的同胞横纵交点。以 $\alpha=(a,i),\,\gamma=(b,j)$ 取型，密度 $\pi_\alpha=1/r,\ \pi_\gamma=1/s$。类型密度之和可以大于一。此时

$$
 B_{\alpha\gamma}=\sqrt{\pi_\alpha H_\alpha}\,w_{ai,bj}
                      \sqrt{\pi_\gamma V_\gamma},\qquad
 H_\alpha^{-1}=\sum_b(1/s)/J^H_{ai,b},\quad
 V_\gamma^{-1}=\sum_a(1/r)/J^V_{a,bj}.
 \tag{18}
$$

证明中的速度仍为 $n$。每型恰有 $n\pi_\alpha$ 条独立的真实轨，零交点时即使两轨标签相同，它们的微观角也独立。因此第 1 节给每个真实种一个独立的 $\pi_\alpha$ 熵项，每对交点恰贡献 $\pi_\alpha\pi_\gamma w_{ai,bj}$ 的能量。第 2–4 节仅用正有限测度上的伴随和交点支撑连通，照此计数即得 (6)–(15)。第 5 节可在所选横型及竖型各只使用一种真实轨作接缝。删去 $d$ 条标记的浴场估计只多一个有限的最大对向轨种数。第 6 节每胞顶点数有限。第 7 节每个允许的终点种增加一个相同形式的换轨项，可能的连续零行程换轨已计入 $D_t$，其单步权 $O(t)$ 不改变极限。故每片的 (2) 对 (18) 也成立。

以下算例可直接检验各因子。

1. 单型 $r=s=1$ 得 $\sigma=w\sqrt{H V}$。若只有一项 $w_{a_0b_0}=w>0$，活跃片的 $\sigma=w\sqrt{H_{a_0}V_{b_0}/(rs)}$，每次遇到活跃正交轨的间距在两方向恰为 $s,r$。用这些间隔的强链首 Fourier 系数乘积可独立读出两项密度。若两非零对没有共同型，则两片各自有阈值，完整周期平均取较大者。
2. $r=s=2$，取 $J^H=\left(\begin{smallmatrix}1&3\\2&2\end{smallmatrix}\right)$、$J^V=\left(\begin{smallmatrix}1&8\\3&8\end{smallmatrix}\right)$、$W=\left(\begin{smallmatrix}1&0\\1&2\end{smallmatrix}\right)$。水平调和均值为 $(3/2,2)$，竖直为 $(3/2,8)$。$B=\left(\begin{smallmatrix}3/4&0\\\sqrt3/2&4\end{smallmatrix}\right)$，$\operatorname{tr}(BB^*)=277/16,\ \det(BB^*)=9$，故 $\sigma=\sqrt{(277+\sqrt{67513})/32}=4.095853995\ldots$。还可在微观尺度复算第 7 节的八状态矩阵。固定 $u=0.1$，用 $8192$ 个等距圆角对 $e^{K(\cos\theta-1)}$ 与其乘 $\cos\theta$ 作周期求和得 $R(K)$，每方向按一周期分子除 $1-A_a(t)$ 或其竖直对应项，零步两次计入。以 $D_t^2$ 作幂迭代。$t=0.1,0.05,0.025,0.0125$ 时，$\rho(D_t)/(2u)$ 分别为 $4.089210,4.092815,4.094400,4.095143$。
3. 一胞有 $m$ 个独立同参水平转子、$k$ 个独立同参竖直转子，各对交点均为 $w$。在有限 $L$ 已有精确检验。对称类型通道的线性方程是 $h=\lambda k w C_Hv,\ v=\lambda m w C_Vh$，类型零和通道的一阶交点映射为零。由于两个方向的单坐标协方差互为张量因子，$\lambda_c^{-1}=w\sqrt{mk\,\|C_H\|\|C_V\|}$。故 (18) 给出的 $\sigma=w\sqrt{mk\,H V}$ 与有限块独立计算吻合。再从真微观强链读出 $a_H=I_1(H/t)/I_0(H/t),\ a_V=I_1(V/t)/I_0(V/t)$。将零步只计一次，沿每条强线所有双向行程的和恰为 $d_X=(1+a_X)/(1-a_X)$。允许全部同胞连续换轨的路线矩阵首根为 $\sqrt{mk}\,R(utw)\sqrt{d_Hd_V}\to 2uw\sqrt{mkHV}$。这个有限温检算与开块计算使用相同的真实物种数。若 $m=k$ 且只按同编号配对，则模型正好分解为 $m$ 个自旋互不重合的原二轨阵列，每根的系数回到 $w\sqrt{HV}$。若仅将一个物理角重复记为几个名字，零交点独立性和上述熵项即不成立。

Harbaugh 与 Stroud 已研究两组正交平行线网的 Josephson 交点，出版摘要明确其单线精确处理、线间平均场闭合，并研究有理磁通。该几何和单线输入与这里重合。本稿基于固定参数自由极限的基本易感性，给出周期强边、任意非负交点矩阵及分量依赖的严格首项。本文核对了该文出版摘要，全文中的零场均匀系数未核。另有平行强链的方格 XY 计算，附录 A6–A11 明列单链易感性、链均场平方根估算和对真实系数的数值估计，其交点拓扑不同。[Harbaugh–Stroud，Phys. Rev. B 58, 9421 (1998)](https://doi.org/10.1103/PhysRevB.58.9421) · [Arrigoni、Fradkin 与 Kivelson，附录 A6–A11](https://arxiv.org/pdf/cond-mat/0309572#page=7)

本篇沿用同质阵列分析的基本易感性定义与有限器件。新增的论证集中在 (4) 的型别时钟、(6)–(15) 的开块谱和全局分岔、同余端口、二维平方换根及 (18) 的真实轨种计数。[同质阵列分析](homogeneous-coherence.md)
