# 平方应变代数于曲率时的同阶角极点

设固定实剖面的普通相面在 `C(z,w)` 上有限，且剪切与曲率坐标独立。平方应变
$J=L^2+M^2\ne0$ 已经代数于 $z$。在一般曲率纤维的一处相对极点上，假设 $w,L,M$ 极阶相等，且 $L/M\to\sigma,\ \sigma^2=-1$。以下排除该极点。下文注明各分支使用实轨上 $J>0$ 的位置。

## 原行与两次取留数

物理导子写成 $X_{s}=d/ds$。在一般曲率纤维取第一次留数，记
$$
 t=\operatorname{res}{w\over\sigma M},\quad
 \delta={X_s\over\sigma M},\quad k=\operatorname{res}\delta\log M,\quad
 v=\delta k,\quad h=\delta\log J,\quad
 x=-{1\over8zJ},\quad Y=\Gamma z,
$$
其中 $P=-Ak_1+2Am+h_{12}$，$\Gamma=m^2+3\sigma h_{03}$。当 $t=1$ 在留数曲线上恒成立时，$p=w-L=o(w)$，由配套SPATIAL_CHARACTERISTIC_SHEAR_RESIDUES.md 的横截定理排除，含应变范数有限的情形。在其余情形，$X_s/w$ 保持赋值，因为 $X_sw/w^2\to1$ 且 $X_sz/(zw)$ 有界。因此取留数可交换本图的归一化导子与有界函数的微分，$\delta$ 是留数曲线上的非零导子。

从原三行取 $D,\delta D,F_*$ 消去形状高导，再取末行；代码沿用配套的 `finite_corner_system.eliminate` 的未专化有理分子与分母，中心两个速度分母均为单位。置
$$
 n=L-\sigma M,\quad q=n/M,\quad a=(w-\sigma z)/M,\quad
 g=(zMn)^{-1},\quad\lambda=1/M.
$$
此处 $q,\lambda,b_{\rm exc}=\Lambda a^3qg^2/\lambda$ 消失，因为 $g$ 是单位、$q=O(\lambda^2)$。保留 $g=-16\sigma x,\ a=\sigma t,\ u=h-k$ 的全部次数。在 118 个实际原行系数上逐项验证：代表剖面 $m=1,h_{12}=P$、其余参数为零的系数，乘 $\Gamma$ 的相应 $z$ 次幂，恰是任意原剖面的系数；等式在 $\sigma^2=-1$ 下成立。`unit_chart.py` 对原系数及两个复分量执行这一检查。所得 $\delta v,\delta h$ 与 80 项末行 $C=0$ 完全决定以下递推；运动学为
$$
 \delta k=v,\quad \delta t=t(t-k),\quad\delta\log z=2(t-1),\quad
 \delta\log x=2-2t-h .
$$
首物理速度给出精确恒等式
$$
 B={h+t/2\over xt}+4Y+2-P-1/t,\qquad \delta B=2tB.
$$
将 $\nu=(w-L)/w=(t-1)/t$，$\chi=2P-4$ 代入另一全局证明的
$y=(1-16z\,z\partial_zJ)\nu-4z(J-\Gamma)-\chi/2-1$，利用 $1-16z\,z\partial_zJ=1+h/[x(t-1)]$，逐项即得 $y=B$。在 $\Gamma\ne0,B\not\equiv0$ 时，[非零 Euler 第一积分的除子定理](../spatial_norm_bridge/NORM_EQUAL_EULER_DIVISOR.md)排除了全部非恒 $t$；本节末项计算针对其正交分支 $B=0$。

## 非恒比的零点

在留数曲线的光滑完备模型选取一个 $t=0$ 的位置。UNIT_TZERO.md 独立证明它必覆盖 $z=\infty$，不限定 $B,\Gamma$。此处作第二次赋值。置 $e=1/z,\ t\sim T e^r,\ x\sim X_0e^d$，其中 $T,X_0\ne0,r>0$ 有理。由运动学，
$$
 k\to-2r,\quad v\to0,\quad h\to2-2d.
