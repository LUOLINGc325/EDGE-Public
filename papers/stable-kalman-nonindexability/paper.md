# Noise replenishment and the approximation complexity of Kalman scheduling

## Abstract

We study infinite-horizon planning for linear Gaussian posterior covariance costs under competing sensing opportunities and finite resource constraints. An explicitly verifiable common covariance envelope and a fixed lower bound on the fraction replenished by process noise imply a relative approximation scheme whose binary running time is polynomial in dimension, input length and inverse accuracy. The guarantee is uniform over every encoded discount in (0,1), including discounts exponentially close to one, and also yields an average-cost scheme with an explicit ultimately periodic controller. Local resource branching is fixed, but the resource graph and total sensing menu may grow. A sharp multiplicative endpoint bound replaces a covariance grid; it is independent of measurement noise magnitude and covers zero optimal costs. We also identify the best such certificate for fixed dynamics, extend the average guarantee to arbitrary finite initialization, and transfer the enclosure to observed finite-mode randomness.

A complementary reduction shows that dependence on the replenishment parameter cannot in general be removed. Two fixed scalar sensors already give an inverse-polynomial discounted approximation gap for Euclidean contractions with identity process noise, unit measurement noise, and initial covariance between the identity and twice the identity, when the replenishment fraction and discount gap decrease at inverse-polynomial rates. The construction cancels every intermediate full-state trace contribution while retaining a terminal vector-partition residual. At a fixed replenishment fraction and fixed discount, exact threshold decisions remain hard with a possibly exponentially small gap. These results distinguish relative approximation, exact decisions, and unrestricted stable-system hardness. They do not assert a necessary-and-sufficient classification, stationary-initialization hardness, an average-cost hardness result, or global priority over unread literature.

## Contribution and reading map

The positive and negative statements address the same temporal sensing decision: available measurements compete at each time. The positive theorem requires a common covariance envelope S and a uniform process-noise fraction alpha; the approximation exponent may depend on alpha and local branching, but not on the state dimension or the encoded discount. The normalized negative construction shows that a guarantee polynomial also in alpha^{-1} is impossible unless P=NP, even without transient amplification or badly scaled initial/process/measurement covariances. It does not show that every family with a small alpha is hard.

Part I proves the relative approximation theorem and its sharp covariance inequality. Part II gives the coordinate-invariant certificate and initialization result. Part III treats observed finite-mode randomness. Part IV proves the normalized computational lower bounds. Part V records exact finite diagnostics, literature comparisons and remaining boundaries. Supplements A and B retain the complete preceding results and proofs. Numbering is local to each part or supplement; references to an earlier result name its part explicitly. All statements concern written mathematics; no proof-assistant verification or external peer review is claimed.

| Scope | Quantitative promise | Established guarantee |
|---|---|---|
| Deterministic covariance planning, Part I | Fixed positive refresh lower bound and fixed local branching; input dimension and resource graph | Relative FPTAS for all encoded discounts and for average cost |
| Observed finite-mode randomness, Part III | Same refresh promise and fixed action/outcome branching; independent observable outcomes | Relative FPTAS for discounted and expected average cost; finite-memory controller |
| Normalized two-sensor lower bound, Part IV, H1 | Q=I, R=1, I<=P<=2I, contraction; refresh and discount gaps inverse polynomial | Inverse-polynomial approximation gap; no uniform FPTAS unless P=NP |
| Fixed-refresh exact decisions, Part IV, H2 | Fixed discount and fixed contraction/refresh constants | Exact threshold hardness with potentially exponentially small gap |
| Single optional sensor, Supplement A, Section 14 | Fixed upper discount below one; arbitrary rational covariance scales | Earlier relative FPTAS with exact passive-tail evaluation |
| Unrestricted stable two-sensor models, Supplement B | Fixed discount one half; arbitrary encoded transient and noise scales | Earlier arbitrary fixed-factor hardness |

## Prior work and precise comparison

Riccati order and concavity, quantitative filter forgetting, covariance pruning, finite-memory approximation and periodic scheduling are established methods. Vitus et al. [N1] prove finite-horizon pruning and error estimates and analyze decay of covariance perturbations. Zhao et al. [N2] establish initialization independence and finite-period approximation for infinite-horizon average scheduling; Mo, Garone and Sinopoli [N3] also treat periodic approximation and communication rates. Hmedi, Carroll and Arapostathis [N4] analyze intermittent observations with network dynamics, including average-cost optimality and asymptotic near-optimality of rolling-horizon policies. Their assumptions and random-network model differ from the common-envelope class considered here, and our results do not supersede all of those models.

Hibbard, Tuggle and Tanaka [N5] approximate discounted sensor selection on a finite covariance mesh, with additive bounds depending on the discount and the chosen domain. Kara and Yüksel [N6] and Demirci, Kara and Yüksel [N7] establish general finite-memory approximation results for partially observed control, including average-cost results under their stated filter assumptions. Those papers are direct methodological antecedents. The additional claims here are the sharp pointwise relative order enclosure, explicit graph size, complete binary arithmetic bounds, uniformity over the discount, and the normalized hardness construction. In particular, finite-memory or periodic approximation by itself is not claimed as new.

Ye et al. [N8] prove strong inapproximability for permanently selected sensor sets with steady-state covariance objectives. That problem differs from choosing between two fixed scalar measurements at successive times. The lower bound in Part IV keeps that temporal action set fixed and controls the process noise, measurement noise, initial covariance and Euclidean transient gain. Its gap is inverse polynomial only when the refresh fraction and discount gap may decrease. The earlier suffix graph enclosure in Supplement A, Section 11.1, and the fixed-discount-upper-bound FPTAS in its Section 14 are retained as preceding results rather than counted again as new contributions.

Maity, Hartman and Baras [N11] obtain finite-horizon sensor schedules through covariance tracking; their Lemma 5 gives an additive suboptimality estimate involving the discrepancy from a relaxed reference trajectory. Zhang, Ayoub and Sundaram [N12] establish stable-system complexity and performance bounds for permanent sensor-set selection. Dutta, Wilde and Smith [N13] give an exact finite-horizon mixed-integer quadratic reformulation covering scheduling and selection under resource constraints. These results provide useful approximation or exact optimization tools in their stated settings, but do not state a relative binary-polynomial guarantee for all discounts and average cost under the certificate used here, or the normalized two-action temporal lower bound of Part IV.

The source comparison used the identified original author or publisher versions. The complete technical text of the Shi--Chen and Orihuela et al. periodic-scheduling papers was not obtained; the available publisher previews were checked. Two previously recorded 2026 preprint leads remained inaccessible, so no technical or priority claim is based on them. This limitation does not supply missing premises to any proof below, and an exhaustive priority determination is not asserted.

# Part I. Relative approximation under a common noise-refresh certificate

## 1. Model and explicit promises

Let \(\mathcal G=(\mathcal V,\mathcal E)\) be an explicitly represented finite directed resource graph with designated initial vertex \(v_0\). A controller chooses an outgoing edge before receiving the corresponding new observation. Dead ends and all vertices from which no infinite path exists may first be removed. Assume the initial vertex remains. Parallel edges are allowed. Write \(n=|\mathcal V|\), \(m=|\mathcal E|\), and \(\Delta\) for the maximum outgoing degree of the retained graph.

Each edge \(e\) carries rational matrices
\[
A_e\in\mathbb Q^{d\times d},\quad Q_e\succ0,\quad C_e\in\mathbb Q^{p_e\times d},\quad R_e\succ0,
\]
and a rational positive semidefinite stage weight \(W_e\succeq0\) and charge \(c_e\ge0\). Given edge \(e_t\), the state and observed output are
\[
x_t=A_{e_t}x_{t-1}+w_{e_t,t},\qquad y_t=C_{e_t}x_t+v_{e_t,t}.
\]
The noises are centered Gaussian, independent of the initial Gaussian state and of one another, with the specified covariances. Counterfactual noises can be supplied independently for all edge-time pairs; only the chosen observation is received. The action is measurable with respect to past chosen edges, past observations, and independent controller randomization, and cannot inspect the current innovation before choosing its edge.

Let the initial posterior covariance be rational \(P_0\succeq0\). Define
\[
D_e(P)=A_ePA_e^\top+Q_e,\qquad
F_e(P)=\bigl(D_e(P)^{-1}+C_e^\top R_e^{-1}C_e\bigr)^{-1}.
\]
The stage cost is \(g_e(P)=\operatorname{tr}(W_eF_e(P))+c_e\), where \(P\) is the previous posterior covariance. For a feasible edge word \(w=e_1\cdots e_k\), put \(F_w=F_{e_k}\circ\cdots\circ F_{e_1}\).

The computational promise is an explicitly supplied rational certificate \(S\succ0\) and rational \(0<\alpha\le1\) such that
\[
P_0\preceq S,\qquad A_eSA_e^\top+Q_e\preceq S,\qquad Q_e\succeq\alpha S\quad(e\in\mathcal E).
\tag{1.1}
\]
All matrix dimensions, graph size, and rational data bit lengths may vary. No lower bound on any measurement noise eigenvalue, upper bound on sensor precision, observability assumption, positive lower bound on the optimum, or Euclidean condition-number bound on \(S\) is imposed. Every scalar or multivariate sensing option permitted by a shared resource constraint can be encoded as an edge. The fixed-dynamics scheduling model is the special case \(A_e=A\), \(Q_e=Q\).

We compare with the entire nonanticipating observation-history randomized policy class. For rational \(0<\beta<1\), let \(V_\beta\) be the infimum of \(\mathbb E\sum_{t\ge1}\beta^{t-1}g_{e_t}(P_{t-1})\). Let \(V_{\rm av}\) be the infimum of \(\limsup_{T\to\infty}T^{-1}\mathbb E\sum_{t=1}^Tg_{e_t}(P_{t-1})\). Costs are bounded under (1.1), so all discounted objectives are finite and all average objectives are bounded. An absent observation can be represented by \(C_e=0\) with any positive definite \(R_e\).

The covariance recursion remains valid for observation-dependent choices. Induct on the complete observed history, including independent controller randomization. The conditional state is Gaussian; the next edge is known before the new noises are sampled, so Gaussian prediction and conditioning give the displayed Riccati update. The resulting covariance depends only on the realized edge word. Conditioning merely on the event that an adaptive controller selected that word need not leave a Gaussian law; no such assertion is used. In the bit-complexity argument, a fixed word defines a separate, externally prescribed Gaussian experiment with the same algebraic Riccati covariance.

## 2. Sharp uniform endpoint forgetting

For \(J\succeq0\), set \(G_J(Y)=(Y^{-1}+J)^{-1}\) for \(Y\succ0\). Matrix inversion reverses positive definite order, so \(G_J\) is order preserving. Moreover, for \(0< q\le1\),
\[
G_J(qY)=q(Y^{-1}+qJ)^{-1}\succeq q(Y^{-1}+J)^{-1}=qG_J(Y).
\tag{2.1}
\]
This is the only measurement-map estimate needed. Its constant is independent of \(J=C_e^\top R_e^{-1}C_e\).

**Lemma 2.1 (sharp common-word sandwich).** Set \(\rho=1-\alpha\). For every feasible or infeasible edge word \(w\) of length \(k\ge1\),
\[
(1-\rho^k)F_w(S)\preceq F_w(0)\preceq F_w(P)\preceq F_w(S)\preceq S
\quad(0\preceq P\preceq S).
\tag{2.2}
\]

**Proof.** Order preservation and \(F_e(S)\preceq D_e(S)\preceq S\) give the ordinary sandwich and invariance. To obtain the multiplicative part, start the two trajectories at \(L_0=0\) and \(U_0=S\). Suppose \(L_j\succeq q_jU_j\), where \(q_j=1-\rho^j\), and both trajectories are in \([0,S]\). For the next edge \(e\),
\[
D_e(L_j)\succeq q_jD_e(U_j)+(1-q_j)Q_e.
\]
Since \(D_e(U_j)\preceq S\) and \(Q_e\succeq\alpha S\), this is at least
\[
\bigl(q_j+\alpha(1-q_j)\bigr)D_e(U_j)=q_{j+1}D_e(U_j).
\]
Apply monotonicity and (2.1). The induction begins with \(q_0=0\); its first prediction has coefficient \(q_1=\alpha>0\), so every inverse used in (2.1) is legitimate. This proves (2.2). \(\square\)

For a nonnegative charge and PSD weight, (2.2) implies
\[
(1-\rho^k)\{\operatorname{tr}(W F_w(S))+c\}
\le\operatorname{tr}(W F_w(0))+c
\le\operatorname{tr}(W F_w(S))+c.
\tag{2.3}
\]
In particular, zero edge costs and zero optimum values cause no division or exception.

**Sharpness of the covariance envelope.** In one dimension take \(S=1\), \(A=\sqrt\rho\), \(Q=1-\rho\), and an uninformative sensor. Then \(F^k(S)=1\) and \(F^k(0)=1-\rho^k\), so (2.2) is equality. If rational matrices are required, choose any rational \(A\in[0,1)\) and set \(\rho=A^2\), \(\alpha=1-A^2\). Thus the ratio \((1-\rho^k)^{-1}\) cannot be improved uniformly for this endpoint construction. This is a sharpness statement for the common-word covariance envelope, not a lower bound on all possible optimization algorithms.

## 3. Finite resource graphs with covariance suffix costs

Fix a memory length \(r\ge0\). A suffix vertex records a legal directed path \(w\) of exactly \(r\) edges, including its final resource vertex. For \(r=0\), it records only the resource vertex. A chosen outgoing edge \(e\) appends to \(w\); the next suffix discards the oldest edge if necessary. Set
\[
\ell(w,e)=\operatorname{tr}\bigl(W_e F_{we}(0)\bigr)+c_e,\qquad
u(w,e)=\operatorname{tr}\bigl(W_e F_{we}(S)\bigr)+c_e.
\tag{3.1}
\]
The word \(we\) has \(r+1\) edges. Its stage weight is that of its last edge. Consequently,
\[
\ell(w,e)\le u(w,e)\le K_r\ell(w,e),\qquad
K_r=\frac1{1-\rho^{r+1}}.
\tag{3.2}
\]

For the actual discounted initial condition, also add the finite tree of legal prefixes of length less than \(r\), starting at \(v_0\). A prefix edge receives its exact actual stage cost from \(P_0\). A prefix of length \(r\) enters its corresponding suffix vertex. When \(r=0\), start immediately at resource vertex \(v_0\). Retain only graph vertices reachable from the initial vertex, and remove any vertex with no infinite feasible continuation. The lower and upper graphs have the same vertices and transitions, and identical exact costs on the initial tree.

For every actual action trajectory, its posterior at time \(t-r\) lies in \([0,S]\). At stages \(t+1\) after the initial tree, (2.2) therefore puts the actual stage cost between (3.1). This is a pathwise bound, valid for every realized observation-dependent randomized schedule. Conversely, every path in the finite graph specifies a legal actual schedule. There are no spurious resource sequences: the suffix transition explicitly preserves edge adjacency and the current resource vertex.

If \(n=|\mathcal V|\) and \(\Delta\) is the graph's maximum outgoing degree, the number of legal paths of length \(r\) is at most \(n\Delta^r\). The number of added prefix vertices is at most \(\sum_{j=0}^{r-1}\Delta^j\). Hence the expanded graph has at most
\[
N_r=n\Delta^r+\sum_{j=0}^{r-1}\Delta^j
\tag{3.3}
\]
vertices and at most \(\Delta N_r\) edges. For \(\Delta=1\), the displayed sum is \(r\); for \(r=0\), it is empty. A globally unbounded sensing menu is allowed: the relevant branching parameter is the number of locally feasible outgoing choices, not the total number of sensors or edges in the input.

## 4. Uniform discounted relative approximation

**Theorem 4.1.** For every rational \(0<\epsilon\le1\), choose the least integer \(r\ge0\) satisfying
\[
\rho^{r+1}\le\frac\epsilon{1+\epsilon}.
\tag{4.1}
\]
Then one can compute rational numbers \(L_\beta,U_\beta\) and a deterministic finite-memory resource policy \(\pi_\beta\) such that
\[
L_\beta\le V_\beta\le J_\beta(\pi_\beta)\le U_\beta
\le(1+\epsilon)L_\beta.
\tag{4.2}
\]
The policy is returned as a finite directed controller. Its actual covariance value need not be rational; \(U_\beta\) is an exact rational upper certificate, not a claim that an algebraic Riccati limit was evaluated exactly.

**Proof.** Solve the finite discounted deterministic control problem on the lower graph, obtaining \(L_\beta\), and on the upper graph, obtaining \(U_\beta\) and an optimal stationary graph policy. Lift the latter through the prefix/suffix construction to obtain \(\pi_\beta\). The pathwise bounds give the first three inequalities in (4.2), including for history-dependent randomized actual policies. For the last inequality, take an optimal lower-graph policy. By (3.2) and equality of prefix costs, its upper-graph cost is at most \(K_r\) times its lower-graph cost. Minimize on the upper graph and use (4.1). Finite discounted control admits a stationary optimal deterministic graph policy; alternatively its value is obtained by a rational linear program, and any edge attaining the Bellman minimum supplies such a policy. \(\square\)

