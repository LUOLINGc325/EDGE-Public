# 三相平面导体的霍尔曲线合成与有限观测的精确非唯一性

目标读者为研究复合材料、磁输运和逆问题的读者。

## 摘要

同号载流子的局部霍尔电阻率都随磁场线性增加，宏观曲线可以有多大的自由度？在平面周期 Drude 模型中，固定任意两种正的霍尔斜率和任意正的三相面积比。允许两档纵向电阻率随设计改变时，我们证明，在远离零的紧正场区间上，有效霍尔电阻率除以场强的 $C^k$ 闭包恰为取值不越过两个局部斜率的全部 $C^k$ 函数。实现者可限于四重旋转对称、有限矩形剖分的单胞。给定有限组正场点，甚至可使一批单胞使用完全相同的三种材料并在各点具有相同的完整电阻率张量及其前若干阶导数，而下一阶霍尔导数可在任意预定有界范围内独立指定。证明分别控制层合中的霍尔权重和纵向响应，再用连续的有限周期构造与不动点定理消除插值误差。我们还给出两相障碍、一般几何的对数型斜率上界、任意方向序贯层合的平方根对数匹配阶，以及与同号并联多带模型的可检验区别。

## 精确命题

设 $J$ 为逆时针直角旋转。稳恒二维介质的物理定律为 $E=\rho j$，$\operatorname{curl} E=\operatorname{div}j=0$，采用单位平坦环面上的周期边界条件。给定平均电流，以平均电场定义有效电阻率 $\rho_*^{\rm phys}$。记 $H(B)=(\rho_{*,21}^{\rm phys}-\rho_{*,12}^{\rm phys})/2$。固定单位，令 $0< a< c$，$\Delta=c-a$。只用如下三种各向同性材料，$T>1$，

$$
 \rho_i(B)=r_i I+(a+\Delta h_i)BJ,\qquad
 A=(T^2,0),\quad L=(T^{-1},0),\quad U=(T^{-1},1).
 \tag{1}
$$

数对为 $(r_i,h_i)$。三相面积比 $\theta=(\theta_A,\theta_L,\theta_U)$ 严格为正且总和为一。每个设计的材料与几何在整个扫场过程中固定。记 $F(B)=(H(B)/B-a)/\Delta$。

**定理 1（整段曲线）。** 对任意 $I_0=[u,v]\subset(0,\infty)$，$u< v$，任意非负整数 $k$，在保持 $\theta$ 精确不变、单胞有四重旋转对称且由有限多个矩形组成的条件下，

$$
 \overline{\{ F|_{I_0}\}}^{C^k(I_0)}
 =\{f\in C^k(I_0):0\le f\le1\}.
 \tag{2}
$$

左侧取遍 $T$ 和单胞。逼近可对任意充分大的 $T$ 实现。一般的无限精度曲线不要求由单个设计实现。

**定理 2（精确有限数据）。** 固定不同正场点 $b_1,\ldots,b_m$、整数 $k\ge1$、$0<\delta<1/2$ 和有限 $M>0$。对任意充分大的同一个 $T$，存在一组共同的纵向响应数据，使得对任意

$$
 z_{i0}\in[\delta,1-\delta],\qquad |z_{ij}|\le M\quad(1\le j\le k)
$$

均有定理 1 中的一个真实有限单胞，满足

$$
 F^{(j)}(b_i)=z_{ij},\qquad
 \rho_*^{\rm phys}=s(B) I+H(B)J,\qquad
 s^{(j)}(b_i)=d_{ij}(T)\quad(0\le j\le k).
 \tag{3}
$$

数据 $d$ 独立于 $z$，由构造选取，不主张可任意指定。这里和下文的有限单胞仍按无限周期延拓求有效量。固定所有低阶数据后，由 $H=B(a+\Delta F)$，在每点改变 $F^{(k)}$ 可独立改变 $H^{(k)}$，系数为 $\Delta b_i$。特别地，对任何预先指定的有限斜率范围，可以让相同的材料、配比和各点相同的完整名义张量与其中任意一组斜率相容。所需的 $T$ 可依赖该范围。

## 正文

### 1　问题与已有结果

经典平面霍尔变换和有效张量可达集见 Milton [1]。Briane 与 Milton [2] 给出多相无指定比例时各向同性有效电阻率的刻画，另在指定比例时刻画给定负载的平均电流。逐场选取一个可达张量，并不保证同一几何能实现这些选择。复合材料函数合成已有丰富理论，尤其是互易问题的有理 Stieltjes 函数及连续分式 [3]。本文利用非互易横向项引起的纵阻变化，在一个固定几何内产生依场强而变的选择权重。三维弱场中反号的实验 [4] 和同号相的最优界 [5] 讨论另一种可观测量。这里 $H(B)$ 在正场始终为正，能够反号的是导数。已有二维非均匀异常霍尔效应的值域及涂层构造 [6] 也需与本问题区分。

两相的障碍见第 7 节。两相经典消场变换 [1] 所用的圆关系要求各相的 $r_i^2+\mu_i^2$ 是反对称条目 $\mu_i$ 的同一个仿射函数。式 (1) 中 A 与 L 对应同一个条目却有不同的纵阻，U 又排除了共同平移即可消场的情形，故该归约不能直接套用。三相中，只要 $a< c$，即使 $c/a$ 任意接近一，定理 2 仍使 $H'$ 的全设计下确界为负无穷。若所有局部斜率相同，则去掉常数反对称项即可得 $H=aB$。由此确定纵阻允许任意有限反差时，同号三相类的普适单调性分界。这里的保证涵盖给定正配比，失败只需选用式 (1) 的材料。它不预言每组三相都会失去单调性。

### 2　对偶化、值域与层合公式

令 $P=Jj$，$Q=JE$，则 $P$ 无旋、$Q$ 无散、$Q=\rho P$。这样可将 $\rho$ 直接作为电导型系数求均匀化，所得有效矩阵是 $J\rho_*^{\rm phys}J^t$，霍尔项不变。常数倍 $J$ 作用于梯度后无散，因此减去 $aBJ$ 只从有效矩阵减去同一项。以下采用 $b=\Delta B$，系数为 $D=rI+bhJ$，有效矩阵写作 $S+b fJ$，$S$ 对称，$F(B)=f(\Delta B)$。换元不影响两定理，有限数据盒按 $\Delta^{-j}$ 放大或缩小。

