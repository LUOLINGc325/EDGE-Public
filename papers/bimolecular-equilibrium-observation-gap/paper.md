# Observation-complexity transitions in stable bimolecular networks

## Abstract

We study exact-label recovery in an explicit family of positive, stable, bimolecular reaction networks. The construction has exponentially many attracting equilibria and a reaction-rate perturbation radius independent of network size at fixed degree. We establish two observation-complexity transitions. First, in a steady-state experiment with bounded simultaneous inflow control, fixed detector set S, Gaussian readout noise, arbitrary feedback and finite expected stopping, recovery requires a cost exponential in the covering radius r(S). A finite-amplitude randomized protocol gives a complementary upper bound on trees. With fixed physical parameters, polynomial observation complexity is therefore possible exactly when r(S) is logarithmic in network size; the logarithm of the minimax cost has order log n+r(S). The converse is uniform over all allowed controls and also bounds input exposure. The upper protocol admits finite settling times while preserving the unknown stable label; its random paired interventions estimate multiple response signs from the same readings. Second, one explicit path-network design, fixed independently of the passive sensor budget k, admits quantitative branch-marker inversion with k exp(O(n/k)) observations up to a logarithmic confidence factor. A matching exponential-order converse yields the exact polynomial-feasibility threshold k=Omega(n/log n). These results retain the earlier exact projection-fiber curves and n log(n/delta) total-budget obstruction. They distinguish structural uniqueness from noisy resource requirements without asserting constant-factor minimax costs, arbitrary-transient lower bounds, or unknown-parameter network identification.

## 1. Problem, contributions, and scope

Sections 2–6 concern static identification of a known equilibrium family; Section 7 adds explicitly specified active inflow experiments. Both differ from reconstructing an arbitrary dynamical trajectory. The observer knows the reaction rates and all candidate equilibria. Its task is to identify which labeled equilibrium is present from independent noisy scalar observations. There is no uncertainty about the observation map that artificially makes the inference problem harder. We count every scalar Gaussian observation, including repeated observations of one physical species. When linear mixtures are allowed, their coefficient vector has Euclidean norm at most one and the scalar noise variance remains fixed.

The distinction between exact identifiability and statistical cost is particularly relevant when a small parameter perturbation makes formerly coincident scalar readings distinct. Such a perturbation can change the minimum number of noiseless sensors discontinuously while leaving the noisy inference problem difficult. The results below make this distinction explicit in one family of positive attracting states with genuine chemical coupling.


Sections 8 and 9 resolve two resource questions left open by the preceding sufficient protocols. Section 8 fixes the full simultaneous-input steady-state experiment before comparing upper and lower bounds. Its efficient-recovery criterion depends on detector covering radius and holds uniformly over bounded-degree trees and their admissible couplings. Section 9 gives a single explicit physical path family for all passive sensor budgets and a robust inverse algorithm. Throughout, an exponential-order characterization permits different constants in the exponent; it is not a multiplicative minimax characterization.

| Experiment | Quantity held fixed | Necessary resource | Achievable consequence |
|---|---|---|---|
| Passive, arbitrary adaptive original-species choices | One explicit path network, no input changes, at most k distinct sensors per path | Exponential in n/k at small k, plus the total exact-label obstruction | Polynomial observations iff k=Omega(n/log n) |
| Active steady-state rounds | Known tree, detector hardware S, full bounded inflow cube | Exponential in r(S), even with simultaneous inputs, feedback and stopping | Polynomial observations iff r(S)=O(log n) |
| Specific finite-settling implementation | Same label box and the prescribed paired input schedule | No arbitrary-transient converse is asserted | The active sufficient protocol has polynomial elapsed time and cumulative input displacement when r(S)=O(log n) |

The two thresholds refer to different experiments. In particular, an active lower bound for equilibrium readings is not a lower bound for unrestricted observations of a transient trajectory.

### 1.1 Simultaneous guarantees

Let \(G\) be a connected simple graph with \(n\ge3\) vertices, maximum degree at most \(D\), and matching number \(\nu(G)\). Put \(\eta=1/(16384D)\). Section 2 constructs a network with \(2n+2|E(G)|\) species and \(7n+8|E(G)|\) reactions. At a fixed baseline choice of coupling parameters, its labeled states are indexed by \(b\in\{1,3\}^n\).

**Joint conclusion.** The following statements refer to this same reaction family and the same labeled states.

1. Every complex has molecularity at most two. The reaction-column matroid is connected and the stoichiometric rank equals the number of species. The vector field has nonzero state-dependent coupling.
2. Every independent rate perturbation of size at most \(\varepsilon\le1/(2^{32}D)\) retains one positive equilibrium in each of \(2^n\) disjoint weighted boxes of radius \(1/1024\). Each box is invariant and contracts toward its equilibrium at rate at least \(1/64\). The displacement is at most \(R=64\varepsilon/\eta\) in the corresponding weighted maximum norm.
3. For generic baseline coupling parameters and then generic sufficiently small individual-inflow perturbations, every original species is injective on the whole labeled family. This is a generic existence statement, without a uniform scalar separation or rational bit-complexity claim.
4. At baseline, with at most \(k\) distinct original species, the optimal noiseless worst-label success is exactly
   \[
   2^{c_G(k)-n},\qquad c_G(k)=\min\{n,2k,k+\nu(G)\}.
   \]
   The same number is the supremum over finite Gaussian observation budgets. The full-identification sensor threshold is \(n-\nu(G)\).
5. Throughout the independent-rate perturbation box, put \(\rho=7R\), an upper bound for the displacement of every unweighted species concentration. For \(\rho>0\), any randomized adaptive policy with at most \(k\ge1\) distinct original species on every path, at most \(m\) observations, and uniform error at most \(\delta\lt 1\), satisfies
   \[
   m\ge\frac{k\sigma^2}{\rho^2}
   \left[\frac{\big((1-\delta)2^{n-c_G(k)}\big)^{2/k}}{e}-1\right]_+.
   \]
   Section 5 gives a positive optimized bound whenever the target success exceeds the baseline fiber limit, and an expected-stopping-time counterpart.
6. Throughout that same perturbation box, arbitrary adaptive unit-gain linear observations with uniform exact-label error \(\delta\in(0,1/2)\) obey
   \[
   \sup_b E_bT\ge\frac{2\sigma^2 n}{700}
   \left[(1-\delta)\log(n/\delta)-h_{\mathrm{bin}}(\delta)\right],
   \]
   while measuring the \(n\) original \(X\) species gives
   \[
   T\le n\max\{1,\lceil8\sigma^2\log(2n/\delta)\rceil\}.
   \]
   Thus the optimal worst-case expected total budget has order \(n\log(n/\delta)\) for fixed \(\sigma>0\) and \(0\lt \delta\le\delta_0\lt 1/2\), as \(n\) grows. The exact inequalities retain the noise dependence and integer effects.

7. On a rooted tree, all allowed inflow settings have a fixed signed root-response rule with a uniform finite-amplitude lower bound. For balanced binary trees and fixed positive noise, the same fixed nominal model has an exponential passive one-species lower bound and an explicit polynomial active upper bound using one detector and \(n-1\) addressed inflow channels. Every intervention remains within the stable perturbation box. For any nonempty fixed detector set \(S\), Section 7.9 gives an upper bound depending on \(\sum_{v\notin S}\eta^{-2d(v,S)}\), with the same nominal rates for every \(S\). The active upper bounds are not asserted optimal.


8. For every fixed set S of X detectors and all bounded simultaneous inflow controls, a residual-coordinate influence estimate gives a Gaussian information lower bound proportional to epsilon^{-2} kappa^{-2r(S)}, with kappa=1/128. The bound covers feedback, randomization and finite expected stopping in the steady-state round experiment. On trees, a complementary protocol proves log(1+T)=Theta(log n+r(S)) at fixed physical parameters, hence the exact polynomial-feasibility boundary r(S)=O(log n).
9. A positive uniform inflow on a fixed path makes the residual h(x)=(x-1)(x-3) a nonzero marker of each stable branch. One endpoint or two adjacent physical concentrations seed a quantitative inverse recursion. The same rates work for every k, giving a passive exponential-order upper bound and the exact polynomial-feasibility boundary k=Omega(n/log n).

Theorems AR1--AR3 and Theorem PF specify these additional claims, their constants, and their different observation classes.

Here \(h_{\mathrm{bin}}(t)=-t\log t-(1-t)\log(1-t)\) is binary entropy in natural logarithms. The separate roles of the noise \(\sigma\), physical displacement \(\rho\), maximum graph degree \(D\), and number of sensors \(k\) are essential. The Gaussian sensor-budget bounds concern original species; the total-budget bound also permits arbitrary signed normalized mixtures. No bound for unnormalized amplification is asserted.

### 1.2 Relation to earlier work

The local bistable module is a parameter choice of the bimolecular switch studied by Wilhelm [1]. Persistence of stable positive equilibria under network enlargement and sufficiently small perturbations has an established theory, including Banaji and Pantea [2]. The contribution here is the simultaneous quantitative realization: explicit positive labels, actual reaction-column indecomposability, a full independent-rate perturbation box uniform in \(n\) at fixed degree, and a uniform influence norm which controls all adaptive normalized readouts. Stability of weakly coupled modules by itself is not presented as a new principle.

The selection of distinguishing nodes for known Boolean attractors, including noisy nodes, was studied by Cheng and coauthors [3,4]. Their noisy-node model permits a bounded number of corrupted bits in each attractor codeword and imposes a Hamming separation condition. The present model instead counts repeated independent Gaussian measurements, permits adaptive selection and stopping, and keeps track of the number of distinct sensors used on each execution. The maximum-matching/edge-cover relation used below is classical graph theory. Its role is to identify the exact projection fibers of a physically realized stable equilibrium code.

Controlled multihypothesis testing already allows causal and randomized actions and sequential decisions [5]. Adaptive Gaussian sensing with unit-norm linear measurements and change-of-measure lower bounds is also established [6,7]. Degree-sensitive noisy-query lower bounds and \(n\log n\) phenomena have substantial prior literature [8,9]. Our elementary edge-energy lemma is used to turn an explicit nonlinear equilibrium-code influence estimate into a uniform exact-label recovery bound. It is not claimed as the first general framework for adaptive sensing. In particular, expected Hamming loss and the probability of any label error are different risks; the proof below directly treats the latter, including finite expected stopping times.

The reference-distribution argument for sensor budgets belongs to the general envelope/guessing-probability and Gaussian-complexity methodology [10,11]. The feature retained in the converse is a hard count of distinct sensors along each adaptive path, without a factor for the size of the sensor menu. A correlated reference distribution further retains the baseline projection-fiber geometry. Version spaces and equivalence-class identification are established tools [12]; the new application is a quantitative Gaussian budget obstruction for the stable graph realization.

An especially direct precision comparison is Yan and coauthors [13]. For fixed linear dynamics and a fixed sensor matrix, they relate estimation covariance to the inverse observability Gramian and describe an exponential dependence of worst-direction uncertainty on the ratio of network size to sensor count. Thus a sensor-count versus precision tradeoff, including exponential scaling, predates the present work. Our conclusions concern a known discrete family of exponentially many positive attracting states, independent-rate chemical robustness, and exact-label error for all randomized adaptive sensing and stopping policies under explicit budgets. Those guarantees are not the fixed-matrix Gramian statement; conversely, the present static theorem does not extend to arbitrary dynamical trajectory reconstruction.


Active perturbation of a biochemical system and inference from its steady-state responses are established methods [14,15]. The classical tree inverse path formula and its sign relations [16] underlie our response calculation; neither that identity nor sign propagation is claimed as new. Partial-output network identification with known inputs at every node was studied by Hendrickx, Gevers, and Bazanella [17], so exchanging input access for fewer detectors is also an established idea. Active nonlinear system identification already has examples in which random excitation incurs an exponential waiting penalty and planned inputs avoid it [18]. Our specific result combines a fixed positive multistable bimolecular realization, one noisy physical detector, finite interventions that preserve the label, an explicit error and settling budget, and an exponential passive lower bound for that same nominal model. It does not assert generic recovery of arbitrary unknown network parameters.


Recent nonlinear-network results make the distinction between uniqueness and resource cost especially relevant. Vizuete and Hendrickx [20] give structural identifiability conditions for fully excited nonlinear networks, including cyclic digraphs. Vanelli and Hendrickx [21] show that generic local identifiability of known-node-nonlinearity networks can hold with many unmeasured and unexcited nodes, while explicitly separating that statement from robust algorithms. Anantharaman and coauthors [23] give continuous-time acyclic-network methods using full excitation and selectable initial conditions; their derivative-based numerical reconstruction illustrates noise sensitivity with depth. Those works concern unknown network parameters or functions, whereas the present observer knows the model and recovers an unknown stable label. We do not claim to solve their identification models.

Exponential learning obstructions and structural complexity indices already occur in linear system identification, including Tsiamis and Pappas [22]. Our contribution is a control-uniform detector-distance converse and a complete polynomial-feasibility criterion inside one explicit nonlinear multistable reaction family. The randomized two-reading construction in Section 8 uses the simultaneous-perturbation principle of Spall [19], together with a uniform signed derivative bound to decode at a fixed finite amplitude. Biau [24, Sections 1.2 and 5.1--5.2] explicitly estimates all first-order influences from shared random hypercube data, with a logarithmic dimension factor in simultaneous concentration. Thus reuse of random observations across coordinates is established; the contribution here is its finite-amplitude implementation in this reaction family and its role in the geometric criterion. The passive result supplies effective separation for the actual physical code, beyond the abstract Gaussian packing and generic uniqueness results of Sections 4 and 2.

### 1.3 Interpretation limits

The \(2^n\) labeled equilibria need not be all positive equilibria or all stable equilibria of the network. Identification is conditional on this known labeled family. All attraction claims are local, with explicit invariant boxes. The active protocol uses small addressed inflow changes inside these same boxes. Global preparation, transitions between states, laboratory implementation, and arbitrary trajectory observability are outside the result. Generic scalar injectivity does not provide a useful noise margin. The abstract coding construction in Section 4 proves sharpness in a class of Gaussian observation problems, not a matching chemical upper bound for every intermediate sensor budget. These distinctions are maintained throughout.

## 2. A stable graph realization

### 2.1 Graph, parameters, and reactions

Let G=(V,E) be a connected, simple, undirected graph with n≥3 vertices and maximum degree D≥1. Replace each edge by its two orientations, and call the resulting directed edge set E^->. Write d_i for the undirected degree. There are no self-loops. Introduce species X_i,Y_i for each vertex and W_e for each oriented edge e=(i,j). Thus the species count is N=2n+2|E|.

Fix

\[
 \eta=\frac1{16384D},\qquad \theta=\frac1{16D},\qquad
 \alpha_e\in[\eta,2\eta].
\]

Each alpha_e may be selected independently. For each vertex use the following seven reactions; the last is a single reaction with the displayed aggregate rate, not d_i parallel copies.

| Reaction | Baseline rate |
|---|---:|
| empty -> X_i | 1/2-theta d_i |
| empty -> Y_i | 1/4-theta d_i |
| X_i -> empty | 43/24 |
| 2X_i -> X_i+Y_i | 1 |
| Y_i -> 2X_i | 1 |
| X_i+Y_i -> Y_i | 1/6 |
| X_i -> 2X_i | (11/4) sum_{e=(i,j)} alpha_e |

For each oriented edge e=(i,j), add

| Reaction | Baseline rate |
|---|---:|
| empty -> X_i+Y_j | theta |
| X_i+X_j -> X_j | 4 alpha_e |
| X_i+Y_j -> X_i+W_e | alpha_e |
| W_e -> X_i+Y_j | 1 |

All displayed rate constants are positive, since d_i≥1 and d_i≤D. In particular the two individual inflows are at least 7/16 and 3/16. Every baseline rate lies in [eta,2]; this is independent of n at fixed D. There are 7n+8|E| reactions. Every complex on either side has molecularity at most two. The usual deterministic mass-action convention is used: the rate of 2X_i -> X_i+Y_i is x_i^2, with its combinatorial coefficient absorbed into the rate constant.

The co-inflows exactly replace pieces of the original individual constant inflows. Set

\[
 A_i^\alpha=\sum_{e=(i,j)}\alpha_e.
\]

At baseline, the ODEs are

\[
\begin{split}
\dot x_i={}&\frac12-\frac{43}{24}x_i-x_i^2+2y_i-\frac16x_iy_i
 +\frac{11}{4}A_i^\alpha x_i
 -\sum_{e=(i,j)}4\alpha_e x_ix_j+\sum_{e=(i,j)}w_e,\\
\dot y_i={}&\frac14+x_i^2-y_i
 -\sum_{e=(j,i)}\alpha_e x_jy_i+\sum_{e=(j,i)}w_e,\\
\dot w_e={}&\alpha_e x_iy_j-w_e,\qquad e=(i,j).
\end{split}\tag{N1}
\]

### 2.2 Full rank and genuine stoichiometric indecomposability

Let E_i,F_i,H_e be the coordinate vectors of X_i,Y_i,W_e. Individual inflows supply actual columns E_i,F_i. An edge forward reporter reaction supplies -F_j+H_e, so all H_e are in the column span. Therefore the stoichiometric rank is N, with no nonzero linear conservation law.

For each vertex, {E_i,F_i,-E_i+F_i} is an actual three-column circuit. The other module columns are either proportional to E_i or form the circuit {E_i,F_i,2E_i-F_i}. Thus all module columns at i lie in one matroid component.

For each oriented edge, {E_i,F_j,E_i+F_j} is a three-column circuit, joining the module components at i and j. Connectivity of G therefore joins every module component. Finally the two reporter columns

\[
 u_e=-F_j+H_e,\qquad v_e=E_i+F_j-H_e
\]

satisfy u_e+v_e=E_i, and no two of u_e,v_e,E_i are proportional. They form a circuit, placing both reporter columns in the same component as the modules. The cross-consumption column is -E_i, so it is already included. Every column belongs to this one component.

Hence the reaction-column matroid is connected. In particular, no nontrivial partition of the reaction set yields a direct sum of its stoichiometric subspaces. This indecomposability concerns the actual reaction columns, a stronger requirement than species-graph connectivity alone.

The co-inflows alone would not create state-dependent coupling. Here such coupling is also present: eliminating the reporters at equilibrium produces the nonzero terms in (N2) below. The full vector field in (N1) likewise has cross-species state dependence.

### 2.3 Exact stable binary family

Define

\[
 g(x)=-\frac16(x-1)(x-2)(x-3),\qquad h(x)=(x-1)(x-3).
\]

At an equilibrium, the W equations give w_e=alpha_e x_i y_j. Adding all incoming W equations to the corresponding Y equation gives y_i=x_i^2+1/4. Substitution into the X equation gives exactly

\[
 f_i(x)=g(x_i)+x_i\sum_{e=(i,j)}\alpha_e h(x_j)=0.\tag{N2}
\]

