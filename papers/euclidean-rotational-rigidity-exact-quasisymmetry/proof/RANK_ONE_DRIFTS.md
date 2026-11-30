# 秩一螺旋磁通下的非常曲率闭磁轴

在下述逐阶必要条件的基础上，对非圆轴必需的复增长分支作第二次缩放，得到整个共同核秩一分支的圆轴和全域旋转定理。[共同核闭轴刚性证明](COMMON_KERNEL_RIGIDITY.md)

固定剖面后，剩余共同核分支中曲率、曲率的弧长变化率与挠率必有代数关系，任何非圆真实闭轴的六个相状态都代数于曲率、挠率，代数闭包恰为曲面。在普通点给定构形，扭转量至多有八个候选。[从原旋度到曲面定理](COMMON_KERNEL_PHASE.md)

对剩余共同核分支，给定曲率与挠率的关系后，四阶形状导数把一般位置的有符号弧长速度限制在至多 28 个值。反向只给曲率及其前五阶弧长导数，也能把普通点的挠率限制在至多 24 个值。每条尚可考虑的非圆闭轴上，曲率分别与挠率、曲率的一阶弧长导数、横向剪切代数独立。弧长曲率也不能代数于任意有限维阿贝尔簇的平移函数，包括某些与自身导数代数独立的周期曲率。[弧长恢复](COMMON_KERNEL_SHAPE.md) · [代数关系与阿贝尔相位的排除](COMMON_KERNEL_ALGEBRAIC.md)

设轴上螺旋磁通的横向 Hessian 秩为一，其核与纵向速度 $c$ 的轴上微分的核一致。取单位体积的作用坐标 $(s,u,v)$，$s$ 在轴上是弧长，$c=1+2u+Au^2+2d_0uv+fv^2+c_3+O_4$，$\Phi=-eu^2/2+\lambda v^4+O_5$，$e\ne0$。磁通的极值给 $-e\lambda\ge0$。在 $f=0$ 的分支，任何非常曲率闭轴都必须满足 $\lambda=[v^3]c_3=[uv^2]c_3=[u^2v]c_3=0$，曲率和挠率属于下文式 (5) 给出的椭圆函数族。其中存在通过三阶方程并同时闭合位置、标架的嵌入轴，随后可在等场强柱面上排除该族的光滑平衡。对 $f\ne0$，下文证明任何非圆闭轴的曲率在每个开弧上都必须变化。[作用坐标](CHARACTERISTIC_AXIS.md) · [椭圆函数族的光滑排除](ELLIPTIC_AXIS.md)

## 从欧氏平衡得到两个轴上漂移

记 $r=1/\kappa$，$\kappa,\tau$ 为曲率和挠率，$T,n,b_F$ 为 Frenet 标架。轴上横基为 $X=rn+\sigma b_F/r,\ Y=b_F/r$。令 $C$ 为轴上圆盘旋度，$k=B\cdot F_s$，$P$ 为无量纲压强。二阶横向方程给出
$$
 r^2K'+2e(f\sigma-d_0)=0,\qquad
 \sigma'=(C-2\tau)r^2-e,\qquad K=4(\kappa'/\kappa)^2+\kappa^2+(C-2\tau)^2 .
$$
因此 $f=0$ 时，积分 $K'=2ed_0/r^2$ 得 $d_0=0$，$H=K/4$ 为常数。置
$$
 m=C/2,\quad z=\kappa^2/4,\quad p=\kappa'/\kappa,\quad t=\tau-m,\quad
 w=-\sigma,\quad d=H-z=p^2+t^2,\quad J=tp'-pt'-(2H-z)t .
$$
撇号对轴量表示弧长微分，对多项式 $Q$ 表示自变量微分。恒有 $z'=2pz,\ w'=e+t/(2z)$。由 $H'=0$ 与 $J$ 的定义，在 $d>0$ 处还得 $t'=-p(2Ht+J)/d,\ p'=-z+t(2Ht+J)/d$。当 $z$ 恒定时，$p=0,t^2=H-z$，曲率、挠率都恒定，闭轴必为圆。

记 $q_j=[u^{4-j}v^j](eu c_3/2+\lambda v^4)$，$Q(w)=\sum_{j=0}^4q_j w^j$，$\xi=2k'(0)-2C$。两条三阶平衡方程化为
$$
 J''=zQ''(w)+\frac{3\lambda}{4z},\qquad
 D'-\frac t z J'=6zQ'(w)+\frac{Q'''(w)}{16z},                                      \tag{1}
$$
$$
 D=\frac{J^2}{2zd}+\left(\frac t d-\frac m z\right)J+
 (4m-\xi)t+\frac{H(m^2-H)}z+\frac72H-\frac32m^2 .                                   \tag{2}
