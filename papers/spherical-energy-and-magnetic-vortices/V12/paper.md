# 第十二卷　文献对照与计算附录

## 弱耦合、局部应力与排型转变的文献定位

### 大绕数与弱耦合必须分开比较

DW、DY 取 $x=\sqrt{s}\to0$，$z=nx$。DW 对 $z\to0$ 允许有界绕数。DY 要求 $n\to\infty$，允许 $z$ 趋零、留在紧集或趋向无穷。所用非径向竞争者的极小性归约来自 Eriksson 的一型结果，见第一卷 JT 的来源核对。这里不另主张一型分类。

* A. Yung [§3，(3.16)–(3.19)](https://arxiv.org/pdf/hep-th/9906243) 已用标量的对数尾解释轻 Higgs 质量下的张力主量级。[Type I Abelian Higgs strings](https://arxiv.org/pdf/1812.08649) 的 $2.4/\ln(2/\beta)$ 是数值近似。DW1 的比较对象为对**全部**绕数一致的倒数张力，保留 $-\log\log(1/z)$、内核常数 $c_n$ 和外侧 Bessel 常数。对数尺度及硬核试组有前史。
* A. A. Penin 与 Q. Weller [2020](https://arxiv.org/pdf/2009.06640) 及 [2021，§2.2，(2.39)–(2.45)](https://arxiv.org/pdf/2105.12137) 已说明大绕数时的标量半扭结、边界层方程及张力修正。后一文 (2.42) 换号后即为 DY11，(2.44) 有与 DW2 一致的 $4/3$，该段结尾还明确指出 $n$ 达到 $1/\sqrt\lambda$ 量级时原展开失效。DW5 求此过渡区的整个自由边界函数。DY1 保留这个函数再求首修正，不能直接在 (2.44) 的余项中取常数。
* O. Avadanei、W. Schlag [定理 1.1–1.2，(1.15)–(1.17)](https://arxiv.org/pdf/2609.19411) 严格给出了轴对称大绕数的张力、界面位置和剖面渐近，估计在 $\beta\in(0,4)$ 的紧子区间上一致。区间下端不能由该一致性取到零。这里不宣称首次给出大绕数张力展开。

### 同一个界面常数

T. M. Mishonov [2015，(2)–(4)](https://arxiv.org/pdf/1502.07171) 已将强排斥凝聚体和极端一型超导壁联系起来，并引用其 1988、1990 年的工作。其常数 $B^*=2.056347\ldots$ 与本卷常数的精确关系是
$$
 B^*=2^{9/4}\int_{\mathbb R}(1-U')U'\,dt
     =2^{9/4}\int_{\mathbb R}U^2V^2\,dt
     =2^{1/4}\mathfrak S .
$$
这里引用 (2) 的单位斜率归一化，由 DY7 的对称性可取 $X=U$。第二等号对 $U(1-U')$ 求导积分，边项由 DY5 的高斯尾消失，末式由 DY12。常数的身份和前六位已有记录。DY7 给出可复算的严格包围，DY1–2 将它同时识别为联合极限的一致首修正及内核常数的高绕数极限。平面界面数值比较另见 [Osborn–Dorsey](https://arxiv.org/pdf/cond-mat/9411015)。一维解的分类见 [Aftalion–Sourdis，命题 1.1](https://arxiv.org/pdf/1509.08328) 及其所引先行工作。

### 阈值、窗口和排数

* DK 区分物质变量 $s$ 和 $x=\sqrt{s}$。取固定形状、优化伸缩再对形状取下确界直接给出普通凹性。需要单独证明的是在 $x\in[1,D]$ 上对所有次数及下包络共同成立的严格二次余量。它不决定二型中段的极小者。
* DR 使用单核径向序，原始不等式来源见 GuS。新增推论是能量对磁通的严格圆外比值、压低二阶矩及对两种局部积分作互卷积的消去。DP 依赖慢变场下同一解族，提出跨任意零集的压力定律，并在正子窗内估计连续应力、局部真实邻距和同一精度的三种读数。Bessel 尾、应力张量或孤立涡旋的存在性均不列作新结果。
* [Piacente、Peeters、Betouras](https://arxiv.org/pdf/cond-mat/0409548) 讨论受抛物势约束的屏蔽 Coulomb 点粒子多排模态与受迫振动。[Tkachenko、Sheridan、Misko](https://arxiv.org/pdf/1107.3980) 讨论环形单双排色散。[Galván-Moya、Misko、Peeters](https://arxiv.org/pdf/1406.2598) 讨论受限 Wigner 晶体排数依次变化。排数转变、纵横模耦合及离散傅里叶求谱均已有先例。DT–DL 固定材料，允许改变总次数和联络，先从连续场证明每个极小者的准确排型，再处理规范切片、变计数的精确共存、静态响应及其对不同次数的选择。DL1 的谱隙没有动力学解释。

**核对范围。** 另与旋转凝聚体的弹性形变问题 [Di Fratta–Slastikov II](https://arxiv.org/pdf/2612.37587) 区分。所查论文中未见同时给出以上量词和余项的同题定理。仅作所列版本和条件下的有限比对，不给出绝对优先权判断。

## 慢变场各章的先行结果和必要引用

2026 年 12 月 28 日按可回读版本核对。页码按所链 PDF 页序，刊页另注。下文的“原文”指先行文献明确陈述的内容，“推论”是此处做的换算或补出的一步推理。“未检到”仅限末节的范围。对公开预印本，记录其陈述及可见限制，不把整稿或未随文给出的程序视为已独立验证的前提。

| 对照稿 | 直接重合处 | 仍需本稿证明的环节 |
|---|---|---|
| 峰顶 | 下临界场附近按涡数分段、孤立非退化点放大后的二次约束、圆形硬核极限的最小二阶矩问题 | 固定材料长样品的首阈值和形变项、屏蔽作用的有限点组选择及有限样品共存 |
| 正则界面 | 有限换点、接触矩阵对偶、截胞面积下界、切格的求和公式 | 线性高度权、整行障碍、任意半平面堆积的锐界与严格有限比较 |
| 临界脊线 | 抛物约束下单链向错列双链的转变、磁条纹上涡链数变化 | 自由线密度下所有单位分离组的收益界、软势修正和真实零点的窗口极限 |
| 超临界体内 | O’Keeffe 的界面泛函、共形目标度量和缺陷计数，既有位错自能、临界应变梯度塑性和超临界低能尺度 | 完整磁场对这些理论的实现、可变系数与自由通量、弱起伏联合极限和真实配位数 |

### 一　共同上游和尺度

四稿均固定 $s=2\kappa^2>1$ 在 DH 的临界右邻域或大参数段，先定材料，再令物理尺寸 $L\to\infty$。体密度中的外场项为 $-HB$，$h_c=I_1(s)/(2\pi)$。应区分单核归一化、局域替换和多核降维三层依据。

* K. Murakami 的[径向稿定理 A](https://arxiv.org/pdf/2611.11360v1#page=3)、[命题 4.3](https://arxiv.org/pdf/2611.11360v1#page=22)和[度一全类稿定理 A](https://arxiv.org/pdf/2612.37158v1#page=6)分别涉及径向唯一性、径向 Hessian 及度一极小者的轴对称和唯一性。两篇均按 v1 预印本引用。全类结论的度数限制须保留。
* S. Gustafson 与 I. M. Sigal，[The Stability of Magnetic Vortices](https://doi.org/10.1007/PL00005526)，刊页 259 定理 1、[266、268–269](https://www.math.toronto.edu/sigal/publications/63.pdf#page=10)，给度一去规范和平移后的谱隙。用刊本的角模差矩阵，径向参数导数一环参照上项。两人的 [Effective Dynamics of Magnetic Vortices](https://arxiv.org/pdf/math/0312438v1#page=28) 引理 7 (84)、第 35–36 页证明，已有有限乘积核同号相斥的 $e^{-r}/\sqrt r$ 首项，此文 $s=2\lambda$。[Sigal–Tzaneteas 第 5 页定理 1](https://arxiv.org/pdf/1110.5987v1#page=5) 给固定格形的大距解。二体首项和固定格解都不提供变场多核的全类反向定位、逐项可微余量或界面阶精度。
* 本文使用第二、三卷的 DE、DU、DA、DG、DH，以及第五卷 DM 的局域比较。峰顶还用 DV 的临界以下分类，正则界面用 DM9 和 DN 的排除与分离，脊线另作变场比较，体内另用曲面方法。单核校勘及符号见第一卷 JT1 和第三卷 DA。下列同类模型只供对照。

### 二　峰顶成核

#### 1　强二型的第一临界场、分段和点组

[Sandier–Serfaty，Ginzburg-Landau Minimizers Near the First Critical Field Have Bounded Vorticity](https://doi.org/10.1007/s00526-002-0158-9)，[作者稿第 3–4 页](https://cims.nyu.edu/~serfaty/gl7.pdf#page=3)定理 1、2 将全局极小者放入有限涡量的比较类。更完整的分段和位置陈述见两人的[专著第 9、12 章](https://doi.org/10.1007/978-0-8176-4550-2)，可直接回读 S. Serfaty 的[作者综述第 7–10 页定理 1、2](https://cims.nyu.edu/~serfaty/icmp-prague-serfaty.pdf#page=7)与[讲义第 134 页 (9.26)–(9.27)](https://arxiv.org/pdf/1403.6860v4#page=134)。前者定理 1 明引专著和 Serfaty 1999 年两篇局部极小者论文。陈述如下。

固定有界区域、外加常场，令 $\epsilon=1/\kappa\downarrow0$。令 $(-\Delta+1)h_0=0$、边值为一，$\lambda_\Omega=(2\max |h_0-1|)^{-1}$，设 $h_0$ 只有一个非退化极小点 $p$。在所述窗口内，固定 $n$ 的场值序列满足
$$
 H_n=\lambda_\Omega|\log\epsilon|+
 (n-1)\lambda_\Omega\log\frac{|\log\epsilon|}{n}+O(1).
$$
按综述定理，在 $H_n< h_{\rm ex}< H_{n+1}$ 内有 $n$ 个度一涡旋。以 $\sqrt{h_{\rm ex}/n}$ 放大 $a_i-p$ 后，点位按
$$
 -\pi\sum_{i\ne j}\log |x_i-x_j|+\pi n\sum_i D^2h_0(p)[x_i,x_i]
$$
取极小。故首涡在孤立极值附近出现、连续的临界场序列、二次约束有限点组、再过渡到多涡连续平衡，都应给这一先例。这里没有从开区间陈述推定端点恰有两支。

另见 [Dos Santos 第 4–7 页定理 2、3](https://arxiv.org/pdf/1904.02381v1#page=6)及 [§10](https://arxiv.org/pdf/1904.02381v1#page=42)。快速周期性稀疏钉扎下已有多处极小点之间的涡数分配、两列临界场及分尺度的重整能。其结论含随小参数消失的误差。[Díaz-Vera–Román 第 5–6 页](https://arxiv.org/pdf/2410.22438v1#page=5)也研究非均匀材料的 Meissner 态和第一临界场。这些钉扎剖面进入材料项。[Tong–Wong §4 (4.1)–(4.3)](https://arxiv.org/pdf/1309.2644v2#page=12)已有磁源与 $B$ 的直接耦合，另同步改变标量势以保留自对偶方程。不同来源的非均匀性要分开。

**尺度核对。** 峰1 中改坐标 $x=Ly$、$A'(y)=LA(Ly)$ 后，动能不变，磁平方项、势项系数分别为 $1/(2L^2),sL^2/8$，磁源项为 $-H_t(Ly)B'(y)$。穿透长度与核尺度同步缩短。上述强二型定理保留单位穿透长度，放大前涡间距在其内，故出现对数作用。本稿物理间距 $R=2\log L-\frac32\log(2\log L)+O(1)$ 远超穿透长度，以 $K_0$ 的远尾选择。不能直接令 $\epsilon=1/L$ 互换两组阈值。峰1 计数还局限于指定内盘，全样品计数有额外边界条件。

#### 2　固定材料的钉扎和远尾相斥

还须引更接近本稿尺度的另一支工作。[Sigal–Ting](https://doi.org/10.1090/S1061-0022-04-00848-9)研究小而光滑的外势在临界点附近钉扎单核，[Ting](https://doi.org/10.1088/0951-7715/23/1/010)研究多核外势下的梯度流。可回读[单核摘要](https://api.openalex.org/works/W1586311207)、[多核摘要](https://api.openalex.org/works/W1971451911)。单核结论的改写见以下作者稿 §1.3。两篇未取得刊本全文，未用摘要断言高阶余项。

[Pakylak–Ting–Wei，Multi-Vortex Solutions to Ginzburg–Landau Equations with External Potential](https://doi.org/10.1007/s00205-011-0478-z)，[作者稿第 4–6 页](https://personal.math.ubc.ca/~jcwei/multivortex-final.pdf#page=4)、[第 8–9 页定理 2.1–2.3](https://personal.math.ubc.ca/~jcwei/multivortex-final.pdf#page=8)、[第 29–31 页引理 6.1 及 (96)–(111)](https://personal.math.ubc.ca/~jcwei/multivortex-final.pdf#page=29)是直接的方法先行。其 $s=2\lambda$，(8) 取整平面、无外加磁场、杂质项 $\frac12\int W(|\psi|^2-1)$。文中研究给定涡数的驻点，在严格局部极大附近钉扎多个同号二型涡旋。已同时出现单核与外势的卷积、二次阱、正的 $e^{-r}/\sqrt r$ 远尾、局部降维和对数间隔试排。故这些结构及“一个极大点可钉扎多个涡旋”本身都有明确出处。那里没有令涡数由 $-HB$ 的全局极小化决定。

引用其 (106)–(107) 时尤其要限范围。按第 30 页显示的 Taylor 余项直接积分，一般仅得 $O(\mu\nu^4(1+|z_j|^3))$。第 31 页 (109) 允许增长的中心范围，不能从上一步直接读出对该范围一致的 $O(\mu\nu^4)$。故这里只据此认定已采用的展开与构造，不据其余项证明本稿精度。

#### 3　首涡位移和磁矩项

已有单核一旦固定，刚性平移的磁源卷积就给出前三项。对于有界物理位移 $z$，局部截断的指数小误差略去，
$$
 \frac1{2\pi}\int B_1(u)h((z+u)/L)\,du
 =h(z/L)+\frac{m_2}{4L^2}\Delta h(z/L)
      +\frac{m_4}{64L^4}\Delta^2h(z/L)+O(L^{-6}).
$$
只用径向二、四阶张量平均。以 $Q=-D^2h(0)>0$、$g=\nabla\Delta h(0)$ 展开极大点，得 $z=m_2Q^{-1}g/(4L)+O(L^{-3})$，优化带来的卷积增益为 $m_2^2 g^\top Q^{-1}g/(32L^4)$。这说明刚核模型已预测 (峰2) 的位移首项和阈值中两项四阶量。全场还要把矩中心换成真实零点，并扣除同一外场下无涡背景的响应。未在所查公开稿核到 $\mathcal D(-JQx,-JQx)/2$ 的同一双 Hessian 差、严格正性、有限 $L$ 唯一首阈值及恰两种计数共存的合并定理。

#### 4　圆形硬核问题与五、六、七点

若 $Q=aI$，固定 $j$ 后先对平移极小化，硬核极限的主费用恰为 $a S_j/2$，其中
$$
 S_j=\min_{\operatorname{sep}X\ge1,\,\#X=j}\sum_{x\in X}|x-\bar x|^2 .
$$
这是原有的 penny-packing 问题，不能只与涡旋文献比较。

* [Graham–Sloane，Penny-Packing and Two-Dimensional Codes](https://www.math.ucsd.edu/~ronspubs/90_01_penny_packing.pdf)，第 1 页、[第 3 页图 2](https://www.math.ucsd.edu/~ronspubs/90_01_penny_packing.pdf#page=3)、[第 8–10 页定理 1](https://www.math.ucsd.edu/~ronspubs/90_01_penny_packing.pdf#page=8)。其 $U(j)=S_j$，列有四点连续菱形族，五点最优值 $17/5$，定理后标为证明梗概。第 10–11 页定理 2、推论用 Oler 计数界和圆形三角格簇得到 $S_j\sim\sqrt{3}\,j^2/(4\pi)$。这与圆峰大点数时的硬盘体密度一致。一般点数的表格是候选值，三角格归属为猜想。[Chow，Penny-packings with minimal second moments](https://doi.org/10.1007/BF01200751) 的算法在三角格内求解，范围亦见下一稿第 1 页。
* [Ayala Hoffmann–Henry Vilaxa，Second Moment Penny Packings via Rolling Spaces，v1](https://arxiv.org/pdf/2611.29844v1#page=2)，第 6、8、12 页引理 2.5、命题 4.1、定理 5.4 有切锥、接触乘子与局部最小性检验。[第 21 页定理 8.3](https://arxiv.org/pdf/2611.29844v1#page=21) 声明全平面五点两排、六点缺一邻点的花形唯一，模刚体运动和重标号。其单位半径、$c_i=2x_i$、$M=\frac12\sum |c_i-\bar c|^2=2S_j$，故数值为 $S_5=17/5,\ S_6=29/6$。原文在该页称计算程序 DiskSecondMomentProof 需向作者索取。这里未取得程序及完整证书。六点数值仅按声明登记，峰6 的独立不等式应保留。

**推论。** 上述两数分别比 $(4j-10)/3$ 高 $1/15,1/6$。只用四点菱形和七点六角花的**试排**，即 $S_4\le2,\ S_7\le6$，便足以把达到相应严格下界的五、六点排除在下凸包之外。这一步无需先证七点最优。要证明相邻稳定计数恰是 $4,7$，还须排除更大竞争组，识别 $S_7=6$ 和等号。未在上述资料核到该七点全类证明。峰6 只需八点严格下界，不能引作八点精确解。

$\{0,1,2,3,4,7\}$ 涉及再对计数极小化。$1\to2$ 与 $2\to3$ 的主斜率相等已由 $S_1,S_2,S_3$ 决定。它们的 $a\log(3/2)R/L^2$ 分裂、菱形中选择正方形、峰8–11 的定向、平顶及轴比调节的有限样品三计数共存，都还用到软势、峰形及场误差估计。固定点数的二阶矩表不包含这些结论。

### 三　正则界面与半平面最优

#### 1　有限改动、运动与力

[Fejes Tóth–Kuperberg–Kuperberg，第 1–2 页](https://arxiv.org/pdf/math/9511225v1)和 [G. Kuperberg，Notions of denseness，第 3 页](https://arxiv.org/pdf/math/9908003#page=3)定义完全饱和，任意有限个点不能换成更多点，周期的最大密度堆积有此性质。正则界面 (1) 比较的是 $\sum y_i$，允许减少点数后提升总高度，也约束等数换点。对整个平面的无权结论不能直接在半平面截断后套用。

[Donev–Torquato–Stillinger–Connelly，第 9–14 页](https://arxiv.org/pdf/cond-mat/0208502v1#page=9)、[第 20 页 (21)–(23)](https://arxiv.org/pdf/cond-mat/0208502v1#page=20)已有硬球无穿透线性化、虚功与单向接触力的线性规划对偶，排斥力取负号。有限活动点、外点固定时，(3) 及其非负力乘子正属此框架。单位边在直线运动下距离平方的二次余项非负，故一阶可行可用于有限支撑的真实变分。先例没有直接给出本稿 §2 的无限组有限支撑展开、外距 $>1$ 放宽到 $\ge1$、全组同时成立的力或真实磁力极限。遇双向无限水平链时，有限支撑速度的水平分量沿整行单调，只能恒零。该障碍解释为何整行上的补力只保证有符号，不能把全组结论写成所有接触力严格正。

#### 2　截胞下界、半平面常数与选择

Rogers 的截 Voronoi 密度界见 [Bezdek–Lángi 第 2 页](https://arxiv.org/pdf/1409.4508v2#page=2)。取二维、单位半径球，截径 $2/\sqrt3$，单胞面积至少 $2\sqrt3$。所有长度再除二，恰为 §4 的 $\rho=1/\sqrt3,\ |C_i|\ge b=\sqrt3/2$。同文第 4 页定理 3 对更小的外平行半径另作比较，另见[后续稿定理 1.5、备注 1.7](https://arxiv.org/pdf/2401.00645v2#page=4)。在截断临界半径可直接利用无三重内交和弓形面积凸性，这一论证也用于本文的硬盘比较。

半平面问题多了两个步骤。两圆透镜关于中点对称，线性高度权下其积分等于面积乘中点高度。容斥给有限变化的恒等式 (11)。再需将每点的 $y_i(|C_i|-b)$ 与圆盘并集相对半平面的带权覆盖误差放在一起，取切向单位长度。单胞面积下界只使第一项非负，不能据此给总和 $1/32$ 的下界。

**切格子类可直接算。** 当最短水平平移长 $p$、行距 $a=b/p$、第一行高 $\delta$ 时，沿行的密度为 $1/p$。对 §7 的 $f_R(y)=y\chi(y/R)$ 作移位 Euler–Maclaurin 求和，因 $f_R(0)=0,\ f'_R(0)=1$，
$$
 \int_0^\infty f_R(y)\,dy-a\sum_{k\ge0}f_R(\delta+ka)
 \longrightarrow \frac{a^2}{2}B_2(\delta/a),\qquad B_2(u)=u^2-u+1/6.
$$
加上 (20) 中校准的 $1/16$ 即为 (21)。由于 $p\ge1$，最小值是 $1/16-b^2/24=1/32$，须 $p=1,\delta=b/2$。无水平周期时水平流在格环面均匀分布，均值修正为零。这一求和不排除非格堆积，亦未给出校准式 (20) 对任意平稳律的成立。

在所查资料中，未检到 §4 对全体单位分离半平面堆积的锐界及切向平稳等号、§§5–6 一段首行高度都满足严格有限比较、§8 横向周期下由比较推出远侧渐近晶格的同一定理。三种问题须分别陈述。严格有限比较允许一段高度，单位长度代价在平稳律中只选居中的一行，实际零点和加权磁通的 (20b)–(20c) 在联合极限给上界及取等的必要条件。后者尚未保证上沿能由磁场极小者达到。

### 四　抛物约束下从一排到两排

#### 1　已有同一二体势与横向约束

最接近 DB3 的点粒子文献是 Piacente、Hai、Peeters，[Continuous structural transitions in quasi-one-dimensional classical Wigner crystals](https://doi.org/10.1103/PhysRevB.81.024108)，[作者库刊本第 1–3 页，式 (2)–(7)](https://repository.uantwerpen.be/docman/irua/8b3200/09030b46.pdf#page=2)。原文明确包括二型超导涡旋的 $u_0K_0(r/\lambda)$，取横向势 $|y|^\alpha$，$\alpha=2$ 就是本稿的抛物约束。令 $\lambda=1/d,\ u_0=1/(dK_1(d))$，二体势即 DB3 的 $V_d$。其图 1、Landau 展开与第 3 页 modified Bessel potential 一式以奇数邻点的 $K_1$ 和给单链交错横模失稳条件。控制量是线密度或相互作用参数。它讨论连续分岔，含数值比较。

* [Piacente 等 2004 年，第 2–4 页](https://arxiv.org/pdf/cond-mat/0308596v1#page=2)已在 Yukawa 势加抛物约束下比较多链，第一步单链到双链连续。[Galván-Moya–Peeters 第 1–2、5 页](https://arxiv.org/pdf/1207.4320v1#page=5)将 $r^{-n}e^{-r/\lambda}$ 下的交错横模写成一维 Landau 序参量理论。题名中的 Ginzburg–Landau 指这个序参量展开。
* [Karapetrov 等，第 2–4 页、图 2、5](https://arxiv.org/pdf/0910.3030v1#page=3)在超导体与铁磁体双层的磁条纹中观察及数值模拟涡链重排，明确有 $1\to2$、$2\to3$，外场改变时约束宽度也变。[Brongersma 等](https://doi.org/10.1103/PhysRevLett.71.2319)的[公开摘要](https://api.openalex.org/works/W1978330037)已将磁矩峰与逐渐增加的涡链数联系。故磁约束下涡旋排数变化也是已有现象。
* [Curk 等，第 2–3 页](https://arxiv.org/pdf/1212.3350v1#page=2)研究三维硬球在一个方向受谐势约束时的层状相和相共存，层内为二维。[Huerta 等](https://arxiv.org/pdf/1904.05970#page=1)是平面窄通道硬盘的结构与谱。另有[沿闭曲线受限的对数缺陷连续模型](https://arxiv.org/pdf/2611.03866v1)，其密度描述无法分辨显微双排。

#### 2　同势下的两个不同判据

**直接推论。** 取无限等距单排，横距 $a$，写
$$
 F_1(a)=\frac{t_d-\sum_{k\ge1}V_d(ka)}a .
$$
自由优化间距的方程是 $t_d=\sum_{k\ge1}[V_d(ka)-kaV'_d(ka)]$。右侧因 $V_d''>0$ 递减。在 $a=1+u/d$、有界 $u$ 下，$dV_d(a),-V_d'(a)\to e^{-u}$，其余邻点指数小。因此当 $t_d\to t>0$，最优单排有 $u\to-\log t$。沿 $y_i=(-1)^i v$ 作同密度微扰，每粒能量的 $v^2$ 系数恰为上引横模判据
$$
 C_d=1+2\sum_{k\ {\rm odd},\,k>0}\frac{V'_d(ka)}{ka}
 \longrightarrow 1-2t.
$$
所以 DB1 交点 $t=3/8$ 处，此系数仍趋于 $1/4$。单排该模式的变号值在此参数化下趋于 $1/2$。这解释了为何固定密度下连续分岔的既有计算与自由计数下的排数跳变相容。这里只比较这一模式，未由它判定全部扰动的稳定性。

**两种试排直接给出的常数。** 硬盘单排占线密度一，错开半周期、高度 $\pm\sqrt3/4$ 的双排占线密度二，收益分别为 $t$、$2t-3/8$。故 $3/8$ 先是两个试排交点。更一般地，等距交错链横距 $x\in[1/2,1]$ 时，最低平方高度为 $(1-x^2)/4$，收益 $(t-1/4)/x+x/4$ 的最大值在端点。这一族已经给出该交点，仍不能排除任意非周期多排。

软势下双排取同行距离 $a$、跨行最近距离 $c$，两者都是 $1+O(1/d)$，则平方高度为 $c^2/4-a^2/16$，每点均摊各一条同行边和跨行边。每长度收益在指数小误差内为
$$
 F_2(a,c)=\frac2a\left(t_d-c^2/4+a^2/16 -V_d(a)-V_d(c)\right).
$$
设 $t_d=3/8+\sigma/d+o(1/d)$，在 $a=1+u/d,\ c=1+v/d$ 展开。单排的一阶损失为 $3u/8+e^{-u}$，双排每点分摊的一阶损失为 $u/16+v/2+e^{-u}+e^{-v}$。由 $\min_w(\alpha w+e^{-w})=\Psi(\alpha)$ 直接得到 $b_1,b_2$ 和 $\sigma_*=2b_2-b_1$。这只是试排给出的预测。DB1–2 对任意窗的上界、四点证书与平稳等号，DB3–4 对非均匀组的同阶上界，以及 DB5 对真实涡旋的转移，均需另外证明。

未在所列资料检到 $0< t\le47/125$ 的全类等号定理或 (DB15) 的同一窗口极限。上端 $47/125$ 只表示所证范围。在 $\sigma=\sigma_*$ 时原场极限须为两种律的混合，未指明所有混合均可实现。硬盘平稳混合、原场渐近转变和有限样品精确共存应分别标明。

### 五　固定超临界起伏、曲率与晶界

#### 1　O’Keeffe 的直接重合及条件

D. O’Keeffe，[The energetic cost of curvature in crystals，2026 年 12 月 22 日固定稿](https://doi.org/10.5281/zenodo.25546552)，[登记](https://api.datacite.org/dois/10.5281/zenodo.25546552)，下称 OK。对读 该文 151 页版本，SHA-256 为 `67593b34034edf512b6f459e918536bd29789d41ec4e3a988edd866f1cc119ac`。

**能量部分。** 第 7–9 页 (2.1)、定义 2.2、命题 2.3、定理 1–3、推论 4，已在固定两体点能上用六重取向、薄长带直接极小化、按跳集长度积分，给扣除平面格能后阶为 $H\asymp\sqrt N$ 的系数、取向紧性与最小化、曲率迫使正费用、弯曲开集内两类配位缺陷各 $\Theta(H)$。设 $a_*>0$ 固定，则
$$
 K_0(a_*r)=\frac12\int_0^\infty \exp(-vr^2-a_*^2/(4v))\,\frac{dv}{v}.
$$
原点发散、正高斯混合、小 $v$ 质量快于任何幂，故此纯二体核满足 (2.1)。OK 计有序点对，应按双计数调整系数。命题 2.3 对一般核给上界和连续性，**定理 2 的上下同阶明列于逆幂 $r^{-s},s>3$**，不能仅按高斯混合把它整个引用到 $K_0$。第 73 页定理 E.1 还给收敛到背景度量的变度量版本，仍在固定核、恰好 $N$ 点及界面阶下。

**依赖。** OK 第 12 页定理 A、第 39–40 页 §12.1 明确采用 [An atomic certificate for triangular-lattice universal optimality 的固定稿定理 1.2](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf#page=2)。OK 将定理 1、定理 2 下界、定理 3(1)、推论 4 和 10.2 等列为依赖 A，并交代形式化记录与作者复核范围。这里按该文标示的依赖关系引用，未另行核验其计算证书。定理 3(2)–(3)、定理 5.1、命题 5.2 和 10.1 等几何部分独立于 A，仍应注明引用的是 OK 预印本。第十卷 §1 声明自证能量部分，只转用几何与拼接，须按此边界归引。

**几何部分。** 第 89 页 G.1 已区分物理剖分度量 $g$ 和目标度量 $h=\rho g$。第 95 页 G.6 还允许一致 Lipschitz 且一致收敛到光滑正函数的共形因子。第 100 页 O.1 的变目标取 $C^{1,1}$ 收敛。故“改用当地格距的共形度量”和“在物理 Delaunay 网读目标应变”都是已有框架。取本稿 $g=g_0,\ h=k=a(h_{\rm field})^{-2}g_0$，曲率 (3) 正是标准共形公式。已有覆盖、局部点数、平方应变 $S=O(L)$ 及 $H/L=1+O(L^{-1/2})$ 后，归一化换算对 $O(L^2)$ 条边至多再花费 $O(L)$ 的平方误差。G.1、G.6 给弯曲开集内两种非六度顶点各 $\Theta(L)$，含平局任意剖分。用同一符号计数时须保留三角化条件，未剖分的真正 Voronoi 胞多于六边的下界还涉及平局。

#### 2　定理 B、F 的分界可以明确计算

OK 第 35 页命题 10.1、第 94–95 页 G.5–6、第 100 页 O.1 和第 107 页已给以下局部关系。记 $j=2\sin(3\theta)$ 是六次方向的跳幅，$v,w$ 为应变和非六度点极限测度沿跳集的长度密度，便有
$$
 \tau\le C\sigma,\quad j^2\le Cvw,\qquad j\log(2e/j)\le Cv.
$$
此外 (O1) 给纯跳跃协变导数，O.9 和定理 3(3) 已有弯曲开集内跳集长度无穷且含任意小非零跳角。

**推论。** 若本稿的磁场局域能量分析给 $\sigma\le C\lambda$ 且晶界费 $\lesssim\theta\log(e/\theta)$，则 $v\lesssim\theta\log(e/\theta)$，立刻推出 $w\gtrsim\theta/\log(e/\theta)$。归一化改动增添的有界面积项沿跳集密度为零。再用 G.6 的带测试离散 Gauss–Bonnet 恒等式，带重数正负配位差的极限相同，度数有界可传给各符号的点数。这解释了 (9) 的下界与 OK 的重合。**(73) 的 $w_\pm\gtrsim\theta$ 强一因子 $\log(e/\theta)$**，不能从上述乘积式直接推出。OK 第 107 页也保留跳集之外可能有质量的情形。去除这部分还需要能量集中。不能把两符号的阶下界解释成逐一五七配对或缺陷总数有确定极限。

第 100–110 页 O 的穿孔截断及球增长、第 111–114 页 Q 的小应变方形、第 124 页起 R 的恢复和第 134 页起 F 的拼接是第十卷 §§4–8、10、14 的具体方法来源。F.1 本身从逆幂、平面局部问题起步，第十卷的曲面换图、非局域多体误差、冻结后压强分配、条带费与载荷须另证。固定格距下每点指数小而与 $L$ 无关的误差，乘上 $O(L^2)$ 后不足以解析 $L$ 阶。未在 OK 核到全磁场的 (5)–(6) 及逐窗同时控制零点、磁通和未减磁源能量的 (10)–(11)。固定通量的二次项在有足够一致的自由能及匹配恢复后符合通常的切线对偶，配平通量的恢复仍是独立步骤。

#### 3　较早物理和变分先例

* [Dodgson–Moore 第 7–8 页](https://arxiv.org/pdf/cond-mat/9512123v2#page=7)在球面薄膜的最低 Landau 能级近似中讨论位错和尺寸修正。[Bowick–Nelson–Travesset 第 32 页 (51)](https://arxiv.org/pdf/cond-mat/9911379v1#page=32)分出给定位向缺陷的面积阶、位错耦合的长度阶和位错对数自能。[Bausch 等第 1–3 页](https://arxiv.org/pdf/cond-mat/0303289v1)有球面胶体晶界疤痕实验和每条疤痕的位错数预测。各自的观测量有别于所有磁场极小者的双符号 Delaunay 计数。更多出处见球面核对。
* [Read–Shockley 1950](https://doi.org/10.1103/PhysRev.78.275)是小角律来源。[Lauteri–Luckhaus，第 5 页定理 1](https://arxiv.org/pdf/1608.06155v2#page=5)有半离散模型的上界。[Fortuna–Garroni–Spadaro，第 6 页定理 2.6](https://arxiv.org/pdf/2306.07742#page=6)及[第 36 页 (7.2)–(7.4)](https://arxiv.org/pdf/2306.07742#page=36)已有旋转场的跳集积分、胞公式、$\Gamma$ 极限与小角双侧界。该模型直接规定弹性失配、核区及环流约束，极限取值于 $SO(2)$。这里从无标号点网读取模 $\pi/3$ 的取向。
* [Giuliani–Theil 第 14 页定理 3.3](https://arxiv.org/pdf/1907.07923v3#page=14)研究预给参照格的滑移模型和特定几何。[Grabner–Theil 第 4 页定理 2.1](https://arxiv.org/pdf/2509.12041v1#page=4)在给定位错相互作用模型识别 $-\gamma_0\theta\log\theta+O(\theta)$ 的首系数。[Scardia–Tolotti](https://arxiv.org/pdf/2604.20287v1)给一般 Bravais 格的匹配量级构造。不能用这些系数代替完整磁场的条带极小值，第十卷也没有把 (85) 等同于 (28) 的小角锐系数。

### 六　小起伏和位错能

#### 1　尺度先例

**OK 已指出交叉尺度。** 第 36–37 页 §10.3 推论 10.2 在平坦环面乘 $e^{2\varepsilon u}$、逆幂指数大于三时，给固定曲面先取大点数所得的界面系数 $\asymp\varepsilon\log(1/\varepsilon)$。紧接着将它与无缺陷弹性费 $\varepsilon^2N$ 比较，明确指出交叉在 $\varepsilon\asymp N^{-1/2}\log N$，并明确此联合区间在其定理 1 之外。以 $\sqrt N\asymp L$ 换算，恰对应 (52) 的 $T=L\varepsilon,\ D_\varepsilon=\log(e/\varepsilon)$ 和 $T\asymp D_\varepsilon$。因此两支量级及转换位置已有预测，逐个固定 $\varepsilon$ 的 $o(L)$ 余项不足以证明 $T^2$ 或 $TD_\varepsilon$ 级联合极限。

**位错文献中的相同量级。** 另以 $\delta$ 表示位错模型的核半径，$N_\delta$ 表示选定的位错尺度，避免与前面的总点数 $N$ 混用。单个位错的环带弹性能为二次 Burgers 费用乘 $|\log\delta|$，群体相互作用的量级为 $N_\delta^2$。两者平衡在 $N_\delta\asymp|\log\delta|$。作量纲比较 $\delta\asymp L^{-1}$、$N_\delta\asymp T$ 时，在 G 或 I 的假设下 $\log L=D_\varepsilon-1+\log T\sim D_\varepsilon$。这只用于比较量级，$T$ 来自失配，未预设真实非六度点恰有 $T$ 个。

#### 2　定理 G 与应变梯度塑性

* Garroni、Leoni、Ponsiglione，[Gradient theory for plasticity via homogenization of discrete dislocations](https://doi.org/10.4171/JEMS/228)，下称 GLP。以下编号按 [arXiv v1 第 9–14 页](https://arxiv.org/pdf/0808.2361v1#page=10)。(27)–(30)、推论 5、命题 6 给单荷环带问题、$r^{-1}$ 角向解及对数自能。(42) 给按整格 Burgers 向量分裂后的凸一次齐次松弛。第 13 页定理 9 是带旋度的 Korn 不等式。[第 14 页定理 10 及 (49)](https://arxiv.org/pdf/0808.2361v1#page=14) 在临界尺度给弹性二次项加松弛自能，约束 $\operatorname{Curl}\beta=\mu$。第 21、24 页定理 13、16 另处理两侧，注意归一化各异。
* Müller、Scardia、Zeppieri，[Geometric rigidity for incompatible fields and an application to strain-gradient plasticity](https://doi.org/10.1512/iumj.2014.63.5330)，[含封面作者库第 9、12、17 页](https://purehost.bath.ac.uk/ws/files/135869711/MSZ_LAST.pdf#page=17)，定理 3.3、(4.4)、定理 4.6 (4.22) 已有单个全局旋转 $R$、$\operatorname{Curl}\beta=R^\top\mu$ 及依赖该旋转的松弛自能。不计封面时页序各少一页。
* [Ginster 1805.12195，第 5–8 页](https://arxiv.org/pdf/1805.12195v1#page=6)的定理 1.1–1.2 在线性模型中去掉位错彼此良好分离的先验，使用平坦范数及避开核区的紧性。[1806.05067，第 4–5 页](https://arxiv.org/pdf/1806.05067v1#page=5)在非线性混合增长下给旋转、兼容条件与同类临界泛函。两稿的假设及收敛拓扑须各自引用。[Kupferman–Maor 第 66、68、70、75 页](https://arxiv.org/pdf/2302.02368v4#page=66)定理 6.3、6.4、7.1、7.6 从带 Volterra 位错的材料域出发。该文对域、畸变及位错集合有独立假设。上述模型已指定奇性或 Burgers 周期，不能直接代替从真实零点网抽取荷及控制旋转切口的步骤。

**(85)–(86) 与旧泛函的逐项对应。** 以下推论能把重合精确到系数定义和可行类。

1. 取 GLP 的 $W=q_a$，单位按本稿约定。其 $r^{-1}$ 齐次无旋解在极坐标写成 $r^{-1}(v\otimes e_r+h(\theta)\otimes e_\theta)$。逐行无旋迫使 $v$ 恒定，圆周积分为 $\int h=d$。因此 (85) 正是该角向最小化。反向看，任意此形的场在对数宽 $l$ 的环带上能量等于 $l$ 乘角积分，而 GLP 推论 5 给齐次解达到自由边环带的极限系数。各向同性使单荷费用为 $\sigma_a|d|^2$。
2. 对三角单位格，非零格向量要么长一，要么至少 $\sqrt3$。六边形范数满足 $|d|\le\phi_R(d)\le2|d|/\sqrt3$，故在 $R^\top\Lambda$ 上 $\phi_R(d)\le |d|^2$。任意非负实系数的整荷分解因此至少花费 $\sigma_a\phi_R$。按六边形一条边的两个单位端点分解即可取等。这是 GLP (42) 和旋转版 (4.4) 的直接特化。这里说的是松弛后的密度。
3. 对平坦环面，$\beta=E+\omega J$，$E$ 对称，便有 $\operatorname{Curl}\beta=\operatorname{Curl}E-\nabla\omega$。故 $\nu=\operatorname{Curl}\beta$ 蕴含 $\nu(M)=0$ 且 $\operatorname{curl}\nu=\operatorname{inc}E$。反之，对满足这两式的有限测度 $\nu$ 和 $L^2$ 对称场 $E$，作周期磨光。$\operatorname{Curl}E^\eta-\nu^\eta$ 无旋且均值零，等于零均值势 $\omega^\eta$ 的梯度。对 $\beta^\eta=E^\eta+\omega^\eta J$ 在一个基本平行四边形上用 GLP 定理 9，得
$$
 \|\omega^\eta\|_2\le C(\|E\|_2+|\nu|(M)).
$$
   弱极限给 $L^2$ 的 $\omega$，同时 $\nu\in H^{-1}$。故 (86) 的兼容类正是原旋度约束消去反对称部分后的周期版本，包括非光滑测度。这一步无需额外假定 $H^{-1}$。

从而临界泛函的形式有直接先行。第十卷加入本征应变 $fI$、位置依赖的弹性和自能系数、全局取向极小化及周期条件，要从同一个全磁场能量分别得到这些系数及匹配的恢复列。(87) 对自由极小值、极限应变和满足间距及预算的约束列陈述，未宣称任意原磁场列的无条件 $\Gamma$ 收敛。

#### 3　超临界低能尺度、阈值与条纹

超临界还须引 Fanzon、Palombaro、Ponsiglione，[Derivation of Linearized Polycrystals from a Two-Dimensional System of Edge Dislocations](https://doi.org/10.1137/18M118726X)，[第 7–10、13 页 (16)–(17)、(32) 和定理 4.2](https://arxiv.org/pdf/1805.04484v1#page=13)。其 $N_\delta\gg|\log\delta|$，选较低的 $N_\delta|\log\delta|$ 能量尺度，另有核分离和占据面积假设。对称应变按 $\sqrt{N_\delta|\log\delta|}$ 缩放，反对称应变和位错测度按 $N_\delta$ 缩放。极限包含弹性费和松弛自能，约束 $\operatorname{Curl}A=\mu$ 中 $A$ 反对称。这与 GLP 第 24 页按 $N_\delta^2$ 缩放的极限不同。[Kupferman–Maor 第 11 页](https://arxiv.org/pdf/2302.02368v4#page=11)也区分两种尺度，并将其自身模型下的低能上界列为待研究问题。

在本稿 (102) 下，主尺度处的对称场被迫接近 $fI$，故 (103) 的塑性项也可写成对 $\nu=\operatorname{Curl}(fI+\omega J)$ 和 $R$ 取最小。既有超临界工作提供量级及反对称自由度的直接先例，不含这份变场载荷、权重及真实配位计数。不能将 (103) 外推到全部 $T\gg D_\varepsilon$。

(101) 是二次弹性能在相容投影处的线性项和一次齐次代价之间的对偶判据。约束 $\nu(M)=0$ 对应取到常向量空间的距离，固定 $R$ 时是凸对偶，再对 $R$ 比较。§17 (105) 在条纹数据下降到圆周上的一维 [Rudin–Osher–Fatemi 总变差模型](https://doi.org/10.1016/0167-2789(92)90242-F)。正弦截平解可用一维次梯度直接核验。相关引用应区分通用的对偶与总变差方法，以及从此磁场模型得到的约化、系数、临界值和零点网双符号下界。未在上述全文核到定理 H、I 的同模型计数结论。

### 七　比较的局限

比较限于所引版本。半平面加权比较、六盘问题和近期预印本的文献覆盖可能不全。部分结果仅据摘要或后续引文定位，具体使用范围随文说明。



## 涡旋链、曲面相界、失配与张力的先例对照

### 一　比对口径

沿用固定材料及排型的先例与弱耦合及大绕数的先例。下文只补本组命题需要的比较。A–I 取 $s_{\rm mat}=2\kappa^2$ 固定在 $1< s_{\rm mat}<1+\delta_*$ 或 $s_{\rm mat}>s_*$。穿透长度取一，格距 $d\sim2\log L$ 远大于穿透长度。对真实场先减同外场下无涡小解的 Gibbs 费，再除以 $2\pi\varepsilon$，$\varepsilon=qd^2/L^2$。这三个选择决定哪些界面效应可以比较。

| 所比命题 | 公开结果中可以直接认出的部分 | 需单列条件或证明的部分 |
|---|---|---|
| A–C | 磁涡链一级重排、直链和弯链共存的预测，纵横模耦合，连通区间容斥和 Peierls 型费用 | 任意长周期的全体极小场、固定大 $d$ 时允许两端独立规范的无限柱基态分类与真实接头 |
| D–F | 固定平均通量下的公切线与相分数，离散两相链的跳跃计费 | 物理相界到硬盘链的误差，逐个固定整数次数、弱驱动下的真实读数和有限环面共存 |
| G–H | 沿曲线聚集，曲率对涡旋能量或运动的影响 | 离自对偶时的局部静能系数、奇项消去、变压强与接头同精度的固定次数公式 |
| J–K | 奇数环的交错失配，完全润湿与两倍界面费，指数排斥和对数宽度，体费与界面费的竞争 | 硬盘链的严格不取到，固定整数次数的奇偶分支、临界尺度和夹层宽度 |
| 联合壁展开 | 平直壁的 $\kappa^{1/2}$ **及 $\kappa^{3/2}$ 系数**均已有计算 | 两参数统一估计、有限半径项、交点及导数、内核常数和变号尺度 |
| 首次失配 | 对数集中尺度有标量先例。单向团的椭圆或半圆律及投影方法已有一般定理 | 六向平衡、同址或多循环分荷、高阶分裂和整荷回读 |
| 孤立峰 | 圆峰下同一 $K_0$ 二次阱点能及内部缺陷已有模拟 | 稀疏极限的两种次阶能量、真实计数和弯曲边缘对首个缺陷的定量限制 |

### 二　平直链的相变与真实接头

#### 1　最接近的物理预测

**固定磁通和杠杆律。** M. J. W. Dodgson，[Phase Transitions in Isolated Vortex Chains，§III，第 6 页 (7)–(8)、图 7–8 及右栏末段](https://arxiv.org/pdf/cond-mat/0201197v1#page=6)，研究倾斜磁场下的高度各向异性层状超导体。堆叠涡之间取 $K_0$，另有与 Josephson 涡交叉弛豫的能量。他明确给出直排与弯排两种能量密度的等 Gibbs 公切线，预测两端磁感应之间的混相，比例随 $B_z$ 线性变化。这比仅观察到涡链重排更接近 E。其弯排只优化一个参数，偶点高度零、奇点高度交替为 $\pm u$，共四周期三高度。该文未在独立整数次数的二维单分量丛上求全局最小，也未给单条链所含接头数或相界能。固定通量下相分离及线性杠杆律本身应直接归引。

**同一条环上的两型交接。** F. Cartarius、G. Morigi、A. Minguzzi，[Structural transitions of nearly second order in classical dipolar gases，图 1](https://arxiv.org/pdf/1405.6685v3#page=2)、[§IV (9)–(15)、图 3–4](https://arxiv.org/pdf/1405.6685v3#page=4)及附录 B，在有限环上数值给出直链段与锯齿段共存。他们用纵向应变与交错横向位移耦合引起的有效四次项变号解释弱一级相变，求了截断连续方程的孤子型解。主要算例为 $r^{-3}$，讨论扩至逆幂指数大于二。环形约束、两种密度及连续过渡区均有这一先行，不能把低能理论的解引作原粒子问题或规范场的局部比较定理。

**同一远尾和真实超导计算。**

* [Piacente–Hai–Peeters，(2)–(7)](https://repository.uantwerpen.be/docman/irua/8b3200/09030b46.pdf#page=2) 已有 $K_0$ 加抛物势，参数换算见前篇第四节。固定线密度的等距单链交错横模检测局部失稳。若单排间距为 $g$，横模二次系数为 $1+2\sum_{k\ {\rm odd},\, k>0}V_d'(kg)/(kg)$。在近一的单排自由支上 $-V_d'(g)=p+o(1)$，故系数趋于 $1-2p$。在 $p=3/8$ 仍为正，与限制类的连续分岔无冲突。在硬极限直接代入两纯排，单位横长费用分别为 $-t$ 和 $3/8-2t$。交点 $3/8$ 可由这两个试排算出，排除其余组才需要全局不等式。
* Q. Le Thien 等，[§II–III，图 1、3 及第 5 页](https://arxiv.org/pdf/1508.05402v1#page=5) 以 $K_1$ 力、周期多槽和点涡模拟，明确报道近半单排、半双排、分叉处的 kink，并讨论相分离的可能性。B. A. McNaughton 等，[§2–3.1、图 2–3](https://arxiv.org/pdf/2210.09627v1#page=4) 由静态 GL 数值给纳米条带排数图，沿长边用有限周期胞，甚至出现重入。后者的横向边界、场型和数值选态与 A 不同。两者均不能据以推断本题所有极小者。离子链中还有[淬火穿过锯齿转变的 kink 实验](https://arxiv.org/pdf/1303.6723)，其畴可为两种锯齿取向，不能等同于异密度的两相接头。

#### 2　区间反演、局部性与界面下界

* **开链的代数。** Tang–Khatami–Rigol，[A Short Introduction to Numerical Linked-Cluster Expansions，第 2 页 (5)–(7)](https://arxiv.org/pdf/1207.3366#page=2)，按连通子簇定义权。在直线上把子簇取为连续子区间，设 $R[a,b]=\sum_{[i,j]\subset[a,b]}U[i,j]$，对两端各差分一次就得 (A5)，平移齐次时为长度的二阶差分。这个恒等式不要求多体费可截断。一般长程作用下不相邻的点也有相互作用，这里是把它们按首末标号归组，绝不能假设不连通点集的权自动消失。
* **局域性。** 单核的线性输入见 Gustafson–Sigal，[第 5 页定理 1 与 (17) 后的规范修正](https://arxiv.org/pdf/math/9904158v1#page=5)。跨模型可对照 Nazar–Ortner，[定理 3.4–3.5、4.4](https://arxiv.org/pdf/1509.06753#page=11)，已由 Thomas–Fermi–von Weizsäcker 方程的点态稳定性导出场能局部性。Chen–Ortner，[引理 2.3、定理 3.1](https://arxiv.org/pdf/1505.05541#page=13)，以及 Ortner–Thomas–Chen，[定理 4–5](https://arxiv.org/pdf/1906.11740#page=8)，在紧束缚模型给出局部能导数的指数衰减。可对照的是局部逆、有限到无限及关于相对位移的估计。对开链增删带整数通量的核还须控制规范、约束、外场与删端混合差。真正支撑无周期上界的是 (A6)–(A8)、(A15)–(A16) 连用，把余项的常数和一次项准确归入纯胞焓及压力，二次项只乘局部伸长、高度和坏边数。单纯的每点指数误差与间距方向的无质量长波都不足以做到这一点。
* **相界按数计费。** [Peierls，On Ising's model of ferromagnetism](https://doi.org/10.1017/S0305004100019174) 提供邻接异号代价和轮廓思想。Braides–Cicalese，[Interfaces, modulated phases and textures in lattice systems，§3.1](https://arxiv.org/pdf/2106.05857#page=6)、[定理 3.7–3.8](https://arxiv.org/pdf/2106.05857#page=10)，已将有限周期基态、局部强制性、可和非局部尾变成有限周长分区及界面胞公式。(H2) 对不完全等于任何模板的固定窗要求邻近某处有统一正代价，任意小均匀应变就能破坏这一条件。其有界非负密度假设也不能直接套给带压力的原链。Scilla–Vallocchia，[§3.1、命题 3.1](https://arxiv.org/pdf/1612.07262v4#page=9)与[定理 3.5 (3.13)](https://arxiv.org/pdf/1612.07262v4#page=13)，在一维受挫自旋链已用相邻转角消去共同转动，以最终纯相链取正过渡费，并得到周期情形每跳一次付同一常数。去除连续对称、截尾、恢复及端点计费均有具体出处。

**A–C 的边界。** A 的横周期条件为 $W\ge C_0d$，近 $t_0$，包括任意大实周期。B 给允许点链的相对下界。C 先固定充分大 $d$，比较时两个端领圈规范独立，允许任意整数的通量变化。只比较固定端代表或固定净磁通，不能推出等压选择。C 在共存处给正反向真实接头及同一正费用、尾端指数趋于各自纯相，未给接头形状唯一，尾指数可依赖 $d$。原场按平均体能直接截段有周期端项，(A34) 用对称分摊的费用定义。单凭平均能量极小无法排除稀疏接头。所查论文中未见合并以上量词的全场分类。

### 三　固定整数磁通与驱动

**D。** [Curk 等，第 2–3 页](https://arxiv.org/pdf/1212.3350v1#page=2) 已在受谐势的三维硬球层中作相分离和公切线比较。[Brader–Di Bernardo–Tschopp](https://arxiv.org/pdf/2601.16642v2) 的二维硬盘在平行硬壁间，用积分方程处理平衡结构。两者都与 (B1) 的二维硬盘链不同。该式中 $\tfrac38(g_i-1)$ 扣除占长并计入点数，需同时约束全部点对。D 给 $\sigma_0\in(0,\infty)$ 及 $|\sigma_d-\sigma_0|\le Cd^{-1/3}$，未得闭式常数或最优速率。离散链文献的过渡费用概念可沿用，具体硬盘极限和误差不能直接引用。

**E。** 预定涡量构造在完整磁 GL 已有先例。Contreras–Serfaty，[定理 1.1](https://arxiv.org/pdf/1109.1837v1#page=4) 和 Contreras–Jerrard，[定理 1.1](https://arxiv.org/pdf/1911.06914v1#page=5)，在有界域、强二型及相应场窗内给含指定大涡数的局部极小者。这与闭曲面上在指定的第一陈数类内对所有联络和截面取全局最小有别。

若只知弱极限内两纯相的线密度为 $1,2$，则 $n/W\to1+\lambda$ 立刻给 $|D|=\lambda$。结合正跳跃费，圆上的无驱动混相只需两处界面。这与 Dodgson 的热力学预测及自旋链的周长极限相容。场论中还要对给定的每个整数 $n$ 构造可行恢复，保留双排奇偶并控制长段应变。固定次数禁止直接删点。利用同场自由最小值与固定次数试组的 $O(\varepsilon)$ 物理费差，才能以统一容差作局部变度比较。E 采用 $d\to\infty,\ W/d\to\infty,\ 0<\lambda<1$，(B9) 是极小值及极小者结论，(B10)、(B18) 分别读出真实零点和扣去背景的磁通。无驱动的物理附加费为 $4\pi\varepsilon\sigma_0+o(\varepsilon)$。不能把该结论外推到两端纯相的次线性超额次数。

**F。** 周长泛函一旦成立，给定长度时把弧置于余弦峰顶，长度自由时比较空集与正集，直接得到 $J_b(a_c)=2\sigma_0$ 和 (B20)–(B21)。这种阈值计算属于一维重排。需额外证的是固定大有限环面上某个小振幅区间内两计数组唯一交叉，位置误差 $O(d^{-1/3}+d/W)$ 及磁感应谐波读数。这里没有组内精确次数唯一性。所核资料未给 D–F 这一组合。

### 四　曲线聚集、曲率和变压强

#### 1　沿曲线聚集与稳定性

* Alama–Bronsard–Millot，[§1 (1.2)–(1.4)、定理 1.1 及推论 1.1](https://arxiv.org/pdf/0906.4862v1#page=3)，在平面上处方旋转项，$\epsilon\to0$，超过首阈值的量发散但远小于 $|\log\epsilon|$，已证涡度向极大 Jordan 曲线或弧聚集及 Dirichlet Green 平衡测度。其[第 6–7 页](https://arxiv.org/pdf/0906.4862v1#page=6)明确区分完整磁场问题。Kachmar，[定理 1.1、(1.5) 后](https://arxiv.org/pdf/0711.4248v2#page=3)，则已有磁场、径向不连续材料约束、非零度涡球趋近指定圆及特定窗内总绝对度 $\asymp\log|\log\epsilon|$。另见 Aydi–Kachmar，[定理 1.1–1.2](https://arxiv.org/pdf/0807.1177v1#page=2) 的首临界场可比尺度。曲线聚集及非均匀钉扎已有严格来源。
* García-Azpeitia–Hudson，[(1)–(2)](https://arxiv.org/pdf/2611.03866v1#page=2) 与[定理 9](https://arxiv.org/pdf/2611.03866v1#page=22)，给出光滑平衡曲线的高频不稳定性。其平面测度能用自由空间 $-\log|x-y|/(2\pi)$，形变时曲线可以离开原位。不能据之否定本题单排。这里的曲线是缩放后密度支集，涡的物理间距趋于无穷，相邻作用取屏蔽尾，并有横向束缚。G 的弱极限还不能单独判定单排和双排，须结合局部点序与高度。

#### 2　哪一种曲率进入静能

| 先例 | 所控制对象与适用差别 |
|---|---|
| Dorigoni–Dunajski–Manton，[第 3 页 (1.3)–(1.5)、§2 (2.5)–(2.9)](https://arxiv.org/pdf/1308.3088v1#page=3) | 同取 $L^2g$，研究自对偶单涡模空间度量的高斯曲率展开。静态势能为 $N\pi/\tau$，与位置无关。由运动度量推得的力不能当作本题静能差。 |
| Chouchkov–Ercolani–Rayan–Sigal，[定理 1.1 及 (1.4)–(1.5)](https://arxiv.org/pdf/1704.03422v2#page=3) | 高亏格曲面的磁 GL 解及相对常曲率正规态的能量，所列分岔定理在一定次数及正规支邻域内。联络常曲率与底曲面高斯曲率是两个量。 |
| Turner–Vitelli–Nelson，[第 1–2 页 (1)–(2)](https://arxiv.org/pdf/0807.0413#page=2) 与 Ignat–Jerrard，[命题 2 (10)–(11)](https://arxiv.org/pdf/1701.06546v1#page=6) | 超流膜的几何势由高斯曲率解 Poisson 方程。切向量场另有自旋联络、Euler 特征和 Green 正则部。均有非局部几何效应。 |
| Cao–Xu–Chen，[§2 (2.1)–(2.2)、§5–6](https://arxiv.org/pdf/2502.01151v1#page=3) | 磁 GL 与 Einstein 方程耦合，自对偶及径向解的存在性。度量也参与求解。 |

(C2)、(C12) 取预先给定的曲面，在无源单核静能的一阶度量变分中，局部高斯曲率贡献 $+\mathcal C K/L^2$。$\mathcal C$ 是平面角、径动能之差的三阶径矩，正号直接来自 [Gustafson–Sigal §2.2 命题 1 (13)](https://arxiv.org/pdf/math/9904158v1) 的径向严格比较，对 $s_{\rm mat}>1$ 即成立。全场排型仍限于前述两段区间。自对偶时径角差消失，与前表相容。除以每核磁通 $2\pi$，单位球面补场为 $+\mathcal C/(2\pi L^2)$，等价于驱动中的 $a=b-\mathcal C K/(2\pi q)$。平均每核几何代价很小，沿曲线却有约 $L/d$ 个核，因而第二尺度不能忽略。测地曲率 $k$ 与外场三次系数 $b_3$ 另外进入 (C14) 的奇项，靠单排居中、双排交错和偏差控制才在界面精度消去。这不表示逐核无弯曲响应。未从前表找到同一带系数和余项的静能公式。

#### 3　曲面上两次选择

自由次数要求 $\mathscr D_0$ 非空。先按 $a$ 的符号选相再用弱驱动与周长处理平局，这一排序本身可由线性体项看出。固定次数 H 要求有一致有界周长且精确满足容量的 $D_d^0\in\mathscr D_{c_d}$。当 $c_d\to c$，宏观 $|D|=\lambda$ 只是必要条件。一般式为 (C7)–(C8)，保留精确纯相压力、错选损失及 $\mathcal N_d(D)=n$。只有正则切层或符合所列补偿条件的平台等情形才可直接简化为 (C9)。

固定总量时，弥散超额与另外成团之间的竞争有统计力学先例。Biskup–Chayes–Kotecký，[二维 Ising 液滴定理 1.1–1.2](https://arxiv.org/pdf/math/0212300v2#page=8)，讨论给定磁化亏损时的介观 Wulff 液滴。这里 (C23)–(C26) 的机制可具体区分。一个平台已满，外伸要付平坦端点的压强损失，另一个平台可容纳短弧但必须新付两个接头。两种序列有同一宏观最优集，剩余费用多出 $\min\{8\kappa e^{-\theta},2\sigma_0\}$。在两边严格不等时相应有两组或四组接头。这说明简单地令容量取极限再计周长会漏项。

**赤道的对称特例。** [Dodgson–Moore](https://arxiv.org/pdf/cond-mat/9512123#page=1) 在均匀径向场下以最低 Landau 能级近似和模拟研究球面涡旋。[Tempere 等，第 4 页](https://arxiv.org/pdf/0903.2800v2#page=4) 的薄球壳外场推开涡与反涡，在赤道留下无涡带。两者都未取正值磁源以赤道为唯一极大脊线。等距排稿 的 (E1) 另需沿脊等距作用与反射对称。其 $5K/256$ 可在理想双排作独立的形式核对。把 Fermi 度量的横向平方系数 $1-Kv^2+O(v^4)$ 代入直线段长度的一阶变分，最近与次近键的缩放长度改变量除以 $d^2/L^2$ 分别为 $-K/128,-3K/32$。取平衡斥力 $1/2,1/16$ 和双排密度二，得 $2K(1/256+3/512)=5K/256$。四次源给 $-2(\sqrt3/4)^4 b_4/q$。几何本身可预测这两个数。在真实转变值中还要控制跨核应力和余项，精确度超过一般为 $d/W^2$ 阶的取整振荡。该式不能用于任意曲线。

### 五　弱耦合壁的第二常数

**平壁系数有直接先例。** Boulter–Indekeu，[Accurate analytic expression for the surface tension of a type-I superconductor，Phys. Rev. B 54, 12407 (1996)](https://doi.org/10.1103/PhysRevB.54.12407)，[公开摘要](https://api.openalex.org/works/W2056868686) 明列约化壁张力的两个负项的系数绝对值 $1.02817$ 与 $0.13307$，幂次为 $\sqrt\kappa,\kappa^{3/2}$。摘要还区分 Mishonov 与 Osborn–Dorsey 对首项的计算。本次未取到刊本全文。可以回读 Van Schaeybroeck，[第 7 页 §IV D (27) 及文献 44](https://arxiv.org/pdf/0805.2512#page=7)，同一超导壁映射下列出 $0.5140,0.06653$，归一化相差二。不要用该文固定愈合长度比的强分离式 (3) 替代 (27)。

**单位核对。** [Avadanei–Schlag，第 3 页 (1.4)、第 5–6 页 (1.13)–(1.16)](https://arxiv.org/pdf/2609.19411v1#page=5) 中 $\beta=x^2,\ u=y/(\sqrt2 x)$，代入即为 (DW6)。固定 $x$ 先让 $n\to\infty$，$(T_n-z)/\sqrt{2z}\to s_{x^2}/x$。据此可从 (EW2) 独立读出
$$
 \frac{s_{x^2}}x
 =\frac{2\sqrt2}{3}
 -2^{-3/4}\mathfrak S\sqrt\kappa
 -2^{3/4}\mathfrak T\kappa^{3/2}
 +o(\kappa^{3/2}),\qquad \kappa=x/\sqrt2 .
$$
确对任意 $x\downarrow0$ 逐个取 $n$ 足够大，使前述极限误差和 $1/\sqrt z$ 都为 $o(x^{3/2})$。由 DW5 的 $\mathcal J=z+\tfrac43\sqrt z+O(1)$、$R=2\sqrt z+O(1)$ 和 $Rl=2z$，有 $Q/\sqrt{2z}=\sqrt x(1+O(z^{-1/2}))/2$、$\epsilon^2\sim2x$，而 $\eta=o(x)$。代入即得，两数为 $1.02817361\ldots,0.13306966\ldots$。这只比对幂次和系数，不由此核定旧文更高阶余项或其证明。

[Hakim–Lemaître–Mallick，第 14 页](https://arxiv.org/pdf/cond-mat/0112413v1#page=14) 的双极限同时令 $\kappa,n\to\infty$，与这里相反。[Dumitrescu–Gaikwad，第 18 页脚注 15](https://arxiv.org/pdf/2511.20527v2#page=19) 明确固定 Higgs 势参数。Avadanei–Schlag 的误差只在 $\beta$ 的正紧子区间上一致。平壁取限已消去 $k(R)$ 的有限半径响应，不能反推 (EW2) 对 $z\to0$、正紧区间、$z\to\infty$ 的统一结论。(EW3) 的交点为 $f=zb/r$，也不同于按固定标量高度定义的半径。所查资料未见 (EW2)–(EW4) 全部、$c_n$ 次项及两个余量变号尺度的合并结论。变号针对扣去 $\mathcal J-\mathfrak S Q$ 后的余量，两类根的存在及位置不蕴含各类唯一。

### 六　初次失配与单向荷团

#### 1　可直接转用的结论

**(Y18) 中的形状分类与方法有实质重合。** Mora–Rondi–Scardia，[定理 1.2](https://arxiv.org/pdf/1612.01137#page=3)，对水平位错和各向同性二次阱给出竖直半圆律。Carrillo 等，[定理 1.1](https://arxiv.org/pdf/1703.07013#page=2)，在位错各向异性项乘 $0\le\alpha<1$ 时给出均匀椭圆。更一般地，Carrillo–Shu，[§7 (7.1)–(7.5)](https://arxiv.org/pdf/2202.09237#page=21)、[定理 7.7](https://arxiv.org/pdf/2202.09237#page=24)，已经将偶的光滑角项加对数核写成一维对数投影，在傅里叶角密度非负时得到唯一均匀椭圆或直线半圆，平移除外。参照 Mora，[§4 (4.13)、推论 4.3 及注 4.5](https://arxiv.org/pdf/2305.14474#page=15)，还有矩阵上积分对数加迹的变分法和投影法的明确说明。

任意正定 $M'$ 仍在这一范围。平移至零均值后，$X=M'^{-1/2}Y$ 将阱化为 $|Y|^2$，相互作用增加光滑偶角项。原投影方向 $n$ 变为 $M'^{-1/2}n/|M'^{-1/2}n|$，只多一个与点无关的积分常数，推前角权仍非负。角项加足够大的常数即可满足该文 (H) 的严格正值要求，不改变极小者。零均值下 $\iint |Y-Y'|^2=2\int |Y|^2$，与 Carrillo–Shu 的两点二次吸引归一差一个伸缩。故椭圆或半圆二分及唯一性是既有方法的直接推论。原坐标中 $w_v=(n\cdot Jv)^2/\pi$，配合投影方差 $n^\top\Sigma n$，即给 (Y18) 的具体常数。秩一方向除 $Jv$ 外加小正定增量的右导为负无穷，沿 $Jv$ 时一侧梯度为 $M'-I/(2s)$，其中 $s$ 是唯一非零方差。因此 (Y19) 是本核的显式退化判据，不宜把定理 7 整体列为独立的形状发现。这里只对单向团成立，同址双方向仍有交叉核。

#### 2　临界尺度和分荷

* Garroni–Leoni–Ponsiglione，[§6 定理 10](https://arxiv.org/pdf/0808.2361#page=14) 和 Kupferman–Maor，[定理 7.1、7.6](https://arxiv.org/pdf/2302.02368v4#page=70)，已有临界位错数下弹性能与一阶齐次自能共存的极限。其临界指位错数与核半径对数的关系。这里 (Y1) 之后还要在全局可转六向格、环面净荷零及给定失配载荷下从无荷态求出首次产荷阈值。正六方向的平衡锥由对消对和隔位三元组生成，属直接的有限维凸几何。临界值可用最小支撑求得，越过临界后多个循环可以共同分荷。
* Sandier–Serfaty，[附录 A 命题 A.1(4)、(A.7)–(A.8)](https://arxiv.org/pdf/1011.4617v2#page=101)，在单个非退化极小点的标量障碍问题中已给接触集长尺度 $L_m^2|\log L_m|\asymp m-\underline h_0$、面积 $\sim L_m^2$ 及放大后的椭圆。令超额为 $\delta$，便有 $\sqrt{\delta/|\log\delta|}$、$\delta/|\log\delta|$ 两尺度。反解含对数的主平衡会自然出现 $\log|\log\delta|$，仅有首项等价不足以确定下一项。

**其余比对范围。** (S) 下的 (Y10)–(Y12) 还保留旋转优化、异标同址交叉代价和各循环权重，决定 $\delta^2/(4A|\log\delta|)$ 的系数。常数项 (Y14)–(Y15) 限 (N) 或 (J) 等所列条件，角退化且接触分离时应保留 (Y20) 的活动参数，不能一律把角缺口置零。(Y31)–(Y32) 对同址分离且有限高阶 $k>2$ 另有 $r^{2/k}$，不同于团内半径 $r$。有限能接触与空间平坦的例子也不属统一非退化定理。未在上述单向核或标量障碍文献核到这一套分荷与分裂结论。

(Y23)、(Y25) 先固定 $t$ 取样品极限，再令 $t\downarrow t_c$。所选单位整荷环可按向计数，真实零点的非六度点只给各符号的逐窗下界。两者不等同，不能由此断言所有缺陷都已配成五七对。对数半径和角度上的能量分配 (Y29) 也有定理 6 或 8 的条件。按单个 $1/r$ 弹性场作径向积分本就会得到对数均分，须另证集中后真实极限场的角密度、无遗漏能量及位置对应。

### 七　孤立峰、屏蔽排斥与缺陷

**同一圆形点能已有。** Meng–Grason，[Defects in Conformal Crystals，(11)–(13)、(17)](https://arxiv.org/pdf/2106.08520v1#page=5) 与[§IV A，(41)、图 3–5](https://arxiv.org/pdf/2106.08520v1#page=9)，在圆阱取二体势 $v_0K_0(\kappa r)$ 和外势 $u_0r^2$，讨论平面屏蔽涡旋，比较流体、离散角缺陷模型及固定点数模拟。在物理坐标中令 $Q=\lambda I,\ \kappa=1,\ v_0=A_s/(2\pi),\ u_0=\lambda/(2L^2)$，即孤立峰二体和二次阱主项，这里按未除 $t$ 的费用比较，固定 $N$ 时可丢掉 $-tN$。已有文献观察到由近均匀内区到内部五七串的变化。该文图 4 的内区计数按半径 $85\%$ 截断，跟踪的是净角缺陷荷。不能将其视作最内缺陷半径的界，或拿净荷饱和对照非六度点总数发散。

**流体密度和稀疏极限。** (41) 的流体密度是倒抛物线，来自将离散对能换成连续双积分，忽略近邻相关。Menezes–de Souza Silva，[Conformal Vortex Crystals，第 2 页 (1) 附近](https://arxiv.org/pdf/1703.07739#page=2) 明说连续密度近似需要格距小于作用和阱的特征尺度。孤立峰物理格距 $a\to\infty$，屏蔽长度一。把离散点抹开将人为加入大量短距对。此时主密度是椭圆内常数，$\log p$ 出现在 (滴5) 的次项，和上述流体计算的尺度不同。更早的非均匀 Wigner 晶体可参照 [Mughal–Moore](https://arxiv.org/pdf/cond-mat/0702652)，其二体为 $1/r$。

**量词与未覆盖区间。** [Graham–Sloane 的定理 2](https://www.math.ucsd.edu/~ronspubs/90_01_penny_packing.pdf#page=10) 已给圆形硬盘二阶矩的主量级。前篇还比较了强二型多涡平衡与 [O’Keeffe](https://doi.org/10.5281/zenodo.25546552) 固定二体核及变度量的几何方法。这里 $a$ 也在变，逐键指数费保留，峰缘压力降至零。仅靠硬盘主量级或固定核的晶界结果不能得到下列区分。

* $W/a\to\infty$ 时有 (滴4)–(滴5) 的次项和每一固定内开集非六度点数下界。全峰计数次项另需 $W\gg a\log a$。该下界没有两种符号各自同阶的断言。
* $W\le a^{1-\epsilon_0}$ 时内区对位容许例外带。$M=W^2/a\to\infty$ 时相容应变必须满足三向约束，(滴7) 保留指数，给严格较高的费用。两区之间尚未定出配位改变的阈值。
* $M=O(1)$ 时弯曲弧段无法同时实现平直首行下界，得严格剩余量和 (滴10) 的多根预算。圆峰的 $\sqrt{1-\pi/(8b)}>0.739$ 是首个非六度点的排除半径，不是存在半径。未见公开模型给出这一系数及真零点的任意选根结论。

### 八　奇数错配、完全润湿与端点成核

**奇数环的错配已有直接观察。** [Braun–Kivshar，Phys. Rev. B 44, 7694，摘要](https://doi.org/10.1103/PhysRevB.44.7694) 在横向抛物束缚、纵向周期基底的排斥粒子链讨论锯齿 kink。[Landa 等，第 2 页 (1) 和图 2](https://arxiv.org/pdf/0910.0113v2#page=2) 按环形阱强度给出奇数离子环的局域与延展缺陷。[Cartarius–Cormick–Morigi，图 3](https://arxiv.org/pdf/1211.2931v2#page=4) 的奇数离子分为等数两环和中面一粒。[Cartarius–Morigi–Minguzzi，第 3 页右栏](https://arxiv.org/pdf/1405.6685v3#page=3) 在前述弱一级转变中也明确区分偶数均匀锯齿与奇数拓扑缺陷。奇数不能闭合交错符号只给至少一处失配，局域缺陷本身就是其它模型中可见的解。

**两倍界面费与不取到。** 完全润湿的界面张力等式已有 Antonov 规则。[Messager 等](https://doi.org/10.1007/BF02099500) 对大 $q$ 的 Potts 模型结论据 [Dober–Glazman–Ott，第 7 页](https://arxiv.org/pdf/2604.21669v2#page=7) 回读。后者[定理 1.1](https://arxiv.org/pdf/2604.21669v2#page=4) 在二维整数 $q>4$ 的临界温度下，证明两种有序相之间无序层的两界面在扩散尺度趋于两条互不相交的布朗桥。那里的排斥含熵效应。

更直接的确定性对照是 Moutinho 的一维标量 $\phi^6$ 三阱 $U(u)=u^2(1-u^2)^2$。[定义 1.2 至 1.5 之间](https://arxiv.org/pdf/2205.04301v2#page=3) 已明确从 $-1$ 到 $1$ 的每个函数势能严格大于相邻井单壁费的两倍。[引理 2.4](https://arxiv.org/pdf/2205.04301v2#page=6) 给间距 $z$ 的两壁叠加试函数超额 $2\sqrt2 e^{-\sqrt2 z}+O(z e^{-2\sqrt2 z})$，故下确界恰为两倍。[定理 2.10 (91)–(92)](https://arxiv.org/pdf/2205.04301v2#page=15) 还以指数交互与解的余量控制小超额。连续标量壁必经过零，可用平方配方。离散硬链可以跳过零，邻点外还可能有其它圆盘限制接入路径。引理 Q 的 (Q3)–(Q6) 处理这两个问题，保留同一套整数标号，不能用一次删点后的相位代替原相位。

**端点次数。** Carlen 等，[§1.3 (1.13)–(1.15)](https://arxiv.org/pdf/math-ph/0505036v1#page=4) 与[定理 1.1](https://arxiv.org/pdf/math-ph/0505036v1#page=6)，比较 Cahn–Hilliard 过饱和背景的平方代价和液滴周长。形式上改为一维后，非空小弧周长恒为二，弹性与恒定表面费竞争就产生平方根尺度。该代入只说明机制。确定性晶体中，[Braides–Lew–Ortiz，公开摘要](https://authors.library.caltech.edu/records/y19rn-b5d26) 也将边界开度缩放到体费与断面费同阶。[Friedrich–Schmidt，定理 2.2](https://arxiv.org/pdf/1312.7510v3#page=12) 证明小拉伸 $a_\epsilon/\sqrt\epsilon\to a\ge0$ 时的二次项与常数取小，常数对应解理。

定理 J 中，纯支在 $\rho_j W$ 展开直接给 $h_j^3 F_{j,gg}\,(\Delta n)^2/(2W)$，故 $F_{j,gg}\asymp d$ 使尺度成为 $S=\sqrt{W/d}$。向内才可用少数排释放应变。奇数双排端还须保留 $2\sigma_0$，即使向外也要有发散的单排层。

**对数宽度。** [Leroux 等，CoPt$_3$ 实验，摘要](https://doi.org/10.1209/0295-5075/12/2/011) 报道无序相逐步润湿反相界。[Mazauric–Nasu，第 492 页 (1a)–(1b)](https://www.jstage.jst.go.jp/article/matertrans1989/35/8/35_8_491/_pdf#page=2) 明确以指数排斥和正比于层厚的体费平衡，得厚度的对数发散。[第 496 页右栏](https://www.jstage.jst.go.jp/article/matertrans1989/35/8/35_8_491/_pdf#page=6) 用四面体近似的团簇变分法讨论反相界分裂为两条有序–无序界面。另有 [Campos–Holland–Wiese，(7)–(8)](https://arxiv.org/pdf/hep-th/9805086v1#page=6) 的有效势先例，其控制量是距相变的热力学参数。

定理 K 另限 $S^6=o(d)$。在小高度硬链交错变量 $u_i=(-1)^iy_i$ 下，横距取最近接触值，二次式为 $\sum_i [u_i^2-\tfrac3{16}(u_i+u_{i+1})^2]$，线性递推 $10u_i=3(u_{i-1}+u_{i+1})$ 已预示底数三。还需给出非线性连接费的上下界并与固定整数次数的剩余应变合算。所查文献未见 (N2)–(N3) 的奇偶分支与 (N13)–(N14) 的宽度律，特别是 $n-\rho_2W=O(1)$ 时 $2\log_3 S-\log_3\log_3 S+O(1)$ 的真实零点读数。

### 九　文献范围

涡旋排、曲率、畴壁与成核的比较按所列模型、量词及极限次序分别进行。有关先例的判断仅限于所引版本，未声称最早发现。

## 从对数宽度到环长响应的先例与校验

前述先例第八节的指数作用与对数润湿也适用于解读定理 L。取 $m$ 为两接头之间的单排步数。保留纯胞 Hessian 的衰减根再平衡界面排斥与体费，本身是已有线性尾思想的应用。此处的特殊性在于两端是非局部磁场的真实接头，不能只在固定 $m$ 下近似最优能量。即使 $m$ 使 $3^{-m}$ 小于任意 $d$ 的负幂，(P13) 仍有相对的交互误差界，(P3)、(P6) 还把长段的净长度偏差与压强联系起来。固定次数与总长同时校准后，(F3) 显示将尾率预先换成硬链极限值会漏掉发散的步数。

Dodgson 的图 8 与正文用两种链的低维变分态比较得到共存区线性相分数。Cartarius 等还给出有限环共存区和孤子型结构的近似方程。它们是讨论有限尺寸效应时必要的物理对照。(M1)–(M8) 取相同整数次数，扫过连续横长，比较真实极小场的两侧长度导数。它们给出纯支向两接头支跳跃的唯一性，范围是两个端点各自指定的成核窗。对三次试验 (Y1)–(Y4)，相邻偶数间隔为二是整数性本身。需要证明的是在同一背景场下两个邻近真实转变的位置、共同平移量、带有界余项的折线极限以及中间奇数费用的校准。未在上述可查版本中找到这组量词下的公式。

作为解析系数的数值检查，可只解 DT3 的四个主部方程 $-V'(h)=p$、$-V'(r)=r/2$、$-2V'(2g)+g/2=p$、$\phi_1(h)+ph=\phi_2(g)+pg$。例如 $d=37500$ 时，按指数缩放的 Bessel 函数计算，$d(\operatorname{arcosh}(h/p-1)-\log 3)$ 约为 $-1.660218$，$g^3\phi_2''(g)/(2d)$ 约为 $0.015628$，$g^5\phi_2'''(g)/(6d^2)$ 约为 $-0.002605$。此计算只核对符号与归一化，未代替全场证明。

## 计算资料

在 [附件目录](reproduction/) 中使用支持 128 位整数的 GCC，按 C++20 编译，启用未定义行为检测和出错即停，运行 [DB-check.cpp](reproduction/DB-check.cpp)，并以 Python 3 直接运行 [DY-check.py](reproduction/DY-check.py) 和 [EW-check.py](reproduction/EW-check.py)。保留断言，EW 从同一目录载入 DY。相应程序正文见下文及第四卷。

### DB-check.cpp

~~~cpp
#include "cmath"
#include "iostream"
#include "array"
#include "cstdlib"
#include "cstdint"
#include "algorithm"
using namespace std;
using Z=long long;
constexpr int P=35;
constexpr Z D=1LL<< P;
using W=__int128_t;
struct I{Z l,h;I(Z a,Z b):l(a),h(b){} I(Z n=0):l(n*D),h(n*D){}};
I frac(Z n,Z d=1000){return {n*D/d,(n*D+d-1)/d};}
I operator+(I a,I b){return {a.l+b.l,a.h+b.h};}
I operator-(I a,I b){return {a.l-b.h,a.h-b.l};}
I operator*(I a,I b){
 W p=(W)a.l*b.l,q=(W)a.h*b.l,r=(W)a.l*b.h,s=(W)a.h*b.h;
 return {Z(min({p,q,r,s})>>P),Z((max({p,q,r,s})+D-1)>>P)};
}
I sq(I a){I t=a*a;t.l=max(t.l,0LL);return t;}
Z root(Z n){
 if(n<=0)return 0;
 Z h=sqrt(double(n)*D);
 while((W)h*h>(W)n*D)--h;
 while((W)(h+1)*(h+1)<=(W)n*D)++h;
 return h;
}
I rt(I a){return {root(a.l),root(a.h)+1};}
I inv(I a){if(a.l<(D>>4))abort();return {Z((W)D*D/a.h),Z((W)D*D/a.l+1)};}
I pos(I a){return {max(a.l,0LL),max(a.h,0LL)};}
I box(I a,I b){return {a.l,b.h};}
I neg(I a){return I(0)-a;}
I two(2), one(1), zero(0), half=frac(1,2), da=box(half,frac(508)), C=frac(5,2),kk=frac(23,10), R0=frac(614),cut=frac(305);
I limU=box(zero,half),limV=box(neg(half),half);
unsigned long long nodes=0;
using Grid=array< I,5>;
bool bad(I a,I range){return a.l>range.h || a.h< range.l;}
bool test(const Grid &b,bool pair){
 I r=b[0],U=b[1],V=b[2],S=b[3],T=b[4];
 I u=r*U,v=r*V,s=r*S,t=r*T;
 if(bad(u,limU)||bad(v,limV)||bad(s,box(neg(cut),cut))||bad(t,box(neg(cut),pair?cut:R0)))return true;
 I E=S+T, e=r*E;
 if(bad(e,box(neg(R0),R0)))return true;
 I coeff=one-C*s;
 if((da*U+r*(sq(U)-sq(S))).h<0)return true;
 I g=half-u,h=half+v;
 I X=rt(one-sq(g)),Y=rt(one-sq(h));
 I y=box(Y.l>=(X-e).l?Y:X-e,rt(frac(3,4)+(one+da)*u-sq(s))-e);
 I a=(y+two*s+t)*half, b1=(y+t)*half,c=(y-t)*half;
 if(y.l>y.h||bad(a,box(frac(310),R0))||bad(b1,box(frac(310),R0))||bad(c,box(pair?frac(310):zero,R0)))return true;
 I shift=sq(E)*inv(one+rt(one-sq(e)));
 if((V-U+r*shift).h<0)return true;
 I E0=(U+V)*(one+v-u)*inv(X+Y);
 I A=pos(E0-E), B=pos(E-E0);
 I f=pair?one:half;
 I cost=A*(two*Y+r*A)+f*coeff*B*(two*X+r*B);
 I f2=sq(T)-sq(V)+f*(sq(S)-sq(U)+C*S*(da*U+r*(sq(U)-sq(S))));
 if(pair)f2=f2+kk*V*T;
 I best=da*(V-f*U)+r*f2+cost;
 if(best.l>0)return true;
 I other=f2-da*shift;
 if(other.l>0 || (da*(one-f)*U+r*other+cost).l>0)return true;
 return false;
}
void run(Grid &b,bool pair,int d=0){
 ++nodes;
 if(test(b,pair))return;
 Z w=0;int id=-1;
 for(int i=0;i<5;i++)if(b[i].h-b[i].l>w){id=i;w=b[i].h-b[i].l;}
 if(w<1000||nodes>150000000){
  cerr<<"failed "<< pair<<" nodes "<< nodes<<" depth "<< d<< endl;
  for(auto v:b)cerr<<(double)v.l/D<<","<<(double)v.h/D<<" ";
  cerr<< endl;exit(1);
 }
 I a=b[id];Z m=(a.l+a.h)>>1;
 b[id]={a.l,m};run(b,pair,d+1);b[id]={m,a.h};run(b,pair,d+1);b[id]=a;
}
void share(I u,I s){
 ++nodes;
 I X=rt(one-sq(half-u));
 I gain=(half-frac(5,4)*s)*(da*u+sq(u)-sq(s));
 if((frac(280)*sq(X-s)-gain).l>0)return;
 if(u.h-u.l<512&&s.h-s.l<512)abort();
 if(u.h-u.l>s.h-s.l){Z m=(u.l+u.h)>>1;share({u.l,m},s);share({m,u.h},s);}
 else{Z m=(s.l+s.h)>>1;share(u,{s.l,m});share(u,{m,s.h});}
}
int main(){
 if((Z(-3)>>1)!=-2)abort();
 share(limU,box(neg(cut),cut));
 cout<<"share "<< nodes<< endl;
 for(int p:{0,1})for(int i=1;i<=4;i++)for(int sign:{1,-1}){
  if(i==1&&sign<0)continue;
  I m=box(I(-1),one);
  Grid g={box(zero,R0),box(zero,one),m,m,m};g[i]=I(sign);
  run(g,p);
  cout<< p<<" "<< i<<" "<< sign<<" "<< nodes<< endl;
 }
}
~~~

### DY-check.py

~~~python
"""Integer-only enclosure for the strong competition interface in DY7.
Run with Python 3, without -O.  No nonstandard packages."""
from fractions import Fraction as F
from concurrent.futures import ProcessPoolExecutor

if not __debug__:
    raise ValueError("Assertions must be enabled")
B, H, A, N = 368, 64, 18, 160
S = 1 << B
T = F(17, 2)
X = F("1.509990676945072089152775061290982570554915320883075459898188")
lo, hi = X-F(2,10**60), X+F(2,10**60)
# A/(1-A t) majorizes both series. Derivative tail majorizes value tail.
q = F(A,H)
tail = 1+int(S*A*H*q**(N+1)*((N+1)-N*q)/(1-q)**2)

def product(arr,other,k,d):
    c = r = 0
    for j in range(k+1):
        x,e=arr[j]
        y,f=other[k-j]
        c += x*y
        r += abs(x)*f+(abs(y)+f)*e
    return ((c >> B)//d, (r >> B)//d+2)

def start(value):
    (x,e),(v,r)=value
    assert abs(x)+e<=A*S and abs(v)+r<=A*A*S
    return [(x,e),(v//H,r//H+2)]

def advance(seq):
    x=r=v=f=0
    for i,(a,b) in enumerate(seq):
        x+=a
        r+=b
        v+=i*a
        f+=i*b
    return (x,r+tail),(H*v,H*f+tail)

def bounds(value):
    x,e=value
    return F(x-e,S),F(x+e,S)

def run(pair):
    low,high=pair
    m=int((low+high)*S/2)
    r=2+int((high-low)*S/2)
    U=((S,0),(m,r))
    V=((S,0),(-m,r))
    for _ in range(int(T*H)):
        a,b,c=start(U),start(V),[]
        for k in range(N-1):
            d=H*H*(k+1)*(k+2)
            c.append(product(a,b,k,1))
            a.append(product(c,b,k,d))
            b.append(product(c,a,k,d))
        U,V=advance(a),advance(b)
    return list(map(bounds,(*U,*V)))

def main():
    with ProcessPoolExecutor(max_workers=3) as pool:
        L,R,M=list(pool.map(run,[(lo,lo),(hi,hi),(lo,hi)]))
    # undershoot and overshoot
    assert L[3][0]>0 and R[2][1]<0
    u,du,v,dv=M
    assert u[0]>16 and u[1]<18 and v[1]< F(1,10**22)
    # u(z+T) <= 18+2z, v(z+T) <= v(T)*exp(-16 z)
    assert 2*hi*hi-1 < 4
    err=v[1]**2*(18*T/32+(18+2*T)/32**2+F(4,32**3))
    left=u[0]-T*du[1]-err
    right=u[1]-T*du[0]
    assert left>0
    low=F("1.72917500720008937976")
    high=F("1.72917500720008937977")
    assert low**4*(2*hi*hi-1)<(8*left/3)**4
    assert high**4*(2*lo*lo-1)>(8*right/3)**4
    print("1.72917500720008937976 < S < 1.72917500720008937977")

if __name__ == "__main__":
    main()
~~~