Consequently every b in {1,3}^n defines an exact positive equilibrium

\[
 z_b:\qquad x_i=b_i,\quad y_i=b_i^2+\frac14,\quad
 w_e=\alpha_e b_i\left(b_j^2+\frac14\right).\tag{N3}
\]

These 2^n equilibria are distinct. The next section proves all are exponentially attracting with a uniform margin. There is no assertion that (N2) has no other positive solutions.

#### 2.3.1 Attribution of the local switch

With coupling removed, the module is

\[
 \dot x=\frac12-\frac{43}{24}x-x^2+2y-\frac16xy,
 \qquad \dot y=\frac14+x^2-y.
\]

Its positive equilibria are (x,y)=(1,5/4),(2,17/4),(3,37/4). The reduced cubic is g. The outer two are stable and the middle one is a saddle. The core four reaction pattern is a Wilhelm-type bistable module, with positive inflows and explicit coefficients chosen here to locate the outer stable states at 1 and 3. See Thomas Wilhelm, *The smallest chemical reaction system with bistability*, BMC Systems Biology 3:90 (2009), DOI 10.1186/1752-0509-3-90. The original article treats the four-reaction module and discusses adding an influx to make the low state positive. This contribution does not claim to originate bimolecular bistability.

### 2.4 Uniform stability and perturbation of every rate

Let D_b be the diagonal matrix with weights

\[
 (D_b)_{X_i}=1,\qquad
 (D_b)_{Y_i}=q_{b_i},\quad q_1=15/7,\ q_3=31/5,
 \qquad (D_b)_{W_e}=56\alpha_e.
\]

Use the norm ||z||_b=||D_b^{-1}z||_infinity and its induced matrix norm. Put r_0=1/1024.

**Theorem A.** Independently perturb every reaction rate in the above table by at most epsilon in absolute value, where

\[
 0\le\varepsilon\le\frac{\eta}{2^{18}}=\frac1{2^{32}D}.
\]

For each b in {1,3}^n, the perturbed system has exactly one equilibrium in the closed box

\[
 \mathcal B_b=\{z:\|z-z_b\|_b\le r_0\}.
\]

It is strictly positive, and its distance from z_b is at most

\[
 R=64\varepsilon/\eta\le r_0/4.
\]

Every trajectory starting in this box remains inside it and converges exponentially to that equilibrium, with contraction exponent at least 1/64 in ||.||_b. The boxes are pairwise disjoint. All constants are independent of n when D is fixed. Only uniqueness **within each box** is asserted.

#### 2.4.1 A center matrix-measure bound

For a real matrix B, the infinity logarithmic norm is

\[
 \mu_\infty(B)=\max_i\left(B_{ii}+\sum_{j\ne i}|B_{ij}|\right).
\]

This definition and the standard upper-Dini-derivative estimate for the maximum norm can be verified directly one row at a time. We use it for D_b^{-1}J D_b.

The uncoupled two-by-two module Jacobians at b_i=1 and b_i=3 are

\[
 B_1=\begin{pmatrix}-4&11/6\\2&-1\end{pmatrix},\qquad
 B_3=\begin{pmatrix}-28/3&3/2\\6&-1\end{pmatrix}.
\]

With the weights (1,q_1), their two row values are -1/14 and -1/15. With (1,q_3), they are -1/30 and -1/31. Thus the block maximum is at most -1/31.

An outgoing edge e=(i,j) changes the X_i diagonal by alpha_e(11/4-4b_j)≤0; its off-diagonal contributions to this weighted row are at most 12 alpha_e from X_j and 56 alpha_e from W_e. The total increase is at most 68 alpha_e. In the Y_j row the diagonal change is also nonpositive. Its weighted off-diagonal increase is at most

\[
 \alpha_e\frac{(b_j^2+1/4)+56}{q_{b_j}}\lt 68\alpha_e.
\]

The reporter row has weighted row sum at most

\[
 -1+\frac{(37/4)+3(31/5)}{56}
 =-1+\frac{557}{1120}\lt  -1/2.
\]

Since both in-degree and out-degree are at most D and alpha_e≤1/(8192D), the complete center Jacobian satisfies

\[
 \mu_\infty(D_b^{-1}J_bD_b)
 \le-\frac1{31}+\frac{68}{8192}\le-\frac1{42}.\tag{N4}
\]

It follows directly from ||exp(tJ_b)||_b≤exp(-t/42) and integrating the exponential that ||J_b^{-1}||_b≤42.

#### 2.4.2 Explicit local Lipschitz and rate-perturbation bounds

For ||z-z_b||_b≤r_0, direct differentiation of the quadratic equations gives

\[
 \|DF_0(z)-DF_0(z_b)\|_b\le5\|z-z_b\|_b.\tag{N5}
\]

Here F_0 is the baseline vector field. For clarity, in an X row the module contribution is at most (2+q_{b_i}/3)r≤61r/15; all edge quadratic terms add at most 8D alpha_max r≤r/1024. A Y row is bounded by (2/q_{b_i}+2D alpha_max)r&lt;r. A W row is bounded by (2q_{b_j}/56)r≤31r/140. These imply (N5).

Throughout the boxes, 0&lt;x_i&lt;4, 0&lt;y_i&lt;10, and 0&lt;w_e&lt;1. If every rate changes by at most epsilon, write H=F_k-F_0. The reaction table gives

\[
 \|H(z)\|_b\le\varepsilon/\eta,
 \qquad \|DH(z)\|_b\le\varepsilon/\eta.\tag{N6}
\]

One explicit verification of (N6) is as follows. Before division by its coordinate weight, an X-row value changes by at most (85+18D)epsilon; its weighted Jacobian row changes by at most 67D epsilon. A Y-row value changes by at most (27+42D)epsilon, and its weighted Jacobian row by at most 15D epsilon. A W-row value changes by at most 41epsilon; after division by 56alpha_e this is less than epsilon/eta. Its weighted Jacobian row is at most [87/(140eta)+1]epsilon≤epsilon/eta. Since 1/eta=16384D, the remaining rows also satisfy (N6).

All perturbed rates remain positive: every baseline rate is at least eta and epsilon≤eta/2^18.

#### 2.4.3 Existence, uniqueness, and attracting boxes

Consider T(z)=z-J_b^{-1}F_k(z). Equations (N4)--(N6) show that the Lipschitz constant of T on the closed box is at most

\[
 42(5/1024+2^{-18})\lt 1/4.
\]

Moreover ||T(z_b)-z_b||_b≤42epsilon/eta≤42r_0/256. Hence T maps the box strictly into itself. Banach's fixed-point theorem supplies its unique zero. Its displacement is at most

\[
 \frac{42}{1-1/4}\frac{\varepsilon}{\eta}
 =56\varepsilon/\eta\le R.
\]

The center x coordinates differ by 2 whenever labels differ, whereas the allowed x radius is only r_0; thus the boxes are disjoint. They lie in the positive orthant: for W, even the smallest center satisfies w_e≥5alpha_e/4, while its box radius is only 56alpha_e/1024. Positivity of X and Y is immediate.

Combining (N4)--(N6), the perturbed Jacobian at every point of the whole box obeys

\[
 \mu_\infty(D_b^{-1}DF_k(z)D_b)
 \le-1/42+5/1024+2^{-18}\lt -1/64.\tag{N7}
\]

At a box boundary, the upper Dini derivative of ||z-z_b||_b is therefore at most -r_0/64+epsilon/eta&lt;0. This proves invariance and forward existence in the compact positive box. Applying the same norm estimate to the difference between a trajectory and its equilibrium gives exponential convergence with exponent 1/64. This proves Theorem A.

### 2.5 Exact equilibrium elimination survives all rate perturbations

Use these names for the perturbed rates: beta_i for 2X_i->X_i+Y_i, gamma_i for Y_i->2X_i, lambda_i for X_i+Y_i->Y_i, e_i for X_i->empty, and H_i for X_i->2X_i. Let A_i and Q_i be the **total** constant inflows into X_i and Y_i, including the co-inflows. They satisfy

\[
 |A_i-1/2|,\ |Q_i-1/4|\le(D+1)\varepsilon.
\]

For an edge use t_e,u_e,v_e for its cross-consumption, forward reporter and reverse reporter rates respectively. At every equilibrium, without any approximation,

\[
 y_i=q_i(x_i):=\frac{Q_i+\beta_i x_i^2}{\gamma_i},\qquad
 w_e=\frac{u_e}{v_e}x_iq_j(x_j).\tag{N8}
\]

Indeed the edge contribution to the Y balance cancels its W balance exactly for arbitrary u_e and v_e. Substituting (N8) gives the local reduced equations

\[
\begin{split}
 \widetilde f_i(x)={}&A_i+2Q_i+(H_i-e_i)x_i+\beta_i x_i^2
 -\lambda_i x_iq_i(x_i)\\
 &+x_i\sum_{e=(i,j)}[u_eq_j(x_j)-t_ex_j]=0.\tag{N9}
\end{split}
\]

They depend only on i and its outgoing graph neighbors. This exact cancellation, not a quasi-steady-state approximation, is important for the uniform influence argument.

### 2.6 Uniform decay of label influence

Let K=[63/64,193/64], and let I_1=[63/64,65/64] and I_3=[191/64,193/64]. For every fixed vector of neighbors in K, equation (N9) has a unique solution in each I_b, b in {1,3}. Denote it by phi_{i,b} of those neighbors.

To verify this statement with generous constants, on I_1 union I_3,

\[
 g'(x)=1/6-(x-2)^2/2
 \le1/6-(63/64)^2/2\lt -0.317.
\]

On K, -1≤h(x)≤129/4096. The derivative of the baseline local equation with respect to x_i therefore remains below -0.317+129/(4096*8192). The rate perturbation changes both the reduced equation and its own-coordinate derivative, on these sets, by at most 256D epsilon. For example, |q_i(x)-(x^2+1/4)|≤70D epsilon and |q_i'(x)-2x|≤32epsilon on |x|≤4; substitution in (N9) proves the 256D bound. Since 256D epsilon≤2^-24, one obtains

\[
 \partial_{x_i}\widetilde f_i\le-1/4.\tag{N10}
\]

At the center b_i, the absolute reduced equation is at most 3/8192+2^-24&lt;1/256, whereas moving to either endpoint of I_{b_i} changes it by at least (1/4)(1/64)=1/256, with opposite signs. The intermediate value theorem and (N10) give the claimed unique local branch.

For every edge e=(i,j), throughout the same domain,

