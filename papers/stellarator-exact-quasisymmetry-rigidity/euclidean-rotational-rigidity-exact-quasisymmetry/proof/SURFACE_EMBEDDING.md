# 一张无理磁面对三维平衡的约束

在[本文的平衡假设](../paper.md)的体积平衡中，若有一张无理磁面，其实际准对称圆周作用在该面上等于欧氏旋转，则整个实心环体均保持这个旋转。若这张面在准对称作用角上的物理嵌入具有有限傅里叶谱，并在下述另一角上实解析，也足以排除真正三维的体积解。这里需要嵌入坐标的实际谱严格截断，有限分辨率的数值谱不能用于该推论。

## 从单面旋转恢复整个体积

设 $K$ 是空间旋转生成元，$K=H$ 在一张无理磁面 $T$ 上成立。则 $r=KP=0,\ u=[K,B]=0$ 于 $T$，因为 $K-H$ 在该面为零，$B$ 与该面相切。沿用[光滑延拓证明](SMOOTH_CONTINUATION.md)的 $U=u+rB/E$、$D$、$W$ 与式 (1)–(5)。$H,B$ 在无理面上独立，$c(T)=\gamma B\cdot K$ 非零，否则这张旋转面上的磁力线全是子午闭圈。$K$ 保持 $T$ 上的 $B$ 和 $E$，故 $E$ 沿子午方向的导数若非恒零，就在一段完整的纬圈带上非零。

只用 $U=r=0$ 的零阶数据就能恢复所有法向导数。取 $t=P-P|_T$。设两者至 $k$ 阶的法向导数均为零。散旋方程的一阶主部在法方向上单射，右端是 $U,r$ 的光滑零阶线性组合。法向微分 $k$ 次得 $\partial_t^{k+1}U=0$ 于 $T$。若 $E$ 在 $T$ 上恒定，每张邻面都有一条场强极值圆可用延拓证明中的式 (4)–(5)，两侧均适用。此时 $U$ 及其面内一阶导数均为 $O(|t|^{k+2})$，迹估计给出 $\|r\|_{L^2(T_t)}=O(|t|^{k+2})$，故 $\partial_t^{k+1}r=0$。若 $E$ 在 $T$ 上变化，$Dt=c\,BE$ 在上述纬圈带上非零。法向微分式 (2) 到 $k$ 阶，已消失的 $U$ 导数使 $\partial_t^{k+1}r$ 在带上为零。再对 $Br=-U\cdot\nabla P$ 法向微分 $k+1$ 次，利用 $Bt=0$，知 $B(\partial_t^{k+1}r)=0$ 在整面成立，故该导数整面为零。

归纳后所有法向导数消失。分别在两侧应用前述奇异权估计，其内截断所需的假设恰是这种光滑平坦性，于是 $K$ 在完整开壳上保持 $B,P$。它在 Boozer 角中的分量对每张无理磁面为常数，周期性使分量是固定整数，与 $T$ 上的 $H$ 相同。由开片的[全域延拓定理](SMOOTH_CONTINUATION.md)得证。

## 任意光滑无理面上的曲率判据

在 $H,B$ 独立的一张无理面上，写 $E=|B|^2,\ k=B\cdot H,\ q=|\nabla\Phi|,\ n=\nabla\Phi/q,\ T=B/\sqrt E$。定义单位切向量 $U$ 使 $H=\alpha T+dU$，其中 $\alpha=k/\sqrt E,\ d=q/\sqrt E>0$。取形算子 $S=-\nabla n$，第二基本形式在 $(T,U)$ 中的三项记为 $L,m,N$，内禀 Gauss 曲率记为 $K$。若 $Hq=HL=0$ 在这张面上成立，整个体积便由普通旋转保持。

证明如下。$(B,H)$ 基的度量矩阵对角元为 $E,(k^2+q^2)/E$，非对角元为 $k$。故 $Hq=0$ 时，$H$ 是面内 Killing 场并保持标架。记 $\gamma_1=\langle\nabla_T T,U\rangle,\ \gamma_2=\langle\nabla_U T,U\rangle$。Gauss 和 Codazzi 方程给出
$$
 LN-m^2=K,\qquad
 Tm=UL+\gamma_1(N-L)-2\gamma_2m,\qquad
 Um=TN+2\gamma_1m+\gamma_2(N-L).
