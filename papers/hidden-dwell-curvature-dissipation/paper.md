# 驻留时间尾部强制的隐藏耗散

## 摘要

仅观察一个平稳马尔可夫系统的两个标签，即使观测记录具有时间反演对称性，仍可能对不可见跃迁的耗散给出正下界。本文证明一个适用于任意有限隐藏维数和任意有限微观速率的内部耗散证书。设观测区域 $C$ 的平稳质量为 $p_C$，单向边界流为 $J_C$，从平稳时刻开始的条件不退出概率为 $g_C(t)$。则该区域内部的熵产生满足

$$
\sigma_{\mathrm{int},C}\ge
4\left[p_C\sup_{t>0}\frac{-\log g_C(t)}t-J_C\right]_+
\ge4[p_C\lambda_C-J_C]_+,
$$

其中 $\lambda_C$ 是 $g_C$ 的长时指数衰减率，系数 $4$ 在全部有限模型中最佳。证明保留原生成矩阵的对角项，对内部跃迁作几何对称化，通过路径反演的算术几何平均比较和有限维谱 Jensen 不等式控制持续概率。这个证书只计入内部边，因此能够与短时曲率给出的跨边耗散界相加。对偏置三循环的完整二元观测律 $P_q$，得到

$$
\frac23(1-q)\log(1/q)+\frac43(1-\sqrt q)^2
\le V_\infty(P_q)\le(1-q)\log(1/q),\qquad 0\lt q\lt 1.
$$

它在任意隐藏维数的下确界层面，严格分离完整路径约束与原来的五项摘要约束。令 $\varepsilon=1-q\downarrow0$，上下界进一步确定
$V_\infty(P_q)=\varepsilon^2+\varepsilon^3/2+O(\varepsilon^4)$，并把增加隐藏状态可能带来的改进限制在四阶。本文同时保留两侧短时曲率摘要的精确下确界及四状态逼近构造，明确区分已知证明工具、继承结果与本次新增结论。不主张求得完整路径问题的全参数精确最优值或解决最优架构的达到性。

## Abstract

For a finite stationary continuous-time Markov chain whose microscopic states and observed labels are even under time reversal, we prove an observable lower bound on entropy production along transitions internal to an observed region. If the region has stationary mass $p$, one-way boundary flux $J$, and stationary conditional persistence $g(t)$, its internal entropy production is at least $4[p\sup_{t>0}(-\log g(t))/t-J]_+$. The universal coefficient four is optimal. A geometric comparison retaining the original diagonal, followed by spectral Jensen, separates this internal cost from crossing-edge curvature bounds. For the complete observed law $P_q$ of a biased three-cycle, the resulting bound is $\frac23(1-q)\log(1/q)+\frac43(1-\sqrt q)^2$. It establishes a positive, dimension-independent gap above the sharp short-time-summary infimum. Together with the three-cycle realization, it determines the unrestricted optimum through cubic order near equilibrium and confines any architecture advantage to fourth order. The exact optimum and its all-dimension attainment remain open.

## 1. 问题、范围与贡献

给定完整的平稳观测路径律，所有能够精确产生这份记录的有限隐藏马尔可夫模型中，最低熵产生是多少？驻留统计约束的优化框架见 Skinner 与 Dunkel 的正式论文 [1]；固定完整路径律、允许任意有限隐藏维数与任意有限速率的变分问题见 Aznagulov [2]。即使观测路径的时间反演不可区分，隐藏耗散仍可能被强制为正。[2,9] 已有全维正下界或零代价分类，不能再次把“正性存在”当作新结果。Dobrynin 与 Stroujkova [3] 已使用短时曲率、Hellinger 型流量、凸性及高速内部流构造。公开研究稿 [10] 进一步给出单侧三统计摘要的精确下确界、本文所用 $P_q$ 的旧下界 $L(q)$ 及 $3/2$ 区间，并证明所有 $q\in(0,1)$ 都可用四态模型严格改善最优三态成本。这些结果及有限模型不达摘要值的机制均不属于本次新增。

一个具体缺口是：摘要约束下的最优序列可以改变完整驻留分布，因此“每个有限精确实现严格高于摘要界”并不排除任意维数的精确实现序列趋近该界。此外，[10] 第六节只用数值讨论近平衡的相对架构收益是否消失，尚未证明这一点。本文通过一个只约束内部边的可观测证书，排除前一种逼近可能，并在全部有限隐藏维数中证明相对收益至多为 $O((1-q)^2)$，从而回答后一项定量问题。

本文的新结论是：

1. 任意观测区域的内部耗散证书及其最佳通用系数 $4$（定理 4.1、命题 6.3）。
2. 由于内部边与跨边互不重叠而成立的加性观测界，以及有限时间概率上界对应的确定性证书（定理 5.1、命题 7.1）。
3. 对完整 $P_q$ 实现类统一成立的正间隙、显式全参数区间和近平衡至三阶的最优渐近式（定理 6.1、6.2）。
4. 任意隐藏维数下，跨边恰好达到旧下界的精确实现不能改善原三态总成本（命题 6.4）。

第 3 节完整保留原先两侧摘要优化的正确结论和证明。它用于明确被新结果严格分离的比较对象；不把其全部技术内容作为本次新增贡献。没有假设隐藏状态数、总活动、内部拓扑或最大速率的共同上界。全部微观状态及观测标签在时间反演下保持不变，所有命题均在本文声明的有限平稳连续时间马尔可夫模型类内成立。

## 2. 模型与可观测统计

### 2.1 有限平稳链与熵产生

令 $E$ 为有限集合，$Q$ 为不可约连续时间马尔可夫链的行生成矩阵：$Q_{ij}\ge0$（$i\ne j$），$Q_{ii}=-\sum_{j\ne i}Q_{ij}$。平稳行向量 $\pi$ 满足 $\pi Q=0$、$\pi_i>0$ 及 $\sum_i\pi_i=1$。定义稳态定向流

