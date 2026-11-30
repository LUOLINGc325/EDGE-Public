# 二维相位有限特征极点的上侧极阶区间

设完整相位域在代数独立的 $z,w$ 上有限。在一般曲率的相对曲线上考虑有限剪切极点 $w_0=\sigma z+c$，其中 $\sigma^2=-1,\ L/M\to\sigma$。若 $J=L^2+M^2$ 有极点，以 $M$ 的极阶为一，记 $J$ 的极阶为 $s$。对任何固定物理剖面，$2/3<s<2$ 不可能。[临界指数的独立证明](FINITE_CRITICAL_MIXED.md)

## 两个共振系数

置 $j=1/z,\ e=z/M,\ N=z^2(L-\sigma M)/M,\ H=1/[M(L-\sigma M)],\ W=w-\sigma z$，则 $NH=e^2$。用 $\delta=X/(\sigma M),\ k=\delta\log M,\ u=\delta\log(L-\sigma M),\ v=\delta k$。沿 $j=0$ 的初值写 $e_0,H_0,N_0$。记 $u-2+2e(j)$ 的一、二次 $j$ 系数为 $D,B$，$\omega=\min(s,1-s/2)$。从原旋度行依次消去 $\delta u,\delta^2u,\delta v$，得到两个有理右端及终端多项式 $C$。分母在中心是单位，每个单项 $j^p e^aN^bH^c$ 满足 $2p\le 3a+4b+2c$。当 $e=N=H=0$，原物理行及其前两次流导数的中心理想零维，唯一常轨为 $(k,u,v)=(-2,2,0)$。[完整物理行与支持](../../reproduction/proofs/spatial_finite_characteristic/finite_corner_system.py)

取 $k,u,v$ 的一次 $j$ 系数的赋值与二次系数赋值之半的最小值 $\eta$。若 $\eta<\omega$，置 $y=j e_0^\eta$。这三个角变量、$W,e/e_0,H/H_0,N/N_0$ 在 $y$ 的前两阶系数皆有界，后三个相对量由对数运动学确定，$\delta W=j[-\sigma e(A+W^2)+2N]$。中心线性化特征值为 $2,4,4$，中心 $\delta y/y=2$，所以自 $n=3$ 起三个角变量的阶 $n$ 矩阵可逆，而其余四个变量的主元为 $2n$。由归纳，所有系数有界。取留数时，上述单项界及 $1>3\eta/2,\ 2-s>2\eta,\ s>\eta$ 使显含小几何量的项消失，得到中心零维理想上的形式轨道。归一化至少留有一个非零的正阶系数，与常轨矛盾。故 $D=O(e_0^\omega), B=O(e_0^{2\omega})$。在 $\eta=\omega$ 同一递推保证特殊纤维可取。

给 $j,e,N,H$ 权 $(-1,3/2,2,1)$，置 $q=j^2N,\ G=jH$，有 $j^3e^2=qG$。等权面满足 $\delta q=q(u-k),\ \delta G=G(2-2\sigma q-k-u)$。在 $s>2/3$ 取 $y=j\sqrt{N_0}$，第四至八阶终端行给 $\lim(D/\sqrt{N_0})^2=4\sigma,\ \lim B/N_0=2\sigma$。此时 $q\sim y^2$ 非恒，留数轨进入不可约圆锥
$$
 \ell=q+\sigma,\qquad (o+2)^2=2(1+\ell^2),\qquad k=-\sigma\ell o,\quad u=-o.
$$
因此每条真实候选都给出圆锥函数域 $\mathbb C(\ell,o)$ 到留数域的单射。一个有理式在圆锥上一点取非零值即可保证它在每一条上述留数轨上都是非零元素。[消元和中心根](../../reproduction/proofs/spatial_finite_characteristic/finite_exceptional_roots.py)

## 圆锥的法向方程

取 $t=z,\lambda=1/M,\rho=\lambda^2/t$。相对 $e_0$ 的赋值依次为 $1-s/2,s/2,3s/2-1$，在本区间均为正。把每个单项改写为 $t^{a+2b+c-p}\lambda^a q^{b-c}\rho^c$。可能的 $t$ 负幂由 $\lambda^2/t=\rho$ 消去后，单项界保证 $\lambda$ 的余幂非负。故物理行在圆锥一般点附近正则。运动学给
$$
 a=2-2\sigma q-2t\lambda+2\sigma\lambda W,\qquad
 \delta t=-ta,\quad\delta\lambda=-k\lambda,\quad\delta\rho=\rho(a-2k),
 \quad\delta W=-\sigma\lambda(A+W^2)+2tq.
