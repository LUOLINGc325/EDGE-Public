# 偶数周期方格的非高斯多极展开与绕流下界

设 $t=k_{\mathrm B}T>0$，$K=J/t$。在边长 $n$ 的正方形环面上，把每条粗边串接成 $\ell$ 条强度 $J$ 的余弦键，$\ell$ 为固定正整数。记 $\mathcal Z_{n,K}(w)$ 为对偶整数闭一形式具有周期 $w\in\mathbb Z^2$ 的零扭角配分权重，$F_{n,J}(\alpha)$ 为原图两周期的总扭角自由能。以下距离均为环面图距离，边不计方向地各计一次。

**定理。** 存在只依赖 $\ell$ 的函数 $a_\ell(K)\to0$，使充分大的 $K$、所有偶数 $n\ge4$ 和所有整数 $w$ 满足
$$
 \frac{\mathcal Z_{n,K}(w)}{\mathcal Z_{n,K}(0)}
       \ge \exp[-a_\ell(K)|w|^2]. \tag{1}
$$
存在 $K_\ell\lt \infty$，使 $K\ge K_\ell$ 时，所有整数 $n\ge3$ 都满足
$$
 D^2_\alpha F_{n,J}(0)\succeq \frac{t}{3} I_2. \tag{2}
$$
因此对固定 $K\ge K_\ell$，任意单位方向的平方环面平衡螺旋模量有严格正的共同下极限下界。热力学 Hessian 的整列收敛仍是独立问题。这里证明的是原标准余弦模型。所用几何来自 Kharash–Peled（下称 KP），所用非高斯解析估计来自 Fröhlich–Spencer（下称 FS）。[扇区构造](low-temperature-helicity.md)

## 1　整数扇区与实高度积分

在每条微键上作整数傅里叶展开，度二顶点迫使串联电流相等，故粗边的电流 $j$ 具有权重 $I_{|j|}(K)^\ell$。将无源流旋转九十度得到对偶闭一形式。坐标取 $0,\ldots,n-1$，正向边取 $x\to x+e_i$。置 $\psi_{x,i}=w_i{\bf1}_{x_i=n-1}$，则周期为 $w$ 的每一整数闭一形式唯一写成 $\nabla h+\psi$，其中整数高度 $h$ 满足 $h(0)=0$。这由减去割缝代表并沿路径积分得到。置 $\sigma(x)=w\cdot x/n$，于是
$$
 b=\psi+\nabla\sigma,\qquad b_{x,i}=w_i/n,\qquad \sum_e b_e^2=|w|^2. \tag{3}
$$

令 $P(x)=\mathcal I_K(x)^\ell$，其中 $\mathcal I_K$ 是 FS Appendix B 的插值。可乘与 $x$ 无关的正常数，使整数值为 $I_{|j|}(K)$。取 $\ell$ 次幂后 $P$ 在实轴正、偶，在 $|\operatorname{Im}z|\lt (2\pi)^{-1}\log(\varepsilon K)$ 内解析无零点，其中 $\varepsilon>0$ 可固定充分小。令 $L=\log P$，选取在实轴为实的解析支。FS §6 (c)、(d) 给出，在下文使用的条带内，对 $x,h,u$ 实有
$$
 \log\frac{|P(x+iu)|}{P(x)}
       \le \frac{C_\ell}{K} u^2 e^{2\pi |u|},\qquad
 |L'(x+h+iu)-L'(x)|
       \le \frac{C_\ell}{K} (|h|+|u|) e^{2\pi|u|}. \tag{4}