$$
F_{ij}=\pi_iQ_{ij}\quad(i\ne j).
$$

所有微观状态和标签均按通常的偶时间反演处理，不将以下公式推广到任意奇宇称隐藏变量。单位取 $k_B=1$。对一条无向边定义

$$
\mathcal E(x,y)=(x-y)\log(x/y),\quad x,y>0.
$$

约定 $\mathcal E(0,0)=0$；恰一个流为正时 $\mathcal E=+\infty$。总熵产生率为

$$
\sigma(Q)=\sum_{i\lt j}\mathcal E(F_{ij},F_{ji}).
$$

符号 $i\lt j$ 只是每条无向边计数一次的任意固定排序。各边代价非负。对任意非空真子集 $C\subset E$，记内部代价为

$$
\sigma_{\mathrm{int},C}=\sum_{\{i,j\}\subset C}\mathcal E(F_{ij},F_{ji}).
$$


### 2.2 持续概率与边界流

令 $K_C=Q_{CC}$，$\pi_C$ 是未归一化的限制向量，且

$$
p_C=\sum_{i\in C}\pi_i,\qquad
J_C=\sum_{i\in C,j\notin C}F_{ij}
=\sum_{i\in C,j\notin C}F_{ji}>0.
$$

第二个等号来自对 $C$ 内平稳方程求和。定义

$$
g_C(t)=\frac{\pi_Ce^{tK_C}\mathbf1}{p_C},\qquad t\ge0.
$$

它是从平稳时刻出发、条件于当前标签为 $C$、在整个 $[0,t]$ 内始终不退出 $C$ 的概率。它既不是仅比较首末标签的转移概率，也不是从一次进入事件开始计时的 Palm 驻留生存函数。

对 $i\in C$ 记

$$
c_i=\sum_{j\notin C}Q_{ij},\qquad
d_i=\frac{\sum_{j\notin C}F_{ji}}{\pi_i}.
$$

由行和与平稳性，

$$
K_C\mathbf1=-c,\qquad \pi_CK_C=-(\pi_id_i)_{i\in C}.
$$

因此

$$
\mu_C:=-g'_C(0)=J_C/p_C,\qquad
m_C:=g''_C(0)=\frac1{p_C}\sum_{i\in C}\pi_ic_id_i\ge0.
\tag{2.1}
$$


**引理 2.1（Palm 解释）。** 令 $T_C$ 是进入 $C$ 后直到下一次退出的完整驻留时间，其入口分布为 $\alpha_i=\pi_id_i/J_C$。则其密度和均值满足

$$
f_C(t)=\alpha e^{tK_C}c,\quad
f_C(0)=p_Cm_C/J_C,\quad
\mathbb ET_C=p_C/J_C.
$$

特别地，$m_C/\mu_C^2=\mathbb ET_C\,f_C(0)$。

**证明。** 有限不可约性保证从真子集 $C$ 几乎必然退出，并有有限平均退出时间，因此 $-K_C$ 可逆。由 $\alpha=\pi_C(-K_C)/J_C$，得到
$\alpha(-K_C)^{-1}\mathbf1=p_C/J_C$；密度和零时值由标准有限链首次退出公式及 (2.1) 直接计算。该公式也可从 $\alpha e^{tK_C}\mathbf1$ 的导数取得。证毕。

### 2.3 尾率与完整实现类

定义

$$
a_C=\sup_{t>0}\frac{-\log g_C(t)}t,\qquad
\lambda_C=\liminf_{t\to\infty}\frac{-\log g_C(t)}t.
$$

每个有限 $t$ 都有 $g_C(t)>0$，因为留在任一初始状态而不跃迁的事件概率为正。定理 4.1 将同时证明 $a_C\lt \infty$。由 (2.1) 有 $a_C\ge\mu_C$。

在此有限模型类内，$\lambda_C$ 实际上是正的有限极限，等于 $-s(K_C)$，其中 $s(K_C)$ 为谱实部的最大值；限制矩阵无需不可约。一个简短理由是：有限不可约链从每个 $C$ 内状态出发，都有正概率在某个统一有限时间内退出，因此 $e^{TK_C}$ 的各行和统一小于一，得 $s(K_C)\lt 0$。Metzler 矩阵的 Perron 特征值给出非负非零向量 $v$，满足 $K_Cv=s(K_C)v$。选取 $b>0$ 使 $\mathbf1\ge bv$，正半群给出 $\pi_Ce^{tK_C}\mathbf1\ge b\pi_Cv e^{ts(K_C)}$。有限维 Jordan 展开又给出一个多项式乘 $e^{ts(K_C)}$ 的上界。取对数除以 $t$ 后两界具有相同极限。后文一般尾界只需 $\liminf$，不依赖这段存在性论证。

给定完整平稳二元观测路径律 $P$，令

$$
V_\infty(P)=\inf\{\sigma(Q): Q\text{ 为有限不可约链，某个偶时间反演二元标签的完整路径律为 }P\}.
$$

下确界遍历所有有限状态数和所有有限速率，没有统一上界。可行类不要求某个标签只有一个隐藏状态，也不要求微观内部块可逆。用一个三态实现定义 $P$，不会把后续优化限制在三态或单重置状态模型内。

## 3. 保留的两侧短时摘要最优定理

以下考虑二分 $E=A\sqcup B$，两侧单向流同为 $J$。令

$$
r_C=\frac{\sqrt{m_C}}{\mu_C},\qquad
z=\min\{1,r_A,r_B\},
$$

并定义

$$
\phi(z)=2\sqrt{1-z^2}\operatorname{atanh}\sqrt{1-z^2},\quad0\lt z\lt 1,
$$

