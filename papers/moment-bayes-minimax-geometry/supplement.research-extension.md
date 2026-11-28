# 矩约束分类的计算边界与奇异信息

## 摘要

给定类别先验与有限个精确总体矩，最坏贝叶斯错误率能否有效计算，并产生在整个特征空间有效的随机分类器？新增最高奇数阶矩何时没有稳健决策价值，何时却能完全改变类别可分性？本文在有限矩极值理论的基础上回答这些问题，区分精确矩输入的计算问题与从样本估计相应风险泛函的统计问题。

对任意固定特征维数，给定任意类别数的有理均值、协方差与正先验，我们证明最坏贝叶斯错误率及真实连续随机分类器可在输入位长与精度位数的多项式时间内近似。该结论覆盖全部奇异、非奇异及混合输入，不要求最坏分布或原始全域二次对偶达到。关键是从达到的支持约化对偶构造全域近优证书：以有理投影矩阵的共同分母同时控制全部交面的非零特征值，再加入零矩成本的正交补惩罚。这个系数界无须枚举交面。将二次单项式提升为空间坐标后，严格裕量线性规划枚举的超平面区域提供全域精确分离；有显式内部球的有理椭球程序完成优化。固定类别数、任意维数也有多项式算法。一维时，结论进一步覆盖任意输入矩阶及全部可实现奇异截断矩。

当特征维数与类别数共同增长时，我们证明原始最坏贝叶斯风险的逆多项式精度加性近似为 NP-hard，归约是确定性的多项式时间 Turing 归约。全部风险查询都是真实可实现的有理二矩输入，其加权矩阵具有显式逆多项式正定下界，类别先验有同样下界，协方差条件数有多项式上界。证明先把受限二次证书的违约变成风险值函数上的定量间隙，再将其放入具有已知内外球的凸上图集，利用保持逆多项式精度的弱优化至弱成员归约。因而困难性属于优化后的统计量本身，不能归因于非法矩输入或仅仅某个特定分离接口。我们不主张固定类别数、均匀先验、常数精度或一次查询归约下的困难性。

对新增最高奇阶信息，我们给出完整的普适维数与阶数边界。一维任意阶，以及任意维的一阶或三阶，所有可实现新增奇阶切片均在原低偶阶矩族中相对全变差稠密，因此每个固定、参数无关、有界损失的有限观测程序具有相同最坏风险。从二维五阶开始，结论失败：对任意类别数和任意更高奇阶，共同低阶矩下的最坏分类错误率可为 \(G=1-\max_i\pi_i\)，而加入各类最高奇阶后可变为零。在统一有界球内、均值固定为零且协方差固定为 \(I_d/2\) 的实际采样分布族上，这个全空间矩歧义风险泛函具有最大跳跃；任何有限总采样预算下，允许自适应选择类别的 minimax 绝对估计风险恰为 \(G/2\)，平方风险恰为 \(G^2/4\)。受有界支撑限制的是实际采样分布，风险定义中的兼容分布仍允许整个欧氏空间。

## 问题直观、符号与证明导读

本文的输入是一组精确总体矩。它们通常与许多不同的类别分布相容。对每一组相容分布，Bayes 错误率表示知道该组分布时能够达到的最低分类错误；再对所有相容分布取上确界，得到本文的风险值。我们的算法还给出一个只用输入矩构造的随机分类器，并保证它在所有相容分布上的错误率都不超过输出证书。这个保证区别于只在有限样本点上检查分类约束。

| 符号 | 含义 |
|---|---|
| \(K,d\) | 类别数、欧氏特征维数；PH 中二者均可增长 |
| \(\pi_i,A_i\) | 类别先验及加权的常数／一阶／二阶矩矩阵 |
| \(\Phi(A)\) | 所有相容真实分布的 Bayes 错误率上确界 |
| \(h(x)\) | 各类别预测概率构成的随机分类器 |
| \(L,t\) | 有理输入的总位长、要求加性误差 \(2^{-t}\) 的精度参数 |
| \(V_i,\Pi_i\) | 矩阵 \(A_i\) 的像空间及其正交投影 |
| \(G\) | \(1-\max_i\pi_i\)，只预测最大先验类别得到的普适风险上界 |

一个具体例子说明 OD 的边界。取等先验两类，特征平面视为复平面。一类在五个满足 \(z^5=1\) 的单位根上均匀分布，另一类在五个满足 \(z^5=-1\) 的点上均匀分布。两类的四阶及以下矩相同；只给这些矩时，最坏错误率为 \(1/2\)。加入各自的五阶矩后，单位圆支撑和最高相位共同强迫两组互不相交的五点分布，错误率变为零。这是 OD5 的 \(d=2,n=5,K=2\) 实例。

再向两类分别混入质量 \(\epsilon\) 的同一个半径 \(\sqrt2\) 圆盘均匀分布。均值仍为零，协方差仍为 \(I_2/2\)。对每个 \(0<\epsilon<1\)，由这些采样律的精确矩定义的全空间鲁棒风险为 \(1/2\)，但采样律自身的 Bayes 错误率仅为 \(\epsilon/2\)。因此，OD 的统计不可能性针对那个跳跃的矩风险泛函；它没有把两个不同的风险量混为一谈。

证明依赖分成四条线。基础附录先把闭 PSD 规划的最优值与真实分布上确界相连，并给出达到的支持约化对偶。M 的共同分母谱界和零成本惩罚把它变成位长受控的全域证书；G 用一维插值处理任意矩阶。PH 则从一个可检测的证书违约出发，构造合法正定矩域上的风险间隙，再完成精度保持的值归约。OD 使用真实矩锥、支撑刚性与全变差近似，研究增加矩信息及有限观测的后果。各部分使用的外部算法和表示定理均在相应来源节中列明。

## 阅读路线与精确范围

各部分独立编号。M 部分给出多维二矩算法与定量奇异完成；PH 部分给出原始风险值的精度保持困难性归约；G 部分给出任意阶一维算法和用于 PH 的受限二次构造；OD 部分给出奇阶信息边界及统计后果。基础理论附录保留二矩与一维全阶极值的完整结构定理和证明。

| 输入或问题 | 结论 | 假设与范围 |
|---|---|---|
| 固定特征维数，任意类别数，二矩 | M1：风险近似与连续随机分类器；位复杂度为 \((K+1)^{O(d^2)}\operatorname{poly}(L,d,t)\) | 全部有理 PSD 输入、正先验；全空间；误差 \(2^{-t}\) |
| 固定类别数，任意特征维数，二矩 | 推论 C1：运行时间为 \(2^K\operatorname{poly}(K,d,L,t)\) | 同样覆盖全部奇异输入 |
| 一维，任意类别数与任意共同矩阶 | G1：多项式位复杂度的风险近似与分类器 | 输入承诺真实可实现；不将任意奇异 PSD Hankel 数据误作可实现数据 |
| 类别数与维数共同增长，二矩 | PH1：原风险值在明确逆多项式加性精度下 NP-hard | 确定性 Turing 归约；所有查询均正定、可实现且有多项式条件数界 |
| 最高奇阶何时普适无效 | OD1—OD5：特征判据与完整维阶边界 | 一维任意阶、任意维一／三阶有效；二维五阶起失效 |
| 精确矩风险的有限样本估计 | OD6—OD8：最大跳跃、精确 minimax 风险与置信集下界 | 目标为全空间矩歧义风险泛函，不是实际分布的 Bayes 错误率 |

**推论 C1（固定类别数的全维算法）。** 在 M1 的输入与输出条件下，也存在运行时间为 \(2^K\operatorname{poly}(K,d,L,t)\) 的算法。

**证明。** M2—M3 给出的全部交面系数界，其编码长度对变量 \(d\) 仍为多项式。对每个查询，直接枚举 M.26 中至多 \(2^K-1\) 个非空子集并进行有理 PSD 检验，利用 M5 提取有限有理违反点，即得到运行时间为 \(2^K\operatorname{poly}(K,d,L_q)\) 的强分离程序。M 第 6 节的系数盒、内部球、厚子水平集与有理椭球优化均对 \(K,d,L,t\) 保持多项式位复杂度，故替换分离程序即得结论。证毕。

二矩问题因此可以选择两种分离程序，获得

\[
\min\{2^K,(K+1)^{O(d^2)}\}\operatorname{poly}(K,d,L,t)
\]

的运行时间界。PH1 的困难性与这两个受控参数情形相容。它没有证明上述指数依赖最优，也没有给参数化复杂度意义上的必要充分刻画。

## 继承结果与先例边界

基础理论附录已经给出任意维二矩的精确有限共享矩 SDP、真实近最坏分布修复、奇异面约化与 minimax 等式；第 8.5 节已经给出任意共同截断阶的一维精确规划及最高奇阶对最坏上确界的无效性。这些均保留完整证明，不再计为本次新增。附录第 1.2 节的指数规模与未研究样本效率说明只限定基础部分，后续 M、G 与 OD 分别研究计算与估计。G3 本身的困难性仍仅针对证书分离；原始风险值的归约由独立的 PH 部分完成。

一般 minimax 分类、正部子集约束、矩锥表示、SOS、根分离、超平面区域枚举、凸上图集和椭球法均有先行工作。本文不将这些标准方法或“固定维可算、变维困难”这一一般研究框架作为独创原则。Bertsimas–Popescu 已研究矩概率界的计算复杂度，并指出内部条件下最高奇阶矩不改善全空间概率界；Liu 的保持逆多项式精度的弱优化归约是 PH 的明确外部依赖。新增计算内容是对完整精确矩分类问题实现的量词范围、全部奇异面的统一定量完成，以及合法且条件数受控的实际风险值困难性。

Frigyik–Gupta 的直接同题工作提供给定类别矩的最坏 Bayes 风险界；MRC 文献已有一般随机分类、子集约束与决策规则恢复。Huang 等的 MEMPM 已有先验加权目标，但其基本优化变量是二类超平面；Kitahara、Mizuno、Nakata 的二次／凸 minimax 分类处理二类各自最坏错误率的最大值。精确比较保留各自的分类器集合、支持域及输入特征，不能把这些文献笼统描述为没有先验或没有多类方法。

Altschuler–Boix-Adserà [AB21, AB22] 对输入离散分布的 Wasserstein 重心，已有固定维高精度多项式算法与变维精确／近似困难性；前者结合指数规模规划和几何分离，后者使用值与分离之间的 oracle 归约。这些是本研究重要的方法先例。其所读近似困难性定理使用随机归约并保留 \(\mathrm{NP}\not\subseteq\mathrm{BPP}\) 条件；本文 PH 明确使用 Liu 的确定性归约。对象上的差别仍须保留：指定离散边缘的运输重心与仅给精确矩的 worst-Bayes 优化不是同一个输入问题。García Trillos、Jacobs、Kim [GJK23] 又已将对抗多类分类等价改写为广义重心与多边缘最优传输，并恢复分类规则。因此，“多类分类与重心结构相联”也不作为本文独创主张。

Cristi、Russo、Zhang [CRZ26] 已构造共享全部矩而支撑两两不交的多分布族，并用于随机优化问题。因此，匹配矩但支撑可分、单位根筛选及一般矩信息不足不构成本文独立创新主张。OD5—OD8 的特定结论是有限截断中新增最高奇阶引发的最大改变，以及统一有界、固定协方差采样族上的风险泛函断点。Zhang、Xu、Zhang 的矩约束 DRO 稳定性结果 [ZXZ16] 保留 Slater 与 Hölder 条件，本文的奇异断点不否定那些内部稳定性结论。