$$
式 (1) 在 $d=0$ 处亦成立。此处用光滑的原表达式，置
$$
 E=-t'-2p\tau,\quad h_1=p'+p^2-\tau^2,\quad
 g=1+\frac{-p'+p^2+3\tau^2-4m\tau}{4z},
$$
则 $D=2p[p+g'-tE/(2z)]+2t[C-\xi/2+(E/(4z))'-th_1/(2z)]+2zg$。

为验证这两式，直接在 $B=cF_s+\Phi_vF_u-\Phi_uF_v$ 中取 $\beta=B^\flat$，规约目标为 $\beta_u^*=0,\ \beta_v^*=\int_0^u(ck'+P')(x,v)\,dx$。从 $F=\gamma+uX+vY$ 起步，对 $j=2,3$ 依次补入
$$
 T[u(\beta_u^*-\beta_u)+v(\beta_v^*-\beta_v)]_j/j,\qquad
 X[\beta_s-k]_j/2,\qquad
 -Y\int_0^v[\det DF-1]_{j-1}(u,a)\,da .
$$
方括号取指定齐次部分，每一步都按更新后的 $F$ 计算。尚可加 $Y\ell_j(s)u^j$，使当阶旋度余量增添 $j\kappa^2\ell_j' u^{j-1}$。用二阶纯 $u$ 项解 $\ell_2'$。以 $R$ 记 $\partial_u B\cdot F_v-\partial_v B\cdot F_u-ck'-P'$ 的二次项，则 $[v^2]R$ 恰为第一条 (1) 的左右差乘四，$[uv]R-2\sigma[v^2]R$ 恰为第二条的左右差乘四。程序在有理多项式环取 $H=p^2+t^2+z,\ p'=-z+tL,\ t'=-pL$，$L$ 及其各阶导数为不定元，以唯一关系 $r(1/r)=1$ 约化。它同时核验 $2zd$ 乘后的式 (2)，且保留了纯 $u$ 轮廓和 $\ell_2$ 的任意常数。[从空间场出发的系数恒等式](../reproduction/proofs/rankone_drift_certificate.py)

## 非常数横向剖面的消元

设 $z$ 非恒定。取 $z'\ne0$ 的弧，有 $p\ne0,d>0$，上述方程和 $J''$ 构成正则解析常微分方程。以下只需这段实解的复解析函数芽。置
$$
 y=1/(4z),\quad F=y',\quad V=w'-e=2yt,\quad P_0(y)=4Hy^2-y .
$$
于是 $F^2+V^2=P_0$。在沿轨道以 $y$ 为坐标时，$4y^2J=P_0\,dV/dy-P_{0,y}V$。令 $\delta=d/ds$，则 (1) 为
$$
 \delta^2J=S=\frac{Q''}{4y}+3\lambda y,\qquad
 \delta D-2V\delta J=T_0=\frac{3Q'}{2y}+\frac y4 Q''' .                              \tag{3}
$$
先设 $k=\deg Q\in\{3,4\}$。以下证明 $y,w$ 代数相关。

反设 $y,w$ 独立。若 $\mathcal F=\mathbb C(z,t,p,w,J,\delta J)$ 的超越次数至少为三，则 $z,t,w$ 独立。否则 $t,p$ 在 $\mathbb C(y,w)$ 上代数，利用 $\delta y,\delta w$ 的已知值对代数函数 $t$ 求导，由 $\delta t$ 解出 $J$，再求导也得到代数函数。置 $A=D_J-2V,\ N=T_0-D_z z'-D_t t'$。记 $\ell=k-1$，则
$$
 A=a_1J+a_0,\qquad N=a_1pJ^2+n_1J+n_0+\sum_{j=1}^{\ell}b_jw^j,\qquad
 a_1=\frac1{zd},\quad b_\ell=6kq_kz.
$$
全部 $b_j$ 只依赖 $z$，其余系数属于 $\mathbb C(z,t,p)$。以点表示暂时固定 $J$ 的弧长导数。若 $A$ 非恒零，则 $\delta J=N/A$，第一漂移给出
$$
 (\dot N A-N\dot A)A+(N_J A-NA_J)N-SA^3=0.                                         \tag{4}
$$
给 $J,w$ 分别赋权 $2\ell,5$，最高权 $10\ell$ 只含 $J^5,w^{2\ell}$ 两项，系数分别为 $a_1^3t/d,-a_1 b_\ell^2$。前者来自 $\dot p$ 中的 $tJ/d$。因此 $J$ 在 $\mathbb C(z,t,w)$ 上代数。若 $A$ 恒零，直接有 $J=-a_0/a_1$。[两种次数的符号消元](../reproduction/proofs/quartic_certificate.py)

在 $w=\infty$ 展开，以 $\overline{\mathbb C(z,t)}$ 为系数域。若 $J$ 有界，则 $z',t',w'$ 都有界，弧长导数保持有界级数，与 $S$ 的最高 $w^{\ell-1}$ 项冲突。若 $J\sim A_* w^\beta,\ \beta>0$，则 (4) 给 $\beta=2\ell/5,\ A_*^5=d(b_\ell/a_1)^2/t$，故固定 $z$ 时 $\partial_t A_*=-A_*/(5t)$。导数 $t'\sim-pA_* w^\beta/d$ 在 $\delta J$ 中产生非零的 $w^{2\beta}$ 项，而 $N/A$ 的最高次数至多 $\max(\beta,\ell-\beta)<2\beta$。这排除了超越次数至少为三的情形。

现在 $\mathcal F$ 在 $\mathbb C(y,w)$ 上代数，仍暂设 $y,w$ 独立。在 $y=0$ 取以 $\overline{\mathbb C(w)}$ 为系数域的 Puiseux 分支。若 $\operatorname{ord}_y((e+V)/F)>-1$，取一般超越初值 $W$，形式解 $dw/dy=(e+V)/F,\ w(0)=W$。取 $y=x^n$ 清除所有分数指数，将各系数在 $W$ 处展开，$dw/dx$ 的右端只有非负 $x$ 次幂，逐次比较系数就给出解。代入后 $\delta=F\,d/dy$，下面的单变量零点论证强制 $Q''(W)=0$，矛盾。

若这个阶数至多为 $-1$，由 $F^2+V^2=P_0$，必有 $F\sim a(w)y^\beta,\ \beta\ge1,\ V\sim\epsilon\sqrt y,\ \epsilon^2=-1$。取 $V_*=\sqrt{P_0}$ 与 $V$ 同首项，$J_*=-P_{0,y}V_*/(8y^2)$，用 $V_*,J_*$ 代入 (2) 得 $D_*$。此时 $\delta=F\partial_y+(e+V)\partial_w$ 保持各级数的阶下界。由
$$
 4y^2 VJ=(F^2-P_0/2)P_{0,y}-P_0\,\delta F
$$
得 $J-J_*=O(y^{\beta-3/2})$、$D-D_*=O(y^{\beta-1})$。因 $J_*\sim\epsilon/(8y^{3/2}),\ D_*\sim3/(8y)$，可得 $\delta D-2V\delta J\sim-3a(w)y^{\beta-2}/4$。与 $T_0$ 的 $3Q'/(2y)$ 比较，$\beta=1,\ a=-2Q'$。这时 $\delta J\sim-3\epsilon a y^{-3/2}/16$。在 $\delta^2J$ 中消去 $y^{-3/2}$ 的必要条件是 $e\partial_w a=3a^2/2$，与 $a=-2Q'$ 的多项式次数矛盾。这就证明了 $y,w$ 的代数相关性。

## 代数曲线上的零点与实闭轴的平均值

从 $w=w(y)$ 及 $(1+w_y^2)F^2-2ew_yF+e^2-P_0=0$ 可知 $F,V$ 也在有限代数覆盖上。即便 $1+w_y^2=0$，一次项仍非零。非恒定 $y$ 在光滑紧化上必有零点。以下逐项分析也适用于上面的形式单变量解。以 $V\sim a y^\alpha,\ F\sim b y^\beta$ 记零点处首项。

* $\alpha<1/2$ 时 $\beta=\alpha$，$(e+V)/F$ 可积，$w$ 有限。由 $4y^2J=P_0V_y-P_{0,y}V$ 得 $J\sim(1-\alpha)a y^{\alpha-2}/4$。施加两次 $F\,d/dy$ 后，首系数再乘 $b^2(\alpha-2)(2\alpha-3)$，其阶为 $3\alpha-4<-1$，而 $S=O(y^{-1})$。
* $\alpha=1/2$ 时 $\beta\ge1/2$，$J\sim a y^{-3/2}/8$。若 $\beta<1$，$w$ 有限，$\delta^2J$ 的阶 $2\beta-7/2<-1$ 且系数非零。若 $\beta=1$，$w_y\sim e/(by)$ 有非零留数，不能为 Puiseux 函数的导数。若 $\beta>1$，$a^2=-1,\ w\sim e y^{1-\beta}/[b(1-\beta)]$，由 (2) 得 $D\sim3/(8y)$。后一漂移左端为 $-3b y^{\beta-2}/4$ 的等价量，右端的阶却为 $(k-1)(1-\beta)-1$。
* $\alpha>1/2$ 或 $V$ 恒零时，$F\sim\epsilon\sqrt y,\ \epsilon^2=-1$。换用局部参数 $\eta=\int dy/F$，有 $y\sim-\eta^2/4,\ w=w_0+e\eta+o(\eta)$。$S=O(\eta^{-2})$ 迫使 $J$ 有界。任一 Puiseux 级数的二次导数在 $\eta^{-2},\eta^{-1}$ 两次幂上系数均为零。先比较 $\eta^{-2}$ 得 $Q''(w_0)=0$，再比较 $\eta^{-1}$ 得 $eQ'''(w_0)=0$。

若 $k=3$，$Q'''$ 非零常数，矛盾。若 $k=4$，唯一可行的 $w_0=-q_3/(4\lambda)$ 为实数，且 $Q''(w)=12\lambda(w-w_0)^2$。在整条真实轴上积分 (3) 的第一条，得到 $0=3\lambda\oint[y+(w-w_0)^2/y]\,ds$，与 $y>0$ 矛盾。于是 $\deg Q\le2$。由 (1) 的周期性先得 $q_2=0,\ J'=0$，再得 $q_1=0$ 和 $D'=0$。全程的周期积分可穿过 $d=0$，因为 $J,D$ 在这些点有光滑原表达式。

## 留下的椭圆函数族与真正闭合的磁轴

对本节得到的非圆闭轴，更高阶方程强制磁通沿退化方向的临界值全阶平坦。仅具有限首阶或实解析磁通的孤立轴已由此排除。[任意阶的消元与四阶闭合](ELLIPTIC_AXIS.md)

当 $Q$ 为常数时，$J,D$ 恒定。由 $z'=2pz,\ t'=-p(2Ht+J)/d$ 得 $(zt+J/2)/(H-z)$ 在 $d>0$ 的每段弧上恒定。因而存在 $\alpha,b$ 使 $t=b+\alpha/z,\ 2Hb+J=-2\alpha,\ p'=-z+2\alpha t/z$。若 $d=0$ 则 $J=0,\ z=H,\ p=t=0$，从任一邻接弧有 $p'\to-H$，零点孤立。由端点 $t''=2\alpha$ 可知两侧的 $\alpha$ 相同，继而 $b$ 也相同。若有零点聚集，连续性会同时要求 $p'=0$ 及 $p'=-H$。因此同一组常数适用于整个周期。[过零点的接续](DEGENERATE_AXIS.md)

以 $\bar z$ 表示一周期弧长平均，$g_0=m+b$。由 $p',w'$ 的周期积分，$\alpha\ne0,\ e=-\bar z/(4\alpha)$。变曲率条件现在为
$$
 (z')^2=4[-z^3+(H-b^2)z^2-2\alpha b z-\alpha^2],\qquad
 \kappa=2\sqrt z,\qquad \tau=g_0+\alpha/z.                                            \tag{5}
$$
将 $t$ 代入 (2) 得 $D=\mathrm{const}+[(4m-\xi)\alpha+H(m^2-H)-(m+b)J]/z$，故方括号须为零。Frenet 方程还给出一个固定空间向量
$$
 \mathcal U=(2z+b^2-H-g_0^2)T+\kappa'n+\kappa(\tau-2g_0)b_F.
$$
沿闭曲线必有 $\oint\mathcal U\cdot T\,ds=0$，即要求 $g_0^2=2\bar z-H+b^2$。

为检验这些必要条件能否同时成立，取 $\alpha>0,\ b=1/(2\alpha)-\alpha$，初值 $z=1+\varepsilon,\ p=0$。势能 $z+(b+\alpha/z)^2$ 在 $1$ 有非退化极小值，故小非零 $\varepsilon$ 给出正的非常值周期解。在 $\varepsilon=0$ 的极限周期为 $\pi/\sqrt{1+\alpha^2}$。周期和均值光滑依赖参数，可在势阱用使势能等于其最小值加完全平方的局部坐标验证。取 $g_0=-\sqrt{2\bar z-H+b^2}$ 及上述 $e$，则 $w$ 可周期选取。$\varepsilon=0$ 时 $\kappa=2,\ \tau=0,\ \mathcal U=4\alpha b_F$，因而附近 $\mathcal U\ne0$。一周期刚体运动保持 $\mathcal U$，其沿 $\mathcal U$ 的平移由上述积分恰为零。极限转角在 $\alpha=\sqrt8$ 附近为 $2\pi/\sqrt{1+\alpha^2}$，其 $\alpha$ 导数非零。由隐函数定理可调 $\alpha$ 令转角恰为 $2\pi/3$。三个周期后位置和标架同时闭合，曲线在 $C^1$ 中趋于单覆盖圆，故保持嵌入。

最后选 $k'(0)$ 使 $D$ 恒定，并取 $q_1=q_2=q_3=\lambda=0$。二、三阶纯 $u$ 槽是 $\ell_2,\ell_3$ 的周期原函数条件。给 $A$ 或 $[u^3]c_3$ 增加一个单位时，各自的 $r^2$ 加权余量逐点分别改变 $-3e,-6e$，故可依次将两条周期平均唯一调零。这两个系数由上述原始旋度计算核验。至此构造通过所列全部横向三阶条件。

式 (5) 也给出更高阶检验所需的一个限制。非恒定实周期解的三次式有两个不同的正单根及一个负单根，因此 $E=\{(z,z')\}$ 的光滑紧化是椭圆曲线。由 $w'=(p'+z-\bar z)/(4\alpha)$，$w$ 在 $\mathbb C(z,z')$ 上超越。否则 $(z-\bar z)\,dz/z'$ 在某个有限扩张上有代数原函数，取归一化域迹就会在 $E$ 上得到亚纯原函数。该微分在无穷远有二阶极点，其余处都全纯，故原函数只能有一个一阶极点，与亏格一矛盾。这个限制可在后续方程中分离剪切 $w$ 的不同次幂。一般 $f\ne0$ 的下三角方向、另一秩一方向及秩二情形均须另行处理。

## 二阶速度含核方向平方项时的局部曲率刚性

取 $f\ne0$。常数横向剪切可令 $d_0=0$。设一段开弧上曲率恒定，改变长度和横向单位使 $\kappa=r=1$。记 $t=\tau-m,\ m=C/2,\ w=-\sigma$。上文的二阶方程化为
$$
 4t t'=efw,\qquad w'=e+2t,\qquad
 (tt')^2=I+e^2 f t^2/4+ef t^3/3 .
$$
末式的常数 $I$ 由前两式直接微分验证。设 $t$ 在这段弧上变化，取一小段 $tt'\ne0$。以 $c_{ij}=[u^iv^j]c_3,\ a_0=k_\Phi(0)$ 记剖面。代入未经归一化的三阶旋度 $[v^2]R$，得到
$$
 0=I/t^3+P_3(t)-12c_{03}tt'/f,\qquad
 P_3(t)=D-2e^2f t+(5ef-48\lambda/f)t^2+(8f-64\lambda/(ef))t^3 .                    \tag{6}
$$
其中 $D=-Aef/2+24I/e-192I\lambda/(e^2f^2)-a_0e^2f/4-c_{12}e-2e^2fm+3ef^2/2+efm^2+35ef/6-12\lambda$。计算中先对实际磁场的一形式和体积做二、三阶递推，在二阶纯 $u$ 槽解出自由位移的弧长导数。三阶 $v^2$ 槽与该位移的积分常数无关。最后代入 $w=4tt'/(ef),\ t''=-I/t^3+ef/6,\ t'''=3It'/t^4$，并按 $(t')^2=I/t^2+e^2f/4+eft/3$ 取余，即得 (6)。复算保留任意 $A,a_0,c_3,\lambda$ 及压强剖面。[原始场和三阶多项式恒等式](../reproduction/proofs/rankone_drift_certificate.py)

将 (6) 乘 $t^3$ 后平方，得实多项式恒等式
$$
 [I+t^3P_3(t)]^2=(12c_{03}/f)^2t^6[I+e^2ft^2/4+eft^3/3].
$$
$t$ 在实开区间取值，故可在多项式中置 $t=0$，得 $I=0$。消去 $t^6$ 后，若 $c_{03}\ne0$，右端是三次多项式，左端是平方，次数不相容。若 $c_{03}=0$，则 $P_3$ 恒零，其一次项 $-2e^2f$ 给出矛盾。因而常曲率弧上的 $t$ 恒定，迫使 $w=0,\ t=-e/2$。

这段弧有常挠率，且轴上欧氏应变处处非零，因为 $C-2\tau=-2t=e\ne0$。任一端点仍有非零应变，[七维解析轴方程](SPATIAL_AXIS.md)在该端点附近给出解析的曲率、挠率。常值弧因此可延过其每个端点，直至覆盖整轴。常曲率常挠率曲线只有挠率为零时能在欧氏空间闭合，故闭轴必须是圆。本结论容许任意光滑压强和电流剖面。其适用范围之外，$f\ne0$ 的非圆候选必须在每段开弧都有变曲率。

## 变曲率的漂移方程与整族横向度量的排除

对任意 $f\ne0$ 的共同核候选仍令 $d_0=0$，写 $\mathcal C=H'-ef\kappa^2 w/2,\ H=p^2+t^2+z,\ z=\kappa^2/4,\ p=\kappa'/\kappa$。二阶方程是 $\mathcal C=0,\ w'=e+2t/\kappa^2$。定义
$$
 \begin{split}
 J&=t p'-p t'-(2H-z)t,\qquad
 L=J'+3ef(w\kappa^2t-p)/2-3c_{03}H/(2f),\\
 \lambda_*&=\lambda-ef^2/8,\qquad
 A_*=ec_{12}/4-ef(25/16-em/2-ea_0/16-A/8).
 \end{split}
$$
对任意曲率、挠率和允许的剖面，三阶 $v^2$ 槽给出
$$
 L'=3\lambda_*(\kappa^{-2}+\kappa^2 w^2)
       +A_*\kappa^2+e^2 f\kappa^2 t/2+ef(H-m^2)/4.                                   \tag{7}
$$
此处全部常数可变，磁通极值给 $e\lambda_*<0$。为验证式 (7)，对原场按前述径向、纵向、体积方程递推，并将 $r,1/r,p,t$ 及有限个弧长导数当作代数不定元。未施加二阶约束时，二阶 $v$ 槽恰为 $4\mathcal C$。在式 (7) 中把 $L$ 最后一项的导数展开为 $-3ec_{03}\kappa^2w/4$ 后，三阶 $v^2$ 槽的四分之一等于左右差加上 $\kappa^2w\mathcal C''/6+(\kappa^2e/2-2m)\mathcal C'$。所有恒等式只按 $r(1/r)=1$ 约化，不除以 $p,t$ 或它们的导数。[一般弧长射流上的精确复算](../reproduction/proofs/rankone_drift_certificate.py)

**定理。** 设一条闭磁轴属于共同核秩一分支，且在整条轴上商盘旋度方程的三个 Hessian 系数函数线性相关，则磁轴为圆。因此每一条尚可考虑的非圆共同核轴都存在三个弧长点，在那里用同一商盘磁通可解出全部三个二阶导数。

在物理坐标 $x=|B|^2,\ V=B\times\nabla x/k$ 中，三个系数行除以 $\kappa^2$ 是 $(4,-4\eta,\eta^2+1/(4\kappa^4))$，$\eta=-w/2+\mathrm{const}$。这由 $V=2\kappa b_F,\ (X_x)_\perp=n_F/(2\kappa)+\kappa\eta b_F$ 得出。故常系数相关只可能是 $w$ 恒定，或存在实常数 $R>0,w_0$ 满足
$$
  (w-w_0)^2+\kappa^{-4}=R^2 .                                                         \tag{8}
$$
$f=0$ 已由等场强柱面上的比较定理解决，以下取 $ef\ne0$。若 $w$ 恒定，由 $H'=ef\kappa^2w/2$ 对全周期积分得 $w=0$。此时 $t=-2ez$，$H$ 为常数，在 $z$ 的最大最小处都等于 $z+4e^2z^2$，故 $z$ 恒定。于是挠率也恒定，闭轴为圆。[商盘旋度方程与 $f=0$ 的证明](ELLIPTIC_AXIS.md)

现取 (8)。用唯一的实参数 $\xi$ 写为 $w=w_0+R\tanh\xi,\ \kappa^{-2}=R\,{\rm sech}\,\xi$。设 $Y=\xi',\ a=e/R,\ \mu=w_0/R$。直接微分得
$$
 p=Y\tanh\xi/2,\quad t=(Y\,{\rm sech}\,\xi-a\cosh\xi)/2,\quad
 4H=(Y-a)^2+U,\qquad
 U=a^2\sinh^2\xi+\cosh\xi/R,\qquad
 4H'=F=2ef(\mu\cosh\xi+\sinh\xi).                                                     \tag{9}
$$
对实闭轴积分得 $\mu=-\oint\sinh\xi\,ds/\oint\cosh\xi\,ds$，所以 $|\mu|<1$。若 $\xi$ 非恒定，令 $b=\exp\xi$，可在一段实开弧同时取 $Y\ne0,a$。否则变动处必有一段 $Y=a$，迫使 $F=aU_\xi$ 成为 $b$ 的恒等式，而 $U_\xi$ 在无穷远是二次增长，$F$ 至多一次增长。在该开弧上有有理常微分算子
$$
 \partial_s=bY\partial_b+\frac{F-U_\xi Y}{2(Y-a)}\,\partial_Y .
$$
将它代入式 (7) 后所得的有理方程不是恒等式。事实上 $J$ 中乘 $Y'$ 的系数是 $t p_Y-p t_Y=-a\sinh\xi/4$。在一般的复 $b$ 固定处，$F-aU_\xi\ne0$ 且 $\sinh\xi\ne0$，因此 $J$ 在 $Y=a$ 有一阶极点。每作用一次 $\partial_s$ 都把这个极点阶数增加二，故 $J''$ 有五阶极点。$L'$ 中其余项至多一阶极点，右端正则。清分母后，真实解芽给出 $Y$ 在 $\mathbb C(b)$ 上的代数关系。

在这个解芽生成的代数函数域的光滑紧化上选 $b=\infty$ 的任意点。式 (9) 给出亚纯微分恒等式 $d(4H)=F\,db/(bY)$，并有 $F\sim f_1b,\ f_1=ef(\mu+1)\ne0$ 和 $U_\xi\sim a^2 b^2/2$。设 $Y\sim c b^\nu,\ c\ne0$。代入 $2(Y-a)bY\,dY/db=F-U_\xi Y$ 比较 Puiseux 首阶。若 $\nu>0$，必有 $\nu=1,\ c^2=-a^2/4$。此时 $F\,db/(bY)\sim(f_1/c)\,db/b$，在所选点的留数非零，而亚纯函数的全微分留数为零。$\nu=0$ 时右侧有不相消的二次项，左侧有界。若 $\nu<0$，右侧的一次项须相消，只剩 $\nu=-1,\ c=2f_1/a^2$。

在最后这一支，沿曲线的 $\partial_s=bY\,d/db$ 对任一增长的 Puiseux 首项至少降一次幂。此时 $p=O(b^{-1}),\ t\sim-ab/4,\ \kappa^2\sim b/(2R),\ H\sim a^2b^2/16$，且 $w$ 有界，故 $J=O(b^3),\ L'=O(b)$。式 (7) 的右端却有唯一合并后的二次首项 $-3e^3 f b^2/(64 R^2)$，非零。这排除所选点的全部分支。故 (8) 只允许 $\xi$ 恒定的闭轴，回到圆轴情形。此结论没有假设原始光滑场或横向级数实解析，所需的复代数关系来自一段正则弧上实际满足的三个有限阶方程。[几何换元和极点首项的直接复算](../reproduction/proofs/rankone_drift_certificate.py)

## 其余共同核轴上的五个状态量

以下保留原径向递推的坐标和任意剖面。设 $R_2,R_3$ 分别为二、三阶的圆盘旋度余量，$R_2$ 在加自由位移前计算，$R_3$ 在加入 $F_v\ell_2 u^2$ 并以二阶方程代入 $\ell_2'=\Psi=-r^2[u]R_2/2$ 后计算。定义
$$
 G=r^2([uv]R_3+2w[v^2]R_3)-6ef\ell_2+3ec_{21}+(16/3)r^4\mathcal C'' .
$$
这个有限多项式与 $\ell_2,c_{21},p''',t'''$ 无关，并且关于 $(p'',t'')$ 仿射。于是当 $\mathcal C=[v^2]R_3=0$ 时，混合槽恰当且仅当
$$
 G'+6ef\Psi=0,\qquad \ell_2=c_{21}/(2f)-G/(6ef).
$$
这也保证由相容的周期轴恢复的 $\ell_2$ 单值。三阶纯 $u^2$ 槽及后续各阶仍须满足。[混合槽、全部常数和最高导数的复算](../reproduction/proofs/rankone_drift_certificate.py)

在 $d=p^2+t^2>0$ 处，取状态 $(z,p,t,w,J)$。令 $\nu=J'$，$E_1=efzw-pz,\ M_1=J+(2H-z)t$，则
$$
 z'=2pz,\quad p'=(pE_1+tM_1)/d,\quad
 t'=(tE_1-pM_1)/d,\quad w'=e+t/(2z).
$$
将式 (7) 用于 $J''$ 得 $\nu'=S_1(z,p,t,w,J)$，关于 $J$ 至多一次。以 $Y_0$ 记固定 $(J,\nu)$ 时上述四个方向的微分算子，沿解的全微分便是 $\mathcal D=Y_0+\nu\partial_J+S_1\partial_\nu$。

命题是，即使 $G$ 包含来自原嵌入的自由剖面，在这个状态上也精确具有形式
$$
 G=\frac{J+zt-(m+t)d}{z^2d}\nu+G_0(z,p,t,w,J),
 \qquad \deg_J G_0\le2 .
$$
事实上 $tG_{p''}-pG_{t''}=16r^4[J+zt-(m+t)d]$；而 $(p'',t'')$ 的 $\nu$ 系数为 $(t,-p)/d$。给 $(p',t')$ 权一、$(p'',t'')$ 权二，$G$ 的权三部分仅为 $16r^4(p'p''+t't'')$，更高权均为零。固定 $\nu=0$，以 $J$ 展开，$(p',t')$ 的一次系数为 $(t,-p)/d$，$(p'',t'')$ 的二次系数为 $-(p,t)/d^2$。两向量正交，故没有 $J^3$ 项。类似地 $\Psi$ 权至多二，关于 $\nu$ 至多一次。

由此 $\mathcal DG+6ef\Psi=0$ 是关于 $\nu$ 的二次方程，二次系数严格等于 $1/(z^2d)>0$。将首项归一化，记为 $P=\nu^2+b\nu+c$。对 $\mathcal DP$ 按 $P$ 取余得 $U\nu+V$，其中
$$
 U=2S_1+Y_0 b+c_J-bb_J,\qquad V=Y_0 c+bS_1-cb_J .
$$
每一条轴都必须在五状态代数关系 $V^2-bUV+cU^2=0,\ b^2-4c\ge0$ 内运动。在 $U\ne0$ 处其切向速度由 $\nu=-V/U$ 给出，在 $U=0$ 处还须 $V=0$。若 $d=0$，原始无分母的 $\mathcal C,G'+6ef\Psi$ 仍然适用；此时 $w=0,\ (p'+z/2)^2+(t')^2=z^2/4+e^2fz$。故 $p',t'$ 不会同时为零，这种点在闭轴上只有有限个。[共同核的闭轴刚性](COMMON_KERNEL_RIGIDITY.md)利用进一步的必要条件排除此类非圆轨道。

## 共同核闭轴穿过零应变点时的解析性

剩余 $ef\ne0$ 的二阶共同核分支在整个真实闭轴上实解析，包含 $p=t=0$ 的点。若 $f>0$，给定这些点的 $z,p',t'$ 和低阶剖面，轴状态的光滑局部展开至多一种。若 $f<0$，同样的唯一性只可能在下述显式正整数指标失效。由恒曲率与恒挠率的圆轴定理，非圆共同核轴的曲率和挠率在每段开弧上都变化，各自只有有限多个临界点。[恒曲率闭轴](CONSTANT_CURVATURE_AXIS.md) · [恒挠率闭轴](CONSTANT_TORSION_AXIS.md)

在 $d>0$ 的弧上，上一节的 $(z,p,t,w,J,\nu)$ 满足解析常微分方程。取 $d=0$ 的一点为 $s=0$，记 $z_0=z(0)>0$。二阶漂移给出 $w(0)=0$ 及
$$
 p'(0)^2+t'(0)^2=z_0(e^2f-p'(0))>0 .
$$
严格性来自 $e^2 f\ne0$。由 $J=tp'-pt'-(2H-z)t$ 得 $J(0)=0,\ J'(0)=-z_0t'(0)$。置 $p=sP,\ t=sT,\ w=sW,\ J=sj,\ D=P^2+T^2$。这些新量都光滑，且 $D(0)>0$。写
$$
 E=efzW-zP,\qquad B=j+(z+2s^2 D)T,\qquad
 R_p=(PE+TB)/D,\quad R_t=(TE-PB)/D .
$$
在去心弧有 $p'=R_p,\ t'=R_t$。全部方程可写为
$$
 sz'=2s^2zP,\quad sP'=R_p-P,\quad sT'=R_t-T,\quad
 sW'=e+sT/(2z)-W,\quad sj'=\nu-j,\quad s\nu'=s\,S .
$$
$S$ 在这些独立变量上解析。具体地，式 (7) 右端只含 $z,w,t,H$ 和常数。从它减去 $(3ef/2)((4zwt)'-p')$，加上 $3c_{03}H'/(2f)$ 即得 $S$，其中 $z'=2zp,\ w'=e+t/(2z),\ H'=2efzw$，另外两个一阶导数取 $R_p,R_t$。这验证了真解穿过 $d=0$ 时所需的每个分母。上述系统为解析正则奇点系统，其光滑实解在零点实解析。由 Frenet 方程，空间磁轴也按实际弧长实解析。[原始漂移及线性化复算](../reproduction/proofs/rankone_drift_certificate.py) · [正则奇点的光滑解唯一性证明](SPATIAL_AXIS.md#自由挠率下的有限复分歧与实轴接续)

为检验光滑局部解的初值自由度，记 $P_0=p'(0),\ T_0=t'(0),\ D_0=P_0^2+T_0^2,\ b=e^2 f$。中心有 $W_0=e,\ j_0=\nu_0=-z_0T_0$。线性化中 $z,\nu,W,j$ 给出指标 $0,0,-1,-1$。在其余 $(P,T)$ 块，迹和行列式为
$$
 -2z_0 b/D_0,\qquad z_0(z_0+2P_0)/D_0 .
$$
两特征值等于 $-z_0 b/D_0\ \pm\sqrt{1-(z_0 T_0/D_0)^2}$。若 $f>0$，两者实部都小于一。在 $f<0$ 或其他情形，一个正整数 $r$ 是指标当且仅当
$$
 (r^2+2r)b+(2-r^2)P_0+z_0=0.
$$
没有正整数指标时，逐次 Taylor 递推的每个矩阵 $rI-\partial_X(sX')$ 可逆。固定中心值就唯一确定全部系数，所得至多一个解析芽。出现指标仍须满足高阶方程和全轴闭合。

## 平面和常挠率的非圆闭轴均可排除

**定理。** 在剩余的共同核秩一分支，非圆闭磁轴的 Frenet 挠率不能恒定。因此这个分支的非圆平面轴已全部排除。更局部地，任何挠率为常数 $\tau\ne m$ 的开弧上都不可能有变化的曲率。其余磁通 Hessian 分支的变曲率平面轴仍须单独处理。[磁轴的统一形式相容性](AXIS_PROFILE_DETERMINACY.md) · [从物理漂移方程的精确代入](../reproduction/proofs/rankone_drift_certificate.py)

令 $t=\tau-m$ 为常数，记 $h=ef\ne0$。若 $t=0$ 沿整轴成立，$w'=e\ne0$ 与闭轴周期性冲突。以下设 $t\ne0$，在曲率有变化的弧上取 $p\ne0$。令 $v=pp'$，此处 $v$ 是待消去的轴变量。二阶约束给
$$
 H=p^2+t^2+z,\quad w=(v+pz)/(hz),\quad
 z'=2pz,\quad p'=v/p,\quad v'=(2p-z/p)v+ht/2+ehz .                     \tag{8a}
$$
以 $\mathcal D$ 表示此有理向量场。第三阶条件 (7) 中
$$
 J=t(v/p-2H+z),\qquad L=\mathcal D J+6t(v+pz)-3hp/2-3c_{03}H/(2f).
$$
乘 (7) 以 $z$ 并移项，得关于 $v$ 的三次多项式
$$
 F=z\{\mathcal D L-4A_*z-2ehzt-h(H-m^2)/4\}
              -3\lambda_*\{1/4+4(v+pz)^2/h^2\}.
$$
在 $\mathbb C(z,p)$ 上，$[v^3]F=3tz/p^5$，$F(0,p,v)=-3\lambda_*(1/4+4v^2/h^2)$。由磁通极值 $\lambda_*\ne0$。这两个系数对所有自由剖面同时成立。

证明 $F$ 与 $\mathcal D F$ 无公共因子。把 $p$ 视为独立元，考察 $z=0$。两条有限简单根满足 $v=\pm ih/4+O(z)$；第三条根满足 $v=b(p)/z+O(1)$，其中 $b(p)=4\lambda_*p^5/(th^2)$。后式由对 $z^2F(z,p,U/z)$ 取 $z=0$ 的非零简单根得到，已列出全部三根。若某个根属于公共因子，在该根上对 $F(z,p,v(z,p))=0$ 微分必须有
$$
             2pz\,v_z+(v/p)v_p=(2p-z/p)v+ht/2+ehz .
$$
在两支有限根上，取 $z=0$ 得左端零，右端为 $\pm iph/2+ht/2$，对一般 $p$ 非零。在极点支上，左端的 $z^{-2}$ 系数 $b b'/p=80\lambda_*^2p^8/(t^2h^4)$ 非零，右端至多一阶极点。故 $\operatorname{Res}_v(F,\mathcal D F)$ 对任何给定剖面均非恒零。真实解上两个多项式同时为零，清分母便强制 $p$ 在 $\mathbb C(z)$ 上代数。

写 $Y(z)=p^2$。直接由 (8a) 及 $w'=e+t/(2z)$ 得
$$
             2Y Y_{zz}+Y_z^2+Y_z=eh/z+ht/(2z^2).                              \tag{8b}
$$
代数函数 $Y$ 在紧化曲线的 $z=0$ 上方必有 Puiseux 展开。若 $Y\sim c z^\alpha,\ \alpha<0$，左端最低项是 $c^2\alpha(3\alpha-2)z^{2\alpha-2}$，系数非零且比右端二阶极点更强。若 $Y$ 有限且非零，其常数项消去，所有正分数幂项对左端的贡献都高于 $z^{-2}$。若 $Y$ 趋零，亦全都高于 $z^{-2}$。这三种情况均与 $ht\ne0$ 冲突，故不存在变曲率开弧。此前已经排除非圆共同核轴上的常曲率开弧，定理得证。

## 挠率是曲率的代数函数时的排除

**命题。** 在剩余共同核分支的任何变曲率普通弧上，若 $t=\tau-m$ 在 $\mathbb C(z)$ 上代数，则在其不可约代数曲线的 $z=0$ 上方，$t$ 在每一点都必须有极点。这里 $z=\kappa^2/4$。因此一切多项式关系 $\tau=q(\kappa)$ 和在 $\kappa=0$ 正则的有理关系均被排除。该条件也适用于多值函数，只需有一个有限分支便足以产生矛盾。

令 $\theta=t^2,\ E=z\partial_z,\ h=ef$，引入 $v=pp'+pE\theta$。沿弧保留 $p\ne0$。二阶方程和第三阶漂移 (7) 成为
$$
 w=(v+pz)/(hz),\qquad \mathcal D z=2pz,\qquad \mathcal D p=v/p-E\theta,\qquad
 \mathcal D v=(2p-z/p)v+h(t/2+ez)+zE\theta ,
$$
$$
 J=t\,\mathcal D p-2p^2Et-(2H-z)t,\qquad
 L=\mathcal D J+6t(v+pz)-3hp/2-3c_{03}H/(2f).
$$
$F$ 仍由上一节给出的乘 $z$ 的第三阶漂移定义。以 $K=\mathbb C(z,t)$ 为系数域，$F\in K(p)[v]$，其三次系数仍为 $3tz/p^5$。在 $t$ 有限的假定分支上，$E$ 保持正则 Puiseux 环。$F$ 的每个系数在 $z=0$ 处有限，取值组合仍是 $-3\lambda_*(1/4+4v^2/h^2)$。[一般挠率射流上的复算](../reproduction/proofs/rankone_drift_certificate.py)

先把 $p$ 当作独立元。若 $F$ 与 $\mathcal D F$ 有共同因子，则它的一条简单根 $v=v(z,p)$ 在向量场下不变。两条有界根的常数项 $v_0=\pm ih/4$ 均独立于 $p$。沿基底微分取极限，左端 $2pEv+(v/p-E\theta)\partial_p v$ 为零，而右端为 $2p v_0+ht(0)/2$，对一般 $p$ 非零。若 $t$ 不恒为零，写 $t\sim c z^\delta,\ \delta\ge0$。第三根由三次和二次系数唯一确定，首项是 $b(p)z^{-1-\delta}$，其中 $b=4\lambda_*p^5/(ch^2)$。在不变性方程中，左端有唯一的二倍极点阶项 $bb_p/p\ne0$，右端至多一次极点阶，仍矛盾。若 $t$ 恒为零，$F$ 为二次，其两条根已经检验完毕。因此 $F,\mathcal D F$ 的结式非恒零，实际解必使 $p$ 也在 $K$ 上代数。

在所得紧曲线上取一个位于所选 $t$ 分支上方的点。写 $Y=p^2$，由 $\mathcal D w=e+t/(2z)$ 直接得
$$
 2Y(Y_{zz}+\theta_{zz})+Y_z(Y_z+\theta_z+1)=eh/z+ht/(2z^2).
$$
若 $Y\sim b z^\alpha,\ \alpha<0$，左侧的唯一最低阶合并项为 $b^2\alpha(3\alpha-2)z^{2\alpha-2}$，比右侧可能的极点更强。故 $p$ 有限。此时 $\mathcal D=2pE$ 保持正则 Puiseux 环，故 $H,J,L,\mathcal DL$ 均有界，而 $v+pz=p[E(Y+\theta)+z]\to0$。直接在 $F=0$ 中取极限得到 $-3\lambda_*/4=0$，与磁通极值给出的 $e\lambda_*<0$ 矛盾。

## 高曲率复分支上的共同核障碍

在本节的 $z=\kappa^2/4$ 坐标下，任何共同核剩余轴都不能有如下复分支：$z\to\infty$，$p=\kappa'/\kappa$ 有限，$\tau-m=O(\sqrt z)$，且 $p,\tau$ 关于 $1/z$ 有收敛的亚纯 Puiseux 展开。这里无须假定挠率在零曲率处有任何有限分支。

直接使用上一节由剪切漂移给出的恒等式，置 $Y=p^2,\ \theta=(\tau-m)^2$。由 $Y$ 有限，$Y_z=o(z^{-1}),\ Y_{zz}=o(z^{-2})$。由 $\theta=O(z)$，$\theta_z=O(1)$ 且 $z\theta_{zz}\to0$，因为可能的一次项在二阶导数中消失。将该恒等式乘以 $z$，左侧趋零，右侧趋 $eh=e^2 f\ne0$，矛盾。对于沿实际变曲率弧取得的代数形状，可由函数域的恒等性直接在复分支上使用这个检验。

更强地，若 $p$ 在该点有非零有限极限 $p_0$，则**任意亚纯 Puiseux 挠率都不可能**。只需补上 $t=\tau-m\sim b z^\delta,\ \delta>1/2$ 的情形。$Y\to p_0^2$ 使 $2Y\theta_{zz}$ 具有非零首项 $2p_0^2 b^2(2\delta)(2\delta-1)z^{2\delta-2}$，$Y_z\theta_z=o(z^{2\delta-2})$。其余左端项更高阶衰减，右端则为 $O(z^{-1}+z^{\delta-2})$，同样为 $o(z^{2\delta-2})$，矛盾。

特别地，**共同核分支排除所有按弧长具有非恒曲率且单位切向量为有限 Fourier 多项式的闭空间轴**。取 $T(s)=\sum a_j e^{ij\nu s}$，令 $\xi=e^{i\nu s}$。$\kappa^2=T'\cdot T'$ 是实 Laurent 多项式，非常数时必在 $\xi=\infty$ 有正极阶 $n$。在该处分支 $p\to i\nu n/2\ne0$，而 $\tau=\det(T,T',T'')/\kappa^2$ 是有理函数，符合刚排除的情形。更一般地，上述论证只须 $\kappa^2$ 在 $\xi=0$ 或 $\infty$ 有真极点、挠率在同一处是亚纯 Puiseux 芽，无须假定轴本身的三个坐标为三角多项式。
