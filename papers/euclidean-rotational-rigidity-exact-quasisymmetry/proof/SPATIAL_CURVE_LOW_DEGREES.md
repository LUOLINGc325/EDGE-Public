# 实闭轴的二次与四次曲率投影

令 $F=\mathbb C(z,w,p,\tau)$ 为实际相位域，$z=1/(4\kappa^2)$ 非恒定，$K_s=\mathbb C(z,w)$ 为仅含曲率与剪切的投影域。以 $d=[F:\mathbb C(z)]$ 记曲率次数。所有结论允许任意固定实剖面及任意亚纯弧长。

* $[K_s:\mathbb C(z)]\ge4$。无穷纤维按剪切斜率 $+i,-i$ 实共轭且不重合，故 $[K_s:\mathbb C(z)]$ 及 $d$ 均为偶数。二次情形在每一种零纤维上都被排除；最后的实参数系统由特征零结式及 Sturm 实根计数排除。[二次投影的完整证明](CURVE_DEGREE_TWO_GLOBAL.md)
* 若 $w$ 在 $z=0$ 上处处有限，则 $d\ge6$。特别地，对于 $K=h_{03}(Ak_1-2Am+3h_{12})-h_{13}\ne0$ 的每个实剖面，均有 $d\ge6$。无穷远时间的正则性与亏格没有额外假设。[零纤维快剪切的排除](SPATIAL_CURVE_FOURTH_FAST_ZERO.md)

证明第二项。反设 $d=4$，则第一项迫 $F=K_s$。第四横向阶已排除所有有限非零 $z$ 处的剪切极点，故 $w$ 在每个有限 $z$ 处均正则。令 $U=w+iz,V=w-iz$。由 $w=\sigma z+O(1),\,\sigma=\pm i$，二者具有互不重合的极除子；实共轭给每个次数二。完整相位在 $(U,V)$ 中有双有理的 $(2,2)$ 像，算术亏格一，故归一化仅有亏格一或零。无穷纤维的点两两实共轭，因此只可能有两个二重极点或四个简单极点。[无穷纤维的两个方向](SPATIAL_CURVE_INFINITY_SLOW_OFFSET.md)

亏格一时，两种无穷纤维及所有亚纯弧长已由物理原行排除。[椭圆曲线的完整排除](CURVE_ELLIPTIC_MEROMORPHIC_CLOCK.md)

亏格零且有两个二重极点时，零纤维的 $p$ 有极与处处有界两支分别由有符号空间净位移及原行消元排除。[位置闭合障碍](SPATIAL_CURVE_QUARTIC_PERIOD.md) · [有界支](SPATIAL_CURVE_QUARTIC_BOUNDED.md)

亏格零且有四个简单极点时，先由真实闭轨与投影模型得到 $Xu=i\lambda u$，再对 $p$ 有极或有界两种零纤维逐一恢复真实轨形及全部特殊参数。第四横向阶、无损的有限特化及特征零理想给出矛盾。[弧长导子](SPATIAL_CURVE_QUARTIC_CLOCK.md) · [四个简单极点的分类与消元](spatial_curve_quartic_four_simple/PROOF_SHAPE.md)

因此四次候选若仍有机会成立，必须在 $K=0$ 的特殊剖面上，且 $z=0$ 有一个慢剪切极点 $z\sim B w^\lambda,\ \lambda\le-2$。更高次数仍须处理真实周期、标架与空间位置。