$\phi(1)=0$、$\phi(0)=+\infty$。本节中的 Hellinger、凸性与严格性论证承接 [3,10] 的相邻统计问题；[10] 已有单侧三统计的精确变分值和三状态逼近。两侧同时固定任意正曲率的联合摘要构造来自被续研的原稿，本文保留其完整论证，但不把已被近邻覆盖的母方法、单侧最优性或 $P_q$ 的旧区间计入新增贡献。

**定理 3.1（跨边界与摘要精确性）。**

1. 每个模型的跨边熵产生满足 $\sigma_{\mathrm{cross}}\ge2J\phi(z)$。
2. 固定 $p_A\in(0,1)$、$p_B=1-p_A$、$J>0$ 及有限正 $m_A,m_B$，所有满足这些五项约束的有限不可约模型的总熵产生下确界恰为 $2J\phi(z)$。
3. 当 $z=1$ 时有至多四状态的可逆实现；当 $0\lt z\lt 1$ 时有至多四状态的精确摘要逼近序列，但没有任何有限模型达到下确界。若某个实际模型的 $z=0$，其熵产生为无穷。

### 3.1 跨边下界

先设跨边熵有限。每条非零使用的跨边双向为正；内部边的熵是否有限与本段无关。对跨边 $i\in A,j\in B$，记 $x=F_{ij}$、$y=F_{ji}$、$w=x+y$、$s=2\sqrt{xy}/w$，则

$$
\mathcal E(x,y)=w\phi(s).
$$

函数 $\phi$ 在 $(0,1)$ 上递减且严格凸。写 $\delta=\sqrt{1-z^2}$，直接求导得到

$$
\phi'(z)=-2z\frac{\operatorname{atanh}\delta}{\delta}-\frac2z,
\qquad
\phi''(z)=\frac{2}{\delta^3}
\left[\frac{\delta}{1-\delta^2}-\operatorname{atanh}\delta\right]>0.
$$

方括号从零开始，其对 $\delta$ 的导数为 $2\delta^2/(1-\delta^2)^2>0$；在端点采用连续极限即可。

令 $H=\sum_{i\in A,j\in B}\sqrt{F_{ij}F_{ji}}$。跨边总 $w$ 为 $2J$，加权 Jensen 给出

$$
\sigma_{\mathrm{cross}}\ge2J\phi(H/J).
$$

每侧先对顶点的跨边流使用 Cauchy--Schwarz，再对顶点使用加权 Cauchy--Schwarz，得

$$
H\le\sum_{i\in C}\pi_i\sqrt{c_id_i}
\le\sqrt{p_C\sum_{i\in C}\pi_ic_id_i}
=p_C\sqrt{m_C}.
$$

此外 $H\le J$。所以 $H/J\le z$，由递减性得结论。若 $z=0$ 而跨边熵有限，则 $J>0$ 保证存在双向正跨边，从而 $H>0$，矛盾。跨边熵为无穷的情形直接成立。

### 3.2 可逆摘要实现

当 $z=1$ 时两侧均有 $m_C\ge\mu_C^2$。构造严格正的至多二点随机变量 $X_C$，使均值为 $\mu_C$、二阶矩为 $m_C$。等号时取常值；严格不等时取

$$
x=\mu_C/2,\quad y=\frac{m_C-\mu_Cx}{\mu_C-x}>\mu_C,
\quad w=\frac{y-\mu_C}{y-x},
$$

以权重 $w,1-w$ 分别放在 $x,y$。两项矩由代入验证。

各侧顶点质量为 $p_C$ 乘上述权重。令 $u_i=\pi_iX_A(i)$、$v_j=\pi_jX_B(j)$，两组总和均为 $J$。只设置双向跨流 $F_{ij}=F_{ji}=u_iv_j/J$。完整二部图不可约、满足详细平衡，且 $c_i=d_i=X_C(i)$，故所有摘要精确、熵为零。

### 3.3 正摘要值的四状态逼近

交换标签后可设 $r_B=z\le r_A$。令

$$
\delta=\sqrt{1-z^2},\qquad a=(1+\delta)/2,\qquad b=(1-\delta)/2.
$$

四个状态为 $A_1,A_2,B_1,B_2$，先令 $\pi_{B_1}=\pi_{B_2}=p_B/2$。用行 $B_1,B_2$、列 $A_1,A_2$ 表示跨流：

$$
F_{B\to A}=J\begin{pmatrix}at&a(1-t)\\b(1-t)&bt\end{pmatrix},\qquad
(F_{A\to B})^\mathsf T=J\begin{pmatrix}bt&b(1-t)\\a(1-t)&at\end{pmatrix}.
\tag{3.1}
$$

每侧跨流总量为 $J$，每条非零跨边的流比为 $a/b$ 或 $b/a$，故跨边熵恰为 $2J\phi(z)$。$B$ 侧跨出入流分别为 $(Ja,Jb)$ 和 $(Jb,Ja)$，因此 $r_B^2=4ab=z^2$。

若 $z\le r_A\le1$，取 $\pi_{A_1}=\pi_{A_2}=p_A/2$ 及

$$
t=\frac12\left(1+\frac{\sqrt{1-r_A^2}}\delta\right)\in[1/2,1].
$$

直接求和得 $r_A^2=1-\delta^2(2t-1)^2$。若 $r_A\ge1$，取 $t=1/2$，再取

$$
w=\frac{1+\sqrt{1-r_A^{-2}}}{2},\quad
\pi_{A_1}=p_Aw,\quad\pi_{A_2}=p_A(1-w).
$$

两顶点各有 $J/2$ 的跨入流和跨出流，故 $r_A^2=1/[4w(1-w)]$。

在每侧 $C$ 内令 $D_C$ 为 $C_1$ 跨入流减跨出流，设置

$$
F_{C_1C_2}=M+D_C/2,\qquad F_{C_2C_1}=M-D_C/2,
$$

