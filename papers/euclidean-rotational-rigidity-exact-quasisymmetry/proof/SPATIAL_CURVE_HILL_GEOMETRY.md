# 周期实轴的代数剪切属于轴几何函数域

设非圆闭磁轴有一维全相位，曲率变量 $z=1/(4\kappa^2)$ 非恒，以 $X=d/ds$ 记弧长导子，$p=Xz/(2z)$，$M=z+m-\tau$，$L=w-p$，$J=L^2+M^2$。每组剖面为固定实数，包括 $A=0$ 的磁通退化分支。令
$$
B=\mathbb C(z,p,\tau),\qquad E=B(w).
$$
则 **$E=B$**。允许 $p,\tau,w$ 对 $z$ 任意多值；本结论表示给出几何函数域后剪切不再产生扩张。

## 二次共轭和局部时间

由 [SPATIAL_CURVE_HILL_FIELD.md](SPATIAL_CURVE_HILL_FIELD.md) 的正 Floquet 解论证，若不是一次，则 $E/B$ 为二次，物理几何卵形的逆像包含两个不同的实连通分支。记 $\jmath$ 为该扩张的非平凡自同构，$w_+=w$，$w_-=\jmath^*w$。导子在特征零代数扩张上唯一延拓，故与 $\jmath$ 对易；两剪切满足同一组原行和
$$
 Xw_\pm=w_\pm^2+Q,\qquad Q=A+z^2+2z(m-\tau),\qquad
 X\Delta=(w_++w_-)\Delta,\quad \Delta=w_+-w_-\ne0.
$$
两支始终是在同一归一化曲线上同一点取两个函数的值。一个函数和对合点上原函数的值相等，故有极点与正则值配对时，对合点必为不同的点，且它们有同一 $z$、同一弧长微分 $\omega=dz/(2zp)$。

若 $\omega$ 在一点有极，$X$ 在那里正则且取零。以下只须考虑 $\omega$ 正则的点，取 $s=\int\omega$ 在该点为零。开始只把相位写成 $s$ 的收敛 Puiseux 芽，容许 $s$ 分歧。若 $Q$ 正则有界且两剪切有界，$X\log\Delta=w_++w_-$ 强迫 $\Delta$ 有非零极限，否则左端以非零正有理数乘 $1/s$ 起始。更一般地，若两剪切均有极且 $w_\pm\sim-1/s$, $Q=o(1/s^2)$，则
$$
 X\log(1/w_+-1/w_-)=-Q(1/w_++1/w_-)=o(1/s).
$$
两个倒数之差有正阶且非恒零，矛盾。

## 有限非零曲率值

取 $0<|z_0|<\infty$。有限弧长的局部分类 [SPATIAL_AXIS.md](SPATIAL_AXIS.md) 证明 $\tau$ 有极必有 $w\sim-1/s$ 且 $Q=O(1/s)$。此结论对两剪切同时成立，已由倒数之差排除。若 $\tau$ 有界，原四阶嵌入对任何剪切极均给出 $92160a_0^{20}=0$，其中 $a_0^2=z_0\ne0$，见 [spatial_curve_fourth_finite_shear.py](../reproduction/proofs/spatial_curve_fourth_finite_shear.py)。因此两剪切均有界；原有限弧长分类进一步给 $p$ 有界，且 $\Delta(0)\ne0$。

以 $D,F$ 记 spatial_arclength_certificate.reduced_rows() 的前两行。矩阵的形状可由冷算脚本逐单项复核。把每行在两剪切上的差除 $\Delta$，系数是 $z,z^{-1},w_+,w_-,p,\tau$ 和常剖面的正则多项式；此处可取 $a^2=z$ 的一个正则单位根。第一差行的唯一二阶项为 $16X^2p$，其余项对 $Xp,X\tau$ 仿射。第二差行的唯一三阶项为 $-16X^3\tau$；其余只有 $X^2p,X^2\tau$ 的线性项及 $Xp,X\tau$ 的次数至多二的多项式。最高系数均为常数。代码验证剪切偏导数中的每种射流单项；在特征零中，对剪切幂取除差保留这些支撑上界和两个主元。

假设有首个非整弧长次数 $r>0$。由 $Xz=2zp$ 及 Riccati 运动学，$z,w_+,w_-$ 的首个非整项至少比 $p,\tau$ 的最低非整项晚一阶。减去低阶整幂背景并分别取两行的 $s^{r-2},s^{r-3}$ 系数，得到 $16r(r-1)\delta p=0$ 和 $-16r(r-1)(r-2)\delta\tau=0$。因为各变量有界，两个一阶扰动的乘积至少为 $s^{2r-2}$，也严格晚于第二主项。没有这样的 $r$。故所有几何和剪切生成元都在 $\mathbb C((s))$。完整函数域含每点的某个有理函数局部参数，故 $s$ 在此点无分歧，$X$ 正则。

## 零纤维

