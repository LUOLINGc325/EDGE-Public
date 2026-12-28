# D4　非线性位错、过渡尺度与周期墙

先读 RN1 的两种条件。方块过渡按 LCX 和 LU 阅读，等距周期墙的精确极值与逆命题另见 GW。

引用 D2 的 DC1、D3 的 RU、RC、RL。RA 的曲面问题与 D2 的取向场相接。

## 非线性位错模型的自由极小化与原刊系数

### RN1　两个不同的量子化条件

将同一增长论证用于非线性弹性场。这一章的推导不依赖 [O]、[OK] 的结论。它同时说明格向量约束与只给一个非零长度下界的模型为何不能混用。以下 $J$ 为正向四分之一转，$\theta>0$ 始终为**两侧的总转角**，$T=|\log\theta|$。

**格量子化的界面胞。** 在法向 $n$、单位边长、边平行于 $n,Jn$ 的中心正方形 $Q_0$ 上，取 $A\in L^1$ 与相对闭 $S\supset\operatorname{supp}\operatorname{Curl}A$。$S$ 外每条简单可求长闭曲线的环量属于 $\epsilon\mathcal L$，$\mathcal L$ 是任意固定秩二格。环量按 [FGS] (2.1) 的分布意义。对固定 $\lambda,c_*>0$ 设
$$
 E_\epsilon(A,S)=\int_{Q_0\setminus S_{\lambda\epsilon}}W(A)\,dx+
                        c_* |S_{\lambda\epsilon}\cap Q_0|,
 \qquad S_t=\{x:\operatorname{dist}(x,S)< t\}.
$$
取 Borel 能密度，满足
$$
 W(FR)=W(F)\ (R\in SO(2)),\quad W(F)\ge c\,\operatorname{dist}^2(F,SO(2)),
 \qquad W(I+G)=Q(G)+o(|G|^2).
$$
$Q$ 为对称部上的正定二次型，$W$ 在有界集上有界。采用从物理位置到参考坐标的标架，所以是右旋转不变。定义 $\Psi(R_-,R_+,n)$ 为在
$$
 A_\epsilon\mathbf1_{Q_0\setminus S_{\lambda\epsilon}}
 \longrightarrow R_-\mathbf1_{\{x\cdot n<0\}}+
                  R_+\mathbf1_{\{x\cdot n>0\}}
                   \quad\text{于 }L^1(Q_0)                           \tag{RN1}
$$
的所有列上 $\liminf E_\epsilon/\epsilon$ 的下确界。把下极限换成上极限的定义也可用。$R_\pm$ 是两侧的标架值。这里把掩膜明写为芯区的补集，符合 [FGS] (2.3)。不按其预印本 (5.51) 字面将掩膜取成芯区本身，后者在有界归一能下只支在面积趋于零的集合，不能强收敛到所列非零场。

以弧长 $de$ 在单位圆积分。定义
$$
 \begin{split}
 \mathcal D_Q(b)&=\frac1{4\pi^2}\int_{S^1}
       \min_{z\in\mathbb R^2} Q(b\otimes Je+z\otimes e)\,de,\\
 p_{\mathcal L,Q}(v)&=\inf\left\{\sum_b a_b\mathcal D_Q(b):
       a_b\ge0,\quad\sum_b a_b b=v,\quad b\in\mathcal L\setminus\{0\}\right\}.
 \end{split}                                                        \tag{RN2}
$$
取有限组合即可。前者是正定二次型（每一项控制 $|b\cdot Je|^2$），后者的单位球是 $b/\mathcal D_Q(b)$ 的凸包。该凸包是含原点于内部的有限多边形，因远处格点的像趋零，故可取相邻两个极点达优。记 $R=R_-R_{\theta/2}$，$R_+=R_-R_\theta$。则关于方位一致有
$$
 \boxed{\displaystyle
 \Psi(R_-,R_+,n)=(p_{\mathcal L,Q}(Rn)+o(1))\theta T .}              \tag{RN3}
$$
以相反符号转角亦然，以带符号中间转动读 $R$。此断言关于直界面的自由胞，不预定 $S$ 的维数、数目或排列。新的一般 $W,\mathcal L$ 不要求已有整域的 $\Gamma$ 收敛定理。

**仅给最短环流的边界问题。** 在 [LL] 原文第 3–4 页的正方形 $[-L,L]^2$、固定 $0<\ell< L$ 的竖边领圈给定 $R_\alpha,R_{-\alpha}$，沿用其全部可容许性，非零环流模至少 $\epsilon\tau$，不指定格，$\lambda,\tau>0$ 固定。弹性密度为 $\operatorname{dist}^2/\tau$，芯面积系数 $1/\lambda^2$。记原未除 $\epsilon$ 的能量为 $F_\epsilon$。若 $\theta=2\alpha\downarrow0$ 且 $\epsilon T=o(L\theta)$，则
$$
 \boxed{\displaystyle
 \frac{\inf F_\epsilon}{2L\epsilon\,\theta T}\longrightarrow\frac1{4\pi}.}
                                                                    \tag{RN4}
$$
相同结论对先 $\epsilon\downarrow0$ 的上下极限成立。无尺度条件的一般共同极限不成立，见 RN5。

### RN2　任意正定弹性张量的环域常数

$Q(G)=Q(\operatorname{sym}G)$。对环量 $b$，存在 $-1$ 次齐次、原点外光滑的实矩阵场 $H_b$，线性依赖 $b$，且
$$
 \operatorname{Curl}H_b=b\delta_0,\quad
 \operatorname{div}DQ(H_b)=0,\qquad
 \int_{a<|x|< d}Q(H_b)\,dx=\mathcal D_Q(b)\log(d/a).
                                                                    \tag{RN5}
$$
对该环域上任意 $L^2$ 无旋场，若环量为 $b$，则其 $Q$ 能至少为 $(\log(d/a)-C_Q)\mathcal D_Q(b)$。下面给出包括边界损失的证明。

取 (RN2) 的唯一最优 $z=z(e,b)$，光滑且线性依赖 $b$，令 $M(e)=b\otimes Je+z(e,b)\otimes e$。因最优性 $DQ(M)e=0$，且 $M(-e)=-M(e)$。用 Fourier 相位 $-2\pi i x\cdot\xi$，取
$$
                     \widehat H_b(\rho e)=\frac{M(e)}{2\pi i\rho}.
$$
这立即给出两个分布方程，包括原点。为核准积分系数，二维 Fourier 变换把 $r^{-1}\exp(im\phi)$ 变成 $(-i)^{|m|}\rho^{-1}\exp(im\arg\xi)$。一种直接验证是先乘 $e^{-u r}$，径向积分后得到角核 $(u+2\pi i\rho\cos\phi)^{-1}$，其第 $m$ 项积分为
$$
 \frac{2\pi}{\sqrt{u^2+(2\pi\rho)^2}}
 \left(\frac{-2\pi i\rho}{u+\sqrt{u^2+(2\pi\rho)^2}}\right)^{|m|}.
$$
以单位圆内几何级数展开或相乘核对即可。令 $u\downarrow0$，由 $\rho^{-1}$ 局部可积和 Schwartz 测试得分布式。故 Fourier 在这类齐次场的角变量上保持 $L^2$ 范数，作用逐分量相同。对 $Q$ 的平方根线性映射用此等距性，即得 (RN5)，并得原点外所有阶光滑性。实值性来自频域共轭对称。

写 $e=e_r,t=e_\phi$。无旋及齐次性使 $rH_b e$ 为常向量 $a_0$，$rH_bt$ 的一圈积分为 $b$。故原函数为 $a_0\log(r/\ell_0)+V(\phi)$，$V$ 一圈增量 $b$，去掉线性角项后各阶有界。应力 $DQ(H_b)=\sigma(\phi)/r$ 对称。无散度条件给 $\sigma t=m$ 为常向量，且 $\int\sigma e\,d\phi=0$（原点无集中力）。置 $v=m\cdot t$，则
$$
 \int (\sigma_{rr}-v)e\,d\phi=0 .
$$
确实 $\int(m\cdot e)t\,d\phi=\pi Jm$ 而 $\int v e\,d\phi=-\pi Jm$。可解光滑周期方程 $p''+p=\sigma_{rr}-v$，取一阶谐波为零。令
$$
 \psi=r[v(\phi)\log(r/a)+p(\phi)].
$$
由极坐标二阶导的三分量得 $J^t D^2\psi J=\sigma/r$，因为 $v'=-m\cdot e$。将对数在两端各宽一的对数层内抹平成常数，同时把 $p$ 项截成零。端部应力有界于 $C|b|/r$，大常数乘 $r v$ 是线性的故不产生应力。仿照 RU3，截后应力与任意零环量无旋差场的配对为零。以 $Q$ 在对称部上的凸共轭作下界，中央段取等，两端损失 $O(|b|^2)$。短环由增大 $C_Q$ 处理。这证明环域断言。

### RN3　胞问题与原方块共同的局部论证

以下改用微观坐标 $x/\epsilon$，标架取值不变，环量除以 $\epsilon$，能量除以 $\epsilon^2$。以 $H$ 表示微观方块的边长，$U=\theta H$，$V=UT$，故归一费用为微观能量除以 $V$。只需考虑费用 $\le CV$ 的列。$U\to\infty$，$V/H\to0$。本节在每种情形都取前述能量和可容许性，芯的尺度 $\lambda$ 固定。

**截去不可积的大应变。** 用边长固定且小于 $\lambda/20$ 的网格覆盖芯集，网格相交块数 $O(V)$，由小圆覆盖的有界重叠及芯面积界得到，靠方块边缘也成立。任意固定加厚的面积仍是 $O(V)$。取 Lipschitz 截断 $\chi$，在距芯集小于 $2\lambda$ 时为零，大于 $3\lambda$ 时为一，中间线性，令 $F=\chi A$。则
$$
 \int_{\Omega_H}\operatorname{dist}^2(F,SO(2))+|\operatorname{Curl}F|(\Omega_H)
             \le C V .                                                \tag{RN6}
$$
这里 $\Omega_H$ 是微观方块。实际上过渡层上 $|\operatorname{Curl}F|\le C|A|$，用面积与弹性能的 Cauchy 估计即可，分布乘积式只在无旋区中使用。例如在过渡区以光滑截断逼近，$A$ 局部为 $L^2$ 梯度。掩膜场与 $F$ 的 $L^1$ 差也为 $O(V)$。用 $O(V)$ 个固定半径开盘盖住整个改动区，留固定正缓冲。每个内球的边界避开盘时，$F$ 在其附近与原场相同且无旋，分布旋度在内球的积分正是允许的环量。对 [LL] 以同心邻圆几乎处处的线积分读值，利用 Fubini 和分布 Stokes 得同一量。两模型有共同的最小非零荷模下界 $c>0$。