$$
若 $B\not\equiv0$，$d\log B/d\log z=t/(t-1)\to0$，故 $B$ 在此为单位。混合坐标 $E=xtY$ 的导子为 $\delta E=E(t-k-h)$。全部原分子在替换 $Y=E/(xt)$ 后仍是多项式。`unit_chart.py` 对每个单项检查两个指数均非负。恒等式变为
$$
 h=x-4E-t/2+xt(P-2+B).
$$

若 $\Gamma=0$，或 $\Gamma\ne0,r>1$，则 $tY\to0$，因此 $x$ 有界。若 $x\to0$，则 $h\to0,d=1$，原 $\delta v$ 留数为 $-2k^2(k+2)$，故 $r=1$。若 $x$ 是单位，则 $h\to2,x\to2$，原 $\delta v$ 留数为 $-2k(k+1)(k+2)$，故 $r=1/2,1$。这排除了 $r>1$。在 $\Gamma=0$ 的剩余物理分支，$x\to0$ 与 $x\to2$ 均由紧留数曲线上的判别排除。若 $B\not\equiv0$，用[非零 Euler 第一积分的除子定理](../relative-poles/comparable-euler-divisor.md)。若 $B\equiv0$，用[零 $\Gamma$ 分支的基曲线与普通中心](../relative-poles/comparable-zero-euler-zero-gamma.md)。后一论证保留实剖面条件，直至排除末端的仿射范数情形。

余下 $\Gamma\ne0, r<1$ 时，$tY$ 有极。$h$ 有界强制 $d\ge1-r$。若严格大于，则 $E,x\to0$，故 $d=1,r=1$，矛盾。故 $d=1-r$，$h\to2r=-k,\ E\to-r/2=k/4$。$C$ 的留数精确是 $2(k-2)^2(k+1)(k+2)$，只许 $r=1/2$。取 $\delta s=s$、归一 $t_1=1$。变量 $(v,k,x,t,E)$ 在 $(0,-1,0,0,-1/4)$ 的一阶谱为 $1,1,1,-2,0$。归一化后仅 $x_1=a\ne0,E_1=c$ 为自由，允许 $P,B_0$ 任意，按 $\delta B=2tB$ 递推其余系数。至十阶原末行给特征零单位理想。`regular_obstructions.py half` 可重算。

上述及下文的级数参数存在于完成的 Puiseux 域：若 $\delta e/e=2+o(1)$，分别对 $d\log s=(\nu/\delta e)de$ 积分并指数化，取 $\nu=1$ 或 2。对 $e^{\nu/2}$ 的修正是一个 Puiseux 单位。$s$ 的常数倍归一化 $t_1=1$。若已知较低项只有整数阶，第一个非整数正阶 $\ell$ 的增量必须在 $\nu\ell I-J_0$ 及末行一次变分的共同核中。这里 $J_0$ 是冻结导数矩阵。有限个共振的所有核参数都保留。这一论证只需形式 Puiseux 展开。

## $B=0,\Gamma\ne0,r=1$ 的三个图

此时 $k\to-2,v\to0$，且 $tY\to T\Gamma\ne0$。

**一、$x\to0$。** 有 $d=1,h\to0,E\to0$。以 $\delta s=2s$，$(v,k,x,t,E)$ 在 $(0,-2,0,0,0)$ 的谱为 $4,2,2,2,2$，无正分数指数。递推每阶同时解五个速度方程与原末行。归一 $t_1=1$ 后的自由量正好是 $k_1=a, x_1=c, E_1=d_1$，其中 $cd_1\ne0$。二阶的速度共振被末行一次条件消去。至十一阶取 $B=0$，用 $P'=cP$ 替换剖面参数。全部单项中的 $c$ 仍为非负次。最先出现的归一化约束是对 $P'$ 的首一二次，以它除其余条件后关于 $P'$ 至多一次。七个非零约束的项数为 $40,112,168,240,330,440,572$。[局部理想计算](../relative-poles/comparable-local-ideal.md)在指定有理中心给出精确局部关系。这里对实际曲线的完整排除使用[零 Euler 第一积分的紧留数曲线](../relative-poles/comparable-zero-euler.md)。`regular_obstructions.py zero` 从实际速度重建七项约束。

