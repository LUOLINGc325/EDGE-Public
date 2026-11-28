# Sharp exact-calibration costs, similar tests, and compensation budgets for finite composite hypotheses

**27 November 2026.** Appendix C gives the background countable-alphabet exact-martingale theorem and its complete proof. Those background results are not included in the present contribution claim.

## Abstract

We study the cost of imposing exact null calibration on e-variables and randomized tests for a finite composite hypothesis. For a finite experiment, we characterize the smallest factor that permits every ordinary e-variable to be dominated by an exact one. Its logarithm equals the largest alternative-specific loss in optimal logarithmic growth. We also characterize exactly the smallest uniform factor for converting every level-\(\alpha\) test into an exact similar test on the same observations and at the same level. Both constants admit finite signed-span certificates and bounded linear programming constructions, with exact empirical-type compression for iid finite-alphabet experiments.

For distinct mutually equivalent null laws with bounded log likelihood ratios, we prove that the optimal conversion factor for tests of level \(\alpha_n=\alpha_0e^{-n\rho}\), \(0\lt \alpha_0\lt 1\), approaches one with exponential rate
\[
C(\rho)=\min_i\sup_{R:D(R\Vert P_i)\le\rho}
       \min_{j\ne i}E_R\log\frac{dP_i}{dP_j}.
\]
The resulting exact similar test preserves a \(1-o(1)\) fraction of the input test's power simultaneously under every alternative, including non-iid or sample-size-dependent alternatives. The rate is sharp for uniform pointwise conversion. The same curve is the sharp exponent for exact e-variable repair when its added nonnegative compensation is bounded by \(He^{n\rho}\), with fixed \(H>1\); the converse already uses bounded input e-variables. At zero budget or fixed significance level the rate is the smallest directed pairwise relative entropy. The unrestricted correction rate is a likelihood-range variational quantity, with two-sided exponential bounds on finite alphabets and an exact two-null formula. The matrix correction mechanism has a direct predecessor in matrix majorization. The quantitative claims concern its optimal uniform costs and matching resource law. All testing statements use the same sample size and significance level; block exactness is distinguished from exact martingales in the raw observation filtration.

## Plain-language summary and proof guide

A valid statistical test must keep its false-rejection probability below a specified level under every allowed null distribution. An exact similar test uses exactly that level under each null distribution. Requiring this equality can restrict the available tests. We ask how much of any supplied test's power can always be retained when imposing exact similarity, using the same observations and the same significance level.

For a fixed finite family of distinguishable null distributions satisfying the stated likelihood assumptions, the answer is a sharp uniform conversion factor. The converted randomized test retains a prescribed fraction of the original rejection probability at every data outcome. Therefore one converted test gives the same fractional power guarantee under every alternative distribution. The loss tends to zero exponentially, and the manuscript identifies the optimal exponent for both fixed and exponentially decreasing significance levels. Finite experiments also have exact optimization formulas and checkable certificates.

The proof separates construction from necessity. For construction, likelihood events distinguish the null distributions; a small matrix correction enforces all expectation equalities. When the output must be a test, the correction is allocated within its unused rejection probability so that the output remains between zero and one. For necessity, any proposed correction defines a probability density. Its peak bounds its relative entropy, which forces a minimum residual calibration cost. Matching these two arguments gives the sharp rate. The result concerns a fixed finite null family and randomized tests; it does not assert common exactness at every intermediate raw observation time or uniformity as null distributions merge.

## 1. Introduction and contribution boundary

Let \(P_1,\ldots,P_m\) be null distributions. An ordinary e-variable \(e\) obeys \(e\ge0\) and \(E_{P_i}e\le1\) for every \(i\). An exact e-variable obeys equality for every \(i\). The exact class may be much smaller. A specified alternative can consequently lose logarithmic growth when exactness is imposed, and the difference is especially relevant when one needs a statistic that remains calibrated under several null laws.

We ask an operational question that keeps the input statistic and the observation experiment fixed: how small can \(K\ge1\) be if **every** ordinary e-variable \(e\) must admit an exact output
\[
f=\frac eK+h,\qquad h\ge0? \tag{1.1}
\]
The output may depend on the input, but the loss factor does not. The lower bound \(f\ge e/K\) holds at each observation, hence simultaneously for every alternative. We also ask how the answer changes when the added correction \(h\), rather than the input or final statistic, is bounded.

Our main statistical application converts an arbitrary randomized level-\(\alpha_n\) test \(\phi\) into an exact similar test \(\psi\) using the same \(n\) observations and the same significance level, with
\[
E_{P_i^n}\psi=\alpha_n\quad(1\le i\le m),\qquad
\psi\ge\phi/\bar J_n. \tag{1.2}
\]
One output then preserves at least \(1/\bar J_n\) of the input's power under every alternative simultaneously, where \(\bar J_n\) is a feasible uniform factor. For \(\alpha_n=\alpha_0e^{-n\rho}\), we identify the sharp exponential rate of the smallest uniform factor \(J_n-1\). This includes fixed-level tests, dependent alternatives, and alternatives varying with \(n\). Sharpness concerns this uniform conversion criterion, not an assertion that each fixed alternative attains the same optimal-power gap.

The finite-experiment theory identifies both the exact e-variable cost and the exact similar-test conversion cost by signed-span certificates. The e-variable cost's logarithm is the worst alternative-specific growth loss. For iid samples, the full tradeoff with the permitted correction peak supplies the rate governing (1.2). A rare-event repair can improve the exponent, but the improvement has a quantifiable compensation cost. The entropy converse already uses uniformly bounded inputs. To obtain a test rather than an unbounded e-variable, the construction allocates only the unused rejection probability \(1-\phi\); this preserves the output bound of one. The new comparison is therefore a direct power-transfer statement as well as an expected-logarithm statement.

Several closely related facts and methods are established. Exact and pivotal e-variable existence, signed-span separation, and batching are developed in [ZRW24]. Numéraire and reverse-information-projection theory provide general static growth duality [LRR25]. Finite-null exact-and-pivotal first-order losslessness is established in [HC26] under joint atomlessness; that paper removes the older absolute-continuity assumption. Its exact-and-pivotal requirement is stronger than the exactness imposed here, while its fixed-alternative first-order conclusion is different from our uniform input-preserving repair problem.

Most directly, the classifier-to-near-identity-matrix construction and inverse-matrix correction occur in [FFHT24, Lemma 12, equations (34)–(36)], with exponential classification control. We use that mechanism and do not claim it as new. The likelihood-geometric quantities below also belong to an established family of tropical and maximal likelihood divergences; see [FFHT24, equations (37)–(44)]. Our quantitative claim concerns the *optimal uniform repair task* and its matching lower bounds, rather than the invention of these variational ingredients. The positive-signed-span versus convex-hull distinction has further precedents in joint irreducibility and mixture-residue theory [KBS19].

The budget in (1.1) differs from an upper bound on the final e-variable optimized for a specified alternative, as studied in [SR26]. Related testing and postselection exponents already give operational meanings to relative-entropy and maximal-likelihood tradeoffs [MSW22, RLW24]. Those precedents must be distinguished from the uniform requirement over every input \(e\), exact expectation under every member of the same finite null family, and a bound specifically on the added nonnegative correction.

The background result in Appendix C concerns exact martingales in the raw observation filtration on a countable alphabet. General universal growth and expected stopping-time comparisons have strong precedents in [WSJ26, R26]; they are not part of the new claim here. The present block results do not enlarge the exact-martingale class of that appendix by changing its filtration silently.

Similarity is a classical restriction in testing with nuisance parameters, and its possible power cost motivates our bounded-test problem. Elliott, Müller, and Watson [EMW15, §1] explain that imposing similarity can exclude powerful procedures; their general method optimizes a specified weighted-average-power criterion using approximate least-favorable distributions. The published abstract and accessible introduction of Montiel Olea [MO20] describe a characterization of admissibility within the similar-test class through weighted-average-power optimization; its full theorem proofs were not inspected here. Our fixed finite null family permits a different comparison: convert every supplied valid test, retain one output for all alternatives, and identify the exact uniform loss and its asymptotic rate. The result does not extend to an unrestricted or growing nuisance-parameter space.

## 2. The sharp finite-experiment cost

### 2.1. Definitions

Let \(X=\{1,\ldots,d\}\), and let \(P\in\mathbb R_+^{m\times d}\) have the null probability vectors as its rows. Throughout this section assume
\[
\max_iP_i(x)>0\quad\text{for every }x\in X. \tag{2.1}
\]
Atoms impossible under every null are removed. An alternative charging such an atom would have infinite optimal growth in both classes, so a difference of the two growth values would require a separate convention. Distinctness, row independence, and common full support are not required in this section.

Define the compact polytopes
\[
\mathcal E=\{e\in\mathbb R_+^d:Pe\le\mathbf1\},
\qquad
\mathcal F=\{f\in\mathbb R_+^d:Pf=\mathbf1\}. \tag{2.2}
\]
They contain the constant one, and \(e(x)\le1/\max_iP_i(x)\) for \(e\in\mathcal E\). Define also the positive signed span
\[
\mathcal S=\operatorname{span}\{P_1,\ldots,P_m\}\cap\Delta_d
=\{P^\top a\ge0:\ a\in\mathbb R^m,\ \mathbf1^\top a=1\}. \tag{2.3}
\]
The equality follows from \(P\mathbf1=\mathbf1\). Although a signed coefficient vector \(a\) may not be unique, its probability vector \(r=P^\top a\) is the relevant object.

The optimal uniform cost is
\[
K(P)=\inf\left\{K\ge1:
 \forall e\in\mathcal E\ \exists f\in\mathcal F\text{ with }f\ge e/K\right\}.
\tag{2.4}
\]
Every inequality between payoffs is coordinatewise.

### Theorem 2.1. Sharp domination, cone geometry, and covering duality

The infimum in (2.4) is finite and attained, and
\[
\boxed{K(P)=\max_{r\in\mathcal S,\ e\in\mathcal E}r^\top e.} \tag{2.5}
\]
In particular, every \(e\in\mathcal E\) has an exact repair \(f\ge e/K(P)\), and no smaller factor works for the entire class. If
\[
C=P\mathbb R_+^d,\qquad U=C\cap[0,1]^m,
\]
then
\[
\frac1{K(P)}
=\max\{c\in[0,1]:\mathbf1-cU\subset C\}. \tag{2.6}
\]
There is also the covering formula
\[
K(P)=\max_{r\in\mathcal S}
\min_{\substack{\lambda\ge0\\P^\top\lambda\ge r}}
\mathbf1^\top\lambda. \tag{2.7}
\]

#### Proof

Let \(\kappa\) denote the right side of (2.5), which is a finite attained maximum by compactness. It is at least one by taking \(e=\mathbf1\). For an input \(e\), seek \(h\ge0\) with
\[
Ph=\mathbf1-Pe/\kappa. \tag{2.8}
\]
Farkas' lemma says that (2.8) is feasible precisely when
\[
a^\top(\mathbf1-Pe/\kappa)\ge0
\quad\text{whenever }P^\top a\ge0. \tag{2.9}
\]
Put \(s=\mathbf1^\top a=\mathbf1^\top P^\top a\ge0\). If \(s=0\), nonnegativity gives \(P^\top a=0\), and the expression in (2.9) is zero. If \(s>0\), then \(r=P^\top a/s\in\mathcal S\), and the expression is
\[
s\left(1-\frac{r^\top e}{\kappa}\right)\ge0.
\]
Thus \(f=e/\kappa+h\) is exact.

Conversely, every \(r=P^\top a\in\mathcal S\) has \(r^\top f=1\) for every \(f\in\mathcal F\). If \(f\ge e/K\), then \(K\ge r^\top e\). An attaining pair in (2.5) proves that every uniform factor is at least \(\kappa\). This proves (2.5), including attainment.

The image of \(\mathcal E\) under \(P\) is exactly \(U\), and a repair of \(ce\) is equivalent to \(\mathbf1-cPe\in C\). This proves (2.6). For fixed \(r\), strong linear programming duality applied to \(\max\{r^\top e:e\ge0,Pe\le\mathbf1\}\) gives (2.7). Its dual is feasible because a sufficiently large positive null mixture dominates \(r\), and its primal is compact. ∎

