# B1　有界样品中的磁场、真实零点和局部能量

卷首 MF 承接 V01 的 JU、JZ 和 V02 的磁场比较。先辨明 MB、MZ、MV 各自的场强范围。MX、ME 研究内部大窗。MV、MU 对外场比固定的样品另起一支。

符号及通量变分见 V02。平面对数基态见 C2 的 F。格形识别只在 Z3 的输入下使用。涉及固定比的障碍和高场比较分别见 B2、B3。

## MF　二型两端的精确增量

**反例的两端。** 在 JU、JH 的两个统一区间的结论下，若有任何例外，取例外参数集合的下端点或上端点 $s_0$。则所有整数 $m$ 都有 $I_m(s_0)=|m|\gamma(s_0)$。在这个**指定参数**存在非真空且非正单核的整平面解 $U$，使 (JZ5) 成立，且可取
$$
                h=\gamma(s_0),\qquad B>0\quad\text{于整平面}.           \tag{MF1}
$$
可以同时要求 $T(0)=\eta$，$T(x)\le C e^{-\kappa x_1}$ 于 $x_1\ge0$，这里 $\eta$ 为 JU2 的小正数，$\kappa=9/10$。如果该端点有例外，则可取有限能正度 $n\ge2$ 全类极小者。如果端点没有例外，则构造出的 $U$ 为无限能。在此归约中不出现未知的 $\rho<1$。即使原始例外全部是持平取到也成立。没有据此排除所给的无限能解。

对 (JZ5) 的竞争类，结论为 $\Delta E_{s_0}\ge\gamma(s_0) k$ 对所有整数 $k$ 成立。此处替换了选择系数。取正负两种增量时，系数上升使不等式朝相反方向变化，并未推出原来的 $\rho=1$。

### 端点选择的证明　精确单核费用的两端选择

记 $\mathcal E\subset(1,\infty)$ 为有正度至少二的全类极小者的参数集。若 $\mathcal E\ne\varnothing$，由 JU 与 JH，$1<\inf\mathcal E\le\sup\mathcal E<\infty$。取任一端点 $s_0$。由集合外一侧的等式和每个 $I_m$ 连续，
$$
                I_m(s_0)=|m|\gamma(s_0),\qquad m\in\mathbb Z .
$$
若 $s_0\in\mathcal E$，选任何一个正度至少二的极小者，总代价比较即得 (JZ5)，系数为 $\gamma(s_0)$。在下端点对该固定极小者还可从左比较得 $V\le n\gamma'(s_0)$，上端点反向。

若 $s_0\notin\mathcal E$，取一列例外参数 $t_a\to s_0$，在以 $s_0,t_a$ 为端点的闭区间 $J_a$ 上作 JZ4 的选择。具体令 $x_m(t)=I_m(t)/\gamma(t)$，
$$
 H_a=\sup_{m\ge1,t\in J_a}\frac{m-x_m(t)}{x_m(t)^2},\qquad
 F_a=(x\mapsto x+H_a x^2)^{-1}\quad(x\ge0).
$$
若 $H_a>0$，取极大点 $n_a,s_a$，以 JZ4 的严格次可加性取相应极小者。若 $H_a=0$，取 $s_a=t_a$ 的任一正度至少二极小者。两种情形均有
$$
 I_m(t)\ge\gamma(t)F_a(|m|)\quad (t\in J_a),\qquad
 E_{s_a}(U_a)=\gamma(s_a)F_a(n_a),\quad n_a\ge2 .
$$
这里 $s_a\ne s_0$，$s_a\to s_0$。在下端点情形对取等者作左差商，上端点情形作右差商，分别有 $V(U_a)\le F_a(n_a)\gamma'(s_a)$ 和 $V(U_a)\ge F_a(n_a)\gamma'(s_a)$，两者只须与 $J_a$ 内部朝 $s_0$ 的参数比较。

按紧性二分，必有 $n_a\to\infty$，否则 $s_0$ 也有例外。由能量逐场比较
$$
   \min(1,t/s_0)\,I_m(s_0)\le I_m(t)\le |m|\gamma(t),
$$
故 $x_m(t)/m\to1$ 在 $m\ge1,\ t\in J_a$ 一致。置 $X_a=F_a(n_a)$，则 $H_a X_a=n_a/X_a-1\to0$。对任一固定整数 $k$，由逆函数求导及 $F_a$ 是一 Lipschitz 映射，
$$
                   F_a(n_a+k)-F_a(n_a)\to k .
$$
将 $U_a$ 的 $S$ 的最右点移到原点并抽取局部光滑极限，由 (JU2) 得所述真空半平面尾，$T(0)=\eta$。由于非真空，MC3 及紧性二分给整个极限 $B>0$ 且总能量无限，故不可能是正单核。对任意固定有界区域的度改动 $k$，按 JZ6 在额外的固定环带接到 $U_a$。能量变化至少 $\gamma(s_a)(F_a(n_a+k)-F_a(n_a))$，取极限便得 (MF1)。有限能情形同样可用最右点平移给半平面尾。

## MK　光滑曲面、非均匀介质和任意指定的极小者

### MK1　结论

设 $\Sigma$ 是连通闭定向光滑 Riemann 曲面，度量仅要求 $C^\infty$。令 $k,a,s,q$ 为任意严格正光滑函数。取度 $n\in\mathbb Z$ 的 Hermitian 线丛的全部截面及全部酉联络，记
$$
 {\cal F}(P,A)=\frac12\int_\Sigma\left\{
 k|D_A P|^2+a B^2+\frac{s}4(q-|P|^2)^2\right\}dV,\qquad
 B=*dA,\qquad J_n=\min{\cal F}.
$$
联络记号指局部酉标架下的实形式。对每个 $n>0$ 及**每个**极小者，
$$
 B>0,\qquad J_n-J_{n-1}\ge\pi\max_\Sigma(aB)\ge
                      \frac{2\pi^2 n}{\int_\Sigma a^{-1}dV}.            \tag{MK1}
$$
负度取共轭。这里允许改变联络的平坦部分。证明也给出对仅有光滑性的曲面绕过零集可能不离散的办法。解析情形的 MC4 可由本节独立恢复。注意只证明磁场同号，不声称全部局部度同号。

存在性同 MC4，截模至 $\sqrt{\max q}$，用 Coulomb 规范和有界调和代表。平滑性可由局部方程迭代。具体在二维，$H^1$ 控制任意有限 $L^p$，局部 Coulomb 规范下二阶系统右端先在每个 $1< r<2$ 的 $L^r$，继而由 $W^{2,r}$ 和 Sobolev 嵌入提升。取任意一个极小者 $(P_*,A_*)$，写 $B_*=*dA_*$，$Y_*=aB_*$。若 $P_*\equiv0$ 则 $Y_*$ 为常数，试场在 $n-1$ 度仍取零截面与使 $aB$ 常值的联络，差为 $2\pi^2(2n-1)/\int a^{-1}$，已足够。下设 $P_*\not\equiv0$。

### MK2　固定模的带偏置问题

让 $\epsilon\downarrow0$，增加能量项
$$
 \frac{\epsilon}{2}\int a(B-B_*)^2dV .
$$
在原丛上取横截于零的光滑截面 $P_\epsilon$，使 $\|P_\epsilon-P_*\|_{C^1}=o(\epsilon)$。可在有限局部酉标架乘截断的实、虚方向加小常数，以 Sard 定理取参数。取固定模 $f=|P_\epsilon|$，只有有限个零点且有共同 Lipschitz 界。记
$$
 \chi=((1+\epsilon)a)^{-1},\qquad H=\epsilon a B_*,
 \qquad Y=\chi^{-1}B-H,\qquad \delta=\|H\|_\infty .
$$
对整数源 $m$，角能与含偏置磁能的最小值为 $\pi\|Y\|_X^2$ 加与 $m$ 无关的非负常数。其中 $X$ 同 MS1，换用
$$
 \langle U,V\rangle_X=(2\pi)^{-1}\int
 \left\{\chi UV+\frac{\nabla U\cdot\nabla V}{kf^2}\right\}dV,\qquad
 \langle Y,V\rangle_X=\sum m_i V(z_i)-(2\pi)^{-1}\int\chi H V\,dV .       \tag{MK2}
$$
积分中的 $dV$ 始终表示体积元。事实上在穿孔曲面令 $v=-*dY/(kf^2)$，则 $dv=-B\,dV$、$\int B=2\pi\sum m_i$。由 MC4 的周期调整得到实际截面与联络。反过来，即使只要求固定模的弱场，在去点局部写 $w=P/f\in H^1_{\rm loc}$，则 $d\,\Im(\bar w\,dw)=2d\Re w\wedge d\Im w=0$ 分布成立，因两微分几乎处处共线。几乎每个小圆有 $H^1$ 迹及整数绕数，环带截断给出半径无关性。对原有平滑试场或以上弱场，任意在零点附近常值的光滑 $V$ 都满足
$$
 2\pi\sum m_i V(z_i)=\int(BV-\langle *dV,v\rangle)\,dV .
$$
用连续性取 $V=Y$，在 $\chi^{-1}B-H$ 与 $v$ 两项分别配平方即得最小值。新构造的弱场亦可直接代入能量。以上只需同固定模的光滑试场作比较及实现各整源。

在 $\sum m_i=n$ 的整数中极小化，正定二次主部保证取到。记最优整数为 $d$，场为 $B_\epsilon,Y_\epsilon$，加偏置的总能量为 $F_\epsilon$。原试场 $(P_\epsilon,A_*)$ 有同一模，故
$$
 J_n+\frac{\epsilon}2\int a(B_\epsilon-B_*)^2
        \le F_\epsilon\le J_n+o(\epsilon),\qquad
 Y_\epsilon\longrightarrow Y_* \text{ 于 }L^2 .                         \tag{MK3}
$$
特别地这会恢复指定的磁场，即使有多个极小者。亦有 $\|Y_\epsilon\|_X\le C$。

### MK3　误差不依赖零点数的取整比较

只保留 $d_i\ne0$ 的点迹，仍按 MS1 取 $V_i,L,G,g$。注意 $\chi$ 正且 $g_i=(2\pi)^{-1}\int\chi V_i>0$。写 $x_i=Y_\epsilon(z_i)$，则
$$
 Lx=d-t,\qquad t_i=(2\pi)^{-1}\int\chi H V_i,\qquad |t_i|\le\delta g_i.
$$
在 (MK2) 上变动源 $m\mapsto m+u$，费用增加 $\pi(2u^Tx+u^TGu)$。仍有 (MC2)。沿用 MC1 的 $M,w_j,W$，则
$$
        W\ge M-2\delta,\qquad x_i\ge-\delta,\qquad
        -\delta\le Y_\epsilon\le \max(\delta,\max_i x_i).             \tag{MK4}
$$
以下对充分小的 $\epsilon$ 证明。先有 $g^Tx=n-\sum t_i$ 且 $\sum g_i\le(2\pi)^{-1}\int\chi$（由 $\sum V_i\le1$）。故 $\max x_i$ 有固定正下界。取 $G_{ii}=M$，如 MC1 有 $x_j-x_i\le M-G_{ij}$，因而 $M+x_i\ge\max x_j>\delta$，于是
$$
 -d_i\le 1-g_i(M+x_i)+\delta g_i<1.
$$
故 $i$ 在正块。按 MC1 分块，正块公式中 $y=H_0(d_P-t_P)$，$H_0=L_{PP}^{-1}$，$h=-H_0L_{PN}$，所以
$$
 y_i\ge (H_0)_{ii}-\delta(H_0g_P)_i
           =(H_0)_{ii}-\delta(1-\sum_j h_{ij}).
$$
代回 (MC3) 的证明得 $M\le(1-\sum_j h_{ij})(w_i+2\delta)+M\sum_j h_{ij}$，即首项。取使 $w_j=W$ 的点，(MC2) 给 $2x_i\ge W-G_{ii}+2G_{ij}\ge-2\delta$ 对全部保留点成立。再以超出两端的部分测试 (MK2) 得最后的截断界。此处利用的是 $|t_i|\le\delta g_i$，若只控制每一项为 $O(\epsilon)$ 则无此推论。

去掉使 $w_j=W$ 的一单位源，仍用相同偏置作比较，得
$$
 J_{n-1}\le F_\epsilon-\pi W,\qquad
 W\ge\max_i x_i-\delta .
$$
故 $M,W$ 一致有界，且 (MK3)–(MK4) 给 $Y_*\ge0$ 和 $J_n-J_{n-1}\ge\pi\max Y_*$。再对 $B_*=a^{-1}Y_*$ 积分即得 (MK1) 的差分界。

### MK4　非负磁场的零值检验

还须排除 $Y_*$ 取零。以下暂略星号。联络变分给 $k\,\Im(\bar P D_A P)=-*dY$。在 $P\ne0$ 区域，
$$
      \Delta Y-\nabla\log(k|P|^2)\cdot\nabla Y=(k|P|^2/a)Y.          \tag{MK5}
$$
故 $\{Y>0\}$ 的边界点一定在 $P=0$。此处只证明这样的边界点都是孤立负度零点。

在等温坐标及中心径向规范下，标量方程为对角主部的平面 Laplace 方程加光滑低阶线性项（把给定解的模当作系数）。标量的消失阶 $m$ 有限。为明确这里所需的强唯一延拓，若光滑向量 $U$ 有 $|\Delta U|\le C(|\nabla U|+|U|)$，可取 $\tau\ge3/2$ 为半整数，$t=\log r$，对支于穿孔小盘的紧支光滑向量 $u$ 用
$$
 \|r^{-\tau}r^2\Delta u\|_{L^2(dt\,d\theta)}
  \ge c\big(\|r^{-\tau}r\nabla u\|_2+\tau\|r^{-\tau}u\|_2\big).
$$
确实共轭后在角模 $j$、实频 $\xi$ 上乘子模为
$\sqrt{(\tau-|j|)^2+\xi^2}\sqrt{(\tau+|j|)^2+\xi^2}$，足以控制右端。若 $U$ 无限阶消失，在 $r< R$ 以截断乘 $U$，外截断在 $R/2< r< R$，内截断先对固定 $\tau$ 令其半径趋零。取 $R$ 小以吸收低阶项，再让 $\tau\to\infty$ 得 $r< R/4$ 内 $U=0$，沿连通区域延拓即得矛盾。

因此最低项为齐次调和式 $C z^m+D\bar z^m$。转动目标相位使实部的最低项非零。实部的小半弧来自最低项的简单角根，有 $2m$ 条光滑半弧。由边界点的定义和 (MK5)，这些弧之间至少有一个开扇区有 $Y>0$。事实上正点可微移到实部非零处，取趋向中心的子列，再用强极小原理传遍选定的连通扇区。其内有一条固定射线及更小的锥，在锥内 $|P|\ge c r^m$、$|\nabla P|\le C r^{m-1}$。在沿射线半径比较为二的相邻点之间，(MK5) 缩放到单位环后漂移和零阶系数一致有界。固定个球的内 Harnack 比较给出与层数无关的常数。故沿此射线 $Y$ 有多项式下界，消失阶 $l$ 有限。

若 $|C|\ne|D|$，由一阶方程按 (MR1) 积分，$Y$ 的首项为 $-k(0)(|C|^2-|D|^2)r^{2m}/2$。非负性迫使 $|D|>|C|$，于是该点是局部度 $-m$ 的孤立零点。若 $|C|=|D|$，可令 $P=U+iV$ 的首项为实，记 $V$ 消失阶为 $p>m$。因 $A=O(r^{l+1})$，$\nabla A=O(r^l)$，由
$$
              -*dY=k(U\,dV-V\,dU-|P|^2 A)
$$
即知 $p$ 必有限且 $m+p\le l$。虚部方程中的实虚耦合只来自 $A\cdot\nabla U$ 与 $U k^{-1}{\rm div}(kA)$，均为 $O(r^{l+m})$。故 $V$ 首项亦为齐次调和式。写 $U_m,V_p$ 为两个首项在单位圆上的值，则 $\partial_rY$ 在 $r^{m+p-1}$ 的系数为
$$
             k(0)(V_p\partial_\theta U_m-U_m\partial_\theta V_p).
$$
两种不同频率使其均值为零，又因两个角函数不成比例而不恒零。它必变号，与 $Y\ge0$ 矛盾。以上只用光滑性。

### MK5　收缩的零点簇

回到 (MK2)–(MK4)。若 $\{Y_*>0\}$ 不覆盖全曲面，取其任一边界点。由 MK4，存在一个小固定盘，内含 $P_*$ 的唯一零点，局部度为 $d_*<0$。盘内保留点全部趋向该点，且盘周有无零固定环带。此处需另证所选整数源在盘内总和等于 $d_*$，因为 $P_\epsilon$ 的度并不约束重选后的相位。对在盘内为一、在环带过渡至零的固定测试 $\eta$ 使用 (MK2)，则
$$
 2\pi\sum_{i\in S}d_i
   =\int\left\{B_\epsilon\eta+
       \frac{\nabla Y_\epsilon\cdot\nabla\eta}{k|P_\epsilon|^2}\right\}dV
     \ \longrightarrow\
    \int\left\{B_*\eta+
       \frac{\nabla Y_*\cdot\nabla\eta}{k|P_*|^2}\right\}dV
     =2\pi d_* .
$$
其中 $S$ 指盘内的保留点集。收敛由 (MK3)、梯度的弱紧性和环带上的共同模下界。末式由原极小者的相位和联络变分。故整数和最终为 $d_*$，$S$ 非空。

