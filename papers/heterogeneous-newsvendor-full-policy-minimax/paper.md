# Exact Minimax Decisions from Heterogeneous and Censored Demand

## Abstract

We study minimax expected regret for inventory decisions learned from independent, possibly censored and nonidentically distributed demand observations. For every fixed censoring design, every finite sample size, and every critical ratio, the unrestricted minimax value over bounded demand laws equals a finite experiment supported on the censoring knots and support endpoints. A deterministic integral of finite-table lookups attains the value. Observing the stockout flags in addition to sales does not lower this unrestricted minimax value: a common right shift of the knot-supported experiments gives a matching lower bound without assuming that policies are continuous. Separate Kolmogorov radii allow heterogeneous historical laws.

For three uncensored observations and symmetric loss, we also solve the entire heterogeneous-radius problem: an optimal policy is a convex combination of the best observation and the sample median, and the optimum is computable from polynomials of degree at most three. This determines the complete intermediate value curve between a heterogeneous perturbation of saturation and the region where additional sources are useless.

The corresponding single clipped symmetric least-favorable-pair formula fails at larger sample sizes. An explicit two-quality, 244-observation instance admits a four-state prior whose Bayes regret exceeds the supremum of all canonical clipped symmetric pairs by more than \(1/200000\). This is an exact rational certificate, not a numerical extrapolation.

For coupled vector decisions, we characterize the feasible sets on which the threshold comparator identity is exact, transfer unrestricted minimax policies to finite binary experiments, and allow arbitrary dependence within each independent historical vector row. A sharp geometric quantity gives the exact worst comparator defect for every compact convex inventory set. Coordinate reflections extend the exact transfer to bipartite networks of pairwise capacity constraints. Fixed target dimension and a fixed number of quality profiles admit certified polynomial additive approximation. We distinguish the comparator defect, a particular policy construction, and the actual statistical minimax gap throughout.

## 1. Problem, contribution, and relation to prior work

For a scalar inventory \(a\in[0,1]\), future demand \(Y\sim F_0\), and critical ratio \(q\in(0,1)\), the normalized loss is
\[
\ell_q(a,Y)=(1-q)(a-Y)_+ + q(Y-a)_+.
\]
Historical observations \(X_i\sim F_i\) are independent and satisfy \(\|F_i-F_0\|_\infty\le e_i\). Regret compares expected future cost with the optimal fixed inventory for \(F_0\). The infimum ranges over every measurable randomized data-to-inventory policy. In the symmetric results below \(q=1/2\). For the vector model we use \(\tau_j=1-q_j\), so \(\tau_j\) multiplies overage cost.

The scalar all-policy Boolean-table reduction, its deterministic area lift, finite corner certificates, common-radius saturation, and earlier heterogeneous quality boundaries are retained mathematical foundations. They are proved in Appendix A. The earlier global additional-source criterion from a homogeneous best group is retained in Appendix B. Grouped computation, pre-observation randomized acquisition, and local activation laws are retained in Appendix C. These results are dependencies and are not counted again as contributions of the present extensions.

The principal new result is the exact unrestricted censored-data minimax reduction. It covers arbitrary measurable randomized policies and all fixed historical censoring designs, including observations at zero and at the full support endpoint. The finite experiment and its attaining lookup-integral policy apply both to sales alone and to sales with stockout flags. The equality of these information models is a worst-case statement for arbitrary laws on the entire support interval; it does not concern the value of flags at a specified distribution, on a known finite demand lattice, or in online adaptive inventory control.

The new uncensored scalar result is the global three-observation policy theorem, including its proof of log concavity for an entire policy segment and the exact intermediate quality curve. The new obstruction is an explicit strict separation between the unrestricted minimax value and all canonical clipped symmetric pair bounds. These two statements identify both a globally solvable heterogeneous regime and a precise failure of its tempting general extension.

The new vector contribution is an exact all-policy statistical transfer for coupled feasible decisions under heterogeneous observations, including arbitrary dependence within each independent vector row. For every compact convex action set, we identify the exact worst comparator defect and an explicit universal additive transfer bound. The defect is attained by deterministic demand. In the marginal-Kolmogorov observation model, reflected threshold geometry also covers bipartite pairwise-capacity networks.

### Prior work and the limits of the comparison

Besbes, Ma, and Mouchtaki's contextual newsvendor analysis [BMM26] establishes exact worst-case analysis for specified nondecreasing separable policies, including weighted empirical risk minimization and suitable convex combinations. Their heterogeneous framework [BMM25] supplies asymptotic comparisons. Besbes and Mouchtaki [BM23] solve the iid relative-regret problem. Stoye [Stoye12] supplies the common-validity finite-sample decision-theoretic baseline. The present results do not claim those models, Bernoulli reductions for specified policy classes, or homogeneous saturation as new.

The threshold optimization underlying isotonic decisions is classical. Stanley [Stanley86] gives the order-polytope vertex structure and the affine relation for height-one order and chain polytopes. Jordan, Mühlemann, and Ziegel [JMZ22] treat general distributions and minimizing upper sets for isotonic optimization. Our statistical transfer uses these geometries; its claim concerns the unrestricted finite-sample minimax problem, the precise observation-dependence model, and the sharp comparator defect.

Kumar and Mouchtaki [KM26] give finite-dimensional risk characterizations and certified optimization for specified piecewise-separable policies with censored observations. Their observation model includes sales and stockout flags, and their manuscript explicitly leaves unrestricted censored-policy minimax optimality unresolved. Part I addresses that iid fixed-design question and additionally allows heterogeneous Kolmogorov radii. It does not infer completeness of their restricted policy class. Their unrestricted iid uncensored additive-regret result is a known special case.

Hssaine and Sinclair [HS26] characterize the identification loss under an ambiguity set anchored to a demand distribution below its observable boundary and prove finite-sample guarantees with matching rates up to logarithmic factors. Their published censored-demand work is technically relevant to the information question. Our criterion maximizes over all bounded demand laws and characterizes every finite-sample minimax value through an exact game; it does not identify their conditional ambiguity problem with ours. Besbes and Muharremoglu [BM13] demonstrate the importance of lost-sales information in an online discrete-demand model. The unrestricted offline value equality in Part I relies on its distinct support and design assumptions.

Chen, Jin, and Qin [CJQ26] study multistage inventory decisions with integer demand, identified sets anchored to population stockout logs, bounded informative stocking, and a deterministic Markov deployment class. Their finite-sample guarantees concern learning above the resulting population information loss. This differs from the fixed-design, continuous-support sample-to-action minimax experiment in Part I. Their recorded-boundary equivalence concerns population identification and does not establish the finite-sample comparison with atom-distinguishing stockout flags proved here.

The general nonsaturated heterogeneous scalar optimum for arbitrary sample size is not solved by the three-observation formula. The four-state example does not determine the exact value of that instance, the minimum possible counterexample size, or the minimum support of every least-favorable prior. A positive geometric comparator defect is not by itself a positive statistical minimax gap. Equal-budget adaptive acquisition is also not established.

### Reading guide

Part I proves the unrestricted censored-data equivalence, its information comparison, and certified computation. Part II proves the exact three-observation result and its quality-perturbation curve. Part III gives the strict rational obstruction. Part IV develops the coupled-vector transfer, dependence model, geometric defect, and capacity-network consequence. The appendices retain the scalar foundations and prior correct extensions with their proofs. Theorem and equation numbers are local to each part or appendix; the theorem and computation subsections I.A and I.B also use separate local numbering. Cross-part references name their destination. In Part II, labels (C1)–(C4) denote the quality-perturbation curve; in Part I.B, labels beginning with C denote its computational formulas.


## Part I. Exact unrestricted decisions with censored demand

### A. Exact finite-experiment theorem

#### 1. Main conclusion and precise model

For every fixed finite censoring design, the unrestricted minimax problem with bounded demand reduces exactly to a finite experiment supported on the censoring knots and the two support endpoints. The reduction permits arbitrary measurable randomized policies, heterogeneous source distributions with separate Kolmogorov bounds, atoms, and censoring at zero or one.

The same finite value holds whether the decision maker observes only sales or also observes the exact stockout flags. There exists a minimax policy that ignores the flags. This is equality of unrestricted worst-case values over the specified distribution class; it does not say that flags are uninformative under a specified distribution or that ignoring them preserves every policy's risk.

Collect the distinct censoring levels together with the support endpoints into

\[
0=c_0\lt c_1\lt \cdots\lt c_K=1,\qquad
\ell_k=c_k-c_{k-1}>0.
\]

The endpoints are included even if no observation was collected there. Source $i\in\{1,\ldots,n\}$ has a known censoring index $m_i\in\{0,\ldots,K\}$ and a known ambiguity radius $e_i\ge0$. Historical demands $X_i\sim F_i$ are independent, and the future demand $Y\sim F_0$ is independent of all historical observations. All laws are supported on $[0,1]$, and

\[
\|F_i-F_0\|_\infty\le e_i.
\tag{1}
\]

The case $n=0$ is allowed, with the usual empty-product convention. Repeated censoring levels correspond to repeated indices $m_i$, not zero-length intervals.

The two observation models are:

- Sales: $Z_i=\min(X_i,c_{m_i})$.
- Sales and flags: $(Z_i,\Delta_i)$, where $\Delta_i=\mathbf1\{X_i\le c_{m_i}\}$.

Thus a sale exactly at a censoring level may be accompanied by either flag; atoms are not silently excluded. A policy is any measurable map from its observations and an independent random seed to an action in $[0,1]$.

Use normalized pinball loss

\[
\rho_\tau(a,y)=\tau(a-y)_++(1-\tau)(y-a)_+,\qquad 0\lt \tau\lt 1.
\]

The usual critical fractile is $q=1-\tau$. Multiplying both costs by a common positive constant multiplies every value below by that constant. Write

\[
C_{F_0}(a)=\mathbb E_{F_0}\rho_\tau(a,Y),\qquad
R(\pi;F_0,\ldots,F_n)
=\mathbb E C_{F_0}(\pi)-\min_{a\in[0,1]}C_{F_0}(a).
\]

Let $V_{\rm sales}$ and $V_{\rm flags}$ denote the respective infima of the worst-case regret over all these policies.

The endpoint cost ratios are immediate: at $\tau=0$, action one has zero cost for every demand, while at $\tau=1$, action zero does. Thus all three values in Theorem 1 are zero at those endpoints as well.

#### 2. The finite knot experiment

For each $i=0,\ldots,n$, let $q_i=(q_{i0},\ldots,q_{iK})$ be a probability vector. Define the compact state set

\[
\mathcal P_e=
\left\{(q_0,\ldots,q_n)\in(\Delta_K)^{n+1}:
\left|\sum_{j=0}^{r}(q_{ij}-q_{0j})\right|\le e_i
\text{ for }i\ge1,\ 0\le r\lt K
\right\}.
\tag{2}
\]

The future latent index $J_0$ has law $q_0$. Historical indices $J_i$ are independent with laws $q_i$. In the finite experiment, source $i$ reveals only

\[
O_i=\min(J_i,m_i)\in\{0,\ldots,m_i\}.
\tag{3}
\]

Its future demand value is $c_{J_0}$. For a deterministic table

\[
a:\mathcal O:=\prod_{i=1}^n\{0,\ldots,m_i\}\longrightarrow[0,1],
\]

define

\[
R_{\rm fin}(a;q)
=
\mathbb E_{q_1,\ldots,q_n}\!
\left[\sum_{j=0}^K q_{0j}\rho_\tau(a(O),c_j)\right]
-\min_{0\le r\le K}\sum_{j=0}^Kq_{0j}\rho_\tau(c_r,c_j),
\tag{4}
\]

\[
V_{\rm fin}=\min_{a\in[0,1]^{\mathcal O}}\max_{q\in\mathcal P_e}
R_{\rm fin}(a;q).
\tag{5}
\]

The scalar oracle minimum is attained at a knot because its expected loss is convex and affine between adjacent knots. Independent randomization of table actions does not reduce (5): conditioning on $O$ and replacing a randomized action by its mean weakly decreases expected loss by convexity. Both compact sets in (5) are finite dimensional, the payoff is continuous, and a minimizing table exists.

The finite experiment deliberately uses the sales symbols (3), including when it is used to characterize $V_{\rm flags}$. The proof for that stronger observation model appears in Section 6; literal knot-supported laws alone would not justify that lower bound.

#### 3. The exact lift

For $k=1,\ldots,K$, define the interval-fill coordinates

\[
\phi_k(y)=
\min\!\left(1,\max\!\left(0,\frac{y-c_{k-1}}{\ell_k}\right)\right),
\qquad
\Phi(y)=(\phi_1(y),\ldots,\phi_K(y)).
\tag{6}
\]

They satisfy $\sum_k\ell_k\phi_k(y)=y$. For $u\in(0,1)$, let

\[
Q_u(y)=\sum_{k=1}^K\ell_k\mathbf1\{\phi_k(y)>u\}.
\tag{7}
\]

The result is a knot, since $\Phi(y)$ is nonincreasing in its coordinates. Equivalently, on an interval $(c_{k-1},c_k)$, $Q_u$ rounds to $c_k$ if $u\lt \phi_k(y)$ and to $c_{k-1}$ otherwise. Every knot is fixed.

For a table $a$, its continuous-data lift is

\[
A_a(Z)=
\int_0^1
a\!\left(\operatorname{index}(Q_u(Z_1)),\ldots,
         \operatorname{index}(Q_u(Z_n))\right)\,du.
\tag{8}
\]

Here $\operatorname{index}(c_j)=j$; because $Z_i\le c_{m_i}$, the argument lies in $\mathcal O$.

**Theorem 1 (unrestricted censored-demand equivalence).** Under (1),

\[
\boxed{V_{\rm flags}=V_{\rm sales}=V_{\rm fin}.}
\tag{9}
\]

For every finite table $a$, the deterministic lift (8) has worst-case regret exactly

\[
\sup_{F_0,\ldots,F_n}R(A_a;F_0,\ldots,F_n)
=\max_{q\in\mathcal P_e}R_{\rm fin}(a;q).
\tag{10}
\]

This equality holds in both observation models because (8) ignores the flags. In particular, a minimizing finite table yields an unrestricted minimax policy in both models.

Each realized observation contributes at most one interior breakpoint of the integrand in (8). Thus its evaluation uses at most $n+1$ constant pieces, regardless of $K$. No monotonicity or separability assumption is imposed on the table.

#### 4. Geometric and analytic identities

We supply the elementary ingredients rather than relying on a policy-class assumption.

##### 4.1 Interval loss decomposition and feasible projection

Let

\[
\mathcal K=\{z\in[0,1]^K:z_1\ge z_2\ge\cdots\ge z_K\}.
\]

Its vertices are the prefix vectors $v^r=(\mathbf1\{k\le r\})_{k=1}^K$, $0\le r\le K$, and $\Phi(c_r)=v^r$. The chain curve $\Phi([0,1])$ has convex hull $\mathcal K$.

For all $a,y\in[0,1]$,

\[
\rho_\tau(a,y)
=\sum_{k=1}^K\ell_k
  \rho_\tau(\phi_k(a),\phi_k(y)).
\tag{11}
\]

Indeed the coordinate differences all have the same sign and their weighted sum is $a-y$. More generally, for every $z\in\mathcal K$, the scalar projection

\[
L(z)=\sum_k\ell_kz_k
\]

satisfies

\[
\rho_\tau(L(z),y)
\le\sum_k\ell_k\rho_\tau(z_k,\phi_k(y)).
\tag{12}
\]

This follows from the subadditivity of positive parts and
$L(z)-y=\sum_k\ell_k(z_k-\phi_k(y))$. Therefore relaxing the chain curve of feasible actions to $\mathcal K$ leaves the oracle minimum and the attainable minimax value unchanged: curve actions embed without altering loss, and scalar projection weakly improves every relaxed action.

##### 4.2 The comparator identity

For fixed $F_0$, put

\[
h_k(u)=\ell_k\{\tau-\Pr(\phi_k(Y)>u)\}.
\tag{13}
\]

Each $h_k$ is nondecreasing and measurable. The vector expected cost

\[
\widetilde C(z)
=\sum_k\ell_k\mathbb E\rho_\tau(z_k,\phi_k(Y))
\]

has the integral representation

\[
\widetilde C(z)
=\widetilde C(0)+\sum_k\int_0^{z_k}h_k(u)\,du.
\tag{14}
\]

Its comparator is

\[
\min_{a\in[0,1]}C_{F_0}(a)
=\widetilde C(0)+\int_0^1\min_{v\in\mathcal K}h(u)\cdot v\,du.
\tag{15}
\]

For completeness, the usual scalar integral identity is

\[
C_{F_0}(a)=C_{F_0}(0)
+\int_0^a\{\tau-\Pr(Y>s)\}\,ds.
\]

Its integrand is nondecreasing, so its minimum over $a$ equals the constant plus the integral of the integrand's negative part. On each interval $(c_{k-1},c_k)$, substitute $s=c_{k-1}+u\ell_k$. For fixed $u$, these thresholds increase in $k$, so $h_k(u)/\ell_k$ increases in $k$. Their negative coordinates form a prefix; consequently $\min_{v\in\mathcal K}h(u)\cdot v=\sum_k\min(0,h_k(u))$. This proves (15). Boundedness justifies all integrals and atoms cause no problem.

##### 4.3 Rearrangement

If $b:[0,1]\to[0,1]$ is measurable, $\bar b=\int_0^1b(u)\,du$, and $h$ is nondecreasing, then

\[
\int_0^{\bar b}h(u)\,du\le\int_0^1h(u)b(u)\,du.
\tag{16}
\]

Subtract $h(\bar b)$ from the integrand, using equality of the two coefficients' integrals. For $u\lt \bar b$, both $h(u)-h(\bar b)$ and $b(u)-1$ are nonpositive. For $u>\bar b$, both $h(u)-h(\bar b)$ and $b(u)$ are nonnegative. This proves (16), with the endpoint cases immediate.

#### 5. Upper bound and exact transfer for sales tables

Fix any feasible continuous law tuple and a finite table $a$. The map $Q_u$ is nondecreasing and fixes every censoring knot. Hence it commutes with censoring:

\[
Q_u(\min(y,c_m))=\min(Q_u(y),c_m).
\tag{17}
\]

The quantized laws $F_i^u=\mathcal L(Q_u(X_i))$ are supported on the knots. For $0\le j\lt K$,

\[
F_i^u(c_j)=F_i(c_j+u\ell_{j+1}).
\tag{18}
\]

Therefore their probability vectors satisfy all inequalities in (2). Historical independence survives each fixed deterministic quantization. This verifies the finite model simultaneously, including all cumulative constraints, rather than treating separate thresholds as independent observations.

For each realized sales vector, write

\[
z(Z)=\int_0^1
\Phi\!\left(a(\operatorname{index}(Q_u(Z)))\right)\,du.
\]

The vector lies in $\mathcal K$, and $L(z(Z))=A_a(Z)$. Applying (12), then applying (16) to every coordinate in (14), and finally subtracting (15), gives

\[
\begin{aligned}
R(A_a;F_0,\ldots,F_n)
&\le
\int_0^1
\left[
h(u)\cdot
\mathbb E\Phi\!\left(a(\operatorname{index}(Q_u(Z)))\right)
-\min_{v\in\mathcal K}h(u)\cdot v
\right]du\\
&=
\int_0^1 R_{\rm fin}(a;q^u)\,du\\
&\le\max_{q\in\mathcal P_e}R_{\rm fin}(a;q).
\end{aligned}
\tag{19}
\]

The equality follows because the future quantized vector is a prefix endpoint vector and the loss is affine in the lifted action coordinates for such future laws. Directly, its future tail means are $\Pr(Q_u(Y)\ge c_k)=\Pr(\phi_k(Y)>u)$, which are exactly the means in (13). All exchanges of expectations and integrals are justified by boundedness.

Conversely, every $q\in\mathcal P_e$ is realized by independent laws on the literal knots, with $\|F_i-F_0\|_\infty$ equal to the largest cumulative difference in (2). For those inputs $Q_u(Z)=Z$ at every $u\in(0,1)$ and (8) equals the original finite table. Its regret is precisely (4). This proves the reverse inequality in (10), as well as

\[
V_{\rm sales}=V_{\rm fin},\qquad V_{\rm flags}\le V_{\rm fin}.
\]

The sales minimax lower bound also follows by restricting any continuous randomized policy to knot inputs and averaging its independent randomization using convexity.

#### 6. Why stockout flags do not improve the minimax value

This step is necessary: at literal knots the flag distinguishes $X_i=c_{m_i}$ from $X_i>c_{m_i}$, whereas the finite sales symbol (3) merges them. Ignoring that distinction would leave a genuine gap in an all-policy lower bound.

Choose $0\lt \varepsilon\lt \min_k\ell_k$, and embed the knot index $j$ at

\[
s_j^\varepsilon=
\begin{cases}
c_j+\varepsilon,&j\lt K,\\
1,&j=K.
\end{cases}
\tag{20}
\]

These points remain strictly increasing. For any $q\in\mathcal P_e$, use the future and historical distributions on these common support points with the same mass vectors $q_i$. Their Kolmogorov distances are exactly the cumulative differences in (2), so the entire shifted model is admissible. In particular, an iid tuple remains iid.

For a censoring index $m\lt K$, the rich observation is

\[
\begin{cases}
(c_j+\varepsilon,1),&j\lt m,\\
(c_m,0),&j\ge m.
\end{cases}
\tag{21}
\]

It is an injective relabeling of the finite symbol $O=\min(j,m)$, and contains no additional information. At $m=K$, every observation is uncensored with flag one, and the distinct sales $s_j^\varepsilon$ identify $j$, again exactly as in (3). At $m=0$, every shifted demand is positive, so all observations equal $(0,0)$, also matching the single finite symbol.

Now fix an arbitrary measurable randomized rich-observation policy $\pi$. Restricting it to the finite observation vectors in (21) defines a randomized finite table, which may depend on $\varepsilon$; denote it by $\pi_\varepsilon$. No continuity or limiting behavior of this table is assumed.

For every action $a$ and every $j$,

\[
|\rho_\tau(a,s_j^\varepsilon)-\rho_\tau(a,c_j)|\le\varepsilon.
\]

The same bound holds for expected costs, and the oracle minima differ by at most $\varepsilon$. Hence, uniformly over all table actions, randomizations and feasible mass profiles,

\[
R(\pi;F_0^\varepsilon,\ldots,F_n^\varepsilon)
\ge R_{\rm fin}(\pi_\varepsilon;q)-2\varepsilon.
\tag{22}
\]

Taking the supremum over $q$ on the right gives at least $V_{\rm fin}-2\varepsilon$, since randomized finite tables cannot beat (5). Therefore

\[
\sup_{F_0,\ldots,F_n}R(\pi;F_0,\ldots,F_n)
\ge V_{\rm fin}-2\varepsilon
\]

for every positive sufficiently small $\varepsilon$. Letting $\varepsilon$ decrease to zero and then taking the infimum over $\pi$ yields $V_{\rm flags}\ge V_{\rm fin}$. Together with Section 5, this proves (9).

This is a uniform approximation of the loss in a family of finite experiments. It is not an assertion that an arbitrary policy is continuous under perturbations of its observed data. $\square$

#### 7. Finite linear decision representation

For the computational continuation, represent each table entry by $z(o)\in\mathcal K$. Put

\[
p_k(q_0)=\sum_{j=k}^Kq_{0j},\qquad
h_k(q_0)=\ell_k(\tau-p_k(q_0)).
\]

The finite regret is

\[
R_{\rm vec}(z;q)
=h(q_0)\cdot\mathbb E_q z(O)
-\min_{0\le r\le K}h(q_0)\cdot v^r.
\tag{23}
\]

Its minimax value equals $V_{\rm fin}$. A scalar table embeds by $z(o)=\Phi(a(o))$, preserving every finite cost. Conversely, the scalar table $a(o)=L(z(o))$ weakly decreases every finite cost by (12). The oracle is unchanged. Thus allowing the entire order polytope does not change the minimax optimum and makes the decision variables and each fixed-state epigraph constraint linear.

This is a finite-dimensional continuous-nature game, not automatically a finite LP. The computational section below supplies certified grid and vertex-orbit algorithms with their actual fixed-dimension assumptions. The present result alone does not claim polynomial complexity when the number of censoring levels grows.

#### 8. An exact one-sample example

Take one iid historical demand, censor it at $c=1/2$, and use symmetric normalized costs $\tau=1/2$. The exact unrestricted value in either information model is

\[
V_{\rm flags}=V_{\rm sales}=\frac18.
\tag{24}
\]

An optimal finite table and its lift are

\[
a(0)=\frac14,\qquad a(1/2)=\frac34,\qquad
A(Z)=\frac14+Z,\quad Z=\min(X,1/2).
\tag{25}
\]

For a future law with knot masses $(q_0,q_1,q_2)$ on $(0,1/2,1)$, the expected table cost is

\[
\frac18+\frac14q_0(q_1+2q_2).
\]

The oracle costs at the three knots are respectively

\[
\frac{q_1+2q_2}{4},\qquad
\frac{q_0+q_2}{4},\qquad
\frac{2q_0+q_1}{4}.
\]

The product $q_0(q_1+2q_2)$ is at most each of these three numerators. The first inequality uses $q_0\le1$; the second has difference $q_0^2+(1-q_0)q_2\ge0$; the third follows from $q_1+2q_2\le2$. Therefore regret is at most $1/8$. The laws concentrated at $1/2$ and at $1$ give the same finite sales symbol, and balancing their losses gives the matching sales lower bound. For rich observations, laws concentrated at $1/2+\varepsilon$ and at $1$ both give sales $1/2$ and flag zero. Their minimax regret is $(1/2-\varepsilon)/4$, tending to $1/8$. This independently illustrates the right-shift lower bound.

#### 9. Scope, boundary cases, and source comparison

The censoring levels are fixed and known before observing demand. The distribution class allows arbitrary support points throughout $[0,1]$, including arbitrarily small right shifts of atoms. The theorem does not cover a known finite demand lattice that forbids those shifts, inventory levels chosen adaptively in an online problem, unknown censoring levels, or dependence between future demand and the historical sample. It does allow sources with different laws, arbitrary atoms at censoring levels, and policies with discontinuous actions. Duplicate historical censor levels are grouped into the same knot; unused support endpoints remain part of the construction.

Equality of the unrestricted minimax values does not assert zero value of flags at a fixed demand law, in an online adaptive inventory model, or within a specified policy family such as Kaplan–Meier. These distinctions matter: Besbes and Muharremoglu [BM13] analyze repeated decisions with discrete demand and obtain different regret behavior under sales-only and richer observation models. That is a different information-design problem, and its conclusion is compatible with (9).

If $n=0$, or every censoring level equals zero, sales are uninformative and the exact value is $\tau(1-\tau)$, attained by the constant action $1-\tau$. Theorem 1 shows the same minimax value even with flags, because the shifted lower-bound family makes every flag zero. If all observations are uncensored at one, $K=1$ suffices and the theorem reduces to the preserved scalar Bernoulli minimax reduction.

**Prior-work positioning.** Kumar and Mouchtaki [KM26] study the iid bounded-demand problem with the rich observation $(S,\Delta)$ in Section 2. Their Definition 1 restricts the master reduction to piecewise-separable policies, and their policy-design construction in Section 5 optimizes a subclass. The discussion following Theorem 4 in Section 5 explicitly leaves unrestricted minimax optimality unresolved. Theorem 1 addresses that fixed-design iid question by setting every $e_i=0$, and additionally allows separate heterogeneous Kolmogorov radii. It neither reclaims their policy-evaluation results nor assumes their subclass is complete. Their paper was a 2026 preprint at the time of this comparison.

