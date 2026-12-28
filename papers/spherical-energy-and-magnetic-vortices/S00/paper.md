# 球面极值点、晶界与涡旋的全局选择

## 阅读约定

球面篇中 $s$ 为核的指数，$h$ 常指按每点平均占有的面积估算的局部间距尺度。磁场各卷的 $s=2\kappa^2$ 是材料参数，$h$ 可指外场。符号取各节的定义。球面点能的求和次序与磁通计数的归一化见各自的起始公式。

符号 V01 至 V12 表示涡旋篇第一至第十二卷。B、C、D、E 分别讨论有界样品与高场、球面点组、几何缺陷、求积与零点。总论先概述各类问题，涡旋篇导论另述磁场脊线、单排与双排转变、奇数错配及成核。文献简号统一见本卷末，专题文献另见 V12。

编号按卷和小节解释。球面篇的 P10 在 C1，DP 在 E1，DT 在 D1。涡旋篇的 DP 在 V05，DT 在 V07。V10 附录所说的逐窗研究 XG 与 E4 的零点问题相互独立。除明确指配套逐窗研究的卷号外，第一卷、第二卷等中文序号均指涡旋篇。涉及晶格识别、曲率与恢复的前提分别见 C2 的 Z3、D1 的 LB1 和 D2 的 OR1。仅依赖这些前提的结论须在相应假设下理解。

## 球面点能与磁场的记号

在 $S^d\subset\mathbb R^{d+1}$ 上用弦距 $r$。固定 $d\ge2$ 及 $-2< s<\infty$。令
$$
k_s(r)=\begin{cases}
r^{-s},&s>0,\\
-\log r,&s=0,\\
-r^{-s},&s<0.
\end{cases}
$$
研究 $\sum_{i\ne j}k_s(|x_i-x_j|)$ 的全局极小组，按有序对求和，允许以重数开始，$\sigma$ 为概率面积。下述关于原极小组的有限规模估计均对每个 $N\ge2$ 和每个极小组成立，常数可随固定参数改变。记 $h=N^{-1/d}$。

## 主要结论

**下临界场与精确三角格。** 对完整的变磁场平面 Ginzburg–Landau 模型，固定材料参数 $s=2\kappa^2$，令 $h_{c1}=I_1(s)/(2\pi)$。存在 $\delta>0$、$S<\infty$，对每个固定 $s\in(1,1+\delta)\cup(S,\infty)$，在某个 $h_{c1}< h< h_{c1}+\epsilon_s$ 内，热力学最低 Gibbs 密度恰由每原胞一通量量子的三角格解达到。任意磁周期和任意平稳场律的等号均由此解给出，允许平移、正旋转、规范及平稳混合。固定充分小的正平均磁感应也成立。格距和原能量见 (DH1)–(DH2)。这一结论不以平面高斯或最低朗道能级的格形证书为前提，不要求竞争者有预设零点数或预设周期。这里两个材料区间之间仍留有缺口，场强窗口可依赖材料参数。

证明分四步。DE、DI、DU 在恰等于下临界场时分类允许改变总度的整平面局部极小者，包括总能量可能无穷的情形。DA 将其上方的真实基态写成远隔涡旋点组加唯一的小修正，估计余项及其前两阶导数。DG 用六边形面积和局部变形的边长展开控制这些相互作用。DH 从自由大窗取得全局下界及等号。原始问题的材料范围和格形量词见 DH5。

对光滑凸样品，NC 以每个极小者的真实总数选连续障碍，给出等面积、有界输运距离的分配及允许触及边缘的窗口定理。NT、NZ 给出初生涡区内顺序共存的转变场和相邻间距的有界余项。

**由离散最优组到磁涡旋。** 对平面磁 Ginzburg–Landau 能量，MC 证明任意正耦合下能量下确界随绝对度严格递增，给出与度数无关的正增量下界。在有界自由样品，MO 和 MN 对首临界尺度到远低于上临界的全局极小者，给出真实零点、位置和总数的控制。特别是 [SS] 第 20 页期待的总度取整和大场优于平方根的误差。此处小场取整要求唯一非退化井。MI 的逐点磁场界有两个最优系数。

在涡旋区域内，MX 和 ME 将指定位置的零点极限连到前文 F 的穿孔极小性，并给出任意慢增长深部窗口上的点与能量密度。识别平稳极限为三角格混合仍以 Z3 的高斯命题为前提。固定外场比 $0< b<1$ 时 MV 证明体内真实零点孤立及带符号计数，充分小的固定比另有正向简单性。SD 在 (LB1) 下把球面有理搜索的位操作上界改进到 $\exp(O_{\epsilon,A}(N^{1/4+\epsilon}))$，精度为固定逆幂。

在 $\log K\ll h\ll K^2$ 时，MH 还给出全样品上有界误差的磁场剖面、零点集到接触集的双向距离界。MW 将指定窗口扩到允许接触边缘的情形。

**几何与计数。** 最短点距和覆盖半径都与 $h$ 同阶。在任意弦半径满足 $r/h\to\infty$ 的球冠上，经验概率除以真实概率一致趋于一。另设 $t$ 为球冠与补冠中较小一侧的弦半径除以 $h$，则
$$
|\#(X\cap B)-N\sigma(B)|\le C
\begin{cases}
(1+t)^{d-1},& -2< s< d-\tfrac12,\\
(1+t)^{d-1}\log(2+t),&s=d-\tfrac12,\\
(1+t)^{s-1/2},&d-\tfrac12< s< d .
\end{cases}
$$
开闭均可，第一段还可把概率面积分为每点一片，质量恰为 $1/N$，片内各处到对应点的距离至多 $Ch$。临界 $s=d$ 时，$r\ge h$ 的球冠相对计数误差至多 $C/\log(2+r/h)$。

**求积。** 若 $-2< s< d/2$，则对每个 $d/2<\beta\le d-s$，等权平均在 $H^\beta(S^d)$ 单位球上的最坏误差与 $h^\beta$ 同阶。几何控制与单点移动给出这个包含右端点的区间。
光滑窗的进一步消去在一些情形给出更高强度。例如二维牛顿核 $s=1$ 时，对每个 $1<\beta<3/2$ 仍有最优阶。二维 $0\le s<1$ 的球冠均方根偏差达到 $N^{-3/4}$ 阶，牛顿核给出 $O(N^{-3/4}\log(2N))$。

**二维的进一步结论。** 只加 [O] 定理 1.2 的高斯辅助函数输入，LS–SL 使球冠计数界在 $d=2$ 的整个 $-2< s<2$ 统一为 $O_s(1+t)$。按 [S] 在 (3.21) 之后的问题所涉的上界理解，对二维每个 $0< s<2$ 均得归一化球冠偏差 $O_s(N^{-1/2})$。此处不主张偏差还有同阶下界。对 $1\le s<2$，微观 $t$ 窗光滑计数误差为 $O_{s,\epsilon}(t^{s-1+\epsilon})$。核心是允许沿一条切线分别滑移一个晶格矢量，保留粒子总数并估计全部长程作用。再由取向和位置平均将单侧应力估计还原为矩阵测试。不假定无缺陷。QS6 对 $1\le s<2$ 证明每个 $1<\beta<3-s$ 的积分误差与最优正权误差之比趋一。特别地，包括库仑在内的每个 $-2< s<3/2$ 使球冠均方根误差达到精确首常数。

**从求积到恢复。** DP 给出固定维、高强度时球面设计两点线性规划的精确渐近值，常数由欧氏球堆积线性规划决定。QR 能对每个充分大的点数同时指定局部周期组并消去任意预定有限阶光滑误差。对每个实 $\beta>d/2$，QS 用这一构造在 $d=2,8,24$ 求出等权和非负权球面 Sobolev 求积的首常数，给出有效节点数的锐界和达界结构。QL 取临界对数光滑度，所有 $d\ge2$ 给出任意实权求积、等权求积和 $L^2$ 采样的共同首常数。在上述三个维数，满足 E1 的 QL4 所列谱精度条件和式 (QS1) 时，还给出三者共同的第二项。这里二维的晶格最优性使用 [O]，八和二十四维用 [C]。实际最少设计节点数的首常数仍未确定。

**计算。** SC 在给定精度下按位给出最优值区间与有理点组，固定精度时用次指数时间。另在 D1、D2 所列的晶体输入下，SM 与 SG 给多项式位时间的算法，使对数能与库仑能相对各自真实极小值的加性误差分别为 $o(\sqrt N)$、$o(N)$。就 Smale 第七问题而言，本文的无建议有理位算法尚未同时给出多项式时间和 $O(\log N)$ 加性误差。允许预置任意精确实常数的单位成本计算已有 [Adv] 定理 6.1，见文末计算模型比较。

**涡旋的全局合并。** 在完整的磁 Ginzburg–Landau 能量中允许联络变化。按 (JT1) 的归一化，平面上固定任意非零绕数 $n$，$0<\ell<1$ 时全部有限能场的极小值由等变涡旋达到，且模平移和规范唯一。$E_n$ 对正整数严格递增，$E_n/n$ 严格递减。这对应 [CJ] 备注 1.2 的一型分支。[ErI] 定理 1 及推论 3 已给出平面一型的全局极小、刚性和度数比较。第一卷 JT 保留推导以供后文使用。把等值线切开、保持总绕数后所得单侧径向下界，在极小化时精确取等。证明不需任何平面晶格前提。

**二型的统一排斥区间。** 存在与绕数无关的 $\delta>0$、$L<\infty$，对每个 $|n|\ge2$ 和每个 $\ell\in(1,1+\delta)\cup(L,\infty)$，平面度 $n$ 的能量下确界为度一最小值的 $|n|$ 倍，且不取到。JU 将近临界的全局结论从每个固定度数扩展到同一参数窗口，JR 另排除每个固定度的低能驻点。JL、JH 在大耦合时允许度数任意增长。JZ 推出中间耦合如有反例，必有某一参数上的有限度分离能取到，且存在一个解，其三个能量分量同时与单核成同一比例。两处所取的解可以相同。尚未排除这样的取到。

**圆球上的相变。** 在半径 $R$ 的圆球取磁通 $2\pi n$，$n\ge1$。在一型区间 $0<\ell<1$，非正常极小者的全部零点恰在同一极，且各超水平集为同心球冠。正常态分界随 $b=n/(2R^2)$ 而定。阈值上两类极小者共存当且仅当 $\ell< n^2/(n+1)^2$。JS4–6 给出大通量成核临界场偏移的 $n^{-1/3}$ 首项和固定度数退化点的振幅律。自对偶处的选择另见 JM 和 BP。JM 证明平面上重合与分离两端的凸序比较以及球面上的重合端比较。BP 在 [Ma] 的谱与刚性输入下证明密集自对偶涡旋的精确三角选择，以及在二型侧对整个材料参数区间一致的约化场强窗口。

**涡旋与曲率。** 在二球面上，任意 $N$ 次全纯截面的四次平均除以二次平均的平方，称为 Abrikosov 比值。在 AB1 所列 [DFS] 平面前提下，其最小值超过三角格平面常数的量为正的 $\Theta(N^{-1/2})$，对应 [DM] 的每涡旋修正预测。对每个极小者，按不同位置作网，在单位球任意固定非空开区，度数不足六与超过六的真实涡旋位置各有 $\Theta(\sqrt N)$ 个。未假设分离或零点简单。另给出自旋相干态在二附近各 Rényi 阶的极大纯态熵渐近与严格曲率代价。