Equation (2.8) is an implementable finite linear feasibility problem for an input table \(e\). It remains feasible with any certified upper bound \(K\ge K(P)\) in place of \(\kappa\). The repair depends on the null experiment and the input, but not on an alternative.

### Corollary 2.2. Zero-cost geometry

\[
K(P)=1
\quad\Longleftrightarrow\quad
\mathcal S=\operatorname{conv}\{P_1,\ldots,P_m\}. \tag{2.10}
\]

If the two sets agree, (2.5) gives \(K(P)=1\). Conversely, if \(K(P)=1\), (2.7) supplies, for each \(r\in\mathcal S\), a \(\lambda\ge0\) with \(P^\top\lambda\ge r\) and \(\mathbf1^\top\lambda\le1\). Summing coordinates forces equality throughout and \(\mathbf1^\top\lambda=1\), hence \(r\) is a convex null mixture. This is an e-variable interpretation of the established positive-span geometry associated with joint irreducibility [KBS19], not a new definition of that geometry.

Zeros are allowed in \(\mathcal E\) and \(\mathcal F\). If a strictly positive output is desired, \(f_\epsilon=(1-\epsilon)f+\epsilon\mathbf1\) is exact and satisfies \(f_\epsilon\ge(1-\epsilon)e/K(P)\). The additional logarithmic loss is at most \(-\log(1-\epsilon)\). If the input is already strictly positive, the original repair is strictly positive as well.

### 2.2. The largest alternative-specific growth loss

For \(q\in\Delta_d\), define
\[
G_\le(q)=\max_{e\in\mathcal E}E_q\log e,
\qquad
G_=(q)=\max_{f\in\mathcal F}E_q\log f. \tag{2.11}
\]
Terms with \(q_x=0\) contribute zero; a zero payoff at a point with \(q_x>0\) gives value \(-\infty\). Both maxima are finite, attained, and nonnegative. The standard finite logarithmic dualities are
\[
G_\le(q)=\min_{r\in\operatorname{conv}\{P_i\}}D(q\Vert r),
\qquad
G_=(q)=\min_{r\in\mathcal S}D(q\Vert r). \tag{2.12}
\]
The duality mechanism is background [ZRW24, LRR25]; the comparison of its two classes is the object here.

For completeness, the exact identity in (2.12) follows as follows. For \(r\in\mathcal S\) and \(f\in\mathcal F\), \(E_rf=1\), so Jensen gives \(E_q\log f\le D(q\Vert r)\). Let \(f_*\) be an exact maximizer. It is positive on the support of \(q\). Since the equality-constrained concave program has the strict nonnegative feasible point \(f=\mathbf1\), its multiplier condition gives \(a\in\mathbb R^m\) such that \(r=P^\top a\ge0\) and
\[
r_xf_*(x)=q_x\quad\text{for every }x,
\qquad r_x=q_x/f_*(x)\quad(q_x>0). \tag{2.13}
\]
On coordinates with zero \(q_x\), the objective is constant and complementary slackness gives the first relation. Redundant equalities can be deleted before applying the multiplier condition. Consequently
\[
\mathbf1^\top a=a^\top Pf_*=r^\top f_*=1,
\]
so \(r\in\mathcal S\), and \(D(q\Vert r)=E_q\log f_*\). For the ordinary class, the same argument has nonnegative multipliers and complementary slackness, giving a convex null mixture. This proves both identities, including boundary alternatives.

### Theorem 2.3. Exact worst-alternative logarithmic tax

\[
\boxed{\max_{q\in\Delta_d}\bigl[G_\le(q)-G_=(q)\bigr]=\log K(P).} \tag{2.14}
\]
If \((e_*,r_*)\) attains (2.5), then the maximum in (2.14) is attained at
\[
q_*(x)=\frac{r_*(x)e_*(x)}{K(P)}. \tag{2.15}
\]

#### Proof

The pointwise repair gives \(G_=(q)\ge G_\le(q)-\log K(P)\) for every \(q\). For the reverse inequality, (2.15) is a probability vector supported where \(r_*e_*>0\). By feasibility and (2.12),
\[
\begin{aligned}
G_\le(q_*)-G_=(q_*)
&\ge E_{q_*}\log e_*-D(q_*\Vert r_*)\\
&=\log K(P).
\end{aligned}
\]
This also proves attainment. Equivalently, Gibbs' variational identity evaluates the joint supremum of \(E_q\log e-D(q\Vert r)\) as \(\log(r^\top e)\). No minimax exchange is needed. ∎

The quantifier over \(q\) is over all laws of the finite experiment. Applied to \(n\)-blocks, it includes dependent block alternatives. The extremizer need not be an iid law. The two-null examples in Section 7 have deterministic iid extremizers, for which the distinction disappears.

## 3. Finite certificates and explicit repair

### 3.1. Exact computation, with and without a peak bound

For a finite experiment and \(B\ge1\), define
\[
K(P;B)=\inf\left\{K\ge1:
\forall e\in\mathcal E\ \exists h\in[0,B]^d,
\quad P(e/K+h)=\mathbf1\right\}. \tag{3.1}
\]
The input and final payoff are not capped. Only the correction is bounded. If
\[
Z_B=P[0,B]^d,
\]
then
\[
\frac1{K(P;B)}
=\max\{c\in[0,1]:\mathbf1-cU\subset Z_B\}. \tag{3.2}
\]
The maximum is attained and positive. Indeed, \(M=\max_x1/\max_iP_i(x)\) bounds every input coordinate; taking \(K=M\) and \(h=\mathbf1-e/M\) gives the exact output one and \(0\le h\le1\le B\). Thus \(K(P;B)\lt \infty\) for every finite experiment considered here.

Let \(V\) be the vertex set of \(\mathcal E\). Equation (3.2) is the following finite linear program in a shared variable \(c\) and correction vectors \(h_v\):
\[
\begin{array}{ll}
\text{maximize}&c\\
\text{subject to}&0\le c\le1,\\
&Ph_v=\mathbf1-cPv\quad(v\in V),\\
&0\le h_v\le B\mathbf1\quad(v\in V).
\end{array} \tag{3.3}
\]
The uncapped version deletes the upper bounds on \(h_v\). To see the equivalence, write any \(e\in\mathcal E\) as \(e=\sum_v\theta_vv\) and use \(h=\sum_v\theta_vh_v\). Conversely, a uniform repair must repair every vertex. The equations and inequalities in (3.3), together with a complete vertex list, form an upper certificate; ordinary LP duality gives a matching lower certificate for the capped problem. For the uncapped problem, an attaining pair in (2.5) is a particularly simple lower certificate.

Every vertex \(v\) of \(\mathcal E\) has a support \(S\) of size \(s\le m\), and some \(s\) active null rows \(I\) satisfy
\[
v_S=P_{I,S}^{-1}\mathbf1,\qquad v_{S^c}=0. \tag{3.4}
\]
Indeed, the zero coordinates supply \(d-s\) active independent constraints, and the remaining rank must come from the null rows restricted to \(S\). Thus all vertices occur among at most
\[
\sum_{s=0}^{\min(m,d)}\binom ds\binom ms \tag{3.5}
\]
candidate systems, including the origin. Retain only nonnegative candidates with \(Pv\le\mathbf1\). Rational data permit exact feasibility checks and rational LP certificates. For fixed \(m\), the number of candidates is polynomial in \(d\). No polynomial bound is claimed when \(m\) varies, nor is the bilinear formula (2.5) itself called a single convex program.

For iid nulls on a fixed alphabet of size \(d_0\), words with the same empirical type have the same null probability vector. Replacing a type's repeated word columns by their sum preserves both the moment cone and the bounded-correction moment set \(Z_B\). For the latter assertion, the merged correction coordinate is the average of the original coordinates and remains in \([0,B]\). There are
\[
\binom{n+d_0-1}{d_0-1} \tag{3.6}
\]
types. Consequently, for fixed \(d_0,m\), the sharp uncapped or rationally capped \(n\)-block cost is exactly computable by a polynomial-size type table, vertex enumeration and rational LP, in time polynomial in \(n\) and the rational input bit length. The polynomial degree depends on \(d_0,m\).

An arbitrary input can be repaired using a type-dependent correction once its vector of null expectations is supplied. Computing those expectations may require exponentially many evaluations if the input is an arbitrary word-dependent table or a black-box function. Type-symmetric inputs admit the same compressed representation. No hidden expectation oracle or complexity claim for arbitrary succinct inputs is intended.

### 3.2. A general anchor formula

The following explicit formula applies on a measurable space. Let \(h_1,\ldots,h_m\) be finite nonnegative functions integrable under every null, and put \(B_{ij}=E_{P_i}h_j\). Suppose \(B\) is invertible and \(b=B^{-1}\mathbf1>0\). Define
\[
s_j^+=\sum_i[(B^{-1})_{ji}]_+,
\qquad K_H=\max_j\frac{s_j^+}{b_j}. \tag{3.7}
\]
For an input with \(\mu_i=E_{P_i}e\le1\), set
\[
T_H(e)=\frac e{K_H}+\sum_j
\left[b_j-\frac{(B^{-1}\mu)_j}{K_H}\right]h_j. \tag{3.8}
\]
Since \(\mu\in[0,1]^m\), \((B^{-1}\mu)_j\le s_j^+\le K_Hb_j\). Every correction coefficient is nonnegative, and multiplying its vector by \(B\) shows that all null expectations of (3.8) equal one. Thus \(T_H(e)\ge e/K_H\). The anchors need not be a partition.

A convenient quantitative version is used repeatedly below. Suppose the anchors \(a_i\) have expectation matrix
\[
B_{ij}=E_{P_i}a_j,\qquad B_{ii}=1,\qquad
\eta=\|B-I\|_\infty\lt \frac12, \tag{3.9}
\]
where the matrix norm is maximum absolute row sum. Off-diagonal entries are nonnegative. Set
\[
K_\eta=\frac{1-\eta}{1-2\eta},\qquad
r=\mathbf1-\mu/K_\eta,\qquad v=B^{-1}r. \tag{3.10}
\]
Neumann inversion gives
\[
\|B^{-1}\|_\infty\le\frac1{1-\eta},\qquad
\|B^{-1}r-r\|_\infty\le\frac\eta{1-\eta}\|r\|_\infty.
\]
The coordinates of \(r\) lie between \(\eta/(1-\eta)\) and one, so \(v\ge0\). Hence
\[
f=e/K_\eta+\sum_i v_ia_i \tag{3.11}
\]
is exact, and \(\|v\|_\infty\le1/(1-\eta)\). If the anchor supports are disjoint, its correction satisfies
\[
\left\|\sum_i v_ia_i\right\|_\infty
\le\frac{\max_i\|a_i\|_\infty}{1-\eta}. \tag{3.12}
\]
For \(\eta\le1/4\), \(K_\eta-1\le2\eta\).

The inverse-matrix mechanism is credited to [FFHT24, Lemma 12]. For a partition classifier with error at most \(\epsilon\lt 1/2\) in each row, its stochastic matrix has \(\|I-B\|_\infty\le2\epsilon\), \(B^{-1}\mathbf1=\mathbf1\), and the positive row-mass formula in (3.7) gives \(K_H\le(1-\epsilon)/(1-2\epsilon)\). Our sharp rate uses optimized rare anchors and a matching converse, rather than identifying this classifier estimate with the optimum.

## 4. The unrestricted iid cost has a sharp exponent

In this section, let \(m\ge2\) and let \(P_1,\ldots,P_m\) be pairwise distinct full-support laws on a finite alphabet \(X\) of size \(d\). The family is fixed as \(n\) increases. Write
\[
K_n=K(P_1^n,\ldots,P_m^n),
\]
and define
\[
c_i=\max_{R\in\Delta(X)}\min_{j\ne i}
 E_R\log\frac{P_i(X)}{P_j(X)},\qquad c_* =\min_i c_i. \tag{4.1}
\]
Every \(c_i\) is finite and strictly positive: taking \(R=P_i\) gives the minimum of finitely many positive relative entropies. Equation (4.1) is a finite linear program in \((R,t)\). Finite minimax also gives
\[
c_i=\min_{\lambda\in\Delta([m]\setminus\{i\})}
\max_{x\in X}\log\frac{P_i(x)}{
             \prod_{j\ne i}P_j(x)^{\lambda_j}}. \tag{4.2}
\]
The geometric product in the denominator is not normalized; inserting a normalization would change the quantity. This likelihood geometry is related to the tropical divergence framework of [FFHT24].