其中 $M>\max_C|D_C|/2$。内部净流补偿各顶点的跨流失衡。令 $Q_{ij}=F_{ij}/\pi_i$，对角为负行和，则 $\pi$ 平稳。两侧内部双向相连且有跨边，保证不可约，包括 $t=1$ 的边界情形。内部流不改变 $c_i,d_i$，所以每个有限 $M$ 都精确保持全部五项摘要。内部代价为

$$
\sum_C D_C\log\frac{M+D_C/2}{M-D_C/2}\longrightarrow0,
$$

因此下确界为 $2J\phi(z)$。

若某个有限模型达到该值，其内部熵必须为零，即每条内部边双向流相等。平稳性随即给出每个顶点 $c_i=d_i$，所以
$m_C=\sum_i\pi_ic_i^2/p_C\ge\mu_C^2$，与 $z\lt 1$ 矛盾。这证明不达性。构造允许内部速率增大，且没有保持完整驻留分布或跨次相关性的声明。

## 4. 内部耗散的持续概率证书

定义区域 $C$ 的内部 Hellinger 流量损失

$$
h_C=\sum_{\{i,j\}\subset C}(\sqrt{F_{ij}}-\sqrt{F_{ji}})^2.
$$

这是内部边上的量，不能与跨边的 $H$ 混同。

**定理 4.1（一般内部证书）。** 对任意有限不可约平稳链及非空真子集 $C$，无需 $Q_{CC}$ 不可约，对每个 $t>0$ 有

$$
g_C(t)\ge\exp[-(J_C+h_C)t/p_C].\tag{4.1}
$$

因而

$$
h_C\ge[p_Ca_C-J_C]_+,
\qquad
\sigma_{\mathrm{int},C}\ge4h_C\ge4[p_Ca_C-J_C]_+
\ge4[p_C\lambda_C-J_C]_+.
\tag{4.2}
$$

若其中的观测下界为正，每个有限、有限熵的实现严格大于相应的 $4[p_Ca_C-J_C]_+$ 或 $4[p_C\lambda_C-J_C]_+$。这项逐实现严格性不自动变成任意维数下确界的严格性。

### 4.1 保留对角的几何比较

在 $C$ 上定义

$$
R_{ii}=(K_C)_{ii},\qquad
R_{ij}=\frac{\sqrt{F_{ij}F_{ji}}}{\pi_i}\quad(i\ne j).\tag{4.3}
$$

$R$ 对加权内积 $\langle u,v\rangle_\pi=\sum_{i\in C}\pi_iu_iv_i$ 自伴。完整链的平稳性还给出精确行和恒等式

$$
(R\mathbf1)_i=-\frac{c_i+d_i}{2}
-\frac{1}{2\pi_i}\sum_{j\in C,j\ne i}
(\sqrt{F_{ij}}-\sqrt{F_{ji}})^2\le0.\tag{4.3a}
$$

因此它确是具有额外杀死率的可逆次生成矩阵。证明 (4.3a) 只需使用
$\sum_{j\in C,j\ne i}(F_{ji}-F_{ij})=\pi_i(c_i-d_i)$
并展开平方。几何对称化本身与 [2,4,7,8] 的经典方法相关；这里保留 $K_C$ 的对角，而不是将几何均值非对角项补成一个零行和生成矩阵。以下路径比较不需要额外假定它的行和性质。

取 $b>\max_{i\in C}(-K_{ii})$，令 $P=I+K_C/b$、$S=I+R/b$。二者所有元素均非负。对长度 $n$ 的路径 $\omega=(i_0,\ldots,i_n)$，允许相邻状态相同，定义

$$
w(\omega)=\pi_{i_0}\prod_{k=1}^nP_{i_{k-1}i_k}.
$$

反向路径为 $\omega^\leftarrow=(i_n,\ldots,i_0)$。平稳权重望远镜相消，得到

$$
\sqrt{w(\omega)w(\omega^\leftarrow)}
=\pi_{i_0}\prod_{k=1}^nS_{i_{k-1}i_k}.\tag{4.4}
$$

对角步骤中 $S_{ii}=P_{ii}>0$；零路径权重时等式仍成立。反演在所有长度 $n$ 路径上是双射，所以将算术几何平均不等式求和可得

$$
\pi_CP^n\mathbf1\ge\pi_CS^n\mathbf1.
$$

乘以非负 Poisson 权重 $e^{-bt}(bt)^n/n!$ 再求和。有限维矩阵指数的幂级数绝对收敛，故

$$
\pi_Ce^{tK_C}\mathbf1\ge\pi_Ce^{tR}\mathbf1.\tag{4.5}
$$

此步骤不使用单入口、更新结构、内部可逆性或维数上界。

### 4.2 谱 Jensen 与内部流量损失

令 $v=\mathbf1/\sqrt{p_C}$，其加权范数为一。由有限维自伴谱定理，$\langle v,e^{tR}v\rangle_\pi$ 是 $R$ 各实特征值指数的概率加权平均。因此凸函数的 Jensen 不等式给出

$$
\langle v,e^{tR}v\rangle_\pi\ge
\exp\{t\langle v,Rv\rangle_\pi\}.
$$

直接求和计算

$$
-\langle\mathbf1,R\mathbf1\rangle_\pi
=J_C+\sum_{\{i,j\}\subset C}
(F_{ij}+F_{ji}-2\sqrt{F_{ij}F_{ji}})
=J_C+h_C.\tag{4.6}
$$

与 (4.5) 合并即得 (4.1)，取对数、上确界及正部得到 $h_C$ 的下界。

另一个不显式展开特征值的验证是：令 $y(t)=e^{tR/2}v$，$f(t)=\langle y(t),y(t)\rangle_\pi>0$。自伴性给出 $f'=\langle y,Ry\rangle_\pi$ 和 $f''=\langle Ry,Ry\rangle_\pi$。Cauchy--Schwarz 说明 $(\log f)''\ge0$，于是 $\log f(t)\ge t f'(0)$，与上式等价。

### 4.3 熵与 Hellinger 损失

对 $x,y>0$ 有