**零点堆积。** 无条件反驳 [Hed] 猜想 7.1.2 的全正幂三角格断言，给出包含 $101/2\le\beta\le 52$ 全段的有理区间见证，证明所有充分大的幂都失效，并求出格子内的精确大幂首项。AH 在 AB1 的平面前提下证明以二为中心的一个开区间内三角格在全体竞争者中最优。XG 无条件给出 [HX] 紧曲面指数 Green 能的普适平面极限，包括无穷端点。对数范数在任意 $p\ge p_0>0$ 统一有 $O_{p_0}(N^{-1/5})$ 的误差。在整个紧化指数区间上统一有 $O(N^{-1/17})$ 的界。HC 在 (LB1) 下给小幂与大次数任意联合极限的锐常数。

**完整磁能。** 在 AB1 的平面输入下，对逐点均匀内场、场强比 $b$ 在一的某个固定左邻域，二维 Ginzburg–Landau 体能精确等于完整单通量三角支的值。任意整数通量的周期竞争者均受该值控制。给出平稳等号态分类，并在有边界的变场样品中固定这样的 $b$，令材料参数增大，识别任意放大边长趋于无穷的内方窗中的典型局部极限。GB4 证明完整非零周期解必须使用无穷多个能级，并求出三角支在近临界区的质量截止律。

**逐点势。** 在二维对数情形，$\kappa=1/2-\log 2$，对所有节点和所有测试位置分别有
$$
\prod_{j\ne i}|x_i-x_j|\asymp\sqrt N e^{-N\kappa},\qquad
\prod_j|x-x_j|\asymp e^{-N\kappa}\min(1,h^{-1}\operatorname{dist}(x,X)).
$$
相应齐次多项式在每个根的归一条件数均为 $\sqrt N$ 阶。

**导体。** 在环境维数 $d+1$ 的有界光滑导体上，假设边界及内、外域连通。对 $s=d-1$ 的自由极小组，相对于单位等势电荷，经验概率的势差和场差在离开边界后都有显式的一阶剖面。在任意固定、闭包完全落在内域或外域的观测开球中，两种差的上确界在非球形时均与 $h$ 同阶，球面则均为 $O(h^{3/2}\sqrt{\log(2/h)})$。表面小球计数偏差除以 $h$ 后强均方收敛到一个确定的函数。该函数在非球形时有严格正的范数。带匹配外场和任意光滑正密度的结论见 (C1)、(D1)–(D8)。

**结构。** 第 1–5 节证明一个双调和模型，第 6–10 节证明全部指数的几何定理，第 11–16 节给出球冠界至牛顿核。S 节使用球内两片重排和应力迭代继续提升。C、D 节使用第 12–15 节的比较方法处理变密度和曲率。P 节处理二维对数的逐点势，Q 节给出求积和均方结论。各部分内记号局部使用，双重积分的撇号只去掉离散自项。

## 从有限球面到零温基态

**常数。** 写 $A=|S^d|$，$R=(N/A)^{1/d}$。除了上述逐构型估计，还可在任意维数确定最小能量的下一阶极限。$s< d$ 时在扣除连续主项后，非零指数按 $NR^s$ 归一，对数再加 $N\log R$ 后按 $N$ 归一。$s=d$ 时扣除 $N^2\log N$ 项后按 $N^2$ 归一。所有常数由同一个平稳过程变分式给出，精确系数列于 (Y3)。进一步，$d< s< d+4/5$ 时还能以幂次余量给出比首项小的 $N^2$ 项，见 (AY2) 及 A8。对 $s=d$ 的幂次余量见 A9。变分式的周期下确界等于全部平稳过程最小值。对每个强度一的有限能平稳过程，沿全部整数都能恢复相同的归一化能量极限。局部统计在立方体恢复原律，在按均匀正交标架观察的球面恢复原律的均匀正交混合。

**位置。** 全体 $s>-2$ 的每个精确极小组，在任意指定位置取一个半径为点距任意发散倍数、相对于全局又趋于零的窗口。窗口内的均匀根局部极限总是平稳基态。可先对极小组取任意微观极限，再在它的任意大窗中作同样的结论。这里的两次放大有别于只按全球随机中心取极限。(Y1) 的任意近极小序列包括中性立方体组，仍有整体随机根结论。

**刚性。** 对任意 $s>-2$，每一个 (I1) 的平稳极小过程都具有完整刚性，即每个有界区域外的构型可测地确定内部全部粒子及其位置。每一个有限球面极小组的微观极限还具有 (R1) 的定量重构。低指数的有限能过程有 (H1) 的球窗超均匀性。E 节把电场的逐构型极小值与 (I1) 的谱能接通，在 $d-2\le s< d$ 保留先取大盒上极限再去截断、逐构型取下确界再取期望的次序。W 节从任意确定性极小组得到全部空间统计极限的分类。

**结晶与有限改动。** 在 Z3 明列的高斯和格形条件下，所有这类局部律都能识别到格向混合及均匀平移。二维三角格只须预印本 [O] 的定理 1.2。另有一个不依赖该前提的结论。F1–F6 构造平面点组和场，同时达到 [SS] 圆窗穿孔能的绝对最小值和不按面积平均的有限改动局部最小值，却不是三角格。这里回答的是 [SS] 第 6 页提出的进一步唯一性设想，与第 5 页的编号猜想 1 相容。

**曲率的代价。** 单位二球面上，取 $-2< s\le2$。在 [O] 定理 1.2 的高斯辅助函数命题下，以 (BC) 前的公式扣除连续背景及三角格项，精确最小能的剩余量介于 $N^{(1+s)/2}$ 的两个正倍数之间。对数核按 $s=0$ 计。经典汤姆孙库仑问题对应 $s=1$，余量是正的 $N$ 阶。临界 $s=2$ 的正余量为 $N^{3/2}$ 阶，与 [BHS] 猜想 5 的有界误差不相容。最优球冠均方偏差在首项后有正的 $N^{-2}$ 阶修正。

每个固定非空开区、每个精确极小组、每个 Delaunay 细分中，少于六邻及多于六邻的顶点分别与 $\sqrt N$ 同阶。六边形测试若用固定小容差，失败数也与 $\sqrt N$ 同阶。若容差趋零，比值趋于无穷。最早各节的分离与覆盖、最坏窗平衡、平稳刚性和试探组的能量上界均不依赖二维高斯前提。

在同一高斯前提下，(BC2) 对每个紧区间内随 $N$ 变化的 $s>-2$ 都给出一致余量阶，采用零点连续的核。达到此精度的近极小组即使未预设间距下界，仍有上述两个形状计数结论。

在上述高斯前提下，(BC) 与 [RS] 第 658 页猜想 4.1 对每个固定的 $-2<\alpha<2$ 都不相容。在所有非零幂上，按原文的无序对和 $\alpha=-s$ 还原，实际余量比该式容许的量级大 $\sqrt N$ 倍。


**汤姆孙问题与正幂的第三项。** 令 $H=\sqrt{bN/(4\pi)}$，$b=\sqrt3/2$，$\Lambda$ 为最近距一的三角格。假设 [O] 定理 1.2 以及 [OK] 定理 1 对每个固定正截断的短程极限。在单位球面，按有序对计的最小库仑能满足
$$
 \mathcal M_1(N)=N^2+\sqrt{b/(4\pi)}\,Z_\Lambda(1)N^{3/2}
 +\frac b{4\pi}I_1 N+o(N),\qquad 0< I_1<\infty.
$$
这里 $Z_\Lambda$ 按 Epstein 函数的解析延拓取值。系数由界面能变分给出。所有固定 $s>0$ 都有 (LC2) 或临界式 (LC14)。LC1–11 只用 [O] 的上述命题证明粒子数极限与去屏蔽极限的交换。[OK] 的短程定理用于识别固定屏蔽的极限。库仑余量的正线性阶已有 [OX]，该文明确留下了系数极限问题。

在 OR1 明列的 [OK] 固定短程前提下，对应的 $\Gamma$ 极限给出任意有限代价取向场的离散恢复及所有近极小取向的变分刻画。计量精度为扣除背景和格项后再除以 $H^{s+1}$。没有假定输入近极小组先满足间距条件，也没有求出唯一的最优界面或有限 $N$ 下的最优排布。

**最大距离和与非正指数。** 对 $-2< s\le0$，在 (LB1) 和指定固定剖面定理下，NG1–8 用局部一阶矩修正将同一变分原理延至负幂和对数。这里对 [OK] 的调用限于明列的、同时含正截断和辅助奇核的固定剖面。特别在 $s=-1$，单位球面上最大有序弦距和满足
$$
 \max\sum_{i\ne j}|x_i-x_j|=
 \tfrac43 N^2+\sqrt{4\pi/b}\,Z_\Lambda(-1)\sqrt N-I_{-1}+o(1),\qquad 0< I_{-1}<\infty .
$$
这给出球冠均方偏差第二项的系数。对数极限及有关图案的变分结论已有 [LE]。

**缺陷分布。** 在 (LB1)、OR1、ST、WM 明列的外部条件下，对每个固定 $-2< s<\infty$，三角晶格取向跳跃的能量密度是连续的，转角为 $\theta$ 时与 $\theta\log(e/\theta)$ 同阶。所有精确极小组以及能量超过最小值 $o(H^{1+s})$ 的互异点组都有以下性质，单位球上能量按本文排斥约定。各点按度数少于或多于六分开，在每个相应顶点放质量 $H^{-1}$，得两列有限测度。对任意内禀 Delaunay 三角细分、按 OR2、WM4 必要时先修补后读取的取向场及原网两列计数测度的任一联合极限，设极限取向为 $U$，测度为 $\mu^\pm$。则在整个球面上
$$
 c_s\theta\,\mathcal H^1\!\restriction J_U\le\mu^\pm
 \le C_s\theta\log(e/\theta)\,\mathcal H^1\!\restriction J_U .
$$
$J_U$ 是可数可求长的跳跃集，$\theta$ 是两侧取向间模 $\pi/3$ 的小夹角。两种度数的极限测度与跳集长度相互绝对连续。它们由同一面积零集承载，又在每个非空开区都有正质量。定量地，在固定开区中，用固定有限条、总长不超过 $L$ 的任意移动曲线，取任意趋于零的管宽，每类在管外仍至少有 $c H/(1+L)$ 个点，见 (TL2)。这里不宣称知道每条界面的点数系数、极小场的唯一性或对称群。

**极小场中的晶界。** 记 $\ell_V(t)$ 为非空开区 $V$ 内跳角超过 $t$ 的晶界总长。对上述所有实际界面密度的任一极小场，$\ell_V(t)$ 比 $\log(1/t)$ 的任意固定次幂增长得快。对 [OK] §11 问题 2 另列的仅依赖跳角的模型 $\theta\log(e/\theta)$，得到 $\ell_V(t)=t^{-1/2+o(1)}$，且 $\limsup_{t\downarrow0}\sqrt t\,\ell_V(t)=+\infty$。后一加强使用从曲率源发出的定长流与最短运输的比较，见 N1–6。CF1–2 给出曲面取向泛函下半连续的平面充要条件。模型结论不使用高斯前提，且不推断实际汤姆孙极小场有同一幂指数。

