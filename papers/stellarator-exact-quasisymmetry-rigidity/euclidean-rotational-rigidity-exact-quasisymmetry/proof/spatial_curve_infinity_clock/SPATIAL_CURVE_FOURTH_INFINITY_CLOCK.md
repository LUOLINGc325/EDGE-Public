# 非零缩放斜率下两个无穷纤维分歧的排除

设一维不可约实际相位曲线满足第四横向阶的平衡原行，置
$x=1/z,\ E=x\partial_x,\ Q=xp,\ P=Q(0),\ \sigma=\lim xw,\ H=w-\sigma/x,\ n=L-\sigma M$。已有无穷纤维界给 $\sigma=\pm i$，$H$ 有界，$X=-2Q\partial_x$，$XH=A+H^2+2\sigma n/x$。在下列两类中心，$z,p$ 在实际相位正规化上均有简单极，故时间微分 $ds=-dx/(2Q)$ 正常且非零。以下取 $\sigma=i$，负号由复共轭给出。

1. $P\ne0,i$，任意极限应变范数。若 $K=n/x$ 非零，旧三行的指标子式已排除非整数阶。若 $K(0)=0$，旧三行给出 $K=xV$ 且 $V$ 有界。设 $r>0$ 为 $Q,V$ 的首个非整数幂。旧三行把中心唯一限制为

$$
 P={3i\over2(4-r)},\qquad V(0)={-i(r-1)(4-r)\over48(r-2)(r+2)}.
$$

2. $P=i,\ B=M(0)\ne0$。旧三行给出任意可能的首非整数阶只有 $r=1/2$，且 $n=x^2 V,\ V(0)=-i/16$。这些旧结论及全部非退化分支的逐行推导见 SPATIAL_CURVE_INFINITY_POLAR_TIME.md。

直接从原物理旋度二阶 $(1,0)$ 和四阶 $(0,3)$ 分量取证。两图都令 $y^2=x$，$a=1/y$，剪切 $w=i/y^2+H$。第一图中
$Q$ 为首未知，$\tau=m+iH-iQ/y^2-iy^4V$。
第二图首未知改为 $M$，$Q=i+y^2(H-iM)-y^6V$，$\tau=m+y^{-2}-M$。
两图同有 $XH=A+H^2+2iy^2V$。
对含两套 Euler 射流 $U_j=E^jU,V_j=E^jV$ 及 $H$ 的每个系数 $f$，原导子为

$$
 X(y^k f)=-Qy^{k-2}\left(kf+2\sum_j(U_{j+1}f_{U_j}+V_{j+1}f_{V_j})\right)
 +y^k(A+H^2+2iy^2V)f_H.
$$

重建两行时保留所有四阶、五阶磁通系数。第一图两个原分量相对 $y$ 的最低整次为 $-2,-8$，第二图为 $0,-6$。计算在完整符号 Euler 射流环逐项验证所有更低系数恒零。除掉相应最低幂之后，两个原分量都是 $x$ 的整幂多项式。目标阶 $x^r$ 只能来自最低次系数的线性化，因更低幂都是整数，且动力学给出的 $H$ 首个非整数阶严格晚于 $r$。两列系数由 $\sum_j r^j\partial_{U_j}$、$\sum_j r^j\partial_{V_j}$ 在中心取值。

第一图用二阶原行中心解出 $h_{12}$ 后，代入上列 $P,V(0)$，所得两行列式为

$$
 {-139968 i\,r(r-3)^2(r-1)(r+1)(2r-5)\over (r-4)^7(r+2)}.
$$

唯一非整正零点 $5/2$ 给 $P=i$，与该图前提矛盾。在第二图用三阶 $(0,2)$ 原行中心解出
$h_{12}=Ak_1-2Am+3Hh_{03}-iHm^2+4iV(0)+17/8$，同一变分矩阵为

$$
 \begin{pmatrix}12&288iB\\32i&-6528B\end{pmatrix},\qquad \det=-69120B\ne0 .
$$

于是两图全部相位生成元在 $x$ 的 Laurent 整数格内，而 $x$ 本身属于实际相位域。因此 $x$ 是正规化参数，弧长导子在这些点没有极。

精确计算入口可在对应复现目录运行 [`python verify.py`](../../reproduction/proofs/spatial_curve_infinity_clock/verify.py)。其输入来自原物理递推 `orthogonal_axis_certificate.physical_curl_slots`，使用精确有理多项式并保留 $\sigma^2=-1$。