$$
在 $L\ne0$ 的任一 $H$ 轨道上，以 $N=(K+m^2)/L,\ TN=(TK+2mTm-N TL)/L$ 消元。所得 $Hm=\alpha Tm+dUm$ 是关于 $m$ 的自治标量方程，因为所有系数沿 $H$ 恒定；光滑周期解必为常数。$L=0$ 的轨道上，$m^2=-K$ 同样使 $Hm=0$。令 $b=HN$，再将三式沿 $H$ 微分得到 $Lb=\gamma_1b=0,\ Tb=-\gamma_2b$。若某处 $b\ne0$，整个完备的单位速 $T$ 轨道上都必有 $L=\gamma_1=0$，该轨道是一条位于紧致曲面中的完整欧氏直线，矛盾。于是 $H$ 保持两个基本形式。由曲面基本定理，沿 $H$ 的流是同一空间刚体运动群的限制；其周期性给出欧氏旋转。该无理面的旋转触发上节的全域延拓。

可以只用三维物理导数检验所需的两个量。记 $\mathcal A=P+E/2,\ j=\nabla\times B,\ v=SB,\ D=\operatorname{sym}\nabla H,\ \beta=\langle Dn,U\rangle$，以及
$$
 \Xi={\rm Hess}\,\mathcal A(n,n)-3|v|^2+2\langle v,n\times j\rangle .
$$
**充要条件。** 在上述无理面上，$H$ 由空间旋转实现，当且仅当 $H\Xi=0$ 且 $\beta\gamma_1=0$。空间旋转保持 $q=|H\times B|$ 和 $L$，以下等式把这两项几何不变性转为该判据。

令 $u=1/q,\ \ell=B\log q,\ C(V)=\nabla_VB$。从 $B\Phi=0$ 得 $C^\top n=v-\ell n$，又 $Cn=v-n\times j-\ell n$。将 $\nabla_B n=-v,\ \nabla_B C={\rm Hess}\,\mathcal A-C^2$ 代入 $B\ell=-B\langle n,Cn\rangle$，即得 $B^2u=\Xi u$。将 $u,\Xi$ 沿 $H$ 移任一固定相位，记为 $u_\delta,\Xi_\delta$。因 $[H,B]=0$，$r=u_\delta/u$ 满足 $B(u^2Br)=u^2r(\Xi_\delta-\Xi)$。对 $d\mu=dS/q$ 分部积分，互换两组数据再相加，有
$$
 \int (u_\delta^2+u^2)|B\log r|^2\,d\mu
 =\int(\Xi-\Xi_\delta)(u_\delta^2-u^2)\,d\mu .
$$
若 $H\Xi=0$，$r$ 沿稠密磁线恒定；$H$ 保持面积权 $d\mu$，所以正函数 $u$ 的相移与自身之比只能为一。反过来，$Hq=0$ 由 $\Xi=B^2u/u$ 给出 $H\Xi=0$。由于 $DT=0$，从 $H\Phi=0$ 得 $[H,n]=(H\log q)n-2\beta U$。力平衡给 $L=n\mathcal A/E$ 与 $U\mathcal A/E=\gamma_1$，故 $HL=(H\log q)L-2\beta\gamma_1$。这就证明了判据。

这个单面能量本身还不能给出所需的符号。实际上，令 $M=\nabla^\Sigma B$ 为面内协变导数，则有恒等式
$$
 \Xi=\ell^2+{\rm tr}(M^2)-\Delta_\Sigma\mathcal A+E K .
$$
取 $\nabla_B B=\nabla\mathcal A$ 的散度得 $\Delta\mathcal A={\rm tr}(C^2)$。$C$ 的右上列、左下行分别由 $v-n\times j$ 和 $v$ 给出，其法向分量是 $-\ell$。代入切向与法向 Laplace 分解，含 $n\times j$ 的项恰相消，余下的第二基本形式项是 $E(LN-m^2)$。因此 $\Xi$ 在该面上可全部用内禀数据表示。作为校验，取 $x=R^2-4,\ y=Z-x/2,\ \Phi=x^2+y^2,\ I^2=100-4\Phi,\ P_\Phi=-10$，使用轴对称场 $B=(\nabla\Phi\times e_\phi+I e_\phi)/R$。有 $Bx=-4y,\ By=4x,\ \iota=4\sqrt{16-\Phi}/I$。$\Phi=1$ 是有剪切的无理面，$x=\pm1,\ y=0$ 处的场强平方分别为 $176/5,48$，$q$ 分别为 $4\sqrt5,4\sqrt3$。因此在具有磁镜的实际平衡中，$u$ 可随极向周期变化，$\Xi=B^2u/u$ 随之取正负两种符号。[商盘以外的几何量及对照平衡复算](../reproduction/proofs/surface_equations.py)

## 跨磁面运动只留一个角向势函数