**各向异性自由间断能。** FD1–3 给出另一项应用。在 [CFI] 命题 1.1 的差值型表面能下半连续性中去除原点幂律假设，在定理 1.3 的强 $L^1$ 松弛中将它放宽为原点斜率趋于无穷。包括低角晶界的 $t\log(e/t)$ 增长。松弛公式采用明列的体项、胞元和密度定理。

**小角晶界的首项与位错分布。** 在上述固定剖面条件下，决定曲面第三项的实际密度关于取向 $A$ 与法向 $n$ 一致满足
$$
 \gamma_s(A,R_\theta A,n)=(D_s h_A(n)+o(1))|\theta|\log(1/|\theta|).
$$
$D_s$ 是由三角格弹性模量算出的常数，$h_A$ 的单位球是取向 $A$ 六个最短矢量的凸包。见 (RU4)、(RS2)。特别在库仑情形 $D_1=-Z_\Lambda(1)/(16\pi b)$。任意粒子排列的条带定义中没有位错输入。对首项近极小列，(RS3) 在全部内部对数尺度读出两类净位错的方向、数量和横向分布。RA 还给球面高阶旋转约束下取向场的选择。

另有两项不需二维晶体最优性和短程曲面极限前提的结论。RD 对充分陡的裸反幂直接给出粒子条带的精确系数。RN 对任意平面参考格和一般正定弹性张量，从自由位错芯的非线性胞问题推出首项公式 (RN3)。对简立方模型的二维截面，答案与 [RS50] 的式 (6) 及其各向异性脚注相同。原方块中若只有环量的长度下界，系数与尺度条件则由 (RN4) 和 RN5 给出。

**位错的起始与阵列选择。** 对 [LL] 原方块，令 $q=\lim\theta/(\epsilon|\log\theta|)$。LCX 给出 $0\le q<\infty$ 的整条过渡曲线，包括首次出现宏观位错带的阈值，刻画近最优序列的二维旋度和能量分布。对另一种给定位错的线弹性模型，GW 证明 [GT] 猜想 2.4。对全部 $N$，在 $-1\le\alpha\le1$ 内，圆柱相互作用能的唯一最优阵列（模平移）是一条等距直墙。这一参数范围不能扩大。还给出稳定性、一般各向异性张量的公式和指定自芯约定的下一项。

**阅读路径。** 固定剖面的通用上界为 RU1–6。RC 由点组恢复局部能，RL 处理位错的合并与抵消。RD 用几何余量替代 RC 的高斯步骤。RS 取得条带与真实密度的极限。若只看非线性位错模型，可从 RN1 开始，按需回看 RU3–4、DC1 的插值、RL 的增长几何及 RC3 的有限孔紧性。RU8–9 是额外单侧上界，求首系数时不依赖这两节。

**证明路线。** R 把有限组的保矩比较传到欧氏极限，I 在平稳最小化下从稀疏替换找回相同局部条件。J、E、W 讨论怎样改变无穷能的定义，H、V 控制不同取样方式下的方差。T 把极小组的任意指定大窗与周期组作双向嵌入，U 按局部涨落的大小自适应地确定需要修正的区域。A 节以随机划分及联合选择处理跨临界的余项。Z 从一个幂核的等号恢复全部高斯尺度，Y 完成有限和无限体积间的上下界及系数换算。各节的辅助变量独立使用。

## 磁涡旋结果与原始问题的对应

**能量次序。** [CJ] 第 5 页备注 1.3 与第 9–10 页引理 2.1 (2.4)、备注 2.2 明列 $|m|<|n|$ 时 $E_m^\lambda< E_n^\lambda$，全正耦合是所问的范围。引理已有 $|m|/(|m|+1)\le\lambda\le(|m|+1)/|m|$（$|m|\ge1$）的结论。[CJ] 的 (1.9) 和 (2.1) 所列磁项系数分别是 $\varepsilon^2/4,\varepsilon^2/2$，按前者取 $\varepsilon=\sqrt 2,\lambda=2s$，按后者取 $\varepsilon=1,\lambda=s$。参数跑遍正轴时两种解读均由 (MC1) 覆盖。[Mu1] 定理 4.1 对固定模选出一单位的比较应先行扣除。MC 的增量在每一对相邻度间且无须取到，排除了异号分拆取等。它没有排除同号分拆取等或全部二型耦合下的例外极小者。

**场强。** [Ab57] 英译刊页 1179 式 (36) 后已有孤立丝中心磁场约为两倍下临界场的近似。[BrF] 第 4 页式 (9) 前在理想周期晶格的大参数稀薄区给出此比值。该文无量纲感应强度和本文的外场比需区别。MB4 的锐性在普通自由圆盘上通过一族样品给出，MP、MT、MI 则在固定样品处理每个全局极小者，直接给任意点上的绝对界和两点差。首临界场的定位及唯一非退化井时的有限涡旋分析本身不作首创主张。[SS] 第 18 页 (1.48) 前已有对有界数目的回顾。SI 的用途是确定全区间逐点不等式的第二系数。[SS] 引理 5.4 中取得整数极小值的是辅助能量，第 76 页 (6.17)–(6.18) 的分裂选择也不直接确定真零点总度。MN 用的是实际极小者。

**指定大窗。** [SS] 定理 4、5 已在其场强与区域假设下给出均匀取根的极限律及几乎处处穿孔极小性。第 26 页备注 2.3(2) 是对多数中心取极限。[RNS] 定理 1–4 的有限区域等分处理的是对数能与 Coulomb 气。MX、ME 和 MO6 直接在原磁模型中选位置，所得深部窗口允许占样品趋零的面积比例。[SS] 附录 A 及第 95 页 (7.10) 前的边距是障碍接触集的几何结论，MO3、MO7 控制实际零点。按 [SS] (1.52) 的芯归一化有 $\gamma_*=\gamma_{\rm SS}-\pi\log\sqrt 2$，故 $\pi\ell+\gamma_*=\pi\ell'+\gamma_{\rm SS}$。依 [RNS] (1.6)、(1.10)、(1.14) 令点密度为 $1/(2\pi)$，得到 ME 的 $w_*$。

**固定外场比。** [HK] 第 3 页提出体内孤立零点填充的预期。[CK] 定理 1.3 与第 12–13 页定理 3.1 已有小固定 $b$ 的选球与局部结论，其中 3.1(a) 的正度球存在性未加 (3.5) 的量化条件，3.1(b) 的局部总度估计才要求该条件，并保留随 $b$ 减小的误差。MV 允许任意固定正比 $b<1$，控制真实零点的带符号总度。MZ7 在充分小的固定比才进一步逐点选出正一度球。MU 的磁场统计保留 GB 的限制，不把它或 MX 说成完整解决近上临界结晶。

以下仅以 [SSi] 在有界单连通平面域假设下第 7–9 页定理 1、2 的陈述为比较基准。固定个数的主项及相邻开区间内的计数均不列为新增结果，不据此裁定早期局部极小者与全局极小者的历史优先权。MN 与下文的转变场论证独立于这项比较。只取该文设定的单一非退化井，按其定理 1 扣除固定 $n$ 在 $h_{\rm ex}\le H_{c1}+O(\log|\log\epsilon|)$ 且位于相邻阈值开区间内部的全局极小者计数。未据此声称得到了端点等号分类或将全局性归于某一篇早期论文。其第 $n$ 个转变场为 $\lambda_\Omega|\log\epsilon|+(n-1)\lambda_\Omega\log(|\log\epsilon|/n)+O(1)$。此时 $d=\beta h-\ell'/2=((n-1)/2+1/4)\log h+O(1)$。MN4 的小盘估计给 $N_0=O(1)$，因而接触集按 MN3 的梯度比较在固定磁长度盘内。Green 核在该盘上首项为 $(\log h)/(4\pi)$，其余与有界源配对花常数。在接触点由 $H_0=m$ 和 $hb-h\min b=O(1)$ 得 $d=N_0(\log h)/2+O(1)$，故 $N_0=n-1/2+o(1)$。据此固定个数附近的半整数关系已有前身。MN 侧重 $N_0$ 可以发散时的统一界。

## 与已有问题的关系

以下各项按所列原稿版本比较。二维格形识别及下述有条件的曲率结论使用 [O] 定理 1.2。第三系数存在性另假设 [OK] 的固定截断定理 1，取向场的下界和恢复另有 OR1 所列的固定截断前提。高维格形结论用 Z1 的条件。固定维线性规划与最优求积中的八、二十四维精确值另用 [C] 引理 6.2。各节中明确列明的工具按当地条件调用。

**分离与覆盖。** Brauchart、Dragnev 和 Saff [B] 第 8 页在 $d\ge3$ 时把对数和 $0< s< d-2$ 的自然阶分离记为预期。Kuijlaars 和 Saff [KS] 推论 4 在 $s=d$ 给出的分离为 $(N\log N)^{-1/d}$ 量级的下界。本文在这些范围均得 $N^{-1/d}$。在 $s>d$，Hardin、Saff 和 Whitehouse [H] 定理 5 已包含球面的准均匀性，这一段另证明所有介观窗口的相对计数。

**球冠和导体。** Marzo 和 Mas [M] 的定理 1.1 在 $0\le s< d$ 给出一组幂界。Brauchart 和 Grabner [S] 第 35 页在 (3.21) 之后问$O(N^{-1/d})$ 的归一化球冠偏差界能否覆盖全部势论指数（该文 §3.4 取 $0< s< d$）。本文也处理对数，证明牛顿核和更大的区间，在 $d=2$ 另用 [O] 补全。一般 $d\ge3$ 尚缺 $d-\tfrac12\le s< d$。在一般导体上，Sjögren [SJ] 第 147–148 页对 $C^{1,\alpha}$ 曲面的牛顿极小组及具有 $K$ 正则边界的集合给出 $O(\sqrt K N^{-1/(2d)})$。对光滑导体和 (C2) 的固定边层控制，本文给出 $O(N^{-1/d})$，并研究其非零首项。在离面问题上，Korevaar [K96] 第 61、64 页的定理 3.1 与猜想 3.2 分别陈述正距离外的一致估计与锐性问题，后者明确保留球面例外。本文在光滑边界的范围逐一分类，不涵盖原文所允许的全部凸边界或 $C^{1,\alpha}$ 边界。

**求积与多项式。** Brauchart 等 [Q] 的定理 16 对距离幂 $r^{a},\ 0< a<2$ 的最大和点组给出强度至少 $(d+a)/2$ 的估计。本文在此情形将可保证的右端点推到 $d+a$，并不主张这是强度上限。在二维对数问题中，Etayo [E] 定理 2.1、2.2、2.4 已分别有球冠、覆盖和分离结果。本文在此情形的逐点结论 (P1) 对准该版第 4 页的两个问题，(P2) 控制全部测试位置。这里没有构造精确极小组的算法，也没有从平均球冠偏差推出任取球冠的同阶界。

**变分常数和局部形状。** [BHS] 第 11、13 页猜想 3、4 的球面项需要分开。本文在 $-2< s< d$（零指数按对数另计）给出任意维的第二项，在 Z3 的显式条件下识别相应格值。没有给四维的特定格值，在一般维数也没有给 $d+4/5\le s< d+2$ 时比 $N^{1+s/d}$ 小的 $N^2$ 项的误差控制。这里 $s=0$ 的对数核与指数直接取零的常数核不同。