### Theorem 4.1. Matching unrestricted loss bounds

There are constants \(A_1,A_2>0\) and an integer \(n_0\), depending only on the fixed null family, such that
\[
A_1e^{-nc_*}\le K_n-1\le A_2e^{-nc_*}
\quad(n\ge n_0). \tag{4.3}
\]
Therefore
\[
\lim_{n\to\infty}-\frac1n\log(K_n-1)
=\lim_{n\to\infty}-\frac1n\log\log K_n=c_*. \tag{4.4}
\]
By Theorem 2.3, \(\log K_n\) is also exactly the worst block-alternative growth gap.

#### Proof: upper bound

Choose an optimizer \(R_i\) in (4.1), and an \(n\)-type \(R_{i,n}\) satisfying \(\|R_{i,n}-R_i\|_1\le2(d-1)/n\). Let
\[
L_i=\max_{x,j\ne i}\left|\log\frac{P_i(x)}{P_j(x)}\right|,
\qquad A_i=2(d-1)L_i.
\]
Then, for every \(j\ne i\),
\[
nE_{R_{i,n}}\log\frac{P_i}{P_j}\ge nc_i-A_i. \tag{4.5}
\]
Let \(A_{i,n}\) be the type class of \(R_{i,n}\), and use the normalized anchor
\[
a_{i,n}=\frac{\mathbf1_{A_{i,n}}}{P_i^n(A_{i,n})}. \tag{4.6}
\]
The multinomial coefficient cancels in a ratio of type probabilities, so the expectation matrix has diagonal one and
\[
(B_n)_{ji}=\frac{P_j^n(A_{i,n})}{P_i^n(A_{i,n})}
\le e^{A_i-nc_i}\quad(j\ne i). \tag{4.7}
\]
Thus \(\eta_n=\|B_n-I\|_\infty\le A e^{-nc_*}\), where \(A=\sum_i e^{A_i}\). For large \(n\), \(\eta_n\le1/4\), and (3.11) yields
\[
K_n-1\le2Ae^{-nc_*}. \tag{4.8}
\]
The required anchor classes are automatically distinct once the off-diagonal bounds are below one: two identical events would give reciprocal cross-ratios whose product is one. The correction lemma itself does not require disjointness for this uncapped bound.

#### Proof: lower bound

Fix \(i\). Every word \(w\in X^n\) has an empirical law feasible in (4.1), hence
\[
\max_{j\ne i}\frac{P_j^n(w)}{P_i^n(w)}\ge e^{-nc_i}. \tag{4.9}
\]
Set
\[
\overline P_{-i,n}=\frac1{m-1}\sum_{j\ne i}P_j^n,
\qquad a=\frac{e^{-nc_i}}{m-1}.
\]
Since \(0\lt a\lt 1\), (4.9) implies that
\[
R_{i,n}=\frac{\overline P_{-i,n}-aP_i^n}{1-a} \tag{4.10}
\]
is a probability law in the signed span. Every exact factor has expectation one under this law.

Use the anchors in (4.6), at an \(n\) with \(\eta_n\le1/4\). Delete row and column \(i\) from \(B_n\), and set
\[
b=B_{-i,-i}^{-1}\mathbf1,
\qquad e_{i,n}=\sum_{j\ne i}b_ja_{j,n}. \tag{4.11}
\]
Neumann inversion gives \(b>0\), \(\|b\|_\infty\le1/(1-\eta_n)\), and
\[
E_{P_j^n}e_{i,n}=1\quad(j\ne i),\qquad
\mu_i=E_{P_i^n}e_{i,n}\le\frac{\eta_n}{1-\eta_n}\le\frac13. \tag{4.12}
\]
Thus this is an ordinary e-variable. Under (4.10),
\[
E_{R_{i,n}}e_{i,n}
=1+\frac{a(1-\mu_i)}{1-a}
\ge1+\frac23a. \tag{4.13}
\]
If an exact \(f\) dominates \(e_{i,n}/K\), integration under \(R_{i,n}\) gives \(K\ge E_{R_{i,n}}e_{i,n}\). Selecting \(i\) with \(c_i=c_*\) gives
\[
K_n-1\ge\frac{2}{3(m-1)}e^{-nc_*}. \tag{4.14}
\]
Together with (4.8), this proves the theorem. ∎

For rational input probabilities, one can enumerate all \(n\)-types and optimize the minimum product likelihood ratio using exact rational comparisons. This yields the same rate without assuming exact solution of an LP with logarithmic coefficients. The unrestricted anchors can have very small null probability and very large amplitude. The next section determines the cost of restricting that amplitude.

## 5. The sharp compensation-budget frontier

### 5.1. Measurable setting and statement

Let \(P_1,\ldots,P_m\), \(m\ge2\), be pairwise distinct, mutually equivalent probability measures on a standard Borel space. Assume that every
\[
\ell_{ij}=\log\frac{dP_i}{dP_j}
\]
is essentially bounded. Choose consistent versions outside a common null set. The null family is fixed. Inputs are nonnegative measurable functions with finite null means, and all pointwise comparisons in this section are almost everywhere for the equivalent nulls. Values on common null sets can be assigned finite versions separately.

For \(H>1\), \(\rho\ge0\), and \(n\ge1\), let
\[
\begin{aligned}
K_n(H,\rho)=\inf\{K\ge1:\ &\forall e\ge0\text{ with }E_{P_i^n}e\le1\ (1\le i\le m),\\
&\exists h\text{ with }0\le h\le He^{n\rho},\\
&E_{P_i^n}(e/K+h)=1\ (1\le i\le m)\}.
\end{aligned} \tag{5.1}
\]
An empty feasible set has infimum \(+\infty\). No attainment of this infimum is needed in the measurable-space theorem. It is finite for all sufficiently large \(n\), as the proof shows; on a finite experiment it is finite and attained for every \(n\) by Section 3.

Define
\[
C_i(\rho)=\sup_{R:D(R\Vert P_i)\le\rho}
             \min_{j\ne i}E_R\ell_{ij},
\qquad C(\rho)=\min_iC_i(\rho). \tag{5.2}
\]
The supremum is over probability laws of finite relative entropy. Bounded log likelihood ratios make the displayed expectations finite. On a finite alphabet this is a convex optimization problem: maximize \(t\) over a relative-entropy ball with the affine inequalities \(t\le E_R\ell_{ij}\).

### Theorem 5.1. Optimal uniform repair under a correction peak

For every fixed \(H>1\) and every \(\rho\ge0\), \(1\lt K_n(H,\rho)\lt \infty\) for all sufficiently large \(n\), and
\[
\boxed{\lim_{n\to\infty}-\frac1n\log\bigl(K_n(H,\rho)-1\bigr)
=C(\rho).} \tag{5.3}
\]
The lower bound remains valid if the quantifier over inputs in (5.1) is restricted to \(0\le e\le A\), for any fixed \(A>1\). Consequently the same exponent holds for that restricted repair problem.

The functions \(C_i\) and \(C\) are positive, bounded, nondecreasing, concave, and continuous on \([0,\infty)\). Their endpoint values satisfy
\[
C(0)=\min_{i\ne j}D(P_i\Vert P_j), \tag{5.4}
\]
and
\[
\lim_{\rho\to\infty}C(\rho)=
\min_i\max_{z\in\operatorname{conv}(\operatorname{ess\,ran}Z_i)}
                       \min_{j\ne i}z_j,
\qquad Z_i=(\ell_{ij})_{j\ne i}. \tag{5.5}
\]
The value in (5.5) is the unrestricted exponent of Appendix A; on a finite alphabet it equals \(c_*\) in (4.1). In the finite-alphabet setting each \(C_i\), and hence \(C\), reaches its unrestricted value at a finite budget. For general measurable spaces finite-budget saturation is not asserted. The endpoint \(H=1\) is excluded.

### 5.2. Regularity of the variational curve

At \(\rho=0\), the only feasible law is \(P_i\), so \(C_i(0)=\min_{j\ne i}D(P_i\Vert P_j)>0\). The objective in (5.2) is concave in \(R\), being a minimum of finitely many affine functionals. Mixtures of feasible laws and convexity of relative entropy prove concavity of \(C_i\) in the budget. Monotonicity and boundedness follow immediately. A finite concave function is continuous at positive budgets. At zero, Pinsker's inequality gives
\[
|E_R\ell_{ij}-E_{P_i}\ell_{ij}|
\le\|\ell_{ij}\|_\infty\sqrt{2D(R\Vert P_i)}, \tag{5.6}
\]
which proves right continuity. A pointwise minimum of finitely many concave nondecreasing functions remains concave and nondecreasing; continuity and positivity are preserved as well.

For (5.5), every expected likelihood vector lies in the compact convex hull of the essential range. Conversely, approximate any point of that hull by a convex combination of finitely many essential-range points. Conditioning \(P_i\) on small positive-probability neighborhoods of these points and mixing the conditional laws approximates that vector. Each such mixture has finite entropy, by convexity and the finite entropies of the conditional laws. This proves convergence to the unrestricted value. On a positive finite alphabet, the unconstrained maximum is attained on the compact simplex, and every law has finite entropy from \(P_i\); this proves finite-budget saturation.

### 5.3. Achievability at a positive budget

Fix \(\rho>0\), and choose \(\epsilon>0\) small enough that \(C(\rho)-2\epsilon>0\). For each \(i\), choose a probability \(R_i\) with
\[
D_i=D(R_i\Vert P_i)\lt \rho,
\qquad \min_{j\ne i}E_{R_i}\ell_{ij}\ge C_i(\rho)-\epsilon. \tag{5.7}
\]
Such strict-budget laws are obtained from approximate optimizers by mixing a sufficiently small amount of \(P_i\). Choose \(\zeta_i>0\) with \(D_i+\zeta_i\lt \rho\). Let \(A_{i,n}\) be the event on which
\[
\frac1n\log\frac{dR_i^n}{dP_i^n}\le D_i+\zeta_i,
\qquad
\frac1n\sum_{t=1}^n\ell_{ij}(X_t)
\ge E_{R_i}\ell_{ij}-\epsilon\quad(j\ne i). \tag{5.8}
\]
The log density in (5.8) is integrable under \(R_i\): finite entropy controls its positive part, and its negative part is always integrable. The strong law therefore gives \(R_i^n(A_{i,n})\to1\). Change of measure yields
\[
P_i^n(A_{i,n})
\ge e^{-n(D_i+\zeta_i)}R_i^n(A_{i,n}). \tag{5.9}
\]
The likelihood conditions also give
\[
\frac{P_j^n(A_{i,n})}{P_i^n(A_{i,n})}
\le e^{-n(C_i(\rho)-2\epsilon)}\quad(j\ne i). \tag{5.10}
\]
The events are pairwise disjoint: simultaneous membership in \(A_{i,n}\) and \(A_{j,n}\) would force both sums of \(\ell_{ij}\) and \(\ell_{ji}=-\ell_{ij}\) to be positive.

Normalize \(a_{i,n}=\mathbf1_{A_{i,n}}/P_i^n(A_{i,n})\). Their matrix satisfies
\[
\eta_n\le(m-1)e^{-n(C(\rho)-2\epsilon)},
\qquad
\max_i\|a_{i,n}\|_\infty
\le2e^{n\max_i(D_i+\zeta_i)} \tag{5.11}
\]
for large \(n\). Equations (3.10)–(3.12) give a repair for every input with \(K-1\le2\eta_n\). Its correction peak is at most
\[
\frac{2e^{n\max_i(D_i+\zeta_i)}}{1-\eta_n}
\le He^{n\rho} \tag{5.12}
\]
for sufficiently large \(n\), because the exponent in the numerator is strictly below \(\rho\). Thus
\[
\liminf_n-\frac1n\log(K_n(H,\rho)-1)\ge C(\rho)-2\epsilon.
\]
Let \(\epsilon\downarrow0\).