$$
以 $q$ 为局部时间，取 $C$ 及前五个 $q$ 导数。在 $(\ell,o)=(7,8)$，前三行对 $k,u,v$ 的雅可比满秩，故可在圆锥函数域上的形式邻域消去三个形状变量，得到三余行 $R_3,R_4,R_5$。适当乘单位后，其一次项均为 $\lambda W$，二次项仅有 $t\lambda,\lambda^2,\lambda\rho$。消去公共 $\lambda W$ 后，$t\lambda$ 和 $A\lambda^2$ 两列系数向量在该点独立。[原行的二阶法向与行列式](../../reproduction/proofs/spatial_finite_characteristic/finite_normal_checks.py)

混合面有精确有理积分面。令 $r=-\sigma q,\ x=\sigma G/16$，以 $\beta$ 参数化
$$
 T=r(r+2),\quad B=\beta^2+2T,\quad x=(r+2)B/(B-2\beta),\quad
 u=2+x+\beta(r+2-x)/(r+2),\quad k=-(1+r)(u-x),\quad v=\delta k.
$$
代回两个形状微分方程和 $C$ 后余量恒零。它与既有边界圆分别给 $R_i(0,0,\rho,W)=R_i(t,0,0,W)=0$。于 $t\rho=\lambda^2$ 可写 $R_i=\lambda G_i$。在 $W=t=0$，混合面一阶法向设 $Z+\lambda f$，其中 $Z=(k,u,v)$。对自由剖面 $m,k_1$ 的两组源，用前三个终端条件解得 $f\in\mathbb C(r,\beta)^3$。两组解分别代回三个输运方程，余量恒零，因此 $G_i(0,0,\rho,0)=0$。这两个断言是整张面的有理恒等式。[主面积分](../../reproduction/proofs/spatial_finite_characteristic/finite_mixed_integral.py)与[一阶物理输运](../../reproduction/proofs/spatial_finite_characteristic/finite_mixed_variation.py)

$G_3$ 对 $W$ 的导数为单位，隐函数定理给 $W=W(t,\lambda,\rho)$。另外两个余行属于理想 $(t,\lambda)$。在 $\rho=0$ 的原点，它们对 $t,\lambda$ 的两列是前述独立向量，其中第二列乘 $A$。若 $A\ne0$，隐函数定理迫使 $t=\lambda=0$，矛盾。

## 秩一磁通

若 $A=0$，实磁通在 Hessian 核方向 $v=0$ 取局部极小；原始展开给 $h_{30}=0,h_{40}\ge0$。在混合面取 $W=0,\ Z_{\mathrm{actual}}=Z+\lambda f+\lambda^2g$。对 $m^2,mk_1,k_1^2$ 各源用三条法向约束解出 $g$。三组解的三个输运余量均恒零。有理场的两个形状右端均不含 $h_{40}$，原终端 $C$ 中 $h_{40}$ 仅以 $\lambda^2\rho^2$ 出现。[二阶输运](../../reproduction/proofs/spatial_finite_characteristic/finite_mixed_second.py)与[原终端对四次磁通的依赖](../../reproduction/proofs/spatial_finite_characteristic/finite_h40source.py)

消去 $W$ 后，剩余两个方程在物理二次面上组成向量等式
$$
 t\,B_1(\rho)+\lambda h_{40}\rho^2 B_2(\rho)+O\!\left((t,\lambda)^2\right)=0 .
$$
$B_1,B_2$ 在 $\rho=0$ 正则。第一列已由全剖面二阶行确定，第二列只来自原终端的四次源。取 $(\ell,o)=(7,8)$ 及测试弧 $(\rho,\lambda,t)=(\epsilon,\epsilon^3,\epsilon^5)$。分别取 $W=0,\epsilon^5$ 和 $h_{40}=0,1$，前三行逐阶以单位主元消去 $k,u,v$，三余行在 $\epsilon^8$ 以下恒零。在 $\epsilon^8$ 阶，$\lambda W,t\lambda,h_{40}\lambda^2\rho^2$ 三列模 1009 为
$$
 \begin{pmatrix}712&909&981\\642&9&209\\149&34&218\end{pmatrix},\qquad
 \det\equiv62\pmod {1009}.
$$
计算中每个分母在所选 $\sigma^2=-1$ 模根处都是单位，故特征零满秩。复共轭给出另一符号。消去 $W$ 后 $B_1(0),B_2(0)$ 独立，推出 $t=O((t,\lambda)^2)$，而 $\lambda^2=t\rho=o(t)$，矛盾。[三列的逐阶原方程](../../reproduction/proofs/spatial_finite_characteristic/finite_h40_terminal.py)

用配置好项目几何库的 Python 运行在对应复现目录运行 $\texttt{verify.py upper}$，它在临时目录重建全部计算。
