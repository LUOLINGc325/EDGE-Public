# 第四横向阶排除零纤维上发散最快的剪切

设非恒定 $z=1/(4\kappa^2)$ 的实际一维相位在其光滑紧化的某点有 $z\to0,\ w\to\infty$。对于 $z\sim Bw^\lambda$，此前的零纤维分类只许 $\lambda=-1$ 或 $\lambda\le-2$。**其中 $\lambda=-1$ 对全部固定实剖面均不可能。** 因而零点处的剪切极阶至多为 $z$ 零阶的一半；在所有有限非零 $z$ 处 $w$ 已无极点。[先前的零纤维分类](SPATIAL_CURVE_ZERO_SHEAR.md) · [有限非零曲率坐标处的排除](SPATIAL_CURVE_FOURTH_JOINT_POLE.md)

记 $L=w-p,\ M=z+m-\tau,\ K=h_{03}(Ak_1-2Am+3h_{12})-h_{13}$。在假设的快点，已知有 $\sigma^2=-1$，$y=(w-\sigma z)^{-1}$ 是局部参数，且
$$
 B=\lim zw=K/18\ne0,\quad
 h_{12}-Ak_1+2Am=-7/16,\qquad
 \lim z(L-\sigma M)/y=5/192.
$$
置 $x^2=y,\ a_0^2=B$。设 $a=\sqrt z$，写
$$
 a=a_0x(1+u_1x^2+u_2x^4+\cdots),\qquad
 n=L-\sigma M=5/(192B)+v_1x^2+v_2x^4+\cdots .
$$
所有轴量在 $y$ 中的整次性已由前三阶联合指标得出。在这里的二次覆盖上，物理运动学等价于
$$
 w=x^{-2}+\sigma z,\qquad
 Xx=-[1+(A+2\sigma z n)x^4]/(2x),\qquad
 \tau=m+\sigma x^{-2}-\sigma((Xx)a_x/a+n).
$$

记 $D=R_{2,1,0}$ 和 $V=R_{3,0,2}$ 为原始欧氏旋度槽。下表依次从原方程求解六个系数，所有主元均为单位。

| 所取系数 | 解出的量 | 主元 |
|---|---|---|
| $[x^{-4}]D$ | $v_1$ | $36$ |
| $[x^{-2}]D$ | $v_2$ | $-48$ |
| $[x^{0}]D$ | $v_3$ | $-180$ |
| $[x^{-6}]V$ | $u_1$ | $1457\sigma/(6B)$ |
| $[x^{2}]D$ | $v_4$ | $-360$ |
| $[x^{-4}]V$ | $u_2$ | $-614\sigma/(3B)$ |

代回第四横向阶，各个下式在含两符号及全剖面的有理系数环中恒成立：
$$
 B[x^{-12}]R_{4,0,3}=-1458,\qquad
 B[x^{-14}]R_{4,1,2}=-4374,\qquad
 B[x^{-18}]R_{4,3,0}=5832 .
$$
任何一式已与旋度余量为零矛盾。计算保留全部六个第五次横向磁通系数，在 $a/(a_0x)$、$n$ 中保留至 $x^{18}$ 及其未知余项，并在每次读取系数前检查可用精度。圆平衡给同一递推的独立阳性对照。[全符号原行及主元复算](../reproduction/proofs/spatial_curve_fourth_fast_zero.py) · [横向递推与圆平衡](SPATIAL_CURVE_FOURTH_FINITE_SHEAR.md)

当 $K\ne0$ 时，原三阶已经排除全部 $\lambda\le-2$ 的慢点。因此在该剖面类上 $w$ 在每个有限 $z$ 都正则。其余剖面上也有 $(w)_\infty|_{z=0}\le\tfrac12(z)_0$，结合无穷处 $w=\sigma z+O(1)$，得 $\deg z\le\deg w\le\tfrac32\deg z$。当 $K\ne0$ 取左端等号。[慢点排除的前提和无穷端展开](SPATIAL_CURVE_POLAR_PROJECTIONS.md)