\[
 |\partial_{x_j}\widetilde f_i|
 =|x_i(u_eq_j'(x_j)-t_e)|\le12\alpha_e.
\]

Here u_e/alpha_e lies within 2^-18 of 1, t_e/alpha_e lies within 2^-18 of 4, beta_j/gamma_j is within 4epsilon of 1, and x_j lies between 63/64 and 193/64. Thus |u_eq_j'(x_j)-t_e|&lt;3alpha_e, while x_i&lt;4. The implicit-function derivative therefore obeys

\[
 |\partial_{x_j}\phi_{i,b}|\le48\alpha_e\le64\alpha_e.\tag{N11}
\]

Define the nonnegative matrix M by M_ij=64alpha_(i,j) when {i,j} is an edge and zero otherwise. Both its maximum row sum and maximum column sum are at most

\[
 64D\alpha_{\max}\le1/128\lt 1/64.
\]

Put G=(I-M)^-1. Both induced norms of G are at most 64/63, using the Neumann series and the slightly weaker 1/64 bound.

For a fixed label b, let b^{(v)} be the label obtained by flipping its v-th coordinate. Write Delta^x_j=|x_j(b;k)-x_j(b^{(v)};k)| for the equilibria from Theorem A. If j!=v, the two solutions use the same branch phi_{j,b_j}; (N11), applied along the straight line in the convex neighbor box K, gives Delta^x_j≤(M Delta^x)_j. For j=v, trivially Delta^x_v≤3. Consequently

\[
 \Delta^x\le3e_v+M\Delta^x,
 \qquad\text{and hence}\qquad
 \Delta^x\le3G e_v.\tag{N12}
\]

This is uniform over n, all labels, all allowed rate perturbations and all alpha choices in the prescribed interval. The pointwise bound G_{jv} also exhibits decay with graph distance through its path expansion.

### 2.7 A uniform spectral bound for the complete equilibrium code

Let D_b^z be the N-by-n matrix whose v-th column is z_b(k)-z_{b^{(v)}}(k), using **unweighted physical concentrations**. Then

\[
 |D_b^x|\le3G
\]

entrywise. On K the functions q_j in (N8) have 0&lt;q_j&lt;10 and |q_j'|≤8. Also u_e/v_e≤2alpha_e and x_i&lt;4. Therefore each physical Y row and W row satisfy entrywise

\[
 |D^{y_i}_{b,v}|\le8|D^{x_i}_{b,v}|,
\]

\[
 |D^{w_e}_{b,v}|\le20\alpha_e|D^{x_i}_{b,v}|+
 64\alpha_e|D^{x_j}_{b,v}|,\qquad e=(i,j).\tag{N13}
\]

The maximum row sum is at most 24(64/63)&lt;25. Summing (N13) over all physical species, and using both in-degree and out-degree at most D, shows that the maximum column sum is at most

\[
 3\frac{64}{63}\left(9+84D\alpha_{\max}\right)
 \le \frac{192}{7}+\frac1{32}\lt 28.
\]

Hence

\[
 \boxed{\ \|D_b^z\|_2^2\le\|D_b^z\|_1\|D_b^z\|_\infty\le700.\ }\tag{N14}
\]

In particular, for **every** real linear measurement vector a with Euclidean norm at most one,

\[
 \sum_{v=1}^n [a^Tz_b(k)-a^Tz_{b^{(v)}}(k)]^2\le700.
\]

The gain normalization is essential. No corresponding claim is made for unconstrained amplification or unnormalized mixtures.

For the upper bound, measuring each X_i and thresholding its empirical average at 2 recovers its bit. The true X_i mean remains within R≤1/4096 of either 1 or 3. With independent N(0,sigma^2) observation noise, m=max{1,ceil(8sigma^2 log(2n/delta))} repetitions at each X_i yield joint error at most delta by a Gaussian tail bound and a union bound. Thus the total upper budget is n m. This upper bound also lies within the unit-gain linear measurement model.

Theorem E in Section 3 and equation (N14) give the total-observation lower bound for this stable family throughout its independent-rate perturbation neighborhood; Section 6 states the resulting comparison explicitly.

### 2.8 Exact baseline sensor criterion

At baseline X_i and Y_i each determine exactly b_i. Each reporter W_(i,j) determines its ordered pair because, after division by alpha_e, its four possible values are

\[
 5/4,\quad15/4,\quad37/4,\quad111/4,
\]

which are distinct. Thus a selected set of original species distinguishes all 2^n labels if and only if the union of its represented vertices covers V. No statistical or algebraic genericity is used here.

The minimum number is

\[
 \boxed{n-\nu(G)},
\]

where nu(G) is the maximum matching number. The construction is a maximum matching's reporters plus one X_i for each unmatched vertex. For the converse, remove redundant supports from any optimal cover; singleton supports cannot overlap edge supports, and the edge supports form a star forest, since an edge whose endpoints both have other incident selected edges would be removable. One edge from each star is a matching. If there are c stars, t selected edges and s singletons, then n=t+c+s and the sensor count is t+s=n-c≥n-nu(G).

This use of the classical graph edge-cover identity is background, not a new graph-theoretic theorem. Its role is an exact physical sensor criterion for the reaction realization.

### 2.9 Generic scalar separation while retaining stable labels

This section establishes genericity carefully; it is not claimed for every choice of the alpha_e.

First choose alpha_e generically in the interior of [eta,2eta], retaining all correlated baseline rates in the reaction table. Fix any positive epsilon within the bound in Theorem A. Then perturb just the n individual X inflows by a vector mu in the open cube ||mu||_infinity&lt;epsilon. All labeled branches are real analytic in mu and the baseline x Jacobian of the reduced equation is

\[
 L_b=-\frac13I+\operatorname{diag}(b)A_\alpha
             \operatorname{diag}(2b-4),
\]

where (A_alpha)_ij=alpha_(i,j). Therefore

\[
 \frac{\partial x_b}{\partial\mu}(0)
 =-L_b^{-1}
 =3\sum_{\ell\ge0}
  \left(3\operatorname{diag}(b)A_\alpha
             \operatorname{diag}(2b-4)\right)^\ell.\tag{N15}
\]

The series converges in the parameter box; it may also be read as a formal multivariate power series in the independent edge variables alpha_e.

Take distinct labels b,c and an X_i observable for which b_i=c_i, so it collides at baseline. Because the bidirected graph is strongly connected, there is a shortest directed path from i to a changed vertex v. All interior vertices of that path are unchanged. In the (i,v) entry of (N15), the coefficient of the product of its edge variables is a nonzero product of the common interior labels and terminal factor (2b_v-4). The latter changes sign between b and c. The path is simple; its monomial has no competing path with the same directed edge multiset and start. Thus the difference of the (i,v) responses is a nonzero rational function of the alpha_e. The Y_i case is identical, since at a baseline collision its response equals 2b_i times the X_i response.

A reporter collision implies both endpoint labels agree, because its four baseline values are distinct. Choose a shortest path from the set {i,j} to a changed vertex v. It cannot pass through the other endpoint, since then that endpoint would provide a shorter path. The reporter response is

\[
 \alpha_e\left[(b_j^2+1/4)\,\partial_\mu x_i
                  +2b_i b_j\,\partial_\mu x_j\right].
\]

The chosen path monomial occurs in exactly one of these two terms. Its coefficient changes sign and is nonzero. Hence the reporter response difference is also a nonzero rational function of the independent alpha variables.

There are finitely many labels, pairs and species. Avoiding the finitely many nonzero numerator-polynomial zero sets gives an open dense full-measure set of alpha choices for which every baseline collision has a nonzero first inflow derivative in at least one direction. Such an open set contains rational tuples, so rational positive rates can be chosen if desired. This is an existence/avoidance statement, not a uniform bit-complexity bound on those rational choices.

Fix one such alpha tuple. For every pair and physical coordinate, its analytic branch difference in mu either is already nonzero at zero or has a nonzero derivative there. Thus it is not identically zero. Its zero set has measure zero and empty interior in the common connected perturbation cube. Avoiding the finite union proves:

**Theorem B.** For generic alpha in the stated bounded rate box, and then generic sufficiently small individual-inflow perturbations mu, each original species separately is injective on all 2^n labeled stable equilibria. The uniform stability and influence bounds of Theorem A and (N14) remain valid.

This strengthens exact scalar separation to positive attracting states and a uniform physical perturbation regime. It does not assert a useful minimum separation for every single species; clustered scalar codes can remain exponentially difficult to resolve statistically.


## 3. Exact-label recovery from adaptive Gaussian observations

### 3.1 A regular-graph edge-energy inequality

Let the hypotheses be the vertices of a finite undirected \(d\)-regular graph \(H=(V,E)\), where \(|V|=M\) and \(d\ge1\). Fix \(\sigma>0\). A common measurable action menu \(\mathcal A\) specifies known means \(\mu_a(v)\), measurable in the action. At each step a policy chooses an action using the full observed history and parameter-independent auxiliary randomness, then receives an independent observation with distribution \(N(\mu_a(v),\sigma^2)\). It may stop and issue a randomized \(V\)-valued decision. The same measurable policy is run under every hypothesis. Assume

\[
B=\sup_{v,a}\sum_{w\sim v}(\mu_a(v)-\mu_a(w))^2\lt \infty.
\tag{E1}
\]

**Theorem E.** If \(B>0\) and the uniform label error is at most \(\delta\in(0,1/2)\), then
\[
\frac1M\sum_v E_vT\ge
\frac{2\sigma^2d}{B}
\left[(1-\delta)\log(d/\delta)-h_{\mathrm{bin}}(\delta)\right].
\tag{E2}
\]
An infinite expectation makes the inequality automatic. If \(B=0\), every graph edge joins statistically identical hypotheses, so the stated uniform error is impossible.

**Proof.** Write \(P_v\) for the law of the full transcript, including the auxiliary randomization, actions, observations, stopping, and final decision. The common policy's conditional action, stopping, and decision kernels cancel in likelihood ratios. A Gaussian observation contributes its squared mean gap divided by \(2\sigma^2\) in conditional relative entropy. Pad the process after stopping with a common dummy symbol. The relative-entropy chain rule for its first \(L\) steps, followed by the increasing-sigma-field entropy limit, gives
\[
D(P_v\Vert P_w)=\frac1{2\sigma^2}E_v
\sum_{t=1}^{T}(\mu_{A_t}(v)-\mu_{A_t}(w))^2.
\tag{E3}
\]
For completeness, the finite-prefix entropies increase to that of the full padded transcript, while the nonnegative conditional Gaussian contributions converge by monotone convergence. The bound (E1) and finite \(E_vT\) make this sum finite for neighbors. The terminal decision is measurable from the stopped history and an independent randomization seed, so it introduces no extra relative entropy. This argument does not assume a deterministic horizon.

For neighboring \(w,v\), set \(q_{w,v}=P_w(\widehat v=v)\). Under \(P_v\), the same event has probability \(p\ge1-\delta\). Binary data processing yields
\[
D(P_v\Vert P_w)\ge \operatorname{kl}(p,q_{w,v})
\ge(1-\delta)\log(1/q_{w,v})-h_{\mathrm{bin}}(\delta).
\tag{E4}
\]
Indeed, drop the nonnegative term \((1-p)\log(1/(1-q_{w,v}))\) and use \(h_{\mathrm{bin}}(p)\le h_{\mathrm{bin}}(\delta)\), since \(p\ge1-\delta>1/2\). Zero probabilities have their extended-real interpretation.

For each fixed target \(w\), the events \(\{\widehat v=v:v\sim w\}\) are disjoint errors under \(P_w\). Their probabilities sum to at most \(\delta\). Convexity of \(-\log\) therefore gives
\[
\sum_{v\sim w}\log(1/q_{w,v})\ge d\log(d/\delta).
\tag{E5}
\]
Summing (E4) over the directed edges, grouped by these targets, bounds the total relative entropy below by \(Md[(1-\delta)\log(d/\delta)-h_{\mathrm{bin}}(\delta)]\). Group the same total by source \(v\) and apply (E3) and the pointwise bound (E1), before averaging over the adaptive actions. It is at most \(B\sum_vE_vT/(2\sigma^2)\). The two bounds prove (E2). The distinction between source and target in these two sums is necessary. \(\square\)

### 3.2 Application to the stable equilibrium code

Use the \(n\)-dimensional hypercube on the labels \(\{1,3\}^n\), so \(d=n\). Let \(z_b(\kappa)\) denote the labeled equilibrium at any fixed admissible perturbed rate vector. For an action \(a\in\mathbb R^N\) with \(\|a\|_2\le1\), set \(\mu_a(b)=a^Tz_b(\kappa)\). Equation (N14) gives \(B\le700\), uniformly over every action, label, graph, and allowed rate vector. Consequently
\[
\sup_b E_bT\ge\frac{2\sigma^2n}{700}
\left[(1-\delta)\log(n/\delta)-h_{\mathrm{bin}}(\delta)\right].
\tag{E6}
\]
This includes unlimited sensor switching, signed mixtures, an uncountable action menu, randomized decisions, and arbitrary stopping with finite expectation. The fixed \(X_i\)-measurement decoder from Section 2.7 belongs to this action class and uses
\[
T\le n\max\{1,\lceil8\sigma^2\log(2n/\delta)\rceil\}.
\tag{E7}
\]
For fixed positive \(\sigma\), fixed \(\delta_0\lt 1/2\), and \(0\lt \delta\le\delta_0\), the bracket in (E6) is bounded below by a positive constant times \(\log(n/\delta)\) for all sufficiently large \(n\). The ceiling in (E7) has no effect on that order. Thus the optimal worst-case expected total budget is \(\Theta(n\log(n/\delta))\) in this regime. This does not assert an order uniform down to arbitrarily vanishing noise; a sufficiently accurate observation can exploit generic scalar separation.

## 4. Gaussian observation with a pathwise distinct-sensor budget

The next results apply to arbitrary finite observation codes, not only chemical networks. In this section \(R\) denotes an unweighted sensor-mean radius. The application to Section 2 uses \(R=\rho\), rather than its weighted state radius.

### 4.1 Model and definitions

Let \(\Theta\) be a finite label set with \(|\Theta|=M\ge2\). Let
\(\mathcal J\) be a finite sensor menu. For every \(j\in\mathcal J\), let
\(\mu_j:\Theta\to\mathbb R\) be known. Suppose that there are known centers
\(c_{j1},\ldots,c_{jq_j}\), where \(1\le q_j\le q\), satisfying

\[
\mu_j(\theta)\in\bigcup_{\ell=1}^{q_j}
[c_{j\ell}-R,c_{j\ell}+R]
\quad\text{for all }j,\theta.
\tag{C2.1}
\]

The centers need not be distinct and the intervals may overlap. The radius
\(R\ge0\), cluster bound \(q\ge1\), and noise standard deviation \(\sigma>0\)
are known.

A policy has arbitrary internal randomization independent of \(\theta\).
At each time it chooses a sensor \(J_t\) as a measurable function of its
randomization and the past observations and actions, and obtains

\[
Y_t=\mu_{J_t}(\theta)+\sigma Z_t,\qquad Z_t\stackrel{\mathrm{iid}}{\sim}N(0,1).
\tag{C2.2}
\]

The policy may stop at a stopping time \(T\) and issue an arbitrarily randomized
label estimate. Its choices may use all the known functions \(\mu_j\); this
includes knowledge of the exact perturbed reaction rates and equilibria.
All noises and policy randomization are independent.

The first theorem assumes the hard constraints

\[
T\le m,\qquad
\left|\{J_t:1\le t\le T\}\right|\le k
\tag{C2.3}
\]

on every execution, up to null sets, where \(m\ge0\) and \(k\ge1\) is an integer.
The number \(m\) can be regarded as a real budget, since \(T\) is integral. Finite-prefix Gaussian laws have common positive support. Thus any almost-sure hard constraint under all labels transfers to the reference experiment used below; alternatively the policy can be deterministically capped without altering its law under any label.
The policy can change sensors in an arbitrary order, and the selected set can
depend on the observations. Neither the sensor set nor the allocation counts
need be fixed in advance.

Write

\[
\overline p_{\mathrm{succ}}
=\frac1M\sum_{\theta\in\Theta}
\Pr_\theta(\widehat\theta=\theta).
\tag{C2.4}
\]

Uniform error at most \(\delta\) implies
\(\overline p_{\mathrm{succ}}\ge1-\delta\).

### 4.2 Adaptive clustered-Gaussian strong converse

**Theorem C (clustered-Gaussian converse).** Under (C2.1)--(C2.3), for every \(\tau>0\),

\[
\overline p_{\mathrm{succ}}
\le
\min\left\{
1,\
\frac{q^k}{M}
\exp\!\left(\frac{kR^2}{2\tau^2}\right)
\left(1+\frac{m\tau^2}{k\sigma^2}\right)^{k/2}
\right\}.
\tag{C3.1}
\]

Consequently the infimum over \(\tau>0\) is also a valid upper bound.
In particular, when \(R>0\), uniform error at most \(\delta\lt 1\) requires

\[
m\ge
\frac{k\sigma^2}{R^2}
\left[
\frac{((1-\delta)M)^{2/k}}{e q^2}-1
\right]_+ .
\tag{C3.2}
\]

Here \([x]_+=\max\{x,0\}\). When \(R=0\),

\[
\overline p_{\mathrm{succ}}\le
\min\{1,q^k/M\},
\tag{C3.3}
\]

independently of the sample budget.

#### Proof: construction of the reference experiment

For each \(j\in\mathcal J\), independently draw a reference latent mean \(U_j\)
from

\[
\Pi_j=\frac1{q_j}
\sum_{\ell=1}^{q_j}N(c_{j\ell},\tau^2).
\tag{C3.4}
\]

Draw these latent means independently of the policy's private randomization.
Run exactly the same adaptive randomized policy, with observations
\(Y_t=U_{J_t}+\sigma Z_t\). Let \(Q_\tau\) be the resulting probability law of
the full stopped transcript, including all actions, observations, stopping
information, and any internal randomization needed to determine the policy.
This is a probability experiment, not a physically admissible reaction
model; reference means need not belong to the finite label family.

For any realized transcript \(\omega\), let \(V(\omega)\) be its set of
visited sensors and \(N_j(\omega)\) the number of visits to \(j\). Conditional
on the realized transcript, the factors specifying the policy, action
selection, and stopping decisions are the same under every label and under
the reference experiment. The sensor likelihoods factor as

\[
L_j(u)
=\prod_{\{t:J_t=j\}}
\frac1{\sqrt{2\pi}\sigma}
\exp\left[-\frac{(Y_t-u)^2}{2\sigma^2}\right].
\tag{C3.5}
\]

Independence of the latent reference means gives the exact factorization

\[
\frac{dP_\theta}{dQ_\tau}(\omega)
=
\prod_{j\in V(\omega)}
\frac{L_j(\mu_j(\theta))}
{\int L_j(u)\,\Pi_j(du)}.
\tag{C3.6}
\]

This identity does not assume that the visit counts or chosen sensors are
independent of the observations. Indeed, it is obtained by first fixing the
entire transcript and integrating its likelihood against the product prior.
The policy's likelihood factor depends on the transcript but not on the
unknown means, so it cancels. The common Gaussian observation support
ensures the required absolute continuity. One can equivalently derive the
identity on each possible finite stopped action sequence and then combine
the finitely many sequence lengths; randomized policies are integrated using
their common randomization law.

#### Proof: exact scalar likelihood bound

Fix a visited sensor, write \(N=N_j\ge1\), let \(\bar Y\) be its sample mean,
let \(a=\mu_j(\theta)\), and choose a center \(c\) with \(|a-c|\le R\).
Put \(v=N\tau^2/\sigma^2>0\). Gaussian integration yields

\[
\frac{L_j(a)}
{\int L_j(u)\,N(c,\tau^2)(du)}
=
\sqrt{1+v}\,
\exp\left\{
\frac{N}{2\sigma^2}
\left[
\frac{(\bar Y-c)^2}{1+v}-(\bar Y-a)^2
\right]
\right\}.
\tag{C3.7}
\]

To bound the exponent, set \(x=\bar Y-c\) and \(h=a-c\). Completing the square,

\[
\frac{x^2}{1+v}-(x-h)^2
=
-\frac{v}{1+v}
\left(x-\frac{(1+v)h}{v}\right)^2
+\frac{h^2}{v}
\le\frac{h^2}{v}.
\tag{C3.8}
\]

Thus

\[
\frac{L_j(a)}
{\int L_j(u)\,N(c,\tau^2)(du)}
\le
\sqrt{1+N\tau^2/\sigma^2}
\exp\left(\frac{R^2}{2\tau^2}\right).
\tag{C3.9}
\]

The reference mixture in (C3.4) assigns weight \(1/q_j\) to this component.
Therefore

\[
\frac{L_j(\mu_j(\theta))}
{\int L_j(u)\,\Pi_j(du)}
\le
q_j\exp\left(\frac{R^2}{2\tau^2}\right)
\sqrt{1+N_j\tau^2/\sigma^2}.
\tag{C3.10}
\]

#### Proof: pathwise control of adaptive allocation

Let \(r=|V(\omega)|\le k\). Multiplying (C3.10), using \(q_j\le q\), and
padding the visit-count list with \(k-r\) zeros gives

\[
\frac{dP_\theta}{dQ_\tau}(\omega)
\le q^k
\exp\left(\frac{kR^2}{2\tau^2}\right)
\prod_{i=1}^k\left(1+\frac{N_i\tau^2}{\sigma^2}\right)^{1/2}.
\tag{C3.11}
\]

The padding only enlarges the cluster and exponential factors, and leaves the
product unchanged. By concavity of \(\log(1+x)\) and
\(\sum_iN_i=T\le m\),

\[
\prod_{i=1}^k\left(1+\frac{N_i\tau^2}{\sigma^2}\right)^{1/2}
\le
\left(1+\frac{m\tau^2}{k\sigma^2}\right)^{k/2}.
\tag{C3.12}
\]

In particular, the factor multiplying \(1/M\) in (C3.1) dominates every
likelihood ratio pointwise, including on paths with data-dependent sensor
choice and stopping.
There is no union over possible sensor subsets and therefore no factor
depending on \(|\mathcal J|\).

#### Proof: conversion to success probability

Write \(p_\theta=dP_\theta/dQ_\tau\). If the final decision kernel is
\(\kappa_\theta(\omega)\), with \(\sum_\theta\kappa_\theta(\omega)\le1\),
then

\[
\begin{aligned}
\overline p_{\mathrm{succ}}
&=\frac1M\int\sum_\theta
\kappa_\theta(\omega)p_\theta(\omega)\,Q_\tau(d\omega)\\
&\le\frac1M\int\max_\theta p_\theta(\omega)\,Q_\tau(d\omega)\\
&\le
\frac{q^k}{M}
\exp\left(\frac{kR^2}{2\tau^2}\right)
\left(1+\frac{m\tau^2}{k\sigma^2}\right)^{k/2}.
\end{aligned}
\tag{C3.13}
\]

Choosing \(\tau=R>0\), imposing
\(\overline p_{\mathrm{succ}}\ge1-\delta\), and rearranging gives (C3.2).
When \(R=0\), take \(\tau\downarrow0\) in (C3.1), proving (C3.3).
Alternatively use the point-mass mixture on the cluster centers, for which
each visited-sensor likelihood ratio is at most \(q_j\). \(\square\)

### 4.3 Optimizing the reference variance

The exact optimized form can be useful close to the distinct-sensor threshold.
Assume \(R>0\), and put

\[
\beta=\frac{mR^2}{k\sigma^2}.
\]

With \(a=R^2/\tau^2>0\), Theorem C reads

\[
\overline p_{\mathrm{succ}}
\le \min\left\{1,\frac{q^k}{M}F(\beta)^{k/2}\right\},
\qquad
F(\beta):=\inf_{a>0}e^a(1+\beta/a).
\tag{C4.1}
\]

For \(\beta>0\), the derivative of the log objective is
\[
1-\frac{\beta}{a(a+\beta)}.
\]
It crosses zero once. The unique minimizer is
\[
a_\beta=\frac{\sqrt{\beta^2+4\beta}-\beta}{2}\in(0,1),
\quad
\beta=\frac{a_\beta^2}{1-a_\beta},
\tag{C4.2}
\]
and
\[
F(\beta)=\frac{e^{a_\beta}}{1-a_\beta}.
\tag{C4.3}
\]
Also \(F(0)=1\), interpreted as an infimum, and \(F\) is strictly increasing.

Set
\[
D=\frac{((1-\delta)M)^{2/k}}{q^2}.
\]
If \(D>1\), let \(a_D\in(0,1)\) be the unique solution of
\[
\frac{e^{a_D}}{1-a_D}=D.
\tag{C4.4}
\]
Any policy with uniform error at most \(\delta\) must satisfy the sharpened
bound
\[
m\ge \frac{k\sigma^2}{R^2}\frac{a_D^2}{1-a_D}.
\tag{C4.5}
\]
If \(D\le1\), this particular bound is zero. In particular, (C4.5) is positive
whenever \((1-\delta)M>q^k\), whereas the simpler choice \(\tau=R\)
becomes positive only at a larger threshold.

If one wants a named-function form, write \(W\) for the positive real Lambert
function. Then \(1-a_D=W(e/D)\), and the last factor in (C4.5) is
\[
\frac{(1-W(e/D))^2}{W(e/D)}.
\]
The implicit expression (C4.4) is sufficient without the named-function notation.

### 4.4 Arbitrary stopping times with an expected sample budget

**Corollary C′ (expected budget).** Suppose the distinct-sensor cap is still at most \(k\)
on every execution, but \(T\) need not be bounded. If the policy has uniform
error at most \(\delta\lt 1\) and
\(\sup_\theta E_\theta T\le B\lt \infty\), then for every
\(a>1/(1-\delta)\), when \(R>0\),

\[
B\ge\frac{k\sigma^2}{aR^2}
\left[
\frac{((1-\delta-1/a)M)^{2/k}}{eq^2}-1
\right]_+ .
\tag{C5.1}
\]

**Proof.** If \(B=0\), then \(T=0\) almost surely under every label, and the uniform-prior success is at most \(1/M\). Either the required risk is impossible or \((1-\delta)M\le1\), in which case the positive part in (C5.1) vanishes. Thus the bound holds. Assume \(B>0\). Stop the policy after \(\lfloor aB\rfloor\) observations and
declare failure if its original stopping rule has not yet stopped.
For integer-valued \(T\),
\(\{T>\lfloor aB\rfloor\}=\{T>aB\}\).
Markov's inequality gives a probability at most \(1/a\) under each label.
The truncated procedure therefore succeeds with probability at least
\(1-\delta-1/a>0\) under every label, has at most \(aB\) observations,
and still visits at most \(k\) sensors. Apply Theorem C. \(\square\)

The optimized version follows by using (C4.5) in the same argument.
The choice \(a=2/(1-\delta)\) preserves the \(M^{2/k}\) exponential dependence
and the factor \(k\) at fixed \(\delta\). These statements assume a hard cap on
the number of distinct sensors; merely bounding its expectation would be a
different resource constraint.

### 4.5 Sharpness in the abstract observation class

This section does not assert that the current reaction network realizes the
matching code for every \(k\). It proves that the power \(M^{2/k}\), the
total-budget factor \(k\), and the noise-to-cluster-radius scaling in
Theorem C cannot generally be improved for clustered Gaussian observation.

**Theorem P (abstract packing construction).** For every \(M\ge2\), \(k\ge1\), \(R>0\),
\(\sigma>0\), and \(\delta\in(0,1)\), there is a \(k\)-sensor observation
problem with \(M\) labels and all mean vectors in \([-R,R]^k\), hence
\(q=1\), that admits a deterministic nonadaptive estimator with uniform error
at most \(\delta\) and total number of scalar observations

\[
m\le
k+\frac{4\sigma^2k v_k^{2/k}}{R^2}\,
M^{2/k}
\left(\sqrt{k}+\sqrt{2\log(1/\delta)}\right)^2 ,
\tag{C6.1}
\]

where \(v_k\) is the volume of the Euclidean unit ball in \(\mathbb R^k\).
In particular,

\[
m\le k+
\frac{32\pi e\,\sigma^2}{R^2}M^{2/k}
\bigl(k+\log(1/\delta)\bigr).
\tag{C6.2}
\]

**Proof.** Put
\[
d=\frac{R}{v_k^{1/k}M^{1/k}}.
\]
Take a maximal \(d\)-separated finite subset \(\mathcal C\) of
\([-R,R]^k\). Such a set exists, for example by a greedy construction;
compactness makes every \(d\)-separated subset finite. Maximality means the
radius-\(d\) Euclidean balls centered at \(\mathcal C\) cover the cube.
Therefore
\[
(2R)^k
\le|\mathcal C|v_kd^k,
\qquad
|\mathcal C|\ge2^kM.
\tag{C6.3}
\]
Choose any \(M\) members of \(\mathcal C\) as the label mean vectors.
The \(j\)-th sensor reads the \(j\)-th coordinate.

Take
\[
t=\max\left\{1,\left\lceil
\frac{4\sigma^2}{d^2}
\left(\sqrt{k}+\sqrt{2\log(1/\delta)}\right)^2
\right\rceil\right\}
\]
observations from each sensor, and apply nearest-neighbor classification to
the vector of the \(k\) sample means. Under any label this vector equals the
true codeword plus \(N(0,(\sigma^2/t)I_k)\). A nearest-neighbor error requires
Euclidean noise norm at least \(d/2\). The standard Gaussian norm bound
\[
\Pr\{\|Z\|_2\ge\sqrt{k}+\sqrt{2x}\}\le e^{-x}
\quad(Z\sim N(0,I_k))
\tag{C6.4}
\]
with \(x=\log(1/\delta)\) gives uniform error at most \(\delta\).
Since \(t\le1+4\sigma^2d^{-2}
(\sqrt{k}+\sqrt{2\log(1/\delta)})^2\), (C6.1) follows.

For a direct volume bound, integrate \(e^{-\alpha\|x\|_2^2}\) over the unit
ball and then all of \(\mathbb R^k\):
\[
e^{-\alpha}v_k
\le(\pi/\alpha)^{k/2}.
\]
Taking \(\alpha=k/2\) gives \(v_k^{2/k}\le2\pi e/k\).
Also
\[
(\sqrt{k}+\sqrt{2x})^2\le2k+4x\le4(k+x).
\]
Substitution gives (C6.2). \(\square\)

For completeness, (C6.4) follows from the Gaussian concentration inequality,
or from the chi-square moment generating function and the elementary bound
\[
\Pr\{\|Z\|_2^2\ge k+2\sqrt{kx}+2x\}\le e^{-x}.
\]
This is a standard concentration step and is not counted as a new result.

#### Correct interpretation of matching

At fixed \(\delta\in(0,1)\) and a fixed upper bound on \(q\), for
\(M^{1/k}\) larger than a sufficiently large constant, Theorem C yields
\[
m\gtrsim \frac{\sigma^2 k}{R^2}M^{2/k},
\]
while Theorem P yields
\[
m\lesssim k+\frac{\sigma^2 k}{R^2}M^{2/k}.
\]
Thus the continuous statistical budget term is sharp, even against random
adaptive policies. It gives a full constant-factor order in the
noise-dominated regime
\((\sigma^2/R^2)M^{2/k}\gtrsim1\), for example when
\(\sigma/R>0\) is fixed and \(M^{1/k}\) is sufficiently large.

The additive \(k\) cannot be dropped without stating a regime. If the noise is
extremely small, a scalar sensor can encode all \(M\) labels with one
observation; an unconditional lower bound \(m\ge k\) would be false.
The construction proves existence in the abstract class. It is not a
matching upper bound for every prescribed family of concentration vectors.


## 5. Projection fibers and graph-dependent sensor curves

This section adds a more structural reference experiment. It can exploit
dependencies among baseline sensor readings which the independent
cluster-center reference in Section 4.2 deliberately ignores.

The fiber bound need not dominate the earlier \(q\)-cluster bound for every
possible baseline code: highly unequal fiber sizes can make its minimum
uninformative. When both assumptions apply, both bounds remain valid and one
may use the smaller upper bound. For the Boolean vertex/edge code below,
every projection has equal-size fibers. In that class the resulting graph
formula is exact at baseline.

### 5.1 Baseline-code model

Retain the finite label set \(\Theta\), \(|\Theta|=M\), finite sensor menu,
Gaussian observation policy, hard sample budget \(m\), and hard
distinct-sensor cap \(k\ge1\) from Section 4.1.
For every label and sensor suppose a known baseline code value
\(c_j(\theta)\) is specified, and

\[
|\mu_j(\theta)-c_j(\theta)|\le R
\quad\text{for every }\theta,j.
\tag{F1}
\]

No uniform bound on the number of baseline levels is required.
For \(V\subseteq\mathcal J\), define

\[
\mathcal F_V(\theta)
=\{\theta'\in\Theta:
  c_j(\theta')=c_j(\theta)\ \text{for all }j\in V\},
\qquad
f_V(\theta)=|\mathcal F_V(\theta)|.
\tag{F2}
\]

For the empty set, \(f_\varnothing(\theta)=M\).
Define the minimum projection fiber

\[
f_k
=\min_{\substack{V\subseteq\mathcal J\\|V|\le k}}
  \min_{\theta\in\Theta} f_V(\theta).
\tag{F3}
\]

Thus \(1\le f_k\le M\). The notation \(f_k\) is used exclusively for fiber
cardinality; \(\nu(G)\) below will denote graph matching number.

**Theorem F (adaptive projection-fiber converse).**
For every \(\tau>0\),

\[
\overline p_{\mathrm{succ}}
\le
\min\left\{
1,
\frac1{f_k}
\exp\left(\frac{kR^2}{2\tau^2}\right)
\left(1+\frac{m\tau^2}{k\sigma^2}\right)^{k/2}
\right\}.
\tag{F4}
\]

In particular, for \(R>0\), uniform error at most \(\delta\lt 1\) implies

\[
m\ge
\frac{k\sigma^2}{R^2}
\left[
\frac{((1-\delta)f_k)^{2/k}}{e}-1
\right]_+.
\tag{F5}
\]

At \(R=0\), arbitrary randomized adaptive policies obey

\[
\overline p_{\mathrm{succ}}\le1/f_k.
\tag{F6}
\]

The policy can depend on the complete known baseline code and on all
perturbed means, and can choose its sensor set using earlier observations.
No factor depending on the size of the sensor menu occurs.

### 5.2 Proof of the projection-fiber converse

The reference experiment now draws a baseline label
\(\Theta_0\) uniformly from \(\Theta\). Conditional on \(\Theta_0\), draw
the latent sensor means independently according to

\[
U_j\mid\Theta_0
\sim N(c_j(\Theta_0),\tau^2),
\qquad j\in\mathcal J.
\tag{F7}
\]

Run the same policy and the same Gaussian observation mechanism as in
Section 4.2, using these latent means. Denote its stopped-transcript law by
\(Q_\tau^{\mathrm{fib}}\). The latent sensor means are generally correlated
unconditionally, through the common baseline label. Their conditional
independence is the only factorization used.

Fix a realized transcript \(\omega\), with visited sensor set \(V\),
counts \(N_j\), and scalar likelihoods \(L_j\) as in (C3.5).
After removing the common policy/action/stopping factor, the reference
likelihood is

\[
q_\tau^{\mathrm{fib}}(\omega)
=\frac1M\sum_{\theta_0\in\Theta}
\prod_{j\in V}
I_j(c_j(\theta_0)),
\quad
I_j(c):=\int L_j(u)\,N(c,\tau^2)(du).
\tag{F8}
\]

For any particular true label \(\theta\), every
\(\theta_0\in\mathcal F_V(\theta)\) has the same centers on all visited
sensors. The summands indexed by those labels are therefore identical.
All summands are nonnegative, so

\[
q_\tau^{\mathrm{fib}}(\omega)
\ge
\frac{f_V(\theta)}{M}
\prod_{j\in V} I_j(c_j(\theta)).
\tag{F9}
\]

The true-label likelihood is
\(\prod_{j\in V}L_j(\mu_j(\theta))\), times the same canceled policy factor.
Apply the exact Gaussian likelihood inequality (C3.9) with
\(a=\mu_j(\theta)\), \(c=c_j(\theta)\), using (F1).
For \(r=|V|\le k\), this gives

\[
\frac{dP_\theta}{dQ_\tau^{\mathrm{fib}}}(\omega)
\le
\frac{M}{f_V(\theta)}
\exp\left(\frac{rR^2}{2\tau^2}\right)
\prod_{j\in V}
\left(1+\frac{N_j\tau^2}{\sigma^2}\right)^{1/2}.
\tag{F10}
\]

This is a pathwise identity followed by a pathwise inequality. In particular,
the dependence of \(V\) on the data does not turn the fiber into an
independent or prechosen set; (F9) is valid for each actual visited set.
Use \(f_V(\theta)\ge f_k\), pad counts with zeros to length \(k\), and apply
(C3.12). It follows that every true-label likelihood ratio is at most

\[
\frac{M}{f_k}
\exp\left(\frac{kR^2}{2\tau^2}\right)
\left(1+\frac{m\tau^2}{k\sigma^2}\right)^{k/2}.
\]

The maximum-likelihood success inequality (C3.13) divides this expression by
\(M\), proving (F4). Choosing \(\tau=R\) proves (F5).
At \(R=0\), take \(\tau\downarrow0\), or draw only the common uniform
baseline label and set \(U_j=c_j(\Theta_0)\). Then (F9) directly implies
a likelihood ratio at most \(M/f_k\), proving (F6). \(\square\)

The optimized bound of Section 4.3 applies with

\[
D=((1-\delta)f_k)^{2/k}.
\tag{F11}
\]

If \((1-\delta)f_k>1\), let \(a_D\in(0,1)\) solve
\(e^{a_D}/(1-a_D)=D\). Then

\[
m\ge\frac{k\sigma^2}{R^2}\frac{a_D^2}{1-a_D}.
\tag{F12}
\]

This refinement is strictly positive whenever the target success exceeds
the baseline fiber limit, even if the simpler bound (F5) is zero.

Exactly the truncation proof of Corollary C′ also shows that, when
\(\sup_\theta E_\theta T\le B\), the hard distinct-sensor cap is retained,
and \(a>1/(1-\delta)\),

\[
B\ge\frac{k\sigma^2}{aR^2}
\left[
\frac{((1-\delta-1/a)f_k)^{2/k}}{e}-1
\right]_+.
\tag{F13}
\]

### 5.3 Boolean vertex/edge observation codes

Let \(G=(\mathcal V,\mathcal E)\) be any finite undirected simple graph on
\(n\ge1\) vertices. The labels are all independent bit assignments
\[
b=(b_v)_{v\in\mathcal V}\in\{0,1\}^{\mathcal V}.
\]
The actual two concentration levels can instead be any two distinct values;
the bit notation is only a labeling convention.

Assume the original sensor menu has:

* at least one unary sensor at every vertex \(v\), whose baseline value is
  an injective function of \(b_v\);
* at least one edge sensor at every edge \(e=\{u,v\}\), whose baseline
  value is an injective function of the ordered endpoint pair
  \((b_u,b_v)\), using any fixed orientation for notation;
* only sensors of these two kinds. Multiple unary sensors at a vertex or
  multiple sensors on an edge are allowed, but they have the same baseline
  information support.

For a sensor set \(V\), let \(\operatorname{cov}(V)\subseteq\mathcal V\) be the
union of the associated unary vertices and edge endpoints.
Then two labels have the same baseline values on all sensors in \(V\)
if and only if they agree on \(\operatorname{cov}(V)\). Injectivity of the
unary and pair readouts proves the forward implication; locality proves the
reverse implication. Consequently every fiber of this projection has the
same size:

\[
f_V(b)=2^{n-|\operatorname{cov}(V)|},
\quad\text{independently of }b.
\tag{F14}
\]

Let
\[
c_G(k)
=\max_{|V|\le k}|\operatorname{cov}(V)|.
\tag{F15}
\]
This is a coverage number, not a probability. Let \(\nu(G)\) be the
maximum matching size of \(G\).

**Lemma G (exact coverage curve).**
For every integer \(k\ge0\),

\[
\boxed{c_G(k)=\min\{n,\,2k,\,k+\nu(G)\}.}
\tag{F16}
\]

**Proof of the upper bound.**
The bounds \(c_G(k)\le n\) and \(c_G(k)\le2k\) follow because a sensor
covers at most two vertices.
For the remaining bound, consider any selected set of at most \(k\) sensors.
Remove duplicate information supports if present, because this cannot reduce
the covered vertex set or increase the sensor count.
Let \(e\) be the number of selected distinct edge supports and \(s\) the
number of selected singleton supports; thus \(e+s\le k\).
Let \(H\) be the subgraph consisting of the selected edges and their
endpoints. If its nontrivial connected components are
\(H_1,\ldots,H_r\), every one satisfies
\(|\mathcal V(H_i)|\le|\mathcal E(H_i)|+1\).
At most \(s\) additional vertices can be covered by unary sensors outside
these components. Hence

\[
|\operatorname{cov}(V)|
\le e+r+s\le k+r.
\tag{F17}
\]

Choose one edge in each nontrivial component. These \(r\) edges have disjoint
vertex sets and form a matching in \(G\). Therefore \(r\le\nu(G)\), giving
\(|\operatorname{cov}(V)|\le k+\nu(G)\).
This proof covers redundant unary sensors lying inside selected-edge
components, which merely make the bound looser.

**Proof of attainment.**
Fix a maximum matching of size \(\nu=\nu(G)\).
If \(k\le\nu\), select \(k\) of its edge sensors. They cover exactly \(2k\)
vertices; since \(n\ge2\nu\) and \(k+\nu\ge2k\), this attains (F16).
If \(k\ge\nu\), select all \(\nu\) matching edge sensors and then add
unary sensors on distinct uncovered vertices until either \(k\) sensors
have been used or every vertex has been covered. This covers
\[
\min\{n,\,2\nu+(k-\nu)\}
=\min\{n,k+\nu\}.
\]
Because \(k\ge\nu\) implies \(2k\ge k+\nu\), this again attains
(F16). Empty graphs and isolated vertices are included: when \(\nu=0\),
the construction simply chooses unary sensors. \(\square\)

This matching/edge-cover calculation is an elementary classical graph fact.
The statistical consequences below are the point of introducing it here.

Equations (F14)--(F16) show that the minimum fiber is

\[
\boxed{f_k=2^{\,n-c_G(k)}.}
\tag{F18}
\]

### 5.4 Exact randomized-adaptive baseline success curve

**Theorem G (exact baseline success).**
In the noiseless baseline model, let policies be arbitrary randomized,
adaptive, and restricted to at most \(k\) distinct sensors.
Then the optimal worst-label success probability equals

\[
\boxed{
\sup_\pi\inf_b\Pr_b^\pi(\widehat b=b)
=2^{\,c_G(k)-n}.
}
\tag{F19}
\]

The optimal average success under the uniform label prior has the same
value. In the Gaussian baseline model with any fixed \(\sigma>0\), the
supremum of these optimal success probabilities over all finite sample
budgets is also (F19). This is a supremum/large-budget limit, not a claim
that every finite Gaussian budget attains the noiseless value.

**Proof.**
For \(k=0\), the decision is independent of the label; the upper bound is \(2^{-n}\), attained by a uniform guess. Assume \(k\ge1\). In the noiseless model, condition on the independent randomization seed and the observed transcript. Every label agreeing on all visited sensor values follows the same sequence of choices and gives that same transcript. Under the uniform prior the conditional label distribution is therefore uniform on its projection fiber. That fiber has at least \(2^{n-c_G(k)}\) labels, even though the visited set depends on earlier answers. Hence every noiseless adaptive policy has average success at most \(2^{c_G(k)-n}\). In the Gaussian model the same upper bound follows from the \(R=0\) fiber converse (F6) and (F18). In either model, worst-label success is no larger than average success.

For attainment, use the deterministic sensor set supplied by Lemma G
whose supports cover \(c_G(k)\) vertices. In the noiseless model their values
reveal all those bits. Guess each uncovered bit independently and uniformly.
For every true label the success probability is exactly
\(2^{-(n-c_G(k))}\). This proves both minimax and uniform-average equality.

For Gaussian observations, repeat each of these finitely many selected
sensors. Every sensor has finitely many distinct baseline levels and hence a
strictly positive minimum level separation. Sample means and nearest-level
decoding recover all covered bits with an error tending to zero uniformly
over the finite label family as the repetition count tends to infinity.
Independent uniform guesses for the uncovered bits then approach the same
success value. The upper bound holds at every finite budget by (F6).
\(\square\)

As a corollary, the minimum number of distinct original sensors permitting
noiseless exact identification is

\[
n-\nu(G).
\tag{F20}
\]

Indeed, since \(\nu(G)\le\lfloor n/2\rfloor\),
\(n-\nu(G)\ge\lceil n/2\rceil\), so the three constraints in (F16) first
permit \(c_G(k)=n\) exactly at \(k=n-\nu(G)\).
For any target uniform error \(\delta\lt 1/2\), the same distinct-sensor
threshold is necessary at baseline even with randomization and adaptive
selection: if \(c_G(k)\lt n\), (F19) is at most \(1/2\).

The full curve (F19), not only its complete-identification threshold,
depends on matching number. Some examples are:

| Graph | Matching number | Coverage with \(k\) sensors |
|---|---:|---|
| Edgeless graph | \(0\) | \(\min(n,k)\) |
| Star on \(n\ge2\) vertices | \(1\) | \(\min(n,2k,k+1)\) |
| Odd cycle on odd \(n\ge3\) vertices | \((n-1)/2\) | \(\min(n,2k)\) |
| Graph with a perfect matching | \(n/2\) | \(\min(n,2k)\) |

At \(k=0\) every graph has coverage zero and optimal success \(2^{-n}\).
Formula (F19) includes this case without division by \(k\).

### 5.5 Perturbed graph codes: a graph-dependent sample lower bound

Suppose the true means are within \(R>0\) of such a Boolean vertex/edge
baseline code, as in (F1). These means can depend on all bits after
perturbation; their locality is not assumed. Only their closeness to the
baseline code is used. Apply Theorem F with (F18).
Every random adaptive policy that uses at most \(m\) total observations,
visits at most \(k\ge1\) distinct sensors on every path, and has uniform
label error at most \(\delta\lt 1\), satisfies

\[
\boxed{
m\ge\frac{k\sigma^2}{R^2}
\left[
\frac{\bigl((1-\delta)2^{\,n-c_G(k)}\bigr)^{2/k}}{e}
-1
\right]_+.
}
\tag{F21}
\]

There is also the variance-optimized version (F11)--(F12) with
\[
D=\bigl((1-\delta)2^{\,n-c_G(k)}\bigr)^{2/k}.
\]
For \(\delta\lt 1/2\) it is strictly positive whenever \(k\lt n-\nu(G)\),
since then \(2^{n-c_G(k)}\ge2\).
The corresponding expected-budget version is

\[
\boxed{
B\ge\frac{k\sigma^2}{aR^2}
\left[
\frac{\bigl((1-\delta-1/a)2^{\,n-c_G(k)}\bigr)^{2/k}}{e}
-1
\right]_+,
\quad a>\frac1{1-\delta}.
}
\tag{F22}
\]

For an odd cycle, \(c_G(k)=2k\) below the complete-cover threshold, so
(F21) reduces exactly to the earlier \(q=4,M=2^n\) bound.
For a star and \(1\le k\le n-1\), \(c_G(k)=k+1\); this retains the larger
unresolved label dimension \(n-k-1\), rather than incorrectly counting
two fresh bits per new edge sensor.

The reaction family in Section 2 has precisely these baseline unary and edge-pair readings. Theorem A bounds every physical concentration displacement by \(\rho=7R\); hence the present results apply with sensor-mean radius \(\rho\). The stability and generic scalar separation used in that application are provided by Theorems A and B, independently of the Gaussian argument.

### 5.6 What this structural refinement does and does not close

The exact baseline success curve includes random/adaptive policies and
partial identification risk, and its optimal static sensor set is constructed
from a maximum matching. It is more informative than merely stating a minimum
sensor count. The perturbation theorem then converts the unresolved
projection-fiber dimension into a finite-sample information obstruction,
even when generic perturbation makes every individual coordinate injective.

Neither (F21) nor its optimized form is claimed sharp for every graph,
every perturbation, or every near-threshold \(k\). In particular, the matching
abstract-class construction of Section 4.5 does not automatically provide
matching reaction-rate designs for this graph family.

The Gaussian-mixture argument uses baseline geometry known to the analyst;
the policy itself is allowed complete knowledge of the perturbed means.
It therefore does not obtain its lower bound by hiding model parameters or
denying the observer access to the actual rates.


## 6. Consequences for one stable network family

Fix the graph, an admissible baseline coupling tuple, and the labeled equilibrium boxes of Section 2. Every coordinate weight is at most 7: this is immediate for \(X\) and \(Y\); for \(W_e\), \(56\alpha_e\le56/(8192D)\lt 1\). Thus Theorem A implies
\[
|z_{b,j}(\kappa)-z_{b,j}(\kappa_0)|\le\rho:=7R
=448\varepsilon/\eta
\tag{U1}
\]
for every physical species, label, and allowed independent-rate perturbation. The baseline code has unary \(X,Y\) sensors and ordered-pair \(W\) sensors. Its projection fibers are exactly those in Section 5, including all dependencies between different sensors. Equations (F4), (F12), and (F21) therefore give valid bounds with \(R\) replaced by \(\rho\) for this same stable family.

For generic coupling and inflow choices from Theorem B, the noiseless distinct-sensor threshold becomes one, although at baseline it is \(n-\nu(G)\). Nevertheless, a policy that is allowed at most one original species, even chosen randomly before observing data and with arbitrary subsequent stopping, faces exponential noisy cost. For a hard budget, since a connected graph has an edge and \(c_G(1)=2\),
\[
m\ge\frac{\sigma^2}{\rho^2}
\left[\frac{(1-\delta)^2 4^{n-2}}{e}-1\right]_+.
\tag{U2}
\]
The expected-budget version follows from (F13), with any \(a>1/(1-\delta)\). The lower bound applies despite the observer knowing the exact perturbed concentrations. It arises from how many baseline-equivalent labels the small perturbation must resolve, not from ignorance of the parameters.

At the opposite end, permitting arbitrary adaptive normalized linear mixtures does not reduce the fixed-positive-noise total cost below order \(n\log(n/\delta)\), by (E6). Measuring the original \(X_i\)'s achieves that order by (E7). Thus the exponential-versus-polynomial distinction, positive attraction, arbitrary adaptive sensing, and explicit robustness all occur in one construction. The constants are deliberately conservative and have not been optimized.

The dependence on graph matching number records more than a full-identification threshold. For a star, \(c_G(k)=\min(n,2k,k+1)\); for a graph with a perfect matching, \(c_G(k)=\min(n,2k)\). In the first case new edge sensors repeatedly include the same hub, and the fiber converse retains that redundancy. Graph families with growing maximum degree have the explicitly displayed \(D\)-dependent rate-perturbation cap; the claim of an \(n\)-independent cap is made only at fixed \(D\).

## 7. Active observation with addressed inflow interventions

### 7.1 Fixed network and permissible experiments

Let $G$ be a tree on $n\ge3$ vertices, with root $r$, height $h$, and maximum degree at most $D$. Use exactly the reaction list of Section 2, with

\[
 \eta=(16384D)^{-1},\quad \theta=(16D)^{-1},\quad
 \alpha_e\in[\eta,2\eta]
\]

for both orientations of every tree edge. The rates $\alpha_e$ are fixed once. There are $4n-2$ species and $15n-8$ reactions, all complexes have at most two molecules, and the actual reaction-column matroid is connected. The label set is the same $b\in\{1,3\}^n$ as in that construction.

Fix

\[
 0\lt \varepsilon\le \eta/2^{18},\qquad
 r_0=1/1024,\qquad R=64\varepsilon/\eta\le1/4096.
\]

Only the $n$ individual reactions $\varnothing\to X_i$ may be actuated. Write $\mu_i$ for the additive change of the corresponding rate from the reaction-table baseline; all other rates remain fixed. Throughout this note,

\[
 \mu\in[-\varepsilon,\varepsilon]^n.
\tag{I1.1}
\]

For each $b$, let $z_b(\mu)$ be the unique stable equilibrium in its specified box, and let $x_b(\mu)$ be its $X$ coordinates. The exact elimination, valid throughout (I1.1), is

\[
 y_i=x_i^2+\tfrac14,\qquad
 w_{ij}=\alpha_{ij}x_i(x_j^2+\tfrac14),
\]

\[
 f_i(x,\mu)=g(x_i)+\mu_i+x_i\sum_{j\sim i}\alpha_{ij}h(x_j)=0,
\quad
 g(x)=-\tfrac16(x-1)(x-2)(x-3),\quad h(x)=(x-1)(x-3).
\tag{I1.2}
\]

Fix a single nominal inflow vector $\mu^*$ with

\[
 \|\mu^*\|_\infty\le\varepsilon/2.
\tag{I1.3}
\]

For an intervention amplitude $0\lt s\le\varepsilon/2$, the experiment at vertex $v$ compares the **same physical root species** $X_r$ at the two inputs

\[
 \mu^*+s e_v,\qquad \mu^*-s e_v.
\tag{I1.4}
\]

Every input stays in (I1.1), including when other nominal inflows are nonzero. This is active observation of one fixed nominal network, with explicit, prescribed changes of already present inflow rates. It is not a passive experiment with fixed observation means.

The results below hold for every allowed fixed $\alpha$ and every $\mu^*$ satisfying (I1.3). Thus $\alpha$ and $\mu^*$ can, if desired, be chosen once from the generic sets in Section 2 so that every original species separately distinguishes all nominal labeled equilibria. No quantitative generic separation estimate is used in the active upper bound.

### 7.2 Uniform reduced-Jacobian bounds

Let

\[
 J=\partial_x f(x_b(\mu),\mu),\qquad A=-J.
\]

The same estimates below hold at any $x$ with $|x_i-b_i|\le r_0$, whether or not $x$ is an equilibrium. Direct differentiation of (I1.2) gives

\[
 J_{ii}=g'(x_i)+\sum_{j\sim i}\alpha_{ij}h(x_j),\qquad
 J_{ij}=\alpha_{ij}x_i(2x_j-4)\quad (i\sim j),
\tag{I2.1}
\]

and all other off-diagonal entries vanish. Put

\[
 q=12D\alpha_{\max}\le12/8192=3/2048\lt 1/512.
\tag{I2.2}
\]

The upper bound is $12/8192$, because the general allowed range is $\alpha_e\le2\eta$. For the special choice $\alpha_e=\eta$, it improves to $12/16384$; that improvement is not needed.

The following uniform inequalities hold:

\[
 \tfrac14\le A_{ii}\le\tfrac12,
 \qquad
 \sum_{j\ne i}|A_{ij}|\le q,
\tag{I2.3}
\]

\[
 \alpha_{ij}\le |J_{ij}|\le12\alpha_{ij},
 \qquad
 \operatorname{sgn}J_{ij}=\tau_j,
\quad
 \tau_j:=\begin{cases}-1,&b_j=1,\\+1,&b_j=3.\end{cases}
\tag{I2.4}
\]

To check the diagonal estimate, use

\[
 -g'(x)=\tfrac12(x-2)^2-\tfrac16,
\]

whose value differs from $1/3$ by at most $r_0+r_0^2/2$ in the two allowed intervals. Also $|h(x_j)|\le2r_0+r_0^2\lt 3r_0$, so the edge contribution is at most $3r_0D\alpha_{\max}\le3r_0/8192$. These give (I2.3) with a large margin. For (I2.4), $1-r_0\le x_i\le3+r_0\lt 4$ and $2-2r_0\le|2x_j-4|\le2+2r_0\lt 3$. Their lower product is greater than one, their upper product is less than twelve, and the sign of $2x_j-4$ is fixed by its label.

Every principal submatrix of $A$ has positive diagonal and strict row diagonal dominance. In particular,

\[
 \det A_U>0\quad\hbox{for every }U\subseteq V,
 \qquad\det A_\varnothing:=1.
\tag{I2.5}
\]

A self-contained proof is to connect $A_U$ continuously to its positive diagonal matrix by multiplying all off-diagonal entries by $t\in[0,1]$. Strict diagonal dominance makes every matrix along this path nonsingular, as follows by taking a largest absolute component of a hypothetical null vector. The determinant therefore never changes sign and is positive at $t=0$.

The same largest-component argument gives, for nonempty $U$,

\[
 \|A_U^{-1}\|_\infty
 \le (1/4-q)^{-1}\lt 5.
\tag{I2.6}
\]

These are signed matrices. There is no claim that $A$ itself is an $M$-matrix or that all its inverse entries are positive.

### 7.3 A signed inverse formula on a tree

The path/cofactor identity below is classical. In particular, it appears as Theorem 2, equation (3.2) in the original publication, in Carlos Martins da Fonseca, *A note on the inversion of acyclic matrices*, International Journal of Pure and Applied Mathematics **31**(3), 307–317 (2006). The publisher full text was inspected at [publisher full text](https://mail.ijpam.eu/contents/2006-31-3/3/3.pdf), Sections 3 and 5. Section 5, especially page 313, also derives the inverse-sign recurrence under positive complementary principal minors. Thus both the cofactor formula and the abstract sign propagation are classical. We include a self-contained Schur-complement proof to fix the orientation and signs. Neither these identities nor inverse-Jacobian response analysis is claimed as new. The present application supplies a uniform finite-amplitude response bound on every stable label branch and the fully counted observation protocol below.

**Lemma R1.** Let $A$ be a real matrix whose off-diagonal support is the two orientations of a tree. Suppose all its principal minors are positive. Let $P=(v_0=r,v_1,\ldots,v_d=v)$ be the unique simple path from $r$ to $v$. Then

\[
 (A^{-1})_{rv}
 =\left(\prod_{t=0}^{d-1}(-A_{v_t v_{t+1}})\right)
   \frac{\det A_{V\setminus P}}{\det A}.
\tag{I3.1}
\]

The product is one when $r=v$.

**Proof.** Put $F=V\setminus P$. If $F\ne\varnothing$, eliminate it by the Schur complement

\[
 C=A_{PP}-A_{PF}A_{FF}^{-1}A_{FP}.
\tag{I3.2}
\]

Each connected component of the forest $G[F]$ attaches to at most one path vertex: attachment at two distinct path vertices would create a cycle. Therefore the correction term in (I3.2) is diagonal. In path order, $C$ is tridiagonal with exactly the same adjacent off-diagonal entries as $A_{PP}$. If $F=\varnothing$, take $C=A_{PP}$.

Block inversion and the determinant identity give

\[
 (A^{-1})_{PP}=C^{-1},\qquad
 \det C=\det A/\det A_{FF}>0.
\tag{I3.3}
\]

The $(1,d+1)$ entry of the inverse of a nonsingular tridiagonal matrix is

\[
 (C^{-1})_{1,d+1}
 =\frac{\prod_{t=1}^{d}(-C_{t,t+1})}{\det C}.
\tag{I3.4}
\]

Indeed, its cofactor minor is triangular, with diagonal equal to the successive superdiagonal entries; the cofactor sign supplies the displayed minus signs. Substitution of (I3.3) proves (I3.1), including the one-vertex case. $\square$

**Lemma R2.** For the reduced Jacobian matrices in Section 7.2, the path Schur complement in (I3.2) satisfies

\[
 \|C\|_\infty
 \le\tfrac12+q+5q^2\lt 1.
\tag{I3.5}
\]

Consequently $0\lt \det C\lt 1$.

**Proof.** The rectangular induced infinity norms obey

\[
 \|A_{PF}\|_\infty\le q,\quad
 \|A_{FP}\|_\infty\le q,\quad
 \|A_{PP}\|_\infty\le\tfrac12+q.
\]

Combine these with (I2.6). For $F=\varnothing$, the correction is zero. Hadamard's inequality bounds the absolute determinant by the product of Euclidean row norms, hence by $\|C\|_\infty^{d+1}\lt 1$. Positivity follows from (I3.3) and (I2.5). $\square$

### 7.4 Root inflow-response theorem

**Theorem R.** For every $b\in\{1,3\}^n$, every $\mu\in[-\varepsilon,\varepsilon]^n$, and every vertex $v$,

\[
 \frac{\partial x_{b,r}}{\partial\mu_v}(\mu)
 =(A^{-1})_{rv},
\tag{I4.1}
\]

\[
 \operatorname{sgn}\frac{\partial x_{b,r}}{\partial\mu_v}
 =\prod_{u\in P(r,v)\setminus\{r\}}\tau_u,
\tag{I4.2}
\]

\[
 \left|\frac{\partial x_{b,r}}{\partial\mu_v}(\mu)\right|
 \ge\prod_{t=0}^{d-1}\alpha_{v_t v_{t+1}}
 \ge\eta^{d(r,v)}.
\tag{I4.3}
\]

All signs and lower bounds are uniform throughout the whole inflow cube. No genericity assumption is needed.

**Proof.** The equilibrium branch is analytic and its reduced Jacobian is nonsingular. Differentiating $f(x_b(\mu),\mu)=0$ yields $J\partial_\mu x+I=0$, so $\partial_\mu x=-J^{-1}=A^{-1}$. Apply Lemma R1, the positive principal-minor ratios, and (I2.4) to obtain the sign. Finally, Lemma R2 and (I3.4) show that the magnitude is at least the product of the edge magnitudes, which are each at least their $\alpha_e$. $\square$

The direction of the indices matters: $A^{-1}_{rv}$ is the response at the measured root $r$ to the inflow at $v$. Its path product uses the directed coefficients pointing from $r$ toward $v$. The sign is the product of the non-root labels on that path, not a product that includes the root label.

**Corollary R (finite intervention, not a derivative oracle).** Define

\[
 \Delta_v(b)=x_{b,r}(\mu^*+s e_v)-x_{b,r}(\mu^*-s e_v).
\tag{I4.4}
\]

Then

\[
 \operatorname{sgn}\Delta_v(b)
 =\prod_{u\in P(r,v)\setminus\{r\}}\tau_u,
 \qquad
 |\Delta_v(b)|\ge2s\prod_{e\in P(r,v)}\alpha_e
 \ge2s\eta^{d(r,v)}.
\tag{I4.5}
\]

**Proof.** Integrate (I4.1) along $\mu^*+t e_v$, $t\in[-s,s]$. By (I4.2), the integrand has the same nonzero sign throughout this segment. Integrating its magnitude lower bound proves (I4.5). $\square$

### 7.5 Exact decoding of every label with one observed species

For every non-root vertex, let $S_v=\operatorname{sgn}\Delta_v(b)$, and set $S_r=1$. Equation (I4.5) implies

\[
 \tau_v=S_vS_{\operatorname{parent}(v)}
 \quad(v\ne r).
\tag{I5.1}
\]

The root label itself is obtained by thresholding $x_{b,r}(\mu^*)$ at $2$, because $|x_{b,r}(\mu^*)-b_r|\le R\lt 1$. Thus all labels are determined by the nominal root value and the $n-1$ finite response signs.

The intervention sequence may be fixed in advance. A breadth-first execution is convenient, but adaptive actuator selection is not necessary. Every observation is still of $X_r$; no other species concentration is read. What is added to the passive model is a set of $n-1$ independently addressable, non-root inflow controls, used at two amplitudes each. Calling these controls “free” or counting them as only one experimental channel would be incorrect.

### 7.6 Repeated interventions preserve the same stable label

The full-state norm for each label is the fixed weighted norm from Section 2. On its original radius-$r_0$ box, the logarithmic norm of the full vector field Jacobian is at most $-1/64$, uniformly for every allowed rate perturbation, hence for every input (I1.1). At the original unperturbed equilibrium $z_b^0$, the perturbed vector field has norm at most $\varepsilon/\eta$. Therefore the standard maximum-norm differential inequality gives

\[
 D^+\|z(t)-z_b^0\|_b
 \le-\tfrac1{64}\|z(t)-z_b^0\|_b+\varepsilon/\eta.
\tag{I6.1}
\]

Consequently the **smaller radius-$R$ box**

\[
 \|z-z_b^0\|_b\le R=64\varepsilon/\eta
\tag{I6.2}
\]

is positively invariant for every allowed input. The boundary derivative in (I6.1) is at most zero; equivalently, integrating (I6.1) directly preserves the bound $R$. Since the state is continuous when a rate changes, the same common small box is invariant under any finite piecewise-constant intervention schedule.

Every nominal and actuated equilibrium is inside (I6.2). Starting from the unknown nominal equilibrium $z_b(\mu^*)$, the system therefore stays in the same label box through all interventions, including when the preceding phase has only approximately settled. There is no use of basin switching or preparation of a new label.

At any switch, both the current state and the new target equilibrium are within $R$ of $z_b^0$; their distance is at most $2R$. Full-state contraction then gives the root-coordinate settling bound

\[
 |x_r(t)-x_{b,r}(\mu_{\rm new})|
 \le2R e^{-t/64}.
\tag{I6.3}
\]

Hence one common waiting time

\[
 t_{\rm wait}=64\log\frac{8R}{s\eta^h}
\tag{I6.4}
\]

makes the root bias in each phase at most $s\eta^h/4$. The logarithm is positive under the stated parameter restrictions. The difference between the two phase biases is at most $s\eta^h/2$, whereas every ideal finite response has magnitude at least $2s\eta^h$. Its measured mean difference therefore keeps the correct sign and has magnitude at least $3s\eta^h/2$.

With fixed $D,\varepsilon,s$, (I6.4) is $O(h)$. For a tree of logarithmic height it is $O(\log n)$. More generally the displayed expression keeps the dependence on $s,\eta,R$ explicit.


### 7.7 Gaussian error and observation count

Each active observation at time \(u\) is \(Y=x_r(u)+\sigma Z\), with fresh independent standard Gaussian \(Z\). Measurement is noninvasive: the physical state follows the deterministic mass-action equations at the chosen inflow setting. Observation times within a phase can be one time unit apart. Only the readout has the specified Gaussian noise; the theorem does not introduce unmodeled stochastic state dynamics.

Fix \(\delta\in(0,1/2)\), \(\sigma>0\), and write \(\ell=\log(4n/\delta)\). Use
\[
t_0=\max\{1,\lceil8\sigma^2\ell\rceil\}
\]
root readings for the root bit. The concentration remains within \(R\le1/4096\) of either 1 or 3, so a threshold error has probability at most
\(\exp[-t_0(1-R)^2/(2\sigma^2)]\le\delta/(4n)\).

For each nonroot \(v\), visit the two settings \(\mu^*\pm s e_v\), wait as in (I6.4), and collect
\[
t=\max\left\{1,\left\lceil
\frac{8\sigma^2}{s^2\eta^{2h}}\ell
\right\rceil\right\}
\tag{T2}
\]
readings at each setting. The difference of the two sample averages has Gaussian noise variance \(2\sigma^2/t\). Its deterministic transient bias differs from the equilibrium difference by at most \(s\eta^h/2\). Because the equilibrium difference has magnitude at least \(2s\eta^h\), the signed mean remains at least \((3/2)s\eta^h\). Therefore a wrong sign has probability at most
\[
\exp\left[-\frac{9t s^2\eta^{2h}}{16\sigma^2}\right]
\le\exp(-\tfrac92\ell)\le\frac{\delta}{4n}.
\]
The means within a batch need not be exactly equal: their deterministic deviations are uniformly bounded, and the average of independent Gaussian noises still has the stated variance. Since the intervention order is fixed, no random-feedback complication is needed for this upper bound.

A union bound over the root and \(n-1\) signs makes the probability of any wrongly decoded label less than \(\delta\). On the event that all signs are correct, the path-parity identities recover all bits simultaneously. The exact total observation count is
\[
m_{\mathrm{active}}\le t_0+2(n-1)t.
\tag{T3}
\]
There are \(2(n-1)\) nonbaseline settings. With unit-duration observations, total elapsed time is at most
\[
t_0+2(n-1)(t_{\mathrm{wait}}+t),
\tag{T4}
\]
apart from a fixed implementation-dependent time per input switch, which can also be counted linearly.

### 7.8 A strict asymptotic separation in one network family

Take perfect binary trees with \(n=2^{h+1}-1\), \(h\ge2\), and \(D=3\). Then \(h\le\log_2 n\) and
\[
\eta^{-2h}\le n^{2\log_2(1/\eta)}.
\]
Fix \(\sigma>0\), \(\delta\in(0,1/2)\), and a positive \(s\le\varepsilon/2\), all independent of \(n\). Equations (I6.4) and (T2)--(T4) give
\[
m_{\mathrm{active}}=
O\left(n\left[1+\frac{\sigma^2}{s^2}
n^{2\log_2(1/\eta)}\log(n/\delta)\right]\right),
\]
and settling time \(O(n\log n)\). The polynomial exponent is large; this is an asymptotic separation and an explicit protocol, not a claim of small practical sample counts.

Choose once a generic coupling tuple and a generic nominal inflow vector \(\mu^*\) in the indicated half-size cube. Theorem B ensures every physical species is individually injective on the nominal labeled equilibria. For that very same fixed nominal model, the passive one-species converse gives, with \(\rho_0=7R\),
\[
m_{\mathrm{passive}}\ge
\frac{\sigma^2}{\rho_0^2}
\left[\frac{(1-\delta)^2 4^{n-2}}{e}-1\right]_+.
\tag{T5}
\]
The corresponding expected-budget passive bound follows from (F13), and holds for random sensor selection and arbitrary stopping. The active polynomial protocol is uniform over all coupling and nominal inflow choices in the permitted ranges, so it applies in particular to these generic nominal models. **Theorem T (fixed-network passive–active separation).** The exponential passive lower bound and polynomial active upper bound thus refer to the same fixed reaction network, the same unknown label, the same one-species detector, and the same scalar observation noise. Their difference is the explicitly counted ability to vary the addressed inflows.

No claim is made that the passive fiber converse remains valid when the means are deliberately changed between repetitions; its fixed-mean hypothesis is precisely what active probing removes. Nor is the polynomial active upper bound asserted to be optimal. This result supplies a constructive way around a passive precision obstruction while keeping the state in its original attraction box.


The additional control resources are explicit. Only one nonnominal inflow is used at a time. If \(\mathcal E_{\mathrm{input}}=\int\|\mu(t)-\mu^*\|_1\,dt\) counts cumulative absolute input displacement, the protocol has
\[
\mathcal E_{\mathrm{input}}\le2s(n-1)(t_{\mathrm{wait}}+t)
\]
when observations take one unit of time. This is also polynomial on balanced trees at fixed parameters. Hardware access to \(n-1\) addressed channels is still required; the one-detector statement does not eliminate that resource.

### 7.9 Any fixed set of detectors on the same tree

The response proof does not depend on which vertex is designated the root. It therefore yields a design upper bound for an arbitrary fixed nonempty subset \(S\subseteq V\) of measured \(X\) species, without changing the nominal rates. Put
\[
\mathcal C_\eta(S)=\sum_{v\notin S}\eta^{-2d(v,S)},
\qquad \ell=\log(4n/\delta).
\tag{T6}
\]
Construct a nearest-source breadth-first forest rooted at \(S\). Each nonsource vertex \(v\) has a parent one edge closer to its assigned source \(r(v)\), and the whole tree path from that source to \(v\) lies in its assigned component. First read each source bit at its nominal setting using \(t_0\) observations. For every nonsource \(v\), compare the two addressed settings \(\mu^*\pm s e_v\), observing only \(X_{r(v)}\). Use
\[
t_v=\max\left\{1,\left\lceil
\frac{8\sigma^2\ell}{s^2\eta^{2d(v,S)}}\right\rceil\right\},
\qquad
w_v=64\log\frac{8R}{s\eta^{d(v,S)}}
\tag{T7}
\]
samples and waiting time in each of those two settings. Theorem R and Corollary R give the same path-sign rule inside each assigned component. Its source has \(S_{r(v)}=1\), so multiplying neighboring response signs recovers every nonsource bit. Sections 7.6–7.7 give an error at most \(\delta/(4n)\) per response or source estimate. The union bound therefore still yields uniform label error less than \(\delta\).

**Corollary T (detector-placement upper bound).** For every such \(S\), with at most \(n-|S|\) independently addressed inflow channels and \(2(n-|S|)\) nonnominal settings,
\[
m\le |S|t_0+2\sum_{v\notin S}t_v
\le2n+8\sigma^2|S|\ell+
\frac{16\sigma^2\ell}{s^2}\mathcal C_\eta(S).
\tag{T8}
\]
The total waiting time is at most
\[
2\sum_{v\notin S}w_v
=128\left[(n-|S|)\log(8R/s)
 +\log(1/\eta)\sum_{v\notin S}d(v,S)\right].
\tag{T9}
\]
With unit-duration observations, add \(m\) to obtain elapsed time. The aggregate input displacement is at most \(s[2\sum_v w_v+2\sum_v t_v]\). The set \(S=V\) uses no interventions and recovers the ordinary \(O(n\log(n/\delta))\) coordinate decoder. A single root on a balanced tree gives Theorem T. Minimizing the explicit right-hand side over sets of at most \(k\) detector vertices provides a finite, graph-dependent design objective. It is an achievable upper bound, not a characterization of the optimal active or passive resource frontier.

The tree assumption is essential to the signed path argument: on a graph with cycles different path terms can cancel. The active statements do not assert unknown actuator calibration, general nonlinear system identification, a single unaddressed input, or an optimal polynomial exponent.

## 8. Active information barriers and a sharp geometric efficiency criterion

### 8.1. Fixed experiment and notation

Fix an integer \(D\ge2\), set \(\eta=(16384D)^{-1}\), and take the known reaction
network of Sections 2--7 on a connected simple graph \(G=(V,E)\), \(n=|V|\),
with maximum degree at most \(D\). Its fixed directed coupling constants obey
\(\alpha_{ij}\in[\eta,2\eta]\). The upper results below require \(G\) to be a
tree; the lower results hold on any such graph.

The only actuated rates are the existing individual inflows into \(X_i\).
The simultaneous input is any vector \(\mu\in[-\varepsilon,\varepsilon]^V\),
where \(0\lt \varepsilon\le\eta/2^{18}\). For each unknown label
\(b\in\{1,3\}^V\), \(x_b(\mu)\) is the \(X\)-coordinate vector of the unique
equilibrium in its specified stable box. It satisfies exactly
\[
 g(x_i)+\mu_i+x_i\sum_{j\sim i}\alpha_{ij}h(x_j)=0,\qquad
 g(x)=-\frac16(x-1)(x-2)(x-3),\quad h(x)=(x-1)(x-3).
 \tag{AC1}
\]
At zero input \(x_b(0)=b\). The preceding stability proof gives
\(|x_{b,i}(\mu)-b_i|\le r_0=1/1024\), uniform contraction and invariance of
the relevant physical label box under switching inputs.

Fix a nonempty detector set \(S\subseteq V\), consisting of the original
\(X\) species. A steady-state observation round chooses a pair
\((\mu_t,s_t)\in[-\varepsilon,\varepsilon]^V\times S\) and observes
\[
 Y_t=x_{b,s_t}(\mu_t)+\sigma Z_t,\qquad Z_t\stackrel{\rm iid}{\sim}N(0,1).
 \tag{AC2}
\]
The entire input vector, the measured detector, stopping, and the final
decision may depend measurably on the previous transcript and on independent
randomness. All policies know the graph, couplings, response functions and noise.
Every scalar readout counts one round, including repeats and different detectors
at the same setting. The label is preserved throughout. In this idealized
experiment each readout is of the appropriate equilibrium; no free transient
signal, derivative oracle, state noise, or unbounded gain is included.

Write
\[
 r(S)=\max_{v\in V}d(v,S),\qquad
 \mathcal T(G,S;\delta)=
 \inf_{\pi:\sup_bP_b(\widehat b\ne b)\le\delta}\sup_b E_bT .
 \tag{AC3}
\]
Inputs can be simultaneous and need not have sparse support. Thus the converse
is stronger than one for the preceding one-address-at-a-time protocol.

### 8.2. A residual-coordinate influence estimate

The key step uses \(u_i=h(x_i)\), which vanishes at **both** stable baseline
values. Bounding the raw difference \(x_v(b)-x_v(b^{(v)})\) by a constant would
lose the intervention-amplitude dependence.

Let \(A=-\partial_x f\), where \(f\) is the left side of (AC1). The preceding
elementary bounds, valid throughout every label box, are
\[
 \frac14\le A_{ii}\le\frac12,\qquad
 \sum_{j\ne i}|A_{ij}|\le q\le3/2048,
 \qquad \|A^{-1}\|_\infty\lt (1/4-q)^{-1}\lt 5.
 \tag{AC4}
\]
Every principal submatrix has positive determinant. For completeness the
diagonal bound follows from
\(-g'(x)=\frac12(x-2)^2-\frac16\), while
\(|h(x)|\le3r_0\) and
\(|\partial_{x_j}f_i|=|\alpha_{ij}x_i(2x_j-4)|\le12\alpha_{ij}\).

**Lemma AR1 (input-sized residual displacement).** For every allowed \(\mu,b\),
\[
 \|x_b(\mu)-b\|_\infty\le5\|\mu\|_\infty,\qquad
 |h(x_{b,i}(\mu))|\le15\|\mu\|_\infty.
 \tag{AC5}
\]

**Proof.** The whole line segment \(t\mu\), \(0\le t\le1\), stays in the input
cube. Implicit differentiation gives
\(\frac{d}{dt}x_b(t\mu)=A_b(t\mu)^{-1}\mu\). Integrating (AC4) proves the first
bound. Along either stable interval \(|h'(x)|=|2x-4|\lt 3\), and \(h(b_i)=0\).
The mean value theorem proves the second bound. \(\square\)

Define
\[
 M_{ij}=\begin{cases}64\alpha_{ij},&i\sim j,\\0,&\text{otherwise},\end{cases}
 \qquad H=(I-M)^{-1}=\sum_{\ell\ge0}M^\ell,\qquad \kappa=1/128.
 \tag{AC6}
\]
Both row and column sums of \(M\) are at most \(\kappa\).

**Lemma AR2 (uniform controlled single-bit influence).** If \(b'\) is obtained
from \(b\) by flipping only coordinate \(v\), then, for every allowed common
input \(\mu\) and every \(i\ne v\),
\[
 |x_{b,i}(\mu)-x_{b',i}(\mu)|
 \le30\|\mu\|_\infty H_{iv}
 \le \frac{30\|\mu\|_\infty}{1-\kappa}\,\kappa^{d(i,v)} .
 \tag{AC7}
\]
The bounds are simultaneous in all labels, all input vectors and all allowed
coupling tuples.

**Proof.** Put \(x=x_b(\mu)\), \(x'=x_{b'}(\mu)\),
\(u_i=h(x_i)\), \(u_i'=h(x_i')\), and \(e_i=|u_i-u_i'|\).
At the flipped vertex, (AC5) gives \(e_v\le30\|\mu\|_\infty\).

If \(i\ne v\), then \(x_i,x_i'\) lie in the same interval around \(b_i\).
Subtract the two equilibrium equations, keeping the neighbor residuals
\(u_j\) fixed in the first term:
\[
 g(x_i)-g(x_i')+(x_i-x_i')\sum_j\alpha_{ij}u_j
   =-x_i'\sum_j\alpha_{ij}(u_j-u_j').
 \tag{AC8}
\]
The coefficient of \(x_i-x_i'\) has absolute value at least \(1/4\):
apply the mean value theorem inside the same branch and the diagonal estimate
in (AC4), with the fixed neighbor residuals \(u_j\). Since \(0\lt x_i'\lt 4\),
\[
 |x_i-x_i'|\le16\sum_j\alpha_{ij}e_j,\qquad
 e_i\le48\sum_j\alpha_{ij}e_j\le (Me)_i .
 \tag{AC9}
\]
Thus \(e\le30\|\mu\|_\infty e_v^{\rm coord}+Me\).
Iteration (or multiplication by \(H\)) yields
\(e_i\le30\|\mu\|_\infty H_{iv}\).
On a common stable interval \(h\) is strictly monotone with
\(|h'|\ge2-2r_0>1\); hence \(|x_i-x_i'|\le e_i\).

Finally \((M^\ell)_{iv}=0\) for \(\ell\lt d(i,v)\), and
\((M^\ell)_{iv}\le\|M^\ell\|_\infty\le\kappa^\ell\).
Sum the resulting geometric series. \(\square\)

The residual transformation is essential: at \(\mu=0\) the signal at a
nonflipped \(X_i\) is exactly zero, and (AC7) retains this fact. It gives a
control-uniform bound rather than a statement about one frozen passive code.

### 8.3. Converse for the full simultaneous-input, feedback and stopping class

Let
\[
 L_\delta=\operatorname{kl}(1-\delta,\delta)
 =(1-2\delta)\log\frac{1-\delta}{\delta},\qquad 0\lt \delta\lt 1/2,
 \quad C=30/(1-\kappa).
 \tag{AC10}
\]

**Theorem AR1 (radius and input-exposure obstructions).** Suppose \(S\ne V\).
Every policy in (AC2) with uniform exact-label error at most \(\delta\) satisfies,
for every label \(b\),
\[
 E_b\sum_{t=1}^{T}\|\mu_t\|_\infty^2
 \ge \frac{2\sigma^2 L_\delta}{C^2}\kappa^{-2r(S)},
 \tag{AC11}
\]
and therefore
\[
 \mathcal T(G,S;\delta)
 \ge \frac{2\sigma^2 L_\delta}{C^2\varepsilon^2}
             \kappa^{-2r(S)} .
 \tag{AC12}
\]
Infinite expectations satisfy these inequalities automatically.

**Proof.** Choose \(v\notin S\) with \(d(v,S)=r(S)\), and compare \(b\) to
\(b'=b^{(v)}\). Conditional on the same realized transcript, a common policy
chooses the same distribution of actions under the two hypotheses. The
conditional Gaussian KL contribution is
\((x_{b,s_t}(\mu_t)-x_{b',s_t}(\mu_t))^2/(2\sigma^2)\).
The policy's action, stopping and decision kernels contribute no extra KL.
Padding after stopping and using the relative-entropy chain rule first at a
finite horizon and then by monotone convergence gives
\[
 D(P_b\Vert P_{b'})=
 \frac{1}{2\sigma^2}E_b\sum_{t=1}^T
 (x_{b,s_t}(\mu_t)-x_{b',s_t}(\mu_t))^2 .
 \tag{AC13}
\]
Lemma AR2 bounds this by
\(C^2\kappa^{2r(S)}E_b\sum_t\|\mu_t\|_\infty^2/(2\sigma^2)\).
The event \(\{\widehat b=b\}\) has probability at least \(1-\delta\) under \(b\)
and at most \(\delta\) under \(b'\); binary data processing lower-bounds (AC13)
by \(L_\delta\). This proves (AC11), and the bound
\(\|\mu_t\|_\infty^2\le\varepsilon^2\) proves (AC12). \(\square\)

No restriction on the number of actuated nodes, feedback rules or finite
expected stopping was imposed. Input exposure in (AC11) is the sum of squared
maximum rate displacements **per scalar observation**, not continuous-time
physical energy; no time or power interpretation is substituted for it.

The exact Green matrix in (AC7) gives a sharper version of (AC11):
for any \(v\notin S\), replace \(C^2\kappa^{2r(S)}\) by
\(900\max_{s\in S}H_{sv}^2\).

#### 8.3.1 A distance-layer entropy strengthening

For an integer \(j\ge1\), put
\(V_j=\{v:d(v,S)\ge j\}\) and \(N_j=|V_j|\).
If \(N_j\ge1\), the regular-hypercube edge-energy argument from the preceding
paper, applied only to the bits in \(V_j\), gives
\[
 \sup_b E_bT\ge
 \frac{2\sigma^2}{C^2\varepsilon^2}\kappa^{-2j}
 \left[(1-\delta)\log(N_j/\delta)-h_{\rm bin}(\delta)\right].
 \tag{AC14}
\]
Indeed every action has total squared mean separation over the \(N_j\)
neighbors of the restricted hypercube at most
\(N_jC^2\varepsilon^2\kappa^{2j}\). The graph degree \(N_j\) cancels this
factor in the edge-energy inequality. Fixing the other bits can only make
the original recovery problem easier. The same argument with variable
\(\|\mu_t\|_\infty^2\) bounds the average input exposure on that subcube.
Equation (AC12) remains useful for \(\delta\) near \(1/2\), where the
bracket in a coarse entropy lower bound can be nonpositive.

Also the preceding full-code bound \(\|D_b^z(\mu)\|_2^2\le700\) is uniform
over the input cube. Taking the action to be \((\mu,a)\), rather than only
the readout vector \(a\), proves the active analogue
\[
 \sup_b E_bT\ge
 \frac{2\sigma^2n}{700}
 \left[(1-\delta)\log(n/\delta)-h_{\rm bin}(\delta)\right].
 \tag{AC15}
\]
This includes all actions in (AC2), and even arbitrary unit-gain linear
readouts of the full equilibrium state. It does not assert (AC15) for
transient observations.

### 8.4. Simultaneous finite-amplitude response-sign estimation

This section improves the preceding sequential sum over actuated vertices.
Random simultaneous perturbation is an established technique: see Spall [19]. We do not claim
the idea of estimating multiple coordinate responses from a pair of
perturbed measurements as new. Here monotonicity of each signed partial
derivative on an entire input cube makes a **fixed, nonvanishing amplitude**
valid for the exact label-sign task, without a derivative-approximation
bias or a small-amplitude limit.

Fix a tree \(G\), a nominal input \(\|\mu^*\|_\infty\le\varepsilon/2\), and
an amplitude \(0\lt s\le\varepsilon/2\). Choose any nearest-source forest rooted
at \(S\). Let \(U_r\) be the nonsource vertices assigned to \(r\in S\),
and \(h_r=\max_{v\in U_r}d(r,v)\) if \(U_r\ne\varnothing\).
Every parent of a nonsource vertex remains in its assigned component.
For \(v\in U_r\), write
\[
 \gamma_{rv}(b)=\prod_{u\in P(r,v)\setminus\{r\}}
       \tau_u,\qquad
 \tau_u=-1\ (b_u=1),\quad \tau_u=+1\ (b_u=3).
 \tag{AC16}
\]
The preceding tree response theorem states, uniformly over the entire cube,
\[
 \operatorname{sgn}\partial_{\mu_v}x_{b,r}(\mu)=\gamma_{rv}(b),
 \quad |\partial_{\mu_v}x_{b,r}(\mu)|\ge\eta^{d(r,v)},
 \quad \|\partial_\mu x_b(\mu)\|_\infty\lt 5.
 \tag{AC17}
\]

In one paired trial for root \(r\), choose independent Rademacher signs
\(\xi_v\), \(v\in U_r\), set \(\xi=0\) outside \(U_r\), and read \(X_r\)
at the two simultaneous settings \(\mu^*\pm s\xi\).
Let their noisy difference be
\[
 D(\xi)=x_{b,r}(\mu^*+s\xi)-x_{b,r}(\mu^*-s\xi)+W,
 \qquad W\sim N(0,2\sigma^2).
 \tag{AC18}
\]
For every vertex use the statistic \(\xi_vD(\xi)\) from this same pair.

**Lemma AR3 (finite-amplitude sign preservation).** For every \(v\in U_r\),
\[
 \gamma_{rv}\, E[\xi_vD(\xi)]\ge 2s\eta^{d(r,v)} .
 \tag{AC19}
\]
The centered statistic \(\xi_vD(\xi)-E[\xi_vD(\xi)]\) is sub-Gaussian with
variance proxy \(100s^2+2\sigma^2\).

**Proof.** The distribution of \(\xi\) is invariant under \(\xi\mapsto-\xi\),
so
\[
 E[\xi_vD(\xi)]=2E[\xi_v x_{b,r}(\mu^*+s\xi)].
\]
Conditional on all coordinates except \(v\), the last expectation is
one half of the difference obtained by changing \(\mu_v\) from
\(\mu_v^*-s\) to \(\mu_v^*+s\), holding all other inputs fixed.
The signed derivative in (AC17) has its fixed sign and a uniform magnitude
lower bound along this segment. Integrate it to obtain (AC19).

By the last bound in (AC17), the noiseless difference in (AC18) has absolute
value at most \(10s\). Therefore its product with \(\xi_v\) lies in
\([-10s,10s]\), and Hoeffding's lemma gives variance proxy \(100s^2\)
after centering. Conditional on \(\xi\), the noise \(\xi_vW\) has the
same \(N(0,2\sigma^2)\) distribution. Its conditional moment generating
function is constant in \(\xi\); multiplication of moment generating
functions gives the displayed proxy. No independence across different
coordinates \(v\) is required. \(\square\)

#### 8.4.1 Decoder and explicit budget

Put \(\ell=\log(4n/\delta)\), and
\[
 t_0=\max\{1,\lceil8\sigma^2\ell\rceil\},\qquad
 N_r=\left\lceil (100+2\sigma^2/s^2)\eta^{-2h_r}\ell\right\rceil
      \quad(U_r\ne\varnothing).
 \tag{AC20}
\]
Read each source bit at its nominal setting \(t_0\) times. For each
nonempty \(U_r\), perform \(N_r\) independent paired Rademacher trials
and estimate \(\gamma_{rv}\) by the sign of
\(N_r^{-1}\sum_{a=1}^{N_r}\xi_{a,v}D_a\).

The sub-Gaussian tail bound and (AC19) give an error probability at most
\(\delta/(4n)\) for every response sign, with considerable slack in
(AC20). The source thresholds have the same bound. Recover each
nonsource label by
\(\tau_v=\gamma_{rv}\gamma_{r,p(v)}\), where
\(\gamma_{rr}=1\); the source bit is read directly. A union bound proves
uniform error below \(\delta\).

**Theorem AR2 (multiplexed upper bound).** In the experiment (AC2),
\[
 \mathcal T(G,S;\delta)\le |S|t_0+
     2\sum_{r:U_r\ne\varnothing}N_r .
 \tag{AC21}
\]
In particular,
\[
 \mathcal T(G,S;\delta)\le
 |S|\max\{1,\lceil8\sigma^2\ell\rceil\}
 +2|S|+
 2(100+2\sigma^2/s^2)\ell
       \sum_{r:U_r\ne\varnothing}\eta^{-2h_r}.
 \tag{AC22}
\]
Each nonsource inflow remains independently addressable, and many are driven
at once. The number of paired trials is a number of distinct experimental
visits; it is not two free experiments independent of the number of
averaged trials. Processing the direct source readings costs
\(O(|S|t_0)\) elementary arithmetic operations. The paired-response
statistics cost \(O(n\sum_{r:U_r\ne\varnothing}N_r)\), and constructing
the forest and recovering its labels costs \(O(n)\). Thus a direct
implementation of the complete controller uses
\(O(n+|S|t_0+n\sum_{r:U_r\ne\varnothing}N_r)\) operations and never
enumerates the \(2^n\) labels. This count includes \(S=V\): then the
paired-trial sum is empty, while the direct source readings still have
to be processed.

The preceding budget summed \(\eta^{-2d(v,S)}\) over every nonsource vertex.
The new budget sums the worst depth only once per detector component.
For one root of a perfect binary tree this removes a factor of order \(n\)
from that particular sufficient observation bound. This is an improvement
of a proved upper bound, not a claim of the exact minimax polynomial exponent.

#### 8.4.2 Finite physical settling, kept separate from the converse

Use the original common invariant radius-\(R\) label box, where
\(R=64\varepsilon/\eta\). Let
\[
 w_r=64\log\frac{8R}{s\eta^{h_r}} .
 \tag{AC23}
\]
After **each** input switch for root \(r\), wait \(w_r\), then take the
one scalar observation. The concentration error from equilibrium is at most
\(s\eta^{h_r}/4\) in each phase. Thus each paired statistic differs from
its ideal counterpart by a possibly history-dependent quantity of absolute
value at most \(s\eta^{h_r}/2\).

The independent ideal Rademacher/noise summands still obey Lemma AR3.
A deterministic bound on the average transient error leaves signed margin
at least \((3/2)s\eta^{h_r}\). With (AC20) the one-sided error probability is
at most
\[
 \exp\left\{-\frac{N_r(3s\eta^{h_r}/2)^2}
 {2(100s^2+2\sigma^2)}\right\}
 \le e^{-(9/8)\ell}\le\delta/(4n).
 \tag{AC24}
\]
The policy can choose its full sequence of signs in advance. A source reading
can be thresholded at any stage, since it remains within \(R\lt 1\) of its
label. With unit duration per observation, elapsed time is bounded by
\[
 |S|t_0+2\sum_{r:U_r\ne\varnothing}N_r(1+w_r).
 \tag{AC25}
\]
A unit switch overhead adds at most the number of visits. Simultaneously
driving \(U_r\) costs \(s|U_r|\) in instantaneous \(L^1\) input displacement,
so cumulative additional displacement relative to the nominal input \(\mu^*\) is bounded by
\[
 2s\sum_{r:U_r\ne\varnothing}|U_r|N_r(1+w_r).
 \tag{AC26}
\]
If displacement is instead measured from zero input, add \(\|\mu^*\|_1\) times the elapsed-time bound (AC25); this extra cost is at most \(n\varepsilon/2\) times that bound. Thus it also remains polynomial under the radius criterion below. The per-readout squared exposure in Theorem AR1 is a different resource and is measured from zero input. All these quantities are explicitly counted. The small common box remains
invariant, so no trial changes the label.

The implementable upper bound (AC25) holds for these specific transient
observation times. Equations (AC11)–(AC15) are only lower bounds for
steady-state observations and are not claimed for arbitrary transient sampling.
This distinction is material.

### 8.5. A complete polynomial-feasibility criterion

Consider a sequence of the fixed known tree networks above with
\(n\to\infty\), maximum degrees bounded by the same \(D\), arbitrary allowed
coupling tuples, arbitrary nonempty detector sets \(S_n\), and fixed positive
\(\varepsilon,\sigma,s\) satisfying the displayed restrictions. Fix
\(\delta\in(0,1/2)\). The nominal inputs may vary with \(n\) inside their
half-size cubes. Constants in a polynomial cost bound may depend on these
fixed physical parameters, but not on \(n\), the label or the coupling tuple.

**Theorem AR3 (sharp radius threshold for polynomial steady-state recovery).**
\[
 \mathcal T(G_n,S_n;\delta)=n^{O(1)}
 \quad\Longleftrightarrow\quad
 r(S_n)=O(\log n).
 \tag{AC27}
\]
The forward implication applies to all simultaneous-input, feedback and
finite-expected-stopping policies in (AC2). The reverse implication is witnessed
by the explicit nonadaptive multiplexed protocol, and its finite-settling
implementation has polynomial elapsed time and cumulative input displacement.

**Proof.** If \(r(S_n)\le A\log n\), (AC22), \(h_r\le r(S_n)\), and
\(|S_n|\le n\) give a polynomial observation bound.
Also \(w_r=O(1+r(S_n))=O(\log n)\); (AC25) and (AC26) remain polynomial.

Conversely suppose \(\mathcal T(G_n,S_n;\delta)\le C_0n^p\) eventually.
When \(r(S_n)\ge1\), (AC12), whose prefactor is a fixed positive constant, yields
\[
 2r(S_n)\log(1/\kappa)
 \le p\log n+\log(C_0C^2\varepsilon^2/(2\sigma^2L_\delta)).
\]
Thus \(r(S_n)=O(\log n)\). When \(r(S_n)=0\) the same conclusion is automatic.
The argument covers nonmonotone sequences: a subsequence with
\(r(S_n)/\log n\to\infty\) rules out any eventual polynomial bound.
\(\square\)

There is also a logarithmic-scale characterization. For the same fixed
parameters and sufficiently large \(n\), (AC15), (AC12), and (AC22) imply constants
\(0\lt c\lt C'\lt \infty\), uniform over the allowed trees, couplings and detector sets,
such that
\[
 c(\log n+r(S))\le
 \log(1+\mathcal T(G,S;\delta))
 \le C'(\log n+r(S)).
 \tag{AC28}
\]
This does **not** identify the multiplicative sample complexity or the exact
base of its distance exponential. It does identify precisely when a
detector placement has polynomial cost; neither extra simultaneous input
channels nor feedback can turn a superlogarithmic covering radius into
polynomial cost in the stated experiment.

#### 8.5.1 Exact detector threshold on a path

For the path \(P_n\), \(k\) fixed detector vertices can have covering radius
at most \(r\) iff \(k(2r+1)\ge n\). Necessity follows because each radius-\(r\)
ball contains at most \(2r+1\) vertices. For sufficiency, partition the path
into at most \(k\) consecutive blocks of length at most \(2r+1\) and place a
detector at a middle vertex of every block. Consequently
\[
 \min_{|S|\le k}r(S)
 =\left\lceil\frac{n-k}{2k}\right\rceil,\qquad 1\le k\le n.
 \tag{AC29}
\]
For a sequence \(k_n\), there exists a placement of at most \(k_n\) detectors
with polynomial active steady-state observation complexity iff
\(k_n=\Omega(n/\log n)\). In particular, one detector on a path has
exponential necessary cost even with bounded simultaneous inflow access
to every node; one detector on a balanced binary tree has polynomial cost.
This is a topology-dependent obstruction within the same reaction and
control framework, rather than a comparison of different input capabilities.

## 9. One explicit passive physical design for every sensor budget

### 9.1. Fixed instance and observation class

For every n ≥ 3 take the path 1--2--...--n, D=2, and use the exact reaction list (N1) of Sections 2--7. Fix once, independently of k,

\[
\alpha_{ij}=\alpha=\eta=1/32768,\qquad
\varepsilon=\eta/2^{18},\qquad \mu=\varepsilon/2.
\tag{P0}
\]

Increase every individual X inflow by the same positive number mu. All other rates stay fixed. The equilibrium belonging to b in {1,3}^n is denoted x^b. Theorem A applies, with radius r0=1/1024 and R=64 epsilon/eta=1/4096. In particular |x_i^b-b_i| ≤ r0, all labels are stable, and all positive rates and network-size-uniform stability claims remain valid. The inference guarantee below concerns this specified nominal design, not every independent-rate perturbation.

At every passive observation the experimenter selects one original species and receives its exact equilibrium concentration plus a fresh N(0,sigma^2) error. The rates never change during inference. The class allows randomized adaptive sensor choices and arbitrary stopping, but on each path at most k distinct species may be read. Let B_n(k,delta) be the infimum worst-label expected number of scalar observations over policies with uniform label error at most delta. The upper bound uses only deterministic repeated observations of X species. All rates in (P0) are the same for every k.

Write
\[
h_i=(x_i-1)(x_i-3),\quad h_0=h_{n+1}=0,
\quad g(x)=-\tfrac16(x-1)(x-2)(x-3).
\]
The equilibrium equations are
\[
-(x_i-2)h_i/6+\mu+\alpha x_i(h_{i-1}+h_{i+1})=0.
\tag{P1}
\]

### 9.2. Uniform nonzero branch markers

**Lemma P1.** For every n, every label b and every vertex i,
\[
4\mu\le |h_i|\le8\mu,\qquad
\operatorname{sgn}h_i=\operatorname{sgn}(b_i-2).
\tag{P2}
\]

**Proof.** Put H=max_i |h_i|. Since |x_i-b_i|≤r0, we have 1-r0≤|x_i-2|≤1+r0 and 0&lt;x_i&lt;4. Rearranging (P1),
\[
|h_i|\le\frac{6\mu}{1-r_0}
+\frac{6\alpha x_i}{1-r_0}(|h_{i-1}|+|h_{i+1}|)
\le7\mu+50\alpha H.
\]
Here 6/(1-r0)&lt;7 and 24/(1-r0)&lt;25. Because 50 alpha&lt;1/8, H≤8 mu. Consequently
\[
\mu+\alpha x_i(h_{i-1}+h_{i+1})
\ge(1-64\alpha)\mu>3\mu/4.
\]
The right side in h_i=6[mu+alpha x_i(h_{i-1}+h_{i+1})]/(x_i-2) has sign sign(x_i-2), and its absolute value is at least (9/2)mu/(1+r0)>4 mu. This proves both claims. Endpoints have only one neighbor, so the same estimates apply. QED.

This is a quantitative statement about the actual equilibrium code. It is stronger than generic scalar separation. Its proof does not invert an upper influence bound or replace physical means by an abstract packing.

### 9.3. One measured endpoint determines all labels

Define
\[
Q(x)=\frac{-g(x)-\mu}{\alpha x}
=\frac{x^2/6-x+11/6-(1+\mu)/x}{\alpha}.
\tag{P3}
\]
Equation (P1) gives
\[
h_{i+1}=Q(x_i)-h_{i-1}.
\tag{P4}
\]
By (P2), knowledge of a nonzero h_i determines the appropriate quadratic branch:
\[
x_i=2+\operatorname{sgn}(h_i)\sqrt{1+h_i}.
\tag{P5}
\]

**Lemma P2.** The physical endpoint concentration x_1 is injective on all 2^n labeled equilibria. More generally, any two adjacent concentrations x_a,x_{a+1} determine all later coordinates x_{a+2},...,x_n.

**Proof.** From x_1 compute h_1, set h_0=0, and apply (P4) and (P5) successively. Equation (P2) guarantees that every sign is nonzero and selects the original branch. The first label is determined by whether x_1&lt;2 or x_1>2. For a pair, compute h_a and start (P4) at i=a+1. The recursion then proceeds to the right without requiring any unmeasured coordinate to the left of a. QED.

An interior single sensor need not be injective: symmetric path rates can leave reflection collisions. The theorem uses the endpoint or paired seeds and does not claim every coordinate is injective.

### 9.4. Robust inversion, including measurement precision

Set K=16/alpha. On I=[1/2,7/2], mu&lt;1/16 and direct differentiation yield
\[
|h'(x)|=|2x-4|\le3,
\qquad
|Q'(x)|\le8/\alpha.
\tag{P6}
\]
The second estimate follows from Q'(x)=[x/3-1+(1+mu)/x^2]/alpha: the sum of absolute terms is at most 7/6+1+17/4&lt;8.

**Lemma P3 (finite-precision decoder).** Suppose either an endpoint seed x_1, or two adjacent seeds x_a,x_{a+1}, are observed with absolute error at most e. For any continuation of at most ell recursion steps, all its labels are recovered correctly if
\[
e\le e_\ell:=\frac{\mu}{12K^\ell}.
\tag{P7}
\]
The labels of the measured seeds are recovered by thresholding at 2. If a computed square root is nonreal or a branch marker vanishes, the algorithm may issue any fixed label: neither event occurs on the stated accuracy event.

**Proof.** Initially the h-errors are at most 3e by (P6), and the concentration error is at most e. Suppose the two most recent h-errors and the current x-error are bounded by E. By (P4), the next h-error is at most (8/alpha+1)E≤K E. Starting from E=3e, after at most ell steps every such error is at most 3K^ell e≤mu/4. The true marker has magnitude at least 4mu, so its computed sign is correct. Moreover the computed marker has absolute value at most 8mu+mu/4&lt;1/2. On [-1/2,1/2] the derivative of sqrt(1+h) has magnitude at most 1/sqrt(2)&lt;1. Thus (P5), on the correct branch, gives an x-error no larger than the h-error and closes the induction. All estimated x values remain in I because each true x lies within r0 of 1 or 3 and mu/4&lt;r0. Seed-threshold errors are impossible since e&lt;r0. QED.

The induction is along each finite block; it does not assume exact intermediate concentrations or a derivative oracle.

### 9.5. Every k, without changing the reaction rates

For k=1 use the endpoint seed x_1. For k≥2 let p=floor(k/2), partition the path consecutively into p blocks whose lengths differ by at most one, and measure the first two X coordinates in each block. Every block has length at least two because 2p≤k≤n. Decode each block to the right by (P4)--(P5). The unused sensor for odd k is unnecessary.

Let
\[
d_k=\begin{cases}1,&k=1,\\2\lfloor k/2\rfloor,&k\ge2,\end{cases}
\qquad
\ell_k=\left\lceil\frac{n}{\max\{1,\lfloor k/2\rfloor\}}\right\rceil.
\tag{P8}
\]
This ell_k conservatively bounds all recursion depths. In particular d_k≤k and ell_k≤3n/k+1.

**Theorem PF (simultaneous passive upper bound).** For every n≥3, 1≤k≤n, sigma>0 and 0&lt;delta&lt;1/2, the single nominal reaction design (P0) admits a deterministic passive scheme with at most k distinct species, uniform error at most delta, and
\[
M_n(k,\delta)\le d_k\max\left\{1,
\left\lceil288\sigma^2\mu^{-2}K^{2\ell_k}
\log\frac{2d_k}{\delta}\right\rceil\right\}.
\tag{P9}
\]

**Proof.** Average the displayed number of independent observations at each seed. The two-sided Gaussian tail gives probability at most delta/d_k that its error exceeds e_ell, because 2 sigma^2 e_ell^{-2}=288 sigma^2 mu^{-2}K^{2ell}. A union bound controls all seed errors; then Lemma P3 controls every decoded coordinate without any additional statistical union bound over recursion steps. The inputs are fixed before observation and independent of k. QED.

The bound can be written C k exp(A n/k) log(2k/delta), with constants depending only on fixed sigma, mu and alpha. The algorithm uses O(n) elementary recursion steps, but the required measurement and arithmetic precision is exponentially small in the largest block length; that precision is explicitly charged in (P9).

### 9.6. Converse and exact polynomial/superpolynomial threshold

The path has c_G(k)=min(n,2k). The preceding projection-fiber converse applies to every fixed design inside the perturbation box, including (P0). Set rho=7R. For every a>1/(1-delta), its expected-stopping version gives
\[
B_n(k,\delta)\ge\frac{k\sigma^2}{a\rho^2}
\left[
\frac{\big((1-\delta-1/a)2^{n-\min(n,2k)}\big)^{2/k}}{e}-1
\right]_+.
\tag{P10}
\]
This lower bound permits all randomized adaptive original-species choices, not only the deterministic X seeds used above. The all-unit-gain converse of Section 3 also gives
\[
B_n(k,\delta)\ge\frac{2\sigma^2n}{700}
\left[(1-\delta)\log(n/\delta)-h_{\rm bin}(\delta)\right].
\tag{P11}
\]

**Corollary PF (sharp efficiency threshold).** Fix sigma>0 and delta in (0,1/2), and use (P0) for every n. For any sequence 1≤k_n≤n,
\[
B_n(k_n,\delta)\le C n^q\text{ for some finite }C,q
\text{ and all sufficiently large }n
\quad\Longleftrightarrow\quad
n/k_n=O(\log n).
\tag{P12}
\]
Equivalently, polynomial observation complexity is possible exactly when k_n=Omega(n/log n).

**Proof.** Sufficiency follows from (P8)--(P9). For necessity choose any fixed a>1/(1-delta). If n/k≥8, the bracket in (P10) is bounded below by a positive fixed constant times exp((log 4)n/k), with the constant allowed to depend on delta,a. This follows by writing 2^{2(n-2k)/k}=4^{n/k}/16 and bounding (1-delta-1/a)^{2/k} below by its fixed positive square. Enlarging the threshold 8 by a fixed constant if needed makes subtraction of 1 harmless. Therefore a polynomial upper bound forces n/k=O(log n) on that range. On its complement n/k is already bounded. QED.

When n/k is at least a fixed positive multiple of log n, the converse and construction have the same exponential order exp(Theta(n/k)), with potentially different constants inside the exponent. This regime condition lets the polynomial and logarithmic factors in (P8)--(P11) be absorbed into the exponent; merely assuming k=o(n) would not suffice. This is not a constant-factor minimax sample formula. At larger k, (P11) retains the n log(n/delta) obstruction and (P9) is O(n log(n/delta)) when k is a fixed positive fraction of n. Neither exact exponential bases nor optimal finite constants are claimed.

## 10. Verification, limits, and open questions

The analytic arguments quantify over all objects in their stated domains. The inherited reaction-table, stability, graph-code, response and statistical diagnostics remain applicable. New finite diagnostics use 160 decimal digits for 504 path equilibrium states, 3,576 branch markers and 10,728 finite-precision decodes; exact rational inequalities check the constants in the decoder. Separately, 100-digit active diagnostics evaluate 800 equilibria on four small trees, 13,504 single-bit influence comparisons and 240 exact finite-sign averages. These checks address indexing, nonlinear branch and precision risks. They are not proofs of the universal statements or formal proof-assistant certificates.

The new thresholds close polynomial-feasibility questions within explicit experiment classes. They do not give the exact base of a distance exponential or a constant-factor minimax sample formula. The active converse assumes equilibrium readings and fixed detector hardware; arbitrary transient observations, stochastic state dynamics, changing detector hardware and unknown actuator calibration require separate arguments. The finite-settling upper bound charges every switch, wait and scalar readout and does not imply that its timing is optimal. Input exposure in the converse is counted per readout and is not continuous physical energy.

The passive constructive theorem fixes one rational path-network family, independently of k. It does not give matching geometry for every graph or every allowed perturbation. The network's stability is uniform under the specified independent-rate perturbations, while the constructive passive inversion uses its stated exact nominal rates. Interior scalar coordinates may retain reflection collisions. No assertion of generic separation for all physical coordinates is needed for that decoder.

All conclusions are conditional on membership in the labeled family; additional equilibria are not classified. Initial preparation, global basin transfer and laboratory realization remain outside the results. The nominal rates, response functions and Gaussian noise are known to the observer. The explicit constants are conservative and can produce very large sample budgets. The significance of the thresholds is their necessary and sufficient asymptotic resource boundary under fixed physical parameters.

The inspected-source scope is described with each reference. Unavailable full text is not treated as inspected, and no exhaustive global-priority certificate is asserted. In particular, the results concern finite-label recovery in a known reaction model and do not replace the unknown-edge or unknown-function problems of the nonlinear-network literature.

## References and inspected scope


1. Thomas Wilhelm. *The smallest chemical reaction system with bistability*. BMC Systems Biology 3, 90 (2009). DOI: [10.1186/1752-0509-3-90](https://doi.org/10.1186/1752-0509-3-90). Publisher full text and reaction scheme, stability discussion, and positive-inflow modification inspected.
2. Murad Banaji and Casian Pantea. *The Inheritance of Nondegenerate Multistationarity in Chemical Reaction Networks*. SIAM Journal on Applied Mathematics 78(2), 1105–1130 (2018). DOI: [10.1137/16M1103506](https://doi.org/10.1137/16M1103506). [Author manuscript](https://arxiv.org/abs/1608.08400), Theorems 1–6, Corollary 4.2, and the small-perturbation proof of Theorem 1 inspected.
3. Xiaoqing Cheng, Takeyuki Tamura, Wai-Ki Ching, and Tatsuya Akutsu. *Discrimination of singleton and periodic attractors in Boolean networks*. Automatica 84, 205–213 (2017). DOI: [10.1016/j.automatica.2017.07.012](https://doi.org/10.1016/j.automatica.2017.07.012). Publisher long preview and [institutional record](https://hub.hku.hk/handle/10722/245054) inspected; full proof text unavailable in this comparison.
4. Xiaoqing Cheng, Wai-Ki Ching, Sini Guo, and Tatsuya Akutsu. *Discrimination of attractors with noisy nodes in Boolean networks*. Automatica 130, 109630 (2021). DOI: [10.1016/j.automatica.2021.109630](https://doi.org/10.1016/j.automatica.2021.109630). [Full author manuscript](https://arxiv.org/abs/2009.13198v1), 15 pages, definitions, noise model, Theorems 1–3 and nearby proofs inspected; not checked word-for-word against the final typeset version.
5. Sirin Nitinawarat, George K. Atia, and Venugopal V. Veeravalli. *Controlled Sensing for Multihypothesis Testing*. IEEE Transactions on Automatic Control 58(10), 2451–2464 (2013). DOI: [10.1109/TAC.2013.2261188](https://doi.org/10.1109/TAC.2013.2261188). [Author full text](https://vvv.ece.illinois.edu/papers/journal/niti-atia-veer-tac-2013.pdf), model and Theorems 1–3 inspected; not every appendix line reverified.
6. Ery Arias-Castro, Emmanuel J. Candès, and Mark A. Davenport. *On the Fundamental Limits of Adaptive Sensing*. IEEE Transactions on Information Theory 59(1), 472–481 (2013). DOI: [10.1109/TIT.2012.2215837](https://doi.org/10.1109/TIT.2012.2215837). [Author manuscript v4](https://arxiv.org/abs/1111.4646v4), unit-norm model, Theorems 1–3 and Section 2.1.1 inspected.
7. Rui M. Castro. *Adaptive sensing performance lower bounds for sparse signal detection and support estimation*. Bernoulli 20(4), 2217–2246 (2014). DOI: [10.3150/13-BEJ555](https://doi.org/10.3150/13-BEJ555). [Author manuscript](https://arxiv.org/abs/1206.0648), Section 4 risk, Theorem 4.1, Proposition 4.2 and adjacent-support KL arguments inspected.
8. Uriel Feige, Prabhakar Raghavan, David Peleg, and Eli Upfal. *Computing with Noisy Information*. SIAM Journal on Computing 23(5), 1001–1018 (1994). DOI: [10.1137/S0097539791195877](https://doi.org/10.1137/S0097539791195877). Publisher metadata and abstract inspected; not a full proof audit in this comparison.
9. Yuzhou Gu, Xin Li, and Yinzhan Xu. *A Unified Lower Bound on the Noisy Query Complexity of Boolean Functions*. COLT 2026, Proceedings of Machine Learning Research 336, 2940–2962. [Official record and full text](https://proceedings.mlr.press/v336/gu26a.html). Sections 1–3, Theorem 2 and Appendix A.1–A.2 inspected. The publisher record supplies no DOI.
10. Ibrahim Issa, Aaron B. Wagner, and Sudeep Kamath. *An Operational Approach to Information Leakage*. IEEE Transactions on Information Theory 66(3), 1625–1657 (2020). DOI: [10.1109/TIT.2019.2962804](https://doi.org/10.1109/TIT.2019.2962804). [Full text](https://par.nsf.gov/servlets/purl/10164324), operational guessing definition, Theorem 7 and Corollary 4 inspected.
11. Jaouad Mourtada. *Universal coding, intrinsic volumes, and metric complexity*. Journal of the European Mathematical Society, online 23 May 2025. DOI: [10.4171/JEMS/1649](https://doi.org/10.4171/JEMS/1649). [Author text](https://jaouadmourtada.github.io/files/papers/coding-wills.pdf), Gaussian minimax-regret model, Section 2.1 and Theorem 4.2 inspected; all later applications were not independently checked.
12. Daniel Golovin, Andreas Krause, and Debajyoti Ray. *Near-Optimal Bayesian Active Learning with Noisy Observations*. Advances in Neural Information Processing Systems 23, 766–774 (2010). [Official full text](https://proceedings.neurips.cc/paper_files/paper/2010/file/1e6e0a04d20f50967c64dac2d639a577-Paper.pdf). Sections 2–3, version-space and equivalence-class decision models inspected. The record supplies no DOI.
13. Gang Yan, Georgios Tsekenis, Baruch Barzel, Jean-Jacques Slotine, Yang-Yu Liu, and Albert-László Barabási. *Spectrum of controlling and observing complex networks*. Nature Physics 11, 779–786 (2015). DOI: [10.1038/nphys3422](https://doi.org/10.1038/nphys3422). [Author-hosted published text](https://www.barabasi.com/media/pub_imports/files/528.pdf), linear model, observation-uncertainty section, equation (6), and surrounding scaling argument inspected; supplement not independently audited.

14. Boris N. Kholodenko, Anatoly Kiyatkin, Frank J. Bruggeman, Eduardo Sontag, Hans V. Westerhoff, and Jan B. Hoek. *Untangling the wires: A strategy to trace functional interactions in signaling and gene networks*. PNAS 99(20), 12841–12846 (2002). DOI: [10.1073/pnas.192442699](https://doi.org/10.1073/pnas.192442699). [Author-hosted text with supplement](https://sontaglab.org/FTPDIR/unravel_pnas02_including_supporting.pdf), Methods, local/global response definitions and matrix reconstruction principle inspected; the supplement was not exhaustively audited.
15. Torsten Gross and Nils Blüthgen. *Identifiability and experimental design in perturbation studies*. Bioinformatics 36(Suppl 1), i482–i489 (2020). DOI: [10.1093/bioinformatics/btaa404](https://doi.org/10.1093/bioinformatics/btaa404). [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7355299/), model, inverse-Jacobian response relation, structural-identifiability results and Discussion inspected.
16. Carlos Martins da Fonseca. *A note on the inversion of acyclic matrices*. International Journal of Pure and Applied Mathematics 31(3), 307–317 (2006). [Publisher full text](https://mail.ijpam.eu/contents/2006-31-3/3/3.pdf), Section 3, Theorem 2, equation (3.2), and Section 5 sign relations inspected. The inspected publisher record supplies no DOI.
17. Julien M. Hendrickx, Michel Gevers, and Alexandre S. Bazanella. *Identifiability of Dynamical Networks With Partial Node Measurements*. IEEE Transactions on Automatic Control 64(6), 2240–2253 (2019). DOI: [10.1109/TAC.2018.2867336](https://doi.org/10.1109/TAC.2018.2867336). [Institutional record and author text](https://research.dial.uclouvain.be/entities/publication/9cb8bab1-cb9e-4462-b76d-013633715a01). Known-topology and per-node-excitation assumptions, partial-output model and main graph-identifiability statements inspected; not every proof rederived.
18. Horia Mania, Michael I. Jordan, and Benjamin Recht. *Active Learning for Nonlinear System Identification with Guarantees*. Journal of Machine Learning Research 23(32), 1–30 (2022). [Official full text](https://jmlr.org/papers/v23/20-807.html). State-space/known-feature model, Example 1 and its exponential random-input waiting contrast, and main finite-time identification statements inspected. The official record supplies no DOI.

19. James C. Spall. *Multivariate stochastic approximation using a simultaneous perturbation gradient approximation*. IEEE Transactions on Automatic Control 37(3), 332--341 (1992). DOI: [10.1109/9.119632](https://doi.org/10.1109/9.119632). [Author-hosted paper](https://www.jhuapl.edu/spsa/pdf-spsa/spall_tac92.pdf). Simultaneous perturbation and two-measurement gradient approximation are prior methods; no new general gradient-estimation claim is made here.
20. Renato Vizuete and Julien M. Hendrickx. *Nonlinear Network Identifiability With Full Excitations*. IEEE Transactions on Automatic Control 71(11), 7448--7462 (2026). DOI: [10.1109/TAC.2026.3704036](https://doi.org/10.1109/TAC.2026.3704036). [Institutional record and author text](https://research.dial.uclouvain.be/entities/publication/83739269-000a-4abc-8f73-12a344332082). The author manuscript's model, cyclic-network theorem and neighboring proof passages were inspected; all intermediate lemmas were not independently rederived. Publisher metadata gives the final volume and pages; the institutional record retains the earlier in-press pagination.
21. Martina Vanelli and Julien M. Hendrickx. *Local Identifiability of Networks with Nonlinear Node Dynamics*. [arXiv:2412.08472v4](https://arxiv.org/html/2412.08472v4), 31 August 2026. Model, main result and Section VI inspected; genericity proofs were not all rederived. This preprint concerns generic local parameter identifiability and explicitly distinguishes theoretical uniqueness from robust reconstruction algorithms.
22. Anastasios Tsiamis and George J. Pappas. *Linear Systems can be Hard to Learn*. 2021 IEEE Conference on Decision and Control. DOI: [10.1109/CDC45484.2021.9682778](https://doi.org/10.1109/CDC45484.2021.9682778). [Author manuscript](https://arxiv.org/abs/2104.01120). Model, weak-coupling hard family and structural-index results inspected; not every appendix proof was audited. Exponential learning hardness and complexity indices are established phenomena.
23. Ramachandran Anantharaman, Renato Vizuete, Julien M. Hendrickx, and Alexandre Mauroy. *Identification of Nonlinear Acyclic Networks in Continuous Time from Nonzero Initial Conditions and Full Excitations*. [arXiv:2603.03943v1](https://arxiv.org/html/2603.03943v1), 4 March 2026. Model, principal results, algorithm and Gaussian-noise experiment in Section V.C inspected. This preprint uses selectable initial conditions and derivative-based recovery of unknown network functions, rather than identification of a fixed unknown stable label.
24. Gérard Biau. *Influence as soft sparsity: Estimation of monotone functions on {0,1}^d*. [arXiv:2605.19648v1](https://arxiv.org/html/2605.19648v1), 19 May 2026. Sections 1.2 and 5.1--5.2 inspected for the shared-data influence estimator and simultaneous concentration. The paper's separate global minimax claims are not used here.