$$
\mathcal E(x,y)\ge4(\sqrt x-\sqrt y)^2,\tag{4.7}
$$

且仅在 $x=y$ 时取等。证明可令 $u=\sqrt{x/y}>1$，将命题化为
$\log u\ge2(u-1)/(u+1)$。左右差的导数为 $(u-1)^2/[u(u+1)^2]$，在 $u>1$ 上严格为正，且差在一处为零。交换 $x,y$ 处理另一侧。双零和单向正流按第 2 节约定处理。

对内部边求和，得 $\sigma_{\mathrm{int},C}\ge4h_C$。若观测缺口为正，则 $h_C>0$；有限熵时至少一条内部边具有不相等的双向正流，故 (4.7) 至少一项严格，得到定理的严格性。无穷熵情形无需这一步。

## 5. 与跨边曲率相加

**定理 5.1（短时与持续概率的加性界）。** 在二元模型中，以第 3 节的 $z$ 记两侧短时摘要，则

$$
\boxed{\displaystyle
\sigma\ge2J\phi(z)+4\sum_{C\in\{A,B\}}[p_Ca_C-J]_+
\ge2J\phi(z)+4\sum_{C\in\{A,B\}}[p_C\lambda_C-J]_+.
}\tag{5.1}
$$


**证明。** 每条无向边恰属于跨边、$A$ 内部边、$B$ 内部边之一，因此总熵恰为这三项之和。分别使用定理 3.1 和 4.1。若 $z=0$，跨边已强制无穷熵；其余有限量情形按通常加法，无穷熵情形直接成立。证毕。

这种相加依赖于**对互不重叠边集分别给下界**。不能把任意两个总熵下界直接相加；例如将 [2] 的整体相对熵下界无条件再加到 (5.1)，没有本证明的支持。

## 6. 完整偏置三循环观测律

### 6.1 观测律和统一间隙

以状态 $A,B_1,B_2$ 的循环 $A\to B_1\to B_2\to A$ 定义正向速率一、反向速率 $q\in(0,1)$，并只观察标签 $A$ 或 $B$。此链的完整平稳观测律记为 $P_q$。它与 [2] 讨论的更新族相同：$A$ 为重置状态，因此交替的完整驻留时间相互独立。以下下界仍作用于全部隐藏实现，不要求新的实现也有单一重置状态。

令 $s=1+q$、$r=\sqrt q$。三态链的平稳分布均匀，且

$$
p_A=1/3,\quad p_B=2/3,\quad J=s/3,\quad m_A=s^2,\quad m_B=q.
$$

其中

$$
K_B=\begin{pmatrix}-s&1\\q&-s\end{pmatrix},\quad
\alpha_B=(1,q)/s,\quad c_B=(q,1)^\mathsf T.
$$

计算得到完整 $B$ 驻留密度的 Laplace 变换

$$
\widehat f_B(u)=\frac{(2q/s)u+1+q+q^2}{u^2+2su+1+q+q^2},\qquad u\ge0,
$$

而从平稳时刻开始的持续概率为

$$
g_A(t)=e^{-st},\qquad
g_B(t)=e^{-st}\left[\cosh(rt)+\frac{s}{2r}\sinh(rt)\right].\tag{6.1}
$$

也可写成

$$
g_B(t)=e^{-(s-r)t}\left[A_q-(A_q-1)e^{-2rt}\right],\qquad
A_q=\frac{(1+r)^2}{4r}>1.\tag{6.2}
$$

括号从一递增到 $A_q$，因此

$$
a_A=\lambda_A=s,\qquad a_B=\lambda_B=s-r.
$$

所以 $p_A\lambda_A-J=0$，$p_B\lambda_B-J=(1-r)^2/3>0$。完整路径律相同，必然使以上可观测持续概率、平稳质量、切换流及短时导数相同。

**定理 6.1（完整律与摘要值的统一分离）。** 对每个 $0\lt q\lt 1$，记

$$
L(q)=\frac23(1-q)\log(1/q),\qquad
B(q)=L(q)+\frac43(1-\sqrt q)^2,\qquad
U(q)=(1-q)\log(1/q).
$$

则

$$
\boxed{B(q)\le V_\infty(P_q)\le U(q).}\tag{6.3}
$$

每个有限精确实现满足 $\sigma>B(q)$，但本定理对下确界只断言非严格的左界。特别地，

$$
V_\infty(P_q)-L(q)\ge\frac43(1-\sqrt q)^2>0.\tag{6.4}
$$

右侧与隐藏状态数及最大速率无关。因此不存在保持完整 $P_q$、而耗散趋于原摘要下确界 $L(q)$ 的有限模型序列。

**证明。** 短时摘要给出 $z=2\sqrt q/(1+q)$，从而 $2J\phi(z)=L(q)$。将上述尾缺口代入 (5.1)，即得所有可行模型的下界。$B$ 内部缺口正，定理 4.1 给出逐实现严格性。对全部模型取下确界，严格性不能在这个操作中保留，得到左界。定义 $P_q$ 的三态链是可行实现，三条边各贡献 $(1-q)\log(1/q)/3$，故总熵为 $U(q)$，得右界。证毕。

### 6.2 近平衡的全维渐近最优性

**定理 6.2。** 令 $\varepsilon=1-q\downarrow0$。则

$$
V_\infty(P_q)=\varepsilon^2+\frac12\varepsilon^3+O(\varepsilon^4).\tag{6.5}
$$

并且原三态实现与全维最优值之间满足

$$
0\le U(q)-V_\infty(P_q)\le
\frac1{144}\varepsilon^4+\frac1{96}\varepsilon^5+O(\varepsilon^6).\tag{6.6}
$$

这里没有断言真实最优值的四阶系数。由于 $U(q)\sim\varepsilon^2$，还得到

$$
\frac{U(q)-V_\infty(P_q)}{U(q)}=O(\varepsilon^2)\longrightarrow0.\tag{6.6a}
$$

