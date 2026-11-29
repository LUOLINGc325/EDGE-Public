# Sharp graph guarantees and actual-risk failures of covariance intersection

## Abstract

Covariance intersection (CI) optimizes scalar-weight conservative covariance bounds under unknown cross-correlations. Its reported uncertainty and the actual worst-case error of its chosen gains are different optimization objectives. We establish two quantitative limits for actual mean-square risk. In state dimension \(n\), the actual-risk ratio of trace-optimal CI has sharp supremum \(n\), already with \(n+1\) strictly positive-definite full-state sources and a unique optimal weight. Moreover, even optimizing actual risk over the entire ordinary CI gain family does not give a dimension-independent approximation: an explicit \(n=m=d\) source family has exact best-CI-to-minimax ratio \((1+\sqrt d)^2/4\). Both failures persist on open sets containing only noncommuting covariance tuples. We also prove a positive structural result for partially known correlations. If exact zero cross-covariances form the nonedges of a perfect graph with largest clique of size \(k\), safe scalar inflation achieves a conservative covariance within the class-wide sharp factor \(\kappa_k=k/[1+(k-1)2/\pi]\) of every conservative unbiased linear rule. Sharpness persists over connected chordal graphs with informative, invertible full-state observations. The proof identifies least-favorable directional covariances with nonnegative clique factors, using classical theta-body exactness without asserting a decomposition of every sparse positive-semidefinite covariance. A strictly positive-definite five-cycle example shows that clique-only safety tests fail outside this graph class. Complete supporting results cover the finite planar CI constant, its equality designs, arbitrary-dimensional conservative comparisons, exact graph relaxation, and the classification of universally lossless correlation graphs. All limiting statements use finite positive-definite models before taking limits, and all comparisons distinguish existing methods from the additional conclusions.

## Problem, interpretation, and reading guide

An estimator can report a valid covariance upper bound and still be far from the best estimator for actual mean-square error. A conservative matrix must dominate the error in every direction for every admissible joint covariance. Actual worst-case trace instead maximizes one scalar loss. These requirements need not select the same gains. The question here is quantitative: how large can the difference become, and what additional correlation structure provides a controlled conservative comparison?

All observations and gains are finite-dimensional and real. Source \(i\) observes \(y_i=H_i x+e_i\), has zero-mean error with known \(P_i\succ0\), and participates in an unbiased linear rule \(\sum_iK_iH_i=I_n\). The stacked \(H_i\) has full column rank. No distributional assumption is imposed beyond these moments. Gaussian vectors are used in proofs to realize admissible covariance couplings.

| Quantity | Optimization and meaning |
| --- | --- |
| \(R(K)\) | Largest actual trace error over all admissible cross-covariances for fixed gains \(K\). |
| \(R_*\) | Minimum of \(R(K)\) over all unbiased linear gains. |
| \(V_{\rm tr}\) | Smallest trace of a matrix conservative for every admissible covariance, optimizing both gains and bound. |
| \(T_{\rm CI}\) | Smallest trace of the reported matrix in the ordinary scalar-weight CI family. |
| \(\min_wR(K^{\rm CI}(w))\) | Best actual risk available within that whole gain family; its weights need not minimize the reported trace. |
| \(B_G(w)\) | Graph-aware scalar-inflation report; nonedges prescribe zero cross-covariance blocks. |

Part I proves the actual-risk results in the fully unknown correlation model. Part II proves the perfect-graph extension in the exact-zero model. Appendix A supplies complete finite-source, dimension-dependent, and equality-design proofs for the unrestricted-correlation conservative comparison, including the upper estimate needed in Part I. Appendix B supplies the complete graph relaxation and lossless-graph classification needed in Part II. Section, theorem, and equation numbers are local to their named part or appendix; cross-part references explicitly name the part or appendix. In particular, the symbol \(\kappa_n\) for a spherical mean in Appendix A is local to that appendix and is distinct from the graph factor \(\kappa_k\) in Part II.

For a concrete actual-risk instance, take \(n=10\), eleven sources, \(\varepsilon=1/100\), and \(c=9\) in Part I, Theorem 3.1. The unique reported-trace-optimal CI rule uses the isotropic source alone, has actual risk \(90\), and the unrestricted optimum is \(10\). In a different family with \(n=m=9\), Part I, Theorem 4.1 gives best-CI-family risk ratio exactly \(4\), even when its weights are chosen using the actual-risk objective itself. For a graph example, every bipartite correlation graph has a conservative comparison factor at most \(2\pi/(\pi+2)\), while some complete bipartite graphs are exactly lossless. A class-wide sharp bound is not a fixed-graph equality claim.

### Position relative to the closest literature

The distinction between a reported covariance and actual risk, and strict CI gain suboptimality, are established in Wu, Cai, and Fu [Wu2018, Appendix A references]. Their two-source complementary-variance example already has reported trace \(3.2\), actual CI risk \(2.88\), and selector risk \(2\). Part I does not claim the first such counterexample. It establishes a sharp dimension-dependent risk limit with a unique selected weight, and a diverging lower bound for the entire CI gain family after direct risk optimization. The latter cannot be removed by changing only the scalar-weight optimization criterion. The two-dimensional improvement of that known example is included only as an illustration.

Exact minimax fusion and semidefinite methods also predate this work. Gao, Li, and Song [Gao2014] give a two-source robust linear fusion formulation with allowable unknown cross-covariance; Leonardos and Daniilidis [Leonardos2017, Appendix A references] study a minimax and game-theoretic approach. The common-state covariance duality proved in Part I is used as a self-contained tool without a priority claim for minimax fusion or exact semidefinite optimization.

Cros and coauthors [Cros2025] prove two-source optimality for extended split covariance intersection with known and unknown covariance components. Pedroso, Batista, and Heemels [OCI2026] address overlapping projected covariance bounds and optimize a Kahan-type family. Their information model is broader and different from the exact graph zeros treated here; Part II does not solve general overlapping covariance intersection. Its scope is the exact graph-zero model and the full safe scalar-inflation family in that model.

Ajgl and Straka [AjglStraka2022] study element-wise partial knowledge and explicitly consider configurations with up to four estimates. Their accessible abstract and section excerpts overlap with the small graph configurations in Appendix B; their full text was not available for theorem-by-theorem exclusion. No global priority claim is made for those small obstructions. The original scalar planar constants, classical Gaussian factorization, theta bodies, perfect-graph equivalences, and prior fusion examples are separately attributed in the relevant parts. The result for independent cliques in Appendix B is the starting comparison for Part II; the additional result covers all perfect graphs, including overlapping and nonchordal cases, and does not introduce a new numerical constant.

### Additional primary references

