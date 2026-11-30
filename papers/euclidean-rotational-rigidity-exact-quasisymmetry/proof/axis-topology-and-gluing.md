# 横盘拓扑与全轴解析接续

以下从物理磁场的光滑性证明横盘中的子午绕行，并把普通弧上的相曲线接续到整条闭轴。圆轴至磁边界的延拓另列在末节。

## 物理题设、整轴和横向阶

1. 采用题中环向磁通及 Boozer 角的标准子午、经向同调。令 $V=\iota\partial_\theta+\partial_\zeta$，$H=N\partial_\theta+M\partial_\zeta$，$\beta=B^\flat$，$P=\mu _0p$。有 $B=V/J$、$J=(G+\iota I)/|B|^2$。准对称给出 $HJ=0$。径向力平衡给 $V\beta_\psi=\iota I'+G'+P'J$，于是 $V(H\beta_\psi)=0$。任一无理面上 $H\beta_\psi$ 恒定，其角平均为零。无有理平台保证无理面稠密，故所有正则面均有 $H\beta_\psi=0$。这给出 $\mathcal L_H\beta=\mathcal L_H B=\mathcal L_H dV=0$，也允许 $\iota$ 在无理值上有平台。见 [SPATIAL_RIGIDITY.md](SPATIAL_RIGIDITY.md)。

2. 小磁面在物理横盘上有一条本原子午圈，集体收缩到同一轴点。可直接由嵌套与非零轴向场验证这一步。取足够细的物理轴管，$B$ 对管的轴向角有非零导数。各充分靠内的磁面全在管内，投到此角是紧纤维束。磁面围出的闭区域与外边界相差磁面乘积领，故其一阶同调为 $\mathbb Z$，边界磁面的同调映满。轴及其足够小的标准管又包含在该闭区域，包含映射复合到给定物理轴管在一阶同调为同构。故磁面到物理轴向角的映射本原，纤维连通，每个横截圆是子午圈。相位在圈上的度数为 $\pm M\ne0$，所以该横截圆实现整面的 $E=|B|^2$ 值域。缩轴得 $E|_\Gamma=E_0>0$ 恒定。同理单调压强在轴取极值，$dP=0$。力平衡给 $\nabla E=2E_0\kappa n$。

3. 闭光滑轴至少有一点曲率非零。$Y=\nabla E\times B$ 在该点横截轴，由 $\iota_Y dV=dE\wedge\beta$ 得 $[H,Y]=0$。用 $Y$ 从去轴区拉回 $H$，再由 $[H,B]=0$ 沿非零轴场输运。流段碰轴的起点包含在一张二维扫片，补集稠密保证拉回与原场相等。因此 $H$ 全轴光滑非零，$2\pi$ 流映射由连续性仍为恒等。若轴上某点存在小于 $2\pi$ 的正稳定时间，$Y$ 将其传到有本原周期的去轴点，矛盾。轴上作用传递，因此 $Y\ne0$、$\kappa>0$ 遍及整轴。比较经向绕数给 $M=1$。$d\Phi=(H\times B)^\flat$ 是恰当形式，因绕轴的唯一周期为零。

4. 在上述 $\nabla E\ne0$ 的横盘中，一条穿轴直线在每个近轴磁面的两侧取得不同的 $E$。若 $M\iota=N$，每一闭场线上的 $E$ 恒定。沿这些线积分第一步径向方程，由 $P'\ne0$ 得整面 $E$ 恒定，矛盾。故在充分小的整个去轴管里 $\Phi$ 是正则标号。横过轴对同面两点作差，$B\cdot\operatorname{curl}B=aE+\gamma\,B\cdot H$ 得 $a=k_\Phi,\gamma=P_\Phi$ 有共同连续轴极限。不给这两个剖面预设高阶有界性。见 [MAGNETIC_AXIS.md](MAGNETIC_AXIS.md)。

