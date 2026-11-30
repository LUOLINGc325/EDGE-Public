# 非圆实闭磁轴强制的剖面等式与剪切极点

对固定实剖面，设普通非圆实闭轴的完整相位在 $z=1/(4\kappa^2)$ 上一维且 $z$ 非恒定。令 $C$ 为其光滑紧归一化，$w$ 为剪切，$X=d/ds$，$p=Xz/(2z)$，$M=z+m-\tau$，$A\ge0$ 为横向二次型的归一化系数。必要条件为
$$
 K=h_{03}(Ak_1-2Am+3h_{12})-h_{13}=0 .
$$
若 $w$ 在 $z=0$ 的每个点有界，还必须同时满足
$$
 A>0,\quad h_{03}=h_{13}=0,\quad C\simeq\mathbb P^1,\quad [\mathbb C(C):\mathbb C(z)]\ge6.
$$
这里按复代数曲线遍历 $z$ 的纤维。真实物理轴上 $z>0$。这些都是完整平衡的必要条件。

**曲线与实周期。** 所有零点有界剪切时，可以直接得到 $X$ 全纯。[普通有限点](spatial_curve_ordinary_clock/SPATIAL_CURVE_ORDINARY_CLOCK.md) 和[无穷端](spatial_curve_infinity_clock/SPATIAL_CURVE_GLOBAL_CLOCK.md)已逐类处理。在 $z=0$，有界 $p$ 时，以局部参数 $v$ 写 $z=v^e c(v)$，得 $Xv=2p v/(e+v c'(v)/c(v))$；有极 $p$ 时，$a=\sqrt z$ 为参数且 $Xa(0)^2=-1/16$。故 $C$ 的亏格至多一。亏格一时 $X$ 处处非零，$\omega=ds$ 为无零全纯微分。亏格零时真实非恒周期轨道覆盖唯一实圆，$X$ 的两个零点是非实共轭的简单零点。覆盖的论证见[全局弧长定理](spatial_curve_infinity_clock/SPATIAL_CURVE_GLOBAL_CLOCK.md)。

**秩一。** 设 $A=0$，所有剪切有界。有极 $p$ 的零点由[第四横向阶](SPATIAL_CURVE_FOURTH_STRONG_ZERO.md)给 $w(0)=0$，故 $w^2/z$ 正则。任一有界 $p$ 的零点使 $X$ 消失，因而曲线有理，且此零点必须简单，$p(0)\ne0$。由 $M=O(z^{-1/2})$ 与 $Xw=w^2-z^2+2zM$ 知 $w(0)=0$。若 $w$ 有首阶 $z^\alpha,\ 0<\alpha<1/2$，左边有精确的 $\alpha$ 阶，右边各项的阶至少为 $\min(2\alpha,1/2)>\alpha$，矛盾。因此 $w^2/z$ 在每个零点正则。迹函数 $\mathcal T=(w^2+z^2)/(2z)$ 在所有其他点亦正则，于是为常数；[常迹实周期定理](SPATIAL_CURVE_CONSTANT_TRACE.md)已排除此情形。这里包括 $h_{40}=0$。

**正定剖面。** 设 $A>0$，所有剪切有界，且 $(h_{03},h_{13})\ne(0,0)$。由[第四阶零点等式](SPATIAL_CURVE_FOURTH_STRONG_ZERO.md)，每个 $z=0$ 都有有限 $p$。于是归一化有理，每个 $z=0$ 都是 $X$ 的零点，总共至多两个。

若 $h_{03}\ne0$，在有界 $p$ 零点，运动学给 $b=w(0)=\pm i\sqrt A$。原行的零纤维分类排除中间极阶 $0<-\operatorname{ord}_z M<1/2$。有限 $M$ 中心的 $z$ 为单参数，两个强 $M$ 分支上 $z$ 至多二重。用到的是 $b h_{03}$ 非实及相应指标，均不要求 $K\ne0$；$K$ 在旧全局计数中只用来排除剪切极点。若 $h_{03}=0,h_{13}\ne0$，则 $K=-h_{13}\ne0$；旧分类仅留下 $M\sim n/\sqrt z$ 的第二支，$z$ 二重。两种情形都给 $\deg z\le4$，与[有界剪切的六次下界](SPATIAL_CURVE_LOW_DEGREES.md)矛盾。在第二支也可直接对 $dz/(2zp)$ 取两个共轭零点的留数排除非实比值 $p(0)/b$。[零纤维的局部次数](SPATIAL_CURVE_FINITE_ZERO_DEGREE.md) · [两点留数](spatial_curve_infinity_clock/SPATIAL_CURVE_REAL_CLOCK_ZERO_FIBER.md)

**有界剪切时排除全部亏格一。** 余下 $A>0,\ h_{03}=h_{13}=0$。若 $C$ 为椭圆曲线，因 $X$ 无零，每个 $z=0$ 必有发散 $p$。在每点以 $t=s-s_0$ 作局部参数。[第四阶零点等式](SPATIAL_CURVE_FOURTH_STRONG_ZERO.md)给 $a'=i/4+O(a^2)$，因此 $z=-t^2/16+O(t^4)$。由 $w(0)=b,\ b^2=-A/2,\ M=O(1)$ 和 $Xw=A+w^2-z^2+2zM$ 得 $w=b+(A/2)t+O(t^2)$。于是
$$
             \operatorname{Res}_{t=0}\frac{w}{z}\,\omega=-8A .
$$
在 $z=\infty$ 处 $w/z\to\pm i$；其他有限处 $w/z$ 正则。全部留数之和为 $-8A$ 乘以 $z$ 的相异零点数。$A>0$，非恒定 $z$ 必有零点，违反紧曲线的留数定理。

最后，若某处 $w$ 无界，所有有限非零 $z$ 都已[排除剪切极点](SPATIAL_CURVE_FOURTH_JOINT_POLE.md)。在 $z=0$ 的[快剪切已排除](SPATIAL_CURVE_FOURTH_FAST_ZERO.md)，每一慢剪切分支的原行都要求 $K=0$。若 $w$ 在 $z=0$ 全部有界，则以上三段迫 $h_{03}=h_{13}=0$，也给出 $K=0$。所得剖面条件覆盖任意曲率投影次数。
