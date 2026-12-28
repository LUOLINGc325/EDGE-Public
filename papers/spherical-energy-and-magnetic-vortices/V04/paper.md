# 第四卷　能量分配、弱耦合与大绕数

## DK　全二型区的阈值曲率和能量分配

### DK1　同一个曲率下界适用于所有绕数

采用 (JT1)、JA、DV。以材料变量 $x=\sqrt s$ 为横轴，写
$$
 H_n(x)=\frac{I_n(x^2)}{2\pi n},\quad
 H_\infty(x)=\beta_{x^2}=\inf_{n\ge1} H_n(x),\qquad x\ge1 .
$$
$H_\infty$ 是热力学真空阈值。这里不以单核代替未确定的阈值。任意固定 $D>1$，有常数 $c_D>0$ 对所有 $n\in\mathbb N\cup\{\infty\}$ 同时成立。对 $1\le x< y\le D$，
$$
 \begin{aligned}
 H_n(y)-H_n(x)&\ge c_D(y-x),\\
 H_n(x)/x-H_n(y)/y&\ge c_D(y-x),\\
 H_n((1-t)x+ty)&\ge(1-t)H_n(x)+tH_n(y)+c_Dt(1-t)(y-x)^2,\quad 0\le t\le1.
 \end{aligned}                                                       \tag{DK1}
$$
各函数均为 Lipschitz。因而在全部二型区，真空阈值严格上升，相对正常态临界场 $x/2$ 的比值严格下降。对同一阈值取凹函数的左右斜率，所有切线以上述一致二次量严格分离。结论不排除斜率跳跃。$x=1$ 的一致估计从右侧传入，不要求每个自对偶多核都给同一个右导数。

### DK2　形状分量不能消失

先固定有限 $n$、$1< x\le D$，取 JA 的有限个取到分支，次数可带符号，代数和为 $n$。以下场积分是各分支平面的积分之和。记
$$
 \rho=|P|^2,\quad T=1-\rho,\quad K=\tfrac12\int|D_A P|^2,\quad
 M=\tfrac12\int B^2,\quad V=\tfrac18\int T^2,\quad E=K+M+sV.
$$
由尺度驻值和标量方程，
$$
 M=sV,\qquad K=\tfrac{s}{4}\int T\rho,\qquad E=\tfrac{s}{4}\int T .
$$
这里先在标量方程中用截断后的标量作测试，截断为半径趋于无穷的径向帽，与场相乘。交叉项由 $|P|\le1$、帽的梯度 $L^2$ 一致有界及环带动能趋零而消失，$T\rho\ge0$，故 $\int T\rho$ 有限且有中式。再用 $T=T\rho+T^2$。对 $s=1$ 正一度自对偶单核用星号记量，$\theta=2M_*/\pi$ 严格在零一之间。在空间按 $x^{-1/2}$ 缩放此单核，$K$ 不变，两个其它分量各为 $xM_*$，由次可加性
$$
 E\le n\pi(1+\theta(x-1)).
$$
另一方面自对偶分解及 Cauchy 不等式给
$$
 K\ge\pi n-\tfrac12\int B T\ge\pi n-2M/x .
$$
于是
$$
 K/E\ge\frac{x\pi n/E-1}{x-1}
       \ge\frac{1-\theta}{1+\theta(x-1)}.                             \tag{DK2}
$$
这一界在 $x$ 接近一时不退化。取到分支即使有相反的绕向也可一起计算。

令 $Q=\int T^2\rho$。下面的关键是
$$
 Q\ge c_D E .                                                        \tag{DK3}
$$
由 JU2 开头的最大原理与局部估计，$0\le\rho\le1$，$|B|+|\nabla T|\le C_D$ 一致于每一分支。这些估计只用参数上界和 $s\ge1$，不需要 JU 的特殊反例序列。取实截断 $\chi(T)$ 在 $T\le1/4$ 为一，$T\ge1/2$ 为零，$0\le\chi\le1$。在 $T<1/2$ 上用
$$
 \operatorname{div}(\rho^{-1}\nabla B)=B,\qquad
 v=-\nabla^\perp B/\rho,\qquad
 \Delta f=f|v|^2-\tfrac s2 Tf,\quad f=|P|.
$$
以 $\chi^2 B$ 测试第一式并吸收交叉项，得
$$
 \int\chi^2(B^2+\rho|v|^2)\le C_D\int_{\{1/4\le T\le1/2\}}1\le C_D Q .
$$
无穷远可先加截断，边项由有限能消失。以 $\chi^2$ 测试第三式，$\nabla f$ 在过渡带一致有界，故 $\int\chi^2 T\rho\le C_D Q$。此处无穷远项亦消失，因固定分支在盘外 $\nabla f\in L^2$，常倍半径环带截断的梯度 $L^2$ 一致有界。其余 $T\ge1/4$ 处 $T\rho\le4T^2\rho$。这给 $K\le C_D Q$，再用 (DK2) 即证。特别 $2M/E=s\int T^2/(4E)$ 也有一致正下界。

### DK3　先缩放再放松模长

从 $x$ 换到 $y\in[1,D]$，按长度因子 $\sqrt{x/y}$ 缩放所有分支，并将原坐标的标量乘以有界且有正下界的实 $w$（$w^2-1\in H^1\cap L^\infty$），联络除缩放外不变。写 $r=y/x$，用原来的标量方程分部，所得能量恰为
$$
 K+2rM+\tfrac12\int\rho|\nabla w|^2
    +\tfrac{sr}8\int\rho^2(w^2-1)^2
    -\tfrac{s(r-1)}4\int T\rho(w^2-1).                               \tag{DK4}
$$
这里交叉项由以 $(w^2-1)P$ 测试得到。取 $w^2=1+tT$，$|t|\le1/2$，它保持绕数，各项可积。前两项之后的两个非负项之和至多 $C_D t^2 E$，因 $|\nabla T|\le2|D_AP|$。末项是 $-x(y-x)tQ/4$。取 $t=\epsilon_D(y-x)$，由 (DK3) 选固定足够小的 $\epsilon_D>0$，总能量较单纯缩放再降至少 $c_D(y-x)^2 E$。分支间用次可加性，故
$$
 H_n(y)\le H_n(x)+p_x(y-x)-c_D(y-x)^2,\qquad
 p_x=\frac{2M}{2\pi n x},\qquad H_n(x)-x p_x=\frac{K}{2\pi n}.          \tag{DK5}
$$
取不同的取到分拆，$p_x$ 未必相同，但它与右端截距均有一致正下界及有限上界。$H_n(1)=1/2$，由 DK2 上界和自对偶下界有右连续。以中间位置为基点向两端应用 (DK5)，得强凹性。由 $y$ 向 $x$ 比较得单调下界，由 $x$ 向 $y$ 比较再除以 $y$ 得比值下界及 Lipschitz 上界，端点按连续传入。所有常数一致，下确界保留 (DK1)，证毕。

还可保留没有统一化的二次系数。若 $1< x< D$，在 (DK4) 取 $w^2=1+(y-x)z$，其中 $z$ 为各分支上的光滑有界紧支实函数。记
$$
 \mathcal Q(z)=\int(\rho|\nabla z|^2+s\rho^2 z^2),\quad
 \mathcal B(z)=\int T\rho z,\quad
 \mathcal C(U)=\frac{s}{8}\sup_{\mathcal Q(z)>0}
                      \frac{\mathcal B(z)^2}{\mathcal Q(z)} .
$$
由 Cauchy 不等式 $\mathcal C(U)\le\int T^2/8$，用 $T$ 的截断逼近与 (DK3) 得 $\mathcal C(U)\ge c_D E$。对 $z$ 优化实倍数可得
$$
 \liminf_{y\to x}
 \frac{H_n(x)+p_x(y-x)-H_n(y)}{(y-x)^2}
 \ \ge\ \frac{\mathcal C(U)}{2\pi n}.                               \tag{DK6}
$$
只须对每个固定试函数取极限再作上确界，不交换极限与极值。该式给出从极小场直接读取阈值弯曲程度的单侧保证。

### DK4　两个观测量确定其余能量的极小者

设单个平面场（此处未要求驻值）有正绕数 $n$。写
$$
 k=\frac K{2\pi n},\qquad m=\frac{\sqrt{MV}}{\pi n},\qquad
 C_n(m)=\inf\{k:\ \deg=n,\ \sqrt{MV}=\pi n m\}\quad(m>0).
$$
二者在空间伸缩下不变。固定两个正值 $M,V$ 也有同样的 $C_n$，因为满足乘积后可以再伸缩。从此把 $H_n(x)=I_n(x^2)/(2\pi n)$ 延至 $x>0$。有
$$
 H_n(x)=\inf_{m>0}(C_n(m)+xm),\qquad C_n(m)\ge H_n(x)-xm.            \tag{DK7}
$$
确将场伸缩到 $M=x^2V$，其归一化能量恰为 $k+x m$。$M=0$ 与好圆的通量极限矛盾，$V=0$ 则标量模为一，整盘有实相位提升，绕数零。无须假定 $C_n$ 在整个区间凸。

记
$$
 m_*=\frac{2M_*}{2\pi},\qquad m_n=\frac{M_{*,n}}{\pi n},
$$
其中 $M_{*,n}$ 是自对偶 $n$ 核重合的磁能。$m_*=m_1$。以下所有等号形状都允许再作空间伸缩以及平移、旋转和规范。若反射则同时共轭并给联络变号。

* $m_*\le m\le m_n$ 时 $C_n(m)=1/2-m$。取到者恰为具有该 $m$ 的自对偶解。在 $n>1$ 时，除左端不取到外每一点均取到，右端只许全部重合。
* $m>m_n$ 时存在唯一 $0< x<1$ 使 $H_n'(x)=m$。有 $C_n(m)=H_n(x)-xm$，取到者恰为一型参数 $s=x^2$ 的唯一共心极小轨道。
* 对每个 $0< m< m_*$ 有唯一 $x>1$ 使 $H_1^\prime(x)=m$，且 $C_1(m)=H_1(x)-xm$，等号轨道为该参数的正单核。若 $x^2$ 还在 DH 两段之一，则每个 $n>1$ 均有 $C_n(m)=C_1(m)$ 且不取到。后者包括充分小的正 $m$ 及 $m_*$ 的某个左邻域。

**斜率的证明。** 在 $0< x<1$，JT 的唯一性与严格结合紧性使得 $H_n$ 可微，导数是取到者的 $m$。具体地，邻近参数的极小者在固定参数处是极小化序列，因能量有界，JT6 给出分量收敛。用 (DK7) 以两端极小者相互比较夹住差商即可。导数连续，且严格递减。后者可用 (DK4) 对该固定非平凡极小者取足够小的非零 $t$ 得到严格切线分离，只需 $Q>0$，不需 (DK3) 的一致常数。

当 $x\uparrow1$，这些极小者径向，趋于重合自对偶 $n$ 核，故 $H_n'(1-)=m_n$。为说明紧性，写 $q=n-a$，$q(0)=n$，$q\ge0$ 递减，$f$ 递增。固定 $n$ 时 $\int r(1-f^2)^2$ 有界，故 $f\to1$ 一致于远端。由 $\int q^2f^2/r$ 及 $q$ 的单调性，$q$ 在远端也一致趋零。在原点 $n-q=O(r)$ 由磁能界，极限 $f(0+)=0$ 由角动能。环上弱紧性及一维紧嵌入给出保度极限，能量极限为 $\pi n$，因为配方和共心试场从两侧夹逼。下半连续迫使各分量收敛，自对偶唯一性确定极限。$n=1$ 时以上论证适用于任意正的参数极限，在 $x>1$ 用 [Mu1]、[MuR] 的径向极小者，严格斜率同理。

还需 $H_n'(0+)=+\infty$。$H_n(0+)=0$，试场可取 $a=n\min(r^2,1)$，$f$ 在单位盘为零，在 $1< r< R_0$ 按 $\log r/\log R_0$ 上升，再取一。每个 $R_0$ 先由 (DK7) 伸缩到 $M=x^2V$，故 $\limsup_{x\downarrow0}H_n(x)\le1/(2n\log R_0)$。先令 $x$ 下降再令 $R_0$ 趋大。若导数有界，径向极小者可缩放至 $M=2\pi n^2$，此时 $V$ 有界而 $K\to0$。角动能和 $a(r)\le nr$ 使模在 $(0,1/2)$ 趋于零，径向动能迫使模在每一固定环也趋零，与 $V$ 有界矛盾。故斜率从无穷大降到 $m_n$。$H_1'(\infty)=0$ 由 (JL1) 的对数增长和凹性得出。