所以相对架构收益在近平衡极限消失；结论适用于全部有限隐藏架构，超过 [10] 第六节数值探索的四态范围。

**证明。** 在 $\varepsilon=0$ 邻域，$-\log(1-\varepsilon)$ 和 $\sqrt{1-\varepsilon}$ 解析；Taylor 余项在任意固定 $0\le\varepsilon\le\varepsilon_0\lt 1$ 上受控。逐项展开得

$$
B(q)=\varepsilon^2+\frac12\varepsilon^3+
\frac{47}{144}\varepsilon^4+\frac{23}{96}\varepsilon^5+O(\varepsilon^6),
$$


$$
U(q)=\varepsilon^2+\frac12\varepsilon^3+
\frac13\varepsilon^4+\frac14\varepsilon^5+O(\varepsilon^6).
$$

由 (6.3) 夹逼即得 (6.5)--(6.6)。这不需要最优模型存在。证毕。

还有一个全参数的精确表达。令 $x=-\frac12\log q>0$，则

$$
U-B=\frac43e^{-x}\{x\sinh x-2(\cosh x-1)\}>0,\qquad
\frac UB=\frac{3x}{2[x+\tanh(x/2)]}.\tag{6.7}
$$

正性由 $\tanh(x/2)\lt x/2$ 得到；或者对括号连续求导验证。故本文区间对每个 $q>0$ 都严格优于旧的固定 $3/2$ 因子，在 $q\uparrow1$ 时区间比趋于一；在 $q\downarrow0$ 时仍趋于 $3/2$，远不可逆极限尚未由此闭合。

### 6.3 一般内部证书的常数最佳

**命题 6.3。** 对所有第 2 节模型都成立的尾缺口不等式
$\sigma_{\mathrm{int},C}\ge c[p_C\lambda_C-J_C]_+$ 中，最大可能的通用常数为 $c=4$。将 $\lambda_C$ 换成 $a_C$ 时结论相同。

**证明。** 定理 4.1 给出 $c=4$。对上述三态链的 $B$ 区域，只有一条内部无向边，且

$$
h_B=p_B\lambda_B-J=\frac{(1-\sqrt q)^2}{3},\qquad
\sigma_{\mathrm{int},B}=\frac{(1-q)\log(1/q)}3.
$$

又 $a_B=\lambda_B$，于是

$$
\frac{\sigma_{\mathrm{int},B}}{p_B\lambda_B-J}
=\frac{(1-q)\log(1/q)}{(1-\sqrt q)^2}\longrightarrow4\quad(q\uparrow1).
$$

任取 $c>4$，选足够接近一而仍小于一的 $q$ 即违反该更强不等式。证毕。此命题证明的是一般内部证书系数最佳，**不是** $B(q)$ 在每个固定 $q$ 的完整实现类中都尖锐。

### 6.4 跨边下界的精确饱和具有刚性

**命题 6.4。** 设 $0\lt q\lt 1$，某个有限、有限熵的隐藏链精确实现完整 $P_q$。若其跨边代价恰为 $L(q)$，则

$$
\sigma_{\mathrm{int},B}\ge\frac13(1-q)\log(1/q),\qquad \sigma\ge U(q).\tag{6.8}
$$

因此任何严格优于原三态总成本的精确实现，必定付出严格大于 $L(q)$ 的跨边成本。本命题不是关于“趋近等号”序列的稳定性结论。

**证明。** 记 $p=p_B=2/3$、$z=2\sqrt q/(1+q)\lt 1$。在定理 3.1 的不等式链

$$
\sigma_{\mathrm{cross}}\ge2J\phi(H/J)\ge2J\phi(z)
$$

中，恰等号和 $\phi$ 的严格递减性强制 $H=Jz=p\sqrt q$；严格 Jensen 等号强制每条非零跨边的 $2\sqrt{xy}/(x+y)=z$，从而流比为 $q$ 或 $q^{-1}$。双零跨边对可删去，单向正流与有限熵不相容。

$B$ 侧两次 Cauchy--Schwarz 也必须同时取等。加权那次说明 $c_id_i=q$ 对每个 $B$ 顶点成立，所以每个这样的顶点均有非零跨入和跨出流。顶点内那次说明该顶点所有非零跨边具有相同的定向流比。结合上面的 $q$ 或 $q^{-1}$，可将 $B$ 分成两个非空组 $B_+,B_-$，分别满足

$$
(c_i,d_i)=(q,1),\qquad (c_i,d_i)=(1,q).
$$

两侧跨流守恒给出 $\pi(B_+)=\pi(B_-)=p/2=1/3$；这允许任意多个 $A$ 状态以及每组任意多个 $B$ 状态。

设 $X$、$Y$ 分别为 $B_+\to B_-$ 及反向的总内部流。对 $B_+$ 求和平稳方程得

$$
X-Y=p(1-q)/2.\tag{6.9}
$$

令 $L_{\mathrm{int}}$ 为只含 $B$ 内部跃迁且对角为负内部行和的生成矩阵。它不必以 $\pi_B$ 平稳。由 $K_B=L_{\mathrm{int}}-\operatorname{diag}(c)$ 和第 2 节恒等式，

$$
g_B'''(0)=\frac{\langle d,K_Bc\rangle_\pi}{p}
=\frac{(1-q)(X-qY)-qJ}{p}.\tag{6.10}
$$

这里组内跃迁对 $L_{\mathrm{int}}c$ 的贡献为零，两组之间的贡献分别为 $(1-q)X$ 和 $-q(1-q)Y$，而 $\langle d,c^2\rangle_\pi=qJ$。

对定义 $P_q$ 的二相矩阵，其特征恒等式是 $K_B^2+2(1+q)K_B+(1+q+q^2)I=0$。由 (6.1) 或该恒等式可得

$$
g_B'''(0)=\frac{1+q}{2}(1-3q+q^2).
$$