**球增长的方块版。** (RN6) 足够用于 RL 的论证，那里 $|q|\le C\operatorname{dist}(F,SO(2))$，从而 Beurling 估计无需 $F$ 有界。在整个平面上做圆盘合并而只对方块内部的树计费。预增长后将触及任意一边或出界的根都列作活动球，不使用 RL2 的墙球。半径和估计不受影响。最终四条截线均避开所有闭球投影，且取在内部距各边 $o(H)$ 的区域。筛取内矩形的末树后，(RL4) 只对其预增长根使用即可，所有这些根都严格在内部，故带荷者及大中性根共 $O_\delta(U)$，所有收缩与计数估计仍成立。外部活动球不可能进入内树。预增长及每次压缩只用非零荷模下界，因 $w\le C\sqrt{E}$ 且 $w\ge c$ 时可吸收成 $w\le C'E$。无需假定不同穴的非零荷彼此构成一个固定格。

设内矩形的净荷为 $B_{\rm tot}$，在胞问题中令 $p=p_{\mathcal L,Q}$，在 [LL] 中令 $p(v)=|v|/(4\pi)$。后一选择是因 $Q=|\operatorname{sym}|^2/\tau$，由 RU3 或 (RN2) 有 $\mathcal D_Q(b)=|b|^2/(4\pi\tau)$。两种情形均有
$$
                  \mathcal D_Q(b)\ge p(b)
$$
对每个允许环流成立。且 $p$ 与欧氏范数等价。

