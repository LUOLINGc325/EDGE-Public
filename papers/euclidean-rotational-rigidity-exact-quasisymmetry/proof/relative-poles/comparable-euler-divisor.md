# 一般曲率纤维同阶极点的非零 Euler 第一积分

由欧氏旋度递推生成两条速度行和一条末行。在归一化第一积分 $y\ne0$ 的条件下，三行排除剪切和特征应变具有相同相对极阶的代数极点。结论容许 $\Gamma=0$、常比及任意固定实剖面。[欧氏旋度递推](../../reproduction/proofs/orthogonal_axis_certificate.py) · [投影后的原行](../../reproduction/relative-poles/comparable_projected_rows.json)

## 留数曲线

固定剖面。在一般曲率相对曲线上，设 $J=L^2+M^2\ne0$ 已代数于非恒定的 $z$，且 $w,L,M$ 同阶有极，$L/M\to\sigma,\ \sigma^2=-1$。在留数域的光滑射影模型上，写 $t=\mathrm{res}(w/(\sigma M))$，本图要求 $t\not\equiv0,1$。令 $\delta$ 为 $X_{\rm phys}/(\sigma M)$ 诱导的导子，并记
$$
 k=\mathrm{res}\,\delta\log M,\quad v=\delta k,\quad h=\delta\log J,\quad
 x=-\frac1{8zJ},\quad Y=\Gamma z,\quad P=-Ak_1+2Am+h_{12}.
$$
运动学给 $\delta t=t(t-k)$ 和 $\delta\log z=2(t-1)$。独立物理计算在整个剖面空间给出 $\delta v=V$、$\delta h=H$、$C=0$，其项数分别为 31、10、80，且严格满足
$$
 y=\frac{h+t/2}{xt}+4Y+2-P-\frac1t,\qquad \delta y=2ty.
$$
原行中各个 $Y^j$ 项都含 $(xt)^j$，故 $E=xtY$ 的混合图在 $x=0,t=0$ 仍正则。

若 $y\ne0$，上式和 $t\not\equiv0$ 使 $y$ 非恒定。把留数曲线上的导子写成 $\dot f=y\,df/dy$。因 $\delta y=2ty$，有 $\delta=2t\,\dot{}$。置 $n=1-1/t$ 和 $b=P-1$，首积等价于
$$
  n=\dot z/z,\qquad
  \dot J+(J-\Gamma)/4=\frac{n-b-y}{16z}.\tag{1}
$$
以下各个阶比均是该曲线上两个整数赋值的比，因而有理。即使所选投影不是局部参数，Puiseux 展开和计算仍然适用。

## $y$ 的极点和 $z$ 的零点

在一个 $y=\infty$ 的点写 $z\sim A y^\alpha$，$A\ne0$。有限非零 $z$ 对应 $\alpha=0$。若 $\alpha<1$，(1) 的右端等价于 $-y^{1-\alpha}/(16A)$。比较最高幂后得到
$$
 J\sim-\frac{y^{1-\alpha}}{16 A(5/4-\alpha)},\quad
 t\to t_0=\frac1{1-\alpha}>0,\quad
 x\to0,\quad E\to0,\quad h\to2,\quad k\to t_0,\quad v\to0 .
$$
其中 $\dot J/J\to1-\alpha$，而 $k=t-\delta\log t$。有限极限的 Puiseux 函数在此经 $\delta=2t y\partial_y$ 求导趋零，故 $\delta v\to0$。物理 $V,C$ 在上述中心的取值，以 $t$ 写 $t_0$，为
$$
 -(t+2)(7t^2-4),\qquad (-7t^4-36t^2-80t+96)/4 .
$$
它们在 $\mathbb Q[t]$ 中的首一最大公因式是 $t+2$。这排除 $t_0>0$。因此 $y$ 的每个极点均是 $z$ 的极点，且 $z$ 的极阶至少等于 $y$ 的极阶。