**[Gao2014]** Y. Gao, X. R. Li, and E. Song. *Robust Linear Estimation Fusion with Allowable Unknown Cross-Covariance*. Proceedings of FUSION 2014. [Original conference full text](https://confcats_isif.s3.amazonaws.com/web-files/event/proceedings/html/2014Proceedings/papers/fusion2014_submission_385/paper385.pdf). The comparison uses the conference theorem and does not infer all claims of its later journal extension.

**[Cros2025]** C. Cros, P.-O. Amblard, C. Prieur, and J.-F. Da Rocha. *Revisiting Split Covariance Intersection: Correlated Components and Optimality*. IEEE Transactions on Automatic Control **70**(7), 4593–4607 (2025). DOI: [10.1109/TAC.2025.3530854](https://doi.org/10.1109/TAC.2025.3530854). [Author version](https://arxiv.org/html/2501.07915v1).

**[OCI2026]** L. Pedroso, P. Batista, and W. P. M. H. Heemels. *Overlapping Covariance Intersection: Fusion with Partial Structural Knowledge of Correlation from Multiple Sources*. IEEE Transactions on Automatic Control, Early Access (2026). DOI: [10.1109/TAC.2026.3728727](https://doi.org/10.1109/TAC.2026.3728727). [Version 2, 1 October 2026](https://arxiv.org/html/2603.16768v2).

**[AjglStraka2022]** J. Ajgl and O. Straka. *Covariance Intersection fusion with element-wise partial knowledge of correlation*. Automatica **139**, 110168 (2022). DOI: [10.1016/j.automatica.2022.110168](https://doi.org/10.1016/j.automatica.2022.110168). [Institutional metadata and availability](https://dspace.zcu.cz/items/6e4e81e9-0161-41f3-95c9-dbfc6c55b0b6/full). Only abstract and section excerpts were available in the present comparison.

## Part I. Actual mean-square risk

### 1. Definitions and the conservative-comparison upper bound

Source \(i\) observes \(y_i=H_i x+e_i\), with \(P_i=\operatorname{Cov}(e_i)\succ0\). Cross-covariances are completely unknown subject to positive semidefiniteness and the prescribed diagonal blocks. The stacked \(H\) has full column rank \(n\). For gains satisfying \(\sum_iK_iH_i=I_n\), define

\[
R(K)=\max_{\Sigma\succeq0,\,\Sigma_{ii}=P_i}
        \operatorname{tr}(K\Sigma K^\top),\qquad
R_* = \min_{KH=I_n}R(K).
\]

The covariance-intersection gains and reported matrix are

\[
S(w)=\sum_iw_iH_i^\top P_i^{-1}H_i,\qquad
B(w)=S(w)^{-1},\qquad
K_i(w)=B(w)w_iH_i^\top P_i^{-1},
\]

where \(w_i\ge0\), \(\sum_iw_i=1\), and \(S(w)\succ0\). A trace-optimal CI weight minimizes \(\operatorname{tr}B(w)\). Appendix A, Theorem 2.4 and its proof establish

\[
R(K(w_*))\le \operatorname{tr}B(w_*)
\le \min(n,m)R_* . \tag{1.1}
\]

This upper bound follows from the reported-trace comparison. Its sharpness for actual gain risk is a separate question: a sharp reported bound alone does not establish sharp actual error. Section 3 closes that issue when the number of sources is allowed to be at least \(n+1\). Section 4 proves a separate failure for the entire CI gain family, even after its weights are optimized for actual risk.

For completeness, the upper estimate follows by setting \(L_i=K_iP_i^{1/2}\), \(a_i=\|L_i\|_F\), and choosing \(w_i=a_i/\sum_j a_j\). Weighted least squares gives a reported trace at most \((\sum_i a_i)^2\). An independent admissible coupling gives \(R(K)\ge\sum_i a_i^2\), while a common Gaussian coupling through the left polar decompositions of the \(L_i\) gives \(R(K)\ge n^{-1}(\sum_i a_i)^2\). Thus \((\sum_i a_i)^2\le\min(n,m)R(K)\), after which one minimizes over \(K\). The full argument appears in Appendix A, Section 6.1.

### 2. Exact actual-risk formulas for commuting full-state sources

Assume \(H_i=I_n\) and, in a common orthonormal coordinate system,

\[
P_i=\operatorname{diag}(p_{i1},\ldots,p_{in}),\qquad p_{ij}>0.
\]

Put \(q_j=\min_i p_{ij}\) and \(Q=\operatorname{diag}(q_1,\ldots,q_n)\).

#### Proposition 2.1. Exact unrestricted minimax risk

\[
R_*=\sum_{j=1}^n q_j. \tag{2.1}
\]

**Proof.** Choose one minimizing source \(i(j)\) for each coordinate. Define \(K_i\) to be the diagonal coordinate projector onto the coordinates assigned to \(i\). Then \(\sum_iK_i=I_n\). For any admissible cross-covariances, the trace of the fused covariance is exactly \(\sum_jq_j\): each output coordinate uses just one source, and cross-coordinate covariances do not contribute to a trace.

Conversely, \(P_i-Q\succeq0\). Let \(z\sim N(0,Q)\), and let independent \(\eta_i\sim N(0,P_i-Q)\), also independent of \(z\). The coupling \(e_i=z+\eta_i\) has the required marginals. Every unbiased estimator has error

\[
\sum_iK_ie_i=z+\sum_iK_i\eta_i,
\]

and hence its risk is at least \(\operatorname{tr}Q=\sum_jq_j\). This proves (2.1). Gaussianity is used only to realize one admissible coupling; the conclusion applies to the covariance uncertainty model without a Gaussian observation assumption. \(\square\)

If each coordinate has a unique minimizing source, this minimax estimator is unique. Indeed, the displayed coupling gives

\[
\operatorname{tr}\operatorname{Cov}\Bigl(\sum_iK_ie_i\Bigr)
=\operatorname{tr}Q+\sum_i\|K_i(P_i-Q)^{1/2}\|_F^2.
\]

An estimator of risk \(\operatorname{tr}Q\) must have every summand zero. Thus column \(j\) of \(K_i\) is zero unless \(i=i(j)\); unbiasedness then forces the surviving column to equal the \(j\)-th standard basis vector.

#### Proposition 2.2. Exact CI actual risk and equality criterion

For every simplex weight \(w\), all CI information matrices are positive definite and

\[
R(K(w))=
\sum_{j=1}^n
\left(
\frac{\sum_i w_i/\sqrt{p_{ij}}}{\sum_i w_i/p_{ij}}
\right)^2. \tag{2.2}
\]

Moreover,

\[
R(K(w))=R_*
\quad\Longleftrightarrow\quad
p_{ij}=q_j\ \text{for every }j\text{ and every }i\text{ with }w_i>0.
\tag{2.3}
\]

**Proof.** The \(j\)-th diagonal entry of \(K_i(w)\) is

\[
k_{ij}=\frac{w_i/p_{ij}}{\sum_\ell w_\ell/p_{\ell j}}\ge0,
\qquad \sum_i k_{ij}=1.
\]

For any admissible coupling, Cauchy–Schwarz for covariance bounds the \(j\)-th output variance by \((\sum_i k_{ij}\sqrt{p_{ij}})^2\). All coordinate bounds are attained simultaneously: take independent standard normal \(Z_j\) and set \(e_{ij}=\sqrt{p_{ij}}Z_j\). Each source has exactly its prescribed diagonal covariance. This proves (2.2).

The expression \(\sum_i k_{ij}\sqrt{p_{ij}}\) is a convex average of numbers at least \(\sqrt{q_j}\). It equals \(\sqrt{q_j}\) precisely when each term with \(k_{ij}>0\) equals \(\sqrt{q_j}\). Strict positivity of the marginal variances implies \(k_{ij}>0\iff w_i>0\). Summing the nonnegative coordinate gaps proves (2.3). \(\square\)

In particular, if no single source attains the minimum marginal variance in every coordinate, *no member of the ordinary scalar-weight CI gain family is exactly minimax*. This statement is about exact equality at a finite positive-definite instance, not a uniform lower bound away from one. It does not exclude arbitrarily accurate approximations in suitable limiting families.

### 3. A unique CI optimum with dimension-sharp actual-risk loss

#### Theorem 3.1. Unique trace-optimal CI can have actual-risk ratio arbitrarily close to \(n\)

For each integer \(n\ge2\), each \(0\lt \varepsilon\lt 1\), and each

\[
1\lt c\lt \frac{n}{1+(n-1)\varepsilon}, \tag{3.1}
\]

consider \(n+1\) full-state sources labelled \(0,1,\ldots,n\), with

\[
P_0=cI_n,\qquad
P_j=E_j+\varepsilon^{-1}(I_n-E_j),\quad 1\le j\le n,
\tag{3.2}
\]

where \(E_j=e_je_j^\top\). Then:

1. \(R_*=n\), and the unique unrestricted minimax estimator is \(K_0=0\), \(K_j=E_j\).
2. The unique CI minimizer of each of \(\operatorname{tr}B(w)\), \(\det(B(w))^{1/n}\), and \(\lambda_{\max}(B(w))\) is \(w_0=1\), \(w_j=0\) for \(j\ge1\).
3. This CI estimator has actual risk \(R(K(w_*))=nc\), so its actual-risk ratio is exactly \(c\).

Consequently, over all finite observation models in fixed state dimension \(n\), the sharp supremum of the actual-risk ratio of trace-optimal CI is \(n\). This remains true when the number of sources is fixed at any \(m\ge n+1\), with strictly positive-definite full-state marginals.

**Proof.** All matrices in (3.2) are strictly positive definite. Their coordinatewise minima are one. Proposition 2.1 gives \(R_*=n\). The common-covariance coupling with \(Q=I_n\) forces \(K_0=0\), because \(P_0-I_n=(c-1)I_n\succ0\). It also forces \(K_j(I_n-E_j)=0\). Unbiasedness then gives \(K_j=E_j\), proving uniqueness.

Put \(a=1+(n-1)\varepsilon\). The information trace of every source \(j\ge1\) is \(a\), whereas that of source zero is \(n/c>a\). Thus for every \(w\ne e_0\),

\[
\operatorname{tr}S(w)\lt n/c. \tag{3.3}
\]

If the eigenvalues of \(S(w)\) are \(\lambda_1,\ldots,\lambda_n>0\), the elementary eigenvalue inequalities give

\[
\operatorname{tr}B(w)\ge\frac{n^2}{\operatorname{tr}S(w)}>nc,
\]

\[
\det(B(w))^{1/n}\ge\frac{n}{\operatorname{tr}S(w)}>c,
\qquad
\lambda_{\max}(B(w))\ge\frac{n}{\operatorname{tr}S(w)}>c.
\]

At \(w=e_0\), \(B(w)=cI_n\) and all three lower bounds are attained at their smaller displayed values. This proves uniqueness of the weight vector for all three objectives. The resulting estimator uses source zero alone, so its actual risk is exactly \(\operatorname{tr}P_0=nc\).

Let \(\varepsilon\downarrow0\) and choose \(c\uparrow n\) while maintaining (3.1). Every member of the sequence is a finite strictly positive-definite instance, and the actual ratio tends to \(n\). Estimate (1.1) proves that \(n\) is the sharp supremum for trace-optimal CI. If \(m>n+1\), add \(m-n-1\) full-state sources with covariance \(\varepsilon^{-1}I_n\). Their information traces \(n\varepsilon\lt a\) preserve the strict argument; the exact minimax value remains \(n\). The case \(n=1\) has ratio one by (1.1). \(\square\)

**Scope warning.** Only the sharp *dimension-dependent* constant for trace-optimal CI has been proved. The same examples show the stated lower bounds for determinant- and maximum-eigenvalue-optimal CI, but (1.1) is specifically a trace-optimal upper bound and is not a proof of a matching universal upper bound for those other selection criteria. The theorem does not prove the optimal fixed-\((n,m)\) constant when \(2\le m\le n\).

#### Corollary 3.2. A fixed-source lower bound without a dimensional equality claim

For \(n\ge2\) and \(m\ge3\), write \(r=\min(n,m-1)\ge2\). Then the supremum of the actual-risk ratio of trace-optimal CI over \(m\)-source, \(n\)-state full-rank models is at least \(r\).

When \(n\le m-1\), this follows from Theorem 3.1. Otherwise set \(r=m-1\le n\), append an \((n-r)\)-dimensional orthogonal subspace, and use

\[
P_0=\operatorname{diag}(cI_r,\delta I_{n-r}),
\]

\[
P_j=\operatorname{diag}\bigl(E_j+\varepsilon^{-1}(I_r-E_j),\delta I_{n-r}\bigr),
\quad1\le j\le r,
\]

where \(\delta>0\) and \(1\lt c\lt r/[1+(r-1)\varepsilon]\). Proposition 2.1 gives \(R_*=r+(n-r)\delta\). The derivative of the convex trace objective at \(e_0\), in every direction \(e_j-e_0\), is

\[
\operatorname{tr}P_0-\operatorname{tr}(P_0^2P_j^{-1})
=rc-c^2[1+(r-1)\varepsilon]>0. \tag{3.4}
\]

The supporting-hyperplane inequality for the differentiable convex objective proves that \(e_0\) is its unique minimizer. Its actual risk is \(rc+(n-r)\delta\). Let \(\varepsilon\downarrow0\), \(c\uparrow r\), and \(\delta\downarrow0\). The ratio tends to \(r\), with every covariance strictly positive definite before the limit. No sharpness claim is made for this lower bound when \(m\le n\).

#### Corollary 3.3. The dimension-sharp loss persists on open sets with noncommuting covariances

For each \(n\ge2\) and each \(1\lt \rho\lt n\), there is a nonempty open set of strictly positive-definite \(n+1\)-source full-state covariance tuples on which trace-optimal CI has a unique weight vector and an actual-risk ratio exceeding \(\rho\). Such an open set can be chosen to consist of noncommuting covariance tuples.

**Proof.** Choose a base example (3.2) with \(\rho\lt c\lt n\) and (3.1). At the vertex \(e_0\), every trace-objective directional derivative is the strictly positive value

\[
nc-c^2[1+(n-1)\varepsilon].
\]

The derivatives are continuous in the positive-definite marginal matrices. Hence for sufficiently small perturbations they remain positive, and the convex supporting-hyperplane argument still makes \(e_0\) the unique trace-optimal weight.

Suppose \(\|\widetilde P_i-P_i\|_{\mathrm{op}}\lt \eta\lt 1\) for all \(i\). Then every \(\widetilde P_i\succeq(1-\eta)I_n\). The common-state coupling gives \(\widetilde R_*\ge n(1-\eta)\). The fixed selector gains \(K_j=E_j\), \(K_0=0\) have risk

\[
\sum_{j=1}^n(\widetilde P_j)_{jj}\le n(1+\eta),
\]

because all cross-source trace terms remain zero: \(\operatorname{tr}(E_i\Sigma_{ij}E_j)=0\) for \(i\ne j\), irrespective of whether the perturbed marginals commute. Thus \(\widetilde R_*\le n(1+\eta)\). The uniquely selected source zero has risk at least \(n(c-\eta)\), so

\[
\frac{R(\widetilde K^{\mathrm{CI}})}{\widetilde R_*}
\ge\frac{c-\eta}{1+\eta}>\rho
\]

if \(\eta\lt (c-\rho)/(1+\rho)\), in addition to the derivative-preservation restriction. Arbitrarily small symmetric off-diagonal perturbations make a pair of base marginals noncommuting. Noncommutation is an open condition once the commutator is nonzero. Intersect a sufficiently small neighborhood of such a perturbed tuple with the preceding open neighborhood to obtain the claimed nonempty open set. \(\square\)

The construction therefore survives strict perturbations, including perturbations that destroy simultaneous diagonalization.

### 4. Direct actual-risk optimization of the whole CI family still has unbounded loss

#### Theorem 4.1. An exact finite family separating all CI weights from minimax

Let \(d\ge2\), \(n=m=d\), \(t>1\), and

\[
P_i=E_i+t^2(I_d-E_i),\qquad 1\le i\le d.
\tag{4.1}
\]

Then \(R_*=d\), uniquely attained by \(K_i=E_i\). Both the reported-trace objective and the actual-risk objective *over the entire CI gain family* have the unique minimizing weight \(w_i=1/d\). Their optimized actual-risk ratio is

\[
\frac{\min_{w\in\Delta_d}R(K(w))}{R_*}
=\left(\frac{t(t+d-1)}{t^2+d-1}\right)^2. \tag{4.2}
\]

As a function of \(t>1\), this ratio has its unique maximum at \(t=1+\sqrt d\), with value

\[
\frac{(1+\sqrt d)^2}{4}. \tag{4.3}
\]

Consequently, there is no constant independent of state dimension and source count that bounds the actual-risk ratio of even the *best actual-risk-optimized estimator in the ordinary scalar-weight CI family*. Every matrix in (4.1) is strictly positive definite at the exact maximizing parameter.

**Proof.** Proposition 2.1 and its uniqueness statement give \(R_*=d\), \(K_i=E_i\). Set \(q=t^{-1}\in(0,1)\). The \(j\)-th CI information entry is

\[
G_j(w)=q^2+(1-q^2)w_j.
\]

Thus

\[
\operatorname{tr}B(w)=\sum_{j=1}^d
\frac1{q^2+(1-q^2)w_j}.
\]

The scalar summand is strictly convex. Jensen's inequality on the simplex proves the unique reported-trace optimum \(w_j=1/d\).

By the exact risk formula (2.2),

\[
R(K(w))=\sum_{j=1}^d F(w_j)^2,
\qquad F(x)=\frac{q+(1-q)x}{q^2+(1-q^2)x}.
\tag{4.4}
\]

For \(0\le x\le1\), write \(D(x)=q^2+(1-q^2)x>0\). Direct differentiation gives

\[
F'(x)=-\frac{q(1-q)}{D(x)^2},\qquad
F''(x)=\frac{2q(1-q)(1-q^2)}{D(x)^3}>0.
\tag{4.5}
\]

Since \(F(x)>0\),

\[
\bigl(F(x)^2\bigr)''=2F'(x)^2+2F(x)F''(x)>0. \tag{4.6}
\]

The actual-risk objective is therefore strictly convex and symmetric in the weights. Jensen's inequality again gives its unique minimum at \(w_j=1/d\). Substitution yields

\[
F(1/d)=\frac{1+(d-1)q}{1+(d-1)q^2}
=\frac{t(t+d-1)}{t^2+d-1},
\]

proving (4.2). Finally, if \(h(t)=t(t+d-1)/(t^2+d-1)\), then

\[
h'(t)=\frac{(d-1)\{d-(t-1)^2\}}{(t^2+d-1)^2}. \tag{4.7}
\]

It is positive for \(1\lt t\lt 1+\sqrt d\), zero at \(1+\sqrt d\), and negative thereafter. At that parameter \(h(t)=(1+\sqrt d)/2\), proving (4.3). \(\square\)

For \(d=2\), (4.3) is \((3+2\sqrt2)/4\simeq1.45710678\). The two-source family extends the known complementary-variance example of Wu–Cai–Fu (2018), whose displayed parameter \(t=2\) gives ratio \(1.44\). Optimizing that two-source example alone should be treated as an illustrative calculation, not as the main novelty. The all-\(d\), *all-CI-weights* statement and its diverging ratio are the substantive assertion to compare against the literature.

**Scope warning.** Equation (4.3) is sharp in the explicit one-parameter family (4.1). It has not been proved to be the sharp all-model approximation factor for the best CI gains at fixed \(n,m\). In particular, no universal upper bound \((1+\sqrt n)^2/4\) is claimed here.

#### Corollary 4.2. Robustness of the entire-family lower bound

Fix \(d\ge2\) and any \(\rho\lt (1+\sqrt d)^2/4\). There is a nonempty open set of positive-definite \(d\)-source full-state covariance tuples for which

\[
\frac{\min_w R(K(w))}{R_*}>\rho.
\]

It can be chosen to contain only noncommuting tuples. This is a continuity consequence of Theorem 4.1, not an additional sharp universal approximation theorem.

**Proof.** First, for fixed gains, the risk is monotone in each marginal in positive-semidefinite order. If \(P_i'\succeq P_i\), add the block-diagonal residual covariance \(\operatorname{diag}(P_i'-P_i)\) to any admissible covariance for \(P\). This is admissible for \(P'\), and its fused trace is no smaller. Thus \(R_{P'}(K)\ge R_P(K)\), and taking the infimum over the same unbiased gains gives \(R_*^{P'}\ge R_*^P\). Risk also scales linearly when every marginal is multiplied by a common positive scalar.

Around a fixed positive-definite tuple \(P^0\), arbitrarily small perturbations satisfy
\[
(1-\delta)P_i^0\preceq P_i\preceq(1+\delta)P_i^0
\]
with \(\delta\downarrow0\). Monotonicity and scaling imply
\[
(1-\delta)R_*^{P^0}\le R_*^P\le(1+\delta)R_*^{P^0}.
\]
This proves continuity of the positive minimax value without needing to select an optimal gain continuously.

For the numerator, whiten each source covariance. The uncertain normalized joint covariance then ranges over the same compact set of positive-semidefinite block correlation matrices with identity diagonal blocks. The objective is jointly continuous in the gains and the positive-definite marginals, so its maximum over this fixed compact set is jointly continuous. In a sufficiently small compact positive-definite neighborhood of a full-state model, every \(S_P(w)=\sum_iw_iP_i^{-1}\) is uniformly positive definite for all simplex weights. Therefore \(K_P(w)\) and \(R_P(K_P(w))\) are jointly continuous in \((P,w)\). Compactness of the weight simplex shows that \(\min_wR_P(K_P(w))\) is continuous in \(P\).

The quotient is consequently continuous. At the tuple (4.1) with \(t=1+\sqrt d\), its value exceeds \(\rho\). The strict inequality persists on an open neighborhood. That neighborhood contains tuples obtained by arbitrarily small off-diagonal perturbations which do not commute; a small open neighborhood of one such tuple preserves both the strict inequality and noncommutation. \(\square\)

### 5. Common-state covariance duality as a supporting tool

The following identity is included as a self-contained tool. Exact minimax-fusion semidefinite precedents include [Gao2014] and [Leonardos2017]. No new-priority claim is attached to the existence of minimax fusion or exact semidefinite optimization.

#### Proposition 5.1. Common-state covariance duality

For the general finite-dimensional linear observation model in Section 1,

\[
R_*=
\min_{\substack{D_i\succeq0\\ \sum_i H_i^\top D_iH_i\succeq I_n}}
\sum_i\operatorname{tr}(P_iD_i)
=
\max_{\substack{C\succeq0\\ H_iCH_i^\top\preceq P_i\ (\forall i)}}
\operatorname{tr}C. \tag{5.1}
\]

Both extrema are attained. An optimal collection \(D_i\) provides an actual minimax gain without assuming any \(D_i\) is invertible:

\[
D=\operatorname{diag}(D_i),\qquad
S=H^\top D H\succeq I_n,\qquad
K=S^{-1}H^\top D. \tag{5.2}
\]

**Proof.** For fixed \(K\), the covariance maximization is an SDP. Its primal feasible set is compact and contains the strictly positive-definite block-diagonal covariance. SDP strong duality and dual attainment give

\[
R(K)=\min_{\operatorname{diag}(D_i)\succeq K^\top K}
\sum_i\operatorname{tr}(P_iD_i). \tag{5.3}
\]

Every \(D_i\) in (5.3) is automatically positive semidefinite, being a principal block of a matrix dominating \(K^\top K\).

We eliminate \(K\) exactly. If \(KH=I_n\) and \(D\succeq K^\top K\), then \(H^\top DH\succeq H^\top K^\top KH=I_n\). Conversely, assume \(D\succeq0\) and \(S=H^\top DH\succeq I_n\), and define \(K\) by (5.2). Clearly \(KH=I_n\). Let \(E=D^{1/2}H\) and \(U=ES^{-1/2}\), so \(U^\top U=I_n\). Then

\[
ES^{-2}E^\top=US^{-1}U^\top\preceq UU^\top\preceq I.
\]

Multiplying on both sides by \(D^{1/2}\) yields

\[
K^\top K
=D^{1/2}ES^{-2}E^\top D^{1/2}
\preceq D.
\]

This argument uses only the positive-semidefinite square root of \(D\), and is valid for singular \(D_i\). Substituting into (5.3) proves the first equality in (5.1).

The dual of this reduced SDP is exactly the last maximization in (5.1): its Lagrangian with \(C\succeq0\) is

\[
\operatorname{tr}C+
\sum_i\operatorname{tr}\bigl((P_i-H_iCH_i^\top)D_i\bigr).
\]

The full-column-rank hypothesis makes a sufficiently large choice \(D_i=aI_{d_i}\) strictly feasible. A sufficiently small \(C=bI_n\succ0\) makes all inequalities \(H_iCH_i^\top\prec P_i\) strict. Thus strong duality applies. Primal objective sublevel sets are bounded because each \(P_i\succ0\); intersecting with the closed feasible set gives attainment. On the dual side,

\[
\operatorname{tr}(C H^\top H)
=\sum_i\operatorname{tr}(H_iCH_i^\top)
\le\sum_i\operatorname{tr}P_i,
\]

and \(H^\top H\succ0\), so the dual feasible set is bounded and closed. It too is compact, proving attainment. The gain (5.2), constructed from an optimum, has risk at most the common optimum in (5.1); by definition of \(R_*\) it is minimax. \(\square\)

A feasible \(C\) also has a direct interpretation: set \(e_i=H_i z+\eta_i\), with \(\operatorname{Cov}(z)=C\) and independent residual covariance \(P_i-H_iCH_i^\top\succeq0\). Every unbiased estimator contains the common error \(z\), giving the lower bound \(\operatorname{tr}C\). The SDP proof shows that these common-state certificates already achieve the exact minimax value.


### 6. Exact scope of the actual-risk conclusions

The sharp dimension factor \(n\) concerns trace-optimal CI with arbitrary finite source count, and also fixed \(m\ge n+1\). A matching fixed-\((n,m)\) constant for \(2\le m\le n\) is not established. The factor \((1+\sqrt d)^2/4\) is the exact maximum in the explicit family of Theorem 4.1, not a proved all-model upper bound. No universal two-source upper bound \((3+2\sqrt2)/4\) is asserted. The same decoy example supplies lower bounds for determinant- and maximum-eigenvalue-based weight selection, but no corresponding universal trace-risk upper bounds for those selection criteria are inferred. Every admissible source covariance in these constructions is strictly positive definite.

## Part II. Perfect correlation graphs

### 1. Objects and classical graph input

Let G be a finite simple graph on [m]. Its edges indicate pairs whose cross-covariance can be unknown/nonzero; every nonedge has exactly zero cross-covariance. Set

\[
\mathcal R_G=\{R\succeq0:R_{ii}=1,\ R_{ij}=0\text{ for distinct nonadjacent }i,j\},
\qquad f_G(a)^2=\max_{R\in\mathcal R_G}a^\top R a\quad(a\ge0).
\]

The graph's theta body in this convention is

\[
\mathcal T_G=\left\{z:\begin{pmatrix}1&z^\top\\z&Z\end{pmatrix}\succeq0,
\quad Z_{ii}=z_i,\quad Z_{ij}=0\text{ on nonedges}\right\}.
\]

The exact identities proved in Appendix B, Section 2 are

\[
f_G(a)=\max_{z\in\mathcal T_G}\sum_i a_i\sqrt{z_i},\qquad
\mathcal W_G=\{w\ge0:w^\top z\le1\ \forall z\in\mathcal T_G\}.
\tag{1}
\]

Here \(\mathcal W_G\) is precisely the safe scalar-inflation set. Positive coordinates mean \(R\preceq\operatorname{diag}(1/w_i)\) for every compatible correlation R; zero coordinates discard observations and apply the inequality on the active principal subgraph.

Let

\[
\mathcal Q_G=\operatorname{conv}\{\mathbf1_C:C\text{ is a clique of }G\},
\]

including the empty clique. Both \(\mathcal Q_G\) and \(\mathcal T_G\) are compact convex subsets of the nonnegative orthant, contain all coordinate unit vectors, and are coordinatewise downward closed. For \(\mathcal T_G\), downward closure follows from its orthogonal-representation description: replace each unit Gram vector \(u_i\) by \(c_i u_i+\sqrt{1-c_i^2}e_i\), with mutually fresh orthogonal directions \(e_i\), to reduce its squared handle projection independently.

**Classical input, not a new theorem.** With the usual stable-set convention, \(\mathcal T_G=\mathrm{TH}(\overline G)\). The Grötschel–Lovász–Schrijver perfect-graph theorem and the weak perfect-graph theorem give

\[
G\text{ perfect}\quad\Longleftrightarrow\quad\mathcal T_G=\mathcal Q_G.
\tag{2}
\]

One primary-source entry is Grötschel–Lovász–Schrijver, *Polynomial Algorithms for Perfect Graphs*, Annals of Discrete Mathematics 21 (1984), 325–356, institutional full text [Full text](https://ir.cwi.nl/pub/10054/10054D.pdf). The equivalence is also explicitly recorded as Theorem 3.1 in the original Gouveia–Parrilo–Thomas paper, *Theta Bodies for Polynomial Ideals*, author full text [Full text](https://optimization-online.org/wp-content/uploads/2009/01/2196.pdf). These references establish the imported graph result; they are not evidence that the new fusion comparison already appears there.

### 2. Exact clique safety and directional clique factors

#### Proposition 1: safety is given exactly by clique sums on perfect graphs

If G is perfect, then

\[
\mathcal W_G=\{w\ge0:\sum_{i\in C}w_i\le1\text{ for every clique }C\}.
\tag{3}
\]

This is immediate from (1) and (2). It includes singleton constraints \(w_i\le1\). Checking maximal cliques suffices. The zero-weight convention is consistent because induced subgraphs of perfect graphs are perfect and restrictions of the safe set agree with the induced-subgraph safe set.

Conversely, equality (3) for the full set of weights implies \(\mathcal T_G=\mathcal Q_G\), hence G is perfect. Indeed the two convex corners have the same nonnegative polar; a separating functional can be made nonnegative because the corners are downward closed. Equivalently apply the elementary bipolar theorem in the nonnegative orthant.

This is a new covariance-safety interpretation of classical theta-body exactness, not a new perfect-graph characterization claimed independently of (2).

#### Proposition 2: clique-factor directional support

Let \(\mathcal C_G\) consist of matrices

\[
R=\sum_{\ell=1}^N b_\ell b_\ell^\top,
\quad b_\ell\ge0,\quad\operatorname{supp}(b_\ell)\text{ a clique},
\quad R_{ii}=1.
\tag{4}
\]

For every graph G and every \(a\ge0\),

\[
\max_{R\in\mathcal C_G}\sqrt{a^\top Ra}
=\max_{z\in\mathcal Q_G}\sum_i a_i\sqrt{z_i}.
\tag{5}
\]

**Proof of the upper bound.** Write the rows of the nonnegative factor matrix in (4) as unit vectors \(u_i\), with coordinates indexed by \(\ell\). If \(a=0\) there is nothing to show. Otherwise put \(h=\sum_i a_i u_i/\|\sum_i a_i u_i\|\), so h is nonnegative and unit. With \(C_\ell=\operatorname{supp}(b_\ell)\), set \(z_i=\langle h,u_i\rangle^2\). Cauchy–Schwarz gives

\[
z_i\le\sum_{\ell:i\in C_\ell}h_\ell^2.
\]

The vector on the right is a convex combination of clique indicators, since \(\sum_\ell h_\ell^2=1\). Downward closure implies \(z\in\mathcal Q_G\). Nonnegativity gives

\[
\sqrt{a^\top Ra}=\sum_i a_i\langle h,u_i\rangle
=\sum_i a_i\sqrt{z_i},
\]

which proves the bound.

**Proof of attainment and the lower bound.** First assume every \(a_i>0\). A maximizing z in the right side of (5) has \(z_i>0\) for all i: if \(z_i=0\), mix z toward the singleton indicator \(e_i\) with small mass t. The gain in the i-th term is order \(\sqrt t\), while the losses in other terms are at most order t. Write

\[
z=\sum_C\lambda_C\mathbf1_C,\qquad\lambda_C\ge0,\quad\sum_C\lambda_C=1.
\]

The empty clique may be included. Define

\[
u_{i,C}=\frac{\sqrt{\lambda_C}\,\mathbf1_{i\in C}}{\sqrt{z_i}},
\qquad h_C=\sqrt{\lambda_C}.
\tag{6}
\]

Then \(\|u_i\|=1\), \(\|h\|=1\), and \(\langle h,u_i\rangle=\sqrt{z_i}\). The Gram matrix of the u_i belongs to \(\mathcal C_G\). Consequently its objective is at least the square of the right side of (5), and the already-proved upper bound forces equality. If some \(a_i=0\), apply this construction to the induced graph on the positive coordinates and append independent singleton factors for the other indices. Objectives are unchanged. This proves (5), including attainment. \(\square\)

For perfect G, (1), (2), and (5) show that the maximum over all compatible correlations is attained by a clique-factor correlation matrix. The full covariance set need not equal \(\mathcal C_G\); only the nonnegative rank-one support objectives coincide.

For completeness, equality of these supports for every nonnegative a also implies perfection. For a downward-closed compact convex corner K, the coordinatewise square-root set \(\sqrt K=\{x\ge0:(x_i^2)_i\in K\}\) is convex: square the convex combination coordinatewise and use convexity plus downward closure. Equality of all nonnegative support functions of \(\sqrt{\mathcal T_G}\) and \(\sqrt{\mathcal Q_G}\) therefore implies equality of the sets, hence (2). Again the last equivalence is classical graph theory.

#### An equivalent allocation form

Write a clique factor as \(b_{i,C}=\sqrt{t_{i,C}}\), permitting multiple factors on the same clique. The diagonal condition is \(\sum_{C\ni i}t_{i,C}=1\). Combining factors on a common clique can only increase the positive rank-one objective by Cauchy–Schwarz. Thus, on a perfect graph,

\[
f_G(a)^2=
\max_{\substack{t_{i,C}\ge0\\\sum_{C\ni i}t_{i,C}=1}}
\sum_C\left(\sum_{i\in C}a_i\sqrt{t_{i,C}}\right)^2.
\tag{7}
\]

Only maximal cliques are needed by assigning each smaller support to a containing maximal clique. This is an exact directional statement, not a clique decomposition of every sparse PSD matrix. The number of maximal cliques can be large; no enumeration-efficiency claim follows from the display.


#### Finite conic formulations for the stated family

For a listed collection of maximal cliques, the allocation formula (7) has a second-order-cone representation. Its objective is
\[
\sum_i a_i^2+2\sum_C\sum_{i\lt j,\ i,j\in C}a_i a_j r_{ij,C},
\]
subject to \(t_{i,C}\ge0\), \(\sum_{C\ni i}t_{i,C}=1\), \(r_{ij,C}\ge0\), and \(r_{ij,C}^2\le t_{i,C}t_{j,C}\). The last inequalities are rotated second-order-cone constraints. Their objective coefficients are nonnegative, so an optimum can take every \(r_{ij,C}=\sqrt{t_{i,C}t_{j,C}}\), recovering (7). This formulation evaluates the directional covariance support for fixed nonnegative \(a\); it does not optimize arbitrary gains.

For the reported-trace problem of the safe inflation family, set \(S=\sum_iw_iH_i^\top P_i^{-1}H_i\) and minimize \(\operatorname{tr}B\) subject to the clique inequalities (3) and
\[
\begin{pmatrix}S&I_n\\I_n&B\end{pmatrix}\succeq0.
\]
The block inequality forces \(S\succ0\): a vector in its kernel must be annihilated by the off-diagonal identity, so it is zero. The Schur complement then gives \(B\succeq S^{-1}\); at the optimum one may take equality. Strictly positive sufficiently small weights provide feasibility by the stacked full-rank hypothesis. This is an exact semidefinite formulation of the specified safe scalar-inflation trace problem, not an assertion that unrestricted conservative fusion always has that optimum. Enumerating all maximal cliques may be expensive, and no polynomial enumeration claim is made.

### 3. The sharp perfect-graph approximation theorem

For PSD n-by-n matrices \(A_i\), not all zero, use the following definitions, also used in Appendix B

\[
D_G^2=\max_{\|v\|=1}f_G\big((\sqrt{v^\top A_i v})_i\big)^2,
\qquad
M_G^2=\max_{X\succeq0,\operatorname{tr}X=1}
 f_G\big((\sqrt{\operatorname{tr}(A_iX)})_i\big)^2.
\tag{8}
\]

Let \(\alpha=2/\pi\).

**Theorem 3.** If G is perfect and \(\omega(G)\le k\), then

\[
D_G^2\le M_G^2\le \kappa_k D_G^2,
\qquad\kappa_k=\frac1{\alpha+(1-\alpha)/k}.
\tag{9}
\]

In the sensor model defined above and in Appendix B, every conservative unbiased pair \((K,B)\) admits safe scalar-inflation weights with

\[
B_G(w)\preceq\kappa_k B.
\tag{10}
\]

It follows for trace, determinant root, or any matrix-monotone positively homogeneous objective that the optimized scalar-inflation value is at most \(\kappa_k\) times the optimized conservative value. Each choice of comparator may require different weights.

**Proof.** Fix a mixed witness X with trace one and set \(s_i=\operatorname{tr}(A_iX)\). Put \(a_i=\sqrt{s_i}\). By Proposition 2 choose an optimizing \(R\in\mathcal C_G\), so in particular R is entrywise nonnegative, has unit diagonal, and \(a^\top R a=f_G(a)^2\).

Let \(g\sim N(0,X)\), possibly supported on a proper subspace, and put \(q_i=\sqrt{g^\top A_i g}\). Then \(\mathbb E q_i^2=s_i\). For all i,j,

\[
\mathbb E(q_iq_j)\ge\alpha\sqrt{s_i s_j}.
\tag{11}
\]

To verify (11), diagonalize \(X^{1/2}A_iX^{1/2}\). When \(s_i>0\), normalized eigenvalues \(p_{i\ell}\) sum to one, and root-mean-square versus arithmetic mean gives

\[
q_i\ge\sqrt{s_i}\sum_\ell p_{i\ell}|u_{i\ell}^\top Z|,
\qquad Z\sim N(0,I).
\]

For any unit u,v with correlation c,

\[
\mathbb E|u^\top Z|\,|v^\top Z|
=\frac2\pi\big(\sqrt{1-c^2}+c\arcsin c\big)\ge\frac2\pi.
\]

Summing the normalized eigenweights proves (11). If a moment is zero, the corresponding q vanishes almost surely and the assertion is immediate. This also covers singular X.

Nonnegativity of R is essential in the next step:

\[
\begin{aligned}
D_G^2
&=D_G^2\,\mathbb E\|g\|^2\\
&\ge\mathbb E f_G(q)^2\\
&\ge\mathbb E(q^\top Rq)\\
&\ge\alpha f_G(a)^2+(1-\alpha)\sum_i s_i.
\end{aligned}
\tag{12}
\]

Every factor in (4) is supported on at most k coordinates, so

\[
f_G(a)^2=\sum_\ell(a^\top b_\ell)^2
\le k\sum_\ell\sum_i a_i^2 b_{i\ell}^2
=k\sum_i s_i.
\tag{13}
\]

Insert (13) into (12) and maximize over X to obtain (9). The first inequality in (9) follows by taking rank-one X.

For (10), normalize the comparator as in Appendix B, Section 2:

\[
A_i=B^{-1/2}K_iP_iK_i^\top B^{-1/2}.
\]

The exact directional covariance identity gives \(D_G^2\le1\). The exact scalar-inflation relaxation and Gauss–Markov transfer proved in Appendix B imply that some safe weights satisfy \(B_G(w)\preceq M_G^2B\). Apply (9). Nonzero gains identify the state; zero gain blocks may be assigned zero weights. All statements remain finite-dimensional with positive-definite P_i. \(\square\)

#### A computable refinement from the optimizing mixed witness

If \(X_*\) attains \(M_G^2\), let

\[
\delta_* = \frac{\sum_i\operatorname{tr}(A_iX_*)}{M_G^2}.
\]

Then \(1/k\le\delta_*\le1\), and the same proof gives

\[
\frac{M_G^2}{D_G^2}
\le\frac1{\alpha+(1-\alpha)\delta_*}
\le\kappa_k.
\tag{14}
\]

The upper bound \(\delta_*\le1\) follows because independent covariance is compatible, so \(f_G(a)^2\ge\sum_i a_i^2\). The known rank-dependent bound \(C_r\) from Appendix B can also be imposed by taking the minimum of the two certified upper bounds. This refinement is an a-posteriori comparison of the stated relaxation and directional problem; it is not a new exact formula for every fixed graph.

### 4. Sharpness with connected graphs and informative full-state sensors

The independent-frame construction of Appendix B, Section 5 proves that (9) and (10) cannot be improved uniformly over disjoint unions of K_k. Here the same constant is approached within connected chordal graphs and with every sensor informative.

Fix \(k\ge2\), put n=k, and select L orthonormal frames \((u_{\ell i})_{i=1}^k\) whose empirical squared \(\ell_1\)-projection functions approximate the Haar average uniformly on the sphere. Appendix B, Section 5 gives a rigorous finite-existence argument using a dense net and a uniform Lipschitz bound. For \(\varepsilon>0\), set

\[
A_{\ell i}=u_{\ell i}u_{\ell i}^\top+\varepsilon I_n,
\qquad w_{\ell i}^*=1/k,
\qquad c=kL(1+k\varepsilon).
\tag{15}
\]

The use of c here avoids conflating the construction's scale with the target constant \(\kappa_k\). One has

\[
\sum_{\ell,i}A_{\ell i}/w_{\ell i}^*=cI_n,
\quad\operatorname{tr}A_{\ell i}=1+k\varepsilon.
\]

Let \(G_0\) be the disjoint union of the L cliques, and let \(d^2=D_{G_0}^2\) for these matrices. Use unit marginal covariances and observation matrices

\[
H_{\ell i}=kA_{\ell i}^{1/2},\qquad P_{\ell i}=I_n.
\]

Every H is invertible because \(\varepsilon>0\). The gains \(K_{\ell i}=A_{\ell i}^{1/2}/c\) are unbiased and have conservative matrix \(B_0=(d^2/c^2)I_n\).

Now introduce **one new hub vertex** 0. Join it to one selected vertex in each original clique and to no other vertices. The resulting graph G is connected and chordal: each original clique attaches to the hub by a bridge. Its largest clique has size k. Add a sensor

\[
H_0=\eta I_n,\quad P_0=I_n,\quad\eta>0.
\]

Thus the hub observation is informative and invertible for every finite instance. The comparator below assigns it zero gain; informative input does not mean that every estimator uses that source. The old gains, with \(K_0=0\), remain unbiased and conservative with B_0: restriction of an admissible graph covariance to the original vertices is admissible for \(G_0\), and all covariance blocks involving the ignored hub disappear from the output error.

For every safe w, the original clique sums are at most one and \(w_0\le1\). The information matrix S(w) therefore satisfies

\[
\begin{aligned}
\operatorname{tr}S(w)
&=k^2(1+k\varepsilon)\sum_{\ell,i}w_{\ell i}+n\eta^2w_0\\
&\le k^2(1+k\varepsilon)L+n\eta^2
=n(c+\eta^2).
\end{aligned}
\]

Whenever S(w) is positive definite, the arithmetic-harmonic mean inequality gives

\[
\operatorname{tr}S(w)^{-1}\ge\frac{n^2}{\operatorname{tr}S(w)}
\ge\frac n{c+\eta^2}.
\]

The optimized conservative trace is at most \(nd^2/c^2\), by the explicit comparator B_0. Hence the ratio of the two optimized traces is at least

\[
\frac{c^2}{(c+\eta^2)d^2}.
\tag{16}
\]

First choose increasingly accurate finite frame collections; for each finite collection take \(\varepsilon\downarrow0\), then \(\eta\downarrow0\). The uniform Haar calculation in Appendix B yields

\[
\frac{d^2}{L}\longrightarrow1+(k-1)\frac2\pi,
\qquad\frac cL\longrightarrow k.
\]

Expression (16) consequently approaches \(\kappa_k\). Every individual example has a finite graph, \(\varepsilon>0\), \(\eta>0\), positive-definite marginals, and invertible full-state observations. If full-state means \(H_i=I\) by convention, apply the invertible local transformations \(y_i\mapsto H_i^{-1}y_i\); they preserve zero cross-covariance blocks and positive definiteness and leave the estimation problem equivalent. This proves sharpness in the stated restricted connected class.

For k=1 the graph is edgeless, all sensors are mutually uncorrelated, and the exact price is one; a single full-state sensor already realizes it. A connected edgeless graph has one vertex, so no asymptotic connected construction is needed in that case.

### 5. Exact boundary counterexample: clique tests fail on C5

Let G be the five-cycle with adjacency matrix A. Put

\[
R=I+\frac35 A.
\tag{17}
\]

The eigenvalues of A are \(2\cos(2\pi j/5)\). Hence

\[
\lambda_{\max}(R)=\frac{11}5>2,
\qquad
\lambda_{\min}(R)=\frac{7-3\sqrt5}{10}>0.
\]

This is a strictly positive-definite admissible correlation with exact graph zeros. The weights \(w_i=1/2\) satisfy every clique inequality because all maximal cliques are edges. They are nevertheless unsafe: \(R\npreceq2I\).

The failure affects actual covariance reporting even in a scalar model. Take \(H_i=P_i=1\) for all five sensors. The clique-only weights report \(B=2/5\) and give gains \(K_i=1/5\). Under (17), the actual fused variance is

\[
\frac1{25}\mathbf1^\top R\mathbf1=\frac{11}{25}>\frac25.
\tag{18}
\]

Thus clique constraints cannot be extrapolated to arbitrary correlation graphs. This is stronger than saying the approximation proof is unavailable: a purported reported bound actually fails conservativeness.

For this graph the directional difference is exact. Symmetrizing a maximizing correlation under cycle automorphisms reduces it to \(I+tA\); positive semidefiniteness imposes \(t\le(\sqrt5-1)/2\). Therefore

\[
f_{C_5}(\mathbf1)^2=5\sqrt5,
\]

whereas the clique-factor maximum is 10. The latter upper bound follows from clique size two, and it is attained by five edge factors \((e_i+e_{i+1})/\sqrt2\). This also illustrates why merely finding a nonnegative optimal correlation matrix is not enough: on C5 the optimal correlation is entrywise nonnegative, but no clique-factor covariance attains that full-set directional optimum. Formula (5) for the restricted clique-factor family remains valid for every graph.

### 6. What can be claimed and what still cannot

The proved new scope is a sharp **class-wide** guarantee on all perfect correlation graphs, including arbitrary overlaps; an exact finite clique description of the safe family; an exact directional clique-factor realization; and a sharp connected positive-definite sensor family. The constant depends on clique number, with no dependence on graph size or state dimension.

For bipartite graphs, k=2 and the bound is \(2\pi/(\pi+2)\). This does not say every bipartite graph attains that loss: the already-proved lossless class includes complete bipartite graphs plus isolates. Forests and more general bipartite graphs can be lossy because joint optimization across multiple edges differs from a single complete bipartite component.

For chordal or interval graphs, the largest clique directly controls the same factor, regardless of how cliques overlap. The proof also includes nonchordal perfect graphs; it does not falsely apply chordal sparse-cone decomposition to them.

The proof compares optimized conservative reports. The actual risk of selected gains is a different objective, treated under fully unknown correlations in Part I. Class-wide sharpness permits the number of graph vertices to grow and the positive regularization parameters to tend to zero; fixed-graph sharpness and uniform condition-number constraints are not asserted.

## Appendix A. Complete unrestricted-correlation comparisons

This appendix supplies the finite-source and dimension-dependent conservative comparisons, their equality statements, and all supporting proofs. The actual-risk results in Part I use its reported-trace upper bound; that upper bound alone makes no claim about sharp actual gain risk. All numbered references within this appendix are local to Appendix A.

### 1. Introduction and relation to earlier work

When several estimates describe the same unknown state, their marginal covariance matrices do not determine their cross-covariances. Covariance intersection (CI) deals with this uncertainty by constructing a covariance matrix that bounds the error covariance for every compatible correlation. It then optimizes a scalar-weight family of such bounds. A central quantitative question is how much this family restriction can cost relative to all conservative unbiased linear estimators.

Exact two-source optimality is established by Reinhardt, Noack, Arambel, and Hanebeck [Reinhardt2015]; Trumpf, Zamani, and Manzie extend the two-source result to partial-state observations [Trumpf2025]. Multiple sources require a different comparison. Ajgl and Straka already give the general partial-observation formulation, its Minkowski-sum interpretation, a three-source planar scalar example with ratio \(9/8\), and a full-state positive-definite counterexample [AjglStraka2018]. Those models, interpretations, and counterexamples are prior work. Pedroso, Heemels, and Batista give semidefinite formulations for family-optimal CI and related fusion procedures with arbitrary partial estimates [Pedroso2026]. Their family optimization is the algorithmic baseline considered here.

The relevant convex-analytic constants also have substantial history. Briët, de Oliveira Filho, and Vallentin derive rank-sensitive bounds for the positive-semidefinite Grothendieck problem [Briet2010]. In their notation,
\[
\gamma(n)=\frac{2\Gamma((n+1)/2)^2}{n\Gamma(n/2)^2},
\qquad C_n=\frac{\pi}{2}\gamma(n).
\tag{1.1}
\]
Neither \(C_n\) nor its Gaussian factorization mechanism is introduced here. Kulmburg, Schäfer, and Althoff connect containment problems in control to matrix norms and give, in particular, a semidefinite approximation guarantee for a zonotope inside an ellipsoid [Kulmburg2025]. The angular inequality used below is a cyclic origin-symmetric case of the discrete Blaschke--Santaló theorem of Meyer and Reisner [MeyerReisner2011]; a later proof and explicit attribution appear in Alexander, Fradelizi, and Zvavitch [AFZ2017]. More directly, Božin and Melentijević [Bozin2026, Section 2] already establish the polygon perimeter extremum among ellipses with fixed sum of squared semiaxes, including the circular rigidity needed here. The perimeter bound and its isotropic equality mechanism are therefore prior results.

The finite-cardinality argument keeps both the number of scalar sources and the state dimension fixed. It derives the exact rank-two semidefinite gap from the established geometry and transfers that gap to the entire conservative fusion class through a matrix-order comparison. Equality in this comparison, together with CI optimality conditions, gives a complete classification of the scalar planar designs attaining the trace ratio, including arbitrary positive trace weights. The general-dimensional result treats vector-valued sources and gives finite positive-definite full-state sharpness. These statements concern optimization over all conservative pairs.

A second comparison must be distinguished from the first. The trace of a matrix bound that is conservative simultaneously in every direction need not equal the largest possible trace of the actual error covariance. This distinction is already explicit in Wu, Cai, and Fu [Wu2018] and in the minimax formulation of Leonardos and Daniilidis [Leonardos2017]. We quantify it through an exact \((n,m)\)-dependent worst-case factor. We do not claim that introducing the actual-risk objective, or distinguishing it from conservative matrix bounds, is new.

The results are mathematical comparisons with explicit hypotheses. They do not rely on an asserted resolution of a named conjecture, and no claim of exhaustive priority verification is made. The recent finite-size Grothendieck preprint [Gupta2026, Section 2.3, Theorem 2.23] proves the value \(9/8\) for all real positive-semidefinite \(3\times3\) objectives. Its author-uploaded full text is available, and that theorem and proof are taken as prior work. The bibliographic comparison does not establish that no equivalent all-\(m\), rank-two statement occurs elsewhere in that work or its surrounding literature.

### 2. Definitions and main theorems

#### 2.1. Observation and covariance uncertainty

Let \(n,m\geq1\). Source \(i\) supplies
\[
z_i=H_ix+e_i,\qquad
H_i\in\mathbb R^{d_i\times n},\quad d_i\geq1,
\tag{2.1}
\]
where \(x\in\mathbb R^n\) is an unknown deterministic state,
\[
\mathbb E e_i=0,\qquad \operatorname{Cov}(e_i)=P_i\succ0.
\tag{2.2}
\]
The stacked observation matrix \(H\) has full column rank. The admissible joint covariance matrices are
\[
\mathcal S(P)=
\{\Sigma\succeq0:\Sigma_{ii}=P_i\text{ for }1\leq i\leq m\}.
\tag{2.3}
\]
No cross-covariance is specified. Every element of this set is realized by a jointly Gaussian error vector, although Gaussianity is not assumed for actual observations.

Write \(K=[K_1\ \cdots\ K_m]\), with \(K_i\in\mathbb R^{n\times d_i}\). The linear estimator \(\widehat x=\sum_iK_iz_i\) is unbiased for every \(x\) precisely when
\[
KH=\sum_iK_iH_i=I_n.
\tag{2.4}
\]
A symmetric matrix \(B\) is a conservative covariance bound for \(K\) if
\[
K\Sigma K^T\preceq B\qquad\text{for all }\Sigma\in\mathcal S(P).
\tag{2.5}
\]
Every such \(B\) is positive definite. Indeed, the block-diagonal matrix \(\operatorname{diag}(P_i)\) is admissible and positive definite, while \(KH=I_n\) makes \(K\) full row rank.

For weights \(w_i\geq0\), \(\sum_iw_i=1\), define
\[
G(w)=\sum_iw_iH_i^TP_i^{-1}H_i.
\tag{2.6}
\]
Weights are admissible when \(G(w)\succ0\). The CI bound and gains are
\[
B_{\rm CI}(w)=G(w)^{-1},\qquad
K_i^{\rm CI}(w)=G(w)^{-1}w_iH_i^TP_i^{-1}.
\tag{2.7}
\]
Zero-weight sources are omitted. Uniform positive weights are admissible by the rank assumption, so the CI comparison set is nonempty.

If \(J\) is nonnegative, monotone in positive-semidefinite order, and positively homogeneous of degree one, set
\[
\begin{split}
V_J&=\inf\{J(B):(K,B)\text{ satisfies (2.4)--(2.5)}\},\\
V_J^{\rm CI}&=\inf_wJ(B_{\rm CI}(w)).
\end{split}
\tag{2.8}
\]
Examples include trace, maximum eigenvalue, and the normalized determinant
\[
J_{\det}(B)=\det(B)^{1/n}.
\tag{2.9}
\]
The determinant itself is homogeneous of degree \(n\); a factor \(c\) for (2.9) becomes \(c^n\) for the determinant.

#### 2.2. The exact finite rank-two factor

For a real symmetric positive-semidefinite matrix \(M\in\mathbb R^{m\times m}\), define
\[
\begin{split}
S(M)&=\max_{\epsilon\in\{-1,1\}^m}\epsilon^TM\epsilon,\\
\operatorname{SDP}(M)&=
\max\{\operatorname{tr}(MV):V\succeq0,\ V_{ii}=1\}.
\end{split}
\tag{2.10}
\]
For nonzero positive-semidefinite \(M\), \(S(M)>0\). For \(m\geq2\), put
\[
c_m=\frac{m^2}{2}\sin^2\!\left(\frac{\pi}{2m}\right).
\tag{2.11}
\]

**Theorem 2.1 (finite rank-two semidefinite gap).** For every \(m\geq2\),
\[
\sup_{\substack{0\ne M\succeq0\\ \operatorname{rank}M\leq2}}
\frac{\operatorname{SDP}(M)}{S(M)}=c_m.
\tag{2.12}
\]
For \(m\geq3\), equality for a nonzero matrix occurs precisely when \(M=A^TA\), where the columns of \(A\in\mathbb R^{2\times m}\), up to a common orthogonal transformation, common nonzero scaling, individual signs, and permutation, are
\[
a_i=\begin{pmatrix}\cos(i\pi/m)\\ \sin(i\pi/m)\end{pmatrix},
\qquad 0\leq i\lt m.
\tag{2.13}
\]
For \(m=2\), every nonzero positive-semidefinite objective has ratio one. A single-source problem also has ratio one, but the formula (2.11) is used only for \(m\geq2\).

In particular,
\[
c_2=1,\qquad c_3=\frac98,\qquad
c_4=4-2\sqrt2,\qquad
c_m\uparrow\frac{\pi^2}{8}.
\tag{2.14}
\]
The value \(c_3\) is already covered by the three-source CI example [AjglStraka2018] and the stronger unrestricted-rank \(3\times3\) Grothendieck theorem [Gupta2026, Theorem 2.23].

#### 2.3. Conservative fusion bounds

**Theorem 2.2 (sharp finite-source planar CI comparison).** Suppose \(n=2\), every source is scalar, and \(m\geq2\). For every conservative unbiased pair \((K,B)\), there are admissible CI weights such that
\[
B_{\rm CI}(w)\preceq c_mB.
\tag{2.15}
\]
Consequently,
\[
V_J\leq V_J^{\rm CI}\leq c_mV_J.
\tag{2.16}
\]
The constant is attained, for every fixed \(m\), in the optimal trace and normalized-determinant ratios by equally spaced unit-variance scalar measurements. Hence it cannot be reduced in (2.15). This theorem does not assert the same \(c_m\) for vector-valued sources.

For general \(n\), define
\[
\kappa_n=\frac{\Gamma(n/2)}{\sqrt\pi\,\Gamma((n+1)/2)},\qquad
C_n=\frac1{n\kappa_n^2}
=\frac{\pi\Gamma((n+1)/2)^2}{n\Gamma(n/2)^2}.
\tag{2.17}
\]

**Theorem 2.3 (sharp dimension-dependent CI comparison).** For arbitrary finite source dimensions \(d_i\), every conservative unbiased pair admits CI weights such that
\[
B_{\rm CI}(w)\preceq C_nB.
\tag{2.18}
\]
Thus \(V_J\leq V_J^{\rm CI}\leq C_nV_J\). For each fixed \(n\), \(C_n\) is sharp for trace and normalized determinant, even among finite full-state sources \(H_i=I_n\) with every \(P_i\succ0\). These sharpness examples approach a supremum; exact attainment by a finite source family is not asserted.

The numerical constant in Theorem 2.3 is the established constant (1.1). The claim concerns its transfer to the full fusion optimization and its realization within this statistical class. The weights in (2.15) and (2.18) may depend on the comparator \((K,B)\); neither theorem asserts one weight vector that simultaneously dominates every feasible \(B\).

#### 2.4. Actual minimax mean-square error

For unbiased gains, define
\[
R(K)=\max_{\Sigma\in\mathcal S(P)}
\operatorname{tr}(K\Sigma K^T),\qquad
R_*=\inf_{KH=I_n}R(K),\qquad
T_{\rm CI}=V_{\rm tr}^{\rm CI}.
\tag{2.19}
\]
The covariance set is compact: its diagonal blocks are fixed and its cross blocks are bounded by the positive-semidefinite two-block constraints. Thus the maximum exists.

**Theorem 2.4 (sharp comparison with actual minimax MSE).** For every model above,
\[
R_*\leq T_{\rm CI}\leq\min(n,m)R_*.
\tag{2.20}
\]
For every fixed positive pair \((n,m)\), the factor \(\min(n,m)\) is sharp within finite full-state models with positive-definite covariance matrices.

The numerator in (2.20) is the trace of the CI **reported conservative bound**, not the actual risk of the CI gains. This distinction is essential. In particular, (2.20) does not assert that CI gains themselves suffer the same sharp worst-case risk ratio.

#### 2.5. Complete equality classification for planar trace

For scalar observations \(H_i=h_i^T\), write \(p_i=P_i>0\) and define the noise-normalized observation vectors
\[
g_i=p_i^{-1/2}h_i.
\tag{2.21}
\]

**Theorem 2.5 (trace equality and the optimal conservative pair).** Suppose \(n=2\), \(m\geq3\), and all sources are scalar. Both \(V_{\rm tr}\) and \(V_{\rm tr}^{\rm CI}\) are attained and are strictly positive. Equality
\[
V_{\rm tr}^{\rm CI}=c_mV_{\rm tr}
\tag{2.22}
\]
holds if and only if the vectors \(g_i\), up to permutation, individual signs, and a common orthogonal transformation, are
\[
g_i=\rho q_i,\qquad
q_i=\begin{pmatrix}\cos(i\pi/m)\\\sin(i\pi/m)\end{pmatrix},
\quad0\leq i\lt m,\quad\rho>0.
\tag{2.23}
\]
For a design written in the form (2.23), the conservative trace minimizer is unique and equals
\[
\sqrt{p_i}\,k_i^*=\frac{2}{m\rho}q_i,\qquad
B_*=\frac{2}{c_m\rho^2}I_2.
\tag{2.24}
\]
The signed, permuted, and orthogonally transformed version has the corresponding transformed columns. CI weights need not be unique, although every trace-optimal CI information matrix is \((\rho^2/2)I_2\).

For the objective \(J_W(B)=\operatorname{tr}(WB)\), with \(W\succ0\), the same ratio and classification hold after replacing \(g_i\) by \(W^{-1/2}g_i\). If \(W^{-1/2}g_i=\rho q_i\), the unique conservative optimum is
\[
\sqrt{p_i}\,k_i^*=\frac{2}{m\rho}W^{-1/2}q_i,\qquad
B_*=\frac{2}{c_m\rho^2}W^{-1}.
\tag{2.25}
\]
For \(m=2\), the ratio is always one for a full-rank scalar design, so the rigid classification is restricted to \(m\geq3\).

### 3. Factorization, polygons, and the finite rank-two theorem

#### 3.1. A scalar-weight variational identity

**Lemma 3.1.** Let \(A_1,\ldots,A_k\) be nonzero positive-semidefinite matrices of size \(n\). Then
\[
\min_{\substack{w_i>0\\ \sum_iw_i=1}}
\lambda_{\max}\!\left(\sum_i\frac{A_i}{w_i}\right)
=
\max_{\substack{Q\succeq0\\ \operatorname{tr}Q=1}}
\left(\sum_i\sqrt{\operatorname{tr}(QA_i)}\right)^2.
\tag{3.1}
\]
The minimum is attained. Zero matrices can be deleted and assigned zero weight afterwards.

**Proof.** Write the maximum eigenvalue as
\[
\lambda_{\max}(N)=
\max_{Q\succeq0,\ \operatorname{tr}Q=1}\operatorname{tr}(QN).
\tag{3.2}
\]
For \(F(w,Q)=\sum_i\operatorname{tr}(QA_i)/w_i\), the density-matrix domain is compact and convex, the positive simplex is convex, and \(F\) is continuous, convex in \(w\), and affine in \(Q\). The convex minimax theorem with one compact domain exchanges \(\inf_w\sup_Q\) and \(\sup_Q\inf_w\).

For numbers \(b_i\geq0\),
\[
\inf_{\substack{w_i>0\\ \sum_iw_i=1}}\sum_i b_i/w_i
=\left(\sum_i\sqrt{b_i}\right)^2
\tag{3.3}
\]
by Cauchy--Schwarz. If some \(b_i=0\), give those coordinates vanishing positive weights; this proves the infimum formula at the boundary as well. The right side of (3.1) attains its maximum by continuity. On the left, an approach to a simplex boundary makes
\[
\lambda_{\max}\!\left(\sum_iA_i/w_i\right)
\geq\lambda_{\max}(A_j)/w_j
\tag{3.4}
\]
diverge whenever \(w_j\downarrow0\), because \(A_j\ne0\). A finite sublevel set is compact inside the positive simplex, so the infimum is a minimum. \(\square\)

For vectors \(a_i\in\mathbb R^2\), write
\[
R(a)=\max_{\epsilon_i=\pm1}\left\|\sum_i\epsilon_i a_i\right\|,
\qquad
\Phi(a)=\min_w\lambda_{\max}\!\left(\sum_i\frac{a_ia_i^T}{w_i}\right),
\tag{3.5}
\]
using the zero-column convention of Lemma 3.1.

**Lemma 3.2.** If \(M=A^TA\) with columns \(a_i\), then
\[
S(M)=R(a)^2,\qquad \operatorname{SDP}(M)=\Phi(a).
\tag{3.6}
\]

**Proof.** The first identity is immediate. Every feasible SDP matrix is a Gram matrix \(V_{ij}=v_i^Tv_j\) of unit vectors in \(\mathbb R^m\). Hence
\[
\operatorname{SDP}(M)
=\max_{\|v_i\|=1}\left\|\sum_i a_iv_i^T\right\|_F^2.
\tag{3.7}
\]
Frobenius duality and independent maximization over the \(v_i\)'s give
\[
\sqrt{\operatorname{SDP}(M)}
=\max_{\substack{Y\in\mathbb R^{2\times m}\\ \|Y\|_F=1}}
\sum_i\|Y^Ta_i\|.
\tag{3.8}
\]
For \(m\geq2\), matrices \(YY^T\) range over all two-dimensional positive-semidefinite matrices of trace one. Thus the square of (3.8) equals the right side of (3.1) for \(A_i=a_ia_i^T\). The case of zero columns follows by deletion. \(\square\)

#### 3.2. A cyclic form of the discrete Blaschke--Santaló inequality

The next inequality is an established planar volume-product inequality in angular coordinates. We include an elementary proof of the needed special case to make the subsequent factorization argument self-contained.

**Lemma 3.3 (cyclic angular inequality).** For \(k\geq2\), \(\delta_i\geq0\), and \(\sum_i\delta_i=\pi\),
\[
\left(\sum_i\tan\frac{\delta_i}{2}\right)
\left(\sum_i\sin\delta_i\right)
\leq2k^2\sin^2\!\left(\frac{\pi}{2k}\right).
\tag{3.9}
\]
At a singular vertex \((\pi,0,\ldots,0)\), the product is defined by its continuous limit, which is four. For \(k\geq3\), equality holds precisely when every \(\delta_i=\pi/k\). For \(k=2\), the product is identically four.

**Proof.** Put \(x_i=\delta_i/2\), so \(\sum_i x_i=\pi/2\), and define
\[
F(x)=\left(\sum_i\tan x_i\right)\left(\sum_i\sin2x_i\right).
\tag{3.10}
\]
Near a singular vertex, write \(x_1=\pi/2-\eta\), \(\sum_{i>1}x_i=\eta\). Uniformly in the remaining coordinates,
\[
\sum_i\tan x_i=\eta^{-1}+O(\eta),\qquad
\sum_i\sin2x_i=4\eta+O(\eta^3).
\tag{3.11}
\]
Thus \(F\) extends continuously to the closed simplex and attains a maximum.

Suppose a maximizer has at least three positive coordinates, including two unequal positive coordinates \(x,y\). Fix \(s=x+y\) and the other coordinates. Let
\[
z=\cos(x-y),\quad a=2\sin s,\quad c=\cos s,\quad
T_0=\sum_{j\ne x,y}\tan x_j,\quad
S_0=\sum_{j\ne x,y}\sin2x_j.
\tag{3.12}
\]
Here \(0\lt s\lt \pi/2\), and \(z\in[c,1]\). The endpoints correspond respectively to one zero coordinate and to \(x=y\). Sum-to-product identities give
\[
F(z)=\left(T_0+\frac{a}{c+z}\right)(S_0+az),
\qquad
F''(z)=\frac{2a(S_0-ac)}{(c+z)^3}.
\tag{3.13}
\]
The other doubled angles sum to \(\pi-2s\). Since
\[
\sin u+\sin v-\sin(u+v)
=4\sin(u/2)\sin(v/2)\sin((u+v)/2)\geq0
\tag{3.14}
\]
for nonnegative \(u,v\) with \(u+v\leq\pi\), we have \(S_0\geq\sin2s=ac\). If at least two other coordinates are positive, the inequality is strict and \(F(z)\) is strictly convex. An interior \(z\) cannot maximize it. If exactly one other coordinate is positive, \(S_0=ac\), and (3.13) reduces to an affine function of \(z\) with derivative \(aT_0>0\). Again an unequal positive pair cannot maximize.

Thus all positive coordinates at a maximizer with support size at least three are equal. A support of size \(j\geq2\) has maximum value
\[
2j^2\sin^2\!\left(\frac{\pi}{2j}\right);
\tag{3.15}
\]
for \(j=2\), this follows directly and equals four. The function \(j\sin(\pi/(2j))\) is strictly increasing for \(j\geq1\), since its derivative is \(\sin t-t\cos t>0\), where \(t=\pi/(2j)\). The largest support gives (3.9); the singular support-one limit is four. This also proves the equality statements. \(\square\)

To identify its geometric provenance, let \(Z=-Z\) be an origin-symmetric polygon inscribed in the unit circle, with half-circle angular gaps \(\delta_i\). Its area and polar area are
\[
|Z|=\sum_i\sin\delta_i,\qquad
|Z^\circ|=2\sum_i\tan(\delta_i/2).
\tag{3.16}
\]
Consequently (3.9) is the cyclic case
\[
|Z||Z^\circ|\leq(2k)^2\sin^2\!\left(\frac{\pi}{2k}\right)
\tag{3.17}
\]
of the discrete Blaschke--Santaló theorem [MeyerReisner2011; AFZ2017, Section 4]. The geometric inequality and its regular-polygon extremum are not new assertions of this paper.

#### 3.3. A matrix-perimeter estimate

The estimate below is covered by the ellipse-polygon extremum in [Bozin2026, Section 2, pp. 7--10]. After normalizing the squared semiaxes to sum to one, that result maximizes polygon perimeter at the circle for more than four vertices; the four-vertex maximum is constant across ellipses. We give a short proof of the origin-symmetric case needed for the factorization.

**Lemma 3.4.** Let \(Z=-Z\subseteq\mathbb R^2\) be an origin-symmetric convex polygon with at most \(2m\) vertices, \(m\geq2\), contained in the unit disk. For every real \(2\times2\) matrix \(T\),
\[
\operatorname{per}(TZ)
\leq2\sqrt2\,m\sin\!\left(\frac{\pi}{2m}\right)\|T\|_F.
\tag{3.18}
\]
Perimeter is extended continuously to degenerate convex sets; a segment has perimeter twice its length. If \(m\geq3\), \(T\ne0\), and \(Z\) is not a point, equality holds precisely when \(Z\) is a regular inscribed \(2m\)-gon and \(T\) is a scalar multiple of an orthogonal matrix.

**Proof.** The case \(T=0\) is immediate. Otherwise normalize \(\|T\|_F=1\) and set \(Q=T^TT\). For a nondegenerate \(Z\), extend its vertices radially to the unit circle and take their convex hull. Since \(Z=-Z\), the enlarged polygon \(Z'\) is origin-symmetric, has no more vertices, and contains \(Z\). Linear images preserve inclusion, and planar convex perimeter is monotone under inclusion. It is enough to bound \(\operatorname{per}(TZ')\).

Write the consecutive angular parameters over a half-circle as
\[
\theta_0\lt \theta_1\lt \cdots\lt \theta_k=\theta_0+\pi,\qquad k\leq m,
\tag{3.19}
\]
and set
\[
\delta_i=\theta_i-\theta_{i-1},\qquad
t_i=\begin{pmatrix}
-\sin((\theta_i+\theta_{i-1})/2)\\
\cos((\theta_i+\theta_{i-1})/2)
\end{pmatrix}.
\tag{3.20}
\]
The corresponding chord is \(2\sin(\delta_i/2)t_i\). Telescoping the complex exponentials \(e^{2\mathrm i\theta_i}\) yields
\[
\sum_i\sin\delta_i\,t_it_i^T
=\frac12\left(\sum_i\sin\delta_i\right)I_2.
\tag{3.21}
\]
Indeed, the traceless part is proportional to
\(\sum_i\sin\delta_i\,e^{\mathrm i(\theta_i+\theta_{i-1})}\), which telescopes to zero.

For nondegenerate gaps, Cauchy--Schwarz and \(\operatorname{tr}Q=1\) imply
\[
\begin{aligned}
\frac{\operatorname{per}(TZ')^2}{16}
&=\left(\sum_i\sin(\delta_i/2)\sqrt{t_i^TQt_i}\right)^2\\
&\leq
\left(\sum_i\frac{\sin^2(\delta_i/2)}{\sin\delta_i}\right)
\left(\sum_i\sin\delta_i\,t_i^TQt_i\right)\\
&=\frac14\left(\sum_i\tan(\delta_i/2)\right)
\left(\sum_i\sin\delta_i\right)\\
&\leq\frac{k^2}{2}\sin^2\!\left(\frac{\pi}{2k}\right)
\leq\frac{m^2}{2}\sin^2\!\left(\frac{\pi}{2m}\right).
\end{aligned}
\tag{3.22}
\]
Lemma 3.3 gives the penultimate inequality. Zero gaps and degenerate polygons follow by continuity. This proves (3.18).

Suppose \(m\geq3\) and equality holds. A singular \(T\) maps the unit disk into a segment whose perimeter is at most four under the normalization \(\|T\|_F=1\), whereas the right side of (3.18) is greater than four. Thus \(T\) is nonsingular. Equality in (3.22) requires \(k=m\), all gaps equal, and \(t_i^TQt_i\) independent of \(i\). At three or more equally spaced projective directions, the last condition forces the traceless part of \(Q\) to vanish, so \(Q=I_2/2\).

Finally, proper inclusion of compact planar convex bodies strictly increases perimeter: the support-function difference is nonnegative, continuous, and positive on some open interval, so its integral is positive. Since \(T\) is nonsingular, equality excludes a strict radial enlargement. Therefore the original \(Z\) is the regular inscribed polygon. The converse follows by direct evaluation. \(\square\)

#### 3.4. Proof of Theorem 2.1

The zonotope
\[
Z(a)=\sum_i[-a_i,a_i]
\tag{3.23}
\]
has at most \(2m\) vertices and circumradius \(R(a)\). Its support function is \(\sum_i|u^Ta_i|\). The planar Cauchy perimeter formula gives, for every \(T\),
\[
\operatorname{per}(TZ(a))=4\sum_i\|Ta_i\|.
\tag{3.24}
\]
This formula also follows from adding segment perimeters and remains valid for collinear generators.

Apply Lemma 3.4 to \(Z(a)/R(a)\) and \(T=Q^{1/2}\), where \(Q\succeq0\), \(\operatorname{tr}Q=1\). We obtain
\[
\sum_i\sqrt{a_i^TQa_i}
\leq\frac{m}{\sqrt2}\sin\!\left(\frac{\pi}{2m}\right)R(a).
\tag{3.25}
\]
Lemma 3.1 and Lemma 3.2 give
\[
\operatorname{SDP}(M)=\Phi(a)\leq c_mR(a)^2=c_mS(M).
\tag{3.26}
\]

For equal-length generators of length \(\rho>0\) at the projective angles \(i\pi/m\), \(Z(a)\) is a regular \(2m\)-gon and
\[
R(a)=\rho\csc\!\left(\frac{\pi}{2m}\right),\qquad
\Phi(a)=\frac{m^2\rho^2}{2}.
\tag{3.27}
\]
The first formula follows by summing \(m\) consecutive vertices of a regular \(2m\)-gon, after choosing signs. For the second, uniform weights and
\(\sum_i a_ia_i^T=(m\rho^2/2)I_2\) give the upper bound, while \(Q=I_2/2\) in (3.1) gives the matching lower bound. Thus the ratio is \(c_m\).

For \(m\geq3\), equality in (3.26) entails equality in Lemma 3.4 for a maximizing \(Q\). The normalized zonotope must be a regular \(2m\)-gon with exactly \(m\) nonzero, nonparallel generators. Each generator is half of one edge vector, up to sign; regularity therefore forces equal lengths and equally spaced projective directions. Conversely those systems attain equality. For \(m=2\), a feasible SDP matrix has off-diagonal entry in \([-1,1]\), and maximizing its linear objective chooses an endpoint also achieved by signs. This proves all assertions of Theorem 2.1. \(\square\)

### 4. From directional uncertainty to sharp planar fusion

#### 4.1. Exact conservative support

**Lemma 4.1.** A pair \((K,B)\) is conservative if and only if
\[
\sum_i\|P_i^{1/2}K_i^Tv\|
\leq\sqrt{v^TBv}\qquad\text{for every }v\in\mathbb R^n.
\tag{4.1}
\]

**Proof.** For a fixed \(v\), Cauchy--Schwarz bounds the variance of \(\sum_i v^TK_ie_i\) by
\[
\left(\sum_i\|P_i^{1/2}K_i^Tv\|\right)^2.
\tag{4.2}
\]
This maximum is attainable with all marginal covariance matrices fixed. Put \(b_i=P_i^{1/2}K_i^Tv\) and choose \(q_i=b_i/\|b_i\|\) when \(b_i\ne0\), otherwise any unit vector. With mutually independent standard Gaussian variables \(Z_0\in\mathbb R\) and \(Z_i\in\mathbb R^{d_i}\), let
\[
\xi_i=q_iZ_0+(I-q_iq_i^T)Z_i,\qquad e_i=P_i^{1/2}\xi_i.
\tag{4.3}
\]
Then \(\operatorname{Cov}(\xi_i)=I\), and
\(b_i^T\xi_i=\|b_i\|Z_0\). Hence the covariance is admissible and attains (4.2). The directional characterization of positive-semidefinite order proves (4.1). The maximizing covariance may depend on \(v\); that is consistent with the universal quantifiers in conservativeness. \(\square\)

The same condition holds when the diagonal constraints are \(\Sigma_{ii}\preceq P_i\), since the maximizing covariance above already has equality in every marginal block.

#### 4.2. A transfer lemma

**Lemma 4.2.** Suppose a conservative unbiased pair and weights, positive on the indices \(K_i\ne0\), satisfy
\[
\sum_iK_iP_iK_i^T/w_i\preceq cB.
\tag{4.4}
\]
Then these weights are CI-admissible and \(B_{\rm CI}(w)\preceq cB\).

**Proof.** If \(v^TG(w)v=0\), every active \(H_iv=0\). Unbiasedness gives \(v=\sum_iK_iH_iv=0\), proving \(G(w)\succ0\).

On the active sources put \(D=\operatorname{diag}(P_i/w_i)\). Direct expansion gives the Gauss--Markov identity
\[
KDK^T-G(w)^{-1}
=(K-K^{\rm CI})D(K-K^{\rm CI})^T\succeq0,
\tag{4.5}
\]
because \(K^{\rm CI}D=G(w)^{-1}H^T\), \(KH=I\), and \(K^{\rm CI}H=I\). Combining (4.4) and (4.5) proves the assertion. \(\square\)

For completeness, every CI bound is conservative. On its active sources,
\[
a^T\Sigma a
\leq\left(\sum_i\|P_i^{1/2}a_i\|\right)^2
\leq\sum_i\|P_i^{1/2}a_i\|^2/w_i=a^TDa.
\tag{4.6}
\]
Thus \(K^{\rm CI}\Sigma(K^{\rm CI})^T\preceq
K^{\rm CI}D(K^{\rm CI})^T=G(w)^{-1}\).

#### 4.3. Proof and sharpness of Theorem 2.2

For scalar sources \(P_i=p_i>0\), write their fusion columns as \(k_i\) and normalize
\[
a_i=B^{-1/2}k_i\sqrt{p_i}.
\tag{4.7}
\]
Lemma 4.1 implies \(R(a)\leq1\). Theorem 2.1 and Lemma 3.1 therefore supply weights with
\[
\sum_i a_ia_i^T/w_i\preceq c_mI_2.
\tag{4.8}
\]
After congruence with \(B^{1/2}\), Lemma 4.2 proves (2.15). Matrix monotonicity, homogeneity, and an infimum over all conservative pairs give (2.16). No objective minimizer is required for this step.

For exact sharpness, take
\[
u_i=(\cos(i\pi/m),\sin(i\pi/m))^T,\qquad
H_i=u_i^T,\qquad p_i=1,\quad0\leq i\lt m.
\tag{4.9}
\]
The gains \(k_i=(2/m)u_i\) are unbiased. A regular-polygon sum gives
\[
\max_{\|v\|=1}\sum_i|u_i^Tv|
=\csc\!\left(\frac{\pi}{2m}\right).
\tag{4.10}
\]
Consequently the scalar matrix
\[
B_0=b_mI_2,\qquad
b_m=\frac4{m^2\sin^2(\pi/(2m))}=\frac2{c_m}
\tag{4.11}
\]
is conservative.

Every CI information matrix in this example has trace one. Thus
\[
\operatorname{tr}G(w)^{-1}\geq4,\qquad
\det(G(w)^{-1})^{1/2}\geq2.
\tag{4.12}
\]
Uniform weights attain \(G=I_2/2\). The CI optima are therefore four and two. The feasible bound (4.11) gives
\[
V_{\rm tr}\leq4/c_m,\qquad V_{\det}\leq2/c_m.
\tag{4.13}
\]
The universal comparison (2.16) gives the reverse inequalities. Hence
\[
V_{\rm tr}=4/c_m,\qquad V_{\det}=2/c_m,
\tag{4.14}
\]
and both ratios equal \(c_m\). In particular, the normalized-determinant optimum is established by matching inequalities, not by averaging determinant values. The case \(m=3\) recovers the known \(9/8\) example [AjglStraka2018].

The finite-vertex argument uses one segment per scalar source. A vector source contributes an ellipsoid rather than a segment, so the fixed-\(m\) polygon proof cannot be applied unchanged to arbitrary blocks.

#### 4.4. Proof of Theorem 2.5: attainment, necessity, and uniqueness

Use the normalized vectors \(g_i\) in (2.21), set
\[
\ell_i=\sqrt{p_i}\,k_i,\qquad
L=[\ell_1\ \cdots\ \ell_m],\qquad
\mathcal H=\begin{pmatrix}g_1^T\\ \vdots\\g_m^T\end{pmatrix}.
\tag{4.15}
\]
Then unbiasedness is \(L\mathcal H=I_2\). Lemma 4.1 says that conservativeness is equivalent to the finite collection
\[
B\succeq(Ls)(Ls)^T\quad
(s\in\{-1,1\}^m).
\tag{4.16}
\]
Indeed, the squared support function is the maximum over these sign vectors. Each condition is the closed convex linear matrix inequality
\[
\begin{pmatrix}B&Ls\\s^TL^T&1\end{pmatrix}\succeq0.
\tag{4.17}
\]

**Attainment and positivity.** A left inverse of \(\mathcal H\) and a sufficiently large multiple of \(I_2\) give a feasible pair. Averaging (4.16) over signs gives
\[
B\succeq LL^T,\qquad \|L\|_F^2\leq\operatorname{tr}B.
\tag{4.18}
\]
A minimizing sequence with bounded trace therefore has bounded \(B\) and \(L\). Closedness of (4.17) and unbiasedness gives a convergent subsequence attaining \(V_{\rm tr}\). Its value is positive because
\[
\operatorname{tr}B\geq\|L\|_F^2
\geq\frac{\|I_2\|_F^2}{\|\mathcal H\|_{\rm op}^2}
=\frac{2}{\|\mathcal H\|_{\rm op}^2}>0.
\tag{4.19}
\]
Every feasible \(B\) is positive definite, as already noted in Section 2.1. For CI, extend the trace objective to \(+\infty\) when \(G(w)\) is singular. It is lower semicontinuous on the compact simplex, since a vanishing positive eigenvalue makes its reciprocal diverge. Uniform weights give a finite value, so the CI minimum is also attained.

**Necessity.** Assume (2.22), and take any attained conservative trace minimizer \((L,B)\). Let \(a_i=B^{-1/2}\ell_i\), so \(R(a)\leq1\). For weights minimizing \(\Phi(a)\), the scalar version of (4.5) gives
\[
C_w\preceq D_w\preceq\Phi(a)B\preceq c_mB,
\qquad
C_w=G(w)^{-1},\quad
D_w=\sum_i\ell_i\ell_i^T/w_i.
\tag{4.20}
\]
Taking traces, and using the assumed equality of optimal values, forces
\[
\Phi(a)=c_m,\qquad R(a)=1.
\tag{4.21}
\]
Theorem 2.1 implies that the \(a_i\)'s are equally long at regular projective directions. After signs, ordering, and a common orthogonal transformation, write \(a_i=sq_i\). The circumradius formula (3.27) and \(R(a)=1\) give
\[
s=\sin\!\left(\frac{\pi}{2m}\right),\qquad
\sum_i a_ia_i^T=\frac{ms^2}{2}I_2.
\tag{4.22}
\]

Choose uniform weights \(u_i=1/m\). They satisfy
\[
D_u=m\sum_i\ell_i\ell_i^T
=mB^{1/2}\left(\sum_i a_ia_i^T\right)B^{1/2}
=c_mB.
\tag{4.23}
\]
The same trace-equality chain now gives \(C_u=D_u=c_mB\), since a positive-semidefinite difference with zero trace is zero. The Gauss--Markov identity is more informative here. Writing \(\Omega=\operatorname{diag}(u_i)\) and \(L_u=C_u\mathcal H^T\Omega\), it reads
\[
D_u-C_u=(L-L_u)\Omega^{-1}(L-L_u)^T.
\tag{4.24}
\]
Every uniform weight is positive, so \(L=L_u\). Consequently
\[
\ell_i=\frac1mC_ug_i=\frac{c_m}{m}Bg_i,
\qquad
g_i=\frac{m}{c_m}B^{-1/2}a_i.
\tag{4.25}
\]
At this point the observation design could still be an affine image of a regular configuration. The remaining CI optimality condition rules this out.

Uniform weights are an interior minimizer of \(f(w)=\operatorname{tr}G(w)^{-1}\). Differentiation on the positive-definite domain gives
\[
\frac{\partial f}{\partial w_i}=-g_i^TC_w^2g_i.
\tag{4.26}
\]
At an interior simplex minimum these derivatives are equal. Substituting \(C_u=c_mB\) and (4.25) shows that \(a_i^TBa_i\) is independent of \(i\). Since all \(a_i\)'s have equal nonzero length and their \(m\geq3\) projective directions are equally spaced, this implies \(B=bI_2\). To see this directly, the traceless part of a symmetric \(2\times2\) matrix on a unit vector of angle \(\theta\) has the form \(A\cos2\theta+D\sin2\theta\). A nonzero such function cannot take one fixed value at three distinct projective angles. Equation (4.25) now proves that the \(g_i\)'s have equal length and regular projective directions. This establishes necessity in (2.23).

**Sufficiency and uniqueness.** Suppose \(g_i=\rho q_i\), with the signs and ordering fixed by the given design. The identities
\[
\sum_iq_iq_i^T=\frac m2I_2,\qquad
\max_{\|v\|=1}\sum_i|q_i^Tv|
=\csc\!\left(\frac{\pi}{2m}\right)
\tag{4.27}
\]
show that the columns and bound in (2.24) are unbiased and conservative. Every CI information matrix has trace \(\rho^2\), so its inverse trace is at least \(4/\rho^2\), attained exactly when the information matrix is \((\rho^2/2)I_2\). Uniform weights attain this matrix. The candidate conservative pair has trace \(4/(c_m\rho^2)\), and Theorem 2.2 proves its optimality and equality of the ratio.

For any other conservative trace minimizer, the necessity argument applies to that minimizer and yields \(B=C_u/c_m\) and \(L=L_u\). Since \(C_u=2I_2/\rho^2\) depends only on the observed design, both \(B\) and every column of \(L\) are fixed. This proves uniqueness of the conservative pair. It does not imply uniqueness of the weights representing the optimal CI information matrix.

**Weighted trace.** For \(W\succ0\), change state coordinates to \(z=W^{1/2}x\). Then
\[
g_i'=W^{-1/2}g_i,\qquad
L'=W^{1/2}L,\qquad
B'=W^{1/2}BW^{1/2}.
\tag{4.28}
\]
Unbiasedness and conservativeness are preserved, \(\operatorname{tr}B'=\operatorname{tr}(WB)\), and CI covariances transform by the same congruence. Applying the unweighted result gives the criterion and unique optimum in (2.25). This completes the proof. \(\square\)

### 5. The dimension-dependent bound and full-state sharpness

#### 5.1. Gaussian comparison

Normalize a conservative pair by
\[
L_i=B^{-1/2}K_iP_i^{1/2}.
\tag{5.1}
\]
Lemma 4.1 is equivalent to
\[
\sum_i\|L_i^Tv\|\leq\|v\|\qquad(v\in\mathbb R^n).
\tag{5.2}
\]

**Lemma 5.1.** If \(g\sim N(0,I_n)\), then for every real matrix \(M\),
\[
\mathbb E\|Mg\|\geq\sqrt{2/\pi}\,\|M\|_F.
\tag{5.3}
\]
If \(Q\succeq0\) and \(\operatorname{tr}Q=1\), then
\[
\mathbb E\|Q^{1/2}g\|
\leq\frac{\mathbb E\|g\|}{\sqrt n}
=\sqrt{\frac2n}\,
\frac{\Gamma((n+1)/2)}{\Gamma(n/2)}.
\tag{5.4}
\]

**Proof.** If \(\lambda_j\) are the eigenvalues of \(MM^T\), its Gaussian norm expectation is
\(f(\lambda)=\mathbb E\sqrt{\sum_j\lambda_jZ_j^2}\).
The function is concave and symmetric in the nonnegative eigenvalues. On the simplex \(\sum_j\lambda_j=s\), concavity gives
\[
f(\lambda)\geq\sum_j(\lambda_j/s)f(se_j)
=\sqrt{s}\,\mathbb E|Z_1|=\sqrt{2s/\pi},
\tag{5.5}
\]
with the zero case immediate. This proves (5.3). Averaging permutations of eigenvalues with sum one gives the uniform vector; concavity then shows that \(f\) is maximized there. This gives the first part of (5.4). Polar integration of the Gaussian density gives the displayed chi expectation. \(\square\)

For any density matrix \(Q\), apply (5.3) to \(L_i^TQ^{1/2}\), then (5.2) pointwise, and finally (5.4):
\[
\begin{aligned}
\sum_i\sqrt{\operatorname{tr}(QL_iL_i^T)}
&\leq\sqrt{\pi/2}\,
\mathbb E\sum_i\|L_i^TQ^{1/2}g\|\\
&\leq\sqrt{\pi/2}\,\mathbb E\|Q^{1/2}g\|
\leq\sqrt{C_n}.
\end{aligned}
\tag{5.6}
\]
Lemma 3.1 supplies weights satisfying
\[
\sum_iL_iL_i^T/w_i\preceq C_nI_n.
\tag{5.7}
\]
Congruence and Lemma 4.2 prove (2.18), including zero-source boundary conventions.

For a uniform unit vector \(U\), Gaussian polar decomposition gives
\[
\mathbb E|U_1|=\kappa_n,\qquad
C_n=\frac{\pi}{2}\frac{(\mathbb E\|g\|)^2}{n}.
\tag{5.8}
\]
Strict Jensen gives \(C_n\lt \pi/2\), and the chi expectation asymptotic gives \(C_n\to\pi/2\). Examples are
\[
C_1=1,\quad C_2=\pi^2/8,\quad C_3=4/3,\quad C_4=9\pi^2/64.
\tag{5.9}
\]
As emphasized in Section 1, this is a self-contained use of a classical factorization constant, not a claim to introduce that constant.

#### 5.2. Finite isotropic approximations

**Lemma 5.2.** For every \(n\geq1\) and \(\delta>0\), there is a finite collection of unit vectors and positive weights \((u_i,p_i)\), with \(\sum_i p_i=1\), such that
\[
\sum_i p_i u_iu_i^T=I_n/n,\qquad
\alpha:=\sup_{\|v\|=1}\sum_i p_i|u_i^Tv|
\leq\kappa_n+\delta.
\tag{5.10}
\]

**Proof.** Partition the compact sphere into finitely many measurable cells of diameter at most \(\delta\), and assign the uniform mass of each positive-mass cell to one representative. The function \(u\mapsto|u^Tv|\) is one-Lipschitz uniformly over unit \(v\), so this finite measure approximates the spherical average within \(\delta\). Average it over all signed coordinate permutations. The same uniform bound persists, while the second moment becomes exactly \(I_n/n\). Merge repeated points and omit zero masses. For \(n=1\), use the two sphere points directly. \(\square\)

#### 5.3. Finite positive-definite full-state sharpness

Use Lemma 5.2 and let every source observe the whole state. For \(0\lt \varepsilon\leq1\), define
\[
H_i=I_n,\qquad
P_i(\varepsilon)^{-1}
=u_iu_i^T+\varepsilon(I_n-u_iu_i^T),\qquad
K_i=np_i u_iu_i^T.
\tag{5.11}
\]
The covariances are positive definite and the gains are unbiased. Moreover,
\[
\|P_i(\varepsilon)^{1/2}K_i^Tv\|
=np_i|u_i^Tv|.
\tag{5.12}
\]
Thus
\[
B_0=n^2\alpha^2I_n
\tag{5.13}
\]
is conservative for every positive \(\varepsilon\).

Put \(t=1+(n-1)\varepsilon\). Every CI information matrix has trace \(t\). Eigenvalue inequalities yield
\[
\operatorname{tr}G(w)^{-1}\geq n^2/t,\qquad
\det(G(w)^{-1})^{1/n}\geq n/t.
\tag{5.14}
\]
The weights \(w_i=p_i\) give \(G=(t/n)I_n\), so both are exact CI optima. Using (5.13),
\[
\frac{V_{\rm tr}^{\rm CI}}{V_{\rm tr}}
\geq\frac1{nt\alpha^2},\qquad
\frac{V_{\det}^{\rm CI}}{V_{\det}}
\geq\frac1{nt\alpha^2}.
\tag{5.15}
\]
The denominators are strictly positive. For any feasible pair, the admissible independent-block covariance and Gauss--Markov give
\[
B\succeq\left(\sum_iP_i(\varepsilon)^{-1}\right)^{-1}\succ0.
\tag{5.16}
\]
Let \(\delta\downarrow0\) along finite constructions and \(\varepsilon\downarrow0\). The right side of (5.15) tends to \(1/(n\kappa_n^2)=C_n\). The matching upper bound proves sharpness in Theorem 2.3.

This also proves matrix-order sharpness: if \(c\lt C_n\), choose a finite instance with \(1/(nt\alpha^2)>c\). Any CI matrix below \(cB_0\) would contradict the trace lower bound in (5.14). No assertion that the unrestricted optimum is exactly the isotropic matrix \(B_0\) is needed.

In two dimensions one can use the equally spaced vectors directly. For fixed \(m\), the same full-state construction has exact CI trace \(4/(1+\varepsilon)\) and a feasible bound \(b_mI_2\). Its trace ratio is therefore at least \(c_m/(1+\varepsilon)\). The already known three-source positive-definite suboptimality is recovered for \(m=3\) and \(0\lt \varepsilon\lt 1/8\). This observation is an illustration of the construction, not a first-counterexample claim.

### 6. The exact comparison with actual minimax MSE

#### 6.1. Two risk lower bounds

For fixed unbiased gains set
\[
L_i=K_iP_i^{1/2},\qquad Q_i=L_iL_i^T,\qquad
a_i=\|L_i\|_F=\sqrt{\operatorname{tr}Q_i}.
\tag{6.1}
\]
The independent-block covariance implies
\[
R(K)\geq\sum_i a_i^2
\geq\frac1m\left(\sum_i a_i\right)^2.
\tag{6.2}
\]

A common Gaussian construction gives another lower bound. Take the left polar decomposition
\[
L_i=Q_i^{1/2}U_i,
\tag{6.3}
\]
where \(U_i\) is a partial isometry. Let \(g\sim N(0,I_n)\), and let independent \(z_i\sim N(0,I_{d_i})\) also be independent of \(g\). Put
\[
\xi_i=U_i^Tg+(I-U_i^TU_i)z_i,\qquad e_i=P_i^{1/2}\xi_i.
\tag{6.4}
\]
Since \(U_i^TU_i\) is an orthogonal projector, \(\operatorname{Cov}(\xi_i)=I\). The covariance is admissible and
\[
L_i\xi_i=Q_i^{1/2}g.
\tag{6.5}
\]
The case \(L_i=0\) is covered by taking \(U_i=0\). Therefore
\[
\begin{aligned}
R(K)&\geq\operatorname{tr}\left(\sum_iQ_i^{1/2}\right)^2\\
&\geq\frac1n\left(\sum_i\operatorname{tr}Q_i^{1/2}\right)^2\\
&\geq\frac1n\left(\sum_i\sqrt{\operatorname{tr}Q_i}\right)^2.
\end{aligned}
\tag{6.6}
\]
The middle inequality is Cauchy--Schwarz for the eigenvalues of a positive-semidefinite matrix. The last uses the nuclear-norm/Frobenius-norm comparison. Combining (6.2) and (6.6) gives
\[
\left(\sum_i a_i\right)^2\leq\min(n,m)R(K).
\tag{6.7}
\]

#### 6.2. Proof of the upper bound in Theorem 2.4

Choose \(w_i=a_i/\sum_j a_j\) on nonzero gains and zero elsewhere. Active observation rank follows from unbiasedness. The Gauss--Markov identity gives
\[
\operatorname{tr}B_{\rm CI}(w)
\leq\sum_i a_i^2/w_i
=\left(\sum_i a_i\right)^2
\leq\min(n,m)R(K).
\tag{6.8}
\]
Taking the infimum over unbiased \(K\) proves the upper bound. Every CI bound is conservative, which gives \(R_*\leq T_{\rm CI}\).

For reference, \(R_*>0\): applying Gauss--Markov to the independent-block covariance yields
\[
R(K)\geq
\operatorname{tr}\left(\sum_iH_i^TP_i^{-1}H_i\right)^{-1}>0.
\tag{6.9}
\]
Thus the ratios used below are well defined.

#### 6.3. Finite positive-definite sharpness with exact risk

Fix \(n,m\) and let \(r=\min(n,m)\). Choose mutually orthogonal nonzero projectors \(E_1,\ldots,E_r\), of ranks \(d_j\), with
\[
\sum_{j=1}^rE_j=I_n,\qquad\sum_{j=1}^r d_j=n.
\tag{6.10}
\]
Every source observes the full state. For \(0\lt \varepsilon\lt 1\), prescribe
\[
\begin{split}
P_j&=E_j/d_j+(I_n-E_j)/\varepsilon,
&&1\leq j\leq r,\\
P_i&=I_n/\varepsilon,
&&r\lt i\leq m.
\end{split}
\tag{6.11}
\]
All covariance matrices are positive definite.

The gains \(K_j=E_j\) for \(j\leq r\), with zero gains on additional sources, are unbiased. Their actual error trace equals \(r\) for every admissible cross-covariance: diagonal terms each contribute one, and
\[
\operatorname{tr}(E_i\Sigma_{ij}E_j)
=\operatorname{tr}(E_jE_i\Sigma_{ij})=0\qquad(i\ne j).
\tag{6.12}
\]
Hence \(R_*\leq r\).

For the converse, put
\[
Q_0=\sum_{j=1}^rE_j/d_j,\qquad \operatorname{tr}Q_0=r.
\tag{6.13}
\]
Each \(P_i-Q_0\succeq0\) for \(0\lt \varepsilon\leq1\). Let \(z\) be a mean-zero Gaussian with covariance \(Q_0\), and let independent residuals \(\eta_i\), also independent of \(z\), have covariance \(P_i-Q_0\). Choose the admissible error configuration
\[
e_i=z+\eta_i.
\tag{6.14}
\]
For every unbiased full-state fusion, \(\sum_iK_i=I_n\), so the fused error is \(z+\sum_iK_i\eta_i\). Its trace risk is at least \(\operatorname{tr}Q_0=r\). Therefore
\[
R_*=r
\tag{6.15}
\]
exactly on every finite positive-definite instance in this family.

The CI information matrix is
\[
G(w)=\varepsilon I_n+
\sum_{j=1}^r(d_j-\varepsilon)w_jE_j.
\tag{6.16}
\]
No optimal weight is assigned to additional weak sources: moving such weight to any principal source improves one positive-dimensional block without worsening another. Consequently
\[
T_{\rm CI}(\varepsilon)=
\min_{\substack{w_j\geq0\\ \sum_{j=1}^r w_j=1}}
\sum_{j=1}^r
\frac{d_j}{\varepsilon+(d_j-\varepsilon)w_j}.
\tag{6.17}
\]
Uniform weights give a value tending to \(r^2\) as \(\varepsilon\downarrow0\). A sequence of optimal weights cannot have a limiting zero coordinate, because the corresponding summand would diverge while the uniform-weight values stay bounded. Along every convergent subsequence with positive limit, the objective tends to \(\sum_j1/w_j\geq r^2\). Thus
\[
T_{\rm CI}(\varepsilon)\longrightarrow r^2,\qquad
T_{\rm CI}(\varepsilon)/R_*\longrightarrow r.
\tag{6.18}
\]
This proves sharpness for every fixed \((n,m)\).

There is also an explicit formula away from boundary weights. For sufficiently small \(\varepsilon\), all optimal weights are positive, and
\[
T_{\rm CI}(\varepsilon)=
\frac{\left(\sum_{j=1}^r\sqrt{d_j/(d_j-\varepsilon)}\right)^2}
{1+\sum_{j=1}^r\varepsilon/(d_j-\varepsilon)}.
\tag{6.19}
\]
To verify this, set \(a_j=d_j/(d_j-\varepsilon)\),
\(b_j=\varepsilon/(d_j-\varepsilon)\). Minimizing
\(\sum_j a_j/(w_j+b_j)\) by Cauchy--Schwarz gives
\[
w_j=
\frac{(1+\sum_kb_k)\sqrt{a_j}}{\sum_k\sqrt{a_k}}-b_j.
\tag{6.20}
\]
For example, \(0\lt \varepsilon\leq1/(4r)\) ensures positivity: the first term is at least \(\sqrt{1-\varepsilon}/r\), while \(b_j\leq\varepsilon/(1-\varepsilon)\). Formula (6.17) remains valid outside this interior range.

If all subspaces have the same dimension \(d=n/r\), uniform weights are optimal for all \(0\lt \varepsilon\lt 1\), and
\[
T_{\rm CI}(\varepsilon)=
\frac{r^2}{1+(r-1)\varepsilon/d}.
\tag{6.21}
\]
In particular, if \(m\geq n\), choose \(d_j=1\). The exact ratio is then
\[
\frac{T_{\rm CI}(\varepsilon)}{R_*}
=\frac{n}{1+(n-1)\varepsilon}.
\tag{6.22}
\]

#### 6.4. Interpretation of the two comparison factors

The three quantities satisfy
\[
R_*\leq V_{\rm tr}\leq T_{\rm CI}.
\tag{6.23}
\]
Theorem 2.3 compares the last two and gives the dimension-uniform upper bound \(\pi/2\). Theorem 2.4 compares the first and last and gives the sharp factor \(\min(n,m)\). There is no contradiction: a trace-risk guarantee does not provide a simultaneous matrix-order guarantee.

Even two complementary full-state sources in dimension two exhibit the distinction. The known two-source result makes CI optimal for conservative covariance bounds. Nevertheless, (6.22) approaches two as \(\varepsilon\downarrow0\). This comparison concerns the reported bound; it does not by itself establish suboptimality of the CI gain's actual risk.

### 7. Scope, attribution, and literature availability

The results concern real finite-dimensional observations, fixed unbiased linear gains, positive-definite marginal covariance matrices, and completely unknown cross-covariances. They do not compare CI with a clairvoyant procedure that knows the true cross-covariances. Biased, nonlinear, data-adaptive, dynamic, complex-valued, or distribution-specific estimators are outside the proved scope.

The finite-source constant \(c_m\) applies to scalar sources in a two-dimensional state space, equivalently to objective matrices of rank at most two in (2.10). It is not asserted for arbitrary vector blocks at fixed source count, nor does it solve every fixed-rank, fixed-size Grothendieck problem. Theorem 2.1 classifies the semidefinite extremizers; Theorem 2.5 additionally classifies all scalar planar designs attaining the trace ratio, including strictly positive trace weights. The latter uses equality in Gauss--Markov and the CI first-order optimality condition. No corresponding classification for determinant or general nonlinear objectives is asserted.

Theorem 2.3 is a sharp supremum over finite source collections for each fixed state dimension. Its proof never introduces a singular covariance as an admissible finite input: \(\varepsilon\) is positive in every constructed model. The limiting spherical measure is used only to choose increasingly accurate finite collections. The actual-risk examples in Section 6 are also finite and positive definite, and their minimax risk is calculated exactly before taking a limit.

The standard ingredients are explicitly credited. The dimension-dependent constant and Gaussian method belong to the established positive-semidefinite Grothendieck literature [Briet2010]; the angular inequality belongs to discrete Blaschke--Santaló theory [MeyerReisner2011; AFZ2017]. The directly relevant polygon perimeter bound and circular rigidity are covered by [Bozin2026]. The general observation model, support geometry, and several small counterexamples already appear in [AjglStraka2018]. Family-optimal semidefinite CI computation is not a new algorithm of this paper [Pedroso2026]. Actual minimax-risk fusion and the distinction between a covariance bound and actual trace risk predate this work [Wu2018; Leonardos2017].

The original or author versions of [Reinhardt2015], [AjglStraka2018], [Wu2018], [Pedroso2026], [Briet2010], and [Kulmburg2025] supply the main technical comparisons. The Meyer--Reisner theorem and attribution were checked against the authors' institutional publication record and the explicit statement in [AFZ2017, Section 4]; its full 2011 text was not used as a source for the elementary proof in Section 3.2. The complete original preprint of [Bozin2026] was available through a PDF mirror, and the directly relevant perimeter argument is in its Section 2.

For [Gupta2026], Gadadhar Misra's author-uploaded full text is available. Its Section 2.3, Theorem 2.23 and proof establish the real positive Grothendieck constant \(9/8\) for all \(3\times3\) positive-semidefinite objectives; this prior result is stronger than the \(m=3\) rank restriction considered here. The comparison with that theorem has been checked, but an exhaustive search for equivalent all-\(m\), rank-two consequences throughout that paper and the wider literature is not asserted.

These literature limitations affect claims about novelty or priority, not the mathematical dependencies of the self-contained proofs. No exhaustive global priority claim is made.

### References

**[Reinhardt2015]** M. Reinhardt, B. Noack, P. O. Arambel, and U. D. Hanebeck. *Minimum Covariance Bounds for the Fusion under Unknown Correlations*. IEEE Signal Processing Letters **22**(9), 1210–1214, 2015. DOI: [10.1109/LSP.2015.2390417](https://doi.org/10.1109/LSP.2015.2390417). [Institutional full text](https://publikationen.bibliothek.kit.edu/1000048469/152034390).

**[AjglStraka2018]** J. Ajgl and O. Straka. *Fusion of Multiple Estimates by Covariance Intersection: Why and How It Is Suboptimal*. International Journal of Applied Mathematics and Computer Science **28**(3), 521–530, 2018. DOI: [10.2478/amcs-2018-0040](https://doi.org/10.2478/amcs-2018-0040). [Institutional full text](https://zbc.uz.zgora.pl/Content/85857/AMCS_2018_28_3_9.pdf).

**[Wu2018]** Z. Wu, Q. Cai, and M. Fu. *Covariance Intersection for Partially Correlated Random Vectors*. IEEE Transactions on Automatic Control **63**(3), 619–629, 2018. DOI: [10.1109/TAC.2017.2718243](https://doi.org/10.1109/TAC.2017.2718243). [Author full text](https://www.eng.newcastle.edu.au/~mf140/home/Papers/TAC_2018_2.pdf).

**[Leonardos2017]** S. Leonardos and K. Daniilidis. *A Game-Theoretic Approach to Robust Fusion and Kalman Filtering Under Unknown Correlations*. Proceedings of the 2017 American Control Conference, 2568–2573. DOI: [10.23919/ACC.2017.7963339](https://doi.org/10.23919/ACC.2017.7963339). [Author preprint, arXiv:1610.01045](https://arxiv.org/abs/1610.01045).

**[Pedroso2026]** L. Pedroso, W. P. M. H. Heemels, and P. Batista. *A Unified Family-Optimal Solution to Covariance Intersection Problems With Semidefinite Programming*. IEEE Control Systems Letters **10**, 1753–1758, 2026. DOI: [10.1109/LCSYS.2026.3698437](https://doi.org/10.1109/LCSYS.2026.3698437). [Author full text](https://heemels.tue.nl/assets/content/papers/PedHee_CSL26a.pdf).

**[Trumpf2025]** J. Trumpf, B. Zamani, and C. Manzie. *Conservative Fusion of Unbiased Partial State Estimates: CI Is Optimal*. Author preprint, arXiv:2507.16216, 2025. [Version 1 full text](https://arxiv.org/html/2507.16216v1). The cited version is specified without inferring later journal metadata.

**[Briet2010]** J. Briët, F. M. de Oliveira Filho, and F. Vallentin. *The Positive Semidefinite Grothendieck Problem with Rank Constraint*. In ICALP 2010, Lecture Notes in Computer Science **6198**, 31–42. DOI: [10.1007/978-3-642-14165-2_4](https://doi.org/10.1007/978-3-642-14165-2_4). [Original preprint](https://optimization-online.org/wp-content/uploads/2009/10/2443.pdf); arXiv:0910.5765.

**[Kulmburg2025]** A. Kulmburg, L. Schäfer, and M. Althoff. *Approximability of the Containment Problem for Zonotopes and Ellipsotopes*. IEEE Transactions on Automatic Control **70**(12), 8104–8119, 2025. DOI: [10.1109/TAC.2025.3583624](https://doi.org/10.1109/TAC.2025.3583624). [Author accepted version, arXiv:2404.11185v4](https://arxiv.org/html/2404.11185v4).

**[MeyerReisner2011]** M. Meyer and S. Reisner. *On the Volume Product of Polygons*. Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg **81**(1), 93–100, 2011. DOI: [10.1007/s12188-011-0054-3](https://doi.org/10.1007/s12188-011-0054-3). [Institutional publication record](https://cris.haifa.ac.il/en/publications/on-the-volume-product-of-polygons/).

**[AFZ2017]** M. Alexander, M. Fradelizi, and A. Zvavitch. *Polytopes of Maximal Volume Product*. Author manuscript, 2017. [Author full text](https://www.math.kent.edu/~zvavitch/AFZ2017.pdf), especially Section 4, equation (7), and Theorem 4.1. No unverified journal or DOI metadata is supplied.

**[Bozin2026]** V. Božin and P. Melentijević. *Reverse Heinz Type Inequality, Mather Beta Function and Coefficient Estimates*. arXiv:2609.07864v1, 7 September 2026. [Preprint record](https://arxiv.org/abs/2609.07864); [original preprint PDF mirror](https://borowiecki.dev/pdf/2609.07864), especially Section 2, pp. 7--10.

**[Gupta2026]** R. Gupta, A. Mal, G. Misra, and S. K. Ray. *Extreme Points, Positive Grothendieck Constants and Tensor Product Norms*. arXiv:2607.08441v1, 2026. [Preprint record](https://arxiv.org/abs/2607.08441); [full text uploaded by G. Misra](https://www.researchgate.net/publication/408699723_Extreme_points_positive_Grothendieck_constants_and_tensor_product_norms). The verified comparison is Section 2.3, Theorem 2.23 and its proof.

## Appendix B. Complete graph relaxation and lossless classification

This appendix gives the exact graph-zero model, relaxation, rank bounds, induced obstructions, and independent-clique comparison used in Part II. The proofs are included in full. All numbered references within this appendix are local to Appendix B.

### 1. Covariance uncertainty and the inflation family

For $i=1,\ldots,m$, observe $y_i=H_i x+e_i$ in a finite-dimensional real space. The errors have zero mean and fixed marginals $P_i\succ0$. The stacked observation matrices have full column rank $n$. An undirected simple graph $G$ specifies that a cross block $\mathbb E e_i e_j^\top$ is zero for each nonedge. The other cross blocks can be arbitrary subject to positive semidefiniteness of the joint covariance. An unbiased estimator uses gains $K_i$ satisfying $\sum_iK_iH_i=I_n$. A conservative pair $(K,B)$ has a reported covariance $B$ that dominates $K P K^\top$ for every admissible joint covariance $P$. Since the independent covariance is admissible and $K$ has full row rank, $B\succ0$.

Let $\mathcal R_G$ be the set of real positive-semidefinite correlation matrices with unit diagonal and zero entries on the nonedges of $G$. For positive weights $w_i$, call a weight vector safe if
\[
 R\preceq\operatorname{diag}(1/w_i)\qquad(R\in\mathcal R_G).
\tag{1}
\]
A zero weight discards that observation and applies (1) to the active principal subgraph. The reported covariance is
\[
 B_G(w)=\left(\sum_i w_i H_i^\top P_i^{-1}H_i\right)^{-1}
\tag{2}
\]
whenever the information matrix is positive definite. The estimator is the best linear unbiased rule in the fictitious independent observation model with active covariances $P_i/w_i$. Safety of (1) for vector observation blocks follows below. For the complete graph this is ordinary covariance intersection.

**Theorem 1.** The following conditions on $G$ are equivalent.

1. For every state dimension, every observation model and every conservative unbiased pair $(K,B)$, a safe weight in (2) satisfies $B_G(w)\preceq B$.
2. For every observation model in state dimension two, the infimum of the reported trace in (2) equals the infimum over conservative unbiased pairs.
3. The graph has at most one component with edges, and that component is complete bipartite.
4. $G$ has no induced triangle, four-vertex path or pair of disjoint edges.

Each forbidden graph has a two-dimensional strict witness. The ratio of the optimal inflated trace to the optimal conservative trace is at least $9/8$ on the triangle and at least $112/111$ on the path and disjoint edges. All three witnesses extend to graphs containing them as induced subgraphs. In dimension one every graph is lossless.

### 2. Exact relaxation and witness rank

For nonnegative $a=(a_i)$ put $f_G(a)=\max_{R\in\mathcal R_G}\sqrt{a^\top R a}$. If $a_i=\|P_i^{1/2}K_i^\top v\|$, the worst variance of $v^\top\sum_iK_i e_i$ equals $f_G(a)^2$. Indeed, the covariance of the unit marginal projections is a member of $\mathcal R_G$. Conversely, choose any such scalar correlation for those projections and fill the remaining whitened coordinates with independent noise of identity covariance on the orthogonal complements. This realizes all the scalar correlations. Zero $a_i$ can use any unit projection. The same argument for a vector on the stacked observation space shows that (1) is equivalent to domination of the active joint covariance by $\operatorname{diag}(P_i/w_i)$ for any given block dimensions and positive-definite marginals. Equation (2) is consequently conservative.

Define the theta body, in the convention with orthogonality on nonedges, by
\[
 \mathcal T_G=\left\{z:\begin{pmatrix}1&z^\top\\z&Z\end{pmatrix}\succeq0,\
              Z_{ii}=z_i,\ Z_{ij}=0\text{ on nonedges}\right\}.
\]
It is convex and compact with $0\le z_i\le1$. Let the leading Gram vector be a unit vector $h$. For $z_i>0$ divide the $i$th Gram vector by $\sqrt{z_i}$ to get a unit vector $u_i$ with $\langle h,u_i\rangle=\sqrt{z_i}$. Zero coordinates can be assigned fresh orthogonal unit vectors. Conversely, any unit Gram representation on nonedges gives $z_i=\langle h,u_i\rangle^2$, using signed multiples of the unit vectors in the Gram matrix defining $\mathcal T_G$. Maximizing over $h$ in the norm of $\sum_i a_i u_i$, with signs free, gives
\[
 f_G(a)=\max_{z\in\mathcal T_G}\sum_i a_i\sqrt{z_i}.
\tag{3}
\]
For a fixed representation (1) means the operator norm of the map with columns $\sqrt{w_i}u_i$ is at most one. Equivalently, every unit $h$ satisfies $\sum_iw_i\langle h,u_i\rangle^2\le1$. Thus the full safe set, including its zero weights, is
\[
 \mathcal W_G=\{w\ge0:\ w^\top z\le1\ \text{for every }z\in\mathcal T_G\}.
\tag{4}
\]
The projection onto an induced subgraph gives exactly its safe set when all other weights are zero. To check necessity in the restriction, extend its Gram vectors with fresh orthogonal directions for the omitted vertices.

Let $A_i\succeq0$ be real $n$-by-$n$ matrices with at least one nonzero block. Write
\[
 D_G^2=\max_{\|v\|=1} f_G\bigl((\sqrt{v^\top A_i v})_i\bigr)^2,\qquad
 M_G^2=\max_{X\succeq0,\ {\rm tr}(X)=1} f_G\bigl((\sqrt{{\rm tr}(A_iX)})_i\bigr)^2 .
\]
The exact relaxation is
\[
 M_G^2=\min_{w\in\mathcal W_G}\lambda_{\max}\left(\sum_{i:A_i\ne0} A_i/w_i\right).
\tag{5}
\]
For positive definite matrices, let $(X_*,z_*)$ maximize $\sum_i\sqrt{s_i z_i}$, where $s_i={\rm tr}(A_iX_*)$. Every $z_i$ is positive. If $z_i=0$, moving toward the $i$th coordinate vector in $\mathcal T_G$ gives square-root gain against losses of order of the mixing mass. Differentiation in $z$ shows that $w_i=\sqrt{s_i/z_i}/M_G$ satisfies (4). Differentiation in $X$ gives
\[
 S=\sum_i\sqrt{z_i/s_i}\,A_i\preceq M_G I,\qquad {\rm tr}(SX_*)=M_G .
\]
Hence $\sum_i A_i/w_i=M_GS\preceq M_G^2 I$. For every safe $w$, Cauchy–Schwarz gives $\sum_i s_i/w_i\ge(\sum_i\sqrt{s_i z_i})^2$ since $w^\top z\le1$. This proves (5). In the general case omit zero blocks and then add $\epsilon I$ to the others. The augmented objectives converge uniformly in $X,z$. Bounded objective values force weights of original nonzero $A_i$ away from zero because $\lambda_{\max}(\sum_j A_j/w_j)\ge\lambda_{\max}(A_i)/w_i$. Compactness proves (5) and attainment.

A maximizing witness can be chosen of rank $r$ satisfying $r(r+1)/2\le m_{\rm a}$, the number of nonzero blocks. In the regularized problem it is supported on $\ker(M_G I-S)$. Inside that eigenspace, fix the $m_{\rm a}$ moments $s_i$. The trace condition follows from the linear combination $S$. The resulting positive-semidefinite moment set is compact. An extreme point of larger rank would allow a nonzero symmetric perturbation on its support preserving every moment, since the dimension of the symmetric matrices on that support exceeds the constraint count. Both signs of a sufficiently small perturbation preserve positive semidefiniteness, contrary to extremality. The rank bound passes to the limit, by closedness of the upper rank constraint.

For a witness of rank $r$ put
\[
 C_r=\frac{\pi\Gamma((r+1)/2)^2}{r\Gamma(r/2)^2}.
\]
Then $M_G^2\le C_rD_G^2$. Use the same maximizing $z$ from (3) and a centered Gaussian $g$ of covariance $X_*$. Concavity on the simplex of normalized eigenvalues of $X_*^{1/2}A_iX_*^{1/2}$ gives $\mathbb E\sqrt{g^\top A_i g}\ge\sqrt{2/\pi}\sqrt{s_i}$. At every simplex vertex the corresponding expectation is $\mathbb E|N(0,1)|$. Also permutation averaging the eigenvalues of $X_*$ gives $\mathbb E\|g\|\le \mathbb E\|N_r(0,I)\|/\sqrt r$. By (3), $\sum_i \sqrt{z_i}\sqrt{g^\top A_ig}\le D_G\|g\|$. The Gaussian mean norm gives the bound, with a zero moment contributing zero.

For a conservative pair use $A_i=B^{-1/2}K_iP_iK_i^\top B^{-1/2}$. The directional identity gives $D_G^2\le1$. Use the minimizing weights from (5) and the best linear unbiased rule (2). Completing the square using unbiasedness shows its inflated covariance is at most the covariance of the original gains under the same inflated model. Hence
\[
 B_G(w)\preceq M_G^2B .
\tag{6}
\]
The active observations identify the state because the omitted gains vanish and the remaining gains satisfy unbiasedness. A rank-one witness gives $M_G=D_G$, so (6) is lossless. This proves the assertion in state dimension one.


### 3. Complete multipartite components and independent pairs

Suppose $G$ has one nontrivial complete multipartite component with parts $I_1,\ldots,I_k$ and arbitrary isolated vertices. Let $A^{(j)}=\sum_{i\in I_j}A_i$ and $C=\sum_{i\ {\rm isolated}}A_i$. Projection squares sum to at most one in each part by orthogonality. A clique with one representative from each part can have all its vectors aligned. Thus (4) on the component is equivalent to $\sum_j\max_{i\in I_j}w_i\le1$, with separate bounds $w_i\le1$ on isolates. For the graph directional norm on the component, Bessel's inequality gives $\sum_j\sqrt{\sum_{i\in I_j}a_i^2}$. It is attained by choosing an orthonormal family in each part whose projections on a common handle are proportional to the $a_i$ in that part. The different parts can use disjoint auxiliary spaces off the handle, and the isolated vectors contribute independently. Therefore
\[
 M_G^2=\max_{{\rm tr}(X)=1,\ X\succeq0}
 \left[{\rm tr}(CX)+\left(\sum_{j=1}^k\sqrt{{\rm tr}(A^{(j)}X)}\right)^2\right].
\tag{7}
\]
When there are no isolates, this is ordinary covariance intersection on the pooled observations, both at the conservative and inflated levels. The original uncertainty and grouped uncertainty are identical after pooling. All weights in a part can be raised to the part maximum without changing feasibility, and the part's marginal is the known block-diagonal covariance.

An optimizing witness in (7) can be chosen with $r(r+1)/2\le k$. To see it, regularize the group matrices so that $s_j={\rm tr}(A^{(j)}X)>0$ at a maximizer. Put $w_j=\sqrt{s_j}/\sum_i\sqrt{s_i}$. Its first-order linear matrix is $C+\sum_j A^{(j)}/w_j$, whose top eigenspace supports the maximizer. Inside that eigenspace keep the trace one and the $k-1$ ratios $s_j/s_1$ by linear equations. In this compact set the optimal group weights stay fixed and the expression in (7) is the same linear evaluation. The extreme-point proof uses at most $k$ constraints. Remove regularization by compactness. Zero groups can be deleted. The case $k=2$ gives a rank-one witness and hence (6) is lossless. The edgeless case is independent least squares. This proves $(3)\Rightarrow(1)$ in Theorem 1.

If $G$ instead consists of $k$ disjoint edges and isolated vertices, the corresponding mixed objective is
\[
 \max_{{\rm tr}(X)=1,\ X\succeq0}
 \left[{\rm tr}(CX)+\sum_{ij\ {\rm edge}}
 \bigl(\sqrt{{\rm tr}(A_iX)}+\sqrt{{\rm tr}(A_jX)}\bigr)^2\right].
\]
Both the scalar covariance and the safe weights separate by component. The top-eigenspace argument now keeps one moment ratio per edge and the trace. It gives $r(r+1)/2\le k+1$. As proved next, two independent edges can force rank two and a positive gap, although every single edge can be rounded exactly.

### 4. Three minimal obstructions

Suppose $w^*$ is positive and safe, $\sum_i A_i/w_i^*=\kappa I_n$, and $w^*$ minimizes $\sum_i{\rm tr}(A_i)/(n w_i)$ on $\mathcal W_G$. Put $P_i=I$ and $H_i=A_i^{1/2}/w_i^*$. The minimum reported trace is $n/\kappa$. Indeed, the first-order condition for the convex scalar weight objective gives
\[
 \sum_i w_i\frac{{\rm tr}(A_i)}{(w_i^*)^2}\le
 \sum_i\frac{{\rm tr}(A_i)}{w_i^*}=n\kappa \qquad(w\in\mathcal W_G).
\]
The left side is the trace of the information matrix in (2). Its inverse has trace at least $n/\kappa$, and equality holds at $w^*$. The gains $K_i=A_i^{1/2}/\kappa$ are unbiased and their conservative covariance can be taken as $(D_G^2/\kappa^2)I_n$. This gives a trace ratio of at least $\kappa/D_G^2$. For positive-definite $A_i$, invert the corresponding observation matrix to obtain a full-state observation with marginal $(w_i^*)^2 A_i^{-1}$. These transformations preserve the known zero cross-covariances.

**Triangle.** Let $v_1,v_2,v_3$ have projective angles $0,\pi/3,2\pi/3$, and set $A_i=(2/3)v_iv_i^\top$, $w_i^*=1/3$. Their sum is $I_2$ and $\kappa=3$. Equal traces give the optimal scalar weights on the simplex. The largest squared length of a signed sum of the $v_i$ is four, by evaluating the four sign patterns modulo common sign. The directional maximum is thus $D_G^2=8/3$, giving $9/8$.

**Path and disjoint edges.** Number the path $1-2-3-4$ and use edges $12,34$ for the disjoint-edge graph. Put $p=1/4$, $q=3/4$, $H=\operatorname{diag}(1,-1)$ and $J=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. Define
\[
 \begin{array}{ll}
 A_1=q^2(I+H/6),& A_2=p^2(I-H/2),\\
 A_3=p^2(I-J/2),& A_4=q^2(I+J/6),
 \end{array}
 \qquad w^*=(q,p,p,q).
\tag{8}
\]
The two inflated edge sums separately equal $I_2$. The weights are safe for both graphs. In fact on a forest the safe weights are precisely $w_i\le1$ and $w_i+w_j\le1$ on edges. For sufficiency, peel a leaf of a positive-semidefinite matrix supported on a forest. When the leaf diagonal is positive, subtract the rank-one positive-semidefinite matrix on the leaf and its neighbor that agrees with the leaf row. The Schur complement of the leaf is positive semidefinite and supported on the smaller forest. If the leaf diagonal vanishes, its row is zero. Repetition decomposes the matrix into positive-semidefinite edge and singleton pieces. On an edge, Cauchy–Schwarz bounds a quadratic form by $(w_i+w_j)\sum_{\ell=i,j}R_{\ell\ell}a_\ell^2/w_\ell$, where $R_{\ell\ell}$ is the diagonal of the piece. Sum over the pieces and use the original unit diagonals. Necessity follows from perfect correlation of a single edge and from the singleton constraints. Restriction covers zero weights.

By (8), $\operatorname{tr}(A_i)/(2(w_i^*)^2)=1$. The edges $12,34$ imply $\sum_iw_i\le2$, with equality at $w^*$. By the scalar convex first-order condition, the scalar objective in the transfer is minimized at $w^*$, and $\kappa=2$. For a unit $v$, write $h=v^\top H v$ and $j=v^\top Jv$, so $h^2+j^2=1$. The two-edge optimum uses, within each edge, weights proportional to the square roots of the two directional numerators $v^\top A_i v$. Each low endpoint has numerator at most $3/32$ and its high partner has numerator at least $15/32$. Thus each low endpoint has weight at most $1/(1+\sqrt5)$, and the joining edge $23$ also satisfies its weight constraint. These directional choices give the same bound on both graphs. For the first edge, the difference between its inflated quadratic form at $w^*$ and the optimized form is
\[
 pq\bigl(\sqrt{1+h/6}-\sqrt{1-h/2}\bigr)^2
 = \frac{pq (2h/3)^2}{(\sqrt{1+h/6}+\sqrt{1-h/2})^2}
 \ \ge\ \frac{h^2}{56}.
\]
The denominator is at most $2(2-h/3)\le14/3$. The other edge gives the same inequality with $j$ in place of $h$. Summing yields $D_G^2\le2-1/56=111/56$, so the trace ratio is at least $112/111$. All four matrices are positive definite, and the full-state marginals obtained by inverting the observations are rational.

For any graph containing a forbidden induced subgraph, set the extra $H_i$ to zero. The achievable information matrices on the informative vertices are unchanged by the exact projection property of (4). The candidate conservative estimate still ignores all other observations. This proves $(2)\Rightarrow(4)$. Also $(1)\Rightarrow(2)$ by conservativeness and matrix order.

Finally, a connected triangle-free graph with edge $ab$ and no induced four-vertex path is complete bipartite. If a vertex is adjacent to neither $a$ nor $b$, take a shortest path to $\{a,b\}$. A distance of at least three gives a four-vertex induced path. At distance two, append the other vertex of $ab$ to the shortest path. Its intermediate vertex cannot be adjacent to both $a,b$ by triangle-freeness. Thus the appended path is induced. All remaining vertices are adjacent to exactly one of $a,b$ and can be assigned to the corresponding side. Triangle-freeness forbids edges within each side. A missing cross edge gives an induced path through $ab$. Two distinct components containing edges would give two disjoint induced edges. This proves $(4)\Rightarrow(3)$.

### 5. A sharp price for independent correlation groups

For a union of cliques, errors in different groups have zero cross-covariance; within a group all admissible cross-covariances are unknown. Let $k\ge1$ be an upper bound for the number of sensors in any group. We allow any finite number of groups, any observation dimension and positive-definite marginals.

**Theorem 2.** For every conservative unbiased pair $(K,B)$, some safe scalar inflation has
$$
 B_G(w)\preceq \kappa_k B,\qquad
 \kappa_k=\frac{k}{1+(k-1)2/\pi}.
$$
This constant is sharp even for the ratio of the two optimized reported traces. For any $k$ and any positive tolerance it can be approached by finitely many groups of exactly $k$ sensors in state dimension $k$. One may restrict all sensors to invertible full-state observations with positive-definite marginal covariances. Thus two correlated sensors in each of many mutually uncorrelated groups have exact uniform price $2\pi/(\pi+2)$; a single pair on its own is lossless. As the allowed group size grows the prices increase to $\pi/2$.

*Upper bound.* Within one clique the scalar Gram vectors may all be equal, and different cliques use mutually orthogonal representations. Thus
$$
 f_G(a)^2=\sum_C\Big(\sum_{i\in C}a_i\Big)^2.
$$
For a mixed witness $X\succeq0$ with trace one, write $s_i=\operatorname{tr}(A_iX)$ and let $g=X^{1/2}Z$, $Z$ a standard normal vector. For each nonzero moment diagonalize $X^{1/2}A_iX^{1/2}=\sum_a\lambda_{ia}u_{ia}u_{ia}^\top$. Set $p_{ia}=\lambda_{ia}/s_i$. By root mean square versus arithmetic mean,
$$
 \sqrt{g^\top A_i g}\ge\sqrt{s_i}\sum_a p_{ia}|u_{ia}^\top Z|.
$$
For any unit vectors with correlation $c$, the absolute product of their Gaussian projections has expectation $(2/\pi)(\sqrt{1-c^2}+c\arcsin c)\ge2/\pi$. Indeed in their plane use polar Gaussian coordinates: average $|\cos\theta\cos(\theta-\arccos c)|$ on one period and multiply by the mean squared radius two. Splitting at the two zeros gives the formula, including $|c|=1$ by continuity. It follows that each mixed product in a clique has expectation at least $(2/\pi)\sqrt{s_i s_j}$. Each diagonal expectation is exactly $s_i$. Since $\sum_{i\in C}s_i\ge k^{-1}(\sum_{i\in C}\sqrt{s_i})^2$, we obtain
$$
 D_G^2 E\|g\|^2\ \ge\ E f_G\big((\sqrt{g^\top A_i g})_i\big)^2
 \ \ge\ \kappa_k^{-1}\sum_C\Big(\sum_{i\in C}\sqrt{s_i}\Big)^2 .
$$
Zero moments follow directly. Maximizing over $X$ and applying (6) proves the claimed matrix guarantee.

*Sharpness after optimizing the estimator.* For fixed $n=k\ge2$, let a single clique correspond to an orthonormal frame $u_1,\ldots,u_k$ in $\mathbb R^k$, with $A_i=u_i u_i^\top$. For $v$ a unit vector and a Haar-random frame,
$$
 E\Big(\sum_i |\langle v,u_i\rangle|\Big)^2
 =1+(k-1)2/\pi .
$$
The squared projections sum to one. For two distinct projections their absolute product has expectation $2/(\pi k)$, by dividing the corresponding independent Gaussian absolute product moment by its independent squared radial expectation $k$. There are finite uniform multisets of frames for which the empirical means of these continuous functions converge uniformly in $v$ to the displayed constant: apply the strong law on a countable dense set of $v$ and the uniform Lipschitz bound $2k$ on the compact sphere. Each frame already has $\sum_iA_i=I$, so no isotropy correction to the first moment is needed.

For $L$ such cliques choose $w_i^*=1/k$. The feasible weights are exactly those with group sums at most one. Equal traces imply that $w^*$ minimizes the scalar trace objective of Section 4 and $\sum_i A_i/w_i^*=kL I$. That section realizes a linear observation model in which the optimized trace ratio is at least $kL/D_G^2$. The preceding uniform convergence sends $D_G^2/L$ to $1+(k-1)2/\pi$. This proves sharpness for optimized traces and hence also for uniform Loewner domination. The case $k=1$ follows from independent estimation. To enforce positive definiteness replace every $A_i$ in the finite construction by $A_i+\epsilon I$. Every trace is still equal and the inflated sum is scalar. The directional objective is continuous uniformly on the compact sphere as $\epsilon\downarrow0$. The observation transformation of Section 4 then gives invertible full-state measurements with positive-definite marginals. Take small $\epsilon$ after fixing the finite family.

Gaussian rounding and the $2/\pi$ constant are classical in positive semidefinite Grothendieck problems. Here keeping the exact diagonal term produces a finite-group interpolation, and frame witnesses survive the optimization over all unbiased estimation rules. Fixed-size group interpolation concerns arbitrarily many independent groups. It does not give the optimal constant for a prescribed single finite graph. [Briët, de Oliveira Filho and Vallentin, The positive semidefinite Grothendieck problem with rank constraint](https://arxiv.org/abs/0910.5765)

### 6. Context and scope

General conservative linear unbiased estimation under partly known covariances is an established framework. Partitioned covariance intersection uses exact cross-covariance information. Overlapping covariance intersection handles upper bounds on overlapping projected covariance blocks and optimizes parametrized covariance envelopes. We fix exact zeros on graph nonedges and ask when the full family of safe scalar marginal inflations is lossless against unrestricted conservative unbiased gains. The complete-graph two-source theorem and three-source counterexample are established results. The path and disjoint-edge obstructions establish strict loss with clique number two. [Forsling et al.](https://doi.org/10.1109/TSP.2022.3179841) · [Pedroso, Batista and Heemels](https://doi.org/10.1109/TAC.2026.3728727) · [Reinhardt et al.](https://doi.org/10.1109/LSP.2015.2390417) · [Ajgl and Straka](https://doi.org/10.2478/amcs-2018-0040)

The theta body and the semidefinite extreme-point rank argument are classical. Here their role is to identify the directional benchmark, its exact relaxation through inflation, and the graph-dependent rank conditions. The exact worst trace factor for each general nonlossless graph and the complete-graph six-source constant are not determined here. Part II supplies a sharp class-wide bound for perfect graphs, which is a different quantifier. [Lovász](https://doi.org/10.1109/TIT.1979.1055985) · [Pataki](https://doi.org/10.1287/moor.23.2.339)
