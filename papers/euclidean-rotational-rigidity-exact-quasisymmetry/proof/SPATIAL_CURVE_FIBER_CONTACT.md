# 从完整相位下降到剪切曲线，以及全强零纤维的排除

令 $C$ 为变曲率周期轴的完整相位曲线，$S$ 为 $\mathbb C(z,w)$ 的光滑紧模型。记 $\pi:C\longrightarrow S,\ n=\deg\pi$。由[全局弧长定理](spatial_curve_infinity_clock/SPATIAL_CURVE_GLOBAL_CLOCK.md)，$X=d/ds$ 是 $C$ 上的全纯向量场。

### 在一个临界剪切极点或一对强速度零点下降

微分 $d\pi$ 把 $X$ 送到 $\pi^*TS$ 的全纯截面 $V$。在 $S$ 的参数 $v$ 中取其系数的域迹，按切向量的坐标变换律拼接为 $\operatorname{Tr}V$；在分歧点，局部全纯函数之迹仍全纯。差截面
$$
              D=V-\pi^*\operatorname{Tr}V/n
$$
全纯。若非零，其零除子次数恰为 $n(2-2g(S))\le2n$。

若 $Q\in S$ 为 $z=0$ 上的剪切极点，每个提升点都属于[临界剪切](spatial_curve_critical_clock/PROOF.md)；其他极阶已由[快支](SPATIAL_CURVE_FOURTH_FAST_ZERO.md)与[严格慢支](spatial_curve_strict_slow_fourth/PROOF.md)排除。$y=1/w$ 在每个提升为参数，故 $y$ 在 $Q$ 也为参数，共有 $n$ 个无分歧提升。$z=O(y^2),\ M=O(1/y)$，原运动学给
$$
       Xy=-1-Ay^2+y^2z^2-2y^2zM=-1-Ay^2+O(y^3).
$$
平均也有相同的前三项，于是 $D$ 在每个提升至少三重零，超过 $2n$。

另一种情形是 $A>0$，存在 $z=0,\ w\to b,\ p=Xz/(2z)$ 发散的点。[强速度零点的第四阶原行](SPATIAL_CURVE_FOURTH_STRONG_ZERO.md)给 $b^2=-A/2$。此 $Q$ 的所有提升都有发散的 $p$，因为有界 $p$ 会要求 $b^2=-A$。每点 $w-b$ 都是参数，原因是 $X$ 在此非零且 $Xw(0)=A/2\ne0$。$z$ 有二重零，$M$ 有界，所以
$$
              Xw=A+w^2+O((w-b)^2).
$$
共轭点 $\bar Q$ 的剪切值为 $-b$，与 $Q$ 不同。同一估计给出至少 $2\cdot2n$ 个计重零点，亦矛盾。

故任一上述情形都有 $D=0$，$X$ 下降到 $S$。由 $p=Xz/(2z)$ 及 $M=(Xw-A-w^2+z^2)/(2z)$，全部相位生成元都属于 $\mathbb C(z,w)$，即 $C=S$。证明没有假设投影的平面像光滑。

### 若剪切处处有界，至少有两个有界速度的零点

由[有界剪切剖面定理](SPATIAL_CURVE_PROFILE_OBSTRUCTION.md)，只需考虑 $A>0,\ h_{03}=h_{13}=0,\ C\simeq\mathbb P^1,\ d=\deg z\ge6$。以下反设 $z=0$ 处的 $p$ 处处发散。上节给 $C=S$。每个 $z$ 零点二重，剪切值为 $b=\pm i\sqrt{A/2}$；由实共轭，每种剪切值的点数同为 $N$，故 $d=4N$。

同一 $b$ 的全部芽在 $(z,w)$ 平面至少有五阶交数。确切地，取 $a=\sqrt z,\ Xa=i/4+q_2a^2+O(a^3)$，写 $v=M(0)$。在已有的[强零点剖面方程](SPATIAL_CURVE_STRONG_ZERO.md)中，以 $d_0,f_0$ 记原文的 $d,f$。代入 $q_1=0,A=-2b^2,h_{03}=h_{13}=0$，有
$$
             \partial_v f_0-2d_0=4b^2\ne0.
$$
$d_0$ 无 $v$，因此固定剖面的 $v$ 唯一。随后原行 $S_3$ 对 $q_2$ 一次，主元 $128(5b-3q_1)=640b\ne0$，其他自由高阶射流尚未出现，故 $q_2$ 也唯一。[首个主元的精确核验](../reproduction/proofs/spatial_curve_fourth_strong_zero.py) · [下一阶原行的精确核验](../reproduction/proofs/spatial_curve_strong_zero_resonances.py)

令 $w=b+w_1a+w_2a^2+w_3a^3+O(a^4)$。将 $Xa\,w_a=A+w^2-a^4+2a^2M$ 展开至二阶。$w_1=(A+b^2)/(i/4)\ne0$，随后 $w_2,w_3$ 逐项只依赖已经固定的系数。把 $a$ 反解为 $w-b$ 的幂级数再平方，同一 $b$ 的所有 $z(w)$ 到四次项相同。因此两条不同的局部分支交数至少五。

取 $U=w+iz,V=w-iz$。二者在无穷处的极点按斜率 $\pm i$ 分开，其余点没有极，故各自次数为 $d/2=2N$。由于 $C=S$，平面像在 $\mathbb P^1\times\mathbb P^1$ 的双次数为 $(2N,2N)$，算术亏格 $(2N-1)^2$。在 $b$ 与 $-b$ 两点，$(U,V)$ 是 $(z,w)$ 的可逆线性变换。仅这些光滑分支的两两交数给出的亏格损失就至少为
$$
                 2\cdot5\binom{N}{2}=5N(N-1).
$$
故 $N(N-1)\le1$，正整数 $N$ 只能为一，得到 $d=4$，与六次下界矛盾。

于是至少有一个零点的 $p$ 有界；$w(0)=\pm i\sqrt A$ 使其共轭点不同。这两个点恰是有理曲线上 $X$ 的两个简单零点。其余 $z$ 零点（若有）只能是上述强速度零点。这一结论尚允许两种零点并存，也允许所有零点都是向量场的两个定点。

最后一种情形也给 $C=S$。取 $X$ 两个零点为 $u=0,\infty$，则 $X=\alpha u\partial_u$。它们在 $S$ 上的像 $Q_1,Q_2$ 的剪切值为不同的 $\pm i\sqrt A$。因为 $z$ 无其他零点，$\pi$ 在 $Q_1,Q_2$ 上均只有一个提升。由 Riemann–Hurwitz，$S$ 有理。在 $S$ 上取以 $Q_1,Q_2$ 为单零单极的参数 $v$。则 $v\circ\pi$ 的除子为 $n[0]-n[\infty]$，即 $v\circ\pi=\beta u^n$；故 $Xv=n\alpha v$ 已下降，完整相位属于 $\mathbb C(z,w)$。这与前述两种下降合在一起，覆盖所有固定实剖面的非圆候选。
