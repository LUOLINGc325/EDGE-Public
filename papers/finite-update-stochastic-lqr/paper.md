# 有限次更新的随机线性二次调节器：因果采样、必要频率与状态信息的价值

文韦翔

## 摘要

在固定时域内，执行器每条样本路径至多使用 $N$ 段常值输入。监测端可以随时触发，或必须在每次更新时预定下一时刻。对允许状态及控制进入扩散系数的多维线性二次系统，我们求出两类控制相对连续最优值的精确渐近首项。首项由连续最优反馈的局部波动矩阵与一项可预测资源分配问题决定。即使允许任意停时和任意起点可测的输入值，仍无法改进事件类常数。正则化椭球触发配合确定性备用网格达到它。反馈扩散完全消失时，损失转为二阶，系数由随机斜率决定。终点局部代价为正时，每一列渐近最优策略的累计更新频率都收敛到同一个随机过程。进一步固定总波动量的有界分布，求得不同信息揭示方式下首项的精确上下界及两端等号判据。总量限制为 $[l,u]$ 时，因果分配相对于事先知道总量的代价比的上确界为 $1+\frac12\log(u/l)$。即使只取确定系数的标量乘性噪声系统，这一比值也没有跨系统的统一上界。进一步只让执行器看见实际反馈输出，发现即使这足以执行连续最优控制，有限次更新仍可能付出额外代价。相对全状态的损失比在相同区间限制下也有上述尖锐上界。在确定光滑系数的线性系统中，全部输出实验同律仍不能识别增加状态观测的收益，任意弱的非零探测还可使这一收益消失。

## 精确命题

给定 $T>0$、确定初态和式 (1) 的线性系统，同时优化常值输入及分段时刻。初始设置计一段，终点不收费。记 $J_*$ 为全信息连续控制最优值，$J_N^e,J_N^s,J_N^d$ 分别为事件触发、预定下一段时长及确定网格三类的代价下确界。每条路径至多 $N$ 段，允许略去零概率集。监测和计算不收费。

我们求 $N(J_N^i-J_*)$ 的极限，对一阶项为零的全部情形再求 $N^2(J_N^i-J_*)$ 的极限，并确定最优频率与未来信息的影响。定理 1 给出值、实现与信息条件，定理 2 给出任意最优列的必要行为，定理 3 给出固定分布的极值。定理 4 另考察只准监测反馈输出时的最坏比值、实验等价与微弱探测。除第 9.4 节明确说明的变参数极限外，均先固定系统再令 $N$ 趋于无穷。

## 正文

### 1　自由采样从确定轨迹到受扰反馈

Bini 与 Buttazzo [1] 在固定时域联合选择采样时刻与输入，文末第 VIII 节列出高阶量化规则的最优性和受扰闭环两项方向。对光滑确定性轨迹，局部线性函数在长度 $h$ 的区间上的最佳常值是中点值，积分平方误差为斜率平方乘 $h^3/12$。Colombo 等 [2] 已在正则双线性问题中得到非退化密度下的精确首项。本文保留固定时域、自由时刻和零阶保持，研究第二个方向的布朗扰动版本。确定性首项是校准，不作为新增结果。

Rabi、Johansson 与 Johansson [18] 以及 Rabi 与 Johansson [19] 已对受控扩散联合选择停时和零阶保持输入，给出一次切换问题的分析。有限更新、连续监测与传感执行联合设计本身均已有先例。Molin 与 Hirche [3] 区分了逐路径和期望通信约束，Rabi 等 [4] 与 Nar 和 Başar [5] 研究了有限次过程采样。Thelander Andrén 等 [6] 已在平均频率问题中得到多维积分器的椭球和事件增益。Fukasawa [7]、Gobet 与 Landon [8]、Gobet 与 Stazhynski [9]、Ando 与 Fukasawa [10] 建立了随机积分离散化的重要下界和可达性结论。固定干预费用下的局部四次函数和椭球结构见 Cai 等 [11]。状态和输入相关扩散下的常值分段控制也有先例 [14]。固定交易次数下的停时与持仓选择见 [15]，随机时间网格的误差阶见 [16]。逐步揭示信息的在线能量调度已有动态规划方法 [17]。这里直接推导所需的退化版本，不以局部形状、矩阵方程或相同的常系数增益主张新意。

三个预算产生不同的运算。若局部系数为 $a_t^2$，只约束平均用量的连续分配值为 $(E\int a)^2$，拿到全程总量后逐路径分配的值为 $E(\int a)^2$。实际控制还要求在不知道未来时决定当前消耗。相似的适应性分配出现在幂效用消费 [12]，下文也会遇到处理器调速的尾分布规律 [13]。这里的关键问题是从具有内生扩散、任意输入偏置和任意停时的有限控制问题推出适应性分配，并将连续分配重新实现为绝不超支的控制。第 4 节的条件时长构造同时给出逆向结论，排除了用极少数异常长段或大量无效短段改变最优频率的可能。

输出反馈下的平均频率问题见 [6]。随机线性系统的外部行为等价 [20]、预测信息不同造成停止值相异 [21]、连续轨迹经二次变差揭示波动率 [22]、极短实验区分波动率不同的类型 [23] 和弱收敛信道下代价不连续 [24] 均有先例。由 [23] 的两类型模型还可直接推得，若两型原有相同波动率且先验低于尝试阈值，将高型波动率作任意小的正扰动即可用短时试验逼近全信息值，固定任意小的正时间份额也足以区分两型。本文不把定性的跳跃现象作为新结论。观察依赖控制时还必须避免循环构造 [25]。通过交叉变差辨认风险敞口也已有应用 [26]。第 9 节问的是在同一个有限更新问题内，若反馈量本身始终可见，另一组传感器还能带来多少收益。证明给出从任意系统的实际输出实施的上界，并用确定系数的线性系统在输出实验等价约束下逼近该界。

### 2　模型与结果

在通常增广的有限维布朗滤过上，$W=(W^1,\ldots,W^q)$ 和 $V$ 是相互独立的标准布朗运动，合起来生成该滤过。允许省略任一组。系统为

$$
dX_t=(A X_t+B u_t)dt+\sum_j(C_j X_t+D_j u_t)dW_t^j+G_t\,dV_t,\qquad X_0=x.
\tag{1}
$$

状态维数 $n$，输入维数 $m$。除 $G$ 外各矩阵为适配维度的确定性 $C^1$ 时间函数。$G$ 为外生的连续适应矩阵过程，$E\sup_{t\le T}|G_t|^4 < \infty$，可以依赖已出现的两组噪声，变更控制时保持同一过程。不同通道无交叉二次变差是这里的假设。代价为

$$
J(u)=E\left[X_T^\top S X_T+\int_0^T(X_t^\top Q X_t+u_t^\top R u_t)dt\right],
\quad Q,S\succeq0,\quad R\succeq r_0 I,\quad r_0>0 .
$$

连续控制为平方可积的渐进可测过程。有限控制采用停时 $0=\tau_0\le\cdots\le\tau_N=T$，抵达 $T$ 前严格递增，段值为有限的 $\mathcal F_{\tau_i}$ 可测向量，满足相同积分条件。随机积分取可预测版本。事件类 $e$ 无附加约束。预定下一时刻类 $s$ 要求 $\tau_{i+1}$ 在 $\tau_i$ 可测，确定类 $d$ 要求全部时刻确定。一般模型在决策点允许使用全部已有信息，事件端可连续监测。当 $G$ 确定时，下文的实现只需状态信息，$s,d$ 类更只需节点状态。

令 $P(T)=S$，并用省略时间的记法定义

$$
H=R+\sum_jD_j^\top P D_j,\quad
K=-H^{-1}(B^\top P+\sum_jD_j^\top P C_j),\quad
-\dot P=Q+A^\top P+PA+\sum_j C_j^\top P C_j-K^\top H K .
\tag{2}
$$

局部解在 $H>0$ 的区间存在。对 $G=0$ 从任意起点应用伊藤公式配方，得到该区间的最优值矩阵 $P$，下界为零，上界由零控制给出且在固定时域一致有界。故 $H\succeq r_0 I$，解可延至全域。一般 $G$ 的额外期望迹项与控制无关。写 $L=H^{1/2}$，$Y^u=K X^u$，星号表示 $u^*=K X^*$。于是