For finite alphabets, a deterministic implementation replaces (5.8) by a type class with empirical law approaching \(R_i\). The method-of-types bound
\[
P_i^n(A_{i,n})\ge(n+1)^{-d}
e^{-nD(R_{i,n}\Vert P_i)} \tag{5.13}
\]
and the exact type likelihood ratios give the same construction. The strict budget slack absorbs the polynomial factor. Section 3 separately gives exact finite-sample optimization; this asymptotic construction is not an oracle for integrating arbitrary supplied inputs.

### 5.4. Achievability at zero budget

Let \(d_* =\min_{i\ne j}D(P_i\Vert P_j)>0\), and choose \(0\lt \epsilon\lt d_*/2\). Define
\[
A_{i,n}=\left\{
\frac1n\sum_{t=1}^n\ell_{ij}(X_t)
\ge D(P_i\Vert P_j)-\epsilon\quad(j\ne i)
\right\}. \tag{5.14}
\]
The events are pairwise disjoint, and \(P_i^n(A_{i,n})\to1\) by the strong law. Their normalized anchors satisfy
\[
\eta_n\le(m-1)e^{-n(d_*-\epsilon)},
\qquad \max_i\|a_{i,n}\|_\infty\to1. \tag{5.15}
\]
The correction (3.11) therefore has peak with limsup at most one. Every fixed \(H>1\) bounds that peak for all sufficiently large \(n\), while \(K-1\le2\eta_n\). This proves the upper bound at \(\rho=0\). It does not establish the boundary \(H=1\).

### 5.5. Bounded input witnesses

Use the typical anchors (5.14), and fix an index \(i\). For large \(n\), remove row and column \(i\) from their matrix, and define
\[
b=B_{-i,-i}^{-1}\mathbf1,
\qquad e_{i,n}=\sum_{j\ne i}b_ja_{j,n}. \tag{5.16}
\]
Then
\[
E_{P_j^n}e_{i,n}=1\quad(j\ne i),
\qquad
\mu_{i,n}=E_{P_i^n}e_{i,n}
\le\frac{\eta_n}{1-\eta_n}\longrightarrow0. \tag{5.17}
\]
The Neumann bound ensures \(b>0\), so this is an ordinary e-variable. Since its anchors are disjoint and their normalizations tend to one,
\[
\|e_{i,n}\|_\infty\le
\frac{\max_{j\ne i}\|a_{j,n}\|_\infty}{1-\eta_n}
\longrightarrow1. \tag{5.18}
\]
The norm is also at least one because at least one of its null expectations equals one. Therefore any fixed input cap \(A>1\) eventually admits every witness in (5.16).

### Proposition 5.2. A finite-sample entropy lower certificate

Fix \(i,n\), and an ordinary input \(e\) with
\[
E_{P_j^n}e=1\ (j\ne i),\qquad \mu=E_{P_i^n}e\lt 1.
\]
Suppose a multiplier \(K\ge1\) permits a correction \(0\le h\le B\), where \(B\ge1\). Put \(s_0=1-\mu\), and define
\[
L=s_0\exp\left[-nC_i\left(\frac1n\log\frac B{s_0}\right)\right]. \tag{5.19}
\]
Then \(0\lt L\lt 1\), and every such multiplier satisfies
\[
1-\frac1K\ge L,
\qquad K-1\ge\frac L{1-L}. \tag{5.20}
\]

#### Proof

Let \(\delta=1-1/K\) and \(s=E_{P_i^n}h=1-\mu/K\ge s_0>0\). Exactness gives \(E_{P_j^n}h=\delta\) for every \(j\ne i\). Define
\[
\frac{dR_n}{dP_i^n}=\frac hs.
\]
Since \(h/s\le B/s\),
\[
D(R_n\Vert P_i^n)\le\log(B/s). \tag{5.21}
\]
Let \(\overline R_n\) be the average of the \(n\) coordinate marginals of \(R_n\). Relative-entropy tensorization and convexity give
\[
D(\overline R_n\Vert P_i)
\le\frac1nD(R_n\Vert P_i^n)
\le\frac1n\log(B/s). \tag{5.22}
\]
For a direct proof of the first inequality, test the variational formula for \(D(R_n\Vert P_i^n)\) with \(\sum_{t=1}^n\varphi(X_t)\), where \(\varphi\) is bounded, and then take the supremum in the one-coordinate entropy formula.

By (5.2), some \(j\ne i\) obeys
\[
E_{\overline R_n}\ell_{ij}
\le C_i\left(\frac1n\log(B/s)\right).
\]
Change of measure and Jensen now give
\[
\begin{aligned}
\delta
&=sE_{R_n}\exp\left[-\sum_{t=1}^n\ell_{ij}(X_t)\right]\\
&\ge s\exp[-nE_{\overline R_n}\ell_{ij}]\\
&\ge s\exp\left[-nC_i\left(\frac1n\log(B/s)\right)\right]\\
&\ge s_0\exp\left[-nC_i\left(\frac1n\log(B/s_0)\right)\right]=L.
\end{aligned} \tag{5.23}
\]
The last inequality uses \(s\ge s_0\) and monotonicity of \(C_i\). Positivity of \(C_i\) and \(s_0\le1\) imply \(0\lt L\lt 1\). Rearranging \(1-1/K\ge L\) proves (5.20). ∎

Apply the proposition to (5.16), for which \(s_0\to1\), and set \(B=He^{n\rho}\). The argument of \(C_i\) in (5.19) tends to \(\rho\). Continuity gives
\[
\limsup_n-\frac1n\log(K_n(H,\rho)-1)\le C_i(\rho).
\]
Minimize over \(i\), and combine with Sections 5.3–5.4. This proves Theorem 5.1, including the bounded-input claim and eventual strict positivity of the loss. The lower certificate applies to every feasible multiplier, so it also applies when the defining infimum is not attained.

## 6. Uniform conversion to exact similar tests

The compensation frontier has a direct interpretation for hypothesis tests on the same observations and at the same significance level. A randomized test is a measurable function \(\phi:X^n\to[0,1]\), interpreted as the conditional probability of rejection given the data. Equivalently, one rejects when an independent uniform random variable is at most \(\phi(X_1,\ldots,X_n)\). This is the usual test-function representation; a nonrandomized output is not promised on atomic alphabets.

For \(\alpha\in(0,1)\), let
\[
\mathcal T_{n,\alpha}
=\{\phi:X^n\to[0,1]:E_{P_i^n}\phi\le\alpha\ (1\le i\le m)\},
\]
\[
\mathcal S_{n,\alpha}
=\{\psi:X^n\to[0,1]:E_{P_i^n}\psi=\alpha\ (1\le i\le m)\}. \tag{6.1}
\]
The second class consists of exact similar tests for the given finite null family. Define the optimal uniform conversion factor
\[
J_n(\alpha)=\inf\{K\ge1:
\forall\phi\in\mathcal T_{n,\alpha}\ \exists\psi\in\mathcal S_{n,\alpha},
\quad\psi(x)\ge\phi(x)/K\text{ for every }x\in X^n\}. \tag{6.2}
\]
For the equivalent measurable nulls of Section 5, inequalities and constructions may first hold outside a common null set. On that set define \(\psi=\phi/K\). This preserves exact null expectations, the interval constraint, and pointwise domination everywhere. In particular, the resulting transfer applies to alternative laws singular to the nulls as well. The constant output \(\psi=\alpha\) shows \(1\le J_n(\alpha)\le1/\alpha\) for every \(n\).

### 6.1. An exact finite-experiment coefficient

For a finite experiment with null matrix \(P\), suppress \(n\) and write
\[
\mathcal T_\alpha=\{\phi\in[0,1]^d:P\phi\le\alpha\mathbf1\}.
\]
For a signed vector \(z\in\mathbb R^d\), put \(z_+(x)=\max(z(x),0)\) and \(z_-(x)=\max(-z(x),0)\).

### Theorem 6.1. Sharp finite similar-test conversion

Under (2.1), the infimum defining the finite-experiment coefficient \(J_\alpha(P)\) is attained, and
\[
\boxed{
J_\alpha(P)=
\max_{\substack{0\ne z\in\operatorname{span}\{P_1,\ldots,P_m\}\\
                  \phi\in\mathcal T_\alpha}}
\frac{\langle z_-,\phi\rangle}
     {(1-\alpha)\|z_+\|_1+\alpha\|z_-\|_1}.} \tag{6.3}
\]
The maximum is attained. A maximizing pair is a lower certificate for the uniform conversion factor; a converted test is obtained by a bounded linear feasibility program.

#### Proof

Fix \(c\in[0,1]\) and an input \(\phi\in\mathcal T_\alpha\). Writing \(\psi=c\phi+h\), the requirements are exactly
\[
0\le h\le\mathbf1-c\phi,
\qquad Ph=\alpha\mathbf1-cP\phi. \tag{6.4}
\]
The right side belongs to the compact convex zonotope \(P[0,\mathbf1-c\phi]\) if and only if it satisfies every supporting halfspace. For \(a\in\mathbb R^m\) and \(z=P^\top a\), the required support-function inequality is
\[
\alpha a^\top\mathbf1-c\langle z,\phi\rangle
\le\sum_xz_+(x)(1-c\phi(x)).
\]
Since \(a^\top\mathbf1=\sum_xz(x)\), this is equivalent to
\[
c\langle z_-,\phi\rangle
\le(1-\alpha)\|z_+\|_1+\alpha\|z_-\|_1. \tag{6.5}
\]
A zero vector \(z\) imposes no condition. Requiring (6.5) for every input and every nonzero signed-span vector is exactly \(c\le1/J\), where \(J\) is the right side of (6.3). This proves feasibility at \(c=1/J\), necessity, and attainment of the uniform coefficient.

To see that the displayed maximum exists, normalize \(\|z\|_1=1\). The signed-span unit sphere and \(\mathcal T_\alpha\) are compact, and the denominator is at least \(\min(\alpha,1-\alpha)>0\). Taking \(z=-P_i\) and \(\phi=\alpha\mathbf1\) shows \(J\ge1\); the numerator is at most \(\|z_-\|_1\), so \(J\le1/\alpha\). ∎

One finite implementation enumerates the vertices \(v\) of \(\mathcal T_\alpha\) and maximizes a shared \(c\) subject to
\[
0\le c\le1,\qquad
0\le h_v\le\mathbf1-cv,\qquad
Ph_v=\alpha\mathbf1-cPv\quad\text{for every }v. \tag{6.6}
\]
For an arbitrary convex combination of the vertices, the same combination of their corrections remains below its corresponding headroom. Thus (6.6) is an exact uniform linear program. Alternatively, partition the signed span by the sign hyperplanes \(z(x)=0\). On each resulting pointed cone, the numerator for a fixed input and the denominator in (6.3) are linear. A ratio on a conic combination is a denominator-weighted average of ratios on generating rays. It therefore suffices to enumerate the extreme rays and solve the bounded ordinary-test LP over \(\mathcal T_\alpha\) for each ray. No general polynomial complexity is asserted for these enumerations.

Aggregation of proportional null-probability columns preserves \(J_\alpha(P)\). Indeed, within a group of proportional columns, the conditional weights \(w_x\) are independent of the null index. Let \(\bar\phi=\sum_xw_x\phi(x)\) be the averaged input, and suppose the aggregated experiment admits a correction \(\bar h\in[0,1-c\bar\phi]\). Distribute that correction, with \(\bar h=\bar\psi-c\bar\phi\), according to the available pointwise headroom:
\[
h(x)=\frac{\bar h}{1-c\bar\phi}(1-c\phi(x)) \tag{6.7}
\]
when the denominator is positive, and set \(h=0\) when it is zero. The weighted mean of the headroom is exactly \(1-c\bar\phi\), so the weighted mean of \(h\) is \(\bar h=\bar\psi-c\bar\phi\), and \(0\le h\le1-c\phi\). This lifts an aggregated completion to the original experiment. Conversely, averaging any completion of a group-constant input produces an aggregated completion. The two optimal constants therefore agree. In iid finite-alphabet experiments the groups can be empirical types, whose conditional weights are uniform. Exact type compression is valid for this bounded-test problem, although processing an arbitrary input test may still require its full table or its null expectations.

### 6.2. The sharp significance-power frontier

Retain the distinctness, mutual equivalence and bounded log likelihood ratio assumptions of Section 5. Fix \(\alpha_0\in(0,1)\) and \(\rho\ge0\), and set
\[
\alpha_n=\alpha_0e^{-n\rho}. \tag{6.8}
\]
The variational function \(C(\rho)\) is the one in (5.2).

