# 共同核秩一分支的闭磁轴只能是圆

**定理。** 在本文所述的光滑欧氏仿星器平衡中，若轴上螺旋磁通的横向 Hessian 秩为一，且其核与纵向速度微分的核相同，则闭磁轴是几何圆，整个实心环体有普通旋转对称性。证明排除一条实际非圆轴所必需的复代数分支。横向二阶情形 $S=1$ 见[相位曲线的降维](SPATIAL_DIMENSION_ONE.md)。[共同核的定义与漂移](RANK_ONE_DRIFTS.md) · [从圆轴到全域旋转](CIRCULAR_UNIQUENESS.md#柱面比较排除二阶秩一磁通的剩余退化)

## 从实际非圆轴选取初值

若纵向二次剖面系数 $f=0$，等场强柱面比较与恒曲率情形已经排除非圆闭轴。取 $ef=h\ne0$，记 $z=\kappa^2/4,\ p=\kappa'/\kappa,\ t=\tau-m,\ d=p^2+t^2,\ H=d+z,\ W=hw$，其中 $X=d/d\ell$ 对实际弧长求导。令 $c=3c_{03}/(2f),\ a=12\lambda_*/h^2\ne0$。轴方程给出
$$
\begin{split}
 Xz&=2pz,\qquad XH=2zW,\qquad XW=eh+ht/(2z),\\
 J&=tXp-pXt-(2d+z)t,\qquad L=XJ+6zWt-3hp/2-cH,\\
 XL&=azW^2+4A_*z+2ehzt+h(H-m^2)/4+3\lambda_* /(4z).
\end{split}                                                     \tag{1}
$$
混合旋度另给 $X\mathcal M+6h\Pi=0$。在 $zd\ne0$ 上，(1) 在六状态 $(z,p,t,W,J,L)$ 上定义正则有理向量场。实际非圆闭轴的复代数闭包是不可约曲面。沿轴求导保留其消失理想，故普通复点出发的局部流留在曲面上，并满足同一混合旋度。[零剪切系数的柱面比较](ELLIPTIC_AXIS.md) · [实际相曲面的维数](COMMON_KERNEL_PHASE.md)

前一步的首一投影迫使该曲面具有增长的曲率根，及其上方延至 $t=0$ 的普通相分支。在这条切片取 $p=r\to+\infty$，其余状态可以是复数。固定分歧支后，初值均为收敛 Puiseux 芽，有
$$
 z_0\sim C_1r,\qquad W_0\sim C_2r^{2+b},\qquad
 k=qar/z_0\longrightarrow k_0\ne0,\qquad b>0,\quad q=\pm i .
$$
其中 $C_1C_2\ne0$。以 $z_0,W_0,r$ 为沿单段轨道恒定的单位，置
$$
 \epsilon=\frac{r^3}{z_0W_0},\quad \delta=\frac{z_0}{r^2},\quad s=1/r,\quad g=1/z_0,
 \quad z=z_0Z,\quad W=W_0B,\quad p=rP,\quad t=-qrV,
$$
$$
 J=-qz_0W_0 j,\qquad L=-q(z_0W_0)^2 n/r^2,\qquad D=d/r^2=P^2-V^2.
$$
初值为 $P=Z=B=1,\ V=0,\ j=1+\xi,\ n=\nu\to0$。由第一条混合 Taylor 行的隐函数定理，$\xi=O(|\nu|+|\epsilon|)$。这里用到 $k$ 有界，且在两个驱动量 $\epsilon,k\epsilon$ 同时置零时精确有 $\xi=\nu/2$，对其余小参数一致。[增长根及其零挠率偏移切片](COMMON_KERNEL_ANGULAR_INFINITY.md#零挠率偏移切片固定增长指数和三个斜率)

## 延拓到随初值增长的角区间

令 $\ell_\nu$ 为 $\nu$ 关于 $1/r$ 的消失阶，恒零时取 $+\infty$。置 $\eta=\min(\ell_\nu,b/2)>0,\ \alpha=r^{-\eta}$。有
$$
 E_\alpha=\epsilon/\alpha^2\to E,\qquad \nu/\alpha\to N,\qquad (E,N)\ne(0,0).
$$
取实自变量 $x=\alpha D$，初值在 $x=\alpha$。写 $U=P+V,\ C=B-\epsilon\delta P$，并以
$$
 P=(U+x/(\alpha U))/2,\quad V=(U-x/(\alpha U))/2,\quad
 K=Z(j+2\epsilon D V),\quad n_1=n/\alpha
$$
为坐标。点号代表 $(\epsilon/r)X$。式 (1) 给
$$
\begin{split}
 \dot D&=2ZC,\quad V\dot P-P\dot V=j+\epsilon(2D+\delta Z)V,\quad \dot Z=2\epsilon PZ,\\
 \dot B&=\epsilon^2[eh\delta s^2-qh s^3 V/(2Z)],\\
 \dot j&=n-6\epsilon ZBV+R_j,\qquad
 R_j=q\epsilon^2[3hs^3P/2+cs^2(D+\delta Z)],\\
 \dot n&=k\epsilon ZB^2+q\epsilon^3[4A_*\delta Zs^3-2qeh\delta ZVs^2
            +h(D+\delta Z)s^3/4-hm^2s^5/4+3\lambda_*g s^5/(4Z)] .
\end{split}                                                     \tag{2}
$$
由 $D\dot V=VZC-P[j+\epsilon(2D+\delta Z)V]$ 得到精确消去
$\dot K=Z(n-8\epsilon^2\delta ZPV+R_j)$。于是撇号表示对 $x$ 求导时有
$$
\begin{split}
 2xU'/U&=1-(K/Z+\epsilon\delta ZV)/(ZC),&
 Z'&=E_\alpha(\alpha U+x/U)/(2C),\\
 K'&=(n-8\epsilon^2\delta ZPV+R_j)/(2\alpha C),&
 n_1'&=\dot n/(2\alpha^2 Z C),\qquad B'=\dot B/(2\alpha Z C).
\end{split}                                                     \tag{3}
$$

存在与初值 $r$ 无关的 $x_1>0$，使这些轨道都延至 $[\alpha,x_1]$。先在 $|U-1|,|Z-1|,|B-1|,|K-1|<1/3,\ |n_1-N|<1$ 中估计。对 $x\le1$，$\alpha P,\alpha V,\alpha D$ 一致有界，$\epsilon=O(\alpha^2)$，故 $C$ 离零。式 (2)–(3) 给 $Z',B',K',n_1'$ 一致有界，且 $B'=o(1)$。初值 $K=1+O(\alpha)$ 给 $K,Z,B=1+O(x+\alpha)$。代回第一式，其右侧为 $O(x+\alpha)$，由 $x\ge\alpha$ 得 $U'$ 也一致有界。缩小 $x_1$ 使所有变量均保持在上述开集内。常微分方程的局部延拓于是覆盖整段，$D,Z,C$ 始终非零。

将各函数向左常值补至 $0$，取一致收敛的子列。在任意 $0<x\le x_1$ 的紧子区间对 (3) 取极限，有
$$
 B=1,\qquad n_1=N+k_0Ex/2,\qquad K=1+Nx/2+k_0 E x^2/8,\qquad
 Z'=\frac{Ex}{2U},\quad 2xU'/U=1-K/Z^2.                         \tag{4}
$$
这里 $Z(0)=U(0)=1$，初值由一致有界的导数保留。

## 极限曲线的代数性

为保留二维相曲面的代数约束，用实际剪切 $W$ 恢复每段轨道的初始尺度。零挠率偏移切片上的 $W_0(r)\sim C_2r^{2+b}$ 是非常数代数函数。于其无穷远 Puiseux 支上取代数反函数 $\widetilde r=r(W)$，同时添入 $z_0(\widetilde r)$ 和 $\widetilde\alpha=\widetilde r^{-\eta}$。这些有限代数扩张保持曲面的超越次数为二。由 $W/W_0(r)=B\to1$ 在整段上一致，取与初值相接的反函数支后，$\widetilde r/r,\ z_0(\widetilde r)/z_0(r),\ \widetilde\alpha/\alpha$ 均一致趋于 1。这也可由收敛分数幂展开的非零首项直接得到。[Wall，收敛 Puiseux 展开](https://www.cambridge.org/core/books/abs/singular-points-of-plane-curves/puiseux-theorem/430DD12CCBE2AE3C9729C7783E3BDDC3)

因此下列每一组三个量都满足一个非零常系数多项式关系
$$
 \left(\frac1{\widetilde r},\frac{\widetilde\alpha d}{\widetilde r^2},
                         \frac{p+qt}{\widetilde r}\right),\qquad
 \left(\frac1{\widetilde r},\frac{\widetilde\alpha d}{\widetilde r^2},
                         \frac{z}{z_0(\widetilde r)}\right).
$$
若有限覆盖有多个分量，可取所有相应关系之积。除去每个关系中第一变量的公共幂次，再令该变量趋零，所得二元多项式非零。它们分别在区间上的 $(x,U)$ 与 $(x,Z)$ 恒为零。由于 $x$ 遍历一个区间，每个关系均依赖第二变量。故式 (4) 的极限解析芽 $U,Z$ 均代数于 $x$。此论证只使用整张相曲面的维数。

若 $E=0$，则 $N\ne0,\ Z=1,\ U'/U=-N/4$。任一非零代数函数在 $x=\infty$ 上方的对数导数均为 $O(1/x)$，由 Puiseux 首项即得矛盾。

## 物理旋度的守恒量

取 $E\ne0$。从 $\mathcal M$ 扣去 $\rho_3W^3+\rho_2 W^2$，其中 $\rho_3=-24\lambda_*/h^3,\ \rho_2=-9ec_{03}/h^2$，余量为 $\mathcal M_*$。写
$$
 \widehat M=z_0^2\epsilon^3\mathcal M_*/r^5,\quad
 \widehat Q=z_0^2\epsilon^4[6h\Pi+(3\rho_3W^2+2\rho_2W)XW]/r^6,\qquad
 Y=xZ'=Ex^2/(2U),\quad j_*=K/Z+2Y .
$$
对每个正 $x$ 紧子区间，由原始两个物理槽得到一致极限
$$
 \frac{\widehat M}{\alpha^2}\longrightarrow
 \mathcal P=\frac{-2xK'(j_*+Y)+(Z+Y)j_*^2-8ZYj_*-Z^3-YZ^2+4ZY^2}{Z^2 x^2},
 \qquad
 \frac{\widehat Q}{\alpha^3}\longrightarrow-\frac{3k_0E^2 x}{2UZ}.       \tag{5}
$$
具体地，在前一步的物理展开中，对每一层代入
$$
 D=x/\alpha,\quad T=-qV,\quad J/r^3=-qj/\epsilon,\quad
 L/r^4=-q\alpha n_1/\epsilon^2,\quad zW/r^3=ZB/\epsilon.
$$
分别乘 $\epsilon^3/(Z^2\alpha^2)$ 与 $6h\epsilon^4/(Z^2\alpha^3)$ 并约分。所有层的分母均不含 $\alpha,E_\alpha$，其余分母中的 $x,U,Z$ 在所取区间离零。含 $1/r,1/z,z/r^2$ 的层因此均消失。零层的原函数取 $j\to j_*,\ n_1\to2K',\ B\to1$ 即给第一式。零层的 $6h\Pi$ 消失，恢复的剪切三次项有唯一存留项 $3k\epsilon^2 VB^2/Z$，给第二式。此计算覆盖 $q$ 的两个符号和所有剖面系数。[由完整物理槽逐项约分的脚本](../reproduction/proofs/common_kernel_intermediate.py)

精确方程 $\dot{\widehat M}+\widehat Q=0,\ \dot x=2\alpha Z C$ 可在任意两个正 $x$ 值间积分。由 (5) 取极限可得
$$
       \mathcal P'=\frac{3 k_0 E^2 x}{4 U Z^2}
              =\frac{3k_0E}{2}\frac{Z'}{Z^2},\qquad
       \mathcal P+\frac{3k_0E}{2Z}=\text{常数}.                        \tag{6}
$$

在代数函数域上，(4) 还给 $K=Z^2(2xZ''/Z'-1)$。选取任意 $x=\infty$ 上方的点。若 $Z$ 有界，由非常数 $Z$ 的 Puiseux 展开，$xZ''/Z'$ 有界，违背 $K$ 的非零二次首项。若 $Z\sim C_*x^\rho,\ \rho>0$，括号趋于 $2\rho-3$，故只有 $\rho=1,\ k_0E=-8C_*^2$，或 $\rho=3/2$。

令 $y=Y/Z,\ F=K/Z^2,\ G=xK'/Z^2$。则
$$
 \mathcal P=\frac Z{x^2}\{-2G(F+3y)+(1+y)(F+2y)^2-8y(F+2y)-1-y+4y^2\}.
$$
当 $\rho=1$ 时，$(y,F,G)\to(1,-1,-2)$，花括号趋于 $4$，式 (6) 的左侧等价于 $-8C_*/x$。当 $\rho=3/2$ 时，$(y,F,G)\to(3/2,0,0)$，花括号趋于 $-7$，式 (6) 的左侧等价于 $-7C_*x^{-1/2}$。二者都趋零且有非零首项，违反常值性。

## 在初始端直接复算

同一矛盾还可在 $x=0$ 的四个系数内验证。将自变量换成 $\sqrt E\,x$ 并仍记为 $x$，令 $n_0=N/\sqrt E,\ k=k_0$。式 (4) 变为 $K=1+n_0x/2+kx^2/8,\ Z'=x/(2U)$，式 (6) 除以 $E$ 得到相同形式的 $E=1$ 恒等式。写 $v=1/U$，有 $2xv'=v(K/Z^2-1)$。两芽在原点的 Puiseux 展开只有整数幂。若有最小非整数幂，由 $Z'=xv/2$ 知该次 $Z$ 系数为零，再由 $K/Z^2-1$ 的常数项为零知该次 $v$ 系数亦为零。

以 $Z(0)=v(0)=1$ 逐次代入。式 (6) 左侧的一至四次系数乘以非零数后，得到四个必须为零的多项式
$$
\begin{split}
 &n_0(3k+32),\qquad 3k^2+73k+17n_0^2-12,\qquad
 n_0(39k+3n_0^2-740),\\
 &639k^2+306k n_0^2+34470k+69n_0^4+26950n_0^2+3240 .
\end{split}
$$
若 $n_0\ne0$，第一式给 $k=-32/3$，第二、三式却分别给 $n_0^2=1348/51,\ 1156/3$。若 $n_0=0$，第二、四式的两个一元多项式互素。四式在 $\mathbb Q[n_0,k]$ 中的 Gröbner 基为 $\{1\}$。这独立检查了从无穷远得到的排除，且容许任意复斜率。[有理数上的 Taylor 递推及消元](../reproduction/proofs/common_kernel_intermediate.py)

故每一条实际非圆候选所必需的正增长分支都不可能存在。结合 $f=0$ 的结果，整个共同核秩一情形的闭轴均为圆。轴上的二阶磁通非零，圆轴延拓定理给出全环体普通旋转。[非共核情形的相位曲线](SPATIAL_DIMENSION_ONE.md)使用另一组横向方程。
