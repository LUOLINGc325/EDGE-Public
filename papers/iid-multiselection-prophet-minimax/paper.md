# Effective extremal laws for iid multiselection prophet inequalities

## Abstract

For a known nonnegative iid law of finite positive mean, an online decision maker may accept at most k observations, using the full observed history and independent private randomization. The benchmark is the sum of the largest ell observations. For every fixed pair of positive budgets, we give a certified reconstruction of the sharp asymptotic value and its unique normalized escaped-mean extremal object, a necessary-and-sufficient classification of all moving iid near-extremizers, and the exact exponential-polynomial lower tail of the extremal body. We also prove a distribution-uniform finite-horizon lower transfer with error of order 1/n, a matching upper transfer with explicit error of order log^3(n)/n, and local quantitative contact estimates for arbitrary monotone competitors. At finite horizons, an exact semialgebraic description includes degenerate branches. It yields certified finite-prefix enclosures for the global value, and shows that any strict separation from the asymptotic value has a finite algebraic witness and a finite set of possible worst horizons. The universal equality between the global and asymptotic values remains unresolved.

## 1. Model, original objective, and exact scope

Fix integers \(k\ge2\), \(\ell\ge1\), and \(n\ge\max(k,\ell)\). Let \(X_1,\ldots,X_n\) be iid from a known law \(F\) on \([0,\infty)\) with \(0< E_FX<\infty\). At each arrival a policy may accept the observed value irrevocably, with no recall, and accept at most \(k\) distinct observations in total. Policies may use the complete observed history and independent private randomization; they are not restricted to static thresholds or record values. Put

\[
V_{n,k}(F)=\sup_\pi E_F\sum_{i\text{ accepted}}X_i,
\qquad
P_{n,\ell}(F)=E_F\sum_{i=1}^{\ell}X_{(i)},
\]

where \(X_{(1)}\ge\cdots\ge X_{(n)}\). Our total-reward conventions are

\[
c_n=\inf_F\frac{V_{n,k}(F)}{P_{n,\ell}(F)},\qquad
c_*=\inf_{n\ge\max(k,\ell)}c_n,\qquad
c_\infty=\liminf_{n\to\infty}c_n.
\]

The original average-reward ratios are \(C_{k,\ell}(n)=(\ell/k)c_n\), \(C_{k,\ell}=(\ell/k)c_*\), and \(C^\infty_{k,\ell}=(\ell/k)c_\infty\). The law may depend on \(n,k,\ell\), without any common higher-moment or support bound. The auxiliary results below also hold for \(k=1\), which provides a classical consistency check.

The original objective is an effective sharp characterization for every fixed budget pair, with a proved equivalence to the unrestricted iid optimization and matching iid laws, together with a resolution of whether \(c_*=c_\infty\) always holds. Renaming the original infimum, restating an existing LP, or studying one fixed distribution would not meet that objective. The results here identify the asymptotic object, reconstruct it with certified stopping criteria, and classify every moving iid near-extremal sequence. They do **not** decide the universal all-horizon equality. If strict separation occurs, the finite structural alternative below applies; no instance of strict separation is asserted.

The model excludes nonidentical observations, adversarial arrival order, additional feasibility constraints, learning an unknown law, and fixed-distribution extreme-value asymptotics as a substitute for moving worst-case laws. Earlier nonlinear-system or ODE lower bounds are not assumed to be sharp.

## 2. Principal conclusions and their limits

The Poisson kernel is

\[
p_\ell(r)=e^{-r}\sum_{i=0}^{\ell-1}\frac{r^i}{i!},\qquad
D_\ell(a,v)=a+\int_0^\infty v(r)p_\ell(r)\,dr.
\]

The normalized compact class consists of \(0\le a\le1\), nonincreasing \(0\le v\le1\), and \(D_\ell(a,v)=1\). Its online value \(J_k(a,v)\) is defined by increasing finite-rank Bellman limits. In particular, no integrability or zero-floor condition is imposed on this full class in advance. The structural foundations reproduced below give a unique minimizing pair \((a_*,v_*)\), with value \(c=c_P\), positive \(a_*\), and a continuous, strictly decreasing body. These structural foundations are credited separately from the strengthening results of Parts H, U, R and Q.

**Effective reconstruction.** Given any rational accuracy, Part U returns a certified value interval and a nonempty enclosure of \((a_*,v_*)\) whose diameter in

\[
d((a,v),(b,w))=|a-b|+\int_0^\infty|v-w|p_\ell
\]

is below that accuracy. The stopping test is proved to terminate. The proof uses an explicit uniform truncation bound on the entire compact class, nonexpansive Euler error control, finite nets, and uniqueness. It also gives a computable inverse stability modulus. No polynomial running-time bound or complete practical numerical solver is claimed.

**Original iid classification.** Normalize \(P_{n,\ell}(F_n)=1\) and set \(q_n(r)=F_n^{-1}(1-r/n)\) on \((0,n)\), extended by zero. Then

\[
V_{n,k}(F_n)\longrightarrow c
\quad\Longleftrightarrow\quad
q_n(r)\,dr\ \xrightarrow{\mathrm{vague}}\ a_*\delta_0+v_*(r)\,dr
\]

on \([0,\infty)\). The body converges locally uniformly away from rank zero. For every fixed \(M>v_*(0)\),

\[
n\Pr(X_n>M)\to0,\qquad nE[X_n1_{\{X_n>M\}}]\to a_*>0.
\]

Thus rare values of diverging size carry a fixed positive amount of expected reward in every near-worst sequence. The unrestricted bottom first moment \(nEX_n\) need not converge.

**Exact endpoint laws.** Let \(x_j(t)\) denote the optimal capacity margins, \(\rho_j(t)\) the adjoint occupancy probabilities, \(A_0=a_*+\int v_*\), and \(r_k=\rho_k(0+)\). Part Q proves that these quantities are finite, with \(r_k>0\), and

\[
x_j(t)\sim\frac{A_0}{j k^{j-1}}t^j\left(\log\frac1t\right)^{j-1},
\]

\[
v_*(r)\sim K_{\rm tail}e^{-kr}r^{k\ell-1},\qquad
K_{\rm tail}=\frac{A_0}{k^k}\left(\frac{c}{r_k(\ell-1)!}\right)^k.
\]