$$
第一式把原文 $|u|\le1$ 与 $|u|>1$ 两个界合在一起。将第二式相应对数导数的纵向差商取 $u\to0$，由解析性得到 $|L''(x)|\le C_\ell/K$。所有插值估计对实部一致。[FS 原稿 §6 (a)–(d)](https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1981-2002/P_81_25/P_81_25_web.pdf#page=105) · [FS Appendix B (B.1)–(B.14)](https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1981-2002/P_81_25/P_81_25_web.pdf#page=148)

将 $\phi(0)=c$ 在 $[0,1)$ 上积分，其余相对高度 $y_x=\phi(x)-c$ 在实轴上积分，$y_0=0$。记乘积 Lebesgue 测度为 $d\phi$，$v=\nabla\phi$。用质量为 1 的 Fejér 核近似点上的整数梳，取截断 $H\ge1$，
$$
 \lambda_H(s)=1+2\sum_{m=1}^H f_H(m)\cos(2\pi m s),\qquad
 f_H(m)=1-\frac{m}{H+1}.
$$
在有割缝的积分中作 $\phi_{\rm old}=\phi+\sigma$（$\sigma(0)=0$），得到
$$
 Z_H(w)=\int \prod_e P(v_e+b_e)\prod_x\lambda_H(\phi(x)+\sigma(x))\,d\phi,
 \qquad Z_H(w)\longrightarrow\mathcal Z_{n,K}(w). \tag{5}
$$
为验证极限，先撤去 $\sigma$ 代换，再把非根坐标逐个按整数平移周期化。实轴上 $L''\ge-C_\ell/K$ 蕴含 $P$ 在每个单位区间的上确界至多是两端较大值的 $e^{C_\ell/(8K)}$ 倍。整数 Bessel 权重的阶乘尾给出可求和的单位区间上包络。选取生成树，以树边整数差参数化全部根化整数高度，树外边权用全局上界控制。根及其余坐标的小数部分在一个单位区间内改变，树边差所需的包络仅多有限个整数平移。周期化级数因此在紧基本域上一致绝对收敛且连续。跨越根坐标的单位边界时将所有高度同移一个整数，得到各坐标均为周期的函数。乘积 Fejér 核的近似恒等性质取出零点值，即根化整数高度之和。固定体积的实基积分也由生成树可积性得到。

## 2　周期分离方块和初始活动度

在偶边环面应用 KP Proposition 2.1 与 Theorem 2.2 的几何和三角恒等式。记非零整数荷为 $q$，$Q=\sum_x|q(x)|$，$d=\operatorname{diam}(\operatorname{supp}q)$。取 KP 的 $M=2^{16}$、$\alpha=7/4$。在每级 $k$ 取最少个可跨割缝的 $2^k$ 周期方块覆盖支撑，记为 $\mathcal S_k$。当该级至少有两块时，$\mathcal S_k^{\rm sep}$ 由与每一其他方块相距至少 $2M2^{\alpha(k+1)}$ 的方块组成，一块的覆盖令该集为空。置 $S=\sum_{k\ge1}|\mathcal S_k^{\rm sep}|$。中性非零荷满足 $d\ge1$。KP 定义的 $A=\sum_{k=0}^{\lceil\log_2(Md^\alpha)\rceil}|\mathcal S_k|$ 满足
$$
 \log_2(1+d)\le A\le D_1(|\operatorname{supp}q|+S)\le D_1(Q+S). \tag{6}
$$
图直径与覆盖均在环面上计算。[KP §§1.1、2.1–2.2](https://arxiv.org/pdf/1711.04720#page=8)

这里调整 KP (4.14) 的初始正混合。令 $p_H(m)=m^{-2}/\sum_{j=1}^H j^{-2}$，则
$$
 \lambda_H(s)=\sum_{m=1}^H p_H(m)
       [1+u_H(m)\cos(2\pi m s)],\qquad
 u_H(m)=2 f_H(m)/p_H(m)\le 2\zeta(2)m^2 .
$$
各点独立选择 $m$ 后，照 KP Lemma 4.3 的三角恒等式合并簇，其余步骤不依赖初始混合概率。因而点核的乘积成为有限个荷族 $\mathcal E$ 的凸组合，每族为 $\prod_{q\in\mathcal E}[1+B_q\cos(2\pi\langle\phi+\sigma,q\rangle)]$。每族的荷支撑两两不交，至多一个荷总量非零。各族系数、$B_q$、方块选择均独立于 $w$。KP (4.19)–(4.20) 反复合并的乘积界在保留初始权重时给出
$$
 |B_q|\le e^{D_2 A}\prod_{x\in\operatorname{supp}q}|u_H(|q(x)|)|
     \le e^{C(A+Q)}. \tag{7}
$$
最后一步用 $\log(2\zeta(2)m^2)\le C m$。此处若直接采用 KP (2.7) 中较粗的 $e^{q(x)^2}$，下文的线性荷量增益就不足以控制它。对每个固定族先积分整体坐标 $c$，中性因子与 $c$ 无关，唯一可能的非中性因子的余弦积分等于零。此后只保留中性荷。[KP §4.2，特别是 (4.11)、(4.14)–(4.20)](https://arxiv.org/pdf/1711.04720#page=20)

以下还用到 KP Theorem 2.2(b),(c)。同一族内 $q\ne q'$ 的支撑距离至少为 $M\min(d,d')^\alpha$。若 $s\in\mathcal S_k^{\rm sep}(q)$，其内净荷 $m_s=\sum_{x\in s}q(x)$ 是非零整数。后者来自将 $q$ 分成方块内外两部分并用 (c)。两条性质均在删除非中性因子后保留。[KP Theorem 2.2 与 (2.8)](https://arxiv.org/pdf/1711.04720#page=9)

## 3　有界边差的周期波

固定一个中性荷族。取直径端点之一 $j_q$，令 $D(q)=\{x:\operatorname{dist}(x,j_q)\lt 2d\}$，$D^+(q)$ 为其一步邻域。对每个 $q$ 和每个 $r>0$ 构造实波 $a_q$。它及其离散拉普拉斯的支撑都在 $D(q)$ 内，对 $q'\ne q$ 且 $d'\le2d$，它在 $D^+(q')$ 上为常值。另有绝对常数 $c,C>0$ 满足
$$
 \|\nabla a_q\|_\infty\le r,\qquad
 \sum_e|\nabla_e a_q|^2\le Cr^2(Q+S),\qquad
 \langle a_q,q\rangle\ge c r(Q+S). \tag{8}
$$

先在偶环面两种棋盘颜色中，取 $\sum |q(x)|$ 较大的一种，在该色顶点令 $a_0(x)=r\,\operatorname{sgn}q(x)$，其余取零。于是 $\langle a_0,q\rangle\ge rQ/2$。同色没有相邻点，各个非零点贡献四条边，故 $\sum |\nabla a_0|^2\le4r^2Q$。当 $d=1$ 时，二部图中此中性荷恰有两个相邻支撑点且绝对荷相等，选包含 $j_q$ 的颜色即可保证 $\operatorname{supp}\Delta a_0\subset D(q)$。当 $d\ge2$ 时，支撑及其一步邻域都在该球内。若 $d'\le2d$，两荷支撑间距至少为 $M(d'/2)^\alpha$，而 $D^+(q')$ 位于距其中心 $2d'$ 内，故 $a_0$ 在其中为零。这给出 KP Lemma 4.5 所需的几何性质。

只使用 $k\ge10$ 的分离方块。在此范围，KP Proposition 4.7 证明的 (4.26) 取振幅参数为 1，给出实函数 $h_s$，其值域为 $[0,\log(6/5)]$。令 $N_j(s)$ 表示距 $s$ 至多 $j$ 的顶点。$h_s$ 在 $N_{2^{k-3}}(s)$ 上等于 $\log(6/5)$，支撑在 $N_{2^{k-1}}(s)$，在每个上述 $D^+(q')$ 上为常值，且 $\sum_e|\nabla h_s|^2\le C$。具体地，KP 以内外半径 $2^{k-1}+2^{k-3}$、$2^{k-1}+2^{k-2}$ 之间的截断对数作轮廓，在较小荷的 $D^+$ 并集的各连通分支上取统一的轮廓值。其 (4.27)、(4.28) 分别给出 $\langle h_s,q\rangle=\log(6/5)m_s$ 和与 $k,n$ 无关的能量界。取 $a_s=r\,\operatorname{sgn}(m_s)h_s$，则每块的配对至少为 $r\log(6/5)$，每块的梯度平方和至多为 $Cr^2$。若 $x\in s\cap\operatorname{supp}q$，$\nabla a_s$ 每个非零边的两端及其支撑均在距 $x$ 小于 $3\cdot 2^k$ 的范围内。另一覆盖方块上有荷点，故 $d\ge2M2^{\alpha(k+1)}>3\cdot2^k+1$，由此 $\operatorname{supp}a_s$ 和 $\operatorname{supp}\Delta a_s$ 都在 $D(q)$。[KP Lemma 4.5 及 Proposition 4.7 的大尺度构造 (4.26)–(4.34)](https://arxiv.org/pdf/1711.04720#page=25)

为控制各尺度对同一条边的贡献，在六种 $k\bmod 6$ 中只取 $k\ge10$ 的分离方块总数最多的一种，记入选块集为 $\mathcal B$。每个最小覆盖的块数至多为 $|\operatorname{supp}q|$，所以
$$
 S\le9Q+6|\mathcal B|. \tag{9}
$$
同尺度的入选波由分离距离保证梯度支撑不交。对于尺度 $k'\ge k+6$ 的大块 $s'$ 和小块 $s$，取 $x\in s\cap\operatorname{supp}q$。若 $x\in s'$，小波梯度边两端距 $s'$ 均小于 $3\cdot2^k\le2^{k'-3}$，故大波在这些端点上取同一常值。若 $x\notin s'$，则 $x$ 属于大尺度的另一覆盖块，距 $s'$ 至少为 $2M2^{\alpha(k'+1)}$，从 $x$ 走 $3\cdot2^k$ 步仍在大波支撑之外。同理，单点波的梯度边关联一个荷点，该点在大块内时两端均在常值层内，该点在外时两端均远离支撑。这就保证对一个荷的全部入选波，任一边至多有一个非零梯度。取 $a_q=a_0+\sum_{s\in\mathcal B}a_s$。逐个配对求和，用 (9) 得 (8) 的配对下界。平方和按边直接相加，方块波的值域长度至多为 $r$，单点波的边差也至多为 $r$，得到 (8) 的另外两界。舍去低层和稀疏选层免除了相邻尺度覆盖的相容性要求。

对不同荷 $q,q'$，若 $d'\le d$，则 $a_q$ 在 $D^+(q')$ 上为常值，而 $\nabla a_{q'}$ 的非零边两端均在 $D^+(q')$，故两者的非零梯度边也不交。又 $\langle a_q,q'\rangle=0$，因为在 $d'\le2d$ 时 $q'$ 中性且 $a_q$ 在其支撑上常值，在 $d'>2d$ 时由分离距离 $M d^\alpha>2d$ 得 $\operatorname{supp}q'\cap D(q)=\varnothing$。因此对任意 $\eta_q\in\{-1,0,1\}$，
$$
 A_\eta=\sum_q\eta_q a_q,\quad q_\eta=\sum_q\eta_q q,\quad
 \|\nabla A_\eta\|_\infty\le r,\quad
 \langle A_\eta,q_\eta\rangle=\sum_q|\eta_q|\langle a_q,q\rangle. \tag{10}
$$
每个 $\nabla a_q$ 的非零边数至多 $C d^2$，这是环面半径 $2d+1$ 球的有界度和方格点数上界。

## 4　边差管域中的同时复平移

取 $r=(16\pi)^{-1}\log K$。充分大的 $K$ 使 $r+1$ 严格位于 (4) 的解析条带内。对每个展开符号配置，将全部相对高度沿 $i[A_\eta-A_\eta(0)]$ 同时平移。中性保证减去根值不会改变 (10) 的配对。整条路径上的每个虚边差的绝对值至多 $r$。现验证积分恒等式，而不对单个高度虚部施加限制。以 $G(y)$ 表示一个配置的解析被积函数，即 $\prod_eP(v_e+b_e)$ 乘以相应的指数角色，令 $u=A_\eta-A_\eta(0)$。对 $0\le s\le1$，(4)、(10) 给出 $|G(y+isu)|\le C_{\eta,n,K}\prod_eP(v_e+b_e)$，右端可积。取光滑截断 $\chi_R(y)=1$ 于半径 $R$ 内、在半径 $2R$ 外为零，并使 $|\nabla\chi_R|\le C/R$。由解析性
$$
 \partial_sG(y+isu)=i\sum_{x\ne0}u_x\partial_{y_x}G(y+isu).
$$
先在紧集积分并对实变量分部积分，再对 $s$ 积分，得两端截断积分之差绝对值至多 $C_{\eta,n,K,u}/R$。令 $R\to\infty$ 便得到精确平移。体积相关常数只用于每个有限体积内的这个等式。

令 $\xi_{q,e}=\nabla_e a_q$，对实边场 $v$ 定义
$$
 M_q=\frac{C_\ell}{K}e^{2\pi r}\sum_e\xi_{q,e}^2,\quad
 R_q(v)=e^{-M_q}\prod_{\xi_{q,e}\ne0}\frac{P(v_e+i\xi_{q,e})}{P(v_e)},\quad
 z_q=B_q\,e^{-2\pi\langle a_q,q\rangle+M_q}. \tag{11}
$$
在 $M_q$ 取 (4) 第一式的上界常数，则 $|R_q|\le1$ 且 $R_q(-v)=\overline{R_q(v)}$。由于不同荷的非零梯度边不交，符号 $\eta_q=+1$ 或 $-1$ 在该荷边集上分别产生 (11) 的复比值或其共轭，零符号给 1。指数角色的模因子按 (10) 逐荷相乘。对所有符号求和后，每族对 $Z_H(w)$ 的积分正好为
$$
 \int\prod_eP(v_e+b_e)
 \prod_{q\in\mathcal E_0}
 [1+z_q\,\operatorname{Re}\{R_q(v+b)
        e^{\,2\pi i\langle\phi,q\rangle+i\delta_q}\}]\,d\phi,\qquad
 \delta_q=2\pi\langle\sigma,q\rangle\bmod 2\pi\ \in[-\pi,\pi]. \tag{12}
$$
$\mathcal E_0$ 为该族的中性部分。这里的 $z_q,R_q$ 与 $w$ 无关。展开 (12) 中的实部，余弦系数是 $\operatorname{Re}R_q$，正弦系数是 $-\operatorname{Im}R_q$。两者分别偶、奇。这给出原稿 (C5) 的精确形式。

由 (6)–(8)、(11)，存在绝对 $c,C>0$ 使
$$
 |z_q|\le \exp[-u_\ell(K)(Q+S)],\qquad
 u_\ell(K)=c r-C-C_\ell K^{-1} e^{2\pi r}r^2\ \longrightarrow\infty. \tag{13}
$$
因 $Q\ge1$ 且 $\log(1+d)\le (\log2)D_1(Q+S)$，(13) 给出
$$
 \sup_{\mathcal E,q}|z_q|(d^4+d^2Q^2)\le\epsilon_\ell(K)\longrightarrow0. \tag{14}
$$
以上常数对 $n,H,\mathcal E$ 一致。特别地，充分大的 $K$ 使所有 $|z_q|\le1/8$。

对任意实 $x$ 及 $|\xi|\le r$，(4) 给 $|L'(x+i\xi)-L'(x)|\le C_\ell K^{-1}(1+r)e^{2\pi r}$。在 $x+i\xi$ 的半径 1 圆上以 (4) 控制 $L'(z)-L'(x)$，再用 Cauchy 公式，得到
$$
 |L''(x+i\xi)|\le C_\ell K^{-1}(r+2)e^{2\pi(r+1)}.
$$
两界在充分大的 $K$ 都至多为 1。沿 $v+sb$ 对 $\log R_q$ 求一、二阶导数，每项分别为 $b_e[L'(y+i\xi)-L'(y)]$、$b_e^2[L''(y+i\xi)-L''(y)]$，$y=v_e+sb_e$。至多有 $Cd^2$ 项。恢复 $R_q$ 时再加一阶对数导数的平方，因 $|R_q|\le1$ 得
$$
 \left|\frac{d^m}{ds^m}R_q(v+sb)\right|
        \le C d^{2m}\|b\|_\infty^m,\qquad m=1,2. \tag{15}
$$
(14)、(15) 即原证明所需的 (C7)、(C6)。[FS §6，(6.18)–(6.26)](https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/FROHLICH/1981-2002/P_81_25/P_81_25_web.pdf#page=112)

## 5　扇区比与奇数周期的比较

将整数荷 $q$ 的正负单位逐对配对。每对可由长度至多 $d$ 的环面路径连接。沿任一边，$\nabla\sigma$ 模 1 等于相应的有向常数 $b_e$。取圆周距离并叠加，给出 $|\delta_q|\le \pi Qd\|b\|_\infty$，其中端点相位选最短代表。在 (12) 的方括号中暂用 $sb,s\delta_q$ 并取对数 $g_q(s)$。括号至少为 $1-|z_q|\ge7/8$。由 (14)、(15) 和对相位的两次求导，交叉项用 $2xy\le x^2+y^2$ 吸收，得
$$
 |g_q''(s)|\le C|z_q|(d^4+d^2Q^2)\|b\|_\infty^2
       \le C\epsilon_\ell(K)\|b\|_\infty^2,\qquad 0\le s\le1. \tag{16}
$$
这条实插值只用来比较两个端点的方括号。每族有至多 $n^2$ 个中性荷，且 $n^2\|b\|_\infty^2\le |w|^2$。实轴对数曲率界还给
$$
 \sum_e[L(v_e+b_e)-L(v_e)]
 \ge \sum_e L'(v_e)b_e-\frac{C_\ell}{2K}|w|^2.
$$
在 $w=0$ 的正族积分中，将上述线性项与 $\sum_q g'_q(0)$ 记为 $H_1(\phi)$。由 $R_q(-v)=\overline{R_q(v)}$、$L$ 的偶性及相位反演，零扇区密度为偶而 $H_1$ 为奇。把 $\phi\mapsto-\phi$ 后的全局坐标模 1 取代表，与原积分平均，$e^{H_1}$ 变成 $\cosh H_1\ge1$。因此该族在 $w$ 扇区的积分至少为其零扇区积分的 $\exp[-a_\ell(K)|w|^2]$ 倍，其中 $a_\ell(K)=C_\ell/K+C\epsilon_\ell(K)$。对正族系数求和，再对固定环面取 (5) 的极限，得到 (1)。

用 (1) 对四个有向单位周期求和，$\mathbb P(W=0)\le(1+4e^{-a_\ell(K)})^{-1}$。原无源流的绕数 $W$ 与 $w$ 相差一次固定直角旋转及定向。方格反射及直角旋转给
$$
 D_\alpha^2F_{n,J}(0)
   =t\,\mathbb E[WW^{\mathsf T}]
   =\tfrac t2\mathbb E|W|^2 I_2
   \succeq \frac{2t e^{-a_\ell(K)}}{1+4e^{-a_\ell(K)}}I_2 .
$$
记 $K_\ell^{\rm ev}$ 为使 $a_\ell(K)\le\log2$ 及以上各估计成立的充分大阈值。于是偶边环面在 $K\ge K_\ell^{\rm ev}$ 时已有 (2)。[扭角与绕数恒等式 H2](helicity-winding.md)

对任意 $n\ge3$，从偶边 $2n$ 的串接方格映到 $n$ 的串接方格，在粗坐标模 $n$，保留串接位置。每一目标微键恰有四个原像。在上方每条微键放 $J/4$ 并拉回下方总扭角 $\alpha$ 的边场，下方可沿每条方向 $i$ 的微键均匀放置 $\alpha_i/(n\ell)$，故上方总扭角为 $2\alpha$。用零相位强度 $\lambda$ 的正键在每个顶点纤维的一棵树上粘合自旋。由有限图 H5，对任何 $\lambda\ge0$，加锁后的扭转代价至少是 $\Delta F_{2n,J/4}(2\alpha)$，其中 $\Delta F=F(\alpha)-F(0)$ 以相应输入为准。将每条锁键核除以其 Haar 积分，归一化因子在代价里抵消。用树边角差和每个纤维的一个根角作积分变量，$\lambda\to\infty$ 时归一化核集中在零，其他有限个键的连续函数收敛到粘合图的积分。每组四条微键合成一条强度 $J$ 的目标键。因此
$$
 \Delta F_{n,J}(\alpha)\ge\Delta F_{2n,J/4}(2\alpha),\qquad
 D_\alpha^2F_{n,J}(0)\succeq4D_\alpha^2F_{2n,J/4}(0). \tag{17}
$$
第二式是在第一式两端于零同值时作二阶展开。取 $K_\ell=4K_\ell^{\rm ev}$，（17）甚至给出 $4t I_2/3$。特别地 (2) 对所有尺寸成立。逐扇区的 (1) 在本文的证明范围是偶数周期。[有限余弦图的无相位锁键比较 H5](helicity-winding.md)