$$
J_* =x^\top P(0)x+E\int_0^T \mathrm{tr}(PGG^\top)dt,\qquad
J(u)-J_*=E\int_0^T|L_t(u_t-Y_t^u)|^2dt .
\tag{3}
$$

可先对有界控制使用配方，再用线性方程的二阶稳定性取极限。令 $dY^*=f\,dt+F\,d(W,V)$，其中

$$
f=(\dot K+K(A+BK))X^*,\qquad
F=K[(C_j+D_jK)X^*\ (1\le j\le q),\,G],\qquad M=LFF^\top L^\top .
$$

中括号表示按列拼接。用 $f(t,z),F(t,z),M(t,z)$ 表示将 $X_t^*$ 换为 $z$ 后的表达式。

对 $M\succeq0$，设 $a(0)=0$。若 $M\ne0$，以其特征值 $\lambda_i$ 定义唯一正根 $a$ 及同一正交基下的正定矩阵 $U$，

$$
a=\sum_{i=1}^m\frac{\sqrt{a^2+4\lambda_i}-a}{4},
\qquad U_i=\frac1{a+\sqrt{a^2+4\lambda_i}} .
\tag{4}
$$

右端连续递减，零点处为正，无穷处趋零。直接代入得 $\mathrm{tr}(UM)=a$，$2aU+4UMU=I$。取与 $M$ 相乘的迹，记 $\nu_i=\lambda_iU_i$，有

$$
\mathrm{tr}(M)=2a^2+4\sum_i\nu_i^2,\qquad
(1+2/m)a^2\le \mathrm{tr}(M)/2\le3a^2 .
\tag{5}
$$

因此 $a$ 在整个半正定锥连续，$U$ 在非零处连续，零特征值无需取倒数。

对 $p=1,2$ 和连续非负适应系数 $c$，$E\sup c < \infty$，定义

$$
\mathcal V_p(c)=\inf_r E\int_0^T c_t r_t^{-p}dt,\quad
r\ge0\ \text{可预测},\quad \int_0^T r_tdt\le1\quad \text{几乎处处}.
\tag{6}
$$

零分母处 $0/0=0$，正数除以零为无穷。若只允许确定性 $r$，由 Hölder 不等式，值为 $\mathcal D_p(c)=(\int_0^T(E c_t)^{1/(p+1)}dt)^{p+1}$。

**定理 1（值与实现）。** 令 $c_e=a(M)^2$，$c_s=\mathrm{tr}(M)/2$。有

$$
\lim_{N\to\infty}N(J_N^e-J_*)=\mathcal V_1(c_e),\quad
\lim N(J_N^s-J_*)=\mathcal V_1(c_s),\quad
\lim N(J_N^d-J_*)=\mathcal D_1(c_s).
\tag{7}
$$

若 $M$ 恒为零（等价于任一上述极限为零），令 $c_f=|Lf|^2/12$。则

$$
\lim N^2(J_N^e-J_*)=\lim N^2(J_N^s-J_*)=\mathcal V_2(c_f),
\qquad
\lim N^2(J_N^d-J_*)=\mathcal D_2(c_f).
\tag{8}
$$

若此时 $c_f$ 也恒为零，常值 $K_0x$ 精确最优。各式均允许系数在子区间或随机集合上消失。式 (7) 中预定相对事件的首项比在 $[1+2/m,3]$ 内，前提是分母非零。这是旧的局部比值在适应性硬预算下的传递。各向同性非零 $M$ 和秩一非零 $M$ 分别给出端点，例如取 $A=0,B=R=Q=S=I$，仅加常矩阵噪声。零扩散确定性情形恢复 $(\int |L\dot u^*|^{2/3})^3/12$。

**定理 2（最优列的必要频率）。** 取 (7) 或 (8) 中的对应系数 $c$ 和指数 $p$。若 $c_T>0$ 几乎处处，则相应的分配有唯一最优解 $r^*$（乘积测度意义），且耗尽预算。任意一列使放大后的实际损失收敛到该值的合法策略均满足