近邻比较按所列版本的实际陈述。[EN] 定理 1–3 已给全维负指数的周期变分次项和幂次余量。[K] 定理 1.1、1.3 和 [GO] 定理 1.1–1.2 分别给特殊三维数的球面、齐性流形强渐近。[GR] 定理 1.1 和 §5 已在这三种球面上给近极小组的整体随机中心晶格形状，允许例外点。在 $d=2,8,24$ 的球面上，[ShR] 定理 1.1、5.1、6.1 已分别陈述随机面积中心与粒子中心的晶格极限、特定极小组向较大指数的传递和任意 $s_N\to d$ 的过渡公式。该文在 $s=d$ 的误差是 $o(N^2)$。这里 A9 进一步给出幂次余量。本文不以这三种球面的格常数或整体匹配单独主张新颖性。T1 允许先指定占比趋零、可能落在那些例外中的一块地方，要求其中的局部统计仍最优。Y1 的近极小结论本身则没有这一增强。[LR] 定理 3.6、4.1 与 §7 的中性立方体问题区分了能量常数及近极小点处的局部形状。对 Y5 的立方体定义，在 Z3 明列的格形条件下，后者由 Y2 和 Z3 一并得出，误差在总能上允许 $o(N)$。

[C] 定理 1.4 的首句给出两个特殊维数的普适最优性。[CCH] 定理 4.3 的等距不变过程等号结论，在 8、24 维对可和的非零高斯混合已有直接强度。给仅平移不变的过程加上均匀旋转，径向能不变，若旋转后几乎处处是指定晶格的等距像，原过程也如此。每尺度取等这一推理因而也适用于该结果。这里作已有文献比较，不调用其中的格分类或计算证书。下文所列 [C] 高斯辅助函数的使用独立于这项比较。本文另从周期比较出发，处理平稳、逐构型电场、有限域和介观极限之间的不同量词。

**零温问题的口径。** [AIM] 第 3 节问题 3.1 询问 Riesz 气体极小者的刚性或超均匀性，题面未固定无穷能的定义。R、I、J、E、T、W 分别说明何种极小性足够。与 [L] 第 9–12 页的相容场定义比较，在强度一时 E 节允许全部相容场，未先取平移不变场的期望下确界。内禀立方体能在简单过程中与 [L] 的 (3.7) 用相同的去自约定。若允许重数，本文只删同一标签，绝不把重合的不同粒子从点对中抹去。超均匀性在这里按球窗讨论，不能换成 [L] 第 9 页 (2.3) 的固定方向方盒界。以上没有涉及正温气体。


**确定性极小性。** [SS] 第 2–6 页在平面对数情形按先挖孔再取大窗的能量讨论第 1 猜想。第 49–50 页 (4.32)–(4.34) 已有平移取样后的极小性结论。本文与之不同的极限次序见 C2 卷的式 (E1)。预印本 [OT] 第 39–41 页 §8.1 和推论 8.1 已陈述平面 $0\le s<2$ 的三角格重整化能极小性。[MS] 第 5–6 页的定理 2.4、推论 2.6 及后续讨论已有大方环面上按面积比例的局部匹配结论。W1 考虑中心盒上极限，控制所有达到能量下确界的确定性构型的每一平移平均极限。它没有把先挖孔再取大窗与先取大窗再去截断等同，也没有在稀疏缺陷中选出唯一的全平面点组。

**六边形图案。** [G00] 的 §§4.3、7.1 关于球面库仑问题的图案可直接从 Z2 在二维的结论读出。三角格中首壳的六点半径为 $\sqrt{2/\sqrt3}$，次壳半径是它的 $\sqrt3$ 倍。因此在首壳半径 $1.1$ 倍内恰有六个邻点，且六条辐边与相邻六边都具有相对误差 $o(1)$。精确极小组的强化是这一判据适用于每个介观球冠中除相对比例趋零外的全部粒子。这里仍须 [O]。不扩展到 [G00] §7.2 另列的一般 Jordan 域。

**平稳变分式的近邻。** Galant 等 [GA] 定理 1.1、3.3 及 §4 已处理全维 $-2< s< d$ 的非零幂次项和平稳变分。其 [GL] 固定提交的 Showcase.lean 第 12–37 行还列出对数情形。非零核的 $r^{-s}/s$ 乘 $|s|$ 即为本文约定。这里比较公开定理陈述，未以其代码认证本文证明。全维亚临界次项的存在和相应平稳下确界均应扣除。局部最坏位置的变分极限、每个平稳极小律的刚性与定量精度是不同问题。

**汤姆孙问题。** [BT] 第 1 页以球面库仑基态为经典问题，明确提出额外缺陷的增殖机制、低能态的性质及不同幂核下的普遍性。[BS] 图 2 及相关推导的弹性预测是每个基本向错附近的额外位错数按球半径除以格距增长。这个比值即此处的 $H$。其物理计数以特定链为对象。本文对真实点能量给出所有极小组、每个固定开区的两类度数缺陷的数阶，未识别缺陷链的个数、位置、连通方式或每链系数。Calef 等 [CG] 第 2 页把球面不能完全排成六边形列为经典问题的障碍，§V.A 第 24 页讨论数值拟合中的库仑第三项，指出它似为线性。[OK] §11 在库仑情形也明确提出这一尺度。[TV] 第 2 页式 (4) 写出 $0< s<2$ 的基准展开，第 7 页 §VI 第 3 项预言总能的修正阶 $N^{(s+1)/2}$。这些物理预测、拟合与正系数极限需要区分。(LC2) 证明上述条件下除以 $N$ 的库仑余量沿全整数收敛到正数，未确认拟合数值。经典问题的逐点数最小构型分类仍未解决。

**库仑与对数的直接近邻。** [OX] 第 1–4 页定理 1–3 已陈述球面库仑精确极小组的全局六邻容差二分及正线性余量，包括共用编号的弧、弦版本。其第 2 页明确保留 $R_N/N$ 收敛问题。[LE] 第 2–3 页定理 1 给出对数核更强的正余量极限（无序对，按本文约定应乘二）。该文定义 2.1.4、命题 2.1.6 及推论 6.3.1 还给出截断面应变和非六度点上界。配合 [E] 第 7 页定理 2.2、2.4 的覆盖与分离，所有边长在格距单位有界，截断平方应变可恢复到全应变，弦弧相对误差为 $O(H^{-2})$，共圆歧义由 (GN1) 后的对角线比较处理。再接 [OK] 的几何结果即已可得对数的局部计数。本文不把这些结果作为独立增量，也不以库仑和对数两点否定 [RS] 的结论作为首次反例。对 [OX] 与 [LE] 仅按公开陈述比较，未借其极限证明或代码。圆网取整的先行另见 VL1。

[GR] 开放问题 7.1 专问库仑及对数极小组的非正六边形邻域数是否为 $\sqrt N$ 阶。在 (LB1) 下，(BC) 之后的计数在固定小容差时给肯定回答，在随 $N$ 收紧的容差时给否定回答，两者区别见 (GN6)。开放问题 7.2 问临界余项能否降为 $O(N\log N)$ 或 [BHS] 第 14 页猜想 5 的 $O(1)$。二维的 (BC) 在同一前提下同时否定这两种精度，不影响该猜想中两项系数的识别。没有对八维、二十四维余项作同样断言。[SS] 第 6 页的另一问由 F1–F6 无条件处理。

[CH] 定理 A、B 在对数核已给出分离近优组的非六度点数下界 $cN^{1/4}/\sqrt{\log N}$，以及从预言的线性项起算的余量下界 $c\sqrt N-C$ 和上界 $C\sqrt N\log N$。[LE] 的极限已去掉上界中的对数。本文的试探组另有全指数用途，未主张同样的有理点或计算时间保证。

[OK] 定理 5、9.7 及推论 9.8 已在高斯前提下给出二维球面 $2< s<3$ 的三项展开，不能把 A8 在该范围逐固定指数的 $o(N^2)$ 次项计作新结论。A8 的一般维数及不要求格形前提的论证另计。[OK] §2.5 划出 $s\le2$ 的边界。本文要处理的正是包括库仑、对数、临界和负指数在内的长程区域。几何计数采用 [OK] G 部分，那里还有比 (GN6) 更精确的容差估计。高斯比较和分层网格分别使用其 L 和 R 部分的思路。主要新增的步骤是把分层网格变为精确等面积小区，控制真实小区的长程求积误差、界面位移和所有格路径的一阶项，以及用球面正定性隔开小参数段。由此在这些核下得到计数所需的 $O(H)$ 应变界。(BC) 和 (BC2) 本身只确定阶。LC 和 OR 才给出正幂上的系数和取向变分极限。它们通过密度搬运、整数修补和移点罚项，把 [OK] 的固定短程结果接到长程及临界核。这里的 $G_\kappa$ 是截去小高斯参数的核，$s=1$ 时即 $\operatorname{erfc}(\kappa r)/r$。

在 $s>2$，(BC2) 以对指数的一致性和近极小组的形状控制为重点。[OK] 已给 $s>2$ 的固定指数界面极限，此区间的系数存在本身应扣除。本文在该区间另给任意带标签组经几何删补读取取向的变分比较。$s=3$ 时连续延拓项本身和正余量同阶，它们相加后的符号不能仅由 (BC2) 决定。


**界面与缺陷的位置。** [OK] 第 9 页定理 2 及 §§9.6–9.7 已对较短程的逆幂给出晶界定律及其屏蔽版本。第 15 页定理 5.1 的旋转跳跃控制及第 35 页命题 10.1 中非六度顶点极限的两个界适用于给定应变的序列。§11 问题 3 进一步问缺陷沿界面的分布，问题 5 分开讨论逆平方与库仑的长程障碍。本文沿用 [OK] 的取向和带形能定义。新比较从球面的整场泛函回到每个法向、每个转角的界面密度，包含 $s\le2$，再用逐壳加权压力消去与球增长，给出各类缺陷和跳跃集的测度关系。DC1、DC4 的插值和增长几何借鉴 [OK] O.2、O.6。改进下界时必须以非六度点启动切口，直接按应变大的面计数会丢失一个对数因子。

[TV] §VI 第 1 项提出由其公式 (13) 预言的位错位置和方向。[BS] 第 3 页的模型估计讨论特定链中额外位错的数量。(TL2) 排除了用固定有限条有界长度曲线在趋零管宽内捕获除低阶外全部配位缺陷的情形。这里既未把任一配位缺陷等同于整个位错，也未判定有限分辨率观察下的某条链是否符合这些数值。ST 在此只给双侧同阶，(RS1)–(RS2) 另行求出小角首系数。

[OK] §11 问题 2 区分经粒子证明和连续证明，并问可见晶界长度的精确增长。命题 5.5 已经给出任意容许场的角度尾与长度乘积下界和正的 $\limsup\sqrt t\,\ell_V(t)$ 下界，命题 5.4 已有层级构造。有限值分割比较及随机取整参看该文 §7.5–7.6、A.6 及 [LE] 第 4.5 节。这里 CF 的方块判据是平面 BV 椭圆性在协变纯跳场上的应用和反向检验。VL 用全局极小性研究每个角阈值。实际界面密度满足判据的证明仍经粒子。对实际密度还没有长度的精确增长律。