**取到与不取到。** 在自对偶点，$M=V$，$m$ 正比于 $\int T^2$ 除以度数。由 (JM2) 及等号分类，其上端为 $m_n$，下确界为 $m_*$，$n>1$ 时不取左端。将固定相异的 $n$ 个点按同一比例从零放大到无穷，JM3 的紧性和质量守恒给出积分的连续性。因此中间值全取到。(DK7) 在 $x=1$ 的等号按自对偶配方等价于缩放后自对偶。对其它两段，取 $x$ 的极小场即达下界，若只知 $H_n=H_1$ 且高绕数不取到，则用彼此远离的单核。

为把最后一句及自对偶左端解释为**精确乘积约束**下的上界，可从略小的单核乘积 $m'< m$ 出发，让 $m'\uparrow m$，用相应径向单核。截断并粘贴 $n$ 个副本前使 $M=V$，截断误差取小到乘积仍不足。再在不交的真空小盘内只给联络加一个紧支光滑一形式，补足磁能。给定任意增加量 $\Delta M>0$，取有非零旋度的紧支一形式，在半径 $\sigma$ 的盘内用 $c A_0(\cdot/\sigma)$，使 $c^2\int|\operatorname{curl}A_0|^2/2=\Delta M$。新增 $K=O(\sigma^2\Delta M)$ 可任意小，$V$ 不变，次数不变。故不只是闭包意义下的下界。若原约束取等，缩放后必给 $I_n(x^2)$ 的取到者，等号结论随之成立。

### DK5　极大与极小乘积的两个匹配阶

一致于所有正整数 $n$，有
$$
 \begin{aligned}
 (2 n C_n(m))^{-1}
   &=\log m+\log\log m+O(1) &&(m\to\infty),\\
 C_n(m)&=\tfrac12\log(1/(2m))+\gamma_{\rm JL}/(2\pi)-\tfrac12+o(1)
                                                    &&(m\downarrow0).
 \end{aligned}                                                       \tag{DK8}
$$
$\gamma_{\rm JL}$ 指 (JL1) 的常数。第二式由 DK4 后一段及 (JL1) 作切线变换。确下侧可直接代 $x=1/(2m)$，上侧在实际支撑点 $x(m)\to\infty$ 将 $\frac12\log x-mx$ 用其全局上界替换。

证明第一式。$m_n<1/2$ 因共心核的动能为正。故大 $m$ 时可用 DK4 的径向极小者，伸缩至 $M=2\pi n^2$，此时 $V=\pi m^2/2$。由 $a(r)\le nr$，在 $0< r< b_0=1/2$ 有 $q(r)\ge n/2$，故
$$
 K/\pi\ge\int_0^{b_0}(rf'^2+n^2 f^2/(4r))\,dr
       +\int_{b_0}^R r f'^2\,dr
 \ge\tfrac n2 f(b_0)^2+\frac{(f(R)-f(b_0))^2}{\log(R/b_0)}
 \ge\frac{f(R)^2}{\log(R/b_0)+2/n}.
$$
因 $f$ 递增，$1-f(R)^2\le2m/R$。取 $R=m\log m$ 得 $(2n C_n)^{-1}\le\log m+\log\log m+C$。反向用 DK4 的对数试场，它有 $M=2\pi n^2$，$K=\pi/\log R_0$。由 $t=\log(R_0/r)$ 代入，$V\asymp R_0^2/\log^2 R_0$，因环上 $1-f^2=(t/\log R_0)(2-t/\log R_0)$，而面积权为 $2\pi R_0^2e^{-2t}dt$。故可由连续性取 $V=\pi m^2/2$，这时 $\log R_0=\log m+\log\log m+O(1)$，即得另一侧。所有常数均与 $n$ 无关。

### DK6　任意物理乘积的高绕数极限

以下不需要中段的单核阈值猜想。$m>0$ 固定，则
$$
 C_\infty(m):=\lim_{n\to\infty}C_n(m)
       =\sup_{x\ge1}(H_\infty(x)-xm)_+ .                            \tag{DK9}
$$
对 $0< m<1/2$ 去掉正部后唯一的最大点记为 $x(m)$，于是 $C_\infty'(m)=-x(m)$，在该开区间局部 Lipschitz 连续。$m\ge1/2$ 时 $C_\infty=0$，$m_*\le m<1/2$ 时为 $1/2-m$。在 $0< m< m_*$ 内若有一段开直线，恰对应 $H_\infty$ 在某个 $x>1$ 处的斜率跳跃，直线的斜率为 $-x$。此陈述不假定跳跃实际存在。

**证明。** 只需处理上界。把所有正绕数的 $(m,k)$ 点加入向右、向上的闭象限后取闭包，记为 $\mathcal A$。这里 $k$ 为纵坐标。该集凸，因同时缩放至 $M=V$，将每个场在好圆处截成有限核试场，再按总绕数比作不交复制，两个坐标就按此权重平均，整比稠密。截断不会丢掉所需的下边界，具体如下。如果起始场未截模，则先截模可同时减小 $k,m$，上闭性足够。对于有界模，按 DV5 的好圆外封，三项积分都趋于原值。所有这些场的归一化能量支持值为
$$
 \inf_{\mathcal A}(k+xm)=
 \begin{cases}
 H_\infty(x),&x\ge1,\\
 x/2,&0\le x<1.
 \end{cases}
$$
后一行下界由 $K+2x\sqrt{MV}\ge x(K+2\sqrt{MV})$。反向在半径 $2\sqrt n$ 的盘内取 $P=0$、$B=1/2$，盘外取 $n\,d\theta$ 联络，将模在宽一的环带从零接到一，角相位为 $n\theta$。此时 $K=O(\sqrt n)$、$M=V+O(\sqrt n)=\pi n/2$，即得。另有 $\inf_{\mathcal A}m=0$ 由 DK4。分离定理和上闭性表明不可能有其它方向的限制，故 $\mathcal A$ 的下边界是 (DK9) 的右侧，记为 $C(m)$。它在 $m>0$ 有限连续。

固定 $m'< m$，取一个有限核试场，其乘积坐标小于 $m$，纵坐标至多 $C(m')+\epsilon$。对任意大绕数 $n$ 按该场的度数带余除法作复制，余数加固定的单核试场，全部预先缩放到 $M=V$。两坐标均只偏离第一场 $O(1/n)$。按 DK4 的真空小盘改动把乘积精确补至 $m$，$k$ 增量任意小。这给沿**全部**整数的上界。令 $\epsilon\to0$、$m'\uparrow m$ 即可。