### Theorem 6.2. Uniform exact similarity at the same sample size and level

For every fixed \(\alpha_0\in(0,1)\) and \(\rho\ge0\), \(J_n(\alpha_n)>1\) for all sufficiently large \(n\), and
\[
\boxed{\lim_{n\to\infty}-\frac1n\log(J_n(\alpha_n)-1)=C(\rho).} \tag{6.9}
\]
More explicitly, for every \(0\lt \epsilon\lt C(\rho)\) there is \(n_\epsilon\) such that, for \(n\ge n_\epsilon\), **every** randomized level-\(\alpha_n\) test \(\phi\) admits an exact similar test \(\psi\) using the same \(n\) observations and satisfying
\[
\psi(x)\ge\bigl(1-e^{-n(C(\rho)-\epsilon)}\bigr)\phi(x)
\quad\text{for every }x\in X^n. \tag{6.10}
\]
The same output consequently satisfies
\[
E_{Q_n}\psi\ge
\bigl(1-e^{-n(C(\rho)-\epsilon)}\bigr)E_{Q_n}\phi \tag{6.11}
\]
simultaneously for every probability law \(Q_n\) on \(X^n\). The alternative may be non-iid, singular to the nulls, or depend on \(n\).

The rate in (6.9) is sharp for uniform pointwise domination, equivalently for a single-output power-transfer guarantee over all alternatives simultaneously. It does not assert that each specified alternative's optimal power gap attains this coefficient. Randomization, the same significance level on both sides, and the uniform quantifier over input tests are part of the theorem.

### 6.3. Proof of achievability when \(\rho>0\)

Fix a sufficiently small \(\epsilon>0\). Use the disjoint events \(A_{i,n}\) from Section 5.3, with \(D_i+\zeta_i\lt \rho\). Write \(p_{i,n}=P_i^n(A_{i,n})\). For large \(n\),
\[
p_{i,n}\ge\tfrac12e^{-n(D_i+\zeta_i)},\qquad
P_k^n(A_{i,n})\le p_{i,n}e^{-n(C_i(\rho)-2\epsilon)}
\quad(k\ne i). \tag{6.12}
\]
Fix any \(\phi\in\mathcal T_{n,\alpha_n}\), and put \(\mu_i=E_{P_i^n}\phi\). We reserve only its unused rejection probability on each event:
\[
d_i=E_{P_i^n}[(1-\phi)\mathbf1_{A_{i,n}}],
\qquad
a_i=\frac{(1-\phi)\mathbf1_{A_{i,n}}}{d_i},
\qquad B_{ki}=E_{P_k^n}a_i. \tag{6.13}
\]
Uniformly over all input tests,
\[
d_i\ge p_{i,n}-\alpha_n,
\qquad \frac{\alpha_n}{p_{i,n}}\longrightarrow0. \tag{6.14}
\]
Thus \(d_i>0\), \(B_{ii}=1\), and
\[
B_{ki}\le\frac{p_{i,n}}{p_{i,n}-\alpha_n}
e^{-n(C_i(\rho)-2\epsilon)}\quad(k\ne i).
\]
In particular, the deterministic bound
\[
\eta=\|B-I\|_\infty\le\bar\eta_n
=2(m-1)e^{-n(C(\rho)-2\epsilon)} \tag{6.15}
\]
holds for all inputs once \(n\) is large enough. Choose the common multiplier and correction coefficients
\[
K=\frac{1-\bar\eta_n}{1-2\bar\eta_n},\qquad
c=\frac1K,\qquad
r=\alpha_n\mathbf1-c\mu,\qquad v=B^{-1}r. \tag{6.16}
\]
The coordinates of \(r\) lie between \(\alpha_n\bar\eta_n/(1-\bar\eta_n)\) and \(\alpha_n\). Since \(\eta\le\bar\eta_n\), the Neumann estimate gives
\[
v\ge0,\qquad
\|v\|_\infty\le\frac{\alpha_n}{1-\bar\eta_n}. \tag{6.17}
\]
Equation (6.14) implies \(\min_i d_i/\alpha_n\to\infty\), uniformly in the input. Hence \(v_i\le d_i\) for every \(i\) when \(n\) is large.

Define
\[
\psi=c\phi+\sum_i v_ia_i. \tag{6.18}
\]
Its null expectation vector is \(c\mu+Bv=\alpha_n\mathbf1\). The events are disjoint and \(0\le v_i/d_i\le1\), so
\[
0\le\psi\le c\phi+(1-\phi)\le1,
\qquad \psi\ge c\phi. \tag{6.19}
\]
The multiplier in (6.16) is independent of the input, and \(K-1\le2\bar\eta_n\) eventually. This proves the lower limit in (6.9) is at least \(C(\rho)\) after \(\epsilon\downarrow0\). Using a smaller internal \(\epsilon\) absorbs the fixed multiplicative constants and proves (6.10).

### 6.4. Proof of achievability at a fixed level

Now \(\rho=0\) and \(\alpha_n=\alpha_0\). Use the disjoint typical events (5.14). Let \(\tau_n=\max_i(1-p_{i,n})\to0\). The headroom quantities in (6.13) satisfy
\[
d_i\ge1-\mu_i-\tau_n\ge1-\alpha_0-\tau_n. \tag{6.20}
\]
The cross-likelihood bounds in Section 5.4 give a deterministic bound
\[
\eta\le\bar\eta_n
=\frac{2(m-1)}{1-\alpha_0}
e^{-n(C(0)-\epsilon)} \tag{6.21}
\]
for all sufficiently large \(n\), uniformly over the input. Use (6.16) with \(\alpha_n=\alpha_0\). Neumann inversion again gives \(v\ge0\), and
\[
\|v-r\|_\infty\le
\frac{\alpha_0\bar\eta_n}{1-\bar\eta_n}. \tag{6.22}
\]
Moreover,
\[
d_i-r_i
\ge1-\alpha_0-(1-c)\mu_i-\tau_n. \tag{6.23}
\]
The lower bound tends uniformly to \(1-\alpha_0>0\), whereas the right side of (6.22) tends to zero. Thus \(v_i\le d_i\) eventually for every input. Equations (6.18)–(6.19) again give an exact similar test with uniform domination. This proves the achievability part at zero significance exponent. The strict restriction \(\alpha_0\lt 1\) supplies the required headroom.

### 6.5. Matching converse and power interpretation

Use the bounded witnesses \(e_{i,n}\) from (5.16), whose other null means are one, whose \(i\)-th mean \(\mu_{i,n}\) tends to zero, and whose supremum norm tends to one. Since \(\alpha_n\le\alpha_0\lt 1\),
\[
\phi_{i,n}=\alpha_n e_{i,n} \tag{6.24}
\]
belongs to \([0,1]\) for all sufficiently large \(n\), and is a level-\(\alpha_n\) test. If an exact similar output dominates \(\phi_{i,n}/K\), put
\[
h=\frac\psi{\alpha_n}-\frac{e_{i,n}}K.
\]
Then \(h\ge0\), all null expectations of \(e_{i,n}/K+h\) equal one, and
\[
0\le h\le\frac1{\alpha_n}
=\alpha_0^{-1}e^{n\rho}. \tag{6.25}
\]
Thus Proposition 5.2 applies with \(H=1/\alpha_0>1\). Writing \(s_0=1-\mu_{i,n}\to1\), it gives
\[
1-\frac1K\ge
s_0\exp\left[-nC_i\left(\rho+\frac1n
                       \log\frac1{\alpha_0s_0}\right)\right]. \tag{6.26}
\]
Continuity of \(C_i\) proves that the upper limit of the optimal loss exponent is at most \(C_i(\rho)\). This holds for every \(i\), hence gives \(C(\rho)\). The certificate applies to every feasible multiplier, so it also bounds the infimum in (6.2). Combined with the upper construction, it proves (6.9).

Pointwise domination implies (6.11) by integration under any alternative. Conversely, a failure at a data point is detected by the alternative concentrating on that point. Thus the uniform all-alternative transfer interpretation is exactly the pointwise comparison, with one converted test serving all alternatives simultaneously. This does not exchange the quantifiers to an alternative-specific optimum.

At a fixed significance level, the conversion exponent is the smallest directed pairwise KL divergence. As the significance level decreases exponentially, the exponent follows the same entropy-budget curve as bounded compensation. Normalization of a test by \(\alpha_n\) explains the converse budget \(1/\alpha_n\); the achievability proof additionally allocates the unused rejection probability \(1-\phi\), which is needed to keep the final test in \([0,1]\). A cap on correction alone would not prove that assertion.

The conversion can be applied after a Bayes, minimax, likelihood-ratio, or other valid randomized test has been supplied. Its relative power guarantee holds even for sequences of local or dependent alternatives, without solving the optimization problem that produced the input. The worst input in the sharpness statement may depend on \(n\). The family of null laws remains fixed, and neither a growing nuisance family nor coalescing nulls is covered by the theorem as stated.


## 7. Two-null formulas and a full budget example

### 7.1. Exact two-null cost

Let \(P_0,P_1\) be distinct full-support laws on a finite alphabet, and put
\[
a=\min_x\frac{P_1(x)}{P_0(x)},\qquad
b=\max_x\frac{P_1(x)}{P_0(x)}.
\]
Then \(0\lt a\lt 1\lt b\lt \infty\), and the moment cone is
\[
C=\{(u,v):u\ge0,\ au\le v\le bu\}.
\]
The signed-span probability segment has endpoints
\[
r^- =\frac{P_1-aP_0}{1-a},\qquad
r^+ =\frac{bP_0-P_1}{b-1}. \tag{7.1}
\]
Maximizing their expectations over \(C\cap[0,1]^2\) gives, respectively, the moment vectors \((1/b,1)\) and \((1,a)\). Thus
\[
\boxed{
K(P_0,P_1)
=\max\left\{\frac{b-a}{b(1-a)},\frac{b-a}{b-1}\right\}
=\frac{1-a/b}{1-\max(a,b^{-1})}.} \tag{7.2}
\]
The extremal moment vectors are obtained by concentrating an ordinary payoff on an atom with extremal likelihood ratio, so the bound is attained.

For iid blocks, \(a_n=a^n\), \(b_n=b^n\). Writing \(r=\max(a,b^{-1})\),
\[
K_n=\frac{1-(a/b)^n}{1-r^n},\qquad
K_n-1\sim r^n. \tag{7.3}
\]
The exponent is
\[
\min\{-\log a,\log b\}
=\min\{D_\infty(P_0\Vert P_1),D_\infty(P_1\Vert P_0)\}. \tag{7.4}
\]
These likelihood endpoints are established objects in mixture-proportion and maximal-divergence theory [KBS19, RLW24]. Formula (7.2) supplies their exact interpretation for the present uniform repair cost. An extremizing payoff can be supported on a single repeated extremal symbol, so (2.15) can be a deterministic iid alternative.

If finite-space supports differ, allow \(a=0\) and \(b=\infty\) on the union support. The separate boundary formulas are
\[
K=\frac b{b-1}\quad(a=0,b\lt \infty),\qquad
K=\frac1{1-a}\quad(a>0,b=\infty),\qquad
K=1\quad(a=0,b=\infty). \tag{7.5}
\]
They follow from the corresponding boundary cones. Coincident laws have \(K=1\). On a general measurable space, essential likelihood extrema need not be attained; no finite-sample attainment extension of (7.2) is asserted here.

### 7.2. Symmetric Bernoulli compensation curve

Take \(P_+=\operatorname{Bernoulli}(3/4)\) and \(P_-=\operatorname{Bernoulli}(1/4)\), and put \(L=\log3\). By (7.3),
\[
K_n=1+3^{-n}. \tag{7.6}
\]
For \(0\le\rho\le\log(4/3)\), let \(q_\rho\in[3/4,1]\) be the unique solution of
\[
D\bigl(\operatorname{Bernoulli}(q_\rho)
\Vert\operatorname{Bernoulli}(3/4)\bigr)=\rho.
\]
The monotonicity of the likelihood score and the symmetry of the two nulls give
\[
C(\rho)=
\begin{cases}
(2q_\rho-1)\log3,&0\le\rho\le\log(4/3),\\
\log3,&\rho\ge\log(4/3).
\end{cases} \tag{7.7}
\]
Thus a fixed correction cap \(H>1\) has exponent \(C(0)=\tfrac12\log3\), while unrestricted correction has exponent \(\log3\). The exact full rate is reached at a finite exponential compensation budget. By Theorem 6.2, (7.7) is also the sharp rate of uniform conversion to exact similar tests at significance \(\alpha_0e^{-n\rho}\): at fixed significance the rate is \(\tfrac12\log3\), and it reaches \(\log3\) when \(\rho\ge\log(4/3)\). The compensation statement concerns the peak of the added correction, not the variance of an evidence process or its expected total capital.