The published contextual-newsvendor work of Besbes, Ma and Mouchtaki [BMM26] supplies a close Kolmogorov-model comparator and exact WERM performance analysis. The original manuscript already supplies the uncensored unrestricted scalar lift. The new claim here is the exact censoring-compatible interval reduction, its unrestricted policy optimization, and the equality of the sales-only and rich-flag minimax values.

##### Exact-arithmetic reproduction

The standard-library program code/verify_censored_transfer.py uses rational arithmetic throughout. It verifies the interval loss identity and projection inequality, the common-quantization censoring identity, the right-shift channel isomorphism for every censoring knot including zero and one, exact preservation of cumulative Kolmogorov distances, the rearrangement inequality, and complete lift-risk comparisons on rational atomic laws with nonmonotone tables. It also checks the one-sample certificate (24)–(25). The actual output and script hash are saved in results/censored_transfer_verification.json. These finite diagnostics do not replace the universal proof or an independent audit.


### B. Certified computation for the censored experiment

#### 1. Model and the finite game

Fix knots
\[
 0=c_0\lt c_1\lt \cdots\lt c_K=1,\qquad \ell_j=c_j-c_{j-1},
\]
including all historical censoring levels. Observation \(i\) has censor \(c_{m_i}\), with \(0\le m_i\le K\), and comes from an independent demand \(X_i\sim F_i\) on \([0,1]\). Future demand \(Y\sim F_0\) is independent of the historical sample. The only distributional restrictions are
\[
 \|F_i-F_0\|_\infty\le e_i,\qquad 0\le e_i\le1.
\]
The iid case has all \(e_i=0\). Policies may use sales \(Z_i=\min(X_i,c_{m_i})\), or both sales and the indicator \(\delta_i=\mathbf1\{X_i\le c_{m_i}\}\). Their inventory is any measurable randomized action in \([0,1]\). Loss is
\[
 L_\tau(a,y)=\tau(a-y)_++(1-\tau)(y-a)_+,
 \qquad 0\lt \tau\lt 1.
\]
Regret subtracts the best constant inventory under the true future law, after taking expected loss over the independent historical sample and policy randomization.

The companion transfer theorem identifies the unrestricted minimax value, with or without the indicators, with a finite game on demand knots \(\{c_0,\ldots,c_K\}\). Write
\[
 f_j=\Pr(Y\le c_j),\qquad j=0,\ldots,K-1,
\]
so the future parameter belongs to
\[
 \mathcal D_K=\{f\in[0,1]^K:f_0\le\cdots\le f_{K-1}\}.
\]
A source demand at knot index \(j\) produces sales index \(\min(j,m_i)\). The largest observable index represents all source demands at or above its censor, including equality. This is the sales-only finite channel; the companion theorem shows that the additional indicators cannot reduce the unrestricted worst-case value in the stated ambiguity class.

Let \(V\) denote this common finite and continuous minimax value. We prove a rational linear-programming scheme returning an implementable policy, a lower bound on \(V\), and an upper bound whose difference is explicitly controlled.

#### 2. Linear action coordinates without a policy-class restriction

Define interval-fill coordinates
\[
 \phi_j(a)=\min\{1,\max\{0,(a-c_{j-1})/\ell_j\}\},
 \qquad j=1,\ldots,K.
\]
They satisfy
\[
 a=\sum_{j=1}^K\ell_j\phi_j(a),\qquad
 1\ge\phi_1(a)\ge\cdots\ge\phi_K(a)\ge0.
\]
Write
\[
 \mathcal O_K=\{z\in[0,1]^K:z_1\ge\cdots\ge z_K\},
 \qquad
 v^k=(\underbrace{1,\ldots,1}_{k},0,\ldots,0),
 \quad k=0,\ldots,K.
\]
The vectors \(v^k\) are the vertices of \(\mathcal O_K\), and \(\phi(c_k)=v^k\). For a knot-supported future law, put
\[
 h_j(f)=\ell_j(\tau-1+f_{j-1}),
 \qquad
 b(f)=\sum_{j=1}^K\ell_j(1-\tau)(1-f_{j-1}).
\]
Then its expected inventory cost is
\[
 C_f(a)=b(f)+h(f)\cdot\phi(a),
 \qquad
 \min_{a\in[0,1]}C_f(a)
     =b(f)+\min_{k=0,\ldots,K}h(f)\cdot v^k.                \tag{C1}
\]
The oracle equality follows also directly because \(C_f\) is piecewise affine between successive demand knots.

It is exact for minimax optimization to use a table of vectors \(z\in\mathcal O_K\). To see both directions, first map a deterministic scalar action \(a\) to \(\phi(a)\); this preserves every finite-game cost by (C1). Conversely, a vector \(z\in\mathcal O_K\) is the tail-probability vector of a randomized knot action, with probabilities
\[
 \alpha_0=1-z_1,\quad
 \alpha_j=z_j-z_{j+1}\ (1\le j\lt K),\quad
 \alpha_K=z_K.
\]
Its expected cost is \(b(f)+h(f)\cdot z\). Its deterministic mean
\[
 a(z)=\sum_{j=1}^K\ell_jz_j=\sum_{k=0}^K\alpha_kc_k
\]
has no greater cost under any future law, by convexity of pinball loss in the action. The oracle is unchanged. Thus minimizing the linear vector-table game and minimizing over all deterministic scalar finite tables give the same value. Randomization over arbitrary actions cannot help either: replace the action by its conditional mean at each observed data state and apply the same convexity argument.

For a vector table \(z(\cdot)\), a future profile \(f\), and an admissible distribution of observed sales, its linear regret is consequently
\[
 R(z;f)=h(f)\cdot\mathbb E z
           -\min_{k=0,\ldots,K}h(f)\cdot v^k
       =\max_{k=0,\ldots,K}h(f)\cdot(\mathbb E z-v^k).       \tag{C2}
\]
This conversion is a representation of the full finite decision problem, not an assumption that the original policy is an empirical quantile or belongs to a prescribed algorithm family.

#### 3. Exact projection of nature onto the observed alphabets

A source with censor index \(m\) has an observed probability vector
\(\eta=(\eta_0,\ldots,\eta_m)\). Its observed cumulative probabilities are
\[
 g_j=\sum_{a=0}^j\eta_a,\qquad j=0,\ldots,m-1.
\]
At fixed future profile \(f\), its exact uncertainty polytope is
\[
 \mathcal P_{m,e}(f)=
 \left\{\eta\in\Delta_{m+1}:
       |g_j-f_j|\le e\quad(0\le j\lt m)\right\}.              \tag{C3}
\]

Necessity follows because these observed cumulative probabilities equal the uncensored source cumulative probabilities below the censor. For sufficiency, given an observed vector in (C3), extend its cumulatives to a full knot law by setting
\[
 g_j=\max\{g_{m-1},f_j\},\qquad m\le j\lt K,
\]
when \(1\le m\lt K\). The extension is nondecreasing, belongs to \([0,1]\), and remains within \(e\) of \(f_j\): indeed,
\(g_{m-1}\le f_{m-1}+e\le f_j+e\), while the extension is at least \(f_j\). Set the final cumulative probability to one. This gives a full source law with exactly the requested observed probabilities and satisfying every KS constraint. For \(m=0\), the observed alphabet is a singleton and the future law itself is a valid source extension. For \(m=K\), there is nothing to extend. Different source extensions may be chosen independently, preserving the model's independence assumption.

Thus the finite game can optimize directly over the observed probability vectors in (C3), instead of carrying hidden source masses above each censor.

#### 4. Source types, policy histograms, and adversary vertices

Let \(g\) be the number of distinct pairs \((m_i,e_i)\). Index these types by \(r=1,\ldots,g\), with censor index \(m_r\), radius \(e_r\), and multiplicity \(n_r\). Put
\[
 n=\sum_r n_r,
 \qquad
 M_r={n_r+m_r\choose m_r},
 \qquad
 M=\prod_{r=1}^g M_r,
 \qquad
 S=\sum_{r=1}^g n_rm_r\le nK.                             \tag{C4}
\]

Average a vector table over all permutations of observations within each type. This preserves \(\mathcal O_K\). Since nature's ambiguity class is invariant under the same permutations, the maximal regret of the averaged table cannot increase. Accordingly, an optimal table can be indexed by a histogram of its \(m_r+1\) observable outcomes for each type. There are \(M\) combined histogram states. Write its vector entries as \(z_H\in\mathcal O_K\).

At fixed \(f\) and fixed table, the expected regret is affine in each source's observed probability vector separately. Compactness therefore permits a maximizing choice with each source vector at a vertex of (C3). Sources of the same type are not assumed to have identical laws. One source may use one vertex while another uses a different vertex.

For a type with censor \(m\), polytope (C3) has a normalization equality and \(3m+1\) inequalities: \(m+1\) nonnegativity inequalities and \(2m\) cumulative bounds. Every vertex admits \(m\) linearly independent active inequalities together with normalization. Therefore it has at most
\[
 J_m={3m+1\choose m}                                      \tag{C5}
\]
vertices. This is a convenient upper bound, not an assertion that all these active systems produce different feasible vertices. It also covers \(m=0\), where \(J_0=1\). All actual vertices can be obtained by enumerating the active systems, solving them exactly, retaining the feasible solutions, and removing duplicates. Degeneracy does not invalidate this enumeration.

After policy symmetrization, only the number of sources assigned to each vertex matters. At each \(f\), the number of resulting adversarial vertex-count orbits is at most
\[
 T=\prod_{r=1}^g{n_r+J_{m_r}-1\choose J_{m_r}-1}.           \tag{C6}
\]
For an orbit \(\beta\), its observed-histogram probabilities \(P_{\beta,f}(H)\) can be computed exactly. If a type's actual vertices are \(\eta^{(1)},\ldots,\eta^{(q)}\) and the assignment counts are \(\beta_1,\ldots,\beta_q\), its histogram probabilities are the coefficients of
\[
 \prod_{v=1}^q
     \left(\sum_{a=0}^{m}\eta_a^{(v)}x_a\right)^{\beta_v}.
\]
Multiply the resulting distributions over the independent types. Standard coefficient recursion takes polynomial time in \(n\) for fixed \(K,g\), since the numbers of indeterminates, vertices per type, and histogram states have the displayed bounds.

#### 5. The certified rational linear program

For an integer \(L\ge1\), define the monotone future-profile grid
\[
 \mathcal D_{K,L}=
 \{f\in\mathcal D_K:Lf_j\in\{0,1,\ldots,L\}\ \forall j\}.
\]
It has exactly \({L+K\choose K}\) points. At each grid point enumerate the actual vertices and adversarial count orbits described above. Solve the following rational linear program:
\[
 \begin{array}{ll}
 \text{minimize}& t\\
 \text{subject to}&z_H\in\mathcal O_K\quad\text{for every histogram }H,\\[2mm]
 &t\ge h(f)\cdot\left(\sum_H P_{\beta,f}(H)z_H-v^k\right)\\
 &\hspace{15mm}\text{for every } f\in\mathcal D_{K,L},\
       \text{ every actual orbit }\beta,\ k=0,\ldots,K.
 \end{array}                                               \tag{C7}
\]
There are \(KM+1\) variables and at most
\[
 (K+1)T{L+K\choose K}+(K+1)M
\]
inequalities. The final term gives the order-polytope constraints, including its endpoint bounds. Denote the optimal value and a table by \(V_L,z^L\).

##### Theorem: uniform additive certificate

For every \(L\ge1\),
\[
 V_L\le V
 \le \sup_{f,\,\eta_i\in\mathcal P_{m_i,e_i}(f)}R(z^L;f)
 \le V_L+\frac{1+S}{L}.                                  \tag{C8}
\]
Consequently, for rational censor levels, radii and \(\tau\), an accuracy request \(\varepsilon>0\) can use
\[
 L=\max\{1,\lceil(1+S)/\varepsilon\rceil\}.
\]
For each fixed \(K,g\), the program and its coefficient construction have running time polynomial in \(n\), the rational input length, and \(1/\varepsilon\). The resulting continuous inventory policy is deterministic and has worst regret at most the certified upper bound, whether or not stockout indicators are supplied.

###### Proof of the uniform modulus