**单环保留的张量。** 在 RL5 的保留环上用 [CGR]，得 $P_r\to P$ 及 $r(F_r-P_r)\rightharpoonup\beta$，极限无旋且环量为 $b=\lim b_B$。这里允许非格的 $b_B$，在有界集抽子列即可。固定小 $\eta$，略去有限个缩点附近的开集，并在 $|F_r-P_r|>\eta$ 上只用费用非负。后一区域面积趋零，不改变缩放场弱极限。其余区域有 $F=A$，用右旋转不变性与 $W(I+G)$ 的二阶展开，取下极限再让 $\eta\downarrow0$ 及缩点邻域消失，得内环至少支付
$$
 \int_{2<|z|< J/2}Q(\beta(z)P^t)\,dz
 \ \ge\ (\log J-C_Q')\mathcal D_Q(b).
$$
这里左侧 $J$ 为 RL 的扩大倍数。以 $y=Pz$ 作变量替换后 $\beta(P^t y)P^t$ 的环量仍是参考坐标的 $b$，故任意各向异性 $Q$ 均适用 RN2。此旋转只作用于自变量及矩阵的右侧，未把 $b$ 旋转到不受控的格中。由有界荷和场弱紧性，误差可在保留环上一致取 $o(1)$。以 $p$ 代替 (RL13) 中的六角范数，$J$ 为充分大的固定增长倍数，直接得到
$$
 \liminf\frac{E_\epsilon}{\epsilon^2V}
 \ \ge\ (\log J-C_Q')\left[
 \frac{1-5\delta}{\log(J+C_0)}
       \liminf\frac{p(B_{\rm tot}^{\delta,J,K})}{U}-\frac C K\right].
                                                                     \tag{RN7}
$$
若所有固定参数下 $\liminf p(B_{\rm tot}^{\delta,J,K})/U\ge c_0$，再依次令 $K\to\infty,\delta\downarrow0,J\to\infty$，得到下界 $c_0$。RN4 可沿 $Rn$ 收敛列取 $c_0=\lim p(Rn)$，RN5 可取 $1/(4\pi)$。初始半径和 $O(V)$ 使终盘总投影 $O(e^{-\delta T}TH)=o(H)$。

### RN4　净平移与恢复

对 (RN3)，先固定角度再沿 (RN1) 的近极小列，取 $H$ 充分大，使 $F$ 到所给阶跃场的 $L^1$ 误差小于 $\theta H^2/T^3$，并使 $U\to\infty$。这一选择可由 (RN6) 前的改动估计与 (RN1) 实现。四边宽 $H/T$ 的内领圈各取一条截线，避开全部最终闭盘投影且线误差 $O(\theta H/T^2)$，由 Fubini 和投影估计可行。取有 Stokes 意义的线，逐行分布式由对矩形示性函数磨光再取几乎处处的端点得到。阶跃场在两个横穿界面的边上相消，在两条平行界面的边上给
$$
 B_{\rm tot}=\pm H(1+o(1))(R_+-R_-)Jn+o(U)
           =\pm 2H\sin(\theta/2) Rn+o(U),
$$
其中符号随读向约定。结合 (RN7) 即得下界。

**共同上界。** 以微观参考坐标 $y=Rx$ 工作，把场右乘 $R^t$，远场为两个相反半角的旋转，界面法向为 $Rn$。这次没有改变参考格。设 $d=2\sin(\theta/2)$，令 $v=\pm Rn$ 的符号由两侧标号的差沿正向切线的导数 $dv$ 决定。取 (RN2) 达优的
$v=\lambda_1 b_1+\lambda_2 b_2$，写 $a=\lambda_1+\lambda_2$。以间距 $1/(d a)$ 沿线排列点，按 RU4 的取整法给它们分配跳跃 $b_i$，使任意连续 $N$ 点中两种数目各为 $N\lambda_i/a+O(1)$。若 [LL]，则只取一个方向 $b_1=\tau v$，$a=1/\tau$。允许同时翻转全体矢量以配合正向环量的符号。有限备选向量与 $a,a^{-1}$ 一致有界。

用 RU4 的外层光滑阶梯和截断标号，在小圆盘内换入 RN2 的原函数（$\ell_0$ 取点间距），加恒等映射及匹配平移常数。只取所得多值函数的单值微分。两远场标号沿界面相差的线性函数恰由累积格阶梯以有界误差逼近。接合环上的两提升差有界，一阶导之差 $O(\theta)$。芯外每条环路的增量是这些跳跃的整数绕数组合，故符合格条件，或在 [LL] 中为单个长度 $\tau$ 矢量的整数倍。取奇点集为 $S$，在奇点外直至中心沿用 $1/r$ 场，其在二维局部可积，旋度是点荷。可沿线整体平移，使两端截线离所有奇点大于点间距的一成，因为两个禁区模一周期总长不足周期。相应地调整阶梯起始常数，逼近误差仍有界。

每个芯的固定半径部分含芯费用 $O(1)$，外部过渡区面积 $O(\theta^{-2})$、微分距恒等 $O(\theta)$，费用 $O(1)$。在中间环用 (RN5) 及 $o(|G|^2)$ 余项，费用为 $\mathcal D_Q(b_i)T+o(T)$，余项可先舍去固定大半径内的有界费用，再使外部相对误差任意小。邻端点只需多计有界个完整单元。对固定 $\theta$，过渡总宽 $O(1/\theta)$ 在宏观坐标下趋零，满足 (RN1)。两种点数为 $H d\lambda_i+O(1)$，故上界如 (RN3)，此构造对每个充分小的 $\epsilon$ 可用，故上极限版本同样成立。在 [LL] 中 $1/\theta=o(H)$，竖边领圈满足，端点额外费用除 $V$ 亦消失，这证明了 (RN4) 的上界。

### RN5　自由端的误差与反向尺度

对 [LL]，上下端无给定值，不能套用 (RN1)。但 $H=2L/\epsilon$，$T/U\to0$，由 (RN6) 和 [CGR] 在整个方块上有
$$
 \|F-I\|_2\le C(\sqrt V+V+\theta H).
$$
先得某常转动，再在左侧给定领圈内比较该转动与 $R_\alpha$。领圈占正固定面积比例，除去固定加厚的芯面积 $O(V)$ 后仍如此。记 $R_F$ 为就近旋转。利用 $1-(R_F)_{11}=|R_F-I|^2/4$，得
$$
 \int_{\Omega_H}|F_{11}-1|
 \le C(H\sqrt V+V+V^2+\theta^2H^2)=o(\theta H^2).
$$
关键的两项除以 $\theta H^2$ 后分别为 $O(\sqrt{T/U})$ 与 $O(\theta T^2)$。在上下自由边各取厚度趋于零得充分慢的相对领圈，避开末球投影，选两条水平线使线积分误差为 $o(U)$。两竖线在固定边界条件区域内取，避开投影即可精确读到旋转。矩形 Stokes 公式在第一分量给
$$
 |(B_{\rm tot})_1|= (1-o(1))\,2H\sin\alpha+o(U)=U+o(U).
$$
结合 (RN7) 即得 (RN4)。

反过来在物理坐标取光滑角函数 $a(x_1)$，两领圈取 $\pm\alpha$，$|a'|\le C\alpha/L$。取无缺陷场 $A=D(R_{a(x_1)}x)$，$S=\varnothing$。满足所有环量和边界条件，费用 $\le C\alpha^2 L^2$。所以 $\epsilon T/(L\theta)\to\infty$ 时 (RN4) 的左端趋于零。特别是把 [GT] 第 1 页的讨论理解为不加限制的二参数极限会有反例。该文主定理为另一种 Volterra 相互作用问题，此观察不涉及其正确性。这里未给出比例趋于有限正值的过渡函数。

### RN6　与 1950 年原刊逐系数对照

令 $Q(G)=\tfrac12 E:\mathbb C E$，$E=\operatorname{sym}G$，$\mathbb C$ 为对称张量空间上的正定自伴算子，记
$$
 s(t)=(t\otimes t):\mathbb C^{-1}(t\otimes t).
$$
(RN2) 中 $t=Je$，固定 $b\otimes t$ 后可变的对称张量恰满足 $t^t E t=b\cdot t$，故被积最小值为 $(b\cdot t)^2/(2s(t))$。若 $Q$ 具四重旋转对称，则
$$
 \mathcal D_Q(b)=d_Q |b|^2,\qquad
 d_Q=\frac1{8\pi}\fint_{S^1}\frac{dt}{s(t)} .
$$
对方格 $\mathcal L=a\mathbb Z^2$，于是 $p_{\mathcal L,Q}(v)=a d_Q\|v\|_1$，因为整矢量平方模不小于其一范数，轴单位矢量取等。若 $Rn=(\cos\varphi,\sin\varphi)$ 在第一象限，(RN3) 的系数为 $a d_Q(\cos\varphi+\sin\varphi)$。由 RS2 的等号论证，按坐标分解后的两类基本位错通量分别为 $\cos\varphi/a,\sin\varphi/a$。具体地对 (RN1) 中误差及能量如 RN4 的对角列，改用 $h(b)=\|b\|_1/a$，$\mathcal D_Q/(d_Qa^2)$ 计费。非基本整向量若为 $(\pm1,\pm1)$，平方模和一范数**相等**，故此处必须允许对角量子。将每个达到等号的量子按两个坐标分解为单位轴矢量后，才有上述计数律。

[RS50] 第 275 页图 1 的角度 $\varphi_{\rm RS}$ 按切线定义。切线为 $(\cos\varphi_{\rm RS},\sin\varphi_{\rm RS})$ 时法向的两个绝对分量为 $(\sin\varphi_{\rm RS},\cos\varphi_{\rm RS})$。因此原文 (1) 的 $\rho_y/\theta$ 对应本文第一分量的极限通量，(2) 的 $\rho_x/\theta$ 对应第二分量。两项之和不受角度换算影响。

这里计数律的直接证明只需 (RS4) 中的总支撑亏量。$H_j=\sum h(b_B)$ 单调，故对任意内部层它与净矢量的一范数除以 $a$ 相差 $o(U)$。读向取净矢量为正，两个坐标的负部分总和均为 $o(U)$，各坐标绝对值总和除以 $aU$ 便有上述极限。这里 $Rn$ 固定或有极限。对角整矢量的首项退化意味着不能据此断言每个缺陷都是轴位错。

在平面应变各向同性情形 $Q=\mu|\operatorname{dev} E|^2+\tfrac12 K(\operatorname{tr}E)^2$，$d_Q=\mu K/[2\pi(\mu+K)]$。令 $G=\mu$，$K=G/(1-2\sigma)$，$-1<\sigma<1/2$，得到
$$
                      a d_Q=\frac{Ga}{4\pi(1-\sigma)} .
$$
对 (RN3) 取 $W$ 的适用类非空，例如在正向近旋转区用 $Q((FF^t)^{1/2}-I)$，离开该区后延拓为满足全局下界的能量。特别地 [FGS] 取 $W=\operatorname{dist}^2$、$a=\tau$、$c_*=1$，$d_Q=1/(4\pi)$。若另假设其定理 7.2 的 (7.3) 及注 7.3 的 (7.5)–(7.6) 对此固定角度的平直界面确实成立，得到其 $\Gamma$ 极限密度的首项
$$
                 \Phi(R_-,R_+,n)\sim
             \frac{\tau}{4\pi}\|Rn\|_1\,\theta T .
$$
事实上，在这个额外条件下，对 [FGS] 的剖面，(RN1) 的胞值等于其阶跃场的单位界面费用。对同一个 $A_\epsilon$，设原可接受芯 $S$ 与注 2.2 的近优芯 $S'$ 的未归一能量均为 $O(\epsilon)$。以 $D=S_{\lambda\epsilon}\triangle S'_{\lambda\epsilon}$ 记域内对称差。其上每点至少在一个弹性计费区，故
$$
 |D|\le C\epsilon,\qquad
 \int_D|A_\epsilon|\le\sqrt2\,|D|
       +|D|^{1/2}\left(\int_D\operatorname{dist}^2(A_\epsilon,SO(2))\right)^{1/2}
       \le C\epsilon .
$$
故换成近优芯不改变收敛。于是在 (RN1) 的任意有界归一费列上可用 (7.5)，反向取 (7.6) 的恢复列配近优芯。这一步不依赖其 (5.51) 的掩膜印法。这里必须区分定理表述和已核实的证明。除掩膜问题外，该预印本第 33 页 (6.12)–(6.13) 间的取整式中，第一矩形上端值为 $\bar g_1$，第二矩形下端按印式为 $g_1^\epsilon-\bar g_1$，相减为 $g_1^\epsilon-2\bar g_1$。例如取 $\tau=L=1$，$\ell=\epsilon=1/16$，$g\equiv(-1/27,0)$，则按该页 (6.12) 有 $M=9$，首段长 $9/16$，$\bar g_1=(1/3,0)$，$g_1^\epsilon=0$，第一跳的首分量绝对值为 $2/3$，不在所需的整数格。故不以这一步确认其极限定理的完整证明。此核对只对 v1 的印式，不否定其结论，不评价后续版本。RN1 的自定义胞值、以下 [LL] 公式和 GW 的有限阵列均不使用该密度识别。

再取立方晶体平面截面的
$$
 Q=\tfrac12 c_{11}(E_{11}^2+E_{22}^2)+c_{12}E_{11}E_{22}
                                       +2c_{44}E_{12}^2 ,
 \qquad c_{11}>|c_{12}|,\quad c_{44}>0 .
$$
置 $S_{11}=c_{11}/(c_{11}^2-c_{12}^2)$，$S_{12}=-c_{12}/(c_{11}^2-c_{12}^2)$。则
$$
 s(t)=S_{11}+(2S_{12}-2S_{11}+1/c_{44})t_1^2t_2^2 .
$$
由于 $4t_1^2t_2^2=\sin^2(2\arg t)$，用正切代换积分可得
$$
 4\pi d_Q=\frac1{2\sqrt{S_{11}[(S_{11}+S_{12})/2+1/(4c_{44})]}}
 =\frac{c_{44}}{1-\sigma_{100}}
     \sqrt{\frac1{\alpha_c}\frac{2(1-\sigma_{100})}
                              {1+\alpha_c(1-2\sigma_{100})}},
$$
其中 $\alpha_c=2c_{44}/(c_{11}-c_{12})$，$\sigma_{100}=c_{12}/(c_{11}+c_{12})$。正好是 [RS50] 第 276 页式 (6) 页脚对 $G/(1-\sigma)$ 所作的替换。以上复原的是 (5) 中 $-\theta\log\theta$ 的系数及相应通量，未给出其与芯能有关的 $\theta$ 阶常数 $A$。

## 回到球面取向问题

### RA1　高阶旋转选择的极限、方位和费用

固定 $s>-2$，沿用 ST、CF 及 (RS2) 的全部条件。令 $I_s(k)$ 为球面极限泛函在绕定轴旋转 $2\pi/k$ 不变的六向场中的下确界。以 $\vartheta,\phi$ 记余纬和经度，$e_\phi$ 为纬圈单位切向。则
$$
 \lim_{k\to\infty}\frac{I_s(k)}{\log k}=4\pi D_s.                     \tag{RA1}
$$
任何这样对称、相对超额趋零的列 $U_k$，六向标架均依面积测度收敛到含 $e_\phi$ 的唯一六向标架，且
$$
 \frac{\gamma_s(U_k^-,U_k^+,n_k)\,\mathcal H^1\!\restriction J_{U_k}}
      {\log k}
       \ \rightharpoonup\ D_s|\cos\vartheta|\,d\vartheta\,d\phi .        \tag{RA2}
$$
在此归一能量测度下，$1-|n_k\cdot e_\phi|$ 和两迹至包含 $e_\phi$ 的标架的角距的积分均趋于零。这是取向泛函的结论，未交换离散点数和旋转阶数两个极限。

**上界。** 令 $\kappa=2\pi/k$，以经纬正交标架的读数表示六向场，平行移动读数增量 $-\int\cos\vartheta\,d\phi$。在 $0<\phi<\kappa$ 的经度段按余纬划高与 $\kappa$ 可比的矩形，中心初值 $A$ 取包含 $e_\phi$ 的标架。每矩形由中心沿参数直线平行移至各点，细分时子中心继承父场值，再从子中心施行相同构造。曲率积分给第 $m$ 层改动 $O(4^{-m}\kappa^2)$，每个原矩形新增边总参数长度 $O(2^m\kappa)$，故极限各条新边跳角 $O(4^{-m}\kappa^2)$。各层内部的读数导数与 $-\cos\vartheta\,d\phi$ 差 $O(2^{-m}\kappa)$，由直线积分求导得到。在离极点紧子带上分部积分，新增跳量的尾绝对可和，得协变微分为纯跳。参数长度控制实际长度，极帽边长趋零，极点不留额外项。

复制 $k$ 次，所有内部细分及相邻余纬矩形间的跳跃能共 $O(k^{-1}\log k)$，因为后者两侧的读数都为 $A-\cos\vartheta(\phi-\kappa/2)+O(\kappa^2)$。余下 $k$ 条经线的法向为 $e_\phi$，跳角为 $\kappa|\cos\vartheta|+O(\kappa^2)$，迹趋于 $A$，$h_A(e_\phi)=1$。用 (RS2) 及 $k\omega(C\kappa)=O(\log k)$ 支配收敛，得 (RA1) 的上界。

**下界和等号刚性。** 对几乎每条纬圈，在任一周期段中将各跳跃的实际费用相加，记为 $C_k(\vartheta)$，切点取近似连续点。协变微分纯跳与周期性迫使跳角之和至少为 $\kappa|\cos\vartheta|$，因为平行移动的读数差模 $\pi/3$ 恰有这一绝对值。沿纬圈的 BV 切片与余面积给
$$
 \int_{J_{U_k}}\gamma_s |n_k\cdot e_\phi|\,d\mathcal H^1
                         =k\int_0^\pi C_k(\vartheta)\,d\vartheta .
$$
置 $f_k=k C_k/\log k$。在 $f_k\le M$ 处，$M$ 任意固定，ST 的下界 $c_s\omega$ 使每个跳角 $j$ 至多 $C_M/k$，故 $\log(1/j)\ge\log k-O_M(1)$，跳角和也为 $O_M(1/k)$。在这一段上读数振幅连同两迹至多 $O_M(1/k)$，包括联络增量。由 (RS2)，均匀地
$$
 f_k\ \ge\ (D_s-o_M(1))\,k\sum j\,h_{U^-}(n_k)
          \ \ge\ 2\pi(D_s-o_M(1))|\cos\vartheta|.                     \tag{RA3}
$$
取 $M>4\pi D_s+1$，在 $f_k>M$ 的部分末一不等式的两端比较自动成立。积分得所需下界。近极小性随即给 $f_k\to2\pi D_s|\cos\vartheta|$ 于 $L^1$，且以 $1-|n_k\cdot e_\phi|$ 加权的归一能量趋零。余纬边缘分布遂确定。经度按 $k$ 重对称平均，对连续试验一致趋于均匀平均，得 (RA2)。

$f_k>M$ 部分在投影能量及余纬长度下都可忽略。其余部分在 (RA3) 中计入 $h_{U^-}(n_k)-1$ 的下界，故以 $k j$ 计权时这一偏差的总积分趋零。严格地取 (RA3) 的共同下界系数 $d_k=D_s-o_M(1)$。低费纬线一段内写 $q_i=k\gamma_i/\log k$，$h_i=h_{U^-}(n_k)$。则
$$
 f_k-2\pi d_k|\cos\vartheta|
  =\sum_i(q_i-d_k k j_i h_i)
     +d_k k\sum_i j_i(h_i-1)
     +d_k\Big(k\sum_i j_i-2\pi|\cos\vartheta|\Big).
$$
三项非负，积分分别趋零。$h_i$ 有界，故 $\int\sum_i q_i(h_i-1)\to0$，再加高费纬线及投影亏量，得对实际归一能量的同一断言。$h$ 的等号方向恰为六向格的单位向量，结合前述法向界和小跳角得两迹断言。在 $|\cos\vartheta|\ge\eta>0$ 的纬线上，投影总费的归一密度有统一正下界，低费段读数振幅趋零且各段重复。若场偏离所选方位一个定值，则该纬线上全部相交迹均偏离至少其半，故这些纬线的总长度趋零。再令 $\eta\downarrow0$ 即得场的依测度收敛。

## 非线性方块的过渡尺度与自由端

### LCX1　过渡曲线

沿用 RN1 中 [LL] 的**原方块和能量**，$a=L-\ell$，$\theta=2\alpha$，$T=|\log\theta|$。本节只用 RN 的长度量子化版本。统一取 $\operatorname{Curl} A=\partial_x A_{\cdot2}-\partial_y A_{\cdot1}$，正向逆时针，原论文的分布配对若按相反号读取，相应旋度测度整体反号。令 $\epsilon,\theta\downarrow0$，
$$
 q_\epsilon=\frac{\theta}{\epsilon T}\ \longrightarrow\ q\in[0,\infty).
$$
则有
$$
 \lim\frac{\inf F_\epsilon}{\theta^2}
  =\min_{0\le h\le L}\left\{\frac{(L-h)^3}{3a\tau}+\frac{h}{2\pi q}\right\},
 \qquad
 h_q=\left(L-\sqrt{\frac{a\tau}{2\pi q}}\right)_+ .                 \tag{LCX1}
$$
$q=0$ 时只允许 $h=0$。带宽从零开始增加的临界值为 $a\tau/(2\pi L^2)$。$q=\infty$ 由 RN4 在更细的能标上处理。临界值及以下此处的首项结论不禁止出现低阶缺陷。

对归一费用趋于该下确界的任意列，令 $\widetilde A_\epsilon$ 为 RN3 的截断标架，取物理坐标。置 $D=(-a,a)\times(-L,L)$，$z_h(y)=\operatorname{sgn}(y)(|y|-h)_+$，$h=h_q$。则在方块内部
$$
 \begin{split}
 \theta^{-1}\operatorname{sym}(\widetilde A_\epsilon-I)&
   \ \longrightarrow\ E=\frac{\mathbf1_D}{2a} z_h(y)e_1\otimes e_1,\\
 \theta^{-1}\operatorname{Curl}\widetilde A_\epsilon&
    \ \longrightarrow\ \mu=\frac{e_1}{2a}\mathbf1_{(-a,a)\times(-h,h)}\,dx\,dy .
 \end{split}                                                        \tag{LCX2}
$$
取分布收敛，第一行实际弱 $L^1$ 收敛。第二行未要求未合并的总变差有界。原能量测度 $\tau^{-1}\mathbf1_{\Omega\setminus S_{\lambda\epsilon}}\operatorname{dist}^2(A,SO(2))\,dx\,dy+\lambda^{-2}\mathbf1_{S_{\lambda\epsilon}}\,dx\,dy$ 除 $\theta^2$ 在闭方块上弱收敛到
$$
             \tau^{-1}|E|^2 dx\,dy+\frac{|\mu|}{4\pi q}              \tag{LCX3}
$$
（$q=0$ 时去掉第二项）。因而首阶缺陷能在自由端附近空出的区域有正宽度。有缺陷时，首阶费用分布在整个内矩形。

### LCX2　没有良好分离假定的局部下界

取任意 $F_\epsilon=O(\theta^2)$ 的竞争列，记 $u=\theta/\epsilon=O(T)$。微观方块边长为 $2L/\epsilon$，在 RN3 中可以把总量上界 $V$ 换成 $u^2$。芯盘数、微观总旋度和微观距转动平方积分至多 $Cu^2$。若没有芯盘则以下空和取零。回到物理坐标，令 $P_\epsilon$ 为截断标架的最近旋转。[CGR] 及左竖边的固定领圈给
$$
 \|\widetilde A_\epsilon-I\|_2\le C\theta(1+u),\qquad
 \|(\widetilde A_\epsilon-P_\epsilon)/\theta\|_2\le C .
$$
在改动区内对第二式使用面积 $O(\epsilon^2u^2)$ 即可。故
$\|\operatorname{sym}(P_\epsilon-I)/\theta\|_1\le C\theta(1+u)^2\to0$。
先使 $B_\theta=(\widetilde A_\epsilon-P_\epsilon)/\theta$ 在 $L^2$ 弱收敛，取其极限的对称部，得 (LCX2) 第一行的某个弱极限 $E\in L^2$，它支在 $\overline D$ 内。现阶段尚未识别 $E$。

取 RL 的预增长与正式增长，用 $\delta,J,K$ 记三个固定参数。任一层全部最终内树的荷模和由预增长后 (RL4) 至多为 $C_\delta u^2/T$，因为初始总量、全部耗散量及所有子球数超额都由 $Cu^2$ 控制。每层所有球的**物理半径和**至多
$$
 C\epsilon e^{(1-\delta)T}u^2=C e^{-\delta T}u .
$$
触边树不计费，且不接触任一预定内紧集（充分小参数下）。故对于任何紧支 $C^1$ 向量场 $\zeta$，在所有正式层 $j$ 上一致有
$$
 \frac1\theta\langle\operatorname{Curl}\widetilde A_\epsilon,\zeta\rangle
 =\frac1u\sum_{B\ {\rm 内树第}\ j\ {\rm 层}} b_B\cdot\zeta(x_B)+o(1),      \tag{LCX4}
$$
$x_B$ 为物理球心。确实把积分换到各球心时可包括全部未收入的冻结球，其净荷为零。误差至多 $C\|D\zeta\|_\infty e^{-\delta T}u^2$，由原始旋度变差界即得。上述内树是全部闭包在域内的末球的后代。由任一固定参数获得一列统一有界的合并荷测度，取子列给 (LCX2) 第二行的某个有限向量测度 $\mu$，支在 $\overline D$ 内，$q=0$ 时由 $u/T\to0$ 得 $\mu=0$。一旦分布极限固定，(LCX4) 对每一组增长参数均给出同一极限。

记归一能量测度沿该子列的弱极限为 $\nu$。若 $0< q<\infty$，则
$$
              \nu\ \ge\ \frac{|E|^2}{\tau}\,dx\,dy
                           +\frac{1}{4\pi q}|\mu|                      \tag{LCX5}
$$
在内部成立。先去掉全部末球、未收入的冻结球，剩下的是未改动的场，去掉的面积趋零，仍保留 $(\widetilde A_\epsilon-P_\epsilon)/\theta$ 的相同 $L^2$ 弱极限。带任何非负光滑紧支权 $\eta$ 的弱下半连续性给第一项。对末球内的费用另用 RL4–5、RN2–3。具体地，(RL11) 的多子项现受控于
$$
 C_\delta u^2/T+C_\delta u^2/\sqrt T+o(u^2)=o(u^2).
$$
(RL12) 和高应变、高冻结质量的损失至多 $Cu^2/K+o(u^2)$，按 $|b_B|\ge\tau$ 调整固定常数。每个保留单子球给微观费用至少
$(\log J-C)|b_B|/(4\pi)-o(1)$，保留环总数 $O_\delta(u^2)$。将 $\eta$ 换为球心值不损失极限，因物理直径一致趋零和本节的总能量界。由 (LCX4)，对 $|\zeta|\le\eta$ 得
$$
 \int\eta\,d\nu-\frac1\tau\int\eta|E|^2
 \ \ge\ \frac{\log J-C}{4\pi}
  \left[\frac{1-5\delta}{q\log(J+C_0)}
           \int\zeta\cdot d\mu-\frac{C'\|\eta\|_\infty}K\right].
$$
这里 $k/u\to(1-5\delta)/(q\log(J+C_0))$。依次取 $K\to\infty,\delta\downarrow0,J\to\infty$，再对 $\zeta$ 取上确界即得 (LCX5)。若 $q=0$，只需其第一项，可直接去掉改动区。

### LCX3　从旋度下界到一个精确的一维问题

取 $x$ 的紧支光滑截断，在 $[-a,a]$ 的邻域等于一，两侧过渡层都严格位于给定领圈内。以它乘任一 $\phi\in C_c^1(-L,L)$ 测试第一行旋度。由于两个领圈处的 $A_{12}$ 分别为 $-\sin\alpha,\sin\alpha$，令 $v(y)=\int_{-a}^a E_{11}(x,y)\,dx$，得
$$
 \int\phi(y)\,d\mu_1(x,y)=\int_{-L}^L(\phi+\phi'v)\,dy .
$$
于是 $v\in BV(-L,L)$，$\mu_1$ 对第二坐标的投影恰为 $dy-Dv$。由 (LCX5) 和 Cauchy 不等式，$q>0$ 时费用至少
$$
 \frac1{2a\tau}\int_{-L}^L v^2\,dy
                 +\lambda_0|dy-Dv|(-L,L),\qquad \lambda_0=(4\pi q)^{-1}.
$$
$q=0$ 时只能 $Dv=dy$，平方项在 $v=y$ 时唯一最小。若 $q>0$，取 $h=h_q$ 及
$$
 \phi_*(y)=\frac{(L-h)^2-z_h(y)^2}{2a\tau\lambda_0}.
$$
这是两端为零的 Lipschitz 函数，$0\le\phi_*\le1$，$\lambda_0\phi_*'=-z_h/(a\tau)$。将变差项以下界 $\lambda_0\int\phi_*(dy-Dv)$ 代替，此式对 $BV$ 由分部积分成立，两个端点不产生费用。配方得唯一最小点为 $z_h$，且在此取等，因为 $dy-Dz_h=\mathbf1_{(-h,h)}dy$。代回即得 (LCX1) 右侧，唯一性也包括 $h=0$ 的端点。

### LCX4　饱和与二维空间定位

一旦上界成立，近极小列在 (LCX5) 以后的每项比较都将取等。Cauchy 等号给出 $E$ 正是 (LCX2) 第一行的场。$q>0$ 时 $|\mu|$ 的总质量为 $2h$，等于 $\mu_1$ 向 $y$ 轴投影的有号总质量，故 $\mu_2=0$、$\mu_1$ 非负，且其支集在 $|y|\le h$ 内。$q=0$ 时已知 $\mu=0$。为排除 $x$ 方向任意分配，按分布求一次旋度，
$$
 \partial_x\mu_2-\partial_y\mu_1
       =\partial_{xx} E_{22}+\partial_{yy}E_{11}-2\partial_{xy}E_{12}.
$$
恒等式由对同一矩阵场的逐行旋度再取标量旋度得到，不需要反对称部有弱 $L^2$ 极限。故 $\mu_1+\partial_yE_{11}$ 与 $y$ 无关，在 $h< y< L$ 上读值得 $\mathbf1_{\{|x|< a\}}/(2a)$，从而 $\mu$ 在二维中完全确定。取等还排除了闭方块的边界质量及内部剩余能量，得到 (LCX3)。因所有聚点相同，这些结论对整列成立。

## [LL] 原方块过渡标度的可行上界

核对 [LL] 第 3–4 页。固定 $L>\ell>0$、$\lambda,\tau>0$，令 $\Omega=[-L,L]^2$、$a=L-\ell$、$\alpha=\theta/2$、
$$
 T=\log(1/\theta),\qquad \theta\downarrow0,\qquad
 q_\varepsilon=\frac{\theta}{\varepsilon T}\longrightarrow q\in(0,\infty).
$$
则对原文的可行对类及其未缩放能量，
$$
 \limsup_{\varepsilon\downarrow0}\;
 \theta^{-2}\inf_{(A,S)\in\mathcal P_\varepsilon} F_\varepsilon(A,S)
 \ \le\
 \min_{0\le h\le L}
 \left\{\frac{(L-h)^3}{3a\tau}+\frac{h}{2\pi q}\right\}.                \tag{LU1}
$$
本构造取 $S=\operatorname{spt}\operatorname{Curl} A$，因而对原文的场能也成立。下述场是整平面光滑场的限制，所有要求的 Lipschitz 简闭路均有经典线积分。没有将第一量化条件降为只对几乎处处的圆周验证。

### LU1　符号、面积与整荷

本节约定 $J(x,y)=(-y,x)$，逐行以正向 Stokes 的
$\operatorname{curl}_+ A=\partial_x A_{\cdot 2}-\partial_y A_{\cdot1}$
计荷。LL 第 3 页的分布配对写作 $\int A\cdot J\nabla\varphi$，按字面与此差整体负号。支撑和量子化的模不受影响。下文对正向曲线的环量均由 $\operatorname{curl}_+$ 计算。

固定 $h\in[0,L]$，取
$$
 \delta=2\sin(\theta/2),\quad c=\cos(\theta/2),\quad b=\tau\varepsilon,
 \quad \rho=\varepsilon,\quad a_* = a-2\rho,\quad
 N=\lfloor 2h\delta/b\rfloor,\qquad h_*=\frac{Nb}{2\delta}.
$$
$b$ 在此仅指单个位错的荷长。充分小时 $a_*>0$，$h_*\to h$ 且 $h_*\le L$。令 $p(x)$ 在 $x\le-a_*$ 时为 $1/2$，$x\ge a_*$ 时为 $-1/2$，中间线性。定义
$$
 \begin{split}
 E(x,y)&=-p'(x)\operatorname{sgn}(y)(|y|-h_*)_+,\\
 \beta(x,y)&=p(x)J+E(x,y)e_1\otimes e_1,\qquad
 A^0=cI+\delta\beta .
 \end{split}
$$
在全平面按分布计算，记 $D=(-a_*,a_*)\times(-h_*,h_*)$，则
$$
 \operatorname{curl}_+ A^0
 =\delta(-p'-\partial_y E)e_1
 =\frac{\delta}{2a_*}\mathbf1_D e_1 .
$$
$E$ 的竖直跳跃只在第一列中，不会产生竖直线荷。$h_*=0$ 时 $E=-p'(x)y$，上式右侧为零。左右两侧分别恰为 $R_\alpha,R_{-\alpha}$。

若 $h>0$，令 $d^2=2a_*b/\delta$，则 $|D|=Nd^2$。有
$$
 N\sim(2h q/\tau)T,\qquad
 d\sim (2a\tau/q)^{1/2} T^{-1/2},\qquad
 \log(d/\rho)=T+\tfrac12\log T+O(1).
$$
将 $D$ 分成 $N$ 个面积恰为 $d^2$ 的矩形 $Q_i$。具体取 $m=\lfloor\sqrt N\rfloor$ 行，每行点数 $n_j$ 取 $\lfloor N/m\rfloor$ 或 $\lceil N/m\rceil$，总和为 $N$。第 $j$ 行高 $2h_*n_j/N$，横向均分 $n_j$ 份。每条边与 $d$ 可比，常数允许依赖固定 $h,a$。各中心 $z_i$ 互距至少 $c_h d$，至 $D$ 边界也至少 $c_h d$。不要求相邻两行分割线对齐。

### LU2　标准小格内的显式补偿

对任一中心为零、面积一、边长在上述紧范围内的缩放矩形 $Q$，构造矩阵场 $K_Q$ 支于 $\overline Q$，满足
$$
 \operatorname{curl}_+ K_Q=e_1(\delta_0-\mathbf1_Q).
                                                                         \tag{LU2}
$$
使用角度 $\varphi$ 相对 $e_1$ 的极坐标，取多值位移
$$
 U(r,\varphi)=\frac1{2\pi}
 \left(\varphi+\tfrac14\sin 2\varphi,\;
          -\tfrac12\log r-\tfrac14\cos2\varphi\right).
$$
令 $H$ 为其局部梯度，在穿孔平面单值。它是 $-1$ 次齐次，绕原点正向一圈环量 $e_1$，在全平面 $\operatorname{curl}_+ H=e_1\delta_0$。后式可在挖去半径趋零的小盘上分部积分，$|H|\le C/r$ 让非常数测试误差消失。极坐标正交标架中
$$
 \operatorname{sym} H
 =\frac1{4\pi r}
 \begin{pmatrix}-\sin\varphi&\cos\varphi\\
                 \cos\varphi&-\sin\varphi\end{pmatrix},
 \qquad
 \int_{r_0<|z|< r_1}|\operatorname{sym} H|^2\,dz
       =\frac1{4\pi}\log(r_1/r_0).                                  \tag{LU3}
$$
这与 RU3 在 $\mu=K=1$ 时一致。

取固定光滑径向 $\chi$，芯附近为一，支在各标准小格共同的内盘。则 $\operatorname{curl}_+(\chi H)=e_1\delta_0+g$，其中 $g$ 光滑有界，$\int g=-e_1$。在 $Q=(x_-,x_+)\times(y_-,y_+)$ 令 $f=-e_1-g$，积分恰为零。置
$$
 \begin{aligned}
 m(y)&=(x_+-x_-)^{-1}\int_{x_-}^{x_+}f(t,y)\,dt,\\
 B_{\cdot 2}(x,y)&=\int_{x_-}^{x}(f(t,y)-m(y))\,dt,\qquad
 B_{\cdot 1}(x,y)=-\int_{y_-}^{y}m(t)\,dt .
 \end{aligned}
$$
$B$ 一致有界，在竖边第二列为零，在横边第一列为零。零延拓没有边界旋度，且 $\operatorname{curl}_+ B=f\mathbf1_Q$。故 $K_Q=\chi H+B$ 满足 (LU2)。近原点它与 $H$ 相差有界项，所有标准格上一致有
$$
 |K_Q(z)|\le C_h(1+1/|z|),\qquad
 \int_{Q\setminus B_\sigma}|\operatorname{sym} K_Q|^2
       =\frac1{4\pi}\log(1/\sigma)+O_h(1) .                            \tag{LU4}
$$

### LU3　全平面磨光及全部闭路

令 $\widehat Q_i=(Q_i-z_i)/d$，在物理平面定义
$$
 C(X)=\sum_i\frac b d K_{\widehat Q_i}((X-z_i)/d),\qquad
 A_\varepsilon=\eta_\rho*(A^0+C).
$$
$\eta_\rho(X)=\rho^{-2}\eta(X/\rho)$，$\eta$ 为光滑单位质量非负核，正于单位开盘且在该盘外为零。$h=0$ 时取 $C=0$，省略小格。由 (LU2)，
$$
 \operatorname{curl}_+ C
  =be_1\sum_i\delta_{z_i}-(b/d^2)e_1\mathbf1_D,\qquad
 \operatorname{curl}_+ A_\varepsilon=be_1\sum_i\eta_\rho(\cdot-z_i).
$$
当 $h=0$ 右侧按空和解释。故原场的旋度支撑恰为 $S_\varepsilon=\bigcup_i\overline B_\rho(z_i)$。这些闭盘对充分小 $\varepsilon$ 互离，包含在 $[-a,a]\times[-L,L]$ 内，$h=L$ 时亦然。$A^0+C$ 在 $|x|\ge a_*$ 已为各侧常旋转。因预留 $2\rho$，磨光后在 LL 要求的整个闭领圈上保持精确值。场光滑，满足原文的可积性要求。

任取 LL 条件 (iii) 所述 Lipschitz 简闭路 $\gamma$，包括触及方块边界的情形。因为场已在全平面光滑，平面绕数形式的 Green 公式给
$$
 \oint_\gamma A_\varepsilon\,t\,d\mathcal H^1
 =be_1\sum_i\int \operatorname{Ind}(\gamma,X)\eta_\rho(X-z_i)\,dX
 =be_1\sum_i\operatorname{Ind}(\gamma,z_i).
$$
每个支撑盘均连通且不接触曲线，绕数在其上恒为整数。因而环量为零或模至少 $b=\tau\varepsilon$。这个论证对穿过任意小格接缝或沿接缝行走的曲线也成立。只在每格内部解旋度方程而未控制切向迹，或只在几乎处处的切片核验环量，都不足以获得这一结论。

### LU4　能量结算

以下先固定 $h>0$。芯费用至多
$$
 \lambda^{-2}N\pi(\lambda\varepsilon+\rho)^2
       =O_{\lambda,\tau,h}(N\varepsilon^2)=o(\theta^2).
$$
弹性积分为求上界可扩至全方块。写 $Z=\eta_\rho*C$，$M=\eta_\rho*A^0-I$。有 $\|M\|_{L^\infty(\Omega)}\le C\theta$，并且
$$
 \theta^{-2}\int_\Omega|\operatorname{sym} M|^2
     \longrightarrow \frac{(L-h)^3}{3a}.
$$
事实上 $(c-1)/\theta\to0$，$\delta/\theta\to1$，$pJ$ 反对称，$E$ 在稍大方块上一致有界且依测度收敛到相应 $a,h$ 的函数，故磨光后仍强 $L^2$ 收敛。其平方积分为
$2a(2a)^{-2}\,2\int_h^L(y-h)^2\,dy$。

由 (LU4) 与不交小格，$\|Z\|_1\le C_hNbd=O_h(\theta d)=o(\theta)$。因此混合二次项绝对值为 $o(\theta^2)$。再将 $\mathbb R^2$ 分为距某中心小于 $2\rho$ 的部分与补集。前者各盘上 $|Z|\le C_h b/\rho$，由 $1/r$ 局部可积及中心分离得到。后者用 Jensen，积分变量的卷积原像离所有中心至少 $\rho$，故
$$
 \begin{aligned}
 \int_{\mathbb R^2}|\operatorname{sym} Z|^2
 &\le C_h N b^2+
       \int_{\operatorname{dist}(X,\{z_i\})\ge\rho}
                        |\operatorname{sym} C(X)|^2\,dX\\
 &\le N b^2\left(\frac1{4\pi}\log(d/\rho)+O_h(1)\right),\\
 \int_{\mathbb R^2}|Z|^3 &\le C_h N b^3/\rho
                     =O_h(\theta\varepsilon)=o(\theta^2).
 \end{aligned}
$$
最后一行同样在外部用 Jensen，积分 $b^3/r^3$ 即可。这种处理不要求相邻小格磨光后的支撑互离。

全局有 $\operatorname{dist}^2(I+B,SO(2))\le|\operatorname{sym}B|^2+C|B|^3$。小矩阵由二阶展开，较大矩阵用 $I$ 本身比较。故非线性余量为 $o(\theta^2)$，无须假设芯附近梯度趋于零。最后
$$
 \frac{N b^2}{4\pi\tau\theta^2}\log(d/\rho)
 =\frac{h_*}{2\pi}\,\frac{\delta}{\theta}
    \frac{\varepsilon\log(d/\rho)}{\theta}
 \longrightarrow\frac{h}{2\pi q}.
$$
$h=0$ 时直接用背景场和空芯，同一式的位错项为零。对固定 $h$ 的证明已足以取最小值，无需对 $h\to0$ 的长宽比另作一致估计。由此 (LU1) 成立。

### LU5　最优高度及结论边界

最优高度是
$$
 h_{\rm opt}=\max\left\{0,L-\sqrt{\frac{a\tau}{2\pi q}}\right\}.
$$
故右侧等于
$$
 \begin{cases}
 \displaystyle L^3/(3a\tau),&q\le a\tau/(2\pi L^2),\\[4pt]
 \displaystyle L/(2\pi q)-\frac23\sqrt{a\tau}\,(2\pi q)^{-3/2},
                                      &q>a\tau/(2\pi L^2).
 \end{cases}
$$
未找到反例。上述独立推导给出原问题的上界。仅凭这些试探场不能把 (LU1) 的上极限改成极限等式。

$q=0$ 取 $h=0,\ N=0$，$p$ 如上界，$E^0=-p'(x)y$，在整个平面 $A^0$ 是
$$
 (cx-\delta p(x)y,\; cy+\delta\int_0^x p(t)\,dt)
$$
的梯度。全平面以半径 $\varepsilon$ 磨光后仍是单值梯度，原两竖领圈保持精确，任意闭路积分为零，$S=\varnothing$。只用背景项强 $L^2$ 和 $O(\theta^3)$ 的非线性余量，得到 $F_\varepsilon/\theta^2\to L^3/(3a\tau)$。本步不用 $\varepsilon/\theta\to0$。

### LCX6　内部层的二维量子计数

对 $0< q<\infty$ 的近极小列，按 RS2 取充分慢的对角参数 $\delta\downarrow0,J,K\to\infty$。只数最终内树下第 $j$ 个正式层的非零活动荷，则对任意固定 $0< r<1/2$，在 $r\le j/k\le 1-r$ 上一致有
$$
 \frac1u\sum_{b_B\ne0}\delta_{(x_B,b_B)}
  \ \rightharpoonup\
      \frac{\mathbf1_{(-a,a)\times(-h,h)}}{2a\tau}\,dx\,dy
         \otimes\delta_{\tau e_1}.
 \tag{LCX6}
$$
特别每层这些合并后非零荷的个数为 $(2h/\tau+o(1))u$，与显式试探构造的数量相合。这里不把一个合并荷等同于一个原始芯。

证明中令 $w_j=u^{-1}\sum|b_B|$。按 (LCX4) 取支在内域、在 $\operatorname{supp}\mu$ 上恒为 $e_1$、模不超过一的光滑测试（有限 $q$ 给 $h< L$），得到 $w_j\ge2h-o(1)$，关于层一致。固定参数时用球外弹性下界扣去 $\int|E|^2/\tau$，剩余保留环归一费用上极限至多 $2h/(4\pi q)$。保留 $|b_B|^2/\tau$ 的单环强式，按 RL 删权及 RS2 的慢对角步骤得
$$
 \frac1{ku}\sum_{\mathcal P}\frac{|b_B|^2}{\tau}\le 2h+o(1),\qquad
 \frac1{ku}\sum_{\rm deleted}|b_B|=o(1),\qquad
 \frac{k\log J}{T}\to1 .
$$
选参时并保留 (LCX4) 的一致误差趋零。故平均 $w_j\le2h+o(1)$，单调性给 $j/k\ge r$ 时 $w_j=2h+o(1)$。相同论证得对每个固定 $s>0$，$N_j(s)=u^{-1}\sum_{|b_B|>\tau+s}|b_B|$ 的层平均趋零。若 $l>j$，逐个后代球比较，有
$$
 N_j(s)\le N_l(s/2)+\frac{2(\tau+s)}s(w_j-w_l).
$$
确实含一个模大于 $\tau+s$ 祖先的后代，若自身模至多 $\tau+s/2$，则其祖先总权至少损失 $s/(2(\tau+s))$ 的比例。选后面低 $N_l(s/2)$ 层便得内部层 $N_j(s)=o(1)$ 一致。再由总权和上述紧支测试饱和，正测度 $u^{-1}\sum |b_B|\delta_{x_B}$ 在闭方块上收敛到 $|\mu|$，没有边界逸出。方向亏量 $u^{-1}\sum (|b_B|-e_1\cdot b_B)=o(1)$，单位方向依该权收敛到 $e_1$。结合长度和非零荷阈值即得 (LCX6)。当 $h=0$ 时总权已趋零。

## 周期位错墙的精确极值、稳定性与晶体选择

### GW1　[GT] 猜想 2.4 的参数、等号和逆命题

[GT] 所列版本 第 4 页命题 2.3、猜想 2.4 省去 $\alpha$ 的量词，第 7 页证明和式 (20) 前采用 $-1\le\alpha\le1$。在该闭区间，取横坐标无界的圆柱 $\mathbb R\times(\mathbb R/2\pi\mathbb Z)$，对任意 $N\ge1$ 个互异点证明
$$
 \sum_{i\ne j} W_\alpha(x_i-x_j,y_i-y_j)\ \ge -N\log N,\qquad
 W_\alpha(x,y)=\frac12\left[\frac{\alpha x\sinh x}{\cosh x-\cos y}
 -\log(2(\cosh x-\cos y))+(1-\alpha)|x|\right].                 \tag{GW1}
$$
和按有序对。全部等号恰为 $x_i=x_0$ 且角为一个正 $N$ 边形（含单点及对径二点约定）。区间外任意固定实参数都对所有足够大的 $N$ 失败。

令 $f(u)=-\log|1-e^{iu}|$，取总质量一的斜率密度
$$
 r_\alpha(t)=\frac{1+\alpha+(1-\alpha)t^2}{\pi(1+t^2)^2}.
$$
其特征函数为 $(1+\alpha |s|)e^{-|s|}$，由 Cauchy 密度的 Fourier 积分（在 $s>0$ 取上半平面的极点 $i$）及尺度求导即得。对 $0< r<1$ 展开 $-\log|1-r e^{iu}|$，逐项积分再使 $r\uparrow1$，得到
$$
 W_\alpha(x,y)=\int_{\mathbb R} f(y+tx)r_\alpha(t)\,dt.        \tag{GW2}
$$
确实 $x\ne0$ 时右边的级数为 $\sum_{n\ge1}(1+\alpha n|x|)e^{-n|x|}\cos(n y)/n$，几何级数给 (GW1)。极限交换用 $|1-r e^{iu}|^2=(1-r)^2+r|1-e^{iu}|^2$ 及周期对数奇性在 $O((1+t^2)^{-1})$ 权下可积。$x=0$ 时直接代入。即使区间外也有同一有符号积分式。

用同一个 $t$ 投影所有点，置 $u_i=y_i+t x_i$。Vandermonde 矩阵 $(e^{ik u_j})_{0\le k< N,\,1\le j\le N}$ 的行列式模至多 $N^{N/2}$，对列作正交投影即知，且等号恰为列两两正交。取负二倍对数得圆周上的有序和下界，包括碰撞作正无穷的情形。正交等价于任意相位比为非平凡 $N$ 次单位根。在参数区间内对 $t$ 积分即证。若取等，几乎处处为正多边形，连续性迫使每个比值恒定，故所有横坐标相等。此证明同样适用于将 $r_\alpha$ 换成任一概率测度的投影核（可有正无穷），其支集有有限聚点即得相同刚性。

若 $|\alpha|>1$，取 $r_\alpha(\lambda)<0$。用概率密度
$$
 \frac{\mathbf1_{[-H,H]}(x)}{2H}\frac{1+\cos(y+\lambda x)}{2\pi}
$$
取两独立点。对角变量积分后，期望核值为
$$
 \frac1{8H}\int_{-2H}^{2H}(1-|v|/(2H))(1+\alpha |v|)e^{-|v|}\cos(\lambda v)\,dv .
$$
核在紧集局部可积，角积分可先固定非零横差做。积分趋于 $2\pi r_\alpha(\lambda)<0$。固定大 $H$ 后独立抽 $N$ 点，期望总能量为负常数乘 $N(N-1)$，即得反例。


### GW2　从次阶饱和到整墙的几何选择

这里给出对增长点数一致的版本。以下 $r$ 是概率密度。只用斜率密度在 $|t|\ge1$ 满足 $r(t)\ge c|t|^{-p}$，其中 $1< p<\infty$。原核族可统一取 $p=4$，固定 $-1\le\alpha<1$ 可取 $p=2$。以 $N\delta$ 表示 (GW1) 的左边加 $N\log N$，用 $d$ 表示最短圆弧距。存在只依赖 $c,p$ 的常数，对每个足够大的 $M$，删至多
$$
                    C N(\delta M^{p-1}+\sqrt\delta)
$$
个点后，保留集上任两点满足
$$
 |x_i-x_k|\ \le \frac{C}{M}\left(d(y_i,y_k)+\frac1N\right).          \tag{GW3}
$$
若 $\delta\to0$ 且 $N\to\infty$，可取 $M\to\infty$，只删 $o(N)$ 点，保留点按 $y$ 的循环次序满足
$$
 \frac1N\sum_j |N(y_{j+1}-y_j)-2\pi|\longrightarrow0                 \tag{GW4}
$$
（最后一个间距跨周期取）。因而移去公共平移后，全部经验概率窄收敛到同一竖圆上的均匀分布，并且在典型微观邻域内收敛到间距 $2\pi/N$ 的直列。这里近优精度是总相互作用余量 $o(N)$，与只控制连续能的 $o(N^2)$ 不同。

**投影中的小间距计数。** 设某一斜率的圆周超额为 $D(t)$。将角按升序排好，对每个 $1\le l< N$ 的正向 $l$ 步弧长 $v$，从 $f(v)$ 减去 $v_*=2\pi l/N$ 处的切线。每个 $l$ 的弧长和为 $2\pi l$，故所有余量之和正是 $D(t)$。由于 $f''(v)=1/(4\sin^2(v/2))\ge1/v^2$，每个余量至少为 $v/v_*-1-\log(v/v_*)$。于是每对距离 $\le\pi/N$ 的点至少贡献 $\log2-1/2$，只用两种有序方向之一。令
$$
 P_{ik}=\int\mathbf1_{\{d(y_i+t x_i,y_k+t x_k)\le\pi/N\}}r(t)\,dt,
 \qquad p_i=\sum_{k\ne i}P_{ik}.
$$
则 $\sum_i p_i\le C N\delta$。选 $1\le t_0\le2$ 使 $D(t_0)\le C N\delta$，无碰撞。记 $u_i=y_i+t_0x_i$，其按序循环间距 $g_j$ 满足
$$
                \sum_j|g_j-2\pi/N|\le C\sqrt{\delta}.
$$
这是上面 $l=1$ 的估计，用 $w-1-\log w\ge c_0(w-1)^2/(1+w)$ 和 Cauchy。单点情形单独平凡。

**在一个方向上选取高密度点。** 令 $G=\{i:p_i\le\kappa M^{1-p}\}$，$\kappa$ 为下文选定的小常数。此前共删至多 $C\kappa^{-1}N\delta M^{p-1}$ 点。将各 $u$ 至其正向下一点的半开弧长度记为该点的权，在圆上作如下正测度 $\nu$。对 $G$ 中的点，把该弧上均匀弧长测度乘以 $(g_j-2\pi/N)_+/g_j$，其余弧取全弧长测度。于是
$$
 \nu(\mathbb T)\le C\sqrt\delta+2\pi |G^c|/N,\qquad
 |I|\le \nu(I)+(2\pi/N)(1+\#\{i\in G:u_i\in I\})
$$
对任意弧 $I$ 成立。再删去所有落在某个长度至少 $2\pi/N$ 且 $\nu(I)>|I|/100$ 的弧上的点。每个待删点只选一条见证弧，依长度贪心抽取不交子族。用不交子族的五倍扩张覆盖，它的总长度和成员数除以 $N$ 都是 $O(\nu(\mathbb T))$。这些覆盖弧的并内所有点的出发间距弧至多再越过各分量右端一次，故点数乘 $2\pi/N$ 至多为并长、分量数乘 $2\pi/N$ 和 $2\sum|g_j-2\pi/N|$ 之和。以下只需长弧版本。保留集记作 $G'$。


**反证大横差。** 固定 $i\in G'$，在 $k\in G$ 且 $d(u_i,u_k)\le M|x_i-x_k|$ 中取 $D=|x_i-x_k|$ 最大者（含自己）。若 $MD\ge1/10$，每一点与 $i,k$ 中至少一个的横差 $\ge1/(20M)$。对应 $P$ 至少为 $c_1 M^{1-p}/N$，因在 $[1000M,2000M]$ 上已扫过许多整圈，其中至少常数乘 $1/N$ 的比例是近碰撞。故 $p_i+p_k\ge c_1 M^{1-p}$ 矛盾，取 $\kappa$ 充分小。

若 $1000/N\le MD<1/10$，沿从 $i$ 背离 $k$ 的方向，在距 $u_i$ 为 $[MD/4,MD/2]$ 的弧上至少有 $c_2 NMD$ 个 $G$ 点。确实从 $i$ 至弧远端的长弧上 $\nu$ 至多 $MD/200$，代入上式即得。每个这样的 $j$ 与 $i$ 的横差至多 $D$，否则违背最大性。故 $j$ 与 $i,k$ 中某一端的横差在 $[D/2,2D]$ 内，两者在 $t_0$ 的弧差在 $[MD/4,3MD/2]$。解展开角相等的一元线性方程，碰撞斜率距 $t_0$ 在 $[M/8,3M]$ 之间，取其两旁各长 $1/(ND)$ 的小区间，均在近碰撞区且 $1\le |t|\le 5M$。于是每个贡献至少 $c_3 M^{-p}/(ND)$，和仍与 $p_i+p_k$ 矛盾。故 $D<1000/(NM)$。对 $i\in G'$ 与 $k\in G$，按是否满足最大化所用条件分开，得
$$
                 M|x_i-x_k|\le d(u_i,u_k)+1000/N .
$$
由 $|t_0|\le2$ 即得 (GW3)。

最后从 $u$ 的循环列删 $o(N)$ 个点使总间距误差至多再增 $2\pi o(N)/N$，合并相邻间距即知。再删去剩余 $u$ 间距小于 $\pi/N$ 的出发点，仍只删 $o(N)$ 点，最小间距至少 $\pi/N$。顺 $u$ 次序将各段有向长度减 $t_0(x_{j+1}-x_j)$，由刚证的估计，每段改变量为原长的 $O(1/M)$，总长不变，故仍是正向一圈，得到 (GW4)。任一固定步数内，除 $o(N)$ 个起点，各段乘 $N$ 后均趋于 $2\pi$ 且横移乘 $N$ 后趋于零。插回被删点也只影响 $o(N)$ 个固定步长窗口。对固定半径的放大邻域，可多取固定若干步使窗口覆盖其纵投影。宏观结论由 (GW3) 及总间距误差立即推出。


### GW3　任意各向异性张量的同向刃型阵列

采用 RN2 的平面线弹性，$Q$ 在对称部正定，只依赖对称部。位错线的二维截面为点，所有 Burgers 向量同为 $b_* = b e_1$，$b>0$，沿 $e_2$ 周期 $2\pi h$。无外加应力，取 RN2 单源场 $H_{b_*}$ 在周期方向的对称求和。定义 $Q(B,C)$ 为与 $Q$ 对应的对称双线性式，$P$ 为此周期场。单位周期长的有序相互作用核取
$$
 U(z)=\frac1{2\pi h}\int_{\mathbb R\times(\mathbb R/2\pi h\mathbb Z)}
                 Q(P(w),P(w-z))\,dw,\quad z\ne0 .
$$
自能为同样 $z=0$ 时挖去自身半径 $\rho<\pi h$ 圆盘的值。则 **任何这样的张量、任何点数** 仍恰由单列等距阵列极小化，绝对下界和等号连同 GW2 的稳定性均成立，能量单位改为 $\mathcal D_Q(b_*)/(2\pi h)$，坐标除以 $h$。这包括主轴未对准边界的情形。不允许混合 Burgers 向量，此处也不从交叉项中挖芯。

证明以 $h=1$ 进行，其余按齐次性缩放。记 $Q(B)=|S B|^2$，$S$ 为固定线性映射。周期和在原点外光滑，因单源奇对称，成对尾项在紧集为 $O(m^{-2})$，导数也可逐项求和。于是 $\operatorname{Curl}P=b_*\delta_0$，$\operatorname{div}DQ(P)=0$。$|x|\ge1$ 时 $P$ 有界且任意 $j\ge1$ 阶导数为 $O_j(|x|^{-j})$，后者由绝对求和，前者对 $m\le |x|+1$ 直接估计，余者用成对消去。零角频率即纵向平均在两侧各是常矩阵，因第二列与应力第一列分别在每侧恒定，而秩一严格正定唯一确定余列。两侧平均相反，第二列之差为 $b_*/(2\pi)$，应力第一列相同。该差有纯反对称解，故由唯一性 $SP$ 无零模。减去平均后的函数由任意阶纵导数控制，故 $SP$ 在无穷远快速衰减，原点只有可积的一阶奇性，交叉积分在非零位移处绝对收敛且连续（隔离两个奇点后用平移连续性）。

此处用弧度频率，$\widehat G(k,n)=\int G(x,y)e^{-i(kx+ny)}dx\,dy$。若 $n\ne0$，两分布方程直接给
$$
 \widehat P(k,n)=\frac{M(e)}{i|(k,n)|},\qquad
 e=(k,n)/|(k,n)|,\quad M(e)=b_*\otimes Je+z(e,b_*)\otimes e
$$
如 RN2。令 $A(e)=Q(M(e))$，$d_*=\mathcal D_Q(b_*)$。相关积分 $2\pi U$ 是 $SP$ 与其反射的卷积（逐分量求和），故频谱为 $A(e)/(k^2+n^2)$。对正 $n$ 作代换 $k=nt$，负 $n$ 取共轭，逆变换因子是 $(2\pi)^{-2}$。得到
$$
 2\pi U(x,y)=d_*\int f(y+tx)\,r_Q(t)\,dt,\qquad
 r_Q(t)=\frac{A((t,1)/\sqrt{1+t^2})}{2\pi^2d_*(1+t^2)}.           \tag{GW5}
$$
确实半圆积分给 $\int r_Q=1$。按角 Fourier 系数检验该等式只需 $f\in L^1$ 和上述卷积，$n=0$ 两边均为零。右边在非零点连续，$x\ne0$ 时换元后周期化密度一致收敛，$x\to0$ 且 $y$ 远离零时可先取 $|tx|$ 小的部分用连续性，余部的密度换元后至多 $C|x|^3/|tx|^4$。这里用
$$
            A(e)\asymp |b_*\cdot Je|^2,\qquad
            r_Q(t)\asymp(1+t^2)^{-2},
$$
因为在基 $e,Je$ 下只固定对称部的末对角元，其余可自由选。故逐点成立，GW1–2 适用。各向同性时密度正是 $2/(\pi(1+t^2)^2)$。法向同号的限制亦可从零模看出，若 $b_*$ 有切向分量，单点的平均跳量不能纯由旋转承担，不能照套有限能公式。


### GW4　[GT] 线弹性总能的符号、圆芯和下一项

规定 $\mu>0$，$-1<\nu<1/2$，$\gamma_0=\mu b/(4\pi(1-\nu))$，$Q(B)=\mu|\operatorname{sym}B|^2+\mu\nu(\operatorname{tr} B)^2/(1-2\nu)$，则 $d_*=\gamma_0 b$。此处以 [GT] (2) 的平衡方程、正环量 $b e_1$ 及第 3 页印出的应力为准。应力的非周期单源为
$$
 \sigma_0=J^t D^2(-2\gamma_0 y\log|w|)J,\qquad w=(x,y).
$$
其相容位移（切开射线后）是
$$
 u(w)=\frac{-b}{8\pi(1-\nu)}
 \binom{-4(1-\nu)\arg(x+iy)-2xy/|w|^2}
 {(1-2\nu)\log |w|^2+(x^2-y^2)/|w|^2}.
$$
对两式微分可验 $DQ(\nabla u)=\sigma_0$，过切线只取普通梯度，环量取逆时针。原点处应力无集中力，因是局部可积 Airy 函数的旋转 Hessian，二阶导数无点质量。故 $\nabla u=H_{b_*}$，差在非零频率由 RN2 唯一性为零，支在零频率的差只能是多项式，齐次性排除。

**字面冲突。** v1 第 3 页印作分子第一项 $+4(1-\nu)\arg(x+iy)$，同时指明是 $x+iy$ 的辐角。照印式环量为负，与所印应力不满足本构律。例如在 $w=(1,0)$ 处，应力的剪切项将改变 $-\mu b/\pi$。如果硬取该位移和该页应力两式混合入 (4)–(6)，交叉积分恰为 GW3 的负值。事实上，两种位移的普通梯度之和无旋，周期化后仍无旋，因而与散度为零的周期应力异点配对为零。可直接按非零角模作 Fourier 配对，前者各行平行频向，后者各行正交，零模应力消失。无旋和的非零模部分在无穷远快速衰减、局部可积，故同 GW3 得逐点结论。自能的对数项也反号，因梯度改变量是 $-(b/\pi)e_1\otimes e_\phi/|w|$，而 $e_1\cdot\sigma_0 e_\phi=2\gamma_0/|w|$。故混用读法在 $N\ge2$ 且芯不触缝、允许两点接近时下无界。该冲突不涉及明确写出的 (8) 和猜想 2.4。下述总能结论只用相容读法。

**圆芯有限部。** 令 $a_c=\rho/h\downarrow0$。用圆柱圆盘作 (5) 的截除，有
$$
 \frac{2\pi h}{\gamma_0 b} U_{\rm self}
   =\log(h/\rho)+C_\nu+O_\nu(a_c^2),\qquad
 C_\nu=\frac12+\frac1{4(1-\nu)} .                                    \tag{GW6}
$$
缩放取 $h=1$，写 $\sigma$ 为周期应力。本构律反解给
$$
 Q(P)=\frac{(1-\nu)(\operatorname{tr}\sigma)^2-2\det\sigma}{4\mu},
 \qquad
 \operatorname{tr}\sigma=\frac{-2\gamma_0\sin y}{\cosh x-\cos y}.
$$
迹式可由 $\operatorname{tr}\sigma_0=-4\gamma_0 y/|w|^2$ 的纵向周期和验证。具体地 $\sum_m (y+2\pi m)/(x^2+(y+2\pi m)^2)$ 的非零频率系数为 $-i\operatorname{sgn}(n)e^{-|nx|}/2$（Cauchy 积分按频率求导，振荡尾项按分部积分收敛），零模为零。

设 $K=\sin^2 y/(\cosh x-\cos y)^2$。先积掉一条竖带外的部分，
$$
 \int_{|x|>a_c} K\,dw=4\pi[-\log(2\sinh a_c)+a_c].
$$
这来自纵向对 $\sin y/(\cosh x-\cos y)$ 求导积分，并用 $\int_{-\pi}^{\pi}(\cosh x-\cos y)^{-1}dy=2\pi/|\sinh x|$。补回竖带内圆外，用 $K=4y^2/|w|^4+O(1)$，其误差积分是 $O(a_c)$，首项可在纵向延至全直线，误差同阶，给
$$
 4\int_0^{2\pi}\sin^2\phi\log(1/|\cos\phi|)\,d\phi=4\pi(\log2+1/2).
$$
最后一步用 $f(2\phi+\pi)$ 的常数和二次谐波。故圆外积分为 $4\pi(\log(1/a_c)+1/2)+o(1)$，由圆周微分及局部展开，余项为 $O(a_c^2)$。

另取向量原函数 $g$ 满足 $Dg=J\sigma J^t$。两行无旋，绕芯的环量为零，纵向周期为零（应力均值零），故能在穿孔圆柱上单值选取。无穷远两端 $g$ 趋常向量。由面积公式或 Stokes，圆外 $\det\sigma$ 的积分等于内圆逆时针像的负有向面积。近芯处
$$
 g=\text{常向量}-2\gamma_0(\sin\phi\cos\phi,\log |w|+\sin^2\phi)+O(|w|^2),
$$
角导数余量同阶，因为其余像源的应力光滑奇对称。去平移后主部绕半径 $\gamma_0$ 的圆正向两圈，故积分为 $-2\pi\gamma_0^2+O(\gamma_0^2 a_c^2)$。合并得 (GW6)。


**总能。** (5) 若按半开基本带内的欧氏圆盘而非圆柱盘读取，接缝处可能漏挖，若芯恰在缝上则基本带读法的自能为无穷大。由于 $Q(P)$ 非负，且在任何开片上不恒为零（例如迹式），自能只会上升，恰在圆盘不跨缝时相等。若 $N\rho\le\pi h$，等距列可平移使所有圆盘不跨缝。在此读法下等号须再加此条件。对圆柱读法无需该限制。写 $\eta=Nb/(2\pi h)$，在圆柱读法或上述可排下的基本带读法下
$$
 \min E=N U_{\rm self}^{\rm cyl}-\gamma_0\eta\log N
 =\gamma_0\eta\bigg[-\log\eta+\log\frac b{2\pi\rho}
     +C_\nu+O_\nu((\rho/h)^2)\bigg].                                  \tag{GW7}
$$
第一等号精确，第二等号的小芯展开关于 $N$ 一致。取 [GT] 的 $\rho=b$，得到下一项。若按 [GT] 第 4 页 $\eta=\sin\theta$ 或按 [SR49] 对称关系 $\eta=2\sin(\theta/2)$，替换 $\eta$ 为 $\theta$ 仅改动 $O(\theta^3|\log\theta|)$，两种角在有限值时不可混用。总能差 $o(\eta)$（材料和芯尺度固定，$N\to\infty$）即触发 GW2。

[SR49] 第 692 页图 1(A,B) 的单族最低能阵列在上述连续周期、法向同号、线弹性相互作用和自芯约定下因而得到有限点数的全局极小与唯一性证明。没有据此判定原子尺度的未知芯能、从全部项共同挖孔的模型、限定格点的 Peierls 约束、两族混合或三维网络。[GT] 题面是可精确辨明的现代极值命题。物理原件的年份不赋予它同样长的数学开放史。

### GW5　GW2 可加强到无加性误差的最优幂次

按 GW2 的记号，仅需概率密度 $r(t)\ge c|t|^{-p}$ 于 $|t|\ge1$。设 $q=\min(p-1,2)$。存在只依赖 $c,p$ 的常数，对任意充分大的 $M$，删至多
$$
 C N\delta M^q
$$
个点后，任两余点满足
$$
 |x_i-x_k|\le (C/M)d(y_i,y_k).
$$
对 [GT] 物理核可统一取 $q=2$，固定 $-1\le\alpha<1$ 可取 $q=1$，两者均为最优幂次。还可先仅删 $O(N\delta)$ 点，得到总间距误差及总横向变差皆为 $O(\sqrt\delta)$ 的循环列。

**第一步，在覆盖估计中去掉 $\sqrt\delta$。** 写 $a=2\pi/N$，$B(w)=w-1-\log w$。GW2 选取的 $t_0\in[1,2]$ 满足 $\sum_j B(g_j/a)\le C N\delta$。故
$$
 \#\{g_j< a/2\}\le C N\delta,\qquad
 \sum_j(g_j-2a)_+\le C\delta.
$$
构造弧亏量测度时只将 $G$ 中的密度改成 $(g_j-2a)_+/g_j$，其余保留全弧长。于是
$$
 \nu(\mathbb T)\le C\delta+2a|G^c|,\qquad
 |I|\le \nu(I)+2a(1+\#\{i\in G:u_i\in I\}).
$$
按原方法抽不交见证弧、五倍覆盖。覆盖并集中的点，除去全部 $g_j< a/2$ 的出发点后，每个可分配出发弧前 $a/2$，彼此不交，至多向各连通分量右端外伸 $a/2$。因此总删点数为 $O(N\delta M^{p-1})$。锥反证里的关键弧仍有至少
$$
 \frac{MD/4-MD/200}{2a}-1\ \ge\ c_2 NMD
$$
个 $G$ 点，用 $NMD\ge1000$ 即可。仍得 $M|x_i-x_k|\le d(u_i,u_k)+1000/N$。删去全部原 $g_j< a/2$ 的出发点后，任何两余点的 $u$ 距离至少 $a/2$，故
$$
 |x_i-x_k|\le (1+1000/\pi)d(u_i,u_k)/M.
$$
由 $|t_0|\le2$ 可直接把右边换成 $C d(y_i,y_k)/M$。这已给 $p-1$ 次幂。若删点上界大于 $N$，结论当然成立。

**第二步，两次投影得到二次幂。** 仅以固定充分大的 $M_0$ 作第一步，删 $O(N\delta)$ 点，记余集为 $H$。取 $t_1\in[3,4]$，也满足 $D(t_1)\le CN\delta$。对 $H$ 按 $u$ 次序，每个正向弧长 $g_j^0$ 有
$|\Delta x_j|\le (1+1000/\pi)g_j^0/M_0$。于是对任意 $s\in[0,4]$，长度 $g_j^0+(s-t_0)\Delta x_j$ 都为正且和为 $2\pi$，正是该投影上 $H$ 的同序循环间距。记 $t_1$ 上这些间距为 $g_j^1$。两套间距同时满足
$$
 \sum_{j\in H} B(g_j^b/a)\le C N\delta,\qquad b=0,1.
$$
证明只需检验合并。对 $\ell$ 个正数 $w_i$，由凸性及 $\log w\le B(w)+1$，
$$
 B(\textstyle\sum_i w_i)
 = B(\ell\bar w)=\ell B(\bar w)+(\ell-1)\log\bar w-\log\ell+(\ell-1)
 \le 2\sum_i B(w_i)+2(\ell-1).
$$
这里 $(2\ell-1)B(\bar w)\le 2\sum_i B(w_i)$。对两套原始间距分别合并，各自的 $\sum(\ell-1)$ 等于删点数。用 $|w-1|^2\le C(1+w)B(w)$ 各自求和得 $\sum_{j\in H}|g_j^b-a|\le C\sqrt\delta$，相减除以 $t_1-t_0\ge1$ 即得 $\sum|\Delta x_j|\le C\sqrt\delta$，再线性外推到 $s=0$ 即得 $y$ 间距估计。

令 $e_j=B(g_j^0/a)+B(g_j^1/a)$。删去所有属于某个连续循环指标区间且该区间 $e_j$ 均值大于 $M^{-2}$ 的指标。按长度贪心选取不交区间，三倍扩张覆盖，即知删点数 $\le C M^2\sum e_j\le C N\delta M^2$。对任意两余点，仍按 $H$ 中原指标计算其间正向 $m$ 段的总长。该区间包含出发点，故 $e_j$ 均值至多 $M^{-2}$。Jensen 给
$$
 B\left(\frac{\sum g_j^b}{ma}\right)\le M^{-2},\qquad
 \sum g_j^b=ma(1+O(M^{-1})),\quad b=0,1.
$$
差分得横差 $\le Cma/M$，转回 $y$ 后同一弧长仍为 $ma(1+O(1/M))$。正反两方向都成立，取较短者即证。单点、空集直接略去对比。

**尖锐性。** 偶数 $N$ 取 $y_j=2\pi j/N$，$x_j=(-1)^j\epsilon/N$。每个投影是两个正 $N/2$ 边形的叠加，用单位根乘积计算得
$$
 D(t)=-N\log|\cos(t\epsilon/2)|.
$$
若 $r(t)\asymp (1+|t|)^{-p}$ 于大 $|t|$，则 $\delta\asymp\epsilon^{p-1}$ 对 $1< p<3$，$\delta\asymp\epsilon^2$ 对 $p>3$，$p=3$ 则为 $\epsilon^2\log(1/\epsilon)$。这是在 $|t|\le 1/\epsilon$ 用二次估计，外部换元后用周期对数的局部可积性。两种 GT 情形分别为 $p=2,4$。取 $M=K/\epsilon$ 且固定 $K$ 足够大，每一对原相邻点都违反锥估计，故须删至少 $N/2$ 个点。任意更小幂次均不可能。