[RS] 第 658 页猜想 4.1 在 $0< p<2$ 的最大距离幂和上，预测格项后是 $C_pN^{-p/2}+O(N^{-1-p/2})$。本文在上述前提下得到无序对的首个修正为 $-\tfrac12(b/(4\pi))^{(1-p)/2} I_{-p}N^{(1-p)/2}$，其量级大了 $\sqrt N$ 倍。否定原余项的幂阶只需 (BC)，NG 另外确定系数存在。球冠均方的系数是同一极值经恒等式换算，不能另算独立突破。

[OK] O.1、O.8 已有弦距型协变跳跃能的闭性与取到。CF1 的平面条件沿用 BV 椭圆性，欧氏试验与基本定义见 [CFI] (2.4) 和引理 3.1。VL1 的分层估计和 VL3 的整段及余段分解也有直接方法先例，见 [LE] 引理 4.5.10–11、式 (141) 及式 (147) 前的估计。这里的新用途是从极小性约束所有小角阈值，再以定长流的运输差严格排除模型极小场的纯平方根阶。FD1–3 把取整重新用于有面内梯度的向量值函数。[CFI] 第 14 页明确指出该文的幂律方法没有覆盖各向异性近线性对数情形。这里使用的拟凸体项下界、胞元公式、分片仿射密度分别来自 [CFI] 与 [DEN]，没有把这些输入另计为本文结果。

### 经典晶界系数与现代的变分题面

[SR49] 的信（第 692 页，式 (1) 及后段）以简立方对称边界的最低能阵列为出发点，认为对数系数由小应变区决定。[RS50] 第 275–276 页 §§1–2，式 (1)–(6) 及式 (6) 页脚给出二维截面、方位因子、两个位错族及立方修正。第 279 页 §4 讨论等间距假设，第 286 页脚注 24 明确指出一般方位的阵列不平衡，预期微调及界面稍弯并不显著影响能量。两文的物理预言是本问题的历史来由。它们没有写出今日的可容许类、极限次序或反幂粒子条带。本文比较的是允许自由极小化以后该首项能否保持。对数后的芯常数和有限点最优阵列只在 GW 指定的单族模型中求出。一般非零特殊错角处的尖点和三维位错网络不在结论之内。

[LL] 第 3–4 页的第一量子化只规定非零环量的长度下界。其定理 1 与下界部分、[FGS] 定理 2.6 以及 (2.5) 已有同阶结论。后者的 (H2) 改为方格条件，文中陈述了整个极限泛函。[GT] 第 1 页式 (1) 后明问非线性模型的两常数能否匹配。该处概述省略了可容许类的细节，正能量分母应按转角绝对值乘对数绝对值理解。RN4–5 按 [LL] 原始参数处理这一问题，角度与能量换算均显式给出。用 (RN3) 回答带格的直界面问题。与 [FGS] 原文配合时，仅在 RN6 所列额外假定下识别密度。RN6 对照的经典方位公式用带格问题，不能由仅有长度下界的 (RN4) 替代。