取列为两组平均梯度 $e_1,e_2$ 所对应解的梯度矩阵 $P$。正定有界保证周期解存在且梯度唯一。由周期分部积分及行列式的零拉格朗日性质，

$$
 D_*=\langle P^t D P\rangle,\qquad
 f=\langle h\det P\rangle,\qquad \langle\det P\rangle=1 .
 \tag{4}
$$

对每个固定实场，$D,D^{-1}$ 的对称部分均一致正定。Alessandrini 与 Nesi [7，定理 4.1，式 (4.5)] 对单位平均梯度的周期解给出 $\det P>0$ 几乎处处。故 $0< f<1$，这给出 (2) 的必要性。解析性由第 5 节的复场论证保证。

简记对角对称部的响应为 $(x,y,f)$，即对角元为 $x,y$，反对称项为 $bfJ$。$L_x(P_1,P_2;t)$ 代表法向为第一轴、第二子体占比 $t$ 的层合。写 $w_1=1-t,w_2=t$，有

$$
 x=\left(\sum_i w_i/x_i\right)^{-1},\qquad
 f=\sum_i (xw_i/x_i)f_i,\qquad
 y=\sum_i w_i y_i+
 \frac{t(1-t)b^2(f_1-f_2)^2}{(1-t)x_2+t x_1}.
 \tag{5}
$$

事实上切向梯度 $p_2$ 与法向通量 $q_1$ 逐层相同，$p_{1i}=(q_1+bf_i p_2)/x_i$，回代 $q_{2i}=bf_i p_{1i}+y_i p_2$ 并平均即得。$L_y$ 交换 $x,y$。多子体用相同权重，末项为 $b^2\sum_i w_i(f_i-f)^2/x_i$。以下先用此公式递归定义理想响应，再实现有限单胞。

### 3　把场强变成混合权重

下文的渐近式对任意固定紧正场区间在 $C^k$ 中成立。凡含辅助实参数，均在指定紧集上一致。证明只对固定深度取 $T\to\infty$。

**引理 3（两个纵阻尺度）。** 取

$$
 V=L_y(L,U;1/2),\qquad D_0=L_x(V,A;1/2).
$$

则 $x_V=T^{-1}+b^2T/4,\ y_V=T^{-1},\ f_V=1/2$，进而

$$
 x_{D_0}/T\longrightarrow b^2/2,\qquad y_{D_0}/T^2\longrightarrow 1/2.
 \tag{6}
$$

这是 (5) 的直接代入，且 $f_{D_0}\to 1/2$。若子体 $P$ 满足 $x_P=o(K),y_P=O(1),f_P=O(1)$，$1\ll K\ll T$，构造两个备选体

$$
 P^0=L_y(P,D_0;2K/T),\qquad P^1=L_y(P,A;K/T^2).
$$

其 $x/K$ 分别趋于 $b^2,1$，而 $y$ 保持有界，$f-f_P=o(1)$。确实，对加入比例 $t$ 的辅助体 $W$，新 $y$ 为 $y_P/(1-t+t y_P/y_W)$，其霍尔权重为 $t y_P/((1-t)y_W+t y_P)$，加在 $x$ 算术平均之外的项为 $O(t/T^2)$。这些写法从不要求 $y_P$ 远离零。除去显式尺度，各分母在极限均远离零，乘积和倒数的求导规则证明上述一致断言。

**引理 4（系数位于零与一之间的 Bernstein 多项式）。** 设 $n\ge1$，$K_j=T^{j/(n+2)}$。取深度 $n$ 的完全二叉树，离叶 $j$ 层时，先对左、右子体分别作引理 3 的第零、第一种操作，取 $K=K_j$，再等比例作 $L_x$。由 (5) 所得左权重趋于

$$
 p(b)=\frac1{1+b^2}.
$$

每级产生 $x=O(K_j)$ 且 $x/K_j$ 的极限严格为正，$y=O(1)$，因为 (5) 的附加项为 $O(1/K_j)$。
为让叶子取得任意 $c_l\in(0,1)$ 而又控制其纵阻，先将 $L,U$ 各自与 $A$ 作 $L_y$，第二子体占比 $T^{-2}$。两者均有 $x\to1$、$y=O(1/T)$，霍尔系数分别趋于零和一。再将二者作 $L_x$，第二体占比 $c_l$，即有 $f\to c_l$ 且 $x,y=O(1)$。令路径左转 $l$ 次的叶子使用此值。故树根 $P$ 满足

$$
 f_P\longrightarrow \mathcal B_n(c;p)
 =\sum_{l=0}^n {n\choose l} c_l p^l(1-p)^{n-l},
 \qquad x_P=O(K_n),\quad y_P=O(1).
 \tag{7}
$$

各步估计对闭子区间内变化的叶参数一致。注意薄层与其后的层合方向垂直，才使纵阻改变混合权重，同时保留子体的霍尔信息。

### 4　精确配比与纵向自由度

令 $W=T^{(n+1)/(n+2)}$。再使用 $d$ 个正参数 $u_j$，均在固定正紧区间内变化，选取不同常数 $\sigma_j>0$。先把树放在总比例 $\lambda$ 的核心中，其中 $0<\lambda<\min_i\theta_i/4$。核心以外的材料由下述配比补偿体承担。

