# 非圆实闭磁轴的有理曲线归约

本文的平衡问题问光滑欧氏实心环面上是否存在处处非零的磁场，满足无外力标量压强平衡、所有正则磁面上非零的压强导数、无有理平台的非常数旋转变换、全体积固定螺旋度的精确拟对称及开环壳上的磁镜俘获，并且没有保持环面、磁场及压强的连续欧氏对称群。[本文的平衡假设](../paper.md)

对真实非圆轴，取弧长 $s$、曲率 $\kappa$、挠率 $\tau$，置 $z=1/(4\kappa^2)$、$X=d/ds$、$p=Xz/(2z)$、$L=w-p$、$M=z+m-\tau$。这里的 $p$ 是曲率半径的对数导数。令 $A$ 是归一化后的横向磁通 Hessian 参数。

1. 整轴横向退化分支及圆轴已有刚性定理。变曲率轴的一维相位曲线归一化后，$X$ 在其光滑紧化上全纯。秩一 $A=0$ 已排除，余下 $A>0$。[退化磁轴](FLAT_RIGIDITY.md) · [圆轴](CIRCULAR_UNIQUENESS.md) · [整曲线的弧长流](spatial_curve_infinity_clock/SPATIAL_CURVE_GLOBAL_CLOCK.md) · [秩一剖面](SPATIAL_CURVE_RANKONE_RIGIDITY.md)
2. 剪切 $w$ 在 $0<|z|<\infty$ 没有极点。若在 $z=0$ 有极，仅有三个临界中心需要检验。剖面必须满足 $h_{03}=h_{13}=0$。椭圆曲线上，零纤维全部临界、部分临界、全部剪切有界三类均有矛盾。有理曲线上，两个弱临界中心被实对合排除，耦合临界中心被原始第四横向阶排除。因而实际相位是有理曲线，$w$ 在 $z=0$ 有界。[有限非零纤维](SPATIAL_CURVE_FOURTH_JOINT_POLE.md) · [严格慢极点](spatial_curve_strict_slow_fourth/PROOF.md) · [七阶条件](spatial_curve_critical_seventh/PROOF.md) · [纯临界椭圆纤维](spatial_curve_elliptic_zero/ELLIPTIC_CRITICAL_ZEROS.md) · [混合椭圆纤维](spatial_curve_elliptic_mixed/ELLIPTIC_MIXED_ZEROS.md) · [全有界椭圆纤维](SPATIAL_CURVE_PROFILE_OBSTRUCTION.md) · [弱临界实对合](spatial_curve_critical_involution/PROOF.md) · [耦合临界极点](spatial_curve_critical_coupled_fourth/PROOF.md)
3. 取相位参数 $t$，可写 $X=i\Omega t\partial_t$，实物理轨道为 $|t|=1$，其中 $\Omega>0$。有理函数域为 $\mathbb C(t)=\mathbb C(z,w)$。$t=0,\infty$ 恰是 $X$ 的两个定点，都是 $z=0$ 且 $w=b,\ b^2=-A$。其余 $z=0$ 点若有，则成共轭对，都是二重零点。在其弧长坐标 $\sigma=s-s_0$ 中，
   $$
   z=-\sigma^2/16+O(\sigma^4),\quad w=b_s+(A/2)\sigma+O(\sigma^2),\quad b_s^2=-A/2,\quad M=M_s+O(\sigma^2).
   $$
   同一剖面的 $M_s$ 唯一。以上零点在复延拓上，真实物理轴上 $z>0$。[零纤维与函数域下降](SPATIAL_CURVE_FIBER_CONTACT.md) · [原始第四阶](SPATIAL_CURVE_FOURTH_STRONG_ZERO.md)
4. 如果只有两个定点，$M$ 不可能在二者均有界。此时弧长原行使 $L^2+M^2$ 在整条曲线上为常数，复分式参数化和完整的 47 项原行排除四次及六次，亦给出无更高次数的证明。[有限应变定理](spatial_curve_rational_bounded_strain/CURVE_RATIONAL_BOUNDED_STRAIN.md)

5. 若只有两个定点，局部欧氏第四槽排除弱应变极点。对强应变极点，原物理行迫使定点比值仅有三个值。扣去两个端点的零极阶后，Cayley 变换在两端全分歧，强迫实际相位域下降，剩余四次的情形已排除。[弱极点](spatial_curve_weak_stationary_strain/CURVE_WEAK_FINITE_STRAIN_QUARTIC.md) · [强中心分类](spatial_curve_mixed_stationary/PROOF.md) · [纯双定点的全分歧](spatial_curve_rational_cayley/CURVE_RATIONAL_STRONG_FIXED_CAYLEY.md)
6. 若有额外二重零点，其共同剖面与两个定点的强应变极点不相容，故两个定点的第二应变有界。原第四阶旋度再迫使定点的迹有界。强点上的极部把平方范数、迹和第三个二次量表达为同一个有理函数的二次多项式。由无条件定点方程和强点原行得到矛盾。[强应变的共同剖面消元](spatial_curve_mixed_stationary/PROOF.md) · [定点的第四阶原式](SPATIAL_CURVE_BOUNDED_STATIONARY_FOURTH.md) · [有界迹混合情形的全分支检验](spatial_curve_regular_trace/PROOF.md)

由以上归约，不存在具备这些必要条件的非圆、变曲率、正定实有理相位曲线。这一结论的本文的平衡问题应用还依赖光滑磁轴到相位曲线、圆轴到全体积对称性等上游定理。
