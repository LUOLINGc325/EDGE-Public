---
title: "Sharp Information Retention and Complete Privacy Frontiers for Symmetric Experiments"
date: "26 November 2026"
lang: en
---

## Abstract

We determine the complete uniform-input privacy frontier for every finite-input experiment whose posterior likelihood vector is invariant under all input permutations. For every real supporting slope, output relative entropy minus that slope times input relative entropy has an optimizer uniform on a nonempty support. The frontier is therefore the lower convex hull of at most \(n\) explicit support-size points, and the sharp reverse relative-entropy coefficient is a finite minimum. The channel class, posterior convexification, binary special case, and binary entropy-curvature tools are established background. We obtain exact list-experiment and one-retained-coordinate deletion formulas. For a fixed bounded nonconstant planted likelihood \(L\), the sharp global coefficient is asymptotic to \(\operatorname{Var}(L)/(2n)\), half its local counterpart, and all asymptotically attaining priors are characterized. Beyond this fixed-law regime, posterior purification yields sharp global and local coefficient limits and locally uniform fixed-budget frontiers, with a lower bound valid for every alternative prior, including priors arbitrarily close to uniformity. For any absolutely continuous signal/background pair, allowing infinite relative entropy and dimension-dependent laws, the entire planted-coordinate frontier differs by less than \(1.235\) nats from an explicit information-spectrum curve. This gives weak-limit frontier theorems without uniform integrability, Gaussian critical and macroscopic curves, and an infinite-relative-entropy example. Known recovery thresholds, convex-split likelihood-tail limits, and uniform-mixture information estimates are explicitly credited; the conclusions concern optimized all-prior retention and the complete disclosure frontier. The paper retains all-radius deletion-posterior majorization, equality and noisy sensitivity results. The global deletion-design problem with at least two retained coordinates below half retention remains unresolved.

## 1. Problems, contributions, and relation to earlier work

### 1.1. Deletion posteriors and their design

A deletion observation does not identify which positions survived. Under a uniform input prior and uniform retention of fixed size, possible source words receive posterior weights proportional to their numbers of embeddings of the observation. With nonuniform retention, these are weighted embedding sums instead. The first question studied here is which observation makes this posterior least uncertain.

Atashpendar and coauthors established binary one- and two-deletion minimum-entropy results [1]; their concluding section explicitly leaves arbitrary deletion counts open. A separate paper [2] treats fixed observed length as the input length tends to infinity. Singhvi, Sabary, Bar-Lev and Yaakobi [3] obtain finite-radius results, including the binary two-deletion minimum, and identify higher-radius extremization as a remaining direction. Their all-radius insertion minimum concerns a different posterior. The recent work of Ma and Zhang [4] addresses two-error maxima and finite three-error computations. These statements are distinguished from an all-length deletion minimum throughout this paper.

Our order comparison is stronger than a Shannon inequality: every sorted posterior partial sum is largest for a constant observation. It also allows dependent and nonuniformly located deletions, provided the retained set is independent of the input. The equality classification depends on which masks have positive weight, not on the magnitudes of those positive weights. Independent additive noise preserves the comparison and replaces equality of symbols by equality of likelihood rows.

The rearrangement tools are established background. In particular, the weighted indicator comparison in Dai, Li, Li and Yi [5, Theorem 2.6] specializes to the noiseless cylinder comparison used below. Appendix A gives the precise specialization. The elementary convex mixture of permutations and its coordinatewise application are not claimed as new general inequalities. The noise-row comparison and its general strict-convexity mechanism also belong to classical comonotonic convex-order theory [6, 7, Theorem 2.1(d),(e)]. We give a self-contained proof to establish the posterior normalization, model-specific equality classification, and noise-related endpoints.

The second question is how much a nonuniform retention design loses relative to the uniform design. The symmetrization giving optimality is elementary. For quantitative analysis we use classical subset-inclusion and Bernoulli--Laplace spectra [8--10], with a self-contained derivation. There is also a direct prior equivalence: the noiseless constant-output model becomes a coupon-collector experiment after complementing the retained set. Accordingly, its shell decomposition and global relative-entropy equality are instances of Gorle and Weissman [11, Theorem 7.5 and Corollary 7.6], not independent new information-deficit principles. We make this identification explicit. The additional calculations concern the noisy inverse squared-distance constant, the deletion-design entropy Hessian, its extremal perturbations and its proportional-length asymptotics.

### 1.2. An exact boundary for fully symmetric experiments

The global design question leads beyond deletion observations. Let \(K_i\), \(i\in[n]\), be probability laws on a common measurable space, put \(\mu=n^{-1}\sum_iK_i\), and suppose the vector \((dK_i/d\mu)_{i=1}^n\) is exchangeable under \(\mu\). This is the posterior formulation of the established fully input-permutation-symmetric channel class [20]. For a prior \(w\), write \(d(w)=D(w\Vert u_n)\) and \(b(w)=D(\sum_iw_iK_i\Vert\mu)\). The central general result, Theorem 20.1, is the exact identity
\[
\min_w\{b(w)-c d(w)\}
=\min_{1\le k\le n}\{b(w^{(k)})-c\log(n/k)\}
\qquad(c\in\mathbb R),
\]
where \(w^{(k)}\) is uniform on any \(k\)-element support. It asserts the existence of a support-uniform optimizer; flat degeneracies can have other optimizers. The pairwise binary entropy-curvature mechanism has classical antecedents in information combining [24]; the proof treats every coordinate pair using the monotonicity of \(\operatorname{arctanh}(rt)/\operatorname{arctanh}(t)\), and reduces support whenever the second-derivative obstruction is flat. It does not require independent output coordinates or a finite output alphabet.

The supporting identity determines the complete uniform-input privacy funnel, rather than only its initial slope. All achievable lower-boundary points are convex combinations of at most two support-size information points. Generic posterior convexification and symmetry methods are classical [13,14,19]; the fully symmetric channel class and posterior-orbit representation are due to [20], generalized-erasure/list mixtures occur in [22], and the complete binary BISO conclusion is already in [21]. The contribution here is the all-slope optimizer reduction for arbitrary finite input size within this established class. Full permutation invariance is essential to the argument and is stronger than transitivity or cyclic symmetry. Nearby subset-orbit reductions under local differential privacy [23] impose a different feasible constraint; no LDP-optimality conclusion is drawn here.

### 1.3. Exact specializations and a global asymptotic separation

Sections 15--17 apply the method to list experiments with an arbitrary observed list-size distribution. The fixed-list model is the partial-erasure channel of [12]. We obtain an explicit hypergeometric formula for the reverse relative-entropy coefficient, the complete extremizer classification, and the full privacy polygon. For the noiseless deletion posterior with one retained coordinate, the formula becomes a finite minimum of binomial logarithmic moments. In particular, the three-position example has a closed global optimum at the permutations of \((0,1/2,1/2)\), for every alphabet size. Known coloring-channel and entropy--extropy results [15,16], and the fixed-entropy perturbation methods discussed in [18], are adjacent results whose direction and scope must be distinguished from this supporting minimization.

Sections 18--19 treat an arbitrary fixed bounded likelihood ratio \(L=dQ/dP\): one hidden coordinate is sampled from \(Q\), and all others independently from \(P\). This experiment and its uniform-input information expansion occur in the shuffle-model literature [17]. The finite optimizer reduction gives its entire privacy polygon. A uniform lower bound over all priors, combined with a matching boundary construction, proves that its least output/input relative-entropy ratio is \(\operatorname{Var}(L)/(2n)(1+o(1))\). The local coefficient is twice as large asymptotically. We also characterize all attaining sequences by a necessary and sufficient concentration condition on squared discrepancy near excluded coordinates. A uniform diffuse-prior estimate is needed to justify that classification even for priors arbitrarily close to uniformity. The fixed-budget limit of the complete privacy curve is then \(\tfrac12\operatorname{Var}(L)(e^t-1)\) after multiplication by \(n\). The general infimum-KL privacy coefficient and its comparison with the smallest principal inertia component are prior [14]; the exact optimization, global uniform bounds, and attaining-sequence characterization are the results studied here.

### 1.4. All-prior thresholds and the entire information-spectrum frontier

The fixed bounded-law regime does not cover signals whose strength or observation count grows with dimension. Section 21 addresses this by a posterior criterion: if the largest uniform-prior posterior mass converges in distribution to a Bernoulli variable of mean \(\beta\), then both the sharp global and the local reverse coefficients converge to \(\beta\), and the complete fixed-budget frontier converges locally uniformly to \(t\mapsto\beta t\). A permutation-invariant confidence event has the same probability under every true input. Its almost-perfect symmetric decoder gives a dimension-uniform reverse KL comparison for every alternative prior; a missing-coordinate prior attains the matching limit. These bounds remain valid when the input divergence tends to zero, where an additive approximation would be insufficient.

For a triangular array of planted likelihoods, posterior purification follows when the signal information spectrum escapes every fixed strip around \(\log n\), with upper-tail mass tending to \(\beta\). This criterion requires no boundedness, finite relative entropy, or moment assumption. It transfers the classical Gaussian orthogonal-signaling transition and the repeated-observation normal window to the sharp all-prior coefficient and the complete fixed-budget frontier. The likelihood threshold and recovery probability themselves are established: [25] treats importance-sampling thresholds, [26] the exact orthogonal Gaussian decoding model, and [27,32] convex-splitting distance bounds and second-order likelihood-tail limits. In particular, [32, Theorem 3.3] also compares nonuniform position priors, but supplies an upper total-variation bound rather than the uniform-reference reverse KL lower bound studied here.

Section 22 gives a second operational consequence of the exact support theorem. For any \(Q\ll P\), with \(L=dQ/dP\), define
\[
G_n(t)=\mathbb E_Q\bigl[(\log L-\log n+t)_+-(\log L-\log n)_+\bigr].
\]
The expectation is of the bounded difference, so it exists even when \(D(Q\Vert P)=\infty\). Uniformly over all \(0\le t\le\log n\), all \(n\), and all such signal/background pairs,
\[
|\mathcal F_n(t)-G_n(t)|\le\frac54\log2+\frac1e\lt 1.235.
\]
The centered size-bias estimate uses established conditioning, Jensen, and information-spectrum ideas [28,31]; its combination with exact support optimization controls the whole frontier. Every real-valued weak limit of a rescaled signal log-likelihood therefore determines the corresponding diverging-scale frontier, without uniform integrability. The Gaussian critical curve is \(\Psi(s+t)-\Psi(s)\), where \(\Psi(x)=\varphi(x)+x\Phi(x)\); the macroscopic curve is a hinge difference. The null-mixture macroscopic hinge has antecedents in all-or-nothing Gaussian estimation [29], and dyadic mixture-entropy differences already describe prescribed pulse-position-modulation layers [30]. The complete optimization and its uniform comparison, rather than these known auxiliary quantities, are the assertions made here. A discrete example with infinite signal/background KL has full-disclosure information \(\log\log n/\zeta(2)+O(1)\).

**Scope and reading order.** Sections 2--14 give the full deletion-posterior and design analysis. Sections 15--17 solve the list experiment and the one-coordinate deletion specialization. Sections 18--19 treat a fixed bounded planted likelihood, including its \(1/n\) coefficient and all attaining sequences. Section 20 proves the full-permutation finite-support theorem independently of the special-case classifications. Sections 21--22 develop general posterior purification, dimension-dependent or unbounded planted experiments, and complete information-spectrum frontiers. A reader interested in information tradeoffs may begin with Sections 20--22. The deletion comparison assumes a uniform independent source, one observed word, and an input-independent retained set. The symmetry results require a uniform reference input and full input-permutation invariance. The fixed-law factor-of-two asymptotics still require the bounded nonconstant likelihood of Section 19; they are not asserted for every unbounded law. No conclusion is claimed for arbitrary nonuniform reference priors, merely cyclic symmetry, multiple deletion traces, or the unresolved finite \(m\ge2\) lower-half design coefficient. The auxiliary privacy curves are not deletion-channel capacity formulas. Finite computations are reproducibility diagnostics, not substitutes for the proofs.

## 2. Model, posterior, and orders

### 2.1. Weighted retention

Let \(\mathcal A\) be an alphabet of size \(q\ge2\), and fix integers \(0\le m\le n\). Write
\[
\mathcal S_{n,m}=\{S\subseteq\{1,\ldots,n\}:|S|=m\}.
\]
For \(S=\{s_1\lt \cdots\lt s_m\}\), its \(j\)-th retained coordinate is \(s_j\). Fix weights \(w_S\ge0\), and assume
\[
W=\sum_{S\in\mathcal S_{n,m}}w_S>0.
\tag{2.1}
\]
The source \(X\) is uniform on \(\mathcal A^n\). Independently, choose \(S\) with probability \(w_S/W\). In the noiseless model, the observation is \(Y_j=X_{s_j}\). Its unnormalized likelihood is
\[
F_y(x)=\sum_S w_S\prod_{j=1}^m
 \mathbf1_{\{x_{s_j}=y_j\}}.
\tag{2.2}
\]
Products over an empty set are one. Zero-weight masks are ignored in support conditions, while zero posterior entries are retained in the full vector of dimension \(q^n\).

### 2.2. Independent additive noise

For the noisy model, let \(\mathcal A=G\) be a finite abelian group of order \(q\), with additive identity \(0\). Let \(\nu:G\to[0,1]\) have total mass one. Given \(X,S\), let
\[
Y_j=X_{s_j}+Z_j,\qquad
Z_1,\ldots,Z_m\ \text{independent with common law }\nu,
\tag{2.3}
\]
independently also of \(X,S\). Define
\[
r_a(b)=\nu(a-b),\qquad
F_y^\nu(x)=\sum_S w_S\prod_{j=1}^m r_{y_j}(x_{s_j}).
\tag{2.4}
\]
Every \(r_a\) is a coordinate permutation of \(r_0\), and has sum one. The choice \(\nu=\delta_0\) recovers (2.2); no group structure is needed for the noiseless conclusions.

**Lemma 2.1 (common posterior normalizer).** In either model,
\[
Z=q^{\,n-m}W,\qquad
\sum_xF_y^\nu(x)=Z,\qquad
\mathbb P(Y=y)=q^{-m},\qquad
p_y^\nu(x):=\mathbb P(X=x\mid Y=y)=F_y^\nu(x)/Z.
\tag{2.5}
\]

*Proof.* For each mask, summing its product over the \(m\) distinct constrained coordinates gives one, and the \(n-m\) unused coordinates contribute \(q^{n-m}\). Summing mask weights gives \(Z\). The likelihood of \(y\) given \(x\) is \(F_y^\nu(x)/W\), so multiplication by \(q^{-n}\) and summation gives \(q^{-m}\). Bayes' formula proves the last identity. The same argument works for \(m=0\). \(\square\)

### 2.3. Majorization and uncertainty

For equal-length nonnegative vectors \(u,v\) with equal total mass, write \(u\succeq v\) if
\[
\sum_{j=1}^{L}u_j^\downarrow\ge
\sum_{j=1}^{L}v_j^\downarrow
\quad\text{for every }L,
\tag{2.6}
\]
where the arrows mean decreasing rearrangement. Logarithms are natural. For a probability vector \(p\), set
\[
H(p)=-\sum_xp(x)\log p(x),\qquad
H_\alpha(p)=\frac{\log\sum_xp(x)^\alpha}{1-\alpha}
\quad(0\lt \alpha\lt \infty,\ \alpha\ne1).
\tag{2.7}
\]
We use \(0\log0=0\), \(H_1=H\), \(H_0=\log|\operatorname{supp}p|\), and \(H_\infty=-\log\max_xp(x)\). Division by \(\log2\) converts any stated entropy or entropy gap to bits.

## 3. Main posterior comparison

**Theorem 3.1 (all-radius posterior majorization).** Under (2.1)--(2.4), for every observed word \(y\in G^m\) and every \(a\in G\),
\[
p_{a^m}^\nu\succeq p_y^\nu.
\tag{3.1}
\]
There is a doubly stochastic \(q^n\)-by-\(q^n\) matrix \(D_y\) such that
\[
p_y^\nu=D_y p_{a^m}^\nu.
\tag{3.2}
\]
The noiseless result holds on every alphabet of size \(q\).

*Proof.* Apply Theorem 4.2 below with one term for each positive-weight mask. At physical coordinate \(i=s_j\), the factor is \(r_{y_j}\), a permutation of the reference row \(r_a\). Aligning all such factors at every physical coordinate gives exactly \(F_{a^m}^\nu\). Theorem 4.2 supplies the doubly stochastic matrix for the unnormalized tables. Lemma 2.1 permits division by the same strictly positive \(Z\), yielding (3.2). The prefix-sum argument in Lemma 4.1 yields (3.1). For the noiseless model the rows are coordinate unit vectors, so the argument does not need group operations. \(\square\)

**Corollary 3.2 (entropy and list consequences).** For every \(\alpha\in[0,\infty]\),
\[
H_\alpha(p_{a^m}^\nu)\le H_\alpha(p_y^\nu).
\tag{3.3}
\]
For every list size \(0\le L\le q^n\), the maximum conditional success probability of a list with at most \(L\) possible source words is
\[
B_L(y)=\sum_{j=1}^{L}(p_y^\nu)_j^\downarrow,
\qquad B_L(y)\le B_L(a^m).
\tag{3.4}
\]
If guesses are made in decreasing posterior order and cost \(c_j\) is nondecreasing with the guess rank, the optimal conditional expected cost is at least its value for a constant observation.

*Proof.* Convexity of \(t^\alpha\) for \(\alpha>1\), concavity for \(0\lt \alpha\lt 1\), and convexity of \(t\log t\), applied to (3.2), give (3.3) at finite positive orders. The order-zero and infinite-order assertions follow by limits, or from support size and the first prefix sum. Choosing the \(L\) largest posterior entries proves (3.4). The rearrangement of guessing costs is optimal because swapping an inverted pair cannot increase the success-weighted cost. With \(N=q^n\), summation by parts gives
\[
\sum_{j=1}^N c_jp_j^\downarrow
=c_N-\sum_{L=1}^{N-1}(c_{L+1}-c_L)
 \sum_{j=1}^{L}p_j^\downarrow.
\tag{3.5}
\]
All coefficients of the prefix sums on the right are nonpositive. \(\square\)

These are conditional comparisons for a uniform uncoded prior. They do not supply a capacity formula or an efficient decoder for an arbitrary code.

## 4. The finite rearrangement argument

We include the general finite lemma to expose exactly what the argument uses. The order and strict-convexity mechanisms in this section are elementary finite forms of established rearrangement theory [5--7]; they are not counted as independent original general theorems.

**Lemma 4.1 (one fiber and a stochastic certificate).** Let \(b\in[0,\infty)^q\), let \(P_1,\ldots,P_t\) be permutation matrices, and let \(C,A_1,\ldots,A_t\ge0\). Put \(A=\sum_\ell A_\ell\). Then
\[
v=C\mathbf1+\sum_\ell A_\ell P_\ell b
=B(C\mathbf1+Ab),
\tag{4.1}
\]
where \(B=\sum_\ell(A_\ell/A)P_\ell\) if \(A>0\), and \(B=I\) if \(A=0\). The matrix \(B\) is doubly stochastic. Hence \(C\mathbf1+Ab\succeq v\), and the sum of any convex function of the entries cannot increase from the former vector to the latter. If \(A>0\), the convex-function inequality is strict for every strictly convex function whenever two positive-weight rows \(P_\ell b\) differ.

*Proof.* A permutation preserves \(\mathbf1\); (4.1) and both stochastic sums follow immediately. To prove the prefix assertion without a converse majorization theorem, take any set \(I\) of \(L\) output entries of \(Bu\). Its sum is \(\sum_j d_ju_j\), where \(d_j=\sum_{i\in I}B_{ij}\), \(0\le d_j\le1\), and \(\sum_jd_j=L\). Such a sum is at most the sum of the \(L\) largest entries of \(u\): moving weight from a smaller entry to a larger one cannot decrease it, until \(L\) entries have weight one. Maximize over \(I\). Jensen's inequality in each row proves the convex-function assertion. Equivalently, view (4.1) as a mixture of permuted copies of \(C\mathbf1+Ab\). Distinct positively weighted vectors differ in some coordinate, where strict Jensen applies. \(\square\)

For unit-vector rows the fiber has entries \(C+A_1,\ldots,C+A_q\); its aligned version has entries \(C+\sum A_j,C,\ldots,C\). This is the noiseless specialization. It is an established convex rearrangement, including as a consequence of [5], rather than a new inequality.

**Theorem 4.2 (alignment of nonnegative tensor sums).** For each coordinate \(i\in\{1,\ldots,n\}\), fix a nonzero nonnegative reference vector \(b_i\) on a finite set \(\mathcal X_i\). Consider a finite family of terms indexed by \(e\), with weights \(w_e\ge0\), supports \(S_e\subseteq\{1,\ldots,n\}\), and factors \(f_{e,i}\) which are permutations of \(b_i\) for \(i\in S_e\). Define
\[
F(x)=\sum_e w_e\prod_{i\in S_e}f_{e,i}(x_i),
\qquad
F_*(x)=\sum_e w_e\prod_{i\in S_e}b_i(x_i).
\tag{4.2}
\]
Then the table of \(F_*\) majorizes the table of \(F\), and \(F=D F_*\) for a doubly stochastic matrix on \(\prod_i\mathcal X_i\).

*Proof.* Align one physical coordinate at a time. On a fixed fiber in coordinate \(i\), terms omitting \(i\) give a common \(C\); terms containing \(i\) give nonnegative coefficients multiplying permutations of \(b_i\). Lemma 4.1 writes the pre-alignment fiber as a doubly stochastic image of the post-alignment fiber. Combining disjoint fibers gives a block diagonal doubly stochastic matrix on the full table. If \(F^{(k)}\) is the table after \(k\) alignments, write \(F^{(k-1)}=B_kF^{(k)}\). Thus
\[
F=B_1B_2\cdots B_n F_*.
\tag{4.3}
\]
A product of doubly stochastic matrices is doubly stochastic, since nonnegativity and both unit sums are preserved. This proves the result. At intermediate stages the factors need not encode any legitimate observation; only their nonnegative tensor form and fixed row spectra matter. \(\square\)

**Theorem 4.3 (complete equality criterion).** In Theorem 4.2, the following conditions are equivalent:

1. For every physical coordinate \(i\), all factors \(f_{e,i}\) belonging to positive-weight terms that contain \(i\) are identical as vectors.
2. The full tables of \(F\) and \(F_*\) are permutations of each other.
3. Equality holds in the sum-of-convex-functions comparison for some strictly convex function defined on the range of the tables.

When condition 1 fails, the comparison is strict for every such strictly convex function.

*Proof.* Under condition 1, choose a single coordinate permutation taking the common factor at \(i\) to \(b_i\). Unused coordinates can use the identity. Their product permutes the full table, proving condition 2; condition 2 implies condition 3. Conversely, suppose two positive-weight terms have different factor vectors at coordinate \(i\). Perform all other alignments first. For each \(j\ne i\), choose \(x_j\) with \(b_j(x_j)>0\), which exists by the nonzero assumption. At this fiber, the coefficients of both conflicting terms are strictly positive. Lemma 4.1 is then strict. All other fibers and previous alignments have a nonnegative gap, so the full comparison is strict. This disproves condition 3 and proves the last assertion. \(\square\)

## 5. Equality for deletion observations

### 5.1. The rank compatibility graph

Let \(\mathcal S_+=\{S:w_S>0\}\). If \(i\in S\), write \(\rho_S(i)\) for the rank of \(i\) in \(S\). Define the graph \(\Gamma_w\) on vertices \(\{1,\ldots,m\}\) by joining distinct \(j,k\) whenever there are \(S,T\in\mathcal S_+\) and \(i\in S\cap T\) with
\[
\rho_S(i)=j,\qquad \rho_T(i)=k.
\tag{5.1}
\]
Repeated edges have no effect. The graph is empty when \(m=0\), and isolated vertices are allowed.

**Lemma 5.1 (noise stabilizer).** The set
\[
H_\nu=\{h\in G:\nu(z+h)=\nu(z)\ \text{for every }z\in G\}
\tag{5.2}
\]
is a subgroup of \(G\), and \(r_a=r_b\) exactly when \(a-b\in H_\nu\).

*Proof.* Zero is a period. Sums of periods are periods, and replacing \(z\) by \(z-h\) shows that a negative period is a period. For the second assertion, \(r_a(x)=r_b(x)\) for all \(x\) is exactly \(\nu(z+(a-b))=\nu(z)\) for all \(z=b-x\). \(\square\)

**Theorem 5.2 (all finite positive-order minimizers).** Fix \(0\lt \alpha\lt \infty\), including \(\alpha=1\). In the noisy model, \(y\) minimizes \(H_\alpha(p_y^\nu)\) exactly when the quotient label \(y_j+H_\nu\) is constant on each connected component of \(\Gamma_w\). The same condition is equivalent to equality of the sorted posterior profiles with a constant observation.

In the noiseless model, the condition is that \(y_j\) itself be constant on each component.

*Proof.* Theorem 4.3 says equality of strictly convex sums is equivalent to identical rows whenever two supported masks use the same physical coordinate. This is precisely \(r_{y_j}=r_{y_k}\) along every edge of \(\Gamma_w\). Lemma 5.1 translates this into equality modulo \(H_\nu\); edges give the component condition. For entropy, use respectively the strictly convex functions \(t\log t\), \(t^\alpha\) when \(\alpha>1\), and \(-t^\alpha\) when \(0\lt \alpha\lt 1\). The common normalization is positive, and the logarithm in Rényi entropy is strictly increasing, so equality has the same condition. In the noiseless model distinct symbol indicators are distinct rows. \(\square\)

**Corollary 5.3 (full support and boundary cases).** If every \(m\)-subset has positive weight and \(1\le m\lt n\), then \(\Gamma_w\) is connected. Thus:

- Without noise, exactly the \(q\) constant words minimize every finite positive-order entropy.
- With noise, the minimizers are exactly words whose symbols all lie in a single coset of \(H_\nu\).
- If \(H_\nu=\{0\}\), these are again exactly the constant words; if \(\nu\) is uniform, every output has the uniform posterior.

When \(m=n\), every observation has the same posterior spectrum; without noise it is a point mass, while with noise \(H_\alpha(p_y^\nu)=nH_\alpha(\nu)\). When \(m=0\), there is a single observation and its posterior is uniform on \(G^n\).

*Proof.* For \(1\le r\lt m\), use masks
\[
S=\{1,\ldots,m+1\}\setminus\{r\},\qquad
T=\{1,\ldots,m+1\}\setminus\{r+2\}.
\]
At coordinate \(r+1\), their ranks are \(r\) and \(r+1\). Hence all adjacent graph vertices are joined; a one-vertex graph is connected as well. Apply Theorem 5.2. If \(m=n\), the sole mask retains everything and the posterior is a product of permuted noise rows; additivity follows directly from (2.7), including the endpoints. The noiseless and empty-output cases follow from (2.5). \(\square\)

For example, when \(n=4,m=2\) and only \(\{1,3\}\) and \(\{1,4\}\) have positive weight, \(\Gamma_w\) has two isolated vertices. Every output, including a nonconstant one, has the minimum entropy. Positive mask support is therefore material to uniqueness.

## 6. The infinite- and zero-order endpoints

Let \(M=\max_z\nu(z)>0\), and put \(A_a=\operatorname{argmax}_{b\in G}r_a(b)\). Define
\[
I_i(y)=\bigcap_{\substack{S\in\mathcal S_+\\i\in S}}
 A_{y_{\rho_S(i)}}.
\tag{6.1}
\]
For an unused coordinate the intersection is \(G\).

**Theorem 6.1 (min-entropy and its equality cases).** For every mask distribution,
\[
\min_y H_\infty(p_y^\nu)
=(n-m)\log q-m\log M.
\tag{6.2}
\]
An output attains this minimum if and only if every \(I_i(y)\) is nonempty.

*Proof.* Each mask term is at most \(w_SM^m\), so \(F_y^\nu(x)\le WM^m\). For a constant output, choose every input coordinate at a maximizer of the corresponding row, attaining this bound. Divide by \(Z\) to obtain (6.2). For equality in the weighted sum, each positive-weight term must attain its own upper bound. Since every factor is at most \(M>0\), this happens exactly when every involved factor equals \(M\). The choices for distinct physical coordinates separate, giving (6.1). The \(m=0\) case is included. \(\square\)