在 $S$ 内有 $x_i=o(1)$ 一致成立。确实 (MK3) 给 $L^2$ 收敛，MC3 的迹平均界由统一 Lipschitz 常数与 $\|Y_\epsilon\|_X\le C$ 给出。先取小固定半径再令其趋零即可。于是 $W\ge c>0$，$M\le W+2\delta$，由 (MC2) 有 $G_{ii}=M+o(1)$（$i\in S$）及 $M\ge c/2$。MC3 的三项估计在这些权下不变，行和按 $2\pi g_i=\int\chi V_i$ 计算，跨界总量由 $\eta$ 控制。故对 $i_0\in S$，在 $S$ 内 $G_{ii_0}=M+o(1)$，$\sum_{i\in S}g_i$ 有固定正下界。对 $Lx=d-t$ 在 $S$ 求和，$t$ 和行和项的总影响为 $o(1)$，再用 (MC2) 及 $LG e_{i_0}=e_{i_0}$，同 MC3 得
$$
 1\le -d_*\le 1-\sum_{i\in S}g_i G_{ii_0}+o(1)<1 .
$$
这一矛盾给出严格正性。证明全程不要求极小者的零集或各次逼近的零点数有统一界。

## MB　有边界样品的逐点内场界

### MB1　自由边界和任意强度的外场

令 $\Omega$ 为有非空光滑边界的连通紧定向光滑曲面。采用 MK1 的光滑正系数及度量，给定光滑实函数 $H$，极小化
$$
 {\cal G}_H(P,A)=\frac12\int_\Omega
  \left\{k|D_A P|^2+\frac{(aB-H)^2}{a}+\frac s4(q-|P|^2)^2\right\}dV .
$$
全部截面与联络自由，不限定边界值、环量或总通量。这样的曲面上线丛可平凡化。则每个极小者满足
$$
 |a B-H|\le\|H\|_\infty .                                             \tag{MB1}
$$
尤其对恒定 $H=h>0$，在**每一点**有
$$
                         0< a B<2h .                                   \tag{MB2}
$$
两者都不需要大参数极限、简单连通或绕数先验。恒定负场取共轭。对一般变场不从 (MB1) 推出磁场始终与外场同号。

存在性与紧性如 MC4，在边界用法向为零的 Coulomb 规范，调和部分采用绝对边界条件的一形式。确切地，取零 Dirichlet 解的旋转梯度实现给定曲率，余下闭形式除去恰当部分及整数周期格。$L^2$ 曲率于是控制规范后的 $H^1$ 范数（加一个常数）。极小者的自然边界条件为 $D_\nu P=0,\ aB=H$。正则性也可先由联络方程 $k\,\Im(\bar P D_A P)=-*d(aB-H)$ 得 $aB-H\in H^1_0$，由旋转势恢复 $A$，再对标量用 Neumann 正则性迭代。正常态 $P\equiv0$ 的磁场就是 $H/a$。

### MB2　无总度约束的整数投影

取指定极小者 $(P_*,A_*)$，采用 MK2 的偏置项和横截逼近。亦可在边界处选到 $P_\epsilon$ 无零点，由参数横截性与边界维数一即得。这次 $X$ 的光滑测试还要求紧支于内域，零点附近常值。仍用 $\chi=((1+\epsilon)a)^{-1}$，置
$$
 H_\epsilon=H+\epsilon a B_*,\qquad
 Y_\epsilon=\chi^{-1}B_\epsilon-H_\epsilon,\qquad
 h_\epsilon=\|H_\epsilon\|_\infty .
$$
(MK2) 中以 $H_\epsilon$ 取代 $H$，没有总度限制。解有零边值。用任意实现 $B_\epsilon$ 的联络，照 MC4 消去穿孔曲面上余下的周期即可，不需检验总磁通。确实去掉小圈的同调类后剩余为 $H_1(\Omega;\mathbb Z)$，可由光滑闭形式修正。固定模的角能与磁能比较照旧，配方的常数为
$$
 \frac{\epsilon}{2(1+\epsilon)}\int a(B_*-H/a)^2\,dV\ge0 .
$$
所以 (MK3) 仍成立，只把 $J_n$ 改成 $\min {\cal G}_H$，$Y_\epsilon$ 的极限改成 $aB_*-H$。

取最小整数源 $d$，只保留其非零指标，仍有 $V_i\ge0$、$\sum V_i\le1$、$L,G$ 正定、非对角 $L_{ij}<0$。现在
$$
 g_i=(L\mathbf1)_i=(2\pi)^{-1}\left(\int\chi V_i-
          \int_{\partial\Omega}(kf^2)^{-1}\partial_\nu V_i\right)>0.
$$
为证，将 $\langle V_i,\sum V_j\rangle_X$ 中的第二项换为边界薄层外恒为一、向外截至零的函数，因在保留点迹相同，内积不变。令薄层宽度趋零得上式。边界外法导非正，每个 $\epsilon$ 固定时边界附近 $f$ 有正下界。

记 $y_i=Y_\epsilon(z_i)$，$x_i=y_i+h_\epsilon$。由 (MK2)
$$
 Lx=d+r,\qquad
 r_i=h_\epsilon g_i-(2\pi)^{-1}\int\chi H_\epsilon V_i\ge0 .
$$
单点增、减一度及交换给
$$
       -G_{ii}/2\le y_i\le G_{ii}/2,\qquad
       2(x_j-x_i)\le G_{ii}+G_{jj}-2G_{ij}.                           \tag{MB3}
$$
若有保留点，取 $G_{ii}=M$，则 $x_i+M\ge h_\epsilon+M/2>0$。如 MC1，
$$
 -d_i\le1-g_i(M+x_i)+r_i\le 1-g_i(M+x_i-2h_\epsilon).
$$
这里需要注意 $d=Lx-r$ 的符号。若 $M>2h_\epsilon$，则 $M+x_i\ge M/2+h_\epsilon>2h_\epsilon$，上式严格小于一，故 $d_i>0$。正块消元中的 $H_0(d_P+r_P)$ 逐项至少为 $H_0$ 的对角元，故 MC1 的同一运算给 $W=\max(2x_i-G_{ii})\ge M$。由 (MB3)，$W\le 2h_\epsilon$，矛盾。于是 $M\le 2h_\epsilon$，从而 $|y_i|\le h_\epsilon$。用超过上下限的部分测试 (MK2)，即有 $|Y_\epsilon|\le h_\epsilon$，无保留点时亦然。取极限证明 (MB1)。

### MB3　恒定外场的严格界

设 $H=h>0$。由边界条件，$aB_*=h$ 在边界。若 $aB_*$ 在某处为零，则按 MK4，在正集的某个内域边界点，标量有孤立的严格负度零点。这里 (MK5) 对 $aB_*$ 仍成立，因 $dH=0$。在它周围的小盘应用 MK5 的环带论证，得盘内保留点的整数和为 $d_*<0$，且 $x_i=o(1)$ 在盘内一致成立。于是 $y_i=-h+o(1)$，由 (MB3) 及 $M\le2h_\epsilon$ 得 $M=2h+o(1)$，各个 $G_{ii}=M+o(1)$。用 MC3 的迹平均估计，盘内任取 $i_0$ 即有 $G_{ii_0}=M+o(1)$。小盘截断仍给跨界边权及盘内行和总量一致上界，盘内行和总量有正下界，因为 $2\pi g_i\ge\int\chi V_i$。这次 $0\le r_i\le h_\epsilon g_i$，因为 $H_\epsilon\ge0$。于是对 $d=Lx-r$ 在盘内求和，
$$
 1\le -d_*\le1-\sum_{i\in S}g_i(G_{ii_0}-h_\epsilon)+o(1)<1 .
$$
这里跨界估计同 MC3，(MB3) 对 $i_0$ 与外点 $j$ 给
$x_j-x_i\le M-G_{ji_0}+o(1)$。故所有极小者均有 $aB>0$。

若某极小者有 $\max aB_*=2h$，则由强 $L^2$ 收敛及该极小者的连续性，$\liminf\operatorname{ess\,sup} Y_\epsilon\ge h$。因 $H_\epsilon\ge0$，正部可由零和各 $y_i$ 的最大值截断。因此对充分小的 $\epsilon$ 存在保留点 $z_i$ 满足 $y_i\to h$，同样 $G_{ii}\to2h$。取子列 $z_i\to z$。该点不可能在边界。事实上 $\|Y_\epsilon\|_X$ 一致有界，若 $z_i$ 趋向边界，把 $Y_\epsilon$ 在边界局部展平的坐标图外侧延零，以 $z_i$ 为中心取四倍边界距离的盘。由 $f(x)\le C|x-z_i|$，MC3 的径向平均估计对延零函数仍成立（先对稠密类，再取极限）。盘内有固定比例的零值，必有 $y_i\to0$，矛盾。

在 $i$ 处减一单位源，增加的偏置总能量为 $\pi(G_{ii}-2y_i)=o(1)$。新场在原能量下构成极小化序列，且其新变量 $Y_\epsilon'$ 有一致 $X$ 范数，在 $z_i$ 处值为 $y_i-G_{ii}\to-h$。由 MB1 的紧性取极限得另一个极小者 $(P',A')$，由 $H^1$ 紧嵌入 $L^2$ 及磁场的弱收敛，有 $Y_\epsilon'\to aB'-h$ 于 $L^2$。再次对 $z_i$ 在内域取小固定盘，用 MC3 的平均估计和极限连续性，得 $aB'(z)=0$。这与已经对每个极小者证明的严格正性矛盾，得 (MB2)。

### MB4　两个常数在普通圆盘材料上都不能改善

只取欧氏圆盘 $D_R$，$k=a=q=1,\ s=K^2,\ K\to\infty$。写 $L=\log K$、$h=cL$，$c>0$ 固定。记
$$
                  b_R(r)=\mathrm I_0(r)/\mathrm I_0(R),
$$
其中 $\mathrm I_0$ 为第一类修正 Bessel 函数。它是 $\Delta b=b$、边界值一的正径向解。对圆盘上的任意全局极小者，成立
$$
 \begin{array}{ll}
      c<1/2 &\Longrightarrow\quad B/h\rightharpoonup b_R
                                    \quad\text{于 }H^1,\ \text{且在 }L^2\text{ 强收敛},\\
      2c(1-b_R(0))>1 &\Longrightarrow\quad
                   \displaystyle\liminf_{K\to\infty}\frac{\max B}{L}\ge 1 .
 \end{array}                                                         \tag{MB4}
$$
由此在全部常系数圆盘上，$B/h$ 的下确界为零、上确界为二。第一行先用小盘平均，再取 $R$ 趋于无穷。第二行对每个 $c>1/2$ 先取足够大的固定 $R$，再令 $K\to\infty$，最后 $c\downarrow1/2$。此处不把首个涡旋进入的临界场渐近当作新结论。

**磁场峰或无源极限。** 固定 $R,c$。沿任一趋于无穷的 $K$ 序列，若对某个固定 $\alpha>0$ 有
$$
                         \max B\le (1-\alpha)L,                       \tag{MB5}
$$
则 $B/h$ 有第一行的收敛。下面只须对这列证明。用零联络、常截面一作比较，得总能量 $O(L^2)$。极小者 $|P|\le1$、$\|\nabla B\|_2\le\|D_AP\|_2=O(L)$，$B|_{\partial D_R}=h$。记此极小者磁场为 $B_*$，用 MB2 的固定模逼近。每个 $K$ 可取 $0<\epsilon< K^{-1}$ 充分小使
$$
 \|Y_\epsilon-(B_*-h)\|_2\le K^{-1},\qquad
 \max_{i} x_i\le \max B_*+1,\qquad
 \|Y_\epsilon\|_X\le C L .
$$
第二项只对保留点要求。为证可选性，固定 $K$ 时若有违例，取点趋于内点或边界，正如 MB3 的迹平均论证，内点处取极限为原点值，趋于边界则 $y_i\to0$。这里无需让迹估计的常数对 $K$ 一致。另要求 $0\le f\le1+K^{-1}$，$\int(|\nabla f|^2+K^2(1-f^2)^2)\le C L^2$。

若有保留点，则 $M\le\max x_i$。确实 $0\le r_i\le h_\epsilon g_i$，故在最大对角元处 $M+x_i\ge M/2+h_\epsilon$ 足以保证 $-d_i<1$。正块论证给出在该点 $2x_i-M\ge M$。由 (MB5)，$M\le(1-\alpha)L+1$。

以下说明任一固定内域紧集最终没有保留点。取 $\tau=L^{-1}$，由 Cauchy 及余面积公式，存在正则值 $t\in[1-2\tau,1-\tau]$ 使
$$
      {\cal H}^1(\{f=t\})\le C L^4/K,\qquad
                   |\{f< t\}|\le C L^4/K^2 .
$$
可同时要求边界正则。若紧集内有保留点，以它为心，固定小半径 $r_1>0$ 使整盘在内域，在 $r_0=L^7/K\le r\le r_1$ 中删去圆周上有 $f\le t$ 的半径。与水平集相交的半径总长不超过该水平集长度，整圆低于 $t$ 的总长至多 $C L^4/(K^2 r_0)$。故留下的开集 $E$ 满足
$$
             \int_E\frac{dr}{r}= L-O(\log L).
$$
用函数 $V(r)=\int_{E\cap[r,r_1]}d\rho/\rho$ 测试点迹，盘外取零。它可在 $E$ 内光滑紧支地逼近积分中的指示函数，故确为 $X$ 中元素。因 $\int V^2=O(1)$，有
$$
 G_{ii}\ge \frac{|V(0)|^2}{\|V\|_X^2}
 \ge\frac{(\int_E dr/r)^2}{O(1)+t^{-2}\int_E dr/r}
          =(1-o(1))L ,
$$
矛盾。这里 $G_{ii}$ 是点值泛函的范数平方，与还保留哪些别的点无关。

取任意内含圆盘上的光滑紧支径向测试 $\varphi$。用上述同心的 $E$ 替换径向导数为 $\varphi' 1_E$，由外向内积分，所得 $\varphi_K$ 属于 $X$，并一致及强 $H^1$ 趋于 $\varphi$。在其梯度非零处 $t\le f\le1+K^{-1}$。测试 (MK2)，右侧无点源。除以 $h$ 并取子列极限，利用 $\|\nabla Y_\epsilon\|_2=O(L)$、$\chi\to 1$、$H_\epsilon/h\to 1$，任意 $B_*/h$ 的弱极限 $b$ 满足
$$
                    \int b\varphi+\nabla b\cdot\nabla\varphi=0 .
$$
对任意内心和小半径的径向测试都成立，取径向近似单位即可推出分布方程。又 $b$ 边界迹为一，故 $b=b_R$，由紧嵌入亦得强 $L^2$ 收敛。这证明了 (MB5) 的推论，结合 (MB2) 即得 (MB4) 第一行。

**在平均位置插入。** 若第二行失效，沿子列有 (MB5) 及上述无源极限。取固定小数 $r_*>0$ 和非负光滑概率密度 $\rho(z)$，支集紧含于 $D_{R-r_*}$。用极坐标 $(r,\theta)$ 以任意这样的 $z$ 为心，令
$$
  g(r)=\min(1,Kr),\qquad a_0(r)\in[0,1],
  \qquad v=(1-a_0)d\theta,\qquad C=a_0'/r ,
$$
其中 $a_0$ 光滑单调，近零为零，$r\ge r_*$ 为一。试场为 $(Pg e^{i\theta},A+a_0d\theta)$，曲率增加 $C$，积分为 $2\pi$。新场在外域只作单值圆规范变换。

令 $\sigma=|P|^2$。由 $|P|\le1$，角速度的新增平方项至多为 $\pi L+O(1)$，插入模的梯度平方、磁场新增平方、半径 $1/K$ 内可能新增的势能各为 $O(1)$。原动能乘 $g^2$ 只会减少。由 $j=-\nabla^\perp B$ 和分部积分，角与磁交叉项之和为 $\int B\Omega_z$，其中
$$
 \Omega_z=C+\mathrm{curl}(g^2v)
   =(1-g^2)C+(g^2)'(1-a_0)/r=2K^2{\bf1}_{r<1/K}
$$
对充分大的 $K$ 成立。故由极小性，
$$
 0\le\pi L+O(1)-2\pi h+\int B\Omega_z+
                            \tfrac12\int g\nabla g\cdot\nabla\sigma .
$$
最后一项对 $\rho(z)$ 平均后为 $O(L/K)$，因为 $\|\nabla\sigma\|_1=O(L)$ 且 $\|g\nabla g\|_1=O(1/K)$。倒数第二项平均并除以 $h$ 后趋于 $2\pi\int b_R\rho$。故
$$
                    2c\left(1-\int b_R\rho\right)\le1 .
$$
再取集中于盘心的密度得到矛盾，证明 (MB4)。

## MP　平均场之上的磁场峰、谷及局部振幅

### MP1　逐点结论

取光滑有界连通平面区域 $\Omega$，MB1 中 $a=k=q=1$、$s=K^2$，$H=h>0$ 恒定。记 $L=\log K$，以下取 $K\to\infty$。对固定 $C_0>0$，$0< h\le C_0 K^2$ 时每个全局极小者有
$$
                        \|B-h\|_\infty\le L/2+C .                     \tag{MP1}
$$
常数可依赖区域与 $C_0$。令 $b$ 为 $\Delta b=b$、边界值一的解，$c_\Omega=1/(2(1-\min b))$。给定 $\eta>0$，若
$$
            h\ge (c_\Omega+\eta)L,\qquad \log h=o(L),
$$
则
$$
 \begin{aligned}
       h+L/2-C_\eta\log(2+h)&\le\max B\le h+L/2+C,\\
       h-L/2-C&\le\min B\le h-L/2+C_\eta\log(2+h).
 \end{aligned}                                                        \tag{MP2}
$$
特别在 $h=cL,\ c>c_\Omega$ 固定时，两个极值除以 $h$ 后分别趋于 $1\pm1/(2c)$。这里的强度是极值振幅，最大、最小点不预先指定。在任何有非零极限涡量的固定内域开集上也有相同的局部上、下确界结论，见 MP4。对于固定的 $R$ 和 $c$，(MP2) 的正峰在 $D_R$ 上比 (MB4) 给出更强的下界。