5. $\Phi$ 在真实光滑作用的二维商盘上有严格局部极值，Hessian 半定。轴上自由圆作用使每点使用同一商盘剖面，故轴上某一点发生某阶退化便覆盖整轴。Hessian 为零时，第一非零齐次项必偶阶。四阶见 [QUARTIC_RIGIDITY.md](QUARTIC_RIGIDITY.md)，更高阶及全阶平坦见 [DEGENERATE_AXIS.md](DEGENERATE_AXIS.md)。Hessian 非零而 $S=\Phi_{vv}=0$ 时，半定性给 $\Phi_{\xi v}=0$，这是秩一共同核，两个分支见 [COMMON_KERNEL_RIGIDITY.md](COMMON_KERNEL_RIGIDITY.md)、[ELLIPTIC_AXIS.md](ELLIPTIC_AXIS.md)。$S\ne0$ 时，固定 $\xi=0$ 上的一维 Morse 坐标给出 $k,P$ 作为 $\Phi$ 的单侧光滑函数，含秩一横向退化。选择定向及实空间缩放将 $S$ 化为 1。在轴上归一 $B=H=T$ 后，空间缩放 $\lambda$ 对应 $s'=\lambda s,\ v'=\lambda^2v,\ \xi'=\xi,\ \Phi'=\lambda\Phi$，故 $S'=S/\lambda^3$。常数剪切坐标消去 Hessian 混合项后余下对角元 $A\ge0$。原欧氏体积、协变磁场与物理旋度递推在横向第 $j$ 次留下沿 $X_v$ 的一项 $\ell_j(s)\xi^j$，它在旋度的 $\xi^{j-2}v$ 槽系数为 $j(j-1)S|X_v|^2\ne0$，所以各阶约束是任意光滑平衡的必要条件。见 [AXIS_PROFILE_DETERMINACY.md](AXIS_PROFILE_DETERMINACY.md)、[ORTHOGONAL_AXIS.md](ORTHOGONAL_AXIS.md)及 [ALGEBRAIC_TORSION_AXIS.md](ALGEBRAIC_TORSION_AXIS.md) 的归一化。

## 恒曲率和二维相位

固定实剖面后恒曲率非圆另行处理。[CONSTANT_CURVATURE_AXIS.md](CONSTANT_CURVATURE_AXIS.md)给出非恒剪切的代数曲线，$\tau$ 的两个共轭单极点迫使其次数为二。取 $M=z+m-\tau$，余下 $w^2=-M^2+C_0+K_0/(M-M_0)$。在 $K_0=0$ 时，实轨道要求 $C_0>0$ 而原式给 $C_0=-11/(384z)$。$K_0\ne0$ 时，分子有重根则实有理圈必经过 $w$ 的实极点；分子无重根则 $(R+A-z^2+2zM)/R'$ 是多项式 $M/2-z$，在 $M_0$ 的导数同时为 $-1$ 和 $1/2$。恒剪切等剩余情形亦在该文件中分流。恒曲率恒挠率时常向量 $\tau T+\kappa b_F$ 与切线的内积是 $\tau$，积分一周给 $\tau=0$。

变曲率普通弧上，三构形独立、相关投影、代数剪切的三份结论将维数至少二的唯一可能归为全域有限于 $\mathbb C(z,w)$，其中 $z,w$ 独立。在 $k=\overline{\mathbb C(z)}$ 的一般射影纤维上，按 $w$ 有限、剪切与应变极阶较小、相等、较大及两种各向同性方向，把 $J=L^2+M^2$ 的全部极点排完。故 $J\in k$。再对 $L+iM$ 与 $L-iM$ 用同样的极点判据；其中 $J=C-1/(16z)$、等阶非恒留数的 Euler 第一积分为零及非零均各有独立处理。两个函数因此都在 $k$ 内，双应变定理在原实弧上反推 $w\in k$，与独立性矛盾。这里只在最后一步恢复原实形，一般曲率纤维全程取代数闭域。[完整相位降维](SPATIAL_DIMENSION_ONE.md)与[非零 Euler 第一积分](relative-poles/comparable-euler-divisor.md)给出逐案推导。

## 由普通弧得到全轴相曲线