当 $m<1/2$，由 $x=1$ 得严格正值，(JL1) 保证最大点有界，(DK1) 保证唯一。对两点 $m,m'$ 用各自最大点交叉比较并利用强凹性，得
$2c_D |x(m)-x(m')|\le |m-m'|$，只需把最大点限制到局部共同的 $[1,D]$。差商夹逼给导数。$H_\infty'(1+)=m_*$，因 JU 在一的右邻域给 $H_\infty=H_1$。由最大点的左右导数判据即得所有线性段的描述。

还可读出热力学阈值的分量。对固定 $x>1$，任取度数趋于无穷且 $k+x m\to H_\infty(x)$ 的序列，每个 $m$ 的极限值必在
$[H_{\infty,+}'(x),H_{\infty,-}'(x)]$，因为其直线从上方支撑 $H_\infty$。反向所有这些数都能以高绕数场实现，按 (DK9) 取确切乘积即可。若 $H_\infty$ 可微，且未作伸缩的实际能量也达到该值，则每度的磁能与势能均分别收敛，因为
$$
 \frac{E_s}{2\pi n}-(k+x m)=\frac{(\sqrt M-x\sqrt V)^2}{2\pi n}.
$$
在不可微点，左右极限之间的组合可用分离的样品实现，这并不声称单个连通极小态实现所有组合。

## DW　弱耦合与大绕数的联合极限

### DW1　三个尺度

采用 DK 的乘积 $m=\sqrt{MV}/(\pi n)$，$n\ge1$。材料变量 $x=\sqrt s$，联合变量 $z=nx$，写
$$
 T_n(z)=I_n((z/n)^2)/\pi,\qquad F_n(m)=2n C_n(m).
$$
本章讨论 $x\to0$，不固定正耦合。以下所有极小值都允许非径向竞争者，使用 JT 的一型全类极小性来选取径向代表。主要结论是：

1. $z\downarrow0$，令 $L=\log(1/z)$，有
$$
 T_n(z)^{-1}=L-\log L+c_n-\gamma_E-\tfrac12+o(1),\qquad
 m_{\rm opt}\sim\frac1{2z L^2}.                                    \tag{DW1}
$$
这里 $\gamma_E$ 是 Euler 常数，$c_n$ 是下一节的内区常数，可由带误差的双侧变分界确定。误差一致于全部 $n$，$0\le c_n\le C/\sqrt n$。$m_{\rm opt}$ 是在该耦合下极小场的乘积。
2. $n\to\infty$，$z$ 留在正半轴紧子集。极小值及其一阶导数局部一致收敛到单一自由边界问题的解，磁通的有效支撑为半径确定的圆盘。公式见 DW5。
3. $z\to\infty$ 且 $z/n\to0$，有
$$
 T_n(z)=z+\tfrac43\sqrt z+o(\sqrt z).                                \tag{DW2}
$$
三个尺度覆盖所有 $x\to0$ 的序列，按联合变量取子列即可。

### DW2　内区常数

沿用 DK5 的伸缩 $M=2\pi n^2$，写 $b=1-a/n$，联络为 $a(r)d\theta$，标量为 $f(r)e^{in\theta}$。则
$$
 \int_0^\infty b'^2\,dr/r=2,\quad
 \int_0^\infty r(1-f^2)^2\,dr=2m^2,\quad
 K/\pi=\int_0^\infty(rf'^2+n^2 b^2 f^2/r)\,dr.                     \tag{DW3}
$$
取 $t>1$，令 $A_n(t)$ 是下列积分之下确界的倒数，
$$
 \int_0^t (r g'^2+n^2 b^2 g^2/r)\,dr .
$$
在局部绝对连续函数中取极小，$0\le b,g\le1$，$b$ 非增，$b(0)=1$，$b(t)=0$，$\int_0^t b'^2\,dr/r\le2$，$g(0)=0,\ g(t)=1$。把 $b(t)=0$ 这一个限制去掉，所得倒数记 $\bar A_n(t)$。原点处条件按极限解释。则
$$
 0\le A_n(t)-\log t\ \uparrow\ c_n,\qquad
 \bar A_n(t)-\log t\ \downarrow\ c_n,\qquad
 |A_n(t)-\log t-c_n|+|\bar A_n(t)-\log t-c_n|
     \le \frac C{n\log t}\quad(t\ge C).                             \tag{DW4}
$$

**证明。** 取 $b=(1-r^2)_+$、$g=(\log r)_+/\log t$ 得第一个非负界。硬端条件下向外延长一段对数插值，$b$ 取零。自由端条件下切到较小半径，余段只留径向动能。两次都用
$\min_v(v^2/A+(1-v)^2/B)=1/(A+B)$。内段端值若非一，可先截到不超过该值再归一，端值零直接用非负性。故两差具有所述单调性。由约束得 $b(r)\ge(1-r)_+$；此处及下文取 $r>0$。在 $r_0=1-\eta$，$0<\eta<1$，内段费用至少 $n\eta g(r_0)^2$，由平方配方积分。于是
$\bar A_n(t)-\log t\le -\log(1-\eta)+1/(n\eta)$。取 $\eta=1/(2\sqrt n)$ 得一致上界 $C/\sqrt n$。

对自由端的近极小者可取费用不超过 $2/\log t$，则在 $[t^{7/8},t]$ 上 $g\ge1/2$，用径向动能的 Cauchy 不等式。角动能给 $b(t)\le C/(n\log t)$。令 $\lambda=1/(1-b(t))$，以 $(b-b(t))/(1-b(t))$ 代替 $b$，并将两个函数的自变量区间从 $[0,t]$ 伸长到 $[0,\lambda t]$。新的 $b$ 满足磁约束，新的动能不增加。故自由端的倒数至多硬端在不超过 $t\exp(C/(n\log t))$ 处的倒数。由单调性与对数差先得两极限相等，以及自由端误差。对硬端在 $t$ 处的误差，在 $t\exp(-2C/(n\log t))$ 处再用一次刚才的比较，得 (DW4)。硬端的近极小者还可使磁约束恰取等号。若不足，只把 $b$ 的支撑按比例收缩至积分取等，补零，动能不会增加。

### DW3　乘积定理的常数项

令 $J=\log m$。对 $m\to\infty$，一致于 $n\ge1$ 有
$$
 F_n(m)^{-1}=J+\log J+\log2-\gamma_E+c_n+\tfrac12+o(1).             \tag{DW5}
$$

**下侧能量估计。** 用 DK4 的极小代表，取 $t=\sqrt m$，$\lambda=1/(mJ)$。把 $\lambda^2\int r(1-f)^2$ 加到动能中。因 $0\le f\le1$，
$$
 \lambda^2\int r(1-f)^2
    =\tfrac12\lambda^2m^2+O\left(\lambda^2\int r(1-f)^3\right)
    =\tfrac1{2J^2}+O(J^{-5/2}).
$$
末步是二维插值 $\int|u|^3\le C\|\nabla u\|_2\|u\|_2^2$，用 (DW3)、(DK8)。也可把 $|u|^2$ 沿两坐标轴积分导数后相乘积分，得 $\|u\|_4^2\le C\|u\|_2\|\nabla u\|_2$ 再用 Cauchy 不等式。

内段只留动能，给出 $f(t)^2/\bar A_n(t)$。外段去掉角动能。以 $u=1-f$，最小延拓为 $u(t) K_0(\lambda r)/K_0(\lambda t)$，由方程及分部验证，外段费用为 $(1-f(t))^2/D_\lambda(t)$，其中
$$
 D_\lambda(t)=\frac{K_0(\lambda t)}{\lambda t K_1(\lambda t)}
 =\log\frac{2}{\lambda t}-\gamma_E+o(1).
$$
这是修正 Bessel 函数在零处的标准展开，$K_0(v)=-\log(v/2)-\gamma_E+O(v^2|\log v|)$、$vK_1(v)=1+O(v^2|\log v|)$。对 $f(t)$ 极小化并用 (DW4)，得到
$$
 F_n(m)\ge\frac1{J+\log J+\log2-\gamma_E+c_n+o(1)}
               -\frac1{2J^2}+o(J^{-2}).
$$

**上侧与约束的精确实现。** 取 $t$ 上硬端费用倒数 $A=A_n(t)+o(1)$ 的试场，磁约束取等。内段 $f=vg$，$v=A/(A+D_\lambda(t))$，外段 $b=0$，$1-f=a_0K_0(\lambda r)$，其中
$$
 a_0=\frac1{\lambda t K_1(\lambda t)(A+D_\lambda(t))}.
$$
令 $\lambda$ 在 $[1/(2mJ),2/(mJ)]$ 变化。其间 $a_0\sim J^{-1}$ 一致成立。内段 $\int r(1-f^2)^2$ 至多 $t^2/2=o(m^2)$。外段
$$
 \int_t^\infty r(1-f^2)^2\,dr
   =\frac{2 a_0^2}{\lambda^2}(1+o(1)).
$$
因 $\int_0^\infty r K_0(r)^2\,dr=1/2$（微分 $r^2(K_0^2-K_1^2)/2$），三、四次幂在同一权重下也可积。用连续性可选 $\lambda$ 精确实现 (DW3)，且 $\lambda mJ\to1$。动能等于
$$
 \frac1{A+D_\lambda(t)}-\lambda^2\int_t^\infty r(1-f)^2\,dr
 =\frac1{J+\log J+\log2-\gamma_E+c_n+o(1)}-\frac1{2J^2}+o(J^{-2}).
$$
两侧取倒数得 (DW5)。

### DW4　斜率匹配

由 (DK7)，$T_n(z)=\inf_{m>0}(F_n(m)+2zm)$，在 $x=z/n<1$ 时由径向极小者的乘积 $m=m_{\rm opt}$ 实现。按 DK4，$m>m_n$。取试值 $z^{-1/2}$ 即知 $T_n(z)\to0$ 一致于 $n$。必有 $m_{\rm opt}\to\infty$，因为在 $m\ge m_n$ 的区间 $F_n$ 非增（用 DK4 的支撑线），在足够大但固定的 $m_0$ 有 $F_n(m_0)$ 一致正下界。

现在令 $J=\log m$。对固定 $a>1$ 比较 $am,m/a$，用 (DW5) 两次相减即得
$$
 \frac{\log a}{a-1}+o(1)\le 2zm J^2
               \le\frac{\log a}{1-1/a}+o(1).
$$
令 $a\downarrow1$ 得 $2zmJ^2\to1$。因此 $J=L-2\log L-\log2+o(1)$。在 (DW5) 加回 $2zm$ 再取倒数，对常数项的贡献为 $-1$。得 (DW1)。

### DW5　过渡区的自由边界

在物理极径 $r$ 取 $y=xr$，仍记 $f,b$ 为新变量的函数。$x=z/n<1$ 时，
$$
 T_n(z)=\min\int_0^\infty
 \left(yf'^2+n^2 b^2 f^2/y+z^2 b'^2/y+y(1-f^2)^2/4\right)\,dy .       \tag{DW6}
$$
端值为 $(f,b)(0)=(0,1)$、$(f,b)(\infty)=(1,0)$。取径向极小者，$f$ 递增，$b$ 递减。对 $R>0$ 令
$$
 P(R)=\min_{u(R)=0,\ u(\infty)=1}
          \int_R^\infty y\left(u'^2+(1-u^2)^2/4\right)\,dy .
$$
取非负 $u$，记解为 $u_R$。定义
$$
 \mathcal J(z)=\min_{R>0}\{2z^2/R^2+R^2/8+P(R)\}.                    \tag{DW7}
$$
极小半径 $R(z)$ 唯一，由
$$
 R(z)^2u_{R(z)}'(R(z))=2z
$$
确定。$T_n\to\mathcal J$ 在 $(0,\infty)$ 的任意紧区间上为 $C^1$ 收敛。若 $z_n\to z>0$，(DW6) 的极小场在每一远离零的紧区间上一致趋于
$$
 b_0(y)=(1-y^2/R(z)^2)_+,\qquad
 f_0(y)=\begin{cases}0,& y\le R(z),\\ u_{R(z)}(y),&y>R(z).\end{cases}
$$
并且 $f_n',b_n',1-f_n^2$ 分别在权重 $y,1/y,y$ 的全半轴 $L^2$ 强收敛，角动能趋零。这里 $f_n,b_n$ 用各自的 $x_n$ 缩放。

**外部标量问题。** 截到 $[0,1]$ 并作局部弱极限，有限能保证远端趋于一。确在每个远端单位区间上，振幅和与一的均方差均由能量除以距离控制。极小者在开区间严格在零一之间，由常微分方程及唯一初值，
$$
 (yu_R')'=-yu_R(1-u_R^2)/2 .
$$
故 $u_R'>0$，边界处亦严格。唯一性可将变量换为 $u^2$，径向动能为凸的平方除以正变量，势能严格凸，近端用极限解释。也可比较两个正解的比。尾部 $1-u_R$ 及导数指数小，由在远端与 $Ce^{-c y}$ 比较和方程即可。换元 $y=R v$ 后，只有势能带 $R^2$，紧性及唯一性给积分分量随 $R$ 连续，以相邻极小者夹住差商，故
$$
 P'(R)=\frac2R\int_R^\infty y(1-u_R^2)^2/4\,dy
       =R\left(u_R'(R)^2-\tfrac14\right).
$$
末式用 $[y^2(u_R'^2-(1-u_R^2)^2/4)]'=-2y(1-u_R^2)^2/4$。

$R u_R'(R)$ 非减。确设 $R_2>R_1$，在 $v\ge1$ 上记 $w_i(v)=u_{R_i}(R_i v)$。在 $w_1>w_2$ 的任意分量上，
$$
 [v(w_2 w_1'-w_1w_2')]'=
     v w_1w_2[R_2^2(1-w_2^2)-R_1^2(1-w_1^2)]/2>0 .
$$
左端原函数在分量左端非负（若为一处的共同零点则为零），故比值严格增加，不能在右端回到一，也不能在无穷远趋于一。故 $w_2\ge w_1$。这样 $R^2 u_R'(R)$ 严格增加，(DW7) 的目标两端趋于无穷，对 $R$ 求导得唯一半径条件。连续依赖与差商夹逼也给 $\mathcal J'(z)=4z/R(z)^2$。

**极限与分量。** (DW7) 的试场使 (DW6) 的角动能为零，给上界。在取下限的序列上，能量有界，单调性、局部紧性和 $1-b_n(y)\le C y$ 给极限。乘积项迫使 $b f=0$。又 $f(\infty)=1$，由势能及单调性得出。所以 $b$ 从一出发，在有限的 $R>0$ 第一次降到零，$f=0$ 至少到 $R$。磁能的 Cauchy 下界为 $2z^2/R^2$，取等只可能是所列抛物线。潜在的额外零区已经包含在 $P(R)$ 的比较类内。由下半连续性即得 (DW7)，逐项取等、唯一性和范数收敛给所有分量的强收敛。对任意 $z_n\to z>0$ 都成立，故值函数局部一致收敛。$T_n$ 在每个固定紧区间上最终可微且凹，差商夹逼及 $\mathcal J'$ 连续即得导数局部一致收敛。

(DW1) 一致于 $n$，故
$$
 \mathcal J(z)^{-1}=\log(1/z)-\log\log(1/z)-\gamma_E-\tfrac12+o(1)
                \quad(z\downarrow0).
$$
又 $\mathcal J(z)=z+\tfrac43\sqrt z+O(1)$ 于无穷远。确 $2R/3\le P(R)\le 2R/3+C$，下界用 $u'^2+(1-u^2)^2/4\ge u'(1-u^2)$，上界用 $u=\tanh((y-R)/2)$。而 $2z^2/R^2+R^2/8-z=(R^2-4z)^2/(8R^2)\ge (R-2\sqrt z)^2/8$，代入即可。仅由 (DW7) 的局部一致收敛还不能推出 (DW2)。

### DW6　向大联合变量的统一传递

令 $z\to\infty$、$x=z/n\to0$。取 $R=2\sqrt z$ 的硬分区试场，由上面的 $P(R)$ 估计有 $T_n(z)\le z+4\sqrt z/3+C$。令 $S=1-f^2$，$D=-zb'/y\ge0$。对实际径向极小者精确配方给
$$
 T_n(z)-z=\int_0^\infty y\left[
 (1-x^2)f'^2+(n b f/y-x f')^2+(D-S/2)^2\right]dy .                  \tag{DW8}
$$
交叉项合为 $z(b S)'$。所以
$$
 \int_0^\infty (y f'^2+n^2b^2 f^2/y+y(D-S/2)^2)\,dy\le C\sqrt z.
$$
固定 $0<\tau<1$，令 $r_\tau$ 为 $f(r_\tau)=\tau$ 的半径。由势能上界 $r_\tau\le C_\tau\sqrt z$。关键是 $z b(r_\tau)=o_\tau(\sqrt z)$。确对任意 $0< h\le1$，由角动能在 $[r_\tau,r_\tau+h]$ 的界，
$$
 \sqrt z\, b(r_\tau+h)\le C_\tau x/\sqrt h .
$$
由 $-zb'=yD$ 和最后的平方项在同区间上的界，
$$
 \sqrt z\, (b(r_\tau)-b(r_\tau+h))\le C_\tau(h+\sqrt h).
$$
取 $h=x$ 得所需结论。又
$$
 z(1-b(r_\tau))=\int_0^{r_\tau}yD\,dy
                  \le r_\tau^2/4+C r_\tau z^{1/4},
$$
所以 $\liminf r_\tau/\sqrt z\ge2$。在 (DW8) 只保留外侧 $[r_\tau,\infty)$，把最后平方展开并丢弃 $D^2$，负交叉项的绝对值至多 $z b(r_\tau)$。故
$$
 T_n(z)-z\ge
 r_\tau\sqrt{1-x^2}\int_\tau^1(1-u^2)\,du-o_\tau(\sqrt z).
$$
先取下极限再令 $\tau\to0$，证明 (DW2)。无须规定 $z$ 增大与 $x$ 下降之间的其它速率。

**界面形状。** 同一估计还给每个固定 $0<\tau<1$ 的 $r_\tau/\sqrt z\to2$。对 $\eta<\tau$，$r_\tau-r_\eta\le C_\tau$，因为在其间 $\int y S^2/4\le C\sqrt z+z b(r_\eta)$，并且 $S\ge1-\tau^2$、$r_\eta\ge\sqrt z$。结合刚才的下界给 $r_\eta/\sqrt z$ 的上极限，再令 $\eta\downarrow0$ 即可。在外侧 $[r_\eta,\infty)$ 保留
$y(\sqrt{1-x^2} f'-S/2)^2$，其积分除以 $\sqrt z$ 的上极限不超过
$4/3-2\int_\eta^1(1-u^2)du$。于是对任意固定 $\tau>0$，
$$
 \int_{r_\tau}^\infty |f'-(1-f^2)/2|^2\,dy\to0 .
$$
用 $r_\eta$ 的初值与一阶方程比较，在其右侧任意固定长度内一致趋于相应的双曲正切平移。特别对 $0<\eta<\tau<1$，
$$
 r_\tau-r_\eta\to 2(\operatorname{arctanh}\tau-\operatorname{arctanh}\eta).
$$
因此以 $r_{1/2}$ 为零点平移后的模在有界区间一致趋于
$\max(0,\tanh(t/2+\operatorname{arctanh}(1/2)))$。确右侧由上述比较给出，在预期起点更左处用单调性与任意小 $\eta$ 的水平半径夹逼，起点亦同。该极限描述弱耦合下的单侧界面，不把它与固定耦合的双场界面等同。

## DY　弱耦合过渡区的统一首修正

### DY1　从一维双组分界面到磁涡旋

采用 DW 的无量纲能量 $T_n(z)$、硬分区极小值 $\mathcal J(z)$ 和半径 $R=R(z)$。令
$$
 a=u_R'(R)=2z/R^2,\qquad l=R a,\qquad
 \eta=(2n)^{-1/2},\qquad \epsilon=R\eta,\quad h_0=l\eta,\quad Q=l^2\eta .
$$
在任意序列 $n\to\infty,\ x=z/n\to0$ 上，不限制 $z$ 的极限或相对速率，
$$
 T_n(z)=\mathcal J(z)-\mathfrak S Q+o(Q).                            \tag{DY1}
$$
特别地，DW2 的内核常数满足
$$
          \sqrt{2n}\,c_n\ \longrightarrow\ \mathfrak S .              \tag{DY2}
$$
$\mathfrak S>0$ 与材料无关。它由一维强竞争系统决定。这里出现的常微分方程是已知的相分离方程，见 Aftalion–Sourdis，*Interface layer of a two-component Bose-Einstein condensate*，arXiv:1509.08328，命题 1.1 的 (1.10)。本章独立给出变分常数和从磁涡旋到该方程的证明，不需引用轨道唯一性。所用两项近似中的主项为整个函数 $\mathcal J$，特别在 $z\to\infty$ 时不能随意用精度不够的两项式替换它。

令 $U,V$ 非负、局部 $H^1$，$U$ 非减、$V$ 非增，$U(0)=V(0)=H$，并令
$$
 \begin{aligned}
 \mathcal B(U,V)={}&
 \int_{-\infty}^0 (U'^2+(V'+1)^2+U^2V^2)\,dt\\
 &+\int_0^\infty ((U'-1)^2+V'^2+U^2V^2)\,dt,\\
 \mathfrak S={}&\sup_{\mathcal B<\infty}(4H-\mathcal B).
 \end{aligned}                                                       \tag{DY3}
$$
半轴上 $V(t)= -t+O(\sqrt{|t|}+1)$ 于左端，$U(t)=t+O(\sqrt t+1)$ 于右端。另一组分各趋于零，由单调性和乘积可积。左侧单取 $U'^2+H^2 U^2$ 即给 $H^3$，故上确界有限。取 $U=(t+H)_+$、$V=(H-t)_+$，则 $\mathcal B=2H+O(H^5)$，小 $H>0$ 给正值。

(DY3) 可以只用某个有限区间外弱组分为零、强组分斜率模为一的试函数。确在 $t=A\to\infty$，$A^3 V(A)^2\to0$，用 $[A/2,A]$ 上的乘积积分。令 $V$ 在下一单位区间线性降到零，$U$ 按斜率一延伸，代价为 $o(1)$。左端同理。有限段的中心高度允许任意固定非负值。

### DY2　外侧标量费用的统一估计

写 $P(r,h)$ 为 DW5 外部标量问题把 $u(r)=0$ 改为 $u(r)=h$ 的极小值，$P(r)=P(r,0)$，$l(r)=r u_r'(r)$。有
$$
 P(r)-2l(r)h\le P(r,h)
          \le P(r)-2l(r)h+C(1+r)h^2\qquad(0\le h\le1).               \tag{DY4}
$$
$l(r)$ 非减且 $l(r)/r$ 非增，
$$
 r/2\le l(r)\le C(1+r),\qquad
 P'(r)=l(r)^2/r-r/4 .
$$
第一单调性及最后一式见 DW5。第二单调性可把 $u_{r_1},u_{r_2}$ 向左平移各自半径后比较。若 $r_1< r_2$，则 $u_{r_1}(r_1+t)$ 是第二方程的上解，因为增加半径会使正的一阶导数项系数下降。具体地，记两平移解为 $w_1,w_2$，在 $w_2>w_1$ 的分量上
$[(t+r_2)(w_1w_2'-w_2w_1')]' >0$，与 DW5 同样的比值论证排除该分量。故 $u_{r_1}'(r_1)\ge u_{r_2}'(r_2)$。其余界随之成立。特别 $l(s)/l(r)$ 夹在一和 $s/r$ 之间。$R\le 2\sqrt z$，故 $\epsilon,h_0\to0$，且 $\epsilon h_0=x$、$R a^2\epsilon=Q$。

上侧以 $u_r$ 加上 $h$ 乘一个在边界取一、宽度一的平滑截断，按方程分部，余项至多 $C(1+r)h^2$。下侧，任一 $0< h<1$ 的解可写成某个 $u_b$ 在 $[r,\infty)$ 的限制，$0< b< r$。事实上 $u_b(r)$ 连续，$b\uparrow r$ 时趋零，$b\downarrow0$ 时趋一。后者因在 $[b,\sqrt b]$ 对数上升到一的试函数使 $P(b)\to0$。限制的极小性由反向粘合，唯一性由模方凸性。对 $h$ 改动时用上侧的边界测试和逆向测试，得 $P_h(r,h)=-2r u_b'(r)$。这里边界导数连续由紧性、方程和唯一性，或用上述表示取子列即可。由于 $yu_b'$ 递减，$r u_b'(r)\le l(b)\le l(r)$。积分得到 (DY4)，端点由连续性，$h=1$ 时亦可取常函数并用同一变分。

### DY3　交点不能逃逸

取 (DW6) 极小者。记 $r$ 为 $f(r)=z b(r)/r$ 的唯一交点，$h=f(r)$，
$$
 d_r=2z/r,\quad A_r=2z/r^2,\quad
 \mathcal H(r)=2z^2/r^2+r^2/8+P(r),\quad G(r)=\mathcal H(r)-\mathcal H(R)\ge0.
$$
有
$$
 \begin{aligned}
 \mathcal H'(r)&=(l(r)^2-d_r^2)/r,\\
 G(r)&\ge l^2\left(\log(r/R)+\tfrac12((R/r)^2-1)\right).
 \end{aligned}                                                       \tag{DY5}
$$
从 $R$ 向两边积分并用 $l(r)$ 单调即得。以下证明
$$
 r/R\to1,\qquad h=O(h_0),\qquad G(r)+D_-\le C Q,                     \tag{DY6}
$$
其中
$$
 D_-=\int_0^r\{y f'^2+n^2 b^2 f^2/y+(z b'+A_r y)^2/y\}\,dy .
$$
内侧磁能配方的常数与一次项恰为 $2z^2/r^2-2d_r h$。由内侧势能减去 $r^2/8$ 后的负部和外侧 (DY4)，并用硬分区上界，
$$
 G(r)+D_-\le 2(l(r)+d_r)h+\tfrac12\int_0^r y f^2\,dy,\qquad
 D_-\ge n b(r) h^2=\frac{2n}{d_r}h^3 .                              \tag{DY7}
$$
最后一步用 $b\ge b(r)$ 和动能平方配方。

若 $z$ 有界，则 $r$ 有界。否则沿 $r\to\infty$ 必有 $h\le z/r\to0$，故内侧势能发散，违背有界的硬分区试场上界。现在 (DY7) 最后一项积分至多 $r^2 h^2/2\le C l(r) h$，故
$$
 h\le C(l(r)+d_r)/\sqrt n,\qquad G(r)\le C(l(r)^2+d_r^2)/\sqrt n .
$$
这迫使 $r/R\to1$。若 $r\le(1-\nu)R$，用 (DY5) 可知 $G(r)\ge c_\nu d_r^2$。若 $r\ge(1+\nu)R$，在 $[r/(1+\nu/2),r]$ 上积分导数，由 $l(t)\ge (t/r)l(r)$ 且 $d_t/l(t)\le R/t$ 得 $G(r)\ge c_\nu l(r)^2$。两种都矛盾。于是 $d_r,l(r)$ 均与 $l$ 渐近相等，得 (DY6)。此论证包括 $z\downarrow0$ 时 $l$ 同时趋零的情形。

若 $z\to\infty$，由 DW5 的硬分区估计 $R\sim2\sqrt z$。DW6 给 $r_\tau\sim2\sqrt z$ 且 $z b(r_\tau)=o_\tau(\sqrt z)$，对每一固定 $\tau$ 最终 $r< r_\tau$。故 $h\to0$，$r=O(\sqrt z)$。又 $z b(r)=rh\le r$。按 DW6 积分 $D$ 到 $r$ 得
$z-r\le r^2/4+C r z^{1/4}$，故 $r/R\to1$。

这时不能以 $r^2 h^2$ 估计整个内区误差。取 $K=x^{-1/2}$。在 $z b/y\ge Kx$ 的部分，$\int y f^2$ 至多为 $K^{-2}D_-$。其余部分若不空，是末端区间 $[y_0,r]$。写 $J_0=\int_{y_0}^r y\,dy$，则
$$
 A_r J_0\le z b(y_0)+\sqrt{J_0D_-}\le K x r+\sqrt{J_0D_-}.
$$
因 $A_r\to1/2$，有 $J_0\le C(Kxr+D_-)$。于是
$\int_0^r y f^2\le o(1)D_-+C h^2 K x r$。代回 (DY7)，可吸收第一项，第二项至多 $C l h$。再次由三次项得 $h=O(h_0)$ 及 (DY6)。至此还得到对所有序列
$$
             \int_0^r y f^2=o(Q).                                  \tag{DY8}
$$
确有界 $z$ 情形用 $r^2h^2/Q=O(r^2\eta)$，无界情形用 $l\asymp r$ 及 $h_0\to0$。全体结论由子列原理成立。

### DY4　局部展开与极小值的下界

把 $y=r+\epsilon t$，在每个固定有界区间写
$$
 U_n(t)=f(y)/h_0,\qquad V_n(t)=z b(y)/(r h_0).
$$
有 $U_n(0)=V_n(0)=h/h_0$ 有界。以下给出量纲的细节，尤其是 $Q\to0$ 时的误差。记 $A>1$ 固定，$Y=r+A\epsilon$。由 $l(s)/l(r)$ 的夹逼和 $l\ge R/2$，
$$
 P(Y)-P(r)=A Q-(Y^2-r^2)/8+o_A(Q),\qquad l(Y)/l\to1 .               \tag{DY9}
$$
对 $y\in[r-A\epsilon,r+A\epsilon]$，动能和磁能在新变量下除以 $Q$ 后，三项各自的系数为
$$
 \frac yR U_n'^2,\quad \frac{r^2}{yR} U_n^2V_n^2,\quad
 \frac{r^2}{yR} V_n'^2 .
$$
在内侧的 $D_-$ 中末项改为
$\frac{r^2}{yR}(V_n'+A_r y/(ar))^2$，平移项趋于一。各系数局部一致趋于一，利用了 $\epsilon h_0=x$。

对负半轴，(DY6) 给局部 $H^1$ 界。对正半轴，先把 $Y$ 外的标量能量按 (DY4) 下估，在 $[r,Y]$ 上暂丢掉势能。由 (DY6)–(DY9)、$Y^2-r^2=O_A(Q)$ 和 $T_n\le\mathcal J$，得
$$
 \int_0^A(U_n'^2+V_n'^2+U_n^2 V_n^2)\,dt\le C_A(1+U_n(A)).
$$
右端端值至多 $C+\sqrt A\|U_n'\|_2$，故有界。这也说明 $[r,Y]$ 上的势能恰为 $(Y^2-r^2)/8+o_A(Q)$，因 $h_0\to0$。取局部弱 $H^1$ 且局部一致收敛子列，极限为 $U,V$，交点值 $H$。保留 $D_-$ 在 $[-A,0]$ 上的项以及 $[0,A]$ 的三项。内磁能一次项给 $-2H$，外侧 (DY4) 给 $-2U(A)$。丢掉非负 $G(r)$ 后，
$$
 \begin{aligned}
 \liminf\frac{T_n-\mathcal J}{Q}
 &\ge \int_{-A}^0 (U'^2+(V'+1)^2+U^2V^2)
   +\int_0^A (U'^2+V'^2+U^2V^2)
       + A-2H-2U(A)\\
 &=\mathcal B_{[-A,A]}(U,V)-4H .
 \end{aligned}                                                       \tag{DY10}
$$
$A$ 可在同一对角子列上依次取全体正整数。因左端非正，极限的 $\mathcal B$ 有限。令 $A\to\infty$ 得所需下界 $-\mathfrak S$。

### DY5　反向嵌入与强竞争方程

取 (DY3) 中已截尾的试函数，$U(-A)=V(A)=0$。以 $r=R$ 反向使用刚才的变换，在 $[R-A\epsilon,R+A\epsilon]$ 放入该对。左侧 $f=0$，以 $y^2$ 的仿射函数将 $b(0)=1$ 和内端值连接。右侧 $b=0$，用 (DY4) 的上侧试场接外端的 $f$。这些是连续分片有限能场，$h_0\to0$，$b(R-A\epsilon)=2\eta V(-A)$，无需局部平滑方程。左侧磁能配方的额外余项为
$$
 \int_0^{R-A\epsilon}(z b'+a y)^2\,dy/y
  \le C_A z^2\eta^2/R^2=o_A(Q).
$$
因为 $-zb'/y=2z(1-2\eta V(-A))/(R-A\epsilon)^2$。内层左侧势能替换误差至多 $C_A R\epsilon h_0^2=o_A(Q)$，右侧边值二次损失为 $O_A((1+R) h_0^2)=o_A(Q)$，用 $(1+R)\eta\to0$。现在 (DY10) 的每个保留项均按等式恢复，故上极限至多 $\mathcal B(U,V)-4H$。对试函数取下确界，证明 (DY1)。同时 (DY10) 的极限必取到 (DY3) 的上确界，并有 $G(r)=o(Q)$。

在界面变量上用 (DW6) 的两个 Euler 方程，得到
$$
 \begin{aligned}
 U_n''+\epsilon U_n'/y
     &=(r/y)^2V_n^2 U_n-\tfrac{\epsilon^2}2 U_n(1-h_0^2U_n^2),\\
 V_n''-\epsilon V_n'/y&=U_n^2V_n .
 \end{aligned}
$$
由局部 $H^1$ 界和方程在每个紧段提升，极限满足
$$
                U''=V^2 U,\qquad V''=U^2 V.                          \tag{DY11}
$$
两者严格正，由非负性、初值唯一性及两端增长。由凸性和有限 $\mathcal B$，$U'$ 两端极限为零与一，$V'$ 为负一与零。在右端 $U\ge t/2$，故 $V$ 由比较至多为 $Ce^{-ct^2}$，用小的固定 $c$ 将高斯函数代入即可。方程积分得 $V'$ 同样有高斯尾，$U=t+c_++O(e^{-ct^2})$，$U'=1+O(e^{-ct^2})$。左端反向，记相应截距为 $c_-$。于是
$$
 U'^2+V'^2-U^2V^2=1,\qquad
 \mathfrak S=4\int_{\mathbb R}U^2V^2\,dt>0.                          \tag{DY12}
$$
第一式由常能量及端值。对 $(UU'+VV')'$ 在 $[-A,A]$ 积分且用第一式即得 $c_++c_-=3\int U^2V^2$。展开 (DY3) 的平方并用两端渐近得到第二式。

### DY6　回读内核常数

由于 $\mathcal J$ 是凹函数的极限，DW5 的零端渐近给
$$
 z\mathcal J'(z)\sim\mathcal J(z)^2\qquad (z\downarrow0).
$$
具体用 $z$ 和 $a z,z/a$ 的两个差商，$a>1$ 固定。两侧函数值差模均为 $(\log a+o(1))/\log^2(1/z)$，令 $a\downarrow1$。又 $z\mathcal J'(z)=4z^2/R^2=l^2$。对每个 $n$ 选 $z_n<1/n$ 充分小，使 (DW1) 和 DW5 的两个倒数展开的余项分别小于 $1/n$。由 (DY1)，
$$
 c_n+O(1/n)=T_n(z_n)^{-1}-\mathcal J(z_n)^{-1}
       =\frac{(\mathfrak S+o(1))l^2}{\sqrt{2n}\,T_n(z_n)\mathcal J(z_n)}
       =\frac{\mathfrak S+o(1)}{\sqrt{2n}} .
$$
故得 (DY2)。这个对角选择只为提取本来与 $z$ 无关的内核常数，(DY1) 本身对任意联合路径成立。

### DY7　常数的可复算区间

用 (DY11) 的解，交点在零，右端斜率为一。下述计算仅用于确定系数的数值，(DY1)–(DY2) 的证明不依赖机器结果。轨道的对称性与唯一性是已有结论，参见 DY1 所引论文的命题 1.1 和那里所引的 [8,9]。为了说明数值夹逼的方向，给出适用于此处的直接比较。

首先 $U'(0)=-V'(0)$。否则将 $(U(t),V(t))$ 与 $(V(-t),U(-t))$ 作比较，起点相同，两个初速度差有相同严格符号。交换两组使其为正。因为正象限上 (DY11) 两个右端均对两变量单调，两个差在正半轴上均至少线性增长，与第二分量趋零矛盾。由初值唯一性即得对称。利用缩放，把正半轴上的起始条件改为
$$
 u(0)=v(0)=1,\qquad u'(0)=p,\qquad v'(0)=-p.
$$
这里小写 $u,v$ 只在本节使用。对目标解 $u'>0,v'<0$，$u'(\infty)=\alpha=\sqrt{2p^2-1}$ 由守恒量得到。若 $u(t)=\alpha t+c+o(1)$，则
$$
 U(t)=\alpha^{-1/2}u(\alpha^{-1/2}t),\qquad
             \mathfrak S=\frac{8c}{3\sqrt\alpha}.                    \tag{DY13}
$$

**试射顺序。** 令 $S=(u+v)/2$，$D=(u-v)/2$，则
$S''=(S^2-D^2)S$，$D''=-(S^2-D^2)D$。取 $p_2>p_1>0$。在两组均正且 $D_1,D_2>0$ 的首段上，
$$
 S_2< S_1,\quad S_2'< S_1',\quad (D_2/D_1)'>0,\quad D_2/D_1>p_2/p_1 .
$$
确在零点两者 $D_i=p_i t+O(t^3)$，$S_i=1+t^2/2+O(t^4)$。因此先有 $S_2^2-D_2^2< S_1^2-D_1^2$。在此条件下 $S_2''-S_1''$ 的方程或两者的 Wronskian 给前两式，$(D_2'D_1-D_1'D_2)'>0$ 给后两式。严格性使假设持续。正区间上 $0< u_2,v_2\le 2 S_1$，故若第一组为目标解，第二组在首次穿零前不会有限时爆破。特别若第一组为目标解，第二组的 $D_2'>D_1'>0$，所以 $v_2'< v_1'<0$，最终 $v_2$ 穿零（因 $S_2< S_1$ 且 $D_2/D_1>p_2/p_1$）。穿零后 $v_2''=u_2^2 v_2<0$，导数保持负。若第一组试射的 $v_1$ 穿零而第二组为目标解，则穿零前 $v_1'<0$、$D_1>0$，于是 $v_2< v_1$，不可能。故试射中若某时 $v'>0$，参数严格偏小，若某时 $v<0$，参数严格偏大。此论证也排除两个不同的目标参数，无须在 $\infty$ 赋予数值边界条件。

**整数核验。** 所附 DY-check.py 只用 Python 标准库。取
$$
 p_0=1.509990676945072089152775061290982570554915320883075459898188,\qquad
 p_\pm=p_0\pm2\cdot10^{-60},\quad T=17/2.
$$
在 $p_-$ 上验证 $v'(T)>0$，在 $p_+$ 上验证 $v(T)<0$，再以整个 $[p_-,p_+]$ 为初值包围目标轨道。计算在步长 $1/H$，$H=64$ 的每步上，把归一到单位步的 Taylor 系数 $a_j,b_j$ 存为整数中心和整数半径，同除 $2^{368}$。先作 $w=a*b$ 的系数卷积，再取
$$
 a_{j+2}=(w*b)_j/[H^2(j+1)(j+2)],\qquad
 b_{j+2}=(w*a)_j/[H^2(j+1)(j+2)].
$$
乘积的半径用 $|a|e_b+(|b|+e_b)e_a$，其中 $a,b$ 代表中心。正分母除法时中心向下取整，半径向下取整加两个单位。中心偏移小于一单位，半径的小数截断也小于一单位，所以向两端均有覆盖。

每步起点检验 $|u|,|v|\le A=18$，$|u'|,|v'|\le A^2$。原时间的两个幂级数由 $A/(1-A t)$ 逐项控制，因为三次方系数恰为其二阶导数系数的一半。故到 $N=160$ 阶后，$q=A/H$，下式同时界定值与原时间导数的绝对尾项，
$$
 A H q^{N+1}\frac{(N+1)-Nq}{(1-q)^2}.
$$
最后对真解，由 $u''>0$ 和 $\alpha<2$ 有 $u'(t)\le2$。用 $16< u(T)<18,\ v(T)<10^{-22}$，$u(T+t)\le18+2t$。由 $v''\ge16^2v$ 和远端衰减，$v(T+t)\le v(T)e^{-16t}$。于是
$$
 0\le u(T)-Tu'(T)-c
 \le v(T)^2\int_0^\infty(T+t)(18+2t)e^{-32t}\,dt .
$$
按 (DY13) 的四次方作有理数比较，即可核验最后的数值区间。

核验所得
$$
       1.72917500720008937976<\mathfrak S<1.72917500720008937977.
$$
最后一位的两个端点由严格有理数不等式给出。计算以正半轴初值问题为对象，没有离散化无穷区间上的极小值问题。

## 弱耦合涡旋的二阶张力、真实交点和两次变号

### 1　联合展开

沿用 DW、DY 的变量。材料参数为 $x=\sqrt s$，绕数为正整数 $n$，$z=nx$。取 $y$ 为物理极径乘以 $x$，写
$$
 W(v)=\frac{(1-v^2)^2}4,\qquad g(v)=v(1-v^2).
$$
由 JT 的一型全类极小性，$x<1$ 时 $T_n(z)=I_n(x^2)/\pi$ 由 (DW6) 的径向场给出，费用为
$$
 \int_0^\infty
 \left(y f'^2+\frac{n^2 b^2 f^2}{y}+\frac{z^2 b'^2}{y}+yW(f)\right)dy .
$$
$f$ 从零增到一，$b$ 从一降到零。记 $u_\rho$ 为 $[\rho,\infty)$ 上从零增到一的外部标量极小者，$P(\rho)$ 为其费用，$l(\rho)=\rho u_\rho'(\rho)$。设
$$
 \mathcal H(\rho)=2z^2/\rho^2+\rho^2/8+P(\rho),\qquad
 Rl(R)=2z,\qquad \mathcal J(z)=\mathcal H(R).
$$
以下简写
$$
 l=l(R),\quad k(\rho)=\frac{\rho l'(\rho)}{l(\rho)},\quad k=k(R),\quad
 \eta=(2n)^{-1/2},\quad \epsilon=R\eta,\quad Q=l^2\eta,\quad q=\eta+\epsilon^2 .
$$
取 (DY11) 的正解 $U,V$，交点在零，$U'(+\infty)=1$，$V(t)=U(-t)$。定义
$$
 \mathfrak S=4\int_{\mathbb R}U^2V^2\,dt,\qquad
 c=\lim_{t\to\infty}(U(t)-t)=3\mathfrak S/8,\qquad
 \mathfrak T=\frac12\int_{\mathbb R}\big[U(t)^2-(t+c)_+^2\big]\,dt .      \tag{EW1}
$$
前两式和高斯尾见 DY5、DY7。因 $0< U'<1$，有 $U>t+c$，故 $0<\mathfrak T<\infty$。

**定理。** 下列余项统一适用于 $n\to\infty$、$z/n\to0$ 的任意序列，$z$ 可以趋零、保持有界或趋向无穷。
$$
 T_n(z)=\mathcal J(z)-\mathfrak S Q+
 Q\left[\mathfrak S^2\left(\frac34-\frac1{1+k}\right)\eta
                      -\mathfrak T\epsilon^2+o(q)\right].             \tag{EW2}
$$
令 $r$ 为 $f(r)=zb(r)/r$ 的唯一交点。则
$$
 \begin{aligned}
 \frac rR&=1+\left(c-\frac{\mathfrak S}{1+k}\right)\eta+o(\eta),\\
 \frac{z T_n'(z)}{l^2}&=1-\frac{2k\mathfrak S}{1+k}\eta+o(\eta).
 \end{aligned}                                                       \tag{EW3}
$$
这里 $T_n'(z)$ 按固定 $n$ 取，等于 $2m_{\rm opt}$。此外，DW2 的内核常数满足
$$
                  c_n=\mathfrak S\eta+\frac{\mathfrak S^2}4\eta^2
                             +o(\eta^2).                             \tag{EW4}
$$

这里 $k(\rho)$ 从零严格增加至一。在联合极限下，交点最终落在硬分区半径以内，且 $(R-r)/\epsilon$ 的下极限至少为 $\mathfrak S/8$，上极限至多为 $5\mathfrak S/8$。扣除 $\mathcal J-\mathfrak S Q$ 后，张力余量的变号有两个尺度，一个在有限正 $z$，另一个在 $z$ 与 $\sqrt n$ 同阶处，精确叙述见第 7 节。(EW2) 中误差以两项绝对尺度之和计，在两项相消时不指定下一阶符号。(EW3) 的误差小于 $\eta$，即使 $\epsilon^2\gg\eta$ 也成立。证明先用真实场的伸缩恒等式定位交点，再估计变分值。

### 2　外部标量解的斜率

给定 $\rho>0$、$0\le h<1$，记 $v$ 为 $v(\rho)=h$、$v(\infty)=1$ 的非负外部标量极小者。依 DY2，可把它写为某个 $u_\sigma$ 的限制。记
$$
 P(\rho,h)=\int_\rho^\infty y(v'^2+W(v))\,dy,\qquad
 a=v'(\rho),\quad j(\rho,h)=\rho a,\quad
 \kappa(\rho,h)=\partial_{\log\rho}\log j(\rho,h).
$$
偏导固定 $h$，故 $k(\rho)=\kappa(\rho,0)$。由 $(yv')'=-yg(v)/2$，有
$$
 P_h=-2j,\qquad P_\rho=j^2/\rho-\rho W(h),\qquad
 \int_\rho^\infty yW(v)\,dy=\tfrac12(j^2-\rho^2 W(h)).              \tag{EW5}
$$
前两式用移动端点的分部公式，末式用 $[y^2(v'^2-W(v))]'=-2yW(v)$。又 $(v'^2-W(v))'=-2v'^2/y$ 给 $a\ge (1-h^2)/2$。

说明这里的光滑依赖和比较原理。固定任一有限的 $(\rho,h)$ 且 $\rho>0,h<1$，线性化为
$$
 \mathcal L_v=-\partial_y^2-y^{-1}\partial_y+(3v^2-1)/2 .
$$
在零 Dirichlet 边界上二次型正定。对内支撑光滑函数 $\psi$，用 $\mathcal L_v v=v^3$ 可写成
$$
 \int_\rho^\infty y\big[v^2((\psi/v)')^2+v^2\psi^2\big]\,dy .
$$
由稠密性它控制 $\int y v^2\psi^2$，有零迹的有限能函数亦然。若无正的 $L^2(y\,dy)$ 下界，归一化反例的导数有界，在每个有界段的 $L^2$ 中强紧，而质量又不能逃向 $v\to1$ 的远端，矛盾。因而也有零边值比较原理，可用负部测试。平移到固定半轴并扣去给定端值的光滑延拓后，带权 $H^1_0$ 到其对偶的方程可用隐函数定理。此处权重可取 $1+y-\rho$，在任一参数邻域内与 $y$ 等价，非线性用一维 $H^1$ 嵌入。解族的局部连续性由唯一性和紧性给出，远端可在某个 $v\ge1/2$ 的公共区间用指数屏障控制 $1-v$，再由方程控制导数。故所得光滑分支就是给定极小者，$h=0$ 处取单侧。边界导数由局部方程恢复。这里没有要求线性化的逆在 $\rho$ 的两个端点一致有界。

固定 $h$ 改变半径，在固定空间点求导，写
$$
 \phi(y)=-\partial_\rho v(y)/a,\qquad p(y)=v'(y)/a .
$$
两者在 $\rho$ 处取一，在无穷远趋零，满足 $\mathcal L_v\phi=0$、$\mathcal L_v p=-p/y^2$。正性由比较原理和初值唯一性给出。$p,\phi$ 及导数在远端指数衰减，由势正和方程得到。两者的 Wronskian 给
$$
 1-\kappa(\rho,h)=\int_\rho^\infty p(y)\phi(y)\,\frac{dy}{y}.          \tag{EW6}
$$
确有 $[y(\phi p'-p\phi')]'=\phi p/y$，左端原函数在 $\rho$ 取 $\kappa-1$，由 $a'=\partial_\rho v'(\rho)+v''(\rho)$ 算出，此处 $a'$ 表示全导数。

取 $0\le h<1$ 为自变量，$Y_\sigma(h)$ 由 $u_\sigma(Y_\sigma(h))=h$ 定义，记 $J_\sigma(h)=j(Y_\sigma(h),h)$。因 $\phi>0$，$Y_\sigma(h)$ 随 $\sigma$ 严格增加且导数为正，DY2 给出其值域为全正半轴。沿此曲线有
$$
 (\log Y_\sigma)'=1/J_\sigma,\qquad (J_\sigma^2)'=-Y_\sigma^2g(h).
$$
$J_\sigma(1-)=0$，故 $J_\sigma(h)^2=\int_h^1 Y_\sigma(s)^2g(s)\,ds$ 随 $\sigma$ 严格增加。于是 $0\le\kappa<1$，并且固定 $h$ 时 $j(\rho,h)/\rho$ 严格减少。又
$\phi'(\rho)=-\kappa/\rho-g(h)/(2a)\le0$。由于 $(y\phi')'=y(3v^2-1)\phi/2$ 的右侧至多由负变正一次，且 $y\phi'\to0$，故 $\phi\le1$。用 $\mathcal L_v$ 比较还给出
$$
 \frac{\rho}{y}e^{-(y-\rho)}\le\phi(y)\le1,\qquad
 0<1-\kappa(\rho,h)\le\frac{1-h}{\rho a}
                  \le\frac{2}{\rho(1+h)} .                          \tag{EW7}
$$
下屏障的径向 Laplace 算子除以自身为 $1+1/y+1/y^2$，后两界来自 (EW6)。

**严格单调性。** 写 $K_\sigma(h)=\kappa(Y_\sigma(h),h)$，$D=\partial_{\log\sigma}\log Y_\sigma>0$。对以上两条高度方程求导，由 $\partial_{\log\sigma}\log J_\sigma=K_\sigma D$ 和 $D'=-K_\sigma D/J_\sigma$ 消去 $D$，得
$$
 K_\sigma'=\frac{K_\sigma^2}{J_\sigma}
         -\frac{g(h)(1-K_\sigma)}{(J_\sigma/Y_\sigma)^2},
       \qquad K_\sigma(1-)=1.                                       \tag{EW8}
$$
末端值由 (EW7) 和 $Y_\sigma(1-)=\infty$ 得到。固定 $0< h<1$，右侧随 $K_\sigma\in[0,1]$ 严格增加，固定其值时随 $\sigma$ 严格减少。若 $\sigma_2>\sigma_1$ 且 $K_{\sigma_2}\le K_{\sigma_1}$ 在某个内点发生，则差在其后将严格下降，不能共同趋一。故内点严格有序。在 $h=0$ 亦严格，可在 $[0,1/2]$ 上把差方程写成一阶线性方程加严格负的内点源，从右向左积分。进一步有 $k'(\sigma)>0$。确 $\partial_{\log\sigma}K_\sigma\ge0$，对 (EW8) 求同一导数，除去含 $\partial_{\log\sigma}K_\sigma$ 的线性项，源项为
$
 -D\left[\frac{K_\sigma^3}{J_\sigma}
      +\frac{2g(h)(1-K_\sigma)^2}{(J_\sigma/Y_\sigma)^2}\right],
$
在 $0< h<1$ 严格负，仍从 $1/2$ 向左积分即可。

由 (EW7) 得 $k(+\infty)=1$。对 $h=0$，$\phi$ 使边值一的线性化二次型极小，值为 $-\rho\phi'(\rho)=k(\rho)$。当 $\rho\downarrow0$，试函数在 $[\rho,\sqrt\rho]$ 上按对数降到零，其余取零，给 $0\le k(\rho)\le 2/|\log\rho|+O(\rho)$。

两个端点极限还保证 $k(e^s)$ 在整条实轴一致连续。因此只要 $\delta\to0$，即使 $\rho$ 同时趋向端点，仍有
$$
 \frac{l(\rho(1+\delta))}{l(\rho)}
       =1+k(\rho)\delta+o(|\delta|).                                \tag{EW9}
$$

### 3　交点两边的整段匹配

取真实交点 $r$。由 DY3–5 已知 $r/R\to1$，$l\eta,\epsilon\to0$。这一节改用以 $r$ 自身为准的变量
$$
 d=2z/r,\quad \epsilon_r=r\eta,\quad w=1+\eta t,\quad y=rw,\quad
 F(t)=\frac{f(y)}{d\eta},\qquad B(t)=\frac{b(y)}{2\eta}.
$$
于是 $d/l\to1$，$\epsilon_r/\epsilon\to1$，$F(0)=B(0)=H_n$。由 DY5 的紧性及 DY7 的唯一性，经趋于一的横纵伸缩后，$(F,B)$ 在紧段上连同一阶导数趋于 $(U,V)$。特别 $H_n\to U(0)>0$。两条方程精确为
$$
 \begin{aligned}
 (w F')' &= B^2 F/w-\tfrac{\epsilon_r^2}2 wF(1-d^2\eta^2 F^2),\\
 (B'/w)' &=F^2 B/w .
 \end{aligned}                                                       \tag{EW10}
$$
以下 $C,\gamma>0$ 可以更换，均不依赖联合路径上的参数。

**弱组分与强组分。** 左侧的弱组分为 $F$，右侧的弱组分为 $B$。 设 $p_n=-B'/w$，$p_*=\lim_{t\downarrow-1/\eta}p_n(t)$。有
$$
 \begin{array}{ll}
 0\le F(t)\le C w^{\gamma/\eta},\quad
 B(t)\le C(1+|t|),\quad 0\le p_*-p_n(t)\le Ce^{-\gamma |t|}
      &(-1/\eta< t\le0),\\
 0\le B(t)+|B'(t)|\le Ce^{-\gamma t},\quad
 F(t)\le C(1+t),\quad 0\le wF'(t)\le C &(t\ge0).
 \end{array}                                                         \tag{EW11}
$$
确在左侧 $B\ge H_n$ 且 $\epsilon_r\to0$，故 $(wF')'\ge\gamma^2 F/w$，比较同端值的幂函数即得第一界，原点取极限。在右侧 $F\ge H_n$，以 $Ce^{-\gamma t}$ 作 $B''-\eta B'/w=F^2 B$ 的上屏障。于是
$$
 wF'(t)\le C+C\int_0^t e^{-2\gamma v} F(v)\,dv,\qquad
 F(v)\le C+\int_0^v w(s)F'(s)\,ds .
$$
换序并用 Gronwall 不等式给 $wF'$ 一致有界。由 $B\downarrow0$ 和 $p_n$ 非负非增知 $p_n(+\infty)=0$，积分第二条方程得右侧导数界。左侧则用 $F^2/w\le Ce^{-\gamma |t|}$，从 $p_n(t)=p_n(0)+\int_t^0 F^2 B/w$ 和 $B(v)\le C+\int_v^0 p_n(s)\,ds$ 反向应用同一论证。得 $p_*\le C$，再积分一次即得 (EW11)。

左端 $B(-1/\eta)=1/(2\eta)$ 精确固定了强组分的斜率。由于
$$
 \frac{p_*-1}{2\eta}
      =-H_n+\int_{-1/\eta}^0 (p_*-p_n)w\,dt ,
$$
先得 $p_*=1+O(\eta)$，再用 (EW11) 及局部收敛，右端趋向 $-U(0)+\int_{-\infty}^0(1+V')=-c$。因此
$$
                         p_*=1-2c\eta+o(\eta).                       \tag{EW12}
$$

**右侧外解的零点。** 对 $t\ge0$ 定义 $\sigma(t)$ 为 $u_{\sigma(t)}(y)=f(y)$ 的唯一根。则 $\sigma(t)$ 非减，有有限极限 $\sigma_\infty$，并且
$$
 \begin{aligned}
 0&\le j(y,f(y))-y f'(y)\le C d e^{-\gamma t},\\
 0&\le \sigma_\infty-\sigma(t)\le C r\eta e^{-\gamma t},\\
 0&\le f(y)-u_{\sigma_\infty}(y)\le C d\eta e^{-\gamma t},\\
 &\hspace{7mm}\sigma_\infty/r=1-c\eta+o(\eta).
 \end{aligned}                                                       \tag{EW13}
$$
这里的估计延伸到全部远端，因而无需把标量的衰减长度和界面厚度作对数级的比较。

固定 $y=rw\ge r$，写 $v=u_{\sigma(t)}$，在 $s\ge y$ 上比较 $v$ 与 $f$。有
$$
 [s(v f'-f v')]'=v f\big[n^2 b^2/s+s(f^2-v^2)/2\big].
$$
若 $f>v$ 有非空分量，则比值 $f/v$ 在该分量上严格增加，不能回到一，也不能在无穷远趋一，故 $f\le v$。在起点两者相等，积分给
$$
 0\le j(y,f(y))-y f'(y)\le
             \frac1{f(y)}\int_y^\infty v(s)f(s)n^2 b(s)^2\,\frac{ds}{s}.
$$
这里仅需沿子列使远端 Wronskian 消失。由两解的能量有限，可取 $s\to\infty$ 使 $s(|f'|+|v'|)\to0$，按上式的方向截断即足。写 $s=r(1+\eta\tau)$，则 $v(s)\le f(y)+l(y)\log(s/y)$。由 DY2，$l(y)\le C d w$，故 $v(s)\le C d\eta(1+\tau)$。用 (EW11)、$f(y)\ge d\eta H_n$ 和 $n^2 b^2 ds/s=B(\tau)^2d\tau/(\eta(1+\eta\tau))$，得到 (EW13) 第一行。

下述局部估计也用于下文。若 $\sigma/r=1+O(\eta)$、$y\ge\sigma$ 且 $y/r=1+O(\eta)$，则
$$
 \frac{y u_\sigma'(y)}d=\frac{l(\sigma)}d+O(\epsilon_r^2),\qquad
 \frac{u_\sigma(y)}{d\eta}
   =\frac{l(\sigma)}d\frac{y-\sigma}{r\eta}+O(\eta+\epsilon_r^2).              \tag{EW14}
$$
这是从 $\sigma$ 用 $0\le u_\sigma(y)\le l(\sigma)\log(y/\sigma)$ 代入标量方程积分两次的结果。故 $\sigma(0)/r=1+O(\eta)$，可先取 $\sigma=r(1-C\eta)$ 试入 (EW14)，再用根的单调性。

对隐式等式求导，得
$$
 \sigma'(t)=r\eta\,\frac{j(y,f(y))-y f'(y)}
                         {y(-\partial_\sigma u_\sigma(y))}\ge0 .
$$
由 $\sigma(0)\le\sigma(t)\le y$、(EW7) 和 $l$ 非减，分母至少为 $l(\sigma(0))e^{-(y-\sigma(0))}\ge C^{-1}d e^{-\epsilon_r(t+C)}$。取 $\epsilon_r<\gamma/2$，第一行就给 $\sigma'$ 可积及第二行。特别 $\sigma(t)/r=1+O(\eta)$ 在整条右半轴成立。对每个固定 $t\ge0$ 由 (EW14) 和 $F(t)\to U(t)$ 得
$$
 \frac{\sigma(t)-r}{r\eta}\longrightarrow t-U(t).
$$
先用第二行再送 $t\to\infty$，得末行。于是最终 $\sigma_\infty< r$，对 $\sigma$ 从 $\sigma(t)$ 积到 $\sigma_\infty$，用 (EW7) 中 $\phi\le1$ 得第三行。

### 4　由真实磁能与势能定位交点

记 (DW6) 中的磁能和势能分别为 $\mathcal M_n,\mathcal V_n$。空间伸缩在极小场处驻定，给 $\mathcal M_n=\mathcal V_n$。由 DK4 或直接在 (DW6) 对 $z$ 用固定极小者给出的上支撑，有 $zT_n'(z)=2\mathcal M_n$。在左侧减去 $p_*$ 对应的常磁场费用，由 (EW11) 得
$$
 \frac{\mathcal M_n}{d^2}
 =\eta\int_{-1/\eta}^{\infty}p_n^2 w\,dt
 =\frac{p_*^2}2+\eta\int_{\mathbb R}(V'^2-\mathbf1_{t<0})\,dt+o(\eta).
$$
由 (DY12) 和对称性，最后积分为 $\frac12\int U^2V^2=\mathfrak S/8$。故 (EW12) 给
$$
       \frac{\mathcal M_n}{d^2}=\frac12-\frac{5\mathfrak S}{8}\eta
                                      +o(\eta).                     \tag{EW15}
$$
比较 $\mathcal V_n$ 和以 $\sigma_\infty$ 为根的硬分区势能。由 (EW5)，后者等于 $l(\sigma_\infty)^2/2$，其中已经包括内盘。把 $u_{\sigma_\infty}$ 在根的左侧补零，有
$$
 \int_0^\infty y\,|W(f)-W(u_{\sigma_\infty})|\,dy
          \le C d^2\eta \epsilon_r^2=o(d^2\eta).                              \tag{EW16}
$$
确在右侧，由 (EW13) 和 $|W(a)-W(b)|\le C(a+b)|a-b|$，被积势差至多为 $C d^2\eta^2(1+t)e^{-\gamma t}$。左侧 $F$ 指数小，而补零的外解仅在长度 $O(r\eta)$ 的内端带上非零，那里由 (EW14) 控制。两侧均用 $y\,dy=r^2\eta w\,dt$。

因此
$$
 \frac{l(\sigma_\infty)}d=1-\frac{5\mathfrak S}8\eta+o(\eta).
$$
由 $\sigma_\infty/r=1-c\eta+o(\eta)$ 和 DY2 的 $l$ 比值界，$\alpha=l(r)/d=1+O(\eta)$。而 $\alpha=(r/R)l(r)/l$，两个因子在一的同侧，故 $\delta=r/R-1=O(\eta)$。现由 (EW9)，
$$
 \alpha=1+(1+k)\delta+o(\eta),\qquad
 \frac{l(\sigma_\infty)}d=1+(1+k)\delta-k c\eta+o(\eta).
$$
因 $5\mathfrak S/8=\mathfrak S-c$，得到 (EW3) 的交点式。将 $d/l=(1+\delta)^{-1}$ 代入 (EW15)，即得导数式。两个外推位置相对真实交点有相反的偏移。外部标量解的根为 $\sigma_\infty=r(1-c\eta+o(\eta))$，变量 $b$ 按中心处关于 $y^2$ 的斜率延续为 $1-p_* y^2/r^2$，零点为 $r(1+c\eta+o(\eta))$。

### 5　增长区间上的端点费用

余下证明均取
$$
 A=C_0\log(1/q),\qquad y_\pm=r(1\pm\eta A)
$$
且 $C_0$ 固定充分大，使下文指数小的尾项连同固定次幂的 $A$ 因子均为 $o(q)$。特别对任意固定 $m$ 均有 $q A^m\to0$。由 DY2 的 $l\le C(1+R)$，有 $d^2\eta^2=O(\eta^2+\epsilon^2)=O(q)$。写
$$
 a_-=B(-A)=A+c_-,\qquad a_+=F(A)=A+c_+ .
$$
先证真实极小者的 $c_\pm\to c$。左侧由 (EW11)–(EW12) 得
$$
 |B'(t)+1|\le C\eta(1+|t|)+Ce^{-\gamma |t|}
             \quad(-A\le t\le0).
$$
在右侧，(EW13) 给 $\sigma(t)/r=1+O(\eta)$。从该根积分标量方程，用 $u_{\sigma(t)}(y)\le l(\sigma(t))\log(y/\sigma(t))$ 得
$$
 |j(y,f(y))/d-1|\le C(\eta+\epsilon_r^2(1+t)^2),\qquad
 |F'(t)-1|\le Cq(1+t)^2+Ce^{-\gamma t}
             \quad(0\le t\le A).                                    \tag{EW17}
$$
末步用了 $y f'(y)=d w F'(t)$。两条导数误差中含 $q$ 或 $\eta$ 的项，乘任意固定次幂的 $t$ 后积分仍趋零。故局部收敛可传给两截距。下文也会用到这种带权收敛。

**左端。** $b(0)=1$、$b(y_-)=2\eta a_-$，磁能至少为连接两值的 $y^2$ 仿射函数的费用。扣除 $2z^2/r^2$ 并除以 $d^2\eta$，此项为
$$
 \frac1{2\eta}\left(\frac{(1-2\eta a_-)^2}{(1-\eta A)^2}-1\right)
       =-A-2c_-+\eta\left(-\frac{A^2}2+2c_-^2\right)+o(q).           \tag{EW18}
$$
余项为 $O(\eta^2(1+A)^3)$。左端标量势能与 $y_-^2/8$ 之差绝对值除以 $d^2\eta$ 后，按 (EW11) 至多为 $C\epsilon_r^2 e^{-\gamma A}=o(q)$。其余左端项非负。

**右端。** 在 $y_+$ 以外只保留标量费用，使用精确的 $P(y_+,d\eta a_+)$。令
$$
 D_A=\frac{P(y_+,d\eta a_+)+(y_+^2-r^2)/8-P(r)}{d^2\eta}.
$$
则对有界的 $c_+\ge0$，一致有
$$
 D_A=-A-2\alpha c_+
       +\eta\left(-\frac{A^2}2+k c_+^2\right)
       +\frac{\epsilon_r^2}6(A+c_+)^3+o(q).                                  \tag{EW19}
$$
这里保留 $\alpha=l(r)/d$。直接在长度为 $A$ 的区间上把 $k$ 换成常数，会使连续性误差乘上 $A^2$。以下只在有界端值处用 (EW9)。

先在固定半径 $r$ 取 $h=d\eta v$，$v$ 在任意有界非负区间内。满足 $u_\sigma(r)=h$ 的根由 (EW14) 给
$$
 \frac{r-\sigma}{r\eta}=\frac v\alpha+O(q).
$$
于是
$$
 \frac{j(r,d\eta v)}d
    =\frac{l(\sigma)}d-\frac1{2d}\int_\sigma^r s\,g(u_\sigma(s))\,ds
    =\alpha-k\eta v-\frac{\epsilon_r^2}4v^2+o(q).
$$
确第一项由 (EW9) 及 $k(r)-k=o(1)$ 展开。积分中以 $(s-\sigma)/(r\eta)$ 为自变量，用 (EW14) 把 $u_\sigma/(d\eta)$ 换成该变量乘 $\alpha$，误差 $O(q)$。再用 $\alpha=1+O(\eta)$ 和 $d^2\eta^2=O(q)$。故 (EW5) 给
$$
 \frac{P(r,d\eta c_+)-P(r)}{d^2\eta}
       =-2\alpha c_++k\eta c_+^2+\epsilon_r^2 c_+^3/6+o(q).                   \tag{EW20}
$$

再沿 $y=rw$、$h=d\eta(t+c_+)$ 从 $t=0$ 走到 $A$。由 (EW5)，把 $D_A$ 中的 $y_+,d\eta a_+$ 换成 $y,h$ 后，所得函数的导数精确为
$$
 -w+\frac{(j(y,h)/d-w)^2}{w}
       +\frac{r^2 w}{d^2}\left(\frac{h^2}2-\frac{h^4}4\right).       \tag{EW21}
$$
在此段 $|j(y,h)/d-1|\le C q(1+A)^2$。为验证，先在 $\sigma=r(1-C_1\eta(1+A))$ 试入外解。对 $\sigma\le s\le y$，用对数上界和方程积分得
$$
 |s u_\sigma'(s)-l(\sigma)|\le C d \epsilon_r^2(1+A)^2 .
$$
因 $l(\sigma)/d=1+O(\eta(1+A))$，固定足够大的 $C_1$ 即得 $u_\sigma(y)\ge h$。真正的根位于 $\sigma$ 与 $y$ 之间，同一估计即证所需界。故 (EW21) 的平方项积分为 $O(q^2(1+A)^5)=o(q)$。末项积分可用 $\epsilon_r^2(t+c_+)^2/2$ 代替，误差同阶，利用 $d^2\eta^2=O(q)$。结合 (EW20) 得 (EW19)。

### 6　界面的一次矩和双侧变分界

在 $[-A,A]$ 上，从势能扣除 $W(0)$ 的贡献，再把费用除以 $d^2\eta$，得到
$$
 \int_{-A}^A\left[wF'^2+\frac{B'^2+F^2B^2}{w}
                -\frac{\epsilon_r^2}2 w F^2+\frac{\epsilon_r^2 d^2\eta^2}4 w F^4\right]dt .
$$
扣除的常数和左端 $y_-^2/8$ 共为 $y_+^2/8$，正好与 (EW19) 的调整相配。由 (EW11)、(EW17) 和 $q A^m\to0$，上式等于
$$
 \begin{aligned}
 I_A+\eta L_A-\frac{\epsilon_r^2}2\int_{-A}^A F^2\,dt+o(q),\qquad
 I_A&=\int_{-A}^A(F'^2+B'^2+F^2B^2)\,dt,\\
 L_A&=\int_{-A}^A t(F'^2-B'^2-F^2B^2)\,dt.
 \end{aligned}                                                       \tag{EW22}
$$
其中左侧 $F'$ 的界亦可从 (EW10) 直接读得。确 $wF'$ 在左侧非减，端点 $w=0$ 的极限必为零，否则 $F$ 无界。用 (EW11) 将右端的 $B^2F/w$ 从此端积分，在 $[-A,0]$ 得 $F'\le Ce^{-\gamma |t|}$。于是展开 $1/w$ 及势能产生的误差总量至多 $O(q^2(1+A)^7)$。

**两项有限余量。** 有
$$
 L_A-A^2\longrightarrow -c^2,\qquad
 \frac{(A+c_+)^3}6-\frac12\int_{-A}^A F^2\,dt
         \longrightarrow-\mathfrak T .                              \tag{EW23}
$$
第一式在 $F'^2,B'^2$ 中分别扣去正、负半轴指示函数。第 5 节的带权估计和弱组分的指数尾允许把剩余积分传到 $U,V$。$tU^2V^2$ 为奇函数，另两项按对称性合为两倍的 $U$ 项。分部并用 $U''=UV^2$ 得
$$
 \int_{-A}^A tU'^2\,dt
     =[tUU'-U^2/2]_{-A}^A-\int_{-A}^A tU^2 V^2\,dt
     =A^2/2-c^2/2+o(1).
$$
第二式要保留移动的截距。对 $0\le t\le A$ 从右端反向积分 (EW17)，得
$$
 |F(t)-(t+c_+)|\le Ce^{-\gamma t}+Cq(1+A)^3 .
$$
所以 $F^2-(t+c_+)_+^2$ 的正半轴尾积分从固定 $T$ 到 $A$，绝对值至多为 $Ce^{-\gamma T}+Cq(1+A)^5$，可减小 $\gamma$。负半轴直接用 (EW11)。因 $c_+\to c$，这就给 (EW23) 第二式。若在单独的三次项内预先把 $c_+$ 换成 $c$，则局部收敛不足以控制余项。

**下界与恢复。** 由 (DY3)，
$$
               I_A-2A-2(c_-+c_+)\ge-\mathfrak S-o(q).                \tag{EW24}
$$
确把 $F,B$ 从两端各自的强组分按斜率模一延伸，弱组分用下一单位段线性降到零。单调性保持，新增的 $\mathcal B$ 为 $O((1+A)^2 e^{-2\gamma A})=o(q)$。展开区间内部的平方，$\mathcal B_{[-A,A]}-4H_n$ 正好等于左侧。结合 (EW18)、(EW19)、(EW22)–(EW24)，取得
$$
 \frac{T_n(z)-\mathcal H(r)}{d^2\eta}
 \ge -\mathfrak S-2(\alpha-1)c+\eta(1+k)c^2-\epsilon_r^2\mathfrak T+o(q).
                                                                        \tag{EW25}
$$
这里 $-\eta A^2$ 与 $\eta L_A$ 配合给 $-\eta c^2+o(\eta)$，另有两端的 $\eta(2+k)c^2$，且 $\alpha-1=O(\eta)$。

对同一个 $r$ 构造上界。取 $(U,V)$ 在 $[-A,A]$ 上的限制，把两端各一单位段的弱组分乘以在外端降为零的线性截断，强组分不变。高斯尾给 (EW24) 取等至 $o(q)$，(EW23) 仍成立。按第 3 节的变量恢复 $f,b$，左侧 $f=0$，$b$ 取 (EW18) 等号的仿射连接，右侧 $b=0$，$f$ 取 (EW19) 的外部标量极小者。因 $\eta A,d\eta A\to0$，端值可行，所得连续分段场有有限能，保持绕数。除两端的指数小截断外，所有端点费用均按等式恢复，故 (EW25) 在 $o(q)$ 精度下为等式。整个比较没有对真实界面在紧段收敛的速度提出要求。

**回到硬分区半径。** 由 $\mathcal H'(\rho)=(l(\rho)^2-4z^2/\rho^2)/\rho$ 及 (EW9)，当 $\delta=r/R-1=O(\eta)$ 时，
$$
 \mathcal H(r)-\mathcal J(z)=l^2(1+k)\delta^2+o(l^2\eta^2).
$$
记 $s_r=\delta/\eta$。把 (EW25) 的等式用 $Q=l^2\eta$ 归一化，用 $d/l=(1+\delta)^{-1}$、$\alpha=1+(1+k)\delta+o(\eta)$，得
$$
 \frac{T_n-\mathcal J}{Q}
   =-\mathfrak S+\eta\big[(1+k)(s_r-c)^2+2\mathfrak S s_r\big]
                     -\epsilon^2\mathfrak T+o(q).
$$
由 (EW3)，$s_r=c-\mathfrak S/(1+k)+o(1)$，括号化为 $2\mathfrak S c-\mathfrak S^2/(1+k)+o(1)$。得 (EW2)。

### 7　内核常数和余量的两处变号

**内核常数。** 由 DW1、DW5 及 DY6，对于每个固定 $n$，
$$
 T_n(z)^{-1}-\mathcal J(z)^{-1}\longrightarrow c_n,\qquad
 l^2/\mathcal J(z)^2\longrightarrow1\qquad(z\downarrow0).
$$
可对每个 $n$ 取 $z_n<1/n$，使第一式误差不超过 $\eta^3$，且
$|l^2/(T_n\mathcal J)-1|\le\eta^2$。沿该路径 $k\to0$、$\epsilon^2=o(\eta)$，直接用 (EW2) 得
$$
 c_n+O(\eta^3)
   =\frac{l^2}{T_n\mathcal J}
       \left(\mathfrak S\eta+\frac{\mathfrak S^2}4\eta^2+o(\eta^2)\right).
$$
这就证明了 (EW4)。无需在 (DW1) 的未知余项上建立关于 $n$ 的额外速率。

**两处变号。** 定义
$$
 E_n(z)=T_n(z)-\mathcal J(z)+\mathfrak S Q,\qquad
 k(R(z_*))=\tfrac13,\qquad \lambda_*=\frac{\mathfrak S^2}{16\mathfrak T}.
$$
$R(z)$ 从零严格增加至无穷，第 2 节给 $z_*$ 存在且唯一。在同一联合极限下有以下结论。

* 若 $z\to z_0\in[0,\infty)$，则 $E_n/(Q\eta)$ 趋于 $\mathfrak S^2(3/4-1/(1+k(R(z_0))))$，约定 $k(R(0))=0$。故 $z_0< z_*$ 时最终为负，$z_0>z_*$ 时最终为正。
* 若 $z\to\infty$ 且 $z\eta\to\lambda<\infty$，则 $E_n/(Q\eta)\to\mathfrak S^2/4-4\lambda\mathfrak T$。若 $z\eta\to\infty$，则 $E_n/(Q\epsilon^2)\to-\mathfrak T$。两式都由 $R\sim2\sqrt z$、$k\to1$ 得到。

因此充分大 $n$ 时，曲线 $T_n$ 与 $\mathcal J-\mathfrak S Q$ 至少相交两次。确取 $0< z_-< z_*< z_+$ 及 $0<\lambda_-<\lambda_*<\lambda_+$ 固定，在 $[z_-,z_+]$ 和 $[\lambda_-/\eta,\lambda_+/\eta]$ 上各由连续性取根，分别有 $z\to z_*$ 和 $z/\sqrt{2n}\to\lambda_*$。反过来，任一 $n\to\infty,\ z/n\to0$ 的根序列都满足
$$
             \min\big\{|z-z_*|,\ |z/\sqrt{2n}-\lambda_*|\big\}\to0 .
$$
否则先取 $z$ 在扩充半轴上收敛的子列，如趋无穷再取 $z\eta$ 收敛的子列，均与上述符号矛盾。这是两类交点位置的限制，未断言每一类内有限 $n$ 的根唯一。

### 8　第二个界面常数的有理数包围

由 DY7 的同一初值包围可得
$$
 \begin{aligned}
 0.07912369462325420796&<\mathfrak T<0.07912369462325420797,\\
 2.361844814440913277&<\lambda_*<2.361844814440913278.
 \end{aligned}                                                       \tag{EW26}
$$
给出复算细节。仅在本节，$u,v,p_\pm,T=17/2,A=18,H=64,N=160$ 按 DY7，步内级数的公共分母为 $S=2^{368}$，$q_0=A/H$。设 $p$ 为目标初速，$\beta=(2p^2-1)^{1/4}$，$c_0=\lim_{s\to\infty}(u(s)-\beta^2s)$，$L(s)=\beta^2s+c_0$。由 (DY13) 换元，$U(\beta s)=u(s)/\beta$，$c=c_0/\beta$。用对称性并在 $[-T,T]$ 积分，得
$$
 2\beta\mathfrak T=J-\frac{L(T)^3}{3\beta^2}+\Delta,\qquad
 J=\int_0^T(u^2+v^2)\,ds,\qquad
 \Delta=\int_T^\infty (u^2-L^2+v^2)\,ds.
$$
这里 $0< c_0<1$，由 DY7 的 $\mathfrak S$ 区间和下述 $\beta$ 界可知，故 $L(-T)<0$。

写 $E=10^{-44}$。DY7 给 $u(T+t)\le18+2t$、$v(T+t)\le v(T)e^{-16t}$、$v(T)^2< E$。故 $t\ge0$ 时
$$
 0\le u(T+t)-L(T+t)
   =\int_t^\infty (s-t)u(T+s)v(T+s)^2\,ds
   \le E e^{-32t}\left(\frac{18+2t}{32^2}+\frac4{32^3}\right).
$$
于是 $u(T)-E\le L(T)\le u(T)$，同时 $0\le\Delta< E$，后者用 $u+L\le 2(18+2t)$ 后对指数乘二次多项式积分。

为包围 $J$，对 DY7 的整个初值区间 $[p_-,p_+]$ 做一次区间推进。每一步在两个归一化级数 $a,b$ 已算至 $N$ 阶时，对各自的平方取前 $N+1$ 项，逐项除以 $k+1$ 再求和。步长最后统一乘入。以下是与 DY-check.py 中整数函数一致的复算式。它在每一步的 $\mathrm{advance}$ 前对 $a,b$ 各累加一次。可直接在同目录执行。

~~~python
from runpy import run_path
lib = run_path("DY-check.py")
F, A, H, N, S, T = (lib[k] for k in ("F", "A", "H", "N", "S", "T"))
product, start, advance = (lib[k] for k in ("product", "start", "advance"))
lo, hi = lib["lo"], lib["hi"]
m, r = int((lo+hi)*S/2), 2+int((hi-lo)*S/2)
U, V = ((S,0),(m,r)), ((S,0),(-m,r))
C = D = 0
for _ in range(int(T*H)):
    a, b, w = start(U), start(V), []
    for k in range(N-1):
        d = H*H*(k+1)*(k+2)
        w.append(product(a,b,k,1))
        a.append(product(w,b,k,d))
        b.append(product(w,a,k,d))
    for arr in (a,b):
        for k in range(N+1):
            x, dx = product(arr,arr,k,k+1)
            C += x
            D += dx
    U, V = advance(a), advance(b)
q0 = F(A,H)
err = 2*T*A*A*q0**(N+1)/(1-q0)
J0, J1 = F(C-D,S*H)-err, F(C+D,S*H)+err
u0, u1 = lib["bounds"](U[0])
assert F("857.30208240886407894993204798") < J0 <= J1 < F("857.30208240886407894993204799")
assert F("16.92880316117274797466001391") < u0 <= u1 < F("16.92880316117274797466001392")
b0 = F("1.3736208732817442971597842756845042")
b1 = b0 + F(1,10**34)
assert b0**4 < 2*lo**2-1 < 2*hi**2-1 < b1**4
E = F(1,10**44)
t0, t1 = F("0.07912369462325420796"), F("0.07912369462325420797")
assert t0 < (J0-u1**3/(3*b0**2))/(2*b1)
assert t1 > (J1-(u0-E)**3/(3*b1**2)+E)/(2*b0)
assert F("2.361844814440913277") < F("1.72917500720008937976")**2/(16*t1)
assert F("2.361844814440913278") > F("1.72917500720008937977")**2/(16*t0)
~~~

确由 DY7 的大项，平方的步内第 $k$ 项系数绝对值至多为 $(k+1)A^2 q_0^k$，积分后消去 $k+1$。对两个平方和全长 $T$，故未取项的总误差至多为代码中的 $\mathrm{err}$。其余运算都是有理数外包，最后两次比较使用 DY7 已包围的 $\mathfrak S$。以上数值不参与第 1–7 节的证明。