完整观测律保证新实现具有同一导数。将此式及 $J=p(1+q)/2$ 代入 (6.10)，得到
$X-qY=p(1+q)(1-q)/2$。与 (6.9) 联立，解出 $X=1/3$、$Y=q/3$。

最后，对两组间的正向和反向流分别使用 log-sum 不等式，再相加，得该边集上的熵至少为

$$
X\log(X/Y)+Y\log(Y/X)=(X-Y)\log(X/Y)
=\frac13(1-q)\log(1/q).
$$

保留其余非负内部代价即得结论。证毕。

这里不能由跨边成本趋近 $L(q)$，直接令上述等号条件或第三导数公式连续地取极限。隐藏维数与内部速率可以同时增大，尚缺相应的统一稳定性估计。因此 (6.8) 不额外声称 $V_\infty(P_q)>B(q)$。

## 7. 有限时间的确定性证书

**命题 7.1。** 若对若干 $t_k>0$ 已知严格的概率上界 $0\lt g_C(t_k)\le\bar g_k\le1$，则

$$
\sigma_{\mathrm{int},C}\ge
4\max\left\{0,\max_k\left[-\frac{p_C}{t_k}\log\bar g_k-J_C\right]\right\}.\tag{7.1}
$$

这是定理 4.1 与对数单调性的直接推论。它是给定确定性上界后的代数保证，不提供如何从有限样本构造 $\bar g_k$ 的置信程序。若 $p_C,J_C$ 也只有误差区间，则还需对该表达式作相应的保守区间最小化；本文不虚构其统计覆盖率。

对 $P_q$，由 (6.2) 得 $g_B(t)\le\min\{1,A_qe^{-\lambda_Bt}\}$。故单个时间点已给出

$$
\sigma_{\mathrm{int},B}\ge
4\left[\frac{(1-\sqrt q)^2}{3}-\frac{2\log A_q}{3t}\right]_+.\tag{7.2}
$$

一旦 $t>2\log A_q/(1-\sqrt q)^2$，右侧为正。该显式证书以 $O(1/t)$ 趋近尾率证书。也可以直接使用 (6.1) 的精确 $g_B(t)$，得到稍强的有限时间下界。有限时间版本表明理论证书不必只以无穷时间极限来表述，但实验可用性仍取决于概率估计的精度和代价。

## 8. 数值示例与复核边界

下表只是已证解析公式的数值求值；不以数值搜索代替全维证明。

| $q$ | 原摘要下界 $L(q)$ | 新下界 $B(q)$ | 三态上界 $U(q)$ | $U/B$ |
|---:|---:|---:|---:|---:|
| 0.01 | 3.039412323 | 4.119412323 | 4.559118484 | 1.106740022 |
| 0.05 | 1.897297107 | 2.701012313 | 2.845945660 | 1.053658899 |
| 0.10 | 1.381551056 | 2.004943680 | 2.072326584 | 1.033608377 |
| 0.25 | 0.693147181 | 1.026480514 | 1.039720771 | 1.012898693 |
| 0.50 | 0.231049060 | 0.345430977 | 0.346573590 | 1.003307790 |
| 0.80 | 0.029752474 | 0.044613298 | 0.044628710 | 1.000345474 |

在基准点 $q=1/20$，新增的统一间隙为 $0.803715206000056$，使下界由 $1.897297106584194$ 提高为 $2.701012312584250$。[2] 还报告一个多相精确实现的更低上界约 $2.73611$；本文不把该外部构造当作自行复核过的证书。定理 (6.3)、(6.5) 及表中上界只依赖本文明确给出并可直接核算的三态实现。若采用来源报告的上界，必须保留这一验证层级差别。

配套检查覆盖有限链的平稳流恒等式、保留对角的几何路径比较、持续概率下界、边熵不等式、四状态摘要构造、三态闭式表达和 Taylor 系数。所有随机与浮点检查仅为实现诊断。主定理的全称量词由第 3--7 节的书面证明承担。

## 9. 文献定位和未解决问题

[1] 建立驻留分布及矩约束的最小耗散推断框架，并通过方差优化与实例展示用途。本文使用短时密度和持续概率尾部，输入统计不同，不声称对它的推断方法、数据效率或实验表现全面占优。[2] 已对完整路径实现问题证明全维正性、给出更好的有限架构实现，并明确留下全维最优架构是否达到的问题；其伴随稿被报告已有近平衡的 $\Theta((1-q)^2)$ 阶。本文新增的是显式正间隙及二阶、三阶系数，而不是再次认领阶数正性。

[3] 已有曲率--跨边 Hellinger 论证、有限模型严格不达、四状态高速逼近及摘要与完整路径的区别。[9] 已有交替更新观测的零代价分类、有限窗与误差盒证书。[10] 已有单侧摘要精确性、全参数 $L(q)$、$3/2$ 区间以及四态严格优于三态的构造，本文不认领这些结果，也不笼统宣称首次从有限窗推断隐藏耗散。其附录 A 将三态成本下界延伸到任意多个 $A$ 状态、但至多两个 $B$ 状态；命题 6.4 则对任意 $B$ 维数给出跨边精确等号下的刚性，假设和结论不同。

本稿把独立的内部边证书作为新组合的关键。[4]、[2] 已使用几何均值可逆化。非负矩阵的保留对角几何对称化及其谱半径比较亦属经典，见 [7] 的结果及 [8] 的明确陈述；本文未取得 [7] 的完整原文证明，而实际核对了 [8] 的对应公式。本文的贡献不在于发明几何矩阵或谱比较，而在于识别同侧内部耗散的可观测强制代价及其全维后果。[5] 的生存概率与耗散时间不等式比较前向和反向事件；偶标签不退出事件自身时间对称，本文没有通过观测时间箭头来推断熵产生。所有这些工具祖先都不因新应用而成为原创工具。