Let \(f,f'\in\mathcal D_K\) with \(\|f-f'\|_\infty\le\delta\), and take any source vector \(\eta\in\mathcal P_{m,e}(f)\), with cumulatives \(g_j\). Clip each cumulative to its new interval:
\[
 g'_j=\min\{\min(1,f'_j+e),
                 \max\{\max(0,f'_j-e),g_j\}\}.
\]
The old cumulatives and both new interval endpoints are nondecreasing in \(j\). Coordinatewise minima and maxima preserve that order, so \(g'_j\) are valid cumulatives. Their corresponding observed distribution \(\eta'\) lies in \(\mathcal P_{m,e}(f')\). Each coordinate moves by at most \(\delta\), since each interval endpoint moved by at most \(\delta\).

Set \(d_j=g'_j-g_j\), with boundary conventions \(d_{-1}=d_m=0\). Then
\[
 d_{\rm TV}(\eta,\eta')
 =\frac12\sum_{j=0}^m|d_j-d_{j-1}|
 \le\sum_{j=0}^{m-1}|d_j|
 \le m\delta.                                             \tag{C9}
\]
Apply this construction independently to every historical observation. Their product observed laws differ in total variation by at most \(S\delta\). Passing to histograms cannot increase this bound. Because each coordinate of the vector table belongs to \([0,1]\), its expected action vector changes by at most \(S\delta\) in each coordinate.

For a fixed expected vector \(a\in\mathcal O_K\), (C2) is
\(\max_k h(f)\cdot(a-v^k)\). Since \(\sum_j\ell_j=1\),
\[
 \|h(f)-h(f')\|_1\le\delta,
 \qquad \|h(f)\|_1\le\max\{\tau,1-\tau\}\le1.
\]
All coordinates of \(a-v^k\) lie in \([-1,1]\). Therefore changing \(f\) while holding the expected vector fixed changes the regret by at most \(\delta\); changing the expected vector under fixed \(f\) adds at most \(S\delta\). The total difference is at most \((1+S)\delta\).

The construction sends every feasible collection of source vectors at \(f\) to a feasible collection at \(f'\). Interchanging the two profiles gives the converse construction. Hence the same modulus holds for the supremum over nature's feasible source distributions, even when polytope vertices appear, disappear or change their active constraints.

###### From the modulus to (C8)

Restricting future profiles to \(\mathcal D_{K,L}\) gives \(V_L\le V\). At each such profile, (C7) optimizes over all feasible source distributions by the vertex argument, so the worst grid regret of \(z^L\) is at most \(V_L\).

Round any continuous profile downward coordinatewise to multiples of \(1/L\). The rounded vector remains nondecreasing and belongs to \(\mathcal D_{K,L}\), and its sup-norm distance is at most \(1/L\). The uniform modulus proves the upper bound in (C8). The middle inequality follows from the full finite-game minimax definition and the exact vector-action representation.

The coefficient arithmetic is rational. Active systems have dimension at most \(K\); for fixed \(K\), exact solutions have polynomial bit lengths in the input and \(\log L\). Products of at most \(n\) probability factors and the finite coefficient recursions retain polynomial bit length. Rational linear programming has polynomial bit complexity in the explicitly displayed system. For fixed \(K,g\), its variable count, constraint count, and coefficient construction are polynomial in the quantities stated in the theorem. No claim of an exact polynomial algorithm for unrestricted \(K,g\) is made.

##### Recovering an implementable inventory policy

From the feasible table, set
\[
 a_L(H)=\sum_{j=1}^K\ell_jz^L_{H,j}\in[0,1].
\]
This deterministic scalar table has no larger finite-game regret than the linear table. For \(u\in(0,1)\), quantize a sales value between successive knots downward or upward according to its normalized position:
\[
 Q_u(y)=
 \begin{cases}
 c_j,&y=c_j,\\
 c_{j-1},&c_{j-1}\lt y\lt c_j\text{ and }\phi_j(y)\le u,\\
 c_j,&c_{j-1}\lt y\lt c_j\text{ and }\phi_j(y)>u.
 \end{cases}
\]
Collect within-type histograms \(H(Q_u(Z))\), and output
\[
 A_L(Z)=\int_0^1a_L(H(Q_u(Z)))\,du.                        \tag{C10}
\]
Only the observed sales are used. Each non-knot sales value creates one breakpoint in \(u\), so (C10) is a finite weighted sum with at most \(n+1\) terms, and is measurable. The companion transfer theorem bounds its worst continuous regret by the finite table regret, proving the operational assertion of (C8).

An explicitly feasible primal table and a feasible grid dual with objective gap \(\eta\) give a certified interval of width at most
\(\eta+(1+S)/L\). This statement accounts for numerical solution error without treating a floating-point optimum as an exact certificate. The approximation is additive.

##### A size illustration, not a performance benchmark

With \(K=2\), 45 observations censored at the interior knot and 5 fully observed observations give
\[
 M=(45+1){5+2\choose2}=966,
\]
and the vector formulation has \(2M+1=1933\) variables. In the iid case the source polytope at every fixed future profile is a singleton, so there is only one source-distribution orbit rather than the loose bound (C6). This illustrates the histogram compression. The certified grid can still have many points at small requested error; no empirical runtime or high-accuracy practical performance is asserted.

#### 6. Critical checks of the transfer assumptions

The algorithm depends on the full-policy transfer rather than a restricted-class upper bound. The following checks establish the particular points used above.

First, scalar pinball loss has the exact interval decomposition
\[
 L_\tau(a,y)=\sum_j\ell_jL_\tau(\phi_j(a),\phi_j(y)).
\]
All coordinate differences have the same sign, so the positive parts add exactly. For a general \(z\in\mathcal O_K\), positive-part subadditivity instead gives
\[
 L_\tau\!\left(\sum_j\ell_jz_j,y\right)
 \le\sum_j\ell_jL_\tau(z_j,\phi_j(y)).
\]
It follows that the oracle over \(\mathcal O_K\) for the vector cost equals the scalar oracle: the displayed inequality gives one direction, and the feasible curve \(\phi(a)\) gives the other. Coordinatewise rearrangement and the order-polytope comparator identity can therefore be applied without silently replacing the true scalar oracle.

Second, \(Q_u\) is nondecreasing and fixes each censor knot, so
\[
 Q_u(\min(X,c_m))=\min(Q_u(X),c_m).
\]
The finite sales code is computable from observations alone. Moreover,
\(\mathbf1\{\phi_j(Y)>u\}=\phi_j(Q_u(Y))\). Monotone pushforward preserves the KS upper bounds; prefix preimages are lower intervals, and endpoint-supported finite laws realize every feasible profile. These facts verify the upper transfer using actual observable information.

Third, the extra indicators require a limiting lower bound, not the assertion that literal knot-supported data erase them. For \(0\lt \epsilon\lt \min_j\ell_j\), embed each nonterminal knot \(c_j\), \(j\lt K\), at \(c_j+\epsilon\), and leave \(c_K=1\). At a censor \(c_m\lt 1\), indices \(j\lt m\) remain distinct uncensored observations with indicator one, while every \(j\ge m\) gives the common observation \((c_m,0)\). At censor 1, all embedded knot indices are observed distinctly with indicator one. These channels are bijective relabelings of the bare finite sales channels, including censor 0.

The common strictly increasing embedding preserves all ordered cumulative probability differences, and thus every source-target KS constraint and the iid specialization, exactly. The inventory loss changes by at most \(\epsilon\) uniformly in the action, and its oracle changes by at most \(\epsilon\), so regret changes by at most \(2\epsilon\).

For any measurable randomized rich-observation policy, restrict it to these finitely many embedded observations and take conditional means over its auxiliary randomization. This defines a finite table, possibly depending on \(\epsilon\); convexity only decreases its cost. Its finite-game worst regret is at least \(V\), and the uniform perturbation bound applies to every such table. Therefore every rich policy has worst regret at least \(V-2\epsilon\). Sending \(\epsilon\downarrow0\) proves the desired lower bound. No continuity of the original policy, and no convergence of the \(\epsilon\)-dependent tables, is assumed.

The zero minimax value of the indicators is confined to this unrestricted distributional ambiguity class. It does not state that indicators are uninformative at individual laws or under additional distributional restrictions. For a fixed sales-based table, its lifted policy agrees with the table at literal knot data, so tablewise equality of worst risks is available directly; the limiting embedding is needed for the lower bound against arbitrary policies that use indicators.

#### 7. Exact one-observation example

Let \(n=1\), \(c_1=1/2\), \(c_2=1\), \(e_1=0\), and \(\tau=1/2\). There are two observed sales indices, 0 and \(1/2\), and three future demand knots. The exact minimax value is
\[
 V=\frac18.
\]
An optimal finite table is
\[
 a(0)=\frac14,\qquad a(1/2)=\frac34,
\]
whose continuous lift is the particularly simple deterministic policy
\[
 A(Z)=\frac14+Z,\qquad Z=\min(X,1/2).                     \tag{C11}
\]

For the lower bound in the finite sales game, deterministic future laws at \(1/2\) and 1 yield the same observation. For every possibly randomized action, the average regret under these two laws is at least \(1/8\), by the triangle inequality. In the rich-observation model, use deterministic laws at \(1/2+\epsilon\) and 1 instead. They both produce \((Z,\delta)=(1/2,0)\), giving the lower bound \(1/8-\epsilon/4\), and hence \(1/8\) in the limit.

For the upper bound, let the future masses at \(0,1/2,1\) be \((q_0,q_1,q_2)\). The expected cost of the stated table is
\[
 E=\frac18+\frac14q_0(q_1+2q_2).
\]
The oracle costs at the three inventory knots are
\[
 C(0)=\frac{q_1+2q_2}{4},\qquad
 C(1/2)=\frac{q_0+q_2}{4},\qquad
 C(1)=\frac{2q_0+q_1}{4}.
\]
Each numerator on the right is at least \(q_0(q_1+2q_2)\). For the first this follows from \(q_0\le1\); for the third from \(q_1+2q_2\le2\). For the middle,
\[
 q_0+q_2-q_0(q_1+2q_2)
 =q_0^2+q_2(1-q_0)\ge0.
\]
Therefore \(E-\min C\le1/8\) for every probability vector, proving optimality without a numerical solver. The continuous policy guarantee follows from the exact transfer. This example illustrates both full-policy attainability and the distinction between an achieved worst risk and a lower-bound family that approaches a censor from the right.


## Part II. Global structure with three heterogeneous observations

### 1. Scope and notation

This part concerns the uncensored scalar problem with three independent sources and symmetric normalized loss. The reduction to arbitrary Boolean tables is Appendix A, Theorem 2.1. The local notation below distinguishes the best-source risk from the median risk before proving that their policy segment contains a global optimum.

### 2. Exact global three-source theorem

Assume

\[
0\le r_1\le r_2\le r_3\le\tfrac12.
\]

Define the two binary tables

\[
d_D(x)=x_1,\qquad d_M(x)=\mathbf 1\{x_1+x_2+x_3\ge2\}.
\]

For $t\in[0,1/2]$, put

\[
u_i(t)=\tfrac12-t+r_i,
\]

\[
D(t)=t u_1(t),
\qquad
M(t)=t\{u_1u_2+u_1u_3+u_2u_3-2u_1u_2u_3\}.
\tag{1}
\]

These are the exact worst-case risks, at target mean $1/2+t$, of the best-source rule and the majority rule. Indeed both tables are coordinatewise increasing and reflection symmetric; independent coupling puts the adverse high-target source means at $1/2+t-r_i\in[0,1]$. Reflection supplies the low-target case.

**Theorem 1 (global three-source solution).** The unrestricted minimax value is

\[
V_3(r_1,r_2,r_3)
=\max_{0\le t\le1/2}\min\{D(t),M(t)\}.
\tag{2}
\]

There is $\lambda\in[0,1]$ such that $d_\lambda=(1-\lambda)d_D+\lambda d_M$ is minimax. Its deterministic lift is

\[
A_\lambda(x_1,x_2,x_3)
=(1-\lambda)x_1+\lambda\operatorname{median}(x_1,x_2,x_3).
\tag{3}
\]

In particular, (3) is minimax over every measurable randomized inventory policy, for arbitrary demand and historical distributions on $[0,1]$ satisfying their separate Kolmogorov bounds.

There is also an exact single-pair representation. Let

\[
a_i(t)=(t-r_i)_+,
\quad P_t^+=\bigotimes_{i=1}^3\operatorname{Bern}(1/2+a_i(t)),
\quad P_t^-=\bigotimes_{i=1}^3\operatorname{Bern}(1/2-a_i(t)),
\]

and let

\[
b(t)=\tfrac12\sum_{x\in\{0,1\}^3}\min\{P_t^+(x),P_t^-(x)\}.
\]

Then

\[
V_3=\max_{0\le t\le1/2}t b(t).
\tag{4}
\]

#### Lemma 1: log-concavity of the entire policy segment

For every $\lambda\in[0,1]$, the function

\[
G_\lambda(t)=(1-\lambda)D(t)+\lambda M(t)
\]

is strictly log-concave on $(0,1/2)$. It has a unique maximizer on $[0,1/2]$.

**Proof.** We prove a slightly stronger pointwise algebraic inequality. Take $0\le a\le b\le c\le1$, and differentiate in the direction that increases all three arguments at unit speed. Set

\[
S=a+b+c,\quad P=ab+ac+bc,\quad Q=abc,
\quad f=a,\quad h=P-2Q.
\]

Thus $f$ is the dictator error probability and $h$ the majority error probability. Directional derivatives satisfy

\[
f'=1,\quad f''=0,\qquad h'=2(S-P),\quad h''=6-4S.
\]

Write $E(g)=(g')^2-gg''$. Clearly $E(f)=1$. If $S\ge3/2$, then $h''\le0$, so $E(h)\ge0$. If $S\le3/2$, using $Q\ge0$ and $P\le S^2/3$ gives

\[
E(h)
=4(S-P)^2-(P-2Q)(6-4S)
\ge4S^2-(4S+6)P+4P^2.
\]

The last expression decreases in $P\in[0,S^2/3]$, because its derivative is at most

\[
\tfrac83S^2-4S-6\le-6\qquad(0\le S\le3/2).
\]

Consequently

\[
E(h)\ge S^2\left(2-\tfrac43S+\tfrac49S^2\right)\ge0.
\tag{5}
\]

The cross term is also nonnegative:

\[
C=2f'h'-fh''-hf''
=4a^2-2a+4b+4c-4bc\ge6a\ge0.
\tag{6}
\]

For the inequality, the expression is nondecreasing separately in $b,c\in[a,1]$, and its value at $b=c=a$ is $6a$.

For $r=(1-\lambda)f+\lambda h$, expansion now gives

\[
E(r)=(1-\lambda)^2E(f)+\lambda^2E(h)+\lambda(1-\lambda)C\ge0.
\tag{7}
\]

Substitute $a=u_1(t),b=u_2(t),c=u_3(t)$. All three decrease at unit speed as $t$ increases; reversing the direction does not change (E(r)). On $(0,1/2)$, $r(t)>0$, so (7) proves $(\log r)''\le0$. Finally

\[
(\log G_\lambda)''=-1/t^2+(\log r)''\lt 0.
\]

Continuity at the endpoints gives quasiconcavity on the closed interval. Strict log-concavity and positivity in its interior exclude two different maximizing points. The left endpoint is not a maximizer because its risk is zero. This proves the lemma. \(\square\)

#### Proof of Theorem 1

The lemma and affine dependence on $\lambda$ allow the quasiconcave–quasiconvex minimax theorem of Sion [S1] on the two compact intervals. Thus

\[
\min_{\lambda\in[0,1]}\max_{t\in[0,1/2]}G_\lambda(t)
=\max_t\min_{\lambda\in[0,1]}G_\lambda(t)
=\max_t\min\{D(t),M(t)\}.
\tag{8}
\]

The full-policy minimax value is at most (8). We next show the matching lower bound from feasible pairs.

When $t\ge r_3$, the clipped source means coincide with the actual lower corners. The likelihood weights

\[
w_i(t)=\log\frac{1/2+(t-r_i)}{1/2-(t-r_i)}
\]

are ordered $w_1\ge w_2\ge w_3\ge0$. For three binary observations, the likelihood test is $d_D$ when $w_1\ge w_2+w_3$, and $d_M$ when $w_1\le w_2+w_3$. Equalities merely create likelihood ties. Hence

\[
t b(t)=\min\{D(t),M(t)\}\qquad(t\ge r_3).
\tag{9}
\]

At the possible degenerate endpoint with an infinite weight, (9) follows by continuity.

For $r_1\le t\le r_3$, at most two clipped source means exceed $1/2$. The stronger of those two signals is a Bayes rule, so $t b(t)=D(t)$. At the actual corner $u_1\le u_2\le u_3$ and $u_3\ge1/2$. Moreover

\[
\begin{aligned}
h-u_1
&=u_2u_3-u_1(1-u_2-u_3+2u_2u_3)\\
&\ge u_2u_3-u_2(1-u_2-u_3+2u_2u_3)\\
&=u_2(1-u_2)(2u_3-1)\ge0.
\end{aligned}
\]

The coefficient multiplying $u_1$ is $(1-u_2)(1-u_3)+u_2u_3\ge0$, which justifies the first inequality. Therefore $M(t)\ge D(t)$, proving (9) on this interval as well.

Finally, on $0\le t\le r_1$, all clipped observations are uninformative and $t b(t)=t/2$. Although the two-rule envelope need not equal this quantity pointwise there, it cannot affect its maximum: $D(t)=t(1/2+r_1-t)$ increases on this interval and

\[
\min\{D(t),M(t)\}\le D(t)\le D(r_1)=r_1/2=r_1 b(r_1).
\tag{10}
\]

Equations (9)–(10) prove that (8) equals $\max_t t b(t)$. Each two-state experiment defining (b(t)) is feasible at target means $1/2\pm t$. Its Bayes regret lower-bounds the maximum risk of every table. The preserved full-policy reduction now gives equality over the full distributional and policy classes. The threshold-integral lifts of $d_D,d_M$ are $x_1$ and the median, respectively, which proves (3). \(\square\)

### 3. Explicit construction and degree-three exact computation

Write $H(t)=\min\{D(t),M(t)\}$. The proof shows that its unique maximizer $t_*$ is at least $r_1$. One can find a minimax mixture without a generic LP or SDP.

If $0\lt t_*\lt 1/2$ and only one branch attains $H(t_*)$, use that branch. Its derivative must vanish. If the branches tie, choose $\lambda\in[0,1]$ such that

\[
(1-\lambda)D'(t_*)+\lambda M'(t_*)=0.
\tag{11}
\]

The signs of the one-sided envelope slopes guarantee such a choice. If the derivatives differ, it is

\[
\lambda=\frac{D'(t_*)}{D'(t_*)-M'(t_*)}.
\tag{12}
\]

If both derivatives vanish, either endpoint policy works. Strict log-concavity of $G_\lambda$ makes the stationary point its global maximum. At $t_*=1/2$, choose an active branch with nonnegative left derivative; its log-concavity again makes the endpoint globally worst. This also covers $r_1=r_2=r_3=1/2$.

An explicit polynomial form is

\[
M(t)=t\left[\tfrac12-\tfrac12\left(3t-\sum_i r_i\right)+2\prod_{i=1}^3(t-r_i)\right].
\tag{13}
\]

All candidates for $t_*$ are the endpoints, the stationary point of $D$, the real roots of $M'$, and the nonzero roots of $D-M$, restricted to $[0,1/2]$. The latter two equations have degree at most three. For rational radii, standard real-root isolation and algebraic sign determination [S4], here applied to a constant number of bounded-degree polynomials, take polynomial bit time. The chosen $t_*,V_3,\lambda$ belong to an algebraic extension of degree at most three, since both the value and the mixing weight are rational functions of the selected root. This is an application of classical real-algebraic algorithms, not a new general root-isolation method.

#### Exact example with a nontrivial mixture

For

\[
(r_1,r_2,r_3)=\left(0,\frac{65}{657},\frac19\right),
\qquad t_*=\frac29,
\]

the branches agree at $D(t_*)=M(t_*)=5/81$. Their derivatives are

\[
D'(t_*)=\frac1{18},\qquad M'(t_*)=-\frac{2801}{106434}.
\]

Thus the majority weight is $\lambda=5913/8714$, and

\[
G_\lambda(t)=\frac{t(23652t^3-4968t^2-23081t+9956)}{17428}.
\]

The complete exact certificate is

\[
\frac5{81}-G_\lambda(t)
=\frac{(9t-2)^2(21785-5544t-23652t^2)}{1411668}\ge0
\qquad(0\le t\le1/2).
\tag{14}
\]

The last factor decreases on this interval and remains at least $13100>0$. The feasible pair at $t_*=2/9$ gives the matching lower bound. This improves the best-source value $1/16$ by exactly $1/1296$.

#### Complete interpolation for the original manuscript's open example

Appendix A, Section 7.5, considers radii

\[
e_\eta=(2/5,2/5+\eta,2/5+\eta).
\]

It gives a strict lower bound above $1/5$ for every positive perturbation, and the exact best-source value for $\eta\ge1/20$. Appendix B determines the exact no-value cutoff by its global activation criterion; Appendix C supplies an exact formula locally near that cutoff. The new result here is the entire intermediate value curve, including the behavior at the homogeneous saturation endpoint.

**Corollary 1 (complete perturbation curve).** Define

\[
\eta_c=\frac32\sqrt{11}-\frac{99}{20}
\approx0.0249371855.
\]

For $0\le\eta\le\eta_c$, let $x=x(\eta)$ be the unique root in $[0,1/20]$ of

\[
Q(x,\eta):=x-2\eta-4x(x-\eta)^2=0.
\tag{C1}
\]

Then

\[
V_3(e_\eta)=\frac15+\frac{x(\eta)}{10}-x(\eta)^2,
\qquad t_*=\frac25+x(\eta).
\tag{C2}
\]

For $\eta\ge\eta_c$, the exact value is $81/400$. A minimax median weight in the first regime is

\[
\lambda(\eta)
=\frac{2(1/10-2x)}{(2/5+x)\{1-4(x-\eta)(3x-\eta)\}}.
\tag{C3}
\]

In particular, $\lambda(0)=1/2$ and $\lambda(\eta_c)=0$. The value's expansion at the homogeneous endpoint is

\[
V_3(e_\eta)
=\frac15+\frac\eta5-4\eta^2+\frac45\eta^3+O(\eta^4).
\tag{C4}
\]

**Proof.** The likelihood equality for the dictator and majority is

\[
w(x)=2w(x-\eta),
\qquad w(z)=\log\frac{1/2+z}{1/2-z},
\]

which is equivalent to (C1) when $x\ge\eta$. Since $\eta_c\lt 1/40$, the interval $[2\eta,1/20]$ is nonempty. On it, $Q_x=1-4(x-\eta)(3x-\eta)\ge97/100$, while $Q(2\eta,\eta)=-8\eta^3\le0$ and $Q(1/20,\eta)\ge0$. The last endpoint inequality follows from its strict decrease in $\eta$ and equality at the stated $\eta_c$. There is exactly one root on that interval; on $[0,2\eta)$ the expression $x-2\eta-4x(x-\eta)^2$ is strictly negative. This proves the root assertion.

At $t=2/5+x$, one has $D=M$ and

\[
D'=1/10-2x\ge0,
\qquad D'-M'=\frac t2 Q_x\ge\frac{97}{500}>\frac1{10}.
\]

Thus $M'\lt 0$, and (C3) lies in $[0,1]$ and sets the derivative of the mixed risk to zero. Lemma 1 makes this the global maximum of that mixture. The clipped pair is a matching lower bound. Evaluating $D$ gives (C2).

At $\eta_c$, one has $x=1/20$ and $t=9/20$, the best-source rule's maximizer. Increasing $\eta$ decreases the two inferior likelihood weights there, so the best-source rule remains Bayes for that fixed feasible pair and remains minimax. This recovers the cutoff in Appendix B; the additional conclusion is the full intervening curve. Values of $\eta$ for which an inferior radius exceeds one half are also covered by the removal argument in Section 5.

Finally, the implicit equation at $(x,\eta)=(0,0)$ has $Q_x=1$. Substitution gives $x=2\eta+8\eta^3+O(\eta^4)$, which yields (C4). $\square$

### 4. Exact activation after a heterogeneous three-source optimum

The following extension adapts the perturbation mechanism already present in Appendix B. Its new input is Theorem 1's globally solved heterogeneous baseline, rather than a homogeneous best group.

Let $t_*$ be the unique worst target offset of a minimax mixture from Theorem 1, and set

\[
w_i=\log\frac{1/2+(t_*-r_i)_+}{1/2-(t_*-r_i)_+},\qquad i=1,2,3.
\]

For additional sources of radii $e_j\ge0$, define

\[
B=\sum_j\log\frac{1/2+(t_*-e_j)_+}{1/2-(t_*-e_j)_+},
\qquad m=|w_1-w_2-w_3|.
\tag{15}
\]

All baseline denominators are positive. If $r_1=0$, the endpoint $t_*=1/2$ cannot maximize $H$, since $H(1/2)=0$ and its interior is positive. If $r_1>0$, the three baseline logits are finite even at $t_*=1/2$. If a newly added radius is zero at $t_*=1/2$, interpret its weight as $+\infty$; it immediately yields strict improvement.

**Theorem 2 (global continuation criterion).** The unrestricted minimax value after adding all the extra sources equals $V_3$ if and only if

\[
B\le m.
\tag{16}
\]

In every other case a mixture of the old minimax table and a new monotone likelihood table gives strict improvement. In a genuine dictator–median mixed regime, $w_1=w_2+w_3$, so any extra source with $e_j\lt t_*$ is useful, while an arbitrary collection with all $e_j\ge t_*$ has exactly zero value.

**Proof.** The old three-source minimax table is a Bayes rule for its least-favorable pair at $t_*$. Since $w_1\ge w_2\ge w_3\ge0$, the smallest absolute old log-likelihood score over the eight patterns is exactly $m$. This includes $m=0$ and the all-logits-zero case.

If $B\le m$, adding the new scores cannot reverse a strict old likelihood sign. When $m=0$, condition (16) forces $B=0$, so all old ties remain ties. Thus the old table, ignoring the new observations, is still Bayes for the expanded feasible pair. Its Bayes regret is $V_3$. This gives a lower bound of $V_3$, matched by ignoring the new observations.

If $B>m$, take an old pattern attaining the smallest absolute score and choose all new signs against it. A nonzero old score is then strictly reversed. At an old tie, one of the two all-equal new sign patterns strictly improves upon the old action, whether that old action was deterministic or fractional. Hence the Bayes regret for the expanded pair is strictly below $V_3$. A zero-radius added signal at $t_*=1/2$ instead identifies the pair perfectly, with the same strict conclusion.

Let $d_0$ be the old minimax table, and let $d_1$ be the reflection-symmetric monotone likelihood table for the expanded pair. Sources with zero likelihood weight are ignored. Consequently its risk at the actual adverse corner at $t_*$ equals its risk at the clipped pair, and is strictly below $V_3$. Both exact corner-risk functions $G_0,G_1$ are continuous. Lemma 1 makes $t_*$ the unique maximizer of $G_0$, including a possible boundary maximum. On a neighborhood of $t_*$, continuity preserves the strict improvement $G_1\lt G_0$; off that neighborhood, compactness gives a positive gap between $G_0$ and $V_3$. A sufficiently small positive mixture weight therefore makes $(1-\eta)G_0+\eta G_1\lt V_3$ everywhere. Monotonicity and reflection symmetry convert this uniform corner bound to the full risk bound, and the established lift gives a full-policy improvement. \(\square\)

### 5. Radii at or above one half

Any source of radius $e\ge1/2$ can be removed without changing the symmetric full-policy minimax value. In the Bernoulli lower-bound game, the adversary can set that source's mean to $1/2$ for every target $p\in[0,1]$. The resulting target-independent noise can be averaged out of any randomized table. Ignoring the source gives the reverse inequality. The established full-policy equivalence then transfers equality to general bounded demands.

Thus the theorem extends to arbitrary nonnegative radii by first removing such sources. If no useful source remains, the constant action $1/2$ has minimax value $1/4$. If one or two useful sources remain, the best source alone is minimax, with value

\[
\frac{(1/2+r_{\min})^2}{4}.
\]

For two sources, this follows immediately because the best-source likelihood weight is at least the other weight for every clipped symmetric pair, and its exact corner-risk maximum occurs at $t=(1/2+r_{\min})/2\ge r_{\min}$. A policy using an observation with original radius strictly above $1/2$ must not be justified merely by capping its radius; the removal argument supplies the valid policy.

## Part III. A strict obstruction to a single clipped symmetric pair

### 1. Result and scope

This note establishes a counterexample to a natural global extension of the
single-pair solutions available in special heterogeneous regimes. The result
uses the original unrestricted policy class, independent observations, fixed
nature before sampling, and the original Kolmogorov-radius uncertainty model.
It does not change the adversary into a history-dependent adversary.

The counterexample is a finite exact-arithmetic result. Its proof combines
elementary decision-theoretic inequalities with two polynomial derivative
certificates and one finite Bayes-risk sum. The accompanying verifier uses only
Python integers and `fractions.Fraction`. Decimal values below are explanations
of exact rational comparisons, not acceptance tolerances.

**Theorem 1 (strict failure of a single clipped symmetric pair).** Consider the
symmetric newsvendor loss

\[
\ell(a,y)=\tfrac12|a-y|,\qquad a,y\in[0,1],
\]

with 244 independent historical observations. Three observations have
Kolmogorov radius

\[
r_1=\frac{1829}{10000},
\]

and the other 241 observations have radius

\[
r_2=\frac{2329}{10000}.
\]

Let \(V\) denote minimax regret over all Borel randomized policies with actions
in \([0,1]\). For \(0\le t\le1/2\), define the canonical clipped symmetric pair
by future means \(1/2\pm t\) and historical product distributions

\[
P_t^\pm=\bigotimes_{i=1}^{244}
\operatorname{Bernoulli}\!\left(\frac12\pm(t-e_i)_+\right),
\]

where \(e_i\) is the corresponding radius. Its equal-prior Bayes regret is

\[
B(t)=\frac t2\sum_{x\in\{0,1\}^{244}}
\min\{P_t^+(x),P_t^-(x)\}.
\]

Then

\[
\sup_{0\le t\le1/2}B(t)\le\frac{9913}{100000}=0.099130,
\]

whereas

\[
V>\frac{19827}{200000}=0.099135.
\]

Consequently,

\[
V-\sup_t B(t)>\frac1{200000}.
\]

Thus a single clipped symmetric pair cannot be a least-favorable prior for
this instance. In particular, maximizing its Bayes regret and then selecting a
likelihood-ratio rule at that maximum cannot certify the global minimax value
through a matching single-pair saddle.

The theorem does **not** assert that every least-favorable prior needs four
states, or that mixtures of canonical clipped pairs characterize the value.
The lower-bound prior below contains a legal symmetric pair whose observations
point in the opposite direction from future demand. The theorem rules out the
specific global single-clipped-pair formula.

### 2. Binary regret and count reduction

If future demand is Bernoulli with mean \(p=1/2+t\), its expected excess loss at
an action \(a\in[0,1]\) is \(t(1-a)\). At the reflected mean \(1/2-t\), the
excess loss is \(ta\). A randomized policy can therefore be replaced, on binary
observations, by its conditional expected action
\(d(x)\in[0,1]\), without changing any of these risks.

For any symmetric prior consisting of positive states and their coordinatewise
reflections, write \(A(x)\) for the prior-weighted sum of positive-state
probabilities multiplied by their corresponding gaps \(t\), with the total
weight of each positive/negative pair counted before division by two. The
prior risk of a table \(d\) is

\[
\frac12\sum_x\bigl[A(x)(1-d(x))+A(1-x)d(x)\bigr].
\]

Minimizing separately in every table entry gives the exact Bayes risk

\[
\frac12\sum_x\min\{A(x),A(1-x)\}. \tag{1}
\]

All states used here are exchangeable within each of the two radius groups.
The distributions, and hence the optimal binary decision in (1), depend only
on

\[
a=\sum_{i=1}^3x_i\in\{0,1,2,3\},\qquad
b=\sum_{i=4}^{244}x_i\in\{0,\ldots,241\}.
\]

There are \(4\cdot242=968\) count outcomes. Replacing a labeled policy by its
average over within-group permutations preserves every risk under this prior.
The binomial multiplicities in the following count probabilities therefore
give exactly the full-cube Bayes risk; this is not an approximation or a
restriction to a smaller policy class.

For any \(t\) used below, put

\[
q_1(t)=\frac12+t-r_1,\qquad q_2(t)=\frac12+t-r_2,
\]

and define

\[
Q_t(a,b)=\binom3a\binom{241}b
q_1(t)^a[1-q_1(t)]^{3-a}
q_2(t)^b[1-q_2(t)]^{241-b}. \tag{2}
\]

All probabilities appearing in the construction lie strictly between zero and
one.

### 3. A four-state prior giving the lower bound

Take the rational parameters

\[
\alpha=\frac{291}{100000},\qquad
t_L=\frac{36431}{200000},\qquad
t_H=\frac{11722573}{50000000}. \tag{3}
\]

Nature selects one of the following four fixed states before any observation
is generated:

| State | Prior probability | Future Bernoulli mean | Mean of each best observation | Mean of each other observation |
|---|---:|---:|---:|---:|
| Low positive | \(\alpha/2\) | \(1/2+t_L\) | \(1/2+t_L-r_1\) | \(1/2+t_L-r_2\) |
| Low negative | \(\alpha/2\) | \(1/2-t_L\) | \(1/2-t_L+r_1\) | \(1/2-t_L+r_2\) |
| High positive | \((1-\alpha)/2\) | \(1/2+t_H\) | \(1/2+t_H-r_1\) | \(1/2+t_H-r_2\) |
| High negative | \((1-\alpha)/2\) | \(1/2-t_H\) | \(1/2-t_H+r_1\) | \(1/2-t_H+r_2\) |

Conditional on the selected state, the 244 historical observations are
independent. Bernoulli laws supported on \(\{0,1\}\) have Kolmogorov distance
equal to the absolute difference of their success probabilities. Thus every
historical/future distance in this table equals its permitted radius exactly.
The four states belong to the original model.

The low positive state deserves particular attention:

\[
\begin{aligned}
1/2+t_L&=0.682155,\\
1/2+t_L-r_1&=0.499255,\\
1/2+t_L-r_2&=0.449255.
\end{aligned}
\]

Historical observations can therefore favor the wrong decision despite future
demand favoring action one. Kolmogorov-radius constraints permit this state.
Replacing all overlapping historical means by \(1/2\) removes precisely this
part of the adversary's power when a single pair is considered in isolation.

Define

\[
A_{a,b}=\alpha t_LQ_{t_L}(a,b)
 +(1-\alpha)t_HQ_{t_H}(a,b).
\]

Equation (1) gives the exact Bayes regret

\[
L=\frac12\sum_{a=0}^{3}\sum_{b=0}^{241}
\min\{A_{a,b},A_{3-a,241-b}\}. \tag{4}
\]

Every quantity in (4) is rational. The exact comparison performed by the
verifier is

\[
L>\frac{19827}{200000}.
\]

For readability, \(L\) is approximately \(0.09913537201208053\). The results
JSON records its full rational numerator and denominator.

For every unrestricted policy, its supremum risk is at least its average risk
under this prior. Taking the infimum over policies and using (1) therefore
gives \(V\ge L\). This argument only uses binary endpoint distributions as
valid instances of the original model; it does not assume a complete-class
theorem for the policy class.

### 4. An upper bound for every clipped symmetric pair

The upper bound concerns \(B(t)\), the Bayes risk of a specified pair. For each
\(t\), that Bayes risk is bounded above by the risk of **any** test for that
pair. The tests used to obtain bounds on different intervals need not agree.
This pointwise construction does not assert that they form one minimax policy.

#### 4.1. Gaps at or below the weaker radius

For \(0\le t\le r_1\), all clipped historical means equal \(1/2\), hence

\[
B(t)=t/2\le r_1/2\lt 0.099130.
\]

For \(r_1\le t\le r_2\), use majority of the three best observations and
ignore the rest. Its pair risk is

\[
g_3(t)=t\left[\frac12-\frac32(t-r_1)+2(t-r_1)^3\right].
\]

Write \(\delta=r_2-r_1=1/20\). On this interval,

\[
g_3'(t)\ge\frac12-\frac32\delta-\frac32r_2
=\frac{1513}{20000}>0.
\]

Consequently,

\[
B(t)\le g_3(t)\le g_3(r_2)
=\frac{3961629}{40000000}=0.099040725\lt 0.099130. \tag{5}
\]

#### 4.2. Two explicit tests above the weaker radius

For \(t\ge r_2\), the clipped pair has positive-state count probabilities
exactly \(Q_t\) from (2). Define the integer score

\[
S(a,b)=39(2a-3)+(2b-241).
\]

Both tests below choose one for positive score and zero for negative score.
At score zero, define

\[
d_L(a,b)=\mathbf1\{a\ge2\},\qquad
d_R(a,b)=\mathbf1\{a\lt 2\}. \tag{6}
\]

Each test obeys
\(d(3-a,241-b)=1-d(a,b)\). Its positive and negative risks are therefore equal,
and its pair risk is

\[
G_j(t)=t\sum_{a=0}^{3}\sum_{b=0}^{241}
Q_t(a,b)[1-d_j(a,b)],\qquad j\in\{L,R\}. \tag{7}
\]

Choose the rational cut

\[
T=\frac{23422056}{10^8}=0.23422056.
\]

The exact polynomial certificates in Section 5 establish

\[
G_L'(t)>0\quad(r_2\le t\le T),\qquad
G_R'(t)\lt 0\quad(T\le t\le1/2). \tag{8}
\]

They also establish the exact rational inequalities

\[
G_L(T)\lt \frac{9913}{100000},\qquad
G_R(T)\lt \frac{9913}{100000}. \tag{9}
\]

The display values are respectively
\(0.099129820460123849\) and \(0.099129820439141758\).

Equations (8)–(9) imply

\[
\begin{array}{ll}
B(t)\le G_L(t)\le G_L(T)\lt 0.099130,&r_2\le t\le T,\\
B(t)\le G_R(t)\le G_R(T)\lt 0.099130,&T\le t\le1/2.
\end{array}
\]

Together with (5) and the interval below \(r_1\), this proves the asserted
upper bound for every \(t\in[0,1/2]\). Combining it with (4) proves Theorem 1.

### 5. The polynomial certificate and why it is exact

Set

\[
p=\frac12+t-r_2,\qquad c=\frac12-r_2.
\]

Then \(q_2=p\), \(q_1=p+\delta\), and \(t=p-c\). Each \(G_j\) is a polynomial
of degree at most 245 in \(p\). Use the degree-\(n\) Bernstein basis

\[
\mathcal B_{k,n}(p)=\binom nk p^k(1-p)^{n-k}.
\]

These basis polynomials are nonnegative on \([0,1]\) and sum to one. A
polynomial whose Bernstein coefficients on an interval are all nonnegative
is nonnegative throughout that interval. If all coefficients are strictly
positive, the polynomial is strictly positive there. The negative version is
identical after multiplying by minus one.

The verifier constructs the coefficients of (7) directly, as follows.

1. The degree-one Bernstein coefficient vectors of \(q_1=p+\delta\) and
   \(1-q_1\) are \((\delta,1+\delta)\) and \((1-\delta,-\delta)\).
2. For a fixed best-group count \(a\), the conditional error probability of
   the weaker group has degree-241 coefficients
   \((1-d_j(a,0),\ldots,1-d_j(a,241))\).
3. Products of two Bernstein expansions are computed using the exact identity

   \[
   \mathcal B_{i,n}\mathcal B_{j,m}
   =\frac{\binom ni\binom mj}{\binom{n+m}{i+j}}
     \mathcal B_{i+j,n+m}.
   \]

4. Multiplying the summed error probability by \(p-c\), whose degree-one
   coefficients are \((-c,1-c)\), gives \(G_j\).
5. If \(g_0,\ldots,g_{245}\) are its degree-245 coefficients, its derivative
   coefficients are \(245(g_{k+1}-g_k)\), \(0\le k\le244\).
6. Exact rational de Casteljau subdivision restricts the derivative to the
   desired interval. The implementation clears common positive denominators
   and uses integer arithmetic throughout the subdivision; cancellation of
   positive common divisors cannot change signs.

The resulting finite certificate is:

| Derivative | Interval in \(p\) | Number of coefficients | Exact sign of every coefficient |
|---|---|---:|---|
| \(G_L'\) | \([1/2,6266507/12500000]\) | 245 | Strictly positive |
| \(G_R'\) | \([6266507/12500000,7671/10000]\) | 245 | Strictly negative |

There is no adaptive subdivision or numerical root calculation in the final
certificate. Each interval is certified by one coefficient vector. Since
\(dp/dt=1\), these signs establish (8).

For reproducibility, the normalized integer vectors have SHA-256 digests

```text
left derivative:
9e62cb96e7d502f39abc25f586880f4dbdb3422fe1acb6d5146e95c229152249
right derivative:
8bda886a98afb725872f7b8f41363890f0440cf0f495d91791c05ed77991169a
```

The verifier also evaluates both cut risks and the Bayes sum (4) as exact
fractions, and compares them directly against the rational bounds in the
theorem. The full fractions, coefficient digests, code hash, parameter values,
and this proof's hash are recorded in
`results/symmetric-pair-obstruction.json`.

Run from the research package directory:

```bash
python code/verify_symmetric_pair_obstruction.py \
  --output results/symmetric-pair-obstruction.json
```

The verifier's source SHA-256 is

```text
119d1f1c1f21a839b734157692aa87041a22b12efd8a39b8aae1543cefff1160
```

## Part IV. Coupled decisions and constraint geometry

### 1. The new extension and its exact boundary

The scalar threshold argument extends to vector decisions under order constraints. The canonical, unreflected comparator identity holds precisely for closed convex sets that are closed under coordinatewise thresholding. This geometry explains a failure of the unreflected construction under a capacity simplex. Section 5 expands the exact statistical transfer by coordinate reflections, including two-item capacity and bipartite capacity networks; Section 6 distinguishes failure of one lift from failure of the underlying minimax equality.

Let \(D\ge1\) and let \(K\) be a nonempty closed convex subset of \([0,1]^D\). For \(a\in[0,1]^D\) and \(0\lt s\lt 1\), write
\[
 T_s(a)=(\mathbf1\{a_j>s\})_{j=1}^D.
\]
A nonempty family \(\mathcal L\subset\{0,1\}^D\) is a Boolean sublattice if it is closed under coordinatewise minimum and maximum. Neither the all-zero vector nor the all-one vector needs to belong to it; coordinates fixed at endpoints are allowed.

For positive weights \(w_j\) and \(0\lt \tau_j\lt 1\), use the separable pinball loss
\[
 \ell(a,y)=\sum_{j=1}^D w_j\{\tau_j(a_j-y_j)_+
                   +(1-\tau_j)(y_j-a_j)_+\}.
\]
Only the future marginal distributions enter its expectation. Put
\[
 C_F(a)=\mathbb E\ell(a,Y),\qquad
 h_{F,j}(s)=w_j(\tau_j-\Pr(Y_j>s)).
\]
Each \(h_{F,j}\) is nondecreasing, bounded and measurable, and
\[
 C_F(a)=C_F(0)+\int_0^1 h_F(s)\cdot T_s(a)\,ds.                 \tag{1}
\]
The notation \(C_F(0)\) denotes the cost of the zero vector, whether or not zero belongs to \(K\).

#### Theorem A: exact characterization of the comparator identity

The following statements are equivalent.

1. \(T_s(a)\in K\) for every \(a\in K\) and \(0\lt s\lt 1\).
2. \(K=\operatorname{conv}(\mathcal L)\) for a nonempty Boolean sublattice \(\mathcal L\subset\{0,1\}^D\).
3. For every tuple of future marginal laws on \([0,1]\) and every positive \(w_j\), \(0\lt \tau_j\lt 1\),
   \[
   \min_{a\in K}C_F(a)
   =C_F(0)+\int_0^1\min_{v\in K}h_F(s)\cdot v\,ds.             \tag{2}
   \]
4. Identity (2) holds just for deterministic future vectors \(Y=y\in K\), with \(w_j=1\) and \(\tau_j=1/2\).

Here the Boolean family in statement 2 is necessarily \(\mathcal L=K\cap\{0,1\}^D\). This theorem characterizes the unreflected comparator identity and its direct transfer method. It does not assert that every different possible minimax reduction fails outside this class; Theorem F gives an explicit larger class after reflections.

##### Proof of 1 implies 2

Set \(\mathcal L=K\cap\{0,1\}^D\). It is nonempty because thresholding any member of \(K\) produces a member. For \(u,v\in\mathcal L\), their midpoint belongs to \(K\). Thresholding that midpoint at \(s\in(0,1/2)\) gives \(u\vee v\), and thresholding at \(s\in[1/2,1)\) gives \(u\wedge v\). Thus \(\mathcal L\) is a sublattice.

For any \(a\in K\), the identity \(a=\int_0^1T_s(a)ds\) is a finite convex combination of the threshold vectors obtained between successive distinct coordinates of \(a\), including the endpoint intervals. Hence \(a\in\operatorname{conv}(\mathcal L)\). The reverse inclusion follows from convexity of \(K\).

##### Proof of 2 implies 1

Write \(a=\sum_{r=1}^m\lambda_r v^r\), where \(\lambda_r\ge0\), \(\sum_r\lambda_r=1\) and \(v^r\in\mathcal L\). For \(0\lt s\lt 1\),
\[
 T_s(a)=
 \bigvee_{\substack{\varnothing\ne J\subseteq\{1,\ldots,m\}\\
                    \sum_{r\in J}\lambda_r>s}}
       \ \bigwedge_{r\in J}v^r.                              \tag{3}
\]
Indeed, at coordinate \(j\), the right side is one if and only if the total weight of the members with \(v^r_j=1\) exceeds \(s\). The outer family is nonempty since the full index set has weight one. Closure under the indicated finite nonempty joins and meets proves \(T_s(a)\in\mathcal L\).

##### A rearrangement inequality

If \(u:[0,1]\to[0,1]\) is measurable, \(a=\int_0^1u(s)ds\) and \(h\) is nondecreasing, then
\[
 \int_0^1h(s)\mathbf1\{s\lt a\}ds\le\int_0^1h(s)u(s)ds.         \tag{4}
\]
Subtract \(h(a)\) and use equality of the two integrals of the coefficients of that constant. For \(s\lt a\), both \(h(s)-h(a)\) and \(u(s)-1\) are nonpositive. For \(s>a\), both \(h(s)-h(a)\) and \(u(s)\) are nonnegative. Endpoint choices of \(h\) have no effect on the integral.

##### Proof of 1 and 2 imply 3

For any \(a\in K\), property 1 and (1) give
\[
 C_F(a)\ge C_F(0)+\int_0^1\min_{v\in K}h_F(s)\cdot v\,ds.
\]
Conversely, choose a measurable minimizer \(v(s)\in\mathcal L\) of \(h_F(s)\cdot v\). This is possible by selecting the first minimizer in a fixed ordering of the finite family \(\mathcal L\). Its average \(\bar v=\int v(s)ds\) belongs to \(K\). Apply (4) to each coordinate:
\[
 C_F(\bar v)-C_F(0)
 \le\int_0^1h_F(s)\cdot v(s)ds
 =\int_0^1\min_{v\in K}h_F(s)\cdot v\,ds.
\]
This proves (2), including atoms, ties, degenerate order constraints and fixed endpoint coordinates. A separate assumption of nested thresholdwise minimizers is unnecessary.

Statement 3 immediately implies statement 4.

##### Proof of 4 implies 1

Suppose \(a\in K\) and \(T_{s_0}(a)\notin K\) for some \(0\lt s_0\lt 1\). On an interval of strictly positive length to the right of \(s_0\), ending at the next strictly larger coordinate of \(a\) or at 1, the threshold vector is constant, say \(v\notin K\). Choose deterministic future demand \(Y=a\), symmetric costs and unit weights. Its true optimum over \(K\) is zero. Away from the finitely many coordinates of \(a\),
\[
 h_j(s)=\begin{cases}-1/2,&a_j>s,\\1/2,&a_j\lt s.\end{cases}
\]
Consequently, for every \(u\in K\),
\[
 h(s)\cdot(u-T_s(a))=\frac12\|u-T_s(a)\|_1.
\]
Subtracting the integral formula for the zero cost of action \(a\), the right side of (2) equals
\[
 \frac12\int_0^1\operatorname{dist}_1(T_s(a),K)\,ds.
\]
It is strictly positive on the interval just identified, since \(K\) is compact and \(v\notin K\). This contradicts statement 4. The equivalence is proved.

#### Examples

Every order polytope
\[
 K_P=\{a\in[0,1]^D:a_i\le a_j\text{ whenever }i\preceq_P j\}
\]
satisfies Theorem A. The binary feasible vectors are the indicators of upper sets of \(P\). Equality constraints between coordinates, and coordinates fixed at zero or one, are also permitted. The order-polytope vertex description is classical; see Stanley (1986), Section 1 and Corollary 1.3. The claim of this note is the statistical minimax transfer, not invention of the underlying order-polytope geometry.

The simplex \(K=\{a\in[0,1]^2:a_1+a_2\le1\}\) does not satisfy Theorem A. At \(a=(1/2,1/2)\), its low thresholds are \((1,1)\), outside \(K\). With deterministic demand at that vector, symmetric unit costs give true optimum zero, while the right side of (2) equals \(1/4\).

### 2. All measurable vector policies reduce to a finite binary experiment

The exact reduction needs a property of the statistical ambiguity class as well as Theorem A. The next formulation separates those two requirements and does not assume independent data.

Let \(X=(X_1,\ldots,X_n)\in[0,1]^n\) be the observed historical vector, with an arbitrary joint law. Let \(Y\in[0,1]^D\) be future demand, independent of \(X\) and of the policy's auxiliary randomization. Dependence among the coordinates of \(Y\) is arbitrary and immaterial for the separable loss. A randomized policy is a measurable function \(a(X,\omega)\in K\), where \(\omega\) is independent of both data and future demand. Its regret is precisely
\[
 \mathbb E_{X,\omega}C_F(a(X,\omega))-\min_{v\in K}C_F(v).
\]
Thus an actual future draw correlated with the training data is not included in the theorem.

Let \(\mathcal U\) be a nonempty compact set of pairs
\[
 (p,\mu)\in[0,1]^D\times\Delta(\{0,1\}^n).
\]
Assume the continuous ambiguity class has the following two properties:

- For every admissible law tuple and almost every \(s\in(0,1)\), the pair
  \[
  \big((\Pr(Y_j>s))_j,\ \mathcal L((\mathbf1\{X_i>s\})_i)\big)
  \]
  belongs to \(\mathcal U\).
- Every \((p,\mu)\in\mathcal U\) is realized by admissible endpoint-supported laws, with \(X\in\{0,1\}^n\) of law \(\mu\) and each \(Y_j\in\{0,1\}\) of mean \(p_j\).

These are explicit model hypotheses, not conclusions for arbitrary ambiguity classes. Independent scalar historical samples with coordinate-specific Kolmogorov constraints satisfy them. So do several dependent-data models when the corresponding binary state set includes their actual dependence restrictions.

For a table \(d:\{0,1\}^n\to K\), let
\[
 h(p)=(w_j(\tau_j-p_j))_{j=1}^D
\]
and define its binary regret
\[
 R_B(d;p,\mu)
 =h(p)\cdot\sum_x\mu(x)d(x)-\min_{v\in K}h(p)\cdot v.         \tag{5}
\]

#### Theorem B: exact unrestricted minimax transfer

If \(K\) satisfies Theorem A, then the minimax expected regret over all measurable randomized \(K\)-valued continuous-data policies equals
\[
 V_B=\min_{d\in K^{\{0,1\}^n}}\ \max_{(p,\mu)\in\mathcal U}
 R_B(d;p,\mu).                                              \tag{6}
\]
The minimum is attained. More strongly, every table \(d\) has a deterministic lift
\[
 a_d(x)=\int_0^1d(T_s(x))\,ds                                \tag{7}
\]
whose worst-case continuous regret equals its worst-case binary regret. At a realized sample, (7) is a finite sum over at most \(n+1\) intervals.

##### Proof

Convexity of \(K\) makes (7) feasible. Apply (4) coordinatewise for each realized sample, and then Theorem A to the fixed future comparator:
\[
 \begin{split}
 \mathbb E C_F(a_d(X))-\min_{a\in K}C_F(a)
 &\le \int_0^1\left[
 h_F(s)\cdot\mathbb E d(T_s(X))
 -\min_{v\in K}h_F(s)\cdot v\right]ds\\
 &\le\max_{(p,\mu)\in\mathcal U}R_B(d;p,\mu).
 \end{split}
\]
All exchanges of expectations and integrals are justified by boundedness. The second model hypothesis gives the reverse inequality: for endpoint data, \(T_s(X)=X\) almost everywhere, so \(a_d(X)=d(X)\), and the future cost is affine in the action. Its regret is exactly (5).

Conversely, restrict any randomized continuous-data policy to binary inputs. Conditional expectation over its independent randomization gives a table in \(K\), because \(K\) is closed and convex. Endpoint expected costs are affine in the action; the binary regret of this table is therefore a lower bound on the policy's full worst-case regret. Compactness of the finite product \(K^{2^n}\), compactness of \(\mathcal U\), and continuity of (5) give existence of a minimizing table. This proves all claims.

#### Why this is a coupled extension

For \(D=2\) and \(K=\{a_1\le a_2\}\), the binary feasible decisions are \((0,0),(0,1),(1,1)\); \((1,0)\) is excluded. With symmetric unit costs and \(p_1>1/2>p_2\), the target-specific coordinate optima disagree with the order constraint. The coupled binary comparator chooses \((1,1)\) or \((0,0)\) according to the sign of \(1-p_1-p_2\). Its decision boundary is determined jointly by both target means. Thus Theorem B does not follow by solving two unconstrained scalar problems and summing their values.

#### Exact randomized acquisition extension

Let \(\mathcal S\) be any prescribed finite family of permissible pre-data subsets of the historical sources. Nature knows the private distribution over \(\mathcal S\) but does not observe its realized draw. In (6), replace \(d\) by variables \(\pi_S\ge0\), \(\sum_S\pi_S=1\) and vector variables \(z_{S,x}\in\pi_S K\). Replace the expectation in (5) by
\[
 \sum_{S\in\mathcal S}\sum_{x\in\{0,1\}^S}\mu_S(x)z_{S,x}.    \tag{8}
\]
The same proof establishes exact equivalence to continuous-data randomized acquisition: apply (7) after the chosen subset, and average its inequality before taking nature's common supremum. The benchmark in (5) is the same for every subset. At \(\pi_S=0\), \(z_{S,x}=0\); at positive probability the conditional table is \(z_{S,x}/\pi_S\in K\).

This statement extends the existing scalar acquisition theorem to genuinely coupled vector actions. It does not establish a polynomial algorithm for arbitrary source families, and it does not permit data-dependent acquisition.

### 3. A certified polynomial approximation for fixed target and quality dimensions

Now specialize the observation model. Observation \(i\) is an independent scalar draw from \(F_i\). Its target coordinate is \(\kappa(i)\in\{1,\ldots,D\}\), and
\[
 \|F_i-F_{\kappa(i)}\|_\infty\le e_i,\qquad e_i\in[0,1].
\]
The future marginal laws are arbitrary on \([0,1]\). Let \(g\) be the number of distinct pairs \((\kappa(i),e_i)\), and let \(n_r\) be their multiplicities. Put
\[
 M=\prod_{r=1}^g(n_r+1),\qquad W=\sum_{j=1}^D w_j.
\]
Let \(\mathcal L\) be given explicitly, or let \(K\) be given as an order polytope; at fixed \(D\) either description is of bounded combinatorial size.

#### Theorem C: fixed-\(D,g\) additive approximation

For rational \(e_i,w_j,\tau_j\) and \(\varepsilon>0\), there is a rational linear program returning a feasible inventory policy and lower and upper bounds on the unrestricted minimax regret with width at most \(\varepsilon\). One may take
\[
 L=\max\{1,\lceil W(n+1)/\varepsilon\rceil\}.
\]
The program has at most \(1+|\mathcal L|M\) variables in a barycentric representation and \(O(|\mathcal L|M(L+1)^D+|\mathcal L|M)\) constraints. For each fixed \(D,g\) and normalized \(W\le1\), its running time is polynomial in \(n\), the rational input bit length and \(1/\varepsilon\). Without a bound on \(W\), the guarantee is polynomial in the corresponding normalized inverse accuracy \(W/\varepsilon\).

##### Proof

Averaging a table over permutations of observations within each pair class preserves its feasibility and cannot increase its maximal regret. The table can therefore be indexed by the group count vector \(k\), with \(M\) entries in \(K\).

At a fixed future mean vector \(p\in[0,1]^D\), the payoff is affine in every individual historical Bernoulli mean. Its maximum over the product of admissible intervals occurs at a product corner. For a group \(r\) of target \(\kappa_r\) and radius \(e_r\), its lower and upper endpoints are
\[
 l_r(p)=(p_{\kappa_r}-e_r)_+,\qquad
 u_r(p)=\min(1,p_{\kappa_r}+e_r).
\]
Only the number \(b_r\in\{0,\ldots,n_r\}\) of upper endpoints matters after table symmetrization. The group count has law
\(\mathrm{Bin}(b_r,u_r)*\mathrm{Bin}(n_r-b_r,l_r)\).
Let \(P_{b,p}(k)\) be the product of these group count masses. There are \(M\) corner orbits.

For each \(k\), write \(d(k)=\sum_{v\in\mathcal L}\alpha_{k,v}v\) with \(\alpha_{k,v}\ge0\), \(\sum_v\alpha_{k,v}=1\). On the Cartesian future-mean grid
\(\{0,1/L,\ldots,1\}^D\), impose for every \(b\) and \(v\in\mathcal L\)
\[
 t\ge h(p)\cdot\left(\sum_kP_{b,p}(k)d(k)-v\right).           \tag{9}
\]
Minimize \(t\). Denote the optimum and its table by \(V_L,d_L\). Its restriction of nature gives \(V_L\le V_B\).

For fixed \(b\), two future means \(p,p'\) within \(\delta\) in sup norm yield source means within \(\delta\) each. Coupling with independent uniforms gives total variation at most \(n\delta\) for their binary or count laws. Hence each coordinate of their table expectations differs by at most \(n\delta\).

At fixed table expectation \(a\in K\), expression (5) equals
\(\max_{v\in K}h(p)\cdot(a-v)\). It changes by at most \(W\delta\) when \(p\) changes by \(\delta\) in sup norm, since all coordinates of \(a-v\) lie in \([-1,1]\). At fixed \(p\), moving the table expectation changes the payoff by at most \(Wn\delta\), since \(\|h(p)\|_1\le W\). Consequently its total modulus is at most \(W(n+1)\delta\), uniformly over all tables and corners. Rounding \(p\) to a grid point proves
\[
 V_L\le V_B\le \sup_{b,p}R_B(d_L;p,b)
       \le V_L+\frac{W(n+1)}L.                              \tag{10}
\]
The deterministic lift (7) supplies the continuous inventory policy attaining the upper bound.

All coefficients in (9) are rational. Binomial convolutions produce them with bit lengths polynomial in \(n\), the input bit length and \(\log L\). Rational linear programming has polynomial bit complexity in this explicit system. At fixed \(D,g\), \(M\le(n+1)^g\), \(|\mathcal L|\le2^D\), and the displayed size is polynomial. This proves the theorem.

An explicitly feasible table and a feasible grid dual solution with a residual primal-dual gap \(\eta\) yield a certificate of width \(\eta+W(n+1)/L\). The conclusion is additive, not multiplicative. No exact polynomial-bit semidefinite computation is asserted.

#### Theorem D: independent vector rows with unrestricted coordinate dependence

The statistical extension is not limited to independently sampled scalar coordinates. Suppose the historical sample consists of \(N\) independent random rows
\[
 X_i=(X_{i1},\ldots,X_{iD})\in[0,1]^D,
\]
whose coordinate dependence is completely unspecified. Row \(i\) has marginal constraints
\[
 \|F_{ij}-F_j\|_\infty\le e_{ij},\qquad j=1,\ldots,D.
\]
The future vector is independent of all historical rows, has arbitrary coordinate dependence and arbitrary marginal laws \(F_j\). Rows need not be identically distributed even when their radius vectors agree. Suppose there are \(g\) distinct radius vectors \(e_r=(e_{r1},\ldots,e_{rD})\), with row multiplicities \(N_r\).

Write \(Q=2^D\), and define the row probability polytope
\[
 \mathcal P_r(p)=\left\{\nu\in\Delta(\{0,1\}^D):
       \left|\sum_b\nu(b)b_j-p_j\right|\le e_{rj}
       \quad(j=1,\ldots,D)\right\}.                         \tag{12}
\]
Then the unrestricted continuous-policy minimax value equals the binary game (6), with \(n=ND\) and
\[
 \mathcal U=\{(p,\nu_1\otimes\cdots\otimes\nu_N):
        p\in[0,1]^D,\ \nu_i\in\mathcal P_{r(i)}(p)\}.       \tag{13}
\]
The action constraint is still any \(K\) of Theorem A. Every table has the exact deterministic lift (7), now thresholding all \(ND\) observed coordinates at the same scalar threshold.

Moreover, for fixed \(D,g\) there is a rational additive approximation scheme with polynomial running time in \(N\), rational input length and normalized inverse accuracy \(W/\varepsilon\). One may use grid denominator
\[
 L=\max\{1,\lceil W(ND+1)/\varepsilon\rceil\}.
\]
Define
\[
 H=\prod_{r=1}^g {N_r+Q-1\choose Q-1},\qquad
 J_D={Q+2D\choose Q-1},\qquad
 T=\prod_{r=1}^g {N_r+J_D-1\choose J_D-1}.
\]
One construction uses at most \(1+|\mathcal L|H\) variables and
\(O(|\mathcal L|T(L+1)^D+|\mathcal L|H)\) constraints. These deliberately loose bounds make the fixed-dimension scope explicit.

##### Exactness and simultaneous endpoint attainability

Thresholding an admissible row at \(s\) gives a joint binary law \(\nu_i(s)\) whose \(j\)-th marginal mean differs from \(p_j(s)=\Pr(Y_j>s)\) by at most \(e_{ij}\). Row independence is preserved by thresholding, so (13) contains every threshold tuple. Conversely, for every \(p\) and every set of row laws in (13), take the historical rows themselves to be independent binary vectors with those exact joint laws. Take future demand independent of all rows, with Bernoulli marginal means \(p_j\), for example independent future coordinates. For two endpoint laws their Kolmogorov distance is exactly the difference between their means, so all marginal constraints hold simultaneously. The parameter set is compact, and its image (13) is compact. Both hypotheses of Theorem B are therefore satisfied, including the lower-bound attainability requirement.

##### Policy and adversary symmetrization

Average the policy table over permutations of rows within each radius class. The ambiguity class is invariant under these permutations. Feasibility follows from convexity of \(K\), and maximal risk cannot increase. Such a table is indexed by one histogram of the \(Q\) row outcomes per class, with \(H\) total entries.

At fixed \(p\), the payoff is affine in each row law separately. Therefore a maximizing collection can be chosen with every row law at a vertex of its polytope (12). This does not impose identical row laws within a class. Each polytope is given by a normalization equality and \(Q+2D\) inequalities. Every vertex admits \(Q-1\) linearly independent active inequalities together with normalization; hence it has at most \(J_D\) vertices, even at degenerate \(p\). Exact enumeration of active systems gives all of them. The number of rows assigned to each vertex determines the observation-histogram distribution, after policy symmetrization. Thus there are at most \(T\) adversarial vertex-count orbits at each grid point. Their probability masses are coefficients of products of \(Q\)-variate linear forms, and are computable by rational polynomial multiplication in time polynomial in \(N\) for fixed \(D,g\).

At every grid point, enumerate the actual vertices and their count orbits. For each orbit and every \(v\in\mathcal L\), impose the analogue of (9). Use barycentric weights in \(\mathcal L\) for the \(H\) policy entries. This is the claimed rational finite linear program. It optimizes over all feasible nature row laws at each grid point, not only over independent coordinates or a prescribed copula.

##### Lipschitz control despite changes of polytope vertices

It remains to justify rounding \(p\) without assuming that vertex identities continue smoothly. Let \(\|p-p'\|_\infty\le\delta\), and fix \(\nu\in\mathcal P_r(p)\), with marginal means \(q_j\). Project each \(q_j\) to the interval
\([\max(0,p'_j-e_{rj}),\min(1,p'_j+e_{rj})]\), obtaining \(q'_j\). Then \(|q'_j-q_j|\le\delta\). A joint binary vector of law \(\nu\) can be changed in coordinate \(j\) alone to obtain marginal \(q'_j\): if the mean must increase, independently flip a suitable fraction of its zero bits; if it must decrease, flip a suitable fraction of its one bits. The probability of that coordinate changing is exactly \(|q'_j-q_j|\). This operation leaves the means of every other coordinate unchanged. Applying it successively over all coordinates produces \(\nu'\in\mathcal P_r(p')\) and a coupling with
\[
 d_{\mathrm{TV}}(\nu,\nu')\le\sum_j|q'_j-q_j|\le D\delta.
\]
Use independent copies of this coupling for all historical rows. Their product laws differ in total variation by at most \(ND\delta\). A policy's expected action consequently changes by at most \(ND\delta\) in every coordinate. The same two-term estimate as in Theorem C then bounds its regret change by \(W(ND+1)\delta\). This construction works from every feasible law at \(p\) to some feasible law at \(p'\); the reverse construction also works. It therefore bounds the difference of the optimized adversarial values, including points where the active vertex set changes.

If \(V_L,d_L\) are the finite program's optimum and table, the resulting certificate is
\[
 V_L\le V_B\le\sup_{\mathcal U}R_B(d_L)
       \le V_L+W(ND+1)/L.                                 \tag{14}
\]
Exact active-system solutions and probability coefficients have polynomial bit lengths for fixed \(D\). This completes both the approximation and bit-complexity proofs.

For \(D=1\), (12) is a Bernoulli interval and the exact minimax statement reduces to the original scalar model. The tighter sizes in Theorem C remain preferable in that case. For \(D>1\), allowing arbitrary dependence within a historical row is a genuine enlargement of the ambiguity class; independence is assumed only between rows.

### 4. Exact geometric defect for every convex action set

The following theorem extends the zero-defect characterization to all nonempty closed convex \(K\subset[0,1]^D\), without assuming Theorem A.

For a binary vector \(v\), define its weighted asymmetric distance to \(K\) by
\[
 d_K(v)=\min_{u\in K}\sum_{j=1}^D w_j
       \left[\tau_j u_j\mathbf1\{v_j=0\}
       +(1-\tau_j)(1-u_j)\mathbf1\{v_j=1\}\right].          \tag{15}
\]
This is the minimum expected pinball loss when demand equals \(v\). Put
\[
 \Gamma(K)=\max_{a\in K}\int_0^1d_K(T_s(a))\,ds.            \tag{16}
\]
The maximum exists. Indeed, the integrand can change between two actions \(a,a'\) only for thresholds in the union of the coordinate intervals between their entries, whose total length is at most \(\|a-a'\|_1\). Since \(d_K\) is bounded on the finite binary cube, the integral in (16) is a continuous piecewise affine function of \(a\). Compactness of \(K\) gives attainment.

#### Theorem E: exact worst comparator defect and additive minimax transfer

Define
\[
 \Delta_K(F)=C_F(0)+\int_0^1\min_{v\in K}h_F(s)\cdot v\,ds
                 -\min_{a\in K}C_F(a).
\]
Then
\[
 0\le\Delta_K(F)\le\Gamma(K),\qquad
 \sup_{\text{all future marginal laws }F}\Delta_K(F)=\Gamma(K). \tag{17}
\]
The last supremum is attained by a deterministic future vector in \(K\). Also \(\Gamma(K)=0\) if and only if \(K\) satisfies Theorem A.

For every statistical ambiguity class satisfying the two hypotheses before Theorem B, and with the same finite binary game now defined for this arbitrary convex \(K\),
\[
 V_B\le V_{\mathrm{continuous}}\le V_B+\Gamma(K).            \tag{18}
\]
For each table \(d\), the continuous worst regret of its area lift lies between its binary worst regret and that value plus \(\Gamma(K)\). The exact constant in (17) describes the comparator, and is not asserted to equal the actual minimax gap in (18) for each model.

##### Nonnegativity

Choose a measurable minimizer \(u(s)\in\arg\min_{v\in K}h_F(s)\cdot v\). Such a selection exists because \(K\) is compact metric and the objective is measurable in \(s\) and continuous in \(v\). One can avoid invoking exact measurable selection by taking a fixed countable dense subset of \(K\), selecting its first \(\eta\)-minimizer, and passing to \(\eta\downarrow0\) in the inequality below. Its average \(\bar u\) lies in \(K\). The coordinatewise rearrangement inequality gives
\[
 \min_K C_F\le C_F(\bar u)
 \le C_F(0)+\int_0^1\min_K h_F(s)\cdot v\,ds.
\]
This proves \(\Delta_K(F)\ge0\). Threshold feasibility is not needed for this direction.

##### Upper bound and exact attainment

Let \(a^*\in K\) minimize \(C_F\). For every \(u\in K\) and binary \(v\), the bounds
\(-w_j(1-\tau_j)\le h_{F,j}(s)\le w_j\tau_j\) imply
\[
 h_F(s)\cdot(u-v)
 \le\sum_jw_j\left[\tau_j u_j\mathbf1\{v_j=0\}
          +(1-\tau_j)(1-u_j)\mathbf1\{v_j=1\}\right].
\]
For a zero coordinate, \(u_j-v_j\ge0\) and the upper bound on \(h_j\) applies; for a one coordinate, \(u_j-v_j\le0\) and the lower bound applies. Minimizing both sides over \(u\in K\) and setting \(v=T_s(a^*)\) gives
\[
 \begin{split}
 \Delta_K(F)
 &=\int_0^1\min_{u\in K}h_F(s)\cdot(u-T_s(a^*))\,ds\\
 &\le\int_0^1d_K(T_s(a^*))\,ds\le\Gamma(K).
 \end{split}
\]

Conversely, take any \(a\in K\) and deterministic future demand \(Y=a\). Its optimal cost is zero. For almost every \(s\), \(h_j(s)\) equals exactly \(-w_j(1-\tau_j)\) when \(a_j>s\) and \(w_j\tau_j\) otherwise. Every coordinate inequality in the preceding display is then an equality, so
\[
 \Delta_K(\delta_a)=\int_0^1d_K(T_s(a))\,ds.
\]
Choosing a maximizer in (16) proves the equality and attainment in (17).

Because the weights and both asymmetry coefficients are strictly positive, \(d_K(v)=0\) is equivalent to \(v\in K\). Thus threshold closure implies \(\Gamma(K)=0\). If a threshold of some \(a\in K\) lies outside \(K\), that same binary vector persists on a positive-length threshold interval and has positive distance, proving \(\Gamma(K)>0\). This establishes the claimed exact zero-defect characterization.

##### Transfer proof

For the area lift of any binary table, rearrangement gives its regret at an admissible law tuple at most
\[
 \int_0^1 R_B(d;p(s),\mu(s))\,ds+\Delta_K(F).
\]
The first term is at most the table's worst binary regret, and the second is at most \(\Gamma(K)\). Endpoint attainability gives the converse table bound. Restriction and conditional expectation of an arbitrary randomized continuous policy at binary inputs give the minimax lower bound, just as in Theorem B. Compactness gives an optimal binary table, whose lift proves the upper bound.

The future laws attaining (17) need not belong to a particular restricted statistical ambiguity class. Theorem E therefore supplies a universal geometric penalty, and does not say that every model pays that entire penalty. A decisive illustration is \(K=\{b\}\subset[0,1]\), \(0\lt b\lt 1\): every statistical minimax regret is zero because there is only one feasible action, whereas with unit weight \(\Gamma(K)=b(1-b)>0\). Thus equality of the two minimax values does not imply threshold closure.

#### Closed forms for capacity constraints

Assume unit weights, a common \(0\lt \tau\lt 1\), and a real capacity \(0\le b\le D\).

For \(K_{\le b}=\{a\in[0,1]^D:\sum_j a_j\le b\}\), a binary vector of cardinality \(k\) has
\[
 d_{K_{\le b}}(v)=(1-\tau)(k-b)_+,
 \qquad \Gamma(K_{\le b})=(1-\tau)b(1-b/D).
\]
The distance formula follows by keeping all zero coordinates at zero and, if necessary, removing total mass \(k-b\) from the one coordinates. For any \(0\le k\le D\), convexity gives the chord bound
\((k-b)_+\le(1-b/D)k\). Since \(\int_0^1|T_s(a)|ds=\sum_ja_j\le b\), integration proves the upper bound on \(\Gamma\). The equal allocation \(a_j=b/D\) attains it.

For \(K_{=b}=\{a\in[0,1]^D:\sum_j a_j=b\}\),
\[
 d_{K_{=b}}(v)=(1-\tau)(k-b)_++\tau(b-k)_+,
 \qquad \Gamma(K_{=b})=b(1-b/D).
\]
Every \(a\in K_{=b}\) satisfies \(\int_0^1(|T_s(a)|-b)ds=0\), so the positive and negative parts have equal integrals. Their weighted sum is consequently the integral of the positive part, independent of \(\tau\). The same chord bound and equal-allocation witness prove the formula. These formulas concern the exact comparator defect, not an unconditional identification of the statistical minimax regret.

#### Exact computation of the geometric certificate

Suppose \(K\) is a nonempty rational polytope, specified by rational linear inequalities, and \(w_j,\tau_j\) are rational. Compute \(d_K(v)\) by one linear program for each \(v\in\{0,1\}^D\), requiring \(2^D\) programs. For each permutation \(\sigma\) of the coordinates, intersect \(K\) with the closed order region
\(a_{\sigma(1)}\le\cdots\le a_{\sigma(D)}\). On this region the integral in (16) is the affine function
\[
 a_{\sigma(1)}d_K(\mathbf1)
 +\sum_{k=1}^{D-1}(a_{\sigma(k+1)}-a_{\sigma(k)})
       d_K(\mathbf1_{\{\sigma(k+1),\ldots,\sigma(D)\}})
 +(1-a_{\sigma(D)})d_K(\mathbf0).                          \tag{20}
\]
This follows by splitting the threshold interval at the sorted action coordinates; repeated coordinates contribute intervals of length zero. Maximize (20) on each nonempty intersection and take the largest value. The order regions cover \(K\), so \(2^D+D!\) rational linear programs compute \(\Gamma(K)\) exactly, including a maximizing deterministic-demand witness. Their coefficients and optimal values have polynomial bit length in the rational input size for fixed \(D\), giving polynomial bit complexity in that regime. This computes a geometric comparison certificate, not the full statistical minimax problem for arbitrary \(K\).

### 5. Coordinate reflections enlarge the exact statistical class

For \(\epsilon\in\{0,1\}^D\), define the affine involution
\[
 (R_\epsilon a)_j=\begin{cases}a_j,&\epsilon_j=0,\\1-a_j,&\epsilon_j=1,\end{cases}
 \qquad
 \tau^\epsilon_j=\begin{cases}\tau_j,&\epsilon_j=0,\\1-\tau_j,&\epsilon_j=1.\end{cases}
\]
Write \(\Gamma_{w,\tau^\epsilon}(R_\epsilon K)\) for the defect in (16), computed with the reflected asymmetry parameters. The model in this section is either the tagged independent-scalar KS model of Theorem C or the independent-vector-row KS model of Theorem D. Its future marginal laws are unrestricted separately: no additional identities relating different target distributions are imposed.

For vector rows, let \(Q_\epsilon\) reflect coordinate \(j\) of every historical row exactly when \(\epsilon_j=1\). For tagged scalar data, reflect observation \(i\) exactly when \(\epsilon_{\kappa(i)}=1\). Thus every historical observation is transformed together with its own target coordinate.

#### Theorem F: orientation-optimized bound and exact reflected lifts

For every nonempty closed convex \(K\subset[0,1]^D\) in either stated KS model,
\[
 V_B\le V_{\mathrm{continuous}}
 \le V_B+\min_{\epsilon\in\{0,1\}^D}
                    \Gamma_{w,\tau^\epsilon}(R_\epsilon K). \tag{21}
\]
The original binary game \(V_B\) is unchanged by this reparameterization. If any \(R_\epsilon K\) is threshold-closed, the two minimax values are equal. More strongly, every original binary table \(d\) then has a deterministic policy with the same binary and continuous worst regret, namely
\[
 a_{d,\epsilon}(x)
 =R_\epsilon\left(\int_0^1
       d^\epsilon(T_s(Q_\epsilon x))\,ds\right),
 \qquad
 d^\epsilon(b)=R_\epsilon d(Q_\epsilon b).                  \tag{22}
\]
Here \(Q_\epsilon\) is also its own inverse on the historical binary cube. For orientations with nonzero defect, the same lift has worst continuous regret at most the table's binary worst regret plus that defect. Formula (22) is a finite sum over at most one more than the number of observed scalar coordinates.

##### Loss and Kolmogorov invariance, including atoms

Coordinatewise substitution gives the pointwise identity
\[
 \ell_{w,\tau}(a,y)
 =\ell_{w,\tau^\epsilon}(R_\epsilon a,R_\epsilon y).
\]
For a scalar distribution \(F\) and reflection \(\rho(y)=1-y\), its transformed CDF is
\[
 F^\rho(t)=1-F((1-t)-),
\]
where the left limit is essential in the presence of atoms. Therefore
\(\|F^\rho-G^\rho\|_\infty\le\|F-G\|_\infty\), because a difference of left limits is a limit of differences of CDF values. Applying the same inequality after the involution \(\rho\) proves equality. Every marginal KS constraint is therefore preserved exactly. Coordinate transformations preserve independence between historical rows, or between tagged scalar observations, and preserve independence from future demand. They allow the same arbitrary dependence within rows and within the future vector.

Consequently reflection defines a bijection of the original admissible law tuples with the admissible tuples of the reflected model, and a bijection of all its measurable randomized policies with the original policies. Pointwise loss preservation identifies their expected regrets and minimax values.

##### Binary game and threshold transfer

On endpoint distributions, future mean vectors become \(R_\epsilon p\), and historical laws become the pushforward under the permutation \(Q_\epsilon\) of binary states. Tables are related by \(d\mapsto d^\epsilon\). This is a bijection of all binary feasible states and tables, and it preserves every payoff, as follows either from the pointwise loss identity or from cancellation of the affine constants in the comparator. Thus the reflected binary game has exactly value \(V_B\).

The reflected marginal KS model again satisfies both hypotheses of Theorem B: every common-threshold tuple satisfies its marginal mean constraints, and every such binary tuple is simultaneously attainable by endpoint laws. Apply Theorem E to the reflected model and its feasible set \(R_\epsilon K\), then invert the transformation. This proves (21) for each orientation, and hence its minimum. If that feasible set is threshold-closed, Theorem B gives equality and the exact lift (22). Convexity makes the integral feasible; inverse reflection returns an action in \(K\). At endpoint data the threshold table is constant almost everywhere, so the lift equals the original table, giving equality of its worst regrets rather than only the upper bound.

This argument also extends to another ambiguity class if the reflected class is separately shown to satisfy the two threshold hypotheses. It does not automatically apply to every abstract \(\mathcal U\) used in Theorem B. In particular, distribution identities between different targets can fail the transformed threshold-closure hypothesis even though the endpoint game itself transforms bijectively.

#### Exact transfer for bipartite pairwise capacity networks

Let \(G=(A\cup B,E)\) be a finite bipartite graph, and consider
\[
 K_G=\{a\in[0,1]^D:a_i+a_j\le1
                 \text{ for every edge }\{i,j\}\in E\}.
\]
Reflect precisely the coordinates in \(B\). Each edge constraint becomes
\(x_i\le x_j\) for \(i\in A,j\in B\), so the transformed set is the order polytope of the height-at-most-one partial order specified by the edges. Isolated vertices remain free coordinates. The transformed set is threshold-closed. Theorem F therefore gives the exact unrestricted statistical minimax equality and explicit deterministic lift for every such network under either stated KS observation model. This exactness holds at every finite graph size; the polynomial computation guarantees in Theorems C and D still require fixed \(D,g\).

In particular, for the two-item capacity simplex \(a_1+a_2\le1\), reflection of the second coordinate gives \(a_1\le a'_2\). Hence its full marginal-KS model has \(V_{\mathrm{continuous}}=V_B\), despite the positive unreflected defect \(\Gamma(K)=(1-\tau)/2\) under common unit-weight costs. This is an explicit extension of the exact class and a direct reason not to interpret unreflected comparator defects as necessary statistical gaps.

The geometric reflection is classical: Stanley's Theorem 2.3 maps order and chain polytopes of posets with no three-element chains by coordinate complementation. The contribution asserted for review here is the statistical transfer, its exact dependence and distribution scope, and the orientation-optimized certificate, not discovery of that affine geometric equivalence.

For rational polyhedral \(K\), the optimized geometric certificate in (21) is also computable exactly for fixed \(D\). The endpoint distances need only be computed once, because
\[
 d_{R_\epsilon K}^{\,w,\tau^\epsilon}(v)
       =d_K^{\,w,\tau}(R_\epsilon v).
\]
Reuse these \(2^D\) rational values, then solve at most \(D!\) order-region maximization programs for each of the \(2^D\) orientations. Thus \(2^D+2^D D!\) linear programs suffice, with polynomial bit complexity for fixed \(D\). A zero optimized certificate is sufficient for exact statistical transfer; necessity for equality of actual minimax values is not claimed.

### 6. Failure and repair of the canonical area lift

A failure of Theorem A cannot be silently repaired by applying the old scalar table formula componentwise.

Take \(D=2\), symmetric unit costs, and
\(K=\{a\ge0:a_1+a_2\le1\}\).
Let the two future marginal laws be a common arbitrary law \(F\), and let one historical observation \(X\) have that same law. Consider the feasible binary table
\[
 d(0)=(0,0),\qquad d(1)=(1/2,1/2).
\]
For endpoint Bernoulli \(F\) of mean \(p\), its regret is
\[
 R_B(p)=
 \begin{cases}
 (1/2-p)p,&p\le1/2,\\
 (p-1/2)(1-p),&p\ge1/2.
 \end{cases}
\]
Its exact worst-case binary regret is \(1/16\), attained at \(p=1/4,3/4\).

The componentwise area lift is \(a_d(x)=(x/2,x/2)\). For deterministic \(F=\delta_{1/2}\), its action is \((1/4,1/4)\). Its loss is \(1/4\), while the feasible action \((1/2,1/2)\) has zero loss. Thus the worst-case continuous regret of this lift is at least \(1/4\), four times its binary worst-case regret.

This is a counterexample to unrestricted reuse of the unreflected table-to-inventory construction under a capacity constraint. It is not a statistical minimax gap. Indeed, the policy
\[
 a_1(X)=a_2(X)=\min(X,1/2)
\]
has worst regret exactly \(1/16\) in this linked-law model. To verify this, convexity and symmetry show that balancing any feasible action to \((z,z)\), \(z=(a_1+a_2)/2\le1/2\), cannot increase its expected cost. That expected cost is then \(\mathbb E|z-Y|\) for \(Y\sim F\). If \(Z=\min(Y,1/2)\),
\(|z-Y|=|z-Z|+(Y-1/2)_+\), and the last term does not depend on the action. The clipped-data policy therefore faces the original one-sample iid scalar problem on \([0,1/2]\) with absolute loss. The preserved scalar \(1/16\) guarantee, scaled by range \(1/2\) and loss factor 2, gives regret at most \(1/16\). Directly, its threshold regret \((2p-1)_++(1-2p)p\) is at most \(1/8\) at every threshold in an interval of length \(1/2\). The binary lower bound is also \(1/16\): for balanced conditional table means \(z_0,z_1\in[0,1/2]\), the average of the regrets at endpoint demand means \(1/4,3/4\) is \(1/8+(z_0-z_1)/8\ge1/16\). Thus even a policy that uses the unclipped observation cannot improve the minimax value. This supplies the same lower bound for every randomized policy.

The repair here uses balancing and clipping. Theorem F cannot be invoked automatically for this particular subclass, which imposes \(F_1=F_2\) and uses one shared observation. After reflecting one target, the endpoint mean relation is \(p'_1+p'_2=1\), whereas the common-threshold tails of a general continuous common law need not satisfy that relation. The exact signed result for the unrestricted two-target marginal-KS model is established separately in Section 5. Both facts reinforce the same distinction: one lift can fail while a different construction preserves the binary minimax value.

### 7. What survives under adaptive acquisition

The exact scalar and vector acquisition statements above concern a subset chosen before data are observed. The following resource-augmentation statement is available for a fully adaptive binary algorithm, but it is weaker than an equal-budget equivalence and must be labelled accordingly.

Consider an adaptive binary algorithm whose independent random seed is \(\omega\). It sequentially selects historical indices with specified nonnegative additive acquisition costs, sees their bits, never pays twice for the same index within a run, uses acquisition cost at most \(B\) on every bit path, and finally outputs \(d_\omega(b)\in K\). Thus each fixed seed defines a total table. Suppose its worst binary regret is at most \(r\).

For a continuous sample vector and a fixed seed \(\omega\), the conceptual lift \(\int d_\omega(T_s(X))ds\) is valid by Theorem B, but evaluating it may require source indices on several different threshold paths. The pathwise cost bound \(B\) need not bound that union.

Nevertheless, for every integer \(m\ge1\), run the binary algorithm with the same seed \(\omega\) on \(m\) independent uniform thresholds \(S_1,\ldots,S_m\), caching all continuous observations already acquired, and output
\[
 \widehat a_m=\frac1m\sum_{\ell=1}^m
                 d_\omega(T_{S_\ell}(X)).
\]
Each simulated binary query is answered by acquiring \(X_i\) if necessary and comparing it with \(S_\ell\). The total acquisition cost is at most \(mB\) pathwise, and \(\widehat a_m\in K\). Conditional on \((X,\omega)\), the summands are iid bounded vectors with mean the conceptual area lift. Coordinate variances are at most \(1/4\), so
\[
 \mathbb E\|\widehat a_m-a_{d_\omega}(X)\|_{1,w}
 \le \frac{W}{2\sqrt m}.
\]
The cost is \(w\)-weighted 1-Lipschitz in the action. Theorem B, averaged over the seed before taking the common adversarial supremum, therefore gives
\[
 \sup_F\operatorname{Regret}_F(\widehat a_m)
 \le r+\frac{W}{2\sqrt m}.                                  \tag{23}
\]
This theorem needs no independence between re-used data across simulated thresholds; conditional iid thresholds suffice. It gives a controlled simulation with an explicit acquisition-cost multiplier. It is not an equal-budget optimality theorem, and it supplies no claim that the \(m^{-1/2}\) rate is optimal for structured policies.

#### A simple exact computation obstruction

For a binary address rule \(d(b)=b_2\) when \(b_1=1\), and \(d(b)=b_3\) when \(b_1=0\), two binary queries always suffice. On the open continuous region \(x_2\lt x_1\lt x_3\), its scalar area lift is
\[
 a_d(x)=x_2+x_3-x_1.
\]
This varies with all three coordinates. Any exact deterministic coordinate-query algorithm restricted to at most two queries has a leaf with one unobserved coordinate; varying that coordinate in a sufficiently small neighborhood leaves its transcript unchanged but changes the displayed answer. Hence the old area lift cannot always be evaluated within the binary query budget. This obstruction concerns implementation of the exact lift, not a complete lower bound on all adaptive minimax inventory policies.

### 8. Dependence blocks

For the original scalar problem, suppose the source indices are partitioned into independent blocks. Within a block, dependence is completely unrestricted; only each source's marginal Kolmogorov radius \(e_i\) is specified. Let \(e_B=\min_{i\in B}e_i\).

Then the full minimax regret equals the independent-source scalar minimax value for one source of radius \(e_B\) from each block. The upper bound uses one best-radius observation per block. For the lower bound, embed the entire reduced ambiguity class by setting all observations within each block equal to its representative. Every representative law satisfies every member's radius constraint because \(e_B\le e_i\), and blocks remain independent. Restricting any original policy to such duplicated inputs gives a reduced policy. Its supremum over this embedded family is at least the reduced minimax value. Taking the infimum over original policies proves the lower bound. No single pure least-favourable law tuple is assumed to exist.

Thus completely unspecified within-block dependence annihilates the minimax value of every additional observation in that block, even if their marginal radii are equal and their number grows without bound. This is a dependence-scope result, not a claim that pairwise independence or a covariance bound suffices for the same conclusion.

## Reproducibility and certificate scope

The censored-data verifier checks exact interval identities, the common-quantization observation channel, the right-shift information argument, and the one-observation certificate. The computation note specifies a rational finite LP and its uniform approximation error; solving a floating-point LP alone is not treated as a proof of the continuous-nature bound.

The exact three-observation identity, polynomial shape algebra, and representative unrestricted-table LP comparisons are checked by code/verify_three_source.py. Its LP calculations are diagnostics; the universal result follows from the written log-concavity and minimax proof.

The strict obstruction is checked by code/verify_symmetric_pair_obstruction.py using Python's standard-library integer and rational arithmetic only. The verifier reconstructs the full Bayes sum and the two Bernstein derivative certificates. It does not depend on an optimization solver, floating-point tolerances, or a numerical root.

The comparator geometry and probability-polytope coupling constructions are checked by code/verify_lattice_transfer.py. Finite checks supplement the universal arguments; they do not replace the proofs or establish priority. Results and exact source bindings accompany the code.

The comparison with earlier work is limited to the cited accessible primary sources. This manuscript does not claim exhaustive worldwide priority or external peer-review acceptance.


## Appendix A. Scalar foundations and quality boundaries

The following scalar results retain their original model, quantifiers, and proofs. Their contribution statements describe the scalar foundation, not a new claim for Parts I–IV.

### 1. Model, question, and prior contributions

Fix an integer $n\ge1$, a critical ratio $q\in(0,1)$, and known radii $e=(e_1,\ldots,e_n)\in[0,1]^n$. A law is any Borel probability measure on $[0,1]$, also denoted by its cumulative distribution function. Let

$$
\mathcal F_e=\{(F_0,F_1,\ldots,F_n):\sup_{t\in\mathbb R}|F_i(t)-F_0(t)|\le e_i,\ 1\le i\le n\}.
\tag{1.1}
$$

The historical observations $X_i$ are independent with laws $F_i$. There is no requirement that they be identically distributed and no extra constraint between historical laws. The future law is $F_0$. For $a,y\in[0,1]$, define

$$
\ell_q(a,y)=(1-q)(a-y)_++q(y-a)_+,
\quad L_F(a)=\int\ell_q(a,y)\,dF(y),
\quad R_F(a)=L_F(a)-\min_{z\in[0,1]}L_F(z).
\tag{1.2}
$$

A policy is any Borel probability kernel from $[0,1]^n$ to $[0,1]$. Expectations include its private randomization. Our object is

$$
V_{n,q}(e)=\inf_\pi\sup_{\mathcal F_e}\mathbb E R_{F_0}(\pi(X)).
\tag{1.3}
$$

The support and cost normalization matter. Multiplying the loss by $c>0$ multiplies all values below by $c$; replacing $[0,1]$ by $[A,B]$ multiplies them by $B-A$. The data-shift radius is a CDF distance and is unchanged by this affine transformation. We do not address unbounded demand, unknown radii, dependent observations, censoring, CVaR, Wasserstein ambiguity, or multiple inventory periods.

#### 1.1. What was already known

Besbes, Ma and Mouchtaki [BMM26] formulate precisely the independent heterogeneous, fixed-context Kolmogorov model. Their Proposition 1 reduces worst-case analysis of a given separable policy to Bernoulli laws; their Proposition 2 and Theorems 1–2 reduce a given monotone separable/WERM policy to one-dimensional maximization. Their numerical effective-sample analysis compares selected policies with a universal lower bound. We inherit this model and its Bernoulli-analysis viewpoint, not the claim that these ideas are new.

Besbes and Mouchtaki [BM23] already solve the unrestricted finite-sample minimax problem for iid data under a relative-regret criterion, using Bernoulli restriction, symmetrization and order-statistic policies. Besbes, Ma and Mouchtaki [BMM25] develop general asymptotic heterogeneous-data reductions and give the optimal linear order in a small Kolmogorov radius for newsvendor regret. Their Appendix B, Proposition B-4, and Appendix G must be distinguished from the finite-sample result here. Convex-loss derandomization and deterministic interpolation of order statistics also occur in these prior works.

The lifting inequality used below is an instance of the quantile-regret reduction of Langford, Oliveira and Zadrozny [LOZ06], Lemma 1. The threshold integral is the classical Lovász/Choquet extension [CCGM11, Bach13]. Neither is claimed as an invented operator or new general reduction. We include its short proof to make the particular minimax application auditable.

The broader phenomenon that sufficiently informative nearby sources determine a minimax floor, while more distant sources can be ignored, also has a close Gaussian predecessor. Montiel Olea, Qiu and Stoye [MQS26], Proposition 1, characterize a nearest-source threshold in a Gaussian evidence-aggregation model. Their experiment and cross-source restrictions differ from the independent Bernoulli experiment here. The present claims must therefore be assessed at the level of the exact finite-Bernoulli multiplicity threshold, conditional table identities and quantitative gap, rather than as discovery of the general idea that better data can make worse data unnecessary.

#### 1.2. Scope of the contribution

Stoye [Stoye12], Proposition 7 and Corollary 8, already identifies the symmetric Bernoulli saturation threshold and the adjacent odd-sample majority mixture. In his notation take a=1 and b=2e, with signal effect Delta=2 theta-1 and target effect Delta-tilde=2p-1; his regret is twice the normalized regret here. His gamma_n equals D_n/2. Section 5 is therefore an attributed newsvendor transfer with a self-contained proof, not a claim to have discovered finite saturation.

This appendix retains the exact unrestricted heterogeneous minimax formulation and the unequal-radius classification, conditional rigidity, quantity-uniform gap, and explicit irrelevant-data region in Section 7. The common-radius baseline, Lovasz extension, Quanting inequality, standard LP duality and grid approximation are credited tools. The unequal-radius statements keep every observation's individual quality parameter instead of reducing them to a common radius. The Introduction and reference notes state the scope of the literature comparisons.

### 2. An exact game over all Boolean decision tables

Write $\tau=1-q$. For $p\in[0,1]$, let $B_p$ denote the law on $\{0,1\}$ with mass $p$ at one. A decision table is an arbitrary function $d:\{0,1\}^n\to[0,1]$. No monotonicity, symmetry, or separability is imposed. Put

$$
T_d(\theta)=\sum_{b\in\{0,1\}^n}d_b\prod_{i=1}^n\theta_i^{b_i}(1-\theta_i)^{1-b_i},
\qquad
g_q(d,p,\theta)=(p-\tau)_++(\tau-p)T_d(\theta),
\tag{2.1}
$$

where products use the usual Bernoulli probabilities, including their endpoint values. Define the compact parameter set and the table risk by

$$
K_e=\{(p,\theta)\in[0,1]^{n+1}:|\theta_i-p|\le e_i\},
\qquad \Gamma_e(d)=\max_{K_e}g_q(d,p,\theta).
\tag{2.2}
$$

**Theorem 2.1 (unrestricted finite-sample equivalence).** For every parameter choice in Section 1,

$$
V_{n,q}(e)=\min_{d\in[0,1]^{2^n}}\Gamma_e(d).
\tag{2.3}
$$

Every table has a deterministic realization

$$
A_d(x)=\int_0^1d\bigl(\mathbf1\{x_1>t\},\ldots,\mathbf1\{x_n>t\}\bigr)\,dt
\tag{2.4}
$$

whose worst-case regret in (1.3) is exactly $\Gamma_e(d)$. In particular, an optimal table exists and its realization is minimax. Moreover,

$$
|A_d(x)-A_d(z)|\le\sum_{i=1}^n|x_i-z_i|.
\tag{2.5}
$$

The result concerns all policies in (1.3), rather than a preselected family of empirical quantiles.

#### 2.1. Proof of the lifting step

For any target CDF $F$ and $a\in[0,1]$, integration of the positive parts gives

$$
L_F(a)=q\int_0^1(1-F(t))\,dt+\int_0^a(F(t)-q)\,dt.
\tag{2.6}
$$

Since $c(t)=F(t)-q$ is nondecreasing, the minimum of its prefix integral is $\int_0^1\min(c(t),0)\,dt$. Thus, with $p(t)=1-F(t)$,

$$
R_F(a)=\int_0^1\bigl[(p(t)-\tau)_++(\tau-p(t))\mathbf1\{t\lt a\}\bigr]dt.
\tag{2.7}
$$

These Lebesgue-integral identities allow atoms in $F$; changing finitely or countably many threshold conventions does not change the integrals.

We recall the precise elementary rearrangement used in [LOZ06]. If $f:[0,1]\to[0,1]$ is measurable and $a=\int f$, then

$$
\int_0^1c(t)\mathbf1\{t\lt a\}\,dt\le\int_0^1c(t)f(t)\,dt.
\tag{2.8}
$$

Indeed the integral of $\mathbf1\{t\lt a\}-f(t)$ is zero. After subtracting $c(a)$, the integrand
$(c(t)-c(a))(\mathbf1\{t\lt a\}-f(t))$ is nonpositive on each side of $a$. This also proves the endpoint cases $a=0,1$.

Apply (2.8) sample by sample to $f_x(t)=d(\mathbf1\{x_i>t\})$. Formula (2.7) then gives

$$
R_{F_0}(A_d(x))\le\int_0^1\bigl[(p_0(t)-\tau)_++(\tau-p_0(t))f_x(t)\bigr]dt.
\tag{2.9}
$$

For each fixed $t$, the thresholded historical observations are independent Bernoulli variables of parameters $p_i(t)=1-F_i(t)$. Their parameters satisfy $|p_i(t)-p_0(t)|\le e_i$. Boundedness permits interchange of expectation and integration. Taking expectation in (2.9) therefore bounds the worst-case risk of $A_d$ by $\Gamma_e(d)$.

On a Boolean vector $b$, the threshold vector equals $b$ for almost every $t\in(0,1)$, so $A_d(b)=d_b$. Bernoulli laws with parameters in $K_e$ are admissible in (1.1), and their regret is (2.1). They consequently attain the opposite inequality for the worst-case risk of each fixed table.

Finally, restrict an arbitrary randomized policy to Boolean inputs and set $d_b$ equal to its mean action at $b$. Bernoulli expected loss is affine in the action, so this restriction has exactly the table risk on Bernoulli experiments. Its full worst-case risk is at least $\Gamma_e(d)$. This proves both sides of (2.3) without exchanging a minimum and a maximum.

The function $\Gamma_e$ is continuous and convex on a finite-dimensional compact cube; in fact $|\Gamma_e(d)-\Gamma_e(d')|\le\|d-d'\|_\infty$. Hence it attains a minimum. For (2.5), the threshold vectors can differ only on the union of the intervals between $x_i$ and $z_i$, whose total length is at most $\sum_i|x_i-z_i|$. The integrand difference is at most one. This proves continuity, hence measurability, of the resulting policy. $\square$

**Remark 2.2 (the pointwise inequality can be strict).** The equality asserted in Theorem 2.1 is a worst-case equality. For $n=1$, $d_0=1,d_1=0$, $x=1/4$, $q=1/2$, and $F=(\delta_{1/4}+\delta_{3/4})/2$, the realized action is $3/4$ and its regret is zero, while the right-hand side of (2.9) is $1/4$.

#### 2.2. Explicit implementation

Choose any deterministic ordering $x_{(1)}\le\cdots\le x_{(n)}$, set $x_{(0)}=0,x_{(n+1)}=1$, and let $B_j$ be the indices of the last $n-j$ coordinates in that ordering. Then

$$
A_d(x)=\sum_{j=0}^n(x_{(j+1)}-x_{(j)})d(B_j).
\tag{2.10}
$$

Ties have zero-length intermediate intervals, so their ordering is immaterial. Nonzero $d(\varnothing)$ contributes $(1-x_{(n)})d(\varnothing)$ and must not be silently dropped. Formula (2.10) uses sorting and $n+1$ table lookups once the table is available.

### 3. Finite optimization and independently checkable certificates

For each sign vector $s\in\{-,+\}^n$, define

$$
\theta_i^-(p)=\max(0,p-e_i),\qquad \theta_i^+(p)=\min(1,p+e_i).
\tag{3.1}
$$

**Theorem 3.1 (corner reduction).**

$$
\Gamma_e(d)=\max_{0\le p\le1}\max_{s\in\{-,+\}^n} g_q(d,p,\theta^s(p)).
\tag{3.2}
$$

For fixed $p$, the expectation in (2.1) is affine in each historical parameter separately. Maximizing an affine function over each coordinate interval successively proves (3.2), including zero-width intervals. It does not require $d$ to be monotone. On the intervals cut out by $0,1,\tau,e_i,1-e_i$, each expression in (3.2) is a polynomial of degree at most $n+1$, affine in the entries of $d$.

Let $P$ be any finite ordered grid containing 0 and 1, with maximum gap $h$. The following finite linear program has $2^n$ table variables and one epigraph variable:

$$
v_P=\min_{0\le d_b\le1,v}v
\quad\text{subject to}\quad
g_q(d,p,\theta^s(p))\le v\quad(p\in P,\ s\in\{-,+\}^n).
\tag{3.3}
$$

**Theorem 3.2 (certified approximation).**

$$
v_P\le V_{n,q}(e)\le v_P+\frac{n+1}{2}h.
\tag{3.4}
$$

To prove this, couple Bernoulli variables with common uniforms. For any two vectors $\theta,\theta'$, the probability that the coupled vectors differ is at most $\sum_i|\theta_i-\theta'_i|$, and hence the expectations of a $[0,1]$ table differ by at most that sum. The scalar Bernoulli regret is one-Lipschitz in $p$ with its mean action held fixed and at most one-Lipschitz in that action with $p$ held fixed. Each clipped endpoint in (3.1) is one-Lipschitz. Thus every corner function in (3.2) is $(n+1)$-Lipschitz in $p$. A nearest grid point is at distance at most $h/2$. Apply this to an optimal table of (3.3); the lower inequality follows by restricting the adversary. $\square$

For rational $q,e,P$, (3.3) is a rational finite LP and may be solved exactly. The method is exponential in $n$ in general; no polynomial-time claim in an unrestricted sample size is made. Theorem 3.2 is an explicit termination criterion at any requested additive accuracy, not a claim that a particular coarse grid gives the exact continuum optimum.

#### 3.1. Certificates need not trust a floating-point solver

Index the finite rows by $r$ and write each as $g_r(d)=b_r+\sum_z c_{rz}d_z$. Any rational table $d\in[0,1]^{2^n}$ gives the verified upper bound

$$
U=\max_r g_r(d)+(n+1)h/2.
\tag{3.5}
$$

Any rational nonnegative row weights $\lambda_r$ summing to one give the verified lower bound

$$
L=\sum_r\lambda_rb_r+\sum_z\min\left(0,\sum_r\lambda_rc_{rz}\right).
\tag{3.6}
$$

Indeed the supremum is at least this weighted average, and the minimum of the resulting affine function over the table cube is the displayed formula. Thus $L\le V\le U$ can be checked by rational arithmetic without trusting a solver status. Floating-point LP solutions are used only to propose the table and weights. Exact LP duality guarantees equality of the optimal finite-grid primal and dual values; arbitrarily accurate rational proposals and smaller $h$ recover any prescribed tolerance.

The piecewise-polynomial form provides an optional sharper validation: for a proposed rational table and upper bound, evaluate endpoints and isolate the real roots of each derivative, or certify polynomial nonnegativity on each interval. Such a check is a certificate for that table, not a substitute for the all-policy lower bound.

**Corollary 3.3 (parameter stability).** For matching sample sizes,

$$
|V_{n,q}(e)-V_{n,q'}(e')|\le |q-q'|+\sum_i|e_i-e'_i|.
\tag{3.7}
$$

This follows from (3.2), the same coupling, and $|\theta_i^s(p;e_i)-\theta_i^s(p;e_i')|\le|e_i-e_i'|$. Therefore computable real parameters may be approximated by rationals with a stated extra error. An arbitrary noncomputable real is not treated as a finite digital input.

#### 3.2. Equal-radius compression

If all $e_i=e$, averaging a table over coordinate permutations cannot increase $\Gamma_e$ because the ambiguity set is invariant and the risk is convex in the table. We may use $n+1$ variables $d_0,\ldots,d_n$, where $d_k$ is the action after $k$ ones. For fixed $p$, put $l=(p-e)_+$ and $u=\min(1,p+e)$. Every adversarial corner has some $j$ coordinates at $u$ and $n-j$ at $l$. Its count distribution is

$$
K\ \overset{d}{=}\ \operatorname{Bin}(j,u)+\operatorname{Bin}(n-j,l),
\tag{3.8}
$$

with independent summands. Thus the equal-radius grid LP has $n+1$ decision variables and at most $(n+1)|P|$ risk rows. This compression does not suppose that the maximizing corner is homogeneous or that the optimal sequence $d_k$ is monotone. Both properties, when used later for a specific construction, are proved there.

### 4. The exact common-radius risk floor

Write $V_{n,q}(e)$ for a common radius and $m=\min(q,1-q)$. Define

$$
B_q(e)=
\begin{cases}
e/2,&0\le e\le m,\\
m(2e-m)/(2e),&m\le e\le1/2,\\
q(1-q),&1/2\le e\le1.
\end{cases}
\tag{4.1}
$$

The formulas agree at every shared endpoint; when $q=1/2$ the middle interval is a single point. At $e=0$ the first formula is used.

**Theorem 4.1 (exact floor and uniform convergence).** For every $n\ge1$, $q\in(0,1)$ and $e\in[0,1]$,

$$
B_q(e)\le V_{n,q}(e)\le\min\left\{q(1-q),B_q(e)+\frac{1}{2\sqrt n}\right\}.
\tag{4.2}
$$

Consequently $\lim_{n\to\infty}V_{n,q}(e)=B_q(e)$. If $e\ge1/2$, equality $V_{n,q}(e)=q(1-q)$ holds for every finite $n$; the constant inventory $a=q$ is minimax.

#### 4.1. The two-sided ambiguity game

Suppose the historical Bernoulli parameter $\theta$ is known exactly, while the target parameter belongs to
$I_\theta=[\max(0,\theta-e),\min(1,\theta+e)]$. Put

$$
\alpha=(\min(1,\theta+e)-\tau)_+,
\quad\beta=(\tau-\max(0,\theta-e))_+.
\tag{4.3}
$$

The minimum over mean actions $a\in[0,1]$ of the worst target regret is

$$
H(\alpha,\beta)=
\begin{cases}\alpha\beta/(\alpha+\beta),&\alpha+\beta>0,\\0,&\alpha+\beta=0,\end{cases}
\qquad a=\frac{\alpha}{\alpha+\beta}
\tag{4.4}
$$

with any action when both vanish. This balances $\alpha(1-a)$ and $\beta a$. The possible positive pairs satisfy
$\alpha\le q$, $\beta\le1-q$, $\alpha+\beta\le2e$. Conversely the maximal value of $H$ under these inequalities is realized by an interval $I_\theta$.

For completeness, $H$ increases with either positive coordinate. At fixed sum it is maximized by equal coordinates until one reaches the smaller cap $m$. Thus a maximizing pair is $(e,e)$ for $e\le m$; it is $(m,2e-m)$ up to exchanging coordinates for $m\le e\le1/2$; and it is $(q,1-q)$ for $e\ge1/2$. In the first case choose $\theta=\tau$. In the middle case place the appropriate interval endpoint at 0 or 1. In the last choose $\theta=1/2$. These choices verify attainability and (4.1).

For any such $\theta$, take all historical laws equal to $B_\theta$ and compare the two endpoint target laws. The historical experiment is identical in the two cases. The policy's unconditional mean action therefore obeys the two-sided bound (4.4), regardless of $n$ or randomization. Maximizing over $\theta$ proves the lower bound in (4.2). This is a sharp identification bound; the small-radius $e/2$ lower bound itself is already present in [BMM25, BMM26].

#### 4.2. Uniform attainment with nonidentical histories

For a Boolean sample define $\widehat\theta=n^{-1}\sum_i b_i$. Choose the balancing action (4.4) for the estimated interval $I_{\widehat\theta}$, taking $1/2$ if both coefficients vanish. This is a legitimate table even at $e=0$. Let $\bar\theta=n^{-1}\sum_i\theta_i$. If $|\theta_i-p|\le e$, then $p\in I_{\bar\theta}$. The intervals $I_{\bar\theta}$ and $I_{\widehat\theta}$ have Hausdorff distance at most $|\widehat\theta-\bar\theta|$. The scalar Bernoulli regret is one-Lipschitz in its target parameter for every fixed action. Therefore, for each realized estimate,

$$
r_q(p,a(\widehat\theta))\le B_q(e)+|\widehat\theta-\bar\theta|.
\tag{4.5}
$$

Independence, not identical distribution, gives
$\operatorname{Var}(\widehat\theta)\le1/(4n)$ and hence expected absolute error at most $1/(2\sqrt n)$. Apply Theorem 2.1 to lift this table. The constant action $q$ has worst regret at most $q(1-q)$ because $\ell_q(q,y)\le q(1-q)$ for every $y\in[0,1]$, and regret is no larger than expected loss. A target point mass at either endpoint attains this bound. This proves the upper bound and the remaining claims. $\square$

### 5. The Stoye saturation baseline and its newsvendor transfer

In this section $q=1/2$ and the radius is common. For $n\ge1$ set

$$
D_n=\frac{n}{2^{n-1}}\binom{n-1}{\lfloor(n-1)/2\rfloor},\qquad E_n=\frac{1}{2D_n}.
\tag{5.1}
$$

**Theorem 5.1 (Stoye saturation criterion, transferred to this model).** If $0\le e\lt 1/2$, then

$$
V_{n,1/2}(e)=e/2\quad\Longleftrightarrow\quad e\ge E_n.
\tag{5.2}
$$

Otherwise, if $e\lt E_n$, the inequality $V_{n,1/2}(e)>e/2$ is strict. For $e\ge1/2$, the value is $1/4$ by Theorem 4.1. We have $D_{2k}=D_{2k-1}$, while $D_{2k+1}/D_{2k-1}=(2k+1)/(2k)$. For $0\lt e\lt 1/2$, the least sufficient sample size is the least odd integer $j$ with $D_j\ge1/(2e)$, and

$$
n_{\mathrm{sat}}(e)\sim\frac{\pi}{8e^2}\quad(e\downarrow0).
\tag{5.3}
$$

No finite sample size saturates at $e=0$. The Bernoulli threshold and mixture in this theorem are the parameter-translated result of [Stoye12]. We prove the extension to independent nonidentical histories and general bounded demand using Section 2. This is a baseline for the unequal-radius result below.

#### 5.1. Necessity: a local condition on any optimal policy

By Theorem 2.1, a minimax table exists. Average it over permutations and over the reflection $d(b)\mapsto1-d(1-b)$. At $q=1/2$ these operations preserve the ambiguity model and cannot increase worst risk. The resulting count table has $d_{n-k}=1-d_k$. Write

$$
f(p)=\sum_{k=0}^n d_k\binom nk p^k(1-p)^{n-k}.
\tag{5.4}
$$

Then $f(1/2)=1/2$. If its worst risk equals $e/2$ with $0\lt e\lt 1/2$, examine the admissible homogeneous histories of parameter $p-e$ for targets near $p=1/2+e$. Their regret is
$r(p)=(p-1/2)(1-f(p-e))$, and it equals $e/2$ at that interior point. It cannot exceed $e/2$ nearby, so differentiability forces

$$
f'(1/2)=1/(2e).
\tag{5.5}
$$

For $K\sim\operatorname{Bin}(n,1/2)$ and any table entries in $[0,1]$,

$$
f'(1/2)=2\mathbb E[d_K(2K-n)]\le\mathbb E|2K-n|=D_n.
\tag{5.6}
$$

The inequality assigns one to positive coefficients and zero to negative coefficients. The equality with (5.1) follows by telescoping
$(2k-n)\binom nk=n[\binom{n-1}{k-1}-\binom{n-1}k]$ over $k>n/2$. This proves $e\ge E_n$. At $e=0$, zero risk would require $f(p)=0$ on $(0,1/2)$ and $f(p)=1$ on $(1/2,1)$, impossible for a polynomial. Compact attainment then makes the nonsaturation inequality strict.

#### 5.2. Sufficiency: adjacent majority responses

Let $0\lt e\lt 1/2$ and assume $e\ge E_n$. Choose an odd $j=2k+1\le n$, $k\ge1$, so that
$D_{j-2}\le1/(2e)\le D_j$. Let $M_j(p)$ be the probability that a strict majority of $j$ independent Bernoulli-$p$ variables are one. Define

$$
w=\frac{1/(2e)-D_{j-2}}{D_j-D_{j-2}},\qquad
f(p)=wM_j(p)+(1-w)M_{j-2}(p).
\tag{5.7}
$$

Both coefficients lie in $[0,1]$. A table realizes this response by combining the majority of the first $j$ bits and the average majority over their $(j-2)$-subsets, ignoring all remaining observations. The table is coordinatewise nondecreasing and reflection symmetric. Thus, for a target $p\ge1/2$, the worst historical parameters are all $p-e$ on the used coordinates. These parameters are nonnegative because $e\lt 1/2$. This monotonicity statement holds for arbitrary independent heterogeneous histories.

The binomial derivative identity gives

$$
M'_{2k+1}(1/2+u)=D_{2k+1}(1-4u^2)^k.
\tag{5.8}
$$

Set $D=1/(2e)$ and $c=wD_j/D\in[0,1]$. The normalized derivative is

$$
h(u)=f'(1/2+u)/D=(1-4u^2)^{k-1}(1-4cu^2),\qquad
\int_0^{1/2}h(u)\,du=e.
\tag{5.9}
$$

It is nonnegative, nonincreasing on $[0,1/2]$, bounded by one, and submultiplicative there: for $u,v\ge0$ with $u+v\le1/2$, each factor obeys
$1-a(u+v)^2\le(1-au^2)(1-av^2)$, for $a=4$ or $a=4c$. Multiplication proves $h(u+v)\le h(u)h(v)$.

Write $H(u)=\int_0^u h(t)dt$, extended oddly. For $u>0$ the tail satisfies

$$
e-H(u)\le e h(u),\qquad H(u)\ge u h(u),\qquad
H(u)\ge\frac{eu}{e+u}.
\tag{5.10}
$$

The first inequality integrates submultiplicativity, the second uses monotonicity, and the third combines them. For $-e\lt u\le0$, the same last bound follows from $H(u)\ge u\ge eu/(e+u)$, because $h\le1$.

For the high target put $x=p-1/2\in[0,1/2]$ and $u=x-e$. The case $x=0$ has zero regret. Otherwise (5.10) yields

$$
x\{1-f(p-e)\}=x\left\{\frac12-\frac{H(u)}{2e}\right\}\le e/2.
\tag{5.11}
$$

Reflection gives the low-target bound. Theorem 2.1 transfers the guarantee to all admissible demand laws; Theorem 4.1 supplies equality. This proves sufficiency. The binomial identities following (5.2) are immediate from factorial cancellation. Stirling's formula gives $D_n\sim\sqrt{2n/\pi}$, and adjacent odd indices have ratio tending to one, proving (5.3). $\square$

#### 5.3. Only three central order statistics are needed

The preceding optimal table admits a particularly simple deterministic implementation. Sort the selected $j=2k+1$ observations and define

$$
\eta=(1-w)\frac{k+1}{2(2k+1)},\qquad
A(x)=\eta x_{(k)}+(1-2\eta)x_{(k+1)}+\eta x_{(k+2)}.
\tag{5.12}
$$

To verify this, the lift of a majority table is the corresponding sample median. Averaging the medians over all $(j-2)$-subsets gives weights $(k+1)/(2(2k+1))$, $k/(2k+1)$ and $(k+1)/(2(2k+1))$ on the three displayed ranks: deletion of two observations can shift the central rank by at most one, and direct counting of the deleted pairs gives these probabilities. Convex combination with the $j$-sample median proves (5.12). Ties cause no change because equal order-statistic values coincide.

This strategy may discard observations beyond the least sufficient odd $j$. Its guarantee is nevertheless optimal against every policy allowed in (1.3). It provides an exact effective-sample boundary in this symmetric model.

### 6. Low-sample identities and an exact improvement example

**Proposition 6.1.** For $q=1/2$, $0\le e\le1/2$,

$$
V_{1,1/2}(e)=V_{2,1/2}(e)=\frac{(e+1/2)^2}{4}.
\tag{6.1}
$$

After permutation and reflection averaging, either sample size has a homogeneous response $f(\theta)=1/2+s(\theta-1/2)$ with $s\in[-1,1]$. On high targets write $p=1/2+x$ and choose historical parameter $p-e$. The risk is $x[1/2-s(x-e)]$. Evaluate it at $x_*=(1/2+e)/2$, where $x_*-e\ge0$: its minimum over $s\in[-1,1]$ occurs at $s=1$ and equals (6.1). For the matching upper bound use the observed value when $n=1$ and their mean when $n=2$. Their monotone tables have response $f(\theta)=\theta$; maximizing the same quadratic on $x\in[0,1/2]$ gives (6.1). Reflection completes the argument.

Theorem 5.1 gives $E_1=E_2=1/2$, $E_3=E_4=1/3$, $E_5=E_6=4/15$, and $E_7=E_8=8/35$. Thus three observations first saturate exactly at radius $1/3$.

For $n=3$ and $1/3\le e\le1/2$, put $t=1-1/(3e)$. Formula (5.12) becomes

$$
A=t x_{(1)}+(1-2t)x_{(2)}+t x_{(3)},\qquad V=e/2.
\tag{6.2}
$$

At $e=2/5$ the rule is $(x_{(1)}+4x_{(2)}+x_{(3)})/6$ and has exact minimax regret $1/5$. In contrast, the empirical median on three samples has regret $16093/80000$ on the admissible Bernoulli instance $p=17/20$, $\theta_1=\theta_2=\theta_3=9/20$. The gap above $1/5$ is $93/80000>0$. The one- and two-sample minimax values at the same radius are $81/400>1/5$. These fractions are exact; they are not estimated from simulations. The example compares the stated median/low-sample rules, not every optimized algorithm considered in [BMM26].

### 7. Unequal radii: exact quality boundaries and conditional rigidity

Throughout this section $q=1/2$. Set $r=\min_i e_i$, $I=\{i:e_i=r\}$, $k=|I|\ge1$, and $J=\{1,\ldots,n\}\setminus I$. If $J$ is nonempty, write $R=\min_{i\in J}e_i>r$; otherwise set $R=1$. Let $M_k(\theta)$ be the expected majority action on $k$ independent Bernoulli-$\theta$ bits, assigning action $1/2$ at a tie. Then $M_{2j}=M_{2j-1}$ and, for the largest odd $k'\le k$,

$$
M_k(1/2)=1/2,\qquad
M_k'(1/2+x)=D_k(1-4x^2)^{(k'-1)/2}\le D_k\quad(0\le x\le1/2).
\tag{7.1}
$$

These identities are classical binomial identities used in the attributed baseline. The first even/odd identity follows by conditioning on the last bit; differentiating the odd binomial tail gives the derivative formula.

#### 7.1. A profile lower bound uniform in the number of worse observations

**Theorem 7.1 (best-radius profile and strict gap).** If $0\le r\lt 1/2$ and $h=\min(R-r,1/2-r)$, then $h>0$ and

$$
V_{n,1/2}(e)\ge\max_{0\le x\le h}(r+x)\{1-M_k(1/2+x)\}.
\tag{7.2}
$$

In particular, if $a=1/2-rD_k>0$ and $x_0=\min(h,a/(2D_k))$, then

$$
V_{n,1/2}(e)\ge r/2+a x_0-D_kx_0^2
\ge r/2+a x_0/2>r/2.
\tag{7.3}
$$

**Proof.** Fix $x\in[0,h]$. Use two equally weighted states with target means $p_\pm=1/2\pm(r+x)$. In state $+$, all $I$ means are $1/2+x$, and in state $-$ they are $1/2-x$. Every $J$ mean is $1/2$ in both states. The $I$ constraints hold at distance $r$; the $J$ constraints hold because $r+x\le R$; all target means lie in $[0,1]$.

For any table, its maximum risk is at least the average risk on these two states. Conditional on the $I$ bits $b$, the likelihood ratio of state $+$ to state $-$ is increasing in $|b|$; the $J$ bits have identical distributions under the states and convey no information for this comparison. At each observed bit vector the average risk is an affine function of its action. Its minimum chooses action one above $k/2$, zero below $k/2$, and any action at a tie. The two error probabilities of the half-tie majority rule coincide by reflection. Thus the minimum average risk is exactly $(r+x)\{1-M_k(1/2+x)\}$. This is a finite two-state calculation, valid for nonsymmetric and randomized policies as well. At $x=0$ the two historical laws agree; at $x=1/2$ the same conclusion follows directly or by continuity. The restriction argument in Theorem 2.1 proves (7.2) for the full original policy class.

Integrating (7.1) gives $M_k(1/2+x)\le1/2+D_kx$. Consequently (7.2) is at least $(r+x)(1/2-D_kx)=r/2+a x-D_kx^2$. For $x=x_0$, one has $D_kx_0\le a/2$ and $x_0>0$, proving (7.3). $\square$

For fixed $r,k,R$, this strictly positive gap is uniform over every finite number of worse observations. No infinite-product experiment is implicitly included.

#### 7.2. Exact heterogeneous saturation

**Theorem 7.2 (minimum-radius multiplicity criterion).** If $0\lt r\lt 1/2$, then

$$
\boxed{\quad V_{n,1/2}(e)=r/2
\quad\Longleftrightarrow\quad r\ge\frac1{2D_k}.\quad}
\tag{7.4}
$$

If $r=0$, then $V_{n,1/2}(e)>0$ for every finite radius vector. If $r\ge1/2$, then $V_{n,1/2}(e)=1/4$.

**Proof.** With all histories fair, both target means $1/2-r$ and $1/2+r$ are admissible when $r\lt 1/2$. Their risks at an expected action $z$ are $rz$ and $r(1-z)$, proving the floor $r/2$. If $r\lt 1/(2D_k)$, Theorem 7.1 gives a strict gap. If $r\ge1/(2D_k)$, ignore all $J$ observations and apply the attributed equal-radius rule of Theorem 5.1 to the $k$ observations in $I$; its lift has risk at most $r/2$. When $r=0$, (7.3) still gives a positive lower bound without division by $r$. When $r\ge1/2$, fair histories are compatible with target means zero and one, giving the lower bound $1/4$; the constant inventory $1/2$ has loss, and hence regret, at most $1/4$. $\square$

The criterion determines attainment of the floor. It does not assert that worse observations can never reduce a risk that remains above that floor.

#### 7.3. Conditional restrictions on every attaining rule

**Theorem 7.3 (conditional balance, slope and critical rigidity).** Suppose $0\lt r\lt 1/2$ and a Boolean table $d$ has worst-case risk at most $r/2$. For every fixed $z\in\{0,1\}^{J}$, put

$$
f_z(\theta)=\mathbb E_{B_I\sim\operatorname{Ber}(\theta)^k}d(B_I,z).
$$

Then

$$
f_z(1/2)=1/2,\qquad f_z'(1/2)=1/(2r).
\tag{7.5}
$$

At the critical radius $r=1/(2D_k)$ every such table satisfies $d(b,z)=0$ for $|b|\lt k/2$ and $d(b,z)=1$ for $|b|>k/2$. For odd $k$ this uniquely determines the entire Boolean table as strict majority on $I$, independent of $z$. For even $k$, the average action over tied $I$ patterns must equal $1/2$ for each $z$; no pointwise uniqueness at tied patterns is asserted.

**Proof.** Let $p_\pm=1/2\pm r$ and take all $I$ means equal to $1/2$. For each $j\in J$, the simultaneous admissible interval for the historical mean is

$$
K_j=[\max(0,1/2+r-e_j),\min(1,1/2-r+e_j)].
\tag{7.6}
$$

Its interior contains $1/2$ because $e_j>r$. With any vector $\phi$ in the product of these interiors, let $G(\phi)$ be the mean table action under fair $I$ bits and independent $J$ bits of means $\phi$. The two target risks are $rG(\phi)$ and $r(1-G(\phi))$, each at most $r/2$. Therefore $G(\phi)=1/2$ on a nonempty open box. This function is multiaffine in $\phi$. An affine polynomial vanishing on an interval vanishes identically; applying this fact successively to the coordinates extends the identity to the whole cube. Evaluation at $\phi=z$ proves the first part of (7.5). When $J$ is empty the assertion is the same identity with no nuisance coordinates.

Fix an interior $\phi$. In a sufficiently small two-sided neighborhood of $v=0$, choose target $1/2+r+v$, common $I$ mean $1/2+v$, and fixed $J$ means $\phi$. All constraints remain valid: the $I$ distances equal $r$, while the strictly interior choice provides positive margin in the finitely many $J$ constraints. The target remains in $(1/2,1)$. Write $F_\phi(\theta)$ for the expected table action with common $I$ mean $\theta$. The polynomial

$$
Q_\phi(v)=(r+v)\{1-F_\phi(1/2+v)\}
$$

is bounded above by $r/2$ and equals that bound at zero. Its derivative is zero there, so $0=1/2-rF_\phi'(1/2)$. The derivative is again multiaffine in $\phi$. The same polynomial-identity argument extends $F_\phi'(1/2)=1/(2r)$ to every Boolean vertex, proving the second part of (7.5).

Finally, direct differentiation gives

$$
f_z'(1/2)=2^{1-k}\sum_{b\in\{0,1\}^k}(2|b|-k)d(b,z)\le D_k.
\tag{7.7}
$$

At the critical radius equality holds. The deficit from the upper bound is the nonnegative sum

$$
2^{1-k}\left[
\sum_{|b|>k/2}(2|b|-k)(1-d(b,z))
+\sum_{|b|\lt k/2}(k-2|b|)d(b,z)
\right].
\tag{7.8}
$$

Every summand must vanish. This proves the asserted decisions away from ties. When $k$ is even, the balance identity forces the average action on the $\binom{k}{k/2}$ tied patterns to equal $1/2$. $\square$

These restrictions apply to conditional mean actions on binary inputs of every optimal original-space policy. They do not assert uniqueness of its actions on all nonbinary histories. Nor do they use an initial symmetrization of $d$.

#### 7.4. Exact regions of collective data irrelevance

Let $C_k(r)=V_{k,1/2}(r,\ldots,r)$. For $0\le r\lt 1/(2D_k)$, the common-radius majority baseline of [Stoye12] can be written

$$
C_k(r)=\max_{0\le x\le1/2-r}(r+x)\{1-M_k(1/2+x)\}.
\tag{7.9}
$$

For completeness, (7.2) with no $J$ observations gives the lower bound. For the upper bound use the monotone majority table; on a high target its worst history means are all $p-r$, so its risk has the displayed form with $x=p-1/2-r\in[-r,1/2-r]$. If $x=-y\le0$, write $H(y)=M_k(1/2+y)-1/2\le D_k y$. The risk is bounded by

$$
(r-y)(1/2+D_k y)
=r/2+(rD_k-1/2)y-D_k y^2\le r/2,
$$

which is already attained by the displayed profile at $x=0$. For $x\ge0$ its supremum is (7.9); reflection handles low targets and Theorem 2.1 supplies the full-demand guarantee. This proves the formula while retaining its prior attribution.

**Theorem 7.4 (a sufficient region of complete irrelevance).** For $0\le r\lt 1/(2D_k)$, let $x_k^*(r)$ be any maximizer in (7.9). If $R\ge r+x_k^*(r)$, then

$$
V_{n,1/2}(e)=C_k(r).
\tag{7.10}
$$

Thus the collection of worse observations has exactly zero value for this minimax criterion, regardless of its finite size. The condition is sufficient; necessity for general $k$ is not claimed.

**Proof.** Ignoring $J$ gives $V_{n,1/2}(e)\le C_k(r)$. The assumed maximizer lies in $[0,h]$, so (7.2) evaluated there gives the reverse inequality. Its existence follows by continuity on a compact interval. $\square$

**Corollary 7.5 (one or two best observations).** If $k\in\{1,2\}$, $0\le r\lt 1/2$ and $R\ge(r+1/2)/2$, then

$$
V_{n,1/2}(e)=\frac{(r+1/2)^2}{4}.
\tag{7.11}
$$

Indeed $M_1(\theta)=M_2(\theta)=\theta$. The profile is $(r+x)(1/2-x)$, with maximizer $x^*=(1/2-r)/2$, and its value is (7.11). Theorem 7.4 gives the result. For example, one radius-$2/5$ observation together with any finite number of observations having radii at least $9/20$ has value exactly $81/400$.

#### 7.5. Loss of exact saturation under small quality perturbations

For three equal radii $2/5$, Theorem 7.2 gives $V=1/5$. For
$e_\eta=(2/5,2/5+\eta,2/5+\eta)$, where $0\lt \eta\le3/5$, the minimum-radius count drops to one, and

$$
V_{3,1/2}(e_\eta)\ge\frac15+\frac{x}{10}-x^2>\frac15,
\qquad x=\min(\eta,1/20).
\tag{7.12}
$$

For $\eta\ge1/20$, the exact value is $81/400$. For smaller $\eta$, (7.12) is a lower bound, not an asserted exact formula. In particular, at $\eta=1/100$ the lower bound is $2009/10000$.

There is no discontinuity in the value itself. The projection-and-coupling argument of Section 3, using $|p-1/2|\le1/2$, sharpens its radius bound to

$$
|V_{n,1/2}(e)-V_{n,1/2}(e')|\le\tfrac12\sum_i|e_i-e'_i|.
\tag{7.13}
$$

More explicitly, project any feasible historical mean onto the corresponding interval for $e'_i$ at the same $p$. Its displacement is at most $|e_i-e'_i|$. Independent common-uniform coupling bounds the change in expected table action by the sum of these displacements; multiplying by the regret coefficient gives (7.13). Reverse the projection and minimize over the common table cube. Theorem 2.1 transfers it to the original policy problem. Thus $0\lt V_{3,1/2}(e_\eta)-1/5\le\eta$. The yes/no property of exact floor attainment changes immediately, while the risk approaches the original value continuously.

## Appendix B. Global relevance criterion for additional sources

### Model and statement

Consider independent observations in $[0,1]$ and a future demand law on $[0,1]$. The $i$th historical law differs from the future law by at most the known Kolmogorov radius $e_i$. Loss is $|a-y|/2$, and regret is relative to the best fixed inventory for the future law. Decisions may be any measurable randomized policy.

Let $r=\min_i e_i$, let $I=\{i:e_i=r\}$, and put $k=|I|\ge1$. Write $J$ for the additional observations. For fair-tie majority on $k$ Bernoulli bits let $M_k(\theta)$ denote its expected action and let $D_k=M_k'(1/2)$. Assume $r\lt 1/(2D_k)$. Let $t_*$ be the unique maximizer on $[r,1/2]$ of
\[
 g(t)=t\bigl[1-M_k(1/2+t-r)\bigr].
\]
In particular $r\lt t_*\lt 1/2$. For any radius $e$ define
\[
 w(e)=\log\frac{1+2(t_*-e)_+}{1-2(t_*-e)_+},
 \qquad B=\sum_{j\in J}w(e_j),\qquad w_0=w(r)>0.
\]

**Theorem 1.** The minimax regret using every observation equals the minimax regret $g(t_*)$ using only the best group if and only if
\[
 B\le w_0\quad\text{when $k$ is odd},\qquad
 B=0\quad\text{when $k$ is even}.
\]
The equality cases allow an optimal policy that ignores all added observations. In all other cases, a mixture of two monotone threshold tables strictly improves the minimax regret. When the radii are rational, the criterion is decidable in polynomial bit time.

### Bernoulli comparison and lifting

For a Bernoulli target mean $p$ and independent Bernoulli observations of means $\theta_i$ with $|\theta_i-p|\le e_i$, the risk of an action table $d:\{0,1\}^n\to[0,1]$ is
\[
 \begin{cases}
 (p-1/2)(1-\mathbb E_\theta d), &p\ge1/2,\\
 (1/2-p)\mathbb E_\theta d, &p\le1/2 .
 \end{cases}
\]
Restricting the original laws to Bernoulli laws proves any two-state lower bound for all randomized inventory rules, because their conditional mean actions are an arbitrary table. Conversely a coordinatewise nondecreasing table with risk at most $v$ lifts to a continuous-demand inventory rule of risk at most $v$. To see this, for a sample $X$ take a randomized inventory with conditional survival function $d({\bf1}_{X_i>s},\,1\le i\le n)$ on $0\le s\lt 1$. This is nonincreasing and right-continuous, with any needed endpoint masses. Integrating the binary mismatch loss over $s$ gives the absolute loss. The target survival probability is nonincreasing in $s$, so the pointwise optimal threshold action is realized by a median inventory. The integrated regret is thus at most $v$ by the Bernoulli comparison at every threshold. Taking the conditional mean inventory decreases expected loss by convexity. The result equals the integral of the displayed survival function and is a measurable deterministic policy.

Call a table symmetric under reflection if $d(1-z)=1-d(z)$. For any monotone reflection-symmetric table it suffices to check high target means $p=1/2+t$. The worst history means are the lower corners
\[
 \theta_i(t)=\max(0,1/2+t-e_i).
\]
This follows by independent common-uniform coupling. Write $G_d(t)$ for the risk at this corner. It is continuous in $t$, and mixtures of monotone reflection-symmetric tables mix $G_d$ pointwise.

### A unique worst parameter for the best group

The old best-group rule $d_0$ uses strict majority and action $1/2$ at a tie. For $t\le r$ put $y=r-t$. Symmetry and $M_k'(\theta)\le D_k$ give
\[
 G_{d_0}(t)\le (r-y)(1/2+D_k y)\le r/2.
\]
For $t\ge r$, its risk is $g(t)$. The derivative at $r$ from the right is $1/2-rD_k>0$. It remains to prove a unique interior maximum. Fair-tie majority on an even $k$ has the same mean as ordinary majority on $k-1$ bits. Differentiation of the odd binomial tail, or pairing neighboring summands before differentiation, gives
\[
 1-M_k(1/2+y)=S(y)=\int_y^{1/2} f(s)\,ds,\qquad
 f(s)=D_k(1-4s^2)^{(\ell-1)/2},
\]
where $\ell$ is the largest odd integer at most $k$. The hazard $f(y)/S(y)$ is increasing. In fact $S(y)/f(y)$ is the integral of $f(y+u)/f(y)$ over $0\le u\le1/2-y$. Log concavity of $f$ makes each integrand nonincreasing in $y$, and the integration interval shrinks strictly. Consequently $g'(t)/g(t)=1/t-f(t-r)/S(t-r)$ is strictly decreasing on the interior. At $t=1/2$ it is negative when $r>0$, since $f$ is nonincreasing and $f(y)/S(y)\ge1/(1/2-y)=1/r>2$ there. When $r=0$, $g(1/2)=0$. This gives the asserted unique $t_*$. At that maximum the second derivative of $g$ is negative, by differentiating its logarithmic derivative.

At $p=1/2\pm t_*$, choose best-group history means $1/2\pm(t_*-r)$ with equal prior probabilities on the two states. The best group majority rule is a Bayes rule for this pair. Its Bayes regret is $g(t_*)$, and its worst-case regret equals that value by the unique maximum calculation. This proves the best-group minimax baseline for every policy, including nonsymmetric or nonmonotone rules.

### Exact value of additional observations

Keep the two equally likely target means $1/2\pm t_*$. Set the full history means in these two states to $1/2\pm(t_*-e_i)_+$. They are admissible. Indeed if $e_i\lt t_*$ the distance from the target is $e_i$, while the common fair mean is within distance $e_i$ in the other case. All means lie strictly between zero and one. The log likelihood ratio is
\[
 L(z)=w_0\sum_{i\in I}(2z_i-1)+\sum_{j\in J}w(e_j)(2z_j-1).
\]
The Bayes table $d_1$ has action one for $L>0$, zero for $L\lt 0$, and half for $L=0$. It is monotone and reflection-symmetric.

If $k$ is odd, $d_0$ is a Bayes table for the full experiment precisely when no strict majority sign is reversed by the added log likelihoods. The smallest nonzero best-group margin is $w_0$, and the maximal opposing margin is $B$, so the condition is $B\le w_0$. All signal strings have positive probability, which makes reversal at any string strict in Bayes regret. If $k$ is even, the best-group tie has positive probability. Its half action is Bayes across all added strings precisely when $B=0$. In either zero-value case the resulting Bayes risk is $g(t_*)$, so the pair lower bound matches the strategy ignoring $J$.

In the remaining cases let $\gamma>0$ be the reduction in Bayes risk from $d_0$ to $d_1$ on the two-state experiment. At $t_*$ every index with positive weight has its plus mean equal to the actual lower corner. Indices with zero weight do not affect $d_1$. The reflection symmetry of the experiment therefore gives $G_{d_1}(t_*)=g(t_*)-\gamma$. Continuity gives a neighborhood of $t_*$ with $G_{d_1}(t)\le g(t_*)-\gamma/2$. Outside the neighborhood, the uniqueness of the maximum gives $G_{d_0}(t)\le g(t_*)-\xi$ for some $\xi>0$. Since $G_{d_1}(t)\le1/2$, giving sufficiently small positive weight to $d_1$ lowers the risk uniformly over both regions. The lifted policy proves strict improvement for the original inventory problem.

More quantitatively, there is $\kappa>0$ such that $G_{d_0}(t)\le g(t_*)-\kappa(t-t_*)^2$ on the whole interval. This follows from the negative second derivative at the maximum and compactness away from it. Each $G_d$ of a monotone table is Lipschitz with constant $L_0=1+n/2$ by the product common-uniform coupling and the bounded coefficient $t$. Mixing $d_1$ with weight $\lambda=\min(1/2,\kappa\gamma/L_0^2)$ gives
\[
 (1-\lambda)G_{d_0}(t)+\lambda G_{d_1}(t)
 \le g(t_*)-\lambda\gamma+\frac{\lambda^2L_0^2}{4(1-\lambda)\kappa}
 \le g(t_*)-\lambda\gamma/2.
\]
The two-state lower bound also places the total improvement at most $\gamma$.

For rational radii, $t_*$ is the unique root in $(r,1/2)$ of the nonzero polynomial $S(t-r)-tf(t-r)$ of degree at most $k$. Its coefficients can be computed in polynomial bit time by using the binomial formulas. Isolate this root and determine the active radii by exact algebraic comparison. For odd $k$, exponentiate $B\le w_0$ and cross multiply the positive denominators. This tests the sign of a polynomial of degree at most $n+1$, with coefficient bit lengths polynomial in the input. Univariate algebraic root isolation and sign determination decide the comparison in polynomial bit time, including equality. For even $k$, only the active radii are needed.

**Collective relevance.** For odd $k$, any single additional observation of strictly larger radius has zero value, since its weight is strictly below $w_0$. Fix any integer $m\ge2$. There is a radius $e\in(r,t_*)$ for which the first strictly valuable number of equal-radius added observations is exactly $m$. Indeed choose $w_0/m\lt w(e)\le w_0/(m-1)$ by the continuous strictly decreasing weight formula. The zero-value criterion then covers all collections of size at most $m-1$, and it fails at size $m$. Thus the minimax reduction from the best-group risk can violate submodularity by an arbitrarily high-order complementarity.

For example, with one radius-$2/5$ observation, the best-group worst target is $t_*=9/20$ and its risk is $81/400$. An additional radius-$43/100$ observation has likelihood ratio $13/12$ on a favorable bit. The best-group margin is a ratio of $11/9$. Since $(13/12)^2\lt 11/9\lt (13/12)^3$, the first two such observations have zero value and the third strictly reduces the risk.

## Appendix C. Grouped computation, acquisition, and local activation

### Notation for this appendix

Use the uncensored scalar model of Appendix A, with \(\tau=1-q\), Bernoulli target mean \(p\), and value \(V=V_{n,q}(e)\). Let \(g\) be the number of distinct source radii \(e^{(1)},\ldots,e^{(g)}\); radius \(e^{(j)}\) occurs \(n_j\) times, so \(n=\sum_{j=1}^g n_j\). The number of count histories is
\[
 M=\prod_{j=1}^g(n_j+1).
\]
The binary payoff is Appendix A, (2.1), and the deterministic policy lift is Appendix A, (2.4). Equations (5)–(7) below are local to this appendix.

### 1. Global computation

#### Symmetry and product corners

For fixed \(p\), the payoff in Appendix A, (2.1) is affine in each individual historical mean. The maximum over the product of intervals is consequently attained on a vertex, allowing either endpoint independently for every source. Let \(e^{(j)}\) be radius \(j\), and put
\[
 l_j(p)=(p-e^{(j)})_+,\qquad u_j(p)=\min(1,p+e^{(j)}).
\]
Permuting observations with equal radii permutes the admissible states; averaging the table over these permutations cannot increase maximal regret. The optimum is therefore attained by a table \(d(k)\), indexed by counts \(0\le k_j\le n_j\), with \(M\) entries. The labelled historical laws with equal radius need not themselves be identical. At every vertex only the number \(b_j\) of times the upper endpoint of radius \(j\) is used matters. The count distribution for this group is the convolution of \(\operatorname{Bin}(b_j,u_j(p))\) and \(\operatorname{Bin}(n_j-b_j,l_j(p))\), with independent counts from distinct groups. Denote by \(P_{b,p}(k)\) their product mass function. This yields exactly \(M\) possible vectors \(b\), allowing duplicates when endpoints coincide. Thus
\[
 V=\min_{0\le d(k)\le1,\ v}\left\{v:\quad v-(p-\tau)_+-(\tau-p)\sum_k P_{b,p}(k)d(k)\ge0\text{ for all }p\in[0,1],b\right\}.
 \tag{5}
\]

#### Exact polynomial certificate

Partition \([0,1]\) at \(\tau,e^{(j)},1-e^{(j)}\), retaining only distinct interior points. On each of the at most \(2g+2\) resulting closed intervals, each constraint in (5) is nonnegativity of a polynomial of degree at most \(N=n+1\). Its coefficients are affine in the unknown table and value. The binomial probabilities are polynomials on each interval, because the clipped endpoints are affine there. The original constraints agree at the shared endpoints.

For clarity, the required univariate positive-polynomial certificate on an interval \([a,b]\) with \(a\lt b\) has the following form. For \(N=2r\), a polynomial of degree at most \(N\) is nonnegative on this interval exactly when it equals
\[
 s_0(p)+(p-a)(b-p)s_1(p),
\]
where the two sums of squares have squared polynomial degrees bounded by \(r\) and \(r-1\), respectively. A negative degree permits only the zero polynomial. For \(N=2r+1\), the form is \((b-p)s_0(p)+(p-a)s_1(p)\), with squared polynomial degrees bounded by \(r\). To verify the assertions, put
\[
 Q(x)=(1+x^2)^N q\bigl((a+b x^2)/(1+x^2)\bigr)
\]
for a nonnegative \(q\) on \([a,b]\). The polynomial \(Q\) is nonnegative on \(\mathbb R\) and has degree at most \(2N\). By real factorization, it is the sum of the squares of the real and imaginary parts of a complex polynomial of degree at most \(N\) (including the zero case). Average the resulting representation at \(x\) and \(-x\) to split each square into squares of the even and odd parts. This gives a sum of squares in \(x^2\) plus \(x^2\) times another sum of squares in \(x^2\), with respective squared polynomial degrees bounded by \(\lfloor N/2\rfloor\) and \(\lfloor(N-1)/2\rfloor\). Substitute \(x^2=(p-a)/(b-p)\) and divide by \((1+x^2)^N\) for \(a\le p\lt b\). Clearing the denominators inside the squares gives the displayed representations, including at \(b\) by continuity. The reverse implications use nonnegative multipliers. This is the classical Markov–Lukács certificate.

A sum of squares of polynomials of degree at most \(r\) equals \(z_r(p)^{\mathsf T}Gz_r(p)\) for a positive semidefinite matrix \(G\), where \(z_r(p)=(1,p,\ldots,p^r)\). The equality follows in both directions by factoring the Gram matrix. Matching coefficients turns (5) into the claimed finite semidefinite program, with at most two matrices of order at most \(\lfloor(n+1)/2\rfloor+1\) for each polynomial constraint. This argument is an exact feasibility equivalence, including polynomials that vanish inside an interval. The finite cube and its attained minimizer ensure attainment with certificate matrices. For rational inputs all coefficients of the semidefinite program are rational. The exact optimum and some optimal table can also be represented by real algebraic numbers, by quantifier elimination applied to the compact decision problem with the polynomial certificates. No bit complexity claim for this exact computation is needed for the approximation below.

#### Finite least-favourable prior

Regard each state \((b,p)\) as an affine payoff \(a_{b,p}\cdot d+c_{b,p}\) on the table cube. The vectors \((a_{b,p},c_{b,p})\) form a compact subset of \(\mathbb R^{M+1}\); its convex hull is compact in finite dimension. Minimax for the bilinear game between the cube and this hull gives a dual optimum. For any fixed optimal table \(d_*\), an optimal dual vector has payoff exactly \(V\) at \(d_*\). Each state has payoff at most \(V\) there. Any convex decomposition of the optimal dual vector therefore uses states in the affine hyperplane \(a\cdot d_*+c=V\). Carathéodory's theorem in that hyperplane gives a decomposition into at most \(M+1\) states. In the originally labelled model, replace each such state by a uniform draw over the assignments of its corners within radius classes. This yields a least-favourable prior for unrestricted labelled tables. Alternatively one may avoid symmetrizing and use at most \(2^n+1\) individually specified independent Bernoulli laws by the same hyperplane argument in the labelled coordinates. The bound \(M+1\) counts states in the reduced experiment, or equivalently permutation orbits of corner states in the labelled experiment.

#### Linear-programming certificate and complexity

Let \(L=\lceil(n+1)/\epsilon\rceil\), and enforce (5) at the \(L+1\) means \(j/L\). Call the linear-program value \(V_L\) and an optimizing table \(d_L\). For a fixed corner assignment \(b\), each historical mean is 1-Lipschitz in \(p\), even at the clipping points. Couple all corresponding Bernoulli variables using independent common uniforms. The probability of any difference is at most \(n|p-p'|\), so the expectation of a table bounded by one changes by at most that amount. At fixed table expectation, the payoff in Appendix A, (2.1) is 1-Lipschitz in the future mean, and at fixed mean it is 1-Lipschitz in the expectation. The whole expression therefore changes by at most \((n+1)|p-p'|\), uniformly over all tables. In particular
\[
 V_L\le V\le \max_{b,p}R(d_L;p,b)\le V_L+(n+1)/L.
 \tag{6}
\]
This interval is a certificate, and the lift in Appendix A, (2.4), makes \(d_L\) an inventory witness. Coefficients on the grid can be produced by ordinary binomial convolutions using rational arithmetic. Products and sums have bit lengths polynomial in \(n\), the input bit length and \(\log L\), since the factors are rational probabilities with denominators of polynomial bit length. Rational linear programming is polynomial in the explicit problem size. With fixed \(g\), \(M\le(n+1)^g\) is polynomial and so is the entire computation. A dual prior from the grid gives a finite lower certificate. The error bound also applies directly when a feasible table and a grid prior are supplied with an explicit grid optimality gap.

### 2. Pre-observation source selection

Suppose the \(n\) observations are the feasible source pool. Any subset \(S\) in a given finite family \(\mathcal S\) may be purchased before observing data. The family can be defined, for instance, by a known additive budget. The decision maker may use a private random draw of a subset, and nature chooses the laws knowing its distribution but before the subset is revealed. The regret is averaged over the subset draw. Write \(\pi_S\) for the selection probabilities and \(z_{S,k}\) for \(\pi_S\) times the entry of the conditional binary table at subset history \(k\in\{0,1\}^S\). The exact program replaces the table box in (5) by
\[
 \pi_S\ge0,\quad \sum_S\pi_S=1,\quad 0\le z_{S,k}\le\pi_S
\]
and the table expectation by
\[
 \sum_{S\in\mathcal S}\sum_{k\in\{0,1\}^S} \Pr_{b,p}(X_S=k)z_{S,k}.
 \tag{7}
\]
Here the vertices are labelled product corners of the full pool. This handles arbitrary acquisition costs without assuming exchangeability of the selectable sets. Indeed the rearrangement upper bound and Bernoulli lower bound in Appendix A, Theorem 2.1, apply within each selected subset, and averaging before taking the common adversarial supremum gives the same upper bound. Restricting to endpoint Bernoulli laws gives equality for every selection rule. For fixed \(p\), (7) is affine in each historical mean individually, even when different subsets overlap. The same univariate positive-polynomial certificates and the bound (6) apply with the full pool size \(n\). The policy draws \(S\) as prescribed, takes the observations available in \(S\), and uses the lift in Appendix A, (2.4), with \(z_{S,k}/\pi_S\) on subsets of positive selection probability. The computation can be exponential in the number of sources, and does not address data-dependent acquisition.

For deterministic selection under a budget, the value of any subset depends only on its count profile by radii. For each of the at most \(M\) possible profiles, taking the cheapest observations within each radius class determines feasibility. Minimizing the computed values over feasible profiles gives the exact deterministic optimum using (5), or an additive fully polynomial algorithm at fixed \(g\) using (6). A certified interval for the best budget-feasible value follows by taking the minimum of the respective lower bounds and of the respective upper bounds. Selection can always ignore a purchased source, so a decrease in its known radius or the availability of an extra observation cannot increase the optimized regret. None of the conclusions assumes the old local activation geometry.

#### A strict gain from randomized acquisition

**Proposition 3.** Under symmetric costs, suppose one source of radius zero costs three, three sources of common radius \(9/125\) cost one each, and the budget is three. The best deterministic choice of a subset has minimax regret \(1/16\). A fair private draw between the precise source and the three less precise sources attains worst-case regret at most \(155619873/2500000000\lt 1/16\).

For the precise source, using its binary observation for the binary inventory gives worst-case regret \(g_1(t)=t(1/2-t)\) at future mean \(1/2+t\), \(0\le t\le1/2\). Reflection gives the same risk on the other half of the range. An equal prior at \(t=1/4\) and its reflected state has this rule as a Bayes rule and gives risk \(1/16\), which also equals the maximum of \(g_1\). For the three less precise sources, put \(r=9/125\). Their majority has high-state worst regret
\[
 g_3(t)=t[1/2-3(t-r)/2+2(t-r)^3],\qquad 0\le t\le1/2.
\]
Indeed the monotone rule is worst at the three means \(1/2+t-r\), which are in \([0,1]\) here. The equal prior at \(t=21/100\) and its reflected state, with the respective means \(1/2\pm(t-r)\) for all three historical sources, has majority as a Bayes rule. It gives risk \(g_3(21/100)=391461189/6250000000>1/16\). A smaller subset of these three cannot have strictly smaller minimax regret than the complete three-source subset, since the larger subset can implement every rule for the smaller one. The budget excludes buying the precise source with another source, so the optimum deterministic selection value is \(1/16\).

The proposed private mixture uses the precise bit when the precise source is drawn, and majority when all three less precise sources are drawn. On binary laws its worst-case risk is \(\max_{0\le t\le1/2} h(t)\) with \(h=(g_1+g_3)/2\), since the lower corners of all four means are simultaneously attainable in a high state and reflection treats a low state. By Appendix A, (2.4), and (7) of this appendix, the same value holds on the entire ambiguity class. On this interval
\[
 2h''(t)=-5+12[2t^2-3rt+r^2]\lt 0.
\]
The quadratic in brackets is convex, and its value at either endpoint is less than \(5/12\). Let \(s=23/100\). Direct substitution gives \(h(s)=777527397/12500000000\) and \(h'(s)=1324/7812500>0\). By concavity,
\[
 h(t)\le h(s)+h'(s)(t-s)\le h(s)+h'(s)(1/2-s)
 =155619873/2500000000\lt 1/16.
\]
The strict improvement concerns the subset draw itself. The lower bound for every fixed subset already permits arbitrary randomization in the subsequent inventory decision.

### 3. Relation to earlier work

Besbes, Ma and Mouchtaki give a Bernoulli reduction for the evaluation of separable policies in the contextual, Kolmogorov model (Proposition 1) and a one-dimensional line search for monotone separable policies (Proposition 2 and Theorem 1). Their class includes weighted empirical risk minimization. Here the statement optimizes over all measurable policies. The extension in Appendix A, (2.4), is an area rearrangement of a binary decision curve; it does not require that the curve already defines the survival of an action. For instance the binary table that outputs one exactly when its two bits differ gives the inventory \(a_d(x)=|x_1-x_2|\). For deterministic draws \((1/2,3/5)\) and \((9/20,1)\), both marginal cumulative distributions are zero at \(2/5\), while the inventory is below that threshold for the first data pair and above it for the second. Thus this extension yields tables with a nonseparable inventory law in the sense of their Definition 3. Their separate *Beyond IID* work bounds the asymptotic minimax regret as a function of a common radius for Kolmogorov and Wasserstein ambiguity (Proposition 5). Our finite-sample characterization addresses arbitrary specified Kolmogorov radii. [Besbes, Ma and Mouchtaki, Management Science](https://doi.org/10.1287/mnsc.2023.02068) [Beyond IID, Management Science](https://doi.org/10.1287/mnsc.2022.03448)

Besbes and Mouchtaki obtain an unrestricted minimax policy for the iid model under relative expected regret, by reducing to mixtures of order statistics (Theorem 3). Their structure uses exchangeability and the common law. The present characterization allows heterogeneous training laws, uses absolute expected regret on the bounded interval, and describes the entire table sufficient class, exact worst-case constraints and finite-sample algorithms. These conclusions address a different sample model from the iid result. [Besbes and Mouchtaki, Management Science](https://doi.org/10.1287/mnsc.2023.4725)

The grouped computation and acquisition results retained here are consequences of the unrestricted scalar reduction proved in Appendix A. Symmetrization and the polynomial certificate use established optimization tools. The local source-activation analysis in Section 4 of this appendix supplies closed forms and comparative statics within its stated range. Those formulas are sharper there than the general numerical characterization, which does not identify compact closed-form radii partitions or require a globally optimal weighted-majority policy.

### 4. Local exact source-activation laws

The following analysis retains the fixed best-group activation results for symmetric costs, including the heterogeneous local alternatives and their sharp second-order expansions.

#### 4.1. Setup and results

Historical demands are independent and take values in \([0,1]\). The \(i\)th law lies within a known Kolmogorov radius of the future-demand law. The regret benchmark is the optimal fixed inventory for the future distribution, with loss \(|a-y|/2\). Consider \(k\) best observations of common radius \(r\) and a collection of additional, less accurate observations. Write \(M_k\) for the success probability of fair-tie majority, \(D_k=M'_k(1/2)\), and assume \(0\le r \lt  1/(2D_k)\). Write
\[
 g(t)=t[1-M_k(1/2+t-r)],\qquad t\in[r,1/2].
\]
Its unique maximizer \(t_*\) is interior, satisfies \(t_*>r\), and \(g''(t_*) \lt  0\). We study the regret improvement when the additional observations are just accurate enough to matter.

**Theorem.**

- For odd \(k\), take a fixed number \(m\ge2\) of added observations of individual radii \(\mathbf e=(e_1,\ldots,e_m)\). Let \(w(y)=\log[(1+2y)/(1-2y)]\) for \(|y| \lt  1/2\), and define near \(t_*\)
\[
 L(t,\mathbf e)=\sum_{j=1}^m w((t-e_j)_+)-w(t-r).
\]
At any critical vector \(\mathbf e_c\) with all radii strictly above \(r\) and \(L(t_*,\mathbf e_c)=0\), there is a neighborhood in which the exact minimax value is \(g(t_{\mathbf e})\) whenever \(L(t_*,\mathbf e)>0\). Here \(t_{\mathbf e} \lt  t_*\) is the nearby unique root \(L(t_{\mathbf e},\mathbf e)=0\). This includes radii crossing \(t_{\mathbf e}\) and becoming informative.
- For even \(k\) and any nonempty collection of additional radii, write \(e\) for their smallest radius. For all \(e \lt  t_*\) sufficiently close to \(t_*\), the exact minimax regret is \(g(e)\), uniformly over the other added radii and their number.

In the first case, \(g(t_*)-g(t_{\mathbf e})\sim -g''(t_*)(t_*-t_{\mathbf e})^2/2\) as \(\mathbf e\to\mathbf e_c\) on the active side. This is uniformly of order \(L(t_*,\mathbf e)^2\), even on nonsmooth pieces of the critical surface. For example, for \(m\) common added radii \(e\) approaching their common critical radius \(e_c\) from below, the precise asymptotic is
\[
 -\frac{g''(t_*)}{2}
 \left(\frac{m w'(t_*-e_c)}
 {m w'(t_*-e_c)-w'(t_*-r)}\right)^2(e_c-e)^2 .
\]
In the second case the decrease is asymptotic to \(-g''(t_*)(t_*-e)^2/2\). Already at these simple one-parameter boundaries the fixed-pair Bayes improvement can be linear, of greater order than the minimax improvement.

#### 4.2. Reduction and a local comparison principle

For Bernoulli future means \(p=1/2+t\) and \(p=1/2-t\), the regret of a possibly randomized binary decision is \(t\) times its probability of choosing the wrong inventory. A monotone reflection-symmetric binary decision table \(d\) has worst high-mean risk
\[
 G_d(t)=t[1-\mathbb E_{\theta(t)}d],\qquad
 \theta_i(t)=\max(0,1/2+t-e_i),
\]
by the common-uniform coupling for the independent inputs. Reflection treats the low-mean case. Such a table lifts to arbitrary demand distributions by applying it to the thresholded observations \(\mathbf 1\{X_i>s\}\). As a function of \(s\) the table gives a nonincreasing right-continuous survival function of the inventory on \([0,1]\). Integrating the threshold errors bounds its regret by \(\sup_t G_d(t)\); the conditional mean inventory weakly improves the loss by convexity. Conversely any Bayes lower bound obtained from admissible paired Bernoulli histories is a lower bound for all policies, since their conditional mean actions on binary data form an arbitrary table.

The best-group fair majority table \(d_0\) has \(G_{d_0}(t)=g(t)\) for \(t\ge r\) and a strict uniform gap away from any sufficiently small neighborhood of \(t_*\). To verify this property, for \(t\le r\) the majority derivative is at most \(D_k\), so \(G_{d_0}(t)\le(r-y)(1/2+D_k y)\le r/2\) for \(y=r-t\). For \(t\ge r\), the majority miss probability at offset \(y=t-r\) is \(S(y)=\int_y^{1/2} f(v)dv\), where \(f(v)=D_k(1-4v^2)^{(\ell-1)/2}\) and \(\ell\) is the largest odd integer at most \(k\). Pairing neighboring binomial masses gives the same statistic for a fair tie with even \(k\) as for \(k-1\) bits. Log concavity of \(f\) makes \(f/S\) increasing, because each \(f(y+v)/f(y)\) decreases as its domain of integration shrinks. Thus \(1/t-f(t-r)/S(t-r)\), the logarithmic derivative of \(g\), decreases with derivative at most \(-1/t^2\). Its sign changes from positive at \(r\) (from the right when \(r=0\)) to negative near \(1/2\). For the latter, \(S(y)\le(1/2-y)f(y)\), giving negative sign at \(1/2\) for \(r>0\), and \(g(1/2)=0\) for \(r=0\). These facts prove the assertions about \(t_*\). They also give the useful estimate
\[
 t_*-r\le 1/4-r/2
\]
from \(1/t_*=f(t_*-r)/S(t_*-r)\ge1/(1/2-t_*+r)\).

Let \(d_1\) be a monotone reflection-symmetric table, and suppose in a fixed neighborhood of \(t_*\) its advantage \(Q_e(t)=g(t)-G_{d_1}(t)\) is twice differentiable with uniformly bounded second derivative for \(e\) near the activation boundary. Suppose there are \(t_e \lt  t_*\), \(t_e\to t_*\), such that \(Q_e(t_e)=0\), \(Q_e'(t_e)\) stays bounded away from zero on the positive side, and the baseline \(d_0\) is Bayes for an admissible symmetric Bernoulli pair at \(t_e\) with risk \(g(t_e)\). Set
\[
 \lambda_e=\frac{g'(t_e)}{Q_e'(t_e)} .
\]
This lies in \((0,1)\) near the boundary and tends to zero. The mixed table \((1-\lambda_e)d_0+\lambda_e d_1\) has risk \(g(t)-\lambda_e Q_e(t)\) locally. Its derivative vanishes at \(t_e\), and its second derivative is strictly negative in a sufficiently small fixed neighborhood of \(t_*\). Outside this neighborhood \(G_{d_0}\) has a strict gap and \(G_{d_1}\) is bounded by \(1/2\), so the mixture has smaller risk there for sufficiently small \(\lambda_e\). Its maximal risk is exactly \(g(t_e)\). The admissible Bayes pair matches this upper bound. This principle keeps the point of worst risk at the activation threshold as its location varies with the radius.

#### 4.3. Odd best-group size

At \(\mathbf e_c\), at least two added radii are strictly below \(t_*\). Indeed each radius is above \(r\), so any one extra weight is strictly less than \(w(t_*-r)>0\). These two radii remain strictly below \(t\) in a common fixed neighborhood of \((t_*,\mathbf e_c)\). The bound \(t_*-r\le1/4-r/2\) gives \(w'(t_*-r)\le16/3\), whereas the two selected active terms have sum of derivatives at least 8. Shrinking the neighborhood, \(L(\cdot,\mathbf e)\) is absolutely continuous with derivative almost everywhere bounded above and bounded below by a positive constant. The remaining terms are Lipschitz and nondecreasing in \(t\), including where a positive part turns on. The intermediate value theorem gives a nearby unique root \(t_{\mathbf e}\) for \(\mathbf e\) close to \(\mathbf e_c\). On the active side \(t_{\mathbf e} \lt  t_*\), and \(t_*-t_{\mathbf e}\) is comparable to \(L(t_*,\mathbf e)\) by the derivative bounds.

At the root take the equal-prior pair with symmetric means \(1/2\pm(t_{\mathbf e}-r)\) in the best group and \(1/2\pm(t_{\mathbf e}-e_j)_+\) for the added observations. These are admissible. The log likelihood is \(w(t_{\mathbf e}-r)\) times the best group's signed sum plus the sum of each positive added weight times its signed vote. At equality of the total added weight and the minimum best-group margin, the additional votes cannot reverse a strict best-group majority. Thus \(d_0\) is Bayes, with risk \(g(t_{\mathbf e})\).

Let \(S=\{j:e_j \lt  t_{\mathbf e}\}\), including the permanently positive pair. Let \(A\) mean best margin \(+1\) and every vote in \(S\) zero, and let \(\bar A\) be its reflection. Define \(d_1\) by reversing \(d_0\) on \(A,\bar A\) and ignoring the extra inputs outside \(S\). This changes a positive majority to zero only on a pattern with no positive selected added vote, and changes a negative majority to one only on a pattern with all selected added votes positive. Raising a coordinate cannot move a positive decision to a negative one: an increased best-group vote that flips a negative majority with action one to a positive majority retains all selected added votes positive, while a positive majority reduced to zero occurs at the lowest selected added votes and smallest positive best-group margin. The table is therefore monotone as well as reflection-symmetric.

In a fixed neighborhood of \(t_*\) where the best-group and selected Bernoulli lower corners are interior, put
\[
 L_S(t,\mathbf e)=\sum_{j\in S}w(t-e_j)-w(t-r).
\]
The signed logit is well defined even if \(t\) is below a selected radius. The probability ratio at the actual lower corner is \(\Pr_{\theta(t)}(A)/\Pr_{\theta(t)}(\bar A)=\exp[-L_S(t,\mathbf e)]\). Thus
\[
 Q_{\mathbf e}(t)=t \Pr_{\theta(t)}(\bar A)[1-\exp(-L_S(t,\mathbf e))].
\]
At the root \(L_S(t_{\mathbf e},\mathbf e)=0\), and \(L_S'\) includes the two permanently active terms. Consequently \(Q_{\mathbf e}'(t_{\mathbf e})\) is positive and bounded away from zero. The finite number of possible subsets \(S\), and the uniformly interior Bernoulli probabilities, bound the second derivatives of \(Q_{\mathbf e}\) on the common neighborhood. The fact that \(S\) can change with \(\mathbf e\) is harmless since \(d_1\) is fixed for each experiment throughout the maximization over \(t\). The local comparison principle proves the exact minimax value including at newly informative radii.

Taylor expansion in \(t_{\mathbf e}\) gives the universal quadratic expression. In the common-radius example all added radii are active at the critical point and the root is smooth, with derivative in \(e\) equal to \(m w'(t_*-e_c)/[m w'(t_*-e_c)-w'(t_*-r)]\). The fixed-\(t_*\) log-likelihood ordering in this example changes only on \(A,\bar A\) near the threshold. Its Bayes gain equals \(Q_{\mathbf e}(t_*)\), of linear order by the nonzero first derivative of \(L_S(t_*,\mathbf e)\).

#### 4.4. Even best-group size

Select one added observation of radius \(e\). The table \(d_1\) uses the best-group majority but takes this added vote at a best-group tie; all other added observations are ignored. This table is monotone and reflection-symmetric. At \(t=e>r\), set the best-group means to \(1/2\pm(e-r)\) in the two states, and set every added mean to \(1/2\) in both states. This is an admissible pair since all added radii are at least \(e\). The old \(d_0\) is Bayes and has risk \(g(e)\). Locally the lower-corner mean of the selected added bit is \(1/2+t-e\); hence
\[
 Q_e(t)=t\,\Pr_{1/2+t-r}(\text{best tie})\,(t-e).
\]
Its derivative at \(t=e\) is positive and stays away from zero as \(e\to t_*\). The bounds for the local principle involve only the selected observation and the best group. Thus the exact value is \(g(e)\) independently of the other added radii and their number. The one-added-observation Bayes improvement at \(t_*\) is linear in \(t_*-e\); with more added observations the full experiment's fixed-pair Bayes improvement is at least that amount. If the other added radii are fixed at or above \(t_*\), they convey no further information at that pair and the fixed-pair improvement is exactly the one given by this formula.

#### 4.5. Relation to published work

The contextual newsvendor analysis of Besbes, Ma and Mouchtaki supplies the Kolmogorov learning model and the binary-corner ideas for monotone separable policies. Stoye treats limited experiment validity and gives the common-radius majority baseline. The previous discrete complementarity theorem compared a single fixed worst-case pair with the best-group baseline and gave upper and lower bounds of different orders on strict improvement. This analysis proves that the minimax improvement is second order near activation and determines its exact constant by moving the least favorable pair. The Gaussian limited-identification source-selection results address a different experiment and do not give the finite vote-boundary law here, which also allows the set of informative radii to change on the critical surface. [Besbes, Ma and Mouchtaki](https://doi.org/10.1287/mnsc.2023.02068) [Stoye](https://doi.org/10.1016/j.jeconom.2011.06.012) [Montiel Olea, Qiu and Stoye](https://doi.org/10.1093/restud/rdag015)

### 5. Exact optimum in the randomized-acquisition example

Use symmetric marginal costs, a perfect source costing the whole budget of three and three sources of radius \(r=9/125\) costing one each. At future mean \(1/2+t\), the perfect-bit and cheap-majority worst regrets are
\[
 g_1(t)=t(1/2-t),\qquad g_3(t)=t[1/2-3(t-r)/2+2(t-r)^3].
\]
The left and right endpoints of \((231/1000,6/25)\) give strictly positive and then negative values of \((g_3-g_1)/t=-t/2+3r/2+2(t-r)^3\). The derivative is \(-1/2+6(t-r)^2\lt 0\) throughout the interval. Let \(t_\times\) be its unique zero there. Let the precise source be drawn with private probability
\[
 \lambda_* = \frac{-g_3'(t_\times)}{g_1'(t_\times)-g_3'(t_\times)}.
\]
Then the exact randomized acquisition value is \(t_\times(1/2-t_\times)\), and this mixture of the two listed Bayes rules attains it. The exact improvement over deterministic acquisition is \((1/4-t_\times)^2\).

Indeed, \(g_1'(t_\times)>0\) and \(g_1'(t_\times)+g_3'(t_\times)\lt 0\). To see the second inequality, the sum of the derivatives is strictly decreasing on \([0,1/2]\), because its derivative is \(-5+12(2t^2-3rt+r^2)\) and that convex quadratic expression is strictly negative at both endpoints. The derivative sum at \(231/1000\) is \(-490147/125000000\). Thus \(1/2\lt \lambda_*\lt 1\). By the same inequality and \(g_1''=-2\), the mixture \(\lambda_*g_1+(1-\lambda_*)g_3\) is strictly concave on \([0,1/2]\), has stationary point \(t_\times\), and attains its maximum there. The one-bit and majority rules are monotone, so the same four simultaneous lower Bernoulli means yield the mixture's worst-case risk. Reflection gives the other half of the range. The policy lift in the manuscript applies to all admissible demand laws.

For the reverse inequality fix the two future means \(1/2\pm t_\times\) with equal prior and use means \(1/2\pm(t_\times-r)\) for the three cheap inputs, and \(1/2\pm t_\times\) for the precise input, with matched signs. These Bernoulli histories are admissible. The Bayes risk on the precise source is \(g_1(t_\times)\), and the Bayes risk with all three cheap samples is \(g_3(t_\times)\), equal at the crossing. Smaller cheap subsets weakly increase Bayes risk. Consequently the very same prior lower-bounds every feasible subset and every private pre-data mixture by the common crossing value. This proves exactness. Numerically \(t_\times\) is about \(0.23255513\), \(\lambda_*\) about \(0.56555514\), and the optimal randomized value about \(0.06219568\). These numerical approximations are unnecessary for the proof.

## References for the scalar foundations

- **[BMM26]** O. Besbes, W. Ma and O. Mouchtaki. *From Contextual Data to Newsvendor Decisions: On the Actual Performance of Data-Driven Algorithms*. Management Science, published online 14 May 2026. DOI: [10.1287/mnsc.2023.02068](https://doi.org/10.1287/mnsc.2023.02068). [Author manuscript](https://willma353.github.io/papers/contextual_newsvendor.pdf), revised 21 September 2025; arXiv:2302.08424v5, uploaded 10 October 2025.
- **[BM23]** O. Besbes and O. Mouchtaki. *How Big Should Your Data Really Be? Data-Driven Newsvendor: Learning One Sample at a Time*. Management Science 69(10), 5848–5865, 2023. DOI: [10.1287/mnsc.2023.4725](https://doi.org/10.1287/mnsc.2023.4725). [arXiv:2107.02742v3](https://arxiv.org/abs/2107.02742v3).
- **[BMM25]** O. Besbes, W. Ma and O. Mouchtaki. *Beyond IID: Data-Driven Decision Making in Heterogeneous Environments*. Management Science 71(12), 10538–10555, 2025. DOI: [10.1287/mnsc.2022.03448](https://doi.org/10.1287/mnsc.2022.03448). [Author manuscript](https://willma353.github.io/papers/beyond_iid.pdf), revised 31 December 2024.
- **[LOZ06]** J. Langford, R. Oliveira and B. Zadrozny. *Predicting Conditional Quantiles via Reduction to Classification*. Proceedings of UAI, 2006. [Author manuscript](https://hunch.net/~jl/projects/reductions/median/median_uai.pdf). [arXiv:1206.6860](https://arxiv.org/abs/1206.6860), a later archive deposit.
- **[CCGM11]** M. Cardin, M. Couceiro, S. Giove and J.-L. Marichal. *Axiomatizations of Signed Discrete Choquet Integrals*. International Journal of Uncertainty, Fuzziness and Knowledge-Based Systems 19(2), 193–199, 2011. DOI: [10.1142/S0218488511006964](https://doi.org/10.1142/S0218488511006964). [arXiv:1007.0711](https://arxiv.org/abs/1007.0711).
- **[Bach13]** F. Bach. *Learning with Submodular Functions: A Convex Optimization Perspective*. Foundations and Trends in Machine Learning 6(2–3), 145–373, 2013. DOI: [10.1561/2200000039](https://doi.org/10.1561/2200000039). [arXiv:1111.6453](https://arxiv.org/abs/1111.6453).
- **[BR26]** O. Besbes and A. Rieger. *Beyond Expected Profit: How Risk Aversion Alters Learning in the Data-Driven Newsvendor*. arXiv:2611.04310v1, 3 November 2026. [Official record](https://arxiv.org/abs/2611.04310). Only the abstract and bibliographic metadata were available for this source; no theorem-level comparison relies on it.

- **[Stoye12]** J. Stoye. *Minimax Regret Treatment Choice with Covariates or with Limited Validity of Experiments*. Journal of Econometrics 166(1), 138–156, 2012. DOI: [10.1016/j.jeconom.2011.06.012](https://doi.org/10.1016/j.jeconom.2011.06.012). [Author manuscript](https://stoye.economics.cornell.edu/docs/CeMMAP-Stoye.pdf), revised 25 April 2011.

- **[MQS26]** J. L. Montiel Olea, C. Qiu and J. Stoye. *Decision Theory for Treatment Choice Problems with Partial Identification*. Review of Economic Studies 93(6), 3981–4011, 2026. DOI: [10.1093/restud/rdag015](https://doi.org/10.1093/restud/rdag015). [Journal-hosted manuscript](https://www.restud.com/wp-content/uploads/2026/02/MS35428manuscript-reference-pdf.pdf), January 2026.


## Additional references

- **[Stanley86]** R. P. Stanley. Two Poset Polytopes. Discrete & Computational Geometry 1, 9–23 (1986). DOI: https://doi.org/10.1007/BF02187680. Author text: https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf.
- **[JMZ22]** A. I. Jordan, A. Mühlemann, and J. F. Ziegel. Characterizing the optimal solutions to the isotonic regression problem for identifiable functionals. Annals of the Institute of Statistical Mathematics 74, 489–514 (2022). DOI: https://doi.org/10.1007/s10463-021-00808-0. Journal text: https://www.ism.ac.jp/editsec/aism/pdf/s10463-021-00808-0.pdf.
- **[KM26]** R. Kumar and O. Mouchtaki. What is the Value of Censored Data? An Exact Analysis for the Data-driven Newsvendor. arXiv:2602.16842, version 2 (2026). Official text: https://arxiv.org/pdf/2602.16842.
- **[HS26]** C. Hssaine and S. R. Sinclair. The Data-Driven Censored Newsvendor Problem. Management Science, Articles in Advance, published online 13 November 2026. DOI: https://doi.org/10.1287/mnsc.2024.09021. Author manuscript: https://arxiv.org/pdf/2412.01763.
- **[BM13]** O. Besbes and A. Muharremoglu. On Implications of Demand Censoring in the Newsvendor Problem. Management Science 59(6), 1407–1424 (2013). DOI: https://doi.org/10.1287/mnsc.1120.1654.

- **[CJQ26]** J. Chen, S. Jin, and H. Qin. The Data Debt of Stockouts: Partial Identification and Minimax-Regret Inventory Control. arXiv:2611.19323, 14 November 2026. [Primary text](https://arxiv.org/abs/2611.19323).

## Technical references for the three-source analysis

**[S1]** Maurice Sion, “On general minimax theorems,” *Pacific Journal of Mathematics* 8 (1958), 171–176. DOI: [https://doi.org/10.2140/pjm.1958.8.171](https://doi.org/10.2140/pjm.1958.8.171). Primary full text: [https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-p.pdf](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-p.pdf). Theorem 3.4 gives the compact quasiconcave–quasiconvex minimax equality used in Part II, (8). The minimax interchange is classical; the new part is the specific entire-segment shape inequality in Part II, (5)–(7), that verifies its hypotheses here.

**[S2]** Omar Besbes, Will Ma, and Omar Mouchtaki, “From Contextual Data to Newsvendor Decisions: On the Actual Performance of Data-Driven Algorithms,” *Management Science*, published online May 14, 2026. DOI and primary publisher page: [https://doi.org/10.1287/mnsc.2023.02068](https://doi.org/10.1287/mnsc.2023.02068). The publisher's abstract explicitly identifies exact worst-case analysis of WERM policies, reducing its distributional adversary to a line search. Part II, Theorem 1, chooses a globally optimal policy over the full measurable class for three arbitrary source radii; it relies on the preserved manuscript for the full-policy reduction. This note does not reclassify WERM analysis itself as new.

**[S3]** Jörg Stoye, “Minimax regret treatment choice with covariates or with limited validity of experiments,” *Journal of Econometrics* 166 (2012), 138–156. DOI: [https://doi.org/10.1016/j.jeconom.2011.06.012](https://doi.org/10.1016/j.jeconom.2011.06.012). Author-hosted full text: [https://stoye.economics.cornell.edu/docs/CeMMAP-Stoye.pdf](https://stoye.economics.cornell.edu/docs/CeMMAP-Stoye.pdf). This is a primary source for finite-sample robust treatment decisions, homogeneous validity perturbations, and local robustness. The present increment is the complete heterogeneous three-source policy/value description and its continuation margin, not the general least-favorable-pair method or homogeneous saturation phenomenon.

**[S4]** Saugata Basu, Richard Pollack, and Marie-Françoise Roy, *Algorithms in Real Algebraic Geometry*, second edition, Springer, 2006. DOI: [https://doi.org/10.1007/3-540-33099-2](https://doi.org/10.1007/3-540-33099-2). Author-hosted text: [https://perso.univ-rennes1.fr/marie-francoise.roy/bpr-ed2-posted3.pdf](https://perso.univ-rennes1.fr/marie-francoise.roy/bpr-ed2-posted3.pdf). Chapters 8–10 develop the classical arithmetic, real-root isolation, and sign-determination tools used in the fixed-degree computational consequence.