In the noiseless model the maximizing sets are singletons, so this is exactly the graph condition in Theorem 5.2. With noise it can be weaker. For \(G=\mathbb Z/3\mathbb Z\), \(\nu=(1/2,1/2,0)\), \(n=3,m=2\), and full mask support, the nonconstant output \(01\) satisfies (6.1). Indeed the required rows at the middle coordinate have maximizing sets \(\{0,2\}\) and \(\{0,1\}\), which intersect. Its finite positive-order entropy is nevertheless strictly above the minimum, because the rows differ and \(H_\nu\) is trivial.

**Lemma 6.2 (zero-order noiseless boundary).** Under uniform masks, every noiseless observation \(y\in\mathcal A^m\) has the same posterior support size
\[
K_{n,m,q}=\sum_{r=m}^{n}\binom nr(q-1)^{n-r}.
\tag{6.3}
\]
Thus the order-zero minimum need not have the strict minimizers of Theorem 5.2.

*Proof.* Greedily match \(y\) from left to right while scanning a source word. A source that fails to contain \(y\) matches exactly \(r\lt m\) letters. There are \(\binom nr\) choices of matching positions, exactly one letter choice at each match, and \(q-1\) choices at each nonmatch. The target letter at each stage is determined by the previous matches, so this counts each failing word exactly once. Subtract \(\sum_{r=0}^{m-1}\binom nr(q-1)^{n-r}\) from \(q^n\), and use the binomial theorem. The empty-target case is immediate. \(\square\)

If the noise has full support, every posterior has support \(q^n\), so all order-zero entropies also tie. No universal strict equality classification at order zero is claimed.

## 7. Exact minimum values for uniform masks

### 7.1. Noiseless spectrum

Set \(w_S=1\), so \(W=\binom nm\). For \(0\le r\le n\), define
\[
b_r=\binom rm,\qquad d_r=\binom nr(q-1)^{n-r},\qquad
Z=q^{n-m}\binom nm,
\tag{7.1}
\]
with \(\binom rm=0\) for \(r\lt m\).

**Proposition 7.1 (complete constant-output spectrum).** The posterior for \(a^m\) has value \(b_r/Z\) with multiplicity \(d_r\). Consequently,
\[
\min_y H(p_y)
=\log Z-\frac1Z\sum_{r=m}^n d_rb_r\log b_r,
\tag{7.2}
\]
and, for \(0\lt \alpha\lt \infty,\alpha\ne1\),
\[
\min_y H_\alpha(p_y)
=\frac{\log\!\left(\sum_{r=m}^n d_rb_r^\alpha\right)
             -\alpha\log Z}{1-\alpha}.
\tag{7.3}
\]
The endpoint values are \(\log K_{n,m,q}\) at order zero and \((n-m)\log q\) at order infinity. An equivalent Shannon formula is
\[
\min_y H(p_y)
=(n-m)\log q+\log\binom nm
-\mathbb E\log\binom{m+B}{m},
\quad B\sim\operatorname{Binomial}(n-m,1/q).
\tag{7.4}
\]

*Proof.* A source with \(r\) occurrences of \(a\) has exactly \(\binom rm\) embeddings of \(a^m\), and there are \(d_r\) such sources. This proves the spectrum and (7.2)--(7.3). The endpoints follow from Lemma 6.2 and Theorem 6.1. For (7.4), use
\[
\frac{d_rb_r}{Z}
=\binom{n-m}{r-m}
 (1/q)^{r-m}(1-1/q)^{n-r}.
\tag{7.5}
\]
Thus under this posterior the number of additional occurrences beyond \(m\) is distributed as \(B\). All formulas also hold at \(m=0\) and \(m=n\) using the conventions already stated. \(\square\)

**Corollary 7.2 (exact optimal list values).** Let \(T_r=\sum_{s=r}^n d_s\). For \(0\le L\le K_{n,m,q}\), choose \(r\in\{m,\ldots,n\}\) with \(T_{r+1}\le L\le T_r\), where \(T_{n+1}=0\). Then
\[
\max_y B_L(y)=
\frac{\sum_{s=r+1}^n d_sb_s+(L-T_{r+1})b_r}{Z}.
\tag{7.6}
\]
For \(L\ge K_{n,m,q}\) the value is one.

*Proof.* The \(b_r\) are nondecreasing in \(r\), so the largest entries are the levels with largest \(r\). Fill complete levels down to \(r+1\) and then take \(L-T_{r+1}\) entries of level \(r\). Theorem 3.1 shows no other observation has a larger list success probability. At shared boundaries either adjacent choice gives the same value; when \(m=0\) the levels tie and the formula still equals \(L/q^n\). \(\square\)

### 7.2. Additive-noise spectrum

For uniform masks and a type \(t=(t_b)_{b\in G}\) with \(t_b\ge0\) and \(\sum_bt_b=n\), let
\[
E_m(t)=[z^m]\prod_{b\in G}(1+\nu(b)z)^{t_b},
\qquad
N(t)=\frac{n!}{\prod_b t_b!}.
\tag{7.7}
\]

**Proposition 7.3 (exact noisy minimum spectrum).** The constant-output posterior takes the values \(E_m(t)/Z\), with multiplicities \(N(t)\), as \(t\) runs over all types. If different types have the same value their multiplicities add. Therefore (7.2)--(7.3), with the sum replaced by the corresponding sum over types, give every Shannon and finite positive-order minimum for arbitrary \(\nu\). Zero values contribute zero.

*Proof.* For a constant output \(a^m\), the likelihood is the \(m\)-th elementary symmetric polynomial of \(\nu(a-x_1),\ldots,\nu(a-x_n)\). Record how often each group element \(a-x_i=b\) appears; translation and negation are bijections, so its multiplicity is \(N(t)\). This yields (7.7). As an independent normalization identity,
\[
\sum_t N(t)\prod_b(1+\nu(b)z)^{t_b}
=\left(\sum_b(1+\nu(b)z)\right)^n=(q+z)^n.
\tag{7.8}
\]
The coefficient of \(z^m\) is \(Z\). Substitution into the entropy definitions proves the claim. These are finite exact formulas; no claim of polynomial complexity for variable alphabet size or arbitrary mask weights is made. \(\square\)

## 8. A quantitative noiseless entropy gap

For a physical coordinate \(i\), let \(\mathcal C_i(y)\) contain unordered pairs of distinct positive-weight masks \(\{S,T\}\) such that \(i\in S\cap T\) and
\[
y_{\rho_S(i)}\ne y_{\rho_T(i)}.
\]

**Theorem 8.1 (weighted conflict lower bound).** In the noiseless model,
\[
H(p_y)-H(p_{a^m})
\ge
\max_{1\le i\le n}
\frac1{W^2}\sum_{\{S,T\}\in\mathcal C_i(y)}
w_Sw_Tq^{\,m-|S\cup T|}.
\tag{8.1}
\]
If \(n=0\), the maximum is interpreted as zero. This bound is explicit but is not asserted to be sharp.

*Proof.* Fix \(i\), and align every other physical coordinate first. On a remaining fiber \(x_{-i}\), write the entries as \(C+A_1,\ldots,C+A_q\). All table entries lie in \([0,W]\). For \(\phi(t)=t\log t\), the continuous function
\[
g(t)=\phi(t)-t^2/(2W)
\]
is convex on \([0,W]\), since \(g''(t)=1/t-1/W\ge0\) for \(0\lt t\le W\). Lemma 4.1 for \(g\) implies that the final fiber gap for \(\phi\) is at least
\[
\frac{(C+\sum_bA_b)^2+(q-1)C^2-\sum_b(C+A_b)^2}{2W}
=\frac1W\sum_{a\lt b}A_aA_b.
\tag{8.2}
\]
An arbitrary ordering of the alphabet is used only to count unordered pairs once. For a conflicting pair \(S,T\), the coefficient product after all other alignments is
\[
w_Sw_T\prod_{j\in(S\cup T)\setminus\{i\}}
\mathbf1_{\{x_j=a\}},
\]
whose sum over \(x_{-i}\) is \(w_Sw_Tq^{n-|S\cup T|}\). Every earlier alignment has a nonnegative \(\phi\)-gap. Divide the total gap by \(Z=q^{n-m}W\), using
\[
H(p_y)-H(p_{a^m})
=Z^{-1}\left(\sum_x\phi(F_{a^m}(x))-\sum_x\phi(F_y(x))\right).
\]
This proves (8.1) for the chosen \(i\); maximize over \(i\). When there is no coordinate, both sides are zero. \(\square\)

The right side is positive exactly when the rank graph has an edge joining unequal labels. Thus it also supplies a quantitative witness for the strict Shannon conclusion. Its scale is invariant under a common rescaling of all mask weights.

## 9. Assumption boundaries and small examples

### 9.1. Nonuniform priors

**Example 9.1 (a nonconstant observation beats both constants).** Let \(n=3,m=2\), take uniform deletion masks, and give the four source words \(001,100,110,111\) equal prior probability \(1/4\), with zero probability elsewhere. Given \(01\), only \(001\) is possible, so its posterior entropy is zero. Given \(00\), the posterior is uniform on \(001,100\), so its entropy is \(\log2\). Given \(11\), posterior weights on \(110,111\) are \(1/4,3/4\), with strictly positive entropy. Hence neither constant observation minimizes entropy.

These statements follow by directly counting embeddings: \(001\) contains \(01\) twice; the two supported \(00\) supersequences each contain it once; and \(110,111\) contain \(11\) once and three times. Mixing this prior with a sufficiently small positive multiple of the uniform prior gives a full-support example with the same strict comparisons, by continuity of finite posterior entropy at these positive output probabilities.

### 9.2. Multiple traces

**Example 9.2 (two observations change the extremizer).** Let \(n=3,m=2\), retain uniformly and independently in two traces of the same uniform binary source. Given the pair \((01,10)\), the posterior is uniform on \(010,101\), and has entropy \(\log2\). Given \((00,00)\), the positive embedding-product weights are \(9,1,1,1\), on \(000,001,010,100\). Its entropy is
\[
\log12-\tfrac34\log9=\log(4/\sqrt3)>\log2.
\tag{9.1}
\]
Thus repeating the same constant observation need not minimize posterior entropy in a two-trace problem. The second trace reweights the source-dependent likelihood, and its normalizer depends on the pair of observations.

### 9.3. A visible finite majorization comparison

**Example 9.3 (one deletion from three bits).** For \(n=3,m=2\) and uniform masks, the sorted noiseless likelihood table for \(00\) is
\[
(3,1,1,1,0,0,0,0),
\]
whereas that for \(01\) is
\[
(2,2,1,1,0,0,0,0).
\]
Both have normalizer six. Their second and later nontrivial prefix sums can coincide even though Shannon entropy is strictly ordered. Strict entropy therefore does not mean every prefix inequality is strict.

The three examples are boundary checks, not substitutes for the arbitrary-parameter proofs. Likewise, nonnegative mask weights, one occurrence of a physical coordinate per tensor term, and the common noise-row spectrum are used in the proof. Arbitrary content-dependent masks or correlated substitutions require a separate argument.

## 10. Optimal retention design and noisy sensitivity

In Sections 10--14, normalize the retention weights to sum to one. Thus the symbols \(w_S\) now denote probabilities. This does not restrict the earlier model. We assume \(0\lt m\lt n\) unless stated otherwise.

### 10.1. Design symmetrization

Let \(G\) be a finite abelian group of order \(q\ge2\), let \(0\lt m\lt n\), and put
\[
\mathcal S=\binom{[n]}m,\qquad N=\binom nm,\qquad u_S=1/N.
\]
The input is exactly uniform on \(G^n\). Independently select a retained set
with probability distribution \(w=(w_S)_{S\in\mathcal S}\). The retained
letters, in their original order, receive independent additive noise with
common law \(\nu\). Zero noise probabilities and zero mask weights are
allowed. For \(S=\{s_1\lt \cdots\lt s_m\}\), the posterior is
\[
p_y^w(x)=q^{m-n}\sum_Sw_S\prod_{j=1}^m\nu(y_j-x_{s_j}).
\tag{10.1}
\]
Every observation has probability \(q^{-m}\), since summing each mask product
over the source gives \(q^{n-m}\).

Fix \(a\in G\), set \(b(z)=\nu(a-z)\), and write
\[
f_S(x)=q^{m-n}\prod_{i\in S}b(x_i),\qquad
p_w=p_{a^m}^w=\sum_Sw_Sf_S.
\tag{10.2}
\]
Each \(f_S\) is a probability vector. The preceding observation-comparison
theorem gives \(p_w\succeq p_y^w\) for every \(y\). Thus a constant observation
minimizes each Rényi entropy and maximizes every sorted posterior prefix sum
for each fixed design.

**Theorem 10.1 (uniform-mask symmetrization).** Let the coordinate action be
\((\sigma x)_i=x_{\sigma^{-1}i}\), and define
\((P_\sigma f)(x)=f(\sigma^{-1}x)\). Then
\[
P_\sigma f_S=f_{\sigma S},\qquad
p_u=\frac1{n!}\sum_{\sigma\in S_n}P_\sigma p_w.
\tag{10.3}
\]
In particular, \(p_w\succeq p_u\) for every \(w\).

*Proof.* The first identity follows by changing the product's coordinate
indices. For a fixed mask \(T\), its coefficient in the average is
\[
\frac1{n!}\sum_\sigma w_{\sigma^{-1}T}
=\frac{m!(n-m)!}{n!}\sum_Sw_S=\frac1N.
\]
The average of permutation matrices is doubly stochastic. The factors in
(10.2) are identical at all retained coordinates, so no order issue arises.
This covariance is only being asserted for a constant observation. \(\square\)

**Corollary 10.2 (simultaneous minimax design).** Write
\(B_L(p)=\sum_{j=1}^Lp_j^\downarrow\). For every
\(\alpha\in[0,\infty]\) and every integer \(0\le L\le q^n\),
\[
\max_w\min_yH_\alpha(p_y^w)=H_\alpha(p_u),\qquad
\min_w\max_yB_L(p_y^w)=B_L(p_u).
\tag{10.4}
\]
If \(\nu\) is nonuniform, \(u\) is the unique optimizer of the entropy
objective for every finite positive order \(0\lt \alpha\lt \infty\).

*Proof.* The observation comparison identifies the two fixed-design
objectives with \(H_\alpha(p_w)\) and \(B_L(p_w)\). Apply (10.3), Schur
concavity, and the prefix inequalities. Equality in the finite-order entropy
comparison forces all vectors \(P_\sigma p_w\) in (10.3) to coincide, by
strict Jensen applied to \(t\log t\), \(t^\alpha\) for \(\alpha>1\), or
\(-t^\alpha\) for \(0\lt \alpha\lt 1\). These functions are strictly convex on
their closed nonnegative domains, including zero entries. Since the identity
permutation occurs, equality implies \(p_w=p_u\). The injectivity in
Theorem 10.4 below then forces \(w=u\) for nonuniform noise. \(\square\)

The uniqueness assertion deliberately excludes both endpoints and individual
list objectives. If \(\nu\) is uniform, every \(p_y^w\) equals the uniform
source distribution. For every noise law and every \(w\), with
\(M=\max_z\nu(z)\),
\[
\max_xp_w(x)=q^{m-n}M^m,\qquad
\min_yH_\infty(p_y^w)=(n-m)\log q-m\log M.
\tag{10.5}
\]
Indeed every mask product is at most \(M^m\), and putting every input
coordinate at a maximizer of \(b\) attains this value simultaneously.
Thus all designs tie at order infinity and for the worst-observation
\(L=1\) objective. At order zero, full-support noise also makes all designs
tie. Periodic but nonuniform noise does not invalidate finite-order
uniqueness.

### 10.2. Exact Gram matrix and sharp inverse constant

All Euclidean norms use counting measure, not normalized counting measure.
Define
\[
\beta=\sum_z\nu(z)^2,\qquad \rho=q\beta.
\]
Then \(1\le\rho\le q\), and \(\rho=1\) precisely for uniform noise.

**Lemma 10.3 (channel Gram identity).** For masks \(S,T\),
\[
\langle f_S,f_T\rangle=q^{-n}\rho^{|S\cap T|}.
\tag{10.6}
\]
In particular, for \(\delta=w-u\),
\[
\|p_w-p_u\|_2^2=q^{-n}\delta^{\mathsf T}K_m(\rho)\delta,\qquad
K_m(\rho)_{S,T}=\rho^{|S\cap T|}.
\tag{10.7}
\]

*Proof.* An intersection coordinate contributes \(\beta\) to the sum of
\(f_Sf_T\), a coordinate in exactly one mask contributes one, and an unused
coordinate contributes \(q\). If \(r=|S\cap T|\), the scalar factor is
\[
q^{2(m-n)}q^{n-2m+r}\beta^r=q^{-n}(q\beta)^r.
\]
Expand the squared norm of \(\sum_S\delta_Sf_S\). \(\square\)

**Theorem 10.4 (sharp design sensitivity).** Put
\[
d=\min(m,n-m),\qquad
\lambda_*=\rho^{\max(2m-n,0)}(\rho-1)^d.
\tag{10.8}
\]
For every zero-sum real vector \(\delta\),
\[
\delta^{\mathsf T}K_m(\rho)\delta\ge\lambda_*\|\delta\|_2^2.
\tag{10.9}
\]
This constant is best possible on the zero-sum subspace. Consequently,
\[
\boxed{\ \|p_w-p_u\|_2^2\ge q^{-n}\lambda_*\|w-u\|_2^2.\ }
\tag{10.10}
\]
For \(\rho>1\), nonuniform strictly positive probability designs attain
equality in (10.10). Thus its coefficient remains sharp on the actual
probability simplex. In particular \(w\mapsto p_w\) is injective whenever
\(\nu\) is nonuniform.

*Proof.* First suppose \(m\le n/2\). Let \(I_{t,m}\) be the inclusion
matrix, with rows indexed by \(t\)-subsets and columns by \(m\)-subsets.
Its entries are \(\mathbf1_{\{R\subseteq S\}}\). Since
\((I_{t,m}^{\mathsf T}I_{t,m})_{S,T}=\binom{|S\cap T|}{t}\), the binomial
theorem gives
\[
K_m(\rho)=\sum_{t=0}^m(\rho-1)^t
                 I_{t,m}^{\mathsf T}I_{t,m}.
\tag{10.11}
\]
The \(t=m\) term is \((\rho-1)^mI\), while all other terms are positive
semidefinite. For \(0\le t\le m-1\), direct counting gives
\[
I_{t,m-1}I_{m-1,m}=(m-t)I_{t,m}.
\tag{10.12}
\]
Thus \(\ker I_{m-1,m}\) is killed by all lower inclusion matrices,
including the all-ones row \(I_{0,m}\). It contains a nonzero vector
because \(\binom nm>\binom n{m-1}\). Every such vector is zero-sum and
attains equality in (10.9).

If \(m>n/2\), complement the masks. The identity
\[
|S\cap T|=2m-n+|S^c\cap T^c|
\tag{10.13}
\]
makes \(K_m(\rho)\) permutation-similar to
\(\rho^{2m-n}K_{n-m}(\rho)\). Complementation preserves norm and zero
sum, proving the stated coefficient and its optimality. If \(\rho=1\),
the matrix is all ones, its quadratic form vanishes on the zero-sum
subspace, and the best coefficient is zero.

For an explicit probability witness, choose \(d\) disjoint pairs
\(\{1,2\},\ldots,\{2d-1,2d\}\). On \(d\)-subsets define \(v_R=0\) unless
\(R\) chooses exactly one point from each pair; otherwise set
\[
v_R=(-1)^{|\{j:2j\in R\}|}.
\tag{10.14}
\]
Each relevant \((d-1)\)-subset has two opposite-sign completions.
Therefore \(I_{d-1,d}v=0\), \(\sum_Rv_R=0\), and
\(\|v\|_2^2=2^d\). When \(m>d\), transfer this vector by complements.
The design
\[
w_S=\frac{2+v_S}{2N}
\tag{10.15}
\]
is strictly positive, has total mass one, and is nonuniform. It satisfies
\[
\|w-u\|_2^2=\frac{2^d}{4N^2},\qquad
\|p_w-p_u\|_2^2=q^{-n}\lambda_*\frac{2^d}{4N^2}.
\tag{10.16}
\]
This also proves the probability-simplex sharpness assertion. \(\square\)

For \(\rho>1\), equality in (10.9) holds exactly on
\(\ker I_{m-1,m}\) when \(m\le n/2\), or on its complemented
\(\ker I_{d-1,d}\) version otherwise: the nonnegative difference in (10.11)
contains a positive multiple of
\(\|I_{m-1,m}\delta\|_2^2\), and (10.12) handles the converse.

An equivalent channel interpretation of (10.11) is
\[
q^n\|p_w-p_u\|_2^2
=\sum_{t=1}^m(\rho-1)^t
 \sum_{|R|=t}\left(\sum_{S\supseteq R}(w_S-u_S)\right)^2.
\tag{10.17}
\]
The inner contrasts are differences in retention probabilities of
\(t\)-coordinate subsets. This uses classical inclusion algebra, not a
new general Johnson-matrix method; see the background in [8--10].

### 10.3. Shannon regret and a nonsharp global estimate

All logarithms here are natural. Define
\[
\mathcal R(w)=H(p_u)-\min_yH(p_y^w)=H(p_u)-H(p_w).
\]

**Theorem 10.5 (exact regret and a global lower bound).** For every \(w\),
\[
\mathcal R(w)=D(p_w\|p_u)
\ge \frac{\lambda_*}{2(qM)^m}\|w-u\|_2^2.
\tag{10.18}
\]
The entropy-bound coefficient is not claimed to be sharp. For fixed
nonuniform noise, the displayed lower bound is strict whenever \(w\ne u\).

*Proof.* The mixture representation gives
\[
p_w\le N(\max_Sw_S)p_u,
\]
so \(\operatorname{supp}p_w\subseteq\operatorname{supp}p_u\) and KL is
finite, even if \(\nu\) has zeros. The function \(\log p_u\) on that
support is invariant under physical-coordinate permutations. Extend it by
zero off the support; it is then a finite-valued invariant function on
the finite source space. By (10.3),
\[
\sum_xp_w(x)\log p_u(x)=\sum_xp_u(x)\log p_u(x),
\tag{10.19}
\]
with both sums restricted to the support. Expanding KL proves the first
equality in (10.18).

Both probability vectors have entries at most
\[
B=q^{m-n}M^m=q^{-n}(qM)^m.
\]
The function \(f(t)=t\log t\), continuously extended by \(f(0)=0\), is
\(1/B\)-strongly convex on \([0,B]\), because
\(f(t)-t^2/(2B)\) is convex. On the support of \(p_u\), the tangent
inequality at \(p_u(x)>0\), followed by summation and
\(\sum_x(p_w-p_u)=0\), yields
\[
D(p_w\|p_u)\ge\frac1{2B}\|p_w-p_u\|_2^2.
\tag{10.20}
\]
The support complement contributes zero. Substituting (10.10) proves the
bound. If the vectors differ, on a nondegenerate segment between differing
entries one has \(f''(t)=1/t>1/B\) in its interior, so (10.20) is strict.
For nonuniform noise, injectivity excludes equality of the vectors when
\(w\ne u\). \(\square\)

The exact \(L^2\) coefficient in Theorem 10.4 must not be confused with the
nonsharp Shannon coefficient in Theorem 10.5. Entropy in bits requires
dividing (10.18) by \(\log2\).


When \(m=0\) or \(m=n\), there is only one mask law and no nonzero design contrast. Its entropy is respectively \(n\log q\) or \(nH(\nu)\). The inverse-constant assertions above do not assign a smallest eigenvalue to these trivial design spaces.

## 11. Noiseless shell distributions and the known entropy-deficit identity

### 11.1. Common shell law

Fix a symbol \(a\) in an alphabet \(\mathcal A\) of size \(q\). Write
\[
 k=n-m,\qquad N=\binom nm,\qquad
 \mathcal S_l=\{T\subseteq[n]:|T|=l\},\qquad
 u_S=N^{-1}\quad(S\in\mathcal S_m).
 \tag{11.1}
\]
Let \(w=(w_S)_{S\in\mathcal S_m}\) be a probability vector. The input is uniform on \(\mathcal A^n\), independently of the retained set, whose law is \(w\). Conditional on observing \(a^m\), the posterior is
\[
 p_w(x)=q^{-k}\sum_{\substack{S\in\mathcal S_m\\S\subseteq R(x)}}w_S,
 \qquad R(x)=\{i:x_i=a\}.
 \tag{11.2}
\]
Indeed, the observation probability is \(q^{-m}\), independently of the mask. For a deterministic mask \(S\), put
\[
 p_S(x)=q^{-k}\mathbf1_{\{S\subseteq R(x)\}},
 \qquad p_w=\sum_Sw_Sp_S.
 \tag{11.3}
\]
For the uniform mask law,
\[
 p_u(x)=q^{-k}\frac{\binom{|R(x)|}{m}}N.
 \tag{11.4}
\]
The possible support is \(\Omega=\{x:|R(x)|\ge m\}\); \(p_u\) is strictly positive on \(\Omega\), and every \(p_w\) is supported there.

**Lemma 11.1 (common shell marginal).** Under every \(p_w\), the random variable \(r=|R(x)|\) has distribution
\[
 \pi_r=\binom{k}{r-m}\frac{(q-1)^{n-r}}{q^k},
 \qquad m\le r\le n.
 \tag{11.5}
\]
Conditional on \(r\), the set \(R\in\mathcal S_r\) has distribution
\[
 Q_r^w(R)=
 \frac{\displaystyle\sum_{\substack{S\in\mathcal S_m\\S\subseteq R}}w_S}
 {\binom{k}{r-m}}.
 \tag{11.6}
\]
Given \(R\), the \(n-r\) remaining symbols are uniform on
\((\mathcal A\setminus\{a\})^{n-r}\), independently of \(w\).
In particular \(Q_r^u\) is the uniform distribution \(U_r\) on \(\mathcal S_r\), and \(Q_m^w=w\).

*Proof.* Fix a mask \(S\). Its \(m\) coordinates equal \(a\), and each of the remaining \(k\) coordinates independently equals \(a\) with probability \(1/q\). This gives (11.5) before mixing over \(S\), and therefore after mixing. Alternatively, summing (11.2) over words with a given \(R\) gives
\[
 \mathbb P_{p_w}(R(x)=R)
 =q^{-k}(q-1)^{n-r}\sum_{S\subseteq R}w_S.
\]
Division by (11.5) gives (11.6). The remaining assertions follow from
\[
 \binom nr\binom rm=\binom nm\binom{k}{r-m}.
 \tag{11.7}
\]
\(\square\)

### 11.2. Exact regret and its first-shell lower bound

Let \(D(P\Vert Q)=\sum_zP(z)\log(P(z)/Q(z))\), with zero terms interpreted by continuity. Define
\[
 \mathcal R(w)=H(p_u)-H(p_w).
 \tag{11.8}
\]

**Theorem 11.2 (known deficit decomposition in posterior coordinates).** For every mask law \(w\),
\[
 \boxed{\quad
 \mathcal R(w)=D(p_w\Vert p_u)
   =\sum_{r=m}^{n}\pi_rD(Q_r^w\Vert U_r).
 \quad}
 \tag{11.9}
\]
Consequently,
\[
 \mathcal R(w)\ge
 \left(\frac{q-1}{q}\right)^kD(w\Vert u),
 \tag{11.10}
\]
and \(u\) is the unique mask law maximizing \(H(p_w)\).

*Proof.* By (11.4), \(\log p_u(x)\) depends only on \(r\). Lemma 11.1 gives the same \(r\) marginal under every \(p_w\), so
\[
 \sum_{x\in\Omega}p_w(x)\log p_u(x)
 =\sum_{x\in\Omega}p_u(x)\log p_u(x).
\]
Substitution in the definition of relative entropy gives the first equality in (11.9). For the second, (11.2), (11.4) and (11.6) show that
\[
 \frac{p_w(x)}{p_u(x)}
 =\frac{Q_r^w(R(x))}{U_r(R(x))}
 \quad(x\in\Omega).
\]
Sum the logarithm of this ratio first over words with a fixed \(R\), then over \(|R|=r\). This proves (11.9) without any positivity assumption on \(w\). Every summand is nonnegative, while the \(r=m\) term is \(\pi_mD(w\Vert u)\). Because
\(\pi_m=((q-1)/q)^k>0\), equality \(\mathcal R(w)=0\) forces \(w=u\). \(\square\)