### MP2　同点插入任一符号

先有
$$
                \|D_A P\|_\infty+\|\nabla B\|_\infty\le C K .
$$
由 (MB2) 在长 $1/K$ 的尺度上重标后，磁场除以 $K^2$ 一致有界。取尺度一的局部单连通小片，在片内用重标曲率作右端解零 Dirichlet 的 Poisson 方程，旋转梯度给同曲率的联络，可作规范变换到它。在小片接触样品边界的部分，此联络法向为零。小片可在远离估计点处磨圆，由固定光滑边界放大后的图表示可取一致的光滑常数。$W^{2,p}$ 估计给联络的一致 $L^\infty$ 界，且散度为零。截模给 $|P|\le1$。重标后的标量方程是 Laplace 加有界一阶系数和有界源，物理边界是齐次 Neumann 条件。截断测试先给内缩片上的 $H^1$ 界，再两次局部 $W^{2,p}$ 估计（先 $p=2$，再 $p>2$）给一阶导数界。缩回由 $-\nabla^\perp B=j$ 亦得磁场估计。

若 $z$ 距边界低于 $1/K$，由边值即有 $|B(z)-h|\le C$。否则用 MB4 的插入，允许 $r_*=1$ 的支撑与边界相交。使用 $e^{\pm i\theta}$ 和 $\pm a_0d\theta$，磁交叉项直接用 $B-h$，因其边界值零，对 $j$ 分部积分无边界项。单点比较不再平均，因 $\|\nabla\sigma\|_\infty\le CK$，模梯度交叉项也为 $O(1)$。故
$$
     0\le\pi L+C\ \pm\int_\Omega (B-h)\,2K^2{\bf1}_{|x-z|<1/K}\,dx .
$$
由梯度界，该积分为 $2\pi(B(z)-h)+O(1)$，得 (MP1)。此论证中的涡旋可以插在任意位置，无需原场在该点有零点。

### MP3　两个方向的局部复函数

记 $D=D_r(z)\Subset\Omega$，$0< r\le1$，$M_D=\sup_D B-\inf_D B$，$h\ge1$，$hr^2\le1$。有绝对常数 $c_1,C>0$（允许依赖固定样品）使
$$
 \zeta_D=e^{M_D}\frac{h^2}{K r}\le c_1
 \quad\Longrightarrow\quad
  \left|\int_D B(\Delta-1)\varphi\right|
      \le C r^2\zeta_D \|\Delta\varphi\|_\infty,\qquad
       \varphi\in C_c^\infty(D_{r/2}(z)).                             \tag{MP3}
$$
这一步无需任何涡旋数目与分离先验。

令 $p$ 为盘内 $\Delta p=B$ 的零边值解，取局部规范 $A=\nabla^\perp p$。由 (MB2)，$\|p\|_\infty\le C hr^2\le C$。选常数 $c_D$ 使
$$
               u=p-B+c_D,\qquad |u|\le M_D/2+C .
$$
写 $f=|P|$，$P=f e^{i\theta}$ 于 $f>0$ 的局部小片。由 $-\nabla^\perp B=f^2(\nabla\theta-A)$，
$$
         \nabla\theta-\nabla^\perp u
                  =-(f^{-2}-1)\nabla^\perp B .
$$
取光滑 $0\le\chi\le1$，在 $f\le1/3$ 为零，$f\ge1/2$ 为一。于是两个单值光滑函数
$$
               F_\pm=\chi(f)e^{\pm(u+i\theta)}
$$
在定义域中可直接穿过零点，以零延拓。记 $\bar\partial=(\partial_1+i\partial_2)/2$。试常截面一与零联络给
$$
  \|\nabla B\|_2+\|\nabla f\|_2+K\|1-f^2\|_2\le Ch .
$$
故由 Cauchy，记 $m=\exp(M_D/2)$，有
$$
  \|F_\pm\|_\infty\le C m,\quad
  \|\bar\partial F_\pm\|_{L^1(D)}\le C m h^2/K,\quad
  \|1-F_+F_-\|_{L^1(D)}\le C h^2/K^2.                                \tag{MP4}
$$
截断导数只在面积 $O(h^2/K^2)$ 的区域出现，其余误差用 $(1-f^2)|\nabla B|$ 的积分控制。

以 $1/(\pi z)$ 与延零的 $\bar\partial F_\pm$ 作卷积，所得 $W_\pm$ 有 $L^1(D)$ 范数至多 $C r m h^2/K$。故 $A_\pm=F_\pm-W_\pm$ 在 $D$ 全纯，盘均值给 $|A_\pm|\le Cm$ 于 $D_{7r/8}(z)$。由
$$
 A_+A_--1=(A_+-F_+)A_-+F_+(A_--F_-)+(F_+F_--1)
$$
知该差在此盘有 $L^1$ 范数至多 $C r^2\zeta_D$，再用全纯均值得 $|A_+A_--1|\le C\zeta_D$ 于 $D_{3r/4}(z)$。取 $c_1$ 足够小，两因子在该盘都不为零，且 $|A_+|\ge c/m$。关键在于同时使用两种符号，一侧的近似并不能排除全纯部分的零点。

因此 $v=\log|A_+|$ 在该盘调和。在 $f\ge1/2$ 上有 $|v-u|\le C m |W_+|$，在余下部分用 $C(1+M_D)\le C m^2$ 即可。得
$$
                    \|v-u\|_{L^1(D_{r/2})}\le C r^2\zeta_D.
$$
由 $\Delta u=B-\Delta B$ 得 (MP3)。

### MP4　从局部到样品

记 $U\subseteq\Omega$ 为固定非空开集，$M_U=\sup_U B-\inf_U B$。若沿任意序列 $h\to\infty$ 有
$$
                      M_U\le L-6\log(2+h),
$$
则 $(1-\Delta)B\to0$ 在 $U$ 内的分布意义下成立。确实对固定内支测试，取 $r=h^{-1}$，用有界重叠、同阶导数至多 $C_jr^{-j}$ 的单位分解。至多 $C_\varphi r^{-2}$ 项，每项支于半径 $r/2$ 的内盘，双倍盘包含于 $U$，$\zeta_D\le h^3/(2+h)^6$。故总误差至多 $C_\varphi h^5/(2+h)^6\to0$。

在 (MP2) 的范围若 $U=\Omega$ 有上述序列，$B/h$ 的 $H^1$ 弱极限将由分布方程与边界迹唯一地等于 $b$。然而 (MP1) 给该极限至少为
$$
                   1-\frac1{2(c_\Omega+\eta)}>\min b ,
$$
矛盾。故全局振幅至少为 $L-6\log(2+h)$，同 (MP1) 合并即得 (MP2)。同理，对任意固定开集 $U$，若 $(1-\Delta)B/h$ 在 $U$ 中有非零分布极限，则 $M_U$ 也有此下界。于是 (MP2) 在 $U$ 上对上、下确界同样成立。区域固定无须把某个涡旋中心先固定下来。

这里给出可直接检验的开集。取 $h/L\to c>c_\Omega$，令 $u$ 为原样品上边值为一、障碍为常数 $a_\infty=1-1/(2c)$ 的 $\int(|\nabla u|^2+u^2)$ 极小者。则 $(1-\Delta)B/h\to(1-\Delta)u$ 于内域分布。任一与 $\{u=a_\infty\}$ 有正面积交的固定内域开集都适用上段。证明用下文 MO1（该节无需本例）。还原坐标后 $H/h$ 的障碍为 $a=1-\ell/(2h)\to a_\infty$。两障碍相差 $\delta$ 时解相差至多 $\delta$，由将较低的解加 $\delta$ 作上解，再以正部测试比较。由 (MO1) 可知平滑后的 $B/h$ 在紧子集上一致趋于 $u$。平滑半径在物理尺度趋零，且 (MP1) 给一致有界，故原场在分布意义有同一极限。最后 $u\le1$ 且 $(1-\Delta)u\ge0$。若在这样的开集上后者为零，则 $u$ 在其中光滑，$\Delta u=u\ge a_\infty>0$。接触处梯度为零，在其密度点 Hessian 也为零，与该式矛盾。

## MQ　整个中间场区的局部振幅

### MQ1　每一个内盘

延用 MP1 的齐次样品、自由边界和全局极小者。取
$$
       \log K\ll h\ll K^2,\qquad r=h^{-1/2},\qquad
       Q=Kr,\qquad \ell=\log Q .
$$
这里 $\ll$ 表示左侧除以右侧趋零。则存在固定 $A$，任一半径 $R=A r\sqrt\ell$、闭包落在样品内的开盘 $D$ 都有
$$
  \ell-2\log\ell-C\le \sup_D B-\inf_D B
               \le \ell+\tfrac12\log\ell+C.                           \tag{MQ1}
$$
常数不随盘心与所取序列而变。首项在 $Q\to\infty$ 任意慢时仍成立。这只确定局部振幅，不预设峰谷相对于 $h$ 等距离。

### MQ2　两点磁场差

同一齐次模型，只要求 $0< h\le C_0 K^2$。则对任意两点 $x,y\in\overline\Omega$，
$$
                |B(x)-B(y)|\le \log(2+K|x-y|)+C.                    \tag{MQ2}
$$
记 $d=|x-y|$。由 MP2 的导数界，$d\le4/K$ 情形直接成立。此处及下文可用零延拓的 $B-h$，它的全平面 Lipschitz 常数至多 $CK$。当 $d>4/K$，令 $g=g_xg_y$ 为两个 MB4 的核截断的乘积，令 $v=d\theta_x-d\theta_y$ 表示两角微分之差。试场把 $P$ 乘以 $g\exp(\pm i(\theta_x-\theta_y))$，联络不变。核碰到边界也允许这样做。

角能新增平方项上界为
$$
            \frac12\int_{\mathbb R^2}g^2|v|^2
                       \le 2\pi\log(Kd)+C .
$$
确实两半径 $d/2$ 的盘分别积分主角项，另一角项 $O(1/d)$，交叉只给常数。两倍距离外用 $|v|\le C d/|z-x|^2$，中间区域未盖部分按 $C/d$ 估计。模与势的新增代价如 MP2 至多为常数。角交叉用 $B-h$ 的零延拓对全平面积分，得
$$
  \int_\Omega g^2 j\cdot v
     =\int_{\mathbb R^2}(B-h)_{\rm ext}\,{\rm curl}(g^2 v)
     =2\pi(B(x)-B(y))+O(1).
$$
旋度只在两核内，积分为 $\pm2\pi$，由 $d>4/K$ 知每核绝对积分一致有界，故可用 Lipschitz 控制。两个符号同试即得 (MQ2)。这已蕴含 (MQ1) 右侧。

### MQ3　单个磁长度盘的粗能量界

若 $D_r(z)\Subset\Omega$，则
$$
 \int_{D_{r/2}(z)}
       \big\{|D_AP|^2+K^2(1-|P|^2)^2\big\}\le C\ell^2 .               \tag{MQ3}
$$
缩放至单位盘并作规范变化，仍记标量为 $P$、联络为 $A$。因重标磁场至多二，可取 $\|A\|_\infty\le C$（例如径向规范）。在此盘上仅改变标量，保持联络。令
$$
 {\cal D}(t)=\int_{D_t}\big\{|D_AP|^2+(Q^2/4)(1-|P|^2)^2\big\}.