在 $y=y_*\in\mathbb C^\times$ 处若 $z\sim A\eta^p$，其中 $\eta=y-y_*$、$p>0$，则 $n\sim p y_*/\eta$，$t\sim-\eta/(p y_*)$。对 (1) 的最低幂积分得 $J\sim-1/(16z)$。于是
$$
 (t,h,k,v,x,Y)\longrightarrow(0,2,2/p,0,2,0).
$$
此处 $\delta$ 等价于 $(-2/p)\eta\partial_\eta$，所以 $\delta v\to0$。由实际行算得 $V=-2k(k+1)(k+2)$，与 $k=2/p>0$ 冲突。故 $z$ 的零点只在 $y=0$ 上方。

## 除子次数强迫的剩余端点

非恒定亚纯函数的零除子和极除子同次数。若每个 $y=0$ 点都有 $\mathrm{ord}(z)\le\mathrm{ord}(y)$，上一段的支撑结论给出 $\deg(z)_0\le\deg(y)_0$，而极点一端给出 $\deg(z)_\infty\ge\deg(y)_\infty$。所有不等式只能取等，非负差在各个点逐点为零，也不能有额外极点。因此 $\operatorname{div}(z)=\operatorname{div}(y)$，使 $z/y$ 在紧曲线上恒定。此时 $n=\dot z/z\equiv1$，与 $1/t$ 为非零域元素冲突。于是存在一个 $y=0$ 上的 $z$ 零点，使
$$
 \beta=\frac{\operatorname{ord}(z)}{\operatorname{ord}(y)}>1,\qquad
 n\to\beta,\qquad t\to t_0=\frac1{1-\beta}<0 .
$$

令 $U=z(J-\Gamma)$。由 (1)，
$$
 \dot U=(n-1/4)U+(n-b-y)/16.
$$
如 $U$ 有极，$\dot U/U$ 的极限应为负有理数，而右侧除以 $U$ 趋于 $\beta-1/4>0$。故 $U$ 有限，其极限为 $u=\lim zJ$，并有 $b=\beta+16(\beta-1/4)u$。由于 $t_0\ne0$，在此仍有 $k\to t_0,\ v\to0,\ \delta v\to0$。

若 $u=0$，则 $x\to\infty$，$P=\beta+1=2-1/t_0$。因为 $J$ 是非零亚纯函数，$\dot J/J$ 及 $h$ 有界。$Y\to0$，而 $V$ 关于 $x$ 至多一次。由实际 $V/x$ 的极限得到 $(3t_0^2-8)/2=0$，没有有理根。

若 $u\ne0$，写 $x_0=-1/(8u)$，则 $h\to 2-2t_0$ 且 $P=2-1/t_0-(3/2-2/t_0)/x_0$。在 $v=Y=0,\ k=t=t_0,\ x=x_0$ 处，两个实际行的剩余式为
$$
\begin{split}
2V&=(3t^2-8)x-24t^2-24t+16,\\
4C&=(6t^3+12t^2-48)x+9t^4-108t^3-156t^2-144t+96.
\end{split}
$$
直接将 $V,C$ 视为关于 $x$ 的一次式取结式，得到
$$
 \frac38\,t^2(t-2)(9t^3-42t^2-120t-32).
$$
三次式在模 7 的七个剩余类依次取值 $3,4,3,5,1,3,2$。首系数 9 与 7 互素，因此任何有理根的分母也与 7 互素。此式排除有理 $t_0<0$。两种 $u$ 均不允许除子次数所迫的端点，证毕。

## 对快特征分支的覆盖

互补的 $y=0$ 等阶端由[零第一积分](comparable-zero-euler.md)处理。本文从 $J$ 已代数于 $z$ 出发。建立 $J$ 的代数性以及剪切与应变不同相对极阶的情形见[一般曲率纤维的降维](../SPATIAL_DIMENSION_ONE.md)。
