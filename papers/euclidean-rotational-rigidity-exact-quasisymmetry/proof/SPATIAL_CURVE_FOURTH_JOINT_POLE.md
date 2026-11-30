# 非恒曲率相曲线在全部有限非零曲率坐标处的正则性

令 $F=\mathbb C(z,p,\tau,w)$ 为实际非圆磁轴一维相位的函数域，$z=1/(4\kappa^2)$，$p=Xz/(2z)$，$X=d/ds$。对任意固定实剖面，在紧归一化上凡 $z=Z\in\mathbb C^\times$ 的点，$w,\tau,p$ 都取有限值。此处的正则性指三个函数在归一化上无极点；弧长 $s$ 能否本身作为局部参数还取决于 $ds$。

在这样的点，以往的有限弧长及无限弧长端分类把无界情形归于剪切极点。挠率有界的剪切极点由第四阶横向旋度排除。余下挠率与剪切同时发散。[局部端点的分类](SPATIAL_AXIS.md) · [挠率有界的情形](SPATIAL_CURVE_FOURTH_FINITE_SHEAR.md)

记 $L=w-p,M=z+m-\tau$。共同极点存在 $\sigma^2=-1$，使 $n=L-\sigma M$ 在 $y=(w-\sigma z)^{-1}$ 中为 $O(y)$。$y$ 是真正的局部参数，$p$ 正则。令 $h_*=h_{12}-Ak_1+2Am,\ \eta=m^2+3\sigma h_{03},\ N=\lim zn/y$。前三阶原行给出两个必要中心。[共同极点展开与指标](SPATIAL_CURVE_POLAR_PROJECTIONS.md)

| $Z\eta$ | $h_*$ | $N$ | 四阶余项乘 $Z$ |
|---|---|---|---|
| $1/16$ | $5/4$ | $0$ | $200$ |
| $185/912$ | $151/76$ | $-5/228$ | $-36960/19$ |

取 $a_0^2=Z$，写 $a=\sqrt z=a_0(1+u_1y+\cdots),\ n=(N/Z)y+n_1y^2+\cdots$。由运动学逐项有
$$
 w=y^{-1}+\sigma z,\qquad
 Xy=-1-(A+2\sigma z n)y^2,\qquad
 p=(Xy)a_y/a,\qquad \tau=m+\sigma/y-\sigma(p+n).
$$
取原始欧氏旋度槽 $D=[y^{-1}]R_{2,1,0}$、$U=[y^{-8}]R_{4,3,0}$。把
$$
 h_{03}=-\sigma\big((Z\eta)/Z-m^2\big)/3,\qquad h_{12}=h_*+Ak_1-2Am
$$
代入，在 $\mathbb Q[\sigma,a_0,a_0^{-1},\ldots]/(\sigma^2+1)$ 中恰有
$$
 Z\left[ U-\frac{1268\sigma a_0^{-2}+620a_0^{-4}u_1}{9}D \right]
 =
 \begin{cases}
    200,& Z\eta=1/16,\\
    -36960/19,& Z\eta=185/912 .
 \end{cases}
$$
两个符号、两个中心的所有其余剖面和轴系数均自由。计算直接保留六个五次剖面以及 $a,n$ 至 $O(y^8)$ 的不定余项，程序逐槽追踪精度并在读取指定系数时检查。光滑平衡要求 $U=D=0$，与最后一列矛盾。[原方程复算](../reproduction/proofs/spatial_curve_fourth_joint_pole.py) · [第四阶的推导和精确圆平衡校验](SPATIAL_CURVE_FOURTH_FINITE_SHEAR.md)

因而 $w$ 的极点全在 $z=0,\infty$ 的纤维，$J=L^2+M^2$ 的极点全在 $z=0$。在无穷纤维 $w=\sigma z+O(1)$，故 $\deg w=\deg z+\sum_{P:z(P)=0}\max(0,-\operatorname{ord}_P w)$。若 $K=h_{03}(Ak_1-2Am+3h_{12})-h_{13}\ne0$，零纤维有极者只可能为一对非实共轭简单极点；只有 $A>0,\ h_*=-7/16$ 才容许这对点。因此 $K\ne0$ 时 $\deg w$ 只可能等于 $\deg z$ 或 $\deg z+2$。[零纤维的快点和慢点](SPATIAL_CURVE_POLAR_PROJECTIONS.md) · [无穷纤维的有界差](SPATIAL_CURVE_INFINITY_SLOW_OFFSET.md)