For completeness, the finite lower-graph value vector is the unique fixed point of \(Tz(v)=\min_{e:v\to v'}\{\ell_e+\beta z(v')\}\). It is the componentwise greatest vector satisfying \(z(v)\le\ell_e+\beta z(v')\) on every edge. Maximizing the sum of its coordinates subject to these rational inequalities therefore computes it. The upper graph is identical with \(u_e\). The contraction factor \(\beta\) establishes existence and identifies the LP optimum, but is not used as the running-time bound for iterative value approximation.

The same graph and endpoint bounds are valid for every \(\beta\in(0,1)\). The complexity below is polynomial in the binary encoding of \(\beta\), even when \(1-\beta\) is exponentially small. It has no iteration-count factor \((1-\beta)^{-1}\). The optimal returned policy may depend on \(\beta\); no common all-discount optimal policy is asserted.

## 5. Average cost and periodic controllers

**Theorem 5.1.** Under the same hypotheses and memory choice, one can compute rational numbers \(L_{\rm av},U_{\rm av}\) and a legal ultimately periodic edge sequence \(\pi_{\rm av}\) with
\[
L_{\rm av}\le V_{\rm av}\le J_{\rm av}(\pi_{\rm av})\le U_{\rm av}
\le(1+\epsilon)L_{\rm av}.
\tag{5.1}
\]
The initial transient and the period have lengths bounded by the explicit expanded graph size, up to the initial suffix construction. The graph need not be strongly connected.

**Proof.** Let \(L_{\rm av}\) and \(U_{\rm av}\) be the minimum cycle means over cycles reachable from the initial vertex in the lower and upper expanded graphs, respectively. There is at least one reachable cycle. A finite path with \(T\) edges can be decomposed into cycles and a cycle-free remainder of fewer than \(N_r\) edges. Since all costs are nonnegative and every encountered cycle has mean at least \(L_{\rm av}\), every lower-graph path satisfies
\[
\sum_{t=1}^T\ell_t\ge L_{\rm av}(T-N_r+1).
\]
The same lower bound, up to the displayed finite boundary, applies to actual pathwise costs. Taking expectation, dividing by \(T\), and taking a limsup proves \(V_{\rm av}\ge L_{\rm av}\); no interchange of expectation and an infinite-path limit is needed. A shortest legal graph path to a minimum-upper-mean cycle, followed by indefinite repetitions of that cycle, has actual limsup average cost at most \(U_{\rm av}\). Its finite initial transient disappears from the average. Finally, choose a minimum-lower-mean cycle. Its upper mean is at most \(K_r\) times its lower mean by (3.2). The minimum upper mean is no greater. This proves (5.1). \(\square\)

These claims concern actual covariance costs, not an average of independent reset experiments: the finite graph is only a bounding abstraction of the continuous covariance evolution. Its suffix weights are never substituted as equalities for the physical covariance.

**Extension to arbitrary finite initial covariance in the average problem.** The average-cost conclusion and the same synthesized eventual cycle apply to any rational \(P_0\succeq0\), without \(P_0\preceq S\). Choose \(\kappa\ge1\) with \(P_0\preceq\kappa S\). For any fixed edge word, compare its trajectory from \(P_0\) with its trajectory from zero. After one step their ratio is bounded by \(\gamma_1=\kappa/\alpha\), because \(D_e(P_0)\preceq\kappa S\preceq(\kappa/\alpha)Q_e\). The lower trajectory remains in \([0,S]\). If \(X\preceq\gamma Y\) with \(Y\preceq S\), then
\[
D_e(X)\preceq\gamma D_e(Y)-(\gamma-1)Q_e
\preceq[1+\rho(\gamma-1)]D_e(Y).
\]
Measurement subhomogeneity \(G_J(qY)\preceq qG_J(Y)\) for \(q\ge1\) preserves this bound. Therefore the ratio excess after \(t\ge1\) steps is at most \((\kappa/\alpha-1)\rho^{t-1}\). The weighted trace difference from the zero-start trajectory is bounded by this quantity times \(M=\max_e\operatorname{tr}(W_eS)\). Its sum over all time is finite, uniformly over the chosen edge sequence. Thus the finite-horizon expected average difference tends to zero uniformly over all policies and all graph paths. Applying the preceding lower and upper path bounds to the corresponding zero-start paths proves the extension. This argument does not extend the discounted FPTAS to arbitrary huge initial covariances with the same complexity promise.

## 6. Exact arithmetic and bit complexity

Let \(B\) be the total binary encoding length of the explicit graph, matrices, \(P_0,S,\alpha,\epsilon\), and (for the discounted problem) \(\beta\). Let \(p=\max_e p_e\). Positive definiteness and all rational PSD inequalities in (1.1) can be checked by exact rational symmetric elimination in polynomial bit time. This is verification of a supplied certificate; no polynomial-time method of finding a common certificate for every switched family is asserted.

Every word of length at most \(r+1\) has an exact rational covariance of polynomial bit length in \(B,d,p,r\). A direct way to see this, avoiding any assumption that naive nested fractions stay short, is to write the joint Gaussian vector consisting of the initial state, the process noises, and the purchased measurement noises along the fixed word. The corresponding state and observation vectors are rational linear transforms whose entries contain products of at most \(r+1\) explicitly given matrices. Their rational bit lengths are polynomial in \(B,d,p,r\). All required posterior covariances are Schur complements of joint covariance blocks of dimension polynomial in \((d+p)(r+1)\). Clearing denominators and using determinant/cofactor bounds gives polynomial bit lengths for those Schur complements, and exact rational elimination computes them in polynomial bit time. Strictly positive measurement noise ensures the observation covariance block is invertible. Ill conditioning can enlarge numerical magnitudes but only through the input bit length; it does not change these exact bit bounds.

Hence all graph weights can be constructed in
\[
\operatorname{poly}(B,d,p,r)\,\Delta N_r
\]
bit operations up to a polynomial factor for exact matrix elimination. A rational LP on \(N_r\) variables and at most \(\Delta N_r\) Bellman inequalities computes each discounted graph value in time polynomial in its full rational input size. Minimum mean cycles and shortest paths compute the average controller in polynomial time in the same graph size and weight bit length. A bound of the form
\[
\operatorname{poly}\bigl(B,d,p,r,n\Delta^r+\sum_{j< r}\Delta^j\bigr)
\tag{6.1}
\]
therefore applies to both objectives. The power in the unspecified polynomial is absolute, apart from invoking a standard polynomial-time rational LP algorithm. The approximation guarantee does not depend on floating-point solvers.

For \(0<\alpha<1\), the least window length satisfies
\[
r+1=\max\left\{1,\left\lceil\frac{\log((1+\epsilon)/\epsilon)}{-\log(1-\alpha)}\right\rceil\right\}.
\tag{6.2}
\]
Logarithms are only for analysis: successive exact rational multiplication of \(\rho\) finds the first integer satisfying (4.1). If \(\alpha=1\), all \(A_e=0\) by (1.1), the maps forget the preceding covariance in one step, and \(r=0\) gives an exact finite-graph reduction.

**FPTAS corollary.** Fix constants \(\alpha_0>0\) and an integer \(\Delta_0\). On all instances supplied with a valid certificate having \(\alpha\ge\alpha_0\) and resource maximum outdegree \(\Delta\le\Delta_0\), the preceding algorithms are deterministic FPTASs for both discounted and average cost, in the explicit matrix/graph binary input model. The dimensions and graph size may grow. This follows from
\[
\Delta^r\le \left(\frac{1+\epsilon}{\epsilon}\right)^{\log\Delta_0/[-\log(1-\alpha_0)]}
\]
when \(\Delta_0>1\), with the straightforward \(\Delta_0=1\) bound. The exponent is fixed by the promised class and is independent of dimension, graph size, noise precision, charges, and discount. For variable \(\alpha\) or variable \(\Delta\), retain (6.1)–(6.2); do not call the resulting bound an FPTAS uniformly in those parameters. A fixed rational lower refresh bound can be used directly, avoiding the need to compute an algebraic optimal refresh eigenvalue.

# Part II. Coordinate-invariant certification and initialization

## C3. The best passive-invariant refresh certificate

For constant A,Q with Q positive definite and A Schur stable, let Sigma be the unique positive definite solution

\[
\Sigma=A\Sigma A^T+Q. \tag{C4}
\]

Assume P_0<=Sigma. Among all positive definite S satisfying AS A^T+Q<=S, the largest possible alpha in Q>=alpha S is

\[
\alpha_*=\lambda_{\min}(\Sigma^{-1/2}Q\Sigma^{-1/2})
=1-\|\Sigma^{-1/2}A\Sigma^{1/2}\|_2^2
=\frac1{\lambda_{\max}(Q^{-1/2}\Sigma Q^{-1/2})}. \tag{C5}
\]

Proof. Iteration of the invariant-upper-bound inequality gives S>=sum_{j=0}^{n-1}A^jQ(A^T)^j, whose limit is Sigma. Thus Q>=alpha S implies Q>=alpha Sigma. Conversely Sigma itself is a valid upper bound, and the largest alpha in that last inequality is exactly its smallest generalized eigenvalue. The middle identity follows from (C4); the reciprocal identity follows from the Rayleigh quotients for Q and Sigma. Strict positivity follows from Q>0, and alpha_*<=1 follows from Q<=Sigma.

Under an arbitrary invertible coordinate transformation x'=Tx, both Q and Sigma transform by congruence. The condition Q>=alpha Sigma is invariant. Hence alpha_* is coordinate invariant, even though a Euclidean matrix norm bound or a coordinate condition number need not be. For rational input, Sigma is computable by the nonsingular rational d^2-dimensional Stein linear system. Exact elimination has polynomial bit complexity by determinant bounds. For any proposed rational alpha_0, the certificate Q-alpha_0 Sigma>=0 is verifiable by exact rational positive semidefiniteness testing in polynomial bit time. No square-root or eigenvalue oracle is needed by the scheduling algorithm.

Example. If A=aU with U orthogonal, Q=qI, and |a|<1, then Sigma=q/(1-a^2)I and alpha_*=1-a^2. This includes stable rotation models. Suitable invertible changes of coordinates can make a nonscalar example highly nonnormal or poorly scaled while preserving alpha_*. Conversely Schur stability alone gives no fixed positive lower bound on alpha_*.

## C4. Average cost does not require bounded initialization

Keep the common certificate of Part I, equation (1.1), and allow any finite initial covariance P_0>=0. Choose a finite c>=1 with P_0<=cS. For a fixed arbitrary admissible action sequence, let X_t=F_{e_t}...F_{e_1}(P_0) and U_t=F_{e_t}...F_{e_1}(S). Then

\[
(1-\rho^t)U_t\preceq X_t
\preceq[1+(c-1)\rho^t]U_t. \tag{C6}
\]

The lower bound follows from the endpoint lemma in Part I and monotonicity. For the upper bound, if V<=kU with U<=S and k>=1, then the predicted covariance of V is at most kY-(k-1)Q <=[1+rho(k-1)]Y, where Y=A_eUA_e^T+Q_e<=S. For k'>=1, G_e(k'Y)<=k'G_e(Y). This gives the recursion k_t-1=rho(k_{t-1}-1), proving (C6).

For finitely many action labels and nonnegative fixed costs as in Part I, Section 1, let M=max_e tr(W_e S). The absolute difference of the two stage costs is at most max(1,c-1)M rho^t. Its sum over all t is finite, at most max(1,c-1)M/alpha. Thus their limsup and liminf Cesaro costs coincide along every action sequence, uniformly in the sequence. The same bounded-difference argument holds under independently randomized or observation-history policies after identifying each realized feasible action path. In particular every average-cost optimization and near-optimal periodic schedule established from S has exactly the same average guarantee from every finite P_0. This does not extend the discounted initial-state guarantee beyond its explicit P_0<=S assumption.

# Part III. Observed finite-mode randomness

## Precise additional model

Let the finite observable resource mode be \(s\in\mathcal S\), with designated \(s_0\). At mode \(s\), the controller chooses one of finitely many actions \(a\in\mathcal A(s)\). A finite outcome \(o\) is then sampled with known rational probability \(p(o\mid s,a)\). Conditional on the entire past and the chosen \((s,a)\), this outcome is independent of the pre-transition Gaussian state x_{t-1}, all already generated Gaussian primitive variables, and the fresh process/measurement noises; no independence from the resulting outcome-dependent x_t is asserted. It is revealed before the next decision. The next resource mode is the specified \(\tau(s,a,o)\).

For the realized edge \(e=(s,a,o)\), the plant has matrices \(A_e,Q_e,C_e,R_e\), stage weight \(W_e\), and charge \(c_e\), with the common rational certificate
\[
A_eSA_e^\top+Q_e\preceq S,\qquad Q_e\succeq\alpha S.
\]
The Gaussian update and timing are as in Part I. It is harmless for some edges to have \(C_e=0\): these represent an observed packet loss or unavailable observation. A known Markov communication channel is represented by including its observable state in \(s\). State-dependent packet loss, an unobserved mode, observation-dependent stopping of a packet, and dependence of the outcome kernel on the unobserved Gaussian state are outside this model.

Let \(b=\max_s\sum_{a\in\mathcal A(s)}|\operatorname{supp}p(\cdot\mid s,a)|\). This counts action-and-outcome branches, not just the controller's choices. For fixed positive refresh lower bound \(\alpha_0\) and fixed \(b\), the expanded prefix/suffix model has polynomial size in the input and \(1/\epsilon\).

## Transfer theorem

Use the same memory \(r\) as in (4.1) of Part I, recording the last \(r\) realized edges and current mode. Add the exact prefix tree for the first \(r\) steps when the discounted initial covariance obeys \(P_0\preceq S\). Each graph action now has the exact probabilities \(p(o\mid s,a)\) to its next suffix states. The expected lower/upper one-stage costs are the probability-weighted sums of the realized-edge costs (3.1). Pointwise matrix sandwiching gives, on every outcome and every sample path,
\[
\ell_e\le g_e\le u_e\le(1+\epsilon)\ell_e.
\]
The expected graph costs therefore satisfy the same inequalities, including when costs vanish.

Let \(L_\beta,U_\beta\) be the lower/upper finite-MDP optimal discounted values. A finite-MDP policy optimized for the upper costs lifts to a feasible physical controller, requiring the resource mode and finite edge memory but no use of continuous observation values. It satisfies
\[
L_\beta\le V_\beta\le J_\beta(\pi_\beta)\le U_\beta\le(1+\epsilon)L_\beta.
\]
The same statement holds for expected limsup Cesàro average costs when \(L_{\rm av},U_{\rm av}\) are the corresponding finite-MDP optimal values. All finite-state and action sets are explicit. Finite rational MDPs with discounted or average reward admit optimal stationary deterministic policies and are solvable in polynomial time in their explicit rational description. This standard finite-MDP algorithmic fact is an external input, with primary sources [N9--N10]. The solver must cover general multichain models and the designated initial state; no irreducibility or uniform mixing promise has been supplied. One must not replace the stochastic average problem by a minimum mean cycle calculation: that calculation applies only to deterministic transitions.

**Proof of comparison with the full physical policy class.** Condition on a finite history of resource modes, chosen actions, and outcomes. A physical policy may also have used continuous observations, so its next action can induce an arbitrary randomized distribution conditional on this coarser history. Nevertheless, conditional on its chosen action, the next outcome still has the specified kernel, by the outcome-independence assumption. The physical policy therefore induces a legitimate history-dependent randomized policy on the finite prefix/suffix MDP. Its pathwise covariance costs dominate the lower-MDP costs, so its discounted or expected limsup average cost is at least the lower-MDP optimum. Conversely a graph policy lifts directly to the physical model and inherits the upper bound. Finally, applying the upper/lower stagewise multiplicative inequality to an optimal lower-MDP policy bounds the upper optimum by the same factor. No total-variation approximation of the observation process, restriction of physical policies to memory policies, or optimality of open-loop schedules is assumed.

All exact-arithmetic estimates from Part I remain valid: each suffix consists of one fixed realized-edge word, so its covariance is computed by the same polynomial-bit Gaussian Schur complement. The finite graph size is at most
\[
|\mathcal S|b^r+\sum_{j=0}^{r-1}b^j.
\]
All outcome probabilities are rational input data. The discounted LP is polynomial in their bit lengths and that of \(\beta\), and the average finite-MDP solver is polynomial in its explicit size. Thus fixed \(\alpha_0,b\) yield the same relative FPTAS conclusion. Arbitrarily small positive outcome probabilities are allowed in the bit model; the theorem does not promise polynomial mixing time, small Monte Carlo sample complexity, or a practically short trajectory for validating a rare-outcome policy by simulation.

For average cost, arbitrary finite \(P_0\succeq0\) is allowed by the uniform summable initialization comparison in Part II, applied to each realized edge word. The finite controller follows random outcomes and need not produce a periodic edge sequence. Deterministic ultimate periodicity must remain confined to the deterministic-resource theorem.

# Part IV. Normalized hardness of temporal sensor choice

## 1. The quantitative negative boundary

At time t>=1, the state satisfies x_t=A x_{t-1}+w_t. Its initial covariance is P, process noise is Q, and there are two fixed scalar sensors C_+ and C_- with independent noise variance R=1. At most one sensor is used at each time. Observation charges are zero. The objective is

$$
J_\beta(\pi)=\mathbb E\sum_{t\ge1}\beta^{t-1}\operatorname{tr}P_t,
\qquad V_\beta=\inf_\pi J_\beta(\pi),
$$

where P_t is the posterior covariance. Decisions are made before the current observation, and the policy class includes all observation-history dependent randomized policies. Conditional on the *complete available history* before each observation and on its chosen action, Gaussian prediction and conditioning give the Riccati covariance indexed by that realized action prefix. Independent private randomization does not change this induction. It is not necessary, and would generally be incorrect, to assert Gaussianity after conditioning on an adaptive action word alone. Thus each realized trajectory's covariance cost equals the deterministic Riccati cost of its action sequence, and taking expectations cannot improve on the infimum over deterministic sequences. With zero charges, a skipped observation in a deterministic sequence can always be replaced by either sensor without increasing any later covariance. We may consequently restrict to one of the two sensors at every time.

**Theorem H1 (an inverse-polynomial approximation gap with controlled covariance scales).** Unless \(\mathrm P=\mathrm{NP}\), there is no value FPTAS, uniform over the rational discount, for this problem even on the following class:

1. A is invertible and a strict Euclidean contraction; hence no power of A has transient amplification in Euclidean norm.
2. Q=I, R=1, and I <= P <= 2I.
3. The two fixed sensor rows satisfy 1 <= ||C_j||_2 <= 2, and each pair (A,C_j) is observable.
4. A rational common invariant envelope S=sI is supplied and satisfies P<=S and A S A^T+I<=S.
5. Writing alpha=1/s, the supplied certificate is Q=alpha S. Both alpha^{-1} and (1-beta)^{-1} are polynomial in the reduction size.

More precisely, a polynomial-time reduction from Exact Cover by 3-Sets produces a rational threshold K and a rational g_*>0, with g_*^{-1} polynomial in the combinatorial input size, such that YES instances have V_beta <= K-g_* and NO instances have V_beta >= K+g_*. A rational polynomial upper bound U>=V_beta is supplied too. Thus a relative error epsilon with epsilon^{-1} polynomial in the reduction size already distinguishes the instances.

This theorem allows alpha to approach zero. It does not contradict a relative FPTAS for every fixed alpha>0 and fixed branching degree, uniform over beta. Instead, it prevents extending such a guarantee to one algorithm polynomial also in alpha^{-1}, unless \(\mathrm P=\mathrm{NP}\). The theorem does not bound an observability Gramian away from singularity, does not use passive stationary initialization, and makes no average-cost hardness claim.

**Theorem H2 (exact decisions at fixed quantitative contraction).** Fix beta=1/2 and replace the shift factor below by rho=1/2. Exact value-threshold decisions remain NP-hard with Q=I, R=1, I<=P<=2I, ||A||<=3/4, two sensor norms between 1 and 2, invertibility and individual observability. One may supply S=(16/7)I and alpha=7/16. The separating gap now need only be 2^{-poly(input length)}, so this conclusion is compatible with a value FPTAS on this fixed-alpha class.

The proofs use the same cancellation construction. The quantitative choices below establish H1 first; Section 8 explains H2.

## 2. A noisy vector-sign experiment

Take an X3C instance with universe size m=3k and h sets, each of size three. Let a_i in {0,1}^m be the incidence column of set i. Cases with an uncovered element, h=0, or another immediately recognized trivial outcome can be mapped to fixed YES/NO instances; hence assume h>=1 and every element occurs. In particular m<=3h. Define

$$
n=h+m,\qquad b=2\mathbf1_m-\sum_{i=1}^h a_i.
\tag{H.1}
$$

There is an exact cover if and only if signs sigma_i in {-1,+1} satisfy

$$
\sum_i\sigma_i a_i=b.
\tag{H.2}
$$

Indeed the sets with sigma_i=+1 then cover each element exactly once. Every nonzero residual b-sum_i sigma_i a_i is an integer vector (in fact an even integer vector), and so has squared norm at least one. We will use only this weaker bound.

Let X_1,...,X_h and Y_1,...,Y_m be independent standard Gaussians, collected as Z=(X,Y). At time i, one chooses the scalar observation

$$
\widehat y_i=X_i+\sigma_i a_i^T Y+\varepsilon_i,
\qquad \operatorname{Var}(\varepsilon_i)=\lambda_i>0,
\tag{H.3}
$$

with mutually independent noises. Put d_i=1+lambda_i and

$$
u=(d_1,\ldots,d_h,b_1,\ldots,b_m)^T,\quad
T=u^TZ,\quad
H=I_m+\sum_i\frac{a_i a_i^T}{d_i}.
\tag{H.4}
$$

**Lemma H3 (exact residual).** After all h observations,

$$
\operatorname{Var}(T\mid\widehat y_1,\ldots,\widehat y_h)
=B_0+\left(b-\sum_i\sigma_i a_i\right)^T
 H^{-1}\left(b-\sum_i\sigma_i a_i\right),\qquad
B_0=\sum_i d_i\lambda_i.
\tag{H.5}
$$

**Proof.** Marginalizing X_i in (H.3), the observation noise for Y has variance d_i, so its posterior precision is H, independent of the signs. Conditional on Y and the observations, the variables X_i have independent posterior variances lambda_i/d_i and means (hat y_i-sigma_i a_i^TY)/d_i. Thus the conditional mean of T is sum_i hat y_i+(b-sum_i sigma_i a_i)^TY, and its conditional variance is sum_i d_i lambda_i. The conditional variance formula gives (H.5). All covariance formulas remain exact for arbitrary signs. ∎

Since ||a_i||_2^2=3 and d_i>=1,

$$
I_m\preceq H\preceq(1+3h)I_m.
\tag{H.6}
$$

Consequently the second term in (H.5) is zero for an exact cover, and at least 1/(1+3h) for every sign choice in a NO instance.

## 3. A contraction realization with unit process and sensor noise

Set

$$
\rho=\beta=1-\frac1{4(h+2)},\qquad
\kappa=\frac1{4(h+1)}.
\tag{H.7}
$$

Let J_l be the l-by-l shift with J_l e_r=e_{r-1} for r=1,...,l-1 and J_l e_0=0. Its operator norm is one when l>=2. Use the following independent coordinate blocks, whose initial latent parts may be correlated through the common Z:

* two observation blocks of length h+1, denoted + and -;
* one target block of length h+2;
* one complement block of length h+1 for every pair 1<=p< q<=n.

The number of blocks and state dimension are

$$
q_b=3+\binom n2,\qquad
D=2(h+1)+(h+2)+\binom n2(h+1)=O(h^3).
\tag{H.8}
$$

On each block, the ideal transition A^0 is rho J_l. Let Q=I_D. Let the ideal sensor C_+^0 read the head coordinate e_0 of the + block, and let C_-^0 read the - head, each with coefficient one and independent measurement noise of variance one.

Write x_0=LZ+E_0, where E_0 is independent standard Gaussian in R^D. Thus P=I_D+LL^T. Initially the latent row at coordinate i of the +/- observation block is

$$
\kappa(e_i^T\pm a_i^T),\qquad 1\le i\le h,
\tag{H.9}
$$

and the head row is zero. Here e_i is a coordinate in the X part, and a_i is in the Y part. At time i, the head observation has latent part

$$
\rho^i\kappa(X_i\pm a_i^TY).
\tag{H.10}
$$

Its independent noise has variance

$$
\tau_i=1+\rho^{2i}+\sum_{r=0}^{i-1}\rho^{2r}.
\tag{H.11}
$$

The first term is measurement noise, the second comes from E_0 at coordinate i, and the sum comes from process noise along that delay line. Different sensor-time pairs use disjoint coordinates of E_0 and disjoint process-noise coordinates. Hence these effective noises are mutually independent. In particular, choosing only one head at each time gives exactly (H.3) after dividing (H.10) by rho^i kappa, with

$$
\lambda_i=\frac{\tau_i}{\rho^{2i}\kappa^2},\qquad d_i=1+\lambda_i.
\tag{H.12}
$$

These choices now specify u in (H.4). Define

$$
U_0=32(h+2)(h+1)^2,\qquad
\zeta=\frac1{4nU_0},\qquad
v_{pq}=u_p e_p-u_q e_q.
\tag{H.13}
$$

The target block has only one initial nonzero latent row, namely zeta u^T at coordinate h+1. Complement block (p,q) has only zeta v_{pq}^T at coordinate h. This completes L.

The elementary identity

$$
uu^T+\sum_{p< q}v_{pq}v_{pq}^T
=n\operatorname{diag}(u_1^2,\ldots,u_n^2)
\tag{H.14}
$$

will make every intermediate trace independent of the sign choices.

**Lemma H4 (scale bounds).** All these matrices are rational and computable with polynomial bit complexity. They satisfy Q=I_D, R=1, ||A^0||_2=rho<1, ||C_j^0||_2=1, and

$$
I_D\preceq P\preceq 2I_D.
\tag{H.15}
$$

Moreover zeta^{-1} is polynomial in h, and rho^{h+1}>=3/4 and beta^h>=3/4.

**Proof.** Bernoulli's inequality gives rho^{h+1}>=1-(h+1)/(4(h+2))>3/4. The same bound holds for beta^h. We have tau_i<=i+2<=h+2, and hence

$$
d_i\le 1+\frac{16}9\,16(h+1)^2(h+2)\le U_0.
\tag{H.16}
$$

Also |b_j|<=h+2<=U_0. Summing squared latent row norms, the observation blocks contribute 8h kappa^2<=1/8. By (H.14), target and complement blocks contribute zeta^2 n||u||_2^2<=zeta^2 n^2 U_0^2=1/16. Thus ||L||_2^2<=||L||_F^2<=3/16<1, proving (H.15). Rational powers rho^i use O(i log h) bits, and all displayed sums, products and Gram matrices have polynomial dimensions and encoding lengths. ∎

## 4. Exact cancellation of the intermediate trace costs

Let L_t=(A^0)^t L be the latent coefficient matrix at time t, and let W_t=L_t^T L_t. For 1<=t<=h, the initial latent contribution from both observation pipelines is

$$
2\rho^{2t}\kappa^2\sum_{i=t}^h
\begin{pmatrix}e_i e_i^T&0\\0&a_i a_i^T\end{pmatrix}.
\tag{H.17}
$$

The target and all complements are still present and contribute rho^{2t} zeta^2 n diag(u_j^2). Therefore W_t is invariant under every sign change of the X coordinates, leaving Y unchanged.

At time h+1 all observation and complement latent parts have exited their chains, and the sole latent row is rho^{h+1} zeta u^T at the target head. From time h+2 onward no initial latent part survives.

We must account for current-state process noise as well as latent uncertainty; treating an observed head as an external noisy observation without this correction would be insufficient.

Write x_t=L_t Z+E_t. Before conditioning, E_t has a diagonal covariance S_t and is independent of Z. Every past observation-head noise has exited the state by the next step, so E_t is also independent of all observation noises before t. The variance at either observation head at time t is the same number

$$
s_t=\rho^{2t}\mathbf1_{\{t\le h\}}+
\sum_{r=0}^{\min(t-1,h)}\rho^{2r}.
\tag{H.18}
$$

For t<=h this is tau_t-1. Let e denote the head currently selected, let r_t=e^TL_t be its latent row, and put c_t=s_t/(s_t+1). The current observation noise is eta_t=e^TE_t+v_t with variance s_t+1. Decompose

$$
E_t=c_t e\,\eta_t+E'_t.
\tag{H.19}
$$

Then E'_t is independent of Z and of all observations through time t, and its covariance is S_t-[s_t^2/(s_t+1)]ee^T. Independence of future observations is neither asserted nor needed. Since y_t=r_t Z+eta_t, conditioning on the complete observation history through t gives the exact trace identity

$$
\operatorname{tr}P_t=
\operatorname{tr}S_t-\frac{s_t^2}{s_t+1}
 +\operatorname{tr}\left(\left[W_t+(c_t^2-2c_t)r_t^Tr_t\right]K_t\right),
\tag{H.20}
$$

where K_t=Cov(Z|y_1,...,y_t). The cross term uses e^TL_t=r_t.

For a selected sign prefix sigma_1,...,sigma_t, let D_sigma flip X_i by sigma_i for i<=t and leave all other coordinates unchanged. Multiplying each chosen observation by sigma_i transforms its row into the all-plus row applied to D_sigma Z, without changing its noise law. Since Z is standard normal,

$$
K_t^{\sigma}=D_\sigma K_t^+D_\sigma,
\qquad
r_t^{\sigma}=\sigma_t r_t^+D_\sigma.
\tag{H.21}
$$

The independent noise of an unselected sensor plays no role in this conditioning; the selected effective noises have the same independent variances for every prefix. The invariant W_t and (H.20) imply that tr P_t is identical for every sign prefix whenever 1<=t<=h.

At t=h+1 the observation rows have r_t=0. By (H.5), the trace is a common noise term plus

$$
\rho^{2(h+1)}\zeta^2
\left[B_0+\left(b-\sum_i\sigma_i a_i\right)^T
H^{-1}\left(b-\sum_i\sigma_i a_i\right)\right].
\tag{H.22}
$$

At later times the latent term vanishes. Past sensor noise has already exited its chain, so every later trace is independent of all choices. The two observation blocks have the same dimension and noise law, which makes the current selected-head noise reduction equal as well.

We have proved the following exact identity for every infinite binary schedule:

$$
J_\beta^0(\sigma)=B+
g\left(b-\sum_{i=1}^h\sigma_i a_i\right)^T
H^{-1}\left(b-\sum_{i=1}^h\sigma_i a_i\right),
\quad
g=\beta^h\rho^{2(h+1)}\zeta^2.
\tag{H.23}
$$

The same identity controls observation-history randomization by averaging the realized deterministic costs. B is independent of the schedule. It is an explicitly computable rational number: evaluate the all-plus schedule and subtract its displayed quadratic term. After time N=h+2, the ideal state-noise covariance has reached its time-independent value and every stage trace is constant, so the infinite sum is an exact rational finite sum plus a geometric tail. Alternatively the finite Gaussian conditioning formula computes each prefix covariance in polynomial bit time.

Define

$$
\delta=\frac{g}{1+3h}.
\tag{H.24}
$$

An exact-cover instance has ideal optimum B. A NO instance has ideal optimum at least B+delta. By Lemma H4,

$$
g\ge\frac{27}{64}\zeta^2,
\tag{H.25}
$$

so delta^{-1} is polynomial in h.

## 5. Uniform perturbation of every infinite schedule

We next obtain invertibility and individual observability without introducing transient growth or small Q/R. Let

$$
\bar\rho=1-\frac1{8(h+2)},\qquad
M=2+\frac1{1-\bar\rho^2},\qquad
\mathcal C=10^5Dq_bM^3(1-\beta)^{-5}.
\tag{H.26}
$$

Choose the positive rational

$$
\eta=\min\left\{\frac{1-\rho}{4q_b},\frac1{q_b},
\frac{\delta}{16\mathcal C}\right\}.
\tag{H.27}
$$

Enumerate the coordinate blocks by j=1,...,q_b. Replace rho J_l in block j by rho J_l+j eta I_l. Let C_+ have coefficient one at its own head and eta at every other block head; define C_- similarly. Keep Q=I_D, R=1 and P unchanged.

The perturbations satisfy

$$
\|A-A^0\|_2\le q_b\eta,\quad
\|C_j-C_j^0\|_2\le q_b\eta,\quad
\|A\|_2\le\rho+q_b\eta<\bar\rho,\quad
1\le\|C_j\|_2\le2.
\tag{H.28}
$$

Each block has its own distinct positive eigenvalue j eta and consists of one Jordan block with a nonzero superdiagonal. Its eigenspace is the head coordinate. Both sensor rows are nonzero at every block head. The eigenvector observability criterion therefore makes (A,C_j) observable. All eigenvalues are nonzero and smaller than one, giving invertibility and Schur stability.

**Lemma H5 (explicit uniform cost continuity).** For every deterministic infinite schedule,

$$
|J_\beta(\sigma)-J_\beta^0(\sigma)|\le\mathcal C\eta
\le\delta/16.
\tag{H.29}
$$

The bound is uniform over every deterministic choice of the two sensors at every time. Consequently it holds between the optimal values, each taken over its respective full randomized-history policy class. No continuity estimate for the cost of one fixed observation-adaptive policy applied to two different data laws is asserted.

**Proof.** For t>=1 and i,j<=t, let Gamma_{ij} be the unconditioned covariance of x_i and x_j. Both transitions have norm at most bar rho, Q=I and ||P||<=2, so ||Gamma_{ij}||<=M. Telescoping gives

$$
\|A^r-(A^0)^r\|_2\le r q_b\eta\bar\rho^{r-1}
\le r q_b\eta \quad(r\ge1).
\tag{H.30}
$$

Expanding Gamma_{ij}=A^iP(A^T)^j+sum_{l=0}^{min(i,j)-1}A^{i-1-l}(A^T)^{j-1-l} gives

$$
\|\Gamma_{ij}-\Gamma_{ij}^0\|_2
\le q_b\eta(4t+2t^2)\le6q_b\eta(t+1)^2.
\tag{H.31}
$$

For the t observations selected by a deterministic prefix, let E_t be the D-by-t cross covariance of x_t with these observations and F_t their covariance. The measurement noise contributes I_t, so F_t>=I_t in both models and both inverse norms are at most one. Column and entry bounds using (H.28)-(H.31) yield

$$
\begin{aligned}
\|E_t\|_2,\|E_t^0\|_2&\le2M\sqrt t,\\
\|E_t-E_t^0\|_2&\le\sqrt t\,q_b\eta[12(t+1)^2+M],\\
\|F_t-F_t^0\|_2&\le t q_b\eta[24(t+1)^2+3M].
\end{aligned}
\tag{H.32}
$$

For example one cross-covariance column changes by at most 2 DeltaGamma+M q_b eta. One observation-covariance entry changes by at most 4 DeltaGamma+3M q_b eta. The diagonal measurement-noise terms are unchanged. For scalar observations, a matrix with t columns of norm <=c has operator norm <=sqrt(t)c, and a t-by-t matrix whose entries have modulus <=c has operator norm <=tc.

The resolvent identity gives ||F_t^{-1}-(F_t^0)^{-1}||<=||F_t-F_t^0||. Applying this to the Schur complement P_t=Gamma_{tt}-E_t F_t^{-1}E_t^T gives

$$
\|P_t-P_t^0\|_2\le200q_b\eta M^3(t+1)^4.
\tag{H.33}
$$

Indeed the three contributions are bounded by 6q_b eta(t+1)^2, 4M t q_b eta[12(t+1)^2+M], and 4M^2t^2 q_b eta[24(t+1)^2+3M]; their sum is at most the right side because M>=1. Taking traces costs a factor D.

For t>=1, (t+1)^4<=16t^4<=384 binom(t+3,4), and therefore

$$
\sum_{t\ge1}\beta^{t-1}(t+1)^4\le384(1-\beta)^{-5}.
\tag{H.34}
$$

Thus the discounted trace difference is at most 76800 D q_b eta M^3(1-beta)^{-5}, less than mathcal C eta. All infinite costs converge uniformly under the common contraction bound, justifying the sum. Taking infima over the common set of deterministic sequences preserves the same uniform error. Apply the policy-reduction argument separately in each model to identify these infima with the full-policy optimal values; this does not couple the random action sequences generated by an adaptive policy under different models. ∎

## 6. Polynomial reduction and relative-approximation consequence

By (H.23)-(H.29), a YES instance has

$$
V_\beta\le B+\delta/16,
\tag{H.35}
$$

while a NO instance has

$$
V_\beta\ge B+15\delta/16.
\tag{H.36}
$$

The rational threshold K=B+delta/2 has a gap at least 7delta/16 on either side. One may therefore take g_*=delta/4 in H1.

All arithmetic quantities in (H.7)-(H.27) have polynomial encoding lengths and polynomial numerical magnitudes or inverse magnitudes. In particular n<=4h, D=O(h^3), q_b=O(h^2), U_0=O(h^3), zeta^{-1}=O(h^4), delta^{-1}=O(h^9), M=O(h), (1-beta)^{-1}=O(h), and mathcal C=O(h^{13}). The rational minimum in (H.27) is computable exactly; eta^{-1} is polynomial. No unquantified continuity choice appears in the reduction.

With the regular model, every posterior covariance is below its unconditional covariance and hence has norm at most M. Thus

$$
0< V_\beta\le U:=\frac{DM}{1-\beta},
\tag{H.37}
$$

where U is rational and polynomial in h. If a one-sided certified value FPTAS existed, ask for relative error epsilon=delta/(16U). It would return a feasible upper value at most V_beta+delta/16. This distinguishes (H.35) from (H.36), for example at K=B+delta/2, in polynomial time because epsilon^{-1} is polynomial. A two-sided relative approximation can be treated with an extra constant factor. The same argument applies to an algorithm returning an evaluable near-optimal schedule; more directly, in a YES instance a schedule whose total cost is below B+delta/2 must encode an exact cover in its first h choices, by comparison with its ideal cost and (H.23).

Finally set

$$
S=\frac1{1-\bar\rho^2}I_D,
\qquad\alpha=1-\bar\rho^2.
\tag{H.38}
$$

Since S>=2I_D, P<=S. Equation (H.28) gives A S A^T+I_D<=S, while Q=I_D=alpha S. Here alpha^{-1}=Theta(h) and (1-beta)^{-1}=Theta(h). The action graph has one resource state and exactly two actions. This establishes H1 and its role as the negative side of fixed-alpha, fixed-branching relative approximation.

The deterioration of alpha is intrinsic to these instances, not an artifact of supplying an unnecessarily large scalar envelope. For any positive definite matrix S' satisfying S'>=A S' A^T+I, iteration gives S'>=sum_{r=0}^h A^r(A^T)^r. In either observation block, the head row of A^r retains the coordinate-r term rho^r for r<=h; the nonnegative diagonal perturbation cannot cancel it. Hence

$$
e_0^TS'e_0\ge\sum_{r=0}^h\rho^{2r}
\ge\frac9{16}(h+1).
\tag{H.40}
$$

If I>=alpha' S' as well, then alpha'<=16/[9(h+1)]. Thus no other common-envelope certificate can give this family a fixed positive refresh constant.

## 7. Interpretation of the controlled assumptions

The conclusion eliminates three specific features of the earlier fixed-discount arbitrary-factor reduction: large Euclidean transient gain, vanishing process or measurement variances, and ill-conditioned initial covariance. It does not claim a constant-factor obstruction at a fixed discount under the present scale bounds. The hard approximation instances let both the noise-refresh parameter alpha and discount gap 1-beta decrease at inverse-polynomial rates. Their transition eigenvalues can remain very small after regularization, while their norm approaches one. This is a long-memory shift phenomenon, not amplification of a state vector.

The sensor rows have bounded norms but the individual observability Gramians may be badly conditioned. The initial covariance is deliberately correlated across delay blocks; it is not asserted to equal the passive stationary covariance. The result is for discounted filtering and cannot be promoted to an average-cost hardness assertion. The number of sensors stays two, so the hardness does not hide a combinatorial choice of exponentially many sensor subsets inside a single action.

## 8. Fixed-alpha exact hardness

For H2 use the same construction but rho=beta=1/2. Keep kappa=1/[4(h+1)], define tau_i and d_i exactly as in (H.11)-(H.12), and replace U_0 by the explicitly computed rational upper bound

$$
U_0'=1+\max\{\max_i d_i,\max_j |b_j|\}.
\tag{H.39}
$$

Use zeta=1/(4nU_0'). The Frobenius proof of P<=2I is unchanged. The quantities U_0' and zeta^{-1} may now be exponential in h, but their binary lengths remain polynomial. The ideal gap delta in (H.24) is positive rational of polynomial binary length, so delta>=2^{-poly(input length)}.

Take bar rho=3/4, M=2+1/(1-bar rho^2), and mathcal C as in (H.26). Use eta=min{1/(4q_b),1/q_b,delta/(16 mathcal C)}. This makes ||A||<=rho+1/4<=3/4, all sensor norm and regularity promises remain valid, and the same cost-continuity proof gives (H.35)-(H.36). Thus an exact threshold oracle distinguishes X3C.

The common certificate is S=(16/7)I_D and alpha=7/16. The gap is not asserted inverse polynomial, so neither H1's FPTAS obstruction nor a fixed-accuracy hardness claim follows in this regime. This is precisely the distinction between exact optimization and the fixed-alpha approximation theorem.

# Part V. Diagnostics, interpretation and boundaries

## Reproducible finite diagnostics

The proofs above are general mathematical arguments. The following computations check small instances and implementation identities; they do not constitute a proof-assistant verification or an empirical validation of all inputs.

The exact-rational approximation diagnostic uses a two-dimensional rotation-contraction with three sensing choices, including a zero observation and measurement variance (10^{-6}), and a resource rule forbidding consecutive uses of one sensor. For relative tolerance (1/10), the chosen window has length three and the expanded graph has 12 vertices and 33 edges. The script checks 720 exact matrix inequalities, 33 scalar equalities demonstrating sharpness, exact Bellman certificates for three rational discounts, and a reachable minimum-mean-cycle certificate. It also checks the zero-cost case. The resulting rational bounds are displayed below as decimal summaries; the exact fractions are recorded with the executable calculation.

| Objective | Lower bound | Upper bound | Upper/lower ratio |
|---|---:|---:|---:|
| Discount (1/2) | 1.7327308313 | 1.7335634964 | 1.00048055 |
| Discount (99/100) | 85.778443619 | 85.861007203 | 1.00096252 |
| Discount (999999/1000000) | 857190.24667 | 858033.00232 | 1.00098316 |
| Average cost | 0.8571901865 | 0.8580329439 | 1.00098316 |

An independently written exact-rational diagnostic uses three-dimensional noncommuting dynamics, a nonorthogonal change of coordinates, different process covariances, measurement variance (10^{-8}), singular cost weights, and initialization outside the invariant envelope. Its 190 assertions check endpoint order, switching, the coordinate-invariant certificate and the average-cost initialization comparison. These are finite diagnostics distinct from the proof of the universal statements.

For Part IV, a direct full-state Riccati computation at 90-digit precision enumerates every sign word in one 40-dimensional YES instance and one 157-dimensional NO instance. All intermediate trace differences are zero at the working precision. The spread in the reconstructed common discounted baseline is below (1.1\times10^{-87}), and terminal latent-variance formula discrepancies are below (3.1\times10^{-89}). The program computes the physical covariance recursion and the latent residual separately. The infinite tail after latent coordinates leave the unperturbed nilpotent system is evaluated analytically. This diagnostic concerns the unperturbed cancellation identity; the general regularization, observability and inverse-polynomial gap rely on their explicit proofs in Part IV.

## Interpretation of the positive and negative results

The common certificate measures replenishment of covariance by process noise relative to an invariant upper envelope. The state dimension, resource graph size, matrix bit lengths, and discount are all inputs; the FPTAS statement fixes the lower refresh bound and local branching. Small measurement noise alone does not invalidate this guarantee. The sharp endpoint inequality directly controls relative trace costs and therefore avoids an additive-error division by a possibly vanishing optimum. Exact rational linear programming removes a value-iteration dependence on (1/(1-\beta)), while the deterministic average problem uses reachable cycle means.

The normalized hardness construction removes large transient gain, small process noise, small measurement noise and ill-conditioned initial covariance from the earlier lower bound. Its remaining source of difficulty is long effective covariance memory together with competing temporal observations and designed initial correlations. Both the noise-refresh fraction and the discount gap tend to zero at inverse-polynomial rates. The proof that every invariant certificate has a vanishing refresh fraction prevents a constant-refresh reparameterization of this instance family. The result rules out an FPTAS uniform also in the refresh parameter unless \(\mathrm P=\mathrm{NP}\); it does not establish a matching lower bound on the exponent in Part I.

At a fixed refresh fraction and fixed discount, the same construction yields only an exact-threshold lower bound with a potentially exponentially small separation. This is consistent with relative approximation in polynomial time. No necessary-and-sufficient classification of all tractable scheduling families follows. Failure of a common envelope or a large number of local branches is not itself a hardness certificate.

Several boundaries remain explicit. The discounted approximation assumes initialization below the supplied envelope; arbitrary finite initialization is covered only for average cost. The negative result uses a designed initial covariance and does not establish hardness from stationary initialization or a well-conditioned observability Gramian. Its approximation gap is discounted, not average-cost. Observed finite-mode outcomes must have the specified conditional independence; hidden modes and state-dependent losses require a different argument. The stochastic average controller is a finite-state policy and need not have periodic sample paths. The rational lower and upper certificates need not equal the physical infinite-horizon Riccati value, which may be irrational.

## References for Parts I–V

The following references support the specific comparisons and classical optimization inputs stated above. Supplements A and B retain their original local reference lists.

- **[N1]** M. P. Vitus, W. Zhang, A. Abate, J. Hu and C. J. Tomlin. “On efficient sensor scheduling for linear dynamical systems.” *Automatica* **48**(10), 2482–2493 (2012). DOI: [10.1016/j.automatica.2012.06.092](https://doi.org/10.1016/j.automatica.2012.06.092). [Author manuscript](https://www.cs.ox.ac.uk/people/alessandro.abate/publications/VZAHT12.pdf).
- **[N2]** L. Zhao, W. Zhang, J. Hu, A. Abate and C. J. Tomlin. “On the Optimal Solutions of the Infinite-Horizon Linear Sensor Scheduling Problem.” *IEEE Transactions on Automatic Control* **59**(10), 2825–2830 (2014). DOI: [10.1109/TAC.2014.2314222](https://doi.org/10.1109/TAC.2014.2314222). [Author manuscript](https://arxiv.org/pdf/1312.0157).
- **[N3]** Y. Mo, E. Garone and B. Sinopoli. “On infinite-horizon sensor scheduling.” *Systems & Control Letters* **67**, 65–70 (2014). DOI: [10.1016/j.sysconle.2014.02.002](https://doi.org/10.1016/j.sysconle.2014.02.002). [Author manuscript](https://yilinmo.github.io/public/papers/optimalisperiodic.pdf).
- **[N4]** H. Hmedi, J. Carroll and A. Arapostathis. “Optimal Sensor Scheduling Under Intermittent Observations Subject to Network Dynamics.” *IEEE Transactions on Automatic Control* **68**(3), 1399–1414 (2023; online 2022). DOI: [10.1109/TAC.2022.3151578](https://doi.org/10.1109/TAC.2022.3151578). [Author preprint](https://arxiv.org/pdf/1912.07107).
- **[N5]** M. Hibbard, K. Tuggle and T. Tanaka. “Point-Based Value Iteration and Approximately Optimal Dynamic Sensor Selection for Linear-Gaussian Processes.” *IEEE Control Systems Letters* **5**(6), 2192–2197 (2021). DOI: [10.1109/LCSYS.2020.3047729](https://doi.org/10.1109/LCSYS.2020.3047729). [Author preprint](https://arxiv.org/html/2012.12842v1). Technical comparison is based on this preprint; direct primary DOI metadata were not obtained in the present source check.
- **[N6]** A. D. Kara and S. Yüksel. “Near Optimality of Finite Memory Feedback Policies in Partially Observed Markov Decision Processes.” *Journal of Machine Learning Research* **23**(11), 1–46 (2022). [Publisher full text](https://jmlr.org/papers/volume23/20-1152/20-1152.pdf).
- **[N7]** Y. E. Demirci, A. D. Kara and S. Yüksel. “Average Cost Optimality of Partially Observed MDPs: Contraction of Nonlinear Filters and Existence of Optimal Solutions and Approximations.” *SIAM Journal on Control and Optimization* **62**(6), 2859–2883 (2024). DOI: [10.1137/24M1643736](https://doi.org/10.1137/24M1643736). [Author preprint](https://arxiv.org/pdf/2312.14111).
- **[N8]** L. Ye, N. Woodford, S. Roy and S. Sundaram. “On the Complexity and Approximability of Optimal Sensor Selection and Attack for Kalman Filtering.” *IEEE Transactions on Automatic Control* **66**(5), 2146–2161 (2021). DOI: [10.1109/TAC.2020.3007383](https://doi.org/10.1109/TAC.2020.3007383). [Author preprint](https://arxiv.org/pdf/2003.11951).
- **[N9]** C. H. Papadimitriou and J. N. Tsitsiklis. “The Complexity of Markov Decision Processes.” *Mathematics of Operations Research* **12**(3), 441–450 (1987). DOI: [10.1287/moor.12.3.441](https://doi.org/10.1287/moor.12.3.441). [Author paper](https://web.mit.edu/jnt/www/Papers/J016-87-mdp-complexity.pdf).
- **[N10]** A. Hordijk and L. C. M. Kallenberg. “Linear Programming and Markov Decision Chains.” *Management Science* **25**(4), 352–362 (1979). DOI: [10.1287/mnsc.25.4.352](https://doi.org/10.1287/mnsc.25.4.352). Publisher abstract checked; no unverified occupancy-measure extraction formula is asserted.
- **[N11]** D. Maity, D. Hartman and J. S. Baras. “Sensor scheduling for linear systems: A covariance tracking approach.” *Automatica* **136**, article 110078 (2022). DOI: [10.1016/j.automatica.2021.110078](https://doi.org/10.1016/j.automatica.2021.110078). [Author-hosted published paper](https://johnbaras.com/wp-content/uploads/2022/02/20-13-Pub-Version_1-s2.0-S0005109821006075-main.pdf).
- **[N12]** H. Zhang, R. Ayoub and S. Sundaram. “Sensor selection for Kalman filtering of linear dynamical systems: Complexity, limitations and greedy algorithms.” *Automatica* **78**, 202–210 (2017). DOI: [10.1016/j.automatica.2016.12.025](https://doi.org/10.1016/j.automatica.2016.12.025). [Author manuscript](https://engineering.purdue.edu/~sundara2/papers/journals/AutSensorSelection.pdf).
- **[N13]** S. Dutta, N. Wilde and S. L. Smith. “A Unified Approach to Optimally Solving Sensor Scheduling and Sensor Selection Problems in Kalman Filtering.” *62nd IEEE Conference on Decision and Control*, 1170–1176 (2023). DOI: [10.1109/CDC49753.2023.10383721](https://doi.org/10.1109/CDC49753.2023.10383721). [Published version in institutional repository](https://repository.tudelft.nl/file/File_0d6c5ed7-7b11-414a-b8ea-a65606b4f467).

# Supplement A. Complete preceding structural and single-sensor results

The following dated text is retained verbatim. Its local scope statements and unresolved questions concern its original models; the new common-envelope approximation results are in Parts I--III. The reference numbering R1--R19 is local to this supplement.

# Stable Kalman Observation Arms: Recurrent Non-Indexability and Discount-Dependent Computational Complexity

Research draft, 26 November 2026. The results have complete written arguments and exact arithmetic certificates. They have not been verified by a formal proof assistant or subjected to external peer review.

## Abstract

We study the price of activating one fixed scalar sensor in a stable linear Gaussian system with infinite discounted covariance-trace loss. For every fixed discount upper bound strictly below one, we give a deterministic fully polynomial-time approximation scheme for the optimal value at any rational initial covariance and nonnegative observation price. Dimension, numerical scales and the discount below that bound are encoded inputs. The algorithm returns an eventually passive schedule and its exact rational infinite-horizon cost, within a prescribed relative error of the unrestricted optimum. It separates a short enumerated decision horizon from a longer evaluation horizon, and converts additive to relative error by certifying necessary passive decisions. In contrast, when the encoded discount can approach one, deciding the optimal first action at price one is NP-hard even with a gap exceeding \(2/5\), two stable bidiagonal chains and one scalar sensor. The reduction uses a polynomial-bit Gaussian experiment realization that preserves both first-action envelopes uniformly over all real prices. On the structural side, an observable positive-noise two-dimensional contraction-rotation model has a strict passive-to-active reversal as price increases. One six-action suffix forces the reversal independently of earlier history within an absorbing covariance bound. From every finite initial covariance, the reversal region has positive lower occupation frequency under every nondegenerate iid observation rate. Exact integer and rational certificates prove the infinite-horizon comparisons. Existing scalar indexability gives the minimal failing dimension, and a separate realization establishes the sharp universal discount boundary \(1/2\), with its positive side credited to prior work. The recurrent example concerns specified feasible schedules, and the hardness instances use designed initial covariances. No average-cost or price-optimal endogenous-recurrence conclusion is asserted.

## 1. Question, contribution, and related work

The observation price in a relaxed sensing problem measures the scarcity of measurement opportunities. Indexability requires the set of covariance states at which passivity is optimal to expand as that price increases. Covariance monotonicity alone does not establish this property: one early measurement may substitute for several later measurements, and the preferred substitution can change with price.

Dance and Silander [R1, Section 5] identify multidimensional discrete-time Kalman indexability as a direction for further study. Their complete later treatment [R2] proves scalar threshold structure and indexability for the stated cost class and every discount, including stable scalar multipliers and the random-walk boundary. We preserve those positive results and give the opposite boundary in the smallest possible matrix dimension. The explicit two-dimensional model in Section 11 is a contraction times a rotation, is invertible and observable, and has strictly positive process and measurement noise. Starting at passive steady state, the action history \(101\) reaches a strict price reversal. The stronger six-letter certificate applies to an entire covariance interval and to all earlier histories within an absorbing bound. It produces a positive recurrent occupation frequency under every nondegenerate iid observation rate, as well as an explicit obstruction for a common price-monotone first-action rule evaluated under a common reference distribution.

The two-dimensional construction is distinct from the four-dimensional finite-prefix certificate of Sections 4–6. The latter supplies large rational margins, open-parameter persistence and observable higher-dimensional extensions. Its initialization limitation is explicitly proved in Section 10. The weighted-shift subclass in Section 7 has an exact finite-memory reduction and a different dimension boundary because of its additional diagonal-noise and observation restrictions.

The second main ingredient is the uniform experiment realization in Section 8. It preserves optimized Gaussian purchase-risk envelopes, rather than merely reproducing an uncontrolled output process. Its application proves that every \(\beta>1/2\) admits a regular Kalman counterexample, while the universal low-discount guarantee is credited to Akbarzadeh and Mahajan [R6]. This is a full-class discount boundary with dimension allowed to vary; it does not assert that dimension two suffices at every higher discount. Section 12 supplies explicit rational perturbation and tail bounds, upgrades the construction to polynomial binary length and deterministic polynomial compilation time, and avoids exponential enumeration in choosing precision. Section 13 then proves a constant-gap first-action hardness result for one fixed scalar sensor, an additive-value approximation obstruction and a value-FPTAS obstruction. The encoded discount approaches one along the reduction. Neither the hardness nor the general compilation is asserted to hold from passive steady-state initialization. Section 14 gives the complementary positive result: for any fixed \(\overline\beta<1\), the entire rational class with \(0\lt \beta\le\overline\beta\) and nonnegative price has a value FPTAS, without fixing dimension or bounding encoded covariance scales. A normalized first-action gap also admits polynomial-time decisions. Thus failure of indexability does not prevent efficient approximation at a fixed discount. The algorithm's polynomial degree depends on the fixed discount bound and is not claimed to be practically small.

The relevant control settings must be distinguished carefully. Le Ny, Feron and Dahleh [R3] study continuous-time Kalman scheduling with an average-cost criterion, scalar index analysis, and matrix relaxations with switching constructions. Their time model and admissible actions differ from ours. Recent radar scheduling [R4] distinguishes established scalar results from the general multidimensional issue, while real-state verification frameworks [R5] provide sufficient conditions that must still be verified for each model. The 2026 preprint records [arXiv:2607.22557](https://arxiv.org/abs/2607.22557) and [arXiv:2608.24167](https://arxiv.org/abs/2608.24167) remain unresolved search leads: their primary pages and full texts could not be obtained for this comparison, and the latter's indexed bibliographic metadata varies by reported version. We therefore make no technical comparison to those records, do not assert their current authorship or version, and do not exclude overlap with unseen results. The proofs below use only the identified established results, and no exhaustive global priority claim is made.

The Riccati formula, Gaussian conditioning, covariance order, Stein summation, finite graph Bellman enclosures, delay-chain realization, continuity and Vandermonde identities are established tools. Gaussian state-space realization [R10] and periodic-system lifting [R11] do not by themselves preserve optimized purchase-price envelopes, cumulative trace loss and an infinite controlled continuation. Our quantitative construction supplies those additional properties. The distinct operating-state and computational consequences proved here are assessed with their separate quantifiers; they are not combined into a claim of two-dimensional, fixed-discount or stationary-initialization computational hardness.

### 1.1 Operating-state and computational comparisons

The invariant distribution of a randomly observed Kalman filter is an established object. Kar, Sinopoli, and Moura [R12] prove existence, uniqueness, and attraction of the invariant law under iid observation arrivals, and identify its support as the closure of the finite Riccati-word orbit of the fully observed fixed point. For stable invertible dynamics, a change between prediction and posterior covariance conventions identifies this support with the closed finite-word orbit of the passive Lyapunov fixed point. This existing support theory identifies the natural operating state space; the explicit recurrence bound in Section 11 is proved directly by finite action words and does not require its general uniqueness theorem. The new structural ingredient is the uniform two-dimensional finite-word certificate: one observation suffix forces the strict reversal independently of the earlier covariance history within an absorbing bound. The resulting positive occupation frequency concerns iid observation schedules; it does not assert non-indexability for an average-cost objective or recurrence under a price-optimal policy.

The combinatorial starting point of the complexity argument is Exact Cover by 3-Sets, a standard NP-complete problem [R13]. Exact-cover incidence vectors have also been used to prove hardness of purchasing linear query answers: Li, Li, Miklau, and Suciu [R14, Theorem 3.23] encode the sets as linear queries and the target as the all-ones query. We do not claim this incidence construction as a new reduction principle. The additional steps needed here are a positive-noise Gaussian risk separation, a strict first-action promise gap, and a polynomial-bit transfer that preserves these comparisons in a stable, invertible, observable Kalman model with one fixed scalar sensor and positive process and observation noise. The discount factor belongs to the encoded input and approaches one along the reduction; the theorem does not establish hardness for a fixed discount factor.

Several neighboring sensor-selection problems already have strong complexity results. Ye et al. [R7] prove constant-factor inapproximability for design-time sensor-set selection with a steady-state covariance objective, even with stable dynamics and equal sensor costs. Their action selects a set of sensors that remains installed. The temporal decision to activate one fixed scalar sensor is different, and their theorem does not by itself supply the required simulation or first-action gap. Conversely, our additive-gap and first-action results do not strengthen their multiplicative inapproximability guarantee. Rosenthal, Noack, and Hanebeck [R15] study the closer single-sensor transmission problem over a finite horizon under communication constraints, using relaxation and randomized rounding. Their finite-horizon constrained formulation differs from the infinite discounted price problem considered here. Finite-horizon scheduling for batch estimation under per-time sensor limits has also been studied through complexity and approximation guarantees [R16]. These neighboring results motivate precise statements of the horizon, objective, action set, regularity assumptions, and numerical encoding; they do not justify an unrestricted claim that sensor-scheduling hardness itself is new.

### 1.2 Approximation guarantees and the two discount regimes

Hibbard, Tuggle and Tanaka [R17] already study discounted covariance-trace sensor selection and provide additive approximation bounds using a finite covariance mesh on a selected invariant trace-bounded domain. Their Theorems 1–2 are a direct antecedent. The pre-action trace convention is equivalent to ours after scaling the activation charge: at charge \(\beta\lambda\), that objective is \(\operatorname{tr}P+\beta J_\lambda\). Our guarantee is relative and polynomial in binary input length for one optional sensor and one specified initial covariance; it does not produce a policy table over the whole covariance domain. We make no claim that discounted approximation or covariance discretization is new.

Finite-horizon scheduling by exact and approximate pruning with error bounds is established in Vitus et al. [R19]. Reisinger and Tam [R18, Proposition 2.8] prove convergence of forced-inspection truncations for a discounted finite-state observation-cost model. These are precedents for approximate search and imposed-observation truncation. Section 14 supplies the additional separation of decision and evaluation horizons, the relative-error conversion for arbitrarily small values, and a rational Gaussian-conditioning bound on exact trajectory arithmetic. Its constants deteriorate as the discount bound tends to one, consistently with Section 13. The examined literature does not supply the same theorem, but the search is not an exhaustive priority certificate.

| Result | Discount quantifier | Dimension and initial state | Guarantee |
|---|---|---|---|
| Established universal indexability [R6], recalled in Section 9 | Every \(\beta\le1/2\) | Every dimension and covariance | Nested passive sets |
| Sharp failure, Section 9 | Each \(\beta>1/2\) | Dimension may vary; constructed covariance | Regular non-indexable model |
| Recurrent failure, Section 11 | \(\beta=19/20\) | Dimension two; recurrence from every finite initial covariance under iid schedules | Strict reversal on a forcing-word interval |
| Value approximation, Section 14 | Encoded \(0\lt \beta\le\overline\beta\), with fixed \(\overline\beta<1\) | Encoded dimension; arbitrary rational covariance | FPTAS for every nonnegative price |
| Computational hardness, Section 13 | Encoded discounts approaching one | Encoded dimension; designed covariance | Constant-gap first-action and additive-value NP-hardness |

## 2. Model and indexability

### 2.1 Controlled covariance model

Let the dimension be \(d\ge1\), let \(A\in\mathbb R^{d\times d}\) be Schur stable, let \(Q\succ0\), let \(C\in\mathbb R^{1\times d}\), and let \(R>0\). A Gaussian state evolves as

\[
x_{t+1}=Ax_t+w_t,
\qquad w_t\sim N(0,Q).
\tag{2.1}
\]

Let \(x_0\sim N(m_0,P)\) with \(P\succeq0\). The initial state, the process and measurement noises across all times, and the exogenous randomization source are mutually independent. Before seeing the next measurement, the controller chooses \(u_t\in\{0,1\}\) using previously available observations, actions, and independent randomization. If \(u_t=1\), it receives \(y_{t+1}=Cx_{t+1}+v_t\), with \(v_t\sim N(0,R)\). If \(u_t=0\), it receives no observation. This excludes decisions made after secretly seeing the measurement that the decision is supposed to purchase.

Writing \(P_t\) for the posterior covariance before the next prediction, define

\[
T(X)=AXA^{\mathsf T}+Q,\quad F_0(X)=T(X),\quad
F_1(X)=T(X)-\frac{T(X)C^{\mathsf T}CT(X)}{R+CT(X)C^{\mathsf T}}.
\tag{2.2}
\]

Then \(P_0=P\) and \(P_{t+1}=F_{u_t}(P_t)\). For \(0\lt \beta\lt 1\) and price \(\lambda\in\mathbb R\), the criterion is

\[
J_\lambda(u;P)=\sum_{t=0}^{\infty}\beta^t
 \bigl(\operatorname{tr}P_{t+1}+\lambda u_t\bigr).
\tag{2.3}
\]

This is an updated-covariance cost convention. Let \(V_a(P,\lambda)\) be the infimum of expected cost over admissible policies constrained to choose \(u_0=a\), and put

\[
\mathcal D_\lambda=\{P\succeq0:V_0(P,\lambda)\le V_1(P,\lambda)\}.
\tag{2.4}
\]

The arm is indexable, in the passive-set sense used here, if these sets are increasing with price, with their limits exhausting the active and passive extremes. A strict reversal at a single state disproves this property independently of how ties are resolved.

### 2.2 Positivity, boundedness, and policy reduction

**Lemma 2.1 (covariance order).** For \(X\succeq0\), the update in (2.2) is well-defined and \(0\preceq F_1(X)\preceq F_0(X)\). Both maps are order preserving in their input. With \(Q\succ0\), both outputs are positive definite.

**Proof.** For a predicted covariance \(S\succeq0\), a vector \(z\), and a scalar \(h\), consider
\[
(z-hC^{\mathsf T})^{\mathsf T}S(z-hC^{\mathsf T})+Rh^2.
\]
Its minimum over \(h\) is
\(z^{\mathsf T}[S-SC^{\mathsf T}CS/(R+CSC^{\mathsf T})]z\), by completing the square. It is nonnegative and is at most the value at \(h=0\). Increasing \(S\) increases every expression being minimized, proving order preservation. Prediction is order preserving as well. If \(S\succ0\), the minimum can be zero only if both \(h=0\) and \(z=0\); hence the update is positive definite. Finally, \(T(X)\succeq Q\succ0\). ∎

**Lemma 2.2 (uniform tail bound).** For each fixed model and initial covariance, all action sequences have uniformly bounded covariance traces. Their discounted costs converge uniformly over action sequences, for every fixed real price.

**Proof.** By Lemma 2.1, every controlled covariance is bounded above by the always-passive covariance
\[
\Gamma_t=A^tP(A^{\mathsf T})^t+
 \sum_{j=0}^{t-1}A^jQ(A^{\mathsf T})^j.
\tag{2.5}
\]
Schur stability implies a bound \(\|A^t\|\le M r^t\) for some \(r\lt 1\) and finite \(M\); it follows, for example, from the Jordan form and absorption of each finite polynomial factor into a slightly larger geometric rate. Thus \(\sup_t\operatorname{tr}\Gamma_t=B_P\lt \infty\). The absolute tail beginning at time \(n\) is at most \(\beta^n(B_P+|\lambda|)/(1-\beta)\), independently of the actions. ∎

**Lemma 2.3 (all admissible policies).** For each fixed first action, the infimum over admissible observation-history and randomized policies equals the minimum over deterministic infinite action sequences with that first action.

**Proof.** Conditional Gaussian updating gives (2.2). The decision at time \(t\) adds no information beyond the history and randomization on which it is based. Consequently the covariance along each realized path is exactly the deterministic Riccati trajectory of its realized action sequence. The pathwise cost is bounded below by the infimum over such sequences, so the same is true after expectation. Conversely every deterministic schedule is admissible. To obtain attainment, choose a minimizing sequence of schedules. Repeatedly pass to a subsequence with a common first, second, and subsequent action, and take the diagonal limit. Every finite prefix then eventually agrees with the limit. The uniform tail bound of Lemma 2.2 shows convergence of costs, so the limit attains the infimum. ∎

These statements justify comparing entire classes of future policies without assuming in advance that observation values are ignored by an optimal policy.

## 3. A finite certificate for the infinite problem

For a word \(w=(w_0,\ldots,w_{n-1})\), let \(P_t(w)\) be its exact trajectory and define
\[
L_w(\lambda)=\sum_{t=0}^{n-1}\beta^t
 \bigl(\operatorname{tr}P_{t+1}(w)+\lambda w_t\bigr),
\qquad L_a^{(n)}=\min_{w_0=a}L_w(\lambda).
\tag{3.1}
\]

**Lemma 3.1 (prefix lower bound).** If \(\lambda\ge0\), then \(V_a(P,\lambda)\ge L_a^{(n)}\).

**Proof.** Every later summand is nonnegative. The first \(n\) actions of every realized path form one of the words in (3.1). Apply the resulting pathwise bound and Lemma 2.3. The covariance in this formula is the true-noise covariance; no approximate or noiseless surrogate is required. ∎

**Lemma 3.2 (exact passive tail).** Let
\[
H=\sum_{j=0}^{\infty}\beta^j(A^{\mathsf T})^jA^j.
\tag{3.2}
\]
Then \(H\succ0\) is the unique solution of \(H-\beta A^{\mathsf T}HA=I\), and the cost of perpetual passivity beginning at covariance \(X\) is
\[
W(X)=\operatorname{tr}(A^{\mathsf T}HA X)
       +\frac{\operatorname{tr}(HQ)}{1-\beta}.
\tag{3.3}
\]

**Proof.** Stability gives absolute convergence of the series. Shifting its index gives the Stein equation, and uniqueness follows by iterating the homogeneous equation \(D=\beta A^{\mathsf T}DA\). In the always-passive trajectory from \(X\), substitute (2.5) into \(\sum_{k\ge0}\beta^k\operatorname{tr}\Gamma_{k+1}\). The initial-state terms sum to the first trace in (3.3). For the noise terms, interchange the nonnegative sums and use \(\sum_{k\ge j}\beta^k=\beta^j/(1-\beta)\). This gives the second trace. ∎

Define the exact feasible cost
\[
U_w(\lambda)=L_w(\lambda)+\beta^n W(P_n(w)).
\tag{3.4}
\]
It is the cost of the specified word followed by perpetual passivity; it need not be an optimal schedule.

**Theorem 3.3 (certificate criterion).** If \(w_0=a\), \(\lambda\ge0\), and \(U_w(\lambda)\lt L_{1-a}^{(n)}\), then \(a\) is the uniquely optimal first action for the infinite problem. More precisely,
\[
V_{1-a}(P,\lambda)-V_a(P,\lambda)
\ge L_{1-a}^{(n)}-U_w(\lambda)>0.
\tag{3.5}
\]

**Proof.** The prefix bound applies to every policy with the opposite first action, while the word with its passive tail is one admissible policy with first action \(a\). Taking the appropriate infima gives (3.5). ∎

For rational inputs, the finite trajectories are rational. The Stein equation is a nonsingular finite linear system with rational coefficients, so its solution and the certificate inequalities are rational too. This supplies a finite exact verification procedure for a particular strict comparison, without discretizing the covariance space.

## 4. Explicit stable and invertible four-dimensional reversal

Set
\[
\beta=\frac9{10},\quad R=1,\quad C=(1,0,0,0),\quad Q=\frac1{100}I_4,
\tag{4.1}
\]
\[
A=\begin{pmatrix}
1/20&3&0&0\\
0&1/20&3&0\\
0&0&1/20&3/2\\
0&0&0&1/20
\end{pmatrix},\qquad
P=\begin{pmatrix}
1&0&0&0\\
0&6&-4&-6\\
0&-4&6&4\\
0&-6&4&7
\end{pmatrix}.
\tag{4.2}
\]

**Lemma 4.1 (nondegeneracy and reachability).** These matrices satisfy all the model assumptions. The pair \((A,C)\) is observable, \(A\) is invertible, and \(P\) has a positive definite one-step passive predecessor.

**Proof.** The triangular matrix \(A\) has four eigenvalues equal to \(1/20\), so \(\rho(A)=1/20\lt 1\) and \(\det A=1/160000\). The leading principal minors of \(P\) are \(1,6,20,20\). Those of \(P-Q\) are
\[
\frac{99}{100},\quad \frac{59301}{10000},\quad
\frac{19681299}{1000000},\quad
\frac{1928708001}{100000000}.
\tag{4.3}
\]
They are all strictly positive, proving \(P\succ0\) and \(P-Q\succ0\) by Sylvester's criterion. The observability matrix with rows \(C,CA,CA^2,CA^3\) is lower triangular with diagonal entries \(1,3,9,27/2\); its determinant is \(729/2\ne0\). Finally,
\[
P^- = A^{-1}(P-Q)A^{-\mathsf T}\succ0,
\qquad F_0(P^-)=P.
\tag{4.4}
\]
This is existence of a legitimate finite predecessor, not a statement about a specified stationary or recurrent initialization. ∎

### 4.1 Three-step arithmetic

Use \(n=3\). The following open intervals have rational endpoints with denominator 1000. They enclose the true-noise prefix costs calculated from (2.2); they are exact rational inequalities, not floating-point error bars.

| Word | \(L_w(250)\) | \(L_w(500)\) |
|---|---:|---:|
| 000 | (1840.571, 1840.572) | (1840.571, 1840.572) |
| 001 | (883.299, 883.300) | (1085.799, 1085.800) |
| 010 | (1098.954, 1098.955) | (1323.954, 1323.955) |
| 011 | (635.017, 635.018) | (1062.517, 1062.518) |
| 100 | (723.577, 723.578) | (973.577, 973.578) |
| 101 | (754.706, 754.707) | (1207.206, 1207.207) |
| 110 | (695.437, 695.438) | (1170.437, 1170.438) |
| 111 | (733.807, 733.808) | (1411.307, 1411.308) |

The minimizing wrong-first words are \(110\) at price 250 and \(011\) at price 500. Computing the Stein tails gives
\[
658\lt U_{011}(250)\lt 659,
\qquad 1002\lt U_{100}(500)\lt 1003.
\tag{4.5}
\]
For clarity, exact fractions and a recurrence that reproduces every comparison are included in Appendix A. In particular, no claim of global optimality is made for either feasible word followed by passivity.

**Theorem 4.2 (strict non-indexability).** In (4.1)–(4.2),
\[
V_0(P,250)\lt V_1(P,250),\qquad
V_1(P,500)\lt V_0(P,500).
\tag{4.6}
\]
The first gap is greater than 36 and the second gap is greater than 59. Therefore \(P\in\mathcal D_{250}\setminus\mathcal D_{500}\), and the arm is not indexable.

**Proof.** At price 250, all four wrong-first prefix costs exceed 695, and the feasible policy \(011000\ldots\) costs less than 659. At price 500, all four wrong-first prefix costs exceed 1062, and \(100000\ldots\) costs less than 1003. Apply Theorem 3.3. More precise certified differences of the bounds are approximately \(37.2985300605\) and \(59.7640396200\), respectively. These are lower bounds on the optimal first-action gaps, not asserted exact optimal value differences. ∎

### 4.2 Other cost conventions

**Proposition 4.3 (time convention and subsidy).** For each action sequence,
\[
J_{\rm current}(P;\nu)
 =\operatorname{tr}P+\beta J_{\rm updated}(P;\nu/\beta).
\tag{4.7}
\]
Thus the model with stage cost \(\operatorname{tr}P_t+\nu u_t\) has the same strict reversal at prices 225 and 450. A passive subsidy \(-\nu(1-u_t)\) differs from active charge \(\nu u_t\) by the policy-independent constant \(-\nu/(1-\beta)\).

**Proof.** Shift the covariance sum by one index and leave the action sum unchanged. Both identities hold termwise after taking convergent discounted sums, and multiplication by \(\beta>0\) preserves the first-action comparisons. ∎

## 5. Robustness in a full parameter neighborhood

**Theorem 5.1 (open-set persistence).** With \(\beta=9/10\) and prices 250 and 500 fixed, a nonempty open neighborhood of (4.1)–(4.2) in the real matrix and symmetric-covariance parameter space consists entirely of strictly non-indexable models. Throughout a sufficiently small such neighborhood, \(A\) remains invertible and Schur stable, \(Q\), \(P\), and \(P-Q\) remain positive definite, \(R>0\), the scalar sensor is observable, and \(P\) has a positive definite passive predecessor.

**Proof.** Finite Riccati trajectories depend continuously on the parameters wherever the measurement denominators stay positive. They do so here since \(R>0\). The finitely many prefix costs and their minima are continuous. On the stable domain, the Stein equation is a finite linear system whose coefficient operator is invertible; its inverse and the resulting passive tails depend continuously on the parameters. Therefore both strict certificate differences in Theorem 4.2 remain positive nearby. Positive definiteness, nonzero determinant, full observability rank, and Schur stability are open conditions. Intersect their neighborhoods with the two certificate neighborhoods. Formula (4.4) then supplies a predecessor at each point. This proof uses continuity of finite certificates, not an unproved continuity assertion for the optimized infinite-horizon value function. ∎

The theorem asserts the existence of a neighborhood. It does not give a uniform numerical radius, nor does it identify a stationary covariance support on which the reversal occurs.

## 6. Observable examples in every dimension at least four

**Theorem 6.1 (dimension extension).** For every integer \(d\ge4\), there is a nonempty open set of \(d\)-dimensional models satisfying all the nondegeneracy and predecessor conditions in Theorem 5.1, with the same two-price strict reversal.

**Proof.** The case \(d=4\) is proved. Write \(m=d-4\ge1\), set \(\mu_j=1/(100+j)\), \(D=\operatorname{diag}(\mu_1,\ldots,\mu_m)\), and \(\varepsilon=1/(100m)\). First use block diagonal data
\[
\bar A=\operatorname{diag}(A,D),\quad
\bar Q=\operatorname{diag}(Q,\varepsilon I_m),\quad
\bar P=\operatorname{diag}(P,2\varepsilon I_m),\quad
\bar C_0=(C,0,\ldots,0).
\tag{6.1}
\]
The added modes are independent and initially unobserved. Their total updated-covariance cost is independent of all actions and equals
\[
K_m=\varepsilon\sum_{j=1}^m
 \frac{2\mu_j^2+(1-\beta)^{-1}}{1-\beta\mu_j^2}\lt \frac{11}{100}\lt 1.
\tag{6.2}
\]
Indeed each fraction is less than 11, since \(\mu_j\lt 1/100\) and \(\beta=9/10\). The same three-step feasible words have cost \(U_w+K_m\), while the wrong-first prefix lower bounds are at least their original four-dimensional values. The certificate differences therefore stay strictly positive, with lower bounds greater than 35 and 58.

Replace the sensor by \(\bar C_\eta=(C,\eta,\ldots,\eta)\). Continuity of the finite certificates preserves the strict inequalities for sufficiently small nonzero \(\eta\). We verify observability directly. If \(x=(x_4,z_1,\ldots,z_m)\) is annihilated by \(\bar C_\eta\bar A^k\) for \(0\le k\le d-1\), take
\[
p_j(t)=(t-1/20)^4\prod_{i\ne j}(t-\mu_i).
\tag{6.3}
\]
This polynomial has degree \(d-1\). Since \((A-I/20)^4=0\), the corresponding linear combination of the annihilation identities gives \(0=\eta p_j(\mu_j)z_j\). Its coefficient is nonzero, so every \(z_j=0\). The first four identities now imply \(x_4=0\) by Lemma 4.1. The pair is observable. Also \(\bar P-\bar Q\succ0\), and \(\bar A\) is stable and invertible. Apply the same open-condition argument as in Theorem 5.1 around this chosen nonzero \(\eta\). ∎

This establishes existence for each dimension, without claiming that four is the smallest possible dimension in the general class.

## 7. Exact finite memory for weighted-shift models

We now study a separate structural subclass. Let \(N\) have entries \(N_{i,i+1}=a_i\) and all other entries zero, let \(Q=\operatorname{diag}(q_1,\ldots,q_d)\succ0\), and take \(C=e_1^{\mathsf T}\), \(R>0\). The weights may be arbitrary real numbers. The transition in this section is \(N\), without the diagonal perturbation used in (4.2).

Define
\[
B=\sum_{j=0}^{d-1}N^jQ(N^{\mathsf T})^j
 =\operatorname{diag}(b_1,\ldots,b_d),\quad
b_d=q_d,\quad b_i=q_i+a_i^2b_{i+1}.
\tag{7.1}
\]

**Lemma 7.1 (shrinking covariance block).** For every \(P\succeq0\), every action sequence, and \(0\le t\le d-1\),
\[
P_t=\operatorname{diag}(S_t,b_{d-t+1},\ldots,b_d),
\tag{7.2}
\]
where \(S_t\) is a positive semidefinite block of size \(d-t\). At \(t=0\) the fixed suffix is empty.

**Proof.** The assertion at zero holds with \(S_0=P\). If the unfixed block has size \(r\ge2\), prediction shifts its rows and columns into a block of size \(r-1\). At the first step, when \(r=d\), the new last diagonal entry is \(q_d=b_d\). At each subsequent step the next diagonal entry becomes \(q_r+a_r^2b_{r+1}=b_r\), and every later fixed diagonal entry is preserved by (7.1). All cross terms with that suffix vanish. The observation vector has support only in the first coordinate of the remaining block, so its rank-one update changes no entry of the fixed suffix. This proves the induction. ∎

**Theorem 7.2 (finite-memory reduction).** For \(d\ge2\), let \(h=d-1\) and \(g=b_1^2/(b_1+R)\). After any first \(h\) actions, the optimal infinite tail has the common value
\[
K(\lambda)=\frac{\operatorname{tr}B+\min(0,\lambda-g)}{1-\beta}.
\tag{7.3}
\]
Consequently, for every real price and first action \(a\),
\[
V_a(P,\lambda)=
 \min_{w\in\{0,1\}^{h}:w_0=a}\{c_w+\lambda s_w\}
 +\beta^h K(\lambda),
\quad
c_w=\sum_{t\lt h}\beta^t\operatorname{tr}P_{t+1}(w),\quad
s_w=\sum_{t\lt h}\beta^t w_t.
\tag{7.4}
\]

**Proof.** Lemma 7.1 gives \(P_h=\operatorname{diag}(s,b_2,\ldots,b_d)\). Because the first column of \(N\) is zero, the next predicted covariance is exactly \(B\), independently of \(s\). An observation changes only its first diagonal entry, reducing the trace by \(g\); that entry is discarded by the next prediction. Every later predicted covariance is therefore \(B\), independently of all previous actions. Each future step can be minimized separately, yielding (7.3), even for negative prices. Add the finite prefix and use Lemma 2.3 to obtain (7.4). ∎

### 7.1 A sufficient condition and a dimension boundary

**Theorem 7.3 (slope-separation condition).** In the weighted-shift subclass with \(d\ge2\), if
\[
\sum_{t=1}^{d-2}\beta^t\le1,
\tag{7.5}
\]
then the arm is indexable for every initial covariance. In particular, every model in this subclass is indexable when \(d\le3\).

**Proof.** In (7.4), all affine slopes in the first-action-one branch are at least 1. All slopes in the first-action-zero branch are at most \(s=\sum_{t=1}^{d-2}\beta^t\). Write the two finite lower envelopes as \(f_1,f_0\). For \(\Delta>0\), every affine function in the first envelope increases by at least \(\Delta\), so \(f_1(\lambda+\Delta)\ge f_1(\lambda)+\Delta\). To bound the other envelope, evaluate at a minimizing word for \(f_0(\lambda)\), obtaining \(f_0(\lambda+\Delta)\le f_0(\lambda)+s\Delta\). Thus \(f_1-f_0\) is nondecreasing. The common tail cancels, proving passive-set monotonicity.

For each state, as \(\lambda\to+\infty\), the smallest first-one slope is 1 and the smallest first-zero slope is 0; hence \(f_1-f_0\to+\infty\). As \(\lambda\to-\infty\), the largest slopes are \(1+s\) and \(s\); hence \(f_1-f_0\to-\infty\). This proves the endpoint conditions. For \(d=2\), \(s=0\); for \(d=3\), \(s=\beta\lt 1\). When \(d=1\), handled separately, every prediction is the scalar \(q_1\), and the active/passive comparison is simply \(\lambda-q_1^2/(q_1+R)\). ∎

**Corollary 7.4 (first failing dimension in this subclass).** The smallest dimension in which a weighted-shift model with positive diagonal noise and first-coordinate observation can be non-indexable is four.

**Proof.** The lower-dimensional assertion is Theorem 7.3. For dimension four, replace \(A\) in (4.2) by its strictly upper-triangular part \(N\), leaving all other parameters unchanged. Apply Theorem 7.2 with \(h=3\). Here
\[
B=\operatorname{diag}\left(\frac{1093}{400},\frac{121}{400},\frac{13}{400},\frac1{100}\right),
\quad \operatorname{tr}B=\frac{1231}{400}.
\tag{7.6}
\]
At both prices 250 and 500, \(\lambda>g\), so the common optimal tail is passive. Direct rational substitution into the eight affine prefix costs gives the unique minimizing words \(011\) at 250 and \(100\) at 500; all inequalities are strict. The complete rational table is supplied in Appendix B. The first actions reverse. ∎

For dimension four, (7.5) is equivalent to \(\beta\le(\sqrt5-1)/2\). This is a sufficient discount condition. We do not prove that it is sharp as a function of discount, nor that all general two- or three-dimensional Kalman models are indexable.

## 8. Uniform realization of finite Gaussian experiments

### 8.1 Experiment and realization theorem

Fix an integer \(h\ge0\), a target dimension \(m\ge1\), a discount \(0\lt \beta\lt 1\), a Gaussian vector \(Z\in\mathbb R^p\) with arbitrary positive semidefinite covariance \(\Gamma\), a matrix \(K\in\mathbb R^{m\times p}\), and vectors \(\ell_i\in\mathbb R^{1\times p}\), \(i=0,\ldots,h\). Means can be taken to be zero without changing any covariance risk. Let

\[
T=KZ,\qquad Y_i=\ell_i Z+\eta_i,
\qquad \eta_i\sim N(0,\sigma_i^2),\quad \sigma_i^2>0,
\]

where the observation noises and any controller randomization are mutually independent and independent of \(Z\). At time \(i\), a controller chooses whether to purchase \(Y_i\), before seeing it, using the preceding purchased observations, actions, and its independent randomization. Its loss is the terminal posterior trace risk plus discounted observation charges:

\[
\mathbb E\!\left[\operatorname{tr}\operatorname{Cov}(T\mid\mathcal H_{h+1})
                  +\lambda\sum_{i=0}^{h}\beta^i u_i\right].
\]

Here \(\mathcal H_{h+1}\) includes the complete purchased-observation history and the known independent controller randomization. Let \(G_a(\lambda)\) be the infimum with \(u_0=a\), \(a\in\{0,1\}\).

**Theorem 8.1 (uniform experiment realization).** For every \(\epsilon>0\), there is a time-homogeneous discrete-time Kalman observation arm of dimension

\[
D=(m+1)(h+2)
\]

with scalar observation, Schur-stable invertible transition matrix \(A\), positive definite process covariance \(Q\), strictly positive measurement variance \(R\), positive definite initial covariance \(P\), and observable pair \((C,A)\), such that \(P-Q\succ0\) and

\[
\sup_{\lambda\in\mathbb R}\;
\left|V_a(P,\lambda)-G_a(\lambda)
 -\frac{\beta^{h+1}}{1-\beta}\min(\lambda,0)\right|\lt \epsilon,
\qquad a=0,1.
\tag{8.1}
\]

The Kalman value uses the updated-covariance objective
\(\sum_{t\ge0}\beta^t(\operatorname{tr}P_{t+1}+\lambda u_t)\), and allows all nonanticipating observation-history randomized policies. In particular, for every nonnegative price, (8.1) needs no additive correction. The same model works simultaneously for every price and both first-action branches.

For fixed \(\beta\), the approximating parameter tuples contain a nonempty open subset of the ambient space of \((A,Q,C,R,P)\), with \(Q,P\) symmetric. This qualitative theorem alone asserts no parameter-size bound. Section 12 supplies polynomial encoding-length control for rational inputs; numerical conditioning remains unrestricted.

The condition \(P-Q\succ0\) gives a legitimate positive definite passive predecessor
\(P^-=A^{-1}(P-Q)A^{-\mathsf T}\). It does not assert stationary reachability.

### 8.2 Finite Gaussian policy reduction

For a word \(w=(w_0,\ldots,w_h)\), put

\[
c_w=\operatorname{tr}\operatorname{Cov}
 \bigl(T\mid (Y_i:w_i=1)\bigr),\qquad
s_w=\sum_{i=0}^{h}\beta^i w_i.
\]

The noises have positive variances, so all required observation covariance matrices are invertible, even when \(\Gamma\) is singular. Conditional Gaussian updating gives a deterministic covariance for each realized action word. Conditioning is on the complete observation and randomization history, not merely on the event that an adaptive rule happened to select a given word. A purchase decision is a function of information already in that history and therefore adds no extra information at the instant it is made. Induction over the observation times gives the same conditional covariance as the deterministic experiment with that realized word.

Every realized path consequently has cost at least the minimum of \(c_w+\lambda s_w\) over its allowed first-action branch. Every deterministic word is feasible. Thus

\[
G_a(\lambda)=\min_{w_0=a}(c_w+\lambda s_w).
\tag{8.2}
\]

This also establishes attainment and the equality with the value over adaptive randomized policies in the finite experiment.

### 8.3 A nilpotent realization with an explicit error bound

Choose

\[
0\lt r\lt \min_i\sigma_i^2.
\]

Write \(\eta_i=\xi_i+v_i\), where \(\xi_i\sim N(0,\sigma_i^2-r)\) and \(v_i\sim N(0,r)\), all mutually independent and independent of \(Z\). Set
\(S_i=\ell_i Z+\xi_i\).

Let \(J\) be the \((h+2)\)-dimensional matrix with ones on its superdiagonal and zero elsewhere. Choose positive constants \(\gamma\) and \(\alpha\). Use one information block and \(m\) target blocks, all of length \(h+2\), with transition

\[
A_0=\operatorname{diag}(J,\alpha J,\ldots,\alpha J),\qquad
Q_0=0,\qquad R_0=r,
\qquad C_0=(\gamma^{-1}e_1^{\mathsf T},0,\ldots,0).
\tag{8.3}
\]

The initial Gaussian state has information block

\[
X_0^I=\gamma(0,S_0,S_1,\ldots,S_h)^{\mathsf T}
\]

and target block \(j\) equal to

\[
X_0^{T,j}=\beta^{-h/2}\alpha^{-(h+1)}T_j e_{h+2},
\qquad j=1,\ldots,m.
\tag{8.4}
\]

Its covariance \(P_0\) is positive semidefinite. The cross covariances between information and target blocks are deliberately retained: they encode the same Gaussian experiment. There is no assumption of block independence.

At decision time \(i\), the next predicted first information coordinate is \(\gamma S_i\). Purchasing the observation therefore gives

\[
C_0X_{i+1}+v_i=S_i+v_i=Y_i.
\]

This is an exact equality in joint distribution for all experiment outputs and the target, including their conditional laws under any nonanticipating purchase rule. No small-noise limiting claim is used for this equality.

At posterior time \(t+1\), target block \(j\) has its only potentially nonzero coordinate equal to

\[
\beta^{-h/2}\alpha^{t-h}T_j,
\qquad 0\le t\le h.
\]

At \(t=h\), the sum of its discounted posterior variances over all target blocks is exactly the unweighted terminal risk \(c_w\). All earlier target contributions and all information-block contributions are nonnegative. Hence the complete discounted covariance cost of a word in the base model has the form

\[
b_w(\theta_0)=c_w+e_w,\qquad 0\le e_w\le E(\alpha,\gamma),
\tag{8.5}
\]

where the bound, uniform over words, is

\[
E(\alpha,\gamma)=
\operatorname{tr}\operatorname{Cov}(T)
 \sum_{j=1}^{h}(\beta\alpha^2)^{-j}
 +\gamma^2\sum_{t=0}^{h}\beta^t
                 \sum_{i=t}^{h}\operatorname{Var}(S_i).
\tag{8.6}
\]

To obtain (8.6), use that Gaussian conditional covariance is no larger than unconditional covariance for each fixed observation subset. This gives the first term for the earlier target blocks and the second for the remaining coordinates of the shifted information block. Cross-block covariances do not enter the trace. The empty sum for \(h=0\) is zero. If \(K=0\), the first term is zero as well.

There are finitely many times and all variances are finite. We may choose \(\alpha\) large and then \(\gamma\) small so that

\[
E(\alpha,\gamma)\lt \epsilon/4.
\tag{8.7}
\]

At time \(h+1\), only the first coordinate in each block remains. The transition kills these coordinates at the next step. Thus for every word,

\[
A_0P_{h+1}^{\theta_0}(w)A_0^{\mathsf T}=0,
\]

and all subsequent covariance costs vanish. For nonnegative prices, perpetual passivity is optimal thereafter; for negative prices, perpetual activity collects the lowest possible charge every step. The optimal common tail is consequently

\[
\kappa(\lambda)
=\frac{\beta^{h+1}}{1-\beta}\min(\lambda,0).
\tag{8.8}
\]

The base model need not satisfy strict-noise, invertibility, or observability conditions. It is only a convenient exact realization to be regularized next.

### 8.4 Explicit regularization

Number coordinates consecutively through the blocks, from \(1\) to \(D\). For \(q>0\), define

\[
\begin{split}
A_q&=A_0+q\operatorname{diag}(1,2,\ldots,D),\\
Q_q&=qI_D,\qquad P_q=P_0+2qI_D,\\
C_q&=C_0+q\mathbf 1^{\mathsf T},\qquad R_q=r.
\end{split}
\tag{8.9}
\]

For \(0\lt q\lt 1/D\), the transition is upper triangular with distinct eigenvalues \(q,2q,\ldots,Dq\), all strictly between zero and one. Thus it is invertible and Schur stable. Moreover, \(Q_q\succ0\), \(P_q\succ0\), and \(P_q-Q_q=P_0+qI_D\succ0\).

The pair is observable for every such \(q\), not only for a generic choice. Each block is upper bidiagonal with positive superdiagonal weights and increasing diagonal entries. For the eigenvalue corresponding to a coordinate \(j\) in a block, choose its right eigenvector to have component \(j\) equal to one, later block coordinates zero, and recursively

\[
v_i=\frac{a_i v_{i+1}}{qj-qi}>0
\]

for earlier coordinates in that block. Here \(a_i\) is either \(1\) or \(\alpha\); coordinates in other blocks are zero. Hence this eigenvector is nonnegative and nonzero. Every entry of \(C_q\) is strictly positive, so \(C_qv_j>0\) for every eigenvector.

Writing the eigenvectors as the columns of an invertible matrix \(V\), the observability matrix satisfies

\[
\begin{pmatrix}C_q\\C_qA_q\\\vdots\\C_qA_q^{D-1}\end{pmatrix}V
=\bigl[(C_qv_j)(qj)^k\bigr]_{0\le k\le D-1,\ 1\le j\le D}.
\]

The right side is a Vandermonde matrix multiplied by a nonsingular diagonal matrix. Its determinant is nonzero, proving observability.

This gives a completely specified family of regular models converging to the base model as \(q\downarrow0\). The next argument chooses \(q\) sufficiently small; it does not claim a uniform numerical threshold independent of the finite experiment.

### 8.5 Uniform control of the infinite problem

For a nearby parameter tuple \(\theta\), let

\[
b_w(\theta)=\sum_{t=0}^{h}\beta^t\operatorname{tr}
 P_{t+1}^{\theta}(w).
\]

For fixed word length, each Riccati covariance is continuous in \(\theta\) near the base point, because \(R_0=r>0\) keeps every measurement denominator positive. There are finitely many words, so this continuity is uniform over their collection.

For a stable model, let

\[
H_\theta=\sum_{j\ge0}\beta^j(A^{\mathsf T})^jA^j,
\qquad H_\theta-\beta A^{\mathsf T}H_\theta A=I.
\]

The always-passive covariance cost from \(X\) is

\[
W_\theta(X)=\operatorname{tr}(A^{\mathsf T}H_\theta A X)
       +\frac{\operatorname{tr}(H_\theta Q)}{1-\beta}.
\tag{8.10}
\]

This identity follows by substituting the passive covariance recursion and summing its initial-state and noise contributions. The Stein operator is invertible at the nilpotent base point and on a stable neighborhood; matrix inversion gives continuity of \(H_\theta\) and \(W_\theta\). At the base point, the tail (8.10) after every word is zero. We can therefore choose a sufficiently small \(q>0\) in (8.9) for which, simultaneously for all words,

\[
|b_w(\theta_q)-b_w(\theta_0)|\lt \epsilon/4,
\qquad
\beta^{h+1}W_{\theta_q}(P_{h+1}^{\theta_q}(w))\lt \epsilon/4.
\tag{8.11}
\]

Now consider any real price, any admissible policy, and a realized first \(h+1\) action word. Every later covariance trace is nonnegative, and every later charge is at least \(\min(\lambda,0)\). Thus its infinite cost is at least its prefix cost plus \(\kappa(\lambda)\). Taking infima gives

\[
V_a^{\theta_q}(P_q,\lambda)
\ge \min_{w_0=a}\{b_w(\theta_q)+\lambda s_w\}+\kappa(\lambda)
>G_a(\lambda)+\kappa(\lambda)-\epsilon/4.
\tag{8.12}
\]

For the upper bound, take a word minimizing (8.2). Continue passively when \(\lambda\ge0\), and actively at every later step when \(\lambda\lt 0\). In either case the continuation collects exactly \(\kappa(\lambda)\) in discounted charges. Its covariance cost is no larger than the always-passive covariance cost from the same terminal state: the observed Riccati update is below the passive update, and both maps preserve covariance order. Therefore

\[
\begin{split}
V_a^{\theta_q}(P_q,\lambda)
&\le b_w(\theta_q)+\lambda s_w+\kappa(\lambda)
 +\beta^{h+1}W_{\theta_q}(P_{h+1}^{\theta_q}(w))\\
&\lt G_a(\lambda)+\kappa(\lambda)+3\epsilon/4.
\end{split}
\tag{8.13}
\]

Together (8.12)–(8.13) prove (8.1). In particular, the constants in the estimates do not depend on \(\lambda\); no bounded-price approximation or price grid has been used. The full-history policy class is covered by the pathwise lower bound and by the feasibility of the deterministic schedule used for the upper bound. Uniform absolute discounted tails for stable Kalman systems justify the expectations and infinite sums.

All inequalities used to choose the regular model are strict and involve finitely many continuous functions. Stability, invertibility, observability, \(Q\succ0\), \(P-Q\succ0\), and \(R>0\) are open conditions. A small open neighborhood of the selected regular point therefore satisfies the same bounds, proving the open-family assertion for fixed \(\beta\).

### 8.6 Transfer of strict comparisons

**Corollary 8.2 (strict-comparison transfer).** The correction \(\kappa\) is identical for both branches. Consequently

\[
\sup_{\lambda\in\mathbb R}
\left|(V_1-V_0)(P,\lambda)-(G_1-G_0)(\lambda)\right|\lt 2\epsilon.
\tag{8.14}
\]

Any finite list of strict first-action comparisons in a finite Gaussian experiment, with a positive minimum gap, can therefore be transferred to one regular Kalman arm by choosing \(\epsilon\) sufficiently small. A strict price reversal is one application. Once a finite set of strict comparisons has been transferred, continuity of its finite prefix/passive-tail certificates also preserves those comparisons under small changes of \(\beta\). The uniform approximation statement itself was formulated with a fixed experiment discount.

The construction establishes expressiveness of the full covariance-state class at a designed initial covariance. The operating-state theorem in Section 11 is a separate construction. Section 12 supplies binary precision control, and Section 13 proves a separate computational consequence. No average-cost conclusion, uniform conditioning guarantee, optimal realization dimension or multi-arm heuristic performance bound is asserted.


## 9. The sharp universal discount boundary

### 9.1 The established low-discount guarantee

**Proposition 9.1.** Every stable Kalman arm in Section 2 is indexable on its full positive-semidefinite covariance state space when \(0\lt \beta\le1/2\).

**Proof.**

Fix one initial covariance of a Schur-stable Kalman observation model. Write the
cost of a deterministic binary action sequence as

\[
J_\lambda(u)=C(u)+\lambda N(u),\qquad
N(u)=\sum_{t=0}^{\infty}\beta^t u_t.
\]

The covariance-order and Schur-stability argument gives a finite constant
\(B\) such that \(0\le C(u)\le B\) for every sequence. The same hypotheses
give the pathwise reduction from all admissible observation-history and
independently randomized policies to deterministic sequences. The policy class
is fixed independently of the numerical price; optimization may choose a
different member of that class at each price.

Let \(V_a(\lambda)=\inf_{u_0=a}J_\lambda(u)\). For every \(\Delta>0\),

\[
V_1(\lambda+\Delta)\ge V_1(\lambda)+\Delta,
\qquad
V_0(\lambda+\Delta)
 \le V_0(\lambda)+\frac{\beta}{1-\beta}\Delta.                 \tag{9.1}
\]

The first inequality follows because \(N(u)\ge1\) in the first branch. For
the second, use a minimizing sequence at \(\lambda\), whose observation count
is at most \(\beta/(1-\beta)\); attainment is not needed. Consequently

\[
[V_1-V_0](\lambda+\Delta)-[V_1-V_0](\lambda)
 \ge \frac{1-2\beta}{1-\beta}\Delta.                         \tag{9.2}
\]

If \(0\lt \beta\le1/2\), this difference is nondecreasing. Thus both the weak
passive set \(\{P:V_0(P,\lambda)\le V_1(P,\lambda)\}\) and the strictly
passive set obtained by replacing \(\le\) by \(\lt \) are increasing in price.
At \(\beta=1/2\), the conclusion is weak monotonicity; no claim of a unique
tie price or absence of an interval of ties is needed.

For completeness, the endpoint conditions hold state by state. At nonnegative
prices, \(V_1(\lambda)\ge\lambda\), while perpetual passivity gives
\(V_0(\lambda)\le C(0,0,\ldots)\), so \(V_1-V_0\to+\infty\) as
\(\lambda\to+\infty\). At nonpositive prices, every first-zero sequence
has \(J_\lambda(u)\ge\lambda\beta/(1-\beta)\), whereas perpetual
activity gives
\(V_1(\lambda)\le C(1,1,\ldots)+\lambda/(1-\beta)\). Hence
\(V_1-V_0\le C(1,1,\ldots)+\lambda\to-\infty\).
These are pointwise endpoint assertions for each initial covariance, not a
common finite cutoff price over the entire unbounded covariance cone.

**Attribution.** The low-discount bound is established background, not a new
contribution of this work. Akbarzadeh and Mahajan, *Conditions for indexability
of restless bandits and an O(K^3) algorithm to compute Whittle index*,
*Advances in Applied Probability* 54 (2022), 1164–1192,
DOI [10.1017/apr.2021.61](https://doi.org/10.1017/apr.2021.61),
Proposition 2(d), states the \(\beta\le0.5\) sufficient condition in its
finite/countable-state restless-bandit setup. The author-hosted corrected
[article](https://cim.mcgill.ca/~adityam/projects/bandits/journal/restless-bandits-corrected.pdf)
was inspected at Section 2.1, Proposition 2(d), and Appendix C(d). The short
argument above supplies a self-contained version for this covariance-space
model, its full policy class, unnormalized cost convention, and endpoint
conditions. Novelty must be assessed on sharpness within regular Kalman models
and on the separate embedding theorem, not on rediscovering this bound.

### 9.2 A finite Gaussian experiment at every higher discount

**Lemma 9.2.** For every \(1/2\lt \beta\lt 1\), there is a finite experiment with strictly positive observation noise and two positive prices \(\lambda_L\lt \lambda_H\) for which \(G_1(\lambda_L)-G_0(\lambda_L)>3/8\) and \(G_0(\lambda_H)-G_1(\lambda_H)>1\).

**Proof.**

Fix \(1/2\lt \beta\lt 1\). Let \(n\) be the smallest positive integer such that

\[
s=\sum_{i=1}^{n}\beta^i>1,\qquad d=s-1.
\tag{9.3}
\]

Such an integer exists because the infinite sum is
\(\beta/(1-\beta)>1\). Since \(\beta\lt 1\), one has \(n\ge2\).
Minimality gives \(s-\beta^n\le1\), so
\(0\lt d\le\beta^n\lt 1\). Set the two prices and the finite variances to

\[
\lambda_L=\frac1{2d},\qquad \lambda_H=\frac2d,
\qquad M=\lambda_H+16,\qquad r=\frac1{16n}.                 \tag{9.4}
\]

In particular, \(\lambda_L>1/2\), \(\lambda_H>2\), \(M>18\),
and every variance below is strictly positive.

Let \(X_1,\ldots,X_n\) be independent \(N(0,M)\) variables and put
\(Z=\sum_iX_i\). Independently let \(\eta_0\sim N(0,1)\) and
\(\eta_i\sim N(0,r)\), \(i=1,\ldots,n\). At time zero the available
measurement is \(Y_0=Z+\eta_0\); at time \(i\ge1\) it is
\(Y_i=X_i+\eta_i\). A binary action buys the measurement at that time
before seeing it. The finite experiment cost is

\[
\operatorname{Var}(Z\mid\mathcal H_{n+1})
 +\lambda\sum_{i=0}^{n}\beta^i u_i,                        \tag{9.5}
\]

where \(\mathcal H_{n+1}\) is the purchased observation history, decisions,
and known exogenous randomization. The terminal risk in (9.5) is *not itself
discounted*; the embedding must account for this normalization explicitly.

#### Posterior formula and policy reduction

For a deterministic late subset \(S\subseteq\{1,\ldots,n\}\), let
\(k=|S|\), \(w(S)=\sum_{i\in S}\beta^i\), and define

\[
t=\frac{Mr}{M+r},\qquad v_k=(n-k)M+kt.                    \tag{9.6}
\]

Conditioning on the late observations alone leaves independent residual
variances \(t\) on the observed coordinates and \(M\) on the others.
Therefore the variance of their sum is \(v_k\). The early observation is an
additional scalar observation of the sum with independent unit noise. Joint
Gaussian conditioning, in either order, gives the terminal variance

\[
f_0(k)=v_k,\qquad f_1(k)=\frac{v_k}{1+v_k}.                \tag{9.7}
\]

This does not condition on an adaptively selected subset alone. Along an
adaptive path, condition on the full available history and known random seed.
The next decision is measurable in that information and adds no new state
information; the purchased scalar Gaussian update has covariance determined
by the acquired indices. Induction yields (9.7) along every realized path.
Its total cost is at least the minimum of the finitely many deterministic
words with the same first action. Taking expectations and using admissibility
of every deterministic word proves the exact formulas

\[
G_a(\lambda)=\min_{S\subseteq\{1,\ldots,n\}}
 \left[f_a(|S|)+\lambda\{a+w(S)\}\right].                 \tag{9.8}
\]

The infimum over all admissible history-dependent randomized policies is
therefore attained by a deterministic word. The argument permits reuse of
the independent random seed over time and does not assume observations are
ignored by an arbitrary admissible policy.

#### Low price: first passivity is strictly optimal

The first-zero word buying all late observations has cost

\[
U_0=nt+s\lambda_L,\qquad nt\lt nr=\frac1{16}.                \tag{9.9}
\]

For any first-one word, distinguish only whether its late subset is full.
If it is proper, \(v_k\ge M\), and nonnegative observation charges give

\[
f_1(k)+\lambda_L(1+w(S))
 \ge \frac{M}{1+M}+\lambda_L.
\]

Subtracting \(U_0\) gives

\[
\frac12-\frac1{1+M}-nt
 >\frac12-\frac1{16}-\frac1{16}=\frac38.                 \tag{9.10}
\]

For the full late subset, its cost is at least
\((1+s)\lambda_L\), so its difference from \(U_0\) is at least
\(\lambda_L-nt>1/2-1/16=7/16>3/8\). Since these inequalities hold for
every wrong-first word,

\[
G_1(\lambda_L)-G_0(\lambda_L)>\frac38.                   \tag{9.11}
\]

#### High price: first activity is strictly optimal

Buying only the early observation is a feasible first-one word with cost

\[
U_1=\frac{nM}{1+nM}+\lambda_H\lt 1+\lambda_H.               \tag{9.12}
\]

A first-zero word with a proper late subset has cost at least \(M\), so
its difference from \(U_1\) is greater than
\(M-1-\lambda_H=15\). A first-zero word with the full late subset has
cost at least \(s\lambda_H\), whose difference from \(U_1\) is greater
than \((s-1)\lambda_H-1=1\). Hence

\[
G_0(\lambda_H)-G_1(\lambda_H)>1.                         \tag{9.13}
\]

The two exhibited words are feasible witnesses for these branch comparisons;
the proof does not assert that either word minimizes its own branch.


### 9.3 Sharpness within regular Kalman models

**Theorem 9.3 (sharp universal discount threshold).** For each \(1/2\lt \beta\lt 1\), there is a finite-dimensional Kalman arm with \(Q\succ0\), \(R>0\), \(P\succ0\), \(P-Q\succ0\), invertible Schur-stable \(A\), and observable scalar pair \((C,A)\), together with two positive prices \(\lambda_L\lt \lambda_H\), such that
\[
V_1(P,\lambda_L)-V_0(P,\lambda_L)>\frac14,\qquad
V_0(P,\lambda_H)-V_1(P,\lambda_H)>\frac78.
\tag{9.14}
\]
If \(n\) is the smallest integer for which \(\sum_{i=1}^n\beta^i>1\), dimension \(D=2(n+2)\) suffices. At the fixed discount the examples contain a nonempty open set of model and initial-covariance parameters. Thus \(1/2\) is the largest universal discount guarantee for the entire stable Kalman class; the positive guarantee is the established result recalled in Proposition 9.1.

**Proof.** Apply Theorem 8.1 to the experiment of Lemma 9.2, with \(h=n\), scalar target \(Z=\sum_iX_i\), and approximation tolerance \(\epsilon=1/16\). All experiment noise variances are positive. A common sensor variance \(R=r/2\) is admissible: initial information-chain noises then have variances \(1-R\) for the early measurement and \(r-R\) for each late one. The negative-price correction is zero at both positive prices. The error in each branch difference is strictly less than \(2\epsilon=1/8\). Subtract it from the two margins in Lemma 9.2 to obtain (9.14).

Theorem 8.1 supplies every stated regularity property, the dimension, and an open approximating family for fixed \(\beta\). The condition \(P-Q\succ0\) yields the positive definite passive predecessor \(A^{-1}(P-Q)A^{-\mathsf T}\). The strict comparison certificates also persist under a small change of \(\beta\), as explained in Corollary 8.2. Together with Proposition 9.1, these examples prove sharpness of the universal threshold. ∎

The dimension bound is not claimed optimal. No fixed dimension is asserted to work for every discount above \(1/2\). The theorem is an existence statement in the full covariance-state class, not a criterion deciding a given high-discount matrix model. It does not make the weighted-shift sufficient condition (7.5) sharp, since the realization uses multiple correlated blocks and a different observation structure. For rational \(\beta\), the finite-experiment parameters in (9.3)–(9.4) are rational; density in the nonempty open regular family also gives rational Kalman parameter tuples at that fixed discount. This qualitative density argument alone is not a bit-complexity bound or a displayed rational matrix for every discount. The explicit rational compiler of Section 12 applies to rational finite experiments.


## 10. Interpretation and limits

The counterexample compares an early measurement with differently timed later measurements of coupled uncertainty. A larger price can make an earlier measurement preferable because it substitutes for a more expensive collection of later measurements. The strict reversal concerns the optimal first action, not a reversal in the total discounted number of observations under an optimal policy. The latter is constrained by the usual concavity of a value function that is an infimum of affine price functions, and there is no contradiction.

The preceding constructions concern global state-space indexability under an infinite discounted trace objective. The four-dimensional covariance is reachable from a positive definite one-step predecessor, whose size need not be modest, but it does not lie in the passive stationary interval of that model. Section 11 gives a different two-dimensional model, settles the minimal failing dimension using the established scalar positive theorem, and proves a finite-history recurrence statement. The identity-transition random-walk matrix subclass and average-cost criterion remain unresolved. The high-dimensional extension in Section 6 remains existential without a uniform perturbation radius. General non-indexability alone does not quantify the performance of a particular application heuristic; the explicit first-action loss in Section 11 uses a precisely specified common reference law.

The exact arithmetic certificate supports the written proof, but it is not a formal proof-assistant result. Its relevant content is small: eight finite words at two prices, a four-by-four Stein identity, positive principal minors, an observability determinant, and strict rational inequalities. Numerical exploration is not used as evidence for any additional low-dimensional theorem.


### 10.1 The explicit four-dimensional example is outside its passive stationary interval

**Proposition 10.1.** For the specific model (4.1)–(4.2), let \(\Sigma\) be its passive stationary covariance, namely the unique solution of \(\Sigma=A\Sigma A^{\mathsf T}+Q\). Then
\[
\operatorname{tr}\Sigma
 =\frac{2338500143231968}{736141813551277},\qquad
\frac{\operatorname{tr}\Sigma}{1-\beta}
 =\frac{23385001432319680}{736141813551277}\lt 250.
\tag{10.1}
\]
For every \(0\preceq X\preceq\Sigma\), the first action is uniquely passive at both prices 250 and 500. In particular, the reversal in Theorem 4.2 cannot occur at either price along any covariance trajectory initialized at \(\Sigma\).

**Proof.** Schur stability and \(Q\succ0\) give
\(\Sigma=\sum_{j\ge0}A^jQ(A^{\mathsf T})^j\succ0\).
The rational matrix in Appendix C satisfies its Stein identity and gives (10.1), which is checked by integer cross multiplication. Both controlled maps preserve \([0,\Sigma]\), because they are order preserving and \(F_1(\Sigma)\preceq F_0(\Sigma)=\Sigma\). From any state in this interval, perpetual passivity costs at most \(\operatorname{tr}\Sigma/(1-\beta)\). At a nonnegative price, every policy with first action active costs at least \(\lambda\). Therefore
\[
V_0(X,\lambda)\le
 \frac{\operatorname{tr}\Sigma}{1-\beta}
 \lt \lambda\le V_1(X,\lambda)
\quad\text{for }\lambda\in\{250,500\}.
\]
The invariant interval includes every subsequent covariance when initialized at \(\Sigma\). ∎

This limitation is specific to the displayed four-dimensional parameters and these prices. It does not establish indexability on stationary intervals for all stable models. Neither the predecessor construction nor the qualitative experiment realization alone removes this initialization limitation. The independent model and forcing-word theorem in Section 11 address sustained feasible operation. The average-cost and price-optimal endogenous-recurrence questions remain separate.


## 11. A minimal-dimensional reversal in sustained operation

The four-dimensional example in Section 4 deliberately isolates a short finite experiment. Its initialization limitation in Proposition 10.1 is real. We now give a different, two-dimensional model in which a specified short observation history forces a strict price reversal, independently of every earlier decision. The dynamics are a scalar contraction times a rotation, so nonnormal transient amplification is not required.

### 11.1 Finite suffix bounds for the full infinite future

Write a binary action word chronologically, and set
\(F_{a_1\cdots a_m}=F_{a_m}\circ\cdots\circ F_{a_1}\).
Suppose \(B\succ0\), \(F_0(B)\preceq B\), and the current initial covariance belongs to \([0,B]\). This interval is invariant by Lemma 2.1. Fix an integer \(m\ge1\). If \(w\) is the last \(m\) actions before time \(t\), monotonicity gives
\[
 F_w(0)\preceq P_t\preceq F_w(B),\qquad t\ge m.
 \tag{11.1}
\]
For each suffix \(w\) and next action \(a\), define
\[
 c^-(w,a)=\operatorname{tr}F_a(F_w(0)),\qquad
 c^+(w,a)=\operatorname{tr}F_a(F_w(B)).
 \tag{11.2}
\]
Let \(s(w,a)\) drop the oldest letter of \(w\) and append \(a\). Let \(v^-\) and \(v^+\) be the discounted optimal values on the finite graph of \(2^m\) suffixes with transition \(s\), discount \(\beta\), and stage costs \(c^-+\lambda a\) and \(c^++\lambda a\), respectively.

**Lemma 11.1 (suffix enclosure).** At every nonnegative price, for \(P\in[0,B]\) and first action \(a\),
\[
\begin{split}
 \min_{w_0=a}\{b_w(P)+\lambda n_w+\beta^m v^-(w)\}
 &\le V_a(P,\lambda)\\
 &\le
 \min_{w_0=a}\{b_w(P)+\lambda n_w+\beta^m v^+(w)\},
\end{split}
\tag{11.3}
\]
where \(b_w(P)=\sum_{t=0}^{m-1}\beta^t\operatorname{tr}P_{t+1}(w)\) and \(n_w=\sum_{t=0}^{m-1}\beta^t w_t\). The graph values can be replaced by any certified lower and upper Bellman iterates.

**Proof.** After a given prefix, (11.1) bounds every next actual covariance cost by the two corresponding graph costs. The suffix transition is exactly the graph transition, regardless of the preceding history. For every deterministic continuation its actual discounted cost is at least its lower-graph cost. Taking the infimum over all continuations gives the lower bound. A minimizing upper-graph policy specifies a feasible deterministic suffix-based continuation. Every actual stage cost along it is at most its upper-graph stage cost, giving the upper bound. Discounted tails are uniformly bounded, so finite path comparisons pass to infinite sums. Lemma 2.3 already reduces the full observation-history randomized policy class to deterministic schedules; no policy restriction is introduced here.

The two graph Bellman operators are supremum-norm contractions with factor \(\beta\). Nonnegative stage costs make zero a subsolution. A constant equal to the maximum upper stage cost divided by \(1-\beta\) is a supersolution. Iterating the lower operator from zero and the upper operator from this constant therefore supplies valid bounds at every finite iteration. Applying the prefix minimization proves the final assertion. ∎

The enclosure method uses Riccati order and finite controlled graphs, rather than treating a long finite-horizon optimizer as an infinite-horizon proof. Its role here is a reproducible certificate; those general ingredients are not claimed as new filtering theory.

### 11.2 The exact two-dimensional model

Consider
\[
 A=\frac1{100}\begin{pmatrix}-50&-11\\11&-50\end{pmatrix},
 \quad Q=\begin{pmatrix}13&110\\110&1126\end{pmatrix},
 \quad C=(1,0),\quad R=1,\quad\beta=\frac{19}{20}.
 \tag{11.4}
\]
Put \(r^2=2621/10000\). Direct calculation gives
\[
 A^{\mathsf T}A=AA^{\mathsf T}=r^2I,
 \quad\det A=r^2>0,\quad\det Q=2538>0,
 \quad\det\begin{pmatrix}C\\CA\end{pmatrix}=-\frac{11}{100}.
 \tag{11.5}
\]
Thus the transition is normal, invertible and a strict Euclidean contraction; the process noise is positive definite and the scalar sensor is observable. The passive stationary covariance is
\[
\Sigma=\begin{pmatrix}
\frac{33633322660000}{437498260939}&
\frac{14504600000}{59289641}\\
\frac{14504600000}{59289641}&
\frac{641675688330000}{437498260939}
\end{pmatrix}.
\tag{11.6}
\]
Substitution gives the exact identity \(\Sigma=A\Sigma A^{\mathsf T}+Q\); positive definiteness follows either from the positive covariance series or its positive first minor and determinant
\(170795159885800000000/3228299667468881\).

Define
\[
 B=\Sigma+I,\quad w=000101,\quad L=F_w(0),\quad U=F_w(B),
 \quad\mathcal R=\{X:L\preceq X\preceq U\},
 \quad P_*=F_{101}(\Sigma).
 \tag{11.7}
\]
Here \(P_*\) denotes the particular three-step reachable state in this section, not an algebraic-Riccati fixed point. We have
\[
 B-F_0(B)=(1-r^2)I=\frac{7379}{10000}I\succ0.
 \tag{11.8}
\]
In particular \([0,B]\) is invariant. All the matrices in (11.7) are exact rational matrices defined by short explicit recursions. Exact checks give \(L\succ0\), \(U-L\succ0\), \(B-U\succ0\) and \(\Sigma-P_*\succ0\). The positivity of \(U-L\) can also be seen without expansion: prediction by invertible \(A\) preserves strict positive-definite differences; on positive definite predictions the measurement update is \((S^{-1}+C^{\mathsf T}C/R)^{-1}\), which preserves strict order. Starting from \(0\prec B\) and adding \(Q\) therefore preserves strict differences through the word.

**Theorem 11.2 (reachable and history-uniform reversal).** For the model (11.4),
\[
 \begin{split}
 V_1(P_*,1259)-V_0(P_*,1259)&>\frac75,\\
 V_0(P_*,1262)-V_1(P_*,1262)&>\frac{19}{10}.
 \end{split}
 \tag{11.9}
\]
More strongly, every covariance \(X\in\mathcal R\) satisfies
\[
 V_1(X,1259)-V_0(X,1259)>1,
 \qquad V_0(X,1262)-V_1(X,1262)>1.
 \tag{11.10}
\]
For every \(Y\in[0,B]\), the covariance after the six actions \(000101\) belongs to \(\mathcal R\). Hence this finite history forces strict passivity at the lower price and strict activity at the higher price, regardless of all earlier actions.

**Proof and finite certificate.** For fixed first action and price, \(V_a\) is nondecreasing in covariance under Loewner order. Indeed, this holds term by term for every common deterministic action sequence, and then for the infimum over the same sequence class. It therefore suffices to bound
\[
 V_1(L,1259)-V_0(U,1259),\qquad
 V_0(L,1262)-V_1(U,1262).
 \tag{11.11}
\]
Apply Lemma 11.1 with \(m=10\), invariant upper bound \(B\), and 600 lower/upper graph Bellman iterations. Every suffix, both actions at every suffix, every prefix in both first-action classes, and both initial endpoints are included. The following certificate gives exact rational enclosure endpoints. Write \(S=2^{40}=1099511627776\), and \(D=V_1-V_0\).

| Initial set | Price | Lower bound on \(S D\) | Upper bound on \(S D\) |
|---|---:|---:|---:|
| \(\{P_*\}\) | 1259 | 1575189438659 | 1580609483432 |
| \(\{P_*\}\) | 1262 | -2110164482114 | -2093809143455 |
| \(\mathcal R\) | 1259 | 1476376727230 | 2210663481842 |
| \(\mathcal R\) | 1262 | -2211272587470 | -1410414618362 |

For the rows labeled \(\mathcal R\), the lower endpoint subtracts an upper bound on \(V_0(U)\) from a lower bound on \(V_1(L)\); the upper endpoint reverses those endpoint roles. Thus the table bounds every state in the whole Loewner interval, not just the image of an entrywise box. Integer multiplication verifies (11.9) and (11.10).

For reproducibility, the first implementation uses rational intervals with integer endpoints at scale \(S\). Every primitive rounds outward; products use range-checked signed 128-bit integers, and stored endpoints use checked 64-bit integers. Each lower Bellman update rounds down and each upper update rounds up. The entire run uses no floating-point comparison. A second implementation computes the covariance trajectories and prefix costs with arbitrary-precision exact rational arithmetic, rounds complete costs only once to scale \(S\), and independently performs the integer Bellman bounds. Its intervals lie inside all twelve corresponding first-implementation value/difference intervals. In particular its two uniform margins are
\[
 V_1(L,1259)-V_0(U,1259)
 \ge\frac{1476377105498}{S}>1,
 \quad
 V_0(L,1262)-V_1(U,1262)
 \ge\frac{1410414996580}{S}>1.
 \tag{11.12}
\]
The exact matrix checks, programs, complete branch bounds and cross-comparison are supplied with the mathematical evidence. A reported bound is not an asserted exact optimal value; a graph upper-prefix witness is not claimed to be an optimal actual infinite schedule. Finally, monotonicity gives \(L\preceq F_w(Y)\preceq U\) for every \(Y\in[0,B]\), proving the last assertion. ∎

### 11.3 Recurrence from every finite initial covariance

**Theorem 11.3 (a persistent finite-history obstruction).** For any fixed finite \(P_0\succeq0\), there is a deterministic finite time \(T_0(P_0)\) such that, along every action sequence, each occurrence of the word \(000101\) entirely after \(T_0\) ends at a covariance satisfying (11.10). Consequently:

1. The periodic feasible schedule repeating \(000101\) visits \(\mathcal R\) with lower asymptotic frequency at least \(1/6\).
2. Under independent observations with any probability \(p\in(0,1)\),
\[
 \liminf_{T\to\infty}\frac1T
 \sum_{t=0}^{T-1}\mathbf1_{\{P_t\in\mathcal R\}}
 \ge p^2(1-p)^4\quad\text{almost surely}.
 \tag{11.13}
\]
3. Every invariant probability measure \(\mu_p\) for this independent-observation covariance chain has
\[
 \mu_p(\mathcal R)\ge p^2(1-p)^4.
 \tag{11.14}
\]

**Proof.** Covariance order bounds every controlled state by the always-passive covariance. Since \(A=rO\) for an orthogonal \(O\),
\[
 P_t\preceq F_0^t(P_0)
 =\Sigma+A^t(P_0-\Sigma)(A^{\mathsf T})^t
 \preceq\Sigma+r^{2t}\|P_0-\Sigma\|_2 I.
 \tag{11.15}
\]
Choose \(T_0\) so that the last scalar factor is at most one. Every action path then lies in \([0,B]\), which is invariant by (11.8). Theorem 11.2 applies after each following occurrence of the six-letter word. The periodic assertion follows by counting one such ending every six steps, ignoring the finite initial part.

For independent Bernoulli actions, an occurrence of \(000101\) has probability \(q=p^2(1-p)^4\). Partition the possible word-ending times into their six residue classes modulo six. Within each residue class the corresponding six-letter blocks are disjoint, and their indicators are independent identically distributed Bernoulli variables of mean \(q\). The strong law in each of the six classes, followed by their recombination, shows that the frequency of the word among all ending times tends to \(q\). All occurrences after the finite burn-in force membership in \(\mathcal R\), proving (11.13). The burn-in depends only on the fixed initial covariance and model, not the action realization.

Existence of an invariant probability on the compact invariant interval \([0,B]\) follows directly from continuity of the two Riccati maps: the averages of the first \(n\) transition laws have a weakly convergent subsequence, and the Feller property makes its limit invariant. To see that any invariant law on the full finite covariance cone is supported on \([0,B]\), draw its initial covariance from that law. For every such finite initial covariance, (11.15) eventually bounds every path by \(B\). Dominated convergence gives \(\Pr(P_t\npreceq B)\to0\); invariance makes this probability constant, so it is zero. Now run six further independent actions. With probability \(q\) they equal the forcing word and place the covariance in \(\mathcal R\). Stationarity proves (11.14). This proof requires neither uniqueness of the invariant law nor an assertion about its density. ∎

General invariant-distribution and support theorems for random Riccati equations are established in Kar, Sinopoli and Moura [R12]. The direct finite-word argument above gives the explicit probability and frequency lower bound for the present strictly non-indexable region. It does not claim that general Riccati invariant-measure theory is new. The bound is positive for each \(p\in(0,1)\), with no positive bound uniform as \(p\) tends to an endpoint.

These recurrence statements concern the explicitly specified periodic or independent-observation scheduler. They do not claim recurrence under an optimal policy at either price, or non-indexability for an average-cost criterion. The three-step history from \(\Sigma\) need not itself be optimal at either price. The theorem concerns the discounted decision an optimizer would face at those repeatedly visited, legitimately generated states.

### 11.4 Minimal dimension, price ranges and robustness

**Theorem 11.4 (dimension boundary and robustness).** Two is the least dimension in which a regular stable Kalman arm of Section 2 can fail indexability. In dimension two, strict failure can occur for a normal Euclidean contraction and in the recurrent sense of Theorem 11.3. For the model (11.4), every state in \(\mathcal R\) has the same first-action choices throughout
\[
 I_L=[1259-1/100,1259+1/100],\qquad
 I_H=[1262-1/100,1262+1/100],
 \tag{11.16}
\]
with each wrong-action gap greater than \(4/5\). A nonempty open neighborhood of the model parameters retains a six-letter forcing region and the corresponding all-initial-state recurrence conclusions.

**Proof.** For dimension one, the indexability theorem of Dance and Silander [R2, Theorem 1] applies to every discount in \((0,1)\) and a linear covariance cost. To check its normalization, write the scalar process variance as \(q>0\), set \(x=P/q\), use their scalar multiplier \(r=|A|\in(0,1)\), observation precision levels \(\theta_0=0\) and \(\theta_1=qC^2/R>0\), and cost \(C_{\mathrm{cost}}(x)=qx\). Their current-covariance convention converts to ours by Proposition 4.3 with charge \(\nu=\beta\lambda\); this positive price rescaling preserves nested passive sets. A sign of the scalar transition makes no difference to its covariance recursion. If zero transitions or ineffective sensors are included outside the regular class, their one-step or action-independent comparisons are directly indexable. Thus no scalar counterexample exists in the stated stable class. Theorem 11.2 supplies a two-dimensional counterexample, proving minimality. This lower-dimensional positive theorem is credited to [R2], not rediscovered here.

For a positive price increment \(\Delta\), the discounted number of observations belongs to \([0,19]\) in first branch zero and \([1,20]\) in first branch one. Evaluating minimizing schedules, or their approximating sequences, gives
\[
 0\le V_0(\lambda+\Delta)-V_0(\lambda)\le19\Delta,
 \quad
 \Delta\le V_1(\lambda+\Delta)-V_1(\lambda)\le20\Delta.
\]
Consequently \(|D(X,\lambda+\Delta)-D(X,\lambda)|\le20\Delta\). Combining this with the strict margins above one in (11.10) proves the \(4/5\) bound on (11.16), uniformly over \(\mathcal R\).

For robustness, the stationary covariance \(\Sigma(A,Q)\) depends continuously on stable parameters by its nonsingular Stein equation. Near (11.4), \(\|A\|_2<1\) still holds, so \(B=\Sigma+I\) remains invariant with a strict residual \(I-AA^{\mathsf T}\succ0\). The finitely many Riccati prefix and suffix costs in the certificate are continuous while \(R>0\). The finite lower/upper Bellman iterates, including their initial supersolution, are continuous finite minima of continuous expressions. The four strict certificate inequalities therefore persist nearby. Positive noise, observability, invertibility and strict contraction are open conditions. Their intersection is a nonempty open parameter neighborhood. Formula (11.15) there uses \(\|A\|_2^{2t}\) in place of \(r^{2t}\), so the same finite-burn-in and word-frequency proofs apply. This does not claim that normality itself is open; normality is a property of the displayed central example. ∎

The scalar/matrix boundary here is a dimension statement, while Theorem 9.3 is a discount statement with dimension allowed to grow. Neither theorem says that two dimensions suffice for every \(\beta>1/2\), nor that every two-dimensional arm is non-indexable. The weighted-shift subclass in Section 7 remains indexable through dimension three because it has additional structural restrictions.

### 11.5 A quantitative obstruction for price-monotone action rules

Let a family of policies use first-action activation probability \(z_\lambda(X)\), and suppose it is nonincreasing as price increases. Any common scalar index with consistent thresholding and monotone randomized tie handling is such a family. Its later control can be arbitrary and can differ between prices. Let \(\mathcal L_\lambda(X)\) denote the expected cost of that selected first action followed by optimal continuation, minus \(\min_a V_a(X,\lambda)\).

**Corollary 11.5 (first-action loss under a common reference law).** For every \(X\in\mathcal R\),
\[
 \mathcal L_{1259}(X)+\mathcal L_{1262}(X)>1.
 \tag{11.17}
\]
For any probability measure \(\mu\),
\[
 \int\mathcal L_{1259}\,d\mu+\int\mathcal L_{1262}\,d\mu
 \ge\mu(\mathcal R).
 \tag{11.18}
\]
In particular, for an independent-observation invariant law \(\mu_p\), at least one of the two prices has average first-action loss at least \(p^2(1-p)^4/2\). The same lower bound applies to the average excess cost of the corresponding full policy, if it uses that first-action rule.

**Proof.** At the lower price the wrong action is active, with gap greater than one; at the higher price the wrong action is passive, also with gap greater than one. Their probabilities add to
\(z_{1259}(X)+1-z_{1262}(X)\ge1\).
Multiplying by the gaps proves (11.17). Loss is nonnegative at every state, so integration gives (11.18). Equation (11.14) and the fact that the maximum of two nonnegative numbers is at least half their sum give the stated bound. Any feasible continuation costs at least the optimal continuation for its selected first action, so a full policy cannot improve this lower bound. ∎

The reference law in this corollary is common to the two prices and generated by the specified independent-observation experiment. It is not the endogenous invariant law of the assessed policy. No long-run average-cost regret or constant-factor performance claim is inferred.


## 12. Polynomial rational realization

The realization in Section 8 can be made quantitative without enumerating its action words. This gives a binary-complexity guarantee for the construction and permits a complexity reduction in Section 13. Throughout this section, matrix norms are Euclidean operator norms and row-vector norms are Euclidean norms.

**Theorem 12.1 (polynomial rational realization).** Suppose that the finite Gaussian experiment in Section 8.1 has rational data: \(\Gamma\succeq0\), \(K\), the observation rows \(\ell_i\), the strictly positive observation variances \(\sigma_i^2\), and \(0\lt \beta<1\). Suppose the matrices and all \(h+1\) observation rows are given explicitly. For every rational \(0\lt \epsilon\le1\), a deterministic algorithm, polynomial in the total binary encoding length of these data and \(\epsilon\), constructs rational Kalman parameters of dimension

\[
D=(m+1)(h+2)
\tag{12.1}
\]

with the following properties. The transition \(A\) is invertible and has distinct positive eigenvalues in \((0,1/4]\); \(Q=qI_D\) for a rational \(q>0\); \(R>0\), \(P\succ0\), and \(P-Q\succ0\); the row \(C\) is entrywise strictly positive and \((C,A)\) is observable. For both first actions, the same model satisfies

\[
\sup_{\lambda\in\mathbb R}
\left|V_a(P,\lambda)-G_a(\lambda)
-\frac{\beta^{h+1}}{1-\beta}\min(\lambda,0)\right|\lt \epsilon,
\qquad a\in\{0,1\}.
\tag{12.2}
\]

In particular, the total binary encoding length of the output is polynomial in that of the input.

The guarantee concerns the time and precision needed to construct the model. It does not give a polynomial bound on its numerical condition numbers, an efficient algorithm for optimizing either value function, or hardness at a fixed discount.

### 12.1 A rational nilpotent construction

**Proof of Theorem 12.1.** Write \(N=h+1\), \(L=h+2\), and use the Gaussian variables \(T=KZ\) and \(S_i=\ell_iZ+\xi_i\) from Section 8.3. Choose

\[
r=\frac12\min_i\sigma_i^2,
\qquad
\operatorname{Var}(\xi_i)=\sigma_i^2-r,
\qquad
B_T=\operatorname{tr}(K\Gamma K^{\mathsf T}),
\qquad
B_I=\sum_{i=0}^{h}\operatorname{Var}(S_i).
\tag{12.3}
\]

These quantities are rational, \(r>0\), and \(B_T,B_I\ge0\). Let

\[
\eta=\frac{\epsilon}{16(1+B_T)}.
\]

Choose a positive dyadic rational \(s\) by upward approximation of \(\beta^{-h/2}\), using exact squared comparisons, so that

\[
1\le \beta^h s^2\le1+\eta.
\tag{12.4}
\]

Choose a positive power of two \(\alpha\) and a positive inverse power of two \(\gamma\le1\) satisfying

\[
\beta\alpha^2\ge
\max\!\left\{2,\frac{128(1+B_T)}{\epsilon}\right\},
\qquad
\gamma^2N(1+B_I)\le\frac{\epsilon}{32}.
\tag{12.5}
\]

As in Section 8.3, let \(J\) be the \(L\)-dimensional upper shift and set

\[
\begin{split}
A_0&=\operatorname{diag}(J,\alpha J,\ldots,\alpha J),
&Q_0&=0,\\
C_0&=(\gamma^{-1}e_1^{\mathsf T},0,\ldots,0),
&R_0&=r.
\end{split}
\tag{12.6}
\]

The initial information and target blocks are now

\[
X_0^I=\gamma(0,S_0,\ldots,S_h)^{\mathsf T},
\qquad
X_0^{T,j}=s\alpha^{-N}T_j e_L,
\quad j=1,\ldots,m.
\tag{12.7}
\]

Thus \(P_0\) is a rational positive semidefinite covariance. All cross covariances in (12.7) are retained. It can be calculated by rational matrix multiplication directly from the input covariance, without factoring \(\Gamma\). The scalar measurements still realize the original observations exactly: the information block and measurement-noise splitting have not changed. Only the scaling of the target blocks differs from Section 8.3.

For a word \(w\) of length \(N\), let \(c_w\) be its finite-experiment terminal risk and \(b_w^0\) its discounted prefix trace cost in (12.6)–(12.7). Put \(f=\beta^h s^2\). The terminal target contribution is \(fc_w\). Since conditional covariance is bounded above by unconditional covariance, the extra terminal contribution is at most \(\eta B_T\le\epsilon/16\). The earlier target contributions are at most

\[
fB_T\sum_{j=1}^{h}(\beta\alpha^2)^{-j}
\le\frac{4B_T}{\beta\alpha^2}
\le\frac{\epsilon}{32}.
\tag{12.8}
\]

Here \(f\le2\), and \(\sum_{j\ge1}x^{-j}\le2/x\) for \(x\ge2\). The information-block contribution is at most \(\gamma^2NB_I\le\epsilon/32\). All these contributions are nonnegative. Hence

\[
0\le b_w^0-c_w\le\frac{\epsilon}{8}
\quad\text{for every word }w.
\tag{12.9}
\]

After \(N\) updates, the nilpotent covariance is supported on the first coordinate of each block. If \(X_N^0(w)\) denotes that covariance, then

\[
A_0X_N^0(w)A_0^{\mathsf T}=0.
\tag{12.10}
\]

This statement includes every cross block covariance: both of its possible nonzero coordinate indices lie at the first positions of their blocks, which the next shift kills.

### 12.2 A uniform finite-horizon perturbation bound

Define the following rational scalar bounds:

\[
\begin{split}
a&=2+\sum_{i,j}|(A_0)_{ij}|,
&c&=2+\sum_j|(C_0)_j|,\\
b&=2+\operatorname{tr}P_0,
&B&=(b+L+1)a^{2L}.
\end{split}
\tag{12.11}
\]

For \(0\lt q\le1/(4D)\), consider the explicit regularization

\[
\begin{split}
A_q&=A_0+q\operatorname{diag}(1,\ldots,D),
&Q_q&=qI_D,\\
P_q&=P_0+2qI_D,
&C_q&=C_0+q\mathbf1^{\mathsf T},
\qquad R_q=r.
\end{split}
\tag{12.12}
\]

Both transition norms are at most \(a\), both observation-row norms are at most \(c\), and both initial covariance norms are at most \(b\). The last assertion uses \(\|P_0\|\le\operatorname{tr}P_0\). All posterior covariances through time \(L\), and the predictions feeding those updates, have norm at most \(B\), uniformly over action words. Indeed, the Riccati update only decreases covariance. Its passive upper bound satisfies \(M_{t+1}\le a^2M_t+1\), \(M_0\le b\), and therefore

\[
M_t\le(b+t)a^{2t}\le B,
\qquad 0\le t\le L.
\tag{12.13}
\]

For \(S,S'\succeq0\) of norm at most \(B\) and rows \(C,C'\) of norm at most \(c\), define

\[
\mathcal U(S,C)
=S-\frac{SC^{\mathsf T}CS}{r+CSC^{\mathsf T}}.
\]

The scalar-noise update obeys

\[
\|\mathcal U(S,C)-\mathcal U(S',C')\|
\le L_S\|S-S'\|+L_C\|C-C'\|,
\tag{12.14}
\]

where

\[
L_S=\left(1+\frac{Bc^2}{r}\right)^2,
\qquad
L_C=\frac{2B^2c}{r}\left(1+\frac{Bc^2}{r}\right).
\tag{12.15}
\]

To check this estimate, put \(u=SC^{\mathsf T}\) and \(d=r+CSC^{\mathsf T}\), with primed quantities defined similarly. Then \(\|u\|,\|u'\|\le Bc\), \(d,d'\ge r\), and

\[
\begin{split}
\|u-u'\|&\le c\|S-S'\|+B\|C-C'\|,\\
|d-d'|&\le c^2\|S-S'\|+2Bc\|C-C'\|,\\
\|uu^{\mathsf T}-u'u'^{\mathsf T}\|
&\le2Bc\|u-u'\|,\\
|d^{-1}-(d')^{-1}|&\le |d-d'|/r^2.
\end{split}
\tag{12.16}
\]

Substituting these four bounds into the difference of the updates gives exactly (12.14)–(12.15).

Let \(X_t^q(w)\) and \(X_t^0(w)\) be the posterior covariances along the same word in the perturbed and base models. The prediction difference is bounded by

\[
\begin{split}
&\|A_qX_t^qA_q^{\mathsf T}+qI_D-A_0X_t^0A_0^{\mathsf T}\|\\
&\hspace{1cm}\le a^2\|X_t^q-X_t^0\|+q(2aDB+1).
\end{split}
\tag{12.17}
\]

This follows by adding and subtracting \(A_qX_t^0A_q^{\mathsf T}\), using \(\|A_q-A_0\|\le Dq\), and using (12.13). Also \(\|C_q-C_0\|\le Dq\). Define the scalar recurrence

\[
\begin{split}
\mathcal K_0&=2,\\
\mathcal K_{t+1}
&=L_Sa^2\mathcal K_t+L_S(2aDB+1)+DL_C,
\qquad \mathcal K=\mathcal K_N.
\end{split}
\tag{12.18}
\]

It is increasing. The initial covariance difference has norm \(2q\). Equations (12.14) and (12.17) now give by induction

\[
\|X_t^q(w)-X_t^0(w)\|\le q\mathcal K_t\le q\mathcal K,
\qquad 0\le t\le N.
\tag{12.19}
\]

For a passive update the prediction bound suffices; it is bounded by the same recurrence because \(L_S\ge1\) and \(L_C\ge0\). Thus (12.19) covers every word. In particular, if \(b_w^q\) is the perturbed prefix trace cost, then

\[
|b_w^q-b_w^0|\le q\mathcal F,
\qquad
\mathcal F=DN\mathcal K.
\tag{12.20}
\]

All constants in (12.18)–(12.20) are calculated without listing the words.

### 12.3 A uniform infinite-tail bound

Since \(A_0^L=0\), the matrix-power telescoping identity gives

\[
\|A_q^L\|
\le La^{L-1}\|A_q-A_0\|
\le LDa^{L-1}q.
\tag{12.21}
\]

If \(q\le1/(4LDa^{L-1})\), this norm is at most \(1/4\). In particular, for integers \(v\ge0\) and \(0\le j\lt L\),

\[
\|A_q^{vL+j}\|\le2^{-v}a^j.
\]

The discounted Stein matrix therefore satisfies the explicit bound

\[
\begin{split}
\|H_q\|
&\le\sum_{j=0}^{\infty}\|A_q^j\|^2
\le\frac43La^{2L-2}\lt \overline H,\\
\overline H&=2La^{2L}.
\end{split}
\tag{12.22}
\]

From (12.10) and (12.19),

\[
\|A_qX_N^q(w)A_q^{\mathsf T}\|
\le q(a^2\mathcal K+2aDB).
\tag{12.23}
\]

The exact passive-tail identity (8.10), cyclicity of trace, and \(Q_q=qI_D\) give

\[
\begin{split}
\beta^NW_q(X_N^q(w))&\le q\mathcal T,\\
\mathcal T&=D\overline H
\left(a^2\mathcal K+2aDB+\frac1{1-\beta}\right).
\end{split}
\tag{12.24}
\]

For example, the first term in \(W_q\) is
\(\operatorname{tr}(H_qA_qX_N^qA_q^{\mathsf T})\), at most
\(D\overline H\|A_qX_N^qA_q^{\mathsf T}\|\); the noise term is at most
\(D\overline Hq/(1-\beta)\). Dropping the factor \(\beta^N\le1\) only enlarges the bound. This controls a feasible passive tail and does not assume its optimality.

### 12.4 Explicit parameters and all-price comparison

Take

\[
q=\min\left\{
\frac1{4D},\;
\frac1{4LDa^{L-1}},\;
\frac{\epsilon}{16(\mathcal F+\mathcal T+1)}
\right\}.
\tag{12.25}
\]

This is a positive rational number. Equations (12.20) and (12.24) give strict bounds \(q\mathcal F\lt \epsilon/16\) and \(q\mathcal T\lt \epsilon/16\).

The matrix \(A_q\) is upper triangular with diagonal entries \(q,2q,\ldots,Dq\). They are distinct, positive and at most \(1/4\), proving invertibility and Schur stability. Also \(Q_q\succ0\) and \(P_q-Q_q=P_0+qI_D\succ0\).

For completeness, observability follows directly from the block structure. Number the coordinates globally from \(1\) to \(D\). For the eigenvalue \(qj\), choose the right eigenvector supported in the block containing \(j\), with component \(j\) equal to one and all later block components zero. Earlier components satisfy

\[
v_i=\frac{a_i v_{i+1}}{q(j-i)}>0,
\tag{12.26}
\]

where \(a_i\) is that block's positive superdiagonal weight. All components in the other blocks are zero. Thus the eigenvector is nonnegative and nonzero. Because \(C_q\) is entrywise positive, \(C_qv_j>0\). The eigenvectors form an invertible matrix \(V\), and the product of the observability matrix with \(V\) is

\[
\bigl[(C_qv_j)(qj)^t\bigr]_{0\le t\lt D,\ 1\le j\le D}.
\]

This is a Vandermonde matrix with nonzero column factors, so it is nonsingular.

At any real price, every continuation has nonnegative covariance costs and discounted observation charges at least

\[
\kappa(\lambda)=\frac{\beta^N}{1-\beta}\min(\lambda,0).
\]

The lower bound follows by minimizing the prefix in the chosen first-action branch and applying (12.9), (12.20). For the upper bound, take a word attaining \(G_a(\lambda)\), continue passively if \(\lambda\ge0\), and actively at every later time if \(\lambda<0\). This continuation collects exactly \(\kappa(\lambda)\) in discounted charges. Its covariance cost is no greater than the passive tail by covariance order. Equations (12.9), (12.20), and (12.24) yield

\[
G_a(\lambda)+\kappa(\lambda)-\frac{\epsilon}{16}
\lt V_a(P_q,\lambda)
\lt G_a(\lambda)+\kappa(\lambda)+\frac{\epsilon}{4}.
\tag{12.27}
\]

Neither bound depends on \(\lambda\). The finite-Gaussian policy reduction of Section 8.2 and the pathwise covariance argument of Section 2.2 cover all admissible history-dependent randomized policies. Equation (12.27) proves (12.2).

### 12.5 Binary encoding and running time

We finish by checking the computational claim. Since all observation rows are explicitly given, \(h\) and the output dimension are polynomially bounded by the input length. The rational number \(\beta^h\) has bit length at most a constant times \(h\) times the bit length of \(\beta\). Its inverse square root can be approximated upward by dyadic rationals using exact squared comparisons. A coarse interval with power-of-two endpoints and successive bisection require only polynomially many comparisons to achieve (12.4): the necessary exponent and fractional precision are bounded by

\[
O\!\left(h\,\operatorname{bits}(\beta)+\log(1/\eta)+1\right).
\tag{12.28}
\]

The choices of \(\alpha\) and \(\gamma\) in (12.5) similarly use powers of two with polynomially bounded exponents and exact rational comparisons. The covariance in (12.7) is formed by rational matrix products and powers of \(\alpha\) of exponent at most \(2N\). Its entries therefore have polynomial bit length.

The scalar constants \(a,c,b,B,L_S,L_C\) have polynomial bit length. The \(N\) iterations of (12.18) apply one affine recurrence with fixed rational coefficients; the bit length grows at most linearly in \(N\) times the coefficient bit lengths. The same conclusion follows for \(\mathcal F,\overline H,\mathcal T\), and \(q\). The factor \((1-\beta)^{-1}\) has encoding length polynomial in that of the rational input \(\beta\).

Thus ordinary exact rational arithmetic constructs every output entry in polynomial time. There is no search over action words, no word-dependent choice of precision, no factorization of the input covariance, and no algebraic-number output. This completes the proof. ∎

The bounds are deliberately conservative. They can make the regularization very small and the transient coordinate scales large. The theorem controls their binary descriptions, which is sufficient for the following reduction; it makes no uniform conditioning or numerical-performance claim.

## 13. Hardness of the optimal first action with one fixed scalar sensor

The polynomial realization theorem yields a control-complexity consequence under a single installed sensor. This is a different decision problem from choosing a sensor set at design time for steady-state filtering [R7]. The proof below gives a direct reduction and does not assume an equivalence between those problems.

**Theorem 13.1 (constant-gap first-action hardness).** For rational time-homogeneous Kalman arms with one fixed scalar sensor, binary observation actions, price \(\lambda=1\), and the infinite discounted updated-covariance trace objective, it is NP-hard to determine the uniquely optimal first action. This remains true under all of the following promises:

1. \(A\) is invertible and is block diagonal with two upper bidiagonal blocks of equal length;
2. all its eigenvalues are distinct and belong to \((0,1/4]\);
3. \(Q=qI\) for a rational \(q>0\), \(R>0\), \(P-Q\succ0\), and \(C\) is entrywise strictly positive;
4. the scalar pair \((C,A)\) is observable;
5. the two optimal first-action values differ by more than \(2/5\).

The dimension and rational discount are part of the input, and the admissible policies include all nonanticipating observation-history randomized policies. The reduction has polynomial bit complexity. Moreover, for each pair of combinatorial size parameters \((k,p)\), the parameters \(A,Q,C,R,\beta\) can be held fixed across the constructed instances; only the initial covariance needs to encode the particular combinatorial instance.

This is an NP-hardness assertion, not an assertion that an unrestricted infinite-horizon decision problem belongs to NP. It does not assert hardness at a fixed discount, from a stationary covariance, with uniformly bounded numerical conditioning, or for deciding indexability itself.

### 13.1 A finite Gaussian comparison from exact cover

**Proof.** We reduce from the standard NP-complete Exact Cover by 3-Sets problem [R13]. An instance consists of a universe of \(3k\) elements and \(p\) three-element sets \(S_1,\ldots,S_p\). The question is whether exactly \(k\) of them partition the universe. We take \(k,p\ge1\); empty instances can be decided directly. Let \(b_i\in\{0,1\}^{3k}\) be the incidence vector of \(S_i\). Set

\[
\beta=1-\frac1{64p(k+1)},
\qquad
M=128(k+1)^2,
\qquad
r=\frac1{64k},
\qquad
r_0=k-\frac12.
\tag{13.1}
\]

Let \(X_1,\ldots,X_{3k}\) be independent centered Gaussian variables with variance \(M\), and let

\[
Z=\sum_{j=1}^{3k}X_j.
\]

At time zero, the available observation is \(Y_0=Z+\eta_0\), where \(\operatorname{Var}(\eta_0)=r_0\). At time \(i=1,\ldots,p\), it is

\[
Y_i=b_i^{\mathsf T}X+\eta_i,
\qquad \operatorname{Var}(\eta_i)=r.
\tag{13.2}
\]

All observation noises are independent of each other, the latent Gaussian vector, and controller randomization. Every observation is purchased before being seen. The terminal loss is \(\operatorname{Var}(Z\mid\mathcal H_{p+1})\), and the discounted charge for a purchase at time \(i\) is \(\beta^i\). Thus the common price is one. Denote the two first-action values of this finite experiment by \(G_0,G_1\).

For a deterministic late-purchase subset \(I\subseteq\{1,\ldots,p\}\), write

\[
t=|I|,
\qquad
v_I=\operatorname{Var}(Z\mid Y_i:i\in I),
\qquad
w(I)=\sum_{i\in I}\beta^i.
\tag{13.3}
\]

The policy reduction in Section 8.2 permits minimization over these subsets even though the original policy class allows full observed history and independent randomization.

If the selected sets miss an element \(j\), the corresponding \(X_j\) is independent of all purchased late observations and of every other latent coordinate. Hence

\[
v_I\ge M.
\tag{13.4}
\]

A collection of fewer than \(k\) three-sets necessarily misses an element. A collection of exactly \(k\) three-sets that misses no element has exactly \(3k\) incidences covering \(3k\) elements, so each element occurs exactly once. It is an exact cover. Consequently, in a NO instance, (13.4) holds for every \(I\) with \(|I|\le k\).

If the selected sets constitute an exact cover, then

\[
\sum_{i\in I}Y_i=Z+\sum_{i\in I}\eta_i.
\]

The displayed sum is an estimator of \(Z\) with mean squared error \(kr\). The conditional mean minimizes that error, so

\[
v_I\le kr=\frac1{64}.
\tag{13.5}
\]

For any \(t\) late observations, \(w(I)\ge t\beta^p\). Bernoulli's inequality gives

\[
\beta^p\ge1-\frac1{64(k+1)}.
\tag{13.6}
\]

Therefore at least \(k+1\) late observations cost at least \(k+63/64\), and at least \(k\) late observations cost more than \(k-1/64\).

Conditioning additionally on the early observation yields the variance

\[
f(v_I)=\frac{r_0v_I}{r_0+v_I}.
\tag{13.7}
\]

This is scalar Gaussian conditioning in either order, since \(\eta_0\) is independent of the late observations and the target. Along an adaptive path the covariance calculation conditions on the entire available history and independent random seed, not merely on the event of selecting \(I\). The same policy-reduction argument gives

\[
G_0=\min_I\{v_I+w(I)\},
\qquad
G_1=\min_I\left\{1+\frac{r_0v_I}{r_0+v_I}+w(I)\right\}.
\tag{13.8}
\]

### 13.2 Uniform bounds for both branches

In a YES instance, buying an exact cover and using (13.5) gives

\[
G_0\le k+\frac1{64}.
\tag{13.9}
\]

In a NO instance, every subset of size at most \(k\) has risk at least \(M>k+1\), while every subset of size at least \(k+1\) has charge at least \(k+63/64\). These two cases exhaust all subsets, proving

\[
G_0\ge k+\frac{63}{64}.
\tag{13.10}
\]

The first-one branch stays in a narrow common interval in every instance. Buying only the early observation is feasible and has cost

\[
1+\frac{r_0(3kM)}{r_0+3kM}<1+r_0=k+\frac12.
\tag{13.11}
\]

For a subset with fewer than \(k\) late observations, (13.4) and (13.7) imply

\[
\begin{split}
1+f(v_I)+w(I)
&\ge1+\frac{r_0M}{r_0+M}\\
&>1+r_0-\frac{r_0^2}{M}
>k+\frac12-\frac1{128}.
\end{split}
\tag{13.12}
\]

The last inequality uses \(r_0^2/M<1/128\). A subset with at least \(k\) late observations instead has total observation charges exceeding \(1+k-1/64>k+1/2\). Hence, regardless of the existence of an exact cover,

\[
k+\frac12-\frac1{128}\lt G_1\lt k+\frac12.
\tag{13.13}
\]

Combining the branch bounds gives

\[
\begin{array}{ll}
\text{YES:}&G_1-G_0>61/128,\\[2pt]
\text{NO:}&G_0-G_1>31/64.
\end{array}
\tag{13.14}
\]

Thus the early observation supplies an almost fixed comparator, while the first-zero branch decides whether a small collection of late observations covers all latent coordinates. Every branch bound covers all late subsets, including the optimum.

### 13.3 Rational compilation and constant action gap

Apply Theorem 12.1 to this experiment with scalar target, \(h=p\), and \(\epsilon=1/32\). The output dimension is \(D=2(p+2)\). At the positive price one, the common tail correction in (12.2) vanishes. The error in a branch difference is less than \(1/16\), so

\[
\begin{array}{ll}
\text{YES:}&V_1(P,1)-V_0(P,1)>53/128>2/5,\\[2pt]
\text{NO:}&V_0(P,1)-V_1(P,1)>27/64>2/5.
\end{array}
\tag{13.15}
\]

An algorithm identifying the uniquely optimal first action would therefore answer passive on YES instances and active on NO instances, deciding X3C. The input experiment has polynomially many rational entries of polynomial bit length. Theorem 12.1 supplies a polynomial-time rational compilation, rather than an unspecified continuity perturbation. It also supplies every regularity promise in the theorem. Because the target is scalar, the transition consists of exactly two equal-length upper bidiagonal blocks.

It remains to verify the assertion that only the initial covariance needs to vary with the instance. For fixed \((k,p)\), all four scalar parameters in (13.1) are fixed. In the construction of Section 12, let \(r_{\mathrm c}=\frac12\min(r,r_0)\) denote the common measurement variance. The information-coordinate variances are

\[
\operatorname{Var}(S_0)=3kM+r_0-r_{\mathrm c},
\qquad
\operatorname{Var}(S_i)=3M+r-r_{\mathrm c},
\quad i\ge1,
\tag{13.16}
\]

and the target variance is \(3kM\). Thus \(B_T,B_I,s,\alpha,\gamma\), and \(\operatorname{tr}P_0\) depend only on \((k,p)\). The scalar bounds and recurrence in Section 12, including the selected \(q\), have the same property. Consequently \(A,Q,C,R,\beta\) are identical across the constructed instances of that size.

The particular set intersections enter the information covariance through

\[
\operatorname{Cov}(b_i^{\mathsf T}X,b_j^{\mathsf T}X)
=M|S_i\cap S_j|.
\tag{13.17}
\]

They are retained in \(P_0\), and hence in \(P=P_0+2qI\). No other output parameter needs this information. This completes the proof. ∎

### 13.4 Consequences for value approximation

**Corollary 13.2 (additive approximation and the absence of a value FPTAS).** On the promised rational models in Theorem 13.1, computing an additive-\(1/8\) approximation to the optimal value \(V(P,1)=\min\{V_0(P,1),V_1(P,1)\}\) is NP-hard. Unless \(P=NP\), there is no deterministic fully polynomial-time approximation scheme for the optimal value in the usual certified multiplicative sense.

**Proof.** In the same reduction, (13.9) and the compilation error give

\[
\text{YES:}\qquad V(P,1)\le k+\frac3{64}.
\tag{13.18}
\]

For a NO instance, (13.10), (13.13), and the compilation error give

\[
\text{NO:}\qquad V(P,1)>k+\frac{59}{128}.
\tag{13.19}
\]

An estimate within \(1/8\) of the value separates these alternatives by comparison with \(k+1/4\): in a YES instance it is at most \(k+11/64\), while in a NO instance it exceeds \(k+43/128\).

The early-only finite policy and the compilation also give

\[
0\le V(P,1)\lt k+\frac{17}{32}\lt k+1.
\tag{13.20}
\]

A multiplicative value FPTAS run with requested relative accuracy \(1/[8(k+1)]\) would therefore achieve additive error at most \(1/8\). Its running time would be polynomial in the X3C input, since \(k\) is bounded by the explicitly given universe size. The first assertion then rules it out unless \(P=NP\). ∎

The corollary refers to an algorithm returning a certified approximate optimal value, or a feasible policy whose value can be evaluated to the stated precision. It does not claim constant-factor inapproximability. The complexity conclusions are deterministic; no implication excluding arbitrary randomized algorithms is inferred from \(P\ne NP\) alone.

### 13.5 Attribution and scope

The NP-completeness of X3C is established background [R13]. Incidence-query reductions from exact cover also occur in prior work, including the query-procurement construction in [R14]. That combinatorial reduction pattern is not a new principle here. The present proof is self-contained and adds strictly positive Gaussian noise, a uniform first-action comparator, and a polynomial rational transfer to an infinite discounted Kalman arm with one fixed scalar sensor.

The design-time sensor-selection and attack results in [R7] address different action spaces and steady-state objectives. They neither establish the specific promises of Theorem 13.1 nor need to be contradicted by them. The direct reduction is what justifies the new control-model conclusion.

The discount in (13.1) approaches one as the input size grows. The construction allows small covariance eigenvalues, small process noise, and nonnormal transient amplification despite its strictly bounded transition eigenvalues. Therefore this hardness result does not settle bounded-conditioning complexity or complexity under stationary initialization. The fixed-discount approximation question is answered positively in Section 14; exact first-action decisions without a specified gap remain outside that theorem.

## 14. Approximation when the discount is bounded away from one

Section 13 allows the discount to approach one with the input size. A complementary algorithmic result holds on the whole rational model class of Section 2 when the discount has any fixed upper bound strictly below one. The dimension may vary, the initial covariance may be arbitrary, and no quantitative stability margin or conditioning assumption is imposed. The algorithm produces a finite deterministic schedule followed by perpetual passivity, together with its exact rational infinite-horizon cost.

**Theorem 14.1 (uniform discounted approximation).** Fix a rational constant \(0\lt \overline\beta<1\). Consider explicitly given rational data \((A,Q,C,R,P,\lambda,\beta)\) satisfying the assumptions of Section 2 and \(0\lt \beta\le\overline\beta\). The dimension is part of the input.

1. If \(\lambda>0\), there is a deterministic fully polynomial-time approximation scheme: for every rational \(0\lt \epsilon\le1\), it returns a finite binary word \(w\) and the exact rational number
   \[
   U=J_\lambda(w0^\infty;P)
   \quad\text{with}\quad
   V(P,\lambda)\le U\le(1+\epsilon)V(P,\lambda).
   \tag{14.1}
   \]
   Its running time is polynomial in the total input encoding length and \(1/\epsilon\). The word and the exact value have polynomial encoding length in the model input length and the encoding length of \(\epsilon\).
2. If \(\lambda>0\), given a rational \(\gamma>0\) and the promise
   \[
   |V_1(P,\lambda)-V_0(P,\lambda)|\ge\gamma\lambda,
   \tag{14.2}
   \]
   the uniquely optimal first action can be identified in deterministic time polynomial in the input encoding length and \(\max\{1,1/\gamma\}\). In particular, this is a polynomial-time promise problem for every fixed \(\gamma>0\). At price one, (14.2) is the usual fixed additive-gap promise.
3. If \(\lambda=0\), perpetual activity is optimal. A finite active prefix followed by perpetual passivity, and its exact rational cost, satisfy (14.1) and can be computed in time polynomial in the input encoding length and the encoding length of \(\epsilon\).

The policies and values in this theorem are compared with the full observation-history and independently randomized policy class of Section 2. The theorem makes no multiplicative approximation assertion for negative prices, for which the optimal value need not be positive.

The proof separates the horizon over which observation choices are enumerated from the longer horizon over which a specified schedule is evaluated. After the decision horizon, observing at every step can only reduce covariance costs; its remaining observation charges are controlled without any dependence on the covariance scale. A passive continuation at a later horizon permits exact rational evaluation. A further passive-prefix search converts the resulting additive approximation into a relative one even when the optimal value is extremely small.

### 14.1 Normalization and exact uniform bounds

For \(\lambda>0\), replace \((P,Q,R)\) by \((P/\lambda,Q/\lambda,R/\lambda)\), leaving \(A,C,\beta\) unchanged. The normalized Riccati trajectory is the original trajectory divided by \(\lambda\), and its price-one cost is the original cost divided by \(\lambda\). This rational transformation has polynomial encoding length. Consequently it suffices to prove the positive-price assertions at \(\lambda=1\). All quantities until Section 14.6 refer to this normalized model.

Let

\[
H_0-A^{\mathsf T}H_0A=I,
\qquad
\Sigma-A\Sigma A^{\mathsf T}=Q,
\qquad
M(X)=\operatorname{tr}(XH_0)+\operatorname{tr}\Sigma.
\tag{14.3}
\]

Schur stability gives the unique positive definite solutions

\[
H_0=\sum_{j\ge0}(A^{\mathsf T})^jA^j,
\qquad
\Sigma=\sum_{j\ge0}A^jQ(A^{\mathsf T})^j.
\tag{14.4}
\]

For every covariance trajectory beginning at \(X\succeq0\), Lemma 2.1 and the passive comparison (2.5) imply

\[
\operatorname{tr}P_t
\le\operatorname{tr}\bigl(A^tX(A^{\mathsf T})^t\bigr)
  +\operatorname{tr}\Sigma
\le M(X),\qquad t\ge0.
\tag{14.5}
\]

The last inequality holds because the initial-state trace is one nonnegative summand of \(\operatorname{tr}(XH_0)\). Both equations in (14.3) are nonsingular rational linear systems in \(d^2\) unknowns. Exact elimination therefore computes \(H_0,\Sigma\), and \(M(X)\) with polynomial binary length and in polynomial time. A determinant bound justifying this arithmetic assertion is given below; no estimate of a real eigenvalue or numerical stability margin is needed.

The positive rational number

\[
\ell(X)=\operatorname{tr}F_1(X)>0
\tag{14.6}
\]

is a lower bound for \(V(X,1)\): either first-action covariance dominates \(F_1(X)\), and all stage costs are nonnegative. Strict positivity uses \(Q\succ0\) and \(R>0\), as in Lemma 2.1. It follows that \(\log^+(M(X)/\ell(X))\) is polynomially bounded by the encoding length of the rational model and \(X\). Here \(\log^+z=\max\{0,\log z\}\).

### 14.2 An additive subroutine with separate decision and evaluation horizons

For rational \(\delta>0\), choose integers \(h\ge1\) and \(N\ge h\) by

\[
\frac{\beta^h}{1-\beta}\le\frac\delta2,
\qquad
\frac{\beta^NM(X)}{1-\beta}\le\frac\delta2.
\tag{14.7}
\]

The least eligible integers can be found by successive exact rational comparisons. For each word \(v\in\{0,1\}^h\), form the schedule

\[
u(v)=v\,1^{N-h}0^\infty.
\tag{14.8}
\]

Its infinite cost is rational and is evaluated exactly by Lemma 3.2 at the end of the length-\(N\) prefix. Let \(\operatorname{Add}(X,\delta)\) return a minimizing schedule in (14.8) and its cost \(U_\delta(X)\). For \(a\in\{0,1\}\), define \(\operatorname{Add}_a\) in the same way, restricting the enumeration to \(v_0=a\), and write its output cost as \(U_{a,\delta}(X)\).

**Lemma 14.2 (certified additive approximation).** These outputs satisfy

\[
V(X,1)\le U_\delta(X)\le V(X,1)+\delta,
\qquad
V_a(X,1)\le U_{a,\delta}(X)\le V_a(X,1)+\delta.
\tag{14.9}
\]

**Proof.** Lemma 2.3 supplies an optimal deterministic schedule, either unrestricted or with its first action prescribed. Keep its first \(h\) actions and replace every later action by activity. Starting at the common covariance at time \(h\), order preservation and \(F_1\preceq F_0\) imply that every subsequent covariance of the modified schedule is no larger than the corresponding original covariance. The increase in observation charges is at most

\[
\sum_{t=h}^\infty\beta^t=\frac{\beta^h}{1-\beta}.
\tag{14.10}
\]

Next replace the active tail beginning at time \(N\) by passivity. Up to time \(N\) the covariances agree. From that time onward, the increase in covariance cost is at most the entire covariance cost of the new tail, which is bounded by \(\beta^NM(X)/(1-\beta)\) using (14.5). The removal of positive observation charges cannot increase the cost. Thus the schedule (14.8) with the selected optimal prefix costs at most the optimum plus \(\delta\). It appears in the appropriate enumeration because \(h\ge1\) preserves the prescribed first action. Minimization cannot raise this bound, and feasibility gives both lower bounds in (14.9). \(\square\)

The decision horizon in (14.7) depends on \(\delta,\beta\), but not on \(M(X)\). This distinction is needed for a binary-complexity statement: a direct enumeration through a horizon selected from the full covariance-tail bound could have running time polynomial in a covariance magnitude that is exponential in its input length.

### 14.3 Polynomial bit complexity of exact trajectory evaluation

Rationality of a Riccati trajectory alone does not bound the cost of computing it. The following finite Gaussian representation controls the lengths of all reduced fractions.

**Lemma 14.3 (exact finite-path arithmetic).** Let \(B\) be the total binary encoding length of rational model data, including \(\beta\) and the price. For a specified binary word of length \(N\), every covariance on the word, its finite discounted cost, and its exact cost with a passive tail have polynomial binary length in \(B,d,N\). All can be computed in deterministic polynomial bit time.

**Proof.** Let \(D\) be the product of the positive denominators of the input entries, so \(\log_2D\le B\). Give every potential observation \(y_i=Cx_i+v_{i-1}\), \(1\le i\le N\), a coordinate, whether or not the fixed word buys it. The unconditioned state cross covariances are

\[
\Gamma_{ij}=A^iP(A^{\mathsf T})^j+
\sum_{s=0}^{\min(i,j)-1}
A^{i-1-s}Q(A^{\mathsf T})^{j-1-s},
\qquad 0\le i,j\le N.
\tag{14.11}
\]

No covariance factorization is needed to compute these matrices. Every entry in the joint covariance of \((x_t,y_1,\ldots,y_t)\), for \(t\le N\), can be put over the common denominator \(q=D^{2N+3}\). The integer numerators have

\[
B_N=O\bigl((N+1)(B+\log(d+N+1))\bigr)
\tag{14.12}
\]

bits. To see this, each entry of \(A^r\) has denominator dividing \(D^r\) and a numerator with \(O(r(B+\log d)+1)\) bits. Formula (14.11), together with
\(\operatorname{Cov}(x_t,y_i)=\Gamma_{ti}C^{\mathsf T}\) and
\(\operatorname{Cov}(y_i,y_j)=C\Gamma_{ij}C^{\mathsf T}+R\mathbf1_{i=j}\), uses at most \(2N+3\) input denominators in a summand. Matrix multiplication and the displayed sums give (14.12).

At time \(t\), retain the \(k\le N\) observations bought by the fixed word. Write their joint covariance with \(x_t\) as

\[
\frac1q
\begin{pmatrix}G&B_t\\B_t^{\mathsf T}&E\end{pmatrix}.
\]

The observation covariance is positive definite, since the independent measurement noises contribute \(RI_k\). Gaussian conditioning therefore gives

\[
P_t=\frac1q\left(G-B_tE^{-1}B_t^{\mathsf T}\right).
\tag{14.13}
\]

For \(k=0\), simply use \(P_t=\Gamma_{tt}\). Hadamard's determinant inequality bounds the lengths of \(\det E\) and every cofactor by \(O(k(B_N+\log(k+1)))\). Substituting the adjugate formula in (14.13) shows that each reduced posterior entry has numerator and denominator lengths

\[
O\bigl((N+1)^2(B+\log(d+N+1))\bigr).
\tag{14.14}
\]

Exact fraction-free elimination computes the required Schur complements in polynomial bit time. Alternatively, (14.14) bounds every reduced intermediate covariance in sequential Riccati evaluation; reducing fractions after each operation then also gives a polynomial-time calculation. Each matrix update uses polynomially many rational operations, and the intermediate sums and products within an update have polynomial length.

For the passive tail, the equation \(H-\beta A^{\mathsf T}HA=I\) in Lemma 3.2 is a nonsingular rational system in \(d^2\) unknowns. Clearing its coefficient denominators produces an integer system with polynomial-size coefficients. The same determinant and cofactor bound gives a polynomial-length rational solution, computable by exact elimination. This reasoning also applies to \(H_0\) and \(\Sigma\) in (14.3). Lemma 3.2 consequently evaluates the passive tail with polynomially many rational operations. Finally, \(\beta^t\) has \(O(NB)\) bits for \(t\le N\); summing \(N\) discounted costs preserves a polynomial length bound, even if all denominators are multiplied. \(\square\)

For \(\eta=-\log\overline\beta>0\) and \(c_{\overline\beta}=\log2/\eta\), the least horizons in (14.7), when \(0\lt \delta\le1\), obey

\[
\begin{split}
h&\le1+\frac{\log\bigl(2/((1-\overline\beta)\delta)\bigr)}\eta,\\
N&\le\max\left\{h,\;1+
\frac{\log^+\bigl(2M(X)/((1-\overline\beta)\delta)\bigr)}\eta\right\},\\
2^h&\le2\left(\frac{2}{(1-\overline\beta)\delta}\right)^{c_{\overline\beta}}.
\end{split}
\tag{14.15}
\]

The logarithms are used only to prove bounds; the implementation uses rational comparisons. The evaluation horizon is polynomial in the encoded input length and \(\log(1/\delta)\). Lemma 14.3 thus proves that both additive subroutines run in time

\[
\operatorname{poly}_{\overline\beta}
\bigl(B+\operatorname{bits}(\delta)+\log(1/\delta)\bigr)
\,\delta^{-c_{\overline\beta}},
\qquad 0\lt \delta\le1.
\tag{14.16}
\]

The displayed constant may depend on the fixed \(\overline\beta\); all exact arithmetic uses the instance's actual rational \(\beta\).

### 14.4 From additive to multiplicative approximation

Applying the additive subroutine directly with \(\delta=\epsilon\ell(P)\) would not give an FPTAS: \(\ell(P)\) can be exponentially small in its encoding length. Instead, a coarse additive call identifies any initially necessary passive decisions until the remaining value has a fixed positive lower bound, or until its total possible contribution is negligible.

Write \(P_0=P\), \(M_0=M(P_0)\), and \(L_0=\ell(P_0)>0\). Choose the least integer \(K\ge0\) satisfying

\[
\frac{\beta^KM_0}{1-\beta}\le\epsilon L_0.
\tag{14.17}
\]

Starting at the current state \(P_0\), perform the following computation for \(t=0,\ldots,K-1\).

* Compute \(U_t\) by \(\operatorname{Add}(P_t,1/4)\).
* If \(U_t<1\), record a passive decision and set \(P_{t+1}=F_0(P_t)\).
* If \(U_t\ge1\), compute a schedule and cost \(U_t^{\mathrm f}\) by \(\operatorname{Add}(P_t,3\epsilon/4)\), prepend the \(t\) recorded passive decisions, and return that schedule and its exact cost.

If all \(K\) iterations record passivity, return perpetual passivity and its exact value \(W(P_0)\). Each coarse test is applied to the current state before its next action is selected.

**Correctness.** Every active-first schedule at \(X\) has cost at least

\[
1+\operatorname{tr}F_1(X)>1.
\tag{14.18}
\]

If the coarse call returns \(U_t<1\), feasibility gives \(V(P_t,1)\le U_t<1\), so the uniquely optimal first action is passive. In particular,

\[
V(P_t,1)=\operatorname{tr}P_{t+1}+\beta V(P_{t+1},1).
\tag{14.19}
\]

If \(t\) initial passive actions have been recorded, put

\[
D_t=\sum_{j=0}^{t-1}\beta^j\operatorname{tr}P_{j+1}.
\]

Repeated use of (14.19) gives the exact relation

\[
V(P_0,1)=D_t+\beta^tV(P_t,1).
\tag{14.20}
\]

Suppose that the procedure stops at a coarse value \(U_t\ge1\). By (14.9),

\[
V(P_t,1)\ge U_t-\frac14\ge\frac34.
\]

The fine call therefore has excess at most
\(3\epsilon/4\le\epsilon V(P_t,1)\). The returned whole-schedule value is
\(U=D_t+\beta^tU_t^{\mathrm f}\), so (14.20) and \(D_t\ge0\) imply

\[
0\le U-V(P_0,1)
\le\epsilon\beta^tV(P_t,1)
\le\epsilon V(P_0,1).
\tag{14.21}
\]

If all \(K\) actions are certified passive, (14.20) at \(t=K\) instead yields

\[
\begin{split}
0\le W(P_0)-V(P_0,1)
&=\beta^K\bigl(W(P_K)-V(P_K,1)\bigr)\\
&\le\frac{\beta^KM_0}{1-\beta}
\le\epsilon L_0\le\epsilon V(P_0,1).
\end{split}
\tag{14.22}
\]

The middle bound uses (14.5) for the passive trajectory beginning at the original \(P_0\): all of its later covariances, including the continuation from \(P_K\), have trace at most \(M_0\). Nonnegativity gives \(V(P_K,1)\ge0\). This proves the approximation guarantee in both cases.

**Running time and output length.** The rational quantities \(M_0,L_0\) have polynomial encoding length. Consequently

\[
K\le1+
\frac{\log^+\bigl(M_0/((1-\overline\beta)\epsilon L_0)\bigr)}
{-\log\overline\beta}
\tag{14.23}
\]

is polynomial in the model input length and \(\log(1/\epsilon)\). Every current covariance is \(P_t=F_0^t(P_0)\), whose reduced rational entries have polynomial length for \(t\le K\), by either (2.5) or Lemma 14.3. In addition, \(\operatorname{tr}P_t\le M_0\) and positivity imply the common bound

\[
M(P_t)\le M_0\operatorname{tr}H_0+\operatorname{tr}\Sigma.
\tag{14.24}
\]

The right-hand side is a polynomial-length rational independent of \(t\). Thus every evaluation horizon of a coarse or fine call is bounded by a polynomial in the original input length and \(\log(1/\epsilon)\); successive calls do not conceal growing numerical scales.

There are at most \(K\) coarse calls with constant accuracy \(1/4\), and at most one fine call with accuracy \(3\epsilon/4\). Equations (14.15)–(14.16) bound the total running time by

\[
\operatorname{poly}_{\overline\beta}
\bigl(B+\operatorname{bits}(\epsilon)+\log(1/\epsilon)\bigr)
\,\epsilon^{-c_{\overline\beta}}.
\tag{14.25}
\]

The selected schedule has a prefix of at most \(K+N\) actions before perpetual passivity. Lemma 14.3 gives polynomial binary length for its exact rational value. Multiplying that value by the original positive price completes part 1 of Theorem 14.1. In particular, an interval \([U/(1+\epsilon),U]\) containing the optimum is available with rational endpoints.

### 14.5 First-action promises

Under the normalized promise \(|V_1(P,1)-V_0(P,1)|\ge\gamma\), call both constrained additive subroutines with

\[
\delta=\min\{1,\gamma/2\}.
\tag{14.26}
\]

Return the first action with smaller output cost. If \(a\) is the truly optimal first action, then

\[
U_{a,\delta}\le V_a+\delta
\lt V_{1-a}\le U_{1-a,\delta}.
\]

The strict middle inequality holds because \(\delta\lt \gamma\). The algorithm therefore returns the uniquely optimal action. Formula (14.16) proves the running-time assertion in part 2. Dividing the original costs by \(\lambda\) gives exactly the promise (14.2).

The price normalization is material to the statement. With an unbounded positive price given in binary, a fixed absolute gap in the original cost units need not be a fixed normalized gap. The theorem asserts polynomial time for fixed \(\gamma\) in (14.2), and in particular for a fixed additive gap at \(\lambda=1\); it does not assert polynomial time for an arbitrary fixed absolute gap with unrestricted encoded \(\lambda\).

### 14.6 Zero price and relation to the hardness theorem

At \(\lambda=0\), the always-active covariance is no larger at any time than the covariance under any other schedule. Hence perpetual activity is optimal. With the unnormalized data, retain the positive lower bound \(L_0=\operatorname{tr}F_1(P_0)\) and the trace bound \(M_0\). Choose \(N\) so that

\[
\frac{\beta^NM_0}{1-\beta}\le\epsilon L_0.
\tag{14.27}
\]

The policy \(1^N0^\infty\) agrees with the optimum through time \(N\). Its excess is at most the left side of (14.27), and hence at most \(\epsilon V(P_0,0)\). The horizon is polynomial in the encoded input and \(\log(1/\epsilon)\), and Lemma 14.3 computes its exact value. There is no enumeration in this case. This proves part 3 and completes the theorem. \(\square\)

The constants and polynomial degree in (14.25) need not remain bounded when \(\overline\beta\) tends to one. For a single actual discount \(\beta\), the decision-horizon estimate uses the exponent \(\log2/(-\log\beta)\). It diverges as \(\beta\uparrow1\), and the decision horizon itself contains a factor \(1/(-\log\beta)\). The discounts in (13.1) have precisely the excluded behavior: they have no fixed upper bound below one as the combinatorial input grows. Theorem 14.1 therefore coexists with both the constant-gap first-action hardness and the value-FPTAS obstruction in Section 13.

The algorithm requires neither a fixed dimension nor an eigenvalue separation for \(A\), bounded covariance magnitudes, stationary initialization, observability, or indexability. Its positive-price action guarantee is a promise result with a specified gap, rather than an exact decision procedure for arbitrarily small action differences. Its value output is the exact cost of an explicitly returned feasible schedule, rather than an unevaluated policy description.

### 14.7 Finite arithmetic diagnostics

The standard-library script `scripts/verify_approximation.py` implements the decision/evaluation-horizon algorithm with exact rational arithmetic. Its finite cases include very small optimal values relative to price, a large initial covariance, a near-unit scalar transition, and strongly nonnormal matrix dynamics. Unrestricted finite action trees supply independent lower bounds; exact Gaussian batch-conditioning Schur complements separately check the returned trajectories and costs. The output is in `results/approximation_results.json`. These finite diagnostics check arithmetic and indexing, including prescribed first actions and zero price; the arbitrary-dimension and binary-complexity guarantees rest on the proof above.

## References

- **[R1]** Christopher R. Dance and Tomi Silander. *When are Kalman-Filter Restless Bandits Indexable?* Advances in Neural Information Processing Systems 28, 2015. [Official paper](https://proceedings.neurips.cc/paper/2015/file/6d70cb65d15211726dcce4c0e971e21c-Paper.pdf); [arXiv:1509.04541](https://arxiv.org/abs/1509.04541).
- **[R2]** Christopher R. Dance and Tomi Silander. *Optimal Policies for Observing Time Series and Related Restless Bandit Problems.* Journal of Machine Learning Research 20(35):1–93, 2019. [Journal page](https://jmlr.org/papers/v20/17-185.html); [full text](https://jmlr.org/papers/volume20/17-185/17-185.pdf).
- **[R3]** Jerome Le Ny, Eric Feron, and Munther A. Dahleh. *Scheduling Continuous-Time Kalman Filters.* IEEE Transactions on Automatic Control 56(6):1381–1394, 2011. [DOI:10.1109/TAC.2010.2095970](https://doi.org/10.1109/TAC.2010.2095970); [author-hosted final text](https://web.mit.edu/~dahleh/www/pubs/Pubs.LeNy2011.pdf).
- **[R4]** *Non-Myopic Beam Scheduling for Multiple Smart-Target Tracking in Phased Array Radar Networks.* Sensors 24(23):7755, 2024. [DOI:10.3390/s24237755](https://doi.org/10.3390/s24237755).
- **[R5]** Jose Niño-Mora. *A Verification Theorem for Threshold-Indexability of Real-State Discounted Restless Bandits.* Mathematics of Operations Research. [DOI:10.1287/moor.2019.0998](https://doi.org/10.1287/moor.2019.0998).

- **[R6]** Nima Akbarzadeh and Aditya Mahajan. *Conditions for indexability of restless bandits and an \(O(K^3)\) algorithm to compute Whittle index.* Advances in Applied Probability 54(4):1164–1192, 2022. [DOI:10.1017/apr.2021.61](https://doi.org/10.1017/apr.2021.61); [author-hosted corrected text](https://cim.mcgill.ca/~adityam/projects/bandits/journal/restless-bandits-corrected.pdf). The published corrigendum is [DOI:10.1017/apr.2022.77](https://doi.org/10.1017/apr.2022.77), Advances in Applied Probability 55(4):1473–1474, 2023.

- **[R7]** Lintao Ye, Nathaniel Woodford, Sandip Roy, and Shreyas Sundaram. *On the Complexity and Approximability of Optimal Sensor Selection and Attack for Kalman Filtering.* IEEE Transactions on Automatic Control 66(5):2146–2161, 2021. [DOI:10.1109/TAC.2020.3007383](https://doi.org/10.1109/TAC.2020.3007383); [author manuscript](https://arxiv.org/pdf/2003.11951).
- **[R8]** Syed Talha Jawaid and Stephen L. Smith. *Submodularity and greedy algorithms in sensor scheduling for linear dynamical systems.* Automatica 61:282–288, 2015. [DOI:10.1016/j.automatica.2015.08.022](https://doi.org/10.1016/j.automatica.2015.08.022); [author manuscript](https://ece.uwaterloo.ca/~sl2smith/papers/2015Aut_Greedy_Submodularity.pdf).
- **[R9]** Luiz F. O. Chamon, George J. Pappas, and Alejandro Ribeiro. *Approximate Supermodularity of Kalman Filter Sensor Selection.* IEEE Transactions on Automatic Control, 2021. [DOI:10.1109/TAC.2020.2973774](https://doi.org/10.1109/TAC.2020.2973774); [author manuscript](https://arxiv.org/pdf/1912.03799).
- **[R10]** Giorgio Picci. *Stochastic Realization of Gaussian Processes.* Proceedings of the IEEE 64(1):112–122, 1976. [Author-hosted original paper](https://www.dei.unipd.it/~picci/Files/PUBLICATIONS/MISC%20JOURNAL%20ARTICLES%20/PICCI_IEEE_Proc_76.pdf). No DOI is asserted here.
- **[R11]** Ivan Markovsky, Jan Goos, Konstantin Usevich, and Rik Pintelon. *Realization and identification of autonomous linear periodically time-varying systems.* Automatica 50(6):1632–1640, 2014. [DOI:10.1016/j.automatica.2014.04.003](https://doi.org/10.1016/j.automatica.2014.04.003); [author manuscript](https://imarkovs.github.io/publications/pltv-rev3.pdf).

[R12] S. Kar, B. Sinopoli, and J. M. F. Moura. “Kalman Filtering With Intermittent Observations: Weak Convergence to a Stationary Distribution.” *IEEE Transactions on Automatic Control* 57(2):405–420, 2012. DOI: [10.1109/TAC.2011.2161834](https://doi.org/10.1109/TAC.2011.2161834). [Author manuscript](https://arxiv.org/pdf/0903.2890).

[R13] M. R. Garey and D. S. Johnson. *Computers and Intractability: A Guide to the Theory of NP-Completeness*. W. H. Freeman, 1979. Problem SP2: Exact Cover by 3-Sets.

[R14] C. Li, D. Y. Li, G. Miklau, and D. Suciu. “A Theory of Pricing Private Data.” *ACM Transactions on Database Systems*, 2014. [Author manuscript](https://people.cs.umass.edu/~miklau/assets/pubs/markets/Li14Theory_TODS.pdf); [author publication record](https://people.cs.umass.edu/~miklau/publications.html).

[R15] F. Rosenthal, B. Noack, and U. D. Hanebeck. “Scheduling of Measurement Transmission in Networked Control Systems Subject to Communication Constraints.” *2018 American Control Conference*, pp. 5730–5736, 2018. DOI: [10.23919/ACC.2018.8431107](https://doi.org/10.23919/ACC.2018.8431107). [Author manuscript](https://isas.iar.kit.edu/pdf/ACC18_Rosenthal.pdf).

[R16] V. Tzoumas, A. Jadbabaie, and G. J. Pappas. “Near-Optimal Sensor Scheduling for Batch State Estimation: Complexity, Algorithms, and Limits.” *2016 IEEE 55th Conference on Decision and Control*, pp. 2695–2702, 2016. DOI: [10.1109/CDC.2016.7798669](https://doi.org/10.1109/CDC.2016.7798669). [Institutional manuscript record](https://dspace.mit.edu/entities/publication/6a5a6216-f5bc-48d8-b825-cf17247a2014).

[R17] M. Hibbard, K. Tuggle, and T. Tanaka. “Point-Based Value Iteration and Approximately Optimal Dynamic Sensor Selection for Linear-Gaussian Processes.” *IEEE Control Systems Letters* 5(6):2192–2197, 2021. DOI: [10.1109/LCSYS.2020.3047729](https://doi.org/10.1109/LCSYS.2020.3047729). [Author manuscript, arXiv:2012.12842v1](https://arxiv.org/html/2012.12842v1).

[R18] C. Reisinger and J. Tam. “Markov Decision Processes with Observation Costs: Framework and Computation with a Penalty Scheme.” *Mathematics of Operations Research* 50(2):1305–1332, 2025; online publication 23 May 2024. DOI: [10.1287/moor.2023.0172](https://doi.org/10.1287/moor.2023.0172). [Author manuscript, arXiv:2201.07908v3](https://arxiv.org/html/2201.07908v3).

[R19] M. P. Vitus, W. Zhang, A. Abate, J. Hu, and C. J. Tomlin. “On efficient sensor scheduling for linear dynamical systems.” *Automatica* 48(10):2482–2493, 2012. DOI: [10.1016/j.automatica.2012.06.092](https://doi.org/10.1016/j.automatica.2012.06.092). [Author manuscript](https://www.cs.ox.ac.uk/people/alessandro.abate/publications/VZAHT12.pdf).

## Appendix A. Exact certificate and reproducible arithmetic

For the upper-bidiagonal \(A=\delta I+N\), set \(\delta=1/20\) and \((a_1,a_2,a_3)=(3,3,3/2)\). The entries of the Stein solution can be calculated without a numerical solver by the recurrence
\[
(1-\beta\delta^2)H_{ij}=\mathbf1_{i=j}
 +\beta\delta a_{j-1}H_{i,j-1}
 +\beta\delta a_{i-1}H_{i-1,j}
 +\beta a_{i-1}a_{j-1}H_{i-1,j-1},
\tag{A.1}
\]
where nonexistent terms are zero and entries are filled in increasing row and column order. Each referenced entry has already been computed. This follows by expanding \(A^{\mathsf T}HA\), and \(1-\beta\delta^2=3991/4000>0\). Substitution back into the matrix equation verifies the solution independently of the recurrence.

For a prefix, begin at the rational matrix \(P\), apply (2.2) three times, and add its three discounted traces and observation charges. For the upper bound, use (3.3) at its terminal covariance. Every displayed interval is checked by cross multiplication of positive denominators. The following appendix tables record the exact rational values; decimal intervals in the main text are only more readable presentations of these same comparisons.

### A.1 Exact true-noise prefix values

| Word | Price 250 | Price 500 |
|---|---:|---:|
| 000 | 736228584831/400000000 | 736228584831/400000000 |
| 001 | 103511638172884676939931/117187458054400000000 | 127242098428900676939931/117187458054400000000 |
| 010 | 104889739957309983291/95444998400000000 | 126364864597309983291/95444998400000000 |
| 011 | 59490896050730579003258938193623251/93683861006771948874784000000000 | 99540746631125587147229098193623251/93683861006771948874784000000000 |
| 100 | 20380573696983931/28166400000000 | 27422173696983931/28166400000000 |
| 101 | 3189255296151323505810044143/4225824723267360000000000 | 5101440983429803905810044143/4225824723267360000000000 |
| 110 | 9472046898324132111553597/13620275498592000000000 | 15941677760155332111553597/13620275498592000000000 |
| 111 | 70153179015415798986740085610584873773/95601611009170678953244435200000000 | 134923270474128933977563190458584873773/95601611009170678953244435200000000 |

### A.2 Exact infinite feasible costs and positive margins

At price 250, the wrong-first minimum is attained in the prefix table by word 110. The feasible word is 011, followed by perpetual passivity. Its exact infinite cost is

\[
\frac{62149026922663496728277561553420639440927442339675324009}{94431501000898771557891057585587240422305754894000000}.
\]

The wrong-first lower bound minus this cost is

\[
\frac{23986368751783598419075360687539632343736363513149599714613188465362859}{643091529688903731410387466474276217378016946188573397054624000000000}>0.
\]

At price 500, the wrong-first minimum is attained in the prefix table by word 011. The feasible word is 100, followed by perpetual passivity. Its exact infinite cost is

\[
\frac{71173390485496882482909911279650}{70977951837388820225297701431}.
\]

The wrong-first lower bound minus this cost is

\[
\frac{397400298617760369090698956458327670071731996178787031897572181}{6649488574479287898020456710946711121577082036615904000000000}>0.
\]

The witness matrices, all positive principal minors, the passive predecessor, and exact entries of the Stein solution are also provided in `results/exact_certificate.json`. The standard-library verifier `scripts/verify_exact.py` uses rational addition, multiplication, division, and elimination; no floating-point sign decision or numerical solver is used. A separately implemented symbolic calculation agrees exactly on both infinite upper bounds. Displayed floating-point numbers in console summaries are not used in any assertion.

## Appendix B. Exact four-dimensional weighted-shift comparison

In the nilpotent model of Corollary 7.4, the actual-noise prefix cost is \(c_w+\lambda s_w\). The exact coefficients are:

| Word | \(c_w\) | \(s_w\) |
|---|---:|---:|
| 000 | 17233573/10000 | 0 |
| 001 | 440838737941/638830000 | 81/100 |
| 010 | 41184509183/48710000 | 9/10 |
| 011 | 1927873003521072481/9404736490030000 | 171/100 |
| 100 | 25627614973/55010000 | 1 |
| 101 | 933415835304045641/3090207818830000 | 181/100 |
| 110 | 182994696478493083/832376718710000 | 19/10 |
| 111 | 7226390441300225235426295681/128435961256033632995030000 | 271/100 |

At price 250, word 011 is the unique minimizer; its gap to the next best prefix is exactly 24407188521909795856080319649/391414184995168701473065000, which is positive. Adding the common optimal discounted tail 897399/40000 gives infinite cost 24637571524177233121/37618945960120000.

At price 500, word 100 is the unique minimizer; its gap to the next best prefix is exactly 2434609750852863023031/25867727715827515000, which is positive. Adding the common optimal discounted tail 897399/40000 gives infinite cost 217467051791/220040000.


## Appendix C. Passive stationary covariance of the four-dimensional example

The following exact matrix is the solution used in Proposition 10.1:
\[
\Sigma=\begin{pmatrix}
\frac{6240765626968676}{2208425440653831}&\frac{2022119705680}{16604702561307}&\frac{220462400}{124847387679}&\frac{16000}{938702163}\\
\frac{2022119705680}{16604702561307}&\frac{12819008428}{41615795893}&\frac{7823120}{938702163}&\frac{800}{7057911}\\
\frac{220462400}{124847387679}&\frac{7823120}{938702163}&\frac{77052}{2352637}&\frac{40}{53067}\\
\frac{16000}{938702163}&\frac{800}{7057911}&\frac{40}{53067}&\frac{4}{399}
\end{pmatrix}.
\tag{C.1}
\]
Substitution into \(\Sigma-A\Sigma A^{\mathsf T}=Q\) gives an exact zero residual. The trace gives (10.1). In particular, \(\Sigma_{22}=12819008428/41615795893\lt 6=P_{22}\), so the example covariance \(P\) is not below \(\Sigma\) in Loewner order. Positive definiteness also follows directly from the convergent covariance series, independently of this rational display.


# Supplement B. Complete preceding fixed-discount two-sensor hardness result

The following text is retained verbatim and establishes the broader, unnormalized fixed-discount hardness comparison used above.

# Fixed-discount hardness of Kalman scheduling with two competing sensors

## Abstract

An infinite-horizon discounted Kalman scheduling problem can be inapproximable even with two fixed scalar sensors, one observation per slot and discount one half. We prove that any fixed-factor approximation of its optimal trace value is NP-hard for rational stable invertible systems, with positive process and observation noise and both sensors individually observable. The proof compiles a binary subset-sum experiment into a single time-invariant system. One delay chain places a terminal estimation loss at a prescribed time and two other chains deliver the competing observations. Rational perturbations preserve the promised finite comparison and make the complete system regular. The result identifies a computational role of conflicting observation opportunities at a fixed discount.

## 1. Model and result

Let the state satisfy $x_t=A x_{t-1}+w_t$ for $t\ge1$. The initial state is Gaussian with covariance $P\succeq0$. Each $w_t$ is centered Gaussian with covariance $Q\succ0$ and each $v_{j,t}$ is centered Gaussian with variance $R>0$. The initial state and all process and observation noises are mutually independent, including across times and sensors. At each time, using only previous observations, the controller may buy at most one of $C_1 x_t+v_{1,t}$ and $C_2 x_t+v_{2,t}$. There is no observation price. Let $P_t$ be the posterior covariance after the action at time $t$ and let
\[
 V=\inf\mathbb E\sum_{t\ge1}2^{-(t-1)}{\rm tr}(P_t)
\]
over all admissible policies, with independent randomization permitted.

**Theorem.** For every fixed real $L\ge1$, computing a value within multiplicative factor $L$ of $V$ is NP-hard. This holds for rational data with $A$ Schur stable and invertible, $Q\succ0$, $R>0$, and both $(A,C_1)$ and $(A,C_2)$ observable. Both sensors remain fixed in time. The result also rules out returning a deterministic schedule of cost within factor $L$ whose finite initial actions can be read in polynomial time. The hardness is for binary encoding with dimension part of the input.

The covariance along a realized sequence of actions is the deterministic Riccati trajectory of that sequence. Decisions only use information already in the conditioning, and do not observe the measurement prior to deciding whether to obtain it. Thus history-dependent randomized policies cannot improve the infimum over deterministic action sequences. This argument also applies to the ideal experiments below, where the process noise can vanish but each purchased observation has strictly positive measurement noise.

## 2. A finite competing-observation experiment

Take an instance of Subset Sum with $h\ge1$ positive integer entries $a_i$ and nonnegative integer target $b$. Let $Z\sim N(0,I_{h+1})$, let $e_i$ denote coordinate vectors, and put
\[
 \ell_{i,1}=e_i,\quad \ell_{i,2}=e_i+a_i e_{h+1},\qquad
 u=\sum_{i=1}^h e_i+b e_{h+1},\qquad M=1+\sum_i a_i^2,\quad U=\|u\|^2 .
\]
At step $i$, one may observe one of the two proposed rows $\ell_{i,j}^{\mathsf T} Z$ with independent Gaussian noise variance $R$, or neither. In a yes instance, buy the corresponding rows whose sum is $u$. The sum of their noisy observations estimates $u^\top Z$ with error variance $hR$. In a no instance, if some step is omitted then the corresponding coordinate $Z_i$ remains independent and contributes one to the residual target variance. If one row is bought at every step, write $a'_i=0$ or $a_i$ according to the choice. The orthogonal complement of the row span is generated by $(-a'_1,\ldots,-a'_h,1)$. The noiseless conditional variance of the target is
\[
 \frac{(b-\sum_i a'_i)^2}{1+\sum_i(a'_i)^2}\ge\frac1M .
\tag{1}
\]
Adding observation noise cannot decrease that variance. These bounds include all possible actions.

## 3. A time-invariant ideal realization

Fix an integer $K\ge\max(1,L)$ and choose the positive rational constants
\[
 D=2^{h+3}MK,\qquad
 \gamma=\frac1{16hM},\qquad \alpha=16DU,\qquad R=\frac1{64hD^2}.
\]
Use three coordinate blocks with separate transitions and initial cross-covariances specified by their common latent $Z$. The first two blocks have coordinates $0,\ldots,h$, and the third has coordinates $0,\ldots,h+1$. In each block the ideal transition shifts each coordinate one position toward zero and multiplies it by $\alpha$, discarding the old first coordinate. Initially the coordinate $i$ in block $j=1,2$, for $1\le i\le h$, is $\alpha^{-i}\gamma\ell_{i,j}^\top Z$ and coordinate zero is zero. Initially the only nonzero coordinate in block three is at $h+1$ and is $\alpha^{-(h+1)}D u^\top Z$. The ideal sensor $C_j^0$ reads just coordinate zero of block $j$ with coefficient $1/\gamma$. The process noise in this ideal model is zero. Its initial covariance $P$ is the rational Gram product of these row coefficients. Write $A^0$ for the ideal transition and $N=h+2$, so $(A^0)^N=0$.

For $t\le h$, the zero coordinate of the appropriate block produces exactly the observation of step $t$. Both ideal sensors produce only noise at time $h+1$. The target block contributes at that time $D^2$ times its residual variance to the trace. Earlier target trace is at most $D^2U/\alpha^2$ per time by its remaining delay. The two observation blocks contribute at most $2hM\gamma^2$ per time, since coefficients in coordinates deeper than zero carry additional inverse powers of $\alpha$. Conditioning can only reduce either unconditional trace bound.

In a yes instance, the schedule from Section 2 therefore costs at most
\[
 4hM\gamma^2+\frac{2D^2 U}{\alpha^2}+2^{-h}D^2 hR
 \le \frac1{64}+\frac1{128}+\frac1{64}=\frac5{128}.
\tag{2}
\]
In a no instance, every schedule costs at least $2^{-h}D^2/M\ge64K^2$ from the one target term alone. All ideal nonzero contributions end before time $N$.

## 4. A rational regularization

Let $B$ be a positive integer greater than
\[
 16+N+d+\alpha+D+U+\gamma^{-1}+R^{-1}+\sum_{i,j}|P_{ij}|,
\]
where $d$ is the state dimension. Put $\eta=B^{-100(N+1)}$. Add diagonal $\eta I$, $2\eta I$, and $3\eta I$ to the three respective transition blocks. Change each sensor row by adding coefficient $\eta$ on the head coordinates of the other two blocks. Keep $R$ and $P$ unchanged and set $Q=\eta I_d$. These data are rational with polynomial binary encoding lengths. In particular $N$, the lengths of $\alpha^i$, $D$, $B$, and $B^{100(N+1)}$ are polynomial in the subset-sum input length. Computing the Gram product and every entry uses polynomially many rational operations. The transition has eigenvalues $\eta,2\eta,3\eta$, each with just one Jordan block. It is invertible and stable. Each eigenvector lies at the head of its corresponding block, and both sensor rows are nonzero at each head. The eigenvector observability criterion therefore gives individual observability.

We give uniform perturbation bounds for all schedules. Norms below are Euclidean operator norms. For $t\le N$, $\|A^t\|,\|(A^0)^t\|\le B^t$ and the telescoping expansion gives $\|A^t-(A^0)^t\|\le 3\eta tB^{t-1}\le\eta B^{t+2}$ for $t\ge1$. The difference is zero at $t=0$. The finite unconditioned state covariance blocks are
\[
 \Gamma_{ij}=A^iP(A^{\mathsf T})^j+
  \sum_{k=0}^{\min(i,j)-1}A^{i-1-k}Q(A^{\mathsf T})^{j-1-k}.
\]
For $i,j\le N$ their norms are at most $B^{2N+2}$ and differences from the ideal blocks are at most $\eta B^{2N+6}$. These bounds follow from the preceding telescope, $\|P\|\le B$, $\|Q\|=\eta$, and at most $N\le B$ terms. The ideal blocks satisfy the same absolute bound.

For the scalar observations purchased by a fixed prefix, let $F_t$ be their covariance and $E_t$ the cross covariance of the state with those observations at time $t$. Then $F_t\succeq R I$ in both models. Each column of $E_t$ is a state covariance block multiplied by a sensor row, and each entry of $F_t$ is a state covariance block multiplied by two sensor rows, plus the unchanged noise diagonal. There are at most $N$ columns. The sensor norms are at most $B$, and their changes are at most $2\eta$. The preceding block estimates yield
\[
 \|E_t\|,\|E_t^0\|\le B^{2N+4},\qquad
 \|E_t-E_t^0\|\le\eta B^{2N+9},\qquad
 \|F_t-F_t^0\|\le\eta B^{2N+10}.
\]
For example each cross-covariance column difference is bounded by $\eta B^{2N+7}+2\eta B^{2N+2}$ and each observation covariance entry difference by $\eta B^{2N+8}+4\eta B^{2N+3}$. Multiplying by the number of columns or rows is more than sufficient for the stated operator-norm bounds.

The covariance conditioned on this prefix is $\Gamma_{tt}-E_tF_t^{-1}E_t^\top$. In the case of no purchased observations the second term vanishes. In the other cases the inverse norms are at most $B$ and
\[
 \|F_t^{-1}-(F_t^0)^{-1}\|\le B^2\|F_t-F_t^0\|.
\]
Expanding the difference of the two posterior expressions bounds its norm by $\eta B^{6N+23}$. Taking traces multiplies by at most $d<B$. Summing the discounted differences through time $N$ gives at most $\eta B^{6N+25}<1/64$, uniformly in the schedule.

To bound the tail, $\|(A^0)^N\|=0$ gives $u_0=\|A^N\|\le \eta B^{N+2}<1/2$. For $t=qN+r$, $0\le r<N$, we have $\|A^t\|\le u_0^q B^N$. For $t\ge N$ the unconditional covariance norm is at most
\[
 B^{2N+1}u_0^2+\frac{\eta\,N B^{2N}}{1-u_0^2}.
\]
The first term bounds the initial-state contribution and the second sums the process-noise contributions over powers of $A$. Multiplying by $d$ and the discount sum at most two bounds the entire posterior cost tail after time $N$ by less than $1/64$. All inequalities here hold with the displayed choice of $\eta$ and $B\ge16$.

Thus a yes instance in the regular model has a feasible cost below $1/8$, and every policy in a no instance has cost greater than $32K^2$. Comparing a factor-$L$ value to a separating rational threshold solves Subset Sum, even if approximations may err in both directions. This proves the theorem.

## 5. Relation to scheduling results

Finite-horizon sensor scheduling, covariance pruning, and multiaction sensor selection are established topics. Vitus et al. give finite-horizon pruning and approximation methods. Hibbard et al. give additive discounted approximation guarantees on prescribed covariance domains. Ye et al. give inapproximability results for permanently installed sensor sets and steady-state objectives. The construction above keeps the number of sensor rows at two and the discount fixed while restricting simultaneous observation. It uses large nonnormal transient amplification and a designed initialization, and permits arbitrarily small positive noise. Bounds with prescribed condition numbers or maximum transient growth, an average-cost version, and a steady-state initialization version are outside the result. [Vitus et al.](https://doi.org/10.1016/j.automatica.2012.06.092) · [Hibbard, Tuggle and Tanaka](https://doi.org/10.1109/LCSYS.2020.3047729) · [Ye et al.](https://doi.org/10.1109/TAC.2020.3007383)