截至本文检索日，公开可核查材料中未发现与定理 4.1 的内部证书及定理 5.1 的加性组合、命题 6.3 的相应最佳系数及定理 6.1--6.2 完全等价的结论。此判断限于记录的检索范围。[2,3] 实际取得的是标记相应版本的全文镜像，实读其相关章节；没有取得官方文件字节，未完成官方与镜像的同哈希认证，也没有把获取完整文件等同于审计其中全部证明。尤其 [2] 引用的伴随稿《The two prices of equilibrium: hidden memory and dissipation behind time-symmetric stochastic data》尚未取得全文；[11] 仅摘要可读，不能逐式排除。这些访问限制保留为具体查新不确定性，不能据缺失推出已覆盖或未覆盖。配套来源记录逐项列出实际访问范围。

以下问题仍开放：每个固定 $q$ 的 $V_\infty(P_q)$ 精确值；新总下界 $B(q)$ 是否可由保持完整路径律的序列逼近；最优值是否在某个有限架构达到；真实最优值的四阶系数；以及可在有限样本上校准覆盖概率的统计估计程序。本文也不把“任意单个有限模型严格大于 $B$”误称为“全维下确界严格大于 $B$”。

## 参考文献

[1] Dominic J. Skinner and Jörn Dunkel. *Estimating Entropy Production from Waiting Time Distributions*. Physical Review Letters **127**, 198101 (2021). DOI: [10.1103/PhysRevLett.127.198101](https://doi.org/10.1103/PhysRevLett.127.198101). [作者公开正式稿](https://math.mit.edu/~dunkel/Papers/2021SkDu_PRL.pdf).

[2] Murad Aznagulov. *Thermodynamic Realizability of Hidden Markov Processes: Attainment, Observable Certificates, an Architecture-Independent Floor, and the Price of Architecture*. arXiv:2609.14623v2, 2026-11-20. [版本入口](https://arxiv.org/abs/2609.14623v2)。实际取得 [27 页版本镜像](https://arxiv.cnoctave.top/pdf/2609.14623)；实读引言、定义、§7 的相关证明、Table 1、Proposition 11、开放问题与讨论。未认证官方文件字节，未审计全部紧化证明或重演附属数值证书。

[3] Andrey V. Dobrynin and Anastasia Stroujkova. *When Time-Reversible Sensor Records Require Hidden Dissipation*. arXiv:2611.24898v1, 2026-11-18. [版本入口](https://arxiv.org/abs/2611.24898v1)。实际取得 [26 页含补充材料的镜像](https://arxiv.cnoctave.top/pdf/2611.24898)；实读模型、S5.1--S5.3、S6 优化设置和 S7 尖锐性及渐近部分。未认证官方文件字节，未审计全部正文证明。

[4] Persi Diaconis and Laurent Miclo. *On characterizations of Metropolis type algorithms in continuous time*. ALEA **6**, 199--238 (2009). [正式全文](https://alea.impa.br/articles/v6/06-09.pdf). 几何均值可逆化的相关先例；本文矩阵的对角约定另见 (4.3)。

[5] Gianmaria Falasco and Massimiliano Esposito. *Dissipation-Time Uncertainty Relation*. Physical Review Letters **125**, 120604 (2020). DOI: [10.1103/PhysRevLett.125.120604](https://doi.org/10.1103/PhysRevLett.125.120604). [作者预印本](https://arxiv.org/abs/2002.03234v3).

[6] Andreas Dechant. *Minimum entropy production, detailed balance and Wasserstein distance for continuous-time Markov processes*. Journal of Physics A: Mathematical and Theoretical **55**, 094001 (2022). DOI: [10.1088/1751-8121/ac4ac0](https://doi.org/10.1088/1751-8121/ac4ac0). 固定活动与耗散权衡的近邻；本文未设置活动预算。

[7] Allen J. Schwenk. *Tight bounds on the spectral radius of asymmetric nonnegative matrices*. Linear Algebra and its Applications **75**, 257--265 (1986). DOI: [10.1016/0024-3795(86)90193-X](https://doi.org/10.1016/0024-3795(86)90193-X). 本文核查书目信息及 [8] 中对该结果的明确引述，未取得此文全部证明。

[8] Katarina Bogdanović and Aljoša Peperko. *Monotonicity properties of weighted geometric symmetrizations*. Journal of Mathematical Inequalities **18**, 1535--1546 (2024). DOI: [10.7153/jmi-2024-18-87](https://doi.org/10.7153/jmi-2024-18-87). [期刊全文](https://files.ele-math.com/articles/jmi-18-87.pdf)，特别是首页式 (1)--(2)。

[9] Anonymous. *An architecture-independent dissipation floor for alternating-renewal observations*. v1.1.0-candidate, 2026-10-03. DOI: [10.5281/zenodo.23118474](https://doi.org/10.5281/zenodo.23118474). [一手论文源码](https://github.com/ipitchford/hidden-dissipation-floor/blob/main/PAPER.tex)。未同行评审的公开候选；实读固定窗、误差盒、零代价分类及限制，未重演全部检查器。

[10] Anonymous. *Hidden architecture and the thermodynamic cost of an exact stochastic signal*. v1.0.0-candidate, 2026-10-28. DOI: [10.5281/zenodo.23721621](https://doi.org/10.5281/zenodo.23721621). [一手论文源码](https://github.com/ipitchford/hidden-architecture-exact-signal/blob/main/paper/manuscript.tex)。未同行评审的公开候选；实读定义、两相及全部参数插入证明、摘要定理、数值限制、讨论与相关附录，未重演其数值搜索和全部有理证书。

[11] Murad Aznagulov. *The Spectral Cost of Detecting Nonequilibrium at Finite Temporal Resolution*. arXiv:2609.37205v1, 2026-09-29. [摘要入口](https://arxiv.org/abs/2609.37205v1)。本次仅取得摘要，未取得正文，不据此宣称逐式排除。