### 7.3. Reproducible finite certificates

The accompanying program `code/check_similar_tests.py` uses exact rational arithmetic to enumerate bounded-test polytope vertices and signed-span sign rays for the symmetric Bernoulli pair. The record `results/similar_tests_checks.json` contains 18 instances: \(n=1,\ldots,6\), each at levels \(1/5\), \(4/5\), and \((1/5)(3/4)^n\). Each record includes a maximizing input, its signed dual witness, an exact similar completion, and its two null expectations. All recorded checks of the interval bound, pointwise domination, exact null means, and equality of the dual witness use rational arithmetic.

For example, the \(n=6\) coefficients are

| Significance level | Exact \(J_6\) |
|---|---:|
| \(1/5\) | \(671825/670113\) |
| \(4/5\) | \(41275/39699\) |
| \(729/20480\) | \(730/729\) |

These are finite certificates for Theorem 6.1. They are not used to infer asymptotic convergence; the significance-power exponent is proved in Theorem 6.2.

## 8. Filtration, interpretation, and limits

A block factor exact under \(P_1^n,\ldots,P_m^n\) can be multiplied over successive blocks to give a common exact martingale in the block-endpoint filtration. Conditional application of the finite repair is legitimate when the input factor is chosen from the completed-block past. On finite experiments, a deterministic LP selection makes the correction measurable. Each completed block incurs at most \(\log K_n\) in pointwise logarithmic loss relative to the corresponding ordinary factor product.

This does not automatically give a common exact martingale at every original observation time. Holding wealth constant within a block and applying its entire factor at the endpoint generally violates one-step conditional exactness. The distinction is already emphasized in [ZRW24, Remark 7.2]. For example, two distinct full-support Bernoulli nulls force every common one-observation exact factor to equal one at both outcomes, so common raw-filtration exact martingales are constant, even though batching permits nonconstant exact factors.

A valid raw-filtration e-process interpolation is available. At a block start with wealth \(W\) and a chosen exact factor \(f\), let
\[
M_t^{(i)}=W E_{P_i}[f\mid\text{the observed prefix of the current block}]. \tag{8.1}
\]
Concatenate these processes over blocks. Under \(P_i\), \(M^{(i)}\) is a nonnegative martingale, and the processes agree with the common block capital at endpoints. The process \(E_t=\min_iM_t^{(i)}\) is dominated under each null by its corresponding test martingale, hence is an e-process and agrees with block capital at completed blocks. It need not be a common martingale or common supermartingale. Finite conditional versions on null-impossible histories can be assigned separately; at zero capital the process remains zero.

The exponent results concern a fixed finite null family. They are not uniform for growing \(m\), coalescing nulls, or changing likelihood bounds. Full support is required for the finite-alphabet exponent theorem, and mutual equivalence with bounded log likelihood ratios is required for the measurable-space theorem. The finite-experiment geometry itself permits null zeros and dependent rows. None of the exponent arguments requires monotonicity of the finite-sample optimal cost in \(n\).

The general measurable-space upper construction requires suitable likelihood events and the null expectations of the input. It is not a black-box computational algorithm for arbitrary measures. Finite tables, empirical types, and the certificates in Section 3 supply an explicit computational setting. The correction cap is a separate resource restriction and is not interchangeable with a cap on the final e-variable. Section 6 imposes the final test bound separately by allocating available rejection headroom. Its power comparison concerns one converted randomized test serving every alternative; it does not identify the best input for a chosen alternative or guarantee a nonrandomized output. We make no pivotality claim.

## 9. Literature comparison and scope

The following table records the precise comparison used to assess the contribution. It describes inspected primary sources; it is not a claim that a bounded literature search proves priority.

| Source | Established result relevant here | Boundary of the present claim |
|---|---|---|
| [ZRW24] | Exact/pivotal existence, signed-span separation, constructive simultaneous transforms, and batching | Quantitative uniform same-experiment repair and same-size similar-test conversion; raw and block filtrations remain distinct |
| [LRR25] | Numéraire, effective-null polar geometry, and entropy duality | Exact comparison between two feasible classes and its worst-alternative loss, rather than an individual-class duality alone |
| [FFHT24] | Near-identity classifier matrix inversion, exponential classification bounds, tropical divergences, and tensor-power experiment conversion | Optimal repair and similar-test conversion moduli, matching exponents, and the compensation-budget law; the matrix mechanism is credited |
| [HC26] | Finite-null first-order exact-and-pivotal losslessness for a simple alternative under joint atomlessness | Uniform input domination and finite loss certificates; pivotality is not supplied here |
| [SR26] | Optimal final-payoff-capped e-variables for specified alternatives and stated least-favorable-pair settings | A cap on added correction, and uniform conversion of arbitrary level tests to exact similar tests at the same sample size and level |
| [WSJ26, R26] | Universal growth and sharp expected stopping comparisons in their stated sequential models | No new generic portfolio, regret, or all-stopping-times theorem is claimed |
| [EMW15] | Weighted-average-power bounds and near-optimal tests for specified alternative weights in nuisance-parameter problems | Same-experiment conversion of every valid input into an exact similar test, with a coefficient independent of the alternative weights |
| [MO20] | Characterization of admissible similar tests through weighted-average-power maximization | A uniform cost comparing the entire valid and similar classes, with a sharp iid rate, rather than an admissibility characterization inside the similar class |

Primary full texts and theorem locators were inspected for the comparisons with [ZRW24, LRR25, FFHT24, HC26, SR26, WSJ26, R26, EMW15]. Initial retrieval failures for [HC26] were resolved and its full proof was read; an absolute-continuity assumption from older work must not be attributed to its current theorem. For [MO20], inspection was limited to official publication metadata, the abstract, and the accessible author-manuscript introduction; no comparison is based on an uninspected full theorem proof. Additional primary comparisons were made with joint irreducibility [KBS19], testing exponents [MSW22], and postselection [RLW24]. Those checks did not locate an exact theorem matching the combined optimal uniform repair modulus and full compensation-budget law, but they are not an exhaustive historical-priority certificate.

Adjacent Evidence Press releases on growing Gaussian null families and infinite-family pivotal constructions were located. Their release pages describe unrefereed AI-assisted candidates; their underlying manuscript proofs were not verified in the supporting review. They are not used as established theorem benchmarks, and this manuscript makes no broad priority claim about those separate models.

The exact-similarity notion and randomized-test formulation are classical. The claim here is the quantitative uniform conversion coefficient, its finite certificate, and its sharp significance-power rate for the stated finite family. These should be distinguished from optimizing power for one alternative or from existence of an exact similar test alone. Standard convex duality, inverse-matrix correction, first-order losslessness, tensor separation, and the inherited Appendix C theorem are not newly introduced by the present work.

Historical work on adaptation with a finite nuisance parameter includes [Ru86]. Its publication metadata and a primary scanned-report locator were obtained, but the full theorem text could not be reliably extracted and inspected. We therefore do not assert that this historical source has been excluded as a possible overlapping result. Our novelty comparison is limited to the primary statements actually inspected; no mathematical proof here depends on [Ru86].

## References