$$
E\sup_{0\le t\le T}\left|
\frac{\#\{i:\tau_i < T,\ \tau_i\le t\}}{N}-\int_0^t r_s^*ds\right|\longrightarrow0 .
\tag{9}
$$

无需事先限制最小间距、最大间距、输入偏置或各段条件矩比。零点处的唯一性来自预算耗尽。终点假设仅用于此必要性结论。

### 3　适应性分配的存在与离散化

**引理 1。** 式 (6) 有最优解。任意极小化列在 $\{c>0\}$ 上依乘积测度收敛到相同解。若 $c_T>0$ 几乎处处，则在全域 $L^1(dt\,dP)$ 收敛。

**证明。** 常数率给出有限值。两个近优解的平均仍可行，故积分的凸性缺口趋零。在 $c\ge b>0$ 且两个率均不超过 $D$ 的区域，函数 $c x^{-p}$ 的二阶导至少为 $p(p+1)bD^{-p-2}$。任一率超过 $D$ 的乘积测度至多 $1/D$。令 $D$ 增大、$b$ 减小，得到在正系数集上依测度柯西。取几乎处处收敛子列，把极限在零系数集置零。两次 Fatou 分别保证预算可行和达到最优值。严格凸性保证正系数集上的唯一性。

对任一最优率，记 $B_t=1-\int_0^t r$。当 $B_t\ge b>0$，可在确定时刻 $t$ 后改用 $B_t/(T-t)$。最优性给出

$$
E[1_{\{B_t\ge b\}}\int_t^T c r^{-p}]
\le b^{-p}(T-t)^{p+1}E\sup c .
$$

若 $P(B_T\ge b,c_T>0)>0$，则该事件上左侧积分除以 $(T-t)^{p+1}$ 由 Hölder 至少为 $\inf_{[t,T]}c/(\int_t^T r)^p$，逐路径趋无穷，矛盾。取可数 $b\downarrow0$。故置零后的最优率也耗尽预算，别的最优率不能在零系数集额外花费。任一极小化子列可再取子列在正系数集几乎处处收敛。其与最优率的较小者由支配收敛有积分趋于 1，预算上界即给全域 $L^1$ 收敛。确定性版对 $Ec$ 同理。证毕。

**引理 2。** 值可由固定有限个确定时间块上的正、有上下界、块首决定的率任意逼近，且可保留严格的确定性预算余量。若 $G$ 确定且 $c$ 取自定理 1，仅需块首状态与剩余额度的连续函数。

**证明。** 先截去率超过 $D$ 的部分，代价至多增加 $D^{-p}E\int c$。乘 $1-3\epsilon$ 再加 $\epsilon/T$，保留 $2\epsilon$ 余量。用上一等长块的均值作为本块率，首块取底值。用量至多增加首块用量，对细网格仍有余量。时间平移在 $L^1$ 连续，或先用时间连续函数逼近，可得乘积 $L^1$ 收敛。有统一正下界，故代价收敛。依次选择截断、余量和网格即得。

还可直接计算块最优率。对块 $[t_i,t_{i+1}]$ 长度 $b_i$，设 $A_i=b_i^p E_{t_i}\int_{t_i}^{t_{i+1}}(c+\eta)dt$，$\eta>0$。由末端 $V_k=0$ 逆推

$$
V_i=(A_i^{1/(p+1)}+(E_{t_i}V_{i+1})^{1/(p+1)})^{p+1}.
$$

剩余 $B$ 时值为 $V_i/B^p$，当前把 $B$ 乘括号中首项所占份额作为本块用量。这由最小化 $A_i/y^p+E_{t_i}V_{i+1}/(B-y)^p$ 得到，最后一块全部使用。若 $G$ 确定，理想闭环是 Markov 过程。用同一噪声耦合不同初态，线性稳定性给出状态的均方连续依赖和局部一致四阶矩界。$c$ 连续且至多二次增长，逆推中各条件期望均是当前状态的连续函数，至多二次增长，后者也可由均分剩余预算得到。分母严格正。固定分块后令 $\eta$ 小，以上述有底值率作比较，再缩放最优率并加底值，得到有严格余量的连续决策。按实际状态重放同一分配递推时，每次只使用剩余额度的一部分，故预算对所有状态路径成立。对于确定网格，只须对 $Ec$ 作同一构造。证毕。

### 4　从任意停时策略提取可行频率

**4.1　内生反馈的局部替换。** 下界只需考虑 $\mathcal E=J(u)-J_*=O(N^{-p})$ 的子列，其余情形只须沿实现有限下极限的子列取证。写 $e=u-Y^u$。将 $u=KX^u+e$ 代回 (1)，差状态满足零初值线性方程，外力为 $Be,D_je$。用伊藤等距、Doob 不等式和 Gronwall 不等式得

$$
E\sup|X^u-X^*|^2+E\int_0^T(|f^u-f|^2+|F^u-F|^2)dt\le C\mathcal E,
$$

其中 $f^u,F^u$ 是 $Y^u$ 的真实漂移与扩散。以下 $C$ 为不依赖 $N$ 的有限常数。给原网格加入间距至多 $h=k_N/N$ 的确定均匀网格，$k_N\uparrow\infty$ 充分慢。新增 $o(N)$ 段。此举只在证明中切开输入，原段值保持不变。预定类切分后仍能在每个新段首知道其右端点。用 $\sigma$ 表示各小段起点，$\ell$ 为该段实际长度，$\Delta_\sigma Z_t=Z_t-Z_\sigma$。以下 $\|\cdot\|_2$ 指时间与概率的乘积二范数，其他下标同理。

对任意漂移 $v$ 和扩散 $D$，每段积分增量的全程平方范数分别不超过 $h^2 E\int |v|^2$ 和 $4h E\int |D|^2$。前者由 Cauchy，后者由段长界及各段停止鞅的 Doob 不等式求和。故将 $\Delta_\sigma Y^u$ 换为 $\Delta_\sigma Y^*$ 引起的范数误差为 $O(\sqrt{h\mathcal E})$。冻结 $L_t$ 到 $L_\sigma$ 对原误差的影响为 $O(h\sqrt{\mathcal E})$。在 $p=1$ 时，再以 $F_\sigma\Delta_\sigma(W,V)$ 替换理想增量，平方误差不超过

$$
C[h^2 E\sup|f|^2+h E\omega_F(h)^2],
$$

其中 $\omega$ 是样本路径的一致连续模。$p=2$ 时 $F=0$，换为 $f_\sigma(t-\sigma)$，平方误差至多 $Th^2 E\omega_f(h)^2$。理想状态具有有限四阶上确界矩，故上述期望连续模均趋零，且 $E\omega_c(h)\to0$。先固定 $k$ 令 $N\to\infty$ 再对角选取 $k_N$，使上述平方误差均为 $o(N^{-p})$ 且 $k_N^p E\omega_c(h)=o(1)$。由三角不等式，放大后的总代价只差 $o(1)$。重要的是原段首偏差 $L_\sigma(Y_\sigma^u-u_\sigma)$ 完整保留，绝不以理想路径的全局偏差替代它。

**4.2　局部不等式。** 记 $d=E_\sigma\ell$。条件于段首，在一阶事件情形，冻结后的误差是从任意已知 $z$ 出发、协方差率为 $M_\sigma$ 的布朗运动 $Z$。若 $M_\sigma\ne0$，写 $q(z)=z^\top U z$，用 (4) 得生成元满足 $\mathcal L q=a$、$\mathcal L q^2=|z|^2$。对有界停时的可选抽样及条件 Jensen 给出

$$
E_\sigma\int_0^\ell |Z_v|^2dv
=E_\sigma q(Z_\ell)^2-q(z)^2
\ge (q(z)+ad)^2-q(z)^2\ge a^2d^2 .
$$

段首量无界时先限制在其范数与 $\|U\|$ 有界的段首事件上再取并。零矩阵时平凡成立。预定类的 $\ell=d$ 已知，条件积分精确为 $|z|^2 d+\mathrm{tr}(M_\sigma)d^2/2$。二阶情形对每个实现的 $\ell$，仿射函数平方积分至少为 $|L_\sigma f_\sigma|^2\ell^3/12$，再用条件 Jensen。合并为

$$
N^p\mathcal E\ \ge\ N^p E\sum_\sigma c_\sigma d^{p+1}-o(1).
\tag{10}
$$

**4.3　预算修复与必要性。** 不能把随机分段的条件平均长度当作实际长度使用。改取小段 $(\sigma,\sigma+\ell]$ 上的可预测率

$$
r_N=\min\{D_N,1/(Nd)\},\qquad D_N\to\infty,\qquad D_N^2h\to0.
$$

只计正段，补齐的零段取零。由条件期望，$E\int c_\sigma r_N^{-p}\le N^p E\sum c_\sigma d^{p+1}+D_N^{-p}E\int c_\sigma$。又 $1/r_N\le\max(k_N,1/D_N)$，故用 $c_t$ 代替 $c_\sigma$ 损失 $o(1)$。在小段端点，累计用量与累计条件用量之差是鞅，末值二阶矩不超过

$$
D_N^2 E\sum \ell^2\le D_N^2 h T .
$$

可按总段数的确定上界补零。条件用量每段不超过 $1/N$，故累计实际用量至多 $1+o_P(1)$，超出 1 的正部在 $L^1$ 趋零。固定 $0 < \delta < 1/4$，在累计用量到 $1+\delta$ 时截断，乘 $1-2\delta$ 再全程加 $\delta/T$，所得率可行。截断事件概率趋零，截掉的部分至多付出 $(T/\delta)^p E[1_{\rm 截断}\int c]$，趋零。令 $\delta\downarrow0$ 并作慢对角选择，得可行 $\tilde r_N$ 满足

$$
\|\tilde r_N-r_N\|_1=o(1),\qquad
E\int c\tilde r_N^{-p}\le N^p\mathcal E+o(1).
\tag{11}
$$

第一式由超额正部的 $L^1$ 界与缩放直接得到。确定网格上整个修复确定。于是 (7)、(8) 的下界成立。

若达到下界且 $c_T>0$，引理 1 使 $r_N\to r^*$ 于 $L^1$，累计条件用量末值也在 $L^1$ 趋于 1。逐段 $1/N-r_N d$ 非负，总和期望趋零，因为总段数至多 $N+o(N)$。鞅最大不等式令端点处累计实际与条件用量的最大差在 $L^1$ 趋零。段内用量至多 $D_Nh$，起点和终点计数相差至多一，删去辅助网格只差 $o(N)$ 个计数，故 (9) 成立。此处的唯一性只针对累计次数，未断言每一段时长都接近确定数。

### 5　预定更新与扩散消失时的实现

选引理 2 的固定块率 $r$，下界 $\alpha>0$、上界 $\beta$、总用量至多 $1-\gamma$，$\gamma>0$。一般滤过上可以由已有噪声路径求理想状态与率。确定 $G$ 时在块首用实际状态执行引理 2 的连续分配，记实际率 $r^N$，同样具有上述界。按每块 $\lceil Nb_i r_i^N\rceil$ 等分，固定块数的取整成本由余量覆盖。最大段长为 $O(1/N)$。段首为 $\sigma$，时长为 $d$，取

$$
u_\sigma=K_\sigma X_\sigma^u \quad(p=1),\qquad
u_\sigma=K_\sigma X_\sigma^u+\tfrac12 d f(\sigma,X_\sigma^u)\quad(p=2).
\tag{12}
$$

两式均满足 $|u_t|\le C\sup_{s\le t}|X_s^u|$。同样估计也适用于下一节的反馈保持。由 (1)、Burkholder–Davis–Gundy 及 Gronwall 不等式（先将状态停在半径 $b$ 再令 $b$ 增大），$E\sup |X^u|^4+E\sup |u|^4$ 一致有界。用第 4 节增量估计，$p=1$ 时 $\mathcal E=O(1/N)$。$p=2$ 时理想增量平方范数为 $O(N^{-2})$，真实与理想增量的差的平方范数至多 $C\mathcal E/N$，偏置项平方范数 $O(N^{-2})$。移项即得 $\mathcal E=O(N^{-2})$。所以实际状态在上确界二阶矩下逼近理想状态，有限块递推连续性给出 $r^N\to r$ 依概率逐块成立。

对原网格直接用第 4.1 节替换，此时 $Nh$ 有界，且二阶偏置用理想状态代替产生的平方误差为 $O(N^{-2}\mathcal E)$。预定布朗段的零偏置与仿射段的中点偏置分别使局部积分精确等于 $c_\sigma d^{p+1}$ 的条件均值形式。于是放大后的损失等于 $E\int c_t(Nd)^pdt+o(1)$。每块 $Nd$ 趋于 $1/r_i$ 并一致有界，达到该率对应的代价。引理 2 给出所需上界，二阶情形中预定类已覆盖事件类的最优值。正系数在正乘积测度上时，逐路径 Hölder 给 $\mathcal V_p(c)\ge E(\int c^{1/(p+1)})^{p+1}>0$。连续性与 (5) 证明定理 1 的零值分类。

### 6　从连续分配到逐路径不超支的事件控制

固定第 5 节的率和余量。加上包含所有块边界的确定性备用网格，取 $\lceil\gamma N/4\rceil$ 等分再加入块边界，故共不超过 $\gamma N/2$ 段（充分大 $N$），最大间距 $h\le C_\gamma/N$。保留至多 $\lfloor(1-\gamma/2)N\rfloor$ 次额外事件，耗尽后仅用备用网格。所有节点均取 (12) 的零偏置反馈。每次从 $\sigma$ 重新开始，固定 $\eta>0$，设

$$
M^+_\sigma=M(\sigma,X_\sigma^u)+\eta I,\quad U_\sigma=U(M^+_\sigma),\quad
a_\sigma^+=a(M^+_\sigma),\quad b_\sigma=a_\sigma^+/(N r_\sigma^N).
$$

此处 $r_\sigma^N$ 取新段所属块的率。以 $z_t=L_\sigma(Y_t^u-Y_\sigma^u)$ 和 $q_t=z_t^\top U_\sigma z_t$ 连续监测。到 $q_t=b_\sigma$ 或下一备用节点即更新，重合时按备用节点算。固定 $\eta$ 后，$a_\sigma^+$ 有一致正下界，$\|U_\sigma\|$ 有一致上界。每段按线性方程演进至首出，次数有确定上界，构造因而适定。小 $N$ 可直接用一段。

**估计的统一依据。** 将从起点到额外事件额度耗尽的各段（含最后一个触发段）称作活动段，若未耗尽则全部活动。以下段首下标在段内保持。由第 5 节四阶矩界和第 4 节增量估计，$\mathcal E=O(h)$，实际状态逼近理想状态，$r^N\to r$。并且

$$
E\sum_\sigma\int_\sigma^{\sigma+\ell}|z_t|^4dt\le C h^2 .
\tag{13}
$$

确实，每段积分至多为 $h$ 乘增量上确界四次方。漂移用 Hölder 得 $Ch^4 E\int |f^u|^4$，布朗部分用停止鞅四阶不等式和 Cauchy 得 $Ch^2 E\int |F^u|^4$，这里均已对各段求和。记 $\mu=L_\sigma f^u$、$\Sigma=L_\sigma F^u(F^u)^\top L_\sigma^\top$。则

$$
\Sigma-M(\sigma,X_\sigma^u)\to0\ \text{于乘积 }L^2,\qquad
a_\sigma^+\to a(M_t+\eta I)\ \text{于乘积 }L^2 .
\tag{14}
$$

为核实第一式，注意 $u_t=K_\sigma X_\sigma^u$，故实际扩散与在左端冻结的闭环扩散仅差系数的连续模乘状态、状态段内增量及 $G$ 的增量。状态增量同 (13) 有四阶积分 $O(h^2)$，$G$ 的四阶连续模由支配收敛趋零。扩散之差在四范数趋零，两因子自身四范数有界，故协方差差在二范数趋零。第二式由状态收敛、(5)、连续性和四阶矩界得到。

**计数。** 对活动段分别用伊藤公式，再求和。记 $\int_{\rm act}$ 只积活动段，$D$ 为额外触发总次数。由于每次触发的末值有 $r_\sigma^N q_{\rm end}/a_\sigma^+=1/N$，其他末值非负，

$$
D/N\le \int_{\rm act}\frac{r_\sigma^N}{a_\sigma^+}
\left[\mathrm{tr}(U_\sigma\Sigma)+2z^\top U_\sigma\mu\right]dt+\mathcal M_T
\le 1-\gamma+o_P(1).
\tag{15}
$$

这里迹项由 (14) 可换为冻结协方差，再加 $\eta I$ 只增不减，得到 $\mathrm{tr}(U_\sigma M^+_\sigma)=a_\sigma^+$。漂移交叉项由 (13) 消失。鞅 $\mathcal M$ 的期望二次变差至多 $C_\eta E\int |z|^2\|\Sigma\|=O(h)$。故耗尽概率趋零。耗尽后的放大损失由 (13) 与 Cauchy 界为 $O(Nh)P(\text{耗尽})^{1/2}=o(1)$。概率小本身不足以得此结论，备用网格在这里保证一致可积。

**代价。** 对各活动段用 $q^2$ 的伊藤公式。其扩散生成元项为 $2q\,\mathrm{tr}(U_\sigma\Sigma)+4z^\top U_\sigma\Sigma U_\sigma z$。由 (13)、(14)，替换为冻结协方差时，放大后积分期望之差至多 $C_\eta N\|z\|_4^2\|\Sigma-M(\sigma,X_\sigma^u)\|_2=o(1)$。加上 $\eta I$ 后生成元项恰为 $|z|^2$，因此还须补回正则化差额。该差额为 $2\eta q\mathrm{tr}(U_\sigma)+4\eta|U_\sigma z|^2$，至多 $C_m\eta\|U_\sigma\| q$。因活动段 $q\le b_\sigma$ 且 $\|U_\sigma\|a_\sigma^+\le1/2$，放大积分至多 $C_m T\eta/\alpha$。漂移部分放大后绝对期望至多 $C_\eta N\|z\|_4^3\|\mu\|_4=o(1)$。伊藤鞅均可先局部化，固定 $N,\eta$ 时末值由状态上确界四阶矩控制，漂移可积，故可取期望。于是

$$
N E\int_{\rm act}|z|^2dt
\le N E\sum_{\rm act} q_{\rm end}^2+C_m T\eta/\alpha+o(1)
\le E\sum_{\rm act}(a_\sigma^+/r_\sigma^N)q_{\rm end}+C_m T\eta/\alpha+o(1).
$$

末项求和再用 $q$ 的伊藤公式，得到带权的迹项与漂移交叉项。因 $a_\sigma^+\|U_\sigma\|\le1/2$，交叉项趋零，(14) 允许把协方差换成冻结值并增至 $M^+_\sigma$。于是求和期望至多 $E\int_0^T(a_\sigma^+)^2/r_\sigma^N\,dt+o(1)$。把 $L_\sigma$ 换回 $L_t$ 只产生 $o(1)$ 的放大误差。令 $N\to\infty$，用 (14) 和率的有界性，再令 $\eta\downarrow0$，由 (5) 得上界 $E\int c_e/r$。最后令块率逼近最优，逐级对角化即得合法的渐近最优序列。定理 1、2 证毕。

### 7　相同总量下信息能改变多少

以下用 $a_t=a(M_t)$，$A_t^\circ=\int_0^t a_vdv$，$Z=A_T^\circ$，$S_0(s)=P(Z>s)$，避免与系统矩阵混用。这里的先知值 $EZ^2$ 仅表示对 (6) 逐路径做静态分配所得的比较基准。它不扩大 (1) 的控制滤过，也不假设预先获知 $Z$ 后驱动过程仍为布朗运动。一般的 $Z$ 可能携带未来噪声的信息。设 $0 < b=\mathrm{ess\,sup}\, Z < \infty$，$I=\int_0^b\sqrt{S_0(s)}ds$。

**定理 3（同分布的信息边界）。** 固定任意这样的 $Z$ 的分布，在 (1) 的模型族内有

$$
(EZ)^2\le EZ^2\le \mathcal V_1(a^2)\le I^2 .
\tag{16}
$$

第二项是可实现的最小值，末项是精确上确界，有限支撑时也可达到。所有中间值均可实现。下端 $EZ^2$ 取等当且仅当在 $a_t>0$ 处总量已经可知，即 $\mathrm{Var}(Z\mid\mathcal F_t)=0$ 在该集乘积几乎处处成立。

定义 $\theta_s=\inf\{t:A_t^\circ>s\}\wedge T$，空集取 $T$。上端 $I^2$ 取等当且仅当对任意 $0 < s < x < b$ 的非原子水平，

$$
P(Z>x\mid\mathcal F_{\theta_s})=
1_{\{Z>s\}}\frac{S_0(x)}{S_0(s)}
\quad\text{几乎处处}.
\tag{17}
$$

即用掉一定活动量时，额外信息在预测后续总量上毫无帮助。若仅规定 $0 < l\le Z\le u < \infty$，则

$$
\sup\frac{\mathcal V_1(a^2)}{EZ^2}=1+\tfrac12\log(u/l).
\tag{18}
$$

**7.1　两端的界。** 平均预算下 $\inf_{E\int r\le1} E\int a^2/r=(EZ)^2$，由 Cauchy 和 $r=a/EZ$。改为逐路径预算，再逐路径用 Cauchy 得第二项。更精确地，记 $m_t=E_t Z$、$v_t=E_t Z^2$。任意可行率满足

$$
E\int a^2/r-EZ^2
\ge E\int(a^2/r+r v_t-2a m_t)
\ge 2E\int a(\sqrt{v_t}-m_t).
$$

第一步用 $E\int r v_t=E[Z^2\int r]\le EZ^2$、$E\int a m_t=EZ^2$。这证明下端必要性。反之在活动处 $m_t=Z$，取 $r=a/m_t$（零处置零），即达到下端。布朗滤过保证所用条件期望有连续版本。

令 $h(s)=\sqrt{S_0(s)}/I$，取 $r_t=a_t h(A_t^\circ)$，则总用量 $\int_0^Z h(s)ds\le1$，代价为 $\int_0^b S_0(s)/h(s)ds=I^2$。这是把 [13] 的速度分配写在累计活动量上。它在有预测信息时可能严格次优。

**7.2　上端等号的必要性。** $\theta_s$ 是停时，$\{Z>s\}=\{\theta_s < T\}$。若达到上端，上述尾分布率最优。取有界的 $\mathcal F_{\theta_s}$ 可测变量 $Y$，在活动量轴上将 $h$ 改为

$$
h(y)+\epsilon Y\left(1_{(s,s+d]}(y)-1_{(x,x+d]}(y)\right),
\qquad 0 < d < \min(x-s,b-x).
$$

在 $\theta_s$ 之后才用 $Y$。乘以 $a_t$ 并在 $A_t^\circ$ 处求值给出可预测率，必要时取左开停时区间版本。小正负 $\epsilon$ 均使率非负，整条活动量轴的积分仍为 1，每一前缀都可行。代价为期望的从零到 $Z$ 的倒数积分。变动区间上 $h$ 有正下界，故可微分。最优性使两段 $E[Y\int 1_{\{y < Z\}}h(y)^{-2}dy]$ 相等。除以 $d$ 并令 $d\downarrow0$，得

$$
E[Y1_{\{Z>s\}}]/S_0(s)=E[Y1_{\{Z>x\}}]/S_0(x).
$$

由 $Y$ 任意即得 (17)。

**7.3　充分性。** 对任意可行率取可预测代表元，令 $g_s=r_{\theta_s}/a_{\theta_s}$ 在 $Z>s$ 且分母正时定义，其他处置零。连续非减的 $A^\circ$ 将 $a_tdt$ 送至 $(0,Z)$ 上的 Lebesgue 测度，逆映射为 $\theta_s$，除去平坦段的至多可数个水平。由此分母零的例外在 $s < Z$ 上为零测集。逆映射联合可测（可用有理时刻刻画首越），$g_s$ 在 $\theta_s$ 可测。于是

$$
\int_0^Z g_s ds\le1,\qquad
E\int a^2/r=E\int_0^Z g_s^{-1}ds .
$$

写 $\bar g_s=E[g_s\mid Z>s]$。对每个非原子 $x < b$，由 (17) 对 $s < x$ 积分，得到

$$
\int_0^x\bar g_s ds=E\left[\int_0^x g_s ds\ \middle|\ Z>x\right]\le1.
$$

取非原子 $x\uparrow b$，再用条件 Jensen 和 Cauchy 得代价至少 $\int S_0/\bar g\ge I^2$。这就刻画了何时尾分布公式不可再改进。可数个原子不影响积分。

**7.4　保持原分布的实现。** 取标量 $A=0$，$B=Q=R=S=1$，$C_j=D_j=0$，$x=0$，$G_t=\sqrt6\,a_t$，其中 $a$ 由独立于 $V$ 的 $W$ 生成。由 (2)、(4) 得 $P=1,K=-1$，反馈的活动率恰为 $a$。以下有限构造都在给定 $T$ 内使用不相交的确定开区间，脉冲为区间内非负光滑紧支撑函数，归一积分为一再乘随机质量。相邻的空窗用新布朗增量经正态分布函数产生独立均匀数，按条件分布的广义逆抽样。每个构造有界、连续且适应。先在空窗抽出全部 $Z$ 再发一个脉冲即达下端。

对有限支撑 $0\le z_0=0 < z_1 < \cdots < z_k=b$（零可为附加点），第 $i$ 个脉冲开始前才在空窗判定是否能走到 $z_i$，存活则发 $z_i-z_{i-1}$，失败则永远停止。相继存活概率按原分布的尾概率之比设定，第一步为 $P(Z\ge z_1)$。在每一脉冲内部只知走到此段，未来空窗独立，故 (17) 成立，端点水平只需考虑非原子。或者从每段预算 $y_i$ 的代价下界 $(z_i-z_{i-1})^2/y_i$ 出发，条件于最后一段也存活，各已用预算的条件均值与仅知存活到本段时相同，故这些均值之和至多一。条件 Jensen 与 Cauchy 给出精确值

$$
\left(\sum_{i=1}^k (z_i-z_{i-1})\sqrt{P(Z\ge z_i)}\right)^2 .
\tag{19}
$$

对任意有界分布，在均匀格上做同一存活实验，直到第一次不能走完整段。此时才抽取 $Z$ 在该半开格内的条件分布，另发余量脉冲，走到 $b$ 则无需余量。如此逐次生成的总量分布精确不变。只计完整脉冲，前述条件均值论证仍成立（若末格右端存活概率为零，只取正概率的最后一段）。所得下界为向下取整总量的 (19)，由尾函数几乎处处连续与支配收敛趋于 $I^2$。空窗内的抽样始终按时间顺序进行。有限控制在时刻零的设置仍计一段，初始无脉冲区间可以保持零输入，额外一段只占 $1/N$ 的频率。初始空窗还可以先随机选择两个具有相同总量分布的构造。选择结果在有正活动量之前已知，连续分配可在空窗取零，给定选择时未来增量独立，附加的过去随机性不能降低下界（条件于过去后仍是可行策略）。故值按选择概率线性插值。这里未对连续分布断言上确界总能取到。

**7.5　精确最坏比。** 在一个额外原子和区间 $(l,u)$ 上使用 Cauchy，

$$
I^2=\left(l+\int_l^u \sqrt{2s S_0(s)}\,\frac{ds}{\sqrt{2s}}\right)^2
\le \left(l^2+\int_l^u 2s S_0(s)ds\right)
\left(1+\tfrac12\log(u/l)\right).
$$

第一因子为 $EZ^2$。若 $u>l$，取生存函数在 $[0,l)$ 为 1，在 $[l,u)$ 为 $l^2/(4s^2)$，从 $u$ 起为零。两端均可有原子，该分布使 Cauchy 精确取等。用 7.4 保持此分布逼近上端，得到 (18)。若 $u=l$ 则直接取等。证毕。

### 8　两个可核算的系统

**例 1（同分布不决定代价）。** 各以一半概率有 $Z=1$ 或 $Z=3$。采用 7.4 的两段揭示，第一段质量 1，之后才知道是否再发质量 2。平均预算分配、提前知道总量的逐路径分配、硬预算因果分配分别给出 $4,5,3+2\sqrt2$。把所有空窗和脉冲时段固定，两个脉冲均取确定形状，确定性分配对局部事件系数也给出 $3+2\sqrt2$。若在第一段前揭示总量但保持脉冲路径分布，因果值降至 5。标量预定下一时刻的值为相应事件值的三倍。特别地，早揭示时最优预定更新为 15，最优确定网格为 $3(3+2\sqrt2)$。这里的 4 仅是平均用量连续分配的标尺。

**例 2（无额外随机信号也可任意偏离）。** 取 $T=1$，$x=B=R=S=1$，$Q=D=G=0$，$A=(1-\sigma^2)/2$，$C=\sigma>0$。得 $P=1,K=-1$，$X^*>0$，$a_t=\sigma X_t^*/\sqrt6$。二阶矩为 $E[(X_t^*)^2]=e^{-t}$。$Z$ 此例无确定上界，仅使用 (6)。设 $D_0=\int_0^1 e^{-t/2}dt$，$m_t=e^t(X_t^*)^2$ 为期望一的指数鞅。对任意可行率，$E\int m_t r_tdt=E[m_1\int r]\le1$，故

$$
\mathcal V_1(a^2)\ge(E\int a_t\sqrt{m_t}dt)^2=\sigma^2D_0^2/6 .
$$

取确定率 $e^{-t/2}/D_0$ 即达到此界。由几何布朗运动的独立增量，

$$
EZ^2=\frac{\sigma^2}{6}\int_0^1\!\int_0^1
e^{-(s+t)/2}e^{-\sigma^2|s-t|/2}dsdt\le 4/6 .
$$

故比值至少 $\sigma^2D_0^2/4$。这排除了不预先限制活动量、仅依靠常系数 Markov 闭环就能保证有限统一比值的可能。

### 9　看见反馈输出还缺多少信息

本节把信息限制施加在实际控制上。执行器能连续无误差地看到 $Y^u=KX^u$。若允许连续调整，这已足够照做最优反馈。若每条路径只有 $N$ 段，问题是能否同样有效地决定何时调整。

以 $J_N^Y$ 表示事件类中只准使用该输出的下确界。策略为从已见连续路径、时间和自己的历史指令出发的确定性可测规则。段首选常值，下一节点由非预见的停止规则给出，停在某时刻与否只取决于截至该时刻的信息。要求逐段适定、可积且满足第 2 节的时刻条件。可以在支持集外约定缺省值。模型和初态已知，不另给隐藏变量或驱动噪声。比较两个系统的输出实验时，在两者使用同一规则。

**定理 4（输出限制的精确最坏代价与探测不连续性）。** 沿用第 7 节的记号。若 $0 < l\le Z\le u < \infty$，则

$$
EZ^2\le \mathcal V_1(c_e)\le
\liminf_N N(J_N^Y-J_*)\le
\limsup_N N(J_N^Y-J_*)\le I^2 .
\tag{20}
$$

在此范围内有

$$
\sup\limsup_{N\to\infty}\frac{J_N^Y-J_*}{J_N^e-J_*}
=1+\tfrac12\log(u/l).
\tag{21}
$$

限制到 $G=0$、确定光滑系数、两维输入且分子有首项极限时，上确界不变。这些系统中事件类最优首项只需观察状态。还可进一步限制到具有如下性质的系统。

1. 另有一个系统，对每个 $N$ 和每种共同输出规则，输出与指令的联合分布、期望损失都相同，理想反馈路径和活动量过程的联合分布也相同。另一系统的全状态首项恰等于原系统的输出首项。
2. 有从正侧光滑趋向原系统的系数族，保持连续最优反馈矩阵及理想输出过程的分布。每个正参数处，输出首项等于原系统的全状态首项。可用趋零的附加指令实现这一点。

若以 $J_N^X$ 表示只准连续观察完整状态的事件值，则 $J_N^e\le J_N^X\le J_N^Y$。因而 (21) 的分母换成 $J_N^X-J_*$ 时，上界仍成立。达到相同上确界的逼近族取 $G=0$，此时 $J_N^X$ 和 $J_N^e$ 的损失首项由定理 1 相同。这不需要假定随机 $G$ 也能从状态恢复。

因此当 $l < u$ 时，输出实验不能普遍识别增设状态观测的收益。输出首项对系统系数甚至可以不连续。这里允许状态和噪声维数随逼近精度增大。

**9.1　从实际路径恢复可用的触发矩阵。** 下界来自包含关系和 (16)。上界的困难是 (16) 用理想反馈计算活动量，实际观察的协方差还依赖刚执行的指令。写 $[Y^u]$ 为矩阵二次变差，令

$$
\widehat M_t=L_t\frac{d^-[Y^u]_t}{dt}L_t^\top\quad(t>0),\qquad
\widehat M_0=0,\qquad
\widehat A_t=\int_0^t a(\widehat M_v)\,dv .
$$

在每个固定的有限分段策略下，可以对输出截至当前的二进网格增量作外积求和，含最后未满一段。这给出同时对所有时刻成立的路径版本。具体说，先停在漂移和扩散有界的区间上，按分量极化。平方增量和减二次变差由伊藤公式写成段内增量乘漂移及鞅的积分。段内增量二阶矩为网格尺度的 $O(1)$ 倍，故由 Cauchy 和鞅最大不等式，整个差的上确界二阶矩也为网格尺度的 $O(1)$ 倍。二进尺度可求和，去局部化即得一致几乎处处收敛。每段内协方差连续，有左右极限。用过去差商的极限取左导数，未定义或不合法时可置零。因此在任意正更新时刻取得的是旧指令下的协方差。

取 $0 < \delta < 1/4$、$B_0>0$，以及有界连续非负函数 $h_0$，在 $[0,b]$ 上积分不超过 1，连续延拓到整个非负半轴并保持有界、非负。以

$$
\rho_t=\delta/T+(1-3\delta)\min\{B_0,a_t h_0(A_t^\circ)\}
$$

为理想参照率，其积分至多 $1-2\delta$。沿用第 6 节，取 $\gamma=\delta$。在段首 $\sigma$ 用 $\widehat M_\sigma$ 代替 $M(\sigma,X_\sigma^u)$ 后再加 $\eta I$，用 $\widehat M_\sigma,\widehat A_\sigma$ 代入参照率，所得段首率在段内保持。取指令 $Y^u_\sigma$，只监测输出和备用时钟。

为核实替代，记最大备用间距为 $h_N=O(N^{-1})$。第 5、6 节的四阶矩估计对任意以此方式保持反馈且网格间距受限的停时均成立。将 (13) 的证明在乘上段长之前停下，得到

$$
E\sum_\sigma\sup_{\sigma\le t\le\sigma+\ell}|Y_t^u-Y_\sigma^u|^4
\le C(h_N^3+h_N).
$$

于是所有节点处旧指令与当前反馈之差的最大值在四范数中趋零。除首段外，左协方差与按当前反馈计算的协方差仅差由这一误差引起的项。两扩散矩阵的最大范数均有一致四阶矩，故矩阵外积之差在乘积二范数中趋零。首段长至多 $h_N$，也不影响此结论。故 (14) 仍成立。对段内每个时刻作同一估计，结合状态逼近、(5) 和连续性，有 $a(\widehat M)\to a(M)$ 于乘积二范数，$\widehat A\to A^\circ$ 于上确界的二范数。由参照过程连续，实际段首率在乘积测度下依概率逼近 $\rho$，且有固定正下界和有限上界。

因此 (15) 中的率积分至多 $1-2\delta+o_P(1)$，耗尽概率仍趋零。整数上限始终由备用规则保证。代价估计只用 (14)、上述率界与收敛，先令 $N$ 趋于无穷再去正则化，得上界 $E\int a_t^2/\rho_t\,dt$。同理可用任意有正下界且积分有固定余量的连续确定率。最后令 $B_0$ 趋于无穷，取 $h_0$ 逼近 $\sqrt{S_0}/I$。可在零延拓后作非负单位质量的光滑卷积，几乎处处收敛。活动量换元保证在 $a_t>0$ 处乘积几乎处处收敛，固定底率下用支配收敛。所得代价至多 $I^2/(1-3\delta)$，令 $\delta\downarrow0$ 证得 (20)。结合 (18) 即有 (21) 的上界。

**9.2　用线性状态存储未来强度。** 取 $x_1=l < \cdots < x_k=u$，$d_1=l$，$d_i=x_i-x_{i-1}$。单点情形只用第一项。按时序选互不相交的非负光滑脉冲 $\phi_i$，各自积分为一，在各自支撑区间内部严格为正，第一段左端为 $t_0>0$，预留充分多的空窗。对 $j=2,\ldots,k$，取值在 $[0,1]$ 且不恒为零的实三角多项式 $m_j$。令

$$
\theta_j(t)=\int_0^t g_j(s)dW_s^j,\qquad
P_1=1,\quad P_i=\prod_{j=2}^i m_j(\theta_j(T)).
$$

这里 $P_i$ 是标量，区别于 Riccati 矩阵 $P(t)$。独立标准布朗运动配以空窗内的确定光滑函数，$\int g_j^2=1$。早型在第一脉冲前完成全部角度，晚型在第 $j-1$ 与第 $j$ 脉冲间才生成第 $j$ 个角度。两型各用互不相交的生成窗。令 $\xi(\theta)$ 为各角度向量

$$
(1,\cos\theta_j,\sin\theta_j,\ldots,\cos(n_j\theta_j),\sin(n_j\theta_j))/\sqrt{1+n_j}
$$

的张量积，$n_j$ 至少为相应多项式次数，空积取 1。它是某维数 $d$ 的单位向量，各前缀乘积有固定系数向量 $c_i$ 使 $P_i=c_i^\top\xi(\theta(T))$。在第 $i$ 脉冲上，$c_i^\top\xi(\theta(t))$ 也已等于 $P_i$。将 $g_j(t)$ 乘以第 $j$ 因子上各频率的旋转生成元（常数块为零，频率 $r$ 的二阶块为标准平面旋转生成元的 $r$ 倍），在其他因子上张量乘恒等，记所得斜对称矩阵为 $J_j(t)$。取常数 $M_0>0$，隐藏状态

$$
z_t=M_0 e^{-t/2}\xi(\theta(t)),\qquad
dz=\tfrac12(-I_d+\sum_j J_j^2)z\,dt+\sum_j J_j z\,dW^j
$$

满足齐次线性方程，初态确定。记 $e_1$ 为首个坐标向量。设

$$
H_0(t)=\frac{\sqrt6\,e^{t/2}}{M_0}
\left(d_1\phi_1 I_d+\sum_{i=2}^k d_i\phi_i e_1 c_i^\top\right).
$$

选 $M_0$ 充分大，使 $H_0^\top H_0\preceq I_d$。令 $B'$ 为独立的 $d$ 维布朗运动，归入 (1) 的乘性通道组，不用外加项。引入从零开始的两个标量状态 $y,p$、指令 $v,w$ 和参数 $\lambda\ge0$，

$$
dy=v\,dt+(H_0z)^\top dB',\qquad
dp=w\,dt+\lambda(p+w)\beta(t)^\top dB',\qquad
\beta(t)=\phi_1(t)(1,t,\ldots,t^{d-1})^\top .
\tag{22}
$$

取状态顺序 $(y,p,z)$，$R=I_2,S=I_{d+2},Q=\mathrm{diag}(1,1,I_d-H_0^\top H_0)$。在 (2) 中 $P=I_{d+2}$。事实上隐藏旋转的漂移和扩散合计贡献 $-I_d$，$y$ 的扩散补入 $H_0^\top H_0$。同一噪声在 $y,p$ 两行的系数因行正交在配方中无交叉项。$p$ 行给出 $\lambda^2|\beta|^2(p+w)^2$，故 $H=\mathrm{diag}(1,1+\lambda^2|\beta|^2)$、$KX=(-y,-p)^\top$，代回得零余项。理想 $p$ 恒为零。由 (5) 秩一等号，

$$
a_t=\sum_i d_i P_i\phi_i(t),\qquad Z=\sum_i d_iP_i\in[l,u].
\tag{23}
$$

条件于全部角度路径，$\int(H_0z)^\top dB'$ 为高斯过程，二次变差为 $6\int a_t^2dt$。两型的这一驱动过程与 $a$ 联合分布相同，因此理想输出与 $a$ 的联合分布相同，对所有 $\lambda$ 亦然。

**9.3　两种全状态值与同一输出实验。** 早型只要活动开始，$z$ 就已给出全部乘积。取活动时 $r_t=a_t/Z$，其余时刻置零，故全状态首项为 $EZ^2$。晚型的全状态首项为

$$
D=\left(\sum_i d_i\sqrt{E P_i^2}\right)^2 .
\tag{24}
$$

上界取确定率 $\sum_i d_i\sqrt{E P_i^2}\phi_i/\sqrt D$。下界取均值一的终值 $\Lambda=\prod_{j=2}^k \frac{m_j(\theta_j(T))^2}{E[m_j(\theta_j(T))^2]}$，乘积中每项各自归一化。第 $i$ 脉冲内 $\Lambda_t=E_t\Lambda=P_i^2/E P_i^2$。于是 $E\int r_t\Lambda_tdt\le1$，Cauchy 给出 $E\int a^2/r\ge(E\int a\sqrt{\Lambda_t})^2=D$。由定理 1，以上确为全状态可实现的首项。

现在固定 $\lambda=0$。每个输出规则下，$p$ 只需积分 $w$，$y$ 是共同分布的驱动过程加上 $v$ 的积分。给定驱动路径，每段保持指令直至停止规则叫停，递归确定输出和指令。因而两型全部输出实验同律，合法性也相同。由 (3) 期望损失相同，且 $J_*=M_0^2$。两型的 $J_N^Y$ 对每个 $N$ 完全相同。晚型全状态下界因此也是早型输出下界。将上面给出 $D$ 的确定率混入底率、留出余量后用 9.1，令余量趋零即得反向不等式。故两型输出首项均为 $D$。当某个乘积非恒定时，$P_1=1$ 使 Cauchy 在相应交叉项上严格，$D>EZ^2$。

**9.4　代价趋零的主动探测。** 回到早型，取 $0 < \lambda\le1$。在第一段 $[0,t_0+1/N)$ 令 $v=0,w=\epsilon_N=N^{-2}$，只考虑足够大 $N$。此时 $p+\epsilon_N$ 解正初值、正漂移源的线性乘性方程，用随机指数变常数知其严格为正。在第一脉冲已开始的这段开区间上，连续观察 $(-y,-p)$ 给出

$$
\frac{d^-[y,p]_t/dt}
{\lambda(p_t+\epsilon_N)\sqrt6\,d_1\phi_1(t)^2}
=\sum_{r=0}^{d-1}t^r\xi_{r+1}(\theta(T)).
\tag{25}
$$

选其中 $d$ 个互异的确定时刻，插值即得全部系数，因而知道 $Z$ 及余下活动路径。取值和插值在第一段结束时仅需已见路径，不增加指令次数。精确观测使非零分母的大小无关，式 (25) 在 $\lambda=0$ 完全失效。

随后固定 $w=0$。由线性方程最大不等式与 Gronwall，$E\sup|p|^2\le C\epsilon_N^2$，常数对 $0 < \lambda\le1$ 一致。故整个第二指令通道对 (3) 的贡献为 $O(\epsilon_N^2)$。第一段中 $y$ 在 $t_0$ 之前为零，之后二阶矩至多 $C(t-t_0)$，积分为 $O(N^{-2})$。余下用至多 $N-1$ 段，仅对 $y$ 实行第 6 节的标量触发，取 $v=-y_\sigma$，用已知协方差 $6a_t^2$ 和率 $\delta/T+(1-3\delta)a_t/Z$。这些率和协方差有确定的一致界与连续模，余量至少 $2\delta$。备用网格从第一段终点开始，最大间距仍为 $O(1/N)$。第 6 节的矩界由有界初始四阶矩一致成立，(14) 此时由确定连续模直接得到，(15) 和代价估计对该缩短区间原样适用。因 $N/(N-1)\to1$，放大损失的上极限至多 $EZ^2/(1-3\delta)$。令 $\delta\downarrow0$ 即可。

下界还对任意序列 $0 < \lambda_N\le1$ 一致成立。忽略 (3) 非负的第二通道，对第一通道放宽到全驱动滤过，$y,z$ 子系统不依赖参数，保留原全部布朗通道即可应用定理 1，首项仍为 $EZ^2$。于是即使 $\lambda_N$ 任意快地趋零，输出首项也保持 $EZ^2$。这是无误差连续观测的奇异效应，式 (25) 的数值条件可以很差。

**9.5　达到最坏比值。** 令 $s_1=1$，$s_i=l^2/(x_i+x_{i-1})^2$ 对 $i\ge2$。在圆周上按标准正态取模后的无原子分布，给第 $j$ 个角度选择概率为 $s_j/s_{j-1}$ 的圆弧。用单位质量的非负 Fejér 核卷积其指示函数，得到取值在 $[0,1]$ 的实三角多项式。核在任意固定邻域外的质量趋零，故除端点外逐点收敛，进而在该角度分布下二阶收敛。固定网格，独立性使 $P_i$ 趋于嵌套生存指示量，概率为 $s_i$。令 $C_x=1+\sum_{i=2}^k d_i/(x_i+x_{i-1})$。由 (23) 的生存和式及 (24)，

$$
EZ^2\longrightarrow l^2+\sum_{i=2}^k(x_i^2-x_{i-1}^2)s_i=l^2 C_x,\qquad
D\longrightarrow l^2 C_x^2 .
$$

再令网格变细得 $C_x\to 1+\tfrac12\log(u/l)$。每次先固定有限系统取控制极限。由 9.3、9.4，逼近上确界的每个系统同时具有两种性质。单点情形比值为一，若要两系统不同，可在另一系统另附初态为零且不影响任何输出的稳定自治坐标，代价权与终端权均取一。定理 4 证毕。

**例 3（一个隐藏角度）。** 取 $d_1=1,d_2=2$，$m_2(\theta)=(1+\cos\theta)/2$，$d=3$。有 $E m_2=(1+e^{-1/2})/2$，$E m_2^2=(3+4e^{-1/2}+e^{-2})/8$。早型全状态首项约为 $6.99379$，无探测时的输出首项约为 $7.11583$。正参数时三个时刻即够恢复系数，首项回到 $6.99379$。此例只用五个状态，不以它代替 9.5 的极限构造。

### 10　边界

事件类的免费连续监测是实质条件。结论不处理只允许有限次感知且传感器本身也无法连续监测的事件模型，不包括噪声观测、时延、最小驻留时间或通信编码代价。随机 $G$ 下允许观察驱动滤过，定理 3 的早揭示使用这一点。第 3 节的条件期望递推可需已知模型，未给出其数值计算复杂度。首项不宣称有限 $N$ 精确最优，二阶公式只在反馈的理想扩散完全消失时适用。终点系数为零时未用定理 2 推出必要频率。一般输出限制下未证明首项极限必然存在。第 9 节的实现允许从连续路径计算二次变差及左导数，微弱探测结论不保证对任何正测量误差稳定。第 7、9 节的上确界对各固定模型的极限取上确界，不交换模型与采样次数的极限。

## 参考文献

1. E. Bini, G. Buttazzo. [The Optimal Sampling Pattern for Linear Control Systems](https://doi.org/10.1109/TAC.2013.2279913). IEEE Transactions on Automatic Control 59(1), 78–90, 2014.
2. L. J. Colombo, A. Ibeas, P. Balaguer. [Asymptotically Optimal Sampling Grids for Bilinear Control Systems with Application to Open Quantum Systems](https://arxiv.org/abs/2612.16753v1). 2026.
3. A. Molin, S. Hirche. [On the Optimality of Certainty Equivalence for Event-Triggered Control Systems](https://doi.org/10.1109/TAC.2012.2206719). IEEE Transactions on Automatic Control 58(2), 470–474, 2013.
4. M. Rabi, G. V. Moustakides, J. S. Baras. [Adaptive Sampling for Linear State Estimation](https://doi.org/10.1137/090757125). SIAM Journal on Control and Optimization 50, 672–702, 2012.
5. K. Nar, T. Başar. [Sampling Multidimensional Wiener Processes](https://doi.org/10.1109/CDC.2014.7039920). CDC, 3426–3431, 2014.
6. M. Thelander Andrén, B. Bernhardsson, A. Cervin, K. Soltesz. [On Event-Based Sampling for LQG-Optimal Control](https://doi.org/10.1109/CDC.2017.8264464). CDC, 5438–5444, 2017.
7. M. Fukasawa. [Efficient Discretization of Stochastic Integrals](https://doi.org/10.1007/s00780-013-0215-6). Finance and Stochastics 18, 175–208, 2014.
8. E. Gobet, N. Landon. [Almost Sure Optimal Hedging Strategy](https://doi.org/10.1214/13-AAP959). Annals of Applied Probability 24, 1652–1690, 2014.
9. E. Gobet, U. Stazhynski. [Optimal Discretization of Stochastic Integrals Driven by General Brownian Semimartingale](https://doi.org/10.1214/17-AIHP848). Annales de l'Institut Henri Poincaré, Probabilités et Statistiques 54, 1556–1582, 2018.
10. M. Ando, M. Fukasawa. [When to Efficiently Rebalance a Portfolio](https://doi.org/10.1080/14697688.2024.2371479). Quantitative Finance 24, 1235–1245, 2024.
11. J. Cai, M. Rosenbaum, P. Tankov. [Asymptotic Lower Bounds for Optimal Tracking: A Linear Programming Approach](https://doi.org/10.1214/16-AAP1264) and [Asymptotic Optimal Tracking: Feedback Strategies](https://doi.org/10.1080/17442508.2017.1285304). 2017.
12. M. Nutz. [The Opportunity Process for Optimal Consumption and Investment with Power Utility](https://doi.org/10.1007/s11579-010-0031-0). Mathematics and Financial Economics 3, 139–159, 2010.
13. J. R. Lorch, A. J. Smith. [PACE: A New Approach to Dynamic Voltage Scaling](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2001/CSD-01-1136.pdf). Berkeley CSD-01-1136, 2001. 另见 J. Anselmi, B. Gaujal. [Energy-optimal scheduling with variable processing speed: The role of task size variability](https://doi.org/10.1016/j.orl.2025.107379). Operations Research Letters 64, 107379, 2026.
14. V. Drăgan, I. G. Ivanov. [On the Stochastic Linear Quadratic Control Problem with Piecewise Constant Admissible Controls](https://doi.org/10.1016/j.jfranklin.2019.10.036). Journal of the Franklin Institute 357, 1532–1559, 2020.
15. F. Trabelsi, A. Trad. [L²-discrete hedging in a continuous-time model](https://doi.org/10.1080/1350486022000013672). Applied Mathematical Finance 9, 189–217, 2002.
16. C. Geiss, S. Geiss. [On an approximation problem for stochastic integrals where random time nets do not help](https://doi.org/10.1016/j.spa.2005.10.002). Stochastic Processes and their Applications 116, 407–422, 2006.
17. J. Anselmi, B. Gaujal, K. Gottlieb. [Time-constrained energy minimization for online execution of a stochastic DAG task](https://doi.org/10.1007/s10479-026-07130-z). Annals of Operations Research, 2026.
18. M. Rabi, K. H. Johansson, M. Johansson. [Optimal Stopping for Event-Triggered Sensing and Actuation](https://doi.org/10.1109/CDC.2008.4739489). CDC, 2008.
19. M. Rabi, K. H. Johansson. [Optimal stopping for updating controls](https://people.kth.se/~kallej/papers/event_iwsm09.pdf). 作者稿，早期版本见 IWSM 2009.
20. G. Pola, C. Manes, M. D. Di Benedetto. [On external behavior equivalence of continuous-time stochastic linear control systems](https://doi.org/10.1109/CDC.2016.7799282). CDC, 2016.
21. D. Bartl, M. Beiglböck, G. Pammer. [The Wasserstein space of stochastic processes](https://doi.org/10.4171/JEMS/1554). Journal of the European Mathematical Society 28, 393–454, 2026.
22. V. Krishnamurthy, E. Leoff, J. Sass. [Filterbased stochastic volatility in continuous-time hidden Markov models](https://doi.org/10.1016/j.ecosta.2016.10.007). Econometrics and Statistics 6, 1–21, 2018.
23. A. Cohen, E. Solan. [Bandit Problems with Lévy Processes](https://doi.org/10.1287/moor.1120.0564). Mathematics of Operations Research, 2013.
24. S. Yüksel, T. Linder. [Optimization and Convergence of Observation Channels in Stochastic Control](https://doi.org/10.1137/100808976). SIAM Journal on Control and Optimization, 2012.
25. R. Fryer, P. Harms. [Two-Armed Restless Bandits with Imperfect Information: Stochastic Control and Indexability](https://doi.org/10.1287/moor.2017.0863). Mathematics of Operations Research.
26. J. Cvitanić, D. Possamaï, N. Touzi. [Moral Hazard in Dynamic Risk Management](https://doi.org/10.1287/mnsc.2016.2493). Management Science 63(10), 3328–3346, 2017.

## 文献可得性与查新范围

文献 [5,16,20] 核及题录与摘要，[14] 核及题录、摘要与可得导言，未据全文排除重合。[2] 按预印本第一版核查。[1,3,4,6–13,15,17] 使用期刊或会议原文、作者稿或所列报告的相关定理和公式，未对其所有证明逐条复验。[18,19] 据作者稿的控制问题及一次切换部分，[21–25] 对照定理 7.1、命题 2.1、假设 A2 之后的说明和定理 6.1（预印本编号）、作者稿第 3.1.1 节及作者稿第 3.2 节的适定性例子。[26] 核对作者稿第 2.2.1 节。查新不保证全球优先权。