$$
由 MP2 的导数界有 $\mathcal D(1)\le C Q^2$。取 $1/2\le a< b\le1$，$d=b-a$，在 $(a+d/2,b)$ 取半径 $t$，其上迹 $p(\theta)$ 满足
$$
  \int_0^{2\pi}\big\{|p'|^2+Q^2(1-|p|^2)^2\big\}d\theta
                          \le C(1+{\cal D}(b)/d)=:S .
$$

给出对任意迹都可用的填充法。取随机点 $\alpha$ 均匀于复平面半径 $1/4$ 的盘。对单位闭盘内的 $w$，沿从 $\alpha$ 到 $w$ 的射线与单位圆相交，取交点，再乘 $\min(1,Q|w-\alpha|)$，记为 $R_\alpha(w)$，在 $\alpha$ 赋零。因射线横截单位圆且角度一致非退化，
$$
 \begin{aligned}
 |R_\alpha(w)-w|&\le C(1-|w|),\\
 |D R_\alpha(w)|&\le C\min(Q,|w-\alpha|^{-1}),\\
 {\mathbb E}_\alpha |D R_\alpha(w)|^2&\le C\ell,\qquad
 {\mathbb E}_\alpha Q^2(1-|R_\alpha(w)|^2)^2\le C .
 \end{aligned}
$$
导数界可取局部 Lipschitz 常数。前一式在 $|w|\le1/2$ 平凡，其余部分由射线投影在外圈固定边界值及一致导数界而得。

在宽 $1/Q$ 的外层环带把 $p$ 线性插值到 $R_\alpha(p)$，接下来的宽 $\delta\in(0,1/8)$ 环带内取
$$
                R_\alpha\big((1-u)p+u\big),
$$
其中 $u$ 由外到内从零线性增至一。内盘填一。各环半径均有正常数下界。外层的径向和势能代价至多 $CS/Q$，因为整个插值与 $p$ 相差至多 $C(1-|p|)$，切向代价平均至多 $C\ell S/Q$。第二层的两方向导数平方积分期望至多 $C\ell(\delta S+\delta^{-1})$，势能期望至多 $C\delta$。联络有界，故至少有一个试场给出
$$
          {\cal D}(a)\le C\ell\big\{(\delta+Q^{-1}) S+\delta^{-1}\big\}.
$$
这里填充层可伸进 $D_a$，只要给出 $D_t$ 上的总上界即可。

若 $d\ge C_1\ell/Q$，取 $\delta=c_1d/\ell$，适当缩小 $c_1$ 并增大 $C_1$，得到
$$
             {\cal D}(a)\le 2^{-8}{\cal D}(b)+C\ell^2/d .
$$
从 $a_0=1/2$ 起依次取 $a_j=1-2^{-j-1}$，在相邻两项间迭代到间距首次小于 $C_1\ell/Q$ 即停。各误差成几何级数，末端项至多 $C(\ell/Q)^8 Q^2$。这给出 (MQ3)。

### MQ4　不能处处近似无源

记 $M=\sup_D B-\inf_D B$。当 $e^M\ell^2/Q$ 足够小时，对任意 $D_r(z)\Subset D$ 及紧支于其四分之一盘内的光滑测试 $\varphi$，有
$$
 \left|\int B(\Delta-1)\varphi\right|
       \le C r^2\,\frac{e^M\ell^2}{Q}\,\|\Delta\varphi\|_\infty .       \tag{MQ4}
$$
确实在半径 $r/2$ 的盘重做 MP3。该盘 (MQ3) 使 $\|\nabla f\|_2+\|\nabla B\|_2+K\|1-f^2\|_2\le C\ell$，故 (MP4) 右端的 $h^2$ 可换为 $\ell^2$，其他步骤不变。

取 $D$ 的同心半盘内一个固定非负非零测试的缩放 $\psi$。由 (MP1) 及 $L\ll h$，有 $\int B\psi\ge c h R^2=c A^2\ell$。另一方面 $\int\Delta\psi=0$ 给 $|\int B\Delta\psi|\le C M$。若 $M>2\ell$ 已足够，以下设 $M\le2\ell$。取 $A$ 足够大，得
$$
             \left|\int B(\Delta-1)\psi\right|\ge c'A^2\ell .
$$
如 $e^M\ell^2/Q$ 不小则已得结论，否则将 $\psi$ 以尺度 $r/4$ 的内盘单位分解，至多 $C A^2\ell$ 项，二阶导至多 $C r^{-2}$。对每项用 (MQ4)，即有 $1\le C e^M\ell^2/Q$，得 (MQ1) 的另一边。

## MT　把涡旋通量分摊给大尺度形变

### MT1　全域逐点定心

取 MP 的光滑有界连通平面区域及均匀系数，$\log K\ll h\ll K^2$，记
$$
   L=\log K,\qquad Q=K/\sqrt h,\qquad \ell=\log Q .
$$
对每一个全局极小者，有与位置无关的
$$
                \|B-h\|_{L^\infty(\Omega)}
                   \le \tfrac12\ell+2\log\ell+C .                    \tag{MT1}
$$
这里及下文只考虑充分大的参数。结合 MQ 的局部振幅下界，每个满足 $\operatorname{osc}_U B\ge\ell-O(\log\ell)$ 的区域都满足
$$
     \sup_U B=h+\tfrac12\ell+O(\log\ell),\qquad
     \inf_U B=h-\tfrac12\ell+O(\log\ell).                             \tag{MT2}
$$
特别地可用于所有满足该振幅下界的内盘，以及整个样品。

以下用到 MP2 的 $\|D_A P\|_\infty+\|\nabla B\|_\infty\le CK$、(MP1)、(MB2)，以及 MQ 的两个估计
$$
 \begin{split}
  |B(x)-B(y)|&\le \log(2+K|x-y|)+C ,\\
  \int_{D_{1/(2\sqrt h)}(x)} e&\le C\ell^2
                 \quad(\overline{D_{1/\sqrt h}(x)}\subset\Omega),\\
  e&=\tfrac12|D_A P|^2+\tfrac{K^2}{8}(1-|P|^2)^2 .
 \end{split}                                                         \tag{MT3}
$$
第二项完全用在内域。证明 (MT1) 时，若 $h\le\ell^6$，由 (MP1) 已有 $L/2\le\ell/2+(3/2)\log\ell$。设 $h>\ell^6$，令
$$
                  d=\ell^2/\sqrt h<1/\ell .
$$
单涡旋若把磁通压在半径 $d$ 的盘内，会有 $d^{-2}$ 级磁能代价。以下仍使角速度在 $d$ 外为零，却把磁通的二次代价控制到常数阶。

### MT2　距边界不超过 $8d$ 的点

固定 $z\in\Omega$，记 $\delta=\operatorname{dist}(z,\partial\Omega)$。若 $\delta\le 2/K$，用 $B=h$ 的边值及 MP2 的梯度界即可。若 $2/K<\delta\le8d$，取 $z'$ 为经最近边界点沿法线反射的像。固定光滑边界有统一管状邻域，$z'$ 在样品外且距样品 $\delta$。

记 $r=|x-z|$，$g=\min(1,Kr)$。将 $P$ 乘
$$
          g\,\exp\{i m(\arg(x-z)-\arg(x-z'))\},\qquad m=\pm1,
$$
联络不变。新增速度 $v=m(d\arg(x-z)-d\arg(x-z'))$ 在 $r\le4\delta$ 为中心速度加 $O(\delta^{-1})$，在 $r\ge4\delta$ 为 $O(\delta/r^2)$。因此
$$
                 \tfrac12\int_\Omega g^2|v|^2
                       \le\pi\log(K\delta)+C .
$$
按 MP2，模梯度及势能新增至多 $C$。角交叉用 $j=-\nabla^\perp B$ 写成 $\int (B-h)\operatorname{curl}(g^2v)$，无边界项。这里旋度支于闭盘 $\overline D_{1/K}(z)$，积分 $2\pi m$，绝对积分有界，因为像点角形式在盘内闭且有界于 $1/\delta$。故角交叉为 $2\pi m(B(z)-h)+O(1)$。取两种符号得
$$
             |B(z)-h|\le\tfrac12\log(K\delta)+C\le\tfrac12\ell+2\log\ell+C.
$$

### MT3　内点的散度场和精确面积变换

余下 $\delta>8d$。令 $p$ 为支于 $D_d(z)\setminus\overline D_{d/2}(z)$ 的光滑非负径向概率密度，由固定光滑剖面平移缩放得到。对符号 $m=\pm1$ 记
$$
        a_0(r)=\int_{D_r(z)}p,\qquad
        \alpha=m a_0(r)d\arg(x-z),\qquad C_m=\operatorname{curl}\alpha=2\pi m p .
$$
可取另一个固定尺度的概率密度 $\xi$，使 $\operatorname{supp}p$ 到 $\operatorname{supp}\xi$ 的全部直线段留在内域，且到边界的距离至少为 $c d$。尺度及导数界只依赖样品。事实上，若 $z$ 离边界超过小固定数，在 $z$ 附近用固定小内盘即可。否则取最近边界点为原点，内法向为纵轴，边界为 Lipschitz 常数至多 $1/4$ 的一致图，$z=(0,\delta)$。将远盘置于纵轴上小固定高度，半径小于该高度的 $1/8$，并让两盘和全部线段留在半图内。每个线段上纵坐标减去横坐标绝对值的 $1/4$ 至少为 $c d$。可让 $\xi$ 为该远盘内的平移光滑鼓包。

置
$$
              J=1+\frac{2\pi m}{h}(\xi-p),\qquad
              \eta(x)=\frac1{h(d+|x-z|)^2}.
$$
有光滑紧支向量场 $W$，支集留在上述线段族内，满足
$$
       \operatorname{div}W=J-1,\qquad
       |D^jW(x)|\le \frac{C_j}{h(d+|x-z|)^{1+j}}\quad (0\le j\le 2).  \tag{MT4}
$$
具体取
$$
 W(x)=-\frac{2\pi m}{h}\int_0^1\int\!\!\int
       (b-a)p(a)\xi(b)\,\delta_{(1-t)a+tb}(x)\,da\,db\,dt .
$$
散度由在每条线段上积分导数得到。对 $t\le d$ 消去 $a$，每阶导数界为 $C_j d^{-2-j}$（不含 $h^{-1}$），且只有 $r\le C d$ 有贡献。对 $t>d$ 消去 $b$，相应界为 $C_jt^{-2-j}$，且 $t\ge c r$。积分即得 (MT4)。

**固定插入点。** 将 $W$ 减去一个散度为零、支于 $D_d(z)$、在 $D_{d/2}(z)$ 等于 $W(z)$ 的场。可取线性函数的旋转梯度给出该常向量，先把线性函数在 $z$ 取零并乘以尺度 $d$ 的截断。此修改仍满足 (MT4)，以后把支集控制区域扩大为线段族并上 $\overline D_d(z)$，记作 $S$。于是 $W(z)=0$。

有 $\eta\le\ell^{-4}$，$|J-1|\le C\eta$，$|D^jJ|\le C_j\eta/(d+r)^j$ 对 $j=1,2$。令 $F_t$ 为随时间变化的向量场
$$
             W/\rho_t,\qquad \rho_t=(1-t)J+t ,
$$
自恒等映射开始的流。由 $\partial_t\rho_t+\operatorname{div} W=0$，有 $\rho_t(F_t)\det DF_t=J$。特别 $F=F_1$ 是样品上的微分同胚，固定 $z$ 且在 $S$ 外恒等，且 $\det DF=J$。写 $G=F^{-1}$。有
$$
 \begin{split}
 |F(x)-x|+|G(x)-x|&\le C(d+r)\eta(x),\\
 DF(x)&=I+DW(x)+O(\eta(x)^2),\\
 DF(Gy)&=I+DW(y)+O(\eta(y)^2),\\
 J_G(y):=\det DG(y)&=1-\operatorname{div}W(y)+O(\eta(y)^2).             \tag{MT5}
 \end{split}
$$
确由 (MT4) 沿流 $d+r$ 至多改变初值的 $O(\ell^{-4})$ 比例，积分给第一式。速度的导数与 $DW(x)$ 的差沿该轨道为 $O(\eta(x)^2)$，因为分母校正与轨道偏移各付一个额外的 $\eta$ 因子。再积分流的导数方程得第二式，余下两式由同样的偏移量和逆矩阵展开得到。

### MT4　应力恒等式的使用

写
$$
 T_{ij}=\Re(\overline{D_iP}D_jP),\qquad M=(B^2-h^2)/2 .
$$
对任意紧支光滑向量场，特别是 $W$，有
$$
                 \int_\Omega T:DW + (M-e)\operatorname{div}W=0 .     \tag{MT6}
$$
确对映射 $x\mapsto x+tW(x)$ 拉回标量与一形式，变元改回原位置 $y$，标量部分一阶项为 $T:DW-e\,\operatorname{div}W$，磁场拉回乘 Jacobian，磁能一阶项为 $[(B-h)B-(B-h)^2/2]\operatorname{div}W$。极小性即给 (MT6)。

有以下两个误差估计
$$
        \int_S\eta^2 e\le C\frac{\ell^2}{h d^2},\qquad
        \int_\Omega\eta^2|M-M(z)|\le C\frac{\ell+\log\ell}{h d^2} .    \tag{MT7}
$$
对第一项，将 $r\lesssim d$ 及 $r\asymp 2^j d$ 各段分别用半径 $1/(2\sqrt h)$ 小盘覆盖。半径参数为 $t\ge d$ 的段需至多 $C h t^2$ 个，因 $S$ 到边界至少 $cd$ 可使小盘倍盘仍在内域。用 (MT3) 并求和得证。第二项由 (MB2) 和 (MT3)，在半径 $t$ 的段有 $|M-M(z)|\le Ch\log(2+Kt)$，按同样分段积分即得。

令 $P_F=P\circ F,\ A_F=F^*A$，先计算 $(P_F,A_F+\alpha)$ 中拉回标量本身的物质能（即暂用 $A_F$ 求协变导数）与含 $\alpha$ 的全部磁能。物质能改变量为
$$
   \int (J_G-1)e+
    \frac12\int J_G T:\big(DF(G)DF(G)^T-I\big)
       =\int (J_G-1)e+\int T:DW+O\left(\int_S\eta^2 e\right).
$$
记 $\widetilde B=B\circ F$。精确的磁场为 $\widetilde B+R_m$，其中
$$
 R_m=(J-1)\widetilde B+C_m
          =(J-1)(\widetilde B-h)+2\pi m\xi .
$$
所以由 (MP1)
$$
                  \int R_m^2\le C(1+L^2/(h^2d^2))\le C .
$$
最后一步用 $L=\ell+(\log h)/2$ 及 $h>\ell^6$。磁能改变量恰为
$$
    \int M(1-J_G)+\int(\widetilde B-h)C_m+\tfrac12\int R_m^2 .
$$
这里已将 $\int(\widetilde B-h)(J-1)\widetilde B$ 与磁能体积元改变量相加。两部分合计，由 (MT5)–(MT7) 得
$$
               \int(\widetilde B-h) C_m+O(1).                        \tag{MT8}
$$
特别，$1-J_G-\operatorname{div}W$ 积分为零，故与 $M$ 配对时先减掉 $M(z)$ 再用 (MT7)，避免引入可能远大于 $\ell$ 的 $L$ 因子。

### MT5　通量与绕数同步加入

取最终试场
$$
              \big(P_F g e^{i m\arg(x-z)},\ A_F+\alpha\big),\qquad
              v=m(1-a_0)d\arg(x-z).
$$
动能中原来的拉回部分乘 $g^2\le1$，模梯度与势能的增加至多 $C$，因为 $|D_{A_F}P_F|\le CK$，且它们的改动只在 $r\le K^{-1}$。新增速度平方项至多
$$
                 \tfrac12\int g^2|v|^2\le\pi\log(Kd)+C .
$$
记 $j_F=(DF)^T(j\circ F)$。角交叉项为 $\int g^2 j_F\cdot v$。注意一形式拉回与散度变换并不相同。二维矩阵恒等式给
$$
              J (DF(x))^{-1}(j\circ F)=-\nabla^\perp\widetilde B .
$$
二者相差至多 $C\eta |j\circ F|$，在交叉积分中带来的误差由 (MT7) 至多为
$$
  C(\log(Kd)+1)^{1/2}\left(\int_{D_d(z)} \eta^2|j\circ F|^2\right)^{1/2}
       \le C(\ell+\log\ell)^{1/2}\frac{\ell}{\sqrt h\,d}\le C .
$$
此处 $|j|^2\le2e$，且 $F$ 保持 $S$，沿变换 $\eta$ 只变有界倍数。

于是角交叉项与 (MT8) 之和由分部积分等于
$$
 \int (\widetilde B-h)\left(C_m+\operatorname{curl}(g^2 v)\right)+O(1)
       = 2\pi m(B(z)-h)+O(1) .
$$
末式用 $C_m+\operatorname{curl}(g^2v)=2mK^2{\bf1}_{D_{1/K}(z)}$、$F(z)=z$、$\|\nabla\widetilde B\|_\infty\le CK$。试场总能量变化非负，故
$$
       0\le\pi\log(Kd)+2\pi m(B(z)-h)+C .
$$
两种 $m$ 给 $|B(z)-h|\le\ell/2+\log\ell+C$，完成 (MT1)。由 (MQ1)，任一所述内盘上的上确界至少为 $h+\ell/2-4\log\ell-C$，下确界至多为 $h-\ell/2+4\log\ell+C$。

### MT6　包括上临界量级的统一界

事实上令 $\ell_0=\max(2,\log(K/\sqrt h))$，对每个固定 $C_0>0$ 及全部 $0< h\le C_0 K^2$ 有
$$
               \|B-h\|_\infty
               \le\tfrac12\ell_0+2\log\ell_0+C(C_0,\Omega).           \tag{MT9}
$$
故 $h\asymp K^2$ 时在整个样品中是 $O(1)$。说明常数的选择。取 $A_0$ 为充分大的固定数，令 $d=A_0\ell_0^2/\sqrt h$，使 $Kd\ge 8$、$cd\ge4/\sqrt h$、(MT4) 后的 $C\eta$ 处处足够小。再取 $H_0$ 充分大，$h>H_0\ell_0^6$ 时 $d$ 小于上面用到的一切固定几何尺度。$h\le H_0\ell_0^6$ 时直接用 (MP1)。

对其余场强，只需把证明中所有误差上界的 $\ell$ 换成 $\ell_0$。当 $Q$ 大于某个固定阈值，MQ3 的单位盘证明只用 $Q$ 充分大、重标磁场有界及 MP2 的导数界；当 $Q$ 有界，同一积分直接由 $|P|\le1$ 和 $|D_AP|\le CK$ 得 $C Q^2$。其余两点差估计、拉回与插入不需 $Q$ 趋于无穷。由
$\log(Kd)\le\ell_0+2\log\ell_0+\log A_0$
即得所称全范围上界。此处对 $Q$ 有界时不主张 (MQ1) 的下界。

## MZ　体内的每一个零点及任意位置的计数

### MZ1　结论与尺度

采用 MP1 的齐次平面样品，令 $L=\log K$，$\log K\ll h\ll K^2$，$Q=K/\sqrt h$，$\ell=\log Q$。用**磁长度坐标** $y=\sqrt h\,x$，区域记作 $O=\sqrt h\,\Omega$，仍写 $P$ 表示拉回的标量，$A$ 表示拉回的联络一形式，$B$ 表示原磁场复合逆坐标变换。因此在这些坐标中
$$
        {\rm curl}\,A=B/h,\qquad
        j=\Im(\bar P D_AP)=-\nabla^\perp B,\qquad B/h=1+o(1)
$$
一致成立，末项由 (MP1)。以下深度均指到 $\partial O$ 的距离。$Z$ 为标量的全部零点。

存在与极小者及序列无关的正常数 $c,C$，对参数充分远时有

1. 深度至少 $C$ 的**每个**零点均为正向简单零点，其到其余任一零点的距离至少 $c$。
2. 每个深度至少 $C\sqrt\ell$ 的位置到某个零点的距离至多 $C$。这里两个 $C$ 可同时放大。
3. 在上述深部区域均匀有以下计数。若盘 $D_t$ 及其固定宽度的邻域均在该区，$t\ge1$，则
$$
      \left|2\pi\#(Z\cap D_t)-\int_{D_t} B/h\right|\le C t .          \tag{MZ1}
$$
   可取开盘或闭盘。以面积替代通量时，由 (MP1) 另加 $C t^2L/h$ 即可。这里不预设晶格、缺陷数目、每个零点的度或任意给定位置是典型点。用到 MP2 的内估计、(MQ2)、(MQ3) 和无磁平面局部极小者分类。MT 的绝对峰谷定位不作本节前提。

### MZ2　从标量尺度取极限

在深度至少任一固定正数的中心再用 $w=Q(y-y_0)$。每个固定 $w$ 盘内可将联络规范为趋零。事实上标量坐标中曲率 $B/K^2=O(Q^{-2})$，其 $w$ 梯度由 MP2 给出 $O(K^{-2})$，在同心径向规范中联络的 $C^1(D_R)$ 范数为 $O_R(Q^{-2})$。在越来越大的盘上取同一中心的径向规范，标量局部 $C^1$ 紧由 MP2 和方程的内估计。极限 $U$ 在每个有界域相对于固定边界值极小化 $\int (|\nabla U|^2+(1-|U|^2)^2/4)$。只需在原场保持联络，加入任意紧支光滑标量增量再取极限。稠密性及有界域二维嵌入允许 $H^1_0$ 增量。以下直接核实径向对称定理所需的势项可积性和度数。令 $T=1-|U|^2$，$E(R)=\int_{D_R}(|\nabla U|^2+T^2/4)$。有 $|U|\le1$ 和 $|\nabla U|\le C$。在 $D_{2R}$ 重作 MQ3 的单位盘填充，取联络零、参数 $2R$，即得 $E(R)\le C\log^2(2+R)$。令 $F(R)=1+E(R)/\log R$。对充分大的 $R$ 按 $dt/t$ 平均，取 $R\le t\le R^2$ 使 $tE'(t)\le 2F(R^2)=:S$。圆周迹 $w(\theta)=U(te^{i\theta})$ 满足 $\int(|w'|^2+t^2(1-|w|^2)^2)\le4S$。由一维积分与 Cauchy 不等式，$\|1-|w|^2\|_\infty^2\le CS/t$，因 $S=O(\log R)$，故 $|w|\ge1/2$。把相位写成 $m\theta+\alpha+\psi(\theta)$，$\psi$ 周期且均值零，则 $m^2+\|\psi\|_{H^1}^2\le CS$。

**保留首项的填充。** 在宽一的外环中把模线性调到一，保持原相位，代价至多 $CS/t$。在 $t/2<|x|< t-1$ 将 $\psi$ 线性调到零，代价至多 $CS$。记 $k=|m|$。若 $k=0$ 就用常数填满内盘。否则取半径 $t/8$ 正 $k$ 边形的顶点 $p_j$（单点和对径两点也允许），用各 $\arg(z-p_j)$ 之和乘 $\operatorname{sgn}m$ 再加 $\alpha$ 作相位，模取 $\min(1,\min_j|z-p_j|)$。在 $t/4\le|z|\le t/2$ 径向截去各 $\arg(1-p_j/z)$ 项以配合边界，截断层能量至多 $Ck^2$。核盘互不交叠，模和势项代价 $O(k)$。每个相位的对角能连同单位核内代价至多 $2\pi\log t+C$。任意两个不同核的交叉项由 $\int_{D_{t/2}}(|z-p_i||z-p_j|)^{-1}\,dz\le C\log(2+k)$ 控制。确实，在距任一核小于半个核间距的部分直接积分，其余用两逆距离平方和及间距下界 $ct/k$。极小性遂给 $E(t)\le 2\pi k\log t+CS\log(2+S)$。

由 $S\le C\log R$ 及 $k\le C\sqrt S$ 得 $F(R)\le C\sqrt{F(R^2)}$。迭代 $j$ 次，常数乘积至多 $\max(C,1)^2$，末项 $F(R^{2^j})^{2^{-j}}\le (C2^j\log R)^{2^{-j}}\to1$。故 $E(R)\le C\log R$，从而上面所取 $t$ 可使 $tE'(t)$ 一致有界。将 $-\Delta U=TU/2$ 与 $x\cdot\nabla U$ 作实内积并积分，得 $2\int_{D_t} T^2/4=tE'(t)-2t\int_{\partial D_t}|\partial_\nu U|^2$。所以 $T\in L^2$，一致 Lipschitz 性又给 $T\to0$，外圈绕数 $m$ 从此固定。

若 $m=0$，填充上界给总能量有限，再取 $tE'(t)\to0$ 的子列得到 $T\equiv0$，故 $U$ 是有界调和常数。若 $m\ne0$，由外圈模趋一及相位 Cauchy 不等式逐圈积分得 $E(t)\ge(2\pi m^2-o(1))\log t$，同上界比较得 $|m|=1$。于是 $U(\sqrt2\,\cdot)$ 满足 [MiS] 式 (1)–(2)，必要时取共轭。由该文刊页 595 定理 1 与定理 C(a,c)，除平移和常相位外即为正度一标准涡旋，模严格递增，零处斜率为正，恰有一个简单零点。上述核验不调用该页定理 D 及推论 1。

于是对深度至少任一固定正数的位置，以下结论一致成立。

* 所有零点均简单，局部度 $d_z=\pm1$，任意两个零点间距乘 $Q$ 后一致趋无穷。
* 存在固定 $a_0,c_0>0$，使 $f=|P|\ge1/2$ 除非距零点不超过 $a_0/Q$，在这些小盘内 $f\ge c_0 Q|y-z|$。

确实若中心 $f\le1/2$，极限必有一个位于有界距离的简单零点。$C^1$ 收敛、边界绕数和非退化线性部给出邻近唯一零点与其线性下界。两个零点在有界 $w$ 距离内也由同一论证排除。这些断言只在内域使用，所涉邻域可把深度预留减半。

在零集外记 $v=j/f^2$，$T=1-f^2$。由 MP2 及上述线性下界，核盘内 $|v|\le C/|y-z|$。故 $v$ 局部可积，绕圈得
$$
 \Delta B=B/h-2\pi\sum d_z\delta_z+{\rm curl}(Tv) .                    \tag{MZ2}
$$
对 $Q^{-1}\le t\le1$ 及两倍盘落在上述内域的位置，
$$
             \int_{D_t}|Tv|\le C Q^{-1}\log^2(2+Qt).                 \tag{MZ3}
$$
证明中 (MQ3) 可在每个更小的半径 $u\le1$ 重做，取单位盘时联络界只会变小，标量参数换成 $Qu$。当 $Qu$ 有界时改用 MP2 直接估计。故半径 $t$ 的盘（也允许加宽 $a_0/Q$）上标量能 $\int|D_AP|^2+Q^2 T^2$ 至多 $C\log^2(2+Qt)$，必要时用固定数个半盘覆盖。每个零点旁一固定小倍 $1/Q$ 盘由 MP2 有固定正势能，两两不交，故需计的核盘至多 $C\log^2(2+Qt)$ 个。每个对 (MZ3) 至多贡献 $C/Q$。盘外 $|v|\le2|D_AP|$，用 Cauchy 即得。对固定更大半径可用有限个盘，常数依赖该半径。对以一个零点为心的 $D_t$，还有
$$
 \int_{D_t\setminus D_{1/Q}}\frac{|Tv|}{|y-z|}\,dy\le C,             \tag{MZ4}
$$
由二进分层与 $\sum_{j\ge0}(1+j)^2 2^{-j}<\infty$ 即得。

### MZ3　磁长度上的分离

先记径向估计。设 $z$ 是度 $\sigma=\pm1$ 的零点，在距离 $a\le1$ 内无其余零点，$Qa\to\infty$。用横线表示圆周平均。则对 $Q^{-1}\le t< a$ 有
$$
        \sigma(\overline B_z(t)-B(z))=-\log(Qt)+O(1).              \tag{MZ5}
$$
在 $1/Q$ 用导数界，在其外对 (MZ2) 的盘积分除以 $2\pi t$ 再沿半径积分。背景给 $O(t^2)$，误差按 (MZ4)。若还有至多 $m$ 个零点、各距中心至少 $a$，则对 $a\le t\le Ra$ 右端再有至多 $m\log R$ 的绝对误差（$R$ 固定，$Ra\le1$）。

若分离失败，可取一对零点，相距 $o(1)$ 且深度有固定正下界。可另选中心零点 $z$ 及最近邻距离 $d=o(1)$，使任意固定 $R$ 的 $D_{Rd}(z)$ 中，最终各零点间距至少 $d/2$。具体地若距当前中心 $\sqrt d$ 内有最近邻距离低于 $d/2$ 的零点，就以它为新中心。总移动至多 $C\sqrt{d_{\rm initial}}$，且每次更换至少减半，内域零点离散保证终止。由 MZ2，$Qd\to\infty$。

取子列固定 $\sigma=d_z$。写
$$
            U(w)=\sigma\big(B(z+dw)-B(z)\big)+\log(Qd).
$$
由 (MQ2)，$U(w)\ge-C-\log(2+|w|)$ 局部一致。从 (MZ5) 及分离知任意固定盘上 $U$ 的 $L^1$ 范数一致有界。确实小于 $1/(Qd)$ 的小盘贡献 $O((1+\log(Qd))/(Qd)^2)$，其余半径的圆平均至多 $C_R+|\log|w||$。

取子列使点组及符号局部收敛，$U$ 作为测度局部弱收敛至 $U_0$。由 (MZ2)–(MZ3)，
$$
            \Delta U_0=-2\pi\sum_{p}\sigma d_p\delta_p,\qquad
                 U_0\ge-C-\log(2+|w|).
$$
确实背景乘 $d^2$，误差向量场在固定 $R$ 盘的 $L^1$ 范数至多 $C_R\log^2(2+Qd)/(Qd)\to0$。减去各盘有限个对数基本解后为调和分布，故 $U_0$ 是局部可积函数。下界排除 $\sigma d_p=-1$，因为此时有向负无穷的对数奇点。故每个点都贡献同一符号。原点及单位距离上至少一个点均保留，半径大于二时圆平均导数几乎处处至多为 $-2/t$。这与同一下界矛盾，给出分离。

### MZ4　定向

若可在深度趋无穷处找到负度点，重复 MZ3 的极限，取 $\sigma=-1$ 及 **$d=1$**。这次固定大小的盘由已证分离只有有界个相互分离的点。(MZ5) 在超过一的各固定半径只多一个 $O_R(1)$ 项，故仍可取极限。现在
$$
           \Delta U_0=-1-2\pi\sum_p \sigma d_p\delta_p,
           \qquad U_0\ge-C-\log(2+|w|).
$$
同理所有点都只能是负度，故圆平均导数至多 $-t/2$，再次矛盾。通过对角取列即得到某个固定深度之后的一致正向性。

### MZ5　没有大的空洞

取分离下界的充分小定比例 $\delta<1/10$，以支于 $D_\delta$ 的固定非负光滑径向概率核 $\omega$ 平滑，写 $V=B*\omega$。在留足固定深度的区域，由 (MZ2)、(MZ3)，
$$
       \Delta V=(B/h)*\omega-2\pi\sum_{p\in Z}\omega(\cdot-p)
                                +O(\ell^2/Q).                         \tag{MZ6}
$$
特别 $\Delta V$ 一致有界，在距离零集大于 $\delta$ 处至少为 $1/2$。对一个深部零点 $p$，(MZ5) 给
$$
       V(p)=B(p)-\ell+O(1).
$$
由 (MQ2)，对任一同样有平滑余地的位置 $x$，
$$
               V(x)\ge V(p)-C-\log(2+|x-p|).                       \tag{MZ7}
$$
在两个零点之间可交换位置。在每个零点旁固定小盘内有 $|V(x)-V(p)|\le C$，因为 (MZ7) 给局部下界，$\Delta V$ 有界，对平移成非负的函数用带有界源的内 Harnack 不等式即可。特别对 $\operatorname{dist}(x,Z)\le\delta$，增大常数后有
$$
                V(x)-V(p)\le C_1+\log(2+|x-p|).                     \tag{MZ8}
$$

在任何充分深的半径 $A_0\sqrt\ell$ 盘内，振幅 $\operatorname{osc} V\le2\ell$，这是将 (MQ2) 用于加宽 $\delta$ 的盘，$A_0$ 为任一提前固定的大常数。故半径 $10\sqrt\ell$ 的内盘已有零点，否则在同心半径 $8\sqrt\ell$ 的盘上 $\Delta V\ge1/2$，圆平均相对盘心至少增大 $8\ell$，矛盾。

固定深度至少 $500\sqrt\ell$ 的位置 $x$，设最近零点 $p$ 与之相距 $D$，故 $D\le10\sqrt\ell$。记
$$
                  M(t)=\max_{\overline D_t(p)}(V-V(p)).
$$
对充分大的常数 $t_0$ 及 $t_0\le t\le 20\sqrt\ell$，
$$
                   M(t)\le C_1+\log(2+2t).                           \tag{MZ9}
$$
否则取最大点 $z$，在 $D_t(z)$ 内上述右端以上的区域均有 $\Delta V\ge1/2$，由 (MZ8) 即见。对含 $z$ 的该分支用 $V(y)-|y-z|^2/8$ 的最大原理，内部分支边界值均小于中心值，故外圈必有点使
$$
                 M(2t)\ge M(t)+t^2/8.
$$
只要 $t_0$ 大，下一尺度仍违反同类上界。倍增至首次超过 $20\sqrt\ell$ 时，末次增长已超过 $2\ell$，矛盾。其间所有盘均在上述有深度余量的区域。

若 $D\ge\max(t_0,2)$，$D_{D/2}(x)$ 内 $\Delta V\ge1/2$，故
$$
       M(2D)\ge V(x)-V(p)+D^2/32\ge D^2/32-C-\log(2+D).
$$
与 (MZ9) 合并给 $D$ 一致有界。由 (MZ7)、(MZ9) 与覆盖，在深部任一单位盘的 $V$ 振幅有常数上界。结合 $\|\Delta V\|_\infty\le C$，内估计给 $|\nabla V|\le C$。

### MZ6　计数和局部极限

使用 (MZ6) 时保留最后一项为 $\mathrm{curl}((Tv)*\omega)$。其向量场由 (MZ3) 一致有界，故在半径 $t\ge1$ 的盘上积分只付 $O(t)$。$V$ 的 Laplace 项用边界梯度给同一代价。去掉两处卷积只涉及宽 $\delta$ 的边带，由分离及 $B/h$ 有界亦至多 $O(t)$，证得 (MZ1)。同一论证适用于边带可被 $O(t)$ 个单位盘覆盖且周长 $O(t)$ 的分片光滑区域。

还有关于选点方式的直接结论。任取深度除以 $\sqrt\ell$ 趋无穷的中心平移到原点。每个局部极限 $Z_\infty$ 均一致分离、相对稠密、全为正单点且
$$
       |2\pi\,\#(Z_\infty\cap D_t)-\pi t^2|\le Ct\qquad(t\ge1)
$$
一致于所有圆心。可先在无边界点的半径通过极限，再从两侧逼近。原样品上同一深度范围内任何 $t\to\infty$ 的盘也有 $\#(Z\cap D_t)/(\pi t^2)\to1/(2\pi)$，只需盘及固定宽度边带保持上述深度。

### MZ7　固定而充分小的场强比

在 [CK] (1.3) 的模型中取 $K=\sqrt{2}/\epsilon$、$h=b/\epsilon^2$，其矢势先乘 $h$。此时原能量相差固定因子二，不影响极小性。MZ1 的三个定常数估计和 MZ2 的固定模下界、MZ5 的深部梯度界及 (MZ3) 给出的单位块卷积向量场界只需 $\min(K,h/L,Q)$ 大于某个固定常数。否则可为越来越大的阈值选反例得到违反上述证明的单一序列。因此存在 $b_0>0$，对每个 $0< b\le b_0$，在充分小的 $\epsilon$ 下，上述有限样品不等式成立。对 $b$ 在 $(0,b_0]$ 的紧子集可以取共同的 $\epsilon$ 上界。这里不把需 $Q\to\infty$ 的点集极限识别直接用于固定 $b$。

具体地，除去宽 $C_b/\sqrt h$ 的边层，其余**全部**零点都可各自放入一个圆盘，半径 $2a_0/K$，只有所选的一个简单正向零点，边界上 $|P|\ge1/2$。这些盘两两不交，确因 $Q=\sqrt{2/b}$ 可取充分大，由 MZ2 的模下界和 MZ3 的分离即可。物理半径是 $\sqrt2 a_0\epsilon$，减小 $b_0$ 时也满足 [CK] 定理 1.3 的 $\epsilon b^{-1/2}|\log b|^{-2}$ 上限。该文定义 1.2 的模阈值由此逐盘兑现。与其备注 1.4 的预期相对照，结论针对体内每个零点，不声称一直到物理边界。

以 $\nu=(2\pi/h)\sum\delta_{x_j}$ 记所选圆心在原坐标的测度。在固定 $b$ 下，$\nu$ 与面积的有界 Lipschitz 对偶距离为 $O_b(h^{-1/2})$。取有界及 Lipschitz 常数均至多一的原坐标测试，拉回磁长度域。其梯度至多 $1/\sqrt h$。在指定深度内截取测试，使它经过宽一的环带降为零。梯度 $L^1$ 为 $O_b(\sqrt h)$，因为整个边带面积为 $O_b(\sqrt h)$。在 (MZ6) 用这一测试并分部积分，旋度项及梯度项由 MZ6 的一致界至多给 $O_b(\sqrt h)$。去除卷积在内区每个点只花 $O(h^{-1/2})$，共有 $O(h)$ 点，边带只花 $O_b(\sqrt h)$，通量卷积亦同。用 (MP1) 将通量还原为面积只再花 $O(L)$，最后除以 $h$ 即得结论。

## MX　从样品里任意指定的窗口到对数基态

### MX1　几何极限与变分极限

采用 MZ 的假设和磁长度坐标。将样品中深度除以 $\sqrt\ell$ 趋于无穷的任意位置移到原点。把每个磁长度坐标再除以 $\sqrt{2\pi}$ 作为单位密度坐标。则

1. 任一局部极限 $\Lambda$ 都带有一个相容场，达到 F1 中的全局最小穿孔能且满足不除面积的 (F1)，极限在每个给定等点数改动上都满足 (F6)。
2. 在样品中先指定任意边长趋于无穷的正方形，只需整窗最小深度除以 $\sqrt\ell$ 趋于无穷。在窗内均匀取根，任一局部极限律都满足 (T1) 的 $s=0$ 情形。窗口尺寸相对于样品或参数的进一步下界不需要。结论也适用于任一固定有界正体积 Jordan 窗的放大。
3. 因而在 Z3 的二维高斯输入下，每个这样的平稳极限律都是单位密度三角格的均匀平移及取向混合；相应的按点和按面积匹配按 Z2 成立。这个条件只用于第三项。没有对每个指定点断言其所在的局部极限必为三角格。

关键是先对单个实现证有限改动极小性，在每一个扩大窗的平稳极限中才作能量密度比较。第一步的试探不改动联络，不需要单个涡旋的芯能渐近或整窗的误差速率。

### MX2　电流与单核内外

本节先用 MZ 坐标。取平移后的零点极限 $Z_0$。在任一固定盘内，联络可取径向规范，因 $B/h\to1$ 一致，故 $A\to A_0=y^\perp/2$ 一致。磁场只需减去常数，可减原点处 MZ5 的 $V(0)$。由覆盖、$V$ 的梯度界及邻近零点的 $B(p)-\ell=V(p)+O(1)$ 和 (MQ2)，归一化后的场在紧集有一致下界和局部 $L^1$ 界。后者也可用 $V$ 的卷积定义在扩大一圈的盘积分得到。

避开极限点的紧集上 $f\to1$ 一致，由 MZ2 的局部极小者分类。方程
$$
              {\rm div}(f^{-2}\nabla B)=B/h
$$
和 Harnack 内估计给归一化场的局部一致有界性，Caccioppoli 估计给局部 $H^1$ 界。取子列使之局部强 $L^2$ 收敛。从差方程（乘系数趋一、源项趋一）测试截断乘差，得梯度强 $L^2$ 局部收敛。另有
$$
                  \int |\nabla f|^2+Q^2 T^2\longrightarrow0
$$
于任一这样的紧集。确实 $k=1-f$ 满足 $-\Delta k+Q^2 f(1+f)k/2=f|v|^2$。测试截断平方乘 $k$，后者一致趋零，且 $v=-f^{-2}\nabla^\perp B$ 平方局部可积且范数一致有界。

在各有限参数实际零点 $p=p_Q$ 旁，任取 $2a_0/Q\le t\le t_0$，其中 $t_0$ 为固定小分离尺度。半径 $t$ 的环上
$$
           |B-B(p)+\log(Qt)|\le C,\qquad
           \int_{t<|y-p|<2t}|j|^2\le C.                              \tag{MX1}
$$
这里 $a_0$ 可放大，使扩大的环上 $f\ge1/2$。由 (MQ2) 给重标后第一个表达式的下界，由 (MZ5) 给圆周均值，再用有限个 Harnack 球及 Caccioppoli 估计即可。最里面的盘由 MP2 的 $CQ$ 导数界。故在半径 $\delta< t_0$ 的盘内 $\int |j|\le C\delta$，且归一化磁场在该盘扣掉封顶的 $-\log\max(|y-p|,1/Q)$ 后一致局部有界。由此在全局取局部 $L^1$ 极限 $H$ 及 $j_0=-\nabla^\perp H$，并有
$$
        -\Delta H=2\pi Z_0-1,\qquad
        |j_0|\le C_b\quad(\operatorname{dist}(y,Z_0)\ge b).
$$
第一式用 (MZ2)–(MZ3)。第二式由远离点的固定小盘估计，对每个固定 $b>0$ 一致，因为可在各盘上分别扣去局部常数。由 (MZ7) 及覆盖，扣除各孤立对数奇性后的势在任意两处的差至多 $C+C\log(2+|y-y'|)$，近奇点处用调和延拓估计。更明确地，可取小 $b$，扣除各 $\log(b/|y-p|)_+$，所得函数与其 $\omega$ 平均相差有界。这一势与场在改为单位密度坐标后满足 F1 的分布方程，场为按一形式的拉回。

### MX3　带相位的有限替换

仍用磁长度坐标。令 $Z'$ 为从 $Z_0$ 删去有限多个点，再在别处补入相同数目的简单点。令 $j'$ 在某个紧集外等于 $j_0$，满足
$$
           {\rm curl}\, j'=2\pi Z'-1.
$$
允许它有非零散度。要求扣掉每个点的单位环流 $d\theta$ 后局部平方可积，在点旁余项有界。则
$$
       \lim_{\delta\downarrow0}
       \left(\tfrac12\int_{D\setminus\cup_{p\in Z'}D_\delta(p)}|j'|^2-
       \tfrac12\int_{D\setminus\cup_{p\in Z_0}D_\delta(p)}|j_0|^2\right)\ge0,       \tag{MX2}
$$
其中 $D$ 为包住改动区域、边界避开各点的任一充分大盘。

取光滑保向微分同胚 $\Phi$，紧支改动，送新点到旧点，在各新点旁恰为平移，其余共同点附近恒等。可沿逐条避点路径用局部平移流实现。令 $\phi^0$ 为一形式
$$
            j'-\Phi^*(j_0+A_0)+A_0 .
$$
它分布闭、紧支、局部 $L^2$，故为实值紧支 $H^1$ 函数 $\theta$ 的微分。可先对光滑紧支 $\theta$ 证明，用卷积逼近一般情形。事实上点附近 $d\theta$ 有界，卷积保持在更小邻域的一致界，故与 $1/r$ 的交叉项也收敛。

对有限参数的原场，只在 $D$ 内把 $P$ 换成 $e^{i\theta} P\circ\Phi$，保持 $A$。在移动的各小盘中，平移前后的模、势和标量梯度中仅含模的部分积分恰相同，磁项未动。

速度变成
$$
          \Phi^*v+\Phi^*A-A+d\theta .
$$
因此在平移小盘中，主角能也恰好对应，所剩交叉项和平方项由 (MX1) 与有界的一形式增量控制，半径 $\delta$ 内总量至多 $C_\theta\delta$。这里旧小盘可固定在极限位置，充分大参数时实际零点趋向其心，使用加倍半径估计即可。其余部分由 MX2 的强收敛给出 (MX2) 左侧的定半径表达式。先取参数极限，再令 $\delta\downarrow0$，由全域极小性即得结论。固定规范仅需在 $D$ 有效，因为试探在外圈恒等。改为单位密度坐标时，点数相同保证孔径缩放常数相消。

在单位密度坐标下，这也给出 (F6)。按 F5 的记号，$\mathbf v=-\nabla^\perp h$ 在大圆外闭且环量为零，有实势 $\vartheta=O(1/|x|)$，梯度 $O(1/|x|^2)$，可由径向积分取无穷处为零。用在半径 $R$ 内恒为一、$2R$ 外为零的光滑径向截断 $\chi$，以 $\chi\mathbf v+\vartheta\nabla\chi$ 替代远场扰动，得 (MX2) 的试场。平方尾误差趋零。与原场的交叉项中，
$$
   \int(-\nabla^\perp H)\cdot\vartheta\nabla\chi
                   =O\big((1+\log R)/R\big)
$$
由分部积分让切导数落在 $\vartheta$ 上，环带中 $\int |H|=O(R^2\log R)$。其余项按 F5 的混合项公式，此处 $q=0$，同一环上误差亦为 $O((1+\log R)/R)$。由此得 (F6)。

### MX4　方窗之间的比较

下文均取单位密度坐标。固定小 $b>0$，小于最小距离的充分小常数倍。为去掉恰好穿过边线的歧义，按局部方式定义测度
$$
          d{\cal W}_j=
       \tfrac12\left(|j|^2-\sum_{p\in\Lambda}
            {\bf1}_{|x-p|< b}|x-p|^{-2}\right)dx
                   +\pi\log b\sum_{p\in\Lambda}\delta_p .
$$
在任一单位盘全变差一致有界，因 $j=d\theta_p+O(1)$ 于各固定小盘。对与所有点间距有固定正下界的边线，该量与穿孔能的差至多为周长阶。对 F1 的截断也只差周长阶（冻结每个孔旁的权即可）。记 $W_j(L)$ 为边长 $L$ 的任意正方形上这张测度的质量，中心略写。

以下方窗均取边长 $L\ge1$。对同一极限场的任意两方窗，允许平移，恒有
$$
                  W_j(L)\le W_j^{\rm other}(L)+C L .                \tag{MX3}
$$
右侧也可换成任一固定的正方周期简单组的周期无散场，常数此时可依赖该组。具体将右侧场置入左侧方窗内部，在两个方窗边界之间留固定宽度环带。以下给出实现细节。

先把内外两条正方形边线各微调为一致 Lipschitz 的曲线，使它们避开各自点组固定小距离。一个具体方法是用同心方形的径向坐标，沿基准方周长记参数 $s$，另取径向增量 $\rho$，即将基准方边上的点乘 $1+2\rho/L$。在固定宽边带内此图和逆图均一致 Lipschitz，包括角点。取充分小的 $\epsilon_0$，对每个距原参数线不及 $2\epsilon_0$ 的点，在其 $s$ 参数左右 $2\epsilon_0$ 内把线抬高 $4\epsilon_0$，在左右 $4\epsilon_0$ 内线性回落。具体把 $|\rho|\le 6\epsilon_0$ 的点全列作候选，由分离知投影区间互斥，只对 $|\rho|<2\epsilon_0$ 者抬高。这样处理后切向迹有共同界。

内外基准边相距固定大常数 $D$，把环带沿径向分成 $O(L/D)$ 个与边长 $D$ 的方块一致双 Lipschitz 等价的胞，每个胞的基准弧长在 $[D,2D]$，角点可作端点。给内外边指定各自场的切向分量。沿径向公共边的环量按周向递推，使每个胞都有
$$
             m=\text{面积}+(2\pi)^{-1}\oint j_{\rm trial}
                       \in\mathbb Z .
$$
起始边取零，每条新边的有向积分取模 $2\pi$ 后的绝对值至多 $\pi$ 的代表，再均匀分给该边。最后自动相容，因环带合计的右端等于原外圈内的点数减去新内圈内的点数。此时 $m=\text{面积}+O(D)>0$，每胞可放 $m$ 个彼此及到边界都隔开固定正距离的点。

每胞先在各小盘放截断单位环流，余下旋度为有界函数、有给定边界切向迹，满足上式相容条件。解零均值 Neumann 问题再取旋转梯度即可，能量由 Poincaré 和迹估计一致控制（允许依赖固定 $D$）。在点旁余项由内部估计有界。拼接后切向迹相同故无面旋度，胞内穿孔能有共同上界。代入 (MX2)，再用固定宽边带全变差为 $O(L)$，得 (MX3)。

以每单位面积计，任意这类极限场有共同的最小密度 $w_0$，而且
$$
                |W_j(L)-w_0 L^2|\le C L .                            \tag{MX4}
$$
说明如下。由 (MX3) 与正方周期场的比较，上极限至多为周期最小密度。由 U7、E8 及 F4 的周期情形，该下确界为 $w_0=\pi(e_0+C_{0,2,1})/2$。反向也可直接将原窗周期化，外方取整数边长（改动小于二），把内侧原场封在固定宽度环带内，外方每条边的切向迹规定为零。上述构造逐字适用，因外方面积为整数。拼接得到周期场，它的能量不低于对应点组周期无散场的值。确实二者相差周期梯度及常数，标准零平均场与二者都正交，可在奇性附近先删孔，那里差为光滑场，奇性主部纯切向。这给下界 $w_0 L^2-CL$。最后对 (MX3) 的右端在越来越大的方窗中平均，或直接分割成边长 $L$ 的块并忽略最后一层，就给出同一速率的上界。可用半开方窗，边线选择只差 $O(L)$。

### MX5　应力及势的常数项

记 $E=\nabla H$ 为单位密度场，$j=-E^\perp$。记
$$
        S=\operatorname{pv}(E\otimes E-|E|^2 I/2),
$$
按各点周围等半径圆孔取极限。它在每个单位盘是有界的一级分布，因纯奇项的角平均为零，其余局部一致可积。取极小固定半径的光滑径向概率核 $\omega$。对任意正方形 $D_L$ 有
$$
                     \left|\int_{D_L} S*\omega\right|\le C L^{3/2}
                                      \qquad(L\ge1).                  \tag{MX5}
$$
在 MX4 的周期化构造中取整数 $L$，将胞平行四边形化，线性映射为 $U=\exp(tM)$，$M$ 对称无迹、模至多一。推送周期试场为一形式 $U^{-T}j$（在像点取值）。旋度仍合适。为使各点旁仍为标准奇性，加上局部实相位的梯度。以旧坐标 $x$ 计，给原相位加
$$
       \eta(|x-p|)\{\arg U(x-p)-\arg(x-p)\},
$$
其中角差取近零提升，$\eta$ 在小固定内圈为一，小盘外为零，盘相互不交。像坐标下核心正是标准环流加有界余项。

如此所得的每胞穿孔能关于 $t$ 二阶导绝对值至多 $C L^2$。在旧坐标固定小盘外，由矩阵及角修正的有界导数和总能量界直接成立。在相位已经完全修正的内盘，把像坐标的标准奇项单独积分，补偿后为
$$
              \tfrac12\int_0^{2\pi}\log(r_0/|U^{-1}e_\theta|)\,d\theta
$$
（$e_\theta$ 为径向单位向量，$r_0$ 为内盘半径）。导数在零处为零，因 $M$ 无迹；余项回旧盘后连同二阶参数导数都由 $C(1+1/|x-p|)$ 控制。故在零处取一阶导等价于用旧圆孔取主值。具体纯奇项对旧圆环的线性响应也为零，推送项因角平均与无迹性消失，角修正因沿圆周积分为零消失。对其余项可直接微分。可将修正小盘全部取在无散场内，含环带新点时取在胞内旋转梯度区。角修正的一阶项与旧场配对为零，由这些小盘内散度零和内孔纯切向奇性即得。于是形变能量导数为 $-\operatorname{pv}\int j\otimes j:M$，等于原窗 $\int (S*\omega):M+O(L)$。环带和卷积改变的边带主值均在完整小盘上作角抵消，其他部分能量 $O(L)$。

每个形变胞仍有周期无散场下界 $w_0 L^2$，此时用 U1 的一般周期版本。零处由 (MX4) 只高出 $O(L)$。取 $t=\pm L^{-1/2}$ 夹差商，即得 (MX5)。非整数边长用边带处理。

由 (F6) 对单点作无穷小等数移动，得每个点的正则势梯度恰为零。故分布意义下
$$
         {\rm div}\,S=2\pi\nabla H-\tfrac\pi2\nabla\Lambda .           \tag{MX6}
$$
在点外是 $\Delta H\nabla H$。内孔纯奇项在对向量测试 $\psi$ 分部时给 $\pi\,{\rm div}\,\psi(p)/2$，因径向应力为 $1/(2r^2)$，正则场为 $O(r)$ 故无其他余项。记 $F=H*\omega-\Lambda*\omega/4$，有 $2\pi\nabla F={\rm div}(S*\omega)$。

由此 $F$ 在全平面有界（选择一个加法常数）。取单位积分光滑紧支帽 $\rho$，记 $\rho_R(x)=R^{-2}\rho(x/R)$。对 $S*\omega$ 作尺度 $R$ 的任何固定光滑加权平均，(MX5) 给 $O(R^{-1/3})$，只需切成边长 $R^{2/3}$ 的正方形、各自冻结权并用卷积应力一致有界。应用于
$$
           R\partial_R(F*\rho_R)
             =-\nabla F*(x\rho_R)
             =-(2\pi)^{-1}(S*\omega):\nabla(x\rho_R)
$$
（末项表示收缩卷积），得 $O(R^{-1/3})$。空间梯度亦为 $O(R^{-1})$。

令 $R\to\infty$，尺度导数可积且空间梯度趋零，故收敛到同一个常数并有一致误差。再由 $\nabla F$ 一致有界可回到原函数。因点组分离，$\Lambda*\omega$ 有界，故去掉对数奇性的 $H$ 一致有界。这样 F5 的不等点数论证逐项适用，净变动 $q\ne0$ 时 F5 自然场的能量差确有 $\pi q^2\log R+O(1)$，而非仅有同阶无符号误差。任意附加调和场的代价也按 F5，得到 (F1)。由 (MX4) 分割圆盘为边长 $\sqrt R$ 的方窗，剩余带全变差 $O(R^{3/2})$，故圆窗能量密度趋于 $w_0$，由 (F5) 达到绝对最小。

### MX6　返回有限样品的任意大窗

对深部平移的极限场，固定 $b$ 的截断梯度在每个紧集上有一致界，且由点组唯一确定。确任意两个上述势的差全平面调和而有界。以点组局部收敛取极限，扣掉近源后的梯度由调和内估计局部一致收敛，因而 $\nabla H_b$ 在 $L^2_{\rm loc}$ 中连续。这里常数一致，因分离、覆盖、局部场界、环带构造及 (MX5) 中常数全都一致，势的加法常数可各自选择。

任一指定的扩大窗均匀取根的极限律平稳，由 MZ6 的局部紧性及边缘比例趋零即得。单位密度由 (MZ1) 及 $B/h\to1$，或由所有实现上一致的盘计数误差得出。它支撑在上述单点平移极限上，因为任意支撑点可用收缩的邻域及对角子列从原窗中选出，整窗有深度余量。故可配上前述唯一的场得联合平稳律。由 MX5 可把 $F$ 的大尺度平均极限定为零以固定平移等变的势。对每个实现用 (MX4) 和 (F2)，再作期望并放大窗，得到
$$
                w_0/\pi=(2\pi)^{-1}\mathbb E |\nabla H_b|^2
                                     +\log b-2I_b .
$$
这里平方期望按单位面积，点场距离小于 $2b$ 的异点项为零。由 F3 的频带下界，或由 F4 的截断有界势论证，令 $b\downarrow0$，即 $\mathcal E_0(X)\le e_0$。由 U1 反向不等式成立。再按 Z1–Z3 得所述有条件结晶与匹配。以上不把先取固定窗口极限后的均匀性当作有限样品上整窗能量的定量误差率。

也可直接检验这里的零频条件。以单位积分紧支光滑测试 $\psi_R=R^{-2}\psi(\cdot/R)$，对 $\sigma_b*\Lambda-dx$ 用截断场分部，对 $\Lambda$ 配上 $\psi_R-\sigma_b*\psi_R$，两项绝对值之和 $O_b(R^{-1})$。后一项用分离及测试梯度界，前一项用截断梯度有界。这排除中心化谱的零频原子。F4 中低频近似核作用到截断场时将梯度移到核上，由截断势有界得 $O_b(R^{-1})$。

## ME　原样品的局部能量密度

### ME1　真实涡量和变分能量

继续 MZ、MX 的磁长度坐标。记
$$
  e_Q=\tfrac12|D_A P|^2+\tfrac{Q^2}8(1-|P|^2)^2,\quad
  G=e_Q+\frac{(B-h)^2}{2h},\quad
  \mu={\rm curl}\,j+B/h,\qquad
  w_*=\frac{w_0}{2\pi}+\frac12\log\sqrt{2\pi}.
$$
这里 $G\,dy$ 恰为原 Gibbs 能量，$w_*$ 是背景旋度为一时的最小穿孔能密度，$w_0$ 的背景旋度为 $2\pi$。以 $U$ 表示 MZ2 归一化的正向标准单涡旋，定义
$$
  \gamma_*=\lim_{M\to\infty}\left\{\int_{D_M}
    \left(\tfrac12|\nabla U|^2+\tfrac18(1-|U|^2)^2\right)
                                      -\pi\log M\right\}.
$$
对任意放大倍数趋于无穷的方窗或固定有界 Lipschitz 域之放大 $D$，只要其最小深度除以 $\sqrt\ell$ 趋无穷，即有
$$
 \frac{\int_D G}{\ell |D|}\longrightarrow \frac12,\qquad
 \frac{2\pi\#(Z\cap D)}{|D|}\longrightarrow1 .                             \tag{ME1}
$$

若 $0\le\chi\le1$ 支于窗内，距边界超过某个固定常数时为一，Lipschitz 常数一致有界，则还有**不除以对数**的结论
$$
 \begin{aligned}
 \frac{1}{|D|}\left\{\int\chi e_Q-(\pi\ell+\gamma_*)\sum_{p\in Z}\chi(p)\right\}
       &\longrightarrow w_* ,\\
 \frac{1}{|D|}\int\chi\left\{G-\frac{\ell}2\,{\rm curl}\,j
                      -\frac{\ell}2+\frac{\ell^2}{8h}\right\}
       &\longrightarrow w_*+\frac{\gamma_*}{2\pi}.
 \end{aligned}                                                        \tag{ME2}
$$
不需要限制窗边长相对于 $\ell$ 的发散速度。保留电流项是必要的精度约定。仅凭周长阶的计数误差，在窗边长小于 $\ell$ 时不能把这项作为可忽略的边缘项。通过下文的局部 $L^1$ 界，若窗边长远大于 $\ell$，第二式中可删该项并改成硬窗。

### ME2　单核能量不遗失

写 $U(w)=F(r)e^{i\theta}$。常数 $\gamma_*$ 有限。确实在 $r\ge1$ 的环上减去 $1/(2r^2)$ 后，密度为
$$
        \tfrac12|F'|^2+\tfrac18(1-F^2)^2-(1-F^2)/(2r^2)
        \ge \tfrac12|F'|^2+\tfrac1{16}(1-F^2)^2-C/r^4 .
$$

为给上界，用半径 $2M$ 的盘作局部比较，取模为 $\min(1,r)$ 直到 $M$，然后为 $1-\lambda(1-F)$，其中 $\lambda$ 以正弦从零升到一，$|\lambda'|^2/(1-\lambda^2)\le C/M^2$。故外环模导数平方至多为原来的加 $C/M^2$，势能不增，角能至多 $\pi\log 2$。角取原角。极小性给内盘能量至多 $\pi\log M+C$。配合上述可积负部得极限，且无穷远的模梯度平方及势能尾积分趋零。

在任一指定深部零点 $p$，固定充分小的 $\delta$。沿任一参数序列取 MX2 的子列，平移使 $p$ 为原点，则
$$
 \limsup\left|\int_{D_\delta(p)} e_Q-\pi\log(Q\delta)-\gamma_*\right|
                         \le C\delta .                               \tag{ME3}
$$
先看下界。取大常数 $M$。由 MZ2，$D_{M/Q}$ 的能量趋于 $U$ 在 $D_M$ 的能量。在 $M/Q< r<\delta$ 用
$$
  e_Q\ge j\cdot d\theta-\tfrac12 f^2/r^2,\qquad j=v-Tv.
$$
速度 $v$ 的圆周积分为 $2\pi+O(r^2)$。由 (MZ3) 的二进分层，$\int|Tv|/r\le C\log^2(2+M)/M$。故环能至少为 $\pi\log(Q\delta/M)-C\delta^2-C\log^2(2+M)/M$，再令 $M\to\infty$。

上界用固定联络的局部极小性。在半径 $2\delta$ 的盘取径向规范，$|A|\le Cr$。内盘换成 $U(Qy)$ 乘常相位，由径向性其能量至多为 $\pi\log(Q\delta)+\gamma_*+C\delta^2+o(1)$。在 $\delta< r<2\delta$ 取实际相位与 $\theta$ 之差的实提升，减去其环平均 $c_Q$，把 $c_Q$ 用作内盘常相位。余下的实函数 $\psi_Q$ 由 MX2 满足
$$
       \|\nabla\psi_Q\|_2+\delta^{-1}\|\psi_Q\|_2
           \le C\delta+o(1),
$$
因为极限场减去单位环流一致有界。用从零升至一且梯度至多 $C/\delta$ 的径向截断乘上 $\psi_Q$，加回 $\theta+c_Q$。试探的角能至多 $\pi\log 2+C\delta+o(1)$。模在两个模之间用同一截断凸插值。由 MX2 与标准剖面的尾积分，模梯度和势能只花 $o(1)$，截断梯度项用两模都趋一。实际外环由已证下界的同一圆周论证至少花 $\pi\log2-C\delta^2-o(1)$。相减得 (ME3)，所有 $o(1)$ 均先固定 $\delta$。

还有
$$
               \int_{D_\delta(p)} r e_Q\le C\delta
                    \quad(1/Q\le\delta\le\delta_0).                  \tag{ME4}
$$
在 (MX1) 的各二进环上，$f\ge1/2$ 时用 MX2 的 $k$ 方程，在稍大环上测试，截断的梯度平方积分为常数量级，故环中总能量有一致上界。最内固定倍 $1/Q$ 盘用 MP2 即可。

### ME3　从固定盘到任意增长窗

对固定紧支 Lipschitz 测试 $\phi$，由 (ME3)、(ME4) 及 MX2，沿每个取到局部极限场的子列，
$$
 \langle D_Q,\phi\rangle\longrightarrow
   \lim_{\delta\downarrow0}
    \left\{\tfrac12\int_{\operatorname{dist}(y,Z_0)>\delta}
                   \phi|j_0|^2+\pi\log\delta\sum_{p\in Z_0}\phi(p)\right\},
 \quad D_Q=e_Q\,dy-(\pi\ell+\gamma_*)Z .                              \tag{ME5}
$$
这里 $Z$ 也记相应点测度。在各实际核盘中把测试冻结在实际零点只花 $O_\phi(\delta)$，圆心移动先在固定半径通过极限。对支于任意深部单位块的测试，左边绝对值一致受常数乘 Lipschitz 范数（含上确界）控制。否则固定小 $\delta$ 沿违例列用同一估计即矛盾。原正能量每单位块至多 $C\ell$。

对边长 $R\ge3$ 的固定正方形，取其示性函数与固定光滑紧支单位质量概率核的卷积作测试。右侧等于 $w_*R^2+O(R)$。确实仅在固定宽度边带内，它与 MX4 的局部测度计法有差，按每单位块有界，因为 $\int_{D_b}r/r^2<\infty$。将孔径及坐标同时除以 $\sqrt{2\pi}$ 后，穿孔能由 (MX4) 给出 $w_0 R^2/(2\pi)+O(R)$，还须每点加 $\pi\log\sqrt{2\pi}$。点数用 MZ6，得所述式子。

所以各此种方块的左侧均为 $w_* R^2+O(R)+o_R(1)$，最后一项在固定 $R$ 下随参数趋零，由反例取子列即知。以边长 $R$ 的网格铺满放大窗之内部，保留核支撑不碰边的块。卷积测试相加得一，除了宽 $O(R)$ 的窗边带。在此用光滑单位尺度分解和上述对偶界，其总误差除以面积在固定 $R$ 时趋零。再令 $R\to\infty$ 得 (ME2) 第一式。

最后利用恒等式
$$
 G-\tfrac{\ell}2{\rm curl}\,j-\tfrac{\ell}2+\tfrac{\ell^2}{8h}
       =e_Q-\tfrac{\ell}2\mu+\frac{(B-h+\ell/2)^2}{2h}.
$$
由 (MZ2)–(MZ3)，$\mu-2\pi Z=-{\rm curl}(Tv)$ 与 $\chi$ 配对后乘 $\ell$，每单位面积至多 $C\ell^3/Q=o(1)$。末项每单位块为 $O((1+\log^2\ell)/h)$。事实上由 (MT1) 及 (MZ5)，每个深部零点 $p$ 有 $B(p)=h+\ell/2+O(\log\ell)$，用固定小半径圆平均给下界。进而 (MX1) 和 MX2 在非核区的界给出 $|B-h+\ell/2|\le C(1+\log\ell+|\log\min(1,\operatorname{dist}(y,Z))|)$。于是 MZ6 和第一式给第二式。

对硬窗，去掉边层所花正能量至多为周长乘 $C\ell$，由 MX2 每单位块的 $\int|j|$ 亦有常数界。结合 (MT1) 及 $\ell/h\to0$ 即得 (ME1) 及长窗断言。

[RNS] 第 11 页第 1.4 节最后一问提出，把该文定理 3 型的点和能量均分推广到磁 GL。MZ、ME 在 $L\ll h\ll K^2$ 的上述深部窗口同时给出实际零点和局部重整化密度结论。第一式 (ME2) 剥离的是实际每核的能量，第二式给出含磁能和边缘电流的精确定心。没有声称覆盖平均场支撑的自由边界，或以同一证明处理所有第一临界场附近的窗口。

硬边界下次项确有障碍。取 $h=K$，$R=\ell^{1/3}$，$\tau=Q^{-1/2}$。取深部实际零点 $p$，以 $p-(R,R/2)$ 为共同左下角，作边长 $R\pm\tau$ 的方窗。大窗减去小窗含 $D_{\tau/2}(p)$，由 ME2 的下界积分至 $\tau/2$，其正能量至少 $\pi\ell/2-O(1)$。小窗总能量至多 $C\ell R^2$。故两个硬窗的单位面积 Gibbs 能量之差至少 $c\ell/R^2-C\ell\tau/R\to\infty$，统一减去仅依参数的常数不能给出同一个次项。

## MV　固定场强比全区间的真实涡旋计数

### MV1　结论

采用 (GB5) 的光滑有界样品与全局极小者，允许 $b$ 在 $(0,1)$ 的任意给定紧子区间内变化。写 $h=b\kappa^2$，$X=\sqrt h\,x$，放大域 $D=\sqrt h\,\Omega$，$a(X)=\sqrt h\,A(x)$，$\psi$ 同样以放大坐标表示。取
$$
                     m=h(\operatorname{curl}_X a-1).
$$
下述结论不使用平面晶格命题。存在常数 $R_0,C$，使对所有充分大的 $\kappa$，在距 $\partial D$ 至少 $R_0$ 的区域内成立以下各项。

1. 所有零点孤立。每个半径一的内盘中不同零点数及局部度绝对值之和至多 $C$，允许零度点。
2. 对此区域内每个半径或边长 $R$ 的圆盘或任意方向方块 $U$，用 $d_z$ 表示真实零点的局部绕数，则
$$
         \left|2\pi\sum_{z\in U:\,\psi(z)=0}d_z-|U|\right|
                         \le C(1+R).                                 \tag{MV1}
$$
开闭均可。特别地，每一个半径为某个固定常数的内盘都含**严格正度的孤立零点**。正度点中可取一致分离且在体区一致覆盖的网，尺度为原坐标的 $h^{-1/2}$。
3. 在距边界固定宽度以外的全部零点上，带符号度测度换回原坐标、再乘 $2\pi/h$，与面积的有界 Lipschitz 对偶距离为 $O(h^{-1/2})$。还可只保留正度点的若干单位度来得到同阶误差，见 MV6。

这里没有断言每个零点都简单或都是正度。区间不伸到 $b=0,1$。

### MV2　整平面极限的零集没有弧

由 (MT9)，$|m|\le C$。在放大域有
$$
 \operatorname{curl}a=1+m/h,\qquad
 j=\Im(\bar\psi(\nabla-i a)\psi)=-\nabla^\perp m .
$$
对任意一列距边界趋于无穷的中心，不作随机取样，平移到中心并选径向规范。取子列 $b\to b_*\in(0,1)$。由 GB3 的局部正则性论证，$(\psi,a,m)$ 在每个定盘上可同时取光滑极限 $(u,A_0,m_\infty)$，其中 $A_0=X^\perp/2$。具体地，$|D_a\psi|\le C$ 由 MP2 换算，固定盘上的 Poisson 规范、标量方程与磁场一阶方程交替提升正则性，再回到径向规范。$m_\infty$ 有界，$-\nabla^\perp m_\infty=\Im(\bar u(\nabla-iA_0)u)$，并没有把它作为极限联络的旋度，后者恒为一。

由于仅改变标量的紧支扰动也被允许，$u$ 对所有紧支 $H^1$ 扰动局部极小，其能量为
$$
         \int b_*|(\nabla-i A_0)u|^2+\tfrac12(1-|u|^2)^2 .
$$
这里只比较有界区域上的差值，适用性由局部光滑收敛和紧支逼近得到。$u$ 不恒为零。否则用 $e^{-|X|^2/4}$ 的大盘光滑截断作小振幅试探，其磁动能除以平方范数趋一，二次变分严格负。由标量方程的解析椭圆正则性，$u$ 实解析。

若有零弧，由 MR1 的局部首谐波论证，非孤立零集为局部有限图，每一顶点均为偶数价。这里首谐波只用方程的 Laplace 主部及解析性。此图必使补集不连通。事实上取一条光滑边内部点和一条在该处横穿边的短线段。若两端在同一补分支，可在补集中接回，得到只横交图一次的闭路。取分段线性一般位置闭路并在自交处分解成简单闭路，至少一条与图的交数为奇数。然而每条简单闭路内的截断图是有限图，内点全偶价，截断端点总数必偶。矛盾。

任选一个补分支 $U_0$，令 $\eta_R$ 在半径 $R$ 内为一，在 $R^2$ 外为零，中间随 $\log r$ 线性。仅在 $U_0$ 上以 $e^{i\pi\eta_R}$ 乘 $u$，所得 $u_R$ 是允许的局部 $H^1$ 竞争者，因分段边界迹为零，有限顶点可去。相位的一阶项由极小性为零（以实参数乘 $\pi\eta_R$ 后微分），故
$$
          0\le E(u_R)-E(u)=b_*\pi^2\int_{U_0}|u|^2|\nabla\eta_R|^2
                              \le C/\log R.
$$
因此仅在 $U_0$ 变号的极限函数仍对每个紧支扰动极小。确实任一固定扰动及其能量差在 $R$ 充分大后已与极限函数上的完全相同。该极限函数也实解析，与 $u$ 在另一补分支相同却在 $U_0$ 相反，矛盾。故极限零集离散。此处仅用在整个平面退回相位的对数代价趋零，不能把有界样品的任意一条零弧直接当作闭圈。

### MV3　任意单位盘的零点计数

说明为何局部光滑收敛足以排除一个退化极限零点分裂成无界多个真实零点。取极限零点为坐标原点，乘常相位并选坐标 $(x,y)$ 使 $U=\Re u$ 的首项是次数 $m_0\ge1$ 的非零调和多项式，其零线均非竖直。记 $V=\Im u$。由 $x^{-m_0}U(x,xt)$ 在 $x=0$ 的 $m_0$ 个单实根，有
$$
        U(x,y)=q(x,y)\prod_{j=1}^{m_0}(y-x\,t_j(x))
$$
其中各因子解析且 $q(0,0)\ne0$。确由隐函数定理先得 $t_j$，再依次沿图作解析除法，每次其余图除原点外仍是零点，最后由首项确定单位因子。因极限零点孤立，各 $V_j(x)=V(x,x t_j(x))$ 均非恒零。乘积 $\prod_j V_j$ 属于解析函数芽理想 $I=(U,V)$，因为模 $V$ 时可将每个因子换为 $V_j-V$，各可被 $y-x t_j(x)$ 整除。于是某个 $x^q$ 属于 $I$，此处 $q$ 另指正整数。又 $y^{m_0}$ 模 $U$ 可被 $x$ 整除，故 $y^{m_0 q}\in I$。特别，商空间维数至多 $D_*=m_0 q^2$。

假设沿某一列有 $N=D_*+1$ 个相异公共零点 $z_0,\ldots,z_{N-1}$ 同时趋于原点。将它们的点值泛函限制到次数至多 $N-1$ 的多项式空间。它们线性无关（投影到分开这些点的一条轴上做一元插值）。在其张成的对偶子空间取正交规范基，使用固定系数内积，沿子列取极限仍得 $N$ 个独立泛函。

对任意 $C^N$ 收敛列 $f_i\to f$，有相同节点值的次数至多 $N-1$ 的多项式，可选使系数趋于 $f$ 的 $N-1$ 阶 Taylor 多项式。具体取
$$
  \sum_{j=0}^{N-1}\int_{[z_0,\ldots,z_j]}
      D_{w-z_0}\cdots D_{w-z_{j-1}} f_i .
$$
这里 $w$ 为多项式的自变量，积分按标准重心单形参数，体积 $1/j!$，即使节点共线也照此定义。余项恰为以 $[z_0,\ldots,z_{N-1},w]$ 积分的 $N$ 阶相同式，代入任一节点时为零。这一公式可由逐次把末顶点 $w$ 换成 $z_j$ 得到。两次积分之差沿末顶点间线段求导积分，末顶点的重心系数正好是把其权重拆为两个权重的 Jacobian。系数极限由积分中的全部点趋于零立即可见。

现在取 $f_i$ 为相应序列的实部、虚部分别乘任意固定解析函数后求和，节点值全为零。因此 $N$ 个极限泛函都消去 $I$ 中任意函数的该阶 Taylor 多项式。把这些理想元素截到此阶后所在子空间的余维至多 $D_*$，因为从函数芽到截断多项式的映射满射。矛盾。

若沿距边界趋无穷的单位盘存在无界多个零点，先取光滑极限。极限在闭盘中只有有限个零点，盘内原零点必须趋近该有限集，于是某一极限零点必聚集任意多相异原零点，已排除。若零点中有一段弧则同样违背此计数。因此存在固定宽度和固定上界，适用于全部充分大的参数及在该宽度内侧的单位盘。否则同时令宽度、上界及参数下限趋于无穷便得反例列。

### MV4　相位增量与磁通

在每一条长至多一的无零直线段上，只要离边界超过某个固定宽度，必有
$$
             \left|\int_{\rm segment}
                      \big(d\arg\psi-a\big)\right|\le C .              \tag{MV2}
$$
若不然，取距边界趋无穷且左端无界的反例，平移起点，选取向的收敛子列。用 MV2 节的光滑规范极限。极限函数在极限方向整条单位线段上不恒零，故有一个固定实投影在这条线段上为不恒零的一元解析函数。其零点有限且有限阶，端点亦然。由光滑收敛及 Rolle 定理，各实际单位线段上的同一投影的零点数一致有界。其间相位落在开半圆，净增量绝对值至多 $\pi$。局部规范中 $a$ 有界，得矛盾。同样论证适用于任一固定形状的单位圆弧。

用足够小的无边界零点正方形围住单个孤立零点，(MV2) 及有界旋度给该点局部度绝对值的一致上界。结合 MV3 可得所有单位盘的总变差界。对边界无零的方块 $U$，由相位环量及 Stokes 公式
$$
        2\pi\sum_{z\in U}d_z
         =\int_U(1+m/h)+\int_{\partial U}(d\arg\psi-a) .
$$
右端第二项按边长切成单位段，总量至多 $C(1+R)$，且 $|U|/h\le|\Omega|$。边界过零点时稍微内缩、外扩再取极限即可。圆盘用单位直角网格的内方块并集近似，取网格平移避开零点，外边总边长 $O(1+R)$。边缘宽度有界的带仅需 $O(1+R)$ 个单位盘覆盖，由总变差界得到 (MV1)。这里及下文把统一宽度放大固定常数以容纳上述轻移和覆盖。特别地，每个半径足够大的固定盘内都有正度零点。取距边界至少 $R_0$ 的正度点的极大一分离子集，在更内侧即得固定覆盖半径。

### MV5　还可选到严格磁场峰

实际上每个上述类型的充分大固定内盘中都能找到一个磁场局部峰，且它是首谐波严格正向的零点。这里给一条独立于计数的证明。

首先对实际解和 MV2 的极限解，统一记电流的流函数为 $m$，即 $j=-\nabla^\perp m$，记联络旋度为 $q$，分别等于 $1+m/h$ 和 $1$，二者均严格正。若在模 $f$ 非零处有局部峰，则
$$
                  \operatorname{div}(f^{-2}\nabla m)=q
$$
立即矛盾。零点处用径向规范及实解析局部代表，实际解的解析性同 MR1。若标量首项是 $c w^l+d\bar w^l$，则 $m-m(0)$ 的 $2l$ 次项是 $-(|c|^2-|d|^2)r^{2l}/2$。局部峰只需再排除 $|c|=|d|$。在这个退化情形，转相位使首项为 $C r^l\cos l\theta$，$C>0$。流函数的 $2l+1$ 次项也必须为零。按 MR6 的径向电流论证，虚部的 $l+1$ 次项消失。其 $l+2$ 次项除一个同次调和式外，恰为
$$
             -\frac{C l q(0)}{4(l+1)}r^{l+2}\sin l\theta .
$$
这是由于虚部方程在 $l$ 次只取到 $q(0)\partial_\theta(Cr^l\cos l\theta)$。再以角向电流取圆周平均，得
$$
        \langle\partial_r m\rangle
        =\frac{C^2 q(0)}4\left(1+\frac{l^2}{l+1}\right)r^{2l+1}
                            +O(r^{2l+2}) ,
$$
与局部峰矛盾。故峰为严格峰，且是孤立、局部度为 $l$ 的零点。

若有半径趋无穷的内盘不含局部峰，按 MV2 抽取整平面极限。再在整平面上平移到有界 $m_\infty$ 的趋上确界序列，取第二次光滑局部极限。可用对角列直接从原内盘中抽取这些平移，保持每个新中心离该盘边界的距离仍趋无穷。所得极限仍非正常且在原点有峰，按上项该峰严格。于是某个固定小圆上的值严格低于中心值，原列在相应小盘内也必有局部峰，矛盾。这个论证还允许在该小圆上保持恒正的标量模下界和严格向上的中心磁场差。换言之，存在共同的 $R_*,c_*>0$，每个这样的 $R_*$ 内盘内含一子盘，子盘半径在 $[c_*,1]$，边界模至少 $c_*$，绕数为正，且某内点的磁场高出边界最大值至少 $c_*$。否则取半径趋无穷、容差趋零的违例，第二极限峰周围小圆的固定容差即给矛盾。这里的磁场差按 $m=B-h$ 计算，不是放大后联络旋度的差。

### MV6　整体误差和局部抵消

令 $Z$ 为距边界至少 $R_0$ 的全部真实零点。对于原样品上的任意 Lipschitz 测试 $\phi$，有
$$
  \left|\frac{2\pi}{h}\sum_{z\in Z}d_z\,\phi(z/\sqrt h)
                     -\int_\Omega\phi\right|
                   \le \frac{C}{\sqrt h}\|\phi\|_{\rm Lip}.           \tag{MV3}
$$
这里范数含上确界。取避开零点的平移方格，边长取固定且足够大的 $s$，保留闭包在所述体区内的全部格子。未覆盖的带宽至多固定常数，面积为 $O(\sqrt h)$，由单位盘计数，未覆盖的 $Z$ 在其中的总变差也是 $O(\sqrt h)$。若必要先增加 $R_0$ 一个固定宽度。将每格的测试值换成中心值，在未归一化的和与积分上误差为 $O(\sqrt h)\|\phi\|_{\rm Lip}$。由 MV4 的环量公式逐格求和，$m/h$ 项总量为 $O(1)$。每条内部公共边的环量只乘两个中心的测试值差，按 (MV2) 及 $O(h)$ 条边，总贡献为 $O(\sqrt h)\|\phi\|_{\rm Lip}$。外缘边只有 $O(\sqrt h)$ 条。除以 $h$ 得证。

由 (MV1)，每个保留格子总度为正。把负度的每一个单位在本格内与一个正单位配对并一同舍去，带内余项亦舍去。配对距离至多 $\sqrt2s$，总配对数 $O(h)$。故可在 (MV3) 中改用整数权 $0\le n_z\le \max(d_z,0)$，右端仍为同阶。这是单位度的选择，不必把一个多重涡旋当作多个不同位置。

### MV7　以整球为单位的正度选择

还有一个保持每球完整绕数的版本。给定任意固定 $\rho>0$，存在 $c_\rho>0$，可选两两不交的内部开盘，放大半径至多 $\rho$，每条边界上 $|\psi|\ge c_\rho$，每球总度为严格正整数。用这些盘的中心和总度替代 (MV3) 中的 $z,d_z$，仍有同阶误差，常数可依赖 $\rho$ 和既定的 $b$ 区间。

先取固定整数 $M$，使每个 MV2 的整平面极限在半径四的盘中至多有 $M$ 个零点。此界可由 MV3 节的同一论证在这些极限上再用一次局部紧性得到，因为它们的任何局部光滑极限仍可对角地从原序列取得。给定小固定 $\xi>0$，存在 $c_\xi>0$ 和固定体区宽度，使每个半径二的体区盘内满足 $|\psi|\le c_\xi$ 且两两相距至少 $\xi$ 的点至多 $M$ 个。否则令阈值趋零，极限会有 $M+1$ 个不同零点。

取 $4M\xi<\min(1/4,\rho)$。在一个充分深但仍为固定宽度的闭体区取上述低模集的极大 $\xi$ 分离网，初始半径 $2\xi$，碰到闭盘相交就将两个盘换成一个包含它们的盘，半径为两半径之和。每个成盘至多合并了 $M$ 个初始盘。否则第一次超过时至多 $2M$ 个，半径至多 $4M\xi$，故它们的中心都在同一半径二的体区盘内，矛盾。仅用完全在取网体区内部的成盘，其边界上 $|\psi|>c_\xi$，因为低模点均已由初始开盘覆盖。原取网体区再向内退固定距离后的全部零点都被它们包住。每个成盘度绝对值有固定上界 $D$。

约定将各盘总度赋给它的中心。由统一半径及总变差估计，这个带符号测度仍满足 (MV3)。再以充分大固定边长 $s$ 的格子划分，按盘心归格。只用闭包在足够深体区的格子，忽略的带内总变差仍是 $O(\sqrt h)$。每个格子总度 $n_j$ 仍严格正，因为与真实总度之差只涉及格边固定宽度带，按单位盘界为 $O(s)$。用同一格子的正度盘作选择，不能拆分一个盘的绕数。

在包含样品的边长 $O(\sqrt h)$ 的方框里按逐行折返次序遍历全部格子，跳过不保留者，所得中心路径总长为 $O(h)$。使每个前缀的目标总度减选中总度保持在 $[0,D]$。具体地，若已有差额 $e$，在下一格依次取正度盘直到下一个会使该格选中度超过 $n_j+e$，或取尽。前一种情形新差额小于等于 $D$，后一种不超过 $e$，因为全部正度盘总度至少为 $n_j$。换成格心测试后，以前缀分部求和，误差至多
$$
                  C D(1+h/\sqrt h)\|\phi\|_{\rm Lip}
$$
且未归一化。换回盘心的费用同 MV6。得所称正度盘版本。

[CK] 第 6 页定义 1.2 固定边界阈值 $1/2$。这里的 $c_\rho$ 并不保证达到该值，尤其 $b$ 接近一时不能套用该定义。该文定理 1.3 在小 $b$ 对正度球测度给出 $r(b)+o_\epsilon(1)$ 的归一误差，此处只用该文定理的球测度结论比较。上面的点计数取真实零点的绕数，区分于电流涡量。

## MU　固定场强比下的磁场分布与展宽

### MU1　样品内增长窗的二阶场

沿用 GB2、GB3 的全部输入及场强区间，特别需要 AB1 的平面前提。取 (GB5) 的任一全局极小者，固定 $b$，令 $\kappa\to\infty$。对照 MT 的归一化，
$$
 K=\sqrt2\,\kappa,\qquad h=b\kappa^2,\qquad
 X=\sqrt h\,x,\qquad a(X)=\sqrt h\, A(x),\qquad
 B(x)=h\,\operatorname{curl}_x A(x) .
$$
把标量仍记作 $\psi(X)$，定义放大域上的磁场差
$$
            m(X)=B(x)-h=h(\operatorname{curl}_X a-1).
$$
由 (MT9)，$\|m\|_\infty\le C_b$。用 $p_b$ 表示 (GB6) 的标量三角支，胞面积 $2\pi$，$A_0(X)=X^\perp/2$。相应零均值磁场 $M_b$ 由
$$
   -\nabla^\perp M_b=\Im(\bar p_b\,(\nabla-i A_0)p_b),\qquad
   \langle M_b\rangle_{\rm cell}=0                                   \tag{MU1}
$$
唯一确定。确实该电流因标量方程无散，且因平移周期性和六重旋转协变性平均为零。六重对称取在格点中心，最低能级三角模板绕该点旋转只改规范和常相位，(GF9) 的唯一性把此性质传给完整支。故有这样的光滑周期原函数。它不恒定，否则电流为零，在标量不为零的小盘上相位梯度会等于旋度为一的 $A_0$。

令 $E=E_\kappa$ 为 GB3 允许的任意增长方窗或整个放大样品，记 $m_E=|E|^{-1}\int_E m$。在 $E$ 中均匀抽取中心，经过 GB3 的居中和规范处理，在任意固定盘上
$$
                (\psi,a,m-m_E) \quad\text{到}\quad
               (p_b,A_0,M_b) \text{ 的共同轨道的 } C^k
               \text{ 距离依概率趋于零}.                            \tag{MU2}
$$
磁场跟随同一个平移和旋转，无额外独立的随机加常数。因而对任意连续实函数 $F$，
$$
  \frac1{|E|}\int_E F(m-m_E)\longrightarrow
                          \langle F(M_b)\rangle_{\rm cell}.          \tag{MU3}
$$
这里的中心化只减去每个给定窗的一个平均值。GB3 中的 $\operatorname{curl}_X a-1\to0$ 本身并不确定乘 $h$ 后的分布。

### MU2　旋转平均之前的压力控制

以下 $D=\nabla_X-ia$。由磁场方程及 (MT6)，
$$
 \begin{split}
   -\nabla^\perp m&=\Im(\bar\psi D\psi),\\
   \operatorname{div}\left(S+\left(m+\frac{m^2}{2h}\right)I\right)&=0,\\
   S_{ij}&=\Re(\overline{D_i\psi}D_j\psi)
        -\left(\tfrac12|D\psi|^2+\frac1{4b}(1-|\psi|^2)^2\right)\delta_{ij}.
 \end{split}                                                        \tag{MU4}
$$
这里把原应力除以 $h$。由 MP2，$S$ 在整个放大域上一致有界。三角支上的 $S$ 是周期张量，胞均值为
$$
            S_0=-\frac{1}{4b}\langle(1-|p_b|^2)^2\rangle_{\rm cell} I,
$$
因为六重旋转使胞均值各向同性。此值与所取轨道元无关。

固定要证明的 $k$。按 GB3 的概率收敛，在任意所取序列上可取 $r=r_\kappa\to\infty$ 足够慢，$r$ 与 $E$ 线性大小的比值趋零，且 $E$ 内除了相对面积趋零的中心外，半径 $r$ 的整盘落在 $E$ 内并有局部 $C^{k+2}$ 拟合误差至多 $r^{-k-6}$，并且电流及其到 $k$ 阶的导数、应力的零阶误差都至多 $r^{-2}$。后两项也可在固定盘上以连续性直接纳入对角选择，故不要求随半径的统一收敛速率。这是对正整数半径及各自误差逐级取阈值。以半径 $r$ 的盘平均记作上标 $[r]$。由 (MU4) 第一式，在同一好中心的整盘上，$m$ 与所选三角元的 $M_b$ 的差减去其中心值后，$C^k$ 范数为 $O_b(r^{-1})$。在大盘内以整胞铺盖，仅边缘宽度有界的一圈未配对，故 $M_b$ 的盘平均为 $O_b(r^{-1})$，$S$ 的盘平均为 $S_0+O_b(r^{-1})$。因此已证 (MU2) 中将 $m_E$ 改成依中心变化的 $m^{[r]}$ 时的结论。

为把每中心各自的加常数确定到同一数值，将 $E$ 平移、旋转和等比例缩到固定的单位方块或原样品 $\mathcal O$。张量同时作坐标旋转。每个内域紧集上最终盘平均都有定义，而且
$$
      S^{[r]}-S_0\xrightarrow{L^2_{\rm loc}(\mathcal O)}0,\qquad
      \operatorname{div}\big(m^{[r]} I+R_\kappa\big)=0,\qquad
      R_\kappa=S^{[r]}-S_0+(m^2)^{[r]} I/(2h)\xrightarrow{L^2_{\rm loc}}0.
$$
第一项由好中心结论与坏中心上有界性得出。第二项在分布意义下由 (MU4) 平均得到。为避免边缘处未定义，可把原函数先在 $E$ 外延为零，式子只在离边缘超过一个平均半径处使用。

取子列使 $m^{[r]}$ 有弱星极限，其分布梯度为零，故由连通性为某个常数 $c$。实际上强 $L^2$ 收敛。令 $w=m^{[r]}-c$。对每个光滑紧支 $\chi$，$\chi w$ 和 $w\nabla\chi$ 在整平面 $H^{-1}$ 中趋零，因为它们支集固定、弱 $L^2$ 趋零，低频用 Fourier 变换逐点收敛，高频用有界 $L^2$ 范数。又
$$
             \nabla(\chi w)=w\nabla\chi-\operatorname{div}(\chi R_\kappa)
                                      + R_\kappa\nabla\chi
$$
也在 $H^{-1}$ 中趋零。Fourier 变换遂给 $\|\chi w\|_2\to0$。由一致有界性，去掉任意薄的边带后即得整域强收敛。平均过程对总均值的影响至多为边带相对面积乘固定常数，故同一子列上 $m_E\to c$。再由任意子列都可如此抽取，得到
$$
                     \frac1{|E|}\int_E |m^{[r]}-m_E|^2\to0 .
$$
于是 (MU2) 成立。为证 (MU3)，先将左端换成 $F(m-m_E)$ 的半径 $r$ 盘平均再作空间平均。边缘代价仍趋零。由上述好盘拟合及加常数控制，除相对面积趋零的盘心外，整盘上的 $m-m_E$ 一致接近某个 $M_b$ 轨道元。对有界值域使用 $F$ 的一致连续性及周期胞平均即可。

### MU3　磁场展宽及外场平均

写 $\sigma_\Phi(X)=|\Phi(X/\sqrt{2\pi})|^2$，取与支对应的最低能级模板。它满足 $\langle\sigma_\Phi\rangle=1$，$\langle\sigma_\Phi^2\rangle=b_\triangle$。由 (GF9)、(GF17) 的单胞强展开，在局部规范下
$$
          p_b=\sqrt{(1-b)/b_\triangle}\,\Phi(X/\sqrt{2\pi})
                                       +O((1-b)^{3/2}) .
$$
对最低能级，$(D_1+iD_2)\Phi=0$（使用当前缩放与 $A_0$）给电流等于模平方的旋转梯度的一半。因此
$$
 M_b=\frac{1-b}{2b_\triangle}(1-\sigma_\Phi)+O((1-b)^2),
 \qquad
 \left\langle M_b^2\right\rangle_{\rm cell}
  =\frac{b_\triangle-1}{4b_\triangle^2}(1-b)^2+O((1-b)^3).            \tag{MU5}
$$
这给 (MU3) 中方差极限的首项。极限先固定 $b$ 令 $\kappa\to\infty$，再取 $b\uparrow1$。该式由单胞电流展开得到，增长窗的方差一致性还用了 (MU2)。

对整个样品还可确定依外场比例弱平均的中心偏移。记 $\mathcal E_\kappa(b)$ 为 (GB5) 的最小值除以 $\kappa^2|\Omega|$，记 $\bar m_\kappa(b)$ 为该样品上的 $m$ 平均。在 (GB5) 中把优化变量换成联络 $b\kappa^2 A$，优化类与 $b$ 无关，则 $\mathcal E_\kappa(b)-\kappa^2 b^2$ 为仿射函数的下确界。故在几乎每个 $b$，对任何取到者
$$
                      \mathcal E_\kappa'(b)=-2\bar m_\kappa(b).
$$
由 (MT9) 可在 GB2 区间的任意紧子区间一致控制右端。由 GB3 对整样品的典型收敛、MP2 的有界性和 (MT9)，先以固定盘对能量密度作平均，再扩大盘。边缘比例趋零，好盘内的极限为周期胞均值，磁项由 (MT9) 在归一化后消失，故有 $\mathcal E_\kappa(b)\to \tfrac12+g(b)$。因而
$$
  \bar m_\kappa \overset{*}{\rightharpoonup} -g'/2
        \quad\text{在每个这样的紧子区间的 }L^\infty\text{ 中}.          \tag{MU6}
$$
对紧支光滑函数分部积分，再用一致有界性及稠密性即可。这个平均不能直接改为每个固定 $b$ 下的点态极限。(MU2)–(MU5) 的中心化版本对每个固定的合格 $b$ 都成立，不需要该弱平均。
