# 真实非圆闭轴的归一化横向 Hessian 必须正定

设普通非圆实闭轴具有非恒定 $z=1/(4\kappa^2)$，完整相位在 $z$ 上代数。横向 Hessian 归一化为 $\operatorname{diag}(A,1)$，其中 $A\ge0$。以下排除全部 $A=0$ 剖面，包含 $h_{40}=0$ 的退化情形。秩一磁通极小给 $h_{30}=0$。用 $C$ 表示相位紧归一化，$X=d/ds,\ p=Xz/(2z),\ M=z+m-\tau$。[相位降维](SPATIAL_DIMENSION_ONE.md) · [全局弧长定理](spatial_curve_infinity_clock/SPATIAL_CURVE_GLOBAL_CLOCK.md)

### 零点上的两种有界剪切

先反设 $z=0$ 的某个点有有限 $w,p$。则 $X$ 在该点为零，紧化为有理曲线。因真实周期轨道覆盖实圆，$X$ 的全部零点是共轭的两个非实简单零点。若 $p(0)=0$，由 $Xz=2zp$ 在局部参数中直接得到至少二阶零。因此 $c=p(0)\ne0$。

运动学给 $w(0)=0$，且 $M=O(z^{-1/2})$。若 $M\sim n z^{-q}$，在 $q=1/2$ 与 $0<q<1/2$ 时，第二物理行的首系数分别为 $-9c^2 n$ 与 $4c^2(q-2)(q+1)$（后一项已除非零归一化），均不容许 $c\ne0$。此处不需要 $h_{40}\ne0$。所以 $M$ 有限。由前三原行组成的正则余式给 $c^2=-8h_{40}$，于是 $h_{40}\ne0$。有限中心的指标递推表明 $p,M$ 关于 $z$ 为整次级数，且 $w=O(z)$。[有限参数零点的推导](SPATIAL_CURVE_RANKONE_FINITE_PARAMETER.md)

在此点取 $a=\sqrt z$，对欧氏旋度的第四阶 $(0,3)$ 分量直接估计。记 $L=w-p,\ L_j=X^jL,\ M_j=X^jM$。已有 $L_0\to-c,\ M_0=O(1)$，所有 $j\ge1$ 的 $L_j,M_j=O(z)$，因为 $X=2zp\partial_z$。给 $a,1/a,w$ 赋下界 $1,-1,2$，给正阶射流赋下界 $2$，其余均赋零。在 $A=h_{30}=0$ 后，完整原行的所有单项权至少 $-4$。恰达该权的仅有
$$
        -a^{-4}\left(\frac23 L_0^3+16L_0 h_{40}\right).
$$
故原行的 $a^{-4}$ 系数为 $-4c^3/3\ne0$。第五次磁通的六个参数均允许任意值。[从原始欧氏递推重建两项](../reproduction/proofs/spatial_curve_rankone_fourth_stationary.py)

若 $w$ 有限而 $p$ 有极，第四阶先给 $w(0)=[a](ap)=0$。[有限剪切强速度原行](SPATIAL_CURVE_FOURTH_STRONG_ZERO.md)中第三个剖面方程在此变成
$$
                    8h_{22}-31h_*+38=0,\qquad h_*=h_{12}.
$$
另一方面，只要存在一个剪切极点，其临界中心固定的 $h_*,h_{22}$ 就使这个式子依次取 $-2/27,\ 13547066/339889,\ 47451491/57904$，分别对应两个弱中心与耦合中心。这只比较同一条轴上的固定剖面，与亏格、两个点的位置无关。[三个精确余量](spatial_curve_elliptic_zero/ELLIPTIC_CRITICAL_ZEROS.md)

### 耗尽零纤维

若 $w$ 在全部零点有界，则秩一情形已由[常迹障碍](SPATIAL_CURVE_PROFILE_OBSTRUCTION.md)排除。若有剪切极点，则上节两段合起来排除了全部其他有界剪切零点。每个 $z=0$ 点都是 $y=1/w$ 简单、$z$ 二重的临界剪切极点，且同一剖面只取一种中心。[严格慢支](spatial_curve_strict_slow_fourth/PROOF.md) · [三个临界中心](spatial_curve_critical_seventh/PROOF.md)

对耦合中心，固定实剖面至多两种相反的 $M/w$ 值，每个值的展开唯一。对两个弱中心，$Z=5/2332$ 无正有理指标共振，最多一个点；$Z=-1/36$ 仅有指标 5，原三行在两倍该指标上的非零二次强迫使自由系数满足一次或二次的非零方程，最多两个点。这里使用[临界正规化](spatial_curve_critical_clock/PROOF.md)和[共振点数的二次界](SPATIAL_CURVE_SLOW_POLAR_DEGREE.md)。因此 $d=\deg z\le4$。[剪切曲线的下降与二次排除](SPATIAL_CURVE_LOW_DEGREES.md)迫 $d=4$。有理归一化的纯临界四次已由原行及平面分支的交数逐案排除。[两个弱极点和二重无穷情形](spatial_curve_quartic_slow_geometry/CURVE_QUARTIC_SLOW_GLOBAL.md) · [四个简单无穷点](spatial_curve_quartic_slow_geometry/CURVE_QUARTIC_SLOW_SIMPLE.md)

亏格一的纯弱中心由 $wx-Xx/2$ 的全部主部与留数降到二次，违反二次排除；纯耦合中心由椭圆反演化为四次模型，其物理原行给出两条互素多项式。亏格更高已由全局弧长定理排除。[椭圆两类的证明与计算](spatial_curve_elliptic_zero/ELLIPTIC_CRITICAL_ZEROS.md)

因此 $A=0$ 无法产生所需的非圆实闭轴。再由[有限剪切的剖面等式](SPATIAL_CURVE_PROFILE_OBSTRUCTION.md)及[所有临界剪切极点的 $A h_{03}=0$](spatial_curve_critical_seventh/PROOF.md)，完整剩余实剖面均满足 $A>0,\ h_{03}=h_{13}=0$。这些系数属于指定横向规范下的轴上 Taylor 展开；余下的正定相位及全域结论分别见[有理相位归约](SPATIAL_CURVE_RATIONAL_REMAINDER.md)和[磁面延拓](SMOOTH_CONTINUATION.md)。