It also proves \(v_*'/v_*\to-k\), integrability of all acceptance hazards, and local cube-root contact and affine-approximation bounds for arbitrary monotone candidates. The latter retains two affine coefficients; it is not a global power-rate theorem after normalization. Exact asymptotic equivalence is distinguished from an effective finite-rank relative-error remainder.

**Finite and global values.** For \(n\ge\max(k,\ell+1)\),

\[
(1-\ell/n)c\le c_n\le c+O_{k,\ell}(\log^3 n/n),
\]

where Part U gives the full explicit upper expression. Hence \(c_\infty=c\) is a true limit. Every finite \(c_n\) is real algebraic. The complete finite minimizing-fiber description is asserted for \(\ell< n\); at \(\ell=n\) the statement is the value \(k/n\) and a constant-law witness, without a finite-support classification of every optimizer. If \(m_N=\min_{\max(k,\ell)\le n< N}c_n\), then

\[
\min\{m_N,(1-\ell/N)c\}\le c_*\le\min\{m_N,c\},
\]

with width at most \(\ell c/N\le k/N\). This supplies a convergent global-value mechanism without deciding which side of the equality/strict-separation alternative occurs for every pair.

## 3. Relation to earlier work and proof organization

The Bellman equations, quantile and layer-cake representations, Poissonization, generic finite LP solvability, standard ODE comparison, and real-closed-field quantifier elimination are established methods. MGLP provides the principal single-choice results and multi-choice lower-bound context [MGLP]. The finite optimization and nonlinear-system framework of BPS, including its monotonicity multiplier, is prior [BPS]. Arbitrary-accuracy finite-parameter LP solution is also prior [JMZ]. The diagonal fixed-capacity limit and the public two-unit certificate in [FCL] are not claimed as new here. A historical source record reports an all-horizon analysis for the different record-constrained policy class [RC]. We retain that prior attribution, but the historical original could not be retrieved in this inspection and is not treated as reverified technical evidence.

The finite compactification, reachable-support bound, positive Poisson escape, unique regular extremal body, globally sufficient contact identity, upper-end cusp, and qualitative iid limit from earlier structural work are reproduced in Parts F, P and N1–N6 so that all necessary proofs are present. Independent exact finite slices and earlier numerical certificates are not needed for the results here. The new content is the combination of effective object reconstruction, raw iid iff classification, quantitative and exact tail consequences, and the sharper transfer and finite global alternative. This distinction does not remove any part of the original research objective.

The closest recent kernel and fixed-distribution extreme-value studies have different model restrictions [KERNEL, KM]; they do not justify treating the present moving-law optimization as already solved. The comparison is limited to the versions and sections actually available. The final publisher chapter of [MGLP] and classic full-text priority coverage for Kertz/Saint-Mont were not fully inspected. No exhaustive worldwide priority claim or external refereeing claim is made.

Proofs are organized by dependency. Parts F and P establish finite and Poisson foundations; N1–N5 establish the unique regular body, and N6 records the earlier qualitative transfer. Part H gives the sharper lower transfer and finite structure; U supplies effective uniform approximation; R treats every original iid sequence; Q analyzes endpoint laws and local stability. Equations and subsection numbers are local to their named part. A reference to N4, for example, refers to the complete N4 proof in this manuscript.

## Reader's guide and notation

The mathematical issue is that a sequence of rare, very large rewards can lose its mean under ordinary distributional convergence. The coordinate \(a\) records that lost mean. It is always coupled to the positive-capacity Bellman equations: it is never free income after capacity is exhausted. The body \(v\) describes the nonvanishing range of reward ranks. Part R explains why this two-part object is forced by near-optimality in the original iid problem.

| Symbol | Meaning and convention |
|---|---|
| \(k,\ell\) | Online acceptance budget and prophet benchmark size |
| \(c_n,c_*,c=c_P\) | Finite-horizon, all-horizon and limiting **total-reward** ratios |
| \(C\) | Corresponding average-reward ratio, obtained by multiplying by \(\ell/k\) |
| \(r\) | Rank intensity, with higher rewards at smaller positive ranks |
| \(a,v\) | Unit-time escaped mean and decreasing Poisson body |
| \(B,a\) in finite Parts F/H | Body probability law and escaped mean **per observation**, with normalization \(P_{n,\ell}(B)+na=1\) |
| \(U_j(t),x_j(t)\) | Bellman value and capacity margin \(U_j-U_{j-1}\), at remaining time \(t\) |
| \(q_j(t)\) | Accepted rank length at capacity \(j\) |
| \(\rho_j(t)\) | Probability of \(j\) remaining slots at calendar time \(1-t\) under the baseline policy |
| \(J_k,D_\ell\) | Online and prophet values for a Poisson profile or its compactification |

For the new effective result, read U1–U4 and then R1–R5. For the exact tail law, read Q-A first: it proves hazard integrability before the tail is analyzed, which avoids circular reasoning. Readers interested in the unresolved global question may start with H6–H8; their conclusion is a structural alternative and an approximation mechanism, not a proof of universal equality. The foundational proofs are included because compactness, strict positivity, continuity, and uniqueness each have a separate role.


---

# Finite and Poisson foundations

The following sections collect the finite-horizon and Poisson results used in the subsequent analysis. Labels F1–F3, P and N1–N6 identify these foundations; equation numbers and internal subsection numbers are local to their labelled section.

The finite-horizon statements that use the average-reward convention include the factor ell/k explicitly. The Poisson and transfer statements use total-reward ratios unless stated otherwise. An escaped-mean coordinate contributes only while capacity is positive; the zero-capacity boundary is always zero.

These foundations do not establish equality between the all-horizon iid infimum and the asymptotic constant.

# F1. Strict upper-tail spreading and finite-horizon nonattainment

## 1. Model and statement

Let F be a nonnegative law with finite positive mean. Write V(t,j;F) for the optimal expected sum from at most j irrevocable choices among t iid observations, allowing the full observed history and private randomization. Let P(n,ell;F) be the expected sum of the largest ell observations. Throughout, n >= max(k,ell), k >= 1, and 1 <= ell < n. The normalized ratio is R(n,k,ell;F)=(ell/k)V(n,k;F)/P(n,ell;F).

**Theorem 1 (strict tail spreading).** For every nonconstant F there is another nonnegative finite-mean law F' with the same mean such that

1. V(t,j;F')=V(t,j;F) for every 0 <= t <= n and every j >= 0;
2. P(n,ell;F') > P(n,ell;F) for every 1 <= ell < n.

Consequently no nonconstant F minimizes R(n,k,ell;F). The only possible ordinary-law minimizers are positive constants, which have normalized ratio one. Whenever the infimum is strictly below one, it is not attained by any admissible law.

**Corollary 2 (an explicit parameter range).** For every n >= k >= ell >= 1 with ell < n, the finite-horizon minimax infimum is strictly below one and is not attained. This includes every nontrivial diagonal case k=ell< n. The theorem itself also applies to k< ell, but this corollary does not assert a strict subunit value for all of those triples.

These conclusions concern actual probability laws with finite mean. A limiting law together with escaped first moment is a different object and may attain the compactified optimization problem.

## 2. Capacity concavity and a common threshold bound

Put mu=E X, G(z)=E min(X,z), and psi(z)=E(X-z)_+ for z>=0. The unrestricted Bellman recurrence is

    V(t,j) = V(t-1,j) + psi(V(t-1,j)-V(t-1,j-1)),
    V(0,j)=V(t,0)=0.

It holds for j>t as well: spare capacity makes all nonnegative observations acceptable. Let d(t,j)=V(t,j)-V(t,j-1), and define f(z)=z-G(z). Both f and G are nondecreasing on [0,infinity). For j>=2,

    d(t,j)=f(d(t-1,j))+G(d(t-1,j-1)),

while d(t,1)=f(d(t-1,1))+mu. Starting from the zero row, these formulas prove d(t,1)>=d(t,2)>=...>=0 by induction. For the first pair, use mu>=G(d(t-1,1)); for the other pairs, subtract adjacent formulas and use monotonicity of f and G. All entries are nonnegative because f,G>=0.

Set T=V(n-1,1;F). Then every threshold used to compute V(t,j;F) for t<=n lies in [0,T]: indeed d(t-1,j)<=d(t-1,1)=V(t-1,1)<=T. The last inequality follows either from the recurrence or by ignoring additional observations.

For nonconstant F, T is strictly below ess sup X. If the essential supremum is infinite this is immediate from finiteness of T. If it is a finite M, induction in t gives V(t,1)< M: whenever V(t-1,1)< M, the nonnegative random variable M-max(X,V(t-1,1)) is strictly positive on an event of positive probability. Its expectation is positive. Thus there is a finite b>T with P(T< X< b)>0.

## 3. Construction of F'

For each x in [T,b], replace its conditional mass by the two-point mean-preserving law

    x -> T with probability (b-x)/(b-T),
    x -> b with probability (x-T)/(b-T).

Leave all mass outside [T,b] unchanged. This defines a probability law F' and preserves E X. For any z<=T, the function x -> (x-z)_+ is affine on [T,b], so psi_F'(z)=psi_F(z). Induction in the Bellman recurrence, using the common bound from Section 2, proves exact equality of every V(t,j) through horizon n. This is an equality for optimal adaptive policies; no static-threshold restriction has been introduced.

Let S(x)=P(X>x), and S'(x)=P(X'>x). Outside (T,b) these survival functions agree up to irrelevant endpoint conventions. On (T,b), S' is the constant

    q_bar = (b-T)^(-1) integral_T^b S(x) dx.

The function S is not almost everywhere constant on that interval because F((T,b))>0.

## 4. Strict prophet improvement

Define H(n,ell;q)=E min(Bin(n,q),ell). The layer-cake identity gives

    P(n,ell;F)=integral_0^infinity H(n,ell;S(x)) dx.

For 1<=ell< n,

    H'(q)=n P(Bin(n-1,q)<=ell-1),
    H''(q)=-n(n-1) binom(n-2,ell-1) q^(ell-1)(1-q)^(n-ell-1).

Thus H is strictly concave on [0,1]. Jensen's inequality on (T,b) is strict, and gives

    (b-T)H(q_bar) > integral_T^b H(S(x)) dx.

All other parts of the prophet integral coincide. This proves Theorem 1, including simultaneous strict improvement for all ell< n. Positive mean and k>=1 ensure a positive numerator and denominator, so the ratio strictly decreases.

## 5. Proof of the strict-subunit corollary

If k>ell, take a Bernoulli(p) law on {0,1}. The online player can accept every one until its capacity is full, so V(n,k)=H(n,k;p), whereas P(n,ell)=H(n,ell;p). Both are np+O(p^2) as p decreases to zero. Hence the normalized ratio tends to ell/k<1; some positive p therefore gives a strict-subunit ratio.

If k=ell< n, take any law assigning positive mass to each of {0,1,2}. Conditional on a first observation equal to one, a policy must either accept or reject it, possibly using a private coin. If it rejects, the positive-probability event that all later observations are zero loses at least one relative to the prophet. If it accepts, the positive-probability event that at least k later observations equal two loses at least one. The second event is possible because n-1>=k. Whichever randomized decision is made, its conditional expected loss is bounded below by the smaller of these two positive event probabilities. The prophet dominates the online total pointwise, so integrating proves V(n,k)< P(n,k). This applies to the optimal Bellman policy and proves the corollary.

For ell=n, H(q)=nq is linear and the strict step fails, as it should: the finite minimax normalized value is one (selecting a predetermined k observations supplies the lower bound, and a positive constant law supplies equality). The theorem therefore deliberately excludes that endpoint.

## 6. Attribution and scope

The Bellman recursion, layer-cake formula, and mean-preserving balayage technique are classical tools. Single-choice nonattainment already occurs in Hill--Kertz (1982), DOI 10.1214/aop/1176993861.

Molina--Gast--Loiseau--Perchet's author manuscript, arXiv:2408.07616v2, Proposition 5.5 and its appendix counterpart state a finite-support attainment result. Their published SODA 2025 chapter has DOI 10.1137/1.9781611978322.38. The inspected author PDF and HTML use the word "attained"; the final publisher chapter was not fully inspected. Theorem 1 contradicts the literal ordinary-law attainment reading at least on k=ell< n. It does not contradict an equality of infima after finite-support reduction, and it does not invalidate unrelated results of that source.

The strict-improvement result applies simultaneously to the full adaptive multi-selection model and gives the stated ordinary-law nonattainment range. The source comparison is limited to the version and wording actually inspected. This result by itself supplies neither the fixed-(k,ell) asymptotic sharp constants nor equality between the all-horizon infimum and the asymptotic value.

# F2. 稀有巨奖边界：精确 Bellman 闭包与有限误差


本节给出 Bellman 原理及稀有大值扰动的定量恢复引理，处理弱收敛不保留在线/先知比值的非紧边界。它提供可核验的上界逼近，不能代替对所有分布的下界。有限时域 Bellman、分位数优化及稀有事件方法归属 [MGLP]、[BPS] 和相关前作；不据此主张这些方法或误差常数的优先权。

## 1. 模型与记号

固定整数 n>=1、1<=k,ell<=n。F 是 [0,infinity) 上具有有限均值 mu 的分布，允许 mu=0；a>=0，且 mu+a>0。对 0< epsilon<1，令

\[
F_\epsilon=(1-\epsilon)F+\epsilon\delta_{a/\epsilon}.
\]

在线价值 V_(t,j)(F) 是已知 F、t 个剩余 iid 观察、最多 j 个不可撤销接受的最优期望总收益；j=0 或 t=0 时为零。策略允许全部过去与私人随机性。独立未来和条件期望说明任一历史条件下只需比较拒绝价值与接受价值；随机混合不能超过两者最大值。因此已有 Bellman 公式为

\[
V_{t,j}(F)=\mathbb E_F\max\{V_{t-1,j}(F),X+V_{t-1,j-1}(F)\},\quad j\ge1.
\]

即使 j>t 也用同一式，此时可接受全部。P_(n,ell)(F) 是样本中前 ell 大值之和的期望。

## 2. 定量边界引理

定义 U_(0,j)=U_(t,0)=0，且

\[
U_{t,j}=a+\mathbb E_F\max\{U_{t-1,j},X+U_{t-1,j-1}\},\qquad t,j\ge1.
\]

则对每个 1<=j<=k，

\[
0\le U_{t,j}-V_{t,j}(F_\epsilon)
\le e_V(t):=\epsilon\left[t\mu+\frac{t(t-1)}2(\mu+a)\right]. \tag{1}
\]

并且令 D=P_(n,ell)(F)+na，则

\[
0\le D-P_{n,\ell}(F_\epsilon)
\le e_P:=\epsilon\left[n^2\mu+\frac{n(n-1)}2a\right]. \tag{2}
\]

因此在线值与先知值分别收敛到 U_(n,k) 和 D。这是固定 n 的结果；误差显式依赖 n，不允许不经控制令 n 与 epsilon 同时变化。

### 在线部分证明

对非负且随容量非减的向量 f，写 A=f_j、B=f_(j-1)、Delta=A-B。记 T_epsilon 为 F_epsilon 的一步 Bellman 算子，T_0 为 U 的一步算子。直接计算而不假设巨奖总被接受，得到

\[
(T_\epsilon f)_j-(T_0 f)_j
=-\epsilon\,\mathbb E_F\max\{\Delta,X\}
 +\epsilon(\Delta-a/\epsilon)^+\le0. \tag{3}
\]

U 由归纳保持非负、随 j 非减，并有 U_(t,j)<=t(mu+a)。所以将 f=U_(t-1,.) 代入 (3) 时，一步亏损至多 epsilon[(t-1)(mu+a)+mu]。两种 Bellman 算子都保序；T_epsilon 在向量最大范数下为 1-Lipschitz。由零初始向量归纳，V(F_epsilon)<=U，最大差至多各步亏损之和，给出 (1)。这也涵盖 a=0，无需使用除以 a 的论证。

### 先知部分证明

取 iid X_i~F、独立 Bernoulli(epsilon) 标签 Z_i，设 N=sum_i Z_i、M=a/epsilon、Y_i=(1-Z_i)X_i+Z_i M。令 S_ell(x) 为非负向量前 ell 大坐标和。逐坐标增加量的 Lipschitz 界给出

\[
S_\ell(Y)\le S_\ell(X)+MN.
\]

其期望为 (2) 左侧非负性。N=0 时差恰为零；N>0 时 S_ell(Y)>=M min(N,ell)，所以

\[
S_\ell(X)+MN-S_\ell(Y)
\le \mathbf1_{N>0}S_\ell(X)+M(N-\ell)^+.
\]

这里 X 与 N 独立，Pr(N>0)<=n epsilon，E S_ell(X)<=n mu，且 (N-ell)^+<=N(N-1)/2（ell>=1）。取期望，利用 E[N(N-1)]=n(n-1)epsilon^2，得到 (2)。这不要求 F 有界或有二阶矩。

# F3. A compact finite-horizon extremal problem with a reachable-state support bound

## 1. The boundary problem

Fix n>=k>=1 and 1<=ell< n. For a probability law B on [0,1] and a number a>=0 define

    U(0,j)=U(t,0)=0,
    U(t,j)=a+E max(U(t-1,j), X+U(t-1,j-1)),  j>=1, X~B,
    D(B,a)=P(n,ell;B)+n*a.

The number a records escaped first moment per observation. In particular, it is not an additional deterministic reward that can be collected after capacity is exhausted: the zero-capacity boundary remains zero. Set

    K = {(B,a): B is a probability law on [0,1], 0<=a<=1/n, D(B,a)=1}.

The original finite-horizon minimax constant is

    C = inf_F (ell/k) V(n,k;F)/P(n,ell;F),

over all nonnegative finite-positive-mean laws, with the original unrestricted adaptive policy class.

**Theorem 1 (exact attained compactification).**

    C = min_(B,a in K) (ell/k) U(n,k;B,a).

K is compact for weak convergence of B and ordinary convergence of a, and the displayed objective is continuous. Every boundary pair is recovered in value by ordinary iid laws. For a>0 one may use (1-epsilon)B+epsilon*delta_(a/epsilon); a=0 needs no approximation.

## 2. Proof of the exact compactification

For an ordinary F scale it so P(n,ell;F)=1. The online marginal d(t,j)=V(t,j)-V(t,j-1) is nonnegative and nonincreasing in j, by the proof in Section F1. Every marginal through t=n-1 is at most T=V(n-1,1)<=E max_(1..n) X<=P(n,ell;F)=1.

Replace X by min(X,T), and set a=E(X-T)_+. For every z<=T,

    a+E(min(X,T)-z)_+ = E(X-z)_+.

Induction in the Bellman recurrence therefore preserves every online value through n. With S(x)=P(X>x) and H(q)=E min(Bin(n,q),ell), the new denominator is

    D = 1 + integral_T^infinity [n*S(x)-H(S(x))] dx >= 1.

Scale both the capped law and a by 1/D. The resulting pair belongs to K, because its body is supported on [0,1] and its drift is at most 1/n. Its objective is no larger than the original ratio. Thus min_K is no greater than C, once existence is established.

Conversely, the rare-jackpot theorem in Section F2 proves that for every B,a the ordinary laws (1-epsilon)B+epsilon*delta_(a/epsilon) have online values tending to U and prophet values tending to D. B is bounded, so all means and the explicit error bounds in that theorem are finite. If a=0, simply use B; D=1 excludes the zero law. Hence C is no greater than every value on K.

Probability measures on [0,1] form a weakly compact space. The function taking n coordinates to their top-ell sum is bounded and continuous, so P(n,ell;B) is continuous in B. Alternatively the finite product measures converge weakly and the top-ell sum is a continuous maximum of finitely many linear functions. The finite Bellman recurrence is jointly continuous in weak B, a, and its preceding values: its bounded continuous integrand varies uniformly when the preceding values converge. Induction proves continuity of U. K is a closed subset of the compact product with [0,1/n], and is nonempty (the constant law 1/ell with a=0 belongs to it). The minimum exists, completing both inequalities.

## 3. Only reachable thresholds are needed

Define the index set

    I(n,k) = {(s,j): 1<=s<=n-1,
               max(1,k-n+s+1)<=j<=min(k,s)}.

These are precisely the potentially positive decision thresholds d(s,j) at states reachable from the original state (n,k). A state with t=s+1 observations left and j remaining choices can occur only when k-j<=n-t; if j>=t the player can accept every remaining observation and its threshold is zero. Direct summation, or counting the k by (n-k) decision rectangle, gives

    |I(n,k)| = k(n-k).

Put d(s,j)=U(s,j)-U(s,j-1). Let T_* be the maximum of these reachable thresholds, with T_*=0 if I is empty.

**Theorem 2 (support of every boundary minimizer).** Every minimizer (B,a) in K satisfies

    supp B subseteq {0} union {d(s,j):(s,j) in I(n,k)}.

In particular its ordinary body has at most 1+k(n-k) support points. For k=n the assertion reads B=delta_0. The additional escaped-mean coordinate is not counted as an ordinary support point.

### Proof

The capacity-concavity argument still holds for U: the first marginal recursion has mu+a in place of mu, while later marginal recursions have the same f and G as before. Thus all d(s,j) are nonnegative and bounded by U(s,1). Boundary recovery and the elementary online<=prophet inequality give

    U(s,1) <= P(n,1;B)+n*a <= D(B,a)=1

for s<=n. Therefore T_*<=1.

An elementary reachable-state invariance principle is useful. If a transformation preserves total one-observation mean E X+a and preserves a+E(X-z)_+ at all thresholds in I(n,k), then it preserves U(n,k). Induct backwards through the states reachable from (n,k). Both successor states of an unforced decision are again in that graph. At states j>=t, U(t,j)=t(E X+a), so preservation of total mean handles forced acceptance, including the case j>t. This establishes the principle without requiring preservation of unrelated states.

Apply the principle to X->min(X,T_*) and a->a+E(X-T_*)_+. If B gives positive mass above T_*, its denominator increases strictly, because

    n*q-H(q)>0  for every q>0 when ell< n.

Scaling by the larger denominator keeps the pair in K and strictly decreases its objective, a contradiction. Thus B is supported on [0,T_*]. This also proves B=delta_0 when k=n.

Sort the distinct points in {0} union {d(s,j):(s,j) in I}. Their last point is T_*. On each open gap between consecutive points, push every interior observation to the endpoints with the same conditional mean. This preserves the total mean and every relevant stop-loss value, hence preserves U(n,k). The strictly concave H of Section F1 makes the prophet denominator strictly larger if there was any interior mass. Renormalization would again contradict minimality. B therefore has no mass in any such gap, which proves the asserted support inclusion.

This argument gives a finite, self-consistent system of boundary atoms and Bellman thresholds. It does not assert that its solutions are unique or that each stationary solution is globally optimal.

## 4. Positive drift and a necessary escape law

**Theorem 3 (uniform positive escaped mean).** If C<1, every minimizer in K has a>0. Moreover there exist delta>0 and eta>0, depending on the fixed triple (n,k,ell), such that any pair in K whose objective is at most C+eta has a>=delta.

If a=0 and B is nonconstant, the strict-improvement theorem in Section F1 produces an ordinary law with a smaller ratio; Theorem 1 would then contradict minimality on K. If B is constant, its ratio is one. Thus a=0 is impossible when C<1. The minimizer set is compact by continuity, so its a-coordinate has a strictly positive minimum. If no uniform neighborhood had a positive lower bound, a sequence of near minimizers with a tending to zero would have a subsequence converging to a zero-drift minimizer. This proves the uniform statement. The proof gives existence, not an effective numerical value of delta or eta.

**Theorem 4 (every ordinary near-extremal sequence loses first moment at infinity).** Assume C<1. Let F_m be any sequence of ordinary laws with P(n,ell;F_m)=1 and normalized ratios R_m tending to C. Then there is delta>0 such that, for every fixed M>1,

    liminf_m E_(F_m)(X-M)_+ >= delta.

Consequently the normalized family is not uniformly integrable; this is a necessary feature of every near-extremal sequence, not only a property of one constructed example.

### Proof

Let T_m=V(n-1,1;F_m)<=1, b_m=E(X-T_m)_+, and

    g_m=integral_(T_m)^infinity [n*S_m(x)-H(S_m(x))] dx.

The capped boundary pair, divided by 1+g_m, belongs to K and has objective R_m/(1+g_m). Therefore

    0<=g_m<=R_m/C-1 -> 0.

Here C>0 follows directly from V(n,k)>=k E X and P(n,ell)<=n E X, giving C>=ell/n. Theorem 3 applied to these normalized boundary pairs implies b_m/(1+g_m)>=delta for all sufficiently large m, after choosing a fixed positive delta.

Write L(q)=nq-H(q). For each epsilon in (0,1], continuity and strict positivity give

    r_epsilon = min_(epsilon<=q<=1) L(q)/q > 0.

For fixed M>1,

    integral_(T_m)^M S_m(x) dx
      <= M*epsilon + g_m/r_epsilon.

First let m tend to infinity, then epsilon decrease to zero; this bounded-interval integral tends to zero. Subtracting it from b_m proves the claimed lower bound on integral_M^infinity S_m(x) dx=E(X-M)_+. Uniform integrability would force these quantities to become uniformly small as M increases, so it is impossible.

By Corollary 2 of Section F1, Theorems 3 and 4 apply in particular to every k>=ell with ell< n. For k< ell they are conditional on the explicitly stated C<1 hypothesis.


# P. Primal compactification and positive escape in the Poisson profile problem

## 1. Credited model and precise scope

For positive integers (k,\ell), put

\[
 P_\ell(s)=\mathbb E\min\{\operatorname{Pois}(s),\ell\},\qquad
 p_\ell(s)=P_\ell'(s)
 =e^{-s}\sum_{r=0}^{\ell-1}\frac{s^r}{r!}.
\]

Thus (p_\ell(0)=1), (0< p_\ell(s)<1) for (s>0),

\[
 p_\ell'(s)=-e^{-s}\frac{s^{\ell-1}}{(\ell-1)!}<0\quad(s>0),
 \qquad \int_0^\infty p_\ell(s)\,ds=\ell.
\]

An **ordinary profile** is a nonnegative, nonincreasing, bounded step function (u) with finite support in the intensity coordinate (s\in(0,\infty)). It specifies a rate-one Poisson point process in time and intensity, with value (u(s)). Write

\[
 \Psi_u(z)=\int_0^\infty(u(s)-z)^+\,ds.
\]

The finite-capacity Bellman equations, parametrized by remaining time (t\in[0,1]), are

\[
 U_0(t)=0,\qquad U_j(0)=0,\qquad
 U_j'(t)=\Psi_u\bigl(U_j(t)-U_{j-1}(t)\bigr),
 \quad 1\le j\le k.
 \tag{1.1}
\]

Let

\[
 J_k(u)=U_k(1),\qquad
 D_\ell(u)=\int_0^\infty u(s)p_\ell(s)\,ds,
 \qquad
 c_{k,\ell}^{\rm P}
 =\inf_{D_\ell(u)>0}\frac{J_k(u)}{D_\ell(u)}.
 \tag{1.2}
\]

This is the **total-reward** ratio. The average-reward convention in the original problem is (\ell c_{k,\ell}^{\rm P}/k).

The Poisson Bellman representation is prior work. In particular, the fixed-version manuscript [FCL, Theorem 2] already identifies (c_{k,k}^{\rm P}) with the fixed-capacity diagonal iid asymptotic limit and gives a compact **dual coverage** game. Its discussion leaves profile optimizers and their structure open. No novelty is claimed here for (1.1), (1.2), the diagonal limit identification, Poisson transfer, or profile discretization. [MGLP, Theorem 1.1 and its matching construction] already gives the single-choice value for every finite (\ell), strictly below one in the average-reward convention.

The statements below are proved directly for (1.2), for every (k,\ell\ge1). Their diagonal interpretation uses [FCL]. The full off-diagonal iid identification is established by the separate uniform lower-transfer argument in N6; it is not inferred merely from fixed-profile upper transfer.

## 2. Finite-intensity Bellman facts

We first permit a nonnegative escaped-mean parameter (a\ge0) and any bounded, nonincreasing, finite-support measurable profile (v). Define (U_j^{a,v}) by

\[
 U_0^{a,v}=0,\qquad U_j^{a,v}(0)=0,\qquad
 (U_j^{a,v})'(t)
 =a+\Psi_v\bigl(U_j^{a,v}(t)-U_{j-1}^{a,v}(t)\bigr),
 \quad j\ge1,
 \tag{2.1}
\]

and put

\[
 J_k(a,v)=U_k^{a,v}(1),\qquad
 D_\ell(a,v)=a+\int_0^\infty v(s)p_\ell(s)\,ds.
 \tag{2.2}
\]

Here the coordinate (a) is a limit of rare, unbounded rewards, not a deterministic payment the policy receives after exhausting its capacity. This distinction is encoded by (U_0=0): the drift is present only in states with positive capacity.

If the support is contained in ((0,R]), the stated integral (\Psi_v) is finite and (R)-Lipschitz for (z\ge0). For ODE existence and uniqueness on an open ambient space, use the auxiliary extension

\[
 \widetilde\Psi_{v,R}(z)=\int_0^R(v(s)-z)^+\,ds,
 \qquad z\in\mathbb R.
\]

This extension is globally (R)-Lipschitz and agrees with (\Psi_v) for (z\ge0). The invariant-cone proof in Lemma 2.1 shows that all solution marginals stay nonnegative, so the resulting unique classical solution solves (2.1) with the original driver throughout its trajectory. The extension is only an existence device: the original infinite-domain integral would diverge at negative (z). The solutions satisfy the following facts.

### Lemma 2.1 — Capacity concavity, comparison, and stability

Let (\Delta_j=U_j-U_{j-1}). Then

\[
 0\le\Delta_k(t)\le\cdots\le\Delta_1(t)=U_1(t),
 \qquad \Delta_j(t)\text{ is nondecreasing in }t.
 \tag{2.3}
\]

In particular (J_k(a,v)\le kJ_1(a,v)). If two drivers satisfy

\[
 |a+\Psi_v(z)-b-\Psi_w(z)|\le\eta
\]

throughout the marginal ranges of the two solutions, then

\[
 \max_{0\le j\le k}|U_j^{a,v}(t)-U_j^{b,w}(t)|\le t\eta.
 \tag{2.4}
\]

An ordered driver comparison gives the corresponding ordered solution comparison. In particular,

\[
 |J_k(a,v)-J_k(b,w)|
 \le |a-b|+\int_0^\infty|v(s)-w(s)|\,ds.
 \tag{2.5}
\]

**Proof.** The marginal system is

\[
 \Delta_1'=a+\Psi_v(\Delta_1),\qquad
 \Delta_j'=\Psi_v(\Delta_j)-\Psi_v(\Delta_{j-1})\quad(j\ge2).
\]

Because (\Psi_v) is nonincreasing, the cone (\Delta_1\ge\cdots\ge\Delta_k\ge0) is invariant. At a boundary (\Delta_j=\Delta_{j+1}) with (j\ge2), the derivative of the difference is (\Psi_v(\Delta_j)-\Psi_v(\Delta_{j-1})\ge0); at (j=1) it is (a+\Psi_v(\Delta_1)\ge0). The boundary (\Delta_k=0) also points inward. These same equations prove monotonicity in (t).

For stability, let (e_j=U_j^{a,v}-U_j^{b,w}), including (e_0=0). At an index of a positive maximum of the (e_j), one has (e_j-e_{j-1}\ge0); hence the nonincreasing Bellman driver cannot increase that maximum except by the input discrepancy (\eta). Applying the same argument to the negative minimum proves (2.4), using upper Dini derivatives if the maximizing index changes. Finally, positive-part truncation is one-Lipschitz in the profile value, giving (2.5). ∎

This maximum principle is useful because its error estimate has no exponential factor depending on the intensity (R).

### Lemma 2.2 — Explicit recovery of escaped mean

Suppose (a>0), (v) has finite support, and

\[
 A=a+\int_0^\infty v(s)\,ds.
\]

For (0<\varepsilon\le a/A), define the bounded finite-intensity profile (ordinary in the sense of Section 1 when (v) is a step function)

\[
 v_\varepsilon(s)=v(s)+\frac a\varepsilon\mathbf1_{(0,\varepsilon]}(s).
 \tag{2.6}
\]

Then

\[
 0\le J_k(a,v)-J_k(v_\varepsilon)\le\varepsilon A,
 \tag{2.7}
\]

and exactly

\[
 D_\ell(a,v)-D_\ell(v_\varepsilon)
 =a\left(1-\frac{P_\ell(\varepsilon)}\varepsilon\right),
 \tag{2.8}
\]

with

\[
 0\le D_\ell(a,v)-D_\ell(v_\varepsilon)
 \le \frac{a\varepsilon^\ell}{(\ell+1)\ell!}.
 \tag{2.9}
\]

For (a=0) no spike is needed. Bounded monotone measurable bodies can subsequently be approximated in (L^1) by monotone step functions, with (2.5) controlling the online error.

**Proof.** Both Bellman solutions have marginal values in ([0,A]), since every coordinate has derivative at most (A). For (z\in[0,A]), the lifted value on ((0,\varepsilon]) is at least (A), and therefore

\[
 a+\Psi_v(z)-\Psi_{v_\varepsilon}(z)
 =\int_0^\varepsilon(z-v(s))^+\,ds\in[0,\varepsilon A].
\]

Lemma 2.1 proves (2.7). Equation (2.8) is direct. Since (1-p_\ell(s)=\Pr\{\operatorname{Pois}(s)\ge\ell\}\le s^\ell/\ell!), integrating over ([0,\varepsilon]) proves (2.9). ∎

The approximation also gives the useful prophet bound

\[
 J_k(a,v)\le a+\int_0^\infty v(s)p_k(s)\,ds
 \le a+k\|v\|_\infty,
 \tag{2.10}
\]

by first applying the ordinary online-versus-offline inequality to (v_\varepsilon) and then letting (\varepsilon\downarrow0).

## 3. Exact upper-tail compression

### Proposition 3.1 — Preserve every online capacity; strictly improve the prophet

Let (u\ne0) be an ordinary profile. Set

\[
 T=J_1(u),\qquad
 w(s)=\min\{u(s),T\},\qquad
 a=\int_0^\infty(u(s)-T)^+\,ds.
 \tag{3.1}
\]

Then (a>0), and for every capacity (j\ge1) and every (t\in[0,1]),

\[
 U_j^{0,u}(t)=U_j^{a,w}(t).
 \tag{3.2}
\]

For every finite (\ell\ge1),

\[
 D_\ell(a,w)-D_\ell(u)
 =\int_0^\infty(u(s)-T)^+\bigl(1-p_\ell(s)\bigr)\,ds>0.
 \tag{3.3}
\]

Consequently no ordinary profile attains (c_{k,\ell}^{\rm P}), for any positive (k,\ell).

**Proof.** For (0\le z\le T), one has the exact stop-loss identity

\[
 \Psi_u(z)=a+\Psi_w(z).
 \tag{3.4}
\]

All marginal values of the original solution lie in ([0,T]) by Lemma 2.1. That solution therefore also solves (2.1) with data ((a,w)). Uniqueness proves (3.2), simultaneously for any fixed finite collection of capacities.

If (h=\|u\|_\infty>0) and (u) is supported on ((0,R]), then

\[
 T\le h\Pr\{\operatorname{Pois}(R)>0\}=h(1-e^{-R})< h.
\]

Thus the set (u>T) has positive measure, and (a>0). As (1-p_\ell(s)>0) for all (s>0), (3.3) is strictly positive. The compactified ratio is strictly smaller while its numerator is unchanged. Lemma 2.2 and step approximation yield ordinary profiles with ratios arbitrarily close to that smaller ratio. ∎

The compression is exact for the complete capacity vector. It does not rely on a first-order perturbation, an assumed optimizer, or a sufficient optimality condition for one fixed threshold policy.

## 4. A compact primal problem with attained minimum

Define

\[
 \mathcal K_\ell=
 \left\{(a,v):\begin{array}{l}
 0\le a\le1,\quad 0\le v\le1,\quad v\text{ nonincreasing},\\
 a+\displaystyle\int_0^\infty v(s)p_\ell(s)\,ds=1
 \end{array}\right\}.
 \tag{4.1}
\]

Profiles are identified almost everywhere. The metric is

\[
 d((a,v),(b,w))=|a-b|+
 \int_0^\infty|v(s)-w(s)|p_\ell(s)\,ds.
 \tag{4.2}
\]

Unlike an ordinary profile, a member of (\mathcal K_\ell) may have infinite support and even a positive limiting floor (\lim_{s\to\infty}v(s)). Its infinite-intensity value is defined **only through truncations**:

\[
 v_R=v\mathbf1_{(0,R]},\qquad
 J_{k,R}(a,v)=J_k(a,v_R),\qquad
 \mathcal J_k(a,v)=\sup_{R>0}J_{k,R}(a,v).
 \tag{4.3}
\]

The last supremum is a monotone limit. No assertion is made that an infinite-intensity body satisfies (2.1) with zero initial conditions: its formal stop-loss integral may be infinite at those initial values. Definition (4.3) avoids this problem.

### Theorem 4.1 — Attainment in an exact compactification

For every (k,\ell\ge1), (\mathcal K_\ell) is a nonempty compact metric space; (\mathcal J_k\) is finite and lower semicontinuous on it; and

\[
 \boxed{\displaystyle
 c_{k,\ell}^{\rm P}
 =\min_{(a,v)\in\mathcal K_\ell}\mathcal J_k(a,v).}
 \tag{4.4}
\]

**Proof: compactness.** The point ((1,0)) belongs to (\mathcal K_\ell). Given a sequence in (\mathcal K_\ell), take a convergent subsequence of the (a)-coordinates. Helly selection, applied successively on bounded intensity intervals, supplies a further subsequence of the bounded monotone bodies converging at all continuity points of a bounded monotone limit (v). These points have full Lebesgue measure. Since (p_\ell(s)ds) has finite total mass (\ell), dominated convergence gives convergence in the weighted (L^1) metric. The normalization is preserved. Thus the space is sequentially compact and hence compact.

**Proof: value regularity.** Increasing (R) increases the driver, so the truncated values are nondecreasing. Equation (2.10) gives

\[
 0\le J_{k,R}(a,v)\le a+\int_0^R v(s)p_k(s)\,ds\le1+k.
\]

For fixed (R), (2.5) and (p_\ell(s)\ge p_\ell(R)>0) on ([0,R]) give

\[
 |J_{k,R}(a,v)-J_{k,R}(b,w)|
 \le |a-b|+\frac{1}{p_\ell(R)}
 \int_0^\infty|v-w|p_\ell.
 \tag{4.5}
\]

Thus (J_{k,R}) is continuous. A supremum of continuous functions is lower semicontinuous, so (\mathcal J_k\) attains its minimum on the compact set.

**Proof: no artificial decrease.** Fix ((a,v)\in\mathcal K_\ell). Its truncated prophet values

\[
 D_R=a+\int_0^R v(s)p_\ell(s)\,ds
\]

increase to one. For all sufficiently large (R), (D_R>0). Lemma 2.2 and monotone step approximation give

\[
 c_{k,\ell}^{\rm P}\le\frac{J_{k,R}(a,v)}{D_R}.
\]

Taking (R\to\infty) yields (c_{k,\ell}^{\rm P}\le\mathcal J_k(a,v)).

**Proof: no loss by the normalization bounds.** For any ordinary (u\ne0), apply Proposition 3.1 and write (D'=D_\ell(a,w)>D_\ell(u)). Positive homogeneity gives

\[
 \mathcal J_k\left(\frac a{D'},\frac w{D'}\right)
 =\frac{J_k(u)}{D'}
 <\frac{J_k(u)}{D_\ell(u)}.
\]

The normalized pair lies in (\mathcal K_\ell): clearly (a/D'\le1), and

\[
 \|w\|_\infty=T=J_1(u)\le D_1(u)\le D_\ell(u)< D',
\]

so (w/D'\le1). Taking infima proves the opposite inequality in (4.4). ∎

This adversarial compactification makes the escaped coordinate explicit and proves attainment. The compactification alone is infinite-dimensional and does not supply an effective finite or boundary-value characterization.

## 5. All optimal compactified profiles have escaped mean

The following extension of the compression argument handles infinite-intensity bodies.

### Lemma 5.1 — Zero-drift, nonconstant bodies are strictly improvable

Suppose (0\le v\le1) is nonincreasing, nonconstant almost everywhere, and (D_\ell(v)>0). Let

\[
 b=\lim_{s\to\infty}v(s),\qquad
 h=\operatorname*{ess\,sup}_{s>0}v(s),\qquad
 T=\mathcal J_1(0,v).
\]

Then

\[
 b< T< h.
 \tag{5.1}
\]

Consequently (a=\int_0^\infty(v-T)^+ds) is finite and positive. With (w=\min(v,T)),

\[
 \mathcal J_k(a,w)=\mathcal J_k(0,v)
 \quad\text{for every }k\ge1,
 \tag{5.2}
\]

whereas

\[
 D_\ell(a,w)>D_\ell(0,v).
 \tag{5.3}
\]

**Proof.** By the one-choice prophet bound and monotone convergence,

\[
 T\le\int_0^\infty v(s)e^{-s}\,ds< h.
\]

The strict inequality follows because a nonconstant monotone body is strictly below its essential supremum on a set of positive measure. To show (T>b), choose (q>0) and (d>b) so that (v(s)\ge d) on ((0,q]). On a truncated process, accept the first such point in the first half of the horizon; if none occurs, accept the first point in ((q,R]) in the second half. All values in the latter interval are at least (b). Letting (R\to\infty), the expected reward is at least

\[
 d(1-e^{-q/2})+be^{-q/2}>b.
\]

Since (T>b), monotonicity implies that (v\le T) beyond some finite intensity (R_0). Thus (a\in(0,\infty)), and for every (R\ge R_0),

\[
 \Psi_{v_R}(z)=a+\Psi_{w_R}(z)\qquad(0\le z\le T).
\]

All marginal values of the original truncated solution are at most (J_{1,R}(0,v)\le T). Uniqueness gives exact equality of the two finite-(R) capacity vectors. Passing to their monotone limits proves (5.2). The strictly positive difference in (5.3) is again the integral in (3.3). ∎

### Auxiliary lemma — A self-contained strict witness for every finite benchmark

For every finite (\ell\ge1), there is an ordinary profile (u) with

\[
 \frac{\ell J_1(u)}{D_\ell(u)}<1.
 \tag{5.W1}
\]

This strict inequality is already implied by the much stronger exact single-choice theorem in [MGLP]. The following elementary construction makes the current proof independent of importing that paper's Poisson identification.

**Proof.** Fix a positive integer (r), to be chosen below. For (R>0), set

\[
 v_R(s)=\left(1-(s/R)^r\right)^+,
 \qquad q=1+\frac1r,\qquad C=\frac r{r+1}.
\]

For (0\le z\le1), direct integration gives

\[
 \Psi_{v_R}(z)=CR(1-z)^q.
\]

Choose the unique (a_R>0) satisfying

\[
 \int_0^1\frac{dy}{a_R+CRy^q}=1.
 \tag{5.W2}
\]

Existence and uniqueness follow because the integral is continuous and strictly decreasing in (a_R), diverges as (a_R\downarrow0), and tends to zero as (a_R\to\infty). Equation (5.W2) is exactly the time needed by the scalar Bellman flow to move from (U_1=0) to (U_1=1). Therefore

\[
 J_1(a_R,v_R)=1.
\]

Writing (A_R=a_RR^r) and changing variables (y=x/R^r), (5.W2) becomes

\[
 \int_0^{R^r}\frac{dx}{A_R+Cx^q}=1.
\]

The left-hand side is strictly decreasing in (A_R) and increases with (R). Monotone convergence and uniqueness of the limiting root show that

\[
 A_R\longrightarrow A_r
 =\frac r{r+1}
 \left(\frac{\pi}{\sin(\pi/(r+1))}\right)^{r+1}.
 \tag{5.W3}
\]

For completeness, the integral evaluation used here is

\[
 \int_0^\infty\frac{dx}{A+Cx^q}
 =A^{1/q-1}C^{-1/q}\frac{\pi}{q\sin(\pi/q)}.
\]

Also,

\[
 D_\ell(v_R)
 =\ell-\frac{M_{\ell,r}}{R^r}+o(R^{-r}),
 \qquad
 M_{\ell,r}=\int_0^\infty s^r p_\ell(s)\,ds
 =\frac{\Gamma(\ell+r+1)}{(r+1)\Gamma(\ell)}.
 \tag{5.W4}
\]

The asymptotic error follows from the exponential tail of (p_\ell). The displayed moment identity follows by summing the (\ell) gamma integrals, or by telescoping their consecutive values.

One can choose (r) explicitly. Let (r=4\ell^2). Since (\sin x\le x),

\[
 A_r\ge r(r+1)^r.
\]

AM–GM on (1,\ldots,r) gives (r!\le((r+1)/2)^r), so

\[
 M_{\ell,r}
 =\frac{r!\prod_{j=1}^{\ell}(r+j)}{(r+1)(\ell-1)!}
 \le \frac{((r+1)/2)^r(r+\ell)^\ell}
 {(r+1)(\ell-1)!}.
\]

The elementary inequality (2^{4\ell}\ge5\ell^2) holds for every integer (\ell\ge1): it holds at one, and its left-to-right ratio increases by a factor at least four at each increment. Hence

\[
 2^r\ge(5\ell^2)^\ell\ge(r+\ell)^\ell,
\]

and therefore

\[
 \frac{A_r}{M_{\ell,r}}
 \ge\frac{r(r+1)2^r(\ell-1)!}{(r+\ell)^\ell}
 \ge r(r+1)(\ell-1)!>1.
\]

Combining (5.W3) and (5.W4),

\[
 D_\ell(a_R,v_R)
 =\ell+\frac{A_r-M_{\ell,r}+o(1)}{R^r}>\ell
\]

for all sufficiently large (R), while (J_1(a_R,v_R)=1). Lemma 2.2 removes the escaped coordinate, and finite step approximation removes the nonlinear body, preserving this strict inequality. This gives an ordinary profile satisfying (5.W1). ∎

The very small gap furnished by this construction is used only as a strict witness. It is not a competitive numerical bound or a proposed optimizer.

### Theorem 5.2 — Necessary positive escape at every optimum

For every finite (k,\ell\ge1), every minimizer ((a,v)\in\mathcal K_\ell) of (4.4) satisfies

\[
 a>0.
 \tag{5.4}
\]

**Proof.** Suppose (a=0). If (v) is nonconstant, Lemma 5.1 preserves the numerator and strictly increases the denominator. Dividing the resulting pair by its new denominator, which is greater than one, leaves it in (\mathcal K_\ell) and strictly lowers the objective. This contradicts optimality.

If (v) is constant, the constraint forces (v\equiv1/\ell). Truncation of this constant profile gives

\[
 \mathcal J_k(0,v)
 =\lim_{R\to\infty}\frac1\ell\mathbb E\min\{\operatorname{Pois}(R),k\}
 =\frac k\ell.
\]

This is strictly above the infimum. Indeed, Lemma 2.1 gives (J_k(u)\le kJ_1(u)) for every ordinary profile, so

\[
 c_{k,\ell}^{\rm P}\le k c_{1,\ell}^{\rm P}<\frac k\ell.
 \tag{5.5}
\]

The strict inequality follows from the preceding auxiliary lemma. The exact value of the single-choice constant is known from [MGLP], but no single-choice minimax identification, general multi-choice tightness assertion, or all-horizon equality is needed in this proof. ∎

### Corollary 5.3 — Uniformly positive escaped mean near the optimum

For each finite pair (k,\ell), there are numbers (\delta_{k,\ell}>0) and (\eta_{k,\ell}>0) such that

\[
 (a,v)\in\mathcal K_\ell,\qquad
 \mathcal J_k(a,v)\le c_{k,\ell}^{\rm P}+\eta_{k,\ell}
 \quad\Longrightarrow\quad a\ge\delta_{k,\ell}.
 \tag{5.6}
\]

**Proof.** The set of minimizers is a closed subset of the compact set (\mathcal K_\ell), because (\mathcal J_k\) is lower semicontinuous. By Theorem 5.2, the continuous coordinate (a) has a strictly positive minimum (2\delta) on this set. If (5.6) failed for every positive (\eta), a sequence with objective decreasing to (c_{k,\ell}^{\rm P}) and (a<\delta) would have a convergent subsequence. Lower semicontinuity would make the limit a minimizer with (a\le\delta), a contradiction. ∎

This is an existence statement for a positive pair-dependent gap. No computable numerical bound for (\delta_{k,\ell}) is claimed.

## 6. A positive lower bound for the Poisson ratio

We record a simple positive lower bound to justify the ratio manipulations. For an ordinary profile, let (T=J_1(u)). Since (\Psi_u) is nonincreasing, (1.1) gives

\[
 \Psi_u(T)\le\int_0^1\Psi_u(U_1(t))\,dt=T.
\]

Pathwise, the maximum is at most (T) plus the sum of all excesses above (T). Therefore

\[
 D_1(u)\le T+\Psi_u(T)\le2T.
\]

As (D_\ell(u)\le\ell D_1(u)) and (J_k(u)\ge J_1(u)),

\[
 c_{k,\ell}^{\rm P}\ge\frac1{2\ell}>0.
 \tag{6.1}
\]


# N1. A vanishing body around one escaped-mean coordinate


Let v be a nonzero bounded nonincreasing profile supported in (0,R], with H=||v||infinity and M2=integral v(s)^2 ds. Let V_j(t) solve the ordinary Poisson Bellman equations for v, with V_0=0. For a fixed positive integer k let U_j^epsilon(t) solve the escaped-mean equations with data (1,epsilon v), j=1,...,k. Define W_0=0 and W_j(t)=t+epsilon V_{j-1}(t) for j>=1.

For j>=2, W_j satisfies the exact Bellman equation for data (1,epsilon v), because its jth marginal is epsilon(V_{j-1}-V_{j-2}). Only j=1 has a residual:

W_1'=1, while 1+Psi_{epsilon v}(W_1)=1+Psi_{epsilon v}(t).

The cooperative/nonincreasing-driver maximum principle, in its time-dependent forcing form, therefore gives

0 <= U_j^epsilon(t)-W_j(t) <= integral_0^t Psi_{epsilon v}(s) ds.

The integrand is zero for s>=epsilon H, and Fubini gives integral_0^infinity Psi_{epsilon v}(s) ds = epsilon^2 M2/2. Consequently

**Lemma (capacity reduction at a dominant escaped mean).**

0 <= J_k(1,epsilon v)-[1+epsilon J_{k-1}(v)] <= epsilon^2 M2/2,

where J_0=0. This is a nonasymptotic estimate for every epsilon>0. The prophet value is exactly D_l(1,epsilon v)=1+epsilon D_l(v).

**Corollary (nontrivial body in every optimal compactified profile).** For every finite k,l>=1, c^P_{k,l}<1. For k=1 choose any v with D_l(v)>0 and epsilon<2 D_l(v)/M2. Inductively, choose an ordinary bounded finite-support profile v with J_{k-1}(v)< D_l(v), available from the preceding strict inequality and the definition of the ordinary-profile infimum. Write delta=D_l(v)-J_{k-1}(v)>0 and take epsilon<2delta/M2. The compactified pair has ratio strictly below one, and the established rare-spike recovery lemma gives ordinary profiles with ratio strictly below one as well. This closes the induction. Pure escape has ratio exactly one and thus cannot minimize for any k,l.

Together with the bound c^P_{k,l}< k/l from Section P this yields c^P_{k,l}< min(1,k/l). It does not identify the constant or prove any finite-/infinite-horizon equality.

**Proof detail for the comparison.** At a positive maximum of e_j=U_j-W_j, e_j-e_{j-1}>=0. The monotonicity of Psi makes the derivative of that maximum at most Psi_{epsilon v}(t) if j=1 and at most zero otherwise. At a negative minimum the derivative is nonnegative since W is a subsolution. Start from e=0. Finite support makes the ODE globally Lipschitz after the standard negative-argument extension, so the Dini maximum argument is legitimate.

All physical/algorithmic interpretations must retain the escaped-mean model's zero-capacity boundary: the coordinate 1 is never paid after capacity is exhausted. W is an analytic comparison solution, not a claim that a policy collects free deterministic income.



---

# N2. Poisson 最优主体的无平台与无限支撑定理


本节研究 Section P 定义的 Poisson 紧化问题。与原始 iid 问题的渐近对应由 N6 证明；本节不推导 all-horizon equality。


## 1. 精确结论和依赖

固定整数 k,l >= 1。令

\[
p_l(s)=e^{-s}\sum_{r=0}^{l-1}\frac{s^r}{r!},\qquad
P_l(s)=\int_0^s p_l(r)\,dr,
\]

\[
D_l(a,v)=a+\int_0^\infty v(s)p_l(s)\,ds.
\]

对于有界非负非增主体 v，令 v_R=v 1_(0,R]；有限强度 Bellman 流为

\[
U_0^R(t)=0,\quad U_j^R(0)=0,\quad
(U_j^R)'(t)=a+\Psi_{v_R}(U_j^R-U_{j-1}^R),\qquad
\Psi_v(z)=\int_0^\infty(v(s)-z)^+ds.
\]

无限强度值一律由截断定义：

\[
\mathcal J_j(a,v;t)=\sup_R U_j^R(t),\qquad
\mathcal J_j(a,v)=\mathcal J_j(a,v;1).
\]

Section P 已证：归一化集合 K_l={0<=a<=1,0<=v<=1,v 非增,D_l=1} 紧；J 下半连续且最小值等于普通有限步剖面的 infimum c=c^P_(k,l)；每个最优者 a>0；以及 c< k/l。Section P 的截断与 spike recovery 还给出所有有界非增主体及 a>=0 的全局比较

\[
D_l(a,v)>0\quad\Longrightarrow\quad
\mathcal J_k(a,v)\ge cD_l(a,v).                 \tag{1.1}
\]

另使用 N1 的容量归约引理：对整个有限 k,l 族有 c<1。该引理给出更精确的 small-body 展开

\[
\mathcal J_k(1,\varepsilon v)
=1+\varepsilon J_{k-1}(0,v)+O(\varepsilon^2\int v^2)
\]

并由 k 归纳排除纯 escape 最优者。该结论及其证明见 N1。

**定理 A（严格下降、永不截断的主体）。** 每个 Poisson 紧化最优者 (a,v) 满足：

1. a>0，且 v 非零；
2. lim_(s→∞) v(s)=0；
3. 对每个有限 s>0，v(s)>0（选取右连续代表）；
4. v 的任意正值水平集均为零 Lebesgue 测度；因此右连续代表在 (0,∞) 上严格下降。

本定理尚不单独排除跳跃或奇异连续部分。连续性、绝对连续性、接触等式和最优解唯一性必须另证，不能从“严格下降”自行推断。

**推论 B（固定有限层数的严格障碍）。** 对每个固定 m>=1，存在 δ_(k,l,m)>0，使每个 D_l=1、0<=a,v<=1 且主体至多有 m 个正值层的紧化剖面满足

\[
\mathcal J_k(a,v)\ge c+\delta_{k,l,m}.
\]

因而任何普通有限步剖面的极小化序列，其正值层数必趋于无穷。这是一个紧性产生的严格正 gap，不含可计算的数值下界。

## 2. 两个概率耦合引理

下列耦合先在有限强度模型中完成，再用罕见大点实现 a。具体地，独立添加速率 η、报酬 a/η 的 Poisson 点；其 stop-loss 是 η(a/η-z)^+。当 η 足够小且 0<=z<=a+j||v||∞ 时，它等于 a-ηz。由Section P最大原理，这个模型在 t<=1 上的 Bellman 值以 O(η(a+j||v||∞)) 一致收敛到带漂移 a 的流。a=0 时不添加大点。这个误差不依赖主体的总强度。

### 引理 2.1（删除低值点的统一误差）

若 v 非增且 v(s)→0，则对 R'>=R、t∈[0,1]、j<=k，

\[
0\le J_j(a,v_{R'};t)-J_j(a,v_R;t)\le jv(R).   \tag{2.1}
\]

因此

\[
0\le\mathcal J_j(a,v;t)-J_j(a,v_R;t)\le jv(R)  \tag{2.2}
\]

在整个时间区间上一致成立。

**证明。** 更丰富过程的一条策略，可在较小过程中由额外的私有随机性模拟被删除的强度区间 (R,R'] 的点。每当模拟策略接受一个被删点，只消耗虚拟容量，不产生实际收益。其余接受决定依旧可行；被删点报酬至多 v(R)，总接受数至多 j，故损失不超过 jv(R)。罕见大点在两个过程中耦合为同一批，故此路径比较对每个 η 成立；令 η→0 即得 (2.1)。令 R'→∞ 得 (2.2)。每个有限截断流连续且零初值，故无限强度流亦连续且 \(\mathcal J_j(a,v;0)=0\)。∎

### 引理 2.2（正底值剥离）

设 v=b+w，其中 b>=0，w>=0 非增且 w(s)→0。对任意 t>0，

\[
\mathcal J_j(a,v;t)=jb+\mathcal J_j(a,w;t).     \tag{2.3}
\]

**证明。** 先用速率 η、报酬 H=a/η 的大点，取 H>=b。任意有限截断过程的每个已接受主体值 b+w 都可分成 b 和 w，大点 H 可分成 b 和 H-b。已接受点数至多 j，所以

\[
J_j(a,v_R;t)\le jb+J_j(a,w_R;t)
\]

成立于 η→0 后；再令 R→∞ 得上界。

反向固定 R_0 与 0< d< t。在 [0,t-d] 上执行仅用强度 (0,R_0] 的 w 主体及报酬 H-b 大点的最优策略；在真实 v 过程中，照此策略的每次接受恰好额外取得 b。在最后长度 d 的时间内，接受强度 (R_0,R] 中的点直至填满剩余槽位，每个点至少值 b。即使与前段策略有关，未填满造成的总损失也至多

\[
jb\Pr\{\operatorname{Pois}((R-R_0)d)< j\}.
\]

令 η→0，随后 R→∞、d↓0，得到

\[
\mathcal J_j(a,v;t)\ge jb+J_j(a,w_{R_0};t).
\]

最后 R_0→∞。注意 (2.3) 只声称 t>0；正底值会导致 t=0 的瞬时层，不应将其误写成零初值经典 ODE。∎

### 最优主体的底值为零

由 a>0，残余剖面 (a,w) 的分母严格正。若 b>0，全局比较 (1.1) 及 (2.3) 给出

\[
\mathcal J_k(a,v)\ge kb+cD_l(a,w)
=cD_l(a,v)+b(k-cl)>cD_l(a,v),
\]

与最优性矛盾。因此 b=0。再由 c<1，(a,v)=(1,0) 不可能最优，故 v 非零。至此定理 A 的第 1、2 项已证。

## 3. 正阈值与严格穿越

以下先对任意 a>0、非零有界非增且趋零的 v 证明，与最优性无关。记

\[
U_j(t)=\mathcal J_j(a,v;t),\qquad
\Delta_j(t)=U_j(t)-U_{j-1}(t),\qquad h=\|v\|_\infty>0.
\]

**引理 3.1。** 对所有 t>0，

\[
\Delta_1(t)>\Delta_2(t)>\cdots>\Delta_k(t)>0,    \tag{3.1}
\]

而 j>=2 时 \(\Delta_j(t)< h\)。各 Δ_j 在 (0,1] 连续可微，且

\[
\Delta_1'=a+\Psi_v(\Delta_1)>0,\qquad
\Delta_j'=\Psi_v(\Delta_j)-\Psi_v(\Delta_{j-1})>0\quad(j>=2). \tag{3.2}
\]

特别对每个 y>0、每个 j，水平集 {t∈[0,1]:Δ_j(t)=y} 至多一个点。

**证明。** Section P已给出有限截断的弱序 \(0\le\Delta_k^R\le\cdots\le\Delta_1^R\)，并给出 cooperative triangular marginal system。需要先排除无限强度极限中的零阈值。

若两个有限主体 v>=w，则

\[
g(z)=\Psi_v(z)-\Psi_w(z)
\]

非负且非增，因为每一点的函数 (v(s)-z)^+-(w(s)-z)^+ 对 z 非增。在弱序锥内，较大主体对第 j>=2 个边际方程增加

\[
g(\Delta_j)-g(\Delta_{j-1})\ge0,
\]

第 1 个方程增加 g(Δ_1)>=0；该三角系统对前一坐标 cooperative。故比较原理给出逐坐标边际单调性 Δ_j^v>=Δ_j^w。

取 0< q<∞ 和 d>0，使 w=d 1_(0,q]<=v。它的第一阈值由 a>0 立即为正。若第 j-1 个阈值在 t>0 为正，则第 j 个阈值为零时导数是 q min(d,Δ_(j-1))>0；非负解在内点不可能有此零极小值。由归纳，Δ_j^w(t)>0 对 t>0。于是所有足够大的截断均满足

\[
\Delta_j^R(t)\ge\Delta_j^w(t)>0.
\]

引理 2.1 给 U_j^R 及边际的一致收敛。固定 δ>0，所有边际在 [δ,1] 都大于 η=Δ_k^w(δ)>0。取 R 足够大使 v(R)<η，全部截断轨道在该区间使用同一个有限且局部 Lipschitz 的完整 stop-loss Ψ_v。因此极限流在 [δ,1] 满足原方程，故在 t>0 为 C^1，并保留弱序。

对 j>=2，由 Δ_j(0)=0 可从一个足够小的正时刻开始。在 z∈[h/2,h) 上，

\[
\Psi_v(z)\le R_{h/2}(h-z),\quad
R_{h/2}=\operatorname{Leb}\{s:v(s)>h/2\}<\infty.
\]

因 Δ_j'<=Ψ_v(Δ_j)，Gronwall 比较排除有限时间达到 h。第一差 Δ_1-Δ_2 若在正时刻为零，其导数为 a+Ψ_v(Δ_1)>0，与非负函数在内点取零的导数为零矛盾。归纳假设 Δ_(j-1)>Δ_j；若 Δ_j-Δ_(j+1) 在正时刻为零，其导数为

\[
\Psi_v(\Delta_j)-\Psi_v(\Delta_{j-1})>0,
\]

因为 Δ_j< h，而 Ψ_v 在 (0,h) 严格下降，且在更高处非增。同样矛盾。于是严格序成立，(3.2) 随之成立。∎

**说明。** 上述论证没有假定 ∫v<∞。阈值正时 Ψ_v 有限；t=0 仅使用由截断定义的一致极限，不在奇异初点直接套经典 ODE。

## 4. 时变最大原理

设 v,w 都有界、非增、趋零，a 相同且正，∫|v-w|<∞。沿基准 v 的阈值定义

\[
\eta(t)=\max_{1\le j\le k}|\Psi_w(\Delta_j(t))-\Psi_v(\Delta_j(t))|.
\]

则

\[
\max_{1\le j\le k}|U_j^w(1)-U_j^v(1)|\le\int_0^1\eta(t)dt. \tag{4.1}
\]

**证明。** 在 [δ,1] 令 E_j=U_j^w-U_j^v，E_0=0。若 E_j 是正的坐标最大值，则 E_j-E_(j-1)>=0；Ψ_w 非增，故

\[
E_j'=
\Psi_w(\Delta_j+E_j-E_{j-1})-\Psi_w(\Delta_j)
+\Psi_w(\Delta_j)-\Psi_v(\Delta_j)
\le\eta(t).
\]

在负的坐标最小值处反向不等式成立。标准有限维最大原理给

\[
\max_j|E_j(1)|\le\max_j|E_j(\delta)|+\int_\delta^1\eta(t)dt.
\]

两套流在零点连续，且 η<=∫|v-w| 有界，令 δ↓0 即得。∎

这条版本只在未扰动阈值上计算 forcing，避免对扰动后阈值的穿越时间作一致估计。

## 5. 平台分裂给出严格改进

反设最优主体在一个正值 y 上有正长平台。其完整水平集（忽略端点）是 I=(r_-,r_+)，长度 L>0。由 v(∞)=0、y>0，r_+<∞。令 m=(r_-+r_+)/2。对 0<ε< y 定义

\[
v_\varepsilon(s)=
\begin{cases}
\max\{v(s),y+\varepsilon\},&s< m,\\
\min\{v(s),y-\varepsilon\},&s\ge m.
\end{cases}                                                  \tag{5.1}
\]

它仍非负、非增、有界且趋零。在平台左半增加 ε，右半减少 ε。平台之外的接缝修正只发生在 0<|v-y|<=ε 的有界强度集合；该集合测度随 ε↓0 趋零。因此

\[
\int_{I^c}|v_\varepsilon-v|\,ds=o(\varepsilon). \tag{5.2}
\]

平台本身的正负改变量积分相消。对 z 不在 [y-ε,y+ε]，它对 stop-loss 的总改变恰好为零；对带内的 z，绝对改变至多 Lε。由 (5.2)，

\[
|\Psi_{v_\varepsilon}(z)-\Psi_v(z)|
\le L\varepsilon\mathbf1_{\{|z-y|\le\varepsilon\}}+o(\varepsilon), \tag{5.3}
\]

其中余项对 z 一致。引理 3.1 说明每条阈值在 y 上的水平集测度为零，故带占用时间

\[
\operatorname{Leb}\{t:|\Delta_j(t)-y|\le\varepsilon\}\to0.
\]

代入时变最大原理，得到

\[
\mathcal J_k(a,v_\varepsilon)-\mathcal J_k(a,v)=o(\varepsilon). \tag{5.4}
\]

而先知分母满足

\[
D_l(a,v_\varepsilon)-D_l(a,v)
=\varepsilon A+o(\varepsilon),\qquad
A=\int_{r_-}^{m}p_l(s)ds-\int_m^{r_+}p_l(s)ds>0. \tag{5.5}
\]

这里 A>0 使用 p_l 在 (0,∞) 的严格下降；即便 r_-=0 或 l>1（p_l'(0)=0）也成立。因为基准最优且 D_l=1，

\[
\mathcal J_k(a,v_\varepsilon)-cD_l(a,v_\varepsilon)
=-cA\varepsilon+o(\varepsilon)<0,
\]

违背全局比较 (1.1)。所以没有正长正平台。

(5.1) 可能使峰值暂时超过 K_l 的人工高度界 1；这不构成问题，因为 (1.1) 对所有有界主体成立。也可以先按分母缩放并再用Section P上端压缩进入 K_l，但这对证明没有必要。

## 6. 尾部抬升排除有限支撑

反设最优主体在 (R_0,∞) 上为零，取有限 R>R_0。令

\[
v_\varepsilon(s)=\max\{v(s),\varepsilon\}\mathbf1_{(0,R]}(s). \tag{6.1}
\]

它仍可行。改变量不超过 ε、支撑在 (0,R]，且所有被修改的值都不超过 ε。因此当 z>=ε 时 stop-loss 不变，而对所有 z>=0，差异至多 Rε。由引理 3.1，Δ_k(t)>0 对每个 t>0，故

\[
\operatorname{Leb}\{t:\Delta_k(t)\le\varepsilon\}\to0.
\]

于是

\[
0\le\mathcal J_k(a,v_\varepsilon)-\mathcal J_k(a,v)
\le R\varepsilon\operatorname{Leb}\{t:\Delta_k(t)\le\varepsilon\}
=o(\varepsilon).                                             \tag{6.2}
\]

另一方面

\[
D_l(a,v_\varepsilon)-D_l(a,v)
\ge\varepsilon\int_{R_0}^R p_l(s)ds,                          \tag{6.3}
\]

其右端是严格正的一阶量，仍违背 (1.1)。因此主体不可能有限支撑。非增性随即给每个有限 s 的右极限严格正。若右连续代表在 s_1< s_2 的值相等，则 [s_1,s_2] 是正长正平台，已被第 5 节排除。因此严格下降，定理 A 完成。∎

## 7. 固定有限价值层数的正间隙

用下列紧参数空间表示至多 m 个正值层：

\[
v(s)=\sum_{i=1}^m b_i\mathbf1_{(0,r_i]}(s),\quad
b_i\ge0,\quad\sum_i b_i\le1,\quad r_i\in[0,\infty].
\]

允许 r_i=∞，以纳入正底值闭包；允许 b_i=0 和重复端点。区间端点在紧化区间 [0,∞] 中取值，映射到 L1(p_l ds) 连续，因为 p_l ds 是有限、无原子的测度。加上 a∈[0,1] 和闭约束 D_l=1，所得 K_(l,m) 是 K_l 的紧子集，准确覆盖至多 m 个正值层的主体。J 下半连续，故其在该子集上达到最小值。定理 A 排除任何此类剖面成为全局最优者：非零有限层主体必有正长正平台，而零主体被 c<1 排除。因此

\[
\delta_{k,l,m}=\min_{K_{l,m}}\mathcal J_k-c>0.
\]

若一个普通有限步极小化序列的层数存在有界子列，先按 D_l=1 归一化，再作Section P上端压缩，将其变为 K_l 中的极小化序列。压缩 v=min(u,J_1(u)) 不会增加不同正值的数量；随后统一缩放也不会增加层数。由上一段的 δ 正间隙矛盾。故层数趋于无穷。∎

## 8. 结论的适用范围

这些结论把“存在有界主体”强化为：任意最优主体必须在整个强度半轴上严格下降、趋零、且具有无限多个不同价值。固定有限原子猜测被严格排除。

本节的无平台结论本身不推出连续性、绝对连续性或全局充分的边界值系统；连续性与接触充分性分别由 N3、N4 证明。接触与覆盖系统使用本节的严格穿越及统一截断误差，不能在 t=0 未经论证地使用无限强度 ODE。非对角渐近 iid transfer 由 N6 证明，all-horizon equality 不由这些结论推出。



---

# N3. Poisson 最优主体的连续性：消除内部跳跃的闭合证明


本节依赖 N2 的统一截断、严格正阈值和时变最大原理，以及 N1 的 c_(k,l)^P<1 引理。

## 1. 结论

沿用 N2 的符号。固定任意有限整数 k,l>=1，设 (a,v) 是 D_l=1 的 Poisson 紧化最优者，c=J_k(a,v)。则 v 有一个在 (0,∞) 上连续、严格下降、严格为正且趋零的代表。令 h=lim_(s↓0)v(s)；该代表连续延拓到 [0,∞)，取 v(0)=h。

本稿只证明连续性，不把连续严格单调自动当作绝对连续、可微或最优解唯一。

## 2. 最优主体的上端被第一阈值覆盖

记 T=J_1(a,v;1)>0。则

\[
h=\|v\|_\infty\le T.                                      \tag{2.1}
\]

**证明。** 若 h>T，取 w=min(v,T)，d=∫(v-T)^+。因为 v(s)→0 且 T>0，d 有限且严格正。对足够大的 R，超额区间均包含在 (0,R] 中，且

\[
\Psi_{v_R}(z)=d+\Psi_{w_R}(z)\quad(0\le z\le T).
\]

原流的各阈值至多 U_1^R(t)<=U_1(t)<=T。因此把漂移 a 改为 a+d、主体改为 w_R，保留同一整套 Bellman 轨道。由唯一性和 R→∞，J_k(a,v)=J_k(a+d,w)。但

\[
D_l(a+d,w)-D_l(a,v)
=\int_0^\infty(v-T)^+(1-p_l(s))ds>0,
\]

与最优性矛盾。∎

由 N2，Δ_1(t) 从 0 严格增加至 T。故每个 y∈(0,h) 都在唯一的 t∈(0,1) 被第一阈值穿越。

## 3. 在一个假设跳跃附近作均值平滑

反设某 r>0 处有跳跃。记左右极限

\[
L=v(r-),\quad B=v(r+),\qquad L>B.
\]

因主体每个有限秩都为正，B>0；但下面证明即使 B=0 也成立。取 0<ε< r/2，令 I_ε=(r-ε,r+ε)，并设

\[
\bar v_\varepsilon=\frac1{2\varepsilon}\int_{I_\varepsilon}v(s)ds,
\qquad
w_\varepsilon(s)=
\begin{cases}
\bar v_\varepsilon,&s\in I_\varepsilon,\\
v(s),&s\notin I_\varepsilon.
\end{cases}                                                  \tag{3.1}
\]

单调性保证 w_ε 仍非负非增，且

\[
\int(w_\varepsilon-v)=0,\qquad
\int|w_\varepsilon-v|\le2h\varepsilon.                     \tag{3.2}
\]

由于 x↦(x-z)^+ 是凸函数，Jensen 给出所有 z>=0 上

\[
d_\varepsilon(z):=\Psi_v(z)-\Psi_{w_\varepsilon}(z)\ge0.     \tag{3.3}
\]

取一个固定闭区间 [z_-,z_+] 严格包含于 (B,L)，且 z_->0。单调函数的左右极限给出，在每侧半区间上，v 分别一致趋于 L 和 B。因此在 z 的有界范围内一致有

\[
\frac{d_\varepsilon(z)}{2\varepsilon}
\longrightarrow
\frac{(L-z)^++(B-z)^+}{2}
-\left(\frac{L+B}{2}-z\right)^+.                            \tag{3.4}
\]

右端在 (B,L) 为严格正，在 [z_-,z_+] 上有一个正的最小值。因此存在 κ>0、ε_0>0，使

\[
d_\varepsilon(z)\ge\kappa\varepsilon
\quad(z\in[z_-,z_+],\ 0<\varepsilon<\varepsilon_0).          \tag{3.5}
\]

取 t_-< t_+ 为 Δ_1 穿越 z_-、z_+ 的时刻。由 z_+< L<=h<=T，

\[
0< t_-< t_+<1,
\quad d_\varepsilon(\Delta_1(t))\ge\kappa\varepsilon
\quad(t\in[t_-,t_+]).                                      \tag{3.6}
\]

## 4. 一阶 Bellman 改进会传到全部容量

记基准与平滑流分别为 U_j、W_j，E_j=U_j-W_j，E_0=0。Jensen 的全局驱动序 (3.3) 和 cooperative Bellman 比较给出

\[
E_j(t)\ge0\quad(0\le t\le1).                               \tag{4.1}
\]

此比较可以先对包含 I_ε 的有限截断使用，然后取极限。时变最大原理及 (3.2) 还给出

\[
\sup_{t\le1}\max_j|E_j(t)|\le2h\varepsilon,
\quad
|\Delta_j^v(t)-\Delta_j^{w_\varepsilon}(t)|\le4h\varepsilon. \tag{4.2}
\]

在 t∈[t_-,1] 上，定义非负割线斜率

\[
q_j^\varepsilon(t)=
-\frac{\Psi_{w_\varepsilon}(\Delta_j^v(t))
-\Psi_{w_\varepsilon}(\Delta_j^{w_\varepsilon}(t))}
{\Delta_j^v(t)-\Delta_j^{w_\varepsilon}(t)}                  \tag{4.3}
\]

（两阈值相等时取任意相应的单侧斜率；积分表达也可给出可测选择）。准确误差方程是

\[
E_j'=d_\varepsilon(\Delta_j^v)
-q_j^\varepsilon E_j+q_j^\varepsilon E_{j-1}.                \tag{4.4}
\]

现在给出独立于小 ε 的常数 M<∞、ρ>0，使

\[
0\le q_j^\varepsilon(t)\le M\quad(1\le j\le k),
\qquad q_j^\varepsilon(t)\ge\rho\quad(2\le j\le k).         \tag{4.5}
\]

首先 η=Δ_k^v(t_-)>0。由 (4.2)，小 ε 时两个流在 [t_-,1] 的全部阈值至少 η/2。于是所有割线率都被

\[
\operatorname{Leb}\{s:w_\varepsilon(s)>\eta/2\}
\le\operatorname{Leb}\{s:v(s)>\eta/2\}+2\varepsilon
\]

控制，右端有统一有限上界 M。

若 k>=2，严格阈值引理给 Δ_2^v(1)< h。选 ζ 满足 Δ_2^v(1)<ζ< h。由阈值随时间非减以及 (4.2)，所有 j>=2 的两套阈值在 [t_-,1] 都小于 ζ（ε 足够小）。因为 ζ< h，存在 ρ>0，使 2ρ< r 且 v(s)>ζ 对 s∈(0,2ρ) 成立。再取 ε< r/2，则平滑不会改变 (0,ρ)，其上的值仍大于 ζ。对小于 ζ 的任意两个阈值，这一强度区间给 Ψ 割线率至少 ρ。因此 (4.5) 成立。k=1 不需要 ρ。

由 (3.3)、(3.6)、(4.1)、(4.4)、(4.5)，与常系数正三角系统比较可得

\[
E_k(1)\ge
\kappa\varepsilon
\int_{t_-}^{t_+}e^{-M(1-u)}
\frac{\rho^{k-1}(1-u)^{k-1}}{(k-1)!}\,du
\ge C\varepsilon,                                         \tag{4.6}
\]

其中

\[
C=\kappa(t_+-t_-)e^{-M}
\frac{\rho^{k-1}(1-t_+)^{k-1}}{(k-1)!}>0.                  \tag{4.7}
\]

k=1 按 ρ^0=1、0!=1 理解。具体的比较系统是 z_1'=-Mz_1+κ ε 1_[t_-,t_+]、z_j'=-Mz_j+ρ z_(j-1)，初值为零；因为 E_j>=0，(4.4) 逐坐标支配它。它的卷积核正是 (4.6)。这完成了“状态 1 的严格改进传到容量 k”的定量证明，不依赖未经论证的严格单调口号。

## 5. 分母只损失二阶，故跳跃不可能最优

由于 p_l 在 r 的紧邻域上 Lipschitz，设其局部 Lipschitz 常数为 L_p。由零均值及 (3.2)，

\[
\begin{aligned}
|D_l(a,w_\varepsilon)-D_l(a,v)|
&=\left|\int_{I_\varepsilon}(w_\varepsilon-v)(p_l(s)-p_l(r))ds\right|\\
&\le L_p\varepsilon\int_{I_\varepsilon}|w_\varepsilon-v|ds
\le2hL_p\varepsilon^2.                                    \tag{5.1}
\end{aligned}
\]

事实上分母弱下降，但绝对值界已经足够。结合 (4.6)、D_l(a,v)=1、J_k(a,v)=c，

\[
\mathcal J_k(a,w_\varepsilon)-cD_l(a,w_\varepsilon)
\le-C\varepsilon+2chL_p\varepsilon^2<0
\]

对足够小 ε 成立，违背全局比较 J_k>=cD_l。故不存在任意内部跳点 r>0。

单调函数只能有跳跃型不连续，因此 v 在 (0,∞) 连续。与 N2 的无平台、无有限支撑、零底值结合，得到第 1 节所述连续严格下降主体。定义 v(0)=h 则在上端也右连续。∎

## 6. 使用边界

无跳跃证明利用了上端覆盖 h<=Δ_1(1)，并明确建立了从第一容量到第 k 容量的正传播系数。它没有使用最优主体的可微性、占用概率可微性、经典零初值无限强度 ODE或未证明的 KKT 充分性。

N4 的覆盖接触等式 Q(v(s))=c p_l(s) 使用这里的连续双射 (0,∞)→(0,h)，从而该等式遍历全部活动值，不会跳过一段值域。



---

# N4. Unique Poisson extremal body, a sufficient contact system, and its endpoint cusp


This section concerns the Poisson compactification in Section P. The uniform iid transfer is proved in N6; equality with the all-horizon infimum is not asserted here. Every use of a drift coordinate keeps the zero-capacity boundary at zero.

## 1. Setting and dependencies

Fix finite integers k,l>=1. Write

\[
p_l(r)=e^{-r}\sum_{i=0}^{l-1}r^i/i!,\quad
D_l(a,v)=a+\int_0^\infty v(r)p_l(r)\,dr,
\quad \Psi_v(z)=\int_0^\infty(v(r)-z)^+\,dr.
\]

The compactification in Section P supplies an attained minimum c=c^P_(k,l), homogeneous global comparison J_k(a,v)>=cD_l(a,v), and a>0 for every minimizing pair. The capacity-reduction lemma in N1 proves c<1 for all finite k,l. The no-platform and no-jump proofs in N2 and N3 then show that every minimizing pair has a representative with

\[
a>0,\quad v(0)=h>0,\quad v\text{ continuous and strictly decreasing on }[0,\infty),
\quad v(r)>0\ (r<\infty),\quad v(r)\to0.
\tag{1.1}
\]

Continuity at zero means the right limit. For the Bellman flow U_j(t), U_0=0, define x_j=U_j-U_(j-1). The companion proofs establish uniform cutoff convergence, U_j(0)=0, and, for t>0,

\[
U_j'=a+\Psi_v(x_j),\qquad
x_1>x_2>\cdots>x_k>0,
\tag{1.2}
\]

all x_j strictly increasing, x_j(t)< h for j>=2, and h<=x_1(1). There is no assumption that integral v is finite and no appeal to a classical ODE at the singular initial point.

Let q(y)=Leb{r:v(r)>y}; thus q is the continuous inverse of v on (0,h), equals zero for y>=h, and is finite for every y>0. Set q_j(t)=q(x_j(t)).

## 2. Adjoint occupancy, with no regularity assumption at t=0

For t in (0,1], define rho by the terminal-value system

\[
\rho_j'(t)=q_j(t)\rho_j(t)-q_{j+1}(t)\rho_{j+1}(t),
\quad 1\le j\le k,
\quad \rho_k(1)=1,\quad \rho_j(1)=0\ (j< k),
\tag{2.1}
\]

where the j=k incoming term is zero. On each [delta,1] this is an ordinary continuous-coefficient linear system, and these solutions agree on their overlaps. Equivalently, rho_j(t) is the probability of j remaining slots at calendar time 1-t in the pure-death chain started at k, with rate q_j(t) in state j. State zero is absorbing. Thus 0<=sum rho_j<=1. Since q_j>0 for j>=2 on (0,1], rho_j(t)>0 for every j and every 0< t<1; the possibility q_1=0 near t=1 does not prevent occupancy of state one.

Define

\[
B=\int_0^1\sum_{j=1}^k\rho_j(t)\,dt,
\qquad
A(y)=\int_0^1\sum_{j=1}^k\rho_j(t)\mathbf1_{\{y>x_j(t)\}}\,dt.
\tag{2.2}
\]

A is continuous, A(0)=0, 0<=A<=B, and is strictly increasing on (0,h). Indeed, the first threshold crosses every interior value, with strictly positive rho_1 on the corresponding time interval. Continuity follows from dominated convergence and the strictly increasing thresholds, whose positive-value level sets have time measure zero.

There is an exact Euler/occupancy identity

\[
J_k(a,v)=aB+\int_0^\infty v(r)A(v(r))\,dr.
\tag{2.3}
\]

**Proof.** On [delta,1], differentiation and cancellation of the adjacent terms give

\[
\frac d{dt}\sum_j\rho_jU_j
=a\sum_j\rho_j+\sum_j\rho_j\int_0^{q_j(t)}v(r)\,dr.
\]

All terms on the right are nonnegative. Integrate, then let delta decrease to zero. The boundary term is bounded by max_j U_j(delta), which tends to zero by the uniform tail-deletion lemma. Monotone convergence proves (2.3), including finiteness of its final integral. No unweighted integrability of v is required. ∎

## 3. Local zero-mass variations avoid the singular initial point

Let g be continuously differentiable and compactly supported in (0,h), put w(r)=g(v(r)), and assume integral w=0. Its support is a compact rank interval. For sufficiently small positive or negative epsilon, v_epsilon=v+epsilon w remains nonnegative, continuous, strictly decreasing and bounded: the value map y->y+epsilon g(y) is increasing and unchanged near the endpoints.

The derivative of the final Bellman value is

\[
\left.\frac d{d\varepsilon}J_k(a,v_\varepsilon)\right|_{0}
=\int_0^\infty w(r)A(v(r))\,dr.
\tag{3.1}
\]

**Proof with the initial-point issue exposed.** Choose 0< b< h such that every altered value is above b, for all sufficiently small epsilon. At every z< b,

\[
\Psi_{v_\varepsilon}(z)-\Psi_v(z)=\varepsilon\int w=0.
\]

Since x_1(t)->0, there exists tau>0 such that all original thresholds are below b on [0,tau]. On every [delta,tau], the time-dependent maximum principle bounds the sup-norm difference of the two flows by their difference at delta, because the forcing on the original thresholds vanishes. Both flows have zero limits at zero; letting delta decrease to zero makes the two entire flows exactly equal on [0,tau]. This does not invoke a classical uniqueness theorem at the singular initial point. On [tau,1], all thresholds stay uniformly positive. The functions Psi are C^1 in z, with derivative -q(z); the first derivative in epsilon is

\[
G_w(z)=\int_{\{v(r)>z\}}w(r)\,dr.
\]

This differentiation is uniform on the compact threshold range: within the compact support of w the measure of a shrinking value band tends uniformly to zero, because v has a continuous strictly monotone inverse. Standard finite-interval ODE differentiation therefore gives

\[
Y_j'=G_w(x_j)-q_j(Y_j-Y_{j-1}),\quad Y_j(\tau)=0.
\]

Integrating against (2.1) gives Y_k(1)=integral_tau^1 sum rho_j G_w(x_j). Extending the integral to zero adds nothing because G_w(x_j)=integral w=0 for t< tau. Fubini on the compact support of w proves (3.1). ∎

For an optimal pair, homogeneity allows us to use the unrestricted nonnegative monotone cone rather than impose the normalization during the variation. Therefore both signs of epsilon yield

\[
\int_0^\infty w(r)\,[A(v(r))-c p_l(r)]\,dr=0.
\tag{3.2}
\]

Such zero-mass test functions imply that the continuous function in brackets is constant on (0,infinity). To see this without assuming differentiability of v, approximate any compactly supported continuous rank test function by g(v(r)), using the homeomorphism between its compact rank interval and its value interval; smooth value functions are dense there. Subtract a fixed smooth value test function of integral one to impose the zero-mass condition. This proves that the functional is multiplication by a single constant on all compact rank intervals. Its constant is zero, since v(r)->0, A(0)=0 and p_l(r)->0 as r->infinity.

We have proved the **pointwise contact equality**

\[
\boxed{A(v(r))=c\,p_l(r)\quad\text{for every }r>0.}
\tag{3.3}
\]

Inserting (3.3) into (2.3), and using J_k=cD_l and a>0, gives

\[
\boxed{B=c.}\tag{3.4}
\]

This proves the escaped-coordinate stationarity without differentiating the singular initial problem with respect to a.

## 4. Endpoint attachment and local absolute continuity

Letting r decrease to zero in (3.3) gives A(h)=c=B. If h< x_1(1), the first threshold is above h on an interval strictly inside (0,1), where rho_1>0. The definition of A would then give A(h)< B. Combined with the cap bound from N3 h<=x_1(1), this proves

\[
\boxed{h=x_1(1).}\tag{4.1}
\]

Let tau_j(y) be the inverse of x_j when 0< y< x_j(1), and set tau_j(y)=1 when y>=x_j(1). Then

\[
A(y)=\sum_j\int_0^{\tau_j(y)}\rho_j(t)dt.
\tag{4.2}
\]

Away from the finitely many endpoint values x_j(1),

\[
A'(y)=\sum_{j:y< x_j(1)}
\frac{\rho_j(\tau_j(y))}{x_j'(\tau_j(y))}>0
\qquad(0< y< h).
\tag{4.3}
\]

On any compact subinterval of (0,h), these derivatives are bounded above and bounded away from zero, allowing the finitely many one-sided junctions. This follows from positivity and continuity of x_j', positivity of rho_1 at the inverse first threshold, and separation from t=0 and t=1 for that first term. Thus A and its inverse are locally Lipschitz. Formula (3.3) implies that v is locally absolutely continuous, locally Lipschitz, and

\[
v'(r)=\frac{c p_l'(r)}{A'(v(r))}<0
\tag{4.4}
\]

wherever A' exists. The only possible jump of A' inside (0,h) is at x_k(1), because rho_j(1)=0 for j< k and rho_k(1)=1. Accordingly v is C^1 away from the corresponding rank, with finite one-sided derivatives there. This statement does not assert a global finite derivative at either endpoint.

## 5. A global certificate and an exact nonnegative residual

The contact system is **sufficient**, not just a necessary stationarity condition. Take a pair satisfying (1.1), its positive Bellman flow and the adjoint (2.1), and suppose its coefficients obey (3.3)-(3.4) for a positive c. For every bounded nonnegative nonincreasing competitor w and every b>=0,

\[
\boxed{J_k(b,w)\ge bB+\int_0^\infty w(r)A(v(r))\,dr
=cD_l(b,w).}\tag{5.1}
\]

**Proof.** First use a finite-rank cutoff of w. Its Bellman flow W_j has margins z_j=W_j-W_(j-1), and for each t>0

\[
\Psi_w(z_j)\ge\int_0^{q_j(t)}(w(r)-z_j)dr.
\]

Multiply the differential inequality by the nonnegative adjoint weights rho and integrate over [delta,1]. The lower boundary term sum rho_j(delta)W_j(delta) is nonnegative. Dropping it, then letting delta decrease to zero, yields the first inequality. Finally increase the cutoff to infinity, using the definition of J by increasing cutoffs and monotone convergence of the reward integral. This argument covers a positive floor in w and does not require that its infinite-rank flow have zero initial value. ∎

For a competitor having zero floor and the regular positive flow of an optimal pair, there is the stronger **exact gap identity**

\[
\boxed{J_k(b,w)-cD_l(b,w)
=\int_0^1\sum_j\rho_j(t)R_j^w(t)dt,}\tag{5.2}
\]

where

\[
R_j^w(t)=\Psi_w(z_j(t))-
\int_0^{q_j(t)}(w(r)-z_j(t))dr\ge0.
\tag{5.3}
\]

To prove (5.2), use equality plus this residual in the preceding derivative computation. The boundary term tends to zero by uniform cutoff convergence; the reward and residual integrals are nonnegative, so monotone convergence is legitimate. The reward term converges to cD_l by contact. The residual measures exactly the loss from accepting the baseline rank interval instead of the competitor's optimal interval. It is not an unproved duality assertion.

## 6. Uniqueness of the entire normalized extremal pair

Let (a,v) and (b,w) be two minimizers with D_l=1. Both have all the regularity proved above. In (5.2) the left side is zero. Since every rho_j(t)>0 for 0< t<1 and the residuals are nonnegative continuous there, all residuals vanish identically.

For a continuous strictly decreasing w, the maximizer of integral_E(w-z) over rank sets E is, up to null sets, its unique positive interval [0,q_w(z)). Thus R_j^w(t)=0 forces

\[
q_v(x_j(t))=q_w(z_j(t))\quad(0< t<1,\ 1\le j\le k).
\tag{6.1}
\]

In particular the first rank-threshold paths agree. On the whole open interval, endpoint attachment gives 0< x_1(t)< h and 0< z_1(t)<||w||_infinity. Differentiating the scalar first-capacity equations is valid there and gives

\[
x_1''(t)=-q_v(x_1(t))x_1'(t),\qquad
z_1''(t)=-q_w(z_1(t))z_1'(t).
\]

Both derivatives are strictly positive, so (6.1) makes their logarithmic derivatives equal. Therefore z_1'=lambda x_1' for one lambda>0. Their zero initial limits imply z_1=lambda x_1. The common rank-threshold path ranges continuously from infinity to zero as t ranges from zero to one, hence

\[
w(r)=\lambda v(r)\quad(r>0).
\]

At t=1 the first equation gives x_1'(1)=a and z_1'(1)=b because the stop-loss vanishes at the attached top endpoint. Thus b=lambda a. Finally D_l=1 forces lambda=1.

**Theorem.** For every finite k,l>=1, the Poisson compactified problem has exactly one normalized minimizing pair, up to equality almost everywhere of the rank profile. It is characterized by the Bellman, adjoint and contact equations above, which give a globally sufficient certificate. Its escape coordinate is positive; its body is positive at every finite rank, continuous, strictly decreasing to zero and locally absolutely continuous. No fixed finite number of reward levels can attain or approximate the optimum with vanishing error while that number stays bounded.

The theorem is not a statement that a general nonlinear system has been numerically solved. The companion uniform iid transfer section establishes the off-diagonal asymptotic connection separately; the all-horizon question remains open.

## 7. Universal top-end cusp

Assume k>=2, and put

\[
Q_* = \prod_{j=2}^k q_j(1)>0.
\]

Each factor is finite and positive because 0< x_j(1)< h. Near calendar time s=0 the finite-rate death chain must make exactly k-1 transitions to occupy state one. Iterated integration of its continuous-coefficient triangular equations gives

\[
\rho_1(1-s)=\frac{Q_*}{(k-1)!}\,s^{k-1}+o(s^{k-1}).
\tag{7.1}
\]

As y increases to h, only the first term of (4.2) has not saturated, since x_j(1)< h for all j>=2. Also x_1'(1)=a>0. Thus

\[
B-A(y)=\int_{\tau_1(y)}^1\rho_1(t)dt
\sim\frac{Q_*}{k!a^k}(h-y)^k.
\tag{7.2}
\]

Since 1-p_l(r)~r^l/l! at r=0, contact gives the exact asymptotic

\[
\boxed{h-v(r)\sim
a\left(\frac{c k!}{l!Q_*}\right)^{1/k}r^{l/k}
\quad(r\downarrow0).}\tag{7.3}
\]

For k=1 the same formula holds with the empty product Q_*=1, because rho_1(1)=1 and B-A(y)~(h-y)/a. Consequently the top-body cusp has exponent l/k; in particular the top derivative diverges when l< k, is finite and nonzero when l=k, and tends to zero when l>k. The last derivative statement follows from (4.3)-(4.4) and the same expansions, rather than from differentiating an arbitrary asymptotic equivalence without justification.

## 8. Scope

This section proves uniqueness and global sufficiency for the bounded Poisson compactification and gives its upper endpoint law. Section N6 proves the uniform off-diagonal iid lower transfer and matching upper transfer. The contact system alone does not provide certified numerical values or a finite-dimensional nonsingular solver for every pair. Equality between the all-horizon iid infimum and the Poisson constant does not follow from this section. Coverage duality, classical one-choice extremal theory, and the fixed-capacity diagonal continuum predecessor are credited as prior work.



---

# N5. 接触定理的三个直接推论


本节依赖 Section P、N4 的存在、唯一性、接触式及局部正则性。

记唯一的归一化 Poisson 最优者为 (a_*,v_*)，D_l(a_*,v_*)=1；为简化公式，本节暂写 a,v,h,c。N4已得 a>0，v(0)=h、v(r)严格下降至0，且在(0,∞)局部绝对连续。

## 推论 1：主体全局绝对连续且导数总量恰为顶高

存在 v'∈L1(0,∞)，使每个 r>=0 均有

\[
v(r)=h+\int_0^r v'(s)\,ds,
\qquad v'(s)<0\text{ 对几乎处处 }s>0,
\qquad \int_0^\infty|v'(s)|\,ds=h.                         \tag{C1}
\]

因此 v 在每个闭区间[0,R]绝对连续，并满足无界半轴上的通常全局绝对连续性定义。端点导数可能无界，并不妨碍绝对连续性。

**证明。** 对0<δ< R<∞，局部绝对连续性与单调性给

\[
\int_\delta^R|v'(s)|ds=v(\delta)-v(R).
\]

先 δ↓0 再 R↑∞，用 v(δ)→h、v(R)→0 和单调收敛得 ∫|v'|=h。对固定r，局部微积分基本定理给 v(r)-v(δ)=∫_δ^r v'；令δ↓0得到(C1)。积分表示及v'可积给绝对连续性，包括对任意有限组互不相交区间的统一小总长度控制。严格负性由接触微分公式 c p_l'(r)/A'(v(r)) 得到，唯一可能的内部接合点不影响几乎处处断言。∎

## 推论 2：端点导数的精确渐近式

定义

\[
Q_* =\prod_{j=2}^k q_j(1),\qquad
K=a\left(\frac{c k!}{l!Q_*}\right)^{1/k},                  \tag{C2.1}
\]

k=1时空积取1。N4已证 h-v(r)∼K r^(l/k)。更精确地，在r↓0时

\[
\boxed{v'(r)\sim-\frac{l}{k}K r^{l/k-1}.}                 \tag{C2.2}
\]

因此当l< k时右导数趋于负无穷；l=k时趋于有限负值-K；l>k时趋于0。

**证明。** 对足够接近h的y，所有j>=2的阈值已饱和，所以

\[
A'(y)=\frac{\rho_1(\tau_1(y))}{x_1'(\tau_1(y))}.
\]

利用N4的前向占用展开、x'_1(1)=a以及逆函数展开，得到

\[
A'(y)\sim
\frac{Q_*}{(k-1)!a^k}(h-y)^{k-1}.                         \tag{C2.3}
\]

k=1时右端为1/a，与ρ_1(1)=1一致。另一方面

\[
p_l'(r)=-\frac{e^{-r}r^{l-1}}{(l-1)!}
\sim-\frac{r^{l-1}}{(l-1)!}.
\]

代入 v'=c p_l'/A'(v) 及 h-v∼K r^(l/k)，得

\[
v'(r)\sim-
\frac{c(k-1)!a^k}{Q_*(l-1)!K^{k-1}}
 r^{l/k-1}.
\]

由K^k=a^k c k!/(l!Q_*)，系数恰等于(l/k)K。该推导使用了A'的独立展开，没有对一般渐近等价式作未经许可的形式求导。足够靠近0时v的值在x_2(1)之上（k=1没有内部接合点），故这一带的v确实C^1，(C2.2)是点态导数渐近式。∎

## 推论 3：所有 Poisson 紧化近极值序列收敛至同一主体与逃逸量

设(a_m,v_m)∈K_l且

\[
\mathcal J_k(a_m,v_m)\longrightarrow c.
\]

则整个序列满足

\[
\boxed{|a_m-a_*|+\int_0^\infty|v_m(r)-v_*(r)|p_l(r)dr
\longrightarrow0.}                                      \tag{C3.1}
\]

若选取各v_m的单调代表，则对每个0<α<β<∞还有

\[
\sup_{\alpha\le r\le\beta}|v_m(r)-v_*(r)|\longrightarrow0. \tag{C3.2}
\]

**证明。** K_l 在(C3.1)的度量下紧。任一子列可再抽收敛子列，其极限(a_0,v_0)由J的下半连续性满足

\[
c\le\mathcal J_k(a_0,v_0)
\le\liminf_m\mathcal J_k(a_m,v_m)=c.
\]

故它是最优者；N4的唯一性给(a_0,v_0)=(a_*,v_*)。若原序列不收敛，可取一条始终位于某固定正距离之外的子列，再抽紧收敛子列，产生矛盾。因此(C3.1)对整个序列成立。

在每个正秩点r，单调性和极限v_*的连续性把加权L1收敛提升为点态收敛：若v_m(r)至少高出v_*(r)一个固定量，则左侧一个短区间上的误差也至少为该量的一半；低于时使用右侧区间。由于p_l严格为正，两种情形都违反加权L1收敛。最后在包含[α,β]的稍大紧区间选择有限网格，使v_*的网格振幅任意小，以两端点的单调夹逼控制每格内的v_m，得到(C3.2)。∎

**范围限制。** 此推论只针对 Poisson 紧化问题，本身不识别任意原始 iid 最坏分布序列的极限。非对角渐近 transfer 在 N6 中证明；all-horizon equality 不由该 transfer 推出。此推论也不声称 v_m 在含 r=0 的区间上一致收敛：一个高度受界但宽度趋零的额外顶端层，在紧化度量中可以消失。



---


# N6. Uniform de-Poissonization for every fixed pair of budgets

Poissonization and the fixed-capacity diagonal continuum equivalence are prior work, including [FCL]. This section records a distribution-uniform transfer for every fixed pair of budgets.

## 1. Statement and notation

Fix finite k,l>=1. Use **total reward** ratios in this section:

\[
c_{n;k,l}=\inf_F\frac{V_{n,k}(F)}{P_{n,l}(F)},\qquad
c^P_{k,l}=\inf_v\frac{J_k(0,v)}{D_l(0,v)},
\]

where the second infimum is over bounded nonnegative nonincreasing finite-rank profiles of positive denominator. The compactification in Section P identifies it with the attained escape-plus-body minimum. The original problem's mean-reward ratios multiply both constants by l/k.

**Theorem.** For every fixed k,l,

\[
\lim_{n\to\infty}c_{n;k,l}=c^P_{k,l}.
\tag{1.1}
\]

More explicitly, for n>=max(k,l), any 0< m< n, and e_(m,n)=E[(Pois(m)-n)^+],

\[
c_{n;k,l}\ge c^P_{k,l}\frac mn-
\left(\frac{c^P_{k,l}}n+\frac1l\right)e_{m,n}.
\tag{1.2}
\]

The bound is uniform over every nonnegative finite-positive-mean F, including laws depending on n and laws with no common moment bound above the first moment. It therefore justifies interchanging the lower bound and the worst-case infimum.

## 2. A feasible online coupling

Let N~Pois(m), independent of an infinite iid sequence of marks X_i~F. The arrivals over calendar time [0,1] have rate m. Write J_m(F) and P_m(F) for the Poisson online and prophet values with capacities k and l.

The definition of c^P gives

\[
J_m(F)\ge c^P_{k,l}P_m(F).\tag{2.1}
\]

For bounded F this is the finite-rank profile v(s)=F^{-1}(1-s/m), 0< s< m, with zero elsewhere (with any compatible generalized quantile convention). For unbounded F, clip its marks at M, use (2.1), and let M tend to infinity. The total expected clipping error is at most mE[(X-M)^+], which tends to zero; thus both the online and prophet limits are justified.

A decision maker facing exactly n iid marks can generate independent rate-m exponential interarrival times as private randomness. It runs any Poisson online policy on the observed prefix whose simulated arrival time is at most one, stopping after the nth observation if necessary. This policy is feasible in the original full-history randomized online model. It does not use unseen marks or a future total arrival count.

Couple it with the same policy on the entire Poisson process. All decisions before the nth mark agree. Any reward lost afterwards is bounded pathwise by the sum of all marks after n and before time one. Hence, after taking a supremum or an arbitrarily near-optimal Poisson policy,

\[
V_{n,k}(F)\ge J_m(F)-E[X]E[(N-n)^+].\tag{2.2}
\]

The factorization is valid because the mark sequence is independent of N. No independence between a policy's decisions and its rewards is being assumed.

## 3. A prophet comparison with the same distribution

For a deterministic r<=n, couple r iid marks to a uniformly selected r-subset of n iid marks. The sum of the top l marks in that subset is at least the sum of those original top-l marks that happened to be included. Conditional on the n marks, every one of them is included with probability r/n (randomize ties independently if desired). Thus

\[
P_{r,l}(F)\ge\frac rnP_{n,l}(F),\qquad 0\le r\le n,
\]

where for r< l all r marks are counted. For r>=n monotonicity gives P_(r,l)>=P_(n,l). Averaging over N yields

\[
P_m(F)\ge\frac{E\min(N,n)}nP_{n,l}(F)
=\frac{m-e_{m,n}}nP_{n,l}(F).\tag{3.1}
\]

Also P_(n,l)(F)>=lE[X], since n>=l and the top-l sum dominates the sum of any fixed l marks. Combine (2.1), (2.2), and (3.1), divide by the positive prophet value, and take the infimum over F. This proves (1.2).

## 4. An explicit uniform rate for the lower transfer

The Poisson shift identity and its exponential Markov bound give

\[
e_{m,n}\le E[N\mathbf1_{\{N\ge n+1\}}]
=m\Pr\{\operatorname{Pois}(m)\ge n\}
\le m\exp\{-n\log(n/m)+n-m\}
\le m\exp\{-(n-m)^2/(2n)\}.\tag{4.1}
\]

For the last step, put d=(n-m)/n and use -log(1-d)-d>=d^2/2. If n>=32, take m=n-sqrt(6n log n)>0. Then e_(m,n)<=n^-2 and

\[
c_{n;k,l}\ge c^P_{k,l}\left(1-\sqrt{\frac{6\log n}{n}}\right)
-\left(\frac{c^P_{k,l}}n+\frac1l\right)n^{-2}.
\tag{4.2}
\]

In particular liminf_n c_(n;k,l)>=c^P_(k,l). The rate is a convenient uniform bound, not a claimed sharp convergence rate.

## 5. Matching sparse iid laws

Fix a bounded finite-rank profile v supported in (0,R], with D_l(0,v)>0. For n>=R, let F_n put probability R/n on a draw v(U), U uniform on (0,R], and the remaining probability on zero. For a threshold z>=0,

\[
E_{F_n}[(X-z)^+]=\frac1n\Psi_v(z).
\]

The discrete Bellman recurrence is therefore exactly the explicit Euler scheme with step 1/n for the Poisson Bellman ODE, evaluated at times t/n. For fixed R and v, the vector field is Lipschitz: the stop-loss function has Lipschitz constant R, and each margin changes by at most twice the sup-norm change of the value vector. The exact flow has bounded derivative on [0,1]. Its one-step local defect is O(n^-2); the error recurrence e_(t+1)<=(1+2R/n)e_t+O(n^-2) gives a uniform O(n^-1) global error. Consequently

\[
V_{n,k}(F_n)\longrightarrow J_k(0,v).\tag{5.1}
\]

The prophet identity is

\[
P_{n,l}(F_n)=\int_0^R v(s)\Pr\{\operatorname{Bin}(n-1,s/n)\le l-1\}\,ds.
\tag{5.2}
\]

It follows either from randomized ranks or by summing the expected contribution of each mark to the top-l sum. The binomial probability tends pointwise to p_l(s); the integrand is bounded by v(s), integrable on (0,R]. Dominated convergence yields P_(n,l)(F_n)->D_l(0,v).

Thus limsup_n c_(n;k,l)<=J_k(0,v)/D_l(0,v). Infimize over these ordinary profiles to obtain the reverse inequality in (1.1). Escaped means are already approached by the finite-rank rare-spike recovery in Section P; the order is to fix such a profile first, then take n to infinity. There is no simultaneous unproved uniform Euler limit over moving singular profiles.

## 6. Consequences and remaining distinction

The unique normalized Poisson extremal pair and its globally sufficient contact certificate now describe the sharp asymptotic constant for every fixed pair (k,l), not only the diagonal. Matching iid laws follow by first cutting off the body, approximating it by finite steps, and replacing the escape coordinate by a narrow high spike, then applying the sparse iid embedding. These are successive limits; no rate uniform in all those regularizations is asserted here.

The theorem does **not** establish

\[
\inf_{n\ge\max(k,l)}c_{n;k,l}=c^P_{k,l}.
\]

A finite horizon could in principle lie below the limiting value. The explicit error term in (1.2) cannot be removed by simply sending n to infinity when the disputed horizon is fixed. The all-horizon equality or a structural separation remains an independent question.

Fixed-capacity diagonal continuum equivalence and Poisson policy verification already appear in [FCL]. The uniform comparison here also covers off-diagonal budgets. Poissonization and diagonal equivalence are credited foundations; the unique extremal body, contact rigidity and endpoint law are separate statements proved in N1–N5.



---

# References cited in the foundations

**[FCL]** *Asymptotic i.i.d. prophet inequalities: fixed-capacity limits and certified two-unit bounds*, fixed public candidate manuscript, repository `ipitchford/iid-multiunit-prophet-limits`, commit `30789207c579d1a873e507fc7b22820056815093`, `paper.md` blob `0a021468b406a220eb373cf4a275d81eb7be48d4`. Theorem 2, Proposition 5, and Discussion. [Fixed manuscript](https://github.com/ipitchford/iid-multiunit-prophet-limits/blob/30789207c579d1a873e507fc7b22820056815093/paper.md). DOI reported by that manuscript: `10.5281/zenodo.23404235`. Its unrefereed status does not remove the need to credit its public claims.

**[MGLP]** M. Molina, N. Gast, P. Loiseau, V. Perchet, *Prophet Inequalities: Competing with the Top \(\ell\) Items is Easy*, arXiv `2408.07616v2`, SODA 2025. Theorem 1.1 gives the strict single-choice constant; Sections 4 and 8.8 give the matching upper construction. Section 5.2 explicitly leaves general multi-choice tightness conjectural. [Fixed-version primary text](https://arxiv.org/html/2408.07616v2).

**[BPS]** J. Brustle, S. Perez-Salazar, V. Verdugo, *Splitting Guarantees for Prophet Inequalities via Nonlinear Systems*, arXiv `2406.17767v2`. Exact finite-horizon formulations and nonlinear-system lower guarantees are prior work; they are not used as exact general multi-choice constants here. [Fixed-version primary text](https://arxiv.org/html/2406.17767v2).



---

# Part H. Horizon concavity, an order-1/n transfer, and the finite algebraic alternative

## 1. Notation and credited dependencies

Fix positive integers `k, ell` and let `n >= n0 := max(k,ell)`.
For a known nonnegative law `F` with `0 < mu := E_F X < infinity`, write

\[
 V_{t,j}(F)=\sup_\pi E_F[\text{sum accepted from }t\text{ iid marks with }j\text{ choices}],
 \qquad P_{t,\ell}(F)=E_F[\text{sum of the top }\min(t,\ell)\text{ marks}].
\]

The policies have the original full-history and independent-randomization
permissions. This section uses **total-reward ratios**

\[
 c_n=\inf_F V_{n,k}(F)/P_{n,\ell}(F),\quad
 c_* = \inf_{n\ge n_0}c_n,\quad c_P=c^P_{k,\ell}.
\tag{H.1}
\]

Multiply all three by `ell/k` to obtain the mean-reward convention in the
original problem. The inherited N6 theorem proves `c_n -> c_P`; its compact
Poisson formulation, the finite boundary compactification, and the reachable
threshold support theorem are **credited inherited results**. None is counted
again as a new result here. We use the finite boundary statement as follows:
for `ell< n`, `c_n` is attained by a pair `(B,a)` satisfying

\[
 B\in\mathcal P([0,1]),\quad 0\le a\le1/n,\quad
 D(B,a):=P_{n,\ell}(B)+na=1,
\tag{H.2}
\]

with boundary Bellman values

\[
 U_{0,j}=U_{t,0}=0,\qquad
 U_{t,j}=a+E_B\max\{U_{t-1,j},X+U_{t-1,j-1}\}\quad(j\ge1).
\tag{H.3}
\]

Every minimizing body is supported on zero and the reachable thresholds
`U_{s,j}-U_{s,j-1}`, with

\[
 I_{n,k}=\{(s,j):1\le s\le n-1,
 \max(1,k-n+s+1)\le j\le\min(k,s)\},\qquad |I_{n,k}|=k(n-k).
\tag{H.4}
\]

The results below strengthen the inherited lower transfer and give an exact
finite-dimensional, degeneracy-inclusive description of finite alternatives.
They do not prove that a below-limit alternative occurs, or that it never occurs.

## 2. Horizon concavity for the unrestricted online optimum

**Lemma H1.** For every fixed `F` and every integer `j>=1`, the sequence
`t -> V_{t,j}(F)` on nonnegative integers is nondecreasing and concave. If
`N~Pois(n)` is independent of iid marks, and `J_n(F)` is the optimal reward
from the rate-`n` marked Poisson process on `[0,1]` with capacity `k`, then

\[
 J_n(F)\le E[V_{N,k}(F)]\le V_{n,k}(F).
\tag{H.5}
\]

**Proof.** Put

\[
 G(z)=E\min(X,z),\quad \psi(z)=E(X-z)_+=\mu-G(z),\quad f(z)=z-G(z),
 \qquad d_{t,j}=V_{t,j}-V_{t,j-1}.
\]

On `[0,infinity)`, both `G` and `f` are nondecreasing; `G` is
1-Lipschitz and `f` is its nonnegative complementary increment. The Bellman
recursion gives

\[
 d_{t,1}=f(d_{t-1,1})+\mu,\qquad
 d_{t,j}=f(d_{t-1,j})+G(d_{t-1,j-1})\quad(j\ge2).
\tag{H.6}
\]

The zero initial row and these nonnegative right-hand sides give
`d_{t,j}>=0`. The map from one whole row `d` to the next is coordinatewise
nondecreasing. Its first step is coordinatewise at least its zero initial row.
Induction therefore proves `d_{t+1,j}>=d_{t,j}` for every `t,j`.
There is no restriction `j<=t`; spare capacity is correctly retained in this
recursion. Now

\[
 V_{t+1,j}-V_{t,j}=\psi(d_{t,j})
\]

is nonnegative and nonincreasing in `t`, proving horizon concavity.

For the first inequality in (H.5), revealing the total arrival count `N` before
the Poisson experiment can only help the decision maker. Conditional on `N=r`,
the chronological marks are `r` iid draws from `F`. Arrival times are independent
of the marks and provide, at most, independent randomization already allowed in
`V_{r,k}`. Thus every Poisson policy has conditional expected reward at most
`V_{r,k}`. For the second inequality, linearly interpolate the concave sequence
`V_{t,k}` between integers and apply Jensen at `E N=n`. Integrability is valid
because `0<=V_{r,k}<=r mu`. This proves (H.5). ∎

The conditioning argument is an upper bound on the value of the Poisson
experiment. It does not give a finite-horizon policy forbidden knowledge of an
unobserved count.

## 3. A uniform prophet comparison

Let

\[
 H_B(n,\ell;p)=E\min\{\operatorname{Bin}(n,p),\ell\},\qquad
 H_P(\lambda,\ell)=E\min\{\operatorname{Pois}(\lambda),\ell\}.
\]

**Lemma H2.** For integers `n>ell>=1` and `0<=p<=1`,

\[
 H_P(np,\ell)\ge\left(1-\frac\ell n\right)H_B(n,\ell;p).
\tag{H.7}
\]

Consequently, if `P^P_{n,ell}(F)` is the Poisson prophet value at rate `n`,

\[
 P^P_{n,\ell}(F)\ge\left(1-\frac\ell n\right)P_{n,\ell}(F)
\tag{H.8}
\]

for every admissible `F`, without a tail or moment assumption beyond its finite
mean.

**Proof.** If `B~Beta(ell,n-ell)` and `G~Gamma(ell,1)`, the elementary derivative
identities for the two capped counts give

\[
 H_B(n,\ell;p)=nE\min(p,B),\qquad H_P(np,\ell)=E\min(np,G).
\tag{H.9}
\]

For example, the derivative of the first expression in `p` is
`n Pr{Bin(n-1,p)<=ell-1}`, the survival function of the `ell`th order
statistic among `n-1` uniforms, multiplied by `n`; both sides vanish at zero.
The second identity follows from the survival function of an Erlang waiting time.

Here is a direct coupling, so no approximation theorem is needed. Take iid
unit exponentials `E_1,...,E_ell` and set

\[
 Y=\sum_{i=1}^{\ell}\frac{E_i}{n-i},\quad B=1-e^{-Y},\quad
 G=\sum_{i=1}^{\ell}E_i.
\]

The exponential spacings representation of the `ell`th order statistic among
`n-1` unit exponentials proves that this `B` has the required beta law. This
representation itself follows recursively from the minimum of `m` independent
unit exponentials having rate `m` and from their memorylessness. Pointwise,

\[
 G\ge(n-\ell)Y\ge(n-\ell)B.
\]

Thus

\[
 \min(np,G)\ge\min(np,(n-\ell)B)
 \ge(n-\ell)\min(p,B).
\]

Taking expectations gives (H.7). For `S(x)=Pr_F(X>x)`, the layer-cake identities
express the two prophet values as the integrals of the two capped-count
functions at `p=S(x)`. Integrate (H.7); Tonelli and finite mean justify the
identities and finiteness. ∎

**Theorem H3 (uniform order-1/n lower transfer).** For every fixed `k,ell>=1`
and every integer `n>=max(k,ell+1)`,

\[
 \boxed{c_n\ge\left(1-\frac\ell n\right)c_P.}
\tag{H.10}
\]

**Proof.** A rate-`n` marked Poisson experiment is an admissible finite-rank
instance of the Poisson optimization, so `J_n(F)>=c_P P^P_{n,ell}(F)`.
For unbounded marks this follows first by clipping, then by letting the clipping
level grow; the online and prophet losses are bounded by
`n E(X-M)_+ -> 0`. Combine this inequality with (H.5) and (H.8), divide by the
positive `P_{n,ell}(F)`, then infimize over the full class of `F`. ∎

This is a distribution-uniform theorem. In particular it applies when `F`
changes with `n` and replaces the weaker inherited
`O(sqrt(log(n)/n))` lower error. It does not remove the finite-`n` factor.

### 3.1 Optional sharper factor, with a separate proof

Define the explicitly algebraic number

\[
 g_{n,\ell}=\left(\prod_{i=1}^{\ell}(n-i)\right)^{1/\ell},
 \qquad \alpha_{n,\ell}=g_{n,\ell}/n.
\tag{H.11}
\]

One can replace `1-ell/n` by `alpha_(n,ell)` in (H.7)--(H.10).
Indeed, `g B` is stochastically dominated by `G`. To verify this directly, put
`b=n-ell` and compare densities on `(0,g)`:

\[
 \frac{f_{gB}(x)}{f_G(x)}
 =e^x(1-x/g)^{b-1}.
\tag{H.12}
\]

The normalizing constant is one precisely because of the definition of `g`.
If `b=1`, this ratio increases from one until the support ends. If `b>1`,
its logarithm is strictly concave, has value zero at zero, has positive initial
derivative `1-(b-1)/g`, and tends to minus infinity at `g`. Hence the density
difference is first positive and then negative, with one interior sign change.
Past `g` it remains negative. Its cumulative integral is nonnegative throughout:
it initially increases and thereafter decreases to its limiting value zero.
This is the stated stochastic domination. Applying the increasing function
`min(np,.)`, then `min(np,gB)>=g min(p,B)`, proves the sharpened bound.

The simpler factor in (H.10) follows also from `g>=n-ell`. For fixed `ell`,
`alpha_(n,ell)=1-(ell+1)/(2n)+O_ell(n^-2)`. No optimality claim is made
for this multiplicative comparison between capped-count expectations.

## 4. One compact polynomial system covers every finite branch

**Theorem H4.** For every fixed `n>=max(k,ell)` the number `c_n` is real
algebraic and admits an effective exact finite polynomial determination.
For the nontrivial range **`ell< n`**, this procedure also returns a minimizing
boundary body and the full semialgebraic set of minimizing boundary bodies,
allowing zero masses, repeated support locations, coincident Bellman thresholds,
and ties. This is an existence and computability statement, not a polynomial-time
bound or a claim that a large quantifier-elimination run has been executed.

If `ell=n`, the value is simply `c_n=k/n`: selecting a predetermined `k`
observations guarantees `k mu`, while a constant law attains that ratio to the
total sum `n mu`. **No finite-support description of all optimizers is asserted
at this endpoint**; in particular, when `k=ell=n`, every admissible law is
optimal and bodies may have infinite support. The remainder of H4, including
its complete optimizer-fiber assertion, assumes `ell< n`. Set `M=1+k(n-k)`.

Introduce real variables

\[
 0=x_0\le x_1\le\cdots\le x_{M-1}\le1,\quad
 p_i\ge0,\quad\sum_{i=0}^{M-1}p_i=1,\quad0\le a\le1/n,
\]

Bellman variables `u_(t,j)` for `0<=t<=n, 0<=j<=k`, and auxiliary
`z_(t,j,i)` for `1<=t<=n, 1<=j<=k, 0<=i< M`. Impose

\[
 u_{0,j}=u_{t,0}=0,\qquad
 0\le u_{t,j}\le n+1,\qquad0\le z_{t,j,i}\le n+2,
\tag{H.13}
\]

and, writing `A=u_(t-1,j)`, `B_i=x_i+u_(t-1,j-1)`, impose

\[
 z_{t,j,i}\ge A,\quad z_{t,j,i}\ge B_i,\quad
 (z_{t,j,i}-A)(z_{t,j,i}-B_i)=0,\qquad
 u_{t,j}=a+\sum_i p_i z_{t,j,i}.
\tag{H.14}
\]

These conditions state **exactly** `z=max(A,B_i)`, including ties. They are
not Bellman lower inequalities that could admit spurious smaller values.

For `q_i=sum_(h=i)^(M-1) p_h`, set

\[
 h_{n,\ell}(q)=\sum_{r=0}^{n}\min(r,\ell){n\choose r}q^r(1-q)^{n-r}
\]

and impose the polynomial normalization

\[
 na+\sum_{i=1}^{M-1}(x_i-x_{i-1})h_{n,\ell}(q_i)=1.
\tag{H.15}
\]

Repeated atoms cause zero interval widths and are handled exactly by this formula.
For completeness the inherited support theorem can be enforced without guessing
an ordering of the thresholds, by the equations

\[
 p_i x_i\prod_{(s,j)\in I_{n,k}}
 \bigl(x_i-(u_{s,j}-u_{s,j-1})\bigr)=0
 \qquad(1\le i< M).
\tag{H.16}
\]

Call the resulting set `S_(n,k,ell)`. It is a closed bounded set given by
polynomial equations and weak inequalities with rational coefficients.

**Proof of exactness.** Every feasible tuple represents the actual boundary law
`B=sum p_i delta_(x_i)` satisfying (H.2); (H.14) yields its exact Bellman
values. Thus its objective `u_(n,k)` is at least `c_n`. Conversely, the inherited
compactification has a minimizer and the inherited support theorem gives at
most `M` locations, including zero. Order and pad them with repeated zero
locations or zero masses. All equations (H.13)--(H.16) are satisfied. The simple
bounds in (H.13) hold because the total expected boundary reward through `t`
is at most `t(a+E_B X)<=n+1`. Hence

\[
 \boxed{c_n=\min_{s\in S_{n,k,\ell}}u_{n,k}(s).}
\tag{H.17}
\]

In particular `S` is nonempty; this assertion includes all degenerate branches,
unlike a sufficient certificate that first assumes a nondegenerate branch exists.
At `k=n` one has `M=1`, `B=delta_0`, `a=1/n`, and (H.17) gives `c_n=1`,
as it should for `ell< n`.

By effective quantifier elimination over real closed fields [BPR], the sentence

\[
 \exists s\in S\,[u_{n,k}(s)=r]
 \quad\wedge\quad
 \forall s'\in S\,[u_{n,k}(s')\ge r]
\tag{H.18}
\]

can be reduced to a quantifier-free rational polynomial condition in `r`.
Its solution set is the singleton `{c_n}`. A singleton semialgebraic set over
the rationals has an algebraic coordinate; effective real-root isolation gives
an exact isolating representation. Algebraic sample-point algorithms applied
to the minimizing fiber provide a minimizing tuple. Eliminating variables or
retaining the whole minimizing fiber describes all optimizers, including its
possible positive-dimensional components. No uniqueness is inferred from this
argument. ∎

This is not a new invention of finite Bellman optimization or real quantifier
elimination. The specific new consequence is a single exact, branch-complete
algebraic minimizer mechanism from the escaped-mean support structure; its
global-horizon consequence is given below.

## 5. Effective ordinary laws from finite boundary optimizers

**Lemma H5.** Let `(B,a)` satisfy (H.2). If `a=0`, use `F=B`. If `a>0`,
take `0< epsilon<=a` and

\[
 F_\epsilon=(1-\epsilon)B+\epsilon\delta_{a/\epsilon}.
\tag{H.19}
\]

Then, writing `U=U_(n,k)(B,a)`,

\[
 |V_{n,k}(F_\epsilon)-U|\le2n\epsilon,\qquad
 1-K_n\epsilon\le P_{n,\ell}(F_\epsilon)\le1,
 \quad K_n=(3n-1)/2.
\tag{H.20}
\]

In particular, when `K_n epsilon<1`,

\[
 \left|\frac{V_{n,k}(F_\epsilon)}{P_{n,\ell}(F_\epsilon)}-U\right|
 \le \frac{(2n+UK_n)\epsilon}{1-K_n\epsilon}.
\tag{H.21}
\]

**Proof.** Boundary capacity concavity, as in the inherited proof, gives
`0<=U_(t,j)-U_(t,j-1)<=U_(t,1)`. Also

\[
 U_{t,1}\le E\max(X_1,\ldots,X_t)+ta\le D(B,a)=1
 \quad(t\le n).
\]

The first inequality follows by induction: use the convexity of
`y -> max(y,X)` to compare `max(E M,X)` with `E max(M,X)`, and use
`max(y+c,X)<=max(y,X)+c` for `c>=0`. For a margin `z` in `[0,1]`,

\[
 \psi_{F_\epsilon}(z)-\{a+\psi_B(z)\}
 =-\epsilon\psi_B(z)-\min(a,\epsilon z),
\]

whose absolute value is at most `2epsilon`. The finite Bellman map
`w_j -> E max(w_j,X+w_(j-1))` is nonexpansive in the maximum norm.
Comparing one step at the boundary values and inducting over `n` steps proves
the online bound.

For the prophet couple the `n` base observations to independent replacement
flags, with `M~Bin(n,epsilon)` flags, and put `A=a/epsilon>=1`.
The replaced top-`ell` sum is `A min(M,ell)` plus the largest
`ell-min(M,ell)` unflagged base values. Relative to the old top-`ell` sum,
the loss of base contribution is between zero and `min(M,ell)`: to make room
for all `min(M,ell)` exceptional values, at most that many members of an old
optimal top set need be discarded, each of value at most one. Therefore

\[
 0\le1-P_{n,\ell}(F_\epsilon)
 \le E M+A E(M-\ell)_+
 \le n\epsilon+\frac a\epsilon\frac{n(n-1)\epsilon^2}{2}
 \le K_n\epsilon.
\]

Here `(m-ell)_+<=m(m-1)/2` for integer `m>=0,ell>=1`, and `a<=1/n`.
The ratio bound follows by adding the numerator error and `U(1-P)` and
dividing by the positive lower bound for `P`. ∎

Consequently an algebraic minimizing tuple from Theorem H4 yields a fully
effective sequence of ordinary finite-support iid laws. This conclusion keeps
the escaped mass distinct from an ordinary atom; it does not claim that the
original finite-mean minimizer is attained.

## 6. Exact finite alternative when an all-horizon gap exists

**Theorem H6 (gap-sensitive finite reduction).** Suppose there is a certified
finite-horizon upper witness `w` and a certified Poisson lower bound `b` such
that

\[
 c_{n_w}\le w< b\le c_P.
\tag{H.22}
\]

Choose an integer

\[
 N>\max\{n_w,n_0,\ell b/(b-w)\}.
\tag{H.23}
\]

Then every horizon attaining the global infimum lies below `N`, and

\[
 \boxed{c_* = \min_{n_0\le n< N}c_n< c_P.}
\tag{H.24}
\]

The global value is algebraic. Its full set of minimizing horizons is finite
and can be found exactly, together with all their minimizing boundary-body
fibers, by the polynomial systems in Theorem H4.

**Proof.** For every `n>=N`, Theorem H3 gives

\[
 c_n\ge(1-\ell/n)c_P\ge(1-\ell/N)b>w.
\]

The prefix contains `n_w` and has a value at most `w`, so its finite minimum
is the unrestricted global infimum. The endpoint `n=ell` cannot be among these
minimizing horizons: its value `k/ell` is at least `c_P`, whereas the global
value here is strictly below `c_P`. Thus every minimizing horizon satisfies
`ell< n`, exactly the range of H4's complete optimizer-fiber assertion. Exact
algebraic comparison among finitely many `c_n` and those minimizing-fiber
descriptions prove the remaining claims. ∎

**Corollary H7 (structural dichotomy).** Exactly one of the following holds:

1. `c_*=c_P`, so horizons tending to infinity supply a sharp sequence, though
   some finite horizons might also have the same value;
2. `c_*< c_P`, in which case `c_*` is algebraic, is achieved at a nonempty finite
   set of finite horizons in the escaped-mean compactification, and a strict
   witness yields the explicit horizon bound (H.23).

Indeed, if the second case holds, some `c_(n_w)< c_P`; choose rational
`c_(n_w)< w< b< c_P`. Theorem H6 then applies. This proves a necessary structure
for *every* possible separation. It does **not** decide which case occurs for
every pair `(k,ell)`, and no actual below-limit witness is supplied here.

## 7. Certified approximation of the global value

For `N>max(n0,ell)`, let

\[
 m_N=\min_{n_0\le n< N}c_n.
\]

**Theorem H8.** Without assuming either branch of the dichotomy,

\[
 \boxed{\min\{m_N,(1-\ell/N)c_P\}
 \le c_*\le\min\{m_N,c_P\}.}
\tag{H.25}
\]

The enclosure width is at most `ell c_P/N <= k/N`, since the constant-profile
bound gives `c_P<=k/ell`. If `[b,B]` encloses `c_P` and `[L_m,U_m]`
encloses `m_N`, the entirely explicit valid interval is

\[
 [\min\{L_m,(1-\ell/N)b\},\;\min\{U_m,B\}].
\tag{H.26}
\]

With exact `m_N`, its width is at most `ell B/N+(B-b)`; approximating `m_N`
with width `eta` adds at most `eta`.

**Proof.** Split the infimum into the finite prefix and `n>=N`. The latter
is at least `(1-ell/N)c_P` by H3 and at most `c_P` because `c_n->c_P`.
The `min` map is 1-Lipschitz in the maximum norm, giving the width statements.
All parameter choices can be made with rational arithmetic using conservative
rational bounds for `c_P`. ∎

The uniform upper-transfer theorem U3 makes `c_P` effectively approximable
from finite algebraic values: if

\[
 c_n\le\frac{c_P+A(R)/n}{1-\delta(n,R)},\quad 0\le\delta(n,R)<1,
\]

then

\[
 (1-\delta(n,R))c_n-A(R)/n\le c_P\le c_n/(1-\ell/n).
\tag{H.27}
\]

Choose the cutoff and `n` so the explicit errors are below a requested
tolerance, and use Theorem H4 to isolate `c_n`. This consequence uses U3,
whose explicit estimate is proved below independently of H6--H8. The procedure has no
claimed practical complexity bound. It is not presented as resolution of the
universal equality in Corollary H7.

## 8. Provenance, boundaries, and sources

- The exact finite and Poisson compactifications, support bounds, and earlier
  asymptotic identification are reproduced in the foundational Parts F, P and N6.
  H5 supplies a convenient uniform error proof, not the first rare-spike construction.
- H1--H3 supply a different lower-transfer argument using horizon concavity
  and an explicit beta--gamma comparison. The elementary Bellman principle,
  Jensen inequality, exponential spacings, and Poissonization are standard
  tools; no first-invention claim is made for them.
- [MGLP] Molina, Gast, Loiseau and Perchet, *Prophet Inequalities: Competing
  with the Top ell Items is Easy*, SODA 2025, pp. 1270--1307,
  DOI https://doi.org/10.1137/1.9781611978322.38. The author version
  https://arxiv.org/html/2408.07616v2 was directly checked at Sections 3.1
  and 5.2 on 2026-11-29: the one-choice horizon reduction does not supply the
  multi-choice all-horizon assertion. Publisher metadata was checked; its
  final chapter was not read here.
- [BPS] Brustle, Perez-Salazar and Verdugo, *Splitting Guarantees for Prophet
  Inequalities via Nonlinear Systems*, author version
  https://arxiv.org/html/2406.17767v2, Sections 1 and 6 directly checked on
  2026-11-29. Exact finite optimization and asymptotic dual guarantees are
  prior; this section claims neither as an invention.
- [BPR] Basu, Pollack and Roy, *Algorithms in Real Algebraic Geometry*,
  2nd ed., Springer, 2006, DOI https://doi.org/10.1007/3-540-33099-2.
  Official metadata and chapter scope checked on 2026-11-29; a further
  directly available author survey is
  https://www.math.purdue.edu/~sbasu/raag_survey2011_final-sep4-2014.pdf.
  Quantifier elimination, algebraic sample points and real-root isolation are
  imported standard algorithms; none has been re-proved or newly invented here.
- H4 is a complete finite description, but exhaustive real algebraic
  elimination is potentially very expensive. A correctness checker for a few
  explicit tuples does not mean all such systems have been solved in code.
- The original equality `c_*=c_P` for every `k,ell` remains unproved here.
  Neither finite approximation nor a structural alternative is relabeled as
  that equality.


---

# Part U. Uniform truncation, nonexpansive approximation, and effective reconstruction

## U0. Objects and credited dependencies

Fix integers \(k,\ell\ge1\). Write
\[
p_\ell(r)=e^{-r}\sum_{i=0}^{\ell-1}r^i/i!,\qquad
T_\ell(R)=\int_R^\infty p_\ell(r)\,dr
=e^{-R}\sum_{i=0}^{\ell-1}(\ell-i)R^i/i!.
\]
For a bounded nonnegative decreasing body \(v\), let \(v_R=v1_{(0,R]}\), and let
\[
U_0(t)=0,\quad U_j(0)=0,\qquad
U_j'(t)=a+\Psi_{v_R}(U_j(t)-U_{j-1}(t)),\quad
\Psi_w(z)=\int(w(r)-z)_+\,dr.
\]
Set \(J_{k,R}(a,v)=U_k(1)\) and \(J_k(a,v)=\sup_R J_{k,R}(a,v)\). The latter is the inherited definition even for a positive floor or an infinite unweighted body integral. Put
\[
D_\ell(a,v)=a+\int v p_\ell,\qquad
\mathcal K_\ell=\{D_\ell=1,\ 0\le a\le1,\ 0\le v\le1,\ v\text{ decreasing}\}.
\]
The inherited compactification proves that \(c=c^P_{k,\ell}=\min_{\mathcal K_\ell}J_k\), and N1–N5 give its unique normalized minimizer \((a_*,v_*)\). In particular \(0< c<1\), \(a_*>0\), \(h_*=v_*(0)=J_1(a_*,v_*)\), and \(v_*\) is continuous and strictly decreasing to zero. The compact metric is
\[
d((a,v),(b,w))=|a-b|+\int_0^\infty|v-w|p_\ell.
\]
None of these inherited facts is counted again as a new contribution. The new estimates below are also valid without the uniqueness theorem.

## U1. A uniform rank truncation theorem

For every \(0\le a\le1\), decreasing \(0\le v\le1\), \(R>0\) and \(0<\delta<1\),
\[
0\le J_k(a,v)-J_{k,R}(a,v)
\le (k+1)\delta+k\,\Pr\{\operatorname{Pois}(\delta R)< k\}.
\tag{U1}
\]
In particular the supremum over the entire bounded class tends effectively to zero. No condition \(v(\infty)=0\), no integrability of \(v\), and no parameter-dependent tail estimate for an optimizer is assumed.

**Proof.** First take \(a=0\) and a finite intensity cutoff \(M>R\). On the time interval \([0,1-\delta]\), implement an optimal, or arbitrarily near-optimal, policy for the rank-\(M\) process. The true observed process consists of ranks at most \(R\); ranks in \((R,M]\) can be generated independently as private randomness, as their law and reward function are known. If the virtual policy accepts such a simulated rank, consume its virtual slot but make no real acceptance. Record one unfilled replacement slot. When the policy accepts a real rank, make the same real acceptance. At every time the number of real acceptances plus replacement slots is at most \(k\).

In the final interval of length \(\delta\), accept real ranks at most \(R\) until all replacement slots are filled. Each replacement reward is at least \(v(R)\), whereas each omitted virtual reward was at most \(v(R)\). If the final interval has at least \(k\) such arrivals, all omitted rewards are recovered. Otherwise their total loss is at most \(k v(R)\le k\). The final count has the law \(\operatorname{Pois}(\delta R)\) and is independent of the preceding simulation. Thus
\[
J_{k,R}(0,v)\ge J_{k,M}^{\,1-\delta}(0,v)-k\Pr\{\operatorname{Pois}(\delta R)< k\}.
\]
Here the superscript denotes time horizon, not a reward power.

For every finite body and escaped coordinate, the inherited capacity-concavity equations show that each marginal \(U_j-U_{j-1}\) increases with time. Since the driver is decreasing in that marginal, \(U_k(t)\) is concave, with \(U_k(0)=0\). Consequently \(U_k(1-\delta)\ge(1-\delta)U_k(1)\).

For \(a>0\), put the same height \(a/\varepsilon\) on ranks \((0,\varepsilon]\) in both processes, with \(\varepsilon< R\). The simulation and replacement argument still applies: omitted rewards have ranks greater than \(R\), so their bound remains one regardless of the height of this spike. The inherited rare-spike recovery, applied at the two fixed finite cutoffs and horizons, permits \(\varepsilon\downarrow0\). We obtain
\[
J_{k,R}(a,v)\ge(1-\delta)J_{k,M}(a,v)-k\Pr\{\operatorname{Pois}(\delta R)< k\}.
\]
The inherited offline comparison gives \(J_{k,M}(a,v)\le a+\int v p_k\le k+1\). Let \(M\to\infty\). This proves (U1). The simulated virtual tail does not reveal future observed marks; delayed replacement only reserves capacity for already simulated decisions. \(\square\)

For a convenient computable bound define
\[
E_k(R)=\min\left\{k+1,\ \inf_{0<\delta<1}
\big((k+1)\delta+k e^{-\delta R}\sum_{i=0}^{k-1}(\delta R)^i/i!\big)\right\}.
\]
It is enough to evaluate any one rational \(\delta\). For a requested \(0<\varepsilon<1\), take
\[
\delta=\varepsilon/[2(k+1)],\qquad
m\ge\max\{2k,\ 8\log(2k/\varepsilon)\},\qquad R=m/\delta.
\]
The elementary Poisson lower-tail Chernoff bound gives
\(\Pr\{\operatorname{Pois}(m)< k\}\le e^{-m/8}\), so \(E_k(R)\le\varepsilon\).
One may choose a rational larger \(m\) using rigorous logarithm bounds.

### Corollary U1a: continuity with an effective modulus

For any two pairs in the bounded class,
\[
|J_k(a,v)-J_k(b,w)|
\le 2E_k(R)+|a-b|+\int_0^R|v-w|
\le2E_k(R)+d((a,v),(b,w))/p_\ell(R).
\tag{U2}
\]
The finite-rank stability estimate proves the first inequality after inserting the two truncations; positivity and monotonicity of \(p_\ell\) prove the second. Choosing \(R\) first and then a bound for \(d\) gives an explicit uniform modulus on \(\mathcal K_\ell\). Thus the earlier lower-semicontinuity statement strengthens to uniform continuity. The same statement holds with \(k=1\) while the metric continues to use any fixed \(\ell\).

## U2. Nonexpansive Euler and the escaped-mean iid embedding

Let \(v\ge0\) be nonincreasing, supported in \((0,R]\), with finite integral, and put
\(A=a+\int_0^R v\). The value at rank zero may be unbounded; the proof uses finite total reward and the finite rank length, not a height bound. If \(n\ge R\), define
\[
W_{0,j}=W_{t,0}=0,\qquad
W_{t+1,j}=W_{t,j}+\frac1n
\left[a+\Psi_v(W_{t,j}-W_{t,j-1})\right].
\]
Then, for all \(j\le k\) and \(0\le t\le n\),
\[
0\le W_{t,j}-U_j(t/n)\le t R A/(2n^2).
\tag{U3}
\]
In particular \(0\le W_{n,k}-J_k(a,v)\le R A/(2n)\).

**Proof.** Extend \(\Psi\) to real margins by its finite-domain integral. It is decreasing and \(R\)-Lipschitz. The map
\[
(Tx)_j=x_j+n^{-1}[a+\Psi(x_j-x_{j-1})],\quad (Tx)_0=0
\]
is coordinatewise monotone when \(R/n\le1\). It is nonexpansive in the sup norm: if \(\|x-y\|_\infty\le e\), then monotonicity, or the convex combination of its two adjacent coordinate slopes, gives \(\|Tx-Ty\|_\infty\le e\). This includes the fixed zero coordinate.

For the exact solution, the inherited marginal equations give \(0\le\Delta'_j\le A\). Hence the integrand \(a+\Psi(\Delta_j(s))\) is nonincreasing and differs from its left-end value by at most \(RA(s-t/n)\). The one-step exact flow lies coordinatewise between \(TU(t/n)-RA/(2n^2)\) and \(TU(t/n)\). Induction using monotonicity and nonexpansiveness proves (U3). No factor \(e^{2R}\) occurs. \(\square\)

To realize this scheme, let an ordinary body law \(B_n\) give mass \(R/n\) to \(v(Z)\), \(Z\) uniform on \((0,R]\), and remaining mass to zero. Give it escaped mean \(a/n\) per observation. The inherited boundary recurrence is exactly the displayed Euler recurrence. Its denominator is
\[
D_{n,\ell}=a+\int_0^R v(r)b_{n,\ell}(r)\,dr,\qquad
b_{n,\ell}(r)=\Pr\{\operatorname{Bin}(n-1,r/n)\le\ell-1\}.
\tag{U4}
\]
This is a boundary pair, not a fictitious law attaining escape. For every fixed \(n\), its ratio is approached by the legitimate finite-mean laws
\[
(1-\xi)B_n+\xi\delta_{a/(n\xi)},\qquad \xi\downarrow0.
\tag{U5}
\]
If \(a=0\), no spike is needed. All infimum bounds below use this limiting recovery; they do not assert ordinary-law attainment.

A Bernoulli–Poisson coupling gives, for \(0\le r\le n\),
\[
|b_{n,\ell}(r)-p_\ell(r)|\le(2r^2+r)/n.
\tag{U6}
\]
Indeed, the total variation error from \(\operatorname{Bin}(n-1,r/n)\) to a Poisson law of its mean is at most \(2(n-1)(r/n)^2\); shifting the mean from \(r-r/n\) to \(r\) costs at most \(r/n\). Both are ordinary coupling estimates, credited as standard.

## U3. Explicit upper and lower finite-horizon bounds

Let \(c_{n;k,\ell}=\inf_F V_{n,k}(F)/P_{n,\ell}(F)\), \(n\ge\max(k,\ell)\). For \(R\le n\), write
\[
\eta_{n,\ell}(R)=T_\ell(R)+\frac{2R^3/3+R^2/2}{n},
\qquad
e_n(R)=\frac{R(1+R)}{2n}.
\]
Whenever \(\eta_{n,\ell}(R)<1\),
\[
c_{n;k,\ell}\le
\frac{c+e_n(R)}{1-\eta_{n,\ell}(R)}.
\tag{U7}
\]
Together with the new companion Theorem H3, for \(n\ge\max(k,\ell+1)\),
\[
c\left(1-\frac{\ell}{n}\right)
\le c_{n;k,\ell}
\le\frac{c+e_n(R)}{1-\eta_{n,\ell}(R)}.
\tag{U8}
\]
The upper bound is proved here; the new lower inequality is proved independently in companion Theorem H3. The older N6 lower bound is preserved in the inherited appendix.

**Proof.** Use the unique normalized minimizing pair only for existence; uniqueness is not needed for this bound. It has \(a_*\le1\), \(v_*\le1\). Truncate its body at \(R\). Its online value is at most \(c\), and its prophet denominator is at least \(1-T_\ell(R)\). The escaped-mean embedding (U3) has online value at most \(c+R(1+R)/(2n)\), because \(A\le1+R\). Equations (U4)–(U6) lower-bound its denominator by \(1-\eta\). The ordinary-law recovery (U5) gives the desired upper bound on the original iid infimum. This proof treats escape and the body together; it does not exchange an unproved sequence of moving-profile Euler limits. \(\square\)

For fixed \(k,\ell\), choose \(R=4\log n\) for sufficiently large \(n\). Then \(R\le n\), \(T_\ell(R)=O_\ell(n^{-4}(\log n)^{\ell-1})\), and
\[
c_{n;k,\ell}-c\le O_\ell((\log n)^3/n).
\tag{U9}
\]
The negative side is \(O_\ell(1/n)\) from H3. These are proved bounds, not sharp-rate claims. Their full explicit versions are (U7)–(U8). The estimates cover the complete fixed-budget family, including iid laws varying with \(n\) and having no common moment assumption beyond finite first moments. They do not decide whether any finite-horizon value is strictly below \(c\).

## U4. A terminating reconstruction of the unique extremal object

This section gives an effective theorem, with no efficiency claim. Generic finite LP solvability is prior work; the new use of (U1)–(U3) is a uniform, certified reconstruction of the unique body and its escaped coordinate, including an effective modulus of isolation.

An explicit finite net in \(\mathcal K_\ell\) is obtained as follows. Choose a rational rank mesh of width at most \(s\), ending at \(R\), and a rational height mesh of width at most \(h\). Enumerate every nonincreasing step body \(w\in[0,1]\) on these cells, zero beyond \(R\). Compute
\[
I=\int w p_\ell,\quad D=\max(1,I),\quad
b=(D-I)/D,\quad \widetilde w=w/D.
\]
Every such pair \((b,\widetilde w)\) belongs to \(\mathcal K_\ell\). All coordinates are computable reals; the maximum is a computable continuous operation and requires no equality decision for a real integral.

For every \((a,v)\in\mathcal K_\ell\), right-end spatial rounding followed by downward height rounding supplies one of the enumerated bodies with \(w\le v\), so its \(I\le1\) and its normalization has \(D=1\). Moreover
\[
\int(v-w)p_\ell\le s+\ell h+T_\ell(R).
\]
The spatial inequality follows by telescoping the decreases of a monotone function, whose total variation is at most one. Therefore the resulting normalized pair obeys
\[
d((a,v),(b,w))\le2(s+\ell h+T_\ell(R)).
\tag{U10}
\]
The integrals are finite elementary exponential expressions, and their rational outward enclosures may be refined to any precision. This is a finite net, not a claim that an arbitrary real input can be compared with zero by a floating-point test.

Given a target net radius \(\gamma>0\), choose \(R,s,h\) so the right side of (U10) is below \(\gamma\). By (U2), choose \(\gamma\) so all objective changes inside a net cell are below a specified \(\varepsilon\). For each finite-support net point, (U3) and rational outward enclosures for its parameters evaluate \(J_k\) to prescribed accuracy. Thus the minimum of the finite set gives certified upper and lower bounds on \(c\), converging effectively. No continuous minimization oracle is assumed.

For reconstruction, retain every net point whose objective lower bound is no greater than the smallest objective upper bound plus the uniform net error. Every true minimizer is within \(\gamma\) of a retained point. Compute interval upper bounds for pairwise \(d\)-distances of the retained points and add \(2\gamma\). Refine until this diameter bound is below the requested tolerance \(\tau>0\). The test is finite and checkable at each stage. It terminates: if it did not, one could choose retained points separated by \(\tau/2\) along arbitrarily fine nets; compactness gives two limits, uniform objective control makes both minimizers, and the inherited uniqueness theorem forces them to coincide, a contradiction.

The output is a nonempty finite enclosure of \((a_*,v_*)\) in the stated metric, with a verified diameter, and a certified value interval. This is an algorithm with a proved stopping criterion, rather than an appeal to uniqueness as a numerical stopping rule. Its worst-case running time is not bounded polynomially.

It also supplies an effective inverse stability statement. Given \(\tau>0\), continue refining until all points with objective lower bound below a rational threshold \(u\) have certified enclosure diameter less than \(\tau\), and \(u\) is strictly above a certified upper bound for \(c\). Such a positive threshold exists by compactness, continuity and uniqueness; the finite-net procedure eventually verifies it. Then \(J_k(a,v)-c<\varepsilon_\tau\), for an explicitly output positive rational \(\varepsilon_\tau\), implies that \((a,v)\) lies in the certified \(\tau\)-enclosure. Net errors are subtracted when selecting \(\varepsilon_\tau\). This is a computable modulus obtained by certified exclusion, not a claimed closed-form power law.

## U5. Scope and evidence

The proofs establish uniform truncation, a stable discretization, explicit finite-horizon bounds and a terminating reconstruction. Numerical experiments illustrate these statements and test the implementation; no finite experiment proves the universal claims. Existing continuum representations, Bellman recursion, Poisson coupling, generic computable compact optimization and finite-horizon LP methods remain credited. The all-horizon equality remains an independent mathematical objective.


---

# Part R. A necessary and sufficient law for every moving iid near-extremizer

## R1. Statement

Fix \(k,\ell\ge1\), and use total rewards. Let \(c=c^P_{k,\ell}\), and let \((a_*,v_*)\) be the unique normalized escaped-mean Poisson minimizer established in N1–N5. Thus \(D_\ell(a_*,v_*)=1\), \(a_*>0\), \(v_*\) is continuous, strictly decreasing to zero, and \(h_*=v_*(0)=J_1(a_*,v_*)\).

For every \(n\ge\max(k,\ell)\), let \(F_n\) be a law on \([0,\infty)\) with finite positive mean. Rescale it so that
\[
P_{n,\ell}(F_n)=1.
\]
Define its decreasing rank-intensity quantile, extended by zero after \(n\), by
\[
q_n(r)=F_n^{-1}(1-r/n),\quad 0< r< n,\qquad q_n(r)=0,\quad r\ge n.
\]
Any of the usual generalized-quantile conventions gives the same integrals. No additional uniform moment bound is assumed. The normalization itself gives \(EX_n\le1/\ell\), but \(nEX_n\), support heights and second moments need not be uniformly bounded.

**Theorem R1 (complete original-iid extremal classification).** The following are equivalent:

1. \(V_{n,k}(F_n)\to c\).
2. For every fixed \(R>0\),
\[
\int_0^R q_n(r)\,dr
\longrightarrow a_*+\int_0^R v_*(r)\,dr.
\tag{R1}
\]
3. The locally finite measures \(q_n(r)\,dr\) on \([0,\infty)\) converge vaguely to
\[
a_*\delta_0+v_*(r)\,dr.
\tag{R2}
\]

Under these equivalent conditions, for every \(0<\alpha<\beta<\infty\),
\[
\sup_{\alpha\le r\le\beta}|q_n(r)-v_*(r)|\to0.
\tag{R3}
\]
For every fixed \(M>h_*\), writing \(X_n\sim F_n\),
\[
n\Pr(X_n>M)\to0,\qquad
n\,E(X_n-M)_+\to a_*,
\qquad n\,E[X_n1_{\{X_n>M\}}]\to a_*.
\tag{R4}
\]
Thus every normalized near-worst sequence has the same positive rare-jackpot intensity-mean, while the probability of any such jackpot among \(n\) observations tends to zero. This is a necessary feature of all such sequences, not just of one recovery construction. It does not imply that \(nEX_n\) converges: sufficiently small bottom values can add first moment without affecting a fixed number of selections.

In the average-reward convention, condition 1 reads
\((\ell/k)V_{n,k}(F_n)\to(\ell/k)c\).

## R2. Two distribution-uniform Poisson comparisons

Let \(F\) be any finite-mean nonnegative law, and let \(J_n(F)\), \(D_n(F)\) denote the online and top-\(\ell\) prophet values with a rate-\(n\) Poisson number of iid marks over unit time. For \(n>\ell\),
\[
J_n(F)\le V_{n,k}(F),\qquad
(1-\ell/n)P_{n,\ell}(F)\le D_n(F)\le P_{n,\ell}(F).
\tag{R5}
\]
The first and lower second inequalities are proved in the companion all-horizon section using discrete value concavity and a beta–gamma coupling. For completeness the additional upper prophet bound follows from the concavity of \(t\mapsto P_{t,\ell}(F)\) on nonnegative integers.

Indeed, adding one iid mark increases the top-\(\ell\) sum by \((X-L_t)_+\), where \(L_t\) is the current \(\ell\)-th largest mark and is defined as zero before \(\ell\) marks are present. Under a common infinite sample coupling \(L_t\) is nondecreasing in \(t\), so the expected increments decrease. Piecewise-linear interpolation is concave. Conditional on the independent Poisson count \(N\), the prophet value is \(P_{N,\ell}(F)\); Jensen at \(EN=n\) proves \(D_n\le P_{n,\ell}\). Nonnegative integrability permits the conditional expectations and the unbounded-count Jensen inequality, for example by concave supporting lines at the integer \(n\).

The profile for the rate-\(n\) marked process is exactly \(q_n\). It has finite rank support and finite unweighted integral \(nEX_n\), although it may be unbounded at rank zero. Its stop-loss function is finite and \(n\)-Lipschitz. Height truncation and the finite total first moment justify all inherited profile identities for it.

## R3. Necessity: compress, identify, and remove the cap

Assume \(V_{n,k}(F_n)\to c\) and \(P_{n,\ell}(F_n)=1\). Write
\[
J_n=J_k(0,q_n),\quad D_n=\int q_n p_\ell.
\]
By the global Poisson lower bound and (R5),
\[
cD_n\le J_n\le V_{n,k}(F_n),\qquad 1-\ell/n\le D_n\le1.
\]
Hence \(D_n\to1\) and \(J_n\to c\).

Apply the inherited exact upper-tail compression:
\[
T_n=J_1(0,q_n),\quad
w_n(r)=\min(q_n(r),T_n),\quad
b_n=\int_0^\infty(q_n(r)-T_n)_+\,dr,
\]
and put
\[
D'_n=b_n+\int w_n p_\ell.
\]
All online capacity values are preserved. The denominator gain is nonnegative, so
\[
D'_n\ge D_n,\qquad cD'_n\le J_n.
\]
Since \(c>0\), it follows that \(D'_n\to1\). Also \(T_n\le D_1(0,q_n)\le D_n\). Therefore
\[
(\widehat b_n,\widehat w_n)
=(b_n/D'_n,\ w_n/D'_n)\in\mathcal K_\ell,
\qquad
J_k(\widehat b_n,\widehat w_n)=J_n/D'_n\to c.
\]
The inherited uniqueness and compactness theorem N5 gives
\[
|\widehat b_n-a_*|+\int|\widehat w_n-v_*|p_\ell\to0,
\tag{R6}
\]
and locally uniform convergence of the decreasing bodies away from rank zero.

The cap is recovered, rather than assumed:
\[
\frac{T_n}{D'_n}=J_1(\widehat b_n,\widehat w_n)\longrightarrow J_1(a_*,v_*)=h_*.
\tag{R7}
\]
This is precisely where the new uniform continuity theorem (U2), with online capacity one and metric weight \(p_\ell\), is used.

Fix \(0<\alpha<\beta\). Strict decrease gives \(v_*(\alpha)< h_*\). Equations (R6)–(R7) imply, for sufficiently large \(n\), that \(\widehat w_n\) is strictly below its cap throughout \([\alpha,\beta]\). Consequently \(q_n=D'_n\widehat w_n\) there, proving (R3).

Fix any \(R>0\). The same strict inequality at \(R\) implies that every positive overflow \(q_n-T_n\) is confined to \((0,R)\) for all sufficiently large \(n\). Therefore
\[
\int_0^R q_n
=b_n+\int_0^R w_n
=D'_n\left(\widehat b_n+\int_0^R\widehat w_n\right).
\]
Since \(p_\ell(r)\ge p_\ell(R)>0\) on \((0,R)\), (R6) also implies unweighted \(L^1(0,R)\) convergence of the capped bodies. Taking limits proves (R1).

This argument retains the whole original distribution class. It does not assume that the laws were constructed by sparse embedding, that the profiles have a common finite intensity cutoff, or that their unweighted integrals remain bounded.

## R4. Sufficiency: the mass limit determines the original optimal values

Assume (R1). For any \(r>0\) and \(0< e< r\), monotonicity gives
\[
\frac1e\int_r^{r+e}q_n\le q_n(r)\le
\frac1e\int_{r-e}^{r}q_n.
\]
In the differences of the primitive limits (R1), the atom \(a_*\) cancels. Passing to the limit and then letting \(e\downarrow0\) proves \(q_n(r)\to v_*(r)\). Continuity and monotonicity upgrade this to the compact uniform convergence (R3).

Fix \(R>0\). The truncated stop-loss drivers satisfy
\[
\Phi_{n,R}(z)=\int_0^R(q_n(r)-z)_+dr
=\int_0^R q_n-\int_0^R\min(q_n,z)
\longrightarrow a_*+\int_0^R(v_*(r)-z)_+dr.
\tag{R8}
\]
For each fixed \(z\ge0\), bounded convergence applies to the second integral; the single rank-zero point has Lebesgue measure zero. All the drivers are \(R\)-Lipschitz, so convergence is uniform on every bounded \(z\)-interval. Their values at zero converge to the finite number
\(A_R=a_*+\int_0^R v_*\).

Let \(F_n^{(R)}\) retain only observations whose randomized rank lies in \((0,R]\), replacing the remaining values by zero. Its Bellman recursion is the nonexpansive Euler scheme with driver \(\Phi_{n,R}\) and step \(1/n\). By (U3), its distance from the continuous finite-rank flow is at most \(R\Phi_{n,R}(0)/(2n)\), which tends to zero. The driver convergence (R8) and the finite-rank maximum-principle stability then give
\[
V_{n,k}(F_n^{(R)})\longrightarrow J_{k,R}(a_*,v_*).
\tag{R9}
\]

Deleting values of rank greater than \(R\) changes each selected reward by at most \(q_n(R)\), and there are at most \(k\) selections. Thus
\[
0\le V_{n,k}(F_n)-V_{n,k}(F_n^{(R)})\le k q_n(R).
\tag{R10}
\]
One may justify the upper comparison by coupling the observations through uniform quantiles and simulating a deleted low value conditionally when the truncated observation is zero; this simulation is private randomness using the known law and has no information about future observations. The lower comparison follows from ignoring those low values. This avoids assuming that a truncated observation reveals its original rank.

Taking limits with \(R\) fixed yields
\[
J_{k,R}(a_*,v_*)\le\liminf_n V_{n,k}(F_n)
\le\limsup_n V_{n,k}(F_n)
\le J_{k,R}(a_*,v_*)+k v_*(R).
\]
Now let \(R\to\infty\). The first term tends to \(c\) by definition, and \(v_*(R)\to0\). This proves condition 1.

## R5. Measure formulation and the rare-jackpot conclusion

The primitive convergence (R1) is equivalent to vague convergence (R2). On every compact interval, (R1) gives bounded total masses. Differences give convergence on intervals whose positive endpoints are continuity points of the limit, which all positive points are. Step-function approximation then proves convergence against continuous compactly supported test functions, including those nonzero at zero. Conversely, vague convergence on \([0,\infty)\), approximating the indicator of \([0,R]\) from above and below at its positive endpoint, yields (R1), since the limiting measure has no atom at \(R>0\).

For (R4), use the compression variables from the necessary direction. We already know \(T_n\to h_*\), \(b_n\to a_*\), and for every \(R>0\), eventually \(q_n(R)< T_n\). Hence the rank length
\[
s_n=\operatorname{Leb}\{r:q_n(r)>T_n\}
\]
tends to zero. For a fixed \(M>h_*\), eventually \(M>T_n\), and
\[
0\le b_n-\int_0^\infty(q_n(r)-M)_+dr
\le(M-T_n)s_n\to0.
\]
The integral is \(nE(X_n-M)_+\). Moreover
\(n\Pr(X_n>M)=\operatorname{Leb}\{r:q_n(r)>M\}\le s_n\to0\).
The last identity in (R4) follows by adding \(M n\Pr(X_n>M)\).
In particular the probability of at least one \(M\)-exceedance in the \(n\)-sample is at most \(n\Pr(X_n>M)\), which tends to zero, while its expected total contribution tends to \(a_*>0\). There is no contradiction: the conditional magnitudes diverge.

## R6. What this settles

The earlier Poisson near-minimizer theorem applied only to already bounded and compactified pairs. Theorem R1 identifies every sequence of original, moving iid laws after the original prophet normalization, and gives an if-and-only-if condition. The universal body, the escaped atom, and the probability/mean separation are imposed by near-optimality itself.

The theorem does not provide a power-rate modulus for arbitrary \(F_n\), nor does it bound their unrestricted bottom first moments. Quantitative local conclusions are addressed separately. The existence of the all-horizon equality for every pair remains open; this theorem characterizes asymptotic extremizers.


---

# Part Q. Endpoint capacity, integrable extremal bodies, and the exact lower tail

## 1. Model and notation

Fix finite integers \(k,\ell\ge1\). Write

\[
p_\ell(r)=e^{-r}\sum_{i=0}^{\ell-1}\frac{r^i}{i!},\qquad
P_\ell(r)=\int_0^r p_\ell(s)\,ds
=\mathbb E\min\{\operatorname{Pois}(r),\ell\}.
\tag{Q1}
\]

In particular \(P_\ell(\infty)=\ell\). Let \((a,v)\) be the unique
normalized minimizer of the inherited Poisson problem, and let \(c\) denote
its **total-reward** ratio, so

\[
a+\int_0^\infty v(r)p_\ell(r)\,dr=1,\qquad
J_k(a,v)=c,\qquad 0< c<\min\{1,k/\ell\}.
\tag{Q2}
\]

The mean-normalized iid asymptotic constant in the original problem is
\((\ell/k)c\), not \(c\). The original iid model and its quantifiers are
unchanged by this module.

The inherited results give \(a>0\), \(0\le v\le1\), and a representative
\(v\) that is continuous, strictly decreasing from \(h=v(0)>0\) to zero.
It is locally absolutely continuous. They do **not** previously assert
\(\int v<\infty\). Let \(q\) be its inverse on \((0,h)\), extended by
zero above \(h\). For the Bellman flow, with time-to-go \(t\), put

\[
U_0=0,\qquad x_j=U_j-U_{j-1},\qquad q_j(t)=q(x_j(t)).
\tag{Q3}
\]

For \(t>0\), the inherited equations and strict ordering are

\[
U_j'=a+\Psi_v(x_j),\quad
\Psi_v(z)=\int_0^\infty(v(r)-z)^+dr,\quad
x_1>x_2>\cdots>x_k>0,
\tag{Q4}
\]

\[
x_1'=a+\Psi_v(x_1),\qquad
x_j'=\int_{x_j}^{x_{j-1}}q(y)\,dy\quad(j\ge2),\qquad
x_j(0)=0.
\tag{Q5}
\]

All these marginal functions are strictly increasing. Endpoint attachment
gives \(x_1(1)=h\), and \(x_j(1)< h\) for \(j\ge2\). Define the backward
occupancy probabilities by

\[
\rho_j'=q_j\rho_j-q_{j+1}\rho_{j+1},\qquad
\rho_k(1)=1,\quad\rho_j(1)=0\ (j< k),
\tag{Q6}
\]

with the incoming term absent when \(j=k\). They represent the probability
of \(j\) remaining slots at calendar time \(1-t\). State zero is absorbing.
The previously proved contact identities are

\[
B:=\int_0^1\sum_{j=1}^k\rho_j(t)dt=c,
\tag{Q7}
\]

\[
A(v(r))=c p_\ell(r),\qquad
A(y)=\sum_{j=1}^k\int_0^{\tau_j(y)}\rho_j(t)dt,
\tag{Q8}
\]

where \(\tau_j\) is the inverse of \(x_j\), capped at 1 above \(x_j(1)\).
Every \(\rho_j(t)\) is positive for \(0< t<1\). Formulas (Q3)–(Q8) are
inherited statements, restated here to expose all dependencies.

## 2. New endpoint conservation and an explicit escape lower bound

**Theorem Q-A (remaining capacity and finite first hazard).** Define

\[
M(t)=\sum_{j=1}^k j\rho_j(t),\qquad
H=\int_0^1 q_1(t)dt.
\]

Then

\[
\boxed{M(0+)=k-c\ell>0,\qquad H<\infty.}
\tag{Q9}
\]

Let \(H_0\) be the unique positive solution of

\[
P_k(H_0)=c\ell.
\tag{Q10}
\]

It is finite because \(c\ell< k\). The following bounds and identity hold:

\[
\boxed{H\le H_0,\qquad
A_0:=a+\int_0^\infty v(r)dr=a e^H<\infty,\qquad
a\ge e^{-H_0}.}
\tag{Q11}
\]

The inverse in (Q10) is one-dimensional and strictly monotone. Equation
(Q11) is an explicit bound in terms of \(k,\ell,c\); it does not supply a
numerical enclosure for \(c\) by itself.

### Proof

On every compact subinterval of \((0,1]\), telescoping (Q6) gives

\[
M'(t)=\sum_{j=1}^k q_j(t)\rho_j(t)\ge0.
\tag{Q12}
\]

Thus \(M(0+)\) exists. Integrate contact over rank. All integrands are
nonnegative, so Tonelli applies without an assumption on \(\int v\):

\[
\begin{aligned}
c\ell
&=\int_0^\infty A(v(r))dr\\
&=\int_0^1\sum_j\rho_j(t)
   \operatorname{Leb}\{r:v(r)>x_j(t)\}\,dt\\
&=\int_0^1\sum_j\rho_j(t)q_j(t)dt
=M(1)-M(0+).
\end{aligned}
\tag{Q13}
\]

Since \(M(1)=k\), this proves the first identity in (Q9).

For \(\delta>0\), consider the finite time interval with time-to-go
\(t\in[\delta,1]\). Each positive state has death rate at least
\(q_1(t)\), because \(x_j\le x_1\) and \(q\) is decreasing. A common
nonhomogeneous Poisson clock of rate \(q_1(t)\) can therefore be coupled to
cause a downward transition whenever the state is positive; the remaining
rate is nonnegative and only causes additional downward transitions.
Consequently, with \(H_\delta=\int_\delta^1q_1(t)dt\),

\[
M(\delta)\le
\mathbb E(k-\operatorname{Pois}(H_\delta))^+
=k-P_k(H_\delta).
\tag{Q14}
\]

All rates are finite and continuous on the interval where this coupling is
used. If \(H_\delta\to\infty\), the right side tends to zero, contradicting
\(M(0+)=k-c\ell>0\). Thus \(H<\infty\); taking the limit in (Q14) gives
\(P_k(H)\le c\ell\), hence \(H\le H_0\).

The scalar first-capacity equation is differentiable for \(t>0\). It yields

\[
x_1''(t)=-q_1(t)x_1'(t),\qquad x_1'(1)=a,
\]

because \(\Psi_v(h)=0\). Therefore

\[
x_1'(t)=a\exp\left(\int_t^1q_1(s)ds\right).
\tag{Q15}
\]

Its limit at zero is \(a e^H<\infty\). On the other hand,
\(x_1(t)\downarrow0\); monotone convergence in (Q5) shows that this same
limit is \(a+\int v\). This proves the middle assertion of (Q11), without
assuming the desired integrability. Finally \(p_\ell\le1\) and (Q2) give
\(1\le A_0=a e^H\le a e^{H_0}\), proving the stated lower bound for
\(a\). ∎

The identity (Q9) is about the limiting rank-acceptance policy in the
Poisson escaped-mean model. It is not a statement that an original finite
iid policy leaves exactly this many slots unused, nor does it make the
escape coordinate free reward after capacity zero.

## 3. An exponential envelope without a circular integrability assumption

**Lemma Q-B.** There is a finite constant \(C>0\), determined by the
extremal contact solution, such that

\[
v(r)\le C p_\ell(r)\quad(r\ge0).
\tag{Q16}
\]

In particular every nonnegative polynomial rank moment of \(v\) is finite:
\(\int_0^\infty r^s v(r)dr<\infty\) for every real \(s\ge0\).

### Proof

Fix any \(t_0\in(0,1)\). The inherited positivity gives
\(\rho_1(t_0)>0\). From (Q6),
\(\rho_1'\le q_1\rho_1\), so for \(0< t\le t_0\),

\[
\rho_1(t)\ge \rho_1(t_0)
 \exp\left(-\int_t^{t_0}q_1(s)ds\right)
\ge m_1:=\rho_1(t_0)e^{-H_0}>0.
\tag{Q17}
\]

Equation (Q15) gives \(x_1(t)\le A_0t\). For
\(0< y\le x_1(t_0)\), the first term of (Q8) hence implies

\[
A(y)\ge m_1\tau_1(y)\ge \frac{m_1}{A_0}y.
\tag{Q18}
\]

For ranks at which \(v(r)\le x_1(t_0)\), contact gives
\(v(r)\le cA_0p_\ell(r)/m_1\). The remaining rank interval is bounded;
on that interval \(p_\ell\) is bounded away from zero and \(v\le h\).
Increasing the constant yields (Q16) globally. The stated moments follow
from the finite exponential-polynomial expression in (Q1). ∎

For example, one fully specified admissible constant is

\[
C=\max\left\{\frac{cA_0}{m_1},\frac{h}{p_\ell(r_0)}\right\},
\qquad r_0=q(x_1(t_0)),\quad m_1=\rho_1(t_0)e^{-H_0}.
\tag{Q19}
\]

These quantities can be bounded from certified enclosures of the contact
solution, but no such enclosures are silently assumed or claimed here.

## 4. Noncircular preparation for the sharp tail

This section records the intermediate estimates needed to avoid guessing
the sharp exponential rate and then using it to justify itself. Put
\(L(t)=\log(1/t)\).

### 4.1 Polynomial lower bounds for the marginal values

Fix \(t_0<1\) and let \(Q=q(x_1(t_0))>0\). For \(t\le t_0\),

\[
x_1(t)\ge at,\qquad
x_j'(t)\ge Q(x_{j-1}(t)-x_j(t))\quad(j\ge2).
\tag{Q20}
\]

The integrating-factor comparison, applied successively in \(j\), gives

\[
x_j(t)\ge \frac{aQ^{j-1}}{j!}e^{-Qt}t^j
\qquad(0\le t\le t_0).
\tag{Q21}
\]

For the induction, the proposed right side for \(j-1\) can be inserted
into \(Q\int_0^t e^{-Q(t-s)}x_{j-1}(s)ds\). The resulting integral is
exactly the right side in (Q21). For \(j=1\) it is bounded by \(at\).

### 4.2 Two-sided logarithmic bounds for the rank inverse

For sufficiently small \(y>0\), all \(\tau_j(y)\) are uncapped and
\(\tau_j(y)\le\tau_k(y)\). Since \(\sum_j\rho_j\le1\),

\[
A(y)\le\int_0^{\tau_k(y)}\sum_j\rho_j(t)dt\le\tau_k(y).
\tag{Q22}
\]

Contact and (Q21) thus yield, for all sufficiently large \(r\),

\[
v(r)\ge x_k(c p_\ell(r))\ge C_-p_\ell(r)^k
\tag{Q23}
\]

with some \(C_->0\). Combining (Q16) and (Q23), and using
\(p_\ell(r)=\Theta(e^{-r}r^{\ell-1})\), gives elementary constants
\(y_0>0\) such that

\[
\frac{1}{2k}\log(1/y)\le q(y)\le2\log(1/y)
\qquad(0< y< y_0).
\tag{Q24}
\]

For the lower bound, substitute \(r=\log(1/y)/(2k)\) into (Q23);
the resulting lower bound for \(v(r)\) exceeds \(y\) when \(y\) is
small. For the upper bound substitute \(r=2\log(1/y)\) into (Q16);
the resulting upper bound is below \(y\). Thus neither side assumes the
sharp tail rate that will be proved below.

### 4.3 Two-sided small-time orders

For every \(1\le j\le k\),

\[
x_j(t)=\Theta\bigl(t^j L(t)^{j-1}\bigr)
\quad(t\downarrow0).
\tag{Q25}
\]

Here and below \(L^0=1\). For \(j=1\), (Q15) gives the stronger
\(x_1(t)\sim A_0t\). To prove the upper bound inductively, use

\[
x_j'\le\int_0^{x_{j-1}}q(y)dy
\le C x_{j-1}\log(e/x_{j-1})
\tag{Q26}
\]

for small \(t\). The lower bound (Q21) makes the last logarithm
\(O(L(t))\), and the inductive upper estimate gives
\(x_j'=O(t^{j-1}L(t)^{j-1})\). Integration proves the upper half of
(Q25). Combined with the polynomial lower estimate for \(x_{j-1}\),
this shows \(x_j/x_{j-1}\to0\).

For the lower half, eventually \(x_j\le x_{j-1}/2\). By (Q24),

\[
x_j'\ge\int_{x_{j-1}/2}^{x_{j-1}}q(y)dy
\ge \frac{x_{j-1}}{4k}\log(1/x_{j-1}).
\tag{Q27}
\]

The already proved upper bound for \(x_{j-1}\) implies
\(\log(1/x_{j-1})\ge (j-1)L(t)/2\) for sufficiently small \(t\).
The inductive lower bound and integration now give
\(x_j(t)\ge c_jt^jL(t)^{j-1}\). This completes the induction.

### 4.4 Integrability of all hazards and terminal occupancy

Equations (Q21) and (Q24) imply

\[
q_j(t)=O(1+\log(1/t)),\qquad
\int_0^1q_j(t)dt<\infty\quad(1\le j\le k).
\tag{Q28}
\]

Consequently each occupancy probability has a terminal limit. In
particular

\[
\boxed{r_k:=\rho_k(0+)=
\exp\left(-\int_0^1q_k(t)dt\right)>0.}
\tag{Q29}
\]

For completeness, all terminal probabilities, including state zero, are
strictly positive. Choose disjoint compact calendar-time intervals inside
\((0,1)\) for exactly \(k-j\) transitions. Every relevant rate is strictly
positive there; the remaining integrated hazards are finite, so the event
of these transitions and no further transition has positive probability.
The event of zero transitions has probability (Q29). This argument is only
about a finite-state death chain with integrable time-dependent rates.

## 5. Exact rank-tail and initial-time asymptotics

**Theorem Q-C (sharp opposite-end laws).** With \(A_0\) and \(r_k\) from
(Q11) and (Q29), define

\[
K_{\rm tail}=
\frac{A_0}{k^k}
\left(\frac{c}{r_k(\ell-1)!}\right)^k>0.
\tag{Q30}
\]

Then every marginal has the exact initial-time asymptotic

\[
\boxed{x_j(t)\sim
\frac{A_0}{j k^{j-1}}\,
t^j\bigl(\log(1/t)\bigr)^{j-1}
\quad(t\downarrow0),\qquad1\le j\le k.}
\tag{Q31}
\]

The unique normalized extremal body has the exact rank-tail law

\[
\boxed{v(r)\sim K_{\rm tail}e^{-kr}r^{k\ell-1}
\quad(r\to\infty).}
\tag{Q32}
\]

It is continuously differentiable for all sufficiently large ranks and

\[
\boxed{\frac{v'(r)}{v(r)}\longrightarrow-k.}
\tag{Q33}
\]

These conclusions cover the same full fixed-\((k,\ell)\) Poisson family
as the inherited uniqueness theorem. They do not resolve the all-horizon
iid infimum.

### Proof: first determine the rate, then the constants

Elementary inversion of (Q25) gives

\[
\tau_j(y)=\Theta\left(
y^{1/j}(\log(1/y))^{-(j-1)/j}\right).
\tag{Q34}
\]

For instance insert a constant multiple of the displayed expression into
\(t^j(\log(1/t))^{j-1}\); the logarithm is asymptotic to
\(\log(1/y)/j\), and the two-sided constants in (Q25) then give the
two inverse bounds. Therefore \(\tau_j(y)/\tau_k(y)\to0\) for every
\(j< k\). Using (Q29) in contact yields

\[
A(y)\sim r_k\tau_k(y),\qquad
T_r:=\tau_k(v(r))\sim\frac{c}{r_k}p_\ell(r).
\tag{Q35}
\]

Combining (Q25) with \(v(r)=x_k(T_r)\) first gives only a two-sided
order, which is all that is needed at this step:

\[
v(r)=\Theta\left(p_\ell(r)^k
             (\log(1/p_\ell(r)))^{k-1}\right)
=\Theta(e^{-kr}r^{k\ell-1}).
\tag{Q36}
\]

Taking logarithms and using inverse monotonicity now proves

\[
\boxed{q(y)\sim\frac1k\log(1/y)\quad(y\downarrow0).}
\tag{Q37}
\]

The exact coefficients in (Q31) can at this point be established without
circularity. For \(j=1\) they are already (Q15). Suppose the conclusion
holds for \(j-1\). Because \(x_j/x_{j-1}\to0\) and the logarithmic
orders in (Q25) hold, (Q37) gives

\[
\begin{aligned}
x_j'(t)
&=\int_{x_j(t)}^{x_{j-1}(t)}q(y)dy\\
&\sim\frac1k x_{j-1}(t)\log(1/x_{j-1}(t))\\
&\sim\frac{j-1}{k}
\frac{A_0}{(j-1)k^{j-2}}
t^{j-1}L(t)^{j-1}.
\end{aligned}
\tag{Q38}
\]

The deleted lower portion is negligible because
\(x_j\log(1/x_j)/(x_{j-1}\log(1/x_{j-1}))\to0\), again by (Q25).
Integrating (Q38) divides its coefficient by \(j\), proving (Q31).
The integration assertion is elementary: the derivative of
\(t^jL(t)^{j-1}/j\) is asymptotic to
\(t^{j-1}L(t)^{j-1}\); apply upper and lower derivative bounds near zero.

Finally substitute (Q35) into the \(j=k\) case of (Q31). Since

\[
p_\ell(r)\sim\frac{e^{-r}r^{\ell-1}}{(\ell-1)!},
\qquad\log(1/T_r)\sim r,
\]

the coefficient is exactly (Q30), proving (Q32).

For large \(r\), \(v(r)\) lies below every \(x_j(1)\); hence no capped
inverse junction occurs in (Q8). Formula (Q38) and (Q31) show
\(x_j'(t)\sim jx_j(t)/t\). Thus the derivative of contact satisfies

\[
A'(y)=\sum_j\frac{\rho_j(\tau_j(y))}{x_j'(\tau_j(y))}
\sim\frac{r_k}{x_k'(\tau_k(y))},
\tag{Q39}
\]

because the ratios of all other terms to the \(j=k\) term are
\(O(\tau_j(y)/\tau_k(y))\to0\). Therefore, using the inherited valid
derivative formula \(v'=cp_\ell'/A'(v)\),

\[
\frac{v'(r)}{v(r)}
\sim\frac{c}{r_k}\frac{p_\ell'(r)x_k'(T_r)}{x_k(T_r)}
\sim k\frac{p_\ell'(r)}{p_\ell(r)}\longrightarrow-k.
\]

This proves (Q33) from an independent derivative calculation; no arbitrary
asymptotic equivalence has been differentiated formally. ∎

### Two useful consequences

First, inversion of (Q32) gives a full additive \(o(1)\) expansion. If
\(L_y=\log(1/y)\), then

\[
q(y)=\frac{L_y}{k}
+\left(\ell-\frac1k\right)\log L_y
+\frac{\log K_{\rm tail}-(k\ell-1)\log k}{k}+o(1).
\tag{Q40}
\]

To verify it, take the logarithm of (Q32) at \(r=q(y)\), use
\(q(y)\sim L_y/k\), and substitute that first-order expression only into
the lower-order logarithm. Second, (Q31) and (Q37) imply

\[
q_j(t)\sim\frac jk\log(1/t).
\tag{Q41}
\]

The initial-time singularity of the acceptance rates is logarithmic and
integrable. The body is unbounded in rank support, but its reward mass is
integrable with the exact tail (Q32). These are distinct assertions.

## 6. Scope, proof dependencies, and next quantitative step

The new deductions are (Q9)–(Q11), the envelope (Q16), and the sharp laws
(Q31)–(Q33), with their consequences (Q40)–(Q41). The proof relies on the
already established contact identity, endpoint attachment, strict positive
occupancy on interior times, strict marginal ordering, and the global
bound \(c\ell< k\). Their full proofs are reproduced in Parts P and N1--N5.

The constants \(A_0\), \(r_k\), and \(K_{\rm tail}\) are determined by the
unique normalized extremizer. The exact asymptotic formula is not, by
itself, a certified finite-\(r\) relative-error bound: a numerical solver
must still bound a remainder or use the nonasymptotic envelope (Q19).
Likewise, the one-dimensional bound (Q10) requires a rigorous bound on
\(c\) when used in a numerical certificate.

Parts U and R establish uniform truncation and classification of moving iid
near-extremizers. Part H gives the finite algebraic description, including
degenerate branches. The universal all-horizon equality remains unresolved.

## 7. Quantitative local stability without regularity assumptions on the candidate

The following bounds concern arbitrary normalized compactified candidates,
not only differentiable near-minimizers. They are local in positive rank;
the affine coefficients in the last assertion are not silently identified
with the final global normalization.

Let \((b,w)\in\mathcal K_\ell\), so \(0\le b\le1\),
\(0\le w\le1\), \(w\) is nonincreasing, and \(D_\ell(b,w)=1\).
Write

\[
\Delta=J_k(b,w)-c\ge0,\qquad
\beta_0=\lim_{r\to\infty}w(r),\qquad
z(t)=J_1(b,w;t),\qquad Q(t)=q_1(t).
\tag{Q42}
\]

The first value \(z\) is nondecreasing and concave for positive time,
\(0\le z(t)\le2\), and \(0\le z'(t)\le2/t\) where its derivative is
taken. These facts follow first for finite-rank cutoffs from their scalar
Bellman equation and then by limits; alternatively subtract the floor
using the inherited exact floor decomposition. In the pure constant-body,
zero-drift case \(z(t)=\beta_0\) for \(t>0\).

Define the nonnegative first-capacity residual

\[
R(t)=\Psi_w(z(t))-
\int_0^{Q(t)}(w(r)-z(t))dr\ge0.
\tag{Q43}
\]

It compares the candidate's optimal rank acceptance interval with the
baseline interval \([0,Q(t)]\). At a flat or jumped level, the positive-part
definition in (Q43), rather than an arbitrarily selected inverse, is used.

**Lemma Q-D (floor and residual controls).**

\[
\boxed{\Delta\ge(k-c\ell)\beta_0,
\qquad \int_I\rho_1(t)R(t)dt\le\Delta-(k-c\ell)\beta_0}
\tag{Q44}
\]

for every compact interval \(I\subset(0,1)\).

### Proof

Write \(w=\beta_0+u\), where \(u\downarrow0\). The exact floor identity
gives \(J_k(b,w)=k\beta_0+J_k(b,u)\), while
\(D_\ell(b,w)=\ell\beta_0+D_\ell(b,u)\). The global comparison for
\((b,u)\) proves the first bound. Its first threshold is
\(z-\beta_0\), and the residual is unchanged by this floor subtraction.

For \(u_R=u\mathbf1_{[0,R]}\), differentiate
\(\sum_j\rho_j W_j^R\), where \(W^R\) is the candidate flow, exactly as
in the inherited residual proof. Integration, contact, and the zero initial
value give

\[
J_k(b,u_R)-cD_\ell(b,u_R)
=\int_0^1\sum_j\rho_j(t)R_j^R(t)dt.
\tag{Q45}
\]

The baseline hazards are now known to be integrable by (Q28), so this
integration can also be justified directly by first cutting off time at
\(\delta>0\) and taking \(\delta\downarrow0\). Every residual is
nonnegative. The inherited low-value-deletion estimate gives uniform
convergence of the cutoff value flows because \(u(R)\to0\). For a
nontrivial \((b,u)\), its first threshold is positive at every positive
time: a positive drift suffices, and otherwise a nonzero finite-rank
subprofile supplies a strictly positive one-choice reward. Consequently
its first threshold is uniformly positive on any compact positive-time
interval. Above that threshold all sufficiently late rank values are
irrelevant, so the scalar limit satisfies its ordinary local Bellman
equation there. On the same interval the relevant stop-loss integrals are
therefore finite and converge along the cutoffs. If \((b,u)=(0,0)\), all
residuals are zero. Fatou applied to the first residual in (Q45) yields
the second assertion of (Q44). ∎

**Theorem Q-E (explicit cubic-root contact estimate).** Fix
\(0<\varepsilon<1/4\). On \(I=[\varepsilon,1-\varepsilon]\), let

\[
m=\min_I\rho_1>0,
\quad L_v=\operatorname{Lip}
 \left(v;[Q(1-\varepsilon),Q(\varepsilon)]\right)<\infty,
\quad \sigma=a/L_v>0,
\quad M=2/\varepsilon.
\tag{Q46}
\]

The Lipschitz constant may be replaced by any certified positive upper
bound on it. Then

\[
\boxed{
\sup_{2\varepsilon\le t\le1-2\varepsilon}
|w(Q(t))-z(t)|
\le E:=\left(\frac{12M^2\Delta}{m\sigma}\right)^{1/3}.}
\tag{Q47}
\]

This estimate does not assume that \(w\) is continuous, strictly decreasing,
or Lipschitz.

### Proof

The Lipschitz property of \(v\), the identity \(v(Q(t))=x_1(t)\), and
\(x_1'\ge a\) give

\[
Q(t)-Q(s)\ge\sigma(s-t)
\quad(\varepsilon\le t< s\le1-\varepsilon).
\tag{Q48}
\]

Also \(z\) is \(M\)-Lipschitz on \(I\). Fix
\(t\in[2\varepsilon,1-2\varepsilon]\), and first suppose
\(d=w(Q(t))-z(t)>0\). For \(0\le u\le d/(2M)\),
monotonicity of \(w\) implies

\[
R(t+u)\ge
\int_{Q(t+u)}^{Q(t)}(w(r)-z(t+u))dr
\ge\sigma u(d-Mu).
\tag{Q49}
\]

The displayed integral is an omitted positive-gain interval for the
baseline rank decision. If instead \(d=z(t)-w(Q(t))>0\), the same argument
backward in time gives

\[
R(t-u)\ge
\int_{Q(t)}^{Q(t-u)}(z(t-u)-w(r))dr
\ge\sigma u(d-Mu).
\tag{Q50}
\]

Here the interval is an erroneously accepted negative-gain interval.
In either case \(d\le2\), so \(d/(2M)\le\varepsilon/2\); the interval
used stays inside \(I\). Integrating (Q49) or (Q50) and using (Q44) yields

\[
\Delta\ge m\sigma\int_0^{d/(2M)}u(d-Mu)du
=\frac{m\sigma}{12M^2}d^3.
\]

This proves (Q47), including point values of any monotone representative
of \(w\): the proof only uses its order inequalities on the two sides. ∎

**Corollary Q-F (local affine rigidity with an explicit error).** Keep
\(\varepsilon\) as above, put

\[
q_+=Q(2\varepsilon),\quad q_-=Q(1-2\varepsilon),\quad
V_Q=q_+-q_-,
\tag{Q51}
\]

and use \(m,E\) from (Q46)–(Q47). There exist real numbers \(\lambda,\beta\)
such that

\[
\boxed{
\sup_{q_-\le r\le q_+}
|w(r)-\lambda v(r)-\beta|
\le E\left(1+\frac{A_0}{a}V_Q\right)
+\frac{\Delta}{m}\left(1+\frac{A_0}{a}q_+\right).}
\tag{Q52}
\]

For fixed reference solution and fixed interior rank interval, the right
side is \(O(\Delta^{1/3})\) as \(\Delta\downarrow0\).

### Proof

Write \(x=x_1\), \(f(t)=w(Q(t))\), and

\[
F(t)=b+\int_0^{Q(t)}w(r)dr-Q(t)z(t).
\tag{Q53}
\]

The scalar Bellman equation gives \(z'=F+R\). The function \(F\) is
locally absolutely continuous and, almost everywhere,

\[
F'=Q'(f-z)-Qz'.
\tag{Q54}
\]

The chain rule here is legitimate for bounded monotone \(w\): its
indefinite integral is Lipschitz, while \(Q\) and its inverse are locally
Lipschitz with nonzero slope bounds. Null exceptional rank sets therefore
give null exceptional time sets. Since \(x''=-Qx'\),

\[
\left(\frac{F}{x'}\right)'
=\frac{Q'(f-z)-QR}{x'}.
\tag{Q55}
\]

Take \(\lambda=F(1/2)/x'(1/2)\). On
\([2\varepsilon,1-2\varepsilon]\), (Q47),
\(a\le x'\le A_0\), (Q44), and monotonicity of \(Q\) imply

\[
|F(t)-\lambda x'(t)|
\le\frac{A_0}{a}
\left(EV_Q+q_+\frac{\Delta}{m}\right).
\tag{Q56}
\]

Set \(\beta=z(1/2)-\lambda x(1/2)\). Integrate
\(z'-\lambda x'=F-\lambda x'+R\) over an interval of length at most one.
Its integral has absolute value at most the right side of (Q56) plus
\(\Delta/m\). Add the bound \(|f-z|\le E\), then substitute
\(r=Q(t)\), for which \(x(t)=v(r)\). This is (Q52). ∎

### What this quantitative statement does and does not give

The escape/floor estimate (Q44), the contact error (Q47), and the local
affine error (Q52) are nonasymptotic inequalities. Their constants are
specified from the reference extremal solution and may be enclosed by a
validated solver. They are not a universal error constant depending only
on a formally entered budget pair.

In particular, (Q52) leaves \(\lambda,\beta\) free; it is not being sold
as a proved global estimate of
\(|b-a|+\int|w-v|p_\ell\). Normalization and endpoint control are needed
to identify those coefficients quantitatively. The old qualitative
uniqueness/compactness theorem does not by itself supply an explicit rate
for that final step. The local result nevertheless excludes arbitrary
shape distortions at order larger than \(\Delta^{1/3}\) on any fixed
positive-rank interval, after the only local affine freedom is accounted
for. It also gives a directly checkable contact diagnostic for a proposed
near-extremizer without smoothness assumptions on its finite-level body.

## 8. Independent scalar diagnostic and its limits

The separately implemented script
`code/stability_single_choice_diagnostic.py` evaluates the explicit
\(k=\ell=1\) contact equations by high-precision quadrature and bisection.
It does not integrate a multicapacity discretization. In this scalar
specialization, with rank variable \(r\),

\[
\rho(r)=1-c+c(r+1)e^{-r},\qquad
1=\int_0^\infty\frac{ce^{-r}}{\rho(r)}dr,
\]

\[
v(r)=ac\int_r^\infty\frac{e^{-s}}{\rho(s)^2}ds,
\qquad
a^{-1}=1+c\int_0^\infty
\frac{(1-e^{-s})e^{-s}}{\rho(s)^2}ds.
\tag{Q57}
\]

These equations follow directly by rewriting the scalar contact and
occupancy equations in rank coordinates. They are a check on the constants
in the new general formula, not a new single-choice theorem or a claim to
originate the classical sharp scalar constant.

At 60 decimal-digit working precision the script obtains
\(c\approx0.7454403321142356154\),
\(a\approx0.4870973180792030916\), and
\(A_0\approx1.9134897610637666766\). It checks the horizon, normalization,
top-height identity \(v(0)=c\), and
\(A_0=a+\int v=a/(1-c)\). The observed ratio of \(v(r)\) to the
predicted \([ac/(1-c)^2]e^{-r}\) is approximately 0.998473 at rank 10,
0.999999870 at rank 20, and differs from 1 by about
\(5.17\times10^{-16}\) at rank 40. The actual output is retained in
`results/stability_single_choice_diagnostic.json`.

This is **floating-point diagnostic evidence**, not certified interval
arithmetic, a proof of (Q32), an exhaustive numerical verification, or an
independent mathematical review. The universal-budget statements above
rest on their written proofs.


# References and evidential scope

- **[MGLP]** Molina, Gast, Loiseau and Perchet. *Prophet Inequalities: Competing with the Top ell Items is Easy*. Proceedings of SODA 2025, pp. 1270–1307. DOI: [10.1137/1.9781611978322.38](https://doi.org/10.1137/1.9781611978322.38). Technical comparison uses the [author version, arXiv:2408.07616v2](https://arxiv.org/html/2408.07616v2), particularly §§3.1, 5.1–5.2 and the finite-support proposition. Publisher metadata and abstract were checked; the final publisher chapter was not read in full.
- **[BPS]** Brustle, Perez-Salazar and Verdugo. *Splitting Guarantees for Prophet Inequalities via Nonlinear Systems*. Mathematics of Operations Research. DOI: [10.1287/moor.2024.0413](https://doi.org/10.1287/moor.2024.0413). Technical scope and §6 checked in [arXiv:2406.17767v2](https://arxiv.org/html/2406.17767v2).
- **[JMZ]** Jiang, Ma and Zhang. *Tightness Without Counterexamples: A New Approach and New Results for Prophet Inequalities*. Mathematics of Operations Research. DOI: [10.1287/moor.2023.0221](https://doi.org/10.1287/moor.2023.0221). Finite LP claims and proof checked in [arXiv:2205.00588v5](https://arxiv.org/html/2205.00588v5), §4.3, Proposition 4.8.
- **[KERNEL]** *Kernel Methods for Refined Prophet Inequalities*. [arXiv:2608.08662v1](https://arxiv.org/html/2608.08662v1). Model, §3.2 and Lemmas 33–34 were checked. No refereed publication is asserted here.
- **[KM]** Kong and Murthy. *Multiunit I.I.D. Prophet Inequalities via Extreme Value Asymptotics*. [arXiv:2602.18756v2](https://arxiv.org/abs/2602.18756). Version, abstract and fixed-law model were checked; fixed-law asymptotics are distinguished from arbitrary moving-law minimax.
- **[CV]** *Competition Versus Complexity in Multiple-Selection Prophet Inequalities*. [arXiv:2602.20398v2](https://arxiv.org/abs/2602.20398). Its threshold-policy and extra-sample model was checked for near-neighbor comparison.
- **[FCL]** *IID multiunit prophet limits*, public research manuscript at fixed version `30789207c579d1a873e507fc7b22820056815093`, [paper](https://github.com/ipitchford/iid-multiunit-prophet-limits/blob/30789207c579d1a873e507fc7b22820056815093/paper.md). The fixed-capacity diagonal limit, profile/coverage representation and two-unit certificate are prior contributions. Its certificates were not replayed here, and refereed status is not asserted.
- **[RC]** *Record Constraints in IID Prophet Selection*. [Public research manuscript](https://github.com/LUOLINGc325/EDGE-Public/blob/bcfd7544ab0648568ef53ffc40655019c5060cea/papers/record-constrained-prophet-gap/paper.zh.md). This work is cited to exclude previously attributed record-constrained results from the novelty claims. None of the present proofs uses its conclusions as lemmas.
- **[BPR]** Basu, Pollack and Roy. *Algorithms in Real Algebraic Geometry*, 2nd edition, Springer, 2006. DOI: [10.1007/3-540-33099-2](https://doi.org/10.1007/3-540-33099-2). Quantifier elimination, algebraic sample points and root isolation are standard imported algorithms. Official bibliography and chapter scope were checked; no general CAD run is reported.
- **[HK]** Hill and Kertz. *Comparisons of stop rule and supremum expectations of i.i.d. random variables*. Annals of Probability (1982). DOI: [10.1214/aop/1176993861](https://doi.org/10.1214/aop/1176993861). Classical single-choice constants and nonattainment are credited; incomplete classic full-text priority coverage is not treated as evidence of absence.

Finite rational or algebraic checks support implementation consistency. The one-capacity numerical example is a floating-point diagnostic. Neither replaces the proofs above. No machine-checked proof of the complete mathematical scope is included in this manuscript.