**[ZRW24]** Zhenyuan Zhang, Aaditya Ramdas, and Ruodu Wang. *On the existence of powerful p-values and e-values for composite hypotheses*. The Annals of Statistics **52**(5), 2241–2267, 2024. [DOI: 10.1214/24-AOS2434](https://doi.org/10.1214/24-AOS2434). [Primary author PDF](https://sas.uwaterloo.ca/~wang/papers/2024Zhang-Ramdas-Wang-AOS.pdf). Relevant locators: Theorem 6.1; published Theorem 6.8; Proposition 4.11; §7, Corollary 7.1 and Remark 7.2 in the author version.

**[LRR25]** Martin Larsson, Aaditya Ramdas, and Johannes Ruf. *The numeraire e-variable and reverse information projection*. The Annals of Statistics **53**(3), 1015–1043, 2025. [DOI: 10.1214/24-AOS2487](https://doi.org/10.1214/24-AOS2487). [Primary full text, arXiv:2402.18810v4](https://arxiv.org/html/2402.18810v4). Relevant locators: Theorem 2.6; Remark 3.2; Theorems 3.6, 3.13 and 4.7.

**[FFHT24]** Muhammad Usman Farooq, Tobias Fritz, Erkka Haapasalo, and Marco Tomamichel. *Matrix majorization in large samples*. IEEE Transactions on Information Theory **70**(5), 3118–3144, 2024. [DOI: 10.1109/TIT.2024.3352088](https://doi.org/10.1109/TIT.2024.3352088). [Primary full text, arXiv:2301.07353v2](https://arxiv.org/html/2301.07353v2). Relevant locators: Lemma 12, equations (34)–(36); tropical divergences in equations (37)–(44); Theorem 19.

**[HC26]** Hengzhi He and Guang Cheng. *Asymptotically Lossless Exact and Pivotal E-Values*. arXiv:2609.27923v1, 2026. [Primary full text](https://arxiv.org/html/2609.27923v1). [DOI: 10.2139/ssrn.7347060](https://doi.org/10.2139/ssrn.7347060). Relevant locators: Theorem 2.2; Proposition 4.2; Remark 4.3; Lemmas 5.1–5.3; proof equations (25)–(27).

**[SR26]** Aytijhya Saha and Aaditya Ramdas. *Optimal e-variables under constraints*. arXiv:2604.21680v1, 2026. [Primary full text](https://arxiv.org/html/2604.21680v1). Relevant locators: Theorems 4.1 and 6.1; Theorems A.1 and A.3; §7.

**[WSJ26]** Ian Waudby-Smith, Ricardo Sandoval, and Michael I. Jordan. *Instance-Log-Optimality of Portfolio-Based E-Processes and their Sequential Hypothesis Tests*. arXiv:2504.02818v2, revised 14 September 2026. [Primary full text](https://arxiv.org/html/2504.02818v2). Relevant locators: Theorem 2.3; Corollary 2.4; Proposition 3.2; Theorem 3.3; Appendix E. The earlier 2025 version had a different title.

**[R26]** Aaditya Ramdas. *A complete characterization of sequential testability and change detectability in i.i.d. models*. arXiv:2609.05752v2, revised 21 November 2026. [Primary full text](https://arxiv.org/html/2609.05752v2). Relevant locators: Theorem 3.23; Propositions 3.24–3.25; Corollary 3.26; Theorem 4.8.

**[KBS19]** Julian Katz-Samuels, Gilles Blanchard, and Clayton Scott. *Decontamination of Mutual Contamination Models*. Journal of Machine Learning Research **20**(41), 1–57, 2019. [Official article page](https://jmlr.org/papers/v20/17-576.html). [Primary PDF](https://jmlr.org/papers/volume20/17-576/17-576.pdf). Relevant locators: Definition 3; Proposition 2; the mixture-proportion operator and §5.

**[MSW22]** Milán Mosonyi, Zsombor Szilágyi, and Mihály Weiner. *On the error exponents of binary state discrimination with composite hypotheses*. IEEE Transactions on Information Theory **68**(2), 1032–1067, 2022. [DOI: 10.1109/TIT.2021.3125683](https://doi.org/10.1109/TIT.2021.3125683). [Primary full text](https://arxiv.org/html/2011.04645v2). The supporting comparison inspected targeted classical/composite exponent sections, not every proof in the paper.

**[RLW24]** Bartosz Regula, Ludovico Lami, and Mark M. Wilde. *Postselected quantum hypothesis testing*. IEEE Transactions on Information Theory **70**(5), 3453–3469, 2024. [DOI: 10.1109/TIT.2023.3299870](https://doi.org/10.1109/TIT.2023.3299870). [Primary record and PDF](https://arxiv.org/abs/2209.10550). Relevant locators: Theorem 1 and Corollary 2, including their classical specialization.

**[EMW15]** Graham Elliott, Ulrich K. Müller, and Mark W. Watson. *Nearly Optimal Tests When a Nuisance Parameter Is Present Under the Null Hypothesis*. Econometrica **83**(2), 771–811, 2015. [DOI: 10.3982/ECTA10535](https://doi.org/10.3982/ECTA10535). [Primary author PDF](https://www.princeton.edu/~umueller/nuisance.pdf). Relevant locators: §1, especially the discussion of similarity on p. 772; §§2–3; §4.3. The comparison concerns the specified weighted-average-power objective, not a uniform input-conversion coefficient.

**[MO20]** José Luis Montiel Olea. *Admissible, Similar Tests: A Characterization*. Econometric Theory **36**(2), 347–366, 2020. [DOI: 10.1017/S0266466619000215](https://doi.org/10.1017/S0266466619000215). [Primary author manuscript](https://joseluismontielolea.com/Admissible_Similar_Tests_Main.pdf). The author manuscript is dated 14 May 2019; the journal issue is 2020. Read scope: official metadata, abstract, and accessible introduction only; full theorem proofs were not inspected because subsequent full-text access was unstable. The comparison is restricted to the admissibility/similarity characterization reported in those available portions.

**[Ru86]** Andrew L. Rukhin. *Adaptive tests in statistical problems with finite nuisance parameter*. Probability Theory and Related Fields **73**, 529–538, 1986. [DOI: 10.1007/BF00324850](https://doi.org/10.1007/BF00324850). [Primary scanned-report locator](https://www.stat.purdue.edu/docs/research/tech-reports/1982/tr82-25.pdf). Publication metadata were verified; full theorem text was not reliably available for this comparison. This limitation is retained explicitly.

## Appendix A. Unrestricted exponent on a measurable space

Retain the assumptions of Section 5, and define the unrestricted uniform factor \(K_n\) by deleting the correction cap from (5.1). Put
\[
S_i=\operatorname{ess\,ran}Z_i,\qquad
c_i=\max_{z\in\operatorname{conv}(S_i)}\min_{j\ne i}z_j,
\qquad c_* =\min_i c_i. \tag{A.1}
\]
The essential range is compact because all likelihood coordinates are bounded. Its convex hull is compact in finite dimension. Positivity follows by inserting \(E_{P_i}Z_i\). Finite-dimensional minimax gives
\[
c_i=\min_{\lambda\in\Delta([m]\setminus\{i\})}
\operatorname*{ess\,sup}_x
\sum_{j\ne i}\lambda_j\ell_{ij}(x). \tag{A.2}
\]

### Theorem A.1

The unrestricted optimal loss satisfies
\[
\lim_{n\to\infty}-\frac1n\log(K_n-1)=c_*. \tag{A.3}
\]
No fixed-factor \(\Theta(e^{-nc_*})\) statement is asserted for a general measurable space.

#### Proof

Fix \(0\lt \epsilon\lt c_*\). By Carathéodory's theorem, an optimizer in (A.1) is a convex combination of at most \(m\) points of \(S_i\). For each such point choose a positive-probability neighborhood on which every coordinate of \(Z_i\) differs from that point by at most \(\epsilon/3\). Form a predetermined product event by assigning rounded proportions of the \(n\) coordinates to these neighborhoods. Boundedness controls the rounding error by a constant \(A_{i,\epsilon}\), independent of \(n\). On this event,
\[
\sum_{t=1}^n\ell_{ij}(X_t)
\ge n(c_i-\epsilon)-A_{i,\epsilon}\quad(j\ne i). \tag{A.4}
\]
Mutual equivalence makes the event's probability positive under every null. Normalize its indicator by its \(P_i^n\) probability. The resulting anchor matrix has diagonal one and off-diagonal entries bounded by \(e^{A_{i,\epsilon}-n(c_i-\epsilon)}\). Section 3.2 gives
\[
K_n-1\le A_\epsilon e^{-n(c_*-\epsilon)} \tag{A.5}
\]
for all sufficiently large \(n\).

For the converse, almost every likelihood vector belongs to \(S_i\), and an average of \(n\) such vectors belongs to its convex hull. Thus (4.9) remains true almost everywhere with \(c_i\) from (A.1). It produces the probability law (4.10). Deleting one anchor as in (4.11) gives a valid input with all other null means one and the \(i\)-th mean at most \(1/3\), for large \(n\). The same calculation as (4.13) yields
\[
K_n-1\ge\frac{2}{3(m-1)}e^{-nc_*}. \tag{A.6}
\]
Take logarithms in (A.5)–(A.6), then let \(\epsilon\downarrow0\). ∎

This extension needs neither atoms nor joint atomlessness. It does require equivalence and bounded log likelihood ratios. The equivalence between (A.1) and the infinite-budget limit in (5.5) follows from the finite-entropy approximation argument of Section 5.2.

## Appendix B. A finite support-discovery tax in the raw filtration

This appendix is a secondary refinement within the original raw-filtration model. It is not included in the principal novelty count. Let the alphabet and null family be finite, allow null zeros, and fix an iid alternative \(Q\). Assume
\[
I_* =\{i:Q\ll P_i\}\ne\varnothing.
\]
At time \(t\), the surviving null indices are
\[
S_t=\{i:P_i(X_s)>0\text{ for }1\le s\le t\},
\qquad S_0=[m]. \tag{B.1}
\]
For every \(S\supseteq I_*\), define
\[
g_S(Q)=\max\left\{E_Q\log f:f\ge0,
                     E_{P_i}f=1\ (i\in S)\right\},
\qquad G=g_{I_*}(Q). \tag{B.2}
\]
Coordinates outside the union of the surviving null supports have zero \(Q\) mass and can be fixed arbitrarily. The other coordinates are bounded by a null constraint, so the maximum exists and is finite. A maximizer is positive on the support of \(Q\), because the constant one is feasible.

### Proposition B.1. Exact finite-horizon oracle value

Among all nonnegative common raw-filtration exact martingales starting at one and finite on every finite history,
\[
\sup_M E_Q\log M_n
=V_n(Q)=\sum_{t=0}^{n-1}E_Qg_{S_t}(Q). \tag{B.3}
\]
The supremum is attained by choosing a maximizing factor for the current state. In particular,
\[
nG-V_n(Q)=\sum_{t=0}^{n-1}E_Q[G-g_{S_t}(Q)] \tag{B.4}
\]
is nonnegative and converges to a finite limit.

#### Proof

At each \(Q\)-positive history, every surviving null assigns positive mass to the history, so exactness forces any positive-capital one-step factor into the corresponding class in (B.2). The next observation has law \(Q\), giving a conditional log increment at most \(g_S(Q)\). If capital reaches zero on such a history, a null in \(I_*\) dominates all subsequent \(Q\)-paths; nonnegative exactness keeps the capital at zero along those continuations. Such a path cannot improve the upper bound. Equivalently, apply the conditional bound first to \((1-\epsilon)M+\epsilon\) and let \(\epsilon\downarrow0\). Summing yields the upper bound in (B.3).

Choose a maximizing factor at every state containing \(I_*\); on irrelevant histories choose the constant one. This gives a globally common exact martingale, and the state transitions do not depend on the chosen factors. It attains the sum in (B.3). For every rejected null \(i\notin I_*\), the event \(P_i(X)=0\) has positive \(Q\) probability. The time to eliminate all such nulls is bounded by the sum of their first-arrival times, each with finite geometric mean. The finitely many losses \(G-g_S\) are bounded, so the total expected tax is finite. ∎

For explicit computation, put \(\ell_S=G-g_S\), and let
\[
\pi_Q(S,T)=Q\{x:S\cap\{i:P_i(x)>0\}=T\}.
\]
The remaining total tax satisfies the triangular recursion
\[
C(I_*)=0,\qquad
C(S)=\frac{\ell_S+\sum_{I_*\subseteq T\subsetneq S}\pi_Q(S,T)C(T)}
                  {1-\pi_Q(S,S)}\quad(S\supsetneq I_*). \tag{B.5}
\]
The denominator is positive because a proper superset contains a null that can still be eliminated with positive \(Q\) probability. The state count can be exponential in \(m\); no general polynomial complexity claim is made.

Alternatively set
\[
a_T=Q\left(\bigcap_{i\in T}\operatorname{supp}P_i\right).
\]
Inclusion-exclusion yields
\[
Q(S_t=S)=\sum_{T\supseteq S}(-1)^{|T\setminus S|}a_T^t,
\]
and hence
\[
nG-V_n(Q)=\sum_{S\supsetneq I_*}\ell_S
\sum_{T\supseteq S}(-1)^{|T\setminus S|}
                      \frac{1-a_T^n}{1-a_T}. \tag{B.6}
\]
Every \(T\) in (B.6) properly contains \(I_*\), so \(a_T\lt 1\). The occupancy formula at \(t=0\) uses \(a^0=1\), including \(a=0\), since all nulls survive before observations.

## Appendix C. Background exact-martingale theory on a countable alphabet

The following theorem, proof, and example record the background raw-filtration result in full. They are distinct from the new finite-experiment and similar-test conclusions. The headings and equation numbers within this appendix are local to the background result.

# Exact null martingales on a countable alphabet

## Main result

Let \(\mathcal X\) be countable and \(\mathcal P\) an arbitrary nonempty family of laws on \(\mathcal X\). An exact capital is a nonnegative adapted process \(M\) with \(M_0=1\) that is finite on each finite history and is a martingale under every \(P^\infty\), \(P\in\mathcal P\), in the raw data filtration. For an alternative \(Q^\infty\) let \(J=\{x:Q(x)>0\}\). For finite \(A\subseteq J\), put
\[
 \mathcal P_A=\{P\in\mathcal P:P(x)>0\text{ for every }x\in A\},\qquad
 \mathcal F_A=\{ f:\mathcal X\longrightarrow(0,\infty):
        \textstyle\sum_x P(x)f(x)=1\text{ for every } P\in\mathcal P_A\}.
\]
If \(\mathcal P_A\) is empty, there is no expectation constraint. Write \(\mathcal F(J)=\bigcup_{A\subseteq J,\,A\ {\rm finite}}\mathcal F_A\). It is convex because finitely many factors share the weaker constraint indexed by the union of their activating sets. Define a set of subprobability vectors on \(J\) by
\[
 \mathcal D(J)=\{r\ge0:\textstyle\sum_{x\in J} r(x)f(x)\le1
                    \text{ for every } f\in\mathcal F(J)\}.
 \tag{1}
\]
Its vectors have mass at most one by the factor \(f=1\). Relative entropy \(D(Q\Vert r)\) places the missing mass of \(r\) at an extra symbol where \(Q\) has mass zero.

**Theorem.** The optimal exact rate under \(Q^\infty\) is
\[
 G(Q)=\sup_{\substack{f\in\mathcal F(J)\\ \inf_x f(x)>0}}
            \sum_x Q(x)\log f(x)
      =\min_{r\in\mathcal D(J)}D(Q\Vert r).
 \tag{2}
\]
Each exact capital satisfies \(\limsup_t t^{-1}\log M_t\le G(Q)\) almost surely and \(E_Q\log M_t\le tG(Q)\) for every \(t\ge1\). At a fixed horizon the expected-log bound is taken whenever that expectation is defined. There is a single exact capital depending only on the null family that attains \(G(Q)\) as a limit for both \(t^{-1}\log M_t\) almost surely and \(t^{-1}E_Q\log M_t\), for each fixed \(Q\). These statements allow infinite growth. At finite growth the minimizing vector in (2) is unique.

For \(\gamma>1\) let \(T_\gamma=\inf\{t\ge0:M_t\ge\gamma\}\), with infinite value if the set is empty. When \(0 < G(Q) < \infty\), any exact capital has \(E_Q T_\gamma\ge(\log\gamma)/G(Q)\). The same single capital obeys
\[
 \lim_{\gamma\to\infty}\frac{E_Q T_\gamma}{\log\gamma}
   =\frac{1}{G(Q)}\qquad\text{if }G(Q)>0,
 \tag{3}
\]
with \(1/\infty=0\). If \(G(Q)=0\), every exact capital has \(Q^\infty(T_\gamma < \infty)\le1/\gamma\).

The essential constraints in (1) can involve unbounded factors, even when all members of the null family have full support. The last section computes a strictly positive rate in a model where every bounded exact factor equals one.

## The static entropy identity

Write \(C\) for the factors in \(\mathcal F(J)\) bounded below by some positive constant. This set is convex and contains one. For an \(r\) in (1) with finite \(D(Q\Vert r)\), the inequality \(E_Q [rf/Q]\le1\) gives \(E_Q\log f\le D(Q\Vert r)\). In detail, the positive part of \(\log(rf/Q)\) is integrable by the expectation bound. Also \(\log(Q/r)\) is integrable at finite entropy because \(E_Q[(\log(r/Q))^+]\le1\). Since \(\log f\) is bounded below, its positive part is integrable. Jensen gives the claimed bound. If the supremum in (2) is infinite, every feasible \(r\) has infinite divergence. The zero vector is feasible, so the minimum value is infinite.

Now assume the supremum \(g\) is finite. Choose \(f_k\in C\) with \(E_Q\log f_k\to g\). Convexity and the midpoint log gap give
\[
 0\le E_Q\log\cosh\!\left(\tfrac12(\log f_k-\log f_\ell)\right)
 \le g-\tfrac12E_Q\log f_k-\tfrac12E_Q\log f_\ell .
\]
For each \(x\in J\) the summand at \(x\) tends to zero, since it is nonnegative and \(Q(x)>0\). Thus \(\log f_k(x)\) is Cauchy, with a finite limit \(\log f_*(x)\), and \(0 < f_*(x) < \infty\).

Fix \(f\in C\) and \(0 < u < 1\). The mixture \((1-u)f_k+uf\) is in \(C\), so
\[
 E_Q\log(1-u+u f/f_k)\le g-E_Q\log f_k.
\]
The integrands have lower bound \(\log(1-u)\). Fatou's lemma and the pointwise limit give \(E_Q\log(1-u+u f/f_*)\le0\). Divide by \(u\) and send \(u\) down to zero. For \(u\le1/2\) the divided logarithm is at least \(\log(1-u)/u\ge-2\), so a second Fatou argument gives \(E_Q(f/f_*)\le1\). For general \(f\in\mathcal F(J)\) use the last inequality at \((1-\epsilon)f+\epsilon\in C\) and let \(\epsilon\downarrow0\). It follows that \(r_*(x)=Q(x)/f_*(x)\) is in (1).

To conclude, \(E_Q(\log f_*)^-\le\sum_x r_*(x)\le1\). For each \(0 < \epsilon < 1\), use the floor \((1-\epsilon)f_k+\epsilon\in C\) and Fatou to obtain \(E_Q\log((1-\epsilon)f_*+\epsilon)\le g\). Its negative part is bounded by \((\log f_*)^-\). Another use of Fatou as \(\epsilon\downarrow0\) gives \(D(Q\Vert r_*)=E_Q\log f_*\le g\). The other direction was already proved. Strict convexity of \(-\log\) on the positive line and convexity of (1) show uniqueness of a positive finite-divergence minimizer. Distinct vectors on \(J\) would differ at a coordinate with positive \(Q\) weight and have a strict midpoint improvement.

## Sequential converse

Assume \(G(Q) < \infty\) and use \(r_*\) from (2). Work first with an exact capital \(V\) satisfying \(V_t\ge\epsilon>0\) everywhere. At a history \(h\) consisting of symbols in \(J\), let \(A(h)\) be its seen symbols. Every \(P\in\mathcal P_{A(h)}\) assigns positive probability to this atom of the raw filtration. Thus \(f(x)=V_{t+1}(h,x)/V_t(h)\) belongs to \(\mathcal F_{A(h)}\). Hence \(\sum_{x\in J}r_*(x)V_{t+1}(h,x)\le V_t(h)\). Define
\[
 L_t=\prod_{i=1}^t Q(X_i)/r_*(X_i)
\]
on \(J\)-valued paths. Conditional expectation under \(Q^\infty\) shows that \(V_t/L_t\) is a nonnegative supermartingale starting at one. Therefore \(E_Q\log(V_t/L_t)\le0\). The ratio converges to a finite limit almost surely, so its logarithm divided by \(t\) has limsup at most zero. The strong law applies to \(\log(Q(X_i)/r_*(X_i))\) since this log is integrable. This gives the two upper bounds for \(V\).

For any \(M\) use \(V=(1-\epsilon)M+\epsilon\). Almost surely \(M_t\le V_t/(1-\epsilon)\) gives the limsup bound. The expected-log upper bound follows by sending \(\epsilon\downarrow0\) in \(E_Q\log M_t\le tG(Q)-\log(1-\epsilon)\). Its positive part is integrable by comparison to \(V\). At zero rate \(D(Q\Vert r_*)=0\) implies \(r_*=Q\) by the equality condition for relative entropy on the extended probability space. Hence \(V\) is a nonnegative supermartingale under \(Q^\infty\). Its maximal inequality for crossing \((1-\epsilon)\gamma\), followed by \(\epsilon\downarrow0\), proves the assertion for \(M\).

If \(0 < G(Q) < \infty\), a finite mean \(T=T_\gamma\) under \(Q^\infty\) gives \(E_Q\log L_T=G(Q)E_Q T\). The expected sum of absolute log increments up to \(T\) is \(E_Q T\) times the expected absolute increment, by independence of the increment at \(i\) from \(\{T\ge i\}\). For \(V_t/L_t\), stopping at \(T\wedge n\) and using Fatou yields \(E_Q(V_T/L_T)\le1\). Hence \(\log((1-\epsilon)\gamma)\le E_Q\log V_T\le G(Q)E_Q T\). Letting \(\epsilon\downarrow0\) proves the hitting-time converse. Infinite mean times already satisfy it.

## One attaining martingale

For every finite \(A\subseteq\mathcal X\) and integer \(k\ge1\), take a countable dense subset of \(\{f\in\mathcal F_A:f\ge2^{-k}\}\) in the topology of coordinatewise convergence. The subspace has a countable base inherited from the countable product of real lines. The dense subsets consist of feasible factors themselves. If \(A\subseteq J\) and \(f\in C\cap\mathcal F_A\), choose \(k\) with \(2^{-k}\le\inf f\). There is a pointwise approximating sequence of selected factors with the same lower bound \(2^{-k}\), so Fatou shows that the supremum of their expected logs is at least \(E_Q\log f\). Thus the countable bank recovers (2) for every \(Q\).

Branch \(j\) uses \(f_j\) from the first round after all symbols in \(A_j\) have appeared. It starts at one and holds cash until then. Under \(P^\infty\), it is a mean-one martingale if \(P\) is live for \(A_j\), and equals one almost surely if \(P\) misses a symbol in \(A_j\). Let \(B_j(h)\) be its value at history \(h\). Enumerate the finite histories as \(h_1,h_2,\ldots\). Using unnormalized weights
\[
 w_j=\frac{2^{-j}}{1+\max_{i\le j}B_j(h_i)}
\]
for branches and weight one for cash, normalize by \(1+\sum_jw_j\). At \(h_i\) the tail of weighted contributions over \(j\ge i\) is bounded by \(\sum_{j\ge i}2^{-j}\). The finitely many preceding terms are finite. Monotone convergence for conditional expectations proves the exact martingale property of the mixture under each null. Every branch has positive weight and the mixture has a positive cash floor.

For \(A_j\subseteq J\), its activation time has finite mean under \(Q^\infty\). The time to see all symbols in a finite set is at most the sum of their first arrival times, each with finite geometric mean. The observations after activation are iid \(Q\) by independence after the stopping time. The log of its factor is bounded below. The strong law for upper truncations, followed by an increasing truncation level, shows that the branch's liminf growth rate is at least \(E_Q\log f_j\), allowing infinity. Combining these statements for countably many branches yields a mixture liminf of at least \(G(Q)\) almost surely. The positive cash floor and Fatou give the same liminf for expected log growth. Together with the converse this proves the growth limits.

For the hitting bound, choose a branch with \(A_j\subseteq J\) and \(E_Q\log f_j>0\). For a sufficiently large finite \(b>0\), the bounded increments \(Y_i=\min(\log f_j(X_i),b)\) after activation have mean \(\mu_b>0\). Their partial sums are a lower bound on the branch log capital. For the first passage time \(S\) to height \(a>0\) of these sums,
\(\mu_b E(S\wedge n)= E\sum_{i=1}^{S\wedge n}Y_i\le a+b\).
The overshoot is at most \(b\) when reached, and the sum is below \(a\) otherwise. Thus \(E S\le(a+b)/\mu_b\). Use \(a=\log\gamma\) minus the log of the normalized branch weight, and add expected activation time. First send \(\gamma\) to infinity, then approximate \(G(Q)\) with the branch means and truncation levels. This gives the upper limit in (3), including zero for infinite \(G(Q)\).

## An unbounded factor is essential

Use \(\mathcal X=\{0,1,\ldots\}\), \(Q_0(0)=1/2\), \(Q_0(m)=(3/2)4^{-m}\) for \(m\ge1\), and the null laws
\[
 P_m=\tfrac12\big[(1-2^{-m})\delta_0+2^{-m}\delta_m\big]
                         +\tfrac12 Q_0,\qquad m\ge1 .
\]
Every \(P_m\) has full support. If \(f\) is a positive exact factor, \(E_{Q_0}f\) is finite and the equalities imply \(f(0)=a\), \(f(m)=a+b2^m\) for \(m\ge1\) with a common \(b\). Positivity forces \(a>0\), \(b\ge0\). Since \(\sum_{m\ge1} Q_0(m)2^m=3/2\), the mean-one constraint reads \(a+5b/4=1\). Bounded factors require \(b=0\), hence \(f=1\). For \(Q=\delta_1\), the unrestricted supremum of the value at symbol one is \(\sup_{0 < a\le1}[a+(8/5)(1-a)]=8/5\). The exact growth rate is \(\log(8/5)\), and \(r_*=(5/8)\delta_1\). The optimizing factor value lies in the closure on the alternative support. Each feasible factor with \(0 < a < 1\) is available to the mixture.

## Related results

Larsson, Ramdas and Ruf establish the static numéraire and reverse information projection for inequality-constrained e-variables. Their bipolar language and numéraire comparison are direct precedents for (1) and the entropy argument. Here the feasible factors are constrained by simultaneous equalities and their convex union depends on the finite supports that become visible. The product-topology recovery and pathwise finite mixture implement the union as a common raw-filtration exact capital. [Larsson–Ramdas–Ruf, The Annals of Statistics, 2025](https://doi.org/10.1214/24-AOS2487)

Zhang, Ramdas and Wang give exact-martingale implications of static signed-span separation in §7, Corollary 7.1. The present formula treats history-specific restrictions and unbounded exact factors for an arbitrary null family on a countable alphabet. [Zhang–Ramdas–Wang, The Annals of Statistics 52(5), 2241–2267, 2024](https://doi.org/10.1214/24-AOS2434)

Ramdas's Theorems 3.1 and 3.23 construct reduced-filtration supermartingales or e-processes from bounded block scores. Proposition 3.24 gives a hitting-time converse for every level-alpha sequential test in terms of its intrinsic block-growth rate, and matches that converse under countable block recovery. Its converse therefore has a wider class of tests than the converse in this paper. Here the relevant benchmark is the exact-capital rate in (2). Ordinary truncation of a feasible factor need not preserve exactness, as the example shows. We use truncation only to estimate the log return of an already exact branch. [Ramdas, arXiv:2609.05752v2](https://arxiv.org/abs/2609.05752v2)

Waudby-Smith, Sandoval and Jordan develop instance-log-optimal testing and matching expected rejection times for finite portfolios of one-step e-values in §§2–3, using a numéraire portfolio and sublinear regret. Their Proposition 3.2 also supplies a lower bound for general stopping rules in their portfolio model. Appendix E formulates a more abstract portfolio theorem with conditions on availability of a numéraire and a regret bound. In the model here the feasible one-step family varies with observed support. The proof constructs its common effective null and a single alternative-independent attaining process without positing a finite portfolio, a regret guarantee, or a log-moment bound stronger than the finite entropy required in the converse. [Waudby-Smith–Sandoval–Jordan, arXiv:2504.02818v2](https://arxiv.org/abs/2504.02818v2)
