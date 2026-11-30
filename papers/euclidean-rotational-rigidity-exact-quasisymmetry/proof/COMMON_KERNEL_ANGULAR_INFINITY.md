# 共同核非圆磁轴在固定剖面下有统一的曲率上界

**定理。** 固定允许的低阶横向剖面。存在常数 $C$，使共同核秩一分支的所有实际非圆闭磁轴均满足 $\max_\ell\kappa(\ell)\le C$，无须预先限制挠率。更强地，在这些轴的完整六状态代数闭包的实点上，$z=\kappa^2/4$ 都有界。以下证明给出三个必需的复斜率。随后对全部三个斜率的排除推出该分支的闭轴只能是圆。[前一步的曲率首一方程](COMMON_KERNEL_CURVATURE_PROJECTION.md) · [共同核闭轴刚性](COMMON_KERNEL_RIGIDITY.md)

复数域中每条候选都必须有大曲率分支。所有非相消的增长方向只剩下下列运动。记
$$
 p=\kappa'/\kappa,\quad t=\tau-m,\quad d=p^2+t^2,\quad R=\sqrt d,\quad
 u=(p+it)/R,\quad W=efw.
$$
在 $u$ 的任意复紧集 $K\subset\mathbb C^\times$ 上，当 $|R|,|z|\to\infty$ 时有有限首项表。每行含有 $q=\pm i,\ S=p+qt,\ 0<\gamma<2,\ b>\max(0,1-\gamma)$ 和非零常数 $C_1,C_2$，其完整相状态满足
$$
 z\sim C_1 S^\gamma,\qquad W\sim C_2 S^{3+b-\gamma},\qquad
 \frac{J}{zW}\longrightarrow-q,\qquad
 \frac{X(p+qt)}{zW/S}\longrightarrow0,\qquad
 \frac{X(p-qt)}{zW/S}\longrightarrow2.                         \tag{1}
$$
这里 $X=d/d\ell$，有理幂可在有限覆盖上定支。一致性是指每个普通状态都落在某一行的相对误差邻域内。取一般有限 $t$ 而 $z\to\infty$ 时，前一定理已强制 $|p|/\sqrt{|z|}\to\infty$，故 $u$ 趋于 $1$ 或 $-1$，(1) 给出 $pXt/(zW)\to q$。此时首项时间多项式只能是一次，先前留下的二次和三次都被排除。

在 $t=0$ 处再取两阶，所有正指数均被固定为 $\gamma=1$。更具体地，若 $a=12\lambda_*/h^2$，则 (1) 中的 $C_1=qa/k$，其中 $k$ 只能取 $-32/3$ 或 $3k^2+73k-12=0$ 的两个根。故关于曲率首一的构形方程，其普通最高总次项是 $z$ 及至多六种线性因子 $z-(qa/k)(p+qt)$ 的乘积，允许重数。

## 在非相消方向选取极点

构形曲面在 $(p,t)$ 上由首一方程 $F(z,p,t)=z^m+\sum_{j<m}f_j(p,t)z^j$ 有限覆盖，且 $\deg f_j<2(m-j)$。$p,t$ 代数独立。先把 $u$ 作为超越元，令 $R\to\infty$，在 $\overline{\mathbb C(u)}$ 上作有限分歧展开。每个有增长的 $z$ 根都有 $z\sim R^\gamma Z_*(u)$，$0<\gamma<2$。至少有一个这样的根，否则首一多项式的所有系数均有界，使 $f_j$ 全是常数。以下按 $\gamma$ 从大到小证明每个非零 $Z_*$ 都是 $C u^{\pm\gamma}$。这同时控制特殊而有限的角方向。

