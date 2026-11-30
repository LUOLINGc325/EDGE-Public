# 实有理四次相曲线的一整支不能空间闭合

设一维全相位曲线的光滑紧化为实有理曲线，$z=1/(4\kappa^2)$ 在全相位上次数四，无穷纤维为两个二阶极点；剪切 $w$ 在每个有限 $z$ 纤维有界。若零纤维有一处 $p=Xz/(2z)$ 发散，其中 $X=d/ds$ 为弧长导子，则不存在真实的非恒曲率闭轴，对固定实剖面没有一般性条件。证明最后一步检验空间净位移，可以不使用第三条物理行。另外，即使零纤维 $p$ 有界，下面的二次速度支也被第一条物理行排除。

## 有理曲线上的全部可能速度

物理卵形覆盖实有理曲线的整个实部。这是实归一化和 $ds$ 的局部微分同胚性质，见配套SPATIAL_CURVE_FINITE_SHEAR.md 的“归一化、除子与实卵形”。所以 $z$ 在每个实点均有限而且为正。强 $p$ 零点必为 $z$ 的二重零、$a p\to\pm i/4$，其处 $M=z+m-\tau$ 有界，见 SPATIAL_CURVE_ZERO_SHEAR.md。它和其共轭耗尽零除子。于是 $z$ 的全部零极阶为偶数。在有理曲线上 $z=a^2$，可选 $a$ 实且在实部取正值。实有理函数 $a$ 的两个单极点共轭；选复参数 $T$ 将两点送到零、无穷，共轭为 $T\mapsto1/\bar T$。在实部 $T=e^{i\theta}$，一次 Laurent 多项式 $a$ 有
$$
 a=d+e\cos\theta,\qquad v=e\sin\theta,\qquad d>e>0.
$$
这里已调 $\theta$ 的零点。写 $V=X\theta$。在有限非零 $z$ 处 $w$ 有界推出 $p$ 有界，这是配套有限时间与无限时间分类的直接结论。因为 $p=-Vv/a$，$V$ 在上述处正则，除非 $v=0$；其仅有的两点均在光滑物理卵形上，故亦正则。在 $a=0$，强 $p$ 界也给 $V$ 有界。无穷端 $p=O(z)$，所以 $V$ 的极点只能在 $T=0,\infty$ 且至多二阶。各无穷点 $w/z\to\sigma=\pm i$ 且 $w-\sigma z$ 正则，见 SPATIAL_CURVE_INFINITY_RATIO.md、SPATIAL_CURVE_INFINITY_OFFSET.md、SPATIAL_CURVE_INFINITY_SLOW_OFFSET.md。按需要将 $\theta$ 反向后，完全相同的主部属于 $-(a+d)v$；相减后在整个球面正则。因此
$$
 w=B-(a+d)v,\quad V=\omega+Q a+\ell v+u a^2+Hav,
$$
其中常数均实，$v^2=e^2-(a-d)^2$。

在 $a=0$，有 $v_0=\pm i\sqrt{d^2-e^2}$。由 $-V(0)v_0=\pm i/4$，得 $\ell=0, 16\omega^2(d^2-e^2)=1$。运动学 $2a^2M=Xw-A-w^2+a^4$ 在此的常数项虚部给 $B=0$，实部给 $A=d^2(d^2-e^2)+\omega e^2$；其一次项虚、实部依次给 $H=0, 2d\omega+Qe^2=2de^2$。

两端 $w-\sigma z=H_0-\sigma d e^2/a+O(a^{-2})$，$p/z\to\sigma u$。用精确恒等式
$$
 (w-\sigma z)'=A+(w-\sigma z)^2+2\sigma z(L-\sigma M),\qquad L=w-p .
$$
若 $u(1-u)\ne0$，右式要求 $L-\sigma M$ 首项为非零常数乘 $a^{-1}$，而 $L+\sigma M\sim 2\sigma(1-u)a^2$。这会在无穷点使 $J=L^2+M^2$ 有极，违反 SPATIAL_CURVE_STRAIN_NORM.md。因此 $u=0,1$。当 $u=1$，$p/z\to\sigma$，配套SPATIAL_CURVE_INFINITY_OFFSET.md 给 $L,M$ 各自正则。此时 $L=((Q-d)+\omega/a)v$，所以 $Q=d, \omega=e^2/2$。

置 $b=d^2,\ r=(e/d)^2,\ x=a/d,\ y=v/d$，则 $0<r<1, y^2=r-(x-1)^2$。二次速度支上 $V/b=r/2+x+x^2$，将原第一必要行乘清分母并除 $b^5$，其偶部的 $x^5$ 系数是 $-8r^2$。若零纤维改为有界 $p$ 但仍含两个二重零，则 $V(0)=0$，从而 $\omega=\ell=0$；运动学的常数项迫 $B=0, A=d^2(d^2-e^2)$，因为 $M=O(1/a)$。这一情形的二次顶阶写成 $(u+Hv/a)a^2$，同一 $J$ 论证要求两端系数各为零或一，而两者共轭，故 $H=0, u\in\{0,1\}$。当 $u=1$ 时仍有 $Q=d$，此时偶部 $x^4$ 系数为 $-2r^2$。两个系数在程序内直接从原行断言。

## 一次速度的两个精确必要候选

记 $j=\omega/b, t=j/r, q=Q/d=2(1-t),\ \mu=m/b$。此时 $b^{-3}=16t^2r^2(1-r),\ tr\ne0$。物理数据为
$$
 z=bx^2,\quad w=-b(x+1)y,\quad V=b(j+qx),\quad
 p=-b(j+qx)y/x,\quad M=b(x^2-qx+q-1-r/2-j),\quad A=b^2(1-r+jr).