为描述补偿体，先确定最后还需添加哪些薄层。以 $C=L_y(L,A;1/T)$，$C'=L_x(C,A;1/2)$，则 $x_{C'}/T\to 2,\ y_{C'}/T^2\to1/2$。定义

$$
 \tau_j=\frac{\sigma_j}{4+\sigma_j},\qquad
 D_j=L_x(C',D_0;\tau_j),\qquad
 \frac{x_{D_j}}T\longrightarrow \psi_j(b)=
 \frac{2}{1-\tau_j}\frac{b^2}{b^2+\sigma_j}.
 \tag{8}
$$

这是 $[(1-\tau_j)/2+2\tau_j/b^2]^{-1}$，并有 $y_{D_j}/T^2\to1/2$，$f_{D_j}=O(1)$。在补偿后的主体上，依次加入法向为第二轴的 $D_j$ 薄层，比例分别为 $u_j W/T$，最后以 $L_x$ 加入比例 $W/T^2$ 的 $A$。这些比例相对于每次所得整体。若成品中所有这些薄层合占 $\eta=o(1)$，对三种物质贡献的总比例向量为 $\xi$，则 $\sum_i\xi_i=\eta$，均为连续的已知量。设 $v_P$ 为树根的比例向量。

在加薄层之前，将 $P$ 和补偿体按占比 $\lambda,1-\lambda$ 作 $L_x$。补偿体为三相直接按下式作法向第二轴的层合，

$$
 v_R=\frac{(\theta-\xi)/(1-\eta)-\lambda v_P}{1-\lambda}.
 \tag{9}
$$

故核心占比 $\lambda$ 以加末端薄层前为准。对足够大 $T$，三个分量一致远离零，总和为一。由 (5)，$x_R\ge(v_R)_A T^2$，$x_R/T^2=(v_R)_A+O(T^{-1})$，$y_R=O(T^{-1})$，$f_R=O(1)$。所得主体满足 $x=O(K_n),y=O(1)$，补偿体的霍尔权重为 $O(K_n/T^2)$，故极限 (7) 不变。由于每个 $D_j$ 的 $y$ 为 $T^2$ 量级，引理 3 中的薄层估计依次适用，此时让已有 $x=O(W)$，算术平均中损失仍为 $o(W)$。最后一个 $A$ 的 $x$ 为 $T^2$，故最后的 $L_x$ 将 $y$ 提升到 $W$ 量级且不改变 $x$ 的首项。得到

$$
 f\to\mathcal B_n(c;p),\qquad
 x/W\to\sum_{j=1}^d u_j\psi_j,\qquad y/W\to1 .
 \tag{10}
$$

所有比例均与场强无关。所有估计仍在 $C^k$ 中一致成立，因涉及 $v_R$ 的分母取出尺度后由固定正配比控制。

把单位方形等分成四个象限，依次放置以上理想体及其依次旋转直角的副本。四份的霍尔项相等，可抽出常数倍 $J$。剩下的对称系数行列式均为 $xy$，有效矩阵为 $\sqrt{xy}\,I$。具体地，对任意平面系数 $C$，将无旋场和无散通量旋转直角并互换，得到 $(J^t C^{-1}J)_*=J^t C_*^{-1}J$。此处对称系数的对偶等于自身除以 $xy$，故有效行列式也是 $xy$。旋转对称和正定性即给断言。这样，理想体的 $s/W$ 趋于 $(\sum_j u_j\psi_j)^{1/2}$，与叶参数无关。

### 5　从连续参数族到有限周期单胞

**引理 5。** 固定足够大的有限 $T$、有限树和上述紧参数盒。对任意容差，可构造一族关于参数依测度连续的有限矩形单胞，精确保持每种材料的配比和最终的四重旋转对称，并使有效矩阵一致地在场变量 $C^k$ 范数下逼近理想值。

**证明。** 先说明一次组装。子单胞已给定，依参数在测度中连续。所有非零层宽和每个节点中出现的各材料比例都有正的统一下界，允许依赖固定的 $T$ 和树。用整数频率 $N$ 在宏观各层中平铺相应子体并裁切。在每层内靠一侧保留该层面积的 $N^{-1/2}$ 暂不平铺。裁切四周与未满周期格相交的总面积为 $O(N^{-1})$，与子体内部复杂度无关。故每层中每种所需材料的剩余量为层面积乘其子体比例再乘 $N^{-1/2}$，加 $O(N^{-1})$，充分大 $N$ 时均为非负。缺席材料始终缺席。将保留部分按这些剩余量依固定次序分为矩形即可。相邻参数下移动的层界只改变面积趋零的区域，已铺部分在测度中连续，因而剩余量和补齐操作也连续。最外层四象限可在一个象限内铺整数个完整子胞，再逐次旋转复制。

验证一次组装在实场上收敛。取任意收敛的参数列，$N\to\infty$。固定实场时各系数有公共椭圆性与有界性，宏观周期解梯度和通量在 $L^2$ 中有弱收敛子列，势减去仿射部分在 $L^2$ 中强收敛。每个极限宏观层内部任意紧子集最终只见对应的快速周期介质。在该层中，对任意向量 $e$ 取随参数变化的转置子胞正确子场 $e+\nabla w_N$，其通量无散。子胞系数依测度收敛且一致有界，梯度强收敛，因为差方程的能量估计将梯度差控制于系数差乘极限梯度的 $L^2$ 范数，后者趋零。通量亦强收敛。因此拉回到频率 $N$ 后二者分别弱收敛到 $e$ 和子体有效矩阵的转置作用于 $e$。这里转置与均匀化可交换，直接用原、伴随周期解互测即得。快速修正势 $w_N(Nx)/N$ 取零均归一后强趋零。

把宏观真实通量与快速转置梯度的点积，改写为真实梯度与快速转置通量的点积。两边乘层内光滑紧支函数积分，将两边梯度分别分部积分，通量无散，势强收敛。极限给出 $e$ 与宏观通量的点积等于宏观梯度与子体转置有效通量的点积。取两坐标向量即识别层内本构。宏观界面零测，全局梯度与无散条件在弱极限中保留，唯一性给出所求组装极限。这一论证也适用四象限。紧性和极限响应对参数的连续性给出一致收敛，后者仍由相同差方程估计得到。

对任意有限 $T$，在 $|\operatorname{Im} b|<1/(2T)$ 内复场算子的实部强制性至少为 $1/(2T)$，因为 $|h|\le1$。周期梯度方程的算子逆局部由 Neumann 级数给出，矩阵元全纯且在紧集上一致有界。对上述任意收敛参数列用正规族和实区间唯一性，再用 Cauchy 公式，得到所有固定有限阶场导数的一致收敛。实场上有限微胞对参数的连续性也由同一论证提升到 $C^k$。从叶到根作有限次组装时，先将子体误差取得足够小，再选母层铺设频率。理想层合的有理公式在固定紧正定范围内连续。最外层的四个旋转副本即使含小的对称非对角误差，也有相同霍尔项、相同对称行列式，故第 4 节的等方化公式仍连续适用。这样每次所需频率都是有限整数，对整个参数盒可共用。这证明了引理。

### 6　两项主定理的证明

在正场紧区间上 $p$ 是到 $(0,1)$ 某个闭子区间的光滑坐标变换。给定 (2) 右侧函数，先将其向 $1/2$ 收缩任意小的比例。改用 $p$ 坐标，将其延拓为 $[0,1]$ 上取值严格介于零和一的 $C^k$ 函数 $g$。例如在两端接上端点 Taylor 多项式，并在仍有余量的短区间内用光滑截断过渡至端点常数。取 $c_l=g(l/n)$。Bernstein 逼近在 $C^k$ 中成立，因为其 $j$ 阶导为降阶到 $n-j$ 的 Bernstein 和，系数是 $n(n-1)\cdots(n-j+1)$ 乘步长 $1/n$ 的 $j$ 阶前向差分。由逐次积分，这些系数一致逼近 $g^{(j)}(l/(n-j))$（取 $n>k$）。连续函数的 Bernstein 一致收敛由二项分布方差至多 $1/(4n)$ 和一致连续性给出。对紧的 $C^k$ 函数族该结论一致成立。依次选 $n$、任意充分大的 $T$、最后选引理 5 的有限铺设频率，就得到 (2)，此处 (10) 取 $d=1,u_1=1$ 即可。

现在证明 (3)。下文大写 $B$ 为物理场，小写 $b$ 为归一化变量。记 $t_i=\Delta b_i$，其中带下标的 $b_i$ 沿用定理 2 的物理场点记号。先将数据转换为在 $t_i$ 处对 $b$ 的导数，取 $d=m(k+1)$，用 $\mathcal J$ 表示各 $t_i$ 点从零阶至 $k$ 阶的取值组成的向量。稍微加大给定的闭数据盒，保留零阶值与零、一之间的正距离。对扩大盒内任一向量 $z$，取一个函数 $g_z$，在 $p$ 坐标满足 $\mathcal J[g_z(p(b))]=z$。具体地，在各场点附近写以 $z_{ij}/j!$ 为系数的局部多项式，用互不相交的光滑截断将它们接到常数 $1/2$。因数据有界，可统一选取小支撑以保持正余量。回到 $p$ 坐标，两端取 $1/2$。所得函数连续依赖参数，构成 $C^k$ 紧族。

纵向控制矩阵 $C$ 的第 $j$ 列为 $\mathcal J\psi_j$。若某线性组合的这些数据为零，在变量 $b^2$ 下除以非零因子 $b^2$，通分即有次数至多 $d-1$ 的多项式在正节点共有至少 $d$ 个计重零点。因此多项式恒零，在 $-\sigma_j$ 取值即知系数全零，故 $C$ 可逆。令 $u$ 在 $[1/2,3/2]^d$ 中变化。

将 $g_z(l/n)$ 用于 (7)，构造引理 5 的真实连续单胞族。由 (7) 至 (10) 及引理 5，连续映射

$$
 \Phi(z,u)=\big(\mathcal J f,\ C^{-1}\mathcal J[(s/W)^2]\big)
 \tag{11}
$$

可一致地任意接近 $(z,u)$。具体顺序是先取同一个大 $n$，再对任意足够大的 $T$ 取适用全盒的有限频率。对原盒内任意 $z^*$，令 $v_*=(z^*,\mathbf 1)$，取小于其到扩大盒边界距离的统一正半径。在以 $v_*$ 为心的闭球上，当一致误差小于该半径时，$v\mapsto v_*+v-\Phi(v)$ 为闭球自映射。Brouwer 不动点给出 $\Phi(v)=v_*$ 的精确解。第二分量给出

$$
 d_{ij}(T)=W\left.\frac{d^j}{db^j}
 \sqrt{\sum_{\ell=1}^d\psi_\ell(b)}\right|_{b=\Delta b_i}\Delta^j
 \tag{12}
$$

（式中 $b_i$ 为开头的物理场点），因正平方根唯一且其有限阶导数由平方的同阶数据确定。至此已对真实有限单胞而非极限张量完成插值。

### 7　两相障碍和一般几何的反差代价

**两相。** 设仅有两种材料，纵阻 $r_0,r_1$ 可不同，归一斜率为零和一。固定 $b>0$，在分别为 $0,b$ 的霍尔项上同时平移常数，使移后值 $v_0,v_1$ 满足 $v_1-v_0=b$ 且 $r_i^2+v_i^2=D$ 相同。这是一个线性方程，取 $v_0=(r_0^2-r_1^2-b^2)/(2b)$。设移后的系数及有效矩阵为 $G,G_*=S+zJ$。由第 4 节的对偶恒等式和转置互换，$\det G_*=D$。令

$$
 C_i=\langle\chi_i P^tP\rangle,\quad w_i=\langle\chi_i\det P\rangle,\qquad
 S=\sum r_i C_i,\quad z=\sum v_i w_i .
$$

由 (4) 权重非负且和为一。对 $G$ 的伴随问题，平均梯度为单位阵的解梯度是 $P'=JG P(JG_*)^{-1}$，因为 $GP$ 无散且 $G^tJG=DJ$。取偏导时把刚才选定的平移量固定。对正确子方程求导，导数梯度的均值为零，与伴随通量正交，故有效导数为 $\langle P'^t\chi_1 J P\rangle$。代入并提取霍尔部分得

$$
 (bf)'=\frac{r_1\operatorname{tr}((\operatorname{cof}S) C_1)+2zv_1w_1}{2D}
 \ \ge\ w_1^2+\frac{r_0 r_1+v_0 v_1}{D}w_0w_1
 \ \ge\ 2w_1^2-w_1\ \ge -1/8 .
 \tag{13}
$$

第一步使用二维余子式矩阵的线性、$\sqrt{\det C_i}\ge w_i$ 和 $\operatorname{tr}((\operatorname{cof}C_i) C_j)\ge2\sqrt{\det C_i\det C_j}$。前一不等式是梯度两列在相内 $L^2$ 空间的 Gram 面积控制其旋转配对的绝对值（将第二列减去第一列的投影），后一式由正矩阵的算术几何平均得到。第二步用向量 $(r_i,v_i)$ 的夹角。交换两相并反转霍尔符号、平移后得到上界 $9/8$。故两相不具有定理 2 的自由度，且 $c/a\le9$ 保证两相非负微分响应。此前两相定理的全部精细端点在此无需假定。

**一般几何。** 令 $0< m_0\le r\le M_0$，$\kappa=M_0/m_0$，$h$ 只取零和一，允许任意数目的纵阻档。则有与几何及场强无关的估计

$$
 |b f'(b)|\le (2e/\pi)\log(9\kappa).
 \tag{14}
$$

先证明对任一平均梯度 $e_0$，

$$
 e_0^t S e_0=\min_{U=e_0+\nabla u,\ \operatorname{div}j=0}
 \left\langle r|U|^2+r^{-1}|j-bhJU|^2\right\rangle ,
 \tag{15}
$$

其中 $j$ 均值自由。取正负场解 $P_\pm$（本段为向量）及通量 $j_\pm$，令 $U=(P_++P_-)/2,\ j=(j_+-j_-)/2$。此时 $r^{-1}(j-bhJU)=(P_+-P_-)/2$ 为零均梯度，而 $rU+bhJ(P_+-P_-)/2$ 无散，故两个一阶变分均为零，凸性给出最优。目标为正负场相同能量的平均。将纵阻全部换为 $r_*=\sqrt{m_0M_0}$，比较泛函即得 $S\preceq\sqrt\kappa S_*$。在参考材料中减去 $bJ/2$ 后行列式恒定，从而 $\sqrt{\det S}\le\sqrt\kappa\sqrt{r_*^2+b^2/4}$。

对 $z=b\exp(i\phi),|\phi|\le\pi/4$，用系数 $r/z+hJ$ 求复梯度。其实部强制性为 $r\cos\phi/b$，比较正实场得
$\|P_z-P_b\|_r\le |e^{-i\phi}-1|\sec\phi\,\|P_b\|_r$，其中范数是 $r$ 加权的 $L^2$ 范数。故 $\|P_z\|_r\le(1+\sqrt2)\|P_b\|_r$。对有效矩阵之差，左右分别用实场伴随解和复场原解互测，即得到两场局部系数差在这两解之间的双线性配对。在 $S(b)$ 的正交特征轴上取非对角元，实场正负号能量相同，两个方向的范数乘积至多 $(1+\sqrt2)\sqrt{\det S(b)}$。对归一系数与原系数分别使用此式，记 $h_*(z)=zf(z)$，得

$$
 |f(z)-f(b)|\le(1+\sqrt2)\sqrt{\det S(b)}/b,\qquad
 |h_*(z)-h_*(b)|\le(1+\sqrt2)b\sqrt{\det S(b)}/m_0 .
$$

此处 $|e^{i\phi}-1|\le1$，且整体常数缩放不改变梯度。按 $b\ge m_0$ 或 $b< m_0$ 选取前式或后式并用 $0\le f(b)\le1$，得 $|f(z)|\le4\kappa$。故全纯函数 $G(w)=2f(\exp w)-1$ 在实轴模至多一，在 $|\operatorname{Im} w|\le\pi/4$ 模至多 $9\kappa$。分别对上下半带用三线定理，在半径 $\pi/(4\log(9\kappa))$ 的实轴中心圆上模至多 $e$。Cauchy 估计即给 (14)。所以定理 2 中任意扩大的斜率范围确实需要无界反差。

### 8　对迁移率谱解释的限制

在同一单位约定下，将各向同性矩阵 $xI+yJ$ 写为 $x+iy$。独立并联通道的广义迁移率谱模型 [8,9] 为

$$
 \sigma(B)=\int_{\mathbb R}\frac{d\nu(\mu)}{1+iB\mu},\quad
 \nu\ge0,\qquad \rho(B)=1/\sigma(B).
 \tag{16}
$$

允许有限非零正测度和零迁移率，谱权重为电导权重。正 $\mu$ 表示单通道电阻率霍尔项为正。

**推论 6。** 存在式 (1) 的真实周期材料，所有局部霍尔斜率均正，全部实场的完整有效电导可由 (16) 表示，但即使仅拟合两个指定正场点的完整数据，任何这样的谱都必须同时在正负半轴上有质量。

只要求 $H/B$ 上升的定性现象已可由简单两相层合得到。例如先等比例 $L_x(L,U;1/2)$，再与 U 作等比例 $L_y$，内层的 $y$ 随 $b^2$ 增大，其低于一的霍尔系数在外层的权重随之减小。这里强调指定任意两点与任意正配比下的定量分离，以及与完整数据插值的相容性。

先证四重对称单胞的表示。取环面上所有无散平方可积向量场构成复 Hilbert 空间，含常向量，$\Pi$ 为正交投影到此空间。记 $E$ 为常向量嵌入，$R=\Pi r|_{\operatorname{ran}\Pi}$，$K=\Pi(a+\Delta h)J|_{\operatorname{ran}\Pi}$。给定平均电场，投影消去周期梯度涨落，得有效电导 $E^*(R+BK)^{-1}E$。因 $R$ 有正下界，$K$ 斜自伴，$-iR^{-1/2}KR^{-1/2}$ 有界自伴。取 $J$ 的特征值 $i$ 的单位特征向量 $v$，由谱定理，在向量 $R^{-1/2}Ev$ 处的标量谱测度即给 (16)。四重对称保证该标量和其共轭确定整个张量。

若谱支于非负半轴，则 $H(B)/B$ 随 $B>0$ 非增。先取有限原子，记复变量 $\zeta=iB$，电导写为 $d+\sum_j c_j/(\zeta+t_j)$，$d\ge0,c_j,t_j>0$，相同极点合并。非常数情形实轴上各极点之间严格递减，负实极点间各有一零点，$d>0$ 时最左侧另有一零点，按次数已取尽。故倒数在各极点 $-s_j$ 的留数严格负，多项式部分次数至多一、线性项非负。重写为 $A+D\zeta+\sum_j e_j\zeta/(\zeta+s_j)$，其中 $D\ge0,e_j,s_j>0$。从而 $H/B=D+\sum_j e_j s_j/(s_j^2+B^2)$。常数情形显然。一般有限谱由有限原子弱逼近，正场核有界连续，电导实部严格正，点态传递不等式。纯非正谱则不可能给出正的霍尔项。对任意 $0< B_1< B_2$，用定理 2 令 $F(B_1)=1/4,\ F(B_2)=3/4$ 即得推论。若两点 $H/B$ 各自误差小于 $\Delta/4$，上升关系仍保持。该现象说明广义并联解释中的异号成分未必对应局域异号载流子，未声称存在精确的有限带拟合。


### 9　序贯层合的尖锐反差阶

**定理 A。** 沿用第 2 节的 $b,f$，容许两档霍尔斜率 $h\in\{0,1\}$ 及任意 $0< m\le r\le M$，记 $\kappa=M/m$。取遍所有有限深度、任意层方向与任意比例的理想序贯层合及所有 $b>0$，有

$$
 \sup |bf'(b)|\le C\sqrt{1+\log\kappa}.
 \tag{A1}
$$

反过来，任意充分大的反差预算 $\kappa$ 下，仅用式 (1) 的三相、两轴层合即可达到 $-(bf)'(b)\ge c_0\sqrt{\log\kappa}$。这里 $C,c_0>0$ 是绝对常数。下界可转入有限周期单胞，未指定配比。上界针对层合树及其导数收敛极限，不据此对所有微结构断言同阶上界。

#### A.1　层合路径上的两个守恒量

在每个节点以法向为第一轴，选正向正交坐标，写

$$
 S=\begin{pmatrix}x&xz\\xz&y+xz^2\end{pmatrix},\qquad D_s=\det S=xy.
$$

对占比 $t_i$ 的各子体，一律先用父节点的坐标表示。去掉零占比子体，取概率 $p_i=t_i x/x_i$，以 $E$ 表示按此概率对子体求期望。由切向梯度与法向通量连续，和式 (5) 同样消元得

$$
 x^{-1}=\sum_i t_i/x_i,\quad z=\sum_i t_i z_i,\quad f=Ef_i,\quad
 y=\sum_i t_i y_i+b^2\operatorname{Var}(f_i)/x,\quad
 D_s=E D_{s,i}+b^2\operatorname{Var}(f_i).
 \tag{A2}
$$

事实上以 $g,j$ 表示梯度和通量，逐层先解出 $g_1=(j_1+bf_i g_2)/x_i-z_i g_2$，第二通量为 $(z_i+bf_i/x_i)j_1+(y_i+b^2f_i^2/x_i)g_2$，平均即可。令 $w=f(1-f)$，$q=D_s-b^2 w$。于是 $f=Ef_i$，$q=Eq_i$，叶上分别为 $h,r^2$，故 $0\le f\le1$，$m^2\le q\le M^2$。

点号记对 $\log(b^2)$ 求导。每个节点均有 $0\preceq\dot S\preceq S$。为不依赖任意层方向的周期逼近，对子树按体积给叶赋权。平均为 $e$ 的容许梯度由叶向量组成，在每一分叉，子体均值之差平行于该层法向。记其零均变化空间为 $V$。容许通量为 $V^\perp$，等价于每一分叉的子体平均法向通量相等，因为 $V$ 由各分叉上对子体取常值的零均法向变化张成。逐层消元即为该有限维系统求解。对 $\pm b$ 写解为 $P_\pm\in e+V,\ j_\pm=(rI\pm bhJ)P_\pm\in V^\perp$。有

$$
 e^t S e=\min_{U\in e+V,\ j\in V^\perp}
 \left\langle r |U|^2+r^{-1}|j-b h J U|^2\right\rangle .
$$

取 $U=(P_++P_-)/2,\ j=(j_+-j_-)/2$，则 $W=r^{-1}(j-bhJU)=(P_+-P_-)/2\in V$，$rU+bhJW=(j_++j_-)/2\in V^\perp$，一阶变分为零。值为正反场能量的平均，二者由伴随关系相等。令 $j=bk$，上式为关于 $b^2$ 的仿射函数族下确界，每个截距、斜率非负。递推保证可微，得所述矩阵界。

令 $\beta=\dot x/x,\ \gamma=\dot y/y,\ \eta=\sqrt{x/y}\dot z$。在固定场点，对 $S,\dot S$ 同时作合同变换，第二列减去第一列的 $z$ 倍并对应变换行，再用 $x^{-1/2},y^{-1/2}$ 缩放，两矩阵化为单位阵和以 $\beta,\gamma$ 为对角、$\eta$ 为非对角元的矩阵。故 $0\le\beta,\gamma\le1,\ |\eta|\le1$，且

$$
 L=\beta^2+\gamma^2+2\eta^2=\operatorname{tr}((S^{-1}\dot S)^2)\in[0,2]
$$

与坐标无关。由 $\dot p_i=p_i(\beta-\beta_i)$ 及 (A2)，

$$
 \beta=E\beta_i,\qquad \eta=E(a_i\eta_i),\qquad
 a_i=\sqrt{D_{s,i}/D_s},\qquad Ea_i^2\le1 .
$$

于是 $G=E\eta_i^2-\eta^2\ge0$ 且 $E(\eta_i-a_i\eta)^2\le G$。对 (A2) 最后一式求导得到

$$
 \gamma-E\gamma_i=\operatorname{Cov}(a_i^2,\gamma_i)+
 \frac{b^2}{D_s}E\left[(f_i-f)^2(1-\beta_i-E\gamma_i)+2(f_i-f)\dot f_i\right].
 \tag{A3}
$$

#### A.2　用熵控制逐层损失

记 $\mathcal H(s)=-s\log s-(1-s)\log(1-s)$，约定 $0\log0=0$。定义

$$
 A_0=\log q-E\log q_i,\quad B_0=\mathcal H(f)-E\mathcal H(f_i),\quad R=A_0+2B_0 .
$$

由 $u-1-\log u\ge(\sqrt u-1)^2$，有 $E(\sqrt{q_i/q}-1)^2\le A_0$。对二元分布，依次将前式用于 $f/f_i,(1-f)/(1-f_i)$，按 $f_i,1-f_i$ 加权并取期望，零项取极限，得

$$
 E[(\sqrt{f_i}-\sqrt f)^2+(\sqrt{1-f_i}-\sqrt{1-f})^2]\le B_0 .
$$

若 $f=0,1$ 则各子体 $f_i=f$。拆开乘积之差得 $E(\sqrt{w_i}-\sqrt w)^2\le2B_0$，且 $\operatorname{Var}(f_i)\le4B_0$。用向量 $(\sqrt{q_i},b\sqrt{w_i})$ 和 $(\sqrt q,b\sqrt w)$ 的反三角不等式及上面的 $G$ 界，

$$
 w E(a_i-1)^2\le w(q A_0+2b^2 B_0)/D_s\le R,\qquad
 w\operatorname{Var}(\eta_i)\le2wG+2R .
$$

若 $|Y|\le C_1$，将 $w_i-w$ 写成 $2\sqrt w(\sqrt{w_i}-\sqrt w)+(\sqrt{w_i}-\sqrt w)^2$，对 $a_i^2-1$ 类似展开，有

$$
 |\operatorname{Cov}(w_i,Y)|\le2\sqrt{2wB_0\operatorname{Var}Y}+4 C_1 B_0,\qquad
 w|\operatorname{Cov}(a_i^2,Y)|\le2\sqrt{wR\operatorname{Var}Y}+2 C_1 R .
$$

对 $f_i$ 或 $1-f_i$ 同样展开，选均值较小的一项，用 $\min(f,1-f)\le2w$，得

$$
 d=\operatorname{Cov}(\beta_i,f_i),\qquad |d|\le2\sqrt{2wB_0\operatorname{Var}\beta_i}+2B_0 .
 \tag{A4}
$$

令 $U_0=w(\operatorname{Var}\beta_i+\operatorname{Var}\gamma_i+2G)$。关键不等式为

$$
 U_0/2\le E(w_iL_i)-wL+C R+\lambda\operatorname{Cov}(f_i,\dot f_i),
 \qquad \lambda=2(\gamma+E\gamma_i)wb^2/D_s\in[0,4].
 \tag{A5}
$$

确实，$U_0=w(E L_i-L)+w(\gamma+E\gamma_i)(\gamma-E\gamma_i)$。第一项减去 $E(w_i L_i)-wL$ 得 $\operatorname{Var}(f_i) E L_i-\operatorname{Cov}(w_i,L_i)$。因 $L$ 对三个有界变量是 Lipschitz 函数，由 $\eta_i$ 方差界得 $w\operatorname{Var}L_i\le C(U_0+R)$，故此差至多 $U_0/4+C R$。对第二项代入 (A3)，首个协方差的贡献至多 $U_0/4+C R$，平方项的贡献至多 $2\operatorname{Var}(f_i)$，留下 (A5) 的末项。绝对常数 $C$ 各处可变。

#### A.3　沿路径消去子体导数

固定 $b$，按 $p_i$ 从任意节点 $v$ 向下取路径，以 $\mathbb E_v$ 表示其期望，求和遍历路径上所有非叶节点。令

$$
 Z=\max_v\mathbb E_v\sum U_{0,u},\qquad N=\max_v\mathbb E_v\sum |d_u| .
$$

由于 $\mathbb E_v\sum B_{0,u}\le\log2$，由 (A4) 及柯西不等式得 $N\le C(1+\sqrt Z)$。展开平方并在较早节点条件化，有 $\mathbb E_v(\sum |d_u|)^2\le2N^2$。由 $\dot f=E\dot f_i-d$ 和叶上导数为零，$\dot f_v=-\mathbb E_v\sum d_u$。

在边 $u\to i$ 上记 $M_i=M_u+\lambda_u(f_i-f_u)$，$M_v=0$。这是鞅，因 $f$ 为取值于 $[0,1]$ 的鞅，增量正交且 $|\lambda_u|\le4$，末值二阶矩至多 $16$。由 Doob 二次极大不等式，$\mathbb E_v\sup|M|^2\le64$。代入 $\dot f_i$ 的条件期望表达，交换有限求和，

$$
 \mathbb E_v\sum \lambda_u\operatorname{Cov}_u(f_i,\dot f_i)
 =-\mathbb E_v\sum M_u d_u .
$$

其绝对值至多 $8\sqrt2 N$。沿路径累加 (A5)，因 $\mathbb E_v\sum A_{0,u}\le2\log\kappa$，$wL$ 有界，故 $Z/2\le C(1+\log\kappa)+8\sqrt2 N$。解关于 $\sqrt Z$ 的二次不等式得 $Z\le C(1+\log\kappa)$，$|bf'(b)|=2|\dot f|\le2N$，即 (A1)。

#### A.4　达到同阶的构造

令 $n\ge4097$ 为奇数，$K_j=2^j$，$T=2^{2n+10}$，$1/2\le b\le3/2$。在引理 4 的二叉树中改用这些尺度，路径向左次数过半的叶取 $U$，其余取 $L$。由引理 3，$x_{D_0}=2v/(1+v/T^2)$，$v=T^{-1}+b^2T/4$，故 $|2x_{D_0}/T-b^2|\le10/T$，$y_{D_0}\ge T^2/2$。

离叶 $j$ 层时，输入满足 $x\le4K_{j-1},\ y\le16j$，叶上显然。引理 3 的两种预处理使 $x$ 变为 $x+K_j c+e$，其中 $c=b^2$ 或 $1$，且

$$
 |e|\le(10/T+4\cdot2^n/T+18/T^3)K_j\le20\cdot2^n K_j/T .
$$

三项依次来自 $D_0$ 的误差、原有子体权重的减少和 (5) 的附加项。预处理后的 $y$ 至多 $y/(1-2^{n+1}/T)$，$f$ 改变至多 $128 n 2^n/T^3$。合并后 $x\le4K_j$，因为调和平均至多算术平均且 $2+(1+9/4)/2+20\cdot2^n/T<4$。预处理后的 $x$ 均至少 $K_j/8$，所以合并后 $y\le16j/(1-2^{n+1}/T)+(9/16)\cdot8/K_j\le16(j+1)$，完成归纳。

同层各节点 $x$ 的最大差 $\delta_j$ 满足 $\delta_0=0$，$\delta_j\le2\delta_{j-1}+80\cdot2^n K_j/T$，因等比调和平均的两偏导之和至多二。故 $\delta_j\le80j2^nK_j/T$。对预处理后的左右两值 $X_1,X_2$，

$$
 |X_2-X_1-K_j(1-b^2)|\le80j2^n K_j/T,\qquad X_1+X_2\le8K_j .
$$

取 $b_\pm=1\pm32/\sqrt n$。由 $|1-b_\pm^2|\ge48/\sqrt n$ 及 $80n2^n/T\le16/\sqrt n$，在 $b_-$ 时左概率 $X_2/(X_1+X_2)\ge1/2+2/\sqrt n$，在 $b_+$ 时至多 $1/2-2/\sqrt n$。逐层以独立均匀变量耦合，向左次数在 $b_-$ 时随机支配 $\operatorname{Bin}(n,1/2+2/\sqrt n)$，在 $b_+$ 时受 $\operatorname{Bin}(n,1/2-2/\sqrt n)$ 随机支配。根上 $f$ 与过半概率之差至多 $128n^2 2^n/T^3$。由切比雪夫不等式，错误一侧的二项概率至多 $1/16$，故 $f(b_-)>7/8,\ f(b_+)<1/8$。于是 $b_-f(b_-)-b_+f(b_+)>1/4$，中值定理给出某处 $(bf)'<-\sqrt n/256$。严格端点界在充分精细的有限周期逼近下保留。取满足 $2^{6n+30}=T^3\le\kappa$ 的最大奇数 $n$ 得下界。

### 10　复算和适用范围

作为较浅的独立算例，取第 9 节的多数树，改用 $K_j=10^j,\ T=10^{n+1}$，不作末端配比修正。用 Python 3.10 以上运行 `python3 check.py`，以 140 位十进制外向舍入区间逐层传播 $bf$ 及其一阶导。为统一在物理 $B=1$ 复算，算例将纵阻同时乘 $\Delta$，故 $H(B)=aB+\Delta B f(B)$。这是 (1) 的共同纵阻重标度。$n=17,65,99$，$a=1$，$\Delta=1,1/2,1/3$ 时，预期 $H'(1)$ 分别在 $[-0.01301900,-0.01301899]$、$[-0.20565463,-0.20565462]$、$[-0.02863300,-0.02863299]$。数值只核验理想树，真实周期体的严格符号转移用引理 5。

反差、层级和最小尺度未受制造约束。定理 1 与 2 只覆盖有限正场窗口，零场处受奇偶性及低场结构约束。式 (14) 与定理 A 在一般微结构上尚有阶差。空间变化的磁场、接触几何、量子修正和实际材料能否在整个设计区间保持局部 Drude 定律需要另行检验。

## 参考文献

1. G. W. Milton (1988). [Classical Hall effect in two-dimensional composites: A characterization of the set of realizable effective conductivity tensors](https://doi.org/10.1103/PhysRevB.38.11296). Physical Review B 38, 11296.
2. M. Briane, G. W. Milton (2010). [New Bounds on Strong Field Magneto-Transport in Multiphase Columnar Composites](https://doi.org/10.1137/100798090). SIAM Journal on Applied Mathematics 70, 3272–3286.
3. G. W. Milton, M. Putinar (2023). [A theory of composites perspective on matrix valued Stieltjes functions](https://doi.org/10.1016/j.exmath.2022.12.005). Expositiones Mathematicae 41, 186–201.
4. C. Kern, M. Kadic, M. Wegener (2017). [Experimental Evidence for Sign Reversal of the Hall Coefficient in Three-Dimensional Metamaterials](https://doi.org/10.1103/PhysRevLett.118.016601). Physical Review Letters 118, 016601.
5. C. Kern, G. W. Milton (2026). [Limits to the Hall Effect and Other Nonreciprocal Effects in Three-Dimensional Metamaterials](https://doi.org/10.1002/adma.202517068). Advanced Materials 38, e17068.
6. C. Ard, E. Camrud, O. Pinaud, H. Chen (2025). [Bounds and anomalies of inhomogeneous anomalous Hall effects](https://doi.org/10.1038/s42005-025-02064-7). Communications Physics 8, 209.
7. G. Alessandrini, V. Nesi (2009). [Beltrami operators, non-symmetric elliptic equations and quantitative Jacobian bounds](https://arxiv.org/pdf/0707.0727). Annales Academiae Scientiarum Fennicae Mathematica 34, 47–67.
8. Y.-M. Lin et al. (2010). [Multicarrier transport in epitaxial multilayer graphene](https://doi.org/10.1063/1.3485671). Applied Physics Letters 97, 112107.
9. M. K. Hudait et al. (2006). [Carrier compensation and scattering mechanisms in Si-doped InAs$_y$P$_{1-y}$ layers grown on InP substrates using intermediate InAs$_y$P$_{1-y}$ step-graded buffers](https://doi.org/10.1063/1.2349358). Journal of Applied Physics 100, 063705.

## 文献可得性与查新范围

[1,2] 按出版摘要及经典变换定位，未据此排除全部等价表述。[3,4,5,6,8,9] 核查有关模型或结果段落。[7] 依赖的是预印本第 4 节对周期非对称椭圆方程的结论。本文不以检索空白主张首创。