[SPATIAL_AXIS.md](SPATIAL_AXIS.md)先处理同时平坦的 $L,M$。在多重零点，物理行给出 $q-q_*=O(|L|+|M|)$，其中 $q_*$ 由解析且可逆的常数主元确定。若两应变都平坦，同初值的解析常微分方程解也有全阶为零的应变；双解的差满足 Grönwall 不等式，故完全相等。于是同时平坦使两应变在邻域恒零，该邻域的边界再用同一结论。否则公共零点在紧轴上有限，因为无限多个零点的聚点使两个光滑函数均平坦。应变恒零分支由 [CHARACTERISTIC_AXIS.md](CHARACTERISTIC_AXIS.md) 排除非圆。

设整轴 $z$ 非恒，于是选到 $J>0$ 的一个 $z$ 非恒解析弧。在其相位代数曲线的射影归一化 $C$ 上取 $\omega=dz/(2zp)$，其中 $p=Xz/(2z)$，故在此弧 $ds=\omega$。相位取有限组真实光滑函数 $z,w,p,\tau$ 作仿射坐标，所有坐标在有限实弧端点 $s_0$ 有唯一有限极限。将轨道提升到 $C$ 后它同样有唯一极限。理由是归一化有限且正规射影曲线紧，尾弧各连通闭包的交非空连通，但全在极限点有限纤维内。局部提升由实解析弧的复化以及正规化的泛性质给出。取实局部参数 $t$，则 $\omega$ 若有任一阶的极点，沿一条实半支积分到 $t=0$ 发散，与 $s_0$ 有限矛盾。因此 $\omega$ 在该点正则，积分有 $s-s_0=t^e u(t)$，$e\ge1$、$u(0)\ne0$。所有物理坐标在这侧均有收敛的弧长 Puiseux 展开。光滑性排除每个非整数次幂，故各坐标在弧端具有普通实解析芽。

其中 $z$ 的芽非恒，若相邻普通弧上 $z$ 恒定便违反全轴光滑。相邻普通弧遂同样有代数曲线，同一论证给出另一侧实解析芽。两边各阶微分由物理光滑性吻合，因而逐坐标解析接续。越过有限多个公共零点后得到整周期上的同一套代数恒等式和同一不可约相位曲线。这个论证也覆盖 $z'=0$ 的孤立点和高重的实应变双零，无需求助于光滑谱或假定磁轴解析。

## 圆轴、闭包及结果边界

圆磁轴 $\Rightarrow$ 局部旋转开片的关键是光滑唯一延拓。[MAGNETIC_AXIS.md](MAGNETIC_AXIS.md)只提供横向 Taylor 信息。[CIRCULAR_UNIQUENESS.md](CIRCULAR_UNIQUENESS.md)接上横向有穷阶的全部退化情形。[FLAT_RIGIDITY.md](FLAT_RIGIDITY.md)给全部阶为零时的加权散旋、沿闭对称轨迹的积分与截断吸收，特别允许 $P_{\Phi\Phi}$ 无界。因而此段的结论包含任意光滑平坦余项。

[SMOOTH_CONTINUATION.md](SMOOTH_CONTINUATION.md)将开片推广到整张无理面和开壳，再穿过每张正则边缘磁面。在边缘以旋转柱坐标表示 $RB_\phi=L(P)$，$(B_R,B_Z)=d(P)(-P_Z,P_R)/R$。若 $L=0$ 则该面全是子午闭场线，违反非零 Boozer 环向绕行。若 $d=0$，力平衡给 $R^2=-LL'$ 遍及一张旋转环面，嵌入环面上 $R$ 不恒而不可能。故旋转与磁场横截，$B(M\theta-N\zeta)$ 一致远离零。层上 $E$ 恒定与非常数各有横向估计。可过每张内部正则面，所以同一旋转保持全部内部及闭包的 $B,P$；流保持全部内部磁面，因而保持域及边界。无需在边界增加压强导数条件。

[末端的有理相位归约](SPATIAL_CURVE_RATIONAL_REMAINDER.md)给出全部剩余情形。若定点有迹极，指标 $u=e/h>1$。原第四阶余量含 $(u-1)^2(2u-1)$，排除该指标。有界迹使用原行的各个主元并保留 $u=1/2,1$。[原第四阶条件](SPATIAL_CURVE_BOUNDED_STATIONARY_FOURTH.md) · [有界迹的混合相位](spatial_curve_regular_trace/PROOF.md)