Let the inclusion matrix \(W_{l,r}\), for \(l\le r\), have rows indexed by \(\mathcal S_r\), columns by \(\mathcal S_l\), and entries
\[
 W_{l,r}(R,S)=\mathbf1_{\{S\subseteq R\}}.
 \tag{11.11}
\]
The following equality statement already follows from the decomposition:
\[
 \mathcal R(w)=\pi_mD(w\Vert u)
 \quad\Longleftrightarrow\quad
 W_{m,m+1}(w-u)=0.
 \tag{11.12}
\]
To verify this, all \(\pi_r\) are positive. Equality in (11.10) therefore requires \(Q_r^w=U_r\) for every \(r>m\), equivalently
\(W_{m,r}(w-u)=0\) for every such \(r\). This implies the condition for \(r=m+1\). Conversely,
\[
 W_{m+1,r}W_{m,m+1}=(r-m)W_{m,r}\qquad(r>m)
 \tag{11.13}
\]
by counting intermediate \((m+1)\)-sets, so the single condition is sufficient. Section 13.1 identifies its entire kernel.

### 11.3. Identification with the coupon-collector deficit

Put \(B=S^c\), \(C=R(x)^c\), and \(P(B)=w_{B^c}\). Given the \(k\)-set \(B\), each member belongs to \(C\) independently with probability \(\eta=(q-1)/q\). This is the distinct-coupon set from Poisson sampling with mean \(\gamma=k\log q\); each coupon has independent count \(\operatorname{Pois}(\log q)\). Conditional on \(C\), the non-\(a\) values are uniform and independent of \(P\). Hence
\[
 H(p_w)=H_P(C)+k\eta\log(q-1),\qquad
 I_P(B;C)=H_P(C)-k h_2(\eta),
 \tag{11.14}
\]
where \(h_2\) is binary entropy. Subtracting at \(u\) and \(w\) identifies \(\mathcal R(w)\) with the capacity deficit in [11].

Under \(T=C\) and \(l=n-r\), the complement pushforward of \(Q_r^w\) is their subset marginal \(\mu_{P,l}\), and \(\pi_r\) is its binomial shell weight. Thus [11, Eq. (117)] is exactly (11.9). Their Eq. (119) applies when all smaller coupon marginals are uniform, equivalently \(U_m(w-u)=0\). Accordingly, the global comparison and its design equality mechanism are recovered results. Their stated model has \(k\ge2\); for \(k=1\), the direct proof above gives the elementary remaining case.

## 12. The entropy Hessian and sharp local stability

### 12.1. Hessian and uniform Taylor remainder

For \(S,T\in\mathcal S_m\), define
\[
 J_{ST}=\sum_{x\in\Omega}\frac{p_S(x)p_T(x)}{p_u(x)}.
 \tag{12.1}
\]

**Proposition 12.1 (Hessian formula).** The matrix \(J\) is
\[
 \boxed{\quad
 J=\frac{N}{q^k}\sum_{r=m}^{n}
 \frac{(q-1)^{n-r}}{\binom rm}\,W_{m,r}^{\mathsf T}W_{m,r}.
 \quad}
 \tag{12.2}
\]
It is positive definite and \(J\mathbf1=N\mathbf1\). If \(h=w-u\), \(\sum_Sh_S=0\), and \(\eta=N\|h\|_\infty\lt 1\), then
\[
 \mathcal R(u+h)=\frac12h^{\mathsf T}Jh+\mathcal E(h),
 \qquad
 |\mathcal E(h)|\le
 \frac{\eta}{6(1-\eta)^2}\,h^{\mathsf T}Jh.
 \tag{12.3}
\]
In particular, for fixed zero-sum \(\delta\),
\[
 \mathcal R(u+\epsilon\delta)
 =\frac{\epsilon^2}{2}\delta^{\mathsf T}J\delta+O(\epsilon^3).
 \tag{12.4}
\]

*Proof.* For a word with \(|R|=r\), the summand in (12.1) is
\[
 \frac{Nq^{-k}}{\binom rm}
 \mathbf1_{\{S\subseteq R,\ T\subseteq R\}}.
\]
There are \((q-1)^{n-r}\) words with a fixed \(R\), proving (12.2). The \(r=m\) summand is a positive multiple of the identity, so \(J\) is positive definite. Since \(\sum_Tp_T=Np_u\) and \(\sum_xp_S(x)=1\), its row sum is \(N\).