$$
在算术环 $\mathbb Q[y,x,x^{-1}]/(y^2-r+(x-1)^2)$ 内代入原必要行 $D,F_2$；用的是配套spatial_curve_zero_norm.py 的 sources()[0]、sources()[2]。即 $F_2$ 从第二行加 $D$ 的有理倍数而来；仅清除整幂 $z$ 及非零 $b$。$D$ 的 $yx^3$ 系数为 $12b^3h_{03}(r+2)$，故 $h_{03}=0$。在 $D/b^5$ 的偶部记 $d_i=[x^i]D/b^5$；令
$$
 a_1=(2d_1+rd_4)/r,\qquad a_2=(2(t-1)d_4-d_3)/(2r).
$$
两式消去 $k_1,h_{12}$，均为 $\mu$ 的二次式，不含别的剖面常数。将 $F_2/b^6$ 的 $x^{-1}$ 系数除以 $-16r^3t^3(r-1)$，得到
$$
 c=(10r^2-4r-24)t^2+(-13r^2-20r+36)t-6r^2+18r-12 .
$$
程序以精确有理算术重建这些式。取 $W=\operatorname{Res}_\mu(a_1,a_2),\ R=\operatorname{Res}_t(W,c)$。$R$ 本原化后仅有各一次的 $r-1$ 和不可约 27 次因子。Sturm 精确判定后者在 $(0,1)$ 有两根，并用有理端点分别隔离到宽度 $10^{-95}$。对每一隔离区，先计算 $W,c$ 关于 $t$ 的一次子结式，再计算 $a_1,a_2$ 关于 $\mu$ 的一次子结式。Arb 对每个一次式的首项给严格正的绝对值下界；故在整个隔离区，线性回代覆盖可能的所有共同根。得到的两组 $(r,t,\mu)$ 约为 $(0.270579401185,0.364623412009,-0.308167408611)$ 与 $(0.589659730423,0.612692468127,-0.806840921625)$。这些小数仅用于识别根。

## Frenet 旋转及净位移的全误差

每沿物理卵形一周，$\theta$ 走过 $2\pi$。两组参数均有 $j,q>0$。取正初始取向，令 $g=1/(j+qx),\ c_1=\mu+1+r/2-q, c_2=2j\sqrt{1-r},\ P=2\pi$，$x=1+\sqrt r\cos\theta$。标架、缩放位置 $\eta=b\gamma$ 满足
$$
 F_\theta=F[\Omega]_\times,\quad \eta_\theta=gFe_1,\qquad
 \Omega=(1+c_1g,0,c_2g/x).
$$
令单周标架的单位四元数提升为 $Q(P)=(Q_0,\vec Q)$，初始四元数为 1，$I=\eta(P)-\eta(0)$。若 $S=\vec Q\cdot I\ne0$，则单周旋转有轴 $\vec Q$，且任意 $N$ 周位移沿该向量的投影为 $N S$。所以空间位置绝不闭合。

采用 $n=8192$ 段公等长 $h=P/n$。每段取中点常量 $(\Omega_j,g_j)$。从单位四元数出发逐段右乘 $(\cos(h|\Omega_j|/2),\sin(h|\Omega_j|/2)\Omega_j/|\Omega_j|)$，得到 $Q_n$，并用各段左端四元数产生的旋转 $F_j$ 积分 $I_n=h\sum_j g_j F_j e_1$。全部输入代数区间及三角函数用 500 二进制位 Arb 区间传递。以下解析误差加在该区间外。

设 $G=\sup|g|,G_1=\sup|g'|,O=\sup|\Omega|,O_1=\sup|\Omega'|$ 的上界。单位标架及四元数传播是等距的，Duhamel 公式在任意网点分别给出标架误差 $PhO_1/2$ 及四元数欧氏误差 $PhO_1/4$。这是将段内中点冻结误差 $hO_1/2$ 积分，四元数生成元多一个 $1/2$。从左端走到段内任意点，精确标架再变化至多 $hO$。故
$$
 |I-I_n|\le Ph\{G(PO_1/2+O)+G_1/2\},\qquad
 |S-\vec Q_n\cdot I_n|\le Ph\{G(3PO_1/4+O)+G_1/2\}.
$$
最后使用 $|I|\le PG$ 和 $|\vec Q_n|\le1$。这些对两组根区间均一致。程序取
$$
 x_*=1-\sqrt r, H_*=j+qx_*, G=1/H_*, G_1=q\sqrt r/H_*^2, K=c_2/(x_*H_*), O=1+|c_1|/H_*+K, O_1=|c_1|G_1+K\sqrt r(1/x_*+q/H_*).
$$
第一次的点积包围中心为 4.37935502375524，解析误差小于 0.069；第二次为 $-2.88764786924511$，解析误差小于 0.758。两者的区间均严格离零。原方程、实根、Frenet 和位移用同一条冷算入口
```bash
python spatial_curve_quartic_period.py
```
[物理行变换](../reproduction/proofs/spatial_curve_period_rows.py) 和[区间核验入口](../reproduction/proofs/spatial_curve_quartic_period.py)共同重建上述区间。

同一无穷极点分拆的有界 $p$ 分支见[零纤维有界时的排除](SPATIAL_CURVE_QUARTIC_BOUNDED.md)。四个简单无穷点的情形须另证，已知其[弧长参数的形式](SPATIAL_CURVE_QUARTIC_CLOCK.md)。