**二、$x\to X\ne0,\infty$。** 冻结值为 $(v,h,k,x,t,E)=(0,2,-2,X,0,(X-2)/4)$。因为 $E=xtY$ 是单位，所以 $X\ne2$。六维速度矩阵在此的特征多项式为
$$
 \ell(\ell-2)^3(\ell+2)(\ell-X).
$$
对 $X\ne2$，一个 $X$ 特征向量为
$$
 (-2X(X+2)/(X-2),-2,-2(X+2)/(X-2),2,0,1).
$$
原末行梯度对此向量的值为 $2(X-8)(X-4)(X+2)/(X-2)$。潜在额外正分数指数只能是 $X/2$，此时 $X\notin\{0,2,-2\}$ 为单特征根；梯度只许 $X=4,8$，两者的指数 2、4 均已纳入整数递推。$X=-2$ 只使负特征值重合。$X=0$ 已在第一图单独排除。`indicial.py` 验算完整梯度与谱，无需除以 $X+2$、$X+5$ 或 $X-4$。

在 $h=x-4E-t/2+xt(P-2)$ 上取五个原速度与 $C=0$；已经验证 $\delta B=2tB$，故此消元保留切向约束。每阶令 $g_n$ 为将当前第 $n$ 阶变量临时置零所得的速度系数，$c_n$ 为同一操作的末行系数。实际线性系统是
$$
 (2nI-J_0)S_n=g_n,\qquad dC_0(S_n)=-c_n.
$$
在第一阶加 $t_1=1$，保留每一个未选主元变量。一般 $X$ 的三、五、六阶兼容方程记为 $R_3,R_5,R_6$，其 $(\deg_X,\deg_P)$ 为 $(5,3),(11,5),(15,6)$。四阶仅给三阶式的整倍数。特征零精确消元给
$$
 \gcd(\operatorname{Res}_P(R_3,R_5),\operatorname{Res}_P(R_3,R_6))
 \doteq X^{15}(X-4)^{10}(X-6)^3 .
$$
符号 $\doteq$ 忽略有理非零公因子。至第六阶所用主元的全部例外 $X$ 为 $0,4,6,8,10,12$。对非零例外把数值先代入全部原系数，再重新求秩与自由变量。$X=6,8,10,12$ 分别于 $5,4,5,5$ 阶得到单位理想。$X=4$ 允许一、二阶各有独立自由模 $a,b$；第一阶强迫 $24P=61$，第二阶 $75a=32$，第三阶 $1170000b=462911$，第五阶单位。全部专化的递推主元都是非零有理数，程序逐个断言不依赖 $P,a,b$。所有这些特殊值与一般消元合并，排除整个 $X\ne0,\infty$ 族。

**三、$x$ 有极。** 为避免与前述相对几何变量混淆，仅在本段记 $q=1/x\sim A_0t^b$，$b>0$。有 $h\to H=2+2b$。令 $U=v+k(k+2)$，将 $E$ 用 Euler 等式消去。两个速度关于 $x$ 一次。写
$$
 k_0=-2+(7-2P)t+(2P-4)t^2,\quad
 k=k_0+qn,\quad U=U_0(k,t)+qm .
$$
取 $U_0=-[\partial_x(\delta U)-U]$，等价于令 $\delta U$ 的 $x$ 系数为 $U-U_0$。相应地 $\delta h$ 中 $x$ 的系数为 $k-k_0$。因 $h,k,U$ 有界，$\delta$ 关于 $t$ 是 $(t-k)t\partial_t$，故 $\delta h,\delta U$ 有界、极限为零。由两个无 $x$ 常项得 $n_0=H(H-2)\ne0,m_0=0$。并有 $\delta q=q(h+2t-2)$。所有坐标换元的乘积法则、包括 $\delta U_0=U_{0,k}\delta k+U_{0,t}\delta t$，均以多项式执行。

将末行乘 $q$；其无 $q$ 部分始于
$$
 (24P-54)t+(20P^2-124P+405/2)t^2.