若有一支 $w$ 发散，[SPATIAL_CURVE_ZERO_NORM.md](SPATIAL_CURVE_ZERO_NORM.md) 和 [SPATIAL_CURVE_ZERO_SHEAR.md](SPATIAL_CURVE_ZERO_SHEAR.md) 给 $Xw\sim w^2$，$z\sim Z w^\lambda$，$\lambda<0$，$p/w\to\lambda/2$。此处自动是有限弧长，$w\sim-1/s$，$Q=o(s^{-2})$。由倒数之差，另一支必有界。若 $w_+,w_-$ 均有界而 $\omega$ 在零点正则，$X\log z=2p$ 强迫 $p$ 有极。因此在一切有限弧长零点都有至少一支 $w$ 有界而 $p$ 有极。[SPATIAL_CURVE_ZERO_SHEAR.md](SPATIAL_CURVE_ZERO_SHEAR.md) 第三节的原行指标遂给
$$
 a=\sqrt z,\qquad p\sim c/a,\quad c^2=-1/16,\qquad
 Xa=ap\to c,\quad M,\tau\text{ 有界}.
$$
该节同时证明 $z,p,\tau$ 和此有界剪切生成的全相位域对 $a$ 为整次 Laurent 芽，且 $1/p$ 的一次项非零。任选一支都与 $B$ 一起生成 $E$，所以这已经证明 $s$ 为局部参数，$z$ 在每个此类点恰二重零。亦可直接对另一支在 $s$ 中解正则 Riccati 方程：有限值取 $w$，发散值取 $1/w$。后者的极为简单极且 $\operatorname{Res}(w\omega)=-1$。在混合点上 $p/w\to-1$，给 $\lambda=-2,Z=-1/16$；留数计数容许这种混合点。

## 无穷纤维

所有无穷点已有 $w_\pm=\sigma_\pm z+O(1)$，$\sigma_\pm^2=-1$, $p=O(z)$。两斜率相反时，$\Delta\sim2\sigma_+z$；$X\log\Delta=2p(1+o(1))$ 右端 $w_++w_-$ 有界，故 $p$ 有界，$\omega$ 有极，且 $X$ 取零。两斜率相同 $\sigma$ 时，$\Delta$ 有界；非零常值将使 $X\log\Delta=o(z)$，和右端 $2\sigma z+O(1)$ 矛盾。于是 $\Delta\sim c_1 z^{-r}$，$r>0,c_1\ne0$，$P=\lim p/z=-\sigma/r$。[SPATIAL_CURVE_HILL_FIELD.md](SPATIAL_CURVE_HILL_FIELD.md) 的第一原行剪切除差主项对 $\sigma=i$ 为 $192(P-i)(P-i/6)(P+i)$，故 $P=-\sigma$，$r=1$，另一符号由共轭给出。

令 $x=1/z$, $K_\pm=(w_\pm-p-\sigma M)/x$。因 $J_\pm$ 有界且 $xM\to2$，$K_\pm$ 均有界。二者之差 $\Delta/x\to c_1\ne0$，故至少一支 $K_0\ne0$。[SPATIAL_CURVE_INFINITY_POLAR_TIME.md](SPATIAL_CURVE_INFINITY_POLAR_TIME.md) 第一张图的二行指标行列式为
$$
 16384 i K_0P^5 r^2(P-i)(r-2)^2(r-1),\qquad \sigma=i .
$$
其对 $P=-i$ 一切非整 $r>0$ 都非零，故该支生成元在 $x$ 中均整次。这一支已生成 $E$，所以 $x$ 是实际局部参数，$Xx=-2xp\to2\sigma$，且 $\operatorname{Res}(w\omega)=1/2$。也可重建另一支：令 $\Delta=xv$，选已知的 $w_+$ 后 $v_x=(2w_+/(Xx)-1/x-xv/(Xx))v$，两个简单极相消，系数正则。

## 全纯导子与留数

由所有纤维的局部结果，$X$ 是光滑紧化上的非零全纯向量场，故亏格至多一。亏格零的光滑实曲线有实点时同构于实射影直线，实部连通；这与实际二次扩张给出的两个不同实卵形矛盾。因此曲线为椭圆且 $X$ 无零点。相反无穷斜率以及一切无限时间端随即排除。令 $d=\deg z>0$。每个无穷点是 $z$ 的简单极，故共有 $d$ 个，$w\omega$ 在每处留数 $+1/2$。每个零点均为双零，故有 $d/2$ 个。$w$ 在零点要么正则，要么简单极且留数 $-1$。每个这样的极点被 $\jmath$ 单射到另一个零点，那里 $w$ 正则，因此简单极点数 $N\le d/4$。其余点 $w\omega$ 无极。总留数 $d/2-N\ge d/4>0$，违反紧 Riemann 曲面的留数定理。至此排除二次扩张。

逐项冷算入口为同目录的 [spatial_curve_hill_geometry.py](../reproduction/proofs/spatial_curve_hill_geometry.py)。它从配套的原嵌入重建有限点除差的完整射流支撑、共同无穷斜率的剪切多项式、相关 Euler 指标和四阶排除式，并运行精确圆平衡阳性对照。