- **[CRZ26]** A. Cristi, M. Russo, J. Zhang. *Moment Ambiguity and the Limits of Robust Stochastic Optimization*. [arXiv:2609.31090](https://arxiv.org/abs/2609.31090), 2026. 此处按已读取预印本比较，不赋予未经核实的正式录用状态。
- **[ZXZ16]** J. Zhang, H. Xu, L. Zhang. *Quantitative Stability Analysis for Distributionally Robust Optimization with Moment Constraints*. SIAM Journal on Optimization 26(3), 1855–1882 (2016). DOI [10.1137/15M1038529](https://doi.org/10.1137/15M1038529)。本次核验原刊摘要及书目信息，未据未读全文推断更强结论。
- **[KMN08]** T. Kitahara, S. Mizuno, K. Nakata. *Quadratic and Convex Minimax Classification Problems*. Journal of the Operations Research Society of Japan 51(2), 191–201 (2008). DOI [10.15807/jorsj.51.191](https://doi.org/10.15807/jorsj.51.191)。
- **[AB21]** J. M. Altschuler, E. Boix-Adserà. *Wasserstein barycenters can be computed in polynomial time in fixed dimension*. JMLR 22(44), 1–19 (2021). [原刊论文](https://www.jmlr.org/papers/volume22/20-588/20-588.pdf)。
- **[AB22]** J. M. Altschuler, E. Boix-Adserà. *Wasserstein Barycenters Are NP-Hard to Compute*. SIAM Journal on Mathematics of Data Science 4(1), 179–203 (2022). DOI [10.1137/21M1390062](https://doi.org/10.1137/21M1390062)；[作者预印本](https://arxiv.org/pdf/2101.01100)，所读版本的 Theorems 1.1–1.2 与 Propositions 2.2–2.3。
- **[GJK23]** N. García Trillos, M. Jacobs, J. Kim. *The multimarginal optimal transport formulation of adversarial multiclass classification*. JMLR 24(45), 1–56 (2023). [原刊记录及论文](https://www.jmlr.org/papers/v24/22-0698.html)。

## 复算材料的范围

随附 `code/hinge_oracle.py` 实现 G2 的全实线精确有理分离参考程序。已执行的有限复算包括 35 个二次／四次及边界输入与逐子集判定比较；71 个非空小图的 153,713 个精确半整数网格点核验 Max-Cut 恒等式；以及多边形低阶矩、固定协方差污染和 Jacobi 构造的整数／有理证书。相邻根隔离区间接触有理根的问题已通过自适应细化修复，并有可行及违反回归例。

M1、G1 与 PH1 是算法和归约定理。当前参考程序未实现完整多维 LP 区域枚举、有理椭球优化或全部归约管线，有限检查不代替一般证明，也不构成完整算法的性能测评。困难性中的逆多项式精度常数保守，未声称常数误差下也困难。

---

# Part M — Multivariate computation on every singular face

# Fixed-dimensional covariance minimax classification on every singular face

## 1. The result and its exact scope

Let \(d\geq1\), \(p=d+1\), \(e_0=(1,0,\ldots,0)^\top\), \(E=e_0e_0^\top\), and \(u(x)=(1,x^\top)^\top\) for \(x\in\mathbb R^d\). The input consists of rational matrices

\[
A_i=\int u(x)u(x)^\top\,d\mu_i(x)\in\mathbb S_+^p,
\qquad (A_i)_{00}=\pi_i>0,\qquad \sum_{i=1}^K\pi_i=1,
\tag{M.1}
\]

where \(\mu_i=\pi_iP_i\). Thus the first row records weighted first moments and the lower block records weighted second moments. Given rational priors, means, and covariance matrices, (M.1) is rational and computable by rational arithmetic. Conversely, PSD and positive \((0,0)\) entry are sufficient for a matrix to be the moment matrix of a finite-second-moment probability measure after normalization. There is no extra realizability assumption hidden at the singular boundary in this second-moment setting.

Let \(\mathcal P(A)\) contain all class-conditional Borel distributions with precisely these matrices. Write

\[
\Phi(A)=\sup_{(P_i)\in\mathcal P(A)}R_{\mathrm{Bayes}}(P_1,\ldots,P_K),
\qquad
\mathcal R_A(h)=\sup_{(P_i)\in\mathcal P(A)}
\sum_i\int(1-h_i(x))\,d\mu_i(x).
\tag{M.2}
\]

The supremum in \(\Phi\) need not be attained. A randomized classifier is a Borel map to the probability simplex.

> **Theorem M1 (fixed-dimensional, all-singular second-moment algorithm).**
> For every fixed \(d\), there is a deterministic algorithm which, from (M.1) and an integer \(t\geq1\), outputs rational quadratic polynomials \(q_i\), a rational number \(U\), and the explicit continuous randomized classifier in (M.4), such that
>
> \[
> \sum_i(1-q_i(x))_+\leq1\quad\text{for every }x\in\mathbb R^d,
> \qquad
> \Phi(A)\leq\mathcal R_A(h)\leq U\leq\Phi(A)+2^{-t}.
> \tag{M.3}
> \]
>
> Its bit running time is polynomial in \(K\), the total rational input length, and \(t\), for each fixed \(d\). The construction below gives a bound of the form \((K+1)^{O(d^2)}\operatorname{poly}(L,d,t)\), where \(L\) is the total input length. The coefficient/output length is polynomial in \(K,d,L,t\), including when \(d\) is allowed to vary.
>
> The theorem allows all PSD ranks, arbitrary mixtures of singular and nonsingular covariance matrices, noncompact distribution supports, and nonattainment of the distributional supremum or of the unmodified global quadratic dual.

Here the classifier formula is

\[
a_i(x)=(1-q_i(x))_+,\qquad
h_i(x)=a_i(x)\ (i\ne1),\qquad
h_1(x)=a_1(x)+1-\sum_i a_i(x).
\tag{M.4}
\]

The polynomials may equivalently be output as rational symmetric matrices \(Q_i\) with \(q_i(x)=u(x)^\top Q_i u(x)\), and

\[
U=\sum_i\langle Q_i,A_i\rangle.
\tag{M.5}
\]

No test of equality to an affine support is part of (M.4). At a rational input point the probabilities can be evaluated exactly in time polynomial in the model size and the point's encoding length.

The dependence on \(d\) is material. This is not a polynomial-time assertion when both \(K\) and \(d\) vary. It is also not a result about arbitrary higher moments in several variables. Its two ingredients are a uniform quantitative completion of the covariance support faces, and a completely rational fixed-dimensional global separator. The sign-arrangement, LP, and ellipsoid methods used in the latter are classical; their use alone is not asserted to be an original contribution.

For \(d=0\), the feature space is a single point and \(\Phi=1-\max_i\pi_i\); a constant classifier choosing a largest prior solves the problem directly.

## 2. Inherited exact moment identity and the reduced dual

The preserved baseline manuscript proves the exact subset PSD formula for (M.2), its true-measure recovery, and the attained face-reduced dual. Specifically, Theorems 3.1 and 4.3 of that manuscript give the following result. Define

\[
V_i=\operatorname{range}A_i,\qquad
V_S=\bigcap_{i\in S}V_i,
\qquad
\Pi_i=P_{V_i}.
\tag{M.6}
\]

There exist symmetric forms \(H_i\) on \(V_i\) such that

\[
P_{V_S}\left(\sum_{i\in S}H_i-(|S|-1)E\right)P_{V_S}\succeq0
\quad(\varnothing\ne S\subseteq[K]),
\tag{M.7}
\]

and

\[
\sum_i\langle H_i,A_i\rangle=\Phi(A).
\tag{M.8}
\]

Each \(H_i\) is PSD on \(V_i\), by the singleton constraint. The cost summands are therefore nonnegative, and each is at most one because \(0\leq\Phi(A)\leq1\).

This statement includes intersections \(V_S\) contained in \(\{v:v_0=0\}\). Such subspaces must not be dropped merely because they contain no vector of the form \(u(x)\); the baseline PSD relaxation can carry zero-mass second-moment blocks there. The present completion uses all of (M.7), including these directions.

For clarity about the dependency, the reduced primal has variables \(X_S\in\mathbb S_+(V_S)\), constraints \(\sum_{S\ni i}X_S=A_i\), and objective \(\sum_S(|S|-1)\langle E,X_S\rangle\). It has an interior point in the product of these reduced cones: put small positive multiples of \(P_{V_S}\) in nonsingleton blocks and leave positive definite remainders on each \(V_i\) in the singleton blocks. It is bounded since the PSD traces sum to the fixed input traces. Hence the finite-dimensional conic Slater theorem gives (M.7)–(M.8). The fact that its value equals the true distributional supremum is the baseline's moment-repair theorem, not an assumption that every zero-mass PSD block is a measure.

Let \(B_i\in\mathbb S_+^p\) be the zero extension of \(H_i\):

\[
B_i=\Pi_iH_i\Pi_i.
\tag{M.9}
\]

It has the same objective contribution and the same restrictions on every \(V_S\).

## 3. A single rational spectral bound for all intersections

All the bounds in this section are computable from the rational input; the optimal forms \(H_i\) themselves need not be computed.

### 3.1 Rational projectors and bounds on reduced multipliers

The projectors \(\Pi_i\) are rational. To compute one, take any rational full-column-rank matrix \(T_i\) whose columns span the column space of \(A_i\), and use

\[
\Pi_i=T_i(T_i^\top T_i)^{-1}T_i^\top.
\tag{M.10}
\]

The Moore–Penrose pseudoinverse is rational as well, for example via

\[
A_i^+=(A_i+I-\Pi_i)^{-1}-(I-\Pi_i).
\tag{M.11}
\]

Indeed \(A_i+I-\Pi_i\) acts as \(A_i\) on \(V_i\) and as the identity on \(V_i^\perp\). Each \(A_i\) has positive rank because \(\pi_i>0\). Define

\[
\delta=\min_i\frac1{\operatorname{tr}(A_i^+)}>0.
\tag{M.12}
\]

On \(V_i\), the smallest positive eigenvalue of \(A_i\) is at least \(\delta\). Thus (M.8) gives

\[
1\geq\langle B_i,A_i\rangle
\geq\delta\,\operatorname{tr}B_i,
\qquad
\|B_i\|_{\rm op}\leq\operatorname{tr}B_i\leq\delta^{-1}.
\tag{M.13}
\]

These are bounds on any optimal zero-extended reduced dual solution.

### 3.2 Simultaneous nonzero spectral gap for every subset

Choose a positive integer \(D\) that is a common denominator of all entries of all \(\Pi_i\). The product of their positive reduced denominators suffices; a least common multiple is optional. For a nonempty \(S\), put

\[
T_S=\sum_{i\in S}(I-\Pi_i).
\tag{M.14}
\]

This PSD matrix satisfies

\[
\ker T_S=V_S,\qquad \|T_S\|_{\rm op}\leq |S|\leq K.
\tag{M.15}
\]

Define the single rational number

\[
\beta=D^{-p}K^{-(p-1)}.
\tag{M.16}
\]

**Lemma M2 (uniform intersection spectral bound).** Every nonzero eigenvalue of every \(T_S\) is at least \(\beta\), simultaneously for all nonempty subsets \(S\).

*Proof.* Suppose \(\operatorname{rank}T_S=k\geq1\), with positive eigenvalues \(\lambda_1,\ldots,\lambda_k\). The \(k\)-th elementary symmetric function of all \(p\) eigenvalues is exactly \(\prod_{j=1}^k\lambda_j\). It also equals the sum of the \(k\times k\) principal minors. Because \(DT_S\) is integral, that sum is a positive integer divided by \(D^k\), and hence is at least \(D^{-k}\). All other positive eigenvalues are at most \(K\), so

\[
\min_j\lambda_j\geq D^{-k}K^{-(k-1)}
\geq D^{-p}K^{-(p-1)}.
\]

If \(T_S=0\), there are no nonzero eigenvalues and the assertion is vacuous. This proves the lemma without enumerating subsets or measuring angles numerically. ∎

## 4. Quantitative completion of every singular face

Put

\[
W=\sum_i\operatorname{tr}A_i\geq\sum_i(A_i)_{00}=1,
\qquad
C=K(\delta^{-1}+1).
\tag{M.17}
\]

**Theorem M3 (uniform global quadratic completion).** For every rational \(\eta>0\), define

\[
M_\eta=\frac{C+2C^2/\eta}{\beta}.
\tag{M.18}
\]

There are matrices

\[
Q_i=B_i+\eta I+M_\eta(I-\Pi_i)
\tag{M.19}
\]

whose quadratic polynomials satisfy every global subset inequality

\[
\sum_{i\in S}Q_i-(|S|-1)E\succeq0
\qquad(\varnothing\ne S\subseteq[K]).
\tag{M.20}
\]

Their objective is exactly

\[
\sum_i\langle Q_i,A_i\rangle=\Phi(A)+\eta W.
\tag{M.21}
\]

The coefficient absolute values of \(q_i(x)=u(x)^\top Q_i u(x)\), in the ordinary monomial basis, are bounded by the explicitly computable rational quantity

\[
R_\eta=2(\delta^{-1}+\eta+M_\eta).
\tag{M.22}
\]

For \(\eta=2^{-t}/(4W)\), the encoding lengths of all quantities in (M.12), (M.16)–(M.18), and (M.22) are polynomial in \(K,d,L,t\).

*Proof of global feasibility.* Fix \(S\ne\varnothing\), and abbreviate

\[
C_S=\sum_{i\in S}B_i-(|S|-1)E.
\]

Then \(\|C_S\|_{\rm op}\leq C\), by (M.13) and \(\|E\|_{\rm op}=1\). Its restriction to \(V_S\) is PSD by (M.7). Decompose an arbitrary \(z\in\mathbb R^p\) orthogonally as \(z=v+w\), with \(v\in V_S\) and \(w\in V_S^\perp\). Using (M.15)–(M.16) and \(v^\top C_Sv\geq0\), we have

\[
\begin{aligned}
z^\top\left(C_S+|S|\eta I+M_\eta T_S\right)z
&\geq -2C\|v\|\|w\|-C\|w\|^2
+\eta\|v\|^2+\eta\|w\|^2
+M_\eta\beta\|w\|^2\\
&\geq \frac{\eta}{2}\|v\|^2+
\left(\eta+M_\eta\beta-C-\frac{2C^2}{\eta}\right)\|w\|^2\\
&=\frac{\eta}{2}\|v\|^2+\eta\|w\|^2.
\end{aligned}
\tag{M.23}
\]

The second inequality is \(2C\|v\|\|w\|\leq(\eta/2)\|v\|^2+(2C^2/\eta)\|w\|^2\). If \(V_S^\perp=\{0\}\), its \(w\) term is simply absent; if \(V_S=\{0\}\), its \(v\) term is absent. Thus no exceptional-rank case is excluded. The matrix in (M.23) is precisely the left side of (M.20), and is in fact at least \((\eta/2)I\).

*Proof of cost and coefficient bounds.* Since \((I-\Pi_i)A_i=0\), the penalty in (M.19) has zero moment cost. The \(\eta I\) additions cost \(\eta W\), proving (M.21). Moreover

\[
\|Q_i\|_{\rm op}\leq\delta^{-1}+\eta+M_\eta.
\]

Every diagonal polynomial coefficient is one matrix entry and every off-diagonal coefficient is twice one entry, proving (M.22).

*Bit lengths.* Rank selection, (M.10) and (M.11) use rational linear algebra on matrices of order at most \(p\). Fraction-free elimination and determinant bounds give polynomial output lengths and polynomial bit running time. The bit length of the chosen \(D\) is at most the sum of the polynomially many projector-denominator lengths. Therefore

\[
\log_2\beta^{-1}=p\log_2D+(p-1)\log_2K
\]

is polynomial in the input parameters. The same is true of \(\delta^{-1}\), \(W\), \(\eta^{-1}=4W2^t\), \(M_\eta\), and \(R_\eta\). No intersections \(V_S\), optimal dual coefficients, algebraic eigenvectors, or exact optimal objective need to be computed for this bound. ∎

**Consequences.** The infimum of the unmodified global quadratic dual equals \(\Phi(A)\), even when that infimum is not attained. More quantitatively, it has arbitrarily accurate feasible points within coefficient boxes of polynomial encoding length on every rational singular input. This is the role of Theorem M3 in the algorithm; it is not a claim of exact global-dual attainment.

## 5. A rational fixed-dimensional global separation oracle

We now give a separator for arbitrary queried rational quadratics, not just the completed tuple of Section 4. Define

\[
\mathcal D_d=
\left\{(q_i)_{i=1}^K:\sum_i(1-q_i(x))_+\leq1
\text{ for all }x\in\mathbb R^d\right\}.
\tag{M.24}
\]

The pointwise positive-part identity gives the equivalence

\[
(q_i)\in\mathcal D_d
\ \Longleftrightarrow\
\sum_{i\in S}q_i(x)\geq|S|-1
\quad\text{for every }x\text{ and every nonempty }S.
\tag{M.25}
\]

For \(q_i(x)=u(x)^\top Q_i u(x)\), it follows that

\[
(q_i)\in\mathcal D_d
\ \Longleftrightarrow\
G_S:=\sum_{i\in S}Q_i-(|S|-1)E\succeq0
\quad\text{for all nonempty }S.
\tag{M.26}
\]

Indeed a quadratic polynomial \(u(x)^\top Gu(x)\) is globally nonnegative if and only if \(G\succeq0\). To verify the less immediate direction, for a vector \(v\) with \(v_0\ne0\), its quadratic form equals \(v_0^2u(v_{1:d}/v_0)^\top Gu(v_{1:d}/v_0)\); then pass to \(v_0=0\) by continuity.

There are exponentially many constraints in (M.26). The next construction identifies a polynomial-size family of subsets sufficient to separate each particular query when \(d\) is fixed. It deliberately allows extra subsets that have no active region in the original feature space. This overenumeration is sound because every globally feasible tuple must satisfy every subset constraint.

### 5.1 Lift to affine hyperplanes

Let

\[
n=\frac{d(d+3)}2,
\qquad
\varphi(x)=(x_a,\ x_ax_b:\ 1\leq a\leq d,\ 1\leq a\leq b\leq d)
\in\mathbb R^n,
\tag{M.27}
\]

with any fixed nonrepeating order. Write each threshold as

\[
q_i(x)-1=\ell_i(\varphi(x)),
\tag{M.28}
\]

where \(\ell_i\) is a rational affine linear function of \(z\in\mathbb R^n\).

Constant positive thresholds are always inactive; constant negative thresholds are always active; identically zero thresholds are always inactive. Treat these signs directly. The other \(\ell_i=0\) are proper affine hyperplanes. Let \(\mathcal A\) be the set of sign patterns of all full-dimensional regions of this affine hyperplane arrangement in \(\mathbb R^n\). Every such pattern supplies an active set \(S\), consisting of the negative signs and the constant-negative thresholds.

**Lemma M4 (enumeration by rational linear programs).** These patterns can be listed using at most

\[
2K\sum_{j=0}^{n}\binom Kj
\leq 2K(K+1)^n
\tag{M.29}
\]

exact rational LP calls, each of polynomial input size. Their count is at most \(\sum_{j=0}^n\binom Kj\).

*Proof.* Insert hyperplanes sequentially. Start with the empty sign word. For each retained word, test the two possible extensions by the new hyperplane. To test a proposed strict sign word \(\sigma\), solve the rational linear program

\[
\max_{\xi,z}\ \xi
\quad\text{subject to}\quad
\sigma_j\ell_j(z)\geq\xi\quad\text{for all inserted }j,
\qquad \xi\leq1.
\tag{M.30}
\]

It is feasible, since \(\xi\) can always be chosen sufficiently negative for any fixed \(z\), and its optimum is finite and attained. The strict sign word is realized if and only if the optimum is positive. Rational LP computes that optimum and its sign exactly in polynomial bit time. Nonempty intersections of strict affine halfspaces are open convex regions, so retained words are exactly the full-dimensional arrangement regions.

For completeness, the classical region-count bound follows from the recurrence

\[
R(k,n)\leq R(k-1,n)+R(k-1,n-1):
\]

newly split old regions inject into the regions cut on the inserted hyperplane by the preceding hyperplanes. With \(R(0,n)=1\) and \(R(k,0)\leq1\), induction gives \(R(k,n)\leq\sum_{j=0}^n\binom kj\). Degeneracies, duplicate hyperplanes and parallel hyperplanes can only decrease this count. At each insertion at most twice the number of previous regions are tested, proving the stated bound. ∎

This is an ordinary rational LP procedure. It does not need a cylindrical algebraic decomposition or conversion of algebraic sample points to rational points.

### 5.2 Why the lifted patterns suffice

For every active set \(S\) produced by Lemma M4, test the rational matrix \(G_S\) in (M.26) for PSD. The empty set may be omitted, since its formal matrix is \(E\succeq0\).

If any tested matrix is not PSD, the query is infeasible by (M.26), even if its lifted pattern is not attained by a true point \(\varphi(x)\). No extra pattern can falsely reject a feasible query.

Conversely, suppose the query violates (M.24). Its strict violation set is a nonempty open subset of \(\mathbb R^d\), since the positive-part sum is continuous. Each nonzero threshold polynomial \(q_i-1\) has a zero set with empty interior, and a finite union of such zero sets still has empty interior. Thus some violating \(x\) avoids all nonzero threshold zeros. Its lifted vector \(\varphi(x)\) has strict signs for all nonconstant affine forms in (M.28), so those signs occur in a full-dimensional ambient arrangement region. Let \(S\) be its active set. At this point,

\[
u(x)^\top G_Su(x)=
\sum_{i\in S}q_i(x)-(|S|-1)
=1-\sum_i(1-q_i(x))_+<0.
\tag{M.31}
\]

Hence the PSD test for this enumerated \(S\) fails. This proves completeness. It handles both noncompact tails and boundary tangencies through the open strict-violation argument, with no bounded-support replacement.

### 5.3 A rational finite point from a failed PSD test

**Lemma M5 (polynomial-bit negative witness and dehomogenization).** Given a rational symmetric matrix \(G\not\succeq0\), one can compute in polynomial bit time a rational \(x\in\mathbb R^d\), of polynomial bit length, with \(u(x)^\top Gu(x)<0\).

*Proof.* First find a rational vector \(v\) with \(v^\top Gv<0\) by exact symmetric elimination. Here is a direct constructive version.

- A negative diagonal entry gives the corresponding coordinate vector.
- If a diagonal entry is zero but its row contains an off-diagonal \(a\ne0\), while all diagonals are nonnegative, choose that coordinate with value one and the other coordinate with value \(-a/(b+1)\), where \(b\geq0\) is the other diagonal. Its quadratic form is
  \[
  -\frac{a^2(b+2)}{(b+1)^2}<0.
  \]
- Remove zero rows and columns. For a positive diagonal pivot \(a\), the matrix is congruent to \(\operatorname{diag}(a,G')\), where \(G'\) is its rational Schur complement. If the original matrix is not PSD, then \(G'\) is not PSD. Recurse and lift a negative vector \(w\) to \((-b^\top w/a,w)\).

Fraction-free implementation, or the usual minor formulas for Schur complements, bounds all intermediate rational lengths polynomially in the matrix size and input coefficient length. The recursive lifts and the displayed zero-pivot vector preserve a polynomial bit bound. Thus this supplies \(v\) without computing an algebraic eigenvector.

If \(v_0\ne0\), take \(x=v_{1:d}/v_0\). If \(v_0=0\), put

\[
a=-v^\top Gv>0,\qquad b=|e_0^\top Gv|,
\qquad c=|G_{00}|,
\qquad
h=\min\left(1,\frac{a}{4(1+2b+c)}\right)>0.
\tag{M.32}
\]

For \(\widehat v=v+he_0\),

\[
\widehat v^\top G\widehat v
\leq-a+2hb+h^2c
\leq-a+h(2b+c)
\leq-3a/4<0.
\tag{M.33}
\]

It now has nonzero first coordinate \(h\), so \(x=\widehat v_{1:d}/h\) is the required finite rational point. All operations preserve polynomial encoding length. ∎

Applying the lemma to \(G_S\) yields the exact rational cut

\[
\sum_{i\in S}q_i^{\rm generic}(x)\geq|S|-1
\tag{M.34}
\]

in generic monomial-coefficient variables. Every tuple in \(\mathcal D_d\) satisfies it and the query strictly violates it. The selected \(S\) need not be the active set at the returned witness; (M.25) shows that this is unnecessary.

**Theorem M6 (fixed-dimensional strong rational separation).** Membership in \(\mathcal D_d\) admits a strong rational separator with bit running time \((K+1)^{O(d^2)}\operatorname{poly}(L_q,d)\), where \(L_q\) is the rational query length. Returned cuts and witness points have polynomial encoding length in \(K,d,L_q\). The separator is exact on all of \(\mathbb R^d\).

*Proof.* Use Lemma M4, the PSD tests justified in Section 5.2, and Lemma M5. Exact rational LP and symmetric elimination are polynomial bit algorithms. The enumeration is the only nonpolynomial dependence on a variable dimension, and \(n=d(d+3)/2\). ∎

## 6. Bounded convex optimization with exact-feasible output

We finish Theorem M1. Work in the ordinary quadratic monomial coordinates, with

\[
N=K(n+1)=K\frac{(d+1)(d+2)}2
\]

scalar coefficients. Set

\[
\varepsilon=2^{-t},\qquad
\eta=\frac{\varepsilon}{4W},\qquad
B_{\rm box}=4(p+1)+R_\eta,
\qquad
\mathcal C_B=\mathcal D_d\cap[-B_{\rm box},B_{\rm box}]^N.
\tag{M.35}
\]

The objective \(J(q)=\sum_i\langle Q_i,A_i\rangle\) is a rational linear functional of these coordinates. Theorem M3 gives

\[
\Phi(A)\leq v_B:=\min_{\mathcal C_B}J(q)
\leq\Phi(A)+\varepsilon/4.
\tag{M.36}
\]

The minimum exists by compactness. The all-one tuple is feasible with cost one, so \(0\leq v_B\leq1\). Theorem M6 and the rational box inequalities give an exact separator for \(\mathcal C_B\).

### 6.1 A known interior ball on the noncompact domain

For every class use the center polynomial

\[
q_i^0(x)=(p+1)(1+\|x\|^2).
\tag{M.37}
\]

The sum of the absolute values of all monomials of degree at most two is

\[
\sum_{0\leq a\leq b\leq d}|u_a(x)u_b(x)|
=\frac12\left[\left(\sum_{a=0}^d|u_a(x)|\right)^2+\|u(x)\|^2\right]
\leq\frac{p+1}{2}\|u(x)\|^2.
\tag{M.38}
\]

A coefficient perturbation of total Euclidean norm at most \(1/2\) changes each coefficient by at most \(1/2\). Therefore each perturbed center polynomial is at least

\[
\left(p+1-\frac{p+1}{4}\right)\|u(x)\|^2
=\frac{3(p+1)}4\|u(x)\|^2\geq1.
\]

The last inequality holds for \(p\geq2\), as assumed here. Thus the Euclidean radius-\(1/2\) ball about \(q^0\) lies in \(\mathcal D_d\), and the chosen box contains it as well. An outer rational radius for \(\mathcal C_B\) is \(N B_{\rm box}+1\).

This center controls perturbations uniformly at infinity; a constant center would not have this property.

### 6.2 Thick near-optimal sublevels

Put

\[
V=\sum_i\sum_{0\leq a\leq b\leq d}|(A_i)_{ab}|\geq1,
\qquad
\Omega=(p+1)V.
\tag{M.39}
\]

Here \(\|J\|_2\leq V\), since the moment paired with the coefficient of \(u_au_b\) is exactly \((A_i)_{ab}\). Also \(J(q^0)=(p+1)W\leq\Omega\).

Fix \(0<\gamma<1\) and an optimizer \(q^*\) of \(\mathcal C_B\), and set

\[
\theta=\frac{\gamma}{4\Omega},\qquad
q^\theta=(1-\theta)q^*+\theta q^0,
\qquad
\rho=\frac{\theta}{2}=\frac{\gamma}{8\Omega}.
\tag{M.40}
\]

Convexity puts the radius-\(\rho\) ball about \(q^\theta\) in \(\mathcal C_B\). Its center has cost at most \(v_B+\gamma/4\), and all its points have cost at most

\[
v_B+\gamma/4+V\rho
\leq v_B+3\gamma/8
< v_B+\gamma.
\tag{M.41}
\]

Thus every sublevel \(\mathcal C_B\cap\{J\leq s\}\) with \(s\geq v_B+\gamma\) contains a radius-\(\rho\) ball.

Use the standard rational ellipsoid feasibility routine with the known outer radius and exact separation. In a number of bit operations polynomial in the coefficient dimension, the relevant encoding lengths, and \(\log(1/\rho)\), it either returns a rational point accepted by the exact oracle, or certifies that the searched body contains no ball of radius \(\rho\). This is the usual volume form of the bounded-body ellipsoid theorem. In particular, successful output here is exactly feasible, since acceptance is tested by Theorem M6. Failure is not treated as an exact emptiness certificate.

### 6.3 Accuracy procedure

Take \(\gamma=\varepsilon/16\). Maintain \(L_0\leq v_B\leq U_0\), together with a stored feasible tuple of objective \(U_0\), initialized by \(L_0=0,U_0=1\) and the all-one tuple. At each step test the sublevel threshold \(s=(L_0+U_0)/2\).

- On success, store the returned tuple and replace \(U_0\) by its actual objective, which is at most \(s\).
- On failure, (M.41) gives \(s< v_B+\gamma\); replace \(L_0\) by \(\max(L_0,s-\gamma)\).

While \(U_0-L_0>4\gamma\), the interval width decreases by at least a fixed factor: success halves it, and failure leaves width at most one half its old width plus \(\gamma\), hence at most three quarters of the old width. After \(O(\log(1/\varepsilon))\) tests, it has width at most \(4\gamma\). The stored exactly feasible rational tuple then has objective

\[
\Phi(A)\leq U_0\leq v_B+4\gamma
\leq\Phi(A)+\varepsilon/4+\varepsilon/4
\leq\Phi(A)+\varepsilon.
\tag{M.42}
\]

All radii, coefficient bounds, objective coefficients and sublevel thresholds have polynomial binary lengths. The rational ellipsoid method uses polynomial-length queries and polynomially many oracle calls. Each oracle call has the bound in Theorem M6. This proves the asserted running time and output length.

Finally, (M.24) makes (M.4) a continuous simplex-valued function, and \(1-h_i(x)\leq q_i(x)\) pointwise. All quadratics are integrable under the prescribed second moments. Hence

\[
\mathcal R_A(h)\leq\sum_i\int q_i\,d\mu_i=J(q)=U_0.
\]

For every classifier its risk at each fixed distribution group is at least that group's Bayes error, so \(\mathcal R_A(h)\geq\Phi(A)\). This proves all of Theorem M1. ∎

## 7. What the theorem adds, and what it does not

The reduction from pointwise subsets to positive parts, the bound for affine arrangements, polynomial-time rational LP, and the ellipsoid method are existing methods. The global separator here is an application of them to the quadratic certificate family. Its rational witness extraction is explicit, so no algebraic witness-height or noncompact sampling assumption is left implicit.

The all-singular completion is the step needed to turn that separator into the stated algorithm on the full input class. It gives one computable penalty coefficient that controls all intersection faces simultaneously, even though those faces are not enumerated in computing the coefficient bound. Its denominator-based \(\beta\) accounts for arbitrarily close rational subspaces. It also controls directions with zero homogeneous mass coordinate, which cannot be discarded.

The theorem provides a polynomially encoded continuous near-minimax classifier on the original \(\mathbb R^d\). It does not output least-favorable distributions, does not certify that such distributions attain the supremum, does not give an exact rational optimum, and does not claim that the global quadratic dual attains its infimum at singular inputs.

This extension improves the dimension scope of the algorithmic result from a line to every fixed feature dimension for second moments. The earlier univariate result still has distinct content: its complexity is polynomial in an arbitrary input moment order. The lifted-arrangement approach alone would not provide that stronger dependence on order.

### Implementation status

The full lifted-arrangement LP enumeration, rational ellipsoid optimizer, and classifier-production pipeline are not implemented or benchmarked here. The accompanying code covers univariate separation and finite explicit-construction checks. Those checks do not constitute an implementation of Theorem M1.

## 8. Sources

The principal dependencies and relevant predecessor boundaries are:

1. **Preserved baseline, Theorems 3.1 and 4.3.** Exact equality between the true worst Bayes supremum and the subset PSD program; zero-mass moment repair; and an attained dual on the exact range-intersection faces. The present theorem assumes those proved results. It does not replace their true-measure argument by PSD feasibility.

2. **L. G. Khachiyan, “A polynomial algorithm in linear programming,” Doklady Akademii Nauk SSSR 244(5), 1093–1096 (1979); English translation, Soviet Mathematics Doklady 20, 191–194.** [Original publication record and original paper](https://www.mathnet.ru/eng/dan42319). This supplies the classical rational LP bit-complexity method used in (M.30), not an original algorithmic contribution of this extension.

3. **M. Grötschel, L. Lovász, A. Schrijver, “The ellipsoid method and its consequences in combinatorial optimization,” Combinatorica 1, 169–197 (1981), DOI [10.1007/BF02579273](https://doi.org/10.1007/BF02579273).** [Author-hosted original](https://www.zib.de/userpage/groetschel/pubnew/paper/groetschellovaszschrijver1981a.pdf). Also their *Geometric Algorithms and Combinatorial Optimization* (1988), DOI [10.1007/978-3-642-97881-4](https://doi.org/10.1007/978-3-642-97881-4). The contribution in Section 6 is the explicit bounded-body and sublevel geometry for this singular moment problem; general oracle optimization is classical.

4. **D. Bertsimas and I. Popescu, “Optimal inequalities in probability theory: A convex optimization approach,” SIAM Journal on Optimization 15(3), 780–804 (2005), DOI [10.1137/S1052623401399903](https://doi.org/10.1137/S1052623401399903).** [Author-hosted original](https://web.mit.edu/dbertsim/www/papers/MomentProblems/Optimal-inequalities-in-probability-theory-A-convex-optimization-approach-SIAM15.pdf). General moment duality, polynomial positivity, and dimension-dependent moment optimization complexity are predecessor methods. The exact multiclass singular completion and genuine classifier conclusion need comparison against this literature; they cannot be certified as novel merely from a different presentation.

5. **S. Mazuelas, M. Romero, P. Grünwald, “Minimax Risk Classifiers with 0–1 Loss,” JMLR 24(208), 1–48 (2023).** [Primary paper](https://www.jmlr.org/papers/volume24/22-0339/22-0339.pdf). General MRC duality and decision-rule construction predate this extension. Its bounded-feature setup and approximations should be compared carefully with the exact unbounded raw second-moment family here.

6. **Bondugula, Mazuelas, Pérez, “Efficient Large-Scale Learning of Minimax Risk Classifiers,” author preprint [arXiv:2511.17626](https://arxiv.org/html/2511.17626v1).** Pointwise subset screening by label sorting is prior work and is not a novelty claim here.

7. **Tzu-Ying Liu and Hui Jiang, “Minimizing Sum of Truncated Convex Functions and Its Applications,” JCGS 28(1), 1–10 (2019), DOI [10.1080/10618600.2017.1390471](https://doi.org/10.1080/10618600.2017.1390471).** [Author preprint](https://arxiv.org/abs/1608.00236). Low-dimensional partition methods and high-dimensional hardness for clipped/truncated objectives are relevant predecessors. The proposed increment should be assessed at the level of the full covariance moment-classification theorem and the quantitative treatment of all singular faces.



---

# Part PH — Complexity of the original risk value

# Inverse-polynomial hardness of the original second-moment Bayes value

## 1. Statement and exact computational scope

Let \(p=d+1\), \(v(x)=(1,x^{\mathsf T})^{\mathsf T}\), and let \(A=(A_1,\ldots,A_K)\) be a tuple of symmetric \(p\times p\) matrices. Weighted class measures have total moments

\[
 A_i=\int_{\mathbb R^{p-1}}v(x)v(x)^{\mathsf T}\,d\mu_i(x),
 \qquad \sum_i\mu_i(\mathbb R^{p-1})=1.
 \tag{PH.1}
\]

Write

\[
 \Phi(A)=\sup_{\mu:\,\text{(PH.1)}}
 \left[1-\int\max_{1\le i\le K}\frac{d\mu_i}{d\nu}\,d\nu\right],
 \tag{PH.2}
\]

where any common dominating finite measure \(\nu\) can be used. Thus \(\Phi\) is the original worst Bayes misclassification probability over all distributions on the full Euclidean space with the prescribed moments. The equality with the finite subset SDP is established in the preserved manuscript, but the reduction below can be proved directly from (PH.2).

For \(p\ge3\), \(K\ge2\), set

\[
 \lambda_{p,K}=\frac1{160p^2K^3},
 \qquad
 \mathcal A_{p,K}=
 \left\{A:
 A_i\succeq\lambda_{p,K}I_p,\quad
 \sum_i(A_i)_{00}=1,\quad
 \sum_i\operatorname{tr}A_i\le p+1\right\}.
 \tag{PH.3}
\]

The following explicit accuracy is convenient. The constants are deliberately conservative:

\[
\begin{gathered}
 g=\frac1{10pK^2},\qquad
 r=\frac1{4K^2p},\qquad
 H=3(p+1)+2,\qquad
 N=\frac{Kp(p+1)}2,\qquad R=6(p+2),\\
 \theta=\frac{g}{16(H+1)},\qquad
 \varepsilon=\frac{\theta r}{2},\qquad
 \beta_*=\frac{r^3\varepsilon^3}{2^{20}N^5R^5},\qquad
 \eta_{p,K}=\frac{\beta_*}{4}.
 \tag{PH.4}
\end{gathered}
\]

Every reciprocal in (PH.3)–(PH.4) is a fixed polynomial in \(p,K\); in particular, \(\eta_{p,K}\) is an inverse-polynomial accuracy, not exponentially small in the dimensions.

**Theorem PH1 (hardness of the primal risk value on uniformly positive definite data).** Suppose a deterministic algorithm, given rational \(A\in\mathcal A_{p,K}\), returns a rational number \(\widehat\Phi(A)\) satisfying

\[
 |\widehat\Phi(A)-\Phi(A)|\le\eta_{p,K}
 \tag{PH.5}
\]

in time polynomial in the rational input length. Then \(\mathrm P=\mathrm{NP}\). More precisely, simple unweighted Max-Cut admits a deterministic polynomial-time Turing reduction to these value queries. The reduction makes polynomially many queries, every one of which satisfies (PH.3); it does not query a singular matrix or an unrealizable moment tuple.

Consequently, unless \(\mathrm P=\mathrm{NP}\), there is no deterministic fully polynomial additive approximation scheme for this worst Bayes value, even on the class (PH.3). The result also applies to the randomized-classifier minimax value because the preserved manuscript proves that this value equals \(\Phi\).

This is a Turing reduction, not a claimed many-one reduction to a single moment tuple. Both \(p\) and \(K\) vary. Class priors are part of the input; uniform-prior hardness is not asserted.

### 1.1 What the positive definite promise guarantees

For every tuple in (PH.3), let

\[
 A_i=\begin{pmatrix}\pi_i&b_i^{\mathsf T}\\b_i&C_i\end{pmatrix},
 \qquad m_i=b_i/\pi_i,\qquad
 \Sigma_i=C_i/\pi_i-b_ib_i^{\mathsf T}/\pi_i^2.
 \tag{PH.6}
\]

Then \(\lambda_{p,K}\le\pi_i\le1\), and the Gaussian law with mean \(m_i\) and covariance \(\Sigma_i\) realizes the normalized class moments. In particular, the inputs are genuine distributions' moments. The Schur complement satisfies

\[
 \lambda_{p,K}I_{p-1}
 \preceq C_i-b_ib_i^{\mathsf T}/\pi_i
 \preceq(p+1)I_{p-1}.
 \tag{PH.7}
\]

The lower inequality follows by minimizing

\[
 (t,z)^{\mathsf T}A_i(t,z)
 \ge\lambda_{p,K}(t^2+\|z\|^2)
\]

over \(t\). The upper inequality follows from \(C_i\preceq(p+1)I\). Therefore

\[
 \kappa_2(A_i),\ \kappa_2(\Sigma_i)
 \le\frac{p+1}{\lambda_{p,K}}
 =160p^2K^3(p+1).
 \tag{PH.8}
\]

The first bound uses \(A_i\preceq(p+1)I_p\); the second uses (PH.7), whose two sides are divided by the same \(\pi_i\). These are polynomial condition-number bounds. The rational conversion between \(A_i\) and \((\pi_i,m_i,\Sigma_i)\) has polynomial bit complexity, so either usual input format can be used.

## 2. Elementary facts about the value function

We temporarily allow a class measure to have zero mass, provided its whole moment matrix is zero. This extension is used only for an intermediate mathematical witness. All actual oracle queries have positive priors and positive definite matrices.

**Lemma PH2 (range and concavity).** On realizable tuples with total class mass one,

\[
 0\le\Phi(A)\le1-\max_i(A_i)_{00}\le1.
 \tag{PH.9}
\]

The function \(\Phi\) is concave in the weighted moment matrices.

*Proof.* The risk is nonnegative, and the constant classifier predicting a largest-prior class gives the upper bound. For concavity, take any two admissible tuples of weighted measures \(\mu_i,\nu_i\), and use their sum as a common dominating measure. The pointwise maximum of a vector is convex; hence the Bayes error of \((1-t)\mu_i+t\nu_i\) is at least the same convex combination of their Bayes errors. Its moment tuple is \((1-t)A+tB\). Choose the two original tuples within an arbitrary positive error of their respective suprema, then let that error decrease to zero. No least-favorable distribution or attainment is needed. ∎

**Lemma PH3 (continuity away from the PSD boundary).** If \(A_i,A'_i\succeq\lambda I_p\) and both tuples have total class mass one, then

\[
 |\Phi(A')-\Phi(A)|
 \le\frac2\lambda\left(\sum_i\|A_i'-A_i\|_F^2\right)^{1/2}.
 \tag{PH.10}
\]

*Proof.* Put \(D=\|A'-A\|_F\), where the norm is the joint Frobenius norm, and suppose \(D>0\). Set \(U=(A'-A)/D\) and \(s=\lambda/2\). The tuple \(B=A-sU\) has total class mass one and every block is at least \((\lambda/2)I_p\), because \(\|U_i\|_{\rm op}\le1\). Thus it is realizable. Since

\[
 A=\frac{D}{D+s}B+\frac{s}{D+s}A',
\]

concavity and (PH.9) give

\[
 \Phi(A')-\Phi(A)
 \le\frac Ds\bigl(\Phi(A)-\Phi(B)\bigr)\le\frac Ds.
\]

Interchange \(A,A'\) for the reverse inequality. ∎

This establishes the closedness of the epigraph used below without invoking dual attainment. Its Lipschitz constant is not needed to implement the membership oracle.

For quadratics \(q_i(x)=v(x)^{\mathsf T}Q_i v(x)\), define

\[
 J_q(A)=\sum_i\langle Q_i,A_i\rangle.
 \tag{PH.11}
\]

**Lemma PH4 (global certificate upper bound).** If

\[
 q_i(x)\ge0,\qquad \sum_i(1-q_i(x))_+\le1
 \quad\text{for all }x\in\mathbb R^{p-1},
 \tag{PH.12}
\]

then \(\Phi(A)\le J_q(A)\) for every realizable tuple \(A\).

*Proof.* Put \(h_i=(1-q_i)_+\) and

\[
 a_i(x)=h_i(x)+\frac{1-\sum_jh_j(x)}K.
\]

These are probabilities of a Borel randomized classifier. They satisfy \(a_i\ge1-q_i\), so its error on any admissible weighted measures is at most \(\sum_i\int q_i\,d\mu_i=J_q(A)\). Bayes error is at most the error of this classifier. Take the supremum over the measures. ∎

## 3. An explicit Max-Cut certificate with a quantitative violation

Let \(G=(V,E)\) be a simple graph with \(n\ge2\) vertices, \(m\ge1\) edges, and integer decision threshold \(1\le B\le m\). Write \(C(G)\) for its largest cut. Set

\[
 p=n+1,\quad K=2n+m,\quad M=4m,\quad T=nM+B-\tfrac12.
 \tag{PH.13}
\]

Use the following \(K\) quadratics from the earlier certificate reduction:

\[
\begin{aligned}
 q_{j,s}(x)&=1-\frac MT+\frac MT(x_j-s)^2,
 &&j\in V,\ s\in\{-1,1\},\\
 q_e(x)&=1-\frac1T+\frac1T(x_u+x_v)^2,
 &&e=\{u,v\}\in E.
\end{aligned}
 \tag{PH.14}
\]

Their homogenized matrices are

\[
\begin{aligned}
 Q_{j,s}&=(1-M/T)e_0e_0^{\mathsf T}
 +(M/T)(e_j-se_0)(e_j-se_0)^{\mathsf T},\\
 Q_e&=(1-1/T)e_0e_0^{\mathsf T}
 +(1/T)(e_u+e_v)(e_u+e_v)^{\mathsf T}.
\end{aligned}
 \tag{PH.15}
\]

Because \(T>M\ge4\), these matrices are PSD, and their operator norms are less than \(2\); we use the looser uniform bound \(3\). All coefficients are rational with polynomial bit length. The quadratics themselves are globally strictly positive.

Define

\[
\begin{aligned}
 f_j(t)&=(1-(t-1)^2)_++(1-(t+1)^2)_+,\\
 g_e(x)&=(1-(x_u+x_v)^2)_+,\\
 F(x)&=M\sum_j f_j(x_j)+\sum_e g_e(x).
\end{aligned}
 \tag{PH.16}
\]

The two positive supports in \(f_j\) are disjoint, so \(0\le f_j\le1\), and \(0\le g_e\le1\). Moreover,

\[
 \sum_i(1-q_i(x))_+=F(x)/T,
 \qquad \max_{x\in\mathbb R^n}F(x)=nM+C(G).
 \tag{PH.17}
\]

For completeness, binary \(x\in\{-1,1\}^n\) gives the lower bound in the second equality. If \(F(x)\ge nM\), then \(M\sum_j(1-f_j(x_j))\le m\), so every \(f_j(x_j)\ge3/4\). Hence \(x_j\) is within \(1/2\) of a unique sign. An edge with both endpoint signs the same has \(g_e=0\); other edges have \(g_e\le1\). Thus \(F(x)\le nM+C(G)\). If \(F(x)< nM\), that inequality is immediate.

It follows that

\[
 \max_x\sum_i(1-q_i(x))_+-1
 =\frac{C(G)-B+1/2}{T}.
 \tag{PH.18}
\]

When \(C(G)\le B-1\), the tuple \(q\) satisfies (PH.12). When \(C(G)\ge B\), there is a binary point \(x^*\) with hinge sum at least \(1+1/(2T)\). Also,

\[
 T\le(4n+1)m\le5pK,
 \qquad \frac1{2TK}\ge \frac1{10pK^2}=g.
 \tag{PH.19}
\]

The simple unweighted Max-Cut decision problem is NP-complete [GJS76]. The harmless restrictions \(n\ge2,m\ge1,1\le B\le m\) only exclude immediately decidable inputs.

## 4. Moving a violating certificate into well-conditioned moment data

Assume \(C(G)\ge B\). At the binary point \(x^*\) in (PH.18), let

\[
 S=\{i:q_i(x^*)<1\},\quad s=|S|,\quad v=v(x^*),\qquad
 A_i^0=\begin{cases}vv^{\mathsf T}/s,&i\in S,\\0,&i\notin S.\end{cases}
 \tag{PH.20}
\]

Here \(S\ne\varnothing\), \(s\le K\), and \(\|v\|^2=p\). Thus total mass is one and total trace is \(p\). The only possible positive-class measures are identical point masses at \(x^*\), each of mass \(1/s\). Consequently,

\[
 \Phi(A^0)=1-1/s,
 \qquad
 \Phi(A^0)-J_q(A^0)
 =\frac{F(x^*)/T-1}{s}\ge g.
 \tag{PH.21}
\]

The zero-prior matrices in (PH.20) are true zero measures. They are not passed to a risk oracle.

Let

\[
 B_i^0=I_p/K,\qquad \delta=\frac g{16p},\qquad
 A_i^\delta=(1-\delta)A_i^0+\delta B_i^0.
 \tag{PH.22}
\]

Then \(\delta/K=\lambda_{p,K}\), \(0<\delta\le1/16\), and \(A^\delta\in\mathcal A_{p,K}\), with total trace exactly \(p\). Since \(Q_i\succeq0\) and \(\|Q_i\|_{\rm op}\le3\),

\[
 0\le J_q(B^0)\le3p.
\]

Concavity, nonnegativity of \(\Phi(B^0)\), and linearity of \(J_q\) imply

\[
\begin{aligned}
 \Phi(A^\delta)-J_q(A^\delta)
 &\ge(1-\delta)\bigl(\Phi(A^0)-J_q(A^0)\bigr)
       +\delta\bigl(\Phi(B^0)-J_q(B^0)\bigr)\\
 &\ge(1-\delta)g-3p\delta\\
 &=g(1-\delta-3/16)\ge3g/4.
\end{aligned}
 \tag{PH.23}
\]

The reduction does not need to find \(x^*\), \(S\), or \(A^\delta\). They are witnesses used to prove the yes-case geometry of an optimization problem. Computing such witnesses would itself solve the source problem and is not a hidden step of the reduction.

Define the convex continuous function

\[
 f_q(A)=J_q(A)-\Phi(A),\qquad A\in\mathcal A_{p,K}.
 \tag{PH.24}
\]

Equations (PH.12), (PH.18), and (PH.23) establish the following dichotomy:

\[
\begin{array}{ll}
 C(G)\le B-1:& f_q(A)\ge0\quad\text{for every }A\in\mathcal A_{p,K},\\[2mm]
 C(G)\ge B:& f_q(A^\delta)\le-3g/4
       \quad\text{for some }A^\delta\in\mathcal A_{p,K}.
\end{array}
 \tag{PH.25}
\]

This is the missing connection from global certificate violation to optimization of the original risk value.

## 5. Rational coordinates and a full-dimensional epigraph

There are \(Kp(p+1)/2\) symmetric matrix entries before imposing the mass equation. Use every upper-triangular entry of \(A-B^0\) except entry \((K,0,0)\) as a coordinate. The omitted entry is minus the sum of the other \((i,0,0)\) entries. This defines a rational affine map

\[
 A(u)=B^0+L(u),\qquad
 u\in\mathbb R^{N-1}.
 \tag{PH.26}
\]

It parametrizes exactly the mass-one affine hyperplane. For the ordinary coordinate norm and joint Frobenius matrix norm,

\[
 \|u\|_2\le\|L(u)\|_F\le K\|u\|_2.
 \tag{PH.27}
\]

Indeed, every free coordinate occurs in a matrix entry. Off-diagonal entries are counted twice in the squared Frobenius norm. The omitted diagonal entry has square at most \((K-1)\) times the sum of the other mass-coordinate squares. These facts give the sharper upper bound \(\sqrt K\|u\|_2\) for \(K\ge2\), so (PH.27) follows. There are no irrational basis vectors or hidden conditioning factors.

Let \(\mathcal C=\{u:A(u)\in\mathcal A_{p,K}\}\). The ball of radius \(r=1/(4K^2p)\) centered at \(0\) lies inside \(\mathcal C\). In fact, if \(\|u\|\le r\), then

\[
 \|L_i(u)\|_{\rm op}\le Kr=\frac1{4Kp},
 \qquad
 \left|\sum_i\operatorname{tr}L_i(u)\right|
 \le\sqrt{Kp}\,\|L(u)\|_F\le K^2pr=1/4.
 \tag{PH.28}
\]

Thus every matrix is at least \(3I_p/(4K)\), exceeding \(\lambda_{p,K}I_p\), and total trace is at most \(p+1/4\).

For all \(A\in\mathcal A_{p,K}\), the range and matrix norm bounds give

\[
 -1\le f_q(A)\le J_q(A)\le3(p+1).
 \tag{PH.29}
\]

Define the truncated epigraph in \(\mathbb R^N\):

\[
 \mathcal E_q=\{(u,t): u\in\mathcal C,
              \ f_q(A(u))\le t\le H\}.
 \tag{PH.30}
\]

It is compact and convex, by Lemmas PH2–PH3 and compactness of \(\mathcal A_{p,K}\). A known interior-ball center is

\[
 z_0=(0,t_0),\qquad t_0=H-1=3(p+1)+1.
 \tag{PH.31}
\]

The radius-\(r\) ball about \(z_0\) lies in \(\mathcal E_q\): its horizontal coordinates remain in \(\mathcal C\), while its vertical coordinate lies between \(3(p+1)\) and \(H\), by \(r\le1\). This uses (PH.29), not a local regularity assumption at an optimum.

There is also a polynomial outer radius. If \(u\in\mathcal C\), then

\[
 \|u\|\le\|A(u)-B^0\|_F
 \le(p+1)+\sqrt{p/K}\le2p+1.
\]

Moreover \(-1\le t\le H\). It follows that

\[
 \mathbb B(z_0,r)\subseteq\mathcal E_q
 \subseteq\mathbb B(0,R),\qquad R=6(p+2).
 \tag{PH.32}
\]

All coordinates of \(z_0\), the radii, and the affine map are rational and polynomially encoded. The ratio \(R/r\) is polynomial in \(p,K\).

## 6. A deterministic weak-optimization promise with a thick yes witness

For a closed convex body \(\mathcal E\), write

\[
 \mathcal E^{+a}=\{z:\operatorname{dist}(z,\mathcal E)\le a\},
 \qquad
 \mathcal E^{-a}=\{z:\mathbb B(z,a)\subseteq\mathcal E\}.
\]

We use Liu's weak-optimization convention [Liu07, Section 2.3]. Given a rational unit vector \(c\), threshold \(\gamma\), and \(\varepsilon>0\), the two promised cases are

\[
\begin{array}{ll}
 \mathrm{YES}:&\exists z\in\mathcal E^{-\varepsilon}
                  \text{ with }c\cdot z\ge\gamma+\varepsilon,\\
 \mathrm{NO}:&\forall z\in\mathcal E^{+\varepsilon},
                  \quad c\cdot z\le\gamma-\varepsilon.
\end{array}
 \tag{PH.33}
\]

Use \(c=-e_t\), a rational unit vector, and \(\gamma=g/4\). Take \(\theta,\varepsilon\) from (PH.4).

If \(C(G)\le B-1\), every point of \(\mathcal E_q\) has \(t\ge0\). Every point of \(\mathcal E_q^{+\varepsilon}\) consequently has \(c\cdot z\le\varepsilon\). Because \(\varepsilon\le g/8\), this is at most \(\gamma-\varepsilon\), proving the NO promise.

If \(C(G)\ge B\), let

\[
 z^*=(u^*,f_q(A^\delta))\in\mathcal E_q,
 \qquad z^\theta=(1-\theta)z^*+\theta z_0.
 \tag{PH.34}
\]

Convexity and the known ball in (PH.32) give

\[
 \mathbb B(z^\theta,\theta r)\subseteq\mathcal E_q.
 \tag{PH.35}
\]

Indeed, any point in this ball is \((1-\theta)z^*+\theta w\) for some \(w\in\mathbb B(z_0,r)\). By (PH.23), (PH.29), and \(t_0+1=H\), its center's height satisfies

\[
 t^\theta
 \le -3g/4+\theta(t_0+1)
 \le-3g/4+g/16=-11g/16.
 \tag{PH.36}
\]

Since \(\varepsilon=\theta r/2\le g/16\), the center belongs to \(\mathcal E_q^{-\varepsilon}\) and has

\[
 c\cdot z^\theta\ge11g/16\ge\gamma+\varepsilon.
\]

This proves the YES promise. In particular, we do not confuse a negative value attained on the boundary with a thick weak-optimization witness.

## 7. Simulating weak membership with risk queries inside the promise domain

For tolerance \(\beta>0\), weak membership must accept all points of \(\mathcal E_q^{-\beta}\) and reject all points outside \(\mathcal E_q^{+\beta}\); its behavior in the intervening boundary region is unrestricted.

Suppose an oracle returns \(\widehat\Phi(A)\) with error at most \(\eta=\beta/4\) on rational \(A\in\mathcal A_{p,K}\). The following is a valid membership procedure at tolerance \(\beta\), for an arbitrary rational query \(z=(u,t)\):

1. Form \(A(u)\) exactly. If \(A(u)\notin\mathcal A_{p,K}\), or \(t>H\), return NO without a risk query.
2. Otherwise query \(\widehat\Phi(A(u))\), and put \(\widehat f=J_q(A(u))-\widehat\Phi(A(u))\).
3. Return YES exactly when \(t\ge\widehat f+\eta\); otherwise return NO.

All tests in the first step have deterministic polynomial bit complexity. The mass equation holds by construction; rational PSD tests, linear trace comparisons, and the cap comparison are exact. For example, rational symmetric elimination with pivoting determines the inertia in polynomial bit complexity; no floating-point PSD threshold is used.

If the procedure returns YES, then \(t\ge\widehat f+\eta\ge f_q(A(u))\), so the query really belongs to \(\mathcal E_q\). Thus it certainly rejects every point outside \(\mathcal E_q^{+\beta}\). If \(z\in\mathcal E_q^{-\beta}\), then \(z-\beta e_t\in\mathcal E_q\), implying \(t\ge f_q(A(u))+\beta\). Since

\[
 \widehat f+\eta\le f_q(A(u))+2\eta
 =f_q(A(u))+\beta/2\le t,
\]

the procedure accepts. This establishes the required membership promise.

Crucially, the first step means that the risk oracle is never asked to evaluate a matrix outside (PH.3). The weak-membership algorithm may probe outside the epigraph or outside the moment body, but those probes do not become invalid risk queries. Neither a function extension outside the moment body nor a projection that might destroy rationality is used.

The same procedure at a fixed smaller tolerance \(\beta_*\) is a valid weak-membership oracle for every tolerance \(\beta\ge\beta_*\), because the acceptance and rejection promises become weaker as the tolerance increases.

## 8. The precision-preserving oracle theorem and completion of the reduction

**External algorithmic theorem used.** Liu [Liu07, Section 2.3, Proposition 2.8; Section 2.3.2 for roundoff] gives a deterministic oracle reduction from (PH.33) to weak membership for a convex body in dimension \(N\) satisfying (PH.32). For \(0<\varepsilon<1\), it requires a membership tolerance no smaller than

\[
 \frac{r^3\varepsilon^3}{442368N^5R^5},
 \tag{PH.37}
\]

and runs in time polynomial in \(N,R,1/\varepsilon,\log(1/r)\), with polynomial bit precision. The source states the theorem for each body supplied through its oracle, so the epigraph may depend on the input graph. Lee–Watrous [LW19, Theorem 8] independently state its strong polynomial-time Turing form with unary inverse tolerance. The deterministic precision-preserving theorem, rather than only a logarithmic-bit oracle equivalence, is essential here.

By \(2^{20}>442368\), our \(\beta_*\) in (PH.4) is smaller than the guaranteed lower bound (PH.37). An oracle valid at tolerance \(\beta_*\) therefore answers every membership query needed by that reduction. Section 7 constructs such an oracle using only value accuracy \(\eta_{p,K}=\beta_*/4\).

Every parameter \(N,R,1/r,1/g,1/\theta,1/\varepsilon,1/\beta_*,1/\eta_{p,K}\) is polynomially bounded in the source graph size. The graph, its quadratic matrices, the epigraph description parameters, and all queries have polynomial encoding length. Liu's roundoff analysis ensures a rational finite-bit implementation; our exact rational affine conversion and exact domain check preserve the risk promise at those rational queries.

Combining Sections 3–7 with that deterministic reduction decides whether \(C(G)\ge B\). Thus a polynomial-time algorithm satisfying (PH.5) would solve simple Max-Cut in deterministic polynomial time, proving Theorem PH1. ∎

### 8.1 An optional single-monomial accuracy bound

Formula (PH.4) is explicit enough to define the promise problem. If a simpler but much smaller accuracy is desired, then

\[
 \eta'_{p,K}=\frac1{2^{80}(p+2)^{27}(K+1)^{23}}
 \le\eta_{p,K}.
 \tag{PH.38}
\]

Indeed, \(\varepsilon=1/[3840p^2(p+2)K^4]\), and substitution in (PH.4), using \(N\le Kp^2\), bounds the denominator of \(\eta_{p,K}\) by

\[
 2^{57}3^85^3\,p^{19}(p+2)^8K^{23}
 <2^{77}(p+2)^{27}(K+1)^{23}.
\]

Hence Theorem PH1 remains true with the uniform accuracy (PH.38). The degree and numerical constants are not claimed optimal. This explicit expression records that the reduction does not need exponentially precise risk values.

## 9. Contribution boundary

The proof establishes hardness of the original optimized statistical quantity on realizable, strictly positive definite, polynomially conditioned second-moment inputs. It goes beyond the earlier statement that one natural global certificate oracle is hard. The transfer is quantitative: a violated quadratic certificate creates an inverse-polynomial negative minimum in (PH.25), and the minimum can be detected from equally inverse-polynomial risk values.

The following mechanisms are established background and are not novelty claims: hardness of clipped quadratic optimization, convexity and epigraph transformations, mixing for robust values, general weak optimization/membership equivalences, and Liu's precision-preserving oracle reduction. Multivariate moment-bound hardness is already part of the broader moment-optimization literature; any originality assessment must compare the exact Bayes/minimax objective, well-conditioned second-moment domain, and approximation promise with that literature.

No claim is made here about fixed \(K\), fixed feature dimension, uniform priors, a constant additive-error threshold, a one-query many-one reduction, or a specific implemented optimizer. This is a deterministic theoretical Turing reduction using classical convex-optimization machinery. The theorem's statement with \(\mathrm P\ne\mathrm{NP}\) concerns deterministic approximation algorithms; a bounded-error randomized value algorithm would instead imply the corresponding randomized containment for NP after amplification across the polynomially many calls.

## 10. Primary sources and verified reading scope

- **[GJS76]** M. R. Garey, D. S. Johnson, L. Stockmeyer. *Some simplified NP-complete graph problems*. Theoretical Computer Science 1(3), 237–267 (1976). DOI: [10.1016/0304-3975(76)90059-1](https://doi.org/10.1016/0304-3975(76)90059-1). The publisher's abstract explicitly identifies unweighted Simple Max-Cut NP-completeness. The reduction above needs that established source problem only.
- **[Liu07]** Yi-Kai Liu. *The Complexity of the Consistency and N-representability Problems for Quantum States*. PhD thesis, University of California, San Diego (2007), revised version dated December 17, 2007. [Primary PDF](https://arxiv.org/pdf/0712.3041), [record](https://arxiv.org/abs/0712.3041). The definitions in Section 2.3, Proposition 2.8 with its displayed tolerance, and the roundoff discussion in Section 2.3.2 were read directly. Its deterministic algorithm is the one used here.
- **[LW19]** Colin Do-Yan Lee, John Watrous. *Detecting mixed-unitary quantum channels is NP-hard*. [Author-hosted manuscript, February 8, 2019](https://cs.uwaterloo.ca/~watrous/Papers/MixedUnitaryHard.pdf). Definitions 5 and 7 and Theorem 8 were read directly; they state the polynomially bounded-body and unary-precision Turing formulation. Their quantum result is not used as a hardness source for classification.
- **[Gha10]** Sevag Gharibian. *Strong NP-Hardness of the Quantum Separability Problem*. [Primary author preprint](https://arxiv.org/pdf/0810.4507). The introduction explains why an earlier shallow-cut route can lose inverse-polynomial precision and why Liu's stronger reduction repairs that issue. It motivated the precision check here; the proof above cites Liu's original theorem for the positive claim.

Part G records the moment-optimization and truncated-quadratic predecessors. Their distinct input models and hypotheses delimit the comparisons made here.

---

# Part G — All-order univariate computation

# Global classification certificates for arbitrary univariate moments

## 1. Precise contribution and inherited results

The proposed principal result is a bit-complexity theorem, including singular moment data:

> **Theorem G1 (polynomial-time univariate moment minimax classification).**
> Let there be \(K\geq1\) classes on the entire real line, with positive rational priors summing to one, and a realizable rational sequence of weighted moments through a common order \(m\geq0\) for each class. Given an integer \(t\geq1\), one can deterministically compute, in time polynomial in \(K,m\), the total binary encoding length of the moment input, and \(t\):
>
> 1. a rational number \(U\) with \(\Phi\leq U\leq\Phi+2^{-t}\), where \(\Phi\) is the supremum of Bayes error over all distributions with the specified moments;
> 2. rational polynomials \(q_1,\ldots,q_K\) of degree at most \(2\lfloor m/2\rfloor\), with a global certificate condition \(\sum_i(1-q_i(x))_+\leq1\) for every real \(x\), and objective \(U=\sum_iL_i(q_i)\);
> 3. the explicit randomized classifier in (G.3), whose worst-case error lies in \([\Phi,U]\).
>
> The coefficients and the classifier description have polynomial binary length. The result includes all mixtures of positive definite and singular Hankel moment matrices. The distributions need not have bounded support, a maximizing distribution need not exist, and an optimal globally polynomial dual certificate need not exist.

Here and below “polynomial time” is the Turing bit model, not a claim of strong polynomiality or a practical running-time guarantee. The input is promised realizable; the theorem does not substitute positive semidefiniteness alone for realizability of a singular truncated sequence.

Two other precise conclusions will be established:

> **Theorem G2 (exact rational global separation).** Given rational univariate polynomials \(q_i\) of degree at most \(2r\), global feasibility \(\sum_i(1-q_i)_+\leq1\) can be decided in time polynomial in \(K,r\) and their encoding length. If infeasible, the procedure returns a rational \(x\), of polynomial encoding length, and a rational linear inequality in the polynomial coefficients that is satisfied by every globally feasible tuple and is strictly violated by the input tuple.

> **Theorem G3 (restricted variable-dimension separation hardness).** When the feature dimension varies, deciding the same global feasibility condition is coNP-hard even when every input \(q_i\) is a globally strictly positive convex quadratic with rank-one Hessian. A Max-Cut reduction gives an explicit inverse-polynomial gap on both sides of the feasibility threshold. This is a hardness statement for global dual feasibility/separation; it does not assert hardness of the moment-primal optimal value.

The inherited manuscript supplies the exact univariate subset moment optimization formula, including the rigid support faces, and the deletion of a highest odd moment from the supremal value. These are dependencies, not new contributions of this note. Similarly, the pointwise subset/positive-part identity, univariate SOS, real-root isolation, ellipsoid optimization, and the general low-dimensional partition principle are established tools. Section 10 records the relevant predecessors and the narrower proposed increment.

## 2. Definitions and the certificate-to-classifier map

Put \(r=\lfloor m/2\rfloor\). For class \(i\), let \(\mu_i=\pi_iP_i\) be its weighted measure and

\[
y_{i,k}=\int x^k\,d\mu_i(x),\qquad 0\leq k\leq m,
\quad y_{i,0}=\pi_i>0,\quad\sum_i\pi_i=1.
\]

Write

\[
H_i=(y_{i,a+b})_{a,b=0}^{r},\qquad
v_r(x)=(1,x,\ldots,x^r)^\top,
\qquad L_i(q)=\sum_{k=0}^{2r}q_k y_{i,k}.
\]

Let \(\mathcal P\) be the nonempty family of class-conditional distributions realizing all the given moments. Define

\[
\Phi=\sup_{(P_i)\in\mathcal P}R_{\rm Bayes}(P_1,\ldots,P_K),
\qquad
\mathcal R(h)=\sup_{(P_i)\in\mathcal P}
\sum_i\int(1-h_i(x))\,d\mu_i(x).
\]

A randomized classifier is any Borel map \(h:\mathbb R\to\Delta_K\). Bayes optimality pointwise gives the general lower bound \(\mathcal R(h)\geq\Phi\) for every such classifier.

For a tuple of degree-\(2r\) polynomials define

\[
\mathcal D=\left\{(q_i):
\sum_{i=1}^{K}(1-q_i(x))_+\leq1\quad\forall x\in\mathbb R\right\}.
\tag{G.1}
\]

The elementary identity

\[
\max_{S\subseteq[K]}\sum_{i\in S}(1-q_i(x))
=\sum_i(1-q_i(x))_+
\]

shows that (G.1) is equivalent to

\[
\sum_{i\in S}q_i(x)\geq |S|-1
\quad\text{for every nonempty }S\subseteq[K]\text{ and every }x.
\tag{G.2}
\]

In particular every \(q_i\) is nonnegative on the real line. The empty subset adds only the tautology \(0\leq1\). This reduction of subsets at one fixed point is not claimed as novel.

For any \(q\in\mathcal D\), put \(a_i(x)=(1-q_i(x))_+\), and define

\[
h_i(x)=a_i(x)\ (i\ne1),\qquad
h_1(x)=a_1(x)+1-\sum_{i=1}^{K}a_i(x).
\tag{G.3}
\]

The entries are continuous, nonnegative and sum to one; also \(1-h_i(x)\leq q_i(x)\) for every \(i,x\). Consequently

\[
\Phi\leq\mathcal R(h)\leq J(q):=\sum_iL_i(q_i).
\tag{G.4}
\]

The algorithm will output only rational polynomial coefficients and this fixed formula. In particular, evaluating the output classifier does not require deciding whether a new point equals an algebraic support atom.

## 3. An attained support-aware dual, also for singular inputs

Call a class flexible if \(H_i\succ0\), and rigid otherwise. Write their index sets as \(F\) and \(R\). Realizability implies \(H_i\succeq0\). The rigid-support result in the inherited manuscript gives, for every rigid class, a unique measure

\[
\mu_i=\sum_{a\in E_i}w_i(a)\delta_a,
\qquad w_i(a)>0,\qquad
s_i:=|E_i|=\operatorname{rank}H_i\leq r.
\tag{G.5}
\]

If \(r=0\), there are no rigid classes. In particular \(s_i\geq1\) whenever a rigid class occurs.

For nonempty \(S\subseteq[K]\) meeting \(R\), put

\[
E_S=\bigcap_{i\in S\cap R}E_i.
\]

The exact finite optimization from the inherited manuscript can be written in the following reduced form. For each nonempty \(S\subseteq F\), use a vector \(z_S\in\mathbb R^{2r+1}\) with \(H_r(z_S)\succeq0\). For every \(S\) meeting \(R\) and every \(a\in E_S\), use a scalar \(b_{S,a}\geq0\). Empty intersections contribute no variables. For flexible classes impose

\[
\sum_{\substack{S\subseteq F\\i\in S}}z_S
+\sum_{\substack{S\cap R\ne\varnothing\\i\in S}}
\sum_{a\in E_S}b_{S,a}(1,a,\ldots,a^{2r})=y_i^{\rm even},
\tag{G.6}
\]

where \(y_i^{\rm even}=(y_{i,0},\ldots,y_{i,2r})\); the superscript denotes truncation at an even order, not deletion of the odd coordinates below it. For rigid classes impose the equivalent atomwise constraints

\[
\sum_{\substack{S\ni i\\a\in E_S}}b_{S,a}=w_i(a),
\qquad a\in E_i.
\tag{G.7}
\]

The objective is

\[
\sum_{\varnothing\ne S\subseteq F}(|S|-1)z_{S,0}
+\sum_{S\cap R\ne\varnothing}\sum_{a\in E_S}(|S|-1)b_{S,a}.
\tag{G.8}
\]

Its optimal value is \(\Phi\). The replacement of the rigid moment equations by (G.7) is exact: a signed measure on the \(s_i\) distinct points of \(E_i\) whose moments of orders \(0,\ldots,s_i-1\) vanish is zero, by invertibility of the square Vandermonde matrix.

**Lemma G4 (strict feasibility and attained reduced dual).** The reduced program (G.6)–(G.8) is strictly feasible in its product cone, has finite optimum, and its dual attains that optimum.

*Proof.* Choose a sufficiently small positive definite Hankel vector for every nonsingleton \(S\subseteq F\), and a sufficiently small positive scalar for every existing nonsingleton finite-support variable. There are finitely many of them. Put the remainder of each flexible moment vector into its singleton block. Because \(H_i\succ0\), all sufficiently small such subtractions leave that singleton block positive definite. Put the remainder of each rigid atom weight into its singleton variable; all remain positive because the original weights are strictly positive. This gives strict feasibility in the product of the Hankel cones and nonnegative rays.

The feasible set is bounded: every block's even moments are nonnegative and bounded by one of the corresponding prescribed even moments; its other moments are bounded using the \(2\times2\) principal minors of its Hankel matrix. Every finite-support variable is bounded by the mass constraint of any class containing it. The set is closed, hence compact. The finite-dimensional conic Slater theorem therefore gives an attained dual with the same optimal value. The Hankel cone is full-dimensional in moment coordinates, since positive definite Hankel matrices exist. Its dual consists exactly of globally nonnegative univariate polynomials of degree at most \(2r\): the adjoint PSD image is the univariate SOS cone, which equals that closed nonnegativity cone. Thus no dual-cone closure qualification is hidden here. ∎

The dual variables are flexible polynomials \(q_i\) of degree at most \(2r\), and rigid numbers \(\alpha_{i,a}\) for \(a\in E_i\). For any \(x\), define the eligible indices

\[
I(x)=F\cup\{i\in R:x\in E_i\},
\qquad
p_i(x)=\begin{cases}q_i(x),&i\in F,\\
\alpha_{i,x},&i\in R,\ x\in E_i.
\end{cases}
\]

All dual constraints together are precisely

\[
\sum_{i\in I(x)}(1-p_i(x))_+\leq1
\qquad(x\in\mathbb R).
\tag{G.9}
\]

For all-flexible subsets, this follows from nonnegative polynomial constraints on the whole line. Every other subset is required only on its exact rigid support intersection; therefore at a fixed \(x\) these are exactly the subsets of \(I(x)\). The objective of an optimal reduced dual is

\[
\sum_{i\in F}L_i(q_i)
+\sum_{i\in R}\sum_{a\in E_i}w_i(a)\alpha_{i,a}=\Phi.
\tag{G.10}
\]

The singleton constraints force \(q_i\geq0\) globally and \(\alpha_{i,a}\geq0\). Since \(\Phi\leq1\), each of the nonnegative summands in (G.10) is at most one.

For completeness, (G.9) itself gives an exact minimax Borel classifier: use deficits \((1-p_i(x))_+\) on eligible labels, zero on ineligible labels, and assign leftover mass to the smallest eligible label; if \(I(x)\) is empty, assign all mass to label one. Every actual class measure is supported on points where that class is eligible. Thus its risk is at most (G.10); together with the Bayes lower bound it is exactly \(\Phi\). This exact support-aware existence statement holds even if the supremum over distributions is unattained. The next section replaces this existence object by globally polynomial, quantitatively controlled approximate certificates.

## 4. Quantitative completion across all singular faces

**Theorem G5 (polynomially bounded global completion).** For every rational \(0<\eta<1\) there is a globally feasible polynomial tuple \(\widetilde q\in\mathcal D\) of degree at most \(2r\) with

\[
J(\widetilde q)=\Phi+\eta.
\tag{G.11}
\]

There is a positive rational bound \(R_\eta\), computable in polynomial time from the moment input and \(\eta\), whose binary length is polynomial in the moment input length, \(K,r\), and \(\log(1/\eta)\), such that every coefficient of this tuple has absolute value at most \(R_\eta\). The tuple used to prove existence can have real algebraic or other real coefficients; the computable rational bound does not require computing those coefficients or an optimal reduced dual.

### 4.1 Flexible coefficient bounds

For each flexible \(i\), set

\[
\delta_i=\frac1{\operatorname{tr}(H_i^{-1})}>0,
\qquad \delta=\min_{i\in F}\delta_i,
\tag{G.12}
\]

with \(\delta=1\) if \(F\) is empty. Since \(\delta_i\leq\lambda_{\min}(H_i)\), univariate SOS and (G.10) imply that an optimal flexible polynomial admits

\[
q_i=v_r^\top Q_i v_r,\qquad Q_i\succeq0,
\qquad
1\geq L_i(q_i)=\operatorname{tr}(H_iQ_i)\geq\delta\operatorname{tr}Q_i.
\]

For every anti-diagonal, PSD implies

\[
\sum_{a+b=k}|(Q_i)_{ab}|
\leq\frac12\sum_{a+b=k}\big((Q_i)_{aa}+(Q_i)_{bb}\big)
\leq\operatorname{tr}Q_i.
\]

Consequently every coefficient of every flexible optimal \(q_i\) is bounded in absolute value by \(\delta^{-1}\). All the bounds in (G.12) are rational and can be calculated by exact linear algebra, without numerical eigenvalue estimates.

### 4.2 Rational root and atom-weight bounds

For rigid \(i\), the leading Hankel matrix

\[
G_i=H_{s_i-1}(y_i)
\]

is positive definite, by its Vandermonde factorization on the \(s_i\) distinct atoms. The monic support polynomial

\[
k_i(x)=\prod_{a\in E_i}(x-a)=x^{s_i}+\sum_{j=0}^{s_i-1}c_{i,j}x^j
\tag{G.13}
\]

has rational coefficients. They are obtained from

\[
G_i(c_{i,0},\ldots,c_{i,s_i-1})^\top
=-(y_{i,s_i},\ldots,y_{i,2s_i-1})^\top.
\tag{G.14}
\]

Indeed the polynomial constructed by this system is orthogonal to every polynomial of degree at most \(s_i-1\) on the \(s_i\) atoms; the invertible Vandermonde matrix and positive weights force it to vanish at every atom. Its degree and leading coefficient then identify it with (G.13).

Let \(Q\) be the monic squarefree part of \(\prod_{i\in R}k_i\), of degree \(N\leq Kr\). Suppose for the moment that \(R\ne\varnothing\). Compute the rational Cauchy bound

\[
A=1+\max\{|Q_j|:j< N\}\geq1,
\]

so all distinct rigid atoms lie in \([-A,A]\). For \(N=1\), set \(\sigma=1\). For \(N\geq2\), let \(\Delta=\operatorname{disc}(Q)>0\) and put

\[
\sigma=\frac{\min(1,\Delta)}{(2A)^{N(N-1)}}.
\tag{G.15}
\]

Then any two distinct roots of \(Q\) are at least \(\sigma\) apart. To see this, write
\(\Delta=\prod_{a< b}(a-b)^2\). Every difference is at most \(2A\), so a particular difference \(d\) satisfies
\(d^2\geq\Delta/(2A)^{N(N-1)-2}\). Formula (G.15), separately for \(\Delta\leq1\) and \(\Delta\geq1\), is smaller than the resulting positive square root. This deliberately conservative bound avoids any irrational calculation.

There is also a rational bound on inverse atom weights. The square Vandermonde factorization of \(G_i\) gives the exact Christoffel identity

\[
\frac1{w_i(a)}=v_{s_i-1}(a)^\top G_i^{-1}v_{s_i-1}(a).
\tag{G.16}
\]

Hence

\[
B=\max\left(1,\max_{i\in R}
s_i^2\max_{u,v}|(G_i^{-1})_{uv}|A^{2s_i-2}\right)
\tag{G.17}
\]

bounds every inverse atom weight. Since \(w_i(a)\alpha_{i,a}\leq1\), it also bounds every optimal reduced dual value \(\alpha_{i,a}\).

### 4.3 Nonnegative interpolation and a zero-moment barrier

For each rigid \(i\), take its ordinary Lagrange basis

\[
\ell_{i,a}(x)=\prod_{\substack{b\in E_i\\b\ne a}}\frac{x-b}{a-b},
\qquad
P_i(x)=\sum_{a\in E_i}\alpha_{i,a}\ell_{i,a}(x)^2.
\tag{G.18}
\]

Thus \(P_i\geq0\), \(P_i(a)=\alpha_{i,a}\), and \(\deg P_i\leq2s_i-2\). Put

\[
L=\left(\frac{1+A}{\sigma}\right)^r,
\qquad
C=\max\left(1,\delta^{-1},(r+1)^2BL^2\right).
\tag{G.19}
\]

Every Lagrange coefficient is at most \(L\) in absolute value, and every coefficient of \(P_i\) is at most \((r+1)^2BL^2\). Thus \(C\) bounds the coefficients of all flexible \(q_i\) and rigid \(P_i\). On \([-A-1,A+1]\), their derivative magnitudes are bounded by the rational number

\[
D=\max\left(1,C(2r+1)^2(A+1)^{2r}\right).
\tag{G.20}
\]

For an accuracy parameter \(\eta=2^{-k}\), with integer \(k\geq1\), choose \(\widehat\eta=\eta\). For any other rational \(\eta\), choose \(\widehat\eta=2^{-k}\) with \(\eta/2<2^{-k}\leq\eta\); this particular dyadic number has encoding length \(O(1+\log(1/\eta))\). Computing it also requires reading the supplied rational representation of \(\eta\), and that input-reading cost is included. Choose

\[
\tau=\min\left(\frac12,\frac\sigma3,\frac{\widehat\eta}{2D}\right),
\tag{G.21}
\]

and define

\[
\widetilde q_i(x)=
\begin{cases}
q_i(x)+\eta,&i\in F,\\
P_i(x)+\eta+\tau^{-2s_i}k_i(x)^2,&i\in R.
\end{cases}
\tag{G.22}
\]

We prove its global feasibility, including the gaps between support atoms and both unbounded tails.

If \(x\) is at distance at least \(\tau\) from every point of \(E_i\), then \(|k_i(x)|\geq\tau^{s_i}\) and therefore \(\widetilde q_i(x)\geq1\); class \(i\) contributes no positive part. If \(x\) is outside all \(\tau\)-neighborhoods of global rigid atoms, only flexible classes can contribute, and their original reduced dual constraints already give (G.1).

Otherwise \(x\) is within \(\tau\) of a unique global rigid atom \(a\). A rigid class not containing \(a\) is at distance at least \(\sigma-\tau\geq2\tau\) from all its own atoms, so contributes no positive part. For flexible classes and rigid classes containing \(a\), the mean value theorem and (G.20)–(G.21) imply

\[
\widetilde q_i(x)\geq p_i(a)+\eta-D\tau
\geq p_i(a)+\eta/2.
\]

Applying (G.9) at \(a\) proves (G.1) at \(x\). This also covers the support atoms themselves. There is no compact-support assumption in the argument.

For rigid \(i\), \(k_i\) vanishes on its actual support, so

\[
L_i(k_i^2)=0,\qquad
L_i(P_i)=\sum_{a\in E_i}w_i(a)\alpha_{i,a}.
\]

Adding the constants \(\eta\) costs exactly \(\eta\sum_i\pi_i=\eta\); thus (G.11) follows. A valid rational coefficient bound is

\[
R_\eta=C+1+(r+1)(1+A)^{2r}\tau^{-2r}.
\tag{G.23}
\]

Indeed the coefficient \(\ell_1\)-norm of the monic \(k_i\) is at most \((1+A)^{s_i}\), so even the extra factor \(r+1\) in (G.23) is conservative. If there are no rigid classes, use simply \(\widetilde q_i=q_i+\eta\) and \(R_\eta=\delta^{-1}+1\); no discriminant calculation is needed.

### 4.4 Encoding-length audit

All ranks, inverses and systems above use rational matrices of order at most \(r+1\). Exact fraction-free linear algebra bounds their output bit lengths polynomially in dimension and input length. The support polynomials are therefore rational of polynomial bit length. Multiplication, squarefree gcd, and the Sylvester determinant computing the discriminant have polynomial degree and polynomial bit complexity. Their output lengths are polynomial; these statements concern rational polynomial arithmetic, not a factorization into individual algebraic roots.

The exponents used in (G.15)–(G.23) are at most polynomial in \(K,r\). Raising a rational number of polynomial bit length to an integer of polynomial magnitude produces a rational number of polynomial bit length and can be done in polynomial time. The only accuracy-dependent factor comes through \(\tau^{-1}\), and \(\log(1/\tau)\) is polynomial in the input length and \(\log(1/\eta)\). Thus (G.23) has the asserted bound. In particular, ill-conditioned but rational singular faces do not create an unaccounted real-number oracle. This completes Theorem G5. ∎

**Consequence.** Even when the global polynomial dual does not attain its infimum,

\[
\inf_{q\in\mathcal D}J(q)=\Phi.
\tag{G.24}
\]

Weak duality is (G.4), and (G.11) gives the reverse limit. The nonattainment possibility is why the coefficient bound is permitted to depend on \(\eta\).

## 5. Exact separation on the entire real line

We prove Theorem G2. Let the rational input tuple have maximum degree \(d=2r\). Cases with constant polynomials or identically zero factors are included below.

1. Form the nonzero rational polynomial
   \[
   P(x)=\prod_{i:q_i-1\not\equiv0}(q_i(x)-1),
   \]
   using \(P=1\) if there are no factors. Its degree is at most \(Kd\).
2. Isolate all distinct real roots of \(P\). The complement has at most \(Kd+1\) open intervals, including both exterior intervals when roots exist. Obtain one rational sample of polynomial bit length in each interval.
3. On each such threshold interval, the set \(S=\{i:q_i(x)<1\}\) is constant. For each distinct set obtained, form
   \[
   H_S(x)=\sum_{i\in S}q_i(x)-(|S|-1).
   \]
   The empty set gives the constant one. Omit identically zero \(H_S\) factors.
4. Form
   \[
   Q_{\rm sep}(x)=P(x)\prod_{S:H_S\not\equiv0}H_S(x).
   \tag{G.25}
   \]
   Isolate all its distinct real roots and take one rational sample in each complementary open interval.
5. Evaluate \(\sum_i(1-q_i(x))_+\) exactly at these samples. If a sample violates the bound one, return it and its active set. If none does, declare global feasibility.

**Correctness.** On every final open interval, all threshold signs are constant, hence its active set is among those obtained in step 3. Its active sum constraint is either identically zero or is a factor of (G.25), so its sign is constant on that final interval. A violating sample therefore detects every violating open interval. Conversely, the positive-part sum is continuous. Any strict violation at a root of (G.25) would persist on an adjacent open interval, and any violation in either unbounded tail is also covered by a sample there. Thus absence of violating samples proves the condition on the whole line. An isolated equality point causes no false infeasibility.

If a rational sample \(x_0\) violates, its nonempty active set \(S\) supplies the rational linear inequality

\[
\sum_{i\in S}\sum_{k=0}^{2r}c_{i,k}x_0^k\geq|S|-1
\tag{G.26}
\]

in generic coefficient variables \(c_{i,k}\). Every feasible tuple satisfies it by (G.2), while the queried tuple strictly violates it. This is an exact separating halfspace, with no algebraic coefficient cut and no floating-point sign choice.

**Bit complexity.** There are at most \(Kd+1\) distinct active sets. Thus (G.25) has degree at most

\[
Kd+(Kd+1)d=O(Kd^2+d).
\]

The coefficient lengths of \(P\), the sums \(H_S\), and their product are polynomial in \(K,d\) and the input coefficient lengths: multiply at most polynomially many rational polynomials of polynomial degree. Exact real-root isolation and rational samples between successive roots, and outside all roots, have polynomial bit complexity for rational univariate polynomials. One may clear denominators and use any standard bit-polynomial integer-polynomial root-isolation algorithm, together with a polynomial root-separation bound and rational interval refinement. The dyadic sample length is polynomial because the logarithm of the reciprocal root separation and the root-magnitude bound are polynomial in the degree and coefficient height. Repeated roots are removed by squarefree reduction first. Constants have no real roots and give the single interval \(\mathbb R\).

Evaluations and the powers \(x_0^k\) in (G.26) then have polynomial bit length. This proves Theorem G2. ∎

This proof uses two root partitions to make a particularly simple rational oracle. It does not require finding derivative roots or deciding signs of algebraic critical values. Its polynomial degree bound is an upper bound for a proof of complexity; it is not asserted to be the best implementation.

## 6. A robust coefficient body and end-to-end optimization

We now prove Theorem G1. Let \(\varepsilon=2^{-t}\), \(\eta=\varepsilon/4\), and compute the bound \(R_\eta\) of Theorem G5. Put

\[
p=K(2r+1),\quad B_{\rm box}=4+R_\eta,\quad
C_B=\mathcal D\cap[-B_{\rm box},B_{\rm box}]^p.
\tag{G.27}
\]

This is a compact convex set, and Theorem G5 gives

\[
\Phi\leq v_B:=\min_{q\in C_B}J(q)\leq\Phi+\eta.
\tag{G.28}
\]

All-one polynomials belong to \(C_B\), with objective one, so \(0\leq v_B\leq1\). Theorem G2, together with the box constraints, gives a strong rational separation oracle for \(C_B\).

### 6.1 A genuine interior ball

The constant tuple alone is not a robust coefficient-space center, since a tiny negative leading coefficient can violate nonnegativity at infinity. Instead put

\[
D_r(x)=\sum_{j=0}^{r}x^{2j},\qquad q_i^0(x)=2D_r(x)\quad\text{for every }i.
\tag{G.29}
\]

For every real \(x\),

\[
\sum_{k=0}^{2r}|x|^k\leq2D_r(x),
\tag{G.30}
\]

because each odd power is at most half the sum of its adjacent even powers. If the entire coefficient vector is perturbed in Euclidean norm by at most \(1/2\), every coefficient changes by at most \(1/2\), so each polynomial remains at least

\[
2D_r(x)-\frac12\sum_{k=0}^{2r}|x|^k\geq D_r(x)\geq1.
\]

Thus the Euclidean ball of radius \(1/2\) around \(q^0\) lies in \(\mathcal D\), and also in the box since \(B_{\rm box}>4\). A rational outer radius is

\[
R_{\rm out}=pB_{\rm box}+1.
\]

Both radii have known polynomial encoding length.

### 6.2 Thick sublevel sets and exact feasible output

Let

\[
W=\sum_{i=1}^{K}\sum_{k=0}^{2r}|y_{i,k}|\geq1.
\]

Then \(\|J\|_2\leq W\) as a coefficient-space linear functional, and
\(J(q^0)=2\sum_{i,j}y_{i,2j}\leq2W\). Fix \(0<\gamma<1\), an optimizer \(q^*\) of \(C_B\), and

\[
\theta=\frac\gamma{4W},\qquad
q^\theta=(1-\theta)q^*+\theta q^0,
\qquad\rho=\frac\theta2=\frac\gamma{8W}.
\]

Convexity places the radius-\(\rho\) ball about \(q^\theta\) in \(C_B\). Its center has cost at most \(v_B+\gamma/2\), and every point in that ball has cost at most

\[
v_B+\gamma/2+W\rho=v_B+5\gamma/8.
\tag{G.31}
\]

Therefore any sublevel set
\(C_B\cap\{J\leq u\}\) with \(u\geq v_B+\gamma\) contains a ball of radius \(\rho\).

Use the standard rational ellipsoid feasibility routine with outer radius \(R_{\rm out}\), exact rational separation, and prescribed inscribed-ball radius \(\rho\). In polynomially many bit operations it either returns a rational point accepted by every exact constraint oracle, or correctly certifies that the searched body contains no Euclidean ball of radius \(\rho\). This familiar bounded-body form follows from ellipsoid volume decrease; the rational implementation maintains an enclosing rounded ellipsoid. It does not need the body to be a rational polytope. Most importantly, in the success case feasibility is exact, since success is declared only after the exact oracle accepts the returned rational center. We use neither approximate membership nor an uncorrected weak-feasible output.

For an explicit accuracy procedure, set \(\gamma=\varepsilon/16\). Maintain lower and upper bounds \(L\leq v_B\leq U\), together with an actual feasible rational tuple of cost \(U\). Initially use \(L=0,U=1\) and the all-one tuple. Test the sublevel at \(u=(L+U)/2\) using the ellipsoid routine above.

- On success, replace the stored tuple and set \(U\) to its actual objective, which is at most \(u\).
- On failure, (G.31) implies \(u< v_B+\gamma\); replace \(L\) by \(\max(L,u-\gamma)\).

While \(U-L>4\gamma\), each iteration decreases the interval length by a fixed factor (at most \(3/4\)): success halves it, and failure gives length at most half its old value plus \(\gamma\). Thus after \(O(\log(1/\varepsilon))\) tests it has length at most \(4\gamma\). The stored exact-feasible rational tuple satisfies

\[
\Phi\leq U\leq v_B+4\gamma
\leq\Phi+\eta+4\gamma
=\Phi+\varepsilon/2\leq\Phi+\varepsilon.
\tag{G.32}
\]

In particular \([\max(0,U-\varepsilon),U]\) is a certified interval for \(\Phi\); one can also retain the slightly sharper lower bound \(\max(0,L-\eta)\).

The radius ratio has polynomial logarithm because \(R_{\rm out}\), \(W\), and \(1/\gamma\) have polynomial bit lengths. The standard rational ellipsoid implementation uses rational queries with polynomial encoding lengths; Theorem G2 answers those queries and supplies rational cuts in polynomial bit time. The number of bisection stages is polynomial as well. Hence all computation and output encoding are polynomial in the asserted parameters. Applying (G.3) and (G.4) proves the classifier part of Theorem G1. ∎

### 6.3 Scope of the constructive result

**Implementation status.** The accompanying reference code implements exact univariate separation and finite reduction checks. The ellipsoid optimization proved here has not been implemented or benchmarked as a complete rational solver.

The output is a globally valid continuous randomized classifier, piecewise polynomial with breakpoints among the real roots of \(q_i-1\). There are at most \(2rK\) such roots before removing repetitions. At rational \(x\), its probabilities can be evaluated by exact rational arithmetic in time polynomial in the model size and the encoding length of \(x\).

The proof does not enumerate the exponential subset SDP during the algorithm. It uses that SDP only to establish the exact target value and the existence of a bounded approximate dual certificate. The attained reduced dual in Section 3 is also an existence device; the polynomial-time algorithm never solves it explicitly or computes its possibly nonrational optimal multipliers.

This result does not supply a polynomial-size exact description of least-favorable distributions or their support locations. It does not claim exact rational optimal value computation. It gives additive approximation and an actual classifier satisfying the worst-risk guarantee on the original, unbounded moment family. The highest odd prescribed moments are honored by that family; their deletion from the value is precisely the inherited theorem, not a hidden change of uncertainty set.

## 7. Variable dimension: a restricted Max-Cut separation reduction

Let \(G=(V,E)\) be an undirected loopless graph, \(n=|V|\geq2\), \(m=|E|\geq1\), and let the Max-Cut decision threshold be \(B\in\{1,\ldots,m\}\). Write \(C(G)\) for its maximum cut size. Put

\[
M=4m,\qquad T=nM+B-\tfrac12.
\tag{G.33}
\]

For \(x\in\mathbb R^n\), define \(2n+m\) rational quadratics

\[
q_{j,s}(x)=1-\frac MT+\frac MT(x_j-s)^2,
\quad j\in V,\ s\in\{-1,1\},
\tag{G.34}
\]

and

\[
q_{e}(x)=1-\frac1T+\frac1T(x_u+x_v)^2,
\quad e=\{u,v\}\in E.
\tag{G.35}
\]

Because \(T>M\geq4\), all these quadratics are globally strictly positive and convex, with rank-one Hessians. Their coefficients have polynomial bit length.

Define

\[
f_j(x_j)=(1-(x_j-1)^2)_++(1-(x_j+1)^2)_+,
\]

\[
g_e(x)=(1-(x_u+x_v)^2)_+,
\qquad F(x)=M\sum_jf_j(x_j)+\sum_{e\in E}g_e(x).
\tag{G.36}
\]

The two positive supports in \(f_j\) are disjoint, so \(0\leq f_j\leq1\), and also \(0\leq g_e\leq1\). Moreover

\[
\sum_{j,s}(1-q_{j,s}(x))_++\sum_e(1-q_e(x))_+=\frac{F(x)}T.
\tag{G.37}
\]

**Lemma G6 (exact continuous encoding of Max-Cut).**

\[
\max_{x\in\mathbb R^n}F(x)=nM+C(G).
\tag{G.38}
\]

*Proof.* Binary points \(x_j\in\{-1,1\}\) give \(f_j=1\), while \(g_e=1\) exactly on cut edges and zero on uncut edges. Thus the right side is attained.

For the reverse bound, if \(F(x)< nM\), the desired inequality is immediate. Otherwise

\[
M\sum_j(1-f_j(x_j))\leq\sum_eg_e(x)\leq m,
\]

so every \(f_j(x_j)\geq1-m/M=3/4\). Consequently each \(x_j\) lies within distance \(1/2\) of a unique sign \(s_j\in\{-1,1\}\). If two endpoints have the same sign, their sum has absolute value at least one; hence \(g_e=0\). Opposite-sign edges have \(g_e\leq1\). Therefore

\[
F(x)\leq nM+\operatorname{cut}_G(s)\leq nM+C(G).
\]

This proves (G.38) without a sampling argument or a restriction of the continuous domain. ∎

Equations (G.33), (G.37), and (G.38) give

\[
\max_x\sum_i(1-q_i(x))_+-1
=\frac{C(G)-B+1/2}{T}.
\tag{G.39}
\]

Thus global feasibility is equivalent to \(C(G)\leq B-1\), while a strict violation exists exactly when \(C(G)\geq B\). The two cases have a gap of at least \(1/(2T)\) below and above one. Since \(T=O(nm+m)\), this is an inverse-polynomial promise gap. Deciding which side holds solves Max-Cut; global feasibility is therefore coNP-hard and global violation detection NP-hard, under this restricted family. This proves Theorem G3. ∎

General hardness of sums of truncated convex/quadratic functions predates this construction. The contribution asserted here is the exact reduction into the classifier certificate interface, with all quadratics strictly positive, convex, rank one, and the displayed explicit gap. No inference from this separation hardness to the hardness of optimizing the original moment-primal value is made.

## 8. Why the singular completion is needed

The existence of a polynomial-time oracle alone does not establish Theorem G1. Three additional issues require the preceding proofs.

First, the domain is the full line. Replacing it with a finite sample changes feasibility; exterior intervals and neighborhood continuity at algebraic roots are part of the exact proof in Section 5.

Second, an optimal global polynomial tuple can fail to exist at a singular moment input. Section 3 obtains an attained dual after resolving the correct support faces, and Section 4 turns it into a globally feasible approximate tuple by a penalty of exactly zero prescribed moment cost. This is why a bounding box of polynomial encoding length is available uniformly over arbitrary realizable singular data.

Third, an interior coefficient ball cannot be inferred from positive constants. Formula (G.29) controls every coefficient perturbation on the noncompact domain. Together with the cost bound it provides thick near-optimal sublevels and an exact-feasible rational ellipsoid output. An appeal only to weak optimization or numerical SDP feasibility would not supply the actual classifier guarantee in Theorem G1.

## 9. Boundary of a possible fixed-dimension extension

For any fixed feature dimension, real-algebraic sign-cell methods suggest an extension of the global separation step: partition by the threshold hypersurfaces \(q_i=1\), form the active polynomial sums on realized full-dimensional cells, and test their signs. In fixed dimension, the number of cells and real-algebraic decision complexity are polynomial in the number and degree of input polynomials, with an exponent depending on the dimension. Strict violation is open, so rational witnesses are possible with an appropriate bit bound.

For arbitrary higher moment orders in several variables, no analogue of the full all-singular Theorem G1 is asserted. In that general setting, PSD moment matrices do not characterize the true moment cone, nonnegative polynomials need not be SOS, and singular faces need not have the finite rigid supports used in Section 4. The second-moment case is treated separately in Part M, which uses covariance range faces. The certificate-separation obstruction in Section 7 is transferred to the original second-moment risk value only by the additional argument in Part PH.

## 10. Source attribution and scope

The following are primary sources or author-hosted originals. They support the cited background methods and identify direct predecessor scope; the new proofs above are self-contained except for the inherited exact moment formula, standard univariate nonnegative-polynomial/SOS theory, polynomial real-root isolation, finite-dimensional conic Slater duality, and the rational ellipsoid theorem.

1. **Bertsimas, D.; Popescu, I.** “Optimal inequalities in probability theory: A convex optimization approach.” *SIAM Journal on Optimization* **15**(3), 780–804 (2005). DOI: [10.1137/S1052623401399903](https://doi.org/10.1137/S1052623401399903). [Author-hosted paper](https://web.mit.edu/dbertsim/www/papers/MomentProblems/Optimal-inequalities-in-probability-theory-A-convex-optimization-approach-SIAM15.pdf). Their Theorem 2.2 uses an interior-moment hypothesis for strong duality; Section 3 treats arbitrary-order univariate probability bounds by finite SDP; Section 4.2 explicitly observes deletion of the highest odd moment; Propositions 4.5–4.6 give multivariate moment-bound hardness. Arbitrary-order univariate moment bounds and highest-odd-order deletion therefore cannot be novelty claims here. The proposed increment is a multiclass, entire-line certificate oracle plus polynomial-bit optimization and actual classifier output, including every realizable singular mixture through the quantitative completion in Section 4.

2. **Mazuelas, S.; Romero, M.; Grünwald, P.** “Minimax Risk Classifiers with 0–1 Loss.” *Journal of Machine Learning Research* **24**(208), 1–48 (2023). [Primary paper](https://www.jmlr.org/papers/volume24/22-0339/22-0339.pdf). Its feature-map setup assumes bounded Borel features, and it develops the general minimax classification framework and finite-instance approximations. The present raw-moment features are unbounded on \(\mathbb R\); the distinction must not be obscured by merely restating a general MRC dual identity.

3. **Bondugula, K.; Mazuelas, S.; Pérez, A.** “Efficient Large-Scale Learning of Minimax Risk Classifiers.” Author preprint [arXiv:2511.17626](https://arxiv.org/html/2511.17626v1). Section III-A1 uses label sorting to screen subset constraints at a fixed sampled instance. This is a direct predecessor to any claim of removing \(2^K\) constraints pointwise. That pointwise removal is explicitly not counted here as a contribution. The noncompact exact uniform oracle and the all-singular bit complexity are the target distinctions. No formal publication venue is asserted for this cited preprint.

4. **Bondugula et al.** “Efficient Learning of Minimax Risk Classifiers in High Dimensions.” *Proceedings of UAI*, PMLR **216** (2023). [Primary paper](https://proceedings.mlr.press/v216/bondugula23a/bondugula23a.pdf). Constraint generation and feature selection for MRCs are existing algorithmic approaches; they are not the new theorem here.

5. **Sagraloff, M.; Mehlhorn, K.** “Computing real roots of real polynomials.” *Journal of Symbolic Computation* (2016). DOI: [10.1016/j.jsc.2015.03.004](https://doi.org/10.1016/j.jsc.2015.03.004). [Author preprint](https://arxiv.org/pdf/1308.4088). This is a primary source for bit-complexity of real-root isolation/refinement. Only the polynomial bound for rational inputs is required in Section 5, not its sharper asymptotic estimates.

6. **Grötschel, M.; Lovász, L.; Schrijver, A.** “The ellipsoid method and its consequences in combinatorial optimization.” *Combinatorica* **1**, 169–197 (1981). DOI: [10.1007/BF02579273](https://doi.org/10.1007/BF02579273). [Author-hosted original](https://www.zib.de/userpage/groetschel/pubnew/paper/groetschellovaszschrijver1981a.pdf). Also *Geometric Algorithms and Combinatorial Optimization*, Springer (1988), DOI [10.1007/978-3-642-97881-4](https://doi.org/10.1007/978-3-642-97881-4). The separation/optimization machinery is classical. Section 6 supplies the particular rational bounds, robust interior point and thick near-optimal sublevels needed to apply it here.

7. **Alexeev, B.; Ward, R.** “On the complexity of Mumford–Shah-type regularization, viewed as a relaxed sparsity constraint.” *IEEE Transactions on Image Processing* (2010), DOI [10.1109/TIP.2010.2048969](https://doi.org/10.1109/TIP.2010.2048969). [Author preprint](https://arxiv.org/pdf/1001.2952). Section 3, Theorem 2, establishes additive-gap hardness for a truncated-square regularization problem with a least-squares term. Thus truncated-square hardness itself is prior work.

8. **Barratt, S.; Angeris, G.; Boyd, S.** “Minimizing a Sum of Clipped Convex Functions.” *Optimization Letters* (2020), DOI [10.1007/s11590-020-01565-4](https://doi.org/10.1007/s11590-020-01565-4). [Author-hosted paper](https://web.stanford.edu/~boyd/papers/pdf/min_sum_clipped_convex.pdf). Its introduction gives a Subset-Sum reduction using clipped squared terms with additional structure, and discusses low-dimensional partition algorithms. General clipped-convex hardness and the one-dimensional partition principle must be attributed to this literature.

9. **Liu, Tzu-Ying; Jiang, Hui.** “Minimizing Sum of Truncated Convex Functions and Its Applications.” *Journal of Computational and Graphical Statistics* **28**(1), 1–10 (2019). DOI [10.1080/10618600.2017.1390471](https://doi.org/10.1080/10618600.2017.1390471). [Author preprint record](https://arxiv.org/abs/1608.00236). Sections 3.1–3.4, Propositions 3.1–3.2 and the associated supplementary proofs were inspected through the primary arXiv text. The one-dimensional partition principle and a 3-SAT reduction using convex functions defined by intersections of literal halfspaces are explicit predecessors. Some displayed equations were lost in text extraction, so this is not a claim to have checked every proof in the paper. Theorem G3 restricts the certificate family further to globally positive rank-one convex quadratics; that precise distinction, not generic clipped-function hardness, is the scope being compared.



---

# Part OD — Odd moments and singular information

# Odd moment information: exact support criteria and singular boundaries

All probability measures below are countably additive Borel measures; every specified moment is absolutely integrable. No positive-semidefinite moment matrix is identified with the true multivariate moment cone.

## 1. Attribution and the precise contribution being investigated

The convex-cone representation ingredients are classical. In particular, finite-dimensional strict positivity and finite atomic representation are covered by Blekherman--Fialkow [BF20]. The contamination argument belongs to the Bahadur--Savage [BS56] tradition. Bertsimas--Popescu [BP05, Section 4.2] explicitly explain why a highest odd moment layer does not improve probability bounds under the applicable interior/duality conditions. Accordingly, neither arbitrary odd extensions at an interior moment vector nor the generic bounded-experiment consequence is claimed here as a new impossibility principle.

The substantive statements to compare against the literature are the complete dimension/degree boundary for **all realizable polynomial moment inputs**, the largest possible multiclass separation on a singular boundary, and the exact finite-sample minimax estimation obstruction for the resulting worst-moment Bayes value. The latter holds even when all actual sampling distributions have a common compact support, mean zero and covariance one half of the identity. The distributions allowed inside the *definition of the worst-moment value* continue to range over the entire Euclidean space. This distinction is essential.

## 2. An exact finite-feature extension criterion

Let \(X\) be a standard Borel space. Let
\[
 f=(f_0,f_1,\ldots,f_{p-1}),\qquad f_0\equiv1,
 \qquad g=(g_1,\ldots,g_q)
\]
be finite-valued Borel functions, jointly linearly independent as functions on \(X\). Redundant functions can first be removed, so that the \(g_j\) form a basis of the added feature space modulo the old one. Define the finite-atomic cones
\[
 C=\operatorname{cone}\{f(x):x\in X\}\subset\mathbb R^p,
 \qquad
 D=\operatorname{cone}\{(f(x),g(x)):x\in X\}
       \subset\mathbb R^{p+q}.
\]
Both cones are full dimensional, but need not be closed. Fix \(a\in\operatorname{int}C\) with \(a_0=1\). Write \(\mathcal M(a)\) for the probability measures with old moments \(a\), and \(\mathcal M(a,b)\) for those also having added moments \(b\). Absolute integrability of each relevant feature is part of these definitions.

### Theorem OD1: unrestricted extension and operational invisibility

The following conditions are equivalent.

1. Whenever \(u\cdot f(x)+v\cdot g(x)\ge0\) for every \(x\in X\), one has \(v=0\).
2. For every \(b\in\mathbb R^q\), \((a,b)\in D\); hence all these moments have a finite atomic realization.
3. For every realizable \(b\), \(\mathcal M(a,b)\) is dense in \(\mathcal M(a)\) for total variation.
4. For every realizable \(b\) and every bounded Borel function \(h\),
\[
 \sup_{P\in\mathcal M(a,b)}E_Ph
 =\sup_{P\in\mathcal M(a)}E_Ph.
\]

Condition 1 is independent of the particular interior vector \(a\). Thus if it holds at one interior input, the equivalences hold at all interior inputs. The infimum version of condition 4 follows by replacing \(h\) with \(-h\).

**Proof of 1 implies 2.** The dual cone of \(D\) is, by condition 1,
\[
 D^*=C^*\times\{0\}.
\]
The finite-dimensional bipolar theorem gives
\[
 \overline D=\overline C\times\mathbb R^q.
\]
For a full-dimensional convex cone, its interior equals the interior of its closure and is contained in the original cone. Consequently
\[
 (a,b)\in\operatorname{int}\overline D
 =\operatorname{int}D\subset D
\]
for every \(b\). Conic Caratheodory reduces a representing combination to at most \(p+q\) atoms. The first coordinate shows that the measure has total mass one. This use of the interior is precisely what prevents a closure point with no representing measure from being passed off as a true distribution.

**Proof of 2 implies 1.** If the inequality in condition 1 holds, integration against realizations of \((a,b)\) yields
\(u\cdot a+v\cdot b\ge0\) for every \(b\in\mathbb R^q\). This is impossible unless \(v=0\).

**Proof of 1 implies 3, including old distributions with infinite added moments.** Let \(P\in\mathcal M(a)\), let \(b\) be any prescribed vector, and let \(\delta>0\). Select \(0<\lambda<\min(1,\delta/2)\). Put
\[
 A_R=\{x:\max_j|f_j(x)|\le R,\ 
                   \max_k|g_k(x)|\le R\}.
\]
These measurable sets increase to \(X\). Absolute integrability of \(f\) gives
\[
 a_R:=a-(1-\lambda)\int_{A_R}f\,dP\longrightarrow\lambda a.
\]
For sufficiently large \(R\), \(a_R\in\operatorname{int}C\). Condition 1 and the preceding argument, which applies equally to positive masses other than one, give a finite positive atomic measure \(\eta_R\) with moments
\[
 \int f\,d\eta_R=a_R,
 \qquad
 \int g\,d\eta_R=b-(1-\lambda)\int_{A_R}g\,dP.
\]
Then
\[
 Q_R=(1-\lambda)P|_{A_R}+\eta_R
\]
belongs to \(\mathcal M(a,b)\). Its added moments are absolutely integrable: the first part has bounded features, and the second has finite support. The common submeasure \((1-\lambda)P|_{A_R}\) has mass
\((1-\lambda)P(A_R)\). With
\(d_{\rm TV}(P,Q)=\sup_B|P(B)-Q(B)|\),
\[
 d_{\rm TV}(P,Q_R)
 \le 1-(1-\lambda)P(A_R)
 =\lambda+(1-\lambda)P(A_R^c)<\delta
\]
when \(R\) is also sufficiently large. Only the compensating residual \(\eta_R\) is finite atomic. The entire approximation need not be atomic, and an atomic sequence cannot approximate a nonatomic probability in total variation.

**Proof of 3 implies 4.** Expectations of bounded Borel functions are continuous in total variation, and the new family is contained in the old one.

**Proof that failure of 1 contradicts 4.** Suppose
\[
 p(x)=u\cdot f(x)+v\cdot g(x)\ge0,
 \qquad v\ne0.
\]
The fiber \(D_a=\{b:(a,b)\in D\}\) has nonempty interior. To see this without assuming closedness, take \((a_*,b_*)\in\operatorname{int}D\). For small \(t>0\), \(a-ta_*\in C\); choose a finite atomic representation of this old vector, and let \(c\) be its added vector. Then
\((a,tb_*+c)\in t\operatorname{int}D+D\subset\operatorname{int}D\).
It follows that there are finite-atomic realizable \(b_-\) and \(b_+\) with
\(v\cdot b_-< v\cdot b_+\). Choose a finite atomic \(P_+\in\mathcal M(a,b_+)\), and choose a finite \(M>0\) at least as large as \(p\) on its support. For
\(h=\min(p,M)/M\),
\[
 E_{P_+}h={u\cdot a+v\cdot b_+\over M},
 \qquad
 \sup_{Q\in\mathcal M(a,b_-)}E_Qh
 \le{u\cdot a+v\cdot b_-\over M}.
\]
The strict gap contradicts 4. It also supplies the explicit separation
\[
 \inf_{Q\in\mathcal M(a,b_-)}d_{\rm TV}(P_+,Q)
 \ge {v\cdot(b_+-b_-)\over M}>0.
\]
This completes the equivalence. \(\square\)

The same theorem applies on a forced support \(X\subset\mathbb R^d\), using bases of the restricted function spaces. Relative interiors before quotienting become ordinary interiors after quotienting. It must not be applied in the original ambient space when the input lies on a proper moment-cone face.

### Corollary OD2: finite observations and fixed rules

Suppose the condition of Theorem OD1 holds for each of finitely many class distributions. Fix an observation procedure that takes at most \(T<\infty\) samples from these distributions, possibly selecting the next class as a measurable function of previous observations and parameter-free randomization. Its terminal loss is a **fixed, parameter-independent Borel function of the transcript and internal randomization**, taking values in \([0,L]\). Replacing each class distribution by one within total variation \(\delta\) changes the expected loss by at most \(LT\delta\).

Indeed, use the same randomization and a maximal coupling of each pair of class distributions whenever the histories have not yet separated. At each draw, the conditional probability of a first mismatch is at most \(\delta\). The transcript laws are within \(T\delta\), and the loss bound gives the assertion. For a prescribed sequence of distributions, one can instead use
\(d_{\rm TV}(\bigotimes P_j,\bigotimes Q_j)\le\sum_jd_{\rm TV}(P_j,Q_j)\).

Thus every fixed procedure with that fixed loss function has exactly the same worst expected bounded loss before and after the added moment constraints. Taking infima over procedures preserves the minimax value. If a minimizing procedure exists in the old problem, the same procedure is minimizing in the new one, and conversely, because the objective is identical for every procedure. No existence assertion is needed. This does not cover a loss whose value also changes through an unknown functional of the sampling distribution; the target-dependent estimation loss in Theorem OD7 is handled by its separate two-point proof. This corollary concerns robust risks, not identification of an unknown distribution from finite samples.

## 3. The complete universal dimension and degree boundary

For \(r\ge0\), let \(\mathcal M_{2r}(y)\) be the probability measures on \(\mathbb R^d\) with all moments of total degree at most \(2r\) equal to a realizable vector \(y\). An extension \(z\) fixes all moments of total degree exactly \(2r+1\). Only realizable full inputs \((y,z)\) are considered.

### Proposition OD3: interior odd layers

If \(y\) lies in the interior of the **true** degree-\(2r\) moment cone, then every vector \(z\) is realizable, and
\[
 \overline{\mathcal M_{2r+1}(y,z)}^{\,\rm TV}
 =\mathcal M_{2r}(y)
\]
where the closure is relative to the old moment family. In particular, every fixed finite-observation bounded robust risk is unchanged.

**Proof.** A polynomial nonnegative on all of \(\mathbb R^d\) cannot have a nonzero homogeneous part of odd highest degree. If \(H\) is such a part and \(H(v)\ne0\), its sign along \(tv\) is opposite for sufficiently large positive and negative \(t\). Therefore the nonnegative-combination criterion of Theorem OD1 holds for all monomials through degree \(2r\) and the degree-\(2r+1\) monomials. \(\square\)

This is the direct connection to the odd-moment observation of [BP05]. A positive-definite multivariate moment matrix alone is not the assumption in this proposition.

### Theorem OD4: all singular inputs in one dimension and through degree three

For **every** realizable full input, the relative total-variation density conclusion of Proposition OD3 holds in each of the following regimes:

1. \(d=1\), with arbitrary \(r\ge0\);
2. arbitrary \(d\ge1\), with \(r=0\) or \(r=1\).

**One dimension.** If the Hankel matrix \(H_r(y)\) is positive definite, the input is an interior point of the true univariate moment cone. This is the usual truncated Hamburger fact, and Proposition OD3 applies. If it is singular, choose a nonzero polynomial \(q\) of degree at most \(r\) represented by a kernel vector. Every representing measure is supported on the finite set of real zeros of \(q\), because \(\int q^2\,dP=0\). There are at most \(r\) distinct such points. The moments through degree \(r-1\), by the Vandermonde system, determine their weights uniquely. Therefore the old moment family consists of a single probability measure. Every realizable odd extension has that same measure, so the two families are equal. For \(r=0\), the mass vector is interior and Proposition OD3 applies directly.

**Arbitrary dimension, degree one.** Again only total mass is fixed in the old family, and it is interior.

**Arbitrary dimension, degree three.** Let the fixed mean and covariance be \(m\) and \(\Sigma\succeq0\). Every old-family measure is supported on the affine space
\[
 A=m+\operatorname{im}\Sigma.
\]
This follows by integrating the square of the orthogonal projection onto \(\ker\Sigma\). If \(\Sigma=0\), the measure is the point mass at \(m\). Otherwise choose affine coordinates on \(A\). The intrinsic covariance is positive definite, so the intrinsic degree-two moment vector is an interior point of the degree-two moment cone. A given feasible ambient third-moment vector determines a feasible intrinsic third-moment vector by applying the inverse affine coordinate map. Conversely, its intrinsic moments through degree three determine all ambient moments through degree three by polynomial expansion of the affine map. Proposition OD3 now applies in the intrinsic space. Pushforward by the affine coordinate bijection preserves total variation, proving the result. The feasibility requirement handles all linear compatibility relations among ambient third moments. \(\square\)

The next theorem shows that these are exactly the universal regimes: when \(d\ge2\) and \(r\ge2\), deletion of the highest odd layer can change even a one-observation classification problem by the largest possible amount.

## 4. Maximal information at the first singular odd boundary

Fix \(n=2r+1\ge5\), \(K\ge2\), and strictly positive priors \(\pi_1,\ldots,\pi_K\) summing to one. Set
\[
 G=1-\max_i\pi_i.
\]
Identify \(\mathbb R^2\) with \(\mathbb C\). Choose distinct unit complex numbers \(\zeta_1,\ldots,\zeta_K\). Let \(P_i^0\) be the uniform law on
\[
 E_i=\{z\in\mathbb C:z^n=\zeta_i\}.
\]
The \(E_i\) are disjoint regular \(n\)-gons on the unit circle.

### Theorem OD5: maximal multiclass separation

All the \(P_i^0\) have the same real moments through total degree \(n-1\), mean zero and covariance \(I_2/2\). Given only those lower moments, both the supremal Bayes error and the minimax classification error are \(G\). After specifying the degree-\(n\) moments of each \(P_i^0\), both values are zero. Each full moment family is in fact the singleton \(\{P_i^0\}\).

**Proof.** A real monomial of degree \(k< n\), restricted to the unit circle, is a Laurent polynomial in \(z\) with frequencies between \(-k\) and \(k\). Averaging a nonzero frequency \(j\) over \(E_i\) gives zero whenever \(0<|j|< n\). Only the constant Fourier term remains, independently of \(i\). In particular the first and second moments agree with the uniform circle law: mean zero and covariance \(I_2/2\).

The common lower moments include degree four. For any measure \(Q\) having them,
\[
 E_Q\bigl[(X_1^2+X_2^2-1)^2\bigr]=0,
\]
so \(Q\) is supported on the unit circle. The degree-\(n\) moments additionally give \(E_QZ^n=\zeta_i\). Since \(|Z^n|=1\) on the circle,
\[
 E_Q|Z^n-\zeta_i|^2
 =2-2\operatorname{Re}(\overline\zeta_iE_QZ^n)=0.
\]
The integrand is bounded on the already forced support, so no unspecified degree-\(2n\) moment is being assumed. It follows that \(Q\) is supported on \(E_i\). The lower complex moments \(E_QZ^j=0\), \(1\le j< n\), and the mass constraint form the discrete Fourier system on these \(n\) points. Its inverse forces each weight to be \(1/n\).

The full-data class supports are disjoint, and a measurable classifier that assigns every \(E_i\) to label \(i\) has zero error. With only lower moments, the same allowable distribution can be chosen for every class. Any classifier then has error at least \(G\), while always choosing a largest-prior class has error \(G\) for every tuple. The same common tuple has Bayes error \(G\). \(\square\)

Embedding in the first two coordinates gives the failure for every \(d\ge2\). Theorem OD4 and this construction show that **dimension two and highest odd degree five are simultaneously minimal**. The collapse is not attributable to singular covariance: the two-dimensional covariance is strictly positive definite and perfectly conditioned.

The contrast is a support phenomenon. On an affine support, a nonzero highest odd homogeneous term cannot remain nonnegative. On the forced circle, the new function \(\operatorname{Re}(\overline\zeta Z^n)\) is bounded, and \(1-\operatorname{Re}(\overline\zeta Z^n)\ge0\) is precisely the additional nonnegative constraint used above. Ambient parity alone does not survive restriction to a nonlinear support.

## 5. Maximum discontinuity with uniformly bounded sampling distributions

For any probability tuple \(\mathbf P=(P_1,\ldots,P_K)\) with finite moments through degree \(n\), define
\[
 V_n(\mathbf P)=
 \sup_{Q_i:\,m_{\le n}(Q_i)=m_{\le n}(P_i)}
       \mathcal B(Q_1,\ldots,Q_K),
 \tag{OD-V}
\]
where \(\mathcal B\) is Bayes misclassification error with the fixed priors, and the supremum ranges over all Borel probabilities on \(\mathbb R^d\) with the specified absolutely integrable moments. Always
\(0\le V_n\le G\). This is a value determined by the moment constraints; it is not the Bayes error of the actual sampling tuple.

For \(d=2\), let \(R\) be uniform on the disk of radius \(\sqrt2\), and put
\[
 P_i^\varepsilon=(1-\varepsilon)P_i^0+\varepsilon R,
 \qquad 0\le\varepsilon\le1.
\]
All these actual sampling laws are supported in that one fixed disk, with mean zero and covariance \(I_2/2\).

### Theorem OD6: discontinuity at a nondegenerate covariance

For every \(0<\varepsilon\le1\),
\[
 V_n(\mathbf P^\varepsilon)=G,
 \qquad
 V_n(\mathbf P^0)=0.
\]
The all-space moment-class minimax classification value has the same two values. All moment input coordinates converge as \(\varepsilon\downarrow0\), and means and covariances remain exactly fixed. For equal priors and \(0<\varepsilon<1\), the value \(G\) is a supremum that no admissible tuple attains.

**Proof.** The even degree-\(n-1\) moment vector of \(R\) is in the interior of the true moment cone. Indeed, if it were on the boundary of the closed cone, a nonzero polynomial of degree at most \(n-1\), nonnegative on all of \(\mathbb R^2\), would have zero integral under \(R\). A continuous nonnegative polynomial with zero integral on a disk vanishes throughout its open interior and therefore is the zero polynomial, a contradiction. Equality of the interiors of a convex cone and its closure gives the asserted interior of the true cone.

The lower moments of every \(P_i^\varepsilon\) are the same vector \(y_\varepsilon\). A positive mixture of an interior cone point with any cone point remains interior, so \(y_\varepsilon\) is interior for every \(\varepsilon>0\). Proposition OD3 implies that the full degree-\(n\) moment family of each class is TV-dense in the common lower-moment family. Each class can therefore be made arbitrarily close to one common distribution while retaining its exact, possibly different, degree-\(n\) moments. Bayes error is continuous in the tuple for total variation; more precisely,
\[
 |\mathcal B(\mathbf P)-\mathcal B(\mathbf Q)|
 \le\sum_i\pi_i d_{\rm TV}(P_i,Q_i).
\]
To verify this bound, apply the corresponding expectation bound to every randomized classifier and then take infima. Hence the worst Bayes error is \(G\). The fixed-rule form of Corollary OD2 yields the same minimax classification value. The value at zero is Theorem OD5.

For equal priors, Bayes error \(1-1/K\) is possible only when all class distributions coincide: equality in \(\int\max_i p_i\ge\int p_j=1\) forces every density to equal the maximum almost everywhere. But
\(E_{P_i^\varepsilon}Z^n=(1-\varepsilon)\zeta_i\) are distinct when \(0<\varepsilon<1\). Thus no full-data tuple attains that supremum. \(\square\)

For the displayed actual sampling tuple, the Bayes error is only
\[
 \mathcal B(\mathbf P^\varepsilon)=\varepsilon G.
\]
The point-supported class components are mutually singular, while the disk component is common and gives zero mass to the polygon points. Therefore the actual classification problem tends to perfect separation, even though its worst exact-moment value is \(G\) at every positive \(\varepsilon\).

### Extension with positive-definite covariance in every dimension

For \(d>2\), take the product of the planar polygon law with the uniform distribution on the \((d-2)\)-dimensional ball of radius \(\sqrt{d/2}\). Call the resulting law again \(P_i^0\). Its mean is zero and covariance is \(I_d/2\), and its support is contained in the ball of radius
\[
 A_d=\sqrt{(d+2)/2}.
\]
Let \(R_d\) be uniform on that full \(d\)-dimensional ball and set \(P_i^\varepsilon=(1-\varepsilon)P_i^0+\varepsilon R_d\). The lower total-degree moments agree across classes by the product construction. The degree-four planar identity and degree-\(n\) complex moment still force the first two coordinates onto the class-specific polygon at \(\varepsilon=0\); this is enough for zero error, even though the remaining-coordinate distribution need not be uniquely determined. The full-ball law has an interior moment vector and covariance \(I_d/2\). The proof of Theorem OD6 is unchanged. For \(d=2\), no extra factor is needed.

## 6. An exact statistical cost of estimating the moment-robust value

Let \(\mathcal P_d\) be the class of probability measures supported on the closed ball of radius \(A_d=\sqrt{(d+2)/2}\), with mean zero and covariance \(I_d/2\). The tuple parameter space is \(\mathcal P_d^K\). The **sampling distributions** are restricted to this class. In (OD-V), however, the measures over which the worst moment-compatible risk is taken are not restricted to that ball. Adding such a support restriction would define a different functional, to which this theorem makes no assertion.

An estimation procedure may take at most \(T<\infty\) independent class-conditional samples, choosing each sampled class adaptively from the observed history, and may use arbitrary parameter-free randomization. Its final output estimates \(V_n\).

### Theorem OD7: exact finite-budget minimax estimation risk

For every \(d\ge2\), odd \(n\ge5\), finite \(T\), and priors as above,
\[
 \inf_{\text{sampling policies},\widehat V}
 \sup_{\mathbf P\in\mathcal P_d^K}
 E_{\mathbf P}|\widehat V-V_n(\mathbf P)|
 ={G\over2}.
 \tag{OD-Abs}
\]
Likewise the squared-error minimax risk is exactly \(G^2/4\). More generally, for every \(s\ge1\), the minimax loss \(E|\widehat V-V_n|^s\) is exactly \((G/2)^s\).

**Proof.** The constant estimator \(\widehat V=G/2\) gives the stated upper bounds because \(0\le V_n\le G\) for all inputs.

For the lower bounds, use the two tuples \(\mathbf P^0\) and \(\mathbf P^\varepsilon\) of Section 5, both in \(\mathcal P_d^K\). The targets are respectively 0 and \(G\). Couple an adaptive procedure under the two tuples using the same internal randomness. Whenever it samples class \(i\), generate the same \(P_i^0\) observation in both experiments except on an independent contamination coin of probability \(\varepsilon\), when the perturbed experiment instead draws from \(R_d\). Until the first contamination, the entire observed history, next class choice and stopping decisions agree. Thus the full transcript laws \(\mathbb P_0\) and \(\mathbb P_\varepsilon\), including the final randomization, satisfy
\[
 d_{\rm TV}(\mathbb P_0,\mathbb P_\varepsilon)
 \le1-(1-\varepsilon)^T\le T\varepsilon.
\]
For every estimator, integration over the common part of these laws and
\(|v|+|v-G|\ge G\) give
\[
 E_0|\widehat V|+E_\varepsilon|\widehat V-G|
 \ge G\bigl(1-d_{\rm TV}(\mathbb P_0,\mathbb P_\varepsilon)\bigr).
\]
The larger of the two risks is at least \(G(1-T\varepsilon)/2\). Since the parameter space contains every positive \(\varepsilon\), take \(\varepsilon\downarrow0\) with \(T\) fixed. This proves (OD-Abs). For \(s\ge1\), use
\[
 |v|^s+|v-G|^s\ge2(G/2)^s
\]
in the same argument. \(\square\)

This is the failure of **uniform estimation of the all-space moment-robust value** on a bounded, nondegenerate sampling class. It does not say that the actual Bayes error of those distributions, their finite moments, or a support-aware robust value cannot be estimated.

### Corollary OD8: honest confidence sets cannot shrink at the boundary

Let a random confidence set \(C_T\subset\mathbb R\), based on such a finite observation budget, have coverage at least \(1-\alpha\) for \(V_n\) uniformly over \(\mathcal P_d^K\). At the tuple \(\mathbf P^0\),
\[
 \mathbb P_0\{0\in C_T\}\ge1-\alpha,
 \qquad
 \mathbb P_0\{G\in C_T\}\ge1-\alpha,
\]
and consequently
\[
 \mathbb P_0\{\operatorname{diam}C_T\ge G\}\ge1-2\alpha.
\]
For the second inequality, coverage at every \(\mathbf P^\varepsilon\) applies to the fixed event \(\{G\in C_T\}\); its probability differs from that at \(\mathbf P^0\) by at most \(T\varepsilon\). Let \(\varepsilon\downarrow0\). The first inequality is coverage at \(\mathbf P^0\), and the diameter statement follows by the union bound. This is another application of the classical total-variation impossibility mechanism to the specific functional (OD-V).

## 7. Optional geometric strengthening: an unbounded forced support

The circle is convenient but compactness of the forced support is not needed for maximal separation. Here is a separate exact construction on the unbounded parabola.

Fix the same odd \(n\ge5\). For \(t\in\mathbb R\), let \(J_t\) be the \(n\)-by-\(n\) real symmetric tridiagonal matrix with off-diagonals one, diagonal zero except for the final diagonal entry \(t\), and let \(\mu_t\) be its spectral probability measure at the first coordinate vector. The matrix has \(n\) distinct real eigenvalues and all spectral weights are positive: an eigenvector with first coordinate zero would vanish successively by the tridiagonal recurrence, and each eigenspace has dimension at most one.

The moments \(e_1^\mathsf TJ_t^ke_1\) do not depend on \(t\) for \(0\le k\le2n-2\). In the matrix-walk expansion a walk must travel from vertex 1 to vertex \(n\), use at least one diagonal step there, and return, requiring at least \(2n-1\) steps. In fact the \((2n-1)\)-st moment is \(t\), and the \(2n\)-th moment differs from its value at zero by \(t^2\).

Write \(p_0=1\), \(p_1=x\) and \(p_j=xp_{j-1}-p_{j-2}\). The characteristic polynomial of \(J_t\) is
\[
 p_n(x)-t p_{n-1}(x).
\]
For \(s\ne t\), a shared zero would force both \(p_n\) and \(p_{n-1}\) to vanish, then by backwards recurrence would force \(p_0=0\), a contradiction. The spectral supports for distinct parameters are therefore disjoint.

Push \(\mu_t\) forward by \(x\mapsto(x,x^2)\). All these two-dimensional laws have common moments through ambient degree \(n-1\), because \(X^aY^b=x^{a+2b}\) and \(a+b\le n-1\) implies \(a+2b\le2n-2\). They have common mean \((0,1)\) and covariance \(I_2\). The low moments force every compatible measure onto the parabola by
\[
 E(Y-X^2)^2=0,
\]
an identity of ambient degree four. On that parabola, monomials of ambient degree at most \(n\) span every univariate monomial through degree \(2n\): write \(x^k=X^{k\bmod2}Y^{\lfloor k/2\rfloor}\).

The degree-\(n\) ambient moments consequently give all parameter moments through \(2n\). The square of \(p_n-tp_{n-1}\) has expectation zero, so a compatible parameter law is supported on its \(n\) roots. The Vandermonde system fixes its weights, proving that each full moment family is the singleton pushforward of \(\mu_t\). Choosing \(K\) distinct parameters again changes both worst Bayes and minimax error from \(G\) to zero. Thus the failure is caused by nonlinear support geometry, not merely by a compact support.

## References and source scope

- [BF20] G. Blekherman and L. Fialkow, *The Core Variety and Representing Measures in the Truncated Moment Problem*, Journal of Operator Theory 84(1), 185--209 (2020), DOI [10.7900/jot.2019mar15.2239](https://doi.org/10.7900/jot.2019mar15.2239). [Author PDF](https://cs.newpaltz.edu/~fialkowl/files/corejot2020.pdf). The finite-dimensional representation and support-reduction background is prior art.
- [BS56] R. R. Bahadur and L. J. Savage, *The Nonexistence of Certain Statistical Procedures in Nonparametric Problems*, Annals of Mathematical Statistics 27(4), 1115--1122 (1956). DOI [10.1214/aoms/1177728077](https://doi.org/10.1214/aoms/1177728077). The contamination/nonexistence mechanism is classical. The original full text was unavailable in the literature check; the mathematical claims here have self-contained proofs.
- [BP05] D. Bertsimas and I. Popescu, *Optimal Inequalities in Probability Theory: A Convex Optimization Approach*, SIAM Journal on Optimization 15(3), 780--804 (2005), DOI [10.1137/S1052623401399903](https://doi.org/10.1137/S1052623401399903). [Author PDF](https://web.mit.edu/dbertsim/www/papers/MomentProblems/Optimal-inequalities-in-probability-theory-A-convex-optimization-approach-SIAM15.pdf). The interior highest-odd-moment probability-bound observation in Section 4.2 is explicitly prior art.
- The univariate Hankel/Jacobi representation arguments and the original multi-class moment-Bayes problem are developed in the foundation appendix. The explicit singular constructions and statistical consequences are proved in this part.

---

# 基础理论附录 — 有限矩下贝叶斯错误率的精确极值

---
title: 有限矩下贝叶斯错误率的精确极值
lang: zh-CN
---

## 摘要

如果只知道每一类的先验概率、均值和协方差，分类本身究竟可能有多困难？我们研究所有符合这些精确矩条件的 Borel 概率分布，允许任意有限类别数、任意有限维数、奇异协方差及无界支撑。证明最坏贝叶斯错误率的上确界恰为一个有限半正定规划的最优值，并构造保持全部输入矩不变的有限原子近最坏分布。证明的关键是修复“零质量但非零二阶矩”的非测度块：不能把一般 PSD 块直接视作真实分布。

进一步，根据各类矩矩阵的像空间作显式面约化，得到达到最优值的对偶证书和最优可测随机分类器，因而在没有紧支撑和正定假设时仍有严格的 minimax 等式。最坏分布的实际达到由有限次精确 SDP 查询判定；分类器存在不意味着最坏分布存在。二类任意先验时，两个协方差椭球给出精确值，并完整区分上端点饱和与真实达到；等先验时化为尖锐 TV 公式。多维二矩的最低风险只由确定性类别的同点重叠强迫，一维任意有限阶矩则由奇异 Hankel 数据强迫的原子重叠决定。由此描述二矩模型的完整风险区间。对于一维任意统一截断阶，本文也给出最坏风险的精确 SDP：删除最高奇数阶矩保持上确界，并可能改变可达性。最后给出全部子集同时作用的多类精确例族，并证明一个三类实例删去三重块后规划值严格降低。

类别子集约束、一般 0–1 minimax 框架、矩 SDP 及 Jacobi 矩阵表示均有先行工作。本文研究增量限定于本模型的非紧精确性、真实分布构造、奇异边界与极值结构，不以这些标准工具本身作为原创声明。

## 1. 问题、文献与量词

Frigyik–Gupta [FG12] 研究有限矩约束下最坏 Bayes error 的上下界，并在讨论部分提出相反方向的最小错误率问题。Nishiyama [N22] 已解决一维两分布均值、方差给定时的尖锐最小 TV；该一维公式不是本文新结果。Lasserre [L26] 研究两个固定测度的 TV 矩层级，式 (10) 产生二类有限半正定松弛。Frigyik–Gupta [FG12] §III 的任意一维阶共点下界已用 Hamburger 可实现性。第 8.5 节证明整个多类分布族在输入阶数处即可由有限 SDP 给出精确上确界。Mazuelas–Romero–Grünwald [MRG23] 已给出一般多类 0–1 minimax 分类的子集约束和分类器恢复；其所陈述框架使用有界特征和相应正则性条件。本文逐项处理无界二次特征、全部奇异矩以及闭包可行但无真实测度的问题。

### 1.1 二矩模型

固定整数 \(K\ge2,d\ge1\)。对 \(i\in[K]\)，给定
\[
\pi_i>0,\quad \sum_i\pi_i=1,\quad m_i\in\mathbb R^d,\quad
\Sigma_i\in\mathbb S_+^d.
\]

\(\mathcal P_i\) 是所有均值为 \(m_i\)、协方差恰为 \(\Sigma_i\) 的 Borel 概率测度。只要求二阶矩有限，不要求密度、紧支撑、正定性或指定参数分布。零先验类别可以先删除；若只剩一类，全部风险为零。

令 \(\mu_i=\pi_iP_i\)、\(\nu=\sum_i\mu_i\)，并取密度 \(f_i=d\mu_i/d\nu\)。贝叶斯错误率定义为
\[
\mathcal B(P_1,\ldots,P_K)
=1-\int\max_i f_i(x)\,d\nu(x).
\tag{1}
\]
有限类别允许按最小编号打破平局，因此这个值确实由可测确定性 Bayes 规则达到。写
\[
\mathcal B^*=\sup_{P_i\in\mathcal P_i}\mathcal B(P_1,\ldots,P_K).
\tag{2}
\]

这里的次序是先选择分布、再让分类器知道这些分布并最优分类。第 5 节另外证明，与先选择一个随机分类器、再让对手选择分布的极小极大值相等；这个次序交换不作为前提。

置 \(v(x)=(1,x^\mathsf T)^\mathsf T\)、\(e_0=(1,0,\ldots,0)^\mathsf T\)、\(E=e_0e_0^\mathsf T\)，并定义加权矩矩阵
\[
A_i=\pi_i
\begin{pmatrix}
1&m_i^\mathsf T\\
m_i&\Sigma_i+m_im_i^\mathsf T
\end{pmatrix}
=\int v(x)v(x)^\mathsf T\,d\mu_i(x).
\tag{3}
\]
\(\langle A,B\rangle=\operatorname{tr}(AB)\)。所有矩阵均为实对称矩阵。

### 1.2 输入与计算范围

输入是精确总体矩。本文不推导有限样本置信区间，不将经验协方差视为真协方差，也不证明任何具体机器学习算法的样本效率。有限 SDP 有 \(2^K-1\) 个块，规模对类别数为指数级；我们不声称对 \(K,d\) 普遍多项式可解。高阶的精确上确界在第 8.5 节限定于一维实线、任意绝对可积的共同截断阶。更高阶多维最坏错误率、指定紧支撑和确定性 minimax 分类另有不同条件。

## 2. 两个基础引理

### 引理 2.1：二阶矩块的真实可实现条件

设
\[
T=\begin{pmatrix}t&b^\mathsf T\\b&C\end{pmatrix}\succeq0.
\]
存在有限非负 Borel 测度 \(\rho\) 使
\[
T=\int v(x)v(x)^\mathsf T\,d\rho(x)
\tag{4}
\]
当且仅当 \(t>0\) 或 \(T=0\)。当 \(t>0\) 时，可用至多 \(d+1\) 个原子实现。

**证明。** 若 \(t=0\)，真实测度的总质量为零，故测度和全部矩均为零。反之，若 \(t>0\)，Schur 补给出
\[
\Gamma=C/t-bb^\mathsf T/t^2\succeq0.
\]
构造质量 \(t\)、归一化均值 \(b/t\)、协方差 \(\Gamma\) 的有限原子分布即可。写 \(\Gamma=LL^\mathsf T\)，其中 \(L\) 有 \(r=\operatorname{rank}\Gamma\) 列。当 \(r=0\) 时取一个原子；否则在 \(\mathbb R^{r+1}\) 中选矩阵 \(U\) 满足 \(UU^\mathsf T=I_r\)、\(U\mathbf1=0\)。取 \(r+1\) 个等权原子
\[
b/t+\sqrt{r+1}\,LUe_j,\qquad j=1,\ldots,r+1.
\]
其均值、协方差直接求和即得所需值。总质量乘以 \(t\)。证毕。

特别地，PSD 并非在零质量边界的充分条件。若 \(T\succeq0,t=0\)，PSD 强迫 \(b=0\)，却允许 \(C\ne0\)；这样的块不是测度。以下称其为零质量余块，只描述数学现象，不把它视为概率分布。

定义压缩
\[
\mathcal C(T)=
\begin{cases}
t\,v(b/t)v(b/t)^\mathsf T,&t>0,\\
0,&t=0.
\end{cases}
\tag{5}
\]
则 \(D(T)=T-\mathcal C(T)\succeq0\)，且 \(D(T)e_0=0\)。正质量时这正是 Schur 补；零质量时由 \(b=0\) 得出。

### 引理 2.2：公共层分解及其反向不等式

对任意有限族非负密度 \(f_1,\ldots,f_K\)，选取有限值 Borel 版本；所有密度关系均在共同支配测度下几乎处处成立。在共同零测集上置零。对非空 \(S\subseteq[K]\) 置
\[
w_S=\left(\min_{i\in S}f_i-\max_{j\notin S}f_j\right)_+,
\tag{6}
\]
其中空集上的最大值为零。逐点有
\[
f_i=\sum_{S\ni i}w_S,\qquad
\max_i f_i=\sum_{S\ne\varnothing}w_S.
\tag{7}
\]

**证明。** 把不同的正密度值从小到大排列。只有相应严格上层集能在式 (6) 中给出正差；这些差望远镜求和分别得到每个 \(f_i\) 和最大值。相同密度值只令某些差为零，不影响等式。

所以 \(\nu_S=w_S\nu\) 满足
\[
\mu_i=\sum_{S\ni i}\nu_S,\qquad
\mathcal B=\sum_{S\ne\varnothing}(|S|-1)\nu_S(\mathbb R^d).
\tag{8}
\]
每个 \(\nu_S\le\mu_i\ (i\in S)\)，故其二阶矩有限。

反过来，给任意有限非负测度 \(\nu_S\)，定义 \(\mu_i=\sum_{S\ni i}\nu_S\)，并假定总类别质量为一。则
\[
\mathcal B(\mu_1,\ldots,\mu_K)
\ge\sum_S(|S|-1)\nu_S(\mathbb R^d).
\tag{9}
\]
以 \(\rho=\sum_S\nu_S\) 为共同支配测度，若 \(g_S=d\nu_S/d\rho\)，则
\(\max_i\sum_{S\ni i}g_S\le\sum_Sg_S\)，积分即得。一般构造可能产生额外重叠，因此这里只是单向不等式；下面的精确性证明会同时使用另一方向的全局上界。

## 3. 精确最坏值与真实分布修复

定义半正定规划
\[
\begin{aligned}
\Phi(A_1,\ldots,A_K)=\max_{\{X_S\}}\quad&
\sum_{\varnothing\ne S\subseteq[K]}(|S|-1)\langle E,X_S\rangle\\
\text{满足}\quad&
X_S\succeq0,\\
&\sum_{S\ni i}X_S=A_i,\qquad i\in[K].
\end{aligned}
\tag{P}
\]

### 定理 3.1：任意奇异二矩下的精确性

规划 (P) 总有最优解，而且
\[
\boxed{\mathcal B^*=\Phi(A_1,\ldots,A_K).}
\tag{10}
\]
对任意最优解 \(X\) 和任意 \(0<\lambda<1\)，可以显式构造有限原子分布 \(P_i^{(\lambda)}\)，保持所有输入的先验、均值、协方差**完全不变**，并满足
\[
(1-\lambda)\Phi\le
\mathcal B(P_1^{(\lambda)},\ldots,P_K^{(\lambda)})
\le\Phi.
\tag{11}
\]
该构造使用至多 \(2^K-K-1+K(d+1)\) 个特征位置，重合位置可以合并。

**证明。**

首先取 \(X_{\{i\}}=A_i\)、其他块为零，得到可行解。每个可行块都满足 \(0\preceq X_S\preceq A_i\ (i\in S)\)，故全部块有界。可行集合是有限维闭集，因而紧；线性目标达到最大值。以下取一个最优解并记 \(t_S=\langle E,X_S\rangle\)，则
\[
0\le\Phi=1-\sum_St_S\le1-\max_i\pi_i.
\tag{12}
\]

对任何真实分布组，应用引理 2.2 并令 \(X_S=\int vv^\mathsf T\,d\nu_S\)。得到 (P) 的可行解，其目标恰等于该组 Bayes error。因此 \(\mathcal B^*\le\Phi\)。

反向不能直接把每个最优 PSD 块实现成测度，因为可能出现零质量余块。固定最优解 \(X\) 和 \(\lambda\in(0,1)\)，先与仅有单类块的可行解混合：
\[
Z_S=(1-\lambda)X_S+
\begin{cases}
\lambda A_i,&S=\{i\},\\
0,&|S|\ge2.
\end{cases}
\tag{13}
\]
每个单类块的质量至少为 \(\lambda\pi_i>0\)。对 \(|S|\ge2\)，令
\[
Y_S=\mathcal C(Z_S),\quad D_S=Z_S-Y_S,
\qquad
Y_{\{i\}}=Z_{\{i\}}+\sum_{\substack{S\ni i\\|S|\ge2}}D_S.
\tag{14}
\]
每个 \(D_S\) 都是 PSD、零质量、零一阶矩的矩阵。式 (14) 保持所有类别矩等式，因为在类别 \(i\) 的资源和中，某个 \(D_S\) 只被移到同一类的单类块：
\[
\sum_{S\ni i}Y_S
=Z_{\{i\}}+\sum_{\substack{S\ni i\\|S|\ge2}}Z_S=A_i.
\tag{15}
\]
单类块保持正质量；多类块或者为零，或者为一个公共原子的矩矩阵。引理 2.1 因而能把全部 \(Y_S\) 实现成真实有限测度 \(\rho_S\)。

令 \(\widetilde\mu_i=\sum_{S\ni i}\rho_S\)。式 (15) 保证精确输入矩，且总类别质量仍为一。式 (9) 给出
\[
\mathcal B(\widetilde\mu)
\ge\sum_S(|S|-1)(Y_S)_{00}
=(1-\lambda)\Phi.
\]
全局上界又给 \(\mathcal B(\widetilde\mu)\le\Phi\)。令 \(\lambda\downarrow0\)，得到 (10)。多类块至多各用一个原子，单类块至多各用 \(d+1\) 个原子，给出所述支持界。证毕。

这个证明没有使用紧支撑、矩约束集合在弱拓扑下闭合，或预先假定最坏分布存在。近最坏分布中的部分原子可以逃向无穷远；输入矩仍逐个精确保持。

### 定理 3.2：最坏分布的达到准则

\(\mathcal B^*\) 由真实分布组达到，当且仅当 (P) 有一个最优解满足
\[
(X_S)_{00}=0\ \Longrightarrow\ X_S=0
\quad\text{对每个非空 }S.
\tag{16}
\]
若达到，则存在有限原子达到组。

**证明。** 达到组的式 (8) 公共层分解由真实测度组成，必满足 (16)。反之，对满足 (16) 的最优解逐块应用引理 2.1，再用式 (9)，得到风险至少 \(\Phi\) 的真实分布；定理 3.1 迫使风险恰等于 \(\Phi\)。所有块均能有限原子实现。证毕。

式 (16) 是精确的必要充分条件，而不是把 PSD 当作可实现性的替代。它不承诺浮点求解器能可靠区分极小正质量与零质量。

### 定理 3.3：有限次精确 SDP 查询的达到性判定

式 (16) 可以由有限程序判定，无须枚举各块应取“零矩阵”还是“正质量”的全部组合。这里的“程序”使用精确实数 SDP 最优值与可行性查询，**不声称输入比特复杂度或浮点零判别保证**。

令 \(\mathcal I=\{S:\varnothing\ne S\subseteq[K]\}\)、\(N=|\mathcal I|=2^K-1\)，\(\mathcal F_0\) 为 (P) 的最优解集合。它由原约束加上线性等式“目标值等于 \(\Phi\)”定义，是非空紧凸集。初始删除集合 \(D_0=\varnothing\)。在第 \(r\) 轮定义
\[
\mathcal F_r=\{X\in\mathcal F_0:X_S=0\text{ 对所有 }S\in D_r\}.
\]

1. 若 \(\mathcal F_r=\varnothing\)，输出“不达到”并停止。
2. 对每个 \(S\notin D_r\)，计算
\[
a_S^{(r)}=\max_{X\in\mathcal F_r}(X_S)_{00}.
\]
令 \(Z_r=\{S\notin D_r:a_S^{(r)}=0\}\)。
3. 若 \(Z_r=\varnothing\)，输出“达到”；对各剩余 \(S\) 取使其质量严格正的可行点并取算术平均，即得到可实现的最优解。
4. 否则令 \(D_{r+1}=D_r\cup Z_r\)，返回第一步。

程序最多进行 \(N\) 次严格扩大删除集合的轮次，随后停止；真实最坏分布存在当且仅当程序输出“达到”。所有辅助问题仍是有限 SDP。

**证明。** 每个质量非负，而紧性保证各辅助最大值达到。若 \(a_S^{(r)}=0\)，则 \(\mathcal F_r\) 中该块的质量恒为零。任何满足真实可实现条件 (16) 的点必有 \(X_S=0\)。由归纳，\(\mathcal F_0\) 中所有满足 (16) 的点均保留在每个 \(\mathcal F_r\)。所以出现空集时不存在这样的最优解，定理 3.2 给出不达到。

反之，若程序在非空 \(\mathcal F_r\) 上没有新删除块，则每个未删块 \(S\) 有一个点 \(X^{(S)}\in\mathcal F_r\) 使 \((X^{(S)}_S)_{00}>0\)。未删块必非空，否则各 \(A_i\) 的正质量不可能保持。取全部这些点的平均 \(\bar X\)。凸性保证 \(\bar X\in\mathcal F_r\)；质量非负及至少一个严格正项保证每个未删块的质量严格正，已删块则整个为零。因此 \(\bar X\) 满足 (16)，真实最坏分布存在并由引理 2.1 恢复。每次继续执行都至少删除一个新块，故终止性成立。证毕。

本程序使用的是反复约束后的最优面。不能只在 \(\mathcal F_0\) 中找一次零质量块后停止：加入零矩阵约束可能进一步强迫其他质量为零。非空终止时的平均操作也不可省略，因为不同块的正质量见证可能来自不同最优点。以上是对本模型非闭真实矩锥的达到性判别；有限面约化及凸集相对内部的基本思想属于既有凸优化方法 [LMT21]。该文研究一般 SDP 本身的可行性与达到判定；本题 (P) 已经紧且达到，这里的额外问题是其最优面是否含真实测度可实现点。

例如第 7.1 节的两类同均值、不同协方差输入，在最优面上两个单类块的质量均为零。删除程序要求两个单类矩阵都为零，进而要求共同块同时等于两个不同的加权矩矩阵，故下一轮为空，确切识别不达到。

### 定理 3.4：多项式数量的真实原子证书

置
\[
q=K\frac{(d+1)(d+2)}2.
\]
对于每个 \(0<\lambda<1\)，存在保持全部给定矩、风险至少 \((1-\lambda)\Phi\) 的真实分布组，其各类支撑的并集至多有 \(q+1\) 个点。如果最坏风险达到，则也存在支撑并集至多 \(q+1\) 个点的达到组。

**证明。** 定理 3.1 的构造给出有限原子公共层测度；达到情形则从定理 3.2 的有限原子实现出发。每个原子项记作“子集 \(S\)、位置 \(x\)、质量 \(w>0\)”。将它映为 \(\mathbb R^{q+1}\) 中的向量
\[
z(S,x)=\left(
(\mathbf1_{\{i\in S\}}\operatorname{svec}(v(x)v(x)^\mathsf T))_{i=1}^K,\ |S|-1
\right),
\]
其中 \(\operatorname{svec}\) 只需固定地排列对称矩阵的独立坐标，毋须等距归一化。原子的正线性组合同时编码所有 \(A_i\) 与公共层目标值 \(c\)。近最优构造取 \(c=(1-\lambda)\Phi\)，达到构造取 \(c=\Phi\)。

如果正权原子项多于 \(q+1\)，其向量线性相关。取非零系数 \(\alpha_j\) 满足 \(\sum_j\alpha_jz_j=0\)。对所有类别的零阶矩坐标求和，可见 \(\sum_j\alpha_j|S_j|=0\)。每个 \(S_j\) 非空，故 \(\alpha_j\) 必有正有负。令
\[
\tau=\min_{\alpha_j>0}\frac{w_j}{\alpha_j}>0,\qquad
w'_j=w_j-\tau\alpha_j.
\]
所有新权重非负、至少一项归零，且编码向量的和保持不变。有限次重复，剩下至多 \(q+1\) 项。按其标签恢复公共层测度，再依 \(\mu_i=\sum_{S\ni i}\nu_S\) 恢复各类分布。全部矩不变，由引理 2.2 得 \(\mathcal B\ge c\)；达到情形还由普遍上界迫使等号。实际不同位置数不会超过原子项数。证毕。

这一压缩是有限维锥 Carathéodory 消元的直接应用，也与经典 Richter–Tchakaloff 原子化及 [BT06, Corollary 2] 一致；不把它作为新的通用矩表示定理。这里额外显式保存的是公共层目标坐标，因此压缩后仍保有所需风险保证。证书规模对 \(K,d\) 为多项式，并不改变求得 (P) 最优解时子集数对 \(K\) 为指数级的事实，也不保证原子坐标的比特长度。


## 4. 奇异矩下的显式面约化与达到的对偶

置
\[
V_i=\operatorname{ran}A_i,\qquad
V_S=\bigcap_{i\in S}V_i,
\tag{17}
\]
并记 \(P_V\) 为到子空间 \(V\) 的正交投影。

### 引理 4.1：可行块的像空间

每个可行 \(X_S\) 满足 \(\operatorname{ran}X_S\subseteq V_S\)。

**证明。** 若 \(u\in\ker A_i\)，由 \(0\preceq X_S\preceq A_i\) 得
\(0\le u^\mathsf TX_Su\le u^\mathsf TA_iu=0\)。PSD 矩阵的平方根或谱分解给出 \(X_Su=0\)。对称矩阵的像空间是核的正交补，故结论成立。证毕。

因而可把每个变量视为 \(\mathbb S_+(V_S)\) 中的矩阵。零维子空间对应的变量强制为零并省略。**不能**仅因 \(V_S\) 不包含首坐标非零的向量就省略它：这类方向可能承载零质量余块。

### 引理 4.2：约化问题严格可行

在每个非零 \(V_S\) 的 PSD 锥中，存在同时为正定的可行块。

**证明。** 对 \(|S|\ge2\) 取 \(X_S=\varepsilon P_{V_S}\)。对单类取
\[
X_{\{i\}}=A_i-\varepsilon
\sum_{\substack{S\ni i\\|S|\ge2}}P_{V_S}.
\tag{18}
\]
\(A_i\) 在 \(V_i\) 上正定；有限多个投影之和有界且像空间包含于 \(V_i\)。取共同的充分小 \(\varepsilon>0\)，使式 (18) 在每个 \(V_i\) 上正定。约束按构造成立。证毕。

### 定理 4.3：约化对偶达到

\(\Phi\) 还等于下列对偶的**最小值**，且该最小值达到：
\[
\begin{aligned}
\min_{\{H_i\}}\quad&\sum_i\langle H_i,A_i\rangle\\
\text{满足}\quad&
P_{V_S}\left(\sum_{i\in S}H_i-(|S|-1)E\right)P_{V_S}
\succeq0\quad(\varnothing\ne S\subseteq[K]).
\end{aligned}
\tag{D}
\]
可将 \(H_i\) 限在 \(\mathbb S(V_i)\)，也可用其任意实对称延拓表示。

**证明。** 对 (P) 的等式使用乘子 \(H_i\)，拉格朗日函数为
\[
\sum_i\langle H_i,A_i\rangle+
\sum_S\left\langle (|S|-1)E-\sum_{i\in S}H_i,X_S\right\rangle.
\]
在 \(X_S\in\mathbb S_+(V_S)\) 上上确界有限的条件正是 (D)。定理 3.1 给出有限最优值，引理 4.2 给出约化锥中的严格可行点，因此有限维锥规划的 Slater 强对偶及对偶达到定理 [BV04, §5.9] 适用。没有对原空间中的奇异矩假设严格正定。证毕。

## 5. 最优随机分类器与真正的 minimax 等式

每个满足二矩条件的第 \(i\) 类测度都集中于闭仿射集
\[
\mathcal A_i=m_i+\operatorname{ran}\Sigma_i.
\tag{19}
\]
这是因为每个协方差零方向上的线性观测方差为零。直接由式 (3) 的分解也有
\[
v(x)\in V_i\quad\Longleftrightarrow\quad x\in\mathcal A_i.
\tag{20}
\]
例如 \(V_i=\operatorname{span}\{v(m_i)\}+
(\{0\}\times\operatorname{ran}\Sigma_i)\)，而生成向量 \(v(m_i)\) 的首坐标为一，第二个子空间内所有向量的首坐标为零。

取 (D) 的最优解，令
\[
q_i(x)=v(x)^\mathsf TH_iv(x),\qquad
b_i(x)=\mathbf1_{\mathcal A_i}(x)\,(1-q_i(x))_+.
\tag{21}
\]

### 定理 5.1：最优分类器总存在

对所有 \(x\)，\(\sum_i b_i(x)\le1\)。把剩余概率 \(1-\sum_i b_i(x)\) 分配给任何一个以 Borel 方式选定的类别，得到 \(h_i(x)\)。则 \(h:\mathbb R^d\to\Delta_K\) 是最优可测随机分类器，并且
\[
\boxed{
\inf_{h\text{ 可测随机}}
\sup_{P_i\in\mathcal P_i}
\sum_i\pi_i\int(1-h_i(x))\,dP_i(x)
=\mathcal B^*=\Phi.
}
\tag{22}
\]

**证明。** 对固定 \(x\) 令 \(I(x)=\{i:x\in\mathcal A_i\}\)。对任何非空 \(S\subseteq I(x)\)，有 \(v(x)\in V_S\)，所以 (D) 给出
\[
\sum_{i\in S}q_i(x)\ge |S|-1.
\tag{23}
\]
取 \(S=\{i\in I(x):q_i(x)<1\}\)。该集合为空时 \(\sum b_i=0\)；不为空时式 (23) 恰给出 \(\sum b_i\le1\)。单类约束也给 \(q_i(x)\ge0\) 于 \(\mathcal A_i\) 上。

闭仿射集的指示函数以及二次多项式均为 Borel。可以在 \(I(x)\ne\varnothing\) 时把余量给最小编号的可能类别，否则给类别 1；这明确给出 Borel 规则。对第 \(i\) 类测度几乎处处，
\[
1-h_i(x)\le q_i(x).
\]
二阶矩保证所有 \(q_i\) 可积，因此该规则对任何允许分布组的风险均不超过
\(\sum_i\int q_i\,d\mu_i=\sum_i\langle H_i,A_i\rangle=\Phi\)。

另一方面，任一固定规则在任一分布组上的风险不少于该组的 Bayes error；故
\(\sup_P\inf_hR(h,P)\le\inf_h\sup_PR(h,P)\)。
结合定理 3.1，左右界均为 \(\Phi\)，并且上述 \(h\) 达到极小值。证毕。

这里没有引用一个对非紧矩集未经验证的无限维 minimax 交换。即使最坏分布不存在，分类器仍由达到的约化对偶给出。

## 6. 二类的尖锐协方差几何

Lanckriet–El Ghaoui–Bhattacharyya–Jordan [L02, §2.5] 已使用同半径协方差椭球的首次相交与极小极大 Mahalanobis 距离几何，服务于线性边界的最差类条件误分率。本文不将该几何量本身声明为新概念；本节证明的是它与精确 Bayes/TV 极值的关系，并处理任意奇异矩和真实测度的达到边界。

对 PSD 矩阵 \(\Sigma\)，定义可能退化的紧椭球
\[
\mathcal E(\Sigma)=\{\Sigma^{1/2}u:\|u\|_2\le1\}.
\tag{24}
\]
它还等于 \(\{z:zz^\mathsf T\preceq\Sigma\}\)。设两个分布的均值差
\(\Delta=m_1-m_2\)，并置
\[
\kappa=\inf\{r\ge0:\Delta\in
r(\mathcal E(\Sigma_1)+\mathcal E(\Sigma_2))\},
\tag{25}
\]
空集的下确界记为 \(+\infty\)。

### 定理 6.1：任意 PSD 协方差的最小 TV

以 \(\operatorname{TV}(P,Q)=\frac12\int|dP-dQ|\) 为约定，
\[
\boxed{
\inf_{P,Q}\operatorname{TV}(P,Q)
=\frac{\kappa^2}{1+\kappa^2},
}
\tag{26}
\]
右侧在 \(\kappa=\infty\) 时取一。若均值不同，最小值由有限原子分布达到。若均值相同，则下确界为零，且当且仅当 \(\Sigma_1=\Sigma_2\) 时达到。

**证明。** 写 \(\delta=\operatorname{TV}(P,Q)\)。若 \(0<\delta<1\)，最大公共子测度质量为 \(1-\delta\)，设其归一化均值为 \(z\)。对共同部分和余部作协方差分解，得到
\[
(z-m_i)(z-m_i)^\mathsf T
\preceq\frac{\delta}{1-\delta}\Sigma_i,\qquad i=1,2.
\tag{27}
\]
因而 \(\Delta\) 属于式 (25) 中半径
\(\sqrt{\delta/(1-\delta)}\) 的 Minkowski 和，给出 (26) 的下界。若 \(\delta=0\)，两个分布相同，均值相同，下界仍成立；\(\delta=1\) 则平凡。

若 \(0<\kappa<\infty\)，紧性保证式 (25) 的最小半径达到，因而存在 \(z\) 使
\((z-m_i)(z-m_i)^\mathsf T\preceq\kappa^2\Sigma_i\)。
设 \(\delta_*=\kappa^2/(1+\kappa^2)\)，把每个分布构造成
\[
P_i=(1-\delta_*)\delta_z+\delta_*R_i.
\]
余分布均值取
\[
r_i=(m_i-(1-\delta_*)z)/\delta_*,
\]
协方差取
\[
\Gamma_i=\Sigma_i/\delta_*-
\frac{1-\delta_*}{\delta_*^2}(z-m_i)(z-m_i)^\mathsf T\succeq0.
\tag{28}
\]
引理 2.1 给出有限原子 \(R_i\)。这两个分布的 TV 至多为 \(\delta_*\)，而已证下界迫使等号，不需要另外猜测余分布是否重叠。

若 \(\kappa=\infty\)，则 \(\Delta\notin\operatorname{ran}\Sigma_1+
\operatorname{ran}\Sigma_2\)，两个强制仿射支持互不相交；所有允许分布均互相奇异，TV 为一。若 \(\kappa=0\)，紧椭球有界，故 \(\Delta=0\)。对任意 \(0<\delta<1\)，取共同原子于同一均值，余部协方差为 \(\Sigma_i/\delta\)，得 TV 至多 \(\delta\)。TV 为零当且仅当两测度相同，故达到要求协方差相等；协方差相等时任选同一允许测度即可。证毕。

对偶几何表达为
\[
\kappa=\sup_u
\frac{|u^\mathsf T\Delta|}
{\sqrt{u^\mathsf T\Sigma_1u}+
\sqrt{u^\mathsf T\Sigma_2u}}.
\tag{29}
\]
正分子、零分母取 \(+\infty\)，\(0/0\) 对该上确界贡献零。式 (29) 由紧对称凸集的支撑函数及分离定理得到：Minkowski 和的支撑函数正是分母，所有方向的支撑不等式等价于集合包含。这是标准凸几何对偶，不是新的几何原理。

等先验二类的 \(\mathcal B=(1-\operatorname{TV})/2\)，所以
\[
\mathcal B^*=\frac1{2(1+\kappa^2)}.
\tag{30}
\]
当 \(d=1\)，\(\kappa=|m_1-m_2|/(\sigma_1+\sigma_2)\)，其中正分子除以零取 \(+\infty\)，两者同为零时取零；由此恢复 [N22] 的已知精确式。

### 6.2 任意先验的完整几何与达到分类

#### 6.2.1 模型与近邻工作的范围

固定 \(d\ge1\)、\(0< p\le q\)、\(p+q=1\)，以及均值 \(m_1,m_2\in\mathbb R^d\) 和任意半正定协方差 \(\Sigma_1,\Sigma_2\succeq0\)。令 \(\pi_1=p,\pi_2=q\)。\(P_i\) 遍历具有这些精确一、二阶矩的 Borel 概率测度，\(\mu_i=\pi_iP_i\)，并定义

\[
B(P_1,P_2)=\int\min\left\{\frac{d\mu_1}{d\nu},\frac{d\mu_2}{d\nu}\right\}\,d\nu,
\qquad \nu=\mu_1+\mu_2,
\qquad B^*=\sup_{P_1,P_2}B(P_1,P_2).
\tag{31}
\]

恒有 \(0\le B\le p\)。若允许 \(p=0\)，则风险恒为零；以下只讨论两个正先验，以免在椭球公式中引入无意义除法。

Huang 等的 MEMPM 已在 §2.1 显式纳入先验 \(\theta,1-\theta\)，因此“允许不等先验”本身不是本文的新颖性声明。其基本优化变量是决策超平面；§2.5 讨论在额外分布条件下与相应最优超平面的关系。本节研究的是所有可测 Bayes 决策对应的分布极值，并完整区分奇异矩下的上确界与真实达到。两者不能仅凭文中使用的 Bayes 术语视为完全相同问题，也不能忽略 MEMPM 已有的先验模型。来源：Huang, Yang, King, Lyu, Chan, *The Minimum Error Minimax Probability Machine*, JMLR 5 (2004), 1253–1286，[原文 §2.1、§2.5](https://www.jmlr.org/papers/volume5/huang04a/huang04a.pdf)。

记

\[
v(z)=(1,z^\mathsf T)^\mathsf T,
\qquad
A_i=\pi_i\begin{pmatrix}
1&m_i^\mathsf T\\
m_i&\Sigma_i+m_im_i^\mathsf T
\end{pmatrix},
\qquad \Delta=m_1-m_2.
\tag{32}
\]

对 \(\Sigma\succeq0\)，定义可能退化的闭椭球

\[
\mathcal E(\Sigma)=\{\Sigma^{1/2}u:\|u\|_2\le1\}.
\tag{33}
\]

在 \(0< t< p\) 时定义

\[
E_i(t)=m_i+\sqrt{\frac{\pi_i-t}{t}}\,\mathcal E(\Sigma_i).
\tag{34}
\]

#### 6.2.2 奇异椭球判据与测度实现

**引理 6.2（奇异椭球的秩一判据）。** 对 \(c\ge0\)、\(w\in\mathbb R^d\)，

\[
ww^\mathsf T\preceq c\Sigma
\quad\Longleftrightarrow\quad
w\in\operatorname{Ran}\Sigma\ \text{且}\ w^\mathsf T\Sigma^\dagger w\le c.
\tag{35}
\]

其中 \(\Sigma^\dagger\) 是 Moore–Penrose 逆。当 \(c=0\) 时两侧都等价于 \(w=0\)。

**证明。** 对 \(u\in\ker\Sigma\)，左侧给出 \((u^\mathsf Tw)^2\le0\)，所以 \(w\perp\ker\Sigma\)，即 \(w\in\operatorname{Ran}\Sigma\)。在正特征值子空间上作正交对角化并乘以 \(\Sigma^{\dagger/2}\)，矩阵不等式变成 \(zz^\mathsf T\preceq cI\)，其中 \(z=\Sigma^{\dagger/2}w\)。这等价于 \(\|z\|^2\le c\)。反向由 \(w=\Sigma^{1/2}z\) 及 \(zz^\mathsf T\preceq cI\) 得到。证毕。

正质量矩的有限原子实现及零质量的准确边界已经由引理 2.1 证明。以下对零质量余块不使用正质量的 Schur 补实现结论。

#### 6.2.3 公共质量的精确几何判据

**定理 6.3（任意严格内部公共质量）。** 固定 \(0< t< p\)。以下命题等价：

1. 存在满足输入矩的分布对，使 \(B(P_1,P_2)\ge t\)；
2. \(E_1(t)\cap E_2(t)\ne\varnothing\)；
3. 存在 \(z\in\mathbb R^d\)，使 \(A_i-t v(z)v(z)^\mathsf T\succeq0\) 对 \(i=1,2\) 同时成立。

当这些条件成立时，可用有限原子分布实现命题 1。

**证明。** 先证 1 推出 3。设公共测度
\[
\rho=\min\{d\mu_1/d\nu,d\mu_2/d\nu\}\,\nu
\]
的质量为 \(b=B\ge t>0\)。把它缩放为质量恰为 \(t\) 的 \(\rho_t=(t/b)\rho\)。其二阶矩有限，因为 \(\rho_t\le\mu_i\)。令 \(z=t^{-1}\int x\,d\rho_t(x)\)。由协方差半正定性，
\[
\int v(x)v(x)^\mathsf T\,d\rho_t(x)
\succeq t v(z)v(z)^\mathsf T.
\]
再由 \(\rho_t\le\mu_i\) 得到命题 3。

对命题 3 的余矩阵，其左上角为 \(\pi_i-t>0\)，此处可合法使用 Schur 补。直接展开得到其 Schur 补

\[
\pi_i\Sigma_i-
\frac{\pi_it}{\pi_i-t}(z-m_i)(z-m_i)^\mathsf T.
\tag{36}
\]

所以命题 3 等价于

\[
t(z-m_i)(z-m_i)^\mathsf T\preceq(\pi_i-t)\Sigma_i,
\tag{37}
\]

再由引理 6.2 恰等价于 \(z\in E_i(t)\)，证明 2 与 3 等价。

最后，若 3 成立，余矩阵 \(R_i=A_i-t v(z)v(z)^\mathsf T\) 的质量严格为正。由引理 2.1 取有限原子测度 \(\eta_i\) 实现 \(R_i\)，并置

\[
\mu_i=t\delta_z+\eta_i.
\tag{38}
\]

这些测度精确实现 \(A_i\)，且有公共子测度 \(t\delta_z\)，故 Bayes 错误至少为 \(t\)。除以先验即得所需概率分布。证毕。

这个结论允许余测度与公共原子继续重叠；构造只须保证错误率至少为 \(t\)，无需额外证明余测度互斥。

**定理 6.4（精确值、零端点和严格内部达到）。** 令

\[
t_*:=\sup\bigl(\{0\}\cup
\{t\in(0,p):E_1(t)\cap E_2(t)\ne\varnothing\}\bigr).
\tag{39}
\]

则

\[
\boxed{B^*=t_*}.\tag{40}
\]

并有：

1. \(t_*=0\) 当且仅当两个仿射矩支撑
\[
S_i=m_i+\operatorname{Ran}\Sigma_i
\tag{41}
\]
不相交；等价地，\(\Delta\notin\operatorname{Ran}(\Sigma_1+\Sigma_2)\)。此时每个满足输入矩的分布对都具有零 Bayes 错误，因而最坏值达到。
2. 若 \(0< t_*< p\)，则 \(E_1(t_*)\cap E_2(t_*)\ne\varnothing\)，并且最坏值由有限原子分布达到。

**证明。** 式 (40) 由定理 6.3 和 \(B\le p\) 直接推出。具体而言，每个几何可行的内部 \(t\) 都被真实分布达到或超越；反过来，如果真实错误率大于 \(t_*\)，则可以在两者之间选择一个小于 \(p\) 的 \(t\)，与定理 6.3 矛盾。\(t_*=p\) 时上界本身即为 \(p\)。

每个 \(E_i(t)\) 都包含于 \(S_i\)。反之，若 \(z\in S_1\cap S_2\)，两个有限数
\[
g_i(z)=(z-m_i)^\mathsf T\Sigma_i^\dagger(z-m_i)
\]
均有定义；取充分小的 \(t>0\)，使 \(t< p\) 且 \(t\le\pi_i/(1+g_i(z))\)，则式 (37) 同时成立。因此无正可行质量恰等价于 \(S_1\cap S_2=\varnothing\)。

对任意 \(u\in\ker\Sigma_i\)，\(\operatorname{Var}(u^\mathsf TX)=0\)，故 \(u^\mathsf T(X-m_i)=0\) 几乎处处。取核空间的一组有限基，得到每个符合输入矩的分布均支撑于 \(S_i\)。若两个仿射空间不相交，两个加权测度互相奇异，错误率必为零。输入矩总能由有限原子分布实现，所以这也给出达到。最后，半正定性给出
\[
\ker(\Sigma_1+\Sigma_2)=\ker\Sigma_1\cap\ker\Sigma_2,
\]
取正交补即得 \(\operatorname{Ran}(\Sigma_1+\Sigma_2)=\operatorname{Ran}\Sigma_1+\operatorname{Ran}\Sigma_2\)，从而得到等价的像空间条件。

现在设 \(0< t_*< p\)。取内部可行序列 \(t_n\to t_*\) 及 \(z_n\in E_1(t_n)\cap E_2(t_n)\)。舍去有限项后 \(t_n\ge t_*/2\)，所以 \(z_n\) 包含在某个固定紧椭球中。取收敛子列 \(z_n\to z_*\)。在式 (37) 中取极限，得到 \(z_*\in E_1(t_*)\cap E_2(t_*)\)。因为两个余质量 \(\pi_i-t_*\) 仍严格为正，定理 6.3 构造出错误率至少 \(t_*\) 的有限原子分布。全局上界 (40) 迫使其错误率恰等于 \(t_*\)。证毕。

**推论 6.5（伪逆形式与几何最大点）。** 若 \(S_1\cap S_2\ne\varnothing\)，则

\[
B^*=\max_{z\in S_1\cap S_2}
\min\left\{
\frac{p}{1+(z-m_1)^\mathsf T\Sigma_1^\dagger(z-m_1)},
\frac{q}{1+(z-m_2)^\mathsf T\Sigma_2^\dagger(z-m_2)}
\right\}.
\tag{42}
\]

若共同仿射空间为空，取值为零。式 (42) 的几何最大点总存在，但它不保证端点值 \(p\) 被真实分布达到。

**证明。** 对固定 \(z\in S_1\cap S_2\)，引理 6.2 把可行质量条件化为 \(t\le\pi_i/(1+g_i(z))\)，再用 (39) 即得上确界形式。取一个共同点，其目标值为 \(r_0>0\)。目标值至少为 \(r_0\) 的上水平集合是闭集，并包含于紧椭球
\[
\{z\in S_1:g_1(z)\le p/r_0-1\}.
\]
目标在该集合上连续，因此上确界达到。证毕。

像空间限制不能从 (42) 删除。例如 \(\Sigma_1=\Sigma_2=0\) 且 \(m_1\ne m_2\) 时，错误率为零；若仅把伪逆代入而漏掉共同仿射空间限制，就会错误得到 \(p\)。

#### 6.2.4 上端点：饱和值与真实达到是不同条件

**定理 6.6（上端点的充分必要条件）。**

\[
\boxed{t_*=p\quad\Longleftrightarrow\quad
p\Delta\Delta^\mathsf T\preceq(q-p)\Sigma_2.}
\tag{43}
\]

当 \(p=q\) 时，右侧恰等价于 \(m_1=m_2\)，与两个协方差是否相同无关。

**证明。** 若 \(t_*=p\)，取可行 \(t_n\uparrow p\) 和相应 \(z_n\)。由第一类椭球半径趋于零，\(z_n\to m_1\)。对第二类在连续形式 (37) 中取极限，得到
\[
p(m_1-m_2)(m_1-m_2)^\mathsf T\preceq(q-p)\Sigma_2.
\]
这里没有把 \(t=p\) 代入质量为零的 Schur 补。

反向，假设 (43) 的矩阵不等式成立。对任意 \(0< t< p\)，选择共同候选点 \(z=m_1\)。第一类条件显然成立，而
\[
t\Delta\Delta^\mathsf T
\preceq\frac{t(q-p)}p\Sigma_2
\preceq(q-t)\Sigma_2,
\]
最后一步因为 \((q-t)-t(q-p)/p=q(1-t/p)\ge0\)。因此每个内部 \(t< p\) 都可行，故 \(t_*=p\)。当 \(q=p\) 时，矩阵不等式强迫 \(\Delta=0\)。证毕。

**定理 6.7（上端点的真实达到分类）。** 在 \(t_*=p\) 的端点情形：

- 若 \(p< q\)，存在真实分布达到错误率 \(p\)，当且仅当
\[
\boxed{q\Sigma_2-p\Sigma_1-
\frac{pq}{q-p}\Delta\Delta^\mathsf T\succeq0.}
\tag{44}
\]
- 若 \(p=q\)，存在真实分布达到错误率 \(p\)，当且仅当 \(A_1=A_2\)，即两个均值、协方差分别相同。

所有可以达到的情形都有有限原子达到组；若条件不满足，则可用 (38) 取 \(t_n\uparrow p\) 得到保持全部输入矩的有限原子近最坏序列。

**证明。** 对任意分布对，\(B=p\) 当且仅当 \(\mu_1\le\mu_2\)。这是因为 \(\min\{f_1,f_2\}\le f_1\)，而积分相等恰要求 \(f_1\le f_2\) 几乎处处。

设 \(p< q\)。若达到，余测度 \(\eta=\mu_2-\mu_1\) 非负，质量 \(q-p>0\)，矩矩阵为 \(D=A_2-A_1\)，所以 \(D\succeq0\)。反向，若 \(D\succeq0\)，由引理 2.1 有有限原子测度 \(\eta\) 实现 \(D\)；另取有限原子 \(\mu_1\) 实现 \(A_1\)，令 \(\mu_2=\mu_1+\eta\)，即可达到 \(B=p\)。因此达到恰等价于 \(A_2-A_1\succeq0\)。该矩阵左上角为严格正数 \(q-p\)，其 Schur 补为
\[
q\Sigma_2-p\Sigma_1-
\frac{pq}{q-p}\Delta\Delta^\mathsf T,
\]
得到 (44)。这项恒等式也可先把坐标平移至 \(m_2=0\) 后直接展开。

当 \(p=q\) 时，\(\mu_1\le\mu_2\) 与总质量相同合起来强迫 \(\mu_1=\mu_2\)，所以必须 \(A_1=A_2\)。反向可取同一个有限原子测度实现相同的两个矩矩阵。此时不能将余矩阵质量零而 PSD 作为充分条件；需要它整个为零。

如果端点不可达，由定理 6.6，对每个 \(t_n< p\) 均可用 \(z=m_1\) 在 (38) 中构造有限原子分布。其风险至少为 \(t_n\) 且不超过 \(p\)，因此趋于 \(p\)，而全部输入矩逐项保持不变。证毕。

条件 (44) 是错误率达到上端点 \(p\) 的判据；不能把它误用为所有最坏值的达到判据。严格内部 \(0< t_*< p\) 不要求 (44)，并且总可达到。

#### 6.2.5 三个不等先验精确例子

以下均取 \(p=1/3,q=2/3,d=1\)。

**例 6.8（端点可达）。** 取 \(m_1=0,\Sigma_1=0,m_2=1,\Sigma_2=1\)。端点条件 (43) 取等号，(44) 的左侧为零。令
\[
P_1=\delta_0,\qquad P_2=\tfrac12\delta_0+\tfrac12\delta_2.
\]
其矩正确，加权公共质量为 \(1/3\)，故 \(B=B^*=1/3\)。

**例 6.9（同一饱和条件但端点不可达）。** 保持两个均值和第二类方差不变，把第一类方差改为 \(\Sigma_1=1\)。端点条件 (43) 仍取等号，故 \(B^*=1/3\)；然而 (44) 的左侧为 \(-1/3\)，所以不存在达到组。对 \(t_n=(1-1/n)/3\)、整数 \(n\ge2\)，用共同点零及正质量余矩阵构造，即得风险趋于 \(1/3\) 的有限原子序列。

**例 6.10（严格内部可达）。** 取 \(m_1=0,\Sigma_1=0,m_2=2,\Sigma_2=1\)。第一类椭球始终为单点零，第二类可行条件为
\[
4t\le\tfrac23-t,
\quad\text{即}\quad t\le\tfrac2{15}.
\]
故 \(B^*=2/15< p\)。令
\[
P_1=\delta_0,\qquad
P_2=\tfrac15\delta_0+\tfrac45\delta_{5/2}.
\tag{45}
\]
第二类均值为 2、方差为 1，两类加权公共质量恰为 \(2/15\)。这给出有限原子达到组。

#### 6.2.6 同一个内部例子：未面约化的对偶下确界不达到

对例 6.10，考虑要求在全空间成立的原始二次对偶：选择二次多项式 \(q_1,q_2\)，满足
\[
q_1(x)\ge0,\qquad q_2(x)\ge0,\qquad q_1(x)+q_2(x)\ge1
\quad(x\in\mathbb R),
\tag{46}
\]
并最小化由输入矩决定的成本
\(\int q_1\,d\mu_1+\int q_2\,d\mu_2\)。这与未经面约化的 PSD 矩阵对偶相同，因为二次多项式在全空间非负当且仅当其齐次矩阵 PSD。

**命题 6.11。** 此原始对偶的下确界为 \(2/15\)，但没有达到该值的可行二次多项式对。面约化后的对偶则达到 \(2/15\)。

**证明。** 先假设某个满足 (46) 的二次对达到成本 \(2/15\)。把它与 (45) 的有限原子达到组配对，成本减去 \(2/15\) 恰为
\[
\frac15q_1(0)
+\frac2{15}\bigl(q_1(0)+q_2(0)-1\bigr)
+\frac8{15}q_2(5/2).
\tag{47}
\]
每个系数严格为正，每个被乘数由 (46) 非负，故三项必须全为零。于是
\[
q_1(0)=0,\qquad q_2(0)=1,\qquad q_2(5/2)=0.
\]
全空间非负二次多项式在其零点必须具有双根，因而
\[
q_2(x)=\frac4{25}(x-5/2)^2,
\qquad q_2'(0)=-\frac45.
\]
同理，\(q_1\ge0\) 且 \(q_1(0)=0\) 强迫 \(q_1'(0)=0\)。但 \(q_1+q_2-1\ge0\) 且在零点取零，必须导数也为零，与导数 \(-4/5\) 矛盾。因此原始对偶不达到 \(2/15\)。

为确定下确界，固定 \(\varepsilon>0\)，取
\[
q_{2,\varepsilon}(x)=(1+\varepsilon)\frac4{25}(x-5/2)^2,
\qquad
q_{1,\varepsilon}(x)=M_\varepsilon x^2,
\qquad
M_\varepsilon=\frac{4(1+\varepsilon)}{25\varepsilon}.
\tag{48}
\]
两者非负，并有精确恒等式
\[
q_{1,\varepsilon}+q_{2,\varepsilon}-1
=\frac{4(1+\varepsilon)^2}{25\varepsilon}
\left(x-\frac{5\varepsilon}{2(1+\varepsilon)}\right)^2\ge0.
\tag{49}
\]
所以它们对原始全空间问题可行。第一类支撑在零，故 \(q_{1,\varepsilon}\) 的成本为零；第二类成本为 \((1+\varepsilon)2/15\)。弱对偶给下界 \(2/15\)，而令 \(\varepsilon\downarrow0\) 给匹配上界，因此下确界正是 \(2/15\)。

最后，第一类的强迫仿射支撑是 \(S_1=\{0\}\)，第二类为 \(S_2=\mathbb R\)。面约化后，第一类非负约束只在 \(\{0\}\) 上检查，共同子集约束也只在 \(S_1\cap S_2=\{0\}\) 上检查。取 \(q_1=0\)、\(q_2(x)=\frac4{25}(x-5/2)^2\)，即满足约化约束，并以成本 \(2/15\) 达到最优。证毕。

此例区分三件事：最坏真实分布存在、最优约化对偶存在、未约化全空间对偶存在。前两者在本例成立，第三者不成立。它直接说明不能从最坏分布已达到，推断未经处理的全空间对偶也达到。


### 6.3. 多类仿射支撑的单点相交

**定理 6.12（所有仿射支撑共一个交点）。** 沿用第 1 节的先验 \(\pi_i\)、均值 \(m_i\) 和协方差 \(\Sigma_i\)。记 \(E_i=m_i+\operatorname{im}\Sigma_i\)，假设任意不同的 \(i,j\) 都满足 \(E_i\cap E_j=\{a\}\)。置
\[
 d_i^2=(a-m_i)^\mathsf T\Sigma_i^\dagger(a-m_i),
 \qquad b_i=\pi_i/(1+d_i^2).
\]
则所有满足这些二矩的类别分布中，Bayes 错误率的上确界精确为 \(\sum_i b_i-\max_i b_i\)。这是定理 3.1 在该几何族的闭式。

**证明。** 各分布几乎处处位于自己的 \(E_i\)，除 \(a\) 外各类完全可分。在 \(a\) 的概率为 \(t<1\) 时，从分布中扣去该原子，剩余条件分布的协方差半正定要求
\[
        \Sigma_i-\frac{t}{1-t}(a-m_i)(a-m_i)^\mathsf T\succeq0 .
\]
在其像上白化，得到 \(t\le1/(1+d_i^2)\)。反之对每个严格小于此界的 \(t\)，该矩阵合法，剩余归一化后的均值与协方差可由有限支撑的对称点或退化高斯实现。因此可以制成质量至少为 \(t\) 的原子并逼近界。当 \(t=1\) 时必为点质量，所以只有确定性类别在此分支，且其支撑点正是 \(a\)。

在交点的错误质量恰为所有 \(\pi_i t_i\) 之和减去其中最大者，这个函数对每个坐标单调且连续。边缘可以独立选择，逐类取上确界便得公式。当 \(m_i=a\) 且 \(\Sigma_i\ne0\) 时单类的概率一只能逼近；某类是否影响总体的达到性还取决于最大项。一般多个交点时需要协调同一类别的矩预算，此闭式不直接适用。

## 7. 不达到、最低风险与可达区间

### 7.1 最优值存在而最坏分布不存在

若所有先验均为 \(1/K\)，所有均值相同而协方差不全相同，则
\[
\mathcal B^*=1-\frac1K
\tag{50}
\]
但没有真实分布组达到。证明：对任意 \(0<\lambda<1\)，各分布取质量 \(1-\lambda\) 的共同均值原子，以及质量 \(\lambda\)、协方差放大 \(1/\lambda\) 的余部，风险至少 \((1-\lambda)(1-1/K)\)。普遍上界给出 (50)。若达到普遍上界，\(\nu\)-几乎处处 \(\max_i f_i=1/K\) 且 \(\sum_i f_i=1\)，故所有加权测度相同，所有协方差必须相同，矛盾。若协方差全相同，选择所有分布相同即达到。

### 7.2 多维二矩的精确最小值

记 \(J_0=\{i:\Sigma_i=0\}\)，\(F_0=\{m_i:i\in J_0\}\)。零协方差迫使第 \(i\) 类分布为 \(\delta_{m_i}\)。令
\[
b_i(x)=
\begin{cases}
\pi_i,&i\in J_0,\ m_i=x,\\
0,&\text{其他情形}.
\end{cases}
\]

**定理 7.1。** 在任意维二矩模型中，最小 Bayes 错误率由有限原子分布达到，且
\[
\boxed{\mathcal B_{\min}
=\sum_{x\in F_0}\left(\sum_i b_i(x)-\max_i b_i(x)\right).}
\]
所有非零协方差类别可以分别用 \(\operatorname{rank}\Sigma_i+1\) 个原子实现，使其彼此支撑不交并避开 \(F_0\)。

**证明。** 先证明非零协方差的数据能避开任意给定有限集合 \(F\)。设 \(r=\operatorname{rank}\Sigma\ge1\)，取满列秩 \(L\in\mathbb R^{d\times r}\) 使 \(\Sigma=LL^\mathsf T\)。只需在 \(\mathbb R^r\) 中构造均值零、协方差 \(I_r\) 的有限分布，避开有限集
\[
\widetilde F=\{z:m+Lz\in F\}.
\]
它有限，因为 \(L\) 单射。选严格正权重 \(w_1,\ldots,w_{r+1}\)，和为一，并令每个权重避开有限集
\[
\left\{\frac1{1+\|z\|^2}:z\in\widetilde F\right\}.
\]
这样的权重存在：正权重单纯形维数至少一，有限个坐标超平面不能覆盖其相对内部；也可取前 \(r\) 个权重均为 \(a\)、最后一个为 \(1-ra\)，在 \(0< a<1/r\) 中排除有限个参数。

令 \(s=(\sqrt{w_1},\ldots,\sqrt{w_{r+1}})^\mathsf T\)，取行向量组成 \(s^\perp\) 标准正交基的矩阵 \(U\)。于是 \(UU^\mathsf T=I_r\)、\(U^\mathsf TU=I-ss^\mathsf T\)、\(Us=0\)。在
\[
z_j=\frac{Ue_j}{\sqrt{w_j}}
\]
放置质量 \(w_j\)。直接相加得
\[
\sum_jw_jz_j=0,\qquad
\sum_jw_jz_jz_j^\mathsf T=I_r,\qquad
\|z_j\|^2=\frac{1-w_j}{w_j}.
\]
最后一个恒等式及权重选择保证 \(z_j\notin\widetilde F\)。这些点互异：若 \(j\ne k\)，则
\(\langle z_j,z_k\rangle=-1\)，不可能有 \(z_j=z_k\)。映回 \(m+Lz_j\) 即得所需 \(r+1\) 原子。

逐类应用该构造，每次避开 \(F_0\) 和此前各类已选的全部原子，得到所述同时分离的表示。它的 Bayes 风险正好为公式右端。

对于任意其他允许分布组，在每个 \(x\in F_0\) 上的类别质量至少是 \(b_i(x)\)。非负函数 \(g(c)=\sum_i c_i-\max_i c_i\) 逐坐标单调，因为 \(u_i\ge0\) 时
\[
\max_i(c_i+u_i)\le\max_i c_i+\sum_i u_i.
\]
故这些固定原子的风险已至少为右端；其他位置的风险非负。这证明下界与达到。证毕。

表示构造只使用标准协方差分解和加权单纯形。定理的内容是该构造对当前分类模型强迫重叠的完整描述，不把谱分解或原子表示工具声明为新方法。

**推论 7.2。** 任意维二矩模型的所有可达 Bayes 风险构成从 \(\mathcal B_{\min}\) 到 \(\Phi\) 的区间：下端总包含；上端包含当且仅当定理 3.2（等价地定理 3.3）判定达到。若两端相等，则为一个实际可达的单点。

**证明。** 在两个允许分布组间用同一参数作逐类凸混合，全部原矩保持不变。对加权测度组 \(\mu,\widetilde\mu\)，用共同支配测度及最大值的 Lipschitz 不等式得
\[
|\mathcal B(\mu)-\mathcal B(\widetilde\mu)|
\le\sum_i\|\mu_i-\widetilde\mu_i\|_{\mathrm{TV,norm}}.
\]
故混合路径上的风险连续。从已达到的最小值与任意超过所需中间值的近最坏组之间混合，介值定理给出全部中间值；端点由相应定理决定。证毕。

### 7.3 从二矩到任意有限阶一维矩

二矩模型中非零协方差类别都可移动其有限支撑；高阶矩则可能迫使有多个原子的唯一分布。下一节确定这种强迫重叠的完整一维版本，允许各类别的矩阶数不同。其 Jacobi 表示和可避有限集性质属于经典矩理论 [S17]；自含证明用于明确应用的量词与奇异边界。


## 8. 一维有限阶矩的精确风险极值

第 8.1–8.4 节允许各类的阶数 \(n_i\ge0\) 不同。给定
\[
y^{(i)}=(1,y^{(i)}_1,\ldots,y^{(i)}_{n_i}),
\]
并**假定它可由概率测度实现**，该测度的相应绝对矩有限。设
\[
r_i=\lfloor n_i/2\rfloor,\qquad
H_i=(y^{(i)}_{a+b})_{a,b=0}^{r_i}\succeq0.
\tag{51}
\]
把 \(H_i\) 奇异的类别组成集合 \(\mathcal R\)。

### 引理 8.1：奇异数据强迫唯一有限支撑

如果可实现的 \(H_r(y)\) 奇异，则整个给定矩向量只有一个表示概率测度 \(Q\)，且至多有 \(r\) 个原子。

**证明。** 取非零核向量 \(c=(c_0,\ldots,c_r)\)，令
\(p(x)=\sum_{a=0}^r c_ax^a\)。对每个表示测度 \(P\)，
\[
\int p(x)^2\,dP(x)=c^\mathsf TH_rc=0.
\]
非负性强迫 \(P\) 集中在 \(p\) 的实零点集合，该集合至多有 \(r\) 个点。设零点为 \(z_1,\ldots,z_s\)。每个 Lagrange 插值多项式
\[
\ell_j(x)=\prod_{k\ne j}\frac{x-z_k}{z_j-z_k}
\]
的次数为 \(s-1\le r-1\)，故给定矩已确定
\(P(\{z_j\})=\int\ell_j\,dP\)。所有权重唯一；可实现性保证这些权重构成所需概率测度。实际正权原子可以少于全部实根。\(r=0\) 时 \(H_0=[1]\)，不可能奇异。证毕。

### 引理 8.2：正定数据可避开任意有限集合

如果 \(H_r(y)\succ0\)，则对任意有限 \(F\subset\mathbb R\)：

- 当给定阶数为 \(2r\) 时，有 \(r+1\) 个正权原子的表示测度，支撑避开 \(F\)；
- 当给定阶数为 \(2r+1\) 时，有 \(r+2\) 个正权原子的表示测度，支撑避开 \(F\)。

偶数阶表示性质由经典矩理论 [S17, Theorem 9.7(i)–(iii)] 给出；奇数阶避集性质由下述正定扩展归约推出，不把它当作该定理直接陈述的结论。

**偶数阶证明。** \(r=0\) 时取任意 \(t\notin F\) 的点质量。设 \(r\ge1\)。对次数不超过 \(2r\) 的多项式定义 \(L(x^j)=y_j\)。在 \(V_r=\mathbb R[x]_{\le r}\) 上，
\(\langle f,g\rangle=L(fg)\) 是内积。选正首项系数的 Gram–Schmidt 正交归一化给出 \(p_0=1,p_1,\ldots,p_r\)，其中 \(\deg p_j=j\)。

若 \(\kappa_j>0\) 是 \(p_j\) 的首项系数，定义
\[
\alpha_j=\langle xp_j,p_j\rangle,\quad
\beta_j=\langle xp_j,p_{j+1}\rangle
=\kappa_j/\kappa_{j+1}>0,\quad 0\le j< r.
\tag{52}
\]
所用乘积次数均不超过 \(2r\)。正交性给出三项递推
\[
xp_j=\beta_{j-1}p_{j-1}+\alpha_jp_j+\beta_jp_{j+1}
\quad(j< r),
\tag{53}
\]
省去负下标项。对 \(k< j-1\)，
\(\langle xp_j,p_k\rangle=\langle p_j,xp_k\rangle=0\)，因此确无其他项。

在该正交归一基下取对称三对角算子 \(T_t\)，对角线为
\(\alpha_0,\ldots,\alpha_{r-1},t\)，相邻非对角线为
\(\beta_0,\ldots,\beta_{r-1}\)。最后的实数 \(t\) 自由。由式 (53)，
\[
T_tf=xf\quad(f\in V_{r-1}),\qquad
T_t^j1=x^j\quad(0\le j\le r).
\]
对 \(0\le\ell\le2r\)，取 \(a,b\le r,a+b=\ell\)，自伴性给出
\[
\langle1,T_t^\ell1\rangle
=\langle T_t^a1,T_t^b1\rangle
=L(x^{a+b})=y_\ell.
\tag{54}
\]

谱定理给出实特征值 \(\xi_j\) 及单位正交特征向量 \(u_j\)。因为所有 \(\beta_j>0\)，每个特征向量的首坐标非零，否则逐行递推会令整个向量为零；首坐标也唯一决定其余坐标，故每个特征空间一维，特征值互异。因此
\[
P_t=\sum_{j=1}^{r+1}|\langle e_0,u_j\rangle|^2\delta_{\xi_j}
\tag{55}
\]
有 \(r+1\) 个正权原子，权重和为一，并由式 (54) 匹配全部给定矩。

最后证明能避开 \(F\)。设 \(D_k(z)\) 是前 \(k\times k\) 主块的特征多项式，\(D_0=1\)、\(D_1(z)=z-\alpha_0\)。对 \(0\le k\le r\) 它不依赖 \(t\)，且在 \(1\le k< r\) 时
\[
D_{k+1}(z)=(z-\alpha_k)D_k(z)-\beta_{k-1}^2D_{k-1}(z).
\]
相邻 \(D_k,D_{k-1}\) 无公共零点，否则递推将公共零点传回 \(D_0=1\)。完整矩阵满足
\[
\det(zI-T_t)=(z-t)D_r(z)-\beta_{r-1}^2D_{r-1}(z).
\tag{56}
\]
固定一个 \(z\)：若 \(D_r(z)\ne0\)，仅一个 \(t\) 使式 (56) 为零；若 \(D_r(z)=0\)，则没有这样的 \(t\)。有限禁集最多排除有限个参数，取其外的 \(t\) 即得结论。

**奇数阶证明。** 置
\[
a=(y_{r+1},\ldots,y_{2r+1})^\mathsf T.
\]
选择 \(y_{2r+2}>a^\mathsf TH_r^{-1}a\)，Schur 补保证扩展后的
\[
H_{r+1}=
\begin{pmatrix}H_r&a\\a^\mathsf T&y_{2r+2}\end{pmatrix}\succ0.
\]
对扩展的偶数阶数据用刚证明的构造，得到 \(r+2\) 个原子，匹配原来的全部奇数阶数据并避开 \(F\)。这包括仅给均值的 \(r=0\) 情形。证毕。

### 定理 8.3：有限阶一维矩的最小 Bayes 错误率

对每个 \(i\in\mathcal R\)，以 \(Q_i\) 记引理 8.1 给出的唯一测度，置
\[
F_{\mathcal R}=\bigcup_{i\in\mathcal R}\operatorname{supp}Q_i,\qquad
a_i(x)=
\begin{cases}
\pi_iQ_i(\{x\}),&i\in\mathcal R,\\
0,&i\notin\mathcal R.
\end{cases}
\]
则
\[
\boxed{
\min_{P_i\text{ 表示 }y^{(i)}}\mathcal B(P_1,\ldots,P_K)
=\sum_{x\in F_{\mathcal R}}
\left(\sum_i a_i(x)-\max_i a_i(x)\right).
}
\tag{57}
\]
最小值由有限原子分布组达到。特别地，所有 \(H_i\) 正定时，最小值为零；一般情形下零错误率可达当且仅当刚性类别的唯一测度两两没有共同正权原子。

**证明。** 函数 \(g(b)=\sum_i b_i-\max_i b_i\) 在非负正交象限中逐坐标单调，因为对 \(c_i\ge0\)，
\(\max_i(b_i+c_i)\le\max_i b_i+\sum_i c_i\)。
在每个强迫原子 \(x\)，真实各类质量至少包含 \(a_i(x)\)，因此该原子的 Bayes 风险贡献至少为式 (57) 的相应项。其余位置的风险非负，给出下界。

保持所有刚性类别不变。逐个处理灵活类别，每次把 \(F_{\mathcal R}\) 和此前全部已选有限支撑作为禁集，应用引理 8.2。最后所有灵活类支撑两两不交，并避开全部强迫原子；所以只有式 (57) 的强迫重叠产生错误，达到下界。证毕。

可实现性在此不可删除。我们没有把任意奇异 PSD Hankel 阵误当作完整截断矩向量的可实现条件。本定理也没有处理给定紧区间、半轴或更高维高阶矩支持限制。

### 推论 8.4：一维二矩的完整风险区间

对一维二矩输入，用式 (57) 得到实际达到的最小值 \(B_{\min}\)，用定理 3.1 得到上确界 \(\Phi\)。所有
\(B_{\min}\le b<\Phi\) 均可实现；端点 \(\Phi\) 是否可实现恰由定理 3.2 判定。如果 \(B_{\min}=\Phi\)，该单点实际达到。

**证明。** 对所需的 \(b<\Phi\)，由上确界定义选择风险大于 \(b\) 的允许分布组，再将它与达到最小值的分布组作共同参数的凸混合。每类矩保持不变。对两个加权测度组，
\[
|\mathcal B(\mu)-\mathcal B(\widetilde\mu)|
\le\sum_i\|\mu_i-\widetilde\mu_i\|_{\mathrm{TV,norm}},
\]
这里右侧是有符号测度全变差范数。以共同支配测度写密度并用
\(|\max a_i-\max b_i|\le\sum_i|a_i-b_i|\) 即得。混合路径因而连续，介值定理给出所需风险。证毕。

### 8.5. 一维截断矩的最坏风险与奇数阶删阶

**定理 8.5（统一截断阶的最大风险）。** 给定 \(K\ge2\) 个一维类别，已知正先验和各类从 0 至 \(m\) 阶的精确可实现矩，允许无界支撑、原子和奇异数据，矩均按绝对可积理解。用加权测度 \(\mu_i=\pi_i P_i\) 的矩向量 \(y_i\) 作输入，\(y_{i0}=\pi_i\)。下面给出最大 Bayes 错误率上确界的一次有限 SDP。特别地，若 \(m=2r+1\)，**删去所有类别的最高一个奇数阶矩不会改变最坏错误率的上确界**。可达性却可以改变。与第 8.3 节的最小值相对，本定理求上确界，并仍在实线上容许未指定的无界支撑。

#### 共享矩规划

写 \(r=\lfloor m/2\rfloor\)，\(v(x)=(1,x,\dots,x^{2r})\)，\(H(z)=(z_{a+b})_{0\le a,b\le r}\)。在本段先保留各输入的前 \(2r\) 阶。若 \(H(y_i)\) 奇异，选一个非零核向量，视为次数不大于 \(r\) 的多项式 \(q_i\)。该类必在 \(q_i\) 的有限实零点上，因为 \(\int q_i^2\,d\mu_i=0\)。解有限 Vandermonde 等式后删除零权点，得到其唯一支撑 \(E_i\) 和各点质量。余类 \(H(y_i)\succ0\) 记 \(E_i=\mathbb R\)。

为每个非空类别子集 \(S\) 引入一个 \(2r+1\) 维公共向量 \(z_S\)。设 \(E_S=\bigcap_{i\in S}E_i\)。若 \(E_S=\mathbb R\)，施加 \(H(z_S)\succeq0\)。否则要求 \(z_S=\sum_{x\in E_S} b_{Sx}v(x),\ b_{Sx}\ge0\)，允许交集为空时取零。求解
\[
 \max\sum_S(|S|-1)z_{S0}\qquad
 \sum_{S\ni i} z_S=y_i^{[0:2r]} \quad(i=1,\dots,K).
\]
该最大值达到，且恰为给定全部 \(m\) 阶矩的最坏 Bayes 错误率上确界。对每个 \(0<\lambda<1\)，存在真实有限支撑类别分布，风险至少为规划最优值的 \(1-\lambda\) 倍。该 SDP 有至多 \(2^K-1\) 个共享块，每个 Hankel 约束的矩阵阶数为 \(r+1\)。

#### 证明

用引理 2.2 的逐点密度层分解，把真实类别测度分解成共同测度 \(\nu_S\)，每一类的加和为 \(\mu_i\)，Bayes error 恰给目标式。每个共同层都支撑在其 \(E_S\) 上；其偶阶截断矩满足相应约束。因此规划是上界。反向从任意共享测度重构各类时同一引理给 Bayes error 至少为共享层的目标。

规划存在仅使用单类块的可行解。所有 \(H(z_S)\) 半正定，且 \(H(z_S)\preceq H(y_i)\) 对 \(i\in S\) 成立，故各向量的全部分量有界；有限交集的权也被其总质量所界。故可行域闭且紧。取一个最优解，缩放全部块为 \(1-\lambda\) 倍，并将 \(\lambda y_i\) 的偶阶截断加回各单类块。目标缩为 \(1-\lambda\) 倍，每个灵活单类的矩阵现在严格正定。含刚性类的所有共享块已是有限测度。仅含灵活类别的每个多类共享块增加 \(\varepsilon v_*\)，其中 \(v_*\) 是任一严格正定的真实截断矩向量（例如在 \(r+1\) 个不同点均匀分布）。从其每个所属类别的单类块扣回同一增量。取统一的充分小 \(\varepsilon>0\)，使所有灵活单类矩阵仍严格正定；刚性单类丝毫不变。所有非有限交集的多类块遂也严格正定。新增共享质量只会提高目标。允许零共享块保持零也可。

所用经典截断 Hamburger 事实是：实线上的次数 \(2r\) 线性泛函若 \(H\succ0\)，可任选实数作为第 \(2r+1\) 阶矩，并能同时由一个有限正测度实现。为核对，用次数 \(r\) 多项式空间中的矩内积定义乘法的压缩算子 \(J\)，其双线性型为 \(\langle Jp,q\rangle=L(xpq)\)，其中唯一新用到的矩就是任意指定的第 \(2r+1\) 阶。\(J\) 自伴，对次数小于 \(r\) 的 \(p\) 有 \(Jp=xp\)，因此 \(J^j1=x^j\ (0\le j\le r)\)。谱测度（向量 1，无须单位范数）给出前 \(2r\) 阶的全部内积，也给出 \(L(x^{2r+1})=\langle J J^r1,J^r1\rangle\)。支撑至多 \(r+1\) 个点。这也覆盖 \(r=0\)。单纯半正定的块不一定真实可实现，前段严格化正为避免该障碍。

先把多类块实现成有限真实测度；灵活块可任选最高奇矩，例如零。刚性各类的层和由其偶阶矩已强迫等于唯一测度：对象至多 \(r\) 个点，前 \(r\) 个矩唯一确定点质量。所以刚性类亦自动满足输入的奇数阶。对每个灵活单类块，用上段事实指定它的奇数阶为该类别目标奇数阶减去所有相应已分配的共享奇矩。各加和就有精确的全部输入矩。若输入只到偶数阶，自由选择即可。引理 2.2 的反向层不等式给出的风险至少为缩放后的目标。令 \(\lambda\downarrow0\) 完成证明。

#### 奇数阶改变达到性的例子

取等先验两类，二者均值零、方差一。两个类可同用对称的 \(\pm1\) 分布，因此二阶时 \(1/2\) 可达到。现指定三阶矩分别为 0 和 \(3/2\)。后者可由 \(-1/2,2\) 上质量 \(4/5,1/5\) 的分布实现。逐项核算其一、二、三阶矩为 \(0,1,3/2\)。由定理，上确界仍为 \(1/2\)。若实际达到，等先验两测度必须相同，与三阶矩不同矛盾。这个退化说明简单把半正定块当作有有限奇矩的真实分布会得错结论。

当 \(m=0\) 或 \(1\) 时，规划只固定每类总质量。以嵌套的公共层达到 \(1-\max_i\pi_i\)，例如将各类表示成同一单位线段上长度 \(\pi_i\) 的初始段质量，再按层宽取 \(z_{S0}\)。反向界由始终猜先验最大的类给出。偶阶 \(m=0\) 的实际风险可通过所有类共享一个点达到。

[FG12] 第 III 节定理 III.1 使用前两矩的单共点下界，引理 III.2 将一维共点下界扩展至任意阶。[L26] v4 式 (10) 的有限层在二类时对应此类共享 PSD 松弛，其定理 3.4 针对两个已给定的有限原子测度。本文的精确性针对所有给定有限矩的分布组，证明一个输入阶数的有限松弛已足够，且严格化后能恢复刚性与灵活支撑混合的全部输入奇矩。[Frigyik–Gupta §III](https://arxiv.org/html/1105.2952v3) · [Lasserre 式 (10) 与定理 3.4](https://arxiv.org/pdf/2401.01086v4)

## 9. 单纯形多类极值族与三重重叠的严格必要性

### 9.1 任意类别数的有理极值族

固定 \(K\ge2\)、\(d=K-1\)，令
\[
c_1=0,\quad c_{j+1}=e_j\ (1\le j\le K-1),
\qquad G=I+\mathbf1\mathbf1^\mathsf T\succ0.
\tag{58}
\]
任意两个不同中心的平方 \(G\)-距离均为 2。对每个非空 \(S\subseteq[K]\)，令
\[
c_S=|S|^{-1}\sum_{i\in S}c_i.
\tag{59}
\]

**引理 9.1（所有子集的同一个平方恒等式）。** 若 \(q_i(x)=\|x-c_i\|_G^2\)，则
\[
\boxed{\sum_{i\in S}q_i(x)-(|S|-1)
=|S|\|x-c_S\|_G^2.}
\tag{60}
\]

**证明。** 平方展开和 \(\sum_{i\in S}(c_i-c_S)=0\) 给出
\[
\sum_{i\in S}\|x-c_i\|_G^2
=|S|\|x-c_S\|_G^2+\sum_{i\in S}\|c_i-c_S\|_G^2.
\]
后一项等于
\[
\frac1{|S|}\sum_{\{i,j\}\subseteq S}\|c_i-c_j\|_G^2
=\frac1{|S|}\binom{|S|}{2}\,2=|S|-1.
\]
证毕。

选择任意非负质量 \(a_S\)，满足
\[
\sum_{S\ne\varnothing}|S|a_S=1,
\qquad \pi_i:=\sum_{S\ni i}a_S>0.
\tag{61}
\]
定义
\[
\mu_i=\sum_{S\ni i}a_S\delta_{c_S},
\qquad
A_i=\sum_{S\ni i}a_Sv(c_S)v(c_S)^\mathsf T.
\tag{62}
\]
从 \(A_i\) 读出先验、均值及协方差，作为固定输入矩。

**定理 9.2（全部子集规模同时出现的精确最坏分布）。** 对式 (62) 的矩输入，
\[
\boxed{\mathcal B^*=\sum_{S\ne\varnothing}(|S|-1)a_S.}
\tag{63}
\]
式 (62) 的有限原子分布达到该值，且 \(q_i\) 给出成本相同的全空间二次对偶证书。结论允许不等先验、不等子集质量及零子集质量，只须各先验为正。

**证明。** 单纯形重心的重心坐标是 \(\mathbf1_S/|S|\)，因此不同非空子集对应不同点。在点 \(c_S\)，恰有属于 \(S\) 的各类分别具有相同加权质量 \(a_S\)。该点的 Bayes 错误为 \((|S|-1)a_S\)，求和得到 (63) 的下界。

为证对所有相同矩的分布均成立的上界，先证明任意非负数 \(f_i\) 都满足
\[
\sum_i q_i(x)f_i\ge\sum_i f_i-\max_i f_i.
\tag{64}
\]
将 \(f_i\) 按非增序排列为 \(f_{(1)}\ge\cdots\ge f_{(K)}\ge f_{(K+1)}=0\)，令 \(S_r\) 是前 \(r\) 个指标。把每个 \(f_i\) 分解成这些上层集上的差 \(f_{(r)}-f_{(r+1)}\)，然后用 (60) 给出的 \(\sum_{i\in S_r}q_i\ge r-1\)，即可得到 (64)。积分后得到风险不超过 \(\sum_i\int q_i\,d\mu_i\)，而此成本只依赖给定二阶矩。

在构造分布上，由 (60) 在 \(c_S\) 取等号，成本为
\[
\sum_Sa_S\sum_{i\in S}q_i(c_S)
=\sum_S(|S|-1)a_S.
\]
因此上、下界匹配。证毕。

特别地，取所有非空子集质量均为 \(1/(K2^{K-1})\)，则各先验为 \(1/K\)，最坏错误率为
\[
\boxed{\mathcal B^*=1-\frac{2^K-1}{K2^{K-1}}.}
\tag{65}
\]
这里既有 pair 重叠，也有所有更高阶重叠；这不是把全部类别设置为同一分布。

### 9.2 三类七原子的全部参数

取 \(K=3\)，每个非空子集质量为 \(1/12\)。七个点为
\[
(0,0),(1,0),(0,1),
(1/2,0),(0,1/2),(1/2,1/2),(1/3,1/3).
\tag{66}
\]
各类先验均为 \(1/3\)，其均值是
\[
m_1=(5/24,5/24),\quad
m_2=(7/12,5/24),\quad
m_3=(5/24,7/12),
\]
协方差为
\[
\Sigma_1=\begin{pmatrix}3/64&-1/64\\-1/64&3/64\end{pmatrix},
\quad
\Sigma_2=\begin{pmatrix}1/16&-1/32\\-1/32&3/64\end{pmatrix},
\quad
\Sigma_3=\begin{pmatrix}3/64&-1/32\\-1/32&1/16\end{pmatrix}.
\tag{67}
\]
三者均正定。加权矩矩阵为
\[
A_1=\begin{pmatrix}
1/3&5/72&5/72\\
5/72&13/432&1/108\\
5/72&1/108&13/432
\end{pmatrix},
\]
\[
A_2=\begin{pmatrix}
1/3&7/36&5/72\\
7/36&29/216&13/432\\
5/72&13/432&13/432
\end{pmatrix},\qquad
A_3=\begin{pmatrix}
1/3&5/72&7/36\\
5/72&13/432&13/432\\
7/36&13/432&29/216
\end{pmatrix}.
\tag{68}
\]
三个 pair 块贡献 \(3/12\)，triple 块贡献 \(2/12\)，所以
\[
\boxed{\mathcal B^*=5/12.}\tag{69}
\]

### 9.3 任意最优 PSD 分解都需要三重块

考虑满足 \(X_S\succeq0\)、\(\sum_{S\ni i}X_S=A_i\) 的子集块分解，目标为 \(\sum_S(|S|-1)(X_S)_{00}\)。令 \(Y_i\) 是 \(q_i(x)=\|x-c_i\|_G^2\) 的齐次矩阵，即
\[
Y_i=\begin{pmatrix}
c_i^\mathsf TGc_i&-c_i^\mathsf TG\\
-Gc_i&G
\end{pmatrix}.
\]
由 (60)，子集 slack
\[
H_S:=\sum_{i\in S}Y_i-(|S|-1)e_0e_0^\mathsf T
=|S|\begin{pmatrix}
c_S^\mathsf TGc_S&-c_S^\mathsf TG\\
-Gc_S&G
\end{pmatrix}
\tag{70}
\]
半正定，其核恰为 \(\operatorname{span}\{v(c_S)\}\)。

**命题 9.3。** 对矩输入 (68)，任何目标等于 \(5/12\) 的可行子集 PSD 分解均满足
\[
(X_{\{1,2,3\}})_{00}=1/12.
\tag{71}
\]

**证明。** 对最优分解，primal–dual 差为
\[
0=\sum_S\langle H_S,X_S\rangle.
\]
每个配对项非负，故都为零。若 \(H,X\succeq0\) 且 \(\operatorname{tr}(HX)=0\)，则 \(H^{1/2}XH^{1/2}\succeq0\) 且迹为零，所以它为零；由平方因子得 \(\operatorname{Ran}X\subseteq\ker H\)。因此每个最优块都具有形式
\[
X_S=b_Sv(c_S)v(c_S)^\mathsf T,
\qquad b_S\ge0.
\tag{72}
\]
对所有包含类别 1 的 singleton 和 pair 重心，坐标乘积 \(xy\) 都等于零；对 triple 重心则等于 \(1/9\)。类别 1 的加权二阶交叉矩由 (68) 为 \(\int xy\,d\mu_1=1/108\)，所以矩等式强迫
\[
b_{123}/9=1/108,
\qquad b_{123}=1/12.
\]
证毕。

这不仅排除了某个特定 pair 分解，而是排除了所有删去 triple 块却仍声称达到 \(5/12\) 的可行分解。

### 9.4 Pair-only 规划的显式严格上界

现在删除 triple 块，仅保留 singleton 和 pair，并保持同一输入矩 (68)。其对偶只要求各个二次式非负、每两个之和至少为 1。

令重心坐标 \(p_1=1-x-y,p_2=x,p_3=y\)，定义
\[
\widetilde q_i
=\sum_{j=1}^3p_j^2-\frac14p_i^2-
\frac{13}{8}p_i+\frac{281}{320}.
\tag{73}
\]
这里 \(p_i\) 不限制非负；所有约束均在整个 \(\mathbb R^2\) 上检查。

**命题 9.4。** Pair-only 规划的最优值至多为
\[
\boxed{\frac{1189}{2880}=\frac5{12}-\frac{11}{2880}.}
\tag{74}
\]
因此删除 triple 块会造成至少 \(11/2880\) 的严格低估。式 (74) 只声明上界，不声明它是 pair-only 的精确最优值。

**证明。** 利用 \(p_1+p_2+p_3=1\)，对两两不同的 \(i,j,k\) 直接配方：
\[
\widetilde q_i
=\frac54\left(p_i-\frac{21}{20}\right)^2
+\frac12(p_j-p_k)^2\ge0,
\tag{75}
\]
\[
\widetilde q_i+\widetilde q_j-1
=\frac{23}{8}\left(p_i+p_j-\frac{45}{46}\right)^2
+\frac78(p_i-p_j)^2+\frac9{1840}>0.
\tag{76}
\]
所以它们给出全空间可行的 pair-only 对偶。由 (68)，或直接在七个原子上求和，有
\[
\sum_i\int\left(\sum_jp_j^2\right)d\mu_i=\frac7{12},
\qquad
\sum_i\int p_i^2\,d\mu_i=\frac{29}{72},
\qquad
\sum_i\int p_i\,d\mu_i=\frac7{12}.
\]
总类别质量为一，故该对偶成本为
\[
\frac7{12}-\frac14\frac{29}{72}
-\frac{13}{8}\frac7{12}+\frac{281}{320}
=\frac{1189}{2880}.
\]
弱对偶给出所需上界。最后，\(\widetilde q_i\) 不能被误用于 full 问题：在 triple 重心，
\[
\sum_i\widetilde q_i-2=-71/960<0.
\]
它恰好缺少 full 问题的三重约束。证毕。


## 10. 已知工具、研究增量和证据范围

式 (P) 与既有矩方法、子集对偶有明确亲缘关系。我们不宣称首次使用子集公共层、PSD 矩约束、强对偶、谱分解或正交多项式。本文提出并证明的组合是：对于精确的无界二矩模糊集，(P) 不只是上界；全部奇异输入亦有保持原矩的真实有限原子近最优构造、精确达到条件以及达到的 minimax 分类规则。二类几何结论给出一般协方差方向、非等先验的完整边界和真实达到分类；多维二矩与一维全阶的最小值受强迫原子重叠限制。第 8.5 节的最大上确界有任意阶的精确 SDP，并分离最高奇矩的值与达到性作用。有限块删除解决真实测度的达到判定；多项式原子证书属于经典压缩工具的应用。三类严格分离和未约化对偶不达到例分别证明高阶共同重叠、奇异面处理的实际必要性，不能被当作一般复杂度下界。

查新结论只针对来源清单中的实际检索范围。没有通过“未搜到”证明全球优先权。代码中的精确有限实例用于检验具体等式、边界和证书；它们不替代上述任意维、任意类别数的证明。

## 参考文献

1. **[FG12]** B. A. Frigyik, M. R. Gupta. Bounds on the Bayes Error Given Moments. IEEE Transactions on Information Theory 58(6), 3606–3612, 2012. DOI: [10.1109/TIT.2012.2187634](https://doi.org/10.1109/TIT.2012.2187634). [作者最终稿](https://www.mayagupta.org/publications/FrigyikGuptaBoundsOntheBayesErrorIEEETransInfoTheory2012.pdf).
2. **[N22]** T. Nishiyama. Lower Bounds for the Total Variation Distance Given Means and Variances of Distributions. [arXiv:2212.05820v2](https://arxiv.org/abs/2212.05820v2), 2022. 定理 1 与命题 1。
3. **[L26]** J. B. Lasserre. A hierarchy of convex relaxations for the total variation distance. [arXiv:2401.01086v4](https://arxiv.org/abs/2401.01086v4), 2026-08-26. 这里引用访问时的 v4，不把早期版本日期当作当前版本日期。
4. **[MRG23]** S. Mazuelas, M. Romero, P. Grünwald. Minimax Risk Classifiers with 0–1 Loss. Journal of Machine Learning Research 24(208), 1–48, 2023. [论文](https://jmlr.org/papers/v24/22-0339.html). §2，式 (7)，定理 2。
5. **[S17]** K. Schmüdgen. The Moment Problem. Graduate Texts in Mathematics 277, Springer, 2017. [DOI:10.1007/978-3-319-64546-9](https://doi.org/10.1007/978-3-319-64546-9). Theorem 9.7。
6. **[BV04]** S. Boyd, L. Vandenberghe. Convex Optimization. Cambridge University Press, 2004. §5.9，广义不等式下的 Slater 条件与对偶达到。[作者全文](https://www.seas.ucla.edu/~vandenbe/cvxbook/bv_cvxbook.pdf).


7. **[H04]** K. Huang, H. Yang, I. King, M. R. Lyu, L. Chan. The Minimum Error Minimax Probability Machine. JMLR 5, 1253–1286, 2004. [全文](https://www.jmlr.org/papers/volume5/huang04a/huang04a.pdf). §2.1、§2.5。
8. **[BT06]** C. Bayer, J. Teichmann. The Proof of Tchakaloff’s Theorem. Proceedings of the American Mathematical Society 134(10), 3035–3040, 2006. [作者全文](https://people.math.ethz.ch/~jteichma/tchakaloff120405.pdf). Corollary 2；本文只将其有限函数原子压缩作为经典工具。
9. **[LMT21]** B. F. Lourenço, M. Muramatsu, T. Tsuchiya. Solving SDP Completely with an Interior Point Oracle. Optimization Methods and Software 36(2–3), 425–471, 2021. [arXiv:1507.08065v4](https://arxiv.org/abs/1507.08065v4). [DOI](https://doi.org/10.1080/10556788.2020.1850720)。作为一般面约化与精确 oracle 达到判定的近邻，不将其 SDP 达到对象与本文真实测度达到混同。

10. **[L02]** G. R. G. Lanckriet, L. El Ghaoui, C. Bhattacharyya, M. I. Jordan. A Robust Minimax Approach to Classification. JMLR 3, 555–582, 2002. [全文](https://www.jmlr.org/papers/volume3/lanckriet02a/lanckriet02a.pdf). §2.1、Theorem 2、§2.5；协方差椭球几何与超平面模型。