$$
一次 $q$ 系数在 $t=0$ 为 $6n-hm/2$。$q\delta n$ 的无 $q$ 部分始于 $(4P^2-20P+33/2)t^2$，一次 $q$ 系数在 $t=0$ 为 $m+(4-h)n$。若 $0<b<1$，$qC$ 首系数为 $6n_0$，矛盾。若 $1<b<2$，$\delta n\to0$ 强迫 $H=4$ 即 $b=1$。若 $b>2$，末行首先要求 $P=9/4$，其 $t^2$ 系数却为 $99/4$。故只余
$$
 b=1,\ A_0=(9-4P)/8\ne0;\qquad
 b=2,\ P=9/4,\ A_0=-11/64.
$$
置 $q=t^b A$，四个状态依次取 $(A,h,n,m)$。把 $q\delta n,qC$ 除以 $t^b$，保留 $q\delta m$。这五个方程的系数在 $t=0$ 全部正则（第二支先代 $P=9/4$），包括可能含有质量因子 $t^bA$ 的导数项。写为 $M(S,t)t\partial_tS=G(S,t)$，以末行为零质量行。$S_0$ 为上面的冻结点，因 $t\partial_tS_0=0$，指标矩阵正好是 $\ell M(S_0,0)-\partial_SG(S_0,0)$。其五个满阶子式的 gcd 分别为
$$
 (4P-9)(\ell+1)(\ell+2),\qquad(\ell+2)(\ell+3)
$$
至多差有理非零倍。在第一支还有一个子式恰为 $3(4P-9)(\ell+1)(\ell+2)$，故专化不产生额外共振。第二支已是有理常系数。两支无任何正指数核，对每个 Puiseux 分支的整数递推无需新增自由量。第一支的二、四阶强迫下列两个互素多项式同时为零：
$$
 -96P^3+240P^2+700P-1739,
\quad
 72864P^5-735312P^4+2859636P^3-5207776P^2+4134199P-860775.
$$
第二支第一阶便留下 $-85/16$。`infinity_jets.py` 由归一化原行独立重建两组指标和余式。

## 恒定方向与二维接口

$t\ne0,1$ 恒定时 $k=t,v=0$。实际 $\delta v$ 和 $C+h\delta v/2$ 均为 $h,x$ 的仿射函数；$x$ 系数关于 $Y$ 至多一次。当 $\Gamma\ne0$，取两式的 Cramer 解，分别代回 $\delta x=x(2-2t-h)$、$\delta h$。$Y$ 非恒，故每一 $Y$ 系数恒零。按 $x$ 分子和 $t(t-1)$ 饱和的有理理想为单位。若行列式关于 $Y$ 恒为零，线性相容性只许 $t=-2,P=47/16$，但 $\delta h$ 另给 $2x(16P-35)/9=0$。当 $\Gamma=0$，如 $x$ 非恒，则两仿射行相容必重合；各以一行非零 $h$ 主元解出 $h(x)$，代回同一速度给单位理想。这两个 $h$ 主元作为 $t$ 多项式互素。故 $x$ 恒定且真实分支要求 $x<0$。原行的零维消元给
$$
 5x^4-284x^3+4868x^2-30432x+52224=0,
$$
左边在 $x<0$ 严格为正。这里常数 $x=-1/(8zJ)$ 属于共同基底曲线，故确为物理实轨上的同一常数。`constant_direction.py` 和 `constant_quartic.py` 验算各个饱和和例外。

在一般曲率相对曲线上，若非零函数 $f=L+iM$ 有极或零，则其极或倒数的极导致两应变同阶且主比为 $\pm i$，因为 $f\bar f=J$ 为相对单位。此处 $\bar f=L-iM$ 表示代数上的另一个线性因子。已知两条不等阶定理排尽 $w$ 严格快于或慢于应变的地方，上文排掉同阶地方；其中非恒 $t,B\ne0,\Gamma\ne0$ 引用 Euler 除子定理。因此 $f$ 的除子为空，完备相对曲线上 $f$ 为常数，$L,M$ 都代数于 $z$。这一步并未假设任何应变关于 $z$ 单值；从相对常数到全相位降维仍使用正文的单独闭合接口。

## 精确复算

从复现材料的 `proofs` 目录运行 `python spatial_unit_comparable/verify.py` 可重建局部投影和原行。等阶的[非零 Euler 第一积分](../relative-poles/comparable-euler-divisor.md)与[零第一积分](../relative-poles/comparable-zero-euler.md)分别用紧留数曲线处理。