在最大的 $\gamma$ 处，将 $z=R^\gamma Z_*$ 代入首一方程取最高层，得到系数为 $u$ 的 Laurent 多项式、关于 $Z_*$ 首一的方程。其所有非零根在 $0<|u|<\infty$ 的有限点上均无极点。归纳时，在下一条 Newton 边上，最高非零 $Z_*$ 次的系数是前面全部更快根首项之积，差一个常数符号。这可直接把原首一式分解为线性因子并逐项取首项看出。前面的根若都是上述单项式，该系数就在 $\mathbb C[u,u^{-1}]$ 中可逆。除以它后，对当前非零根仍有相同的无极点性质。[Wall，Puiseux 展开与 Newton 边](https://www.cambridge.org/core/books/abs/singular-points-of-plane-curves/puiseux-theorem/430DD12CCBE2AE3C9729C7783E3BDDC3)

取当前根上方的任一完整相分支。可改用 $r=z^{1/\gamma}$ 展开，$r$ 与 $R$ 同阶，$Xr/r=2p/\gamma$。在以下极阶比较中 $r$ 的增长阶为 1。$P=\overline{p/r},T=\overline{t/r},D=P^2+T^2$ 均非零，角 $u$ 在剩余曲线上非常数。若 $Xu/u=O(r)$，则 $X$ 至多提高一阶。否则写 $Xu/u$ 的增长阶为 $1+b,\ b>0$，$X$ 至多提高 $1+b$ 阶。这两点在坐标 $(r,u)$ 中逐项求导即得。各次换用与 $r$ 同阶的参数时，都写出其归一导数以确定诱导在剩余曲线上的导子。

## 实际混合旋度在当前尺度的首项

用任一同阶的正则尺度 $r$，把以下量暂时看作完整变量而非剩余值。写 $P=p/r,\ T=t/r,\ D=P^2+T^2,\ Z_0=z/r^2,\ Q=zW/r^3,\ j=J/r^3,\ n=L/r^4$。混合原函数扣去纯剪切三次和二次项后记为 $\mathcal M_*$。在 $D\ne0$ 处，$\Phi=z^2\mathcal M_*/r^5$ 于 $Z_0=1/r=1/z=0$ 的系数为
$$
 M_0=\frac{D(j-DT)n-(Q+PD)j^2-8QD Tj-Q^3-PD Q^2
              -D^2(6D+4T^2)Q+2PD^4}{D^2}.                    \tag{2}
$$
其余各项至少含一个 $Z_0,1/r,1/z$，对 $(j,n,Q)$ 的权 $(1,2,1)$ 至多二。把纯剪切项的导数及源项乘 $z^2/r^6$，其可能的主要贡献为
$$
                 \beta Q^2-3a(r/z)TQ^2,\qquad
 a=12\lambda_*/h^2,\quad h=ef,\quad \beta=9(1-8e\lambda_*/h^2)>9 .
$$
余项含有上述小参数且快速权至多一。这里 $\Phi$ 归一化含 $z^2$。实际取导时对 $\mathcal M_*$ 本身取导。下列计算均在初取的普通剩余点 $P,T,D\ne0$ 使用，然后以有理恒等式延拓。[从两条原始物理槽到全部权界的逐项核验](../reproduction/proofs/common_kernel_angular_infinity.py)

## 角速度不超过曲率变化率尺度

在 $Xu/u=O(r)$ 时，由 $XH=2zW,\ H=p^2+t^2+z$ 得 $W=O(r^{3-\gamma})$。由 $J=tXp-pXt-(2d+z)t,\ L=XJ+6zWt-3hp/2-cH$，有 $J=O(r^3),L=O(r^4)$。第三漂移
$$
 XL=a zW^2+4A_*z+2ehzt+h(H-m^2)/4+3\lambda_* /(4z)
$$
给 $zW^2=O(r^5)$。

若 $Q\to0$，改取 $r=\sqrt H$，并记 $Z=\overline{z/r^\gamma}$。$Y=X/r$ 满足 $Yr/r\to0$。在剩余曲线上，$P^2+T^2=1,\ YZ=2PZ\ne0$。设 $A=a\overline{W/r^{(5-\gamma)/2}}^2$。若该首项非零，剪切式 $XW=eh+ht/(2z)$ 使它为常数。低阶漂移和 (2) 给出
$$
 YP=T(j+2T),\quad YT=-P(j+2T),\quad Yj=n,\quad Yn=AZ,\qquad
 Y\!\left(\frac{(j-T)n-Pj^2+2P}{Z^2}\right)=3AT/Z .
$$
这恰是已逐项排除过的剩余曲线方程，那里独立变量写为 $z$，这里是非常数 $Z$。在 $Z=\infty$ 处 $A\ne0$ 会要求 $T$ 同 $Z^{1/3}$ 同阶，并使最后一式左、右两边首系数分别为 $-AT/(2Z),3AT/Z$。$A=0$ 时，用 $j/n$ 作时间可排除 $n\ne0$，常数 $j$ 只留下 $j^2=2,\ T=-j/2+C/Z$。角 $u$ 非常数，故 $C\ne0$。在 $T=-j/2,\ P^2=1/2$ 处 $u$ 有限非零，而此处 $Z$ 有极点。因 $\sqrt H/R\to1$，这违背当前 Newton 边的无极点性质。[该剩余系统的完整代数计算](COMMON_KERNEL_TORSION_BOUNDARY.md#同阶时的剩余曲线)

若 $Q$ 有非零剩余值，两个剪切上界要求 $\gamma\ge1$。改取 $r=W^{1/(3-\gamma)}$，则 $Yr/r\to0$。重新记 $P,T,D,Z=z/r^\gamma,j,n$ 的剩余值。令 $A=a$ 当 $\gamma=1$，$A=0$ 当 $\gamma>1$。有
$$
 YD=2Z,\quad YZ=2PZ,\quad j=TYP-PYT-2DT,\quad
 Yj=n-6ZT,\quad Yn=AZ.
$$
因此 $D$ 非常数，$Y=2Z\partial_D,\ P=Z_D$。令 $K=j+2DT$，直接求导给 $YK=n-2PK$，从而
$$
 n=AD/2+c_1,\qquad
 ZK=AD^2/8+c_1D/2+c_0=Z^2(2DZ_{DD}-Z_D)/T.                  \tag{3}
$$
此多项式非零，否则 $K=0$ 使 $P/T$ 为常数。取任一 $D=\infty$ 点，写 $Z\sim C D^\eta$。若 $\eta>3/2$，$T\sim\pm iZ_D$，(3) 右侧有次数 $2\eta>3$ 的非零首项。若 $\eta\le3/2$，$P/\sqrt D,T/\sqrt D$ 有界，$u$ 有限非零，所以 $Z/D^{\gamma/2}$ 无极点，给出 $\eta\le\gamma/2<1$。于是 $T\sim\pm\sqrt D$，(3) 的右侧是 $O(D^{3\eta-3/2})$。$\gamma=1$ 时这个次数至多零，同左边的非零二次项矛盾。

若 $\gamma>1$，(3) 的次数只能是零或一，分别强制 $\eta=1/2$ 或 $5/6$。由 (2) 取 $Q=Z$，$M=M_0/Z^2$ 满足 $YM=-\beta$。代入 $j=K-2DT$ 后，在 $D=\infty$ 具有最高阶的项为 $2PD(P^2-T^2)/Z^2+2T^2/Z$。由 $P=Z_D$，有
$$
              M\sim 2(1-\eta)D^{1-\eta}/C,\qquad
              YM\longrightarrow4(1-\eta)^2 .
$$
这与 $-\beta<0$ 矛盾。对两种 $\eta$ 及两个 $T$ 首项符号，完整代入 (2) 给出同一系数。[一阶积分和两个无穷远系数](../reproduction/proofs/common_kernel_angular_infinity.py)

## 快速角运动中半径近似恒定的情形

回到 $r=z^{1/\gamma}$。现有 $b>0,\ Y=X/r^{1+b}$，$Yr/r\to0$，$Yu\ne0$。记
$$
 B=\overline{zW/r^{3+b}},\qquad
 j=\overline{J/r^{3+b}},\qquad n=\overline{L/r^{4+2b}} .
$$
这些量因能量和扭转定义均有限。由第三漂移，$zW^2/r^{5+3b}$ 有界。若这个量或 $B$ 有非零剩余值，剪切方程都使相应的 $W$ 首系数成为常数。对剩余量有
$$
                YD=2B,\quad j=TYP-PYT,\quad Yj=n,\quad
                Yn=a\,\overline{zW^2/r^{5+3b}} .
$$

先设 $B=0$。此时 $D\ne0$ 恒定，$YP=Tj/D,\ YT=-Pj/D$，$Y\log u=-ij/D$。$j\ne0$，否则剩余角不动。若 $Yn$ 为非零常数，或 $n$ 为非零常数，可分别以 $n/(Yn)$ 或 $j/n$ 作时间 $\xi$，使 $Y\xi=1$。$j$ 是 $\xi$ 的一次或二次多项式，而任何非零代数函数的对数导数在 $\xi=\infty$ 均为 $O(1/\xi)$。故 $n=0,\ j=j_0\ne0$ 恒定。这是复圆锥上的转动，$\overline{(Xu/u)/r^{1+b}}=-ij_0/D$ 是非零常数。

这里必须检验下一层的物理旋度。记极阶为增长指数，它允许负值。若物理函数 $f$ 的极阶为 $m_f$，则保持 $r$ 固定有精确的微分恒等式
$$
   \partial_u f\,du=
   \frac{Xf-(2p/\gamma)r\partial_r f}{Xu/u}\,\frac{du}{u}.     \tag{4}
$$
在 $r^{-1}$ 的每个 Puiseux 系数上，左边是代数函数的全微分。特别地，若 $Xf$ 的首项是常数乘 $r^\nu$，$\nu>m_f+1$，则右边在 $u=0$ 上方有非零留数，矛盾。

首先 $Q=zW/r^3\to0$。若 $W$ 的极阶至少 $3-\gamma$，其首项系数是非零常数。对 $f=H/r^2\to D$ 用 (4)，有
$Xf=2zW/r^2-(4/\gamma)pf$，且 $r\partial_r f=o(1)$。若两项同阶，第二项中的 $P=\sqrt D(u+u^{-1})/2$ 乘 $du/u$ 没有留数。若不同阶，则第一项独占最高阶。两种情形中第一项均留下非零留数。

其次 $L=O(r^{4+b})$。否则设其极阶为 $\nu>4+b$。若 $XL$ 达到 $\nu+1+b$ 或更高，唯一可能的项是 $azW^2$，其首系数是非零常数，违反 (4)。故 $L/r^\nu$ 的首系数被 $Y$ 消去，亦为非零常数。由 $Q\to0$，$XJ=L-6zWt+3hp/2+cH$ 的首项来自 $L$，而 $J$ 的极阶为 $3+b$，故 (4) 同样给出矛盾。对 $L$ 再用 (4)，可得 $zW^2=O(r^{5+b})$，否则又有一个独占最高阶的非零常数系数。因此 $l_0=\overline{L/r^{4+b}}$ 是常数，允许为零。

在 (2) 中按 $r^{2b}$ 取首项，得到
$$
 \overline{z^2\mathcal M_*/r^{5+2b}}=(j_0 l_0-Pj_0^2)/D .
$$
导数的这一层不能被源项抵消。确实 $Q=o(1)$，且 $(r/z)Q^2=zW^2/r^5=O(r^b)$，而原函数导数按 $z^2/r^6$ 归一后在 $r^{3b}$ 有非零系数。它是上式右端的 $Y$ 导数，因为 $X\log z,\ X\log r=O(r)$。$YP\ne0$ 给出矛盾。这排除了所有快速转动半径在首层不变的候选。

## 剩下的运动沿一条复直线

现有 $B\ne0$，$D$ 是加性时间的仿射函数。第三漂移要求 $b\ge1-\gamma$。由 $Yj=n,\ Yn$ 恒定，$j$ 是 $D$ 的至多二次多项式。又有
$$
       Y\log(P+iT)=(B-ij)/D .
$$
左边在 $D=\infty$ 为 $O(1/D)$，故 $j$ 恒定，$n=0,\ Yn=0$。因此等号 $b=1-\gamma$ 也不可能，它会使第三漂移留下 $aB^2\ne0$。将 (2) 按 $r^{3b}$ 取首项，得到 $(Djn-Bj^2-B^3)/D^2$。这一项的 $Y$ 导数为零，因为源项中的 $Q^2$ 至多有 $2b$ 阶，$(r/z)Q^2$ 至多有 $1-\gamma+2b<3b$ 阶，而导数在 $4b$ 阶比较。由 $YD=2B\ne0$ 得 $j^2=-B^2$。

写 $j=-qB,\ q=\pm i$。于是 $Y(P+qT)=0$，$P+qT$ 是非零常数，而 $Y(P-qT)=2B/(P+qT)$。特别地 $S=p+qt\sim C r,\ z=r^\gamma,\ W\sim B r^{3+b-\gamma}$。换回 $R=\sqrt d$ 得 $Z_*(u)=C_1u^{\pm\gamma}$，这完成对所有正指数的降序归纳，并在一般角上证明 (1)。

## 将复数结论延到所有实角

还须检查不同首项在个别角相等时的实际相状态。对于构形多项式，在 $0<|u|<\infty$ 的任一紧集上，每一条正指数 Newton 边的最高、最低非零 $z$ 次系数均为可逆的 Laurent 单项式。因而可在每个正尺度 $R^\gamma$ 上，选取两条以零为心、与全部非零首根分离的圆周，一致圈出该尺度的全部根并计入重数。若还有非增长的根，在未缩放的 $z$ 平面上取一条固定大圆即可统一圈住它们。其依据是逐项系数一致收敛和 Rouché 定理。未缩放层的首系数是所有更快非零根的乘积。因此在角的例外值处不会出现其他增速的 $z$。

对每个正尺度上的完整相状态再用原始运动延拓。固定一张一般角切片，并以该处的 $S_0=p+qt$ 作外部单位。设 $\mu=3+b-\gamma$，把 $z,W,p,t,J,L$ 依次除以 $S_0^\gamma,S_0^\mu,S_0,S_0,S_0^{3+b},S_0^{4+2b}$，记为 $Z,B,P,T,j,n$。时间导数取 $X/S_0^{1+b}$。在 $D=P^2+T^2,\ Z\ne0$ 上完整低阶方程在 $S_0^{-1}$ 的一次公共有限分歧后解析。具体地，$Z$ 的导数含 $S_0^{-b}$，能量式为 $\dot D=2ZB-2S_0^{\gamma-2-b}ZP$。扭转式的低阶项为 $S_0^{-b}(2D+S_0^{\gamma-2}Z)T$，第三漂移中 $aZB^2$ 的系数为 $S_0^{1-\gamma-b}$。其余纠正项的指数严格更低，剪切式只需 $Z\ne0$。首项运动恰为
$$
 \dot Z=\dot B=0,\quad P+qT=1,\quad
 \frac{d}{d\ell_*}(P-qT)=2ZB,\quad j=-qZB,\quad n=0 .
$$
以 $v=(P-qT)/(P+qT)$ 为独立变量，$\dot v=2ZB\ne0$，且 $D=v$ 在首项上成立。任意连接起始角与目标角、避开 $v=0$ 的有界紧路径上，解析依赖把整条首项轨道延成附近的实际轨道。$S/S_0=1+o(1)$ 在路径上一致且对初始分歧参数解析，因而可反解到当前 $R=S\sqrt v$。在起始切片上取构形多项式每个正尺度根上方的全部相分支。普通点若在延拓中合并，沿同一物理角方程逆行就会使初值合并，故其覆盖数保持原有限域扩张的次数。构形根计数保证所有可能增长的状态都已覆盖。有限覆盖这些紧路径的端点邻域即得 (1) 的一致结论，特殊普通相状态仍可由稠密的一般点逼近。[Teschl，复常微分方程解析依赖](https://radon.mat.univie.ac.at/~gerald/ftp/book-ode/) · [两个符号及横截速度的复算](../reproduction/proofs/common_kernel_angular_infinity.py)

若有 $z\to+\infty$ 的实完整状态，首一方程的根界迫使 $R=\sqrt{p^2+t^2}\to+\infty$，而 $|u|=1$ 恒成立。(1) 强制 $W\ne0$，且实数 $J/(zW)$ 到集合 $\{i,-i\}$ 的距离趋零，矛盾。固定剖面只有有限多个实际构形曲面，每张的完整相曲面也只有有限多个。具体地，在一般 $p=p(z,t)$ 处，$pp_t+t\ne0$，否则 $d$ 将代数于 $z$。此处原始旋度给出 $W$ 的非零四次方程，再由能量与扭转式唯一恢复 $J,L$。因此可以对固定剖面的全部候选统一取曲率上界。[有限相投影](COMMON_KERNEL_PHASE.md) · [横向能量与曲率的代数独立性](COMMON_KERNEL_TORSION_BOUNDARY.md#每条实际候选都需要一个横向能量极点)

## 零挠率偏移切片固定增长指数和三个斜率

由前述横截延拓，每条增长支都到达 $t=0$，此时 $S=p\ne0$。在该支上取这些初值 $R_0=p,\ z_0=z,\ W_0=W$，分别作为沿一条轨道固定的单位。记
$$
 \epsilon=R_0^3/(z_0W_0),\quad \mathcal A=qa\,\epsilon R_0/z_0,\quad
 \delta=z_0/R_0^2,\quad s=1/R_0,\quad g=1/z_0.
$$
由 (1) 及 $b>1-\gamma$，这五个数均趋零。置
$$
 z=z_0 Z,\ W=W_0 B,\ p=R_0 P,\ t=-qR_0 V,\quad
 J=-q z_0W_0 J_c,\quad L=-q(z_0W_0)^2 N/R_0^2 .
$$
初值 $P=Z=B=1,\ V=0,\ J_c=1+\xi,\ N=\nu$，其中 $\xi,\nu\to0$。点号改为 $(\epsilon/R_0)X$，以 $D=P^2-V^2$ 为局部自变量，有
$$
 \dot D=2Z(B-\epsilon\delta P),\quad
 V\dot P-P\dot V=J_c+\epsilon(2D+\delta Z)V,\quad
 \dot Z=2\epsilon PZ .
$$
$\dot B=O(\epsilon^2)$，$\dot J_c=N-6\epsilon ZBV+O(\epsilon^2)$，
$\dot N=\mathcal A ZB^2+O(\epsilon^3)$。各余项在 $D=Z=B=1$ 附近对所列五个独立参数有解析延拓。例如 $\dot B=\epsilon^2[eh\delta s^2-qh s^3V/(2Z)]$。第三漂移的其余项由 $4A_*z,2ehzt,h(H-m^2)/4,3\lambda_* /(4z)$ 乘 $q\epsilon^3/R_0^5$ 得到。这里将 $(\mathcal A,\delta,s,g)$ 先作为独立变量是为使用隐函数定理，最后才使用其物理关系。

以 $M=z_0^2\epsilon^3\mathcal M_*/R_0^5$，用 $Q_c$ 表示同比例归一的旋度源，使 $\dot M+Q_c=0$。记 $H_i$ 为
$$
 M(D)+\int_1^D (Q_c/\dot D)\,dD
$$
在 $D-1$ 的 $i$ 次系数，实际解必须有 $H_i=0$ 对每个 $i\ge1$。上文的快速权界保证原函数和源都在本节参数上解析。具体地在 $\Phi$ 中代入 $j=-qJ_c/\epsilon,\ n=-qN/\epsilon^2,\ Q=ZB/\epsilon,\ Z_0=\delta Z$，再乘 $\epsilon^3/Z^2$。源的可能奇异项已由 $\mathcal A$ 吸收。

在 $\epsilon=\mathcal A=0$ 时，$Z=B=1,\ N=\nu,\ J_c=1+\xi+\nu(D-1)/2$，原函数为 $[(1+\xi-\nu/2)^2-1]/D^2-\nu^2/4$。所以 $H_1$ 对 $\xi$ 的导数为 $-4$ 于原点，且唯一邻近根在这一截面上恰为 $\xi=\nu/2$，其余 $H_i$ 也消失。以 $H_1$ 解去 $\xi$。

还需对所有小 $\delta,s,g$ 保证，$\nu=0$ 时其余行对 $(\epsilon,\mathcal A)$ 的一次项为零。未变分轨道为 $P=(D+1)/2,\ V=(1-D)/2,\ J_c=Z=B=1$。在 $\nu=0$ 处，低阶方程的一次变分给出
$$
 \Delta Z=\epsilon(D^2+2D-3)/4,\quad \Delta N=\mathcal A(D-1)/2,\quad
 \Delta J_c=\xi+(\mathcal A/8+3\epsilon/4)(D-1)^2 .
$$
源没有一次项。从原始混合槽抽取显含 $\epsilon$ 的一次项，在该轨道上恰为 $\epsilon[4(1-D)/D+2\delta/D^2]$，包含任意 $s,g$。加上 $(2\Delta J_c-D\Delta N-2\Delta Z)/D^2$ 后，总一次变分为
$$
 \frac{2\xi+\mathcal A/4+(3+2\delta)\epsilon}{D^2}
          -\mathcal A/4-3\epsilon .
$$
$H_1=0$ 消去 $D^{-2}$ 系数，这个结论因而对全部这些参数成立。[物理校正的完整抽取和一次变分](../reproduction/proofs/common_kernel_angular_infinity.py)

在 $\delta=s=g=0$ 处算解去 $\xi$ 后的二次项。此时以 $D$ 作自变量，有精确辅助方程
$$
 Z_D=\epsilon P,\quad N=\nu+\mathcal A(D-1)/2,\quad
 k(D)=1+\xi+\nu(D-1)/2+\mathcal A(D-1)^2/8,\quad
 J_c=k(D)/Z-2\epsilon D V,
$$
$$
 P_D=(P-Vk/Z^2)/(2D),\qquad V_D=(V-Pk/Z^2)/(2D).
$$
这些式子由 $\dot N=\mathcal A Z,\ \dot D=2Z$ 及
$\frac{d}{dD}[Z(J_c+2\epsilon D V)]=N/2$ 得到。把它们代入 (2) 及源 $Q_c=\beta\epsilon^2+3\mathcal A\epsilon V/Z$，保留 $D-1$ 的前三次系数，所得最低二次项为
$$
\begin{split}
 H_2&=-4\nu\epsilon-3\nu\mathcal A/8+
          3(\beta+2)\epsilon^2/4+3\epsilon\mathcal A/4+O_3,\\
 H_3+4H_2/3&=(12\epsilon^2-73\epsilon\mathcal A-3\mathcal A^2)/48+O_3.
\end{split}
$$
$O_3$ 在本式指 $(\nu,\epsilon,\mathcal A)$ 总次数至少三。系数由有理多项式递推至 $D-1$ 三次获得。[两行二次系数的精确计算](../reproduction/proofs/common_kernel_angular_infinity.py)

若 $k=\mathcal A/\epsilon$ 趋于有限值，把两行代入 $\mathcal A=k\epsilon$ 后除以 $\epsilon$。由于 $\epsilon=\mathcal A=0$ 对任意 $\nu$ 都是截面，此商解析。上面保留一般 $\delta,s,g$ 的一次变分还保证，除后的两行在 $(\nu,\epsilon)=(0,0)$ 对所有邻近参数都精确消失。在 $\delta=s=g=0$ 时其关于 $(\nu,\epsilon)$ 的矩阵是上三角，两个对角元为
$$
          -4-3k/8,\qquad (12-73k-3k^2)/48 .
$$
只要两者都非零，隐函数定理即强制 $\epsilon=0$，与真实初值矛盾。若 $k\to\infty$，转取 $\epsilon=k'\mathcal A$ 并除以 $\mathcal A$，在 $k'=0$ 相应对角元为 $-3/8,-1/16$，同样矛盾。故 $k$ 的剩余值必须是文首三个有限非零数中的一个。由 $k=qaR_0/z_0$ 及 $z_0\sim C_1R_0^\gamma$，有 $\gamma=1,\ C_1=qa/k$。把所有增长根代回原首一多项式，按 $z,p,t$ 同时作一次缩放，有限根贡献 $z$ 因子，增长根贡献相应线性因子，得到所述最高总次项。