精确系数本身在多种模型中已有证明。[GiT] 第 13–15 页定理 3.3、式 (3.15)、(3.17) 在离散三角格模型中给定一对位错墙及其分布。[GT] 第 2 页及定理 2.1 以 Volterra 位错相互作用及同一 Burgers 矢量为前提，已允许位错不等距且不共线。[ScT] §1 及式 (24)、(26)、注 3 在有两个等长单位生成元及 $0<\tau<\lambda$ 的条件下作半离散试探，方格已有同一方位形状。[CS] 推论 4.2 已对滑移面上的一维非局部问题给出含精确系数的结论。[CCGM26] 命题 4.4(ii)（另见 [CCGM] 命题 2.5(iv)）已在相场界面模型中给出 $g_\lambda^*(R',R)/(s|\log s|)\to\ell/2$，其中 $s=|R'-R|\downarrow0$ 为矩阵欧氏距离，$\ell$ 见其 (1.8)。二维转角差为 $\theta$ 时 $s=2\sqrt2|\sin(\theta/2)|$，故该模型按 $|\theta\log|\theta||$ 计的系数为 $\ell/\sqrt2$。这项比较不用于本文粒子能的系数推导。上述各自已有的常数、角度因子和显式构造均应扣除。这里在非线性场问题中允许任意带芯集与相容环量，在另一端的点组问题中连参考格和位错都不预设。

[OK] 第 37 页 §11 问题 1 直接问了自由粒子条带的角度商、模量和方位。RU–RS 回答这些部分，也处理球面能量的实际极限密度，包括长程段。只是由位错能作几何分解不足以给这些下界。核心在于任意条带的全局标架、同一极限应变上原格和倒格两类二阶能的恢复、以及按冻结中性团的原始质量一次性结算，使几乎全部对数尺度都保留最优弹性系数。RD 将足够陡的反幂另从几何余项直接处理。RN 与此共享的是多尺度下界，既不依赖固定短程的球面极限，也不从球面系数倒推非线性模型。

[Gin1] 定理 1.1 和 [Gin2] 定理 1.1 各有临界尺度的应变梯度塑性极限，前者处理线性化能和弱分离问题，后者用非线性混合增长。LCX 的比较对象限于 [LL] 的长度量子化、可选择的付费芯区和原双边约束。不能把临界极限的一般机制视作这里首次提出。

周期直墙的物理判断早于 [GT] 很久。[GPPS] 第 3 页图 2 后已有等距垂直墙最低能的说法，[APN] 的两位错圆柱计算给出相应特殊情形，[FPS] 第 21–22 页定理 4.2 在一维界面上证明均匀分布。GW 所需排除的竞争者还可任意横移。与 [GT] 定理 2.1 的首项不同，精确到 $-N\log N$ 的下界不留线性于 $N$ 的损失。这里仅据上述原件主张闭合具体题面，不把 1949 年提出的阵列图案直接记作当时已经明确提出的完整非线性变分问题。

### 设计、求积和采样的区别

[Sam] 第 1–3 页已有固定维设计线性规划的量级比较。[Sal] 定理 A 确定的是维数与强度同比增长时的指数。DP2–6 所求的是固定维下完整设计规划的首常数和近极值轮廓。码侧首项可由 [CoS] 的一般结果推出。具体地，对 $C=2kS^d$，用该文定理 3.1、3.8 的 $A'=\vartheta'$。第 23–24 页的连续核上界由旋转平均，取 $h=1+K$，反向取 $K=h/h_0-1$，恰给 $C(k)$。固定 $\eta>0$，取 $\epsilon=\eta/(1+\eta)$，用命题 5.3 及定义 1.2 的网格公理，得
$$
       A'(C)\le C(k)\le A'(C(\epsilon))\le A'((1+\eta)C).
$$
最后用到 $(1+\eta)C(\epsilon)\subset ((1+\eta)C)(\eta)$，单参数表示邻域。球面是闭切球的 Lipschitz 像。由其定理 1.3、5.7 及引理 5.8，距离二的欧氏密度界为 $2^{-d} B_d$。先取 $k\to\infty$ 后取 $\eta\downarrow0$，即得码侧极限。因此不把它作为独立新增结论。

[Br11] 第 5–6 页提出等权球冠均方根偏差的极限问题，猜想 4 给出二维数值。[BiB] §§5.2–5.3、表 1 列出二维、八维及二十四维数值。三个等权常数在负幂能量首项下经恒等式换算即得，应扣除前文所列已有负幂结果。QS 中再允许非负任意权重、给出达界刚性，并处理全部超临界光滑度。$1/\sum_i w_i^2$ 已见 [BW] 式 (4)–(8) 的加权线性规划。[Q] 表 1 对若干具体点组的强度给数值估计，QS6 对库仑达每个严格小于二的阶。这里没有把数值估计当作待证上限。

[GLLW] 定理 1.3 和推论 1.4 已确定临界对数情形的阶。首项上界也有捷径。对 [GS] 式 (54) 的等积小直径分层抽样，逐阶按球谐向量的方差求和，高阶以对角项控制，低阶再乘 $C(l N^{-1/d})^2$（加法公式求导给向量梯度平方和 $\lambda_l n_l$）。故 $l\le N^{1/d}$ 总和只有 $O(N^{-1}L^{-q})$，余部的对角和给出 (QL1) 的等权上界。又在 [CDKU] 推论 12 证明最后的估计中，取 $m=\lfloor N/\sqrt{\log N}\rfloor$。按重数排列的嵌入奇异值 $\sigma_m$ 有 $\sigma_m^2=O(m^{-1}(\log m)^{-q})$，$\sum_{k>m}\sigma_k^2\sim C_d L^{1-q}/(q-1)$。代入即给采样首项上界。这两项都不另计。

(QL3) 本身即 [KV] 命题 3 的高斯情形。临界首项的秩机制已有先例，带符号权次项的难点在于近乎取等能否排除极端相消。QL5–6 通过上三角算子和固定尺度卷积处理这个问题。QL8 再将有限部传给整个低频子空间。

### 算法问题的精度

[Sm] 第二版第 9 页问题 7，式 (3) 是真实最小对数能上方 $c\log N$ 的误差。不限制实常数的单位成本实数机已有 [Adv] 第 8 页定理 6.1 等所述建议编码，SM 要求没有这个输入。[Kab] 命题 3.1、定理 4.3、推论 4.4 对未松弛构造在其前提下给出基准加正的 $N^{2/3}$ 阶修正，生成成本也低得多。[CH] 定理 B 及附录 D 已给 $O(\sqrt N\log N)$ 的可计算界。[LE] 定理 1、命题 5.1.1 已能从有限图样在存在性意义逼近曲率系数，没有在该处给出共同多项式位时间的结论。在对数能问题中，SM、SG 把精度提升至真差 $o(\sqrt N)$，付出很大的多项式次数，并要求所列晶体输入。SC 不需要这些输入，在固定精度下用次指数成本。两条都未在同一算法中得到 Smale 指定的误差和多项式时间。

### 球面涡旋、零点堆积与自旋

[Dod] 第 3–4 页式 (2.5)–(2.6) 的立体坐标截面给 AB1 的同一商。单位二旋量表示在这张图就是分母 $(1+|z|^2)^{N/2}$，整体乘数和长度单位不影响四次与二次平方的比。固定形状后，调整振幅使每涡旋的无量纲能为 $-1/(2\beta_A)$。所以以 $B_N$ 表示 (AB1) 的下确界，相对平面三角态的每涡旋代价恰为
$$
               \frac{B_N-b_\triangle}{2B_N b_\triangle}.
$$

[Dod] 第 8 页对受对称性限制的数值基态曾外推到高于平面的值。[DM]（1996 年预印本，1997 年刊行）第 8 页 §IV.A 末则提出允许位错时相对平面有 “correction proportional to $N^{-1/2}$ due to the core energies of the dislocations”，同页 §IV.B 式 (4.19) 写出所用商。这里的球面结论核定的是该幂阶及双符号配位缺陷数。没有证明比例系数存在，未将全部代价识别为芯能，也没有把每对正负缺陷唯一配对。[SHC] 式 (5)、(6)、(8) 及图 4–5 有同一商的现代数值计算，磁通数记为 $N_v$。对球面问题这几种计算均未给全局极小者双边界。

[Hed] 第 23 页猜想 7.1.2 原文为 “The equilateral triangular lattice is optimal for β-exponent planar zero packing for each positive β.” 同页已说明它强于 Abrikosov 当年的实际主张。HB 反驳的正是这句的全称量词。[Chg] 在 (G) 假设下由定理 5.11 于 (5.30) 之后给出指数二的平面常数，[Tit] §1 式 (1) 已给固定幂下紧曲面零点堆积趋于平面值的定量结论，幂二时误差界为 $O(N^{-1/24})$。取幂二并消去振幅有
$\rho_{N,2}(S)=1-1/B_N$。故 AB、AH 的增量在球面是正的尖锐修正阶和真实涡旋结论，在平面是一个非退化指数区间。AH 的径向非线性不属于 [Chg] 定理 6.4 的强度二次相关乘子扰动。[GZ] 第 13 页明确讨论纯态中最大熵一般未知的问题。这里仅据该页的问题作比较，不据其引述判断何种零点排列是原猜测，也不作首提归属。AW 限于二附近的 Rényi 参数。

[HX] 问题 6.1.1 对单个指数积分及上确界问渐近行为或极限。[TiS] §§6–7、[TiC] §6 已分别给出问题 7.1.6 的肯定回答与相配的覆盖界，两稿也用固定丛变分、相位平均与峰截面。XG1–4 给出此处所需的版本。XG5–7 的比较对象是单个积分的对数范数，同时处理全部有限正幂与无穷端点。[TiB] 式 (1)–(2) 另有标准球面二次幂的直接比较。以该文平方 Bombieri 常数 $c_N$ 归一后的 $d_N=(N+1)e^{-N}/c_N$ 恰为 $\Theta_{N,2}^{-1}$。这是由于球面上线性因子模的对数按均值归零后，(2) 中两个对数的差成为负的对数指数积分。于是 $\log d_N=-2h_N(2)$，其跨次数误差为 $O(n^{-1/9}(1+\log n))$，$n=\min(m,N)$。XG7 对任意两张固定曲面、$p\ge p_0>0$ 直至无穷给出 $O(n^{-1/5})$。这里不把先行的分离、覆盖、[Tit] 的比值极限或 [TiB] 的球面幂二极限计入新结论。

### 磁场的三种量词

[AS] 第 7 页末个开放问题问 “Can anything else be said when b is fixed and does not tend to 1 and can f (b) then be better characterized?”。上文 (GB4) 回答其中的密度问题，范围是一的一个固定左邻域。按同页的能级问题，GB4 还区分了严格占据与有限精度截断。[Ma] §8.1 式 (8.3)–(8.4) 已写出 (GB8) 中 $c_n$ 的级数（升阶约定差单位模相位），以及常数 $C_\triangle=2\pi\kappa_\triangle/b_\triangle^3$。这也正是将 (GF17) 按 (GB4) 换回后负三次项系数的绝对值。本文另证尾和的匹配指数率与截断阈值。[FK] 定理 2.11、2.12 中接近一的渐近比较与平面最低能级的锐值合用可识别 $g(b)/(1-b)^2$ 的极限。[ShL] 定理 4.1、5.1 有平面最低能级的线性费用控制。[ShF] 定理 2.1 已在均匀内场、方形磁环面增大且 $b$ 趋一时给出近极小者的典型窗口结论。[DFS] 定理 1.1 的单晶选择属快转凝聚体的谐陷阱问题。这里由 GF、GB 保持 $b$ 固定，极小密度等于包含全部能级的解析分支，对所有周期磁通用同一个参数区间。

[Ma] 第 22–23 页定理 7.3 在固定有限材料参数、磁感应场也参与变分的 Gibbs 模型中，已声称充分接近上临界场时优化后的单通量分支精确取等，并分类周期及相应平稳等号。其 §6 的不变扰动估计是重要近邻。该阈值依赖材料参数，本文没有推断其有一致极限。GB1 使用磁平移对偶格与镜像对称消去低频的一次变分，给出固定内场的独立论证。GB3 另在有界样品上令材料参数趋无穷，固定外场与临界尺度之比。对 [HK] 第 3 页所问的涡旋详细分布，它给出上述区间内的局部极限而不控制每个中心。[CK] §1.2–1.3 涉及固定比例及体能，在小 $b$ 给出内部涡旋存在性。这里未覆盖从接近一延伸到小 $b$ 的整个区间。

### 磁涡旋的合并与分离

**平面全局极小化的题面。** 只比较 [CJ] 第 5 页备注 1.2 明文写出的变分问题，其中关于线性稳定区的条件是

> the equivariant solution solves problem (1.16) for all parameter values for which it is linearly stable, and that no minimizer exists whenever the equivariant solution is linearly unstable.

只按该备注的题面判断覆盖范围，历史首提及更强版本的原始归属均不作主张。采用与 [CJ] (2.1) 平方分解和 [Mu1] (1.1) 一致的系数，取长度单位使 $\epsilon=1$。须注意 [CJ] 公开稿 (1.9) 中单个 $F_{12}^2$ 前的系数印为 $\epsilon^2/4$，与 (2.1) 展开和 (5.16)–(5.18) 所用 $\epsilon^2/2$ 不同。两处系数不可同时成立。JT1 的参数范围始终按明确写出的能量。

[GuS] 定理 1 对整数 $|n|\ge2$ 在 $\ell<1$ 和 $\ell>1$ 两侧分别给出线性稳定和不稳定，对 $|n|=1$ 给出全耦合稳定性。这里需要在固定绕数内比较相距任意远、拓扑局部拆分任意、未经对称约束的场。即便得到正的线性谱隙，仍未据此排除劈裂、非等变竞争者以及相同能量的另一支。反过来，等变解的负方向本身也不推出整个类上无极小者。一型全平面结论已有 [ErI]。JT2–JT4 重证第一子句的一型高绕数部分，并给全体极小者的分类。配合先行的单绕数结论、JT1 的平方分解及 JM5 的临界构造，可覆盖上述第一子句。对于第二子句，JR 处理 $|n|\ge2$、$1<\ell<1+\epsilon_{|n|}$，且给出全类下确界和低能驻点排除。[WW] 第 1 页、第 4–5 页定义 1.1、1.2、定理 1.1 在 $\ell>1$ 充分近一时，所假定的非平凡最低能量极小者还须在不同度数的极小者之间具有最低能量。这一附加比较不能排除固定高度数内的取到。另一方面，[CJ] 备注 1.2 转述已有充分大耦合结果，本文不使用这一转述作证明输入。JR 未覆盖一般二型耦合，度数一致的极小者结论见 JU 和 JH。

[MuR] 定理 A 在径向类内处理各耦合和度数的解唯一性。[Mu1] 定理 A 给出度一的完整全局极小性和轴对称性。对光滑场且模属于该稿第 7 节的 $\mathcal P$，该稿引理 3.4 给出电流和磁场的下界。先用定理 4.1 从正总度中保留一个正单位，再用定理 7.1 对总度恰为一的赋值重排，按推论 7.2 证明中的径向能识别，已可下界于度一的极小值。这个比较不计入本文增量，亦未把原作的度一逼近论证直接用在高度数上。JT3 始终保留总度 $n$。[AvS] 定理 1.1–1.2 对大磁通的径向极小者给出弦张力与界面分析。一型时 JT 说明全局极小者也必属于该类。JT5 同时给出 [CJ] 备注 1.3、1.7 涉及的度数单调与各同伦类取到条件。这里的比较仅限静态极小性。 平面一型各度的先行结果及其归一化见第一卷 JT1 对 [ErI] 的说明。

**稳定临界点与极小者。** [CJ] 备注 1.2 第 5 页给出固定同伦类的**全局极小化**问题。按 (JT1) 的归一化，二型侧要对所有 $\ell>1$ 和每个整数 $|n|\ge2$ 排除取到。全二型的一般情形仍待证明。即使填完此项，也仍需区分更强的**稳定临界点**问题。[RiB] 第 79 页猜想 2.3 与第 89 页定理 2.10 明确区分这两者。

[Ri] 能量为 (JT1) 的两倍，$\ell=2/\epsilon^2$。该稿第 2 页定理 I.1 已有大耦合的无极小者结论。第 3 页推论 I.1 式 (I.2) 明载 “depending on N”，第 27 页定理 I.1 证明写明 “for any given N > 1”。据此先扣除每个固定度的大耦合结论。JH 所给的是同一个阈值适用于所有高度数，证明需要控制同时趋于无穷的绕数与耦合。这里页码仅指 59 页的作者稿。

[GSd] 式 (25)、引理 7 式 (84) 及第 4.2 节已有固定二型耦合、有限数目同号单核乘积的正相互作用首项，量级为 $e^{-d}/\sqrt d$。其耦合为 $s/2$。这里不重复主张该首项，JZ2 直接对没有预设乘积结构的极小者剪切。JU 则须在绕数任意变化且 $s\downarrow1$ 时控制磁项和标量项的相消。[WW] 定理 1.1 的最低能量者还要求跨不同绕数比较，不能单独排除每个高绕数内的极小者。 对 [TW] 的非径向混号构造，本稿只记录原文内容。该文定理 1.1 将参数限于 $\lambda>1/2$。按能量 (1.3) 应取 $s=2\lambda$，磁能项的二变分为 $-\Delta+\nabla\nabla\cdot$。但按第 1 页标量旋度的印法，(1.2) 的磁二阶项与此相反，第 6 页 (2.7) 的系数亦与 (1.1) 有异。因此不以这篇稿件证明本归一化下的混号存在性，也没有根据该差异判定其构造无效。

**圆球和自对偶极限。** [Man] 第 10 页式 (4.3) 后的预期是去掉耦合因子的正积分随相对位置变化，在充分分离时最小、重合时最大。JM 不预设二体可加性，得到 JM1 所述凸函数的比较和严格凸时逼近两端的完整条件。在球面上，JM5 给出重合的上端。相反的分散方向在平均模方很小时与 AB 的全纯问题相邻。JS 针对完整的一型能量，球面极小者由一族同心球冠的等周等号识别。特别地，单点重合并非指冻结联络下的点排斥。在同一度数下，固定内场的四次能、参与优化的内场以及自对偶解集合上的四次能，允许的场形并不相同。

[Dut] 第 2.4.1 节假设 2.4.4 前明示仍须优化磁通数，备注 2.5.19 讨论六角形状。[Luk] 第 V–VI 节把退化涡旋态的选择写在全部自对偶解上。只取 Ginzburg–Landau 项，用该文 $\gamma_L=\kappa^2-1/2$、$h_0=2\kappa^2 h$、$h_{c2}=1+2\gamma_L$，则
$$
 (h_0-h_{c2})\langle\rho\rangle+\gamma_L\langle\rho^2\rangle
            =2\gamma_L\langle\rho^2/2-\eta\rho\rangle .
$$
BP 的 $\lambda=1/(2\kappa^2)$ 与 JT 的 $\ell$ 互为倒数，JT 的平面坐标乘以 $1/\sqrt{2\lambda}$ 即为 BP 的物理坐标。自对偶处由此把曲率 $(1-\rho)/2$ 换成 $1-\rho$。[DeS] (1.19) 在闭曲面模空间所取正号势为 $\tfrac18\int(1-\rho)^2$，固定面积和通量时 $\langle\rho\rangle$ 已定。BP1 在平直环面允许胞形变化时给其小正密度的极小值，适用于全部通量，未处理指定不相合胞的取等图案。对 [Ma] 定理 7.3，固定有限材料参数的范围须先扣除，BP 另给跨过退化尺度的一致估计及自对偶约束下的选择。

## 参考文献

[Ab57] A. A. Abrikosov. On the magnetic properties of superconductors of the second group. Soviet Physics JETP 5 (1957), 1174–1182. https://www.jetp.ras.ru/cgi-bin/dn/e_005_06_1174.pdf

[Adv] GPT5.6 Sol Pro, prompted by Spyridon Champeris Tsaniras. Exact-Real Advice and Smale’s Seventh Problem. A Formal Construction in the Unrestricted BSS Model. Zenodo 21508144, 23 July 2026. https://zenodo.org/records/21508144/files/Exact_Real_Advice_and_Smales_Seventh_Problem.pdf

[AF] R. Alicandro, M. Focardi. Variational approximation of free-discontinuity energies with linear growth. https://people.dimai.unifi.it/focardi/finale.pdf

[AIM] American Institute of Mathematics. Minimal energy problems with Riesz potentials, §3, Problem 3.1. http://aimpl.org/energyrieszV/3/

[AmB] L. Ambrosio. Variational problems in SBV. MIT LIDS-P-1833 (1988). https://dspace.mit.edu/server/api/core/bitstreams/09df70fd-014e-4d14-a771-2e25d62c0594/content

[APN] A. Amir, J. Paulose, D. R. Nelson. Theory of interacting dislocations on cylinders. https://arxiv.org/pdf/1301.4226v1

[AS] A. Aftalion, S. Serfaty. Lowest Landau level approach in superconductivity for the Abrikosov lattice close to Hc2. https://math.nyu.edu/~serfaty/glas9.pdf

[AvS] O. Avadanei, W. Schlag. Rigorous analysis of giant magnetic vortex strings. https://arxiv.org/pdf/2609.19411v1

[B] J. S. Brauchart, P. D. Dragnev, E. B. Saff. Riesz external field problems on the hypersphere and optimal point separation. https://arxiv.org/pdf/1310.2765v1

[BHS] J. S. Brauchart, D. P. Hardin, E. B. Saff. The next-order term for optimal Riesz and logarithmic energy asymptotics on the sphere. https://arxiv.org/pdf/1202.4037v1

[BiB] D. Bilyk, J. S. Brauchart. On the lower bounds for the spherical cap discrepancy. https://arxiv.org/pdf/2502.15984v1

[Br11] J. S. Brauchart. Optimal discrete Riesz energy and discrepancy. https://arxiv.org/pdf/1103.3088v1

[BrF] E. H. Brandt. Properties of the Ideal Ginzburg-Landau Vortex Lattice. https://arxiv.org/pdf/cond-mat/0304237v1

[BS] A. R. Bausch et al. Grain Boundary Scars and Spherical Crystallography. https://arxiv.org/pdf/cond-mat/0303289v1

[BT] M. Bowick, A. Cacciuto, D. R. Nelson, A. Travesset. Crystalline Order on a Sphere and the Generalized Thomson Problem. https://arxiv.org/pdf/cond-mat/0206144v3

[BW] S. V. Borodachov, P. G. Boyvalenkov, P. D. Dragnev, D. P. Hardin, E. B. Saff, M. M. Stoyanova. Energy bounds for weighted spherical codes and designs via linear programming. https://arxiv.org/pdf/2403.07457v2

[C] H. Cohn, A. Kumar, S. D. Miller, D. Radchenko, M. Viazovska. Universal optimality of the E₈ and Leech lattices and interpolation formulas. https://arxiv.org/pdf/1902.05438v3

[CCGM] S. Conti, V. Crismale, A. Garroni, A. Malusa. A discrete approximation of sharp interface energies accounting for crystalline symmetry. https://arxiv.org/pdf/2612.34485v1

[CCGM26] S. Conti, V. Crismale, A. Garroni, A. Malusa. Phase-field approximation of sharp-interface energies accounting for lattice symmetry. https://arxiv.org/pdf/2601.07497v1

[CCH] A. Cohen, H. Cohn, M. Viazovska. The stealthiest particle configurations in 8 and 24 dimensions. https://arxiv.org/pdf/2609.03121v1

[CDKU] A. Chkifa, M. Dolbeault, D. Krieg, M. Ullrich. Constructive discretization and approximation in reproducing kernel Hilbert spaces. https://arxiv.org/pdf/2602.18719v1

[CFI] S. Conti, M. Focardi, F. Iurlano. Superlinear free-discontinuity models: relaxation and phase-field approximation. https://arxiv.org/pdf/2505.00852v3

[CG] M. Calef, W. Griffiths, A. Schulz, C. Fichtl, D. Hardin. Observed Asymptotic Differences in Energies of Stable and Minimal Point Configurations on S² and the Role of Defects. https://arxiv.org/pdf/1307.0409v2

[CGR] S. Conti, A. Garroni. Sharp rigidity estimates for incompatible fields as consequence of the Bourgain Brezis div-curl result. https://arxiv.org/pdf/2009.08384v1

[CH] J. Chandler. Near-optimal points on the sphere have a growing number of defects. https://doi.org/10.5281/zenodo.25401566

[Chg] Q. Cheng. The Abrikosov ratio in the lowest Landau level. Sharp values, rigidity, and stability. https://arxiv.org/pdf/2612.12459v1

[CJ] M. Czubak, R. L. Jerrard. Topological defects in the abelian Higgs model. https://arxiv.org/pdf/1210.2669v1

[CK] M. Correggi, A. Kachmar. Existence of bulk vortices in superconductors with strong magnetic fields. https://arxiv.org/pdf/2508.11299v3

[CoS] H. Cohn, A. Salmon. Sphere packing bounds via rescaling. https://arxiv.org/pdf/2108.10936v1

[CS] V. Corica, F. Santilli. Non-local interfacial energies in grain boundaries via Dirichlet-to-Neumann map and energetic scaling. https://arxiv.org/pdf/2610.35133v1

[DEN] S. Conti, M. Focardi, F. Iurlano. Approximation of SBV functions with possibly infinite jump set. https://arxiv.org/pdf/2309.16557v1

[DeS] S. Demoulini, D. Stuart. Adiabatic limit and the slow motion of vortices in a Chern–Simons–Schrödinger system. https://arxiv.org/pdf/0905.0998v2

[DFS] G. Di Fratta, V. V. Slastikov. Vortex crystallization in rapidly rotating Bose–Einstein condensates I. Single-crystal selection and bulk vortex density. https://arxiv.org/pdf/2612.25476v1

[DM] M. J. W. Dodgson, M. A. Moore. Vortices in a thin film superconductor with a spherical geometry. https://arxiv.org/pdf/cond-mat/9512123v2

[Dod] M. J. W. Dodgson. Investigation on the ground states of a model thin film superconductor on a sphere. https://arxiv.org/pdf/cond-mat/9512124v1

[Dut] M. Dutour. Bifurcation vers l’état d’Abrikosov et diagramme de phase. https://arxiv.org/pdf/math-ph/9912011v3

[E] U. Etayo. Elliptic Fekete points. Separation, Riesz energies, and polynomial conditioning. https://arxiv.org/pdf/2610.41660v1

[EN] L. Eriksson. The negative Riesz second term on spheres and spherical cap discrepancy. https://airr.science/papers/ARR-2026-6S2H145PVK8QN98Y/ARR-2026-6S2H145PVK8QN98Y-v1.pdf

[ErI] Lluis Eriksson. Global minimality and rigidity of planar type-I vortices in every degree. AIRR v2, 27 December 2026. https://airr.science/papers/ARR-2026-6P3ND99XHZ8X7VZB/ARR-2026-6P3ND99XHZ8X7VZB-v2.pdf

[FGS] M. Fortuna, A. Garroni, E. Spadaro. On the Read-Shockley energy for grain boundaries in poly-crystals. 公式与定理编号按预印稿. https://arxiv.org/pdf/2306.07742v1

[FH] S. Fournais, B. Helffer. Bulk superconductivity in Type II superconductors near the second critical field. https://ems.press/content/serial-article-files/31715

[FK] S. Fournais, A. Kachmar. The ground state energy of the three dimensional Ginzburg–Landau functional. Part I. https://arxiv.org/pdf/1109.1287v1

[FPS] S. Fanzon, M. Ponsiglione, R. Scala. Uniform distribution of dislocations in Peierls–Nabarro models for semi-coherent interfaces. https://arxiv.org/pdf/1908.04222v2

[G00] P. M. Gruber. In many cases optimal configurations are almost regular hexagonal. https://www.dmg.tuwien.ac.at/gruber/gruber_arbeiten/hexagon.pdf

[GA] D. Galant, J. Gómez-Serrano, A. Kaneko, L. Kryvonos, L. Liehr, M. A. Taylor. Second order term of Riesz energy on sphere. https://raw.githubusercontent.com/lkryvono/RieszEnergy-2d-term/4fb647d11edabc796cdc163019f7753ef7531c72/Paper.pdf

[Gin1] J. Ginster. Plasticity as the Γ-limit of a two-dimensional dislocation energy. The critical regime without the assumption of well-separateness. https://arxiv.org/pdf/1805.12195v1

[Gin2] J. Ginster. Strain-gradient plasticity as the Γ-limit of a nonlinear dislocation energy with mixed growth. https://arxiv.org/pdf/1806.05067v1

[GiT] A. Giuliani, F. Theil. Long range order in atomistic models for solids. https://arxiv.org/pdf/1907.07923v3

[GL] D. Galant et al. Second order term of Riesz energy on sphere, Showcase.lean. https://raw.githubusercontent.com/lkryvono/RieszEnergy-2d-term/60dcb4a773442a81401b824a044716021fa6bf4b/Showcase.lean

[GLLW] J. Geng, Y. Ling, J. Li, H. Wang. Optimal quadrature errors and sampling numbers for Sobolev spaces with logarithmic perturbation on spheres. https://arxiv.org/pdf/2401.16199v1

[GO] D. Goel. Repelling Points’ Energy Correction Solved Beyond Spheres in Dimensions 2, 8 and 24. https://mathpreprints.org/UESTK.LMYMW/v3.pdf

[GPPS] M. G. D. Geers, R. H. J. Peerlings, M. A. Peletier, L. Scardia. Asymptotic behaviour of a pile-up of infinite walls of edge dislocations. https://arxiv.org/pdf/1205.1042v1

[GR] D. Goel. Gruber’s Hexagonal Conjecture Holds on Spheres and Fails on Disks. https://mathpreprints.org/DWBPH.KPUGR/v3.pdf

[GS] P. Grabner, T. Stepanyuk. Comparison of probabilistic and deterministic point sets. https://arxiv.org/pdf/1803.08901v1

[GSd] S. Gustafson, I. M. Sigal. Effective dynamics of magnetic vortices. 预印本第一版 https://arxiv.org/pdf/math/0312438v1

[GT] P. J. Grabner, F. Theil. Leading order asymptotics for non-local energies and the Read-Shockley law. https://arxiv.org/pdf/2509.12041v1

[GuS] S. Gustafson, I. M. Sigal. The stability of magnetic vortices. https://arxiv.org/pdf/math/9904158v1

[GZ] S. Gnutzmann, K. Życzkowski. Rényi–Wehrl entropies as measures of localization in phase space. https://arxiv.org/pdf/quant-ph/0106016v2

[H] D. P. Hardin, E. B. Saff, J. T. Whitehouse. Quasi-uniformity of minimal weighted energy points on compact metric spaces. https://arxiv.org/pdf/1104.2911v4

[Hed] H. Hedenmalm. Bloch functions, asymptotic variance, and geometric zero packing. https://arxiv.org/pdf/1602.03358v3

[HK] B. Helffer, A. Kachmar. The density of superconductivity in the bulk regime. https://arxiv.org/pdf/1609.08877v2

[HX] H. Hedenmalm, S.-Y. Xie. Exponential Green energies, quantization, and minimizers on compact Riemann surfaces. https://arxiv.org/pdf/2610.15004v2

[K] Kenta Kitamura (KitaKen1). Next-order Riesz and logarithmic energy on spheres of dimensions 2, 8 and 24. https://raw.githubusercontent.com/KitaKen1/riesz-energy-spheres/d539850b0e90165c6a51d5e01f88c71dce2f69ea/PDF/riesz-energy-spheres.pdf

[K96] J. Korevaar. Electrostatic fields due to distributions of electrons. Ann. Fac. Sci. Toulouse Math. (6), S5 (1996), 57–76. https://doi.org/10.5802/afst.849

[Kab] R. Kabra et al. A Linear-Time Construction on S² Achieving a Sublinear Energy Gap on Smale’s Seventh Problem. https://arxiv.org/pdf/2611.15783v1

[KS] A. B. J. Kuijlaars, E. B. Saff. Asymptotics for minimal discrete energy on the sphere. Trans. Amer. Math. Soc. 350 (1998), 523–538. https://www.math.vanderbilt.edu/saffeb/texts/159.pdf

[KV] D. Krieg, J. Vybíral. New lower bounds for the integration of periodic functions. https://arxiv.org/pdf/2302.02639v2

[L] T. Leblé. Logarithmic, Coulomb and Riesz energy of point processes. https://arxiv.org/pdf/1509.05253v1

[LE] C.-E. Lee. The next-order term of the logarithmic energy on the sphere is of the order square root of N. https://raw.githubusercontent.com/BennyNTHU/The-next-order-term-of-the-logarithmic-energy-on-the-sphere-is-of-the-order-square-root-of-N/6e07319882b48372054ad001989e6d8d7d86f230/The%20next-order%20term%20of%20the%20logarithmic%20energy%20on%20the%20sphere%20is%20of%20the%20order%20sqrt%20N.pdf

[LL] G. Lauteri, S. Luckhaus. An energy estimate for dislocation configurations and the emergence of Cosserat-type structures in metal plasticity. https://arxiv.org/pdf/1608.06155v2

[LR] D. Lee, A. Rose. Universal optimality of renormalized jellium energies for completely monotone interactions. https://arxiv.org/pdf/2612.24325v1

[Luk] I. Luk’yanchuk. Theory of superconductor with κ close to 1/√2. https://arxiv.org/pdf/cond-mat/0009030v1

[M] J. Marzo, A. Mas. Discrepancy of minimal Riesz energy points. https://arxiv.org/pdf/1907.04814v1

[Ma] Y. Ma. Triangular Abrikosov States near the Upper Critical Field. Revised 6 December 2026. https://zenodo.org/records/24890076

[Man] N. S. Manton. First Order Vortex Dynamics. https://arxiv.org/pdf/hep-th/9701027v1

[MiS] P. Mironescu. Les minimiseurs locaux pour l’équation de Ginzburg-Landau sont à symétrie radiale. C. R. Acad. Sci. Paris 323 (1996), 593–598. https://www.persee.fr/doc/cras_0764-4442_1996_num_323_6_25372

[MS] C. B. Muratov, T. M. Simon. Rigidity of the Abrikosov lattice. https://arxiv.org/pdf/2612.10083v1

[MSZ] S. Müller, L. Scardia, C. I. Zeppieri. Geometric rigidity for incompatible fields and an application to strain-gradient plasticity. https://cvgmt.sns.it/document/2424/

[Mu1] K. Murakami. Uniqueness and Axial Symmetry of Degree-One Minimizers for the Magnetic Ginzburg–Landau Energy. https://arxiv.org/pdf/2612.37158v1

[MuR] K. Murakami. Uniqueness of Axisymmetric Vortices in the Magnetic Ginzburg–Landau Equations. https://arxiv.org/pdf/2611.11360v1

[O] OpenAI. An atomic certificate for triangular-lattice universal optimality. https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf

[OK] D. O’Keeffe. The energetic cost of curvature in crystals. https://doi.org/10.5281/zenodo.25546552

[OT] OpenAI. Universal optimality of the triangular lattice. https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026/paper.pdf

[OX] N. Oxford. Defect rates and the Coulomb energy remainder on the sphere. https://raw.githubusercontent.com/nicholasoxford/thomson-defect-rates/a1373260b4dbaac912805a72a7b5062bc013f2d4/paper/defect-rates.pdf

[Q] J. S. Brauchart, E. B. Saff, I. H. Sloan, R. S. Womersley. QMC designs. Optimal order Quasi Monte Carlo integration schemes on the sphere. https://arxiv.org/pdf/1208.3267v1

[Ri] T. Rivière. Towards Jaffe and Taubes conjectures in the strongly repulsive limit. Manuscripta Mathematica 108 (2002), 217–273. [刊本](https://doi.org/10.1007/s002290200266)及[所据作者稿](https://people.math.ethz.ch/~triviere/pdf/pub/JATA2.ps)。页码为作者稿页码。

[RiB] T. Rivière. Ginzburg–Landau vortices: the static model. Séminaire Bourbaki, exposé 868, Astérisque 276 (2002), 73–103. https://www.numdam.org/item/SB_1999-2000__42__73_0.pdf

[RNS] S. Rota Nodari, S. Serfaty. Renormalized Energy Equidistribution and Local Charge Balance in 2D Coulomb Systems. https://arxiv.org/pdf/1307.3363v2

[RS] E. A. Rakhmanov, E. B. Saff, Y. M. Zhou. Minimal discrete energy on the sphere. https://www.intlpress.com/site/pub/files/_fulltext/journals/mrl/1994/0001/0006/MRL-1994-0001-0006-a003.pdf

[RS50] W. T. Read, W. Shockley. Dislocation Models of Crystal Grain Boundaries. Phys. Rev. 78 (1950), 275–289. DOI 10.1103/PhysRev.78.275, 原刊第 275–289 页，影印第 87–101 张. https://archive.org/details/sim_physical-review_1950-05-01_78_3/page/n86/mode/2up

[S] J. S. Brauchart, P. J. Grabner. Distributing many points on spheres. Minimal energy and designs. https://arxiv.org/pdf/1407.8282v2

[Sal] A. Salmon. The linear programming exponent of spherical designs. https://arxiv.org/pdf/2612.00830v1

[Sam] A. Samorodnitsky. On linear programming bounds for spherical codes and designs. https://arxiv.org/pdf/math/0203059v1

[ScT] L. Scardia, E. G. Tolotti. Read–Shockley formula for a general Bravais lattice in two dimensions. https://arxiv.org/pdf/2604.20287v1

[SHC] K. Sony, Y. He, C.-C. Chien. Approximate vortex lattices of atomic Fermi superfluid on a spherical surface. https://arxiv.org/pdf/2604.05216v2

[ShF] Shen Shuhe. Bulk crystallization for the full Gross–Pitaevskii and variable-field Ginzburg–Landau models. Applications of the local planar Abrikosov theorem. https://raw.githubusercontent.com/Antimony67/math-preprints/4fdce5a358b67f9103dba5a107612ad74a440ead/abrikosov-local-crystallization/applications.pdf

[ShL] Shen Shuhe. A linear energy-defect estimate for local Abrikosov crystallization. https://raw.githubusercontent.com/Antimony67/math-preprints/4fdce5a358b67f9103dba5a107612ad74a440ead/abrikosov-local-crystallization/quantitative.pdf

[ShR] Shen Shuhe. Critical Riesz energy and microscopic crystals on spheres. https://raw.githubusercontent.com/Antimony67/math-preprints/4fdce5a358b67f9103dba5a107612ad74a440ead/critical-spherical-riesz/paper.pdf

[SJ] P. Sjögren. On the regularity of the distribution of the Fekete points of a compact surface in $\mathbb R^n$. Ark. Mat. 11 (1973), 147–151. https://doi.org/10.1007/BF02388512

[Sm] S. Smale. Mathematical Problems for the Next Century. Second version (1998). https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf

[SR49] W. Shockley, W. T. Read. Quantitative Predictions from Dislocation Models of Crystal Grain Boundaries. Phys. Rev. 75 (1949), 692. DOI 10.1103/PhysRev.75.692, 原刊第 692 页，影印第 158 张. https://archive.org/details/sim_physical-review_1949-02-15_75_4/page/n157/mode/1up

[SS] E. Sandier, S. Serfaty. From the Ginzburg-Landau model to vortex lattice problems. https://arxiv.org/pdf/1011.4617v2

[SSi] S. Serfaty, joint work with E. Sandier. Vortex Patterns in Ginzburg-Landau Minimizers. 2009. https://math.nyu.edu/~serfaty/icmp-prague-serfaty.pdf

[STw] I. M. Sigal, T. Tzaneteas. Abrikosov Vortex Lattices at Weak Magnetic Fields. https://arxiv.org/pdf/1110.5987v1

[TiB] D. Titov. Uniform comparison of the sharp linear-factor Bombieri constants. https://github.com/DTitovAI/physics-commons-research/blob/f876340ee40ee11cad26160042547e43e3d65c48/pc-11582-bombieri-limit/proof.md

[TiC] D. Titov. Natural-scale covering for every exponential Green-energy minimizer. https://github.com/DTitovAI/physics-commons-research/blob/310c05f6525b6dc313ccbe29b50aba79c46973e5/pc-12332-green-covering/proof.md

[TiS] D. Titov. Natural-scale separation for every exponential Green-energy minimizer. https://github.com/DTitovAI/physics-commons-research/blob/9b773b092384bfbe350160c7855a006bca738a71/pc-12331-green-separation/proof.md

[Tit] D. Titov. The Gaussian discrepancy limit on compact Riemann surfaces. https://github.com/DTitovAI/physics-commons-research/blob/4090b70ae545c535734d41f155828fb67667dc21/pc-9136-planar-limit/proof.md

[TSw] T. Tzaneteas, I. M. Sigal. On Abrikosov Lattice Solutions of the Ginzburg-Landau Equations. https://arxiv.org/pdf/1112.1897v1

[TV] A. Travesset. The Ground State of a Large Number of Particles on a Frozen Topography. https://arxiv.org/pdf/cond-mat/0601586v1

[TW] F. Ting, J. Wei. Multi-vortex non-radial solutions to the magnetic Ginzburg–Landau equations. https://personal.math.ubc.ca/~jcwei/GL-cmp-final.pdf

[WW] J. Wei, Y. Wu. Local uniqueness of the magnetic Ginzburg–Landau equation. Journal of Elliptic and Parabolic Equations 6 (2020), 187–209. [所据作者稿](https://personal.math.ubc.ca/~jcwei/MagneticGL-2020-03-11.pdf)。
