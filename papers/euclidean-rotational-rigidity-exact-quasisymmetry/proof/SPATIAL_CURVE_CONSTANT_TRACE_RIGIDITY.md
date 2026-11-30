# 非圆闭磁轴的一维相位必有有限剪切迹极点

设固定实剖面的完整相位域在非恒定 $z=1/(4\kappa^2)$ 上有限，记 $A_\Phi=\Phi_{\xi\xi}(0)\ge0$。若有真实非圆闭轴，则
$$
         T_0=(w^2+z^2+A_\Phi)/(2z)
$$
必为非常数，且至少在一个有限 $z$ 纤维有极点。特别，若剪切 $w$ 在所有有限 $z$ 处都无极点，则其在 $\mathbb C(z)$ 上的次数至少为四，且至少有一个 $z=0$ 的剪切分支满足 $w-w_0$ 的正阶小于一。若剪切次数恰为四，其曲线的几何亏格至多一。最后三项直接使用[剪切投影的判据](SPATIAL_CURVE_CONSTANT_TRACE.md)。有限迹极点的一维相位见[完整有理曲线归约](SPATIAL_CURVE_RATIONAL_REMAINDER.md)。

## 还原为恒速的横向度量

前述[常迹分类](SPATIAL_CURVE_CONSTANT_TRACE.md)已排除 $A_\Phi=0$。考虑 $A_\Phi>0$。若 $T_0=E$ 为常数，则 $E>\sqrt{A_\Phi}$，且存在常数 $f\ne1$ 使
$$
 w^2=2Ez-z^2-A_\Phi,\qquad Xz=2(1-f)zw,\qquad Xw=2(1-f)z(E-z).
$$
在归一化物理坐标上，磁通 Hessian 为 $\operatorname{diag}(A_\Phi,1)$，横向 Gram 矩阵为
$$
 G_{\rm phys}=\begin{pmatrix}z+w^2/z&w/z\\w/z&1/z\end{pmatrix}.
$$
用行列式一的对角基变换 $D=\operatorname{diag}(A_\Phi^{-1/4},A_\Phi^{1/4})$ 将 Hessian 变成标量矩阵。新 Gram 矩阵 $G=D^\mathsf{T}G_{\rm phys}D$ 的迹为 $2H=2E/\sqrt{A_\Phi}>2$。置 $J_2=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$，则 $XG=\omega(J_2G-GJ_2)$，其中 $\omega=-(1-f)\sqrt{A_\Phi}$ 在这组单位下为常数。这可由 $G_{22}=\sqrt{A_\Phi}/z,G_{12}=w/z$ 直接微分核实。

非退化磁通的面积作用坐标在轴上与上述归一基只差常数旋转及单位伸缩；两者把同一非退化 Hessian 化为标量矩阵，在轴上的横向面积也均为常数。非线性换标在轴上只使用其微分。选[原横向递推的单位](CHARACTERISTIC_AXIS.md)使 $T'\cdot(U_1,U_2)=(1,0)$、$\det G=1$，角向速度在轴上的线性部记为 $\nu J_2,\ \nu\ne0$。恒速旋转方程在这些单位仍成立，以下用 $\omega$ 表示同一弧长单位下的转速。写
$$
 G=\begin{pmatrix}2H-x&y\\y&x\end{pmatrix},\quad
 y^2=2Hx-x^2-1,\quad x'=2\omega y,\quad y'=2\omega(H-x).
$$
因 $H>1$ 且 $x$ 非恒定，任一在该弧恒零的 Laurent 多项式 $P(x)+yQ(x)$ 各系数均零。

令 $\Gamma$ 表示横向标架连接，$C$ 表示轴上圆盘旋度。由 $G'=\Gamma^\mathsf{T}G+G\Gamma$ 和原旋度约束
$$
 G(\Gamma+\nu J_2)-(\Gamma+\nu J_2)^\mathsf{T}G=CJ_2