取法向磁通速度 $Z=n/q$，有 $Z\Phi=1$。设 $\gamma=P_\Phi,\ k'=k_\Phi$。直接由前述 $[H,n]$ 和 $Cn$ 得
$$
 [H,Z]=s(H-kB/E),\quad s=-2\sqrt E\,\beta/q^2,\qquad
 [B,Z]=(\gamma/E-2L/q)B+t(H-kB/E),\quad t=-(Ek'+\gamma k+2Em)/q^2 .
$$
其中 $[B,Z]=(n\times j-2SB)/q$，并用 $j=k'B+\gamma H$。$H$ 流一个整周期后把向量场 $Z$ 拉回自身；由于括号右侧的基矢随流保持，$s$ 的轨道均值为零。取周期势函数 $F$ 满足 $HF=s$ 且每条轨道均值为零。将 $[H,[B,Z]]=[B,[H,Z]]$ 在 $(H,B)$ 基中比较，得到
$$
 Ht=Bs,\qquad H(2L/q)=-k(BE)s/E^2 .
$$
因而存在两个 $H$ 不变的函数 $t_0,Q_0$，使得
$$
 m=-(k'+\gamma k/E)/2-q^2(t_0+BF)/(2E),\qquad
 L=q[Q_0-k(BE)F/E^2]/2,\qquad \beta=-q^2 HF/(2\sqrt E).
$$
这三式在磁镜 $BE=0$ 处仍正则，特别是 $L/q$ 在整条镜轨道上恒定。跨面的结论另用[磁轴及相位曲线](../paper.md)。现有的环面等距刚性定理只在额外几何假设下能直接识别旋转，例如正曲率区的总曲率等于 $4\pi$、零曲率横截且恰有两条零曲率曲线，并有指定的全局对角度量。这些假设是该等距定理的适用条件。[Han 与 Lin，定理 1.2](https://intlpress.com/site/pub/files/_fulltext/journals/maa/2008/0015/0002/MAA-2008-0015-0002-a006.pdf)

## 整个环带上的法曲率通量

在 $B,H$ 独立的正则环带内取 $\rho=\Phi$，圆周均值记为横线，$d\mu=dS/q$。设 $\lambda=\log(q/E^{1/4}),\ \theta=\operatorname{div}T=-T\log\sqrt E,\ \omega=-k'-\gamma k/E,\ h=\overline{q^{-4}}$。定义
$$
 M(\rho)=\int_{\Phi=\rho} L\,dS,\qquad
 C(\rho)=\int_{\Phi=\rho}
 \left[\frac{2(B\bar\lambda)^2}{E}+\frac{t_0^2}{2E^2h}
             -\frac{\theta^2+\omega^2}{2}\right]d\mu .
$$
对于任意紧子环带 $a\le\rho\le b$，其边界通量满足精确的非负差值公式
$$
 M(b)-M(a)-\int_a^b C(\rho)\,d\rho
 =\int_{a\le\Phi\le b}\left[
 \frac{2|B(\lambda-\bar\lambda)|^2}{E}
 +\frac{q^4}{2E^2}\left|t_0+BF-\frac{t_0 q^{-4}}h\right|^2\right]dV .                \tag{1}
$$
只要在任一张无理正则面上 $M'=C$，整环体便具有普通旋转对称。因无理面在所考察的环带内稠密，一个真正三维的满足本文假设的构型必须在**每个非空开子环带**上有严格正的通量差。

为证 (1)，用平衡给出的 $\nabla_T T-\theta T=\nabla\mathcal A/E$，再取欧氏散度，得到 $\operatorname{div}(\nabla\mathcal A/E)=\operatorname{tr}((\nabla T)^2)-\theta^2$。在有序基 $(T,U,n)$ 中，$\nabla T$ 的第一行是零。在 $(U,n)$ 块内，对角元为 $\theta+T\log q,-T\log q$，非对角元为 $m,m-\omega$；这里 $d(T^\flat)(U,n)=\omega$ 用 $T^\flat=B^\flat/\sqrt E,\ j=k'B+\gamma H$ 得到。将这四项配方，再代入上节的 $m$，得
$$
 \operatorname{div}(\nabla\mathcal A/E)
 =2(B\lambda)^2/E+q^4(t_0+BF)^2/(2E^2)-(\theta^2+\omega^2)/2 .
$$
$n\cdot\nabla\mathcal A/E=L$，故体积积分的边界项为两面的 $M$ 之差。$H$ 保持 $E,\theta,\omega,d\mu$，与 $B$ 对易。$\overline{BF}=0$，对第二个平方按权 $q^4$ 完成平方就给 (1)。在一张无理面的等号情形中，有 $B(\lambda-\bar\lambda)=0$；稠密性与零均值推出 $Hq=0$。此时 $q^{-4}=h$，另一平方给 $BF=0$，同理 $F=0$。从而 $HL=0$，上节的单面判据适用。另一方面，若环体具有生成 $H$ 的普通旋转，则每张面的两个平方恒零。

剪切也进入同一个正项。在同时拉直的角中写 $H=\partial_\varphi,\ B=v(\rho)\partial_\vartheta+w(\rho)\partial_\varphi,\ Z=\partial_\rho+cB+dH$。因 $v\ne0$，比较 $[B,Z]$ 的 $H$ 系数得 $t=Bd-v(w/v)'$。对归一化的整面测度取平均 $\langle\cdot\rangle$，由 Cauchy–Schwarz 不等式，
$$
 \big\langle q^4t^2/E^2\big\rangle\ \ge\
 v^2\big[(w/v)'\big]^2/\big\langle E^2/q^4\big\rangle .
$$
以上计算允许多镜点和两种剪切符号，未要求在轴上有有界的旋转变换导数。尚无独立上界迫使某张面达到 (1) 的等号。[点态配方及具磁剪切的对照场](../reproduction/proofs/surface_equations.py)

### 秩一磁轴上的端点不能代替一张正则磁面

**定理。** 设轴上螺旋磁通 Hessian 的秩为一。记 $d=|\Phi-\Phi_0|,\ \sigma=\operatorname{sgn}(\Phi-\Phi_0),\ S_d=\int_{\{d\}}dS/q$。如果闭磁轴不是圆，则 $(M'-C)/S_d$ 在 $d\downarrow0$ 有严格正的极限。因 $S_d\to\infty$，未归一化的通量差 $M'-C$ 趋于正无穷。故对这种候选，若要用 (1) 排除真正三维的平衡，必须在离开磁轴后找到取等的正则磁面。

在轴上写 $\operatorname{Hess}d=2a^2 e^\flat\otimes e^\flat$，$e$ 是单位法向，$a>0$，取 $b=T\times e$。令 $D(v)$ 为 $\nabla_vT$ 在轴法平面的投影，$G=\langle De,b\rangle+\langle Db,e\rangle$，$k_0=B\cdot H|_\Gamma$。以下尖括号为闭轴的弧长平均。精确极限为
$$
 \lim_{d\downarrow0}\frac{M'-C}{S_d}
 =2\langle((\log a)')^2\rangle+
 \tfrac12\left(\langle G^2\rangle-\frac{\langle a^{-2}G\rangle^2}
                                            {\langle a^{-4}\rangle}\right),
 \qquad \langle a^{-2}G\rangle=-2\sigma/k_0 .                                  \tag{2}
$$

先在正则面上取 $A_n=\langle\nabla_nT,n\rangle,\ G_n=\langle\nabla_nT,U\rangle+\langle\nabla_UT,n\rangle$。由 $T\Phi=0$ 和上面的跨面方程有 $T\log q=-A_n,\ G_n=2m-\omega=-q^2(t_0+BF)/E$。因此 $M'-C$ 是下式关于 $d\mu$ 的积分
$$
 2\operatorname{Var}_H(A_n)+
 \tfrac12\left(\overline{G_n^2}-
 \frac{\overline{q^{-2}G_n}^{\,2}}{\overline{q^{-4}}}\right).
$$
每一项都由 $\sup|\nabla T|^2$ 的常数倍控制。

在光滑商盘取 $d=t^2+g(y)$，$g(0)=g'(0)=g''(0)=0$，轴两侧分别单调，$a=|\nabla t|_\Gamma$。固定 $K>1$，在 $|t|>K|g'|$ 上，$q/(2|t|)=a+O(1/K)+o_d(1)$，法向与相应符号的 $e$ 之差有同一估计，且在整条 $H$ 轨道上一致。余下部分的 $d\mu$ 测度为 $O(K)$。事实上，在每一单调支改用 $w=g(y),\ u=d-w,\ R(w)=|g'(y)|$。因为 $(R^2)'=2g''=o(1)$，在 $u\le K^2R(w)^2$ 上有 $R(w)^2$ 与 $R(d)^2$ 可比。该部分余面积积分由常数乘以 $\int_0^{2K^2R(d)^2}du/(R(d)\sqrt u)$ 控制。所用商盘体积密度光滑有界，$S_d\to\infty$ 来自 $g=o(y^2)$。先令 $d\downarrow0$，再令 $K\to\infty$，圆周均值趋于弧长均值，投影中的公共因子 $(2|t|)^{-2}$ 消去。该论证允许 $g$ 无限阶平坦。[商盘和余面积估计](MAGNETIC_AXIS.md)

令 $\eta=\langle\nabla_T e,b\rangle$。$T$ 的流保持 $d$，因此在其临界轴上保持 Hessian。对 $(e,e),(e,b)$ 两项微分分别给 $D_{11}=-(\log a)',\ D_{12}=-\eta$，其中矩阵行是输出分量。$\operatorname{tr}D=0$ 来自轴上 $\operatorname{div}T=0$。这给 (2) 的第一式。为求第二式，写 $H=\alpha T+T\times\nabla\Phi/\sqrt E,\ \alpha=k/\sqrt E$。以轴速归一的 $H/\alpha_0$ 的横向线性化是 $D+(2\sigma a^2/k_0)b\otimes e^\flat$。在沿轴移动的基底上，对法向变分 $xe+yb$ 取 $\xi=ax,\ \nu=y/a$，得到
$$
 \xi'=0,\qquad \nu'=(G/a^2+2\sigma/k_0)\xi .
$$
$H$ 的整周流恒等，故这个剪切的弧长积分为零。例如在轴对称族 $\Phi=\psi,\ H=\partial_\varphi$ 中，若轴上 $\operatorname{Hess}\psi=D_0\,dZ^2,\ D_0>0$，有 $a^2=D_0/2,\ k_0=I_0,\ G=-D_0/I_0$，与符号和系数均吻合。[返回变分的精确复算](../reproduction/proofs/surface_equations.py)

若 (2) 的极限为零，则 $a$ 恒定，加权投影的等号要求 $G$ 恒定。因此 $G=-2\sigma a^2/k_0$。此时 $\operatorname{sym}\nabla H$ 的法平面块全零，含 $T$ 的分量也全零，因为 $[H,B]=0$ 且 $\mathcal L_H B^\flat=0$。故 $H$ 的微分沿轴是欧氏等距映射。它保持物理场强坐标的两列 $X_\xi,X_v$，从而两列的全部内积恒定。由 $|X_v|=2\kappa$ 的轴上归一化得 $\kappa$ 恒定，将 $X_\xi$ 加 $X_v$ 的常数倍使两列正交，零阶旋度又给 $\tau=m+2\Phi_{\xi\xi}\kappa^2+\Phi_{vv}/(8\kappa^2)$ 为常数。这一步容许 $\Phi_{vv}=0$。闭轴只能为圆，证明了严格性。[物理坐标中的零阶旋度](ORTHOGONAL_AXIS.md)


### 非退化磁轴的同一判定

**定理。** 若轴上螺旋磁通 Hessian 定号非退化，$(M'-C)/S_d$ 也有极限，且对任何非圆闭轴严格为正。事实上，仅第一项 $2\operatorname{Var}_H(A_n)$ 的归一化积分就有严格正的极限。此时 $S_d$ 趋于有限正数。结合秩一情形和零 Hessian 的圆轴定理，本文的平衡问题范围内的任何真正三维平衡都必须在充分靠轴的每一张正则磁面上严格高于通量下界。[四次首项](QUARTIC_RIGIDITY.md) · [更高阶及平坦磁通](DEGENERATE_AXIS.md)

在商盘取 Morse 坐标 $d=x_1^2+x_2^2$。在轴法平面记 $C_s v=v_1\nabla x_1+v_2\nabla x_2$，$Q_s=C_s^\mathsf T C_s$。$Q_s$ 正定，行列式沿轴恒定。事实上，$H$ 保持两个商盘坐标和体积，轴上 $|H|$ 恒定，故 $|\nabla x_1\times\nabla x_2|$ 沿轴恒定。对 $v=(\cos\theta,\sin\theta)$ 置 $e_s(v)=C_sv/|C_sv|$。余面积积分在 $\sqrt d\,v$ 上正比于光滑商盘密度乘 $ds\,d\theta$，极限为轴上弧长和方向角的均匀平均。$n$ 趋于 $\sigma e_s(v)$，$q/(2\sqrt d)$ 趋于 $|C_s v|$，后一量一致正。两项投影的积分因此均有极限。

记 $D_s$ 为 $\operatorname{sym}\nabla T$ 限制到轴法平面的二次型，$L_s=C_s^\mathsf T D_s C_s$。$D_s$ 的迹为零。若第一项的归一化极限为零，则对每个 $v$，函数 $v^\mathsf T L_s v/(v^\mathsf T Q_s v)$ 都不随 $s$ 变化。若某处 $D_{s_0}\ne0$，则 $L_{s_0}$ 不是 $Q_{s_0}$ 的标量倍数，因非零无迹实对称矩阵不可能是标量矩阵。正定二元二次型 $Q_{s_0}(v)$ 在实多项式环不可约，故与 $L_{s_0}(v)$ 互素。清除分母得 $L_s(v)Q_{s_0}(v)=L_{s_0}(v)Q_s(v)$，所以对每个 $s$，$Q_s$ 都与 $Q_{s_0}$ 成比例。二者行列式相同且正定，故 $Q_s=Q_{s_0}$。因 $H$ 保持 $dx_1,dx_2$，对其两两内积求导可知 $\operatorname{sym}\nabla H$ 的法平面块全零。再用 $\operatorname{sym}\nabla H\,T=0$，由前一节的几何论证得闭轴为圆。

另一种情形是 $D_s$ 在整轴恒零。此时 $B/E=T/\sqrt E$ 的欧氏应变在轴上全零。其法平面块为 $D_s/\sqrt {E_0}$，混合项由轴上力平衡 $\nabla E=2E_0\nabla_TT$ 相消，切向项因 $TE=0$ 消失。已证的轴形状定理于是同样迫使闭轴为圆。以上两种情形穷尽第一项极限为零的可能性。[应变恒零的闭轴定理](CHARACTERISTIC_AXIS.md)


## 有限角谱的严格分类

在一张无理面上取 $2\pi$ 周期角 $(s,t)$，使 $H=\partial_t$、$B=D=v\partial_s+w\partial_t$，其中 $v\ne0$、$w/v$ 无理。这种磁场真实时间的坐标可由对易且张成切平面的 $H,B$ 的流及其周期格取得，以 $H$ 的本原周期为一条格基。记嵌入 $F(s,t)\in\mathbb R^3,\ Y=DF,\ Z=F_t$。条件为
$$
Y\cdot Y=E(s)>0,\qquad Y\cdot Z=C
$$
且 $C$ 在整面为常数。假设 $F=\sum_{n=-m}^m F_n(s)e^{int}$，$F_n$ 关于 $s$ 实解析。浸入性要求 $m\ge1$。则在一次固定的空间刚体变换后
$$
F_x+iF_y=a_0+a(s)e^{it},\qquad F_z=h(s).
$$
允许反转旋转方向。下面的点积均按复双线性延拓。

置 $D_n=v\partial_s+inw$。最高的 $2m$ 次系数给出 $Y_m^2=Y_m\cdot F_m=0$，从而 $D_{2m}(F_m^2)=0$。每个非零整数 $n$ 的 $D_n$ 的周期核为零，故 $F_m^2=0$。在复三维中两个相互正交的零向量若均非零就共线。因此 $F_m'$ 与 $F_m$ 共线，解析延拓给出 $F_m=a(s)u$，其中 $u$ 是固定复零向量。作固定正交变换，使 $f=F_x+iF_y$ 的 $m$ 次系数为非恒零的 $a$，而 $h=F_z$ 的 $m$ 次系数为零。

若 $h$ 有正频率，记其最高阶为 $0<d<m$。令
$$
q=Df,\quad p=f_t,\quad k=p/q,\quad l=Dq/q,\quad G=Z\cdot Z .
$$
在复变量 $z=e^{it}$ 上把商视为有理函数。因 $DY\cdot Z=D(Y\cdot Z)-Y\cdot\partial_tY=0$，设 $V=Z-kY,\ W=DY-lY$ 得
$$
W_3V_3=-k\,DE/2-lC+lkE,\qquad V_3^2=G-2kC+k^2 E .
$$
这里 $V,W$ 的第一分量加 $i$ 倍第二分量均为零。对 $q_m=D_m a\ne0$ 的 $s$，在 $z\to\infty$ 时 $k,l$ 有界。写 $b_d=D_d h_d$，$W_3$ 的 $z^d$ 系数为 $q_m D_{d-m}(b_d/q_m)$。它不能恒零，否则在非零开段上 $b_d$ 为 $q_m\exp[-i(d-m)ws/v]$ 的常数倍，由解析性延至整周，周期性和无理性迫使 $b_d=0$，从而 $h_d=0$。故在稠密开集上 $V_3=O(z^{-d})$。第二个恒等式说明 Laurent 多项式 $G$ 在无穷处有界。它于单位圆实值，遂得 $G=G(s)$，由连续性延至所有 $s$。

令 $p_m=im a$。取极限并清去分母，得到 $Gq_m^2-2C p_m q_m+E p_m^2=0$。在 $|a|$ 的正最大值点，$\lambda=q_m/p_m$ 实，因为 $a'/a$ 的实部为零。但 $G\lambda^2-2C\lambda+E=|Y-\lambda Z|^2>0$，严格性来自浸入且 $v\ne0$。这排除了 $d>0$。

现在 $h=h(s)$。$|Df|^2=E-v^2(h')^2$ 与 $t$ 无关，而单位圆上模长恒定的非零 Laurent 多项式只能是单项式：最高与最低指数之差的模方系数是两个非零端点系数的乘积。故在 $q_m\ne0$ 的稠密开集及其闭包上，$Df$ 只含 $m$ 次。解其余各阶的周期方程，得 $f=a_0+a(s)e^{imt}$，$a_0$ 为常数。若 $m>1$，角 $t$ 与 $t+2\pi/m$ 对应同一物理点。嵌入性强制 $m=1$，其生成元就是绕一条固定直线的旋转。

## 无限角谱的解析单面与径向力平衡

单面的两个度量等式允许真正三维的解析嵌入。先取圆截面旋转环面 $R=A+\cos x,\ Z=\sin x,\ 2\le A\le3$，其测地 Hamiltonian 为 $(p_x^2+p_y^2/R^2)/2$。在 $p_x>0$ 的旋转支，令 $L=p_y,\ I=\langle\sqrt{2\mathcal H-L^2/R^2}\rangle_x$。在 $(I,L)=(1,0)$ 附近有 $\mathcal H=I^2/2+\tfrac12 L^2\langle R^{-2}\rangle+O(L^4)$，作用量 Hessian 一致非退化。取小的正二次无理数 $\delta$ 并固定频率 $(1,\delta)$，对应 $L/I=\delta/\langle R^{-2}\rangle+O(\delta^3)$，其中 $\langle R^{-2}\rangle=A/(A^2-1)^{3/2}$。在 $A=2,3$ 的两个比值之间固定一个正有理数。

将第一个笛卡尔坐标乘 $1+\epsilon$，其中 $\epsilon>0$ 充分小。对拉伸后环面的解析测地 Hamiltonian 应用固定 Diophantine 频率 KAM 定理，在紧参数区间上一致得到依赖 $A$ 连续的不变 Lagrange 环面。由于是 $C^1$ 小扰动，向底面的投影仍是微分同胚。在线性化角中，典范一形式的拉回 $\alpha$ 闭，且 $\alpha(1,\delta)=2\mathcal H$ 为常数，故它沿无理流不变，是常系数形式。两个周期的比值连续接近 $L/I$，故可选 $A=A_\epsilon$ 使其等于预选的有理数。经整系数幺模换角，$\alpha=k_0\,d\sigma$，流速记为 $(v,w)$，$w/v$ 仍无理。[固定频率 KAM 定理及证明](https://arxiv.org/abs/0908.2234)

记此底面嵌入为 $F_0(\sigma,\tau)$，取 $g(s)=s+\eta\sin s,\ 0<\eta<1$，令
$$
 F(s,t)=F_0\big(g(s),t+(w/v)(g(s)-s)\big).
$$
此时 $Y=DF$ 等于原测地速度的 $g'$ 倍，$F_t=\partial_\tau F_0$，从而 $C=0,\ E=2\mathcal H(g')^2$ 非恒定。其有界内域的均匀体积协方差有三个不同的特征值 $(1+\epsilon)^2(A^2/2+3/8),\ A^2/2+3/8,\ 1/4$，不可能有连续欧氏旋转。由有限角谱定理，这个解析参数化具有无限 $t$ 谱。

对体积解，径向平衡还施加一个可检验的条件。以压强 $P$ 为径向坐标，在邻壳将 $B,H$ 同时拉直，写 $\mathcal J=F_P\cdot(F_s\times F_t)$，取 $n=(F_s\times F_t)/|F_s\times F_t|$。$\mathcal J$ 在每张磁面上恒定，因为两个生成元均无散。$\beta_P=B\cdot F_P$ 沿 $H$ 不变。即使 $C$ 只在一张面上为零，那里也有 $B\perp H$，从而场强的面内梯度平行于 $B$。在该面以单位磁方向 $b=B/\sqrt E$ 取带符号法曲率 $\kappa_n$，将 $(B\cdot\nabla)B=\nabla(P+E/2)$ 与 $F_P$ 点乘得
$$
\frac{E\kappa_n}{|F_s\times F_t|}
=\frac{1+E_P/2-(BE/2E)\beta_P}{\mathcal J}.
$$
右侧沿 $H$ 恒定，而 $|F_s\times F_t|=\sqrt E\,|H|/|v|$。必要条件是 $H(\kappa_n/|H|)=0$。这里已用到了力平衡的第一个径向导数。

上面所构造的 KAM 单面在所有充分小的非零拉伸下均违反这个条件。若存在趋零且可径向延拓的 $\epsilon$，取子列 $A_\epsilon\to A_*$。KAM 的参数连续性给出参考角中嵌入、磁方向和 $H$ 的 $C^2$ 收敛；所选有理周期比固定，所以比较的是同一个本原方向。极限旋转环面上，令 $V=\sqrt{2\mathcal H},\ d=L/V\ne0$，$K$ 为几何环向旋转，$B_0$ 为重参数化前的测地速度。$K$ 与 $B_0$ 对易且张成切面，故与这两者同属直线化角中常向量场的 $H$ 是它们的常系数组合，且因正交性而为 $K-(L/V^2)B_0$ 的非零常数倍。它有非零的子午分量。此前的 $g$ 换标只重标磁速度，保持单位方向和同一条 $H$ 圆。

在参考环面上，外法向的两个主曲率为 $-1$ 和 $-\cos x/R$，而单位测地速度的环向分量为 $d/R$。故 $\kappa_n=-1+A_*d^2/R^3$，$|H|$ 正比于 $\sqrt{R^2-d^2}$。两者之比在 $A_*-1\le R\le A_*+1$ 上非常数。若平方后等于常数，则多项式 $(R^3-A_*d^2)^2$ 必须正比于 $R^6(R^2-d^2)$，比较最高项即矛盾。每条 $H$ 圆都扫过整个半径区间。这与可延拓子列的极限也须满足 $H(\kappa_n/|H|)=0$ 矛盾。因此这个无限谱构造在第一径向阶就已被力平衡排除。这项计算针对给定的无限谱构造。

## 非正交情形的第一径向阶判据

在 $C\ne0$ 的单面也可以消去未知的径向位移。置 $A=|F_s\times F_t|,\ G=H\cdot H,\ \Delta=EG-C^2=v^2 A^2,\ K=\mathrm{II}(B,B)/A,\ T=\mathrm{II}(B,H)/A,\ m=DE$，第二基本形式的法向与前节相同。波浪号表示减去对 $t$ 的平均。给定单面数据能满足径向力平衡以及两个面内度量等式的第一次径向微分，当且仅当存在常数 $J\ne0,\ C'$ 和一个 $t$ 平均为零的光滑周期函数 $U$ 使
$$
mU=\widetilde K,\qquad
2J\left[DU+\widetilde{\frac{GK-CT}{\Delta}}\right]
= C(C'+C/E)\,\widetilde{(1/\Delta)} .
$$
这一层允许选取剖面的一阶导数。条件覆盖 $m=0$ 的极值、平台以及平坦极值。例如，在每个镜点圆上都必须有 $\widetilde K=0$。

为验证充要性，设 $F_P=\alpha B+\lambda H+(J/A)n,\ L=B\cdot F_P=E\alpha+C\lambda,\ e=E_P,\ a=v'/v,\ d=w'-aw$，撇号是压强导数。由 $dB^\flat(B,F_P)=1$、$(DB)\cdot F_P=1+e/2$ 及 $\partial_P(B\cdot H)=C'$，分别得到
$$
DL=1+e-aE-dC,\qquad m\alpha=2+e-2JK,\qquad
C D\alpha+G D\lambda=C'-aC-dG+2JT .
$$
末式用到 $DH=\partial_tB$、$\partial_tL=0$ 和 $2F_P\cdot DH=\lambda DG+2JT$。消掉 $\lambda$ 得 $D\alpha=R-a$，其中 $R=[G(2JK-1)-CC'-2JCT]/\Delta$。因为 $e,L$ 与 $t$ 无关，取 $\widetilde\alpha=-2JU$ 即得到上面的判据，化简用到 $G/\Delta=1/E+C^2/(E\Delta)$。

反向令 $a$ 为 $R$ 的双角平均，周期积分 $v\partial_s\bar\alpha=\bar R-a$；取 $\alpha=\bar\alpha-2JU,\ e=m\bar\alpha+2J\bar K-2$。再取 $d=(1+\langle e\rangle-a\langle E\rangle)/C$，周期积分第一式得到 $L(s)$。现在 $\lambda=(L-E\alpha)/C,\ v'=av,\ w'=d+aw$ 给出所需一阶数据。能否同时满足连续多个径向阶或真正得到一个开壳，须另行求解。