On \(\Omega\) put
\[
 g_h(x)=\frac{p_{u+h}(x)-p_u(x)}{p_u(x)}
 =\frac{N}{\binom rm}\sum_{S\subseteq R(x)}h_S.
 \tag{12.5}
\]
Thus \(|g_h|\le\eta\), \(\sum_xp_u(x)g_h(x)=0\), and
\[
 \sum_xp_u(x)g_h(x)^2=h^{\mathsf T}Jh.
\]
For \(|z|\le\eta\lt 1\), Taylor's theorem and
\(\big[(1+z)\log(1+z)\big]'''=-1/(1+z)^2\) give
\[
 \left|(1+z)\log(1+z)-z-\frac{z^2}{2}\right|
 \le\frac{|z|^3}{6(1-\eta)^2}.
\]
Average against \(p_u\), use \(|g_h|^3\le\eta g_h^2\), and apply (11.9). \(\square\)

### 12.2. Classical Boolean harmonics

The commutation method is established background; see, for example, Fulman [9, Section 8.1]. The following proof fixes the normalization needed for the posterior Hessian.

Equip \(V_l=\mathbb R^{\mathcal S_l}\) with the ordinary sum inner product. Define
\[
 (U_lf)(T)=\sum_{i\in T}f(T\setminus\{i\}),\quad |T|=l+1,
 \tag{12.6}
\]
\[
 (D_lf)(R)=\sum_{i\notin R}f(R\cup\{i\}),\quad |R|=l-1.
 \tag{12.7}
\]
The endpoint maps \(D_0\) and \(U_n\) are zero. Subscripts may be suppressed in compositions. By inspection \(D_{l+1}=U_l^{\mathsf T}\).

#### Commutator and harmonic chains

For \(f\in V_l\), a direct count gives
\[
 D_{l+1}U_l-U_{l-1}D_l=(n-2l)I_{V_l}.
 \tag{12.8}
\]
Indeed, the diagonal contribution is \(n-l\) in the first composition and \(l\) in the second. Each off-diagonal term replaces one member of an \(l\)-set by one nonmember and occurs once in each composition.

Taking inner products yields
\[
 \|U_lf\|_2^2=\|D_lf\|_2^2+(n-2l)\|f\|_2^2.
 \tag{12.9}
\]
Thus \(U_l\) is injective when \(l\lt n/2\). Its adjoint \(D_{l+1}\) is then surjective. For \(0\le j\le\lfloor n/2\rfloor\), put
\[
 \mathcal H_j=\ker D_j.
\]
The rank-nullity formula gives
\[
 \dim\mathcal H_j=\binom nj-\binom n{j-1},
 \qquad \binom n{-1}=0.
 \tag{12.10}
\]

For \(h\in\mathcal H_j\), induction using (12.8) gives
\[
 DU^th=t(n-2j-t+1)U^{t-1}h.
 \tag{12.11}
\]
For the induction step, apply (12.8) at level \(j+t-1\) and the induction hypothesis to \(U^{t-1}h\). The scalar becomes
\((t-1)(n-2j-t+2)+n-2j-2t+2=t(n-2j-t+1)\).
Taking an inner product with \(U^{t-1}h\) gives
\[
 \|U^th\|_2^2
 =t!\frac{(n-2j)!}{(n-2j-t)!}\|h\|_2^2
 \quad(0\le t\le n-2j).
 \tag{12.12}
\]
At the next step the coefficient in (12.11) is zero, so
\[
 U^{n-2j+1}h=0.
 \tag{12.13}
\]
All later lifts are also zero.

#### Orthogonal decomposition at level \(m\)

Put
\[
 d=\min(m,n-m),\qquad
 E_{j,m}=U^{m-j}\mathcal H_j\quad(0\le j\le d).
 \tag{12.14}
\]
The lifting map in (12.14) is injective by (12.12), so \(E_{j,m}\) has the dimension in (12.10). These spaces are pairwise orthogonal: if \(j\lt l\), repeated application of (12.11) gives
\[
 \langle U^{m-j}h,U^{m-l}h'\rangle
 =c\,\langle U^{l-j}h,h'\rangle=0
 \quad(h\in\mathcal H_j,\ h'\in\mathcal H_l),
\]
because \(l-j\ge1\) and \(D_lh'=0\).
Their dimensions sum to
\[
 \sum_{j=0}^d\left(\binom nj-\binom n{j-1}\right)
 =\binom nd=\binom nm=\dim V_m.
\]
Consequently,
\[
 V_m=\bigoplus_{j=0}^dE_{j,m}
 \quad\text{orthogonally}.
 \tag{12.15}
\]
The space \(E_{0,m}\) consists of constants; hence
\(\mathbf1^\perp=\bigoplus_{j=1}^dE_{j,m}\).

#### Inclusion-Gram eigenvalues

Each chain from an \(m\)-set to an \(r\)-set is counted \((r-m)!\) times, so
\[
 W_{m,r}=\frac{U^{r-m}}{(r-m)!}.
 \tag{12.16}
\]
Apply (12.11) repeatedly to \(U^{r-j}h\). On \(E_{j,m}\),
\[
 W_{m,r}^{\mathsf T}W_{m,r}
 =b_{j,r}I,\qquad
 b_{j,r}=\binom{n-m-j}{r-m}\binom{r-j}{m-j}.
 \tag{12.17}
\]
For \(r\le n-j\), the scalar before simplification is
\[
 \frac{1}{((r-m)!)^2}
 \frac{(r-j)!}{(m-j)!}
 \frac{(n-m-j)!}{(n-r-j)!},
\]
which equals (12.17). For \(r>n-j\), the lift vanishes by (12.13), and \(b_{j,r}=0\). Binomial coefficients with nonnegative upper argument and lower argument outside its range are understood to be zero.

### 12.3. Sharp local coefficient and near equality

**Theorem 12.2 (complete Hessian spectrum).** The eigenvalue of \(J\) on \(E_{j,m}\) is
\[
 \Lambda_j=
 \frac{N}{q^k}\sum_{r=m}^{n-j}
 \frac{(q-1)^{n-r}}{\binom rm}
 \binom{n-m-j}{r-m}\binom{r-j}{m-j},
 \quad 0\le j\le d,
 \tag{12.18}
\]
with multiplicity \(\binom nj-\binom n{j-1}\). Moreover,
\[
 N=\Lambda_0>\Lambda_1>\cdots>\Lambda_d>0.
 \tag{12.19}
\]

*Proof.* Equations (12.2), (12.15) and (12.17) give the eigenspaces and eigenvalues. For \(j\lt d\) and \(m\le r\le n-j\),
\[
 \frac{b_{j+1,r}}{b_{j,r}}
 =\frac{n-r-j}{n-m-j}\frac{m-j}{r-j}.
 \tag{12.20}
\]
The denominators are positive. The ratio is one for \(r=m\), is strictly less than one for \(r>m\), and may be zero at the end of the range. For \(r>n-j\) both eigenvalues vanish. In particular at \(r=m+1\),
\[
 b_{j,m+1}-b_{j+1,m+1}=n-2j>0.
\]
Its coefficient in (12.2) is positive. Thus each inequality
\(\Lambda_j>\Lambda_{j+1}\) is strict. Positivity also follows from the \(r=m\) term. The value \(\Lambda_0=N\) follows from the row sum of \(J\). \(\square\)

Set
\[
 \Lambda=\Lambda_d,\qquad\Gamma=\frac{\Lambda}{N}.
 \tag{12.21}
\]
The division by \(N\) is essential: \(\Lambda/2\) is the coefficient for the ordinary Euclidean norm on probability vectors, whereas \(\Gamma\) is the coefficient relative to input-mask relative entropy.

**Corollary 12.3 (best local stability constants).**
\[
 \liminf_{\substack{w\to u\\w\ne u}}
 \frac{\mathcal R(w)}{\|w-u\|_2^2}=\frac{\Lambda}{2},
 \tag{12.22}
\]
\[
 \liminf_{\substack{w\to u\\w\ne u}}
 \frac{\mathcal R(w)}{D(w\Vert u)}=\Gamma.
 \tag{12.23}
\]
For a fixed nonzero zero-sum direction \(\delta\), either limit attains its minimum exactly when \(\delta\in E_{d,m}\).

*Proof.* Orthogonality gives
\[
 \delta^{\mathsf T}J\delta
 =\sum_{j=1}^d\Lambda_j\|\delta_j\|_2^2
 \ge\Lambda\|\delta\|_2^2,
 \tag{12.24}
\]
with equality precisely on \(E_{d,m}\). The uniform remainder in (12.3) implies (12.22). The uniform mask distribution lies in the interior of the simplex, so sufficiently small positive and negative perturbations in every zero-sum direction are feasible. Finally,
\[
 D(u+\epsilon\delta\Vert u)
 =\frac{N\epsilon^2}{2}\|\delta\|_2^2+O(\epsilon^3),
\]
with an analogous uniform remainder, proving (12.23). \(\square\)

For \(d\ge2\), write \(g=\Lambda_{d-1}-\Lambda_d>0\). The same decomposition yields the quantitative statement
\[
 \delta^{\mathsf T}J\delta
 \ge\Lambda\|\delta\|_2^2+
 g\,\operatorname{dist}(\delta,E_{d,m})^2
 \qquad(\delta\perp\mathbf1).
 \tag{12.25}
\]
Thus any sequence \(w\to u\), \(w\ne u\), attains the asymptotically minimal ratio in (12.22) if and only if
\[
 \frac{\operatorname{dist}(w-u,E_{d,m})}{\|w-u\|_2}\longrightarrow0.
 \tag{12.26}
\]
For sufficiency, use the upper bound on the other eigenvalues; for necessity, use (12.25) and (12.3). When \(d=1\), the entire zero-sum space is \(E_{d,m}\), so the assertion holds trivially.

#### Explicit attaining directions

Choose \(d\) disjoint pairs \((a_i,b_i)\) in \([n]\). Define \(h\in V_d\) as the squarefree coefficient vector of
\[
 \prod_{i=1}^d(z_{a_i}-z_{b_i}).
 \tag{12.27}
\]
Thus \(h(T)\) is \(+1\) or \(-1\) when \(T\) chooses exactly one member of each pair, and is zero otherwise. The sum defining \(D_dh\) cancels the two ways to fill a missing pair, so \(h\in\mathcal H_d\). Set
\[
 \delta=W_{d,m}h=\frac{U^{m-d}h}{(m-d)!}.
 \tag{12.28}
\]
Then \(\delta\in E_{d,m}\). More explicitly,
\(\delta(S)=\prod_{i=1}^d(\mathbf1_{\{a_i\in S\}}-\mathbf1_{\{b_i\in S\}})\).
Its support consists of sets choosing one member of each pair and, when \(m>d\), containing every unpaired coordinate. Indeed, \(m>d\) means \(d=n-m\), so there are exactly \(m-d\) unpaired coordinates. In all cases,
\[
 \sum_S\delta(S)=0,\qquad
 |\operatorname{supp}\delta|=2^d,\qquad
 \|\delta\|_2^2=2^d.
 \tag{12.29}
\]
The entire segment \(u+\epsilon\delta\), \(|\epsilon|\le1/N\), is feasible. This provides concrete attaining directions without solving a nullspace numerically.

## 13. Global equality and its classical spectral interpretation

### 13.1. The recovered global comparison

**Theorem 13.1 (recovered global comparison and harmonic equality coordinates).** Suppose \(m\ge n/2\). Then
\[
 \Gamma=\left(\frac{q-1}{q}\right)^k
 \tag{13.1}
\]
and, for every probability vector \(w\),
\[
 \boxed{\quad
 H(p_u)-H(p_w)\ge\Gamma D(w\Vert u).
 \quad}
 \tag{13.2}
\]
The coefficient \(\Gamma\) is the largest possible coefficient valid for all \(w\). The complete equality set is
\[
 \boxed{\quad
 \{w\in\Delta_N:w-u\in E_{n-m,m}\}.
 \quad}
 \tag{13.3}
\]
This set contains nonuniform probability vectors, including endpoints of the segments in (12.28).

If \(m\lt n/2\), the universal lower bound (11.10) remains valid and is strict for every \(w\ne u\). No optimal global constant in that lower-half regime is asserted here.

*Proof.* By (12.17), \(U_m^{\mathsf T}U_m=W_{m,m+1}^{\mathsf T}W_{m,m+1}\) has eigenvalue
\[
 (n-m-j)(m+1-j)
 \tag{13.4}
\]
on \(E_{j,m}\). When \(m\ge n/2\), \(d=n-m=k\), and the only zero eigenvalue in (13.4) is for \(j=d\). Hence
\[
 \ker U_m=E_{d,m}.
 \tag{13.5}
\]
Equation (11.12) now gives exactly (13.3), and (11.10) gives (13.2).

For \(j=d=k\), the sum in (12.18) ends at \(r=n-d=m\), so only its \(r=m\) term survives. This proves (13.1). Every sufficiently small nonzero top-harmonic perturbation of \(u\) belongs to the equality set and has \(D(w\Vert u)>0\). Therefore a larger global coefficient is impossible.

When \(m\lt n/2\), \(d=m\lt k\), so every factor in (13.4) is positive. Thus \(\ker U_m=\{0\}\), and (11.12) forces \(w=u\). \(\square\)

**Example.** Let \(n=4\), \(m=2\), \(q=2\), and list the six masks as
\(12,13,14,23,24,34\). Put
\[
 \delta=(0,1,-1,-1,1,0),\qquad
 w_S(t)=\frac{1+t\delta_S}{6},\quad -1\le t\le1.
 \tag{13.6}
\]
This is the pair contrast for \((1,2)\) and \((3,4)\). For the whole segment, including its boundary endpoints,
\[
 H(p_u)-H(p_{w(t)})=\frac14D(w(t)\Vert u).
 \tag{13.7}
\]
The factor \(1/4\) is the probability that both unretained coordinates differ from the constant observed symbol. Only that shell detects this perturbation.

More generally, if \(\delta\in E_{d,m}\), then
\[
 W_{m,r}\delta=0\qquad(r>n-d).
 \tag{13.8}
\]
This follows from (12.13) or (12.17). In the upper half, the condition reads \(r>m\): all shells except the first lose the entire perturbation. Equations (11.9) and (13.8) explain the global equality mechanism directly.

### 13.2. Relationship to classical up/down kernels

For each \(r\ge m\), define the Markov kernel on \(\mathcal S_m\)
\[
 K_r=\frac{W_{m,r}^{\mathsf T}W_{m,r}}
 {\binom{k}{r-m}\binom rm}.
 \tag{13.9}
\]
Starting from \(S\), choose uniformly an \(r\)-set \(R\supseteq S\), then uniformly an \(m\)-set \(T\subseteq R\). This procedure has transition matrix \(K_r\). The row sums are one, and (12.2) is exactly
\[
 \frac JN=\sum_{r=m}^n\pi_rK_r.
 \tag{13.10}
\]
On \(E_{j,m}\), (12.17) gives the normalized eigenvalue
\[
 \kappa_{j,r}=
 \frac{m^{\underline j}(n-r)^{\underline j}}
 {r^{\underline j}k^{\underline j}},
 \tag{13.11}
\]
where \(v^{\underline j}=v(v-1)\cdots(v-j+1)\).

These are classical Bernoulli–Laplace eigenvalues. Khare and Zhou [8, Definition 4.16 and Theorem 4.19(2)] cover all the parameters here after complementing subsets: \(S^c\) has size \(k\), first loses \(s=r-m\) elements and then regains \(s\). Their parameters are \(N_{\mathrm{KZ}}=k\), \(\ell=(1,\ldots,1)\), and \(0\le s\le k\). Their down-up eigenvalue is exactly (13.11). This complementation also avoids extending their explicitly stated up-down parameter range. The Boolean harmonics and inclusion spectra used in Section 12.2 are established algebraic machinery [9]; Ducey et al. [10] give broader results for subset-intersection matrices and review earlier inclusion-matrix work.

Accordingly, neither (12.8), the harmonic decomposition, the inclusion spectrum, nor the generic spectrum of \(K_r\) is claimed as a new theorem of association schemes or Markov chains. The subject here is the deletion-posterior regret, its Hessian with the exact model weights, its sharp stability and equality statements, and the evaluation of its extremal coefficient. The coupon-collector equivalence in Section 11.3 is therefore also essential to the attribution of the global comparison.

## 14. Exact coefficient and proportional-length asymptotics

Write \(b=q-1\), \(a=b/q\). From (12.18),
\[
 \Gamma=
 \begin{cases}
 \displaystyle
 a^k\sum_{s=0}^{n-2m}
 \frac{\binom{n-2m}{s}b^{-s}}{\binom{m+s}{m}},
 &m\le n/2,\\[1.2ex]
 a^k,&m\ge n/2.
 \end{cases}
 \tag{14.1}
\]
Both expressions agree at \(m=n/2\).
For \(m\le n/2\), the beta-integral identity
\[
 \binom{m+s}{m}^{-1}
 =m\int_0^1t^s(1-t)^{m-1}\,dt
 \tag{14.2}
\]
and the binomial theorem give
\[
 \boxed{\quad
 \Gamma=a^{n-m}\,
 m\int_0^1(1-t)^{m-1}
 \left(1+\frac tb\right)^{n-2m}\,dt.
 \quad}
 \tag{14.3}
\]
In particular \(\Gamma>a^k\) when \(m\lt n/2\), because the sum in (14.1) then has at least one positive term besides its constant term.

**Theorem 14.1 (limiting exponent and transition point).** Fix \(q\ge2\). Let \(n\to\infty\) and \(m/n\to\theta\in(0,1)\), with integer \(0\lt m\lt n\). Then
\[
 \lim_{n\to\infty}\frac1n\log\Gamma=F_q(\theta),
 \tag{14.4}
\]
where
\[
 \boxed{
 F_q(\theta)=
 \begin{cases}
 \theta\log((q-1)\theta)
 +(1-2\theta)\log(1-2\theta)
 -(1-\theta)\log(1-\theta),
 &0\lt \theta\lt \dfrac1{q+1},\\[1.2ex]
 (1-\theta)\log\!\left(\dfrac{q-1}{q}\right),
 &\dfrac1{q+1}\le\theta\lt 1.
 \end{cases}}
 \tag{14.5}
\]
The branches agree in value and first derivative at
\(\theta_c=1/(q+1)\), but their second derivatives differ.

*Proof.* First suppose \(0\lt \theta\lt 1/2\). Eventually \(m\lt n/2\), so (14.3) applies. Define
\[
 f_\theta(t)=\theta\log(1-t)
 +(1-2\theta)\log(1+t/b),\quad 0\le t\lt 1.
 \tag{14.6}
\]
An elementary Laplace argument gives
\[
 \lim\frac1n\log\!\left[
 m\int_0^1(1-t)^{m-1}(1+t/b)^{n-2m}\,dt
 \right]=\max_{0\le t\lt 1}f_\theta(t).
 \tag{14.7}
\]
Here are the needed details. The exact exponent divided by \(n\) is
\[
 f_n(t)=\frac{m-1}{n}\log(1-t)
       +\frac{n-2m}{n}\log(1+t/b).
\]
Because \((m-1)/n\) is bounded below by a positive constant, all maximizing points lie in one compact subinterval of \([0,1)\): the first term tends to \(-\infty\) uniformly near \(1\), while the second is uniformly bounded and \(f_n(0)=0\). On that compact interval \(f_n\to f_\theta\) uniformly. The integral is at most \(\exp(n\sup f_n)\); multiplying by \(m\) changes its logarithm divided by \(n\) by \(o(1)\). For a lower bound, integrate over a fixed interval of positive length near a maximizer of \(f_\theta\), using a one-sided interval if the maximizer is \(0\). Uniform convergence gives the matching lower exponent. This proves (14.7).

The function \(f_\theta\) is strictly concave, and
\[
 f_\theta'(0)=\frac{1-(q+1)\theta}{b}.
\]
Thus the maximum is \(0\), attained at \(t=0\), when
\(\theta\ge\theta_c\). When \(\theta\lt \theta_c\), the unique maximizer is
\[
 t_*=\frac{1-(q+1)\theta}{1-\theta}.
 \tag{14.8}
\]
At that point,
\[
 1-t_*=\frac{q\theta}{1-\theta},\qquad
 1+t_*/b=\frac{q(1-2\theta)}{b(1-\theta)}.
\]
Substitute these expressions into (14.6), then add the base exponent
\((1-\theta)\log(b/q)\) from (14.3). The result is exactly (14.5).

If \(\theta>1/2\), (14.1) eventually gives
\(\Gamma=a^{n-m}\) exactly. If \(\theta=1/2\), consider the indices with \(m\le n/2\); their integral factor satisfies
\[
 1\le
 m\int_0^1(1-t)^{m-1}(1+t/b)^{n-2m}\,dt
 \le(1+1/b)^{n-2m}.
\]
Its logarithm divided by \(n\) tends to zero. At the other indices the factor is exactly one. This covers sequences approaching \(1/2\) from either side or oscillating across it.

For the seam, the derivative of the first branch is
\[
 \log\!\left(\frac{b\theta(1-\theta)}{(1-2\theta)^2}\right),
\]
which equals \(\log(q/b)\) at \(\theta_c\), the derivative of the second branch. The one-sided second derivatives at the seam are
\[
 \frac{(q+1)^3}{q(q-1)}
 \quad\text{and}\quad0.
 \tag{14.9}
\]
The values also coincide by substitution. \(\square\)

The theorem concerns fixed \(q\) and fixed limiting \(\theta\in(0,1)\). It does not cover growing alphabet size, \(m=o(n)\), or \(n-m=o(n)\).


The local expansions use the interior point \(u\), while the shell identity and global comparison allow all boundary designs. The cases \(m=0,n\) have no nonzero tangent direction and are excluded from the Hessian minimum.

## 15. Exchangeable list experiments and a curvature comparison

The one-retained-coordinate problem belongs to a broader finite experiment. Fix \(n\ge2\), let \(u\) be uniform on \([n]\), and let \(\pi=(\pi_1,\ldots,\pi_n)\) be any probability vector. Given a hidden label \(I\), draw \(r\sim\pi\) independently of \(I\), and then draw \(R\) uniformly among the \(r\)-subsets containing \(I\). The observed list \(R\) includes its own size. Write \(K_\pi\) for this channel. For an input law \(w\in\Delta_n\),
\[
 (wK_\pi)(r,R)
 =\pi_r\frac{w(R)}{\binom{n-1}{r-1}},
 \qquad
 w(R)=\sum_{i\in R}w_i.
 \tag{15.1}
\]
Under \(u\), the conditional law of \(R\) given \(r\) is uniform. The fixed-size experiment is a standard partial-erasure/list channel [12]. We do not claim a new channel model.

Put
\[
 d(w)=D(w\Vert u),\qquad
 b_\pi(w)=D(wK_\pi\Vert uK_\pi).
 \tag{15.2}
\]
Shells with \(\pi_r=0\) are omitted. With \(0\log0=0\),
\[
 b_\pi(w)
 =\sum_{r=1}^{n}\frac{\pi_r}{\binom{n-1}{r-1}}
   \sum_{\substack{R\subseteq[n]\\|R|=r}}
      w(R)\log\frac{n\,w(R)}r.
 \tag{15.3}
\]
Both functions are continuous on the simplex. This section develops a comparison for the **minimum** output-to-input relative-entropy ratio. It is different from the usual maximum contraction coefficient. In particular, the shell \(r=n-1\) is the coloring channel
\[
 w_i\longmapsto\frac{1-w_i}{n-1}.
 \tag{15.4}
\]
Its nonlinear entropy inequalities and entropy--extropy geometry have prior literature [15,16]; the all-shell-mixture supporting minimization below must be distinguished from those known model-specific results.

### 15.1. A scalar comparison

**Lemma 15.1 (translation and curvature).** For \(x>y>0\) and \(z\ge0\), define
\[
 A_z=\frac{\log((x+z)/(y+z))}{\log(x/y)},\qquad
 B_z=\frac{(x+z)^{-1}+(y+z)^{-1}}{x^{-1}+y^{-1}}.
 \tag{15.5}
\]
Then \(A_z\ge B_z\), with equality exactly when \(z=0\).

*Proof.* Let
\[
 L(x,y)=\frac{x-y}{\log x-\log y},\qquad
 H(x,y)=\frac{2xy}{x+y}
\]
be the logarithmic and harmonic means. Then
\[
 A_z=\frac{L(x,y)}{L(x+z,y+z)},\qquad
 B_z=\frac{H(x,y)}{H(x+z,y+z)}.
\]
For \(t=\log(x/y)>0\),
\[
 \frac{L(x,y)}{H(x,y)}=\frac{\sinh t}{t}.
 \tag{15.6}
\]
The function on the right is strictly increasing: the numerator of its derivative is \(t\cosh t-\sinh t\), which is zero at zero and has derivative \(t\sinh t>0\). Common addition of \(z>0\) strictly reduces \(\log(x/y)\). Comparing (15.6) before and after that addition proves the strict inequality; \(z=0\) gives equality. \(\square\)

### 15.2. Coordinate-transfer identities

Fix a law \(w\) and two of its positive coordinates \(x=w_i\), \(y=w_j\). For a subset \(T\subseteq[n]\setminus\{i,j\}\), put
\[
 z_T=\sum_{\ell\in T}w_\ell,\qquad
 a_T=\frac{\pi_{|T|+1}}{\binom{n-1}{|T|}}.
 \tag{15.7}
\]
Along \(w+t(e_i-e_j)\), all coordinates in the original support remain positive for sufficiently small \(|t|\). Terms in (15.3) that contain both \(i,j\), or neither, are constant. Differentiation of the remaining terms gives
\[
 \begin{aligned}
 b_\pi'(0)
  &=\sum_Ta_T\log\frac{x+z_T}{y+z_T},\\
 b_\pi''(0)
  &=\sum_Ta_T\left(\frac1{x+z_T}+\frac1{y+z_T}\right),\\
 d'(0)&=\log(x/y),\\
 d''(0)&=\frac1x+\frac1y.
 \end{aligned}
 \tag{15.8}
\]
Zero output probabilities outside these varying terms cause no differentiation issue: they remain identically zero along the line. Counting the subsets \(T\) also gives
\[
 \sum_Ta_T
 =\sum_{r=1}^n\pi_r\frac{n-r}{n-1}
 =:\alpha_\pi.
 \tag{15.9}
\]

If \(x>y\) and \(w\) is stationary along this line for
\(F_c=b_\pi-cd\), then
\[
 c=\sum_Ta_T A_{z_T},\qquad
 F_c''(0)
 =\left(\frac1x+\frac1y\right)
   \left(\sum_Ta_TB_{z_T}-c\right)\le0.
 \tag{15.10}
\]
If \(w\) has at least three positive coordinates and some intermediate shell
\(2\le r\le n-1\) has \(\pi_r>0\), the inequality is strict. Indeed, a set \(T\) of size \(r-1\) can include a third positive coordinate while avoiding \(i,j\); for that term \(a_T>0\) and \(z_T>0\). Thus any such stationary point with unequal positive masses has a negative feasible second derivative.

## 16. Exact global reverse relative entropy for lists

For \(1\le k\le n\), define
\[
 d_k=\log(n/k),
 \tag{16.1}
\]
and let \(H_{k,r}\) have the hypergeometric distribution
\[
 H_{k,r}\sim\operatorname{Hypergeom}(n-1,k-1,r-1).
\]
Explicitly,
\[
 \mathbb E\log(1+H_{k,r})
 =\sum_h
 \frac{\binom{k-1}{h}\binom{n-k}{r-1-h}}
      {\binom{n-1}{r-1}}\log(1+h),
 \tag{16.2}
\]
where
\(\max(0,r-1-(n-k))\le h\le\min(k-1,r-1)\).
Set
\[
 b_k=\sum_{r=1}^n\pi_r
       \left[\log(n/k)-\log r+\mathbb E\log(1+H_{k,r})\right].
 \tag{16.3}
\]
In particular, \(d_n=b_n=0\). These numbers are the information pairs generated by input laws uniform on \(k\)-element supports.

**Theorem 16.1 (global constant and all extremizers).**
Suppose \(n\ge3\) and \(\pi_r>0\) for at least one
\(2\le r\le n-1\). Then
\[
 \boxed{\quad
 c_{\pi,n}:=\inf_{\substack{w\in\Delta_n\\w\ne u}}
       \frac{b_\pi(w)}{d(w)}
   =\min_{1\le k\lt n}\frac{b_k}{\log(n/k)}.
 \quad}
 \tag{16.4}
\]
The infimum is positive and attained. Its nonuniform extremizers are exactly the laws uniform on a proper support of a size \(k\) attaining the finite minimum in (16.4). Thus equality in
\(b_\pi(w)\ge c_{\pi,n}d(w)\) holds at \(u\) and precisely at these support laws.

The common local limit at the uniform law is
\[
 \Gamma_{\pi,n}
 =\sum_{r=1}^n\pi_r\frac{n-r}{r(n-1)},
 \tag{16.5}
\]
and
\[
 0\lt c_{\pi,n}\lt \Gamma_{\pi,n}\lt \alpha_\pi.
 \tag{16.6}
\]

If instead \(\pi\) is supported on \(\{1,n\}\), including every case with \(n=2\), then
\[
 b_\pi(w)=\pi_1d(w)
 \tag{16.7}
\]
for every \(w\). The constant is \(\pi_1\), and every nonuniform input law attains it.

*Proof.* We first establish the local limit and its strict separation from the global minimum. Write \(w=u+h\), with \(\sum_i h_i=0\). For a uniform \(r\)-set \(R\), the output likelihood ratio is
\(1+(n/r)\sum_{i\in R}h_i\). The elementary sampling identity
\[
 \mathbb E_R\left(\sum_{i\in R}h_i\right)^2
 =\frac{r(n-r)}{n(n-1)}\sum_i h_i^2
 \tag{16.8}
\]
follows by expanding the square and using
\(\sum_{i\ne j}h_ih_j=-\sum_i h_i^2\).
Taylor expansion of \((1+t)\log(1+t)\), with a remainder uniform in a small neighborhood of \(u\), gives
\[
 \begin{aligned}
 D(wK_r\Vert uK_r)
 &=\frac{n(n-r)}{2r(n-1)}\|h\|_2^2
     +O(\|h\|_2^3),\\
 d(w)&=\frac n2\|h\|_2^2+O(\|h\|_2^3).
 \end{aligned}
 \tag{16.9}
\]
Here \(n\) is fixed. Summing in \(r\) proves that the ratio extends continuously to \(u\) with value (16.5).

Consider the feasible path
\[
 w_1(t)=\frac{1-(n-1)t}{n},\qquad
 w_i(t)=\frac{1+t}{n}\quad(i\ge2),\qquad
 0\lt t\lt \frac1{n-1}.
 \tag{16.10}
\]
For \(\phi(s)=s\log s\), the input and a shell's output divergences are exactly
\[
 \begin{aligned}
 d(w(t))
 &=\frac1n\phi(1-(n-1)t)+\frac{n-1}{n}\phi(1+t),\\
 D(w(t)K_r\Vert uK_r)
 &=\frac rn\phi\left(1-\frac{n-r}{r}t\right)
      +\frac{n-r}{n}\phi(1+t).
 \end{aligned}
 \tag{16.11}
\]
The expansion \(\phi(1+t)=t+t^2/2-t^3/6+O(t^4)\) yields
\[
 \frac{D(w(t)K_r\Vert uK_r)}{d(w(t))}
 =\frac{n-r}{r(n-1)}
  -\frac{n(r-1)(n-r)}{3r^2(n-1)}t+O(t^2).
 \tag{16.12}
\]
The linear coefficient is negative for every intermediate shell and zero for \(r=1,n\). Hence the mixture ratio is strictly less than \(\Gamma_{\pi,n}\) for sufficiently small positive \(t\).

The continuously extended ratio attains a minimum on the compact simplex. It is positive away from \(u\). Indeed, an intermediate shell is injective on input laws: equality of all its \(r\)-subset sums implies \(w_i=w_j\) by comparing \(T\cup\{i\}\) with \(T\cup\{j\}\). Its divergence can therefore vanish only at \(u\). The value at \(u\) is positive as well. We obtain an extremizer \(w_*\ne u\), with \(0\lt c_{\pi,n}\lt \Gamma_{\pi,n}\). Termwise comparison of (16.5) and (15.9), strict at an intermediate shell, gives \(\Gamma_{\pi,n}\lt \alpha_\pi\).

Let \(c=c_{\pi,n}\). The function \(F_c=b_\pi-cd\) is nonnegative on the simplex and vanishes at \(w_*\). Its first derivative on every feasible two-coordinate line is zero, and its second derivative is nonnegative. By (15.10), unequal positive coordinates are impossible when \(w_*\) has at least three positive entries. If it has exactly two unequal positive entries, every \(z_T=0\), and stationarity in (15.8) forces \(c=\sum_Ta_T=\alpha_\pi\), contradicting (16.6). Thus every positive coordinate of \(w_*\) is equal.

If \(w\) is uniform on \(A\subseteq[n]\), \(|A|=k\), generate \(I\) uniformly in \(A\) and then its list. Conditional on \(r\),
\[
 |R\cap A|=1+H_{k,r},\qquad
 \frac{(wK_r)(R)}{(uK_r)(R)}
 =\frac{n|R\cap A|}{rk}.
 \tag{16.13}
\]
The expectation of its logarithm gives (16.3), and the input divergence is (16.1). This proves (16.4) and both directions of the extremizer classification. The degenerate case (16.7) follows because a one-element list reveals the input and an \(n\)-element list reveals nothing. \(\square\)

The theorem gives an exact finite optimization over \(n-1\) explicit quantities, together with all optimizing distributions. No hypothesis about which proper support size minimizes (16.4) is needed.

### 16.1. The finite one-retention solution

Return to the noiseless deletion posterior with \(m=1\), and put \(p=1/q\), \(a=1-p\). Conditional on the retained position \(I\), the set \(R\) of positions equal to the observed symbol consists of \(I\) and independent Bernoulli-\(p\) inclusions of the other positions. Its shell law is
\[
 \pi_r=\binom{n-1}{r-1}p^{r-1}a^{n-r}.
 \tag{16.14}
\]
The nonmatching symbol values are ancillary. Consequently
\(D(p_w\Vert p_u)=b_\pi(w)\), exactly, rather than only to second order.

For \(k\ge1\), define the finite binomial logarithmic moment
\[
 f_p(k)=\mathbb E\log(1+\operatorname{Bin}(k-1,p)).
 \tag{16.15}
\]
For a law uniform on a \(k\)-support, the two marginal counts in (16.13) are
\(1+\operatorname{Bin}(k-1,p)\) and
\(1+\operatorname{Bin}(n-1,p)\). Their logarithmic expectations separate without requiring independence. Hence
\[
 b_k=\log(n/k)+f_p(k)-f_p(n).
 \tag{16.16}
\]

**Corollary 16.2 (exact one-retention reverse constant).**
For every \(n\ge3\) and integer \(q\ge2\),
\[
 \boxed{\quad
 c_{n,1,q}
 =\min_{1\le k\lt n}
 \left\{1-\frac{f_{1/q}(n)-f_{1/q}(k)}{\log(n/k)}\right\}.
 \quad}
 \tag{16.17}
\]
Its nonuniform attaining retention laws are precisely the uniform support laws of the minimizing sizes. Moreover,
\[
 0\lt c_{n,1,q}
 \lt \frac{q-1}{n-1}
    \left[1-\left(\frac{q-1}{q}\right)^{n-1}\right]
 =\Gamma_{n,1,q}.
 \tag{16.18}
\]
For \(n=2\), \(c_{2,1,q}=(q-1)/q\), with equality at every nonuniform retention law.

*Proof.* Substitute (16.14)--(16.16) into Theorem 16.1. The local expression is also obtained from (14.1) at \(m=1\):
\[
 a^{n-1}\sum_{s=0}^{n-2}
 \frac{\binom{n-2}{s}(q-1)^{-s}}{s+1}
 =\frac{q-1}{n-1}(1-a^{n-1}),
\]
using the integral of the binomial polynomial. When \(n=2\), the only shells have sizes one and two and \(\pi_1=a\). \(\square\)

**Corollary 16.3 (three positions and every alphabet size).**
For \(n=3\), write \(p=1/q\). Then
\[
 \boxed{\quad
 c_{3,1,q}
 =1-\frac{p(1-2p)\log2+p^2\log3}{\log(3/2)}.
 \quad}
 \tag{16.19}
\]
The only nonuniform extremizers are permutations of
\((0,1/2,1/2)\).

*Proof.* The moments in (16.15) are
\[
 f_p(1)=0,\qquad f_p(2)=p\log2,\qquad
 f_p(3)=2p(1-p)\log2+p^2\log3.
\]
There are only two proper support sizes. If \(C_k=b_k/d_k\), direct substitution and a common denominator give
\[
 C_1-C_2
 =\frac{p(1-p)\log2\,\log(4/3)}
        {\log(3/2)\log3}>0.
 \tag{16.20}
\]
Thus \(k=2\) uniquely minimizes (16.17), yielding (16.19) and the extremizer statement. \(\square\)

In particular,
\[
 c_{3,1,2}
 =\frac{\log(27/16)}{4\log(3/2)}.
 \tag{16.21}
\]
Thus the displayed three-position coefficient is attained exactly by the permutations of \((0,1/2,1/2)\).

## 17. All supporting slopes and the full uniform-input privacy funnel

A sharp reverse constant supplies the initial information tradeoff. The same curvature argument also solves every supporting minimization. This determines the entire convexified tradeoff, not just its slope at the origin.

### 17.1. The supporting minimization

**Theorem 17.1 (finite supporting family).**
For every \(n\ge2\), every list-size law \(\pi\), and every real \(c\),
\[
 \boxed{\quad
 \min_{w\in\Delta_n}\bigl[b_\pi(w)-c\,d(w)\bigr]
 =\min_{1\le k\le n}\bigl[b_k-c\,d_k\bigr].
 \quad}
 \tag{17.1}
\]
If an intermediate shell has positive probability, the complete minimizer classification is:

1. For \(c\le0\), the unique minimizer is \(u\).
2. For \(0\lt c\lt \alpha_\pi\), every minimizer is uniform on its support; its size attains the finite minimum in (17.1).
3. For \(c=\alpha_\pi\), exactly the laws with at most two positive coordinates minimize.
4. For \(c>\alpha_\pi\), exactly the point masses minimize.

If \(\pi\) is supported on \(\{1,n\}\), put \(\beta=\pi_1\). The minimizers are \(u\) when \(c\lt \beta\), every law when \(c=\beta\), and the point masses when \(c>\beta\).

*Proof.* In the substantive case, a minimizer exists by continuity and compactness. For any \(c\), (15.10) excludes unequal positive coordinates in a minimizer with support size at least three. A minimizer with exactly two unequal positive coordinates would require \(c=\alpha_\pi\), by (15.8)--(15.9). Thus, except at this one slope, every minimizer is uniform on a support.

For \(c>\alpha_\pi\), even equal positive coordinates are impossible: for any positive pair \(x,y\),
\[
 F_c''(0)
 \le(\alpha_\pi-c)\left(\frac1x+\frac1y\right)\lt 0.
 \tag{17.2}
\]
Hence only point masses can minimize, and all do by symmetry.

At \(c=\alpha_\pi\), (17.2) is strict whenever some \(a_T>0\) has \(z_T>0\). Such a term exists if the support has at least three elements, whether or not \(x=y\). Therefore every minimizer has at most two positive entries. On each two-support face every \(z_T=0\), so (15.8) shows that \(F_{\alpha_\pi}\) is constant along the entire face, continuously including its vertices. Every vertex has the same value. A minimizer exists and lies on one such face or vertex; consequently all laws with support at most two attain that value, and no other law does.

For \(c\le0\), nonnegativity of both divergences and injectivity of an intermediate shell give the unique minimizer \(u\). For \(0\lt c\lt \alpha_\pi\), evaluating the remaining support-uniform possibilities proves (17.1) and the stated classification. Finally, (16.7) proves the degenerate case and its supporting value. \(\square\)

The support-two exception is material. It cannot be replaced by a claim that every supporting optimizer is always uniform on its support.

### 17.2. Exact operational tradeoff

Take \(X\sim u\), let \(Y\) be the output of \(K_\pi\), and allow any finite-valued \(U\) such that \(U-X-Y\) is a Markov chain. We use \(I(U;X)\) as utility and \(I(U;Y)\) as leakage. Define
\[
 \operatorname{PF}_\pi(t)
 =\inf\{I(U;Y):U-X-Y,\ I(U;X)=t\},
 \qquad 0\le t\le\log n.
 \tag{17.3}
\]
This explicit convention avoids ambiguity about which of the two variables is regarded as sensitive. Define the finite lower convex envelope
\[
 P_\pi(t)
 =\min\left\{
      \sum_{k=1}^n\lambda_kb_k:
      \lambda_k\ge0,\quad
      \sum_k\lambda_k=1,\quad
      \sum_k\lambda_kd_k=t
     \right\}.
 \tag{17.4}
\]
The uniform-prior posterior representation and the supporting-line formulation of information bottleneck/privacy-funnel problems are established methods [13,14]. The content here is that Theorem 17.1 solves their supporting optimization for this entire channel class. No new general convex-envelope principle is claimed.

**Theorem 17.2 (complete list-channel privacy funnel).**
For every \(n\ge2\), every known list-size law \(\pi\), and every
\(0\le t\le\log n\),
\[
 \boxed{\qquad
 \operatorname{PF}_\pi(t)=P_\pi(t).
 \qquad}
 \tag{17.5}
\]
An optimum is attained by time sharing between at most two encoders, each of which reveals a uniformly random \(k\)-subset containing \(X\). The time-sharing label is also revealed. The same value results if the utility condition in (17.3) is replaced by \(I(U;X)\ge t\).

*Proof.* For any feasible \(U\), let \(w_z=\mathbb P(X=\cdot\mid U=z)\). The two standard posterior identities are
\[
 I(U;X)=\mathbb E\,d(w_U),\qquad
 I(U;Y)=\mathbb E\,b_\pi(w_U).
 \tag{17.6}
\]
For every real \(c\), Theorem 17.1 gives the pointwise inequality
\[
 b_\pi(w_U)-c\,d(w_U)
 \ge\min_k(b_k-cd_k).
\]
Taking expectations at utility \(t\) yields
\[
 I(U;Y)
 \ge c\,t+\min_k(b_k-cd_k).
 \tag{17.7}
\]
The supremum of these supporting lines is exactly the lower convex envelope of the finite points \((d_k,b_k)\), namely (17.4). Equivalently, this is the elementary dual of the finite linear program in (17.4); its feasible set is nonempty because it contains a mixture of the points \(k=n\) and \(k=1\). Thus every encoder has leakage at least \(P_\pi(t)\).

For achievability at a fixed \(k\), select \(A\) uniformly among \(k\)-subsets containing \(X\). Uniformity of \(X\) and counting give
\[
 \mathbb P(A)=\binom nk^{-1},\qquad
 \mathbb P(X=i\mid A)
 =\frac{\mathbf1_{\{i\in A\}}}{k}.
 \tag{17.8}
\]
This encoder realizes \((I(A;X),I(A;Y))=(d_k,b_k)\). Given any feasible \(\lambda\) in (17.4), draw \(J\) with law \(\lambda\) independently of \(X\), use the encoder of size \(J\), and reveal \(U=(J,A)\). The original observation \(Y\) is generated from \(X\) independently of the encoder's randomness. Hence \(U-X-Y\), and \(J\) is independent of both \(X\) and \(Y\). Conditional mutual-information identities then give
\[
 (I(U;X),I(U;Y))
 =\sum_k\lambda_k(d_k,b_k).
 \tag{17.9}
\]
An optimal solution of (17.4) can be chosen with at most two positive coordinates: its feasible polytope has the two linear equalities displayed there, and an extreme point with three or more positive coordinates admits a nonzero perturbation preserving both. This proves (17.5) with the asserted finite encoders.

For the inequality version of the utility constraint, independently erase an encoder's entire output with a probability chosen so that its utility becomes \(t\). Reveal whether erasure occurred. This operation multiplies both informations by the same factor \(t/t'\) when the original utility is \(t'>t\), preserving the Markov condition. It follows that the minimum leakage at exact utility is nondecreasing: in the substantive case Theorem 16.1 gives positive leakage at every positive utility, and the erasure argument gives strict increase; in the degenerate case it is the line \(\pi_1t\). Therefore allowing utility at least \(t\) cannot reduce the value. \(\square\)

The proof also covers standard Borel \(U\): with finite \(X,Y\), the posterior vectors in (17.6) exist as conditional expectations, and the converse applies by integration. The attaining construction remains finite.

### 17.3. The two endpoint segments

The initial slope of \(P_\pi\) is the global reverse constant in (16.4). If \(k_*\) attains that finite minimum, then
\[
 P_\pi(t)=c_{\pi,n}t
 \quad\text{for }0\le t\le\log(n/k_*).
 \tag{17.10}
\]
With several minimizing sizes, this initial line extends to the largest associated utility. This follows directly from the lower hull; it is not an assumption about a supporting optimizer.

At the other endpoint, elementary evaluation of (16.3) gives
\[
 b_1-b_2=\alpha_\pi\log2.
 \tag{17.11}
\]
The slope-\(\alpha_\pi\) statement of Theorem 17.1 therefore identifies the full final segment between
\((\log(n/2),b_2)\) and \((\log n,b_1)\). In the substantive case every candidate point with \(k\ge3\) lies strictly above that supporting line, so it does not extend farther left. In the degenerate case the entire tradeoff is already a straight line.

For the one-retention law (16.14), all vertices in (17.4) reduce to the \(n\) explicit binomial moments in (16.16), and the final slope is
\[
 \alpha_\pi=1-\frac1q.
 \tag{17.12}
\]
This supplies the entire finite information tradeoff for the associated hidden-position experiment. It does not give the capacity of the original deletion channel, and it does not determine the unresolved global reverse constant for general retention size \(m\ge2\).


## 18. Exact information tradeoffs for a general planted-coordinate experiment

The one-retained-coordinate posterior belongs to a broader experiment. Let \(P\) and \(Q\) be probability measures on a measurable space, assume \(Q\ll P\), and write \(L=dQ/dP\). Throughout Sections 18--19,
\[
0\le L\le M\lt \infty,\qquad \mathbb E_P L=1,
\tag{18.1}
\]
where the measures and the bound are fixed independently of the number of coordinates. For \(n\ge2\), select \(I\in[n]\) with law \(w\), then sample conditionally independently from \(Q\) at coordinate \(I\) and from \(P\) at every other coordinate. Let \(T_nw\) denote the observation law and let \(u_n\) be the uniform law on \([n]\). Under \(P^n\), let \(L_1,\ldots,L_n\) be the independent likelihood ratios and set
\[
A_w=\sum_{i=1}^nw_iL_i,\qquad
S_n=\frac1n\sum_{i=1}^nL_i,
\qquad \phi(s)=s\log s,
\tag{18.2}
\]
with \(\phi(0)=0\). These are the densities of \(T_nw\) and \(T_nu_n\), respectively. Define
\[
a_r=\mathbb E\phi\left(\frac1r\sum_{i=1}^rL_i\right),\qquad
R_n(w)=D(T_nw\Vert T_nu_n),\qquad
d_n(w)=D(w\Vert u_n).
\tag{18.3}
\]
The output experiment and the leading expansion of its uniform-input information already occur in the shuffle model of Su, Cheng and Wang [17, Theorem 4], with their signal and background letters interchanged. The infimum ratio of output and input relative entropy, its privacy interpretation, and its comparison with the least principal inertia component are established concepts [14, Sections 5.2--5.3]. The results below concern the exact finite-prior optimization in this experiment, its complete privacy tradeoff, and the asymptotic distributions that attain its smallest information ratio. The experiment, the generic privacy formulation, and the quadratic expansion itself are not new definitions or principles. Related mixture-entropy identities already appear in multilevel pulse-position modulation [30, Lemma 3, equations (182)--(186)]: a prescribed dyadic layer has information \(a_{2^{i-1}}-a_{2^i}\), corresponding to the two-equal-halves disclosure at utility \(\log2\). The finite support identities below are not asserted as a new information decomposition; the results concern their optimization over all disclosure mechanisms and all alternative priors.

If \(L=1\) almost surely, every output law is \(P^n\), all quantities \(a_r\) and \(R_n\) vanish, and every privacy curve below is identically zero. We henceforth assume
\[
\sigma^2=\mathbb E_P(L-1)^2=\chi^2(Q\Vert P)>0.
\tag{18.4}
\]
Zeros of \(L\) and of \(w\) are allowed. Since \(A_w\le n\|w\|_\infty S_n\), all output relative entropies are finite. On \(S_n=0\), all \(L_i\) and \(A_w\) vanish and their contributions are defined to be zero.

### 18.1. Symmetry and the pairwise variational lemma

Exchangeability yields
\[
\mathbb E[A_w\log S_n]=\mathbb E[S_n\log S_n],\qquad
R_n(w)=\mathbb E\phi(A_w)-a_n.
\tag{18.5}
\]
The products in the first identity are integrable even near zero: use \(S_n\ge L_i/n\) and the boundedness of \(s|\log s|\) on a bounded interval. For a law uniform on \(r\) coordinates,
\[
d_n(w)=\log(n/r),\qquad R_n(w)=a_r-a_n.
\tag{18.6}
\]
The numbers \(a_r\) strictly decrease in \(r\). Indeed the mean of \(r+1\) likelihood ratios is the average of the \(r+1\) leave-one-out means of size \(r\). Strict Jensen, on an event where the nonconstant likelihood ratios differ, proves \(a_{r+1}\lt a_r\).

**Lemma 18.1 (pairwise slope reduction).** For every real \(c\),
\[
\min_{w\in\Delta_n}\{R_n(w)-c\,d_n(w)\}
=\min_{1\le r\le n}\{a_r-a_n-c\log(n/r)\}.
\tag{18.7}
\]
In particular, a law uniform on a subset always attains the minimum.

*Proof.* Continuity and compactness ensure a minimum. Consider two unequal positive coordinates of a candidate minimizer, with their sum fixed at \(s>0\). Parameterize them by
\[
w_1=s(1+t)/2,\qquad w_2=s(1-t)/2,\qquad 0\lt t\lt 1.
\]
Let \(C=\sum_{i\ge3}w_iL_i\). Conditional on \(C\) and the unordered pair of likelihood values, put
\[
B=C+\frac{s}{2}(L_1+L_2),\qquad
r=\frac{s|L_1-L_2|}{2B}\in[0,1],
\tag{18.8}
\]
with \(r=0\) when \(B=0\). The pair-symmetrized contribution to \(\mathbb E\phi(A_w)\) is
\[
\frac12\{\phi(B(1+rt))+\phi(B(1-rt))\}.
\]
Its derivative is \(Br\operatorname{arctanh}(rt)\), whereas the derivative of \(d_n(w)\) is \(s\operatorname{arctanh}(t)>0\). Thus their derivative ratio is
\[
H(t)=\mathbb E\left[
\frac{Br}{s}\frac{\operatorname{arctanh}(rt)}
{\operatorname{arctanh}(t)}\right].
\tag{18.9}
\]
For \(0\lt r\lt 1\), the quotient in (18.9) is strictly decreasing in \(t\in(0,1)\). One direct proof writes its numerator as the integral of its denominator's derivative times
\[
\frac{r(1-t^2)}{1-r^2t^2},
\]
which strictly decreases with \(t\); an initial-segment weighted average of a strictly decreasing function also strictly decreases. The terms for \(r=0\) are zero and those for \(r=1\) are constant. Differentiation on a compact subinterval of \((0,1)\) is justified by boundedness; the zero-likelihood convention causes no singularity there.

At a stationary pair for \(R_n-cd_n\), one has \(H(t)=c\). If \(\mathbb P(0\lt r\lt 1)>0\), its second derivative at that point is
\[
d_n'(t)H'(t)\lt 0,
\]
contradicting a local minimum. If at least three coordinates of \(w\) are positive, the strict event has positive probability: use \(L_1\ne L_2\) and an independent positive likelihood at a third positively weighted coordinate. Nonconstancy and positive mean give both events positive probability.

For support size two, strictness fails only if the conditional law of \(L\) given \(L>0\) is a point mass. In that case \(L\in\{0,b\}\) almost surely, where \(b>1\) and \(\mathbb P(L=b)=1/b\). Put \(\alpha=1-1/b\). For weights \((x,1-x)\) on two coordinates, direct enumeration gives
\[
R_n(w)=a_2-a_n+\alpha D((x,1-x)\Vert u_2),
\]
\[
d_n(w)=\log(n/2)+D((x,1-x)\Vert u_2).
\tag{18.10}
\]
The objective therefore is affine in the last divergence. It is minimized either at \(x=1/2\), or at a vertex, or is constant between them. In every case a law uniform on its support attains at least as small an objective. All other minimizing supports have equal positive coordinates by the preceding strict argument. This proves (18.7). \(\square\)

### 18.2. Exact fixed-reference coefficient and equality

Define
\[
c_n=\inf_{w\ne u_n}\frac{R_n(w)}{d_n(w)}.
\tag{18.11}
\]

**Theorem 18.2 (finite coefficient and all minimizers).** Under (18.1),(18.4),
\[
\boxed{\quad c_n=
\min_{1\le r\lt n}\frac{a_r-a_n}{\log(n/r)}>0.\quad}
\tag{18.12}
\]
For \(n\ge3\), every attaining law is uniform on a subset whose cardinality attains the finite minimum in (18.12). For \(n=2\), the same statement holds unless \(L\) is supported on \(\{0,b\}\). In that exceptional case,
\[
R_2(w)=(1-1/b)d_2(w)
\]
for every \(w\), so every nonuniform law attains the coefficient. The deterministic case \(L=1\), excluded by (18.4), has coefficient zero and every law gives zero output divergence.

*Proof.* Let the right side of (18.12) be \(c_*\). Apply Lemma 18.1 with \(c=c_*\). Each support-uniform objective is nonnegative, and the uniform law on all \(n\) coordinates gives zero. Hence \(R_n(w)\ge c_*d_n(w)\) for every \(w\). A minimizing proper support in (18.12) attains equality. Positivity follows from \(a_r>a_n\).

To classify equality, apply the strict part of the pairwise proof to the minimizing objective \(R_n-c_nd_n\). Every support of size at least three must have equal positive weights. Support size two also has equal weights unless \(L\in\{0,b\}\). For this last case, let \(p=1/b\) and \(\alpha=1-p\). The local coefficient at \(u_n\), computed in Section 19.2 below, specializes to
\[
\gamma_n=\alpha\,\mathbb E\frac1{1+Z},
\qquad Z\sim\operatorname{Bin}(n-2,p).
\tag{18.13}
\]
For \(n\ge3\), it is strictly less than \(\alpha\); since \(c_n\le\gamma_n\), the coefficient of \(D((x,1-x)\Vert u_2)\) in \(R_n-c_nd_n\) is strictly positive. Equation (18.10) then excludes unequal two-coordinate equality cases. For \(n=2\), (18.10) gives the exceptional formula directly. \(\square\)

Formula (18.12) is an exact reduction to \(n-1\) scalar expectations. It does not claim a closed form for arbitrary likelihood laws or a polynomial algorithm when the underlying law itself has unrestricted description complexity. Finite-alphabet likelihoods can be evaluated by multinomial sums; the noiseless likelihood gives a binomial sum.

### 18.3. The entire privacy tradeoff

Return to a uniform hidden coordinate \(I\sim u_n\), and let \(X\) be the planted-coordinate observation. An auxiliary disclosure \(V\) obeys the Markov relation \(V-I-X\). For \(0\le t\le\log n\), define the privacy funnel in the orientation relevant here by
\[
\mathcal F_n(t)=\inf\{I(V;X):V-I-X,\ I(V;I)=t\}.
\tag{18.14}
\]
Thus \(I(V;I)\) measures information disclosed about the hidden coordinate and \(I(V;X)\) measures its unavoidable visibility in the observation. This is the classical auxiliary-variable formulation [14], specialized to the present experiment.

**Theorem 18.3 (exact privacy polygon).** The graph of \(\mathcal F_n\) is the lower convex envelope of the \(n\) points
\[
\left(\log(n/r),a_r-a_n\right),\qquad 1\le r\le n.
\tag{18.15}
\]
Every point of this envelope is attained by time sharing between at most two subset sizes. For a fixed size \(r\), the disclosure selects uniformly an \(r\)-subset containing \(I\) and releases that subset. The posterior of \(I\) is uniform on the released subset. In particular, the initial slope of the exact polygon is \(c_n\).

*Proof.* For the conditional law \(w_v=\mathsf{Law}(I\mid V=v)\), the standard conditional-divergence identities give
\[
I(V;I)=\mathbb E\,d_n(w_V),\qquad
I(V;X)=\mathbb E\,R_n(w_V).
\tag{18.16}
\]
The finite hidden alphabet ensures a measurable posterior vector; the output conditional law is the finite mixture \(T_nw_V\). The identities follow by integrating the corresponding dominated likelihood ratios, and remain valid for general output spaces. For every real \(c\), Lemma 18.1 now gives
\[
I(V;X)-cI(V;I)
\ge\min_{1\le r\le n}\{a_r-a_n-c\log(n/r)\}.
\tag{18.17}
\]
These are exactly the lower supporting lines of the convex hull in (18.15), proving the lower bound.

For attainment, given \(I=i\), choose uniformly among the \(\binom{n-1}{r-1}\) subsets of size \(r\) containing \(i\). Each output subset is uniform among all such subsets, and Bayes' rule makes its posterior uniform on its \(r\) elements. Equation (18.6), together with symmetry, gives the point in (18.15). To interpolate any lower-envelope edge, choose its two endpoint sizes using an independent Bernoulli variable and include the chosen size in the disclosure. This yields the corresponding convex combination in (18.16), with a finite disclosure alphabet. The first edge leaves the origin and has the smallest pointwise secant slope, which is (18.12). \(\square\)

This result characterizes a privacy tradeoff for the auxiliary mask-input experiment. It does not turn the original deletion posterior into a communication-capacity formula. In particular, the original source word, the hidden retained coordinate, and the auxiliary disclosure are distinct random variables.

## 19. A universal factor of two and all asymptotically worst priors

The finite formulas in Section 18 permit exact computation, but their high-dimensional behavior is governed by a different feature from ordinary local perturbation theory. Put
\[
\mu_3=\mathbb E_P(L-1)^3,\qquad
\kappa=\frac{\max\{\mu_3,0\}}{\sigma^2},\qquad
b_n=\min\left\{1,\frac1n+
\sqrt{\frac{(1+\kappa)\log n}{n}}\right\}.
\tag{19.1}
\]

**Theorem 19.1 (global coefficient and local separation).** For every \(n\ge2\),
\[
R_n(w)\ge
\frac{\sigma^2\|w-u_n\|_2^2}
{2(1+\kappa\|w\|_\infty)},
\qquad
c_n\ge\frac{\sigma^2}{2n(1+\kappa b_n)}.
\tag{19.2}
\]
For the fixed likelihood law in (18.1),(18.4),
\[
\lim_{n\to\infty}nc_n=\frac{\sigma^2}{2}.
\tag{19.3}
\]
The exact local coefficient at \(u_n\), in every nonzero zero-sum direction, is
\[
\gamma_n=\frac1{2n}\mathbb E
\frac{(L_1-L_2)^2}{S_n},\qquad
\lim_{n\to\infty}n\gamma_n=\sigma^2.
\tag{19.4}
\]
The quotient in (19.4) is zero on \(S_n=0\). Hence \(c_n/\gamma_n\to1/2\). Uniform laws on \(n-k_n\) coordinates, for any \(1\le k_n=o(n)\), attain (19.3). In particular, omitting just one coordinate suffices.

### 19.1. A uniform global lower bound

Let \(\delta=w-u_n\), \(v_t=(1-t)u_n+tw\), and \(Y=\sum_i\delta_iL_i\). The linear term in Taylor's formula vanishes by exchangeability. For \(t\lt 1\), \(v_t\cdot L>0\) whenever \(S_n>0\), and the nonnegative integral remainder gives
\[
R_n(w)=\int_0^1(1-t)\mathbb E
\frac{Y^2}{v_t\cdot L}\,dt.
\tag{19.5}
\]
If \(A_w=0\lt S_n\), the endpoint causes no problem: the integrand on that outcome equals \(S_n\). When \(S_n=0\), all terms are zero. Tonelli's theorem applies.

For any strictly positive probability vector \(v\), independence gives the exact identities
\[
\mathbb E Y^2=\sigma^2\|\delta\|_2^2,
\qquad
\mathbb E[Y^2(v\cdot L)]
=\sigma^2\|\delta\|_2^2
+\mu_3\sum_i v_i\delta_i^2.
\tag{19.6}
\]
In the centered cubic expansion, only three coincident indices survive. Cauchy--Schwarz then yields
\[
\mathbb E\frac{Y^2}{v\cdot L}
\ge\frac{(\mathbb E Y^2)^2}
{\mathbb E[Y^2(v\cdot L)]}
\ge\frac{\sigma^2\|\delta\|_2^2}
{1+\kappa\|v\|_\infty}.
\tag{19.7}
\]
Since \(\|v_t\|_\infty\le\|w\|_\infty\), integration proves the first inequality in (19.2). Notice that when \(\mu_3\le0\), it gives the simpler global estimate \(R_n(w)\ge\sigma^2\|w-u_n\|_2^2/2\).

For the coefficient bound, use
\[
d_n(w)\le n\|w-u_n\|_2^2,
\qquad d_n(w)\le\log n.
\tag{19.8}
\]
If the untruncated expression defining \(b_n\) is at most one, split according to \(\|w\|_\infty\le b_n\) or \(>b_n\). The first case follows from the first inequality in (19.8). In the second,
\[
\|w-u_n\|_2^2\ge(\|w\|_\infty-1/n)^2
>\frac{(1+\kappa)\log n}{n}.
\]
Apply the first inequality of (19.2) with \(\|w\|_\infty\le1\) and then the second inequality in (19.8). It gives the stronger ratio bound \(\sigma^2/(2n)\). If the expression defining \(b_n\) exceeds one, the direct bounds \(\|w\|_\infty\le1\) and \(d_n\le n\|w-u_n\|_2^2\) give (19.2) with \(b_n=1\). This proves the uniform lower bound in (19.3).

### 19.2. Matching priors and the local coefficient

The leading uniform-input average expansion is an established ingredient [17]. To compare two adjacent support sizes, a remainder smaller than \(r^{-2}\) is needed. Under the boundedness assumption (18.1), direct Taylor expansion gives
\[
a_r=\frac{\sigma^2}{2r}
+\frac{\sigma^4/4-\mu_3/6}{r^2}
+O_M(r^{-5/2}).
\tag{19.9}
\]
Here \(\sigma^4=(\sigma^2)^2\). For completeness, put \(Z_r=r^{-1}\sum_i(L_i-1)\). On \(|Z_r|\le1/2\),
\[
\phi(1+Z_r)=Z_r+\tfrac12Z_r^2-
\tfrac16Z_r^3+\tfrac1{12}Z_r^4+O(|Z_r|^5).
\]
The exact moments are
\[
\mathbb EZ_r=0,\quad \mathbb EZ_r^2=\sigma^2/r,
\quad \mathbb EZ_r^3=\mu_3/r^2,
\]
\[
\mathbb EZ_r^4=3\sigma^4/r^2+
(\mu_4-3\sigma^4)/r^3.
\]
Expanding the fourth and sixth centered moments gives \(\mathbb E|Z_r|^5=O_M(r^{-5/2})\) by Cauchy--Schwarz. Hoeffding bounds the complementary event by \(2e^{-r/(2M^2)}\). Both \(\phi\) and its Taylor polynomial are bounded on the possible compact interval, with \(\phi\) continuous at zero, so this event contributes an exponentially small error. This proves (19.9) while allowing \(\mathbb P(L=0)>0\).

For a uniform law on \(n-1\) coordinates,
\[
R_n(w)=a_{n-1}-a_n
=\frac{\sigma^2}{2n^2}+O_M(n^{-5/2}),
\qquad d_n(w)=\log\frac n{n-1}.
\tag{19.10}
\]
Thus its ratio is \(\sigma^2/(2n)+O_M(n^{-3/2})\), proving (19.3). For \(1\le k_n=o(n)\), the leading difference in (19.9) is \((\sigma^2/2)(1/(n-k_n)-1/n)\), the second-order difference is \(O_L(k_n/n^3)\), and the two remainders total \(O_M(n^{-5/2})\). Since \(k_n\ge1\), the errors are negligible relative to \(k_n/n^2\). Division by \(\log(n/(n-k_n))\) proves the claimed family of asymptotically attaining laws.

For fixed \(n\), take \(u_n+\epsilon\delta\) with \(\sum_i\delta_i=0\). The bound \(|\delta\cdot L|\le n\|\delta\|_\infty S_n\) justifies Taylor expansion even when \(S_n\) can approach zero. It gives
\[
R_n(u_n+\epsilon\delta)
=\frac{\epsilon^2}{2}\mathbb E
\frac{(\delta\cdot L)^2}{S_n}+O(\epsilon^3),
\]
\[
d_n(u_n+\epsilon\delta)
=\frac{n\epsilon^2}{2}\|\delta\|_2^2+O(\epsilon^3).
\tag{19.11}
\]
Exchangeability makes the Hessian diagonal constant and its off-diagonal constant. Its eigenvalue on the zero-sum subspace equals
\[
\mathbb E\frac{L_1^2-L_1L_2}{S_n}
=\frac12\mathbb E\frac{(L_1-L_2)^2}{S_n},
\]
proving the exact formula in (19.4). On \(S_n\ge1/2\), use \(|1/S_n-1|\le2|S_n-1|\). On \(S_n\lt 1/2\),
\[
\frac{(L_1-L_2)^2}{S_n}
\le n\frac{(L_1-L_2)^2}{L_1+L_2}
\le n(L_1+L_2)\le2Mn,
\]
while Hoeffding makes that event exponentially rare. The expectation in (19.4) therefore tends to \(\mathbb E(L_1-L_2)^2=2\sigma^2\), proving its limit. For \(L\in\{0,b\}\), conditioning on exactly one of \(L_1,L_2\) being positive gives (18.13).

The strict inequality \(c_n\lt \gamma_n\) also holds for \(n\ge3\), and for \(n=2\) outside the exceptional two-point likelihood law in Theorem 18.2. Start at \(u_n\) and transfer mass between two equal coordinates. In (18.9), the derivative ratio strictly decreases from \(\gamma_n\). Hence the derivative of \(R_n-\gamma_nd_n\) is negative along every sufficiently small positive transfer, and its value becomes strictly negative. This shows directly why no local spectrum alone gives the global optimum here. The generic comparison \(c_n\le\gamma_n\) is the established smallest-principal-inertia bound [14]; the exact family-specific separation and limiting factor in (19.3)--(19.4) sharpen it.

### 19.3. Uniform expansion for all diffuse priors

The next estimate is uniform over priors; it is not a Taylor expansion for a fixed perturbation at a fixed dimension.

**Lemma 19.2 (uniform diffuse-prior expansion).** Suppose \(n\to\infty\), \(w_n\ne u_n\), and \(h_n=\|w_n\|_\infty\to0\). Then
\[
R_n(w_n)=\frac{\sigma^2}{2}\|w_n-u_n\|_2^2(1+o(1)).
\tag{19.12}
\]
The relative error can be bounded by
\(O_L(h_n^{1/4})+O_L(ne^{-n/(2M^2)})\).

*Proof.* Write \(A=A_w\), \(S=S_n\), \(Y=A-S\), and \(s_2=\|w-u_n\|_2^2\). The nonnegative Bregman remainder
\[
B(A,S)=A\log(A/S)-A+S
\]
satisfies \(R_n=\mathbb EB\) and
\[
0\le B(A,S)\le Y^2/S.
\tag{19.13}
\]
On \(E_\eta=\{|A-1|\le\eta,\ |S-1|\le\eta\}\),
\[
\frac{Y^2}{2(1+\eta)}\le B(A,S)
\le\frac{Y^2}{2(1-\eta)}.
\tag{19.14}
\]
The independent fourth-moment expansion gives \(\mathbb EY^4\le C_Ls_2^2\). Chebyshev and \(\|w\|_2^2\le h_n\), \(1/n\le h_n\), imply
\[
\mathbb P(E_\eta^c)
\le\frac{\sigma^2(\|w\|_2^2+1/n)}{\eta^2}
\le\frac{2\sigma^2h_n}{\eta^2},
\]
\[
\mathbb E[Y^2\mathbf1_{E_\eta^c}]
\le C_Ls_2\sqrt{h_n}/\eta.
\tag{19.15}
\]
On \(S\ge1/2\), (19.13) bounds \(B\) by \(2Y^2\). On the remaining event, weighted Cauchy gives
\[
\frac{Y^2}{S}
=n\frac{(\sum_i\delta_iL_i)^2}{\sum_iL_i}
\le n\sum_i\delta_i^2L_i\le nMs_2.
\]
Hoeffding bounds its expected contribution by \(nMs_2e^{-n/(2M^2)}\). Combine these bounds with (19.14), use \(\mathbb EY^2=\sigma^2s_2\), and choose \(\eta=h_n^{1/4}\). For all sufficiently large \(n\), \(\eta\lt 1/2\), and the asserted error follows. \(\square\)

### 19.4. Every asymptotically attaining prior

**Theorem 19.3 (boundary-energy characterization).** For every sequence \(w_n\ne u_n\), the following conditions are equivalent:
\[
\frac{nR_n(w_n)}{d_n(w_n)}\longrightarrow\frac{\sigma^2}{2};
\tag{19.16}
\]
\[
\frac{\chi^2(w_n\Vert u_n)}{d_n(w_n)}\longrightarrow1;
\tag{19.17}
\]
and, with \(z_{n,i}=nw_{n,i}\),
\[
\frac{\sum_{i:z_{n,i}\ge\eta}(z_{n,i}-1)^2}
{\sum_i(z_{n,i}-1)^2}\longrightarrow0
\quad\text{for every fixed }\eta>0.
\tag{19.18}
\]
Every such sequence has \(\chi^2(w_n\Vert u_n)\to0\) and \(d_n(w_n)\to0\). Conversely, uniformly small relative perturbations, \(\max_i|nw_{n,i}-1|\to0\), satisfy \(nR_n(w_n)/d_n(w_n)\to\sigma^2\).

*Proof.* Suppose (19.16) holds. The first bound in (19.2), used with \(\|w\|_\infty\le1\), and \(d_n(w)\le\log n\), give
\[
\|w_n-u_n\|_2^2=O_L(\log n/n).
\]
Therefore \(\|w_n\|_\infty\le1/n+\|w_n-u_n\|_2\to0\), without assuming diffuseness in advance. Lemma 19.2 yields
\[
\frac{nR_n(w_n)}{d_n(w_n)}
=\frac{\sigma^2}{2}
\frac{\chi^2(w_n\Vert u_n)}{d_n(w_n)}(1+o(1)),
\tag{19.19}
\]
proving (19.17). Conversely, Jensen's inequality gives
\[
d_n(w)\le\log(1+\chi^2(w\Vert u_n)).
\tag{19.20}
\]
Because \(\log(1+x)/x\) is strictly below one away from zero, (19.17) forces \(\chi^2(w_n\Vert u_n)\to0\). It follows that
\(\|w_n\|_\infty\le1/n+\sqrt{\chi^2(w_n\Vert u_n)/n}\to0\).
Apply Lemma 19.2 again to obtain (19.16).

For the remaining equivalence, set
\[
f(z)=z\log z-z+1,\qquad
g(z)=(z-1)^2-f(z)=z(z-1-\log z),
\]
with continuous conventions at zero. The function
\[
h(z)=\frac{g(z)}{(z-1)^2},\qquad h(0)=0,
\quad h(1)=1/2,
\]
is continuous, lies in \([0,1]\), is positive for \(z>0\), and tends to one at infinity. Thus its infimum on \([\eta,\infty)\) is positive for each \(\eta>0\). The exact identity
\[
\frac{\chi^2-d_n}{\chi^2}
=\frac{\sum_i(z_{n,i}-1)^2h(z_{n,i})}
{\sum_i(z_{n,i}-1)^2}
\tag{19.21}
\]
shows that (19.17) implies (19.18). Conversely, split (19.21) at \(z=\eta\), use (19.18) on the upper part, and then let \(\eta\downarrow0\) on the lower part. This proves the equivalence. Finally, when all relative perturbations tend uniformly to zero, Taylor's formula gives \(d_n=(\chi^2/2)(1+o(1))\); Lemma 19.2 gives the last assertion. \(\square\)

The characterization concerns where the squared discrepancy is concentrated, not the literal number of zero probabilities. Nearly excluded coordinates suffice. It explains how the worst priors can converge to uniformity in divergence while their information-retention ratio is half the ordinary local value.

### 19.5. A limiting curve at every fixed disclosure budget

**Theorem 19.4 (fixed-budget privacy limit).** For the exact privacy funnel in (18.14), and every fixed \(T\lt \infty\),
\[
\sup_{0\le t\le T}\left|
n\mathcal F_n(t)-\frac{\sigma^2}{2}(e^t-1)
\right|\longrightarrow0,
\tag{19.22}
\]
where \(n\) is sufficiently large that \(T\le\log n\). The limit concerns fixed, bounded disclosure budgets; it makes no uniform assertion for budgets approaching \(\log n\).

*Proof.* We first record a lower bound valid for every integer \(r\ge1\):
\[
a_r\ge\frac{\sigma^2}{2(r+\kappa)}.
\tag{19.23}
\]
Put \(Z_r=r^{-1}\sum_i(L_i-1)\). Since \(\mathbb EZ_r=0\), Taylor's integral formula gives
\[
a_r=\int_0^1(1-s)\mathbb E\frac{Z_r^2}{1+sZ_r}\,ds.
\]
The same Cauchy--Schwarz argument as in (19.7), using
\(\mathbb EZ_r^2=\sigma^2/r\) and
\(\mathbb EZ_r^3=\mu_3/r^2\), bounds the expectation below by
\(\sigma^2/[r(1+s\kappa/r)]\).
Replacing this denominator by \(1+\kappa/r\) and integrating proves (19.23). The zero endpoint is treated by continuity and the nonnegative integral as before.

Let \(d_r=\log(n/r)\), and define
\[
f(t)=\frac{\sigma^2}{2}(e^t-1),\qquad
\ell_t(s)=\frac{\sigma^2}{2}
\{e^t(1+s-t)-1\}.
\tag{19.24}
\]
The function \(\ell_t\) is the tangent line to \(f\) at \(t\). For \(r\ge n^{2/3}\), (19.9) gives, uniformly in \(r\),
\[
n(a_r-a_n)=\frac{\sigma^2}{2}(n/r-1)
+O_L(n^{-1/3})
\ge\ell_t(d_r)-O_L(n^{-1/3}).
\tag{19.25}
\]
For \(r\lt n^{2/3}\), (19.23) gives
\[
n(a_r-a_n)\ge
\frac{\sigma^2n}{2(n^{2/3}+\kappa)}-na_n.
\]
This is of order \(n^{1/3}\), whereas
\(\sup_{0\le t\le T}|\ell_t(d_r)|=O_{L,T}(\log n)\).
Thus the lower tangent bound in (19.25) holds for these remaining sizes as well, for all sufficiently large \(n\), uniformly over \(t\in[0,T]\). Taking convex combinations and using Theorem 18.3 proves
\[
n\mathcal F_n(t)\ge f(t)-O_{L,T}(n^{-1/3})
\quad(0\le t\le T).
\]

For the matching upper bound, use the two adjacent integers surrounding \(ne^{-t}\) and interpolate their points in (18.15). They are at least \(ne^{-T}-1\), their disclosure coordinates differ by \(O_T(1/n)\), and (19.9) gives their rescaled costs as \(f(d_r)+O_{L,T}(1/n)\). The derivative of \(f\) is bounded on the relevant compact interval, so the interpolation is \(f(t)+O_{L,T}(1/n)\), uniformly in \(t\in[0,T]\). At \(t=0\), the full support gives the origin exactly. These bounds prove (19.22). \(\square\)

For the original additive-noise posterior with \(m=1\), take \(P\) uniform on the alphabet and \(Q(x)=\nu(a-x)\). Then \(L=q\nu(a-U)\) and
\[
\sigma^2=q\sum_x\nu(x)^2-1=\rho-1.
\tag{19.26}
\]
The exact finite reduction, privacy polygon, global limit and extremizer classification all apply. In particular the noiseless case has \(\sigma^2=q-1\). These statements neither solve the remaining finite \(m\ge2\) reverse-relative-entropy problem nor allow the likelihood law to change with \(n\). The bounded fixed-law assumption is material to the uniform estimates and is not replaced here by an unproved moment extension.

## 20. Support reduction for fully permutation-symmetric experiments

The list and planted-coordinate calculations admit a common extension. The channel class itself is established: Gu and Polyanskiy [20] define fully input-permutation-symmetric, or FMS, channels and represent them by mixtures of posterior-orbit kernels. Uniform-support orbit kernels and their generalized-erasure mixtures are also established constructions [22]. The result below concerns a different optimization: for every signed relative-entropy supporting objective, a minimizing representative can be chosen uniform on a support. It yields a finite solution for every supporting slope and every alphabet size.

### 20.1. Likelihood formulation and scope

Let \(K_1,\ldots,K_n\) be probability measures on a common measurable output space, with \(n\ge2\). Let \(u\) denote the uniform input law, and define
\[
 \mu=\frac1n\sum_{i=1}^nK_i,\qquad
 L_i=\frac{dK_i}{d\mu}.
 \tag{20.1}
\]
A common version of these densities satisfies
\[
 0\le L_i\le n,\qquad
 \sum_{i=1}^nL_i=n
 \quad\mu\text{-almost surely}.
 \tag{20.2}
\]
We assume that the law of \(L=(L_1,\ldots,L_n)\) under \(\mu\) is invariant under **every** coordinate permutation:
\[
 (L_{\sigma(1)},\ldots,L_{\sigma(n)})
 \ \stackrel{\mathrm{law}}=\ (L_1,\ldots,L_n)
 \qquad(\sigma\in S_n).
 \tag{20.3}
\]
This is the posterior-likelihood formulation used here for full permutation symmetry; the FMS action and posterior-orbit representation in [20] supply the established channel interpretation. The proof needs only (20.3).

Full permutation symmetry is stronger than cyclic symmetry or transitivity of an input-symmetry group. Those weaker assumptions alone do not provide the coordinate-swap invariance used below. All conclusions in this section also retain the uniform reference prior \(u\).

For \(\phi(s)=s\log s\), with \(\phi(0)=0\), put
\[
 \begin{aligned}
 d(w)&=D(w\Vert u),\\
 b(w)&=D\left(\sum_{i=1}^nw_iK_i\middle\Vert\mu\right)
      =\mathbb E_\mu\phi\left(\sum_{i=1}^nw_iL_i\right),
      \qquad w\in\Delta_n.
 \end{aligned}
 \tag{20.4}
\]
The density in (20.4) lies in \([0,n]\). Therefore \(b\) is finite and continuous on the compact simplex; \(d\) is continuous as well. Exchangeability of \(L\) makes \(b\) invariant under input permutations. For \(1\le k\le n\), define
\[
 d_k=\log(n/k),\qquad
 b_k=\mathbb E_\mu
       \phi\left(\frac1k\sum_{i=1}^kL_i\right).
 \tag{20.5}
\]
These are the information values of a law uniform on a \(k\)-element support. The choice of support is immaterial by (20.3), and \(d_n=b_n=0\).

### 20.2. Every supporting value has a uniform-support representative

**Theorem 20.1 (all-slope support reduction).**
Under (20.1)--(20.3), for every real \(c\),
\[
 \boxed{\quad
 \min_{w\in\Delta_n}\{b(w)-c\,d(w)\}
 =\min_{1\le k\le n}\{b_k-c\log(n/k)\}.
 \quad}
 \tag{20.6}
\]
In particular, at least one minimizing input law is uniform on a nonempty support.

The assertion is existence of such a minimizing representative. It does **not** assert that all minimizers are uniform on their supports: degenerate flat faces can contain other minimizing laws.

*Proof.* We first establish the scalar comparison needed for a two-coordinate variation. For \(0\le\rho\le1\), set
\[
 h_\rho(t)=
 \frac{\operatorname{atanh}(\rho t)}
      {\operatorname{atanh}(t)},
 \qquad 0\lt t\lt 1.
 \tag{20.7}
\]
For \(0\lt \rho\lt 1\), this function is strictly decreasing. Indeed, with
\(f(t)=\operatorname{atanh}(\rho t)\) and
\(g(t)=\operatorname{atanh}(t)\),
\[
 \frac{f'(t)}{g'(t)}
 =\frac{\rho(1-t^2)}{1-\rho^2t^2}
 \tag{20.8}
\]
is strictly decreasing. Since \(f(0)=g(0)=0\), the quotient \(f(t)/g(t)\) is the average of \(f'(s)/g'(s)\), \(0\lt s\lt t\), with positive weights proportional to \(g'(s)\). It strictly exceeds the endpoint derivative ratio in (20.8). The quotient derivative has the sign of that endpoint ratio minus its average, and is therefore negative. At \(\rho=0\), \(h_\rho\) is identically zero; at \(\rho=1\), it is identically one.

Fix all coordinates of \(w\) except a positive pair \(w_i,w_j\), fix their sum \(s>0\), and parameterize
\[
 w_i=\frac{s(1+t)}2,\qquad
 w_j=\frac{s(1-t)}2,\qquad -1\lt t\lt 1.
 \tag{20.9}
\]
For this variation, write
\[
 C=\sum_{\ell\ne i,j}w_\ell L_\ell,\qquad
 A=C+\frac{s(L_i+L_j)}2,
 \tag{20.10}
\]
and, when \(A>0\), put
\[
 \rho=\frac{s|L_i-L_j|}{2A}.
 \tag{20.11}
\]
Set \(\rho=0\) when \(A=0\). Nonnegativity gives \(0\le\rho\le1\). Both \(A\) and \(\rho\) depend on the fixed pair sum and the other weights, but not on \(t\).

The joint law of \((L_i,L_j)\) with the remaining coordinates is invariant under swapping \(i,j\). Averaging the integrand with its swapped copy therefore gives the exact identity
\[
 b(t)=
 \mathbb E_\mu\!
 \left[
 \frac{\phi(A(1+\rho t))+\phi(A(1-\rho t))}{2}
 \right].
 \tag{20.12}
\]
Differentiating the paired expression and the input entropy yields
\[
 b'(t)=\mathbb E_\mu A\rho\,
             \operatorname{atanh}(\rho t),
 \qquad
 d'(t)=s\,\operatorname{atanh}(t).
 \tag{20.13}
\]
These derivatives and the following second derivatives are legitimate on compact subintervals of \((-1,1)\). Indeed,
\(A\rho/s=|L_i-L_j|/2\le n/2\), and
\[
 b''(t)=
 \mathbb E_\mu\frac{A\rho^2}{1-\rho^2t^2}
 \le\frac{n}{1-t^2}.
 \tag{20.14}
\]
The paired first derivative cancels the terms involving \(\log A\); at \(A=0\) the integrand is constant zero. Thus zeros of the original densities cause no singular differentiation term.

For \(t>0\), define
\[
 Q(t)=\frac{b'(t)}{d'(t)}
 =\mathbb E_\mu
   \frac{A\rho}{s}\,h_\rho(t).
 \tag{20.15}
\]
The scalar comparison gives \(Q'(t)\le0\), strictly if
\(\mu\{A\rho>0,\ 0\lt \rho\lt 1\}>0\). Differentiation under the expectation follows from the bounds above and, for \(Q'\), restriction to a compact subinterval of \((0,1)\).

Now let \(w\) be a global minimizer of \(F_c=b-cd\), which exists by continuity and compactness. If its positive coordinates are not all equal, select \(w_i>w_j>0\). Its parameter in (20.9) lies in \((0,1)\). Both directions of a small variation stay in the same simplex face, so
\[
 F_c'(t)=0,\qquad F_c''(t)\ge0.
\]
The first equality implies \(Q(t)=c\). At that point,
\[
 F_c''(t)=d'(t)Q'(t)\le0.
 \tag{20.16}
\]
Consequently equality must hold in (20.16). Since \(d'(t)>0\), strictness in (20.15) excludes a positive-measure set with \(A\rho>0\) and \(0\lt \rho\lt 1\). Almost surely, every nonzero term in (20.15) therefore has \(\rho=1\), while \(\rho=0\) contributes zero.

The variables \(A,\rho\) are unchanged as the pair split varies. It follows that \(Q\) is constant on the whole interval \(0\lt t\lt 1\). This constant equals \(c\), so \(F_c'(t)=0\) throughout that interval. By continuity at the endpoint, moving to \(t=1\) replaces the pair by \(s,0\) without changing the global minimum value.

This operation reduces the number of positive coordinates. Repeat whenever the remaining positive coordinates are unequal. In at most \(n-1\) steps, one reaches a minimizer uniform on its support, a single point being allowed. Evaluating all such laws gives (20.6). \(\square\)

For example, a mixture of a perfectly revealing experiment and an uninformative experiment has \(b(w)=\beta d(w)\). At \(c=\beta\), every law minimizes, including laws not uniform on their support. The support-reduction proof accommodates this degeneracy without an incorrect uniqueness claim.

### 20.3. The complete information polygon

Let \(X\sim u\), and conditionally on \(X=i\) generate \(Y\sim K_i\). As in Section 17, consider \(U-X-Y\), utility \(I(U;X)\), and leakage \(I(U;Y)\). The posterior identities and the supporting-line formulation of this tradeoff are established information-theoretic methods [13,14,19]. In the uniform binary case, the complete BISO-channel conclusion and its erasure-filter realization are already known [21]. The arbitrary-\(n\) assertion used here is the support extremum reduction in Theorem 20.1.

**Corollary 20.2 (complete FMS privacy funnel).**
For \(0\le t\le\log n\),
\[
 \boxed{
 \begin{aligned}
 &\inf_{\substack{U-X-Y\\I(U;X)=t}} I(U;Y)\\
 &\quad=
 \min_{\substack{\lambda_k\ge0,\ \sum_k\lambda_k=1\\
                  \sum_k\lambda_k\log(n/k)=t}}
       \sum_{k=1}^n\lambda_k b_k .
 \end{aligned}}
 \tag{20.17}
\]
The infimum is attained by time sharing between at most two encoders revealing a uniformly random \(k\)-subset containing \(X\), with the time-sharing label also revealed. The same value is obtained with the utility constraint \(I(U;X)\ge t\).

*Proof.* Write \(w_z=\mathbb P(X=\cdot\mid U=z)\). For any finite-valued \(U\),
\[
 I(U;X)=\mathbb E\,d(w_U),\qquad
 I(U;Y)=\mathbb E\,b(w_U).
 \tag{20.18}
\]
By Theorem 20.1, for every real \(c\),
\[
 I(U;Y)
 \ge c\,t+\min_k\{b_k-c\log(n/k)\}.
 \tag{20.19}
\]
Taking the supremum over \(c\) gives the lower convex hull of the finite points
\((\log(n/k),b_k)\). This is the right side of (20.17), or equivalently the dual of the displayed finite linear program. The feasible set is nonempty for every stated \(t\), using the endpoints \(k=n\) and \(k=1\).

To attain a point associated with \(k\), independently of the randomness generating \(Y\), reveal a uniform \(k\)-subset \(A\) containing \(X\). Bayes' formula under \(X\sim u\) gives
\[
 \mathbb P(X=i\mid A)
 =\frac{\mathbf1_{\{i\in A\}}}{k}.
 \tag{20.20}
\]
By (20.3), every such support has output divergence \(b_k\). Hence the encoder realizes \((I(A;X),I(A;Y))=(\log(n/k),b_k)\). For a feasible vector \(\lambda\), choose its time-sharing label independently of \(X\), use the corresponding list encoder, and reveal both label and list. The two informations become the convex combination in (20.17). An extreme point of the feasible finite linear program has at most two nonzero weights, because there are only the normalization and utility equalities. An optimum therefore has the asserted form.

Finally, independently erasing the whole output of an encoder, while revealing whether erasure occurred, scales both its utility and leakage by the same factor. Given utility \(t'>t\), choosing the factor \(t/t'\) produces exact utility \(t\) with no larger leakage. Thus the exact-utility optimum is nondecreasing in \(t\), and replacing equality by \(I(U;X)\ge t\) does not change its value. \(\square\)

The converse extends to standard Borel \(U\), since the finite-input posterior vectors in (20.18) exist as conditional expectations and the same pointwise supporting inequalities can be integrated. The attaining encoders remain finite.

The uniform-support kernels and their mixtures in this realization are the known generalized-erasure family [22]. The corollary does not claim their invention, a new orbit representation, or a new generic privacy-funnel convexification method. Its exact optimization follows from (20.6).

### 20.4. The sharp global reverse coefficient

**Corollary 20.3 (finite formula for the reverse KL coefficient).**
Under the same assumptions,
\[
 \boxed{\quad
 \inf_{\substack{w\in\Delta_n\\w\ne u}}
 \frac{D(\sum_iw_iK_i\Vert\mu)}{D(w\Vert u)}
 =\min_{1\le k\lt n}
     \frac{b_k}{\log(n/k)}.
 \quad}
 \tag{20.21}
\]
The infimum is attained by a law uniform on a proper support.

*Proof.* Call the right side \(c_*\). Every proper-support candidate satisfies \(b_k-c_*d_k\ge0\), while \(b_n-c_*d_n=0\). Theorem 20.1 gives
\[
 b(w)-c_*d(w)\ge0
 \qquad(w\in\Delta_n).
\]
At a proper support size attaining the finite minimum, \(d_k>0\) and equality holds. This proves both optimality and attainment. \(\square\)

This general value formula does not classify every attaining input law. The list-specific results in Sections 16--17 provide stronger extremizer and local/global separation statements for that subfamily. The theorem here unifies arbitrary list-size mixtures, the planted-coordinate experiments, and other fully permutation-symmetric channels. It makes no corresponding claim for a nonuniform reference prior, for merely cyclic or transitive symmetry, or for the unrestricted \(m\ge2\) deletion-retention problem.


## 21. Posterior purification and critical information thresholds

The exact finite formulas concern a uniform reference input and an infimum over all alternative input laws. In growing dimension, a useful sufficient condition for their asymptotic evaluation is expressed directly through the largest posterior probability. This condition controls the sharp reverse coefficient, its local counterpart, and the complete privacy funnel at every fixed utility budget. The alternative laws in the reverse coefficient may depend on the dimension and may lie on the boundary of the simplex.

The underlying likelihood thresholds have established antecedents. Chatterjee and Diaconis [25] analyze the exponential relative-entropy scale for importance sampling using likelihood tails and truncation. Orthogonal Gaussian signaling already gives the Gaussian recovery model below [26]. Matched second-order convex-split bounds [27], and the sharper classical likelihood-tail approximation in [32, Theorem D.1], identify the corresponding normal transition for a different output-distance criterion. The assertions developed here concern the sharp minimum relative-entropy retention over all alternative priors and the entire curve on each fixed utility interval. The confidence lower comparison is uniform even for sequences \(w_n\to u_n\) with \(D(w_n\Vert u_n)\to0\); the missing-coordinate comparison supplies its asymptotically matching upper bound. A decoding-success limit or an additive information estimate alone does not give this uniform ratio control.

### 21.1. Experiments, coefficients, and posterior information

For each \(n\ge2\), let \(K_{n,1},\ldots,K_{n,n}\) be an experiment with input alphabet \([n]\), and let
\[
 \overline K_n=\frac1n\sum_{i=1}^nK_{n,i},\qquad
 \Pi_{n,i}(y)=\frac1n\frac{dK_{n,i}}{d\overline K_n}(y).
 \tag{21.1}
\]
Thus \(\Pi_n\) is the posterior vector under the uniform input law \(u_n\). Assume its law under \(\overline K_n\) is invariant under all coordinate permutations, as in Section 20. Set
\[
 M_n=\max_i\Pi_{n,i},\qquad
 S_{2,n}=\sum_i\Pi_{n,i}^2.
 \tag{21.2}
\]
All probabilities and expectations of these posterior quantities are under the uniform predictive law unless otherwise stated.

For \(w\in\Delta_n\), define
\[
 d_n(w)=D(w\Vert u_n),\qquad
 b_n(w)=D\left(\sum_iw_iK_{n,i}\middle\Vert\overline K_n\right),
 \qquad
 c_n=\inf_{w\ne u_n}\frac{b_n(w)}{d_n(w)}.
 \tag{21.3}
\]
The reference \(u_n\) is fixed in (21.3). An infimum over every alternative \(w\) is not an assertion about arbitrary reference priors.

The posterior statistic preserves each divergence in (21.3). To see this without assuming existence of a reverse conditional kernel on an arbitrary output space, let \(\nu_n\) be the law of \(\Pi_n\) under \(\overline K_n\). Its law under input \(i\) has density \(n p_i\) with respect to \(\nu_n(dp)\), because, for a measurable set \(A\) of posterior vectors,
\[
 K_{n,i}\{\Pi_n\in A\}
 =n\int_A p_i\,\nu_n(dp).
\]
Consequently,
\[
 b_n(w)=\int\phi\left(n\sum_iw_ip_i\right)\nu_n(dp),
 \qquad \phi(x)=x\log x.
 \tag{21.4}
\]
The original output and its posterior vector therefore give exactly the same relative entropy for every input mixture against the uniform reference. On standard Borel output spaces this is the usual sufficient-statistic interpretation; the factorization (21.4) is all that is required below.

Let \(F_n(t)\) be the privacy funnel of Section 20, with uniform hidden input \(I_n\), observed output \(Y_n\), and disclosure \(U-I_n-Y_n\):
\[
 F_n(t)=\inf\{I(U;Y_n):I(U;I_n)=t\},
 \qquad 0\le t\le\log n.
 \tag{21.5}
\]

**Theorem 21.1 (purification controls global, local, and fixed-budget information).**
Suppose \(n\to\infty\) and
\[
 M_n\ \Longrightarrow\ B,\qquad
 \mathbb P(B=1)=\beta,\quad \mathbb P(B=0)=1-\beta,
 \qquad 0\le\beta\le1.
 \tag{21.6}
\]
Then
\[
 \boxed{\qquad c_n\longrightarrow\beta,\qquad
                  \gamma_n\longrightarrow\beta,\qquad}
 \tag{21.7}
\]
where the common local zero-sum coefficient at \(u_n\) is exactly
\[
 \gamma_n
 =\frac{n\,\mathbb E S_{2,n}-1}{n-1}.
 \tag{21.8}
\]
Moreover, for every fixed \(T\lt \infty\),
\[
 \boxed{\qquad
 \sup_{0\le t\le T}|F_n(t)-\beta t|
 \longrightarrow0.
 \qquad}
 \tag{21.9}
\]
The supremum is taken for \(n\) sufficiently large that \(T\le\log n\).

*Proof.* We give an explicit upper comparison, a dimension-uniform lower comparison, the local calculation, and the full fixed-budget argument.

#### A missing-coordinate upper comparison

Define
\[
 g(x)=x+(1-x)\log(1-x),\quad 0\le x\lt 1,\qquad g(1)=1,
\]
and \(G_n=\sum_i g(\Pi_{n,i})\). Since \(0\le g(x)\le x\),
\(0\le G_n\le1\). If \(M_n\lt 1\), then
\[
 g(M_n)\le G_n
 \le\frac{\sum_i\Pi_{n,i}^2}{2(1-M_n)}
 \le\frac{M_n}{2(1-M_n)}.
 \tag{21.10}
\]
For the middle inequality, use
\(g(x)=\int_0^x-\log(1-z)\,dz\) and
\(-\log(1-z)\le z/(1-M_n)\) for \(z\le x\le M_n\).
Thus \(G_n\) tends uniformly to zero when \(M_n\) is small, and tends uniformly to one when \(M_n\) is close to one. Splitting at fixed neighborhoods of zero and one in (21.6), then shrinking those neighborhoods, proves
\(\mathbb E G_n\to\beta\).

Let \(w^{-}\) be uniform on all coordinates except coordinate 1. By (21.4), its output density is
\(n(1-\Pi_{n,1})/(n-1)\). Exchangeability gives the exact identity
\[
 \frac{b_n(w^-)}{d_n(w^-)}
 =1+\frac{\mathbb E G_n-1}
          {(n-1)\log(n/(n-1))}.
 \tag{21.11}
\]
Indeed, the constant logarithm contributes \(\log(n/(n-1))\), while the remaining term is
\(\mathbb E\sum_i(1-\Pi_{n,i})\log(1-\Pi_{n,i})/(n-1)
=(\mathbb E G_n-1)/(n-1)\).
Since the denominator multiplier in (21.11) tends to one, we obtain
\(\limsup c_n\le\beta\).

#### A confidence flag valid for every alternative prior

Let
\[
 E_n=\{M_n>1/2\},\qquad \delta_n=\mathbb P(E_n).
 \tag{21.12}
\]
The event is permutation invariant. For every true input \(i\),
\[
 K_{n,i}(E_n)
 =n\,\mathbb E[\Pi_{n,i}\mathbf1_{E_n}]
 =\mathbb P(E_n)=\delta_n.
 \tag{21.13}
\]
The second equality follows from exchangeability and \(\sum_i\Pi_{n,i}=1\). Therefore this flag is independent of the true input for **every** input prior \(w\), even though it was designed using the uniform-prior posterior.

On \(E_n\), the largest posterior coordinate is unique; report its index. Outside \(E_n\), report an erasure. If \(\delta_n>0\), full permutation symmetry makes the conditional decoding matrix have one common diagonal value
\[
 p_n=\mathbb E[M_n\mid E_n]
\]
and a common off-diagonal value \((1-p_n)/(n-1)\). The equality for \(p_n\) follows by averaging the conditional probability of correct decoding, \(\max_i\Pi_{n,i}\), under the uniform prior; symmetry makes the same value hold separately for every true input. The conditional channel therefore acts on any prior as
\[
 H_{\eta_n}w=(1-\eta_n)w+\eta_nu_n,\qquad
 \eta_n=\frac{n(1-p_n)}{n-1}.
 \tag{21.14}
\]
Its confidence flag probability is \(\delta_n\) under both \(w\) and \(u_n\).

We require a reverse inequality for this almost-identity channel that does not deteriorate with \(n\). Put
\[
 f(z)=z\log z-z+1,\quad f(0)=1,
\]
and, for \(0\lt \eta\le1/4\), define
\[
 \kappa(\eta)=
 \min\left\{
       \frac{(1-\eta)^2}{1+\sqrt\eta},
       f(\eta+\sqrt\eta)
      \right\},
 \qquad \kappa(0)=1.
 \tag{21.15}
\]
Then \(\kappa(\eta)>0\), \(\kappa(\eta)\to1\) as \(\eta\downarrow0\), and
\[
 f(\eta+(1-\eta)z)\ge\kappa(\eta)f(z)
 \qquad(z\ge0).
 \tag{21.16}
\]
Here is a direct proof. For \(\sqrt\eta\le z\le1\), the integral remainder about 1 gives
\[
 f(z)=\int_z^1\frac{v-z}{v}\,dv,\qquad
 f(\eta+(1-\eta)z)
 =(1-\eta)^2\int_z^1
       \frac{v-z}{\eta+(1-\eta)v}\,dv.
\]
On this interval,
\(\eta+(1-\eta)v\le(1+\sqrt\eta)v\).
This proves (21.16) with the first coefficient in (21.15). For \(z\ge1\), the corresponding integrals run from 1 to \(z\), with numerator \(z-v\); now
\(\eta+(1-\eta)v\le v\), which gives an even stronger coefficient \((1-\eta)^2\).
For \(0\le z\le\sqrt\eta\), the transformed argument is at most
\(\eta+\sqrt\eta\le3/4\). The function \(f\) decreases on \([0,1]\), while \(f(z)\le1\); hence
\(f(\eta+(1-\eta)z)\ge f(\eta+\sqrt\eta)\ge f(\eta+\sqrt\eta)f(z)\).
The case \(\eta=0\) is immediate.

Applying (21.16) to \(z_i=nw_i\) and averaging proves
\[
 D(H_\eta w\Vert u_n)\ge\kappa(\eta)D(w\Vert u_n),
 \tag{21.17}
\]
because the linear terms in \(f\) cancel. This is uniform in the dimension and in the prior \(w\).

Data processing through the confidence decoder now yields, whenever
\(\eta_n\le1/4\),
\[
 b_n(w)\ge
 \delta_nD(H_{\eta_n}w\Vert u_n)
 \ge\delta_n\kappa(\eta_n)d_n(w)
 \qquad(w\in\Delta_n).
 \tag{21.18}
\]
Under (21.6), \(\delta_n\to\beta\). If \(\beta>0\), then
\(\mathbb E[M_n\mathbf1_{E_n}]\to\beta\), so \(p_n\to1\) and
\(\eta_n\to0\). Equation (21.18) gives
\(\liminf c_n\ge\beta\). If \(\beta=0\), the same lower limit follows simply from \(c_n\ge0\). Together with (21.11), this proves the global limit, including both endpoints.

#### The local coefficient

For a fixed \(n\), let \(h\ne0\) have coordinate sum zero and take
\(w=u_n+\varepsilon h\) for sufficiently small \(|\varepsilon|\). The output density is
\(1+n\varepsilon\sum_i h_i\Pi_{n,i}\). Taylor expansion in (21.4) gives
\[
 b_n(u_n+\varepsilon h)
 =\frac{n^2\varepsilon^2}{2}
    \mathbb E\left(\sum_i h_i\Pi_{n,i}\right)^2
    +O(\varepsilon^3),
 \qquad
 d_n(u_n+\varepsilon h)
 =\frac{n\varepsilon^2}{2}\sum_i h_i^2
    +O(\varepsilon^3).
\]
Exchangeability and \(\sum_i\Pi_{n,i}=1\) give
\[
 \mathbb E\left(\sum_i h_i\Pi_{n,i}\right)^2
 =\frac{\mathbb E S_{2,n}-1/n}{n-1}\sum_i h_i^2.
\]
This proves (21.8), independently of the nonzero zero-sum direction. Since
\[
 M_n^2\le S_{2,n}\le M_n
\]
and both \(\mathbb E M_n^2\) and \(\mathbb E M_n\) tend to \(\beta\), equation (21.8) proves the local limit.

#### Uniform convergence at fixed utility budgets

For a support size \(k\), write \(a=k/n\). By exchangeability, the divergence \(b_{n,k}\) of a prior uniform on any fixed \(k\)-support equals
\[
 b_{n,k}
 =\mathbb E_{\Pi_n,A}
       \phi\left(\frac{\Pi_n(A)}a\right),
 \tag{21.19}
\]
where \(A\) is an independent uniform \(k\)-subset of \([n]\).
For a fixed posterior vector \(\pi\), set
\(J_{n,k}(\pi)=\mathbb E_A\phi(\pi(A)/a)\).
The random variable \(V=\pi(A)/a\) has mean one and is at most \(1/a\). Consequently
\[
 0\le J_{n,k}(\pi)\le\log(1/a).
 \tag{21.20}
\]
The lower inequality is Jensen's inequality; the upper follows from
\(V\log V\le V\log(1/a)\).

Fix \(a_0>0\) and consider all \(k/n\ge a_0\). Sampling without replacement gives
\[
 \operatorname{Var}_A(\pi(A))
 =a(1-a)\frac{n\sum_i\pi_i^2-1}{n-1}.
 \tag{21.21}
\]
Since \(f(z)\le(z-1)^2\) for \(z\ge0\), which follows from
\(\log z\le z-1\), equations (21.20)--(21.21) imply
\[
 J_{n,k}(\pi)
 =\mathbb E_A f(V)
 \le\operatorname{Var}_A(V)
 \le\frac{2\max_i\pi_i}{a_0}.
 \tag{21.22}
\]
Thus the contribution is uniformly small when the largest posterior coordinate is small.

If instead \(\max_i\pi_i=M\) is close to one, choose a largest-coordinate index \(j\). For every \(A\),
\[
 \left|\pi(A)-\mathbf1_{\{j\in A\}}\right|\le1-M.
\]
The two arguments after division by \(a\) belong to \([0,1/a_0]\), where \(\phi\) is uniformly continuous. If \(\omega_{a_0}\) is a modulus of continuity on that interval, then
\[
 \left|J_{n,k}(\pi)-\log(1/a)\right|
 \le\omega_{a_0}\left(\frac{1-M}{a_0}\right),
 \tag{21.23}
\]
because
\(\mathbb E_A\phi(\mathbf1_{\{j\in A\}}/a)=\log(1/a)\).

For fixed \(0\lt \epsilon\lt 1/2\), split the posterior law into
\(M_n\le\epsilon\), \(\epsilon\lt M_n\lt 1-\epsilon\), and
\(M_n\ge1-\epsilon\). Assumption (21.6) makes the middle mass vanish and the last mass tend to \(\beta\). Equations (21.20), (21.22), and (21.23), followed by \(\epsilon\downarrow0\), prove
\[
 \sup_{k/n\ge a_0}
 \left|b_{n,k}-\beta\log(n/k)\right|\longrightarrow0.
 \tag{21.24}
\]

For \(0\le t\le T\), the adjacent support sizes bracketing
\(ne^{-t}\) have \(k/n\ge e^{-T}/2\) once \(n\) is sufficiently large. Time sharing between their uniform-list disclosure encoders realizes exact utility \(t\). Equation (21.24) bounds its leakage by
\(\beta t+o(1)\), uniformly in \(t\in[0,T]\); \(t=0\) uses the uninformative encoder. Conversely, averaging the inequality
\(b_n(w)\ge c_nd_n(w)\) over the posterior laws induced by any disclosure gives
\(F_n(t)\ge c_nt\). Since \(c_n\to\beta\), these bounds prove (21.9). \(\square\)

The theorem concerns the smallest ratio over all alternative priors, not convergence of the ratio for each individual prior. Other priors can retain a strictly larger fraction of their relative entropy.

### 21.2. A general information-spectrum criterion

Consider a triangular array of signal and background laws \(Q_n\ll P_n\), with
\[
 L_n=\frac{dQ_n}{dP_n}.
\]
Conditional on the hidden index \(I_n=i\), observe \(n\) independent coordinates, the \(i\)-th with law \(Q_n\) and all others with law \(P_n\). The likelihood need not be bounded, and no finite relative-entropy or variance assumption is imposed in the following theorem. Under \(Q_n\), \(L_n>0\) almost surely, so its logarithm is defined there.

The truncation and change-of-measure estimates in the proof belong to the likelihood-spectrum approach exemplified by [25]. Their purpose here is to verify the posterior condition needed for the uniform reverse inequality in Theorem 21.1.

**Theorem 21.2 (spectral separation gives purification).**
Suppose
\[
 Q_n\{\log L_n>\log n\}\longrightarrow\beta,
 \qquad 0\le\beta\le1,
 \tag{21.25}
\]
and, for every fixed \(A\lt \infty\),
\[
 Q_n\{|\log L_n-\log n|\le A\}\longrightarrow0.
 \tag{21.26}
\]
Then the uniform-prior largest posterior obeys (21.6), and therefore
\[
 c_n\longrightarrow\beta,\qquad
 \gamma_n\longrightarrow\beta,\qquad
 F_n(t)\longrightarrow\beta t
 \quad\text{locally uniformly for fixed }t\ge0.
 \tag{21.27}
\]

A sufficient condition for (21.25)--(21.26) is the existence of deterministic \(v_n\to\infty\) and a real random variable \(W\) with \(\mathbb P(W=0)=0\) such that
\[
 \frac{\log L_n-\log n}{v_n}
 \ \Longrightarrow\ W
 \quad\text{under }Q_n.
 \tag{21.28}
\]
In that case \(\beta=\mathbb P(W>0)\).

*Proof.* The planted-coordinate experiment is fully permutation symmetric. Given its coordinates \(X_1,\ldots,X_n\), the posterior is
\[
 \Pi_{n,i}
 =\frac{L_n(X_i)}{\sum_jL_n(X_j)}.
 \tag{21.29}
\]
The denominator is positive almost surely under every planted law, because the true coordinate has positive likelihood. Work under true index 1, writing \(T_n=L_n(X_1)\) with \(X_1\sim Q_n\), and
\[
 B_n=\sum_{i=2}^n L_n(X_i),\qquad X_i\stackrel{\mathrm{iid}}{\sim}P_n.
\]
The law of the invariant statistic \(M_n\) is the same under every true index, hence the same as under the uniform predictive law.

Truncate the backgrounds at \(n\):
\[
 B_n^{\le}=\sum_{i=2}^n L_n(X_i)\mathbf1_{\{L_n(X_i)\le n\}}.
\]
Change of measure gives
\[
 \mathbb E\frac{B_n^{\le}}n
 =\frac{n-1}{n}Q_n\{L_n\le n\}
 \longrightarrow1-\beta.
 \tag{21.30}
\]
The summands are independent and bounded. Their variance satisfies
\[
 \operatorname{Var}\left(\frac{B_n^{\le}}n\right)
 \le\mathbb E_{Q_n}\left[
       \frac{L_n}{n}\mathbf1_{\{L_n\le n\}}
     \right].
 \tag{21.31}
\]
For every fixed \(A>0\), the right side is at most
\[
 e^{-A}
 +Q_n\{-A\lt \log L_n-\log n\le0\}.
\]
By (21.26), its limit superior is at most \(e^{-A}\); letting \(A\to\infty\) proves that the variance tends to zero.

The probability of a discarded background term also vanishes. Indeed,
\[
 \mathbb P\{B_n\ne B_n^{\le}\}
 \le nP_n\{L_n>n\}
 =\mathbb E_{Q_n}\left[
        \frac n{L_n}\mathbf1_{\{L_n>n\}}
      \right]
 \le e^{-A}
     +Q_n\{0\lt \log L_n-\log n\le A\}.
 \tag{21.32}
\]
Thus
\[
 \frac{B_n}{n}\longrightarrow1-\beta
 \quad\text{in probability}.
 \tag{21.33}
\]
This conclusion does not assert uniform integrability of the untruncated background sum.

For every fixed \(\epsilon>0\), the same argument gives
\[
 \begin{aligned}
 \mathbb P\left\{\max_{i\ge2}L_n(X_i)>\epsilon n\right\}
 &\le nP_n\{L_n>\epsilon n\}\\
 &\le e^{-A}
   +\epsilon^{-1}
      Q_n\{\log\epsilon\lt \log L_n-\log n\le A\},
 \end{aligned}
 \tag{21.34}
\]
for \(A>\max(0,\log\epsilon)\). First let \(n\to\infty\) and then \(A\to\infty\). It follows that the largest background likelihood divided by \(n\) tends to zero in probability.

Let
\[
 V_n=\mathbf1_{\{T_n>n\}}.
\]
Its success probability tends to \(\beta\). On \(V_n=1\), the ratio \(T_n/n\) escapes to infinity: for every fixed \(K>1\),
\[
 \mathbb P\{V_n=1,\ T_n/n\le K\}
 \le Q_n\{0\lt \log L_n-\log n\le\log K\}\to0.
\]
Together with tightness of \(B_n/n\), this gives
\(M_n\ge T_n/(T_n+B_n)\to1\) on that event, in the sense that the probability of \(V_n=1\) and \(M_n\lt 1-\epsilon\) vanishes.

On \(V_n=0\), the ratio \(T_n/n\) escapes to zero, by the corresponding lower half of (21.26). If \(\beta\lt 1\), equation (21.33) supplies a positive limiting denominator, and (21.34) shows
\[
 M_n
 =\frac{\max(T_n,\max_{i\ge2}L_n(X_i))}{T_n+B_n}
 \longrightarrow0
\]
on \(V_n=0\). If \(\beta=1\), the probability of \(V_n=0\) itself tends to zero, so no division by the zero limit in (21.33) is needed. We have proved
\(M_n-V_n\to0\) in probability. This is (21.6), and Theorem 21.1 proves (21.27).

Finally, under (21.28), continuity of the limiting distribution at zero gives (21.25). For each fixed \(A\) and each \(\delta>0\), eventually \(A/v_n\lt \delta\). The limit superior of the probability in (21.26) is then at most \(\mathbb P(|W|\le\delta)\), by the closed-set bound for weak convergence. Letting \(\delta\downarrow0\) proves (21.26). \(\square\)

### 21.3. The sparse Gaussian critical window

Let the observation under input \(i\) be
\[
 X=\mu_n e_i+Z,\qquad Z\sim N(0,I_n),\qquad \mu_n\ge0.
 \tag{21.35}
\]
The input is the hidden signal location. Its uniform-prior posterior is proportional to
\(\exp(\mu_nX_i-\mu_n^2/2)\). Write \(\Phi\) for the standard normal distribution function.

This is the orthogonal Gaussian code in [26, proof of Theorem 2, equations (17)--(18)], with \(M=n\), \(E=\mu_n^2\), and noise parameter \(N_0=2\). The correct-decoding limit \(\Phi(s)\) follows from that exact maximum-likelihood expression and the asymptotics of Gaussian maxima. We use the same transition to evaluate \(c_n\) and \(F_n\); the recovery threshold and its normal probability profile are not separate originality claims.

**Theorem 21.3 (Gaussian critical purification and all-prior information retention).**
If
\[
 \mu_n=\sqrt{2\log n}+s_n,\qquad s_n\longrightarrow s\in\mathbb R,
 \tag{21.36}
\]
then
\[
 M_n\Longrightarrow\operatorname{Bernoulli}(\Phi(s)),
 \tag{21.37}
\]
and
\[
 \boxed{\qquad
 c_n\to\Phi(s),\qquad
 \gamma_n\to\Phi(s),\qquad
 \sup_{0\le t\le T}|F_n(t)-\Phi(s)t|\to0
 \quad(T\lt \infty).
 \qquad}
 \tag{21.38}
\]
If \(s_n\to+\infty\), the corresponding limits are \(1,1,t\), locally uniformly for the curve; \(M_n\to1\) in probability. If \(s_n\to-\infty\), while \(\mu_n\ge0\), the corresponding limits are \(0,0,0\), and \(M_n\to0\) in probability.

*Proof.* Take \(P_n=N(0,1)\), \(Q_n=N(\mu_n,1)\). Under \(Q_n\),
\[
 \log L_n=\mu_n Z+\frac{\mu_n^2}{2},
 \qquad Z\sim N(0,1).
 \tag{21.39}
\]
Put \(b_n^{\mathrm G}=\sqrt{2\log n}\). In the finite-\(s\) regime, \(\mu_n\to\infty\), and
\[
 \frac{\log L_n-\log n}{\mu_n}
 =Z+z_n,\qquad
 z_n=\frac{\mu_n}{2}-\frac{\log n}{\mu_n}
     =s_n-\frac{s_n^2}{2\mu_n}\longrightarrow s.
 \tag{21.40}
\]
Thus (21.28) holds with \(v_n=\mu_n\) and \(W=Z+s\), which has no atom at zero. Theorem 21.2 gives (21.37)--(21.38).

For the divergent offsets, compare experiments by Gaussian degradation. If \(0\le\mu\le\nu\) and \(\nu>0\), transform an observation at amplitude \(\nu\) into
\[
 \widetilde X=\frac{\mu}{\nu}X
             +\sqrt{1-\frac{\mu^2}{\nu^2}}\,Z',
 \qquad Z'\sim N(0,I_n)
 \text{ independent}.
 \tag{21.41}
\]
Its conditional law is exactly \(N(\mu e_i,I_n)\). Therefore, as functions of the nonnegative amplitude, \(c_n\), \(\gamma_n\), and \(F_n(t)\) are nondecreasing. For \(c_n\), apply data processing to every \(w\) and then take the infimum. For \(\gamma_n\), divide the same inequality along a local zero-sum perturbation and pass to its limit. For \(F_n\), apply data processing to each feasible disclosure and take the infimum. Their universal bounds are
\(0\le c_n,\gamma_n\le1\) and \(0\le F_n(t)\le t\).

If \(s_n\to+\infty\), then for every fixed \(C\), eventually
\(\mu_n\ge\sqrt{2\log n}+C\). The finite-\(C\) limits give
\(\liminf c_n,\liminf\gamma_n\ge\Phi(C)\).
Let \(C\to+\infty\). For the curves, the same comparison on \(0\le t\le T\) leaves an error at most
\((1-\Phi(C))T+o(1)\), so convergence to \(t\) is locally uniform.
If \(s_n\to-\infty\), the reversed comparison with any fixed \(C\), followed by \(C\to-\infty\), gives the zero limits uniformly on fixed budgets.

Finally, \(\mathbb E M_n\) is the optimal uniform-prior probability of correctly identifying the input. This probability is also nondecreasing under (21.41): an observer of the stronger experiment can simulate the weaker experiment and its decoder. The same comparisons with the finite-\(C\) limit \(\mathbb E M_n\to\Phi(C)\) give \(\mathbb E M_n\to1\) or \(0\), respectively. Boundedness \(0\le M_n\le1\) then gives the stated convergence in probability. \(\square\)

At \(\mu_n=0\), all input-conditional laws coincide: \(M_n=1/n\) and \(c_n=\gamma_n=F_n(t)=0\) exactly. Every fixed finite amplitude also lies in the \(s_n\to-\infty\) regime as \(n\to\infty\). The critical conclusion concerns amplitudes growing with the number of possible locations; it must not be read as a fixed-dimensional limit in the signal amplitude. If
\(\mu_n^2/(2\log n)\to r\lt 1\) or \(r>1\), the limits in (21.38) reduce respectively to the zero or one endpoints. The finite-offset formula resolves the narrower nontrivial window between those regimes.

### 21.4. A repeated-observation critical window

A second application concerns repeated evidence at each possible location. Fix laws \(Q\ll P\), and let
\[
 Z=\log\frac{dQ}{dP}
 \quad\text{under }Q,\qquad
 0\lt D=\mathbb E_Q Z\lt \infty,\qquad
 0\lt V=\operatorname{Var}_Q(Z)\lt \infty.
 \tag{21.42}
\]
At each of \(n\) locations observe \(r_n\in\mathbb N_{\ge1}\) independent samples. The hidden location has law \(Q^{r_n}\); every other location has law \(P^{r_n}\).

The information-spectrum threshold and normal window for convex splitting already appear in [27]. In its classical finite-alphabet iid setting, [32, Theorem D.1] more sharply identifies the total variation between the uniformly planted output and the all-background output with the signal likelihood tail, up to an error \(O(r_n^{-1/2})\) throughout a bounded standardized window. That comparison uses the all-background law as reference. The present corollary concerns every alternative location prior against the uniform-location output, through the infimum in (21.3), and the privacy funnel in (21.5). No new likelihood-tail or total-variation threshold is asserted.

**Corollary 21.4 (critical repetition count).**
If
\[
 \frac{r_nD-\log n}{\sqrt{r_nV}}
 \longrightarrow s\in\mathbb R,
 \tag{21.43}
\]
then the largest posterior converges to
\(\operatorname{Bernoulli}(\Phi(s))\), and the coefficient and fixed-budget limits are precisely (21.38).
Equivalently, the critical window can be parameterized as
\[
 r_n=\frac{\log n}{D}
       +s\sqrt{\frac{V\log n}{D^3}}
       +o(\sqrt{\log n}).
 \tag{21.44}
\]
If the standardized shift in (21.43) tends to \(+\infty\) or \(-\infty\), the respective limits are the one or zero endpoints.

*Proof.* For finite \(s\), condition (21.43) forces \(r_n\to\infty\). The log likelihood at the signal location is a sum of \(r_n\) independent copies of \(Z\). The central limit theorem gives
\[
 \frac{\log(dQ^{r_n}/dP^{r_n})-\log n}{\sqrt{r_nV}}
 \Longrightarrow N(s,1).
\]
The scale \(\sqrt{r_nV}\) diverges, so Theorem 21.2 applies. Condition (21.43) also implies \(r_n/\log n\to1/D\); substitution gives (21.44), and the converse follows by the same algebra.

For a divergent standardized shift, Chebyshev's inequality gives both the required limiting sign probability and vanishing probability in every fixed strip about \(\log n\). Indeed, the distance
\(|r_nD-\log n|\) tends to infinity and dominates \(\sqrt{r_nV}\), so the probability of crossing to the wrong side, or entering any fixed strip, tends to zero. Theorem 21.2 then yields the endpoint limits. \(\square\)

The assumptions \(D>0\) and \(V>0\) are material to this normal critical window. If \(Q=P\), the experiment is uninformative. A positive constant log likelihood under \(Q\) has \(V=0\) and need not have the same critical behavior; it is covered only when the direct information-spectrum hypotheses of Theorem 21.2 can be checked.

### 21.5. Why the fixed-strip condition cannot be discarded

**Proposition 21.5 (a Poisson-list obstruction).**
Condition (21.25) alone does not determine the limit of \(c_n\), even for a fully symmetric planted-coordinate experiment.

*Proof.* On the two-point space \(\{0,1\}\), let
\[
 P_n\{1\}=\frac1{2n},\qquad Q_n\{1\}=1.
 \tag{21.45}
\]
Then \(L_n(1)=2n\), \(L_n(0)=0\), and under \(Q_n\),
\[
 \log L_n-\log n=\log2.
\]
Thus the tail probability in (21.25) equals one, while the fixed-strip condition fails.

The posterior is uniform over the locations where the observed coordinate equals one. Under a true planted location their number is
\[
 R_n=1+\operatorname{Bin}\left(n-1,\frac1{2n}\right)
 \Longrightarrow R=1+\operatorname{Pois}(1/2).
 \tag{21.46}
\]
For a uniform posterior on \(r\) locations, the quantity in (21.10) is
\[
 G=h(r),\qquad
 h(1)=1,\qquad
 h(r)=1+(r-1)\log(1-1/r)\quad(r\ge2).
 \tag{21.47}
\]
Here \(0\le h(r)\le1\), and \(h(r)\lt 1\) for \(r\ge2\). The bounded binomial-to-Poisson limit and (21.11) show that the missing-coordinate ratio tends to \(\mathbb E h(R)\). Therefore
\[
 \limsup_{n\to\infty}c_n
 \le\mathbb E h(R)
 \le1-\frac{e^{-1/2}}2\log2
 \lt 1.
 \tag{21.48}
\]
The second inequality uses only the event \(R=2\), whose probability is
\(e^{-1/2}/2\), and \(h(2)=1-\log2\). This contradicts the conclusion that the unit tail probability by itself would force \(c_n\to1\).

There is also an obstruction at the other endpoint. For \(n\ge3\), replace (21.45) by \(P_n\{1\}=2/n\), \(Q_n\{1\}=1\). The signal log likelihood minus \(\log n\) is now \(-\log2\), so the tail probability is zero. But the observed list has size one with probability
\((1-2/n)^{n-1}\to e^{-2}\), independently of the input. That shell reveals the input exactly, and the other shells contribute nonnegative divergence. Hence
\[
 \liminf_{n\to\infty}c_n\ge e^{-2}>0.
 \tag{21.49}
\]
Neither example asserts an exact solution for the full Poisson-list limiting coefficient. They establish only the failure of the tail-only implication and the need for an additional spectral separation condition. \(\square\)


## 22. Information-spectrum control of the complete planted-coordinate frontier

The bounded fixed-likelihood assumptions of Section 19 are unnecessary for a dimension-uniform additive approximation to the entire information tradeoff. Here the signal and background laws may vary with the number of coordinates, and the likelihood ratio may be unbounded. No moment assumption, including finite relative entropy, is required: absolute continuity of the signal law with respect to the background law is sufficient.

The planted-product experiment is the classical specialization of the convex-splitting construction, including nonuniform location weights [28, Definition 3]. Its relative-entropy upper estimate is already present in the classical specialization of [28, equations (43)--(46)]. Conditioning on a selected component followed by Jensen's inequality also has a soft-covering precedent [31, Section III-A, equations (9)--(10)]. The auxiliary estimate below is a standard size-bias and information-spectrum argument; we include its complete proof and do not assert that this elementary estimate is new. The conclusion obtained by combining it with the exact support reduction of Section 20 is a uniform approximation to the complete privacy frontier, over its whole utility interval. In particular, a weak limit of the signal log-likelihood determines every diverging-scale frontier without a uniform-integrability assumption. Initial slopes and bounded-utility limits require a separate argument; an additive approximation alone does not determine them.

### 22.1. A centered size-bias estimate without moment assumptions

Let \(P,Q\) be probability measures on the same measurable space, with
\[
Q\ll P,\qquad L=\frac{dQ}{dP},\qquad
\mathbb E_P L=1.
\tag{22.1}
\]
Choose a nonnegative finite version of \(L\), \(P\)-almost surely. Then \(0\lt L\lt \infty\), \(Q\)-almost surely. Values of \(\log L\) on the \(Q\)-null set \(\{L=0\}\) are immaterial.

For \(j\ge1\), let \(L_i\) denote \(L\) evaluated at coordinate \(i\), and write \(\xi_j=Q\otimes P^{j-1}\). Under \(\xi_j\), put
\[
\begin{split}
A_j&=\frac1j\sum_{i=1}^jL_i,\qquad
B_j=\frac1j\sum_{i=2}^jL_i,\qquad S_j=\log L_1-\log j,\\
\delta_j&=\log A_j-(S_j)_+.
\end{split}
\tag{22.2}
\]
The positive first likelihood makes \(A_j>0\), \(\xi_j\)-almost surely, so these are finite random variables. Their separate expectations need not all be finite.

**Lemma 22.1 (uniform centered size-bias estimate).** Under (22.1), for every integer \(j\ge1\),
\[
\mathbb E_{\xi_j}(\delta_j)_-\le\frac1e,\qquad
\mathbb E_{\xi_j}(\delta_j)_+\le\log(2-1/j)\le\log2.
\tag{22.3}
\]
In particular, \(\delta_j\) is integrable and
\(-1/e\le\mathbb E_{\xi_j}\delta_j\le\log(2-1/j)\), uniformly over all likelihood distributions and all \(j\).

**Proof.** The density of \(\xi_j\) relative to \(P^j\) is \(L_1\). Symmetry of \(A_j\) under \(P^j\) gives
\[
\mathbb E_{\xi_j}h(A_j)
=\mathbb E_{P^j}A_jh(A_j)
\tag{22.4}
\]
for every nonnegative measurable \(h\), with the product interpreted as zero on \(\{A_j=0\}\). Applying it to \(h(x)=(\log x)_-\) yields
\[
\mathbb E_{\xi_j}(\log A_j)_-
=\mathbb E_{P^j}A_j(\log A_j)_-\le\frac1e,
\tag{22.5}
\]
because \(\sup_{0\le x\le1}(-x\log x)=1/e\).

Since \(A_j=e^{S_j}+B_j\), the pointwise inequalities
\[
\log A_j\ge S_j,\qquad
\log A_j\le (S_j)_++\log(1+B_j)
\]
show that \((\delta_j)_-=(\log A_j)_-\) and
\((\delta_j)_+\le\log(1+B_j)\).
Finally, Jensen's inequality and
\(\mathbb E_{\xi_j}B_j=(j-1)/j\) give
\(\mathbb E_{\xi_j}\log(1+B_j)\le\log(2-1/j)\).
These arguments include \(j=1\), where \(B_j=0\). \(\square\)

For \(n\ge2\) and a prior \(w\in\Delta_n\), let \(T_nw\) denote the law of the entire observation vector when \(I\sim w\), the coordinate at \(I\) has law \(Q\), and all other coordinates independently have law \(P\). Its density relative to \(P^n\) is
\(A_w=\sum_iw_iL_i\). Put \(u_n=(1/n,\ldots,1/n)\), so \(T_nu_n\) has density \(A_n\).
On \(\{A_n>0\}\), the output likelihood ratio is \(A_w/A_n\le n\|w\|_\infty\).
On \(\{A_n=0\}\), every \(L_i\), and therefore \(A_w\), is zero; that event is null under both output laws. Consequently every output divergence \(D(T_nw\Vert T_nu_n)\) is finite, irrespective of \(D(Q\Vert P)\).

Write \(u_{[k]}\) for the prior uniform on the first \(k\) coordinates, and put
\[
b_{n,k}=D(T_nu_{[k]}\Vert T_nu_n)
=\mathbb E_{\xi_n}\log\frac{A_k}{A_n}.
\tag{22.6}
\]
To verify the second equality, the output density for \(u_{[k]}\) is \(A_k\), and \(\log(A_k/A_n)\) is symmetric in the first \(k\) coordinates. Its positive and negative parts are integrable under the law with density \(A_k\): the positive part is at most \(\log(n/k)\), and the negative-part expectation is at most \(1/e\), by applying \(-r\log r\le1/e\) on \(0\le r\le1\) to \(r=A_k/A_n\) under the probability law with density \(A_n\). Symmetrizing the first \(k\) density terms therefore replaces \(A_k\) by \(L_1\) and proves (22.6). Under \(\xi_n\), \(A_k,A_n>0\), so the displayed logarithmic ratio has no zero-denominator ambiguity.

The normalized likelihood vector relative to \(T_nu_n\) is
\((L_i/A_n)_{i=1}^n\). It is exchangeable, its entries are in \([0,n]\), and their sum is \(n\), almost surely under \(T_nu_n\). Section 20 therefore applies even though the original likelihood \(L\) is unbounded. For a prior uniform on a \(k\)-element support, its input and output relative entropies are
\[
\begin{split}
d_{n,k}&=\log(n/k),\\
b_{n,k}
&=\mathbb E_{\xi_n}\bigl[(S_k)_+-(S_n)_+\bigr]
 +\mathbb E_{\xi_n}\delta_k-\mathbb E_{\xi_n}\delta_n,
\qquad 1\le k\le n.
\end{split}
\tag{22.7}
\]
This is an identity of finite quantities. In fact, the bracket lies in \([0,d_{n,k}]\), while the marginal law of \(\delta_j\) under \(\xi_n\) is its law under \(\xi_j\), to which Lemma 22.1 applies.

With \(I\) uniform and \(X\) denoting the complete observation, define
\[
\begin{split}
\mathcal F_n(t)
&=\inf\{I(V;X):V-I-X,\ I(V;I)=t\}\\
&=\min_{\substack{\lambda_k\ge0,\ \sum_{k=1}^n\lambda_k=1\\
                 \sum_{k=1}^n\lambda_k d_{n,k}=t}}
  \sum_{k=1}^n\lambda_k b_{n,k},
\qquad 0\le t\le\log n.
\end{split}
\tag{22.8}
\]
The equality is precisely the complete-frontier theorem of Section 20. Its minimizing points are achieved by disclosing a uniformly selected support containing \(I\), with at most two support sizes mixed. In particular,
\(\mathcal F_n(0)=0\),
\(\mathcal F_n(\log n)=I(I;X)\), and
\(0\le\mathcal F_n(t)\le t\).
If \(P=Q\), all these frontiers are identically zero.

For comparison with Sections 18--19, if \(D(Q\Vert P)\lt \infty\), define
\(a_j=\mathbb E_{P^j}\phi(A_j)\) and
\(m_j=\mathbb E_Q(\log L-\log j)_+\), where
\(\phi(x)=x\log x\) and \(\phi(0)=0\).
Both quantities are then finite, (22.4) gives
\(a_j=\mathbb E_{\xi_j}\log A_j\), and Lemma 22.1 gives
\[
m_j-\frac1e\le a_j\le m_j+\log(2-1/j).
\]
Symmetry also gives \(b_{n,k}=a_k-a_n\); the cross term is justified by
\(\mathbb E A_k|\log A_n|=\mathbb E A_n|\log A_n|\lt \infty\).
The familiar upper estimate
\[
a_j\le \mathbb E_Q\log\frac{L+j-1}{j}
\le m_j+\log(2-1/j)
\]
follows by Jensen's inequality conditional on \(L_1\); its first step is the classical specialization of [28, equations (43)--(45)]. If \(D(Q\Vert P)=\infty\), then every \(a_j\) and \(m_j\) is infinite: \(\mathbb E_Q(\log L)_-\le1/e\) and (22.2)--(22.5) show this directly. Equations (22.6)--(22.8) remain finite and valid in that case. Neither \(a_k-a_n\) nor \(m_k-m_n\) is used as an undefined subtraction of infinities.

### 22.2. A uniform approximation over the whole utility interval

Define the signal information-spectrum curve
\[
G_n(t)=
\mathbb E_Q\left[
  (\log L-\log n+t)_+-(\log L-\log n)_+
\right],\qquad 0\le t\le\log n,
\tag{22.9}
\]
and write
\[
C=\log2+\frac1e,\qquad
C_*=\frac54\log2+\frac1e\lt 1.235.
\tag{22.10}
\]
The integrand in (22.9) belongs to \([0,t]\). Therefore \(G_n\) is finite, convex, nondecreasing and \(1\)-Lipschitz, with \(G_n(0)=0\).

**Theorem 22.2 (complete-frontier additive bound).** For every pair satisfying (22.1), every \(n\ge2\), and every \(t\in[0,\log n]\),
\[
G_n(t)-C
\ \le\ \mathcal F_n(t)\
\le G_n(t)+C+\frac{\log2}{4}.
\tag{22.11}
\]
In particular,
\[
\sup_{0\le t\le\log n}
|\mathcal F_n(t)-G_n(t)|\le C_*.
\tag{22.12}
\]
The constants are absolute. No finite relative entropy, finite chi-square divergence, or bound on \(L\) is required, and the pair \(P,Q\) may vary with \(n\). No optimality of \(C_*\) is asserted.

**Proof.** At each support coordinate, (22.7) gives the finite identity
\[
b_{n,k}-G_n(d_{n,k})
=\mathbb E_{\xi_n}\delta_k-\mathbb E_{\xi_n}\delta_n.
\]
Lemma 22.1 places each of the last two expectations in \([-1/e,\log2]\), and hence
\[
|b_{n,k}-G_n(d_{n,k})|\le C.
\tag{22.13}
\]
For any feasible convex combination in (22.8), convexity gives
\[
\sum_k\lambda_kb_{n,k}
\ge\sum_k\lambda_kG_n(d_{n,k})-C
\ge G_n(t)-C.
\]
This proves the lower bound.

For the upper bound, bracket \(t\) by two consecutive support coordinates \(a\le t\le b\). If \(t\) is itself a support coordinate, (22.13) is sufficient. Otherwise, let \(x=t-a\), \(y=b-t\), so \(x+y=b-a\). For any convex nondecreasing \(1\)-Lipschitz function \(G\),
\[
\begin{split}
0
&\le \frac{y}{x+y}G(a)+\frac{x}{x+y}G(b)-G(t)\\
&=\frac{x}{x+y}\bigl(G(b)-G(t)\bigr)
 -\frac{y}{x+y}\bigl(G(t)-G(a)\bigr)\\
&\le\frac{xy}{x+y}\le\frac{b-a}{4}.
\end{split}
\tag{22.14}
\]
Here the first inequality is convexity; the second uses monotonicity and the Lipschitz bound. The support grid has consecutive gaps
\(\log((k+1)/k)\le\log2\).
The convex combination of the two corresponding points is feasible in (22.8). Applying (22.13) at its endpoints and then (22.14) proves the upper bound. This argument also covers both endpoints of the full interval. \(\square\)

This result concerns an entire optimization over auxiliary disclosures and all induced priors, not only the information of the uniform-input experiment at \(t=\log n\). Its connection to the information spectrum uses the exact finite support reduction. The elementary size-bias estimate by itself does not justify replacing a privacy optimization by a one-dimensional curve.

### 22.3. A weak-limit theorem without uniform integrability

Now allow a different pair \(P_n,Q_n\) for every integer \(n\ge2\), on possibly different measurable spaces, subject only to
\(Q_n\ll P_n\).
Use the notation \(L_n=dQ_n/dP_n\) and let \(\mathcal F_n\) be the corresponding \(n\)-coordinate frontier. The scale below is denoted by \(\tau_n\) to distinguish it from the mixture entropies \(a_k\).

**Theorem 22.3 (scaled information-spectrum frontier).** Suppose \(\tau_n>0\), \(\tau_n\to\infty\), and under the signal law \(Q_n\),
\[
W_n=\frac{\log L_n-\log n}{\tau_n}
\ \Rightarrow\ W,
\tag{22.15}
\]
where \(W\) has a probability distribution on \(\mathbb R\). No moment hypothesis on \(W\), no uniform-integrability hypothesis on \(W_n\), and no restriction on atoms of \(W\) are required. Put
\[
f(t)=\mathbb E\bigl[(W+t)_+-W_+\bigr],\qquad t\ge0,
\tag{22.16}
\]
where the expectation means the expectation of the displayed difference, not the difference of two possibly infinite expectations. For every finite \(T\ge0\),
\[
\sup_{0\le t\le \min\{T,\log n/\tau_n\}}
\left|
\frac{\mathcal F_n(\tau_nt)}{\tau_n}-f(t)
\right|\longrightarrow0.
\tag{22.17}
\]
In particular, if \(\log n/\tau_n\to\infty\), the convergence is locally uniform on the whole nonnegative \(t\)-axis.

**Proof.** For each fixed \(t\ge0\), the function
\(h_t(x)=(x+t)_+-x_+\) is continuous in \(x\), is bounded between \(0\) and \(t\), and satisfies
\(|h_t(x)-h_s(x)|\le|t-s|\) for all \(s,t\ge0\).
Weak convergence therefore yields
\(\mathbb E h_t(W_n)\to\mathbb E h_t(W)\).
These expectations, as functions of \(t\), are uniformly \(1\)-Lipschitz. Approximating a fixed interval \([0,T]\) by a finite mesh proves
\[
\sup_{0\le t\le T}
|\mathbb E h_t(W_n)-\mathbb E h_t(W)|\longrightarrow0.
\]
Exactly, for every admissible \(t\) and without any asymptotic expansion,
\[
\frac{G_n(\tau_nt)}{\tau_n}=\mathbb E h_t(W_n).
\]
On the admissible interval \(\tau_nt\le\log n\), Theorem 22.2 bounds the difference between the left side and \(\mathcal F_n(\tau_nt)/\tau_n\) by \(C_*/\tau_n\), proving (22.17). \(\square\)

The limit \(f\) is convex, nondecreasing and \(1\)-Lipschitz. For \(t>0\), its one-sided derivatives are
\(f'_-(t)=\Pr\{W>-t\}\) and
\(f'_+(t)=\Pr\{W\ge-t\}\); the latter formula also gives \(f'_+(0)\).
Thus an atom creates a corner but does not invalidate the limiting curve.

### 22.4. Gaussian signal strengths and two diverging scales

Take \(P=N(0,1)\) and \(Q=N(\mu,1)\), with \(\mu>0\). The full observation is the \(n\)-vector, with one coordinate carrying the mean shift. This is the classical orthogonal Gaussian signalling experiment [26]. Under \(Q\),
\[
\log L=\mu Z+\frac{\mu^2}{2},\qquad Z\sim N(0,1).
\tag{22.18}
\]
Let \(\varphi\) and \(\Phi\) denote the standard normal density and distribution function, and set
\[
\Psi(x)=\varphi(x)+x\Phi(x)=\mathbb E(Z+x)_+,\qquad
z_{n,\mu}=\frac{\mu}{2}-\frac{\log n}{\mu}.
\tag{22.19}
\]
The integral identity for \(\Psi\) follows by integrating
\(\int_{-x}^{\infty}(z+x)\varphi(z)\,dz\);
in particular, \(\Psi'(x)=\Phi(x)\).
The information-spectrum curve has the closed form
\[
G_{n,\mu}(t)
=\mu\left[
\Psi\!\left(z_{n,\mu}+\frac{t}{\mu}\right)
-\Psi(z_{n,\mu})
\right],
\qquad 0\le t\le\log n.
\tag{22.20}
\]
The bounds (22.11)--(22.12) are uniform jointly in \(n\ge2\), \(\mu>0\), and all admissible \(t\). At \(\mu=0\), the signal and background coincide, so set \(G_{n,0}=\mathcal F_{n,0}=0\).

**Corollary 22.4 (Gaussian macroscopic and critical-scale limits).**

(a) If \(\mu_n\ge0\) and
\(\mu_n^2/(2\log n)\to r\in[0,\infty)\), then
\[
\sup_{0\le x\le1}
\left|
\frac{\mathcal F_{n,\mu_n}(x\log n)}{\log n}
-\bigl((x+r-1)_+-(r-1)_+\bigr)
\right|\longrightarrow0.
\tag{22.21}
\]
If the ratio instead tends to \(+\infty\), the same normalized frontiers converge uniformly to \(x\) on \([0,1]\).

(b) If
\(\mu_n=\sqrt{2\log n}+s_n\) with \(s_n\to s\in\mathbb R\), then for every finite \(T\ge0\),
\[
\sup_{0\le t\le T}
\left|
\frac{\mathcal F_{n,\mu_n}(t\mu_n)}{\mu_n}
-\bigl(\Psi(s+t)-\Psi(s)\bigr)
\right|\longrightarrow0.
\tag{22.22}
\]
All budgets in (22.22) are admissible for sufficiently large \(n\).

**Proof.** For part (a), set \(\tau_n=\log n\). Under the signal law,
\[
\frac{\log L_n-\log n}{\log n}
=\frac{\mu_n}{\log n}Z
 +\frac{\mu_n^2}{2\log n}-1
\ \Rightarrow\ r-1,
\]
because \(\mu_n/\log n\to0\) whenever \(r\lt \infty\). Theorem 22.3 with a deterministic limit gives (22.21), including \(r=0\) and both utility endpoints.
If \(r_n=\mu_n^2/(2\log n)\to\infty\), then
\(z_{n,\mu_n}=(\mu_n/2)(1-1/r_n)\to\infty\).
Since the integrand in (22.9) equals \(t\) when \(\log L_n\ge\log n\), and always lies in \([0,t]\),
\[
t\Phi(z_{n,\mu_n})\le G_{n,\mu_n}(t)\le t.
\]
After division by \(\log n\), the uniform error in Theorem 22.2 vanishes and the asserted limit follows.

For part (b), \(\mu_n\to\infty\), \(\log n/\mu_n\to\infty\), and the exact identity
\[
z_{n,\mu_n}
=s_n-\frac{s_n^2}{2\mu_n}
\longrightarrow s
\]
gives
\((\log L_n-\log n)/\mu_n=Z+z_{n,\mu_n}\Rightarrow Z+s\).
Apply Theorem 22.3 with \(\tau_n=\mu_n\), and then (22.19), to obtain (22.22). \(\square\)

For the orthogonal one-hot specialization, the null-mixture macroscopic hinge is already covered by the Gaussian all-or-nothing framework [29]. Here (22.21) concerns the complete optimized disclosure frontier, including every intermediate utility. The critical-scale limit has derivative \(\Phi(s+t)\), while the macroscopic limit is piecewise linear. These statements concern budgets of orders \(\sqrt{\log n}\) and \(\log n\), respectively. They do not infer an unscaled initial slope by differentiating a limit: the \(O(1)\) error in (22.11) is insufficient for such an inference. All-prior initial-slope and fixed-budget limits follow from the separate posterior-purification analysis.

### 22.5. Repeated observations and a general Gaussian critical curve

Gaussian observation laws are not required for the curve in (22.22). The same curve results from a central limit theorem for repeated log-likelihoods.

**Corollary 22.5 (repetition critical window).** Let \(Q\ll P\) be fixed, and suppose
\[
D=\mathbb E_Q\log\frac{dQ}{dP}\in(0,\infty),\qquad
V=\operatorname{Var}_Q\!\left(\log\frac{dQ}{dP}\right)\in(0,\infty).
\tag{22.23}
\]
For each \(n\), each coordinate is now a block of \(r_n\) independent observations. The signal block has law \(Q^{r_n}\), each background block has law \(P^{r_n}\), and exactly one block is the signal. Suppose the positive integers \(r_n\) satisfy
\[
\frac{r_nD-\log n}{\sqrt{r_nV}}\longrightarrow s\in\mathbb R.
\tag{22.24}
\]
Let \(\mathcal F_n^{\mathrm{rep}}\) be the complete frontier of this block experiment. For every finite \(T\ge0\),
\[
\sup_{0\le t\le T}
\left|
\frac{\mathcal F_n^{\mathrm{rep}}(t\sqrt{r_nV})}{\sqrt{r_nV}}
-\bigl(\Psi(s+t)-\Psi(s)\bigr)
\right|\longrightarrow0.
\tag{22.25}
\]
The budgets are eventually admissible. No boundedness of the one-observation likelihood ratio is required.

**Proof.** Condition (22.24) implies \(r_n\to\infty\) and
\(r_n/\log n\to1/D\). Under the signal-block law, the block log-likelihood is a sum of \(r_n\) independent copies of
\(\log(dQ/dP)\), each with mean \(D\) and variance \(V\). The classical central limit theorem and (22.24) give
\[
\frac{\log(dQ^{r_n}/dP^{r_n})-\log n}{\sqrt{r_nV}}
\ \Rightarrow\ Z+s.
\]
Each finite block experiment has relative entropy \(r_nD\lt \infty\).
The scale \(\tau_n=\sqrt{r_nV}\) tends to infinity, and
\(\log n/\tau_n\to\infty\).
Theorem 22.3 gives (22.25). \(\square\)

The positive-variance assumption specifies the Gaussian fluctuation regime. A zero variance does not justify the same normalization; other scales, including deterministic information spectra, are instead covered directly by Theorem 22.3. Neither this corollary nor Theorem 22.3 imposes a moment condition on the raw likelihood ratio beyond what is explicitly stated.

The exponential relative-entropy sample-size scale has an established role in importance sampling [25, Theorems 1.1--1.2]. Here (22.25) determines the complete auxiliary-disclosure frontier in a critical window of the block experiment through the exact support reduction and Theorem 22.3.

### 22.6. An infinite-relative-entropy example

The absence of a relative-entropy hypothesis is substantive. On the positive integers, let
\[
Q\{j\}=\frac{1}{\zeta(2)j^2},\qquad
Z_0=\sum_{j\ge1}Q\{j\}e^{-j},\qquad
P\{j\}=\frac{Q\{j\}e^{-j}}{Z_0}.
\tag{22.26}
\]
Here \(\zeta(2)=\sum_{j\ge1}j^{-2}\), \(0\lt Z_0\lt 1\), and
\(L(j)=Z_0e^j\). Thus \(D(Q\Vert P)=\infty\), and every mixture entropy \(a_k\) discussed after (22.8) is infinite. Nevertheless, every finite position experiment has a finite complete frontier, and Theorem 22.2 applies directly.

In particular, at the full-disclosure endpoint,
\[
\begin{split}
G_n(\log n)
&=\frac1{\zeta(2)}
  \sum_{j\ge1}\frac{\min\{(j+\log Z_0)_+,\log n\}}{j^2},\\
\mathcal F_n(\log n)
&=\frac{\log\log n}{\zeta(2)}+O(1)
\qquad(n\to\infty).
\end{split}
\tag{22.27}
\]
To prove the second statement, put \(h=\log n\) and split the sum at
\(j=\lfloor h-\log Z_0\rfloor\). The terms below this index, apart from a fixed finite initial set, sum
\(\sum j^{-1}+(\log Z_0)\sum j^{-2}=\log h+O(1)\).
The remaining tail is \(h\sum_{j>h-\log Z_0}j^{-2}=O(1)\).
The difference between the true frontier and \(G_n\) is bounded by Theorem 22.2. This example also explains why the logarithmic-ratio formula (22.6) is used in place of subtracting two infinite mixture entropies.

### 22.7. Numerical diagnostics

A deterministic check uses the unbounded likelihood family
\(P=\operatorname{Gamma}(\alpha,\mathrm{rate}=\alpha)\),
\(Q=\operatorname{Gamma}(\alpha+1,\mathrm{rate}=\alpha)\), \(\alpha>0\).
The likelihood ratio is \(L(x)=x\). Addition of independent Gamma variables and differentiation of their moment formula give
\[
a_k=\psi_0(k\alpha+1)-\log(k\alpha),\qquad
m_s=\frac1{\Gamma(\alpha+1)}
\int_{\alpha s}^{\infty}y^\alpha e^{-y}
\log\frac{y}{\alpha s}\,dy,\quad s>0,
\tag{22.28}
\]
where \(\psi_0=\Gamma'/\Gamma\) is the digamma function, and the latter definition extends the spectrum quantity to real support sizes.

For \(\alpha\in\{0.01,0.1,0.5,1,5\}\) and
\(n\in\{2,3,8,32\}\), the accompanying diagnostic script computes the finite frontier by the exact convex-hull characterization and the displayed formula for \(a_k\). It computes \(G_n(t)=m_{ne^{-t}}-m_n\) by adaptive quadrature and checks the asserted bounds at 2,595 utility points across the 20 models. The largest observed absolute difference is approximately \(0.259149\) nats, below \(C_*\approx1.234313\). The largest quadrature error estimate returned by the integrator is \(7.56\times10^{-11}\).

Separately, 48 evaluations of the Gaussian expression (22.20), including both utility endpoints, agree with direct integration of the defining positive-part difference to a maximum absolute discrepancy below \(3.8\times10^{-15}\). Additional scale evaluations concern the explicit function \(G_n\); they are not numerical computations of a finite Gaussian frontier.

These floating-point checks are diagnostics, not proofs or interval certificates. They neither establish the uniform theorem nor demonstrate optimality of its constant; the conclusions for all dimensions, all priors and infinite-relative-entropy experiments follow from the preceding proofs.

## 23. Conclusions and unresolved directions

Full input-permutation symmetry reduces every supporting minimization of output relative entropy against input relative entropy to a finite support-size comparison. This determines the exact complete privacy polygon for arbitrary measurable-output fully symmetric experiments. The proof distinguishes strict negative curvature from flat faces; it supplies a support-uniform optimal representative without an invalid uniqueness assertion in degenerate experiments. The resulting exact list formulas solve the one-retained-coordinate deletion-design problem for every finite size and alphabet.

For fixed bounded nonconstant planted likelihoods, the sharp global information-retention coefficient is asymptotically half the local coefficient. All attaining sequences are characterized by concentration of their squared discrepancy near relatively excluded coordinates. This explains why small input divergence alone does not permit a global optimization to be replaced by its Hessian. At fixed disclosure budgets, multiplication by \(n\) gives the exponential limiting privacy curve of Section 19.

A different regime is governed by posterior purification. A confidence decoder produces a reverse KL bound uniform over all alternative priors, while a missing-coordinate prior attains the same limiting coefficient. General triangular arrays satisfying an information-spectrum escape condition therefore inherit sharp global and local limits and complete fixed-budget frontiers. Established recovery and convex-split thresholds enter as inputs to these optimized information conclusions.

For every absolutely continuous planted signal/background pair, including pairs with infinite relative entropy, a centered size-bias estimate and exact support optimization bound the entire frontier by an explicit information-spectrum curve with absolute error below \(1.235\) nats. Every diverging-scale weak limit yields a complete limiting curve without uniform integrability. The Gaussian and repeated-observation applications display distinct fixed-budget, critical and macroscopic limits; the first of these and the initial coefficient require the separate all-prior argument, not differentiation of an additive approximation.

The all-radius deletion-posterior majorization, equality classification, and noisy design results remain intact, with classical rearrangement, subset spectra, and coupon-collector equivalents attributed to their sources. The lower-half global deletion-design problem for \(m\ge2\) remains unresolved: permutations of physical coordinates do not induce every permutation of the \(m\)-subset input alphabet, so the full-permutation theorem does not apply to that weaker transitive action. The observation-separation bound in Theorem 8.1 concerns another quantity. Nonuniform reference priors, weaker symmetry groups, optimal additive constants, and more precise rates outside the stated hypotheses remain open directions.

## Appendix A. Relation to the existing cylinder comparison

The noiseless order inequality is also a consequence of [5, Theorem 2.6]. Here is an exact reduction, included to avoid attributing a generic comparison to this paper. Give each physical coordinate \(i\) a different prime \(p_i\ge q\), and restrict its distribution to \(q\) residue classes, uniformly. In the notation of [5], take \(\gamma_i=p_i/q\) and allow only exponents zero and one. Every specified nonempty coordinate event then has conditional probability at most \(1/q=\gamma_i/p_i\). The independent comparison indicator at that coordinate has probability \(1/q\). Products over each support and arbitrary nonnegative term weights give exactly the aligned indicator sum.

The source theorem is stated for increasing convex functions. Apply it to \((t-u)_+\). The original and aligned sums have the same mean, as each term has unchanged expectation. For finite equally weighted tables, these stop-loss inequalities imply all sorted partial sums: for any vector \(v\),
\[
\sum_{j=1}^L v_j^\downarrow
=\min_{u\in\mathbb R}\left(Lu+\sum_j(v_j-u)_+\right).
\tag{A.1}
\]
For a vector of length \(N>0\) and \(1\le L\lt N\), take \(u\) between the \(L\)-th and \((L+1)\)-st largest entries. For \(L=0\), take \(u\ge\max_j v_j\); for \(L=N\), take \(u\le\min_j v_j\). In each case this gives the displayed prefix sum, and every other \(u\) gives at least that sum. For the empty vector, \(N=L=0\), both sides are zero. Thus the prior comparison fully covers the generic noiseless order mechanism. Our proof supplies an explicit doubly stochastic certificate and the posterior-specific equality and noise analysis. No priority claim for the generic rearrangement is made.

## References

[1] A. Atashpendar, M. Beunardeau, A. Connolly, R. Géraud, D. Mestel, A. W. Roscoe, and P. Y. A. Ryan. *From Clustering Supersequences to Entropy Minimizing Subsequences for Single and Double Deletions*. arXiv:1802.00703v2, 2019. [source](https://arxiv.org/html/1802.00703v2).

[2] A. Atashpendar, D. Mestel, A. W. Roscoe, and P. Y. A. Ryan. *A Proof of Entropy Minimization for Outputs in Deletion Channels via Hidden Word Statistics*. arXiv:1807.11609v1, 2018. [source](https://arxiv.org/abs/1807.11609).

[3] S. Singhvi, O. Sabary, D. Bar-Lev, and E. Yaakobi. *Conditional Entropies of k-Deletion/Insertion Channels*. IEEE Transactions on Information Theory **71**(9), 6503--6516, 2025. DOI: [10.1109/TIT.2025.3581849](https://doi.org/10.1109/TIT.2025.3581849). Author manuscript: [source](https://arxiv.org/html/2407.10026v2).

[4] H. Ma and W. Zhang. *Maximal input entropy for binary two-deletion and two-insertion channels*. arXiv:2611.01064v1, 2026. [source](https://arxiv.org/abs/2611.01064).

[5] X. Dai, H. Li, J. Li, and S. Yi. *On the moduli of distinct covering systems*. arXiv:2611.15110v1, 2026. [source](https://arxiv.org/html/2611.15110v1). Theorem 2.6 is the method comparison used in Appendix A.

[6] R. Kaas, J. Dhaene, D. Vyncke, M. J. Goovaerts, and M. Denuit. *A simple geometric proof that comonotonic risks have the convex-largest sum*. ASTIN Bulletin **32**(1), 71--80, 2002. DOI: [10.2143/AST.32.1.1015](https://doi.org/10.2143/AST.32.1.1015).

[7] G. Puccetti and R. Wang. *Extremal dependence concepts*. Statistical Science **30**(4), 485--517, 2015. DOI: [10.1214/15-STS525](https://doi.org/10.1214/15-STS525). Author PDF with later corrections: [source](https://sas.uwaterloo.ca/~wang/papers/2015Puccetti-Wang-STS.pdf).

[8] K. Khare and H. Zhou. *Rates of convergence of some multivariate Markov chains with polynomial eigenfunctions*. Annals of Applied Probability **19**(2), 737--777, 2009. DOI: [10.1214/08-AAP562](https://doi.org/10.1214/08-AAP562). [source](https://arxiv.org/pdf/0906.4242).

[9] J. Fulman. *Commutation relations and Markov chains*. arXiv:0712.1375, revised author manuscript, 2008. [source](https://dornsife.usc.edu/jason-fulman/wp-content/uploads/sites/224/2023/06/commutationrevised.pdf).

[10] J. E. Ducey, L. Engelthaler, J. Gathje, B. Jones, I. Pfaff, and J. Plute. *Integer diagonal forms for subset intersection relations*. Algebraic Combinatorics **8**(1), 29--57, 2025. DOI: [10.5802/alco.406](https://doi.org/10.5802/alco.406). [source](https://arxiv.org/html/2310.09227v2).

[11] A. Gorle and T. Weissman. *Information, Estimation, and Prediction for Discrete Memoryless Channels via Poissonization*. arXiv:2610.27737v2, 21 October 2026. [source](https://arxiv.org/html/2610.27737v2).


[12] Rami Cohen and Yuval Cassuto. “Iterative Decoding of LDPC Codes over the q-ary Partial Erasure Channel.” *IEEE Transactions on Information Theory* **62**(5), 2658–2672, 2016. DOI: [10.1109/TIT.2016.2545679](https://doi.org/10.1109/TIT.2016.2545679). [Author manuscript](https://ycassuto.net.technion.ac.il/files/2018/05/1-3.pdf).

[13] Michael Dikshtein and Shlomo Shamai (Shitz). “A Class of Nonbinary Symmetric Information Bottleneck Problems.” arXiv:2110.00985v1, 2021. [Preprint](https://arxiv.org/abs/2110.00985v1).

[14] Flavio P. Calmon, Ali Makhdoumi, Muriel Médard, Mayank Varia, Mark Christiansen, and Ken R. Duffy. “Principal Inertia Components and Applications.” *IEEE Transactions on Information Theory* **63**(8), 5011–5038, 2017. DOI: [10.1109/TIT.2017.2700857](https://doi.org/10.1109/TIT.2017.2700857). [Author manuscript](https://arxiv.org/pdf/1704.00820v1).

[15] Yuzhou Gu and Yury Polyanskiy. “Non-linear Log-Sobolev Inequalities for the Potts Semigroup and Applications to Reconstruction Problems.” *Communications in Mathematical Physics* **404**, 769–831, 2023. DOI: [10.1007/s00220-023-04851-1](https://doi.org/10.1007/s00220-023-04851-1).

[16] Frank Lad, Giuseppe Sanfilippo, and Gianna Agrò. “Extropy: Complementary Dual of Entropy.” *Statistical Science* **30**(1), 40–58, 2015. DOI: [10.1214/14-STS430](https://doi.org/10.1214/14-STS430).

[17] Pengcheng Su, Haibo Cheng, and Ping Wang. “Mutual Information Bounds in the Shuffle Model.” arXiv:2511.15051v1, 2025. [Preprint](https://arxiv.org/abs/2511.15051v1).

[18] Michael Dikshtein, Nir Weinberger, and Shlomo Shamai (Shitz). “The Compound Information Bottleneck Outlook.” arXiv:2205.04567v1, 2022. [Preprint](https://arxiv.org/abs/2205.04567v1).

[19] Shahab Asoodeh and Flavio P. Calmon. “Bottleneck Problems: An Information and Estimation-Theoretic View.” *Entropy* **22**(11), article 1325, 2020. DOI: [10.3390/e22111325](https://doi.org/10.3390/e22111325).

[20] Yuzhou Gu and Yury Polyanskiy. “Uniqueness of BP fixed point for the Potts model and applications to community detection.” *Proceedings of Thirty Sixth Conference on Learning Theory*, PMLR **195**, 837–884, 2023. [Official proceedings](https://proceedings.mlr.press/v195/gu23a.html).

[21] Shahab Asoodeh, Mario Diaz, Fady Alajaji, and Tamás Linder. “Information Extraction Under Privacy Constraints.” *Information* **7**(1), article 15, 2016. DOI: [10.3390/info7010015](https://doi.org/10.3390/info7010015).

[22] Yuzhou Gu. *Channel Comparison Methods and Statistical Problems on Graphs*. PhD thesis, Massachusetts Institute of Technology, 2023. [Institutional record](https://dspace.mit.edu/entities/publication/bd699f26-6de2-4e25-9b60-7050fba3c337). [Thesis](https://people.lids.mit.edu/yp/homepage/data/theses/2023_PHD_Gu.pdf).

[23] Seung-Hyun Nam, Hyun-Young Park, and Si-Hyeon Lee. “Optimal Privacy-Utility Trade-Offs in LDP: Functional and Geometric Perspectives.” arXiv:2605.02319v2, 2026. [Preprint](https://arxiv.org/abs/2605.02319v2).

[24] Ingmar Land, Simon Huettinger, Peter A. Hoeher, and Johannes B. Huber. “Bounds on Information Combining.” *IEEE Transactions on Information Theory* **51**(2), 612–619, 2005. DOI: [10.1109/TIT.2004.840883](https://doi.org/10.1109/TIT.2004.840883). [Published article](https://vbn.aau.dk/ws/files/36461/2005-transit_land_huettinger_hoeher_huber.pdf).

[25] Sourav Chatterjee and Persi Diaconis. “The sample size required in importance sampling.” *The Annals of Applied Probability* **28**(2), 1099–1135, 2018. DOI: [10.1214/17-AAP1326](https://doi.org/10.1214/17-AAP1326).

[26] Yury Polyanskiy, H. Vincent Poor, and Sergio Verdú. “Minimum Energy to Send k Bits Through the Gaussian Channel With and Without Feedback.” *IEEE Transactions on Information Theory* **57**(8), 4880–4902, August 2011. DOI: [10.1109/TIT.2011.2159041](https://doi.org/10.1109/TIT.2011.2159041).

[27] Hao-Chung Cheng and Li Gao. “Tight One-Shot Analysis for Convex Splitting With Applications in Quantum Information Theory.” *IEEE Transactions on Information Theory* **71**(11), 8573–8594, November 2025. DOI: [10.1109/TIT.2025.3612051](https://doi.org/10.1109/TIT.2025.3612051).

[28] Hao-Chung Cheng, Li Gao, Christoph Hirche, Hao-Wei Huang, and Po-Chieh Liu. “Sharp estimates of quantum covering problems via a novel trace inequality.” arXiv:2507.07961v1, 10 July 2025. [Preprint](https://arxiv.org/abs/2507.07961v1).

[29] Jonathan Niles-Weed and Ilias Zadik. “The All-or-Nothing Phenomenon in Sparse Tensor PCA.” *Advances in Neural Information Processing Systems* **33**, 2020. [Official proceedings record](https://papers.neurips.cc/paper_files/paper/2020/hash/cd0b43eac0392accf3624b7372dec36e-Abstract.html).

[30] Ishaque Ashar Kadampot, Mehrdad Tahmasbi, and Matthieu R. Bloch. “Multilevel-Coded Pulse-Position Modulation for Covert Communications over Binary-Input Discrete Memoryless Channels.” *IEEE Transactions on Information Theory* **66**(10), 6001–6023, October 2020. DOI: [10.1109/TIT.2020.3019996](https://doi.org/10.1109/TIT.2020.3019996).

[31] Jie Hou and Gerhard Kramer. “Informational Divergence Approximations to Product Distributions.” In *2013 13th Canadian Workshop on Information Theory (CWIT)*, 76–81, 2013. DOI: [10.1109/CWIT.2013.6621596](https://doi.org/10.1109/CWIT.2013.6621596).

[32] Mark M. Wilde. “Convex splitting by binary quantum hypothesis testing.” arXiv:2611.25496v1, 19 November 2026. [Preprint](https://arxiv.org/abs/2611.25496v1).