$$
得到
$$
 \Gamma=-\omega J_2+\big[C/2+H(\omega-\nu)\big]G^{-1}J_2 .
$$
这唯一确定弧长微分和每一阶原始横向余量。以下均使用同一[欧氏体积、纵向方程与旋度的原始递推](../reproduction/proofs/characteristic_certificate.py)。

## 四阶的两种转速

记 $\beta=\omega/\nu$，用 $c_2=a u^2+buv+d v^2$ 表示二阶速度剖面。约化后第 $j$ 阶横向旋度余量记作 $R_j$，其中 $u,v$ 为原作用圆盘坐标。在 $R_2$ 中，$[uy]$ 与 $[ux]$ 分别为 $-3\nu b$ 与 $3\nu(a-d-2\beta)$。代入 $b=0,a=d+2\beta$，保留全部其余实剖面，原三、四阶系数给出恒等式
$$
 3[v^3xy]R_4-\nu^2(2\beta-1)
 \big(\beta[v^2x]R_3-[u^2x]R_3\big)
       =-4\nu^3(\beta-1)^2(2\beta-1).
$$
因此只有 $\beta=1$ 或 $1/2$。前者给 $G'+(\nu J_2)^\mathsf{T}G+G\nu J_2=0$，与[正定磁通的零应变刚性](CHARACTERISTIC_AXIS.md)矛盾。

## 五阶排除半速

取 $\beta=1/2$。以四元组 $(i,j,k,l)$ 表示系数 $[u^iv^jx^ky^l]$。二阶的 $(1,0,0,0),(1,0,-1,0)$ 唯一确定压强一阶剖面和 $d$。三阶用
$$
 (0,2,0,0),(0,2,0,1),(0,2,1,0),(2,0,-1,0),(2,0,1,0)
$$
确定三个三次速度系数、角速度的一阶剖面和旋度的二阶自由常数。四阶用
$$
 (0,3,0,0),(0,3,0,1),(0,3,1,0),(1,2,0,0),(1,2,1,0),(3,0,1,0)
$$
确定四次速度剖面的五项和纵向磁通的二阶系数。五阶用
$$
 (0,4,0,0),(0,4,0,1),(0,4,1,0),(1,3,0,1),(1,3,1,0),(2,2,1,0),(4,0,1,0)
$$
确定七个新自由剖面。每次是对当前剖面的线性方程；程序检查全部行列式和解的分母仅含非零常数及 $H,\nu$ 的幂。保留三阶的一个余式、四阶的两个余式，以及五阶的 $(2,2,0,0),(4,0,-2,0),(4,0,-1,0),(4,0,0,0)$，共得七个必要方程。

令 $K=H^2>1,\ t=C/(H\nu)\in\mathbb R,\ N=H\nu^2>0$。对七式仅去掉处处非零的单项式并去重因子，得到整系数多项式 $F_0,\ldots,F_6\in\mathbb Z[K,t,N]$。使用 $C=H\nu t$，因此变换也覆盖 $C=0$。先对 $N$ 计算 $\mathrm{Res}_N(F_0,F_i),\ 1\le i\le6$，取平方自由部并去掉 $K,K-1$ 的幂。六式的公共因子为
$$
                         K(t-1)^2+1 .
$$
它在物理域严格为正。从六式中约去它，再将后五式分别与第一式对 $t$ 取结式。所得一元式在 $\mathbb Q[K]$ 上的最大公因式，忽略非零常数，为
$$
              K^{72}(K-1)^{11}(16K+1)(64K+9).
$$
它在 $K>1$ 无零点。两次结式均用精确整数算术；即使专化使首系数消失，有限公共根仍会使相应的 Sylvester 行列式为零。半速情形亦被排除。结合 $T_0$ [在全部无穷纤维正则](SPATIAL_CURVE_INFINITY_SLOW_OFFSET.md)，得到文首结论。[由移动标架至两个整数消元的完整复算](../reproduction/proofs/spatial_curve_constant_trace_rigidity.py)
