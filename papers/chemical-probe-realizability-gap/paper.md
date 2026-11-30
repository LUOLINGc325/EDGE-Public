# Fixed chemical drives under kinetic modulation

Protected objectives, entropy-production thresholds, and preserved concentration geometry

# Part I. Reciprocal transport and average objectives

## Abstract

The absence of a periodic advantage depends on what is measured. We study a finite reciprocal transport network with fixed reservoir activities, positive time-dependent edge activities, and independent monotone storage laws. For the constant network with the same activity on each edge averaged over a period, a graph identity expresses the loss of activity-weighted boundary supply as an integral of squared potential differences. The scalar two-reservoir identity is established prior work; here it is extended to arbitrary graphs, several reservoirs and nonlinear storage, with an exact finite-inventory correction. The main classification is that, for a fixed nonconstant reservoir activity vector g, a linear boundary-current objective is universally protected against periodic improvement exactly when its coefficients have the form a g+b 1 with a nonnegative. Every other objective has an exact counterexample on a one-storage-node star with positive sinusoidal activities, unchanged individual means and constant instantaneous total activity. For thermodynamically consistent mass-action realizations, physical chemical entropy production uses log g rather than g. Consequently, two distinct reservoir activity levels are the exact universal no-improvement threshold: three levels permit an increase in reaction-network entropy production even while the auxiliary quadratic supply decreases. An explicit example has entropy-production excess log(256/243)/816, and a separate example produces a positive average delivery into a reservoir whose mean-activity stationary current is zero. The comparison fixes the mean activity of every edge; it does not fix mean activation-barrier energy or include the cost of operating the controller. The complete earlier stationary and controlled two-species results are retained in the accompanying full manuscript.

## 1. The question and its relation to preceding results

Fixing chemical driving does not fix kinetic operation. Multiplying both directions of a reversible reaction by the same positive factor preserves its forward/backward ratio but changes how rapidly material can move. A stationary concentration bound, an instantaneous reachable concentration, an average product current and an entropy-production rate are different observables. An improvement for one is not an improvement for the others.

The preceding two-species investigation established a nonconvex stationary concentration region, its complete scalar-probe envelope, an exact positive-control endpoint region, and matching activity-contrast and elapsed-time orders for approaching a concentration peak. Those statements are preserved in Part II of the complete manuscript. They do not answer whether a kinetic protocol improves a long-time average function when the mean activity invested in each reaction is fixed.

The present addition addresses that question for reciprocal transport networks. The class includes any finite graph equipped with compatible reciprocal monomolecular rate ratios, and a stated class of reactions between disjoint homomolecular complexes. It does not include arbitrary affinity-inconsistent internal cycles or general reactions involving overlapping multispecies complexes. The original reaction involving X+Y belongs to the separately retained theory, and is not silently asserted to satisfy the new reciprocal transport hypotheses.

The protected-objective classification is the main contribution of Part I. The graph identity is a supporting extension of an existing scalar identity, and the static resistance-allocation formula is classical. No claim of first discovery of periodic pumping, no-pumping phenomena, enzyme rhythms, effective-resistance optimization, or graph control is made.

### 1.1. Comparisons with primary work

Al-Radhawi, Margaliot and Sontag [N1] formulate gain of entrainment under matched time averages. Their Appendix A.4, Lemma A.11, already contains the exact squared-deviation loss for the one-internal-node, two-input occupancy system. That system is equivalent, after normalization, to a two-reservoir linear transport star. Thus even the exact scalar square identity, and not merely a qualitative no-improvement statement, is an antecedent. The extension below uses the same algebraic structure with a harmonic reference profile on an arbitrary graph.

Katz, Kriecherbauer, Grüne and Margaliot [N2] derive a first-order sensitivity formula for gain of entrainment, show that the gain starts beyond first order in their class, and discuss identifying structural classes in which gain has a fixed sign. Their framework supplies a direct motivation for a classification of protected observables. The theorem here is global in amplitude and frequency in a specified reciprocal network class; its necessity witnesses are exact finite-amplitude periodic solutions.

Ghosh, Boyd and Saberi [N3] study conductance allocation and effective resistance. Their static two-terminal shortest-path allocation result precedes the corresponding consequence in Section 5. The dynamic reduction to static design, rather than the static optimization itself, is the relevant consequence of the mean-resource identity.

Liang, De Los Rios and Busiello [N4] bound stationary concentrations and affinities of chemical reaction networks. Their statements are not contradicted by a periodically driven current or a transient concentration. The present question keeps reservoir driving fixed and compares periodic operation with its own componentwise mean kinetic allocation. It is not a solution of the general attractor extensions discussed in [N4].

Raz, Subasi and Jarzynski [N5] show how periodically driven finite-state systems can reproduce specified nonequilibrium stationary averages. Open-system no-pumping results [N6] and sequential multireservoir pumps [N7,N8] also establish that periodic operation and multireservoir currents are not new phenomena. The additional claim here is an if-and-only-if classification of all linear port objectives under the same-mean-activity contract, and its two-versus-three activity-level consequence for physical chemical entropy production. Published pump constructions do not by themselves establish this universal classification.

An accompanying, independently developed fixed-affinity graph study [N9] concerns the representability of periodic mean occupancies by some positive constant-rate system in a closed, normalized state space. It permits inconsistent cycle affinities and does not require the representing rates to equal the original protocol's componentwise means. Those conclusions are retained as adjacent work, not claimed here. Current objectives, fixed mean allocations and the open reciprocal model are different quantifiers. The cited manuscript version is identified in [N9].

Massas and Margaliot [N10] analyze stable linear systems with nonlinear outputs, including exact quadratic-output harmonic decompositions and spectral gain criteria. Single-harmonic gain mechanisms are therefore established methodology. Corollary 6.2 below is a closed construction for the protected-objective cone with an explicit frequency quantifier; no priority is claimed for harmonic analysis, quadratic response or sinusoidal optimization.

The source review is bounded by the material actually obtained. It does not establish worldwide priority or external peer review.

## 2. Model, storage and the fixed mean reference

Let $G=(V,E)$ be a finite connected undirected graph. Its nonempty boundary set $B$ has $m$ vertices, and the internal set is $I=V\setminus B$. Orient every edge once. Let $D$ be the incidence matrix, with +1 at the tail and -1 at the head. The orientation affects signs, not the conclusions. For a vertex potential $z$, write


$$
\nabla z=D^{\mathsf T}z.
$$


The fixed boundary potential is a vector $g\in(0,\infty)^B$. At an internal vertex, $q_i$ is stored amount and


$$
z_i=H_i(q_i),\qquad \dot q=-D_I j,\qquad
j_e=k_e(t)(\nabla z)_e. \tag{2.1}
$$


For every implementable static comparison, optimization conclusion and periodic-existence assertion in Part I, assume that every $H_i$ is a continuously differentiable bijection from $(0,\infty)$ to $(0,\infty)$, with $H_i'(q)>0$. The balance identities require only differentiable primitives and an existing absolutely continuous solution on the time interval considered. Thus their validity does not rest on an unproved periodic-existence assumption.

Activities are positive, piecewise continuous and $T$-periodic. Their minimum is positive and their maximum finite on a period. Constant and sinusoidal controls are included; switching at finitely many times is allowed. All comparisons use the same physical normalization of each k_e. A numerical activity sum is not a comparison of rate constants expressed in incompatible units.

Define boundary current as flow from a reservoir into the network:


$$
I_B(t)=D_Bj(t). \tag{2.2}
$$


A receiving reservoir has negative current. Periodic internal conservation implies


$$
\mathbf 1^{\mathsf T}\overline I_B=0. \tag{2.3}
$$


An overline means an average over one complete period. Put


$$
\bar k_e=\frac1T\int_0^T k_e(t)\,dt.
$$


The unique harmonic extension h of g for the mean network solves


$$
h_B=g,\qquad D_I\operatorname{diag}(\bar k)D^{\mathsf T}h=0. \tag{2.4}
$$


To see uniqueness, for an internal vector v extended by zero on B,


$$
v^{\mathsf T}D_I\operatorname{diag}(\bar k)D_I^{\mathsf T}v
=\sum_e\bar k_e(\nabla v)_e^2.
$$


The sum vanishes only when v is constant on the connected graph and zero on its boundary, hence zero. The grounded Laplacian is positive definite and (2.4) has a unique solution. The maximum principle gives $\min(g)\le h_i\le\max(g)$. The stationary storage is $H_i^{-1}(h_i)$.

The fixed mean-activity reference has current


$$
I^{\rm st}=D_B\operatorname{diag}(\bar k)D^{\mathsf T}h.
$$


Introduce the auxiliary supply and storage


$$
P(t)=g^{\mathsf T}I_B(t),\qquad
E(q)=\sum_{i\in I}\int_{q_i^{\rm ref}}^{q_i}H_i(s)\,ds. \tag{2.5}
$$


The arbitrary reference constants cancel in differences. These quantities obey


$$
\frac{dE}{dt}=P(t)-\sum_e k_e(t)(\nabla z(t))_e^2. \tag{2.6}
$$


Indeed, the left side is z_I^T dot q=-z_I^T D_Ij; adding and subtracting g^T D_Bj yields (2.6). In a chemical realization, P is usually not the thermodynamic free-energy supply, and the square sum is usually not physical entropy production. The latter has its own balance in Section 8.

Finally,


$$
P^{\rm st}=g^{\mathsf T}I^{\rm st}
=\sum_e\bar k_e(\nabla h)_e^2. \tag{2.7}
$$


The internal term in h^T D diag(bar k)D^T h vanishes by (2.4).

## 3. Periodic realization and the range of nonlinear storage

**Proposition 3.1 (well-posed periodic realization).** Under the positive periodic-activity and storage assumptions of Section 2, the network has a unique positive T-periodic solution. Every positive initial condition converges to it under the same prescribed forcing. A potential box containing the boundary values and the initial values is forward invariant.

**Proof.** Choose 0< L<=min(g) and U>=max(g), and consider


$$
Q=\prod_{i\in I}[H_i^{-1}(L),H_i^{-1}(U)].
$$


At an upper face, the potential at that vertex is U and every neighboring potential is at most U. Thus dot q_i is nonpositive. At a lower face it is nonnegative. This proves invariance, including simultaneous boundary faces, by the usual first-exit argument. The compact positive box and local Lipschitz continuity give a global solution for each initial point in Q, piecewise across the finitely many control discontinuities.

For two solutions q and q' in the same box, let w=q-q'. Divided differences give a diagonal matrix A(t) with entries between two fixed positive constants such that


$$
\dot w=-L_{II}(t)A(t)w,\qquad
L(t)=D\operatorname{diag}(k(t))D^{\mathsf T}. \tag{3.1}
$$


The coefficient matrix is Metzler, has nonpositive column sums, and has a strictly positive escape rate to an absorbing boundary along a path from each internal node. This last assertion can be made quantitative. Let every allowed transfer rate be at least r>0 and every total departure rate at most R. For a chosen simple path of d transitions to a boundary, with d <= |I|, the time-ordered integral of that path over an interval of length T is at least


$$
e^{-RT}\frac{(rT)^d}{d!}>0. \tag{3.2}
$$


This follows by integrating over the ordered transition times; their simplex has volume T^d/d!, the product of transition rates is at least r^d, and the product of survival factors is at least e^{-RT}. Adjoin one absorbing state for all boundary escapes. Its transition matrix is nonnegative and column stochastic. Removing the absorbing row leaves the internal propagator with every column sum at most 1-delta for a common delta>0, the minimum of the finitely many bounds in (3.2), reduced if necessary to at most 1/2. Therefore


$$
\|q(T)-q'(T)\|_1\le(1-\delta)\|q(0)-q'(0)\|_1.
$$


The period map is a strict contraction of the complete invariant box Q. Its unique fixed point gives the periodic solution. Iteration proves convergence at multiples of T; the nonexpansive evolution between period endpoints gives full-time convergence. Enlarging L,U to contain any given positive initial condition proves the last assertion. The periodic solution obtained in a larger box is the same one by uniqueness on that larger box. If there are no internal vertices, the statement about storage is vacuous. This is a standard positive-system contraction argument; it is included for a self-contained realization, not as an independent novelty claim. QED.

This proposition is for the same open-loop signal applied to both solutions. The balance identities also apply to a realized admissible feedback-controlled trajectory, but no assertion is made that arbitrary feedback laws have the contraction property.

## 4. Exact comparison with mean activities

**Theorem 4.1 (graph mean-resource identity).** Let q be the periodic state and h the mean-network harmonic profile. Then


$$
P^{\rm st}-\overline P
=\frac1T\int_0^T\sum_e k_e(t)
\bigl(\nabla(z(t)-h)\bigr)_e^2\,dt
=:\mathcal R_T\ge0. \tag{4.1}
$$


With all activities positive and G connected, equality holds if and only if z(t)=h throughout the period and


$$
D_I\operatorname{diag}(k(t))D^{\mathsf T}h=0
\quad\hbox{for almost every }t. \tag{4.2}
$$


The activities need not themselves be constant: different positive allocations can preserve the same harmonic profile.

**Proof.** First perform the calculation on an arbitrary finite interval, writing $\Delta q=q(T)-q(0)$ and $\Delta E=E(q(T))-E(q(0))$. Incidence summation by parts gives


$$
\int_0^T(\nabla h)^{\mathsf T}j\,dt
=T\overline P-h_I^{\mathsf T}\Delta q. \tag{4.3}
$$


The storage balance gives


$$
\int_0^T\sum_e k_e(\nabla z)_e^2\,dt
=T\overline P-\Delta E. \tag{4.4}
$$


Moreover, the integral of sum k_e(nabla h)_e^2 is T P^st. Expanding the squared difference in (4.1) therefore yields


$$
T\mathcal R_T=T P^{\rm st}-T\overline P-\Delta E
+2h_I^{\mathsf T}\Delta q. \tag{4.5}
$$


For a periodic state both endpoint differences vanish, proving (4.1). If its right side is zero, each weighted square is zero almost everywhere. The boundary difference z-h vanishes and connectedness forces z=h almost everywhere; continuity extends this to the whole interval. Strict monotonicity of the storage laws then makes q constant, and the balance law gives (4.2). Conversely (4.2) and constant z=h produce equality. QED.

The scalar two-input version of (4.1) is the exact identity in [N1, Appendix A.4, Lemma A.11]. This attribution is part of the theorem's contribution boundary.

### 4.1. Inventory terms and a finite-time trap

For a nonperiodic trajectory, the exact raw-port formula is


$$
P^{\rm st}-\overline P
=\mathcal R_T+\frac{\Delta E-2h_I^{\mathsf T}\Delta q}{T}. \tag{4.6}
$$


There are two copies of h in the endpoint correction. Replacing the numerator by Delta E-h^T Delta q changes the observable and is generally false. If the inventory-corrected supply is defined explicitly as


$$
\widetilde P=\overline P-h_I^{\mathsf T}\Delta q/T,
$$


then, and only then, the equivalent formula is


$$
P^{\rm st}-\widetilde P
=\mathcal R_T+\Delta(E-h_I^{\mathsf T}q)/T. \tag{4.7}
$$


For example, take two boundary potentials 1 and 3, both activities 1, linear storage, h=2 and initial state x(0)=1. Then x(t)=2-e^{-2t}, P^st=2, and


$$
P^{\rm st}-\overline P=-2(1-e^{-2T})/T.
$$


Thus the uncorrected finite-time supply can exceed the stationary value by drawing on or building internal stock. This does not contradict (4.1).

### 4.2. The two-terminal current formula

Let the boundary be $\{s,t\}$, with $g_s=U>g_t=L>0$ and $\Delta=U-L$. Write $J_{\rm in}=I_s$ and $J_{\rm out}=-I_t$. Over a period they have the same mean J. Equation (4.1) becomes


$$
J^{\rm st}(\bar k)-\overline J
=\mathcal R_T/\Delta. \tag{4.8}
$$


For finite-time output, define


$$
W_h(q)=\sum_i(2h_i-U)q_i-E(q).
$$


Using sum dot q=J_in-J_out in (4.6) gives


$$
\overline J_{\rm out}
=J^{\rm st}(\bar k)-\mathcal R_T/\Delta
+\frac{W_h(q(T))-W_h(q(0))}{\Delta T}. \tag{4.9}
$$


If the initial internal potentials belong to [L,U], the invariant state intervals Q_i=[H_i^{-1}(L),H_i^{-1}(U)] imply


$$
|\partial_{q_i}W_h|=|2h_i-U-H_i(q_i)|\le2\Delta,
$$


and hence


$$
\overline J_{\rm out}
\le J^{\rm st}(\bar k)+\frac2T\sum_i |Q_i|. \tag{4.10}
$$


The bound is a convenient uniform remainder, not an optimal finite-time correction. For arbitrary bounded-storage nonperiodic controls whose mean activities converge to k*, continuity of effective conductance gives limsup of average output at most J^st(k*). Without convergence, the right side can be replaced by the supremum over the allowed horizon-mean allocations. This conclusion requires bounded stored amounts; an unbounded stock is not an admissible hidden source.

## 5. Mean resource budgets reduce to static network design

This section records a consequence of Theorem 4.1 and explicitly separates the established static optimization from the dynamic conclusion.

Let $K=\{k\ge0:A k\le b\}$ be compact, convex, and contain a strictly positive vector. This allocation set is distinct from the concentration-driving parameter of Part II. For two terminals define C_eff(k) as the effective conductance at unit potential difference. Its Dirichlet representation is


$$
C_{\rm eff}(k)=\min_{v_s=1,v_t=0}\sum_e k_e(\nabla v)_e^2. \tag{5.1}
$$


The minimization can be restricted to $0\le v_i\le1$: clipping to [0,1] does not increase any edge difference. It is therefore a minimum of a continuous function over a compact set, proving continuity in all nonnegative conductances. The formula includes disconnected limiting allocations, with C_eff=0 if the terminals disconnect.

**Corollary 5.1 (dynamic design reduction).** Among periodic protocols whose mean activity vector belongs to K, the optimal average two-terminal current has supremum


$$
\Delta\max_{k\in K}C_{\rm eff}(k). \tag{5.2}
$$


The same value bounds long-time nonperiodic operation with bounded inventories and admissible horizon means. To prove the upper bound, apply (4.8) or (4.10). For the reverse bound, use a constant optimal allocation. If that allocation has zero entries, mix it with a fixed positive feasible allocation. Convexity preserves feasibility, continuity gives the limiting value, and all actual approximants are strictly positive. A boundary optimum is not called a positive-rate maximum.

The equivalent static convex problem is


$$
\begin{aligned}
R_*={}&\min\sum_e r_e,\\
&Df=e_s-e_t,\quad k\in K,\quad r_e\ge0,\quad f_e^2\le r_e k_e.
\end{aligned} \tag{5.3}
$$


It has optimal current Delta/R_*. For completeness, with k fixed and positive, the energy-minimizing unit flow is the gradient electrical flow. If f* is that flow and f=f*+c is another unit flow, Dc=0 and the cross term sum f*_e c_e/k_e is a potential paired with Dc, hence zero. Thus sum f_e^2/k_e is minimized by f*. At a zero edge the inequality in (5.3) requires f_e=0. Approximation or restriction to the conducting components proves the same extended convention. Minimizing also over k gives (5.3). These are the classical Thomson principle and its perspective-convex formulation.

Under one budget sum c_e k_e<=B_0, c_e>0, let d be the shortest s-to-t path length with edge lengths sqrt(c_e). Then


$$
\max C_{\rm eff}=B_0/d^2. \tag{5.4}
$$


Indeed, for a unit flow f,


$$
\Bigl(\sum_e\sqrt{c_e}|f_e|\Bigr)^2
\le\Bigl(\sum_e f_e^2/k_e\Bigr)\Bigl(\sum_e c_e k_e\Bigr).
$$


The first sum is at least d: pair the unit flow with the clipped shortest-distance potential, whose edge differences have magnitude at most sqrt(c_e), and use incidence summation by parts. On a shortest path choose k_e=B_0/(d sqrt(c_e)), and set other edges to zero. The resistance is exactly d^2/B_0; positive-rate mixtures approach it. The unweighted static statement and its allocation framework are prior work [N3]. The new comparison does not redefine this static calculation as a new optimization method.

## 6. Which output objectives are universally protected?

For a fixed boundary activity vector g in (0,infinity)^m and a fixed real coefficient vector ell, define the universal mean-resource no-improvement property to mean


$$
\ell^{\mathsf T}\overline I_B
\le\ell^{\mathsf T}I^{\rm st}(\bar k) \tag{6.1}
$$


for every finite connected graph with these boundary labels, every storage law in Section 2, and every positive periodic activity protocol. The reference always has the same mean on every individual edge.

**Theorem 6.1 (complete protected-objective classification).** If g is nonconstant, property (6.1) holds if and only if


$$
\ell=a g+b\mathbf1\quad\text{for some }a\ge0,\ b\in\mathbb R. \tag{6.2}
$$


If g is constant, every coefficient vector ell has property (6.1), and all periodic mean port currents vanish. Every failure in the nonconstant case is already witnessed by one internal linear-storage node with positive smooth activities, constant instantaneous total activity and unchanged componentwise activity means.

**Sufficiency.** Periodic and static conservation give 1^T overline I=1^T I^st=0. Therefore the objective difference for (6.2) is a times overline P-P^st, which is nonpositive by Theorem 4.1.

**Exact star response.** For necessity, take a star with one internal state x, linear storage, and one edge to each boundary. Choose a positive mean allocation alpha, let A=sum alpha_b, and put h=(alpha^T g)/A. For real vectors u,v satisfying


$$
\mathbf1^{\mathsf T}u=\mathbf1^{\mathsf T}v=0,
$$


choose


$$
k_b(t)=\alpha_b+\varepsilon[u_b\cos(\omega t)+v_b\sin(\omega t)]. \tag{6.3}
$$


A positive epsilon smaller than min_b alpha_b/(1+|u_b|+|v_b|) makes every activity positive for all times. The total activity is exactly A, and the mean of k_b is alpha_b. Define p=u^T g and q=v^T g. Then


$$
\dot x=A(h-x)+\varepsilon[p\cos(\omega t)+q\sin(\omega t)],
$$


whose unique periodic solution is


$$
x(t)=h+\varepsilon\frac{(Ap-\omega q)\cos(\omega t)
+(\omega p+Aq)\sin(\omega t)}{A^2+\omega^2}. \tag{6.4}
$$


Its positivity also follows directly from the invariant interval [min(g),max(g)]. The mean-current difference is exactly


$$
\delta I:=\overline I-I^{\rm st}
=-\frac{\varepsilon^2}{2(A^2+\omega^2)}
\left[u(Ap-\omega q)+v(\omega p+Aq)\right]. \tag{6.5}
$$


This follows by averaging k_b(g_b-x): the state perturbation has zero mean, the squared sine and cosine averages are 1/2, and the mixed average is zero. Formula (6.5) has no omitted small-amplitude remainder. In particular,


$$
g^{\mathsf T}\delta I
=-\frac{\varepsilon^2 A(p^2+q^2)}{2(A^2+\omega^2)}. \tag{6.6}
$$


**Necessity outside the affine span.** Suppose ell is outside span{1,g}. Let u=g-mean(g)1, and let r be the nonzero orthogonal projection of ell on span{1,g}^perp. Take v=-r. Then p=||u||^2>0, q=0, and ell^T v=-||r||^2. Formula (6.5) gives


$$
\ell^{\mathsf T}\delta I
=\frac{\varepsilon^2 p}{2(A^2+\omega^2)}
\left[\omega\|r\|^2-A\ell^{\mathsf T}u\right]>0 \tag{6.7}
$$


at every sufficiently large finite positive frequency. This contradicts (6.1) without changing mean resources or allowing an edge to switch off.

**Necessity of the sign.** If ell=a g+b1 with a < 0, choose u with u^T g nonzero and v=0. Equation (6.6) gives a strictly positive objective difference. Thus a must be nonnegative.

**Constant boundary values.** If g=g_0 1, periodic conservation gives overline P=0. Integrating (2.6) therefore makes the nonnegative edge square sum vanish. Positivity and connectedness give z=g and zero current on every edge. This proves the separate degenerate case. QED.

The theorem is a universal statement over networks for fixed boundary data. It does not say that every particular graph improves every unprotected target, or that every prescribed modulation direction or phase pattern works. Conversely, a single strictly positive star witness is sufficient to disprove universal protection. Within the star class, Corollary 6.2 below constructs one direction that works at every positive frequency.

### 6.1. An exact positive average product current

Take g=(1,2,3), alpha=(1,1,1), u=(-1,0,1), v=(-1,2,-1), epsilon=1/4 and omega=3. With c=cos(3t), s=sin(3t),


$$
k=(1-(c+s)/4,\ 1+s/2,\ 1+(c-s)/4),\qquad
x=2+(c+s)/12. \tag{6.8}
$$


Every activity lies in [1/2,3/2], their sum is identically 3, and each mean is 1. Substitution into the scalar balance verifies the state exactly. The static and periodic mean currents are


$$
I^{\rm st}=(-1,0,1),\qquad
\overline I=(-47/48,-1/48,1). \tag{6.9}
$$


The middle reservoir receives average material at rate 1/48 instead of zero. This is a long-time periodic average, not a transient peak. The auxiliary supply decreases from 2 to 95/48. The static mean allocation is unique under the componentwise contract. A different static allocation with only the same total activity is a different comparator and is not excluded by this example.

### 6.2. A single harmonic at any prescribed frequency

**Corollary 6.2 (a single harmonic at any prescribed positive frequency).** Fix a nonconstant vector $g\in(0,\infty)^m$ and coefficients

$$
\ell\notin\{a g+b\mathbf 1:a\ge0,\ b\in\mathbb R\}.
$$

For every positive mean allocation $\alpha\in(0,\infty)^m$, there are a nonzero real vector $u$ with $\mathbf 1^{\mathsf T}u=0$ and a number $\varepsilon_0>0$, both independent of frequency, such that every $\omega>0$ and every $0\lt \varepsilon\lt \varepsilon_0$ give a strictly positive star protocol

$$
k_b(t)=\alpha_b+\varepsilon u_b\cos(\omega t).
$$

Its componentwise means are $\alpha_b$, its instantaneous total activity is the constant $A=\sum_b\alpha_b$, and its positive periodic state satisfies

$$
\ell^{\mathsf T}\bigl(\overline I-I^{\rm st}(\alpha)\bigr)>0.
$$

More explicitly, center the two vectors by

$$
g_0=g-\frac{\mathbf1^{\mathsf T}g}{m}\mathbf1,\qquad
\ell_0=\ell-\frac{\mathbf1^{\mathsf T}\ell}{m}\mathbf1,
$$

and set

$$
\gamma=\|g_0\|_2,\quad \lambda=\|\ell_0\|_2,\quad
u=\frac{g_0}{\gamma}-\frac{\ell_0}{\lambda},\quad
\rho=\|u\|_2^2.
$$

Then $\gamma,\lambda,\rho>0$, and one may take
$\varepsilon_0=\min_b\alpha_b/(1+|u_b|)$. The exact gain is

$$
\ell^{\mathsf T}\bigl(\overline I-I^{\rm st}(\alpha)\bigr)
=\frac{\varepsilon^2 A\gamma\lambda\rho^2}
       {8(A^2+\omega^2)}.
$$

In particular, whenever $g$ has at least three distinct positive entries, taking $\ell=\log g$ gives a strict increase in reaction-network entropy production at every prescribed positive frequency. This is a constructive statement about a one-storage-node star with the matched componentwise mean allocation. It makes no claim that every given network, or every prescribed modulation direction, has such a gain.

**Proof.** Because $g$ is nonconstant, $\gamma>0$. If $\lambda=0$, then $\ell$ is constant and belongs to the excluded protected cone. Thus $\lambda>0$. If $u=0$, then $\ell_0=(\lambda/\gamma)g_0$, so $\ell=(\lambda/\gamma)g+b\mathbf1$ for a real $b$, again in that cone. Therefore $\rho>0$. Both centered vectors have zero sum, hence so does $u$.

Write $d=g_0^{\mathsf T}\ell_0/(\gamma\lambda)$. Expanding the norm gives $\rho=2-2d$, and consequently

$$
p:=g^{\mathsf T}u=\gamma(1-d)=\gamma\rho/2>0,\qquad
\ell^{\mathsf T}u=\lambda(d-1)=-\lambda\rho/2<0.
$$

These elementary identities include the case of a negative affine coefficient; no separate sign case or high-frequency choice is required.

The stated bound on $\varepsilon$ gives
$k_b(t)\ge\alpha_b-\varepsilon|u_b|>0$. Since $\mathbf1^{\mathsf T}u=0$, the total activity is $A$ at all times, and averaging the cosine over $T=2\pi/\omega$ gives the prescribed individual means. Let $h=\alpha^{\mathsf T}g/A$. The single internal linear-storage node obeys

$$
\dot x=\sum_b k_b(t)(g_b-x)
=A(h-x)+\varepsilon p\cos(\omega t).
$$

Its unique periodic solution is

$$
x(t)=h+\frac{\varepsilon p}{A^2+\omega^2}
          [A\cos(\omega t)+\omega\sin(\omega t)].
$$

Substitution verifies this formula, and differences of solutions decay as $e^{-At}$. Positivity can be verified without any small-amplitude state estimate: the periodic solution also has the representation

$$
x(t)=\int_0^\infty e^{-As}\sum_b k_b(t-s)g_b\,ds,
$$

so $\min_b g_b\le x(t)\le\max_b g_b$, since the total activity is $A$.

With current sign $I_b=k_b(g_b-x)$, the constant mean reference is $I_b^{\rm st}=\alpha_b(g_b-h)$. The state perturbation has mean zero. Using the mean values $1/2$ and $0$ of $\cos^2(\omega t)$ and $\sin(\omega t)\cos(\omega t)$, respectively, gives the exact vector difference

$$
\overline I-I^{\rm st}
=-\frac{\varepsilon^2 A p}{2(A^2+\omega^2)}u.
$$

Pairing with $\ell$ and substituting the two inner-product identities proves the displayed positive gain, with no perturbative remainder. The same $u$ and $\varepsilon_0$ work for all positive frequencies.

For the entropy consequence, three distinct positive entries make $\log g$ lie outside $\operatorname{span}\{\mathbf1,g\}$, by strict concavity of the logarithm. The construction therefore applies, and the periodic chemical balance $\overline\sigma=(\log g)^{\mathsf T}\overline I$ identifies the target gain with the reaction-network entropy-production increase. It does not include controller costs. QED.

The construction uses standard Euclidean geometry and elementary linear harmonic response. It is a precise construction corollary for the protected-objective cone, with an explicit frequency quantifier. General harmonic gain-of-entrainment mechanisms and quadratic-output spectral methods are established prior work.

![Two exact positive three-reservoir protocols. The first has a positive average export to the middle reservoir at fixed individual mean activities; the second has increased reaction-network entropy production while the auxiliary supply decreases.](figures/exact_protocols.png)

## 7. Chemical realization and its structural restriction

Assign a distinct species X_i to every graph vertex, a positive integer m_i, and a positive constant a_i. Let edge ij be the reversible reaction


$$
m_iX_i\rightleftharpoons m_jX_j,
$$


with forward and backward reaction-event fluxes k_e(t)a_i x_i^{m_i} and k_e(t)a_j x_j^{m_j}. Their ratio is controlled by concentrations and fixed a_i/a_j; the same k_e multiplies both directions. Define


$$
q_i=x_i/m_i,\qquad z_i=a_i(m_iq_i)^{m_i}. \tag{7.1}
$$


Stoichiometric balance gives dot q=-D_Ij exactly. The storage law H_i(q)=a_i(m_iq)^{m_i} satisfies the assumptions on positive states. Boundary concentrations fix g_b=a_b x_b^{m_b}. Assigning molecular mass 1/m_i to X_i makes each complete reaction mass conserving. All complexes contain at most two molecules when m_i is 1 or 2. Thus arbitrary graph topology and genuinely nonlinear node storage can occur within the indicated reversible mono-/bimolecular class.

The auxiliary primitive is


$$
E_i(q)=\frac{a_i m_i^{m_i}}{m_i+1}q^{m_i+1}.
$$


This construction needs one disjoint complex per storage coordinate. A graph of arbitrary chemical complexes is insufficient: complexes such as X+Y and X+Z share species, so their complex concentrations are not independent storage variables. Also, arbitrary fixed ratios around an internal cycle need not have the form a_i/a_j. The new results do not cover those nonzero internal cycle affinities without an additional argument.

A linear activity budget is a physical enzyme budget only after the conversion between enzyme amount and each normalized k_e has been fixed. The mathematics does not assume that changing catalytic activity has zero controller cost.

## 8. Physical entropy production: an exact two-level threshold

For the realization in Section 7, choose dimensionless standard chemical potentials with m_i mu_i^0=log a_i. The oriented edge affinity is log(z_i/z_j). The reaction-network entropy-production rate in fixed thermal units is


$$
\sigma(t)=\sum_{e=ij}k_e(t)(z_i-z_j)\log(z_i/z_j)\ge0. \tag{8.1}
$$


The sign follows from monotonicity of the logarithm. Define the physical free-energy storage


$$
F_i(q)=m_iq[\log(m_iq)-1]+q\log a_i.
$$


Its derivative is log z_i. The same incidence calculation now gives


$$
\dot F=(\log g)^{\mathsf T}I_B-\sigma. \tag{8.2}
$$


On a periodic state,


$$
\overline\sigma=(\log g)^{\mathsf T}\overline I_B,
\qquad \sigma^{\rm st}=(\log g)^{\mathsf T}I^{\rm st}. \tag{8.3}
$$


**Theorem 8.1 (sharp number-of-levels criterion).** For fixed positive boundary activities g, the inequality


$$
\overline\sigma\le\sigma^{\rm st}(\bar k) \tag{8.4}
$$


holds for every network in the chemical class, every positive periodic protocol and its periodic state if and only if g has at most two distinct values. If g has at least three values, a one-internal-species monomolecular star with positive smooth activities, constant total activity and unchanged individual means gives strict reverse inequality.

**Proof.** For one value, all currents vanish by Theorem 6.1. For two distinct values L < U,


$$
\log g=a g+b\mathbf1,\qquad
a=\frac{\log U-\log L}{U-L}>0.
$$


Theorem 6.1 and (8.3) prove (8.4). If there are at least three distinct positive values, strict concavity of log makes their graph points noncollinear. Hence log g is outside span{1,g}. The necessity construction of Theorem 6.1 applied to ell=log g gives a monomolecular star and strict improvement. This star is a subclass of the chemical realization, so it proves necessity for the full class. QED.

The threshold concerns the number of distinct activities, not the number of reservoir labels. Arbitrarily many reservoirs at only two activity values remain protected. With no internal storage, every edge current is linear in its activity and time averaging gives the static current exactly. Therefore one internal species is the smallest possible witness, and three distinct reservoir activity levels are necessary as well as sufficient for a witness in this class.

### 8.1. A fully positive rational-trigonometric witness

Let g=(1,2,3), alpha=(1,1,1), u=(-1,0,1), v=(1,-2,1), epsilon=1/4 and omega=12. Write c=cos(12t), s=sin(12t). Then


$$
k=(1+(-c+s)/4,\ 1-s/2,\ 1+(c+s)/4),\qquad
x(t)=2+(c+4s)/102. \tag{8.5}
$$


Again every activity lies in [1/2,3/2], the sum equals 3 at all times, and each edge mean equals 1. The state is positive. Its ODE is verified by substitution, and its period is pi/6. Formula (6.5), or direct integration of the products, gives


$$
\delta I=\frac1{816}(-3,8,-5). \tag{8.6}
$$


Thus


$$
\overline\sigma-\sigma^{\rm st}
=\frac{8\log2-5\log3}{816}
=\frac{\log(256/243)}{816}>0, \tag{8.7}
$$


where the sign follows from the integer inequality 256>243. At the same time,


$$
\overline P-P^{\rm st}=-1/408\lt 0. \tag{8.8}
$$


There is no conflict between (8.7) and Theorem 4.1. The latter weights port currents by activities g; physical entropy production weights them by chemical potentials log g. For three distinct activities these weights are not an affine rescaling of one another.

Increased entropy production is not itself an efficiency improvement. The result identifies the exact limitation of a claimed universal no-improvement statement for that observable. The product-current example in Section 6.1 uses a separate objective and protocol. Neither conclusion includes unmodeled work or entropy cost of changing catalytic activity; neither is a claim about total system-plus-controller efficiency.

## 9. Scope, verification and what remains open

The new claims are exact deterministic balance and construction results. The explicit stars are not numerical searches: their activities, state, mean currents and signs have rational-trigonometric certificates. Numerical integration of nonlinear networks is a diagnostic of the implementation and does not establish an arbitrary-graph theorem.

The following boundaries are substantive:

* Mean resource matching is componentwise in conductance or normalized catalytic activity. Equal mean barrier energy is not equivalent, because rates can depend exponentially on barriers.
* The universal classification varies the network for fixed boundary data. A protected target cannot improve on any network in the class; an unprotected target has a counterexample, but need not improve on every graph.
* Internal reciprocity and separable monotone storage are hypotheses. Arbitrary cycle affinities and mixed-species complexes remain outside the new general theorem.
* Two-terminal dynamic optimization reduces to a static problem for convex constraints on mean activities and bounded inventory. Other constraints, including controller energy, can change the admissible comparison.
* The sharp entropy threshold classifies the sign of possible gain. It does not give the optimal entropy-production rate for every graph or every finite-period constraint.
* Part II preserves the complete earlier two-species theory, including its separate control classes and resource limitations. The new reciprocal theorem neither replaces those results nor proves their broader generalizations.

## References for Part I

[N1] M. Ali Al-Radhawi, M. Margaliot and E. D. Sontag. Maximizing average throughput in oscillatory biochemical synthesis systems: an optimal control approach. Royal Society Open Science 8, 210878 (2021). DOI: https://doi.org/10.1098/rsos.210878. Author manuscript: https://sontaglab.org/FTPDIR/2021_royal_open_al-radhawi_margaliot_sontag_maximizing_throughput.pdf. Exact scalar identity: Appendix A.4, Lemma A.11.

[N2] R. Katz, T. Kriecherbauer, L. Grüne and M. Margaliot. On the Gain of Entrainment in a Class of Weakly Contractive Bilinear Control Systems. SIAM Journal on Control and Optimization 62(5), 2723–2749 (2024). DOI: https://doi.org/10.1137/23M1585714. Author preprint (longer title, version 1): https://arxiv.org/abs/2307.03568v1. The comparison uses the author preprint; equivalence with every detail of the final journal text has not been audited.

[N3] A. Ghosh, S. Boyd and A. Saberi. Minimizing Effective Resistance of a Graph. SIAM Review 50(1), 37–66 (2008). DOI: https://doi.org/10.1137/050645452. Published author-hosted full text: https://web.stanford.edu/~boyd/papers/pdf/eff_res.pdf. The static two-terminal shortest-path observation is attributed to Section 8 of this work.

[N4] S. Liang, P. De Los Rios and D. M. Busiello. Thermodynamic Space of Chemical Reaction Networks. Physical Review X 16, 041026 (2026). DOI: https://doi.org/10.1103/g875-ldn5. Author version: https://arxiv.org/html/2407.11498v4.

[N5] O. Raz, Y. Subasi and C. Jarzynski. Mimicking Nonequilibrium Steady States with Time-Periodic Driving. Physical Review X 6, 021022 (2016). DOI: https://doi.org/10.1103/PhysRevX.6.021022. Author version: https://arxiv.org/abs/1509.06323.

[N6] D. Mandal. Unification and new extensions of the no-pumping theorems of stochastic pumps. EPL 108, 50001 (2014). DOI: https://doi.org/10.1209/0295-5075/108/50001. Author version: https://arxiv.org/abs/1411.3291.

[N7] A. Rosas, C. Van den Broeck and K. Lindenberg. Three-stage stochastic pump: Another type of Onsager-Casimir symmetry and results far from equilibrium. Physical Review E 97, 062103 (2018). DOI: https://doi.org/10.1103/PhysRevE.97.062103. Only publisher and PubMed metadata and abstract were accessible in the present comparison; the generalized model was inspected in [N8].

[N8] P. E. Harunari, C. E. Fiore and K. Proesmans. Exact statistics and thermodynamic uncertainty relations for a periodically driven electron pump. Journal of Physics A: Mathematical and Theoretical 53(37), 374001 (2020). DOI: https://doi.org/10.1088/1751-8121/aba05e. Author preprint: https://arxiv.org/abs/2004.03667v3.

[N9] Wen Weixiang. When periodic kinetic control enlarges stationary design: a graph classification and a quadratic resource law. Unpublished research manuscript, 29 November 2026. The comparison uses the supplied manuscript; no public availability or external peer review is asserted.



[N10] Massas and Margaliot. On the gain of entrainment in stable linear control systems with a nonlinear output. Preprint, arXiv:2606.23149 (2026). Author-uploaded text: https://www.researchgate.net/publication/407507959_On_the_gain_of_entrainment_in_stable_linear_control_systems_with_a_nonlinear_output. The comparison uses the Wiener model, Corollary 8 and Propositions 9, 11 and 13 in the accessible author-uploaded text. Direct arXiv and PDF retrieval was unavailable; a full equivalence audit is not asserted.

# Part II. Preserved earlier stationary and positive-control theory

The following body reproduces the previous complete manuscript. All mathematical statements, hypotheses, proofs and limitations are retained. Heading levels are shifted only to make the document navigable. Figures retain their captions; their accompanying image files are provided. The original source bytes are preserved separately in history/dynamic_previous.md, SHA-256 3d38bacddee966bda45e38febcf6533a5a7935794e727cd23117149fa83d35a3.

## Abstract

In a two-species, four-pair open reaction network, every fixed positive activity vector has a unique globally contracting stationary state. Allowing independent positive activities to vary in time nevertheless changes the joint concentration region. We determine, for every pair of fixed drives $K,H>1$, the exact states reachable from $(1,1)$ by finite strictly positive constant pulses: the interior of an explicit polygon, with a nonconvex lower extension when $H>K$. Every interior point also lies on a unique globally attracting periodically driven orbit for a suitable positive pulse protocol. The unrestricted product supremum is $\max\{H,(K+1)^2/4\}$. For equal drives $K=H=D$, the stationary product supremum is $D$, whereas the dynamic supremum is $(D+1)^2/4$. Under instantaneous activity contrast at most $R$ and activity ceiling $\Lambda$, all controls obey a positive product-deficit bound of order $R^{-1}$ and a finite-time exponential bound. One explicit positive two-stage protocol matches both orders, requiring $R=\Theta_D(\varepsilon^{-1})$ and $T=\Theta_D(\Lambda^{-1}\log(1/\varepsilon))$ for product accuracy $\varepsilon$. A positive-mobility reparametrization transfers the closed geometry and resource orders to a stated class of non-mass-action kinetics. These are model-specific concentration results. They do not refute stationary thermodynamic inequalities, establish controller energy costs, or provide a universal theorem for chemical reaction networks. The original stationary manuscript is retained as Appendix A and as a byte-identical source artifact.

## 1. Problem, controls and contribution boundary

### 1.1. The operational question

Consider


$$
\dot x=k_1(t)(1-x)+k_3(t)(K-xy)+k_4(t)(Hy-x),
$$


$$
\dot y=k_2(t)(1-y)+k_3(t)(K-xy)-k_4(t)(Hy-x),
\qquad K,H>1. \tag{N1}
$$


The activities multiply both directions of each reversible reaction pair. The forward/reverse ratios remain $1/x,1/y,K/(xy),Hy/x$, so the prescribed external chemical drives do not change during a protocol. Appendix A specifies the complete mass-conserving reaction network and its stationary theory. Concentrations are dimensionless in its fixed reference units; activities and their comparisons use the same fixed normalization. We do not compare raw rate constants of different physical dimensions.

The question is whether changing activities in time permits concentrations that no constant activity vector can maintain, and how the precision of such operation depends on available activity range and elapsed time. The endpoints, their closure, stationary states, periodic peak values and controller energy costs are different objects. We keep their quantifiers separate.

| Result | Control class | Initial state and output |
|:--|:--|:--|
| Theorem R | A finite list of strictly positive, finite constant activity vectors; no common resource bound prescribed | Exact positive-time endpoints from $(1,1)$ and their closure |
| CR-B | Positive measurable activities with pointwise contrast at most $R$ and bounded trajectories as specified | All-time product upper bound from $(1,1)$ |
| CR-C | Measurable activities $0\le k_i\le\Lambda$ | All-control finite-time product deficit |
| CR-D | Two explicitly stated pulses in $[\Lambda/R,\Lambda]^4$ | A finite-$(R,T)$ constructive error bound |
| Periodic realization | A finite positive pulse list repeated periodically | Unique attracting orbit and its visited point or pulse-end peak |
| G1–G2 | Positive piecewise continuous activities and positive locally Lipschitz mobilities | Trajectory equivalence, closed reachable geometry and bounded-mobility resource transfer |

### 1.2. Relation to the stationary manuscript

The historical stationary manuscript proves the exact positive-rate stationary set


$$
\{x>1,y>1,xy\lt K\}\ \cup\
\{x>1,y\lt 1,x\lt Hy\}\ \cup\
\{y=1,1\lt x\lt \min(K,H)\}. \tag{N2}
$$


It also proves global contraction for every fixed positive rate vector, the all-scalar-probe envelope, exact logarithmic discrepancy, a finite-rate witness, and minimality in its stated model class. All of those results and their scopes are retained. The new theorems do not change the stationary meaning of the original scalar inequalities. Appendix A reproduces that manuscript's body, with only heading levels changed for inclusion; the accompanying historical source has its original bytes and SHA-256 recorded.

The new increment is the complete dynamic endpoint geometry, its exact periodic-accessibility interpretation, and matching lower and upper resource orders for dynamic concentration amplification. These conclusions address what stationary sign feasibility and a mere local rank test do not decide. Standard tools used in their proofs—flow invariance, the inverse function theorem, positive-rate reconstruction, logarithmic norms, and contraction of a period map—are not separately claimed as new methods.

![Dynamic reachable closure (light region) and stationary closure (darker region) in three drive regimes. The marked point is the initial state. Boundaries belong to the closures; finite positive-time endpoints occupy the dynamic interior.](figures/reachable_geometry.png)

### 1.3. Closest primary work

Liang, De Los Rios and Busiello [D1] establish rate-independent thermodynamic constraints with stationary conditions in the relevant concentration derivation; their discussion identifies extensions to other attractors as further work. The present externally driven, deterministic concentration problem is a precise restricted operational problem. It is not a resolution of all autonomous oscillatory or chaotic cases mentioned there.

Reaction-rate controllability is established research. Drexler and Tóth [D2] use reaction-rate coefficients as inputs and treat reverse reactions as additional independent inputs. The controls here lock the two directions of each pair to one positive factor; our endpoint set has a specified initial state and a global boundary. A rank computation alone would not yield that boundary. Gorban [D3] develops thermodynamic reachability for systems with a convex thermodynamic Lyapunov function on an invariant polyhedron; the present open, driven network is not simply that shared-potential setting.

Periodic kinetic modulation and its advantages also predate this work. Stochastic pump restrictions [D4,D5] concern specified Markov structures and integrated currents. The non-equilibrium extension in [D5] must not be dismissed merely because it is driven. Watanabe, Ishiguro and Oka [D6] analyze periodically modulated enzymatic Markov processes through Floquet counting statistics, including finite amplitude switching. Their state variables and current observables differ from our deterministic joint concentration region. Dynamic catalysis [D7] and periodic mimicking of steady states [D8] further preclude claiming periodic advantage as a new phenomenon.

The bounded primary-source comparison supports only a scoped candidate contribution; it is not a proof of worldwide priority or a claim of experimental validation. Full comparison and actual access levels are documented in the accompanying novelty audit.

An older direct methodological predecessor is Shinnar and Feng [D10], whose Sections III–IV develop composition-space restrictions from reaction directions, variable relative rates and limiting reaction paths, including nonlinear rate laws with the same allowed directions. Their systems and thermodynamic setting do not supply the explicit driven polygon or the finite-contrast bounds proved here. They do establish that reaction-direction cones, limiting paths and invariance under positive changes of kinetic magnitude are prior methods.

## 2. Exact finite-positive-pulse reachable geometry

### 2.1. Controlled model and the precise claim

Fix $K,H>1$. On the positive quadrant put


$$
F_1(x,y)=(1-x,0),\quad F_2(x,y)=(0,1-y),
$$


$$
F_3(x,y)=(K-xy,K-xy),\quad
F_4(x,y)=(Hy-x,x-Hy).
$$


The controls considered here are finite concatenations of finite-duration constant vectors $k\in (0,\infty)^4$. Thus every actual reaction activity is strictly positive and finite during every pulse. There is no common activity bound prescribed in advance, and elapsed time is not prescribed. Let $\operatorname{Reach}_+$ be the endpoints at positive finite times from $(1,1)$ under such controls. The $t=0$ point is kept separate.

Define the upper triangle


$$
A_K=\{(x,y):x\ge1,\ y\ge1,\ x+y\le K+1\},
$$


and the lower static region


$$
B_H=\{(x,y):x\ge1,\ y\le1,\ x\le Hy\}.
$$


The latter already forces $1/H \le  y \le  1$ and $1 \le  x \le  H$.

If $H>K$, define


$$
q=\frac{\sqrt{(H-1)^2+4K}-(H-1)}2,
\qquad a=H-1+q=K/q,
$$


so that


$$
q(q+H-1)=K,\qquad 1/H\lt q\lt 1,\qquad Hq\lt a\lt H.
$$


Also set


$$
C_{K,H}=\{(x,y):q\le y\le1,\ 1\le x\le H-1+y\}.
$$


The complete closed domain is


$$
D_{K,H}=\begin{cases}
A_K\cup B_H,&H\le K,\\
A_K\cup B_H\cup C_{K,H},&H>K.
\end{cases} \tag{R1}
$$


**Theorem R.** With the stated finite positive pulse controls,


$$
\operatorname{Reach}_+=\operatorname{int}_{\mathbb R^2}D_{K,H},
\qquad
\overline{\operatorname{Reach}_+}=D_{K,H}. \tag{R2}
$$


In particular, the result is exact finite-time reachability in the interior, not merely the closure of zero-rate protocols. Boundary points require limiting protocols; no boundary point can be reached at positive finite time with all four controls strictly positive. This statement does not give a uniform time, common rate box or control cost as a target approaches the boundary.

For $H>K$ the lower frontier, as a function of $x$, is


$$
y_{\min}(x)=\begin{cases}
x/H,&1\le x\le Hq,\\
q,&Hq\le x\le a,\\
x-H+1,&a\le x\le H.
\end{cases} \tag{R3}
$$


For $H\le K$, the lower part ends at $(H,1)$ and is simply $B_H$. The upper part is always the same concentration triangle $A_K$, regardless of $H$.

### 2.2. Elementary geometry of the boundary

When $H>K$, the boundary polygon, in counterclockwise order, is


$$
(1,1/H),\ (Hq,q),\ (a,q),\ (H,1),\ (K,1),\ (1,K).
$$


The closing edge has $x=1$. This polygon is generally nonconvex. In particular, merely intersecting all supporting half-spaces would replace it by its convex hull and would lose the exact theorem.

When $H\lt K$, its boundary is


$$
(1,1/H),\ (H,1),\ (K,1),\ (1,K).
$$


When $H=K$, the middle horizontal edge vanishes, leaving the triangle with vertices $(1,1/H),(H,1),(1,K)$. Equivalently the tongue formula degenerates to $q=1$; it adds only points already in the domain.

The inequalities for $q$ are elementary. For $P(t)=t(t+H-1)$, $P$ is strictly increasing on $[0,\infty)$. For $H>K>1$, $P(1)=H>K$, whereas


$$
P(1/H)=1-1/H+1/H^2\lt 1\lt K.
$$


Consequently $1/H\lt q\lt 1$. Finally


$$
a-Hq=(H-1)(1-q)>0.
$$


### 2.3. Forward invariance, including the concave vertices

All points of $D$ satisfy $x\ge 1$ and $1/H\le y\le K$. It is compact. The vector fields are polynomial, so any solution staying in $D$ is global. We first verify invariance for arbitrary nonnegative constant activity vectors; finite concatenations then preserve it.

#### 2.3.1 Straight boundary segments

On the left boundary $x=1$, $1/H\le y\le K$,


$$
(F_1)_x=(F_2)_x=0,\quad (F_3)_x=K-y\ge0,
\quad (F_4)_x=Hy-1\ge0.
$$


On the upper sloping boundary $x+y=K+1$ with $x,y\ge 1$, the derivatives of $x+y$ under the four modes are


$$
1-x,\quad 1-y,\quad 2(K-xy),\quad0,
$$


all nonpositive: $(x-1)(y-1)\ge 0$ implies $xy\ge x+y-1=K$.

On the lower ratio boundary $x=Hy$, the relevant outward functional is $x-Hy$. Its four derivatives are


$$
1-x,\quad-H(1-y),\quad(1-H)(K-Hy^2),\quad0. \tag{R4}
$$


For $H\le K$, this segment has $1/H\le y\le 1$, so $Hy^2\le H\le K$. For $H>K$, it has $1/H\le y\le q$, and


$$
Hq^2\lt K=q(q+H-1)
$$


because $q\lt 1$. Hence all derivatives in (R4) are nonpositive.

For $H>K$, on the lower horizontal segment $y=q$, $Hq\le x\le a=K/q$, the four derivatives of $y$ are


$$
0,\quad1-q,\quad K-xq,\quad x-Hq,
$$


all nonnegative.

On the lower diagonal segment $x-y=H-1$, $q\le y\le 1$, the derivatives of $x-y$ are


$$
1-x,\quad y-1,\quad0,\quad2(H-1)(y-1),
$$


all nonpositive.

The remaining horizontal segment is at $y=1$. If $H>K$, its $x$ coordinates range from $K$ to $H$; the derivatives of $y$ are $0,0,K-x,x-H$, all nonpositive, and the domain is locally below this segment. If $K>H$, its coordinates range from $H$ to $K$; these same expressions are nonnegative, and the domain is locally above it.

#### 2.3.2 Concave vertices cannot be omitted

The straight-edge checks alone are not a proof for a nonconvex polygon. At a concave vertex the tangent cone is a union rather than the intersection of the two adjacent inward half-planes. The actual combined vector must belong to that cone.

At $(Hq,q)$ for $H>K$, every mode has nonnegative $y$ component ($F_1$ and $F_4$ have zero $y$ component, and the other two are positive). Every nonnegative combination therefore points into the half-plane above the lower horizontal edge, which is contained in the local tangent cone.

At $(K,1)$ for $H>K$, the only nonzero $y$ component comes from $F_4$ and is $K-H\lt 0$. Thus every nonnegative combination points downward or is horizontal to the left ($F_1$), which belongs to the local tangent cone.

At $(H,1)$ for $K>H$, the only nonzero $y$ component is $K-H>0$ from $F_3$. All combinations point upward or horizontally left and hence into the local tangent cone.

All other vertices are convex; the adjacent two inward inequalities suffice there. A first-exit argument for each locally Lipschitz autonomous field, or the standard contingent-cone invariance criterion with these explicit corner checks, proves forward invariance. No convex-hull substitution is being made.

#### 2.3.3 Strictly positive controls cannot reach the outer boundary

For a strictly positive activity vector, the outward functional has a *strictly* inward derivative on every relative open boundary edge:

- at $x=1$, at least one of $K-y$ and $Hy-1$ is positive;
- on $x+y=K+1$, at least one of $1-x$ and $1-y$ is negative;
- on the lower ratio edge, $-H k_2(1-y)\lt 0$ except possibly at $y=1$, where the other incident constraints apply;
- on $y=q$, $k_2(1-q)>0$;
- on $x-y=H-1$, $k_1(1-x)\lt 0$ (and for $y\lt 1$ further terms are negative);
- on each nondegenerate horizontal segment at $y=1$, the $F_3$ and $F_4$ terms jointly have the strict required sign, including the endpoints.

At a concave vertex, the combined field is strictly inward relative to **both** boundary functionals, not merely one. At $(Hq,q)$, besides $y'>0$,


$$
(x-Hy)'=k_1(1-Hq)-Hk_2(1-q)+(1-H)k_3(K-Hq^2)\lt 0.
$$


At $(K,1)$ when $H>K$, both $y'\lt 0$ and $(x+y)'=k_1(1-K)\lt 0$. At $(H,1)$ when $K>H$, both $y'>0$ and $(x-Hy)'\lt 0$. Thus the backward tangent vector points outside **both** local branches at each concave vertex. At convex vertices the two strictly inward adjacent constraints give the same conclusion.

It follows that a solution in the interior cannot first hit the outer boundary during a constant positive pulse: the local backward solution through such a boundary point lies outside $D$, contradicting the preceding trajectory. The same reasoning applies at a pulse switch, using the preceding constant field. Starting at $(1,1)$, any positive constant vector gives $x'(0)=k_3(K-1)+k_4(H-1)>0$; for sufficiently short time the state is in the original open stationary-realizability region, hence in $\operatorname{int}(D)$. This proves


$$
\operatorname{Reach}_+\subseteq\operatorname{int}D. \tag{R5}
$$


### 2.4. All original stationary-realizable points are exactly reachable

Let $R$ denote the original positive-kinetics stationary set in concentration coordinates:


$$
\{x>1,y>1,xy\lt K\}\cup\{x>1,y\lt 1,x\lt Hy\}
\cup\{y=1,1\lt x\lt \min(K,H)\}.
$$


It is an open connected subset of the positive quadrant. Openness at $y=1$ follows from the strict $x\lt \min(K,H)$ condition. For connectedness, the upper and lower components join through an arbitrarily narrow corridor with $1\lt x\lt \min(K,H)$ around $y=1$.

At every $z\in R$, the $2\times 4$ matrix $F(z)$ with columns $F_i(z)$ has rank two. If $y\ne 1$, use the independent nonzero columns $F_1,F_2$; if $y=1$, use $F_1,F_3$. By the original stationary realization theorem there is a vector $k^*>0$ with $F(z)k^*=0$.

Fix a small positive pulse duration $t$. The endpoint map from constant controls to states is


$$
E_z(k)=\Phi_t^k(z).
$$


At $k=k^*$, the state remains $z$, and its control derivative is


$$
D_k E_z(k^*)=\left(\int_0^t e^{(t-s)A}\,ds\right)F(z),
\quad A=D_z(F(z)k^*).
$$


The parenthesized matrix is $t I+O(t^2)$ and therefore invertible for sufficiently small $t$. Thus the endpoint derivative has rank two. Choose two control coordinates spanning this rank. The inverse function theorem, with the initial and terminal states as parameters, implies that there is a neighborhood $U_z$ such that any two points in $U_z$ can be connected by one constant positive control pulse. The controls remain positive by continuity around $k^*$.

Consequently, mutual finite-positive-pulse reachability partitions $R$ into open equivalence classes. Connectedness gives a single class. A short all-positive pulse from $(1,1)$ enters $R$, because $x$ becomes greater than one while $xy\lt K$ and $x\lt Hy$ remain strict near $(1,1)$. Hence


$$
R\subseteq\operatorname{Reach}_+. \tag{R6}
$$


This argument establishes actual finite-time reachability, not convergence to a fixed equilibrium over infinite time.

### 2.5. A pure-mode endpoint can be preserved under positive regularization

**Lemma.** Let $U$ be an open subset of $\operatorname{Reach}_+$, let a pure mode $F_i$ act for a finite time $t$, and suppose the corresponding flow exists on the relevant compact trajectory in the positive quadrant. Then every point of $\Phi_t^{e_i}(U)$ is in $\operatorname{Reach}_+$, and this image is open.

**Proof.** Smooth autonomous flow is a local diffeomorphism. Fix $p\in U$ and $q=\Phi_t^{e_i}(p)$. Replace the pure control $e_i$ by $e_i+\varepsilon(1,1,1,1)$, whose four coordinates are strictly positive. For sufficiently small positive $\varepsilon$, the inverse flow through $q$ exists over the same finite interval and


$$
p_\varepsilon=\Phi_{-t}^{e_i+\varepsilon\mathbf1}(q)\longrightarrow p.
$$


As $U$ is open, $p_\varepsilon\in U$ for small epsilon. Reach $p_\varepsilon$ by positive pulses, then apply the regularized pulse; its terminal state is **exactly** $q$. Openness follows from the diffeomorphism property of the pure flow. Repeating the argument permits finite pure-mode compositions starting from open reachable sets. This is a proof device; the delivered protocols use no zero activity.

### 2.6. Exact attainability of every interior point

#### 2.6.1 Upper half-plane

Fix $z=(x,y)$ with $x>1$, $y>1$, $s=x+y\lt K+1$. If $xy\lt K$, then $z\in R$. Otherwise consider the pure $F_4$ flow on the line $x+y=s$:


$$
x'=Hs-(H+1)x,\qquad y=s-x.
$$


Its equilibrium is $x_e=Hs/(H+1)$. If $x\lt x_e$, trace the flow backward to a point $p$ with first coordinate sufficiently close to one. This point has both coordinates greater than one and product less than $K$, since at the endpoint $(1,s-1)$ the product is $s-1\lt K$. Hence $p\in R$, and a finite pure $F_4$ pulse maps it to $z$. If $x>x_e$, use the endpoint $(s-1,1)$ instead; the same product condition gives a point of $R$ and a finite reverse-direction $F_4$ relaxation to $z$.

If $x=x_e$, the pure $F_4$ flow cannot arrive at its equilibrium in finite time. Choose $z'=(x,y+\delta)$ with $\delta>0$ sufficiently small that it remains strictly in the upper triangle. It is not an $F_4$ equilibrium. It is therefore in an open reachable image by the preceding case. A finite pure $F_2$ pulse lowers its second coordinate from $y+\delta$ to $y>1$. Apply the regularization lemma to obtain an exactly hitting positive protocol.

This covers all interior points of the upper part.

#### 2.6.2 Lower half-plane when H<=K

Every interior point of $B_H$ with $y\lt 1$ has $x>1$ and $x\lt Hy$, so it already belongs to $R$.

#### 2.6.3 The lower tongue when H>K

Consider an interior point $z=(x,y)$ of the lower region with $y\lt 1$ that is not already in the strict region $x\lt Hy$. Then


$$
y>q,\qquad x\ge Hy,\qquad d=x-y\lt H-1.
$$


First suppose $xy>K$. On the pure $F_3$ trajectory the difference $d=x-y$ is fixed, and


$$
y'=K-y(y+d).
$$


Trace this decreasing trajectory backward to a value $y_0$ just larger than $d/(H-1)$ but still less than one. Such a value exists because $d\lt H-1$; it also exceeds the target $y$, because $x\ge Hy$ implies $d\ge (H-1)y$. At that point $x_0=y_0+d\lt H y_0$, so the point lies in $R$. Throughout the finite segment down to the target the product remains greater than $K$. Thus a finite pure $F_3$ pulse reaches the target; the regularization lemma makes the protocol strictly positive and exact.

Now suppose $xy\le K$. Since $y>q$, the defining identity for $q$ gives


$$
K/y\lt H-1+y.
$$


Choose


$$
\max(x,K/y)\lt x'\lt H-1+y.
$$


The point $(x',y)$ satisfies the preceding case and belongs to an open reachable set. A finite pure $F_1$ pulse lowers $x'$ exactly to $x>1$. Again apply the positive regularization lemma. This covers the points on $xy=K$ as well; one does not incorrectly claim that pure $F_3$ reaches its own equilibrium in finite time.

#### 2.6.4 The interface y=1

The only points on $y=1$ lying in $\operatorname{int}(D)$ have $1\lt x\lt \min(K,H)$. These points are already in $R$. The remaining $y=1$ segment is part of the outer boundary when the two drives differ.

Combining all cases with (R5) proves (R2).

### 2.7. Closure proof using only explicit reaction paths

For readers who only need the closed reachable domain, the construction is shorter and avoids the local endpoint-map lemma.

The original global convergence theorem implies $\overline{R}$ is contained in the closure of positive-control reachable states. For any $s\in [2,K+1]$, both $(1,s-1)$ and $(s-1,1)$ lie in $\overline{R}$. The $F_4$ flow moves monotonically toward $Hs/(H+1)$ in the first coordinate. From the left endpoint it covers the left segment, and when the equilibrium lies inside the target line segment, the right endpoint covers the other side. Thus all of $A_K$ lies in the reachability closure. The region $B_H$ is already in $\overline{R}$.

If $H>K$, start from the limit point $(H,1)$ and run pure $F_3$. The invariant $x-y=H-1$ gives the monotone path


$$
(H-1+y,y),\qquad q\le y\le1.
$$


From each point on this path, pure $F_1$ lowers $x$ toward one without changing $y$; this fills $C_{K,H}$. Every finite pure pulse can be approximated on its finite time interval by adding a small common positive activity. Endpoint limits are obtained by diagonal sequences. Invariance supplies the converse inclusion. The more detailed argument in Sections 2.4–2.6 upgrades all interior points to exact reachability.

### 2.8. Sharp consequences and direct comparison with the original witness

The exact domain gives, over positive-time reachable states, the following suprema and infima (the boundary values generally are not attained):


$$
\sup x=\max(K,H),\quad \sup y=K,\quad \inf x=1,\quad\inf y=1/H.
$$


The sharp equal-concentration ceiling is


$$
\sup\{c:(c,c)\in\operatorname{Reach}_+\}=(K+1)/2.
$$


Indeed a diagonal point with $c>1$ belongs to the upper triangle precisely when $2c\le K+1$; every $1\lt c\lt (K+1)/2$ is exactly reachable. The lower part has $y\le 1$, so it cannot give a larger diagonal value.

For the product,


$$
\sup_{\operatorname{Reach}_+}xy=
\max\left(H,\frac{(K+1)^2}{4}\right). \tag{R7}
$$


On $A_K$, AM–GM gives the diagonal extremum. On $B_H$, $xy\le Hy^2\le H$. On the extra tongue, $xy\le y(H-1+y)\le H$ because this expression increases on $0\lt y\le 1$. The value $H$ is approached at $(H,1)$. Thus (R7) is sharp. Compared with the stationary maximum $\max(K,H)$, product enhancement occurs exactly when $H\lt (K+1)^2/4$.

For the ratio,


$$
\sup_{\operatorname{Reach}_+}x/y=
\begin{cases}
K,&H\le K,\\
K/q^2,&H>K.
\end{cases} \tag{R8}
$$


The upper triangle gives $K$, the static lower triangle gives $H$, and the tongue gives $1+(H-1)/q=K/q^2>H>K$ at $(a,q)$.

For the original $K=16,H=512$ case, the old impossible midpoint


$$
M=(16,\sqrt2)
$$


remains outside the dynamic domain: it has $y>1$ and $x+y=16+\sqrt{2}>17$. It is therefore not rescued by arbitrary positive time variation. Its sharp distance from the reachable closure in the **log-coordinate infinity norm** is


$$
\operatorname{dist}_{\infty}(\log M,\log D)
=\log\frac{16+\sqrt2}{17}. \tag{R9}
$$


To verify (R9), a log-radius $\delta$ ball around $M$ has coordinate lower bounds $16 \exp(-\delta)$ and $\sqrt{2} \exp(-\delta)$. As long as $\delta\lt \log \sqrt{2}$, every point of that ball has $y>1$, so the upper-triangle sum constraint forces $\exp(-\delta)(16+\sqrt{2})\le 17$. Equality is attained at the common rescaling $17 M/(16+\sqrt{2})$, which has both coordinates greater than one. The candidate value is smaller than $\log \sqrt{2}$, so reaching the lower half-plane cannot improve it. This closes both bounds.

By contrast, the point $(8,8)$ is strictly inside the upper dynamic triangle for the same drives and is exactly reachable with positive finite pulses. It violates the original **stationary** scalar-probe inequality


$$
x^4y^9\le2^{36}
$$


by a factor eight, since $8^{4+9}=2^{39}$. This is not a counterexample to a stationary probe theorem; it precisely distinguishes the dynamical reachability quantifier from the stationary one.

Finally, every log-monomial extremum over $D$ is computable from finitely many exact edge candidates. For $r \log x+s \log y$, restrict to each listed segment. On a nonvertical segment $y=A+B x$, the only possible interior critical point is


$$
x_*=-\frac{rA}{B(r+s)}
$$


when the denominator is nonzero and the point lies in the segment; in all degenerate cases the derivative is identically zero or has a fixed sign. Together with vertices, these candidates give the exact minimum and maximum. This is an elementary consequence of the polygon theorem, not a new general optimization method.

### 2.9. Mutual accessibility and globally attracting periodic realizations

Every two points of $\operatorname{int}(D)$ can be connected by finite positive pulses. Indeed, from an arbitrary point $z\in \operatorname{int}(D)$, run any fixed positive activity vector. By the original global contraction theorem its trajectory converges to a point of the open stationary region $R$, so it enters $R$ after a finite time. From there Section 2.4 and the constructions of Section 2.6 reach any prescribed target of $\operatorname{int}(D)$. The same first step works from **any** positive initial state, including states outside $D$; such a state can enter the accessible interior, although it cannot be reached back from that interior when it lies outside $D$.

Consequently every $z\in \operatorname{int}(D)$ lies on a finite-period, strictly positive, piecewise-constant activity protocol's closed orbit. Choose a finite positive protocol from $z$ into $R$, followed by a finite positive protocol returning to $z$, and periodically repeat their concatenation. The point $z$ need not be a stationary state for any single activity vector.

This periodic orbit is unique and globally attracting. For any shared time-dependent activity protocol, the original midpoint difference estimate gives


$$
\|Z(t)-\widetilde Z(t)\|_1
\le \exp\left[-\int_0^t\min(k_1(s),k_2(s))\,ds\right]
\|Z(0)-\widetilde Z(0)\|_1. \tag{R10}
$$


The proof is unchanged because it is pointwise in the current rate vector. Over a finite periodic pulse list, the integral over one period is strictly positive. The one-period map is therefore a strict contraction. Global existence follows, for example, from the bound


$$
(x+y)'\le C_* - m_*(x+y),
\quad C_*:=\max_t(k_1+k_2+2Kk_3),\quad
m_*:=\min_t\min(k_1,k_2)>0.
$$


The constructed closed orbit supplies a fixed point; (R10) proves its uniqueness and convergence of all other nonnegative initial conditions to the same time-phased orbit. This result does not claim zero energy cost for modulating the activities or stationary maintenance of its nonstationary points.

Section 3 supplies explicit resource bounds for the equal-drive case. The existence argument here does not provide uniform resources for arbitrary targets.

## 3. Matching activity-contrast and elapsed-time bounds

### 3.1. Scope and the operational question

Specialize the original four-reaction model to equal fixed drives


$$
K=H=D>1.
$$


Writing the time-dependent nonnegative activities as $k_i(t)$, the equations remain


$$
\begin{aligned}
\dot x&=k_1(1-x)+k_3(D-xy)+k_4(Dy-x),\\
\dot y&=k_2(1-y)+k_3(D-xy)-k_4(Dy-x).
\end{aligned}\tag{CR1}
$$


The initial state is $(x(0),y(0))=(1,1)$. Activities may be arbitrary measurable controls, including activities selected causally by feedback, provided the resulting trajectory is absolutely continuous and satisfies (CR1) almost everywhere. The statements concern every such trajectory. A positive common rescaling of all activities changes elapsed time but not paths.

For equal drives the original stationary theory gives $xy\le D$ throughout the closure of the positive-rate stationary realizability set. We study the larger dynamic limit


$$
P_D=\frac{(D+1)^2}{4}>D.
\tag{CR2}
$$


The precise resource question is how large an activity contrast and how much elapsed time are necessary and sufficient to achieve $xy\ge P_D-\varepsilon$. Define instantaneous contrast at times when all rates are positive by


$$
\operatorname{con}(k(t))=\frac{\max_i k_i(t)}{\min_i k_i(t)}.
$$


The universal lower bounds below require only $\operatorname{con}(k(t))\le R$ and $\max_i k_i(t)\le\Lambda$. Their achievability construction uses the stronger fixed box


$$
\Lambda/R\le k_i(t)\le\Lambda.
\tag{CR3}
$$


Thus a common lower activity bound is not silently used in the lower bounds. $R\ge1$ is dimensionless, whereas $\Lambda$ has the inverse-time units of the original activities. Neither is a thermodynamic energy or enzyme-production cost.

### 3.2. The dynamic triangle, with a direct invariance proof

Let


$$
\mathcal T_D=\{(x,y):x\ge1,\ x\le Dy,\ x+y\le D+1\}.
\tag{CR4}
$$


Its vertices are $(1,1/D),(D,1),(1,D)$, so throughout it


$$
1\le x\le D,\qquad 1/D\le y\le D.
\tag{CR5}
$$


**Lemma CR-A.** The triangle $\mathcal T_D$ is forward invariant for arbitrary nonnegative activities in (CR1). In particular, every trajectory under consideration exists globally when the activities are bounded and satisfies $xy\le P_D$.

**Proof.** On its left face $x=1$,


$$
\dot x=k_3(D-y)+k_4(Dy-1)\ge0.
$$


On the lower face $x=Dy$, where $1/D\le y\le1$,


$$
(x-Dy)'=k_1(1-Dy)-Dk_2(1-y)+(1-D)k_3D(1-y^2)\le0.
$$


On the upper face $s=x+y=D+1$, both coordinates lie in $[1,D]$, and $xy\ge D$; therefore


$$
s'=k_1(1-x)+k_2(1-y)+2k_3(D-xy)\le0.
$$


These inward inequalities establish invariance for piecewise constant controls, and then for bounded measurable controls by the standard approximation/first-exit argument for this locally Lipschitz polynomial vector field. Equivalently one may apply the scalar positive-part estimate to each affine face function. The compact invariant triangle excludes finite-time blowup. Finally $xy\le (x+y)^2/4\le P_D$. The initial state belongs to the triangle. ∎

Only invariance is used below; no claim of full controllability of every point of this triangle is needed for the resource theorem. The constructive result in Section 3.5 independently proves that the value $P_D$ is the supremum from the specified initial state.

### 3.3. A universal finite-contrast obstruction

For $R\ge1$, put


$$
\delta_D(R)=\frac{(D-1)(D+1)}{D+(4D+1)R},\qquad
\mathcal T_{D,R}=\{x\ge1,\ x\le Dy,\ x+y\le D+1-\delta_D(R)\}.
\tag{CR6}
$$


**Theorem CR-B (all-control contrast lower bound).** The smaller triangle $\mathcal T_{D,R}$ is forward invariant for controls with pointwise contrast at most $R$. Consequently, at every time,


$$
xy\le \frac{(D+1-\delta_D(R))^2}{4},
\tag{CR7}
$$


and hence


$$
P_D-xy\ge
\frac{D+1}{2}\delta_D(R)-\frac14\delta_D(R)^2
\ge \frac{a_D}{R},\qquad
a_D=\frac{(D^2-1)(D+3)}{4(5D+1)}.
\tag{CR8}
$$


This applies to arbitrary feedback and switching schedules, not only to the constructive protocol given later.

**Proof.** Normalize the activities at each time by their positive minimum. The normalized vector belongs to $[1,R]^4$, and the resulting positive common factor does not affect any inward-pointing inequality. The left and lower face arguments of Lemma CR-A still apply. It remains to check the new upper face, with


$$
s=D+1-\delta,\qquad \delta=\delta_D(R).
$$


We have $0\lt \delta\lt D-1$; thus the initial state lies in the smaller triangle. On the upper face, $x\in[1,Ds/(D+1)]$ and $y=s-x$. Define


$$
\phi_R(t)=\max_{1\le k\le R}kt=t+(R-1)t_+.
$$


Since $1-x\le0$, the maximum possible normalized value of $s'$ is


$$
G(x)=1-x+\phi_R(1-s+x)+2\phi_R(D-x(s-x)).
\tag{CR9}
$$


The function $\phi_R$ is convex and nondecreasing, while $D-x(s-x)$ is convex in $x$. Therefore $G$ is convex on the segment, and its maximum occurs at one of the two endpoints. This convexity argument is important: checking only the two corners without it would not establish an all-control barrier.

At $A_s=(1,D-\delta)$,


$$
G(A_s)=-(D-1)+(2R+1)\delta\le0.
\tag{CR10}
$$


Indeed


$$
D+(4D+1)R-(D+1)(2R+1)=R(2D-1)-1>0.
$$


At $B_s=(Ds/(D+1),s/(D+1))$,


$$
G(B_s)=-(D-1)+\frac{D+(4D+1)R}{D+1}\delta
-\frac{2RD}{(D+1)^2}\delta^2
=-\frac{2RD}{(D+1)^2}\delta^2\lt 0.
\tag{CR11}
$$


Thus the entire upper face is inward pointing. This proves invariance and (CR7). To obtain the simpler last bound in (CR8), observe that


$$
\delta_D(R)\ge\frac{D^2-1}{(5D+1)R},\qquad
\frac{D+1}{2}-\frac{\delta_D(R)}4\ge\frac{D+3}{4}.
$$


Multiplying gives the stated constant. ∎

The formula $\delta_D(R)$ is an explicit invariant-barrier certificate. It is not asserted to be the exact boundary of the finite-contrast reachable set, nor is $a_D$ asserted to be the optimal leading constant.

### 3.4. A universal finite-time obstruction

Set


$$
c_D=\frac{4D+1}{D+1}\lt 4,\qquad
w(t)=D+1-x(t)-y(t).
\tag{CR12}
$$


**Theorem CR-C (all-control time lower bound).** If $0\le k_i(t)\le\Lambda$, then


$$
w(t)\ge(D-1)e^{-c_D\Lambda t},
\tag{CR13}
$$


and, for all $t\ge0$,


$$
P_D-x(t)y(t)\ge(P_D-1)e^{-c_D\Lambda t}.
\tag{CR14}
$$


This bound does not require a positive activity lower bound or finite contrast.

**Proof.** Work throughout the invariant triangle. If $y\ge1$, then $x\ge1$, $xy\ge x+y-1$, and


$$
s'\le2\Lambda(D-xy)_+\le2\Lambda w\le c_D\Lambda w.
$$


If $y\lt 1$, the lower triangle constraint gives $y\ge s/(D+1)$, and $x\ge1$ gives $y\le s-1$. At fixed $s$, the concave quadratic $y(s-y)$ is bounded below by the smaller of its two endpoint values. Therefore


$$
xy\ge \min\left\{s-1,\frac{Ds^2}{(D+1)^2}\right\},
$$


so, with $w=D+1-s\ge0$,


$$
(D-xy)_+\le\frac{2D}{D+1}w,\qquad
1-y\le\frac{w}{D+1}.
$$


Here $2D/(D+1)>1$ covers the endpoint value $D-(s-1)=w$, while


$$
D-\frac{Ds^2}{(D+1)^2}
=\frac{2D}{D+1}w-\frac{D}{(D+1)^2}w^2
\le\frac{2D}{D+1}w.
$$


The nonpositive $k_1(1-x)$ term can be dropped. The other terms yield


$$
s'\le\Lambda(1-y)+2\Lambda(D-xy)_+
\le c_D\Lambda w.
$$


In both cases, $w'\ge-c_D\Lambda w$, and $w(0)=D-1$, proving (CR13). Finally


$$
P_D-xy\ge P_D-\frac{s^2}{4}
=\frac{D+1}{2}w-\frac14w^2.
$$


The right side is increasing on the allowable range of $w$. Substitute the lower bound $w_0=(D-1)e^{-c_D\Lambda t}$, and use $w_0\le D-1$, to obtain


$$
\frac{D+1}{2}w_0-\frac14w_0^2
\ge e^{-c_D\Lambda t}\left[\frac{(D+1)(D-1)}2-\frac{(D-1)^2}4\right]
=(P_D-1)e^{-c_D\Lambda t}.
$$


This proves (CR14). ∎

In particular, allowing arbitrary switching frequency or feedback cannot reach the dynamic maximizing point in finite time when the activity ceiling is fixed.

### 3.5. A strictly positive two-stage construction

We next match the contrast and elapsed-time orders. No zero activity and no singular pulse is used in this construction.

Assume $R\ge D$, and define


$$
\theta_D=1+\frac1{2D},\quad
\tau_D=\frac{\log2}{\Lambda(D+1)},\quad
M_D=2(D-1)+2\max\left\{D-D^{-1},\frac{(D-1)^2}{4}\right\},
\tag{CR15}
$$



$$
C_D^{\rm prep}=2(D-1)(D^2+3D+3),\qquad
A_D=D\left(C_D^{\rm prep}+\frac{M_D\log2}{D+1}\right),\qquad
B_D=D\theta_D(D-1).
\tag{CR16}
$$


The symbols $c_D$ in the time lower bound and $C_D^{\rm prep}$ in this construction are different constants.

**Theorem CR-D (matching construction).** For every $T\ge\tau_D$, use


$$
(k_1,k_2,k_3,k_4)=
\begin{cases}
(\Lambda,\Lambda/R,\Lambda,\Lambda/R),&0\le t\lt T-\tau_D,\\
(\Lambda/R,\Lambda/R,\Lambda/R,\Lambda),&T-\tau_D\le t\le T.
\end{cases}
\tag{CR17}
$$


Then every activity is strictly positive and within the same fixed box (CR3), and


$$
0\le P_D-x(T)y(T)
\le\frac{A_D}{R}
+B_D\exp\left[-\frac{\Lambda(T-\tau_D)}{2D+1}\right].
\tag{CR18}
$$


#### 3.5.1 The preparation equilibrium

By rescaling time, the first stage has the same equilibrium as the rates $(R,1,R,1)$. Denote it by $(x_R,y_R)$. The original model has a unique positive equilibrium for every positive rate vector; direct elimination here gives


$$
x_R=\frac{(2D+1)y_R+R-1}{R+2},
\tag{CR19}
$$


where $y_R$ is the positive root of


$$
(2D+1)y^2+(R+D+R^{-1})y-D(R+2)-2-R^{-1}=0.
\tag{CR20}
$$


The polynomial in (CR20) is strictly increasing for positive $y$, is nonpositive at $y=1$, and is positive at $y=D$. Hence $1\le y_R\lt D$, with equality $y_R=1$ only at $R=1$. Moreover $x_R\ge1$.

Its value at $D$ is


$$
2(D-1)(D+1)^2+(D-1)/R,
$$


and its derivative is at least $R$. Thus


$$
0\lt D-y_R\le\frac{(D-1)[2(D+1)^2+1]}R.
\tag{CR21}
$$


Equation (CR19) gives


$$
0\le x_R-1\le\frac{(D-1)(2D+3)}R.
\tag{CR22}
$$


Adding yields


$$
\|(x_R,y_R)-(1,D)\|_1\le C_D^{\rm prep}/R.
\tag{CR23}
$$


The exact first-order expansions, useful only for interpretation and not needed for the finite bound, are


$$
x_R-1=\frac{(D-1)(2D+3)}R+O_D(R^{-2}),\qquad
D-y_R=\frac{2(D-1)(D+1)^2}R+O_D(R^{-2}).
\tag{CR24}
$$


In particular, using $k_1=k_3=R$, rather than an unnecessarily slower third activity, gives $R^{-1}$ preparation accuracy. There is no $R^{-1/2}$ barrier established by this model.

#### 3.5.2 Preparation converges at a rate independent of the low activity

Use the norm $\|(u,v)\|_\theta=|u|+\theta_D|v|$. The Jacobian for the normalized first stage $(1,1/R,1,1/R)$, after factoring $\Lambda$, is


$$
\begin{pmatrix}
-1-y-R^{-1}&-x+D/R\\
-y+R^{-1}&-x-(1+D)/R
\end{pmatrix}.
\tag{CR25}
$$


When $R\ge D$, the off-diagonal entries are nonpositive throughout $\mathcal T_D$. Its two weighted column expressions are at most


$$
-1+(\theta_D-1)y-(1+\theta_D)/R\le-1/2
$$


and


$$
-x(1-1/\theta_D)-[(1+D)+D/\theta_D]/R\le-\frac1{2D+1},
$$


respectively. The weighted logarithmic norm is therefore at most $-\Lambda/(2D+1)$. Integrating the difference equation along the line segment between two solutions is legitimate because the triangle is convex. Consequently


$$
\|z(t)-z_R\|_1\le\|z(t)-z_R\|_\theta
\le\theta_D(D-1)e^{-\Lambda t/(2D+1)}
\tag{CR26}
$$


from the specified initial state: both coordinates of $z_R-(1,1)$ are nonnegative, and $x_R+y_R\le D+1$.

#### 3.5.3 Pulse error

Let $f_4(x,y)=(Dy-x,-Dy+x)$. The reference evolution $\dot z=\Lambda f_4(z)$ started from $(1,D)$ preserves $x+y=D+1$, and reaches


$$
q_D=((D+1)/2,(D+1)/2)
$$


exactly at time $\tau_D$. Indeed its difference is


$$
x(t)-y(t)=(D-1)\bigl(1-2e^{-(D+1)\Lambda t}\bigr).
\tag{CR27}
$$


The reference semigroup is nonexpansive in the ordinary $\ell^1$ norm: its matrix is Metzler with zero column sums. The actual pulse adds


$$
(\Lambda/R)(f_1+f_2+f_3),
$$


where $f_1=(1-x,0)$, $f_2=(0,1-y)$, and $f_3=(D-xy,D-xy)$. In the invariant triangle,


$$
\|f_1+f_2+f_3\|_1\le |1-x|+|1-y|+2|D-xy|\le M_D.
\tag{CR28}
$$


For (CR28), $1/D\le xy\le P_D$; the upper bound is Lemma CR-A and the lower bound follows from $x\ge1,y\ge1/D$. Variation of constants, (CR23), and (CR26) give


$$
\|z(T)-q_D\|_1
\le \frac{C_D^{\rm prep}}R+
\theta_D(D-1)e^{-\Lambda(T-\tau_D)/(2D+1)}+
\frac{M_D\log2}{R(D+1)}.
\tag{CR29}
$$


On the triangle, the product map has $\ell^1$-Lipschitz constant $D$. Multiplying (CR29) by $D$, and using the universal product upper bound, proves (CR18). ∎

### 3.6. Sharp orders and the joint statement

Let $E_D(R,T;\Lambda)$ denote $P_D$ minus the supremum of $x(T)y(T)$ over controls from $(1,1)$ satisfying pointwise contrast at most $R$ and activity ceiling $\Lambda$. No distinction is needed between deterministic open-loop controls and a larger admissible feedback class for the universal bounds. For $R\ge D$ and $T\ge\tau_D$,


$$
\max\left\{
\frac{a_D}{R},\ (P_D-1)e^{-c_D\Lambda T}
\right\}
\le E_D(R,T;\Lambda)
\le\frac{A_D}{R}+B_De^{-\Lambda(T-\tau_D)/(2D+1)}.
\tag{CR30}
$$


The same upper bound is achieved under the stricter fixed box (CR3).

For fixed $D>1$, reaching absolute product error at most $\varepsilon$ necessarily requires


$$
R\ge a_D/\varepsilon,\qquad
T\ge\frac1{c_D\Lambda}\log\frac{P_D-1}{\varepsilon}
\tag{CR31}
$$


when the logarithm is positive. Conversely it suffices to choose


$$
R\ge\max\{D,2A_D/\varepsilon\},\qquad
T\ge\tau_D+\frac{2D+1}{\Lambda}
\max\left\{0,\log\frac{2B_D}{\varepsilon}\right\}.
\tag{CR32}
$$


Thus, as $\varepsilon\downarrow0$, the necessary and sufficient activity-contrast order is $\Theta_D(\varepsilon^{-1})$, and the necessary and sufficient elapsed-time order at fixed maximum activity is $\Theta_D(\Lambda^{-1}\log(1/\varepsilon))$. Both orders are achievable by the same strictly positive two-stage protocol. The result does not claim optimal constants or a fully exact finite-$(R,T)$ value function.

Equivalently, under rates bounded between $1$ and $R$, the same protocol has time of order $R^{-1}\log(1/\varepsilon)$, provided the feasibility condition $R\gtrsim_D1/\varepsilon$ is retained. Reporting this time without its growing maximum rate would be misleading.

The attainable amplification of the original stationary product bound is exactly


$$
\sup\frac{xy}{D}=\frac{(D+1)^2}{4D}.
\tag{CR33}
$$


The supremum is over finite positive-rate controls with increasing resources; it is not a finite-resource maximum. It tends to infinity as $D\to\infty$, but all constants and resource-order statements above are for fixed $D$; no uniform large-drive theorem is claimed.

### 3.7. A unique stable periodic realization

Repeat the preparation phase of length $L>0$ and the pulse phase of length $\tau_D$ indefinitely, with the rates in (CR17). Every phase uses rates in the same positive box. For two trajectories driven by these same rates, the original $\ell^1$ difference argument applies pointwise, giving


$$
\|z(t)-\tilde z(t)\|_1\le e^{-\Lambda t/R}\|z(0)-\tilde z(0)\|_1.
$$


The Poincaré map on the complete compact invariant triangle is therefore a strict contraction. It has exactly one periodic orbit, attracting every initial point of the triangle. Positivity of the rates makes this orbit strictly positive. This existence and contraction fact is standard and should be attributed as such, not counted as a new general principle.

At the start of preparation the periodic state may be any point of the triangle. Its weighted distance from $z_R$ is at most $2\theta_DD$. Repeating the proof of (CR29) yields, at the end of each pulse on that periodic orbit,


$$
P_D-xy\le A_D/R+2\theta_DD^2 e^{-\Lambda L/(2D+1)}.
\tag{CR34}
$$


The global growth bound and shared-protocol contraction in Section 2.9 extend attraction from the triangle to the entire nonnegative quadrant. The same prescribed periodic activity vector must drive both trajectories; this is not a contraction assertion for two different feedback signals. Thus the amplification and its resource orders also occur on a unique globally attracting periodically driven regime, rather than depending on an artificially initialized single transient. The whole orbit is not asserted to remain close to the maximizing point; its peak is what (CR34) bounds.

### 3.8. A conditional controlled residence segment

This section is supplementary and not needed for the matching theorem. Fix


$$
\sqrt D\lt r_-\lt r_+\lt (D+1)/2.
$$


On $x=y=r\in[r_-,r_+]$, choose


$$
k_2=k_3=k_4=\Lambda/R,\qquad
k_1=\frac\Lambda R\left[1+\frac{2(D-1)r}{r-1}\right].
\tag{CR35}
$$


If $R\ge1+2(D-1)r_-/(r_--1)$, these activities lie in the box (CR3). The difference $x-y$ then has zero derivative, and


$$
\dot r=\frac\Lambda R\bigl[D+1-Dr-r^2\bigr]\lt 0.
\tag{CR36}
$$


The exact residence time from $r_+$ down to $r_-$ is


$$
\frac R\Lambda\int_{r_-}^{r_+}\frac{dr}{r^2+Dr-D-1}.
\tag{CR37}
$$


The denominator factors as $(r-1)(r+D+1)$, so the integral equals


$$
\frac1{D+2}\log\left[
\frac{(r_+-1)(r_-+D+1)}{(r_--1)(r_++D+1)}
\right]>0.
\tag{CR38}
$$


Throughout this segment $xy>D$, yet no point can be stationary under positive constant activities. The segment is a controlled decay, not a stationary hold. Its long duration at large $R$ is obtained by allowing some activities to fall to $\Lambda/R$; it must not be represented as cost-free maintenance at fixed throughput. Reaching an exactly diagonal starting point under a specified positive protocol needs an additional intermediate-value or controllability argument; (CR35)–(CR38) are an exact conditional residence solution and do not themselves supply that entry argument.

### 3.9. Exact first-order coefficient for the explicit protocol

This coefficient concerns the particular protocol (CR17), not an all-control optimum. Set


$$
L_R=\frac{2(2D+1)}\Lambda\log R,
$$


use preparation for $L_R$, and then the same pulse of length $\tau_D$. As $R\to\infty$ with $D>1$ fixed,


$$
P_D-x(L_R+\tau_D)y(L_R+\tau_D)
=\frac{C_D^{\rm protocol}}R+O_D(R^{-2}),
\tag{CR39}
$$


where


$$
C_D^{\rm protocol}
=\frac{(D-1)(D+1)(2D^2+2D-1)}2
+\frac{(D-1)\log2}{2}+\frac{(D-1)^2}{8}.
\tag{CR40}
$$


**Proof.** The preparation error in (CR26) is $O_D(R^{-2})$ for this choice of $L_R$, so it does not affect the first-order coefficient. With $h=1/R$, divide (CR20) by $R$; its defining polynomial is analytic in $(y,h)$ and has derivative one with respect to $y$ at $(D,0)$. Thus the equilibrium is analytic in $h$, and (CR24) gives


$$
(x_R+y_R)-(D+1)=-hS_D+O_D(h^2),\qquad
S_D=(D-1)(2D^2+2D-1).
$$


Rescale pulse time by $\Lambda$. The vector field becomes $f_4+h g$, where $g=f_1+f_2+f_3$; its finite-time solution is differentiable, indeed analytic, in $h$ near zero. Since $f_4$ preserves the sum, the derivative of the final sum with respect to $h$ is the initial sum derivative plus


$$
I_D=\int_0^{\log2/(D+1)}
\bigl[2-s_0+2(D-x_0(t)y_0(t))\bigr]dt,
$$


where $s_0=D+1$ and $x_0-y_0=(D-1)(1-2e^{-(D+1)t})$. Direct integration yields


$$
I_D=-\frac{(D-1)\log2}{D+1}-\frac{(D-1)^2}{4(D+1)}.
$$


At the unperturbed pulse endpoint both coordinates equal $(D+1)/2$, so the first-order product derivative is $(D+1)/2$ times the first-order sum derivative. Therefore the product deficit coefficient is $(D+1)(S_D-I_D)/2$, which simplifies to (CR40). Smooth dependence on a finite interval and the preparation error control give the stated $O_D(h^2)$ remainder. ∎

The remainder is an asymptotic statement for fixed $D$, not an explicit certified error constant. The finite certified inequality remains (CR18).

![Finite ODE diagnostics for the named two-stage protocol, normalized by its asymptotic coefficient. The curves illustrate convergence; they are neither interval certificates nor an optimization over all controls.](figures/resource_scaling.png)

## 4. Positive-mobility kinetics and the extent of the transfer

Let $F_i(z)$ be the four original reaction vector fields at fixed $K,H>1$. Replace their contributions by $k_i(t) m_i(z) F_i(z)$, where each prescribed mobility $m_i$ is strictly positive and locally Lipschitz on the positive quadrant. Controls are finite positive piecewise continuous functions on each finite time interval. The term piecewise continuous permits the continuous controls reconstructed below; when restricting to piecewise constant controls only, the closure result follows by uniform approximation.

### 4.G1. Trajectory equivalence with unrestricted activities

Every original controlled trajectory $z(t)$ over a compact time interval has a compact image in the positive quadrant. Given original activities $u_i(t)$, set $k_i(t)=u_i(t)/m_i(z(t))$. These are prescribed open-loop functions after the original trajectory has been fixed, are positive and bounded on the interval, and produce exactly the same trajectory under the modified kinetics. The converse uses $u_i(t)=k_i(t)m_i(z(t))$. Uniqueness follows from local Lipschitz continuity and bounded controls. Consequently both systems have exactly the same trajectories when this control class is allowed, and their closed reachable sets from $(1,1)$ coincide. Their exact piecewise-constant-control reachable sets need not coincide by this argument; no such claim is made.

The conclusion applies to arbitrary thermodynamically consistent fluxes of the form $k_i h_i(x,y)(\exp(A_i(x,y))-1)$ with positive locally Lipschitz $h_i$, since the original four scalar flux factors are respectively $x(\exp(A_1)-1)$, $y(\exp(A_2)-1)$, $xy(\exp(A_3)-1)$, and $x(\exp(A_4)-1)$. Thus $m=(h_1/x,h_2/y,h_3/(xy),h_4/x)$. This is a direct use of the established force-sign cone; novelty is claimed only for the resulting explicit attainable geometry and quantitative consequences, not for the equivalence principle itself.

### 4.G2. Transfer of finite activity-contrast bounds

Assume $K=H=D>1$, and let the closed unrestricted reachable triangle be $Q_D=\operatorname{conv}{(1,1/D),(D,1),(1,D)}$. On this compact set suppose $0\lt m_-\le m_i(z)\le m_+\lt \infty$ for all $i$; put $\kappa=m_+/m_-$.

A modified trajectory with physical normalized activities $1\le k_i(t)\le R$ has original effective activities $u_i=k_i m_i(z)$ in $[m_-, R m_+]$. On rescaled time $\tau=m_- t$, these lie in $[1,R \kappa]$. Therefore every universal original invariant-set upper bound with contrast parameter $R \kappa$ applies to the modified system. In particular, if the original optimal product deficit is at least $a_D/R$, the modified deficit is at least $a_D/(R \kappa)$. If original time lower bounds are derived solely from the maximum activity, replace that maximum by $R m_+$; their constants and logarithmic form remain valid.

Conversely, for $R\ge \kappa$, take an original protocol $u_i(\tau)$ with $1\le u_i\le R/\kappa$ and trajectory $z(\tau)$. Implement

$k_i(t)=m_+ u_i(m_+ t)/m_i(z(m_+ t))$.

Then $1\le k_i(t)\le R$, and the modified trajectory is exactly $z(m_+t)$. An original upper product deficit $C_D/(R/\kappa)$ gives modified deficit $C_D \kappa/R$. To invoke the quantitative two-stage estimate CR-D, its stronger premise $R/\kappa\ge D$ must hold, so that application requires $R\ge D \kappa$; the mere trajectory rescaling only requires $R\ge \kappa$. A preparation duration $C_D \log(1/\varepsilon)/(R/\kappa)$ becomes at most $C_D \log(1/\varepsilon)/(m_- R)$. These constants depend on the stated mobility bounds; no uniform claim over degenerating mobilities is made.

### 4.G3. Scope limits

This equivalence preserves fixed affinities and the set of allowed independent activity controls. It does not establish contraction for constant controls in the modified kinetics, does not justify ignoring the cost of changing catalytic activity, and does not apply to coupled enzyme budgets. Activity contrast is defined in the original fixed dimensionless concentration and time units, not as a thermodynamic work or entropy-production cost. Saturating rate laws can be included only when the stated positive mobility factorization and bounds have actually been verified.

## 5. Interpretation, verification and remaining scope

The two-drive endpoint theorem gives a finite geometric answer for every allowed target; the equal-drive resource theorem then distinguishes a merely limiting boundary from finite operational precision. Periodic realization removes dependence on a specially initialized one-time visit, but concerns visited points and pulse-end peaks. It does not guarantee a high period average or continuous residence near the maximum.

For the original numerical drives $(K,H)=(16,512)$, the historical midpoint $(16,\sqrt2)$ remains unreachable even with unrestricted positive kinetic control. Its dynamic logarithmic distance decreases to $\log((16+\sqrt2)/17)$ but stays positive. The separate target $(8,8)$ is exactly reachable and violates the stationary monomial envelope by a factor eight. These two facts should not be conflated.

The finite-contrast barrier is an explicit certificate, not an exact finite-resource reachable set. The resource orders are sharp for fixed $D$ as $\varepsilon\to0$; their constants are not optimized or uniform as $D\to\infty$. The optional first-order coefficient is for the named two-stage protocol. No stochastic population theorem, experimentally calibrated enzyme mechanism, finite switching-speed constraint, actuator energy budget, coupled enzyme allocation constraint, or arbitrary-topology classification is established. General positive mobilities preserve trajectories only under the stated reconstructed controls; constant-control contraction is not automatically preserved.

Accompanying exact symbolic identities and ODE experiments are finite diagnostics. They check coefficients and representative numerical behavior but do not prove continuum statements or establish global novelty. The submitted proofs identify the essential mathematical risks: nonconvex corner invariance, exact endpoint preservation under positive regularization, the finite-contrast face convexity argument, and the distinction between contrast and absolute activity ceiling.

## References for the dynamic continuation

[D1] S. Liang, P. De Los Rios and D. M. Busiello. *Thermodynamic Space of Chemical Reaction Networks*. Physical Review X **16**, 041026 (2026). DOI: [10.1103/g875-ldn5](https://doi.org/10.1103/g875-ldn5). Technical version checked: [arXiv:2407.11498v4](https://arxiv.org/html/2407.11498v4).

[D2] D. A. Drexler and J. Tóth. *Global controllability of chemical reactions*. Journal of Mathematical Chemistry **54**, 1327–1350 (2016). DOI: [10.1007/s10910-016-0626-7](https://doi.org/10.1007/s10910-016-0626-7). [Author manuscript](https://arxiv.org/pdf/1508.03228).

[D3] A. N. Gorban. *Thermodynamic Tree: The Space of Admissible Paths*. SIAM Journal on Applied Dynamical Systems (2013). DOI: [10.1137/120866919](https://doi.org/10.1137/120866919). [Author manuscript](https://arxiv.org/pdf/1201.6315).

[D4] S. Rahav, J. Horowitz and C. Jarzynski. *Directed Flow in Nonadiabatic Stochastic Pumps*. Physical Review Letters **101**, 140602 (2008). DOI: [10.1103/PhysRevLett.101.140602](https://doi.org/10.1103/PhysRevLett.101.140602). [Author manuscript](https://arxiv.org/pdf/0808.0015).

[D5] C. Maes, K. Netočný and S. R. Thomas. *General no-go condition for stochastic pumping*. Journal of Chemical Physics **132**, 234116 (2010). [Author manuscript](https://arxiv.org/pdf/1002.3811).

[D6] Y. Watanabe, Y. Ishiguro and T. Oka. *Floquet Driving of Enzymatic Reactions: Counting Statistics and Long-Time Currents*. [arXiv:2607.17072v2](https://arxiv.org/html/2607.17072v2) (2026). Version 2, 7 August 2026; preprint, not represented here as a peer-reviewed publication.

[D7] Foley and Razdan. *Clarifying mechanisms and kinetics of programmable catalysis*. iScience **27**, 109543 (2024). DOI: [10.1016/j.isci.2024.109543](https://doi.org/10.1016/j.isci.2024.109543). [Full article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11024910/).

[D8] O. Raz, Y. Subaşı and C. Jarzynski. *Mimicking Nonequilibrium Steady States with Time-Periodic Driving*. Physical Review X **6**, 021022 (2016). DOI: [10.1103/PhysRevX.6.021022](https://doi.org/10.1103/PhysRevX.6.021022). [Author manuscript](https://arxiv.org/pdf/1509.06323).

[D9] R. Rao and M. Esposito. *Nonequilibrium Thermodynamics of Chemical Reaction Networks: Wisdom from Stochastic Thermodynamics*. Physical Review X **6**, 041064 (2016). DOI: [10.1103/PhysRevX.6.041064](https://doi.org/10.1103/PhysRevX.6.041064). This source concerns physical thermodynamic bookkeeping; no controller work is inferred from the activity ratios used here.

[D10] R. Shinnar and C. A. Feng. *Structure of Complex Catalytic Reactions: Thermodynamic Constraints in Kinetic Modeling and Catalyst Evaluation*. Industrial & Engineering Chemistry Fundamentals **24**, 153–170 (1985). DOI: [10.1021/i100018a005](https://doi.org/10.1021/i100018a005). [Primary paper PDF](https://thermotree.narod.ru/Shinnar1985.pdf).

## Appendix A. Preserved stationary manuscript

The following stationary results are reproduced with their complete original mathematical scope and proofs. Their local theorem and equation numbers belong to Appendix A. Heading levels and inequality typography are adapted for this combined document; no mathematical statement is removed.


### Abstract

We distinguish scalar thermodynamic bounds on concentration monomials from simultaneous kinetic realizability of a concentration vector. In an open, mass-conserving, locally detailed-balanced reaction network with two internal species and four reversible reaction pairs, we determine the stationary concentration set when positive kinetic prefactors vary and the reservoir concentrations remain fixed. Every fixed positive prefactor vector has one positive equilibrium, globally exponentially attractive in the nonnegative quadrant. Nevertheless, its stationary realizability set is nonconvex in logarithmic concentration coordinates. Two explicit positive rational realizations have a geometric midpoint that cannot be stationary for any positive prefactors. The envelope of all valid scalar monomial bounds is a strictly larger triangle, and the chemical-probe pathway construction yields exactly this envelope in the example. We compute the gap area and its sharp normalized maximum, extend the classification to both positive driving orders, and give the exact worst-case log-coordinate distance. The obstruction persists inside one finite positive-rate box. General one-species and one-dimensional stationary-flux arguments establish species-count and reaction-count minimality in the explicitly stated class. The results concern an ideal mass-action model. Existing scalar inequalities remain valid, and the general sign-feasibility framework is prior work.

### 1. Question, scope and relation to prior work

An inverse-design question for an open chemical reaction network is whether prescribed positive concentrations can be maintained at stationarity by changing reaction activities without changing the imposed thermodynamic drive. Necessary bounds on each concentration ratio are useful for rejecting incompatible targets. Their simultaneous satisfaction need not establish the existence of one compatible vector of positive reaction activities.

Liang, De Los Rios and Busiello [1] derive chemical-probe bounds for arbitrary reaction topologies. Their topology-inference discussion uses those bounds as necessary tests. The present example preserves their inequalities and quantifies a distinction between the joint scalar outer envelope and the actual set of kinetic realizations. It is not a counterexample to their stated necessary bounds.

The framework for the actual feasibility test is established. Force-sign partitions, compatible steady fluxes, metabolite polytopes and reconstruction of kinetic activities occur in [2–5]. In particular, Liebermeister's author manuscript [2], Section 2 and Boxes 2–3, explains the union of compatible flux/metabolite patches and reconstruction of enzyme activities. We do not claim a new general sign-cone or hyperplane-arrangement method. Our candidate contribution is the explicit small reversible example, its exact probe envelope, and the fact that every kinetic realization is globally contracting.

We use dimensionless positive concentrations relative to fixed reference activities. Time and concentration units are fixed once throughout the model. Logarithms are natural. No biochemical species, measured rate constants, or experimental implementation are asserted. Rate-prefactor realizability means a union over strictly positive finite prefactors; it does not mean changing the chemostats between target states.

### 2. A consistent open reaction network

Let $X,Y$ be internal species, with concentrations $x,y$. Let $A,B,C,D,E$ be chemostatted species. The four reversible reaction pairs are


$$
A\rightleftharpoons X,\qquad
B\rightleftharpoons Y,\qquad
C\rightleftharpoons X+Y,\qquad
D+Y\rightleftharpoons E+X. \tag{1}
$$


Assign one common conserved mass unit to $A,B,D,E,X,Y$ and two units to $C$. Each complete reaction conserves mass, and each side contains at most two molecules. This is an abstract chemically admissible stoichiometry, not a synthesis claim.

Choose the same standard chemical potential, zero, for all species. Within each reversible pair, take equal forward and reverse rate constants $k_i>0$. Fix the reservoir activities at


$$
[A]=[B]=[E]=1,\qquad [C]=K,\qquad [D]=H,\qquad 1\lt K\lt H. \tag{2}
$$


The resulting net fluxes are


$$
J_1=k_1(1-x),\quad J_2=k_2(1-y),\quad
J_3=k_3(K-xy),\quad J_4=k_4(Hy-x). \tag{3}
$$


The forward/reverse flux ratios are $1/x,1/y,K/(xy),Hy/x$. Thus local detailed balance holds with dimensionless affinities


$$
\mathcal A=(-u,-v,a-u-v,b+v-u),\quad
u=\log x,\ v=\log y,\ a=\log K,\ b=\log H. \tag{4}
$$


The internal stoichiometric matrix and differential equation are


$$
S=\begin{pmatrix}1&0&1&1\\0&1&1&-1\end{pmatrix},\qquad
\dot x=J_1+J_3+J_4,\quad
\dot y=J_2+J_3-J_4. \tag{5}
$$


The rank of $S$ is two. There is no nonzero linear conservation law involving only the internal concentrations. The external reservoirs maintain the nonequilibrium conditions.

**Definition 1.** For fixed $K,H$, let $\mathcal R$ be the set of $(u,v)\in\mathbb R^2$ for which there exists $k\in(0,\infty)^4$ such that $S J(e^u,e^v;k)=0$. Closures and convex hulls below are taken in these fixed logarithmic coordinates.

### 3. Exact stationary realizability

**Theorem 2.** Suppose $0\lt a\lt b$. Then


$$
\mathcal R=\{(u,v):u>0,\ v>u-b,\ v\lt \max(0,a-u)\}. \tag{6}
$$


Equivalently, the positive concentrations are precisely the union of


$$
\begin{aligned}
&x>1,\quad y>1,\quad xy\lt K;\\
&1\lt x\lt K,\quad y=1;\\
&x>1,\quad 0\lt y\lt 1,\quad x\lt Hy.
\end{aligned} \tag{7}
$$


All displayed inequalities are strict. In the first line, $xy\lt K\lt H$ and $y>1$ imply $x\lt Hy$ automatically.

#### Proof of necessity

At stationarity,


$$
J_3=-\frac{J_1+J_2}{2},\qquad
J_4=\frac{J_2-J_1}{2}. \tag{8}
$$


We first prove $x>1$. If $x\le1$ and $y\lt 1$, then $J_1\ge0,J_2>0,J_3>0$, so $\dot x+\dot y=J_1+J_2+2J_3>0$. If $x\le1$ and $y\ge1$, then $J_1\ge0,J_2\le0,J_4>0$, so $\dot x-\dot y=J_1-J_2+2J_4>0$. Neither case is stationary.

If $y\ge1$, then $J_1\lt 0$ and $J_2\le0$. Equation (8) gives $J_3>0$, hence $xy\lt K$. At $y=1$, this is exactly $1\lt x\lt K$. If $y\lt 1$, then $J_1\lt 0\lt J_2$, so (8) gives $J_4>0$, hence $x\lt Hy$. These are exactly (7).

#### Proof of sufficiency

For each point satisfying (7), choose the flux vector in Table 1. Put


$$
d=(1-x,\,1-y,\,K-xy,\,Hy-x).
$$


For every nonzero $d_i$, define $k_i=J_i/d_i$. Where $d_i=J_i=0$, choose any $k_i>0$. Every chosen numerator has the same sign as its denominator, all nonzero ratios are finite, and the listed vectors satisfy $S J=0$.

| State condition | Chosen flux $(J_1,J_2,J_3,J_4)$ |
|:--|:--|
| $y>1$ | $(-3,-1,2,1)$ |
| $y=1$ | $(-2,0,1,1)$ |
| $y\lt 1,\ xy\lt K$ | $(-3,1,1,2)$ |
| $y\lt 1,\ xy>K$ | $(-1,3,-1,2)$ |
| $y\lt 1,\ xy=K$ | $(-1,1,0,1)$ |

This constructs a strictly positive finite realization of every point in (7). The zero-affinity lines are treated explicitly and do not require setting any rate constant to zero. This proves the theorem.

### 4. Every kinetic realization is globally stable

**Theorem 3.** For every fixed $k_i>0$ and $K,H>1$, system (5) has exactly one positive equilibrium $z_*=(x_*,y_*)$. Every initial point $z(0)$ in the closed nonnegative quadrant generates a global forward solution satisfying


$$
\|z(t)-z_*\|_1\le
e^{-m t}\|z(0)-z_*\|_1,\qquad
m=\min(k_1,k_2)>0. \tag{9}
$$


The rate in (9) is for the stated fixed prefactors.

#### Proof of existence and uniqueness

Subtract the two stationary equations. Any positive stationary point lies on


$$
(k_1+2k_4)x-(k_2+2Hk_4)y=k_1-k_2.
$$


Write $x=\alpha y+\beta$, where


$$
\alpha=\frac{k_2+2Hk_4}{k_1+2k_4}>0,\qquad
\beta=\frac{k_1-k_2}{k_1+2k_4}.
$$


On the positive part of this line, $y>y_0=\max(0,-\beta/\alpha)$, the sum of the stationary equations becomes $Q(y)=0$, with


$$
Q(y)=k_1+k_2+2Kk_3-k_1(\alpha y+\beta)-k_2y
-2k_3(\alpha y+\beta)y. \tag{10}
$$


Since $x=\alpha y+\beta>0$,


$$
Q'(y)=-k_1\alpha-k_2-2k_3(x+\alpha y)\lt 0.
$$


Also $Q(y)\to-\infty$. At the lower endpoint, one coordinate is zero. If $y_0=0$, then $0\le\beta\lt 1$ and $Q(0)>0$. If $x=0$ at the endpoint, then


$$
y_0=\frac{k_2-k_1}{k_2+2Hk_4}\in(0,1),
$$


and again $Q(y_0)>0$. Continuity and strict monotonicity give exactly one root with both coordinates positive. Sum and difference zero imply both original stationary equations zero.

#### Proof of global attraction

At $x=0$ the first component is $k_1+Kk_3+Hk_4y>0$; at $y=0$ the second is $k_2+Kk_3+k_4x>0$. The closed quadrant is forward invariant. In it,


$$
(x+y)' \le C-m(x+y),\qquad C=k_1+k_2+2Kk_3.
$$


Comparison with the scalar linear equation bounds every forward trajectory. The polynomial vector field is locally Lipschitz, so this bound excludes finite-time blowup.

The Jacobian is


$$
DF(x,y)=
\begin{pmatrix}
-k_1-k_3y-k_4 & -k_3x+Hk_4\\
-k_3y+k_4 & -k_2-k_3x-Hk_4
\end{pmatrix}. \tag{11}
$$


Its two column expressions for the $\ell^1$ logarithmic norm obey


$$
\begin{aligned}
-k_1-k_3y-k_4+|k_4-k_3y|&\le-k_1,\\
-k_2-k_3x-Hk_4+|Hk_4-k_3x|&\le-k_2.
\end{aligned} \tag{12}
$$


For completeness, this gives a direct difference proof without assuming that a differentiable norm is available. If $z=(x,y)$ and $Z=(X,Y)$ are two solutions, use


$$
xy-XY=\frac{y+Y}{2}(x-X)+\frac{x+X}{2}(y-Y).
$$


Their difference satisfies a linear equation with the matrix (11) evaluated at the midpoint coordinates. The upper right Dini derivative of $|x-X|+|y-Y|$ is bounded by the sum of the diagonal and absolute off-diagonal contributions, hence by $-m\|z-Z\|_1$. The scalar comparison inequality gives exponential contraction. Taking $Z=z_*$ proves (9).

### 5. An exact witness with finite positive rates

Fix $K=16,H=512$. The following are exact rational realizations:

| State | Prefactors $(k_1,k_2,k_3,k_4)$ | Net flux |
|:--|:--|:--|
| $P=(2,4)$ | $(3,1/3,1/4,1/2046)$ | $(-3,-1,2,1)$ |
| $Q=(128,1/2)$ | $(1/127,6,1/48,1/64)$ | $(-1,3,-1,2)$ |

**Proposition 4.** Both states are unique globally exponentially stable equilibria for their listed prefactors. Their coordinatewise geometric midpoint


$$
M=(16,\sqrt2) \tag{13}
$$


is not stationary for any $k\in(0,\infty)^4$ and is not in the closure of the realizability set.

#### Proof

Substitution gives the listed fluxes and $S J=0$. At $M$, the signs are $J_2\lt 0,J_3\lt 0,J_4>0$ for every positive prefactor vector. Therefore $\dot y=J_2+J_3-J_4\lt 0$. All three inequalities are strict and persist in a neighborhood, proving the closure statement.

A universal scalar monomial bound has the form


$$
L\le r\log x+s\log y\le U.
$$


If it holds at both $P$ and $Q$, it also holds at their logarithmic midpoint. Thus even the collection of all such valid bounds cannot exclude $M$.

### 6. What every scalar chemical probe can recover

Put


$$
T_+=\operatorname{conv}\{(0,0),(a,0),(0,a)\},\quad
T_-=\operatorname{conv}\{(0,0),(b,0),(0,-b)\}.
$$


**Theorem 5.** For $0\lt a\lt b$,


$$
\overline{\mathcal R}=T_+\cup T_-,\qquad
\mathcal P=\operatorname{conv}(\overline{\mathcal R})
=\operatorname{conv}\{(0,-b),(b,0),(0,a)\}. \tag{14}
$$


The strongest possible envelope of all closed scalar affine bounds valid on $\mathcal R$ is exactly $\mathcal P$. For this network, the elementary-pathway chemical-probe bounds of [1] give the same envelope.

#### Proof

Taking the closures of the positive-$v$ and negative-$v$ parts in (7) gives the two triangles. Their convex hull is the triangle in (14), equivalently


$$
u\ge0,\qquad v\ge u-b,\qquad au+bv\le ab. \tag{15}
$$


Every affine bound valid on $\mathcal R$ is valid on its closed convex hull. Conversely, a point outside the compact polygon $\mathcal P$ is separated from it by an affine functional. Therefore the intersection of all such valid bounds equals $\mathcal P$.

For the explicit pathway assertion, let $\ell$ be a nonzero probe stoichiometry and write $S q=\ell$. A minimal pathway representation uses one or two independent columns of $S$: the augmented matrix has rank two, so its minimal dependencies containing the probe have at most three columns. Every pair of columns of $S$ is independent. If $B$ is such a pair, its equilibrium log-concentration point is


$$
z_B=S_B^{-T}c_B,\qquad c=(0,0,a,b)^T.
$$


The corresponding effective probe log-equilibrium value is


$$
c_B^T S_B^{-1}\ell=\ell^T z_B.
$$


The six pairwise points are


$$
(0,0),\ (0,a),\ (0,-b),\ (a,0),\ (b,0),\
\left(\frac{a+b}{2},\frac{a-b}{2}\right). \tag{16}
$$


They all lie in $T_+\cup T_-$ and their convex hull is $\mathcal P$. If a representation coefficient is zero, the pathway reduces to one column and has the same effective value. Since reactions are reversible, the signs of the representation coefficients specify directions and do not exclude the representation. Hence the minimum and maximum pathway values equal the minimum and maximum of $\ell^T z$ on $\mathcal P$.

Physical probe stoichiometries are integral, not arbitrary real vectors. Any internal integer vector $\ell=(r,s)$ has a lift preserving every conservation law of the full network: append external stoichiometries $-r$ for $A$ and $-s$ for $B$, with the other external entries zero. This full vector is $r$ times full reaction column 1 plus $s$ times full reaction column 2, so it lies in the full reaction space. Separate its positive and negative entries into the product and reactant sides. The external contribution to its affinity is zero because $[A]=[B]=1$ and their standard potentials vanish. These are formal auxiliary probes; their molecularity need not be two. All integer directions still recover $\mathcal P$: if a real separating direction has a strict gap at an exterior point, a sufficiently close rational direction retains that gap by continuity of the support function of a compact polygon; clear the denominators. No real molecular stoichiometry is assumed.

The envelope equality uses closed non-strict bounds. One may add valid strict supporting inequalities to remove boundary points. This does not remove the strictly interior witness (13), so that alternative convention does not restore joint realizability.

For the rational ratio $a:b=4:9$ of the witness, three integer probes already define the entire envelope:


$$
x\ge1,\qquad \frac{x}{y}\le512,\qquad
x^4y^9\le2^{36}. \tag{17}
$$


The midpoint (13) satisfies all three inequalities strictly.

### 7. Exact area of the discrepancy

**Corollary 6.** The areas in the specified logarithmic coordinates are


$$
|\mathcal R|=\frac{a^2+b^2}{2},\quad
|\mathcal P|=\frac{b(a+b)}{2},\quad
|\mathcal P\setminus\overline{\mathcal R}|=\frac{a(b-a)}{2}. \tag{18}
$$


As $0\lt a/b\lt 1$, the largest fraction of the scalar envelope excluded by joint realizability is


$$
\max\frac{|\mathcal P\setminus\overline{\mathcal R}|}{|\mathcal P|}
=3-2\sqrt2. \tag{19}
$$


#### Proof

The two component triangles have disjoint interiors and areas $a^2/2,b^2/2$. The outer triangle has vertical base $a+b$ and horizontal altitude $b$. Subtraction gives (18). With $r=a/b$, the fraction is $r(1-r)/(1+r)$. Its derivative has numerator $1-2r-r^2$, which vanishes exactly at $r=\sqrt2-1$ in $(0,1)$ and changes from positive to negative there. Substitution gives (19).

This is a geometric area fraction. It is not a probability of design failure, a volume fraction in concentration coordinates, or an experimentally measured frequency.

### 8. Both driving orders and the exact convexity boundary

The ordering $K\lt H$ is not needed for stability. We now remove it from the realizability characterization while retaining $K,H>1$.

**Theorem 7.** For every $a,b>0$ the exact realizability set is


$$
\begin{aligned}
\mathcal R_{a,b}={}&\{u>0,\ v>0,\ u+v\lt a\}\\
&\cup\{u>0,\ v\lt 0,\ u-v\lt b\}\\
&\cup\{v=0,\ 0\lt u\lt \min(a,b)\}.
\end{aligned}\tag{20}
$$


Its closure is $T_+(a)\cup T_-(b)$ and its scalar probe envelope is


$$
\mathcal P_{a,b}=\operatorname{conv}\{(0,-b),(\max(a,b),0),(0,a)\}. \tag{21}
$$


The set $\mathcal R_{a,b}$ is convex if and only if $a=b$. The area gap is


$$
\frac{\min(a,b)\,|a-b|}{2}. \tag{22}
$$


#### Proof

The necessity argument for $x>1$ in Theorem 2 uses only $K,H>1$. If $y>1$, then $J_1,J_2\lt 0$ and (8) forces $J_3>0$, hence $xy\lt K$. If $y\lt 1$, it forces $J_4>0$, hence $x\lt Hy$. At $y=1$, (8) requires $J_3=J_4=-J_1/2>0$, so $x\lt \min(K,H)$.

For sufficiency with $y>1$, choose $(J_1,J_2,J_3,J_4)$ as $(-3,-1,2,1)$ if $Hy-x>0$, as $(-1,-3,2,-1)$ if $Hy-x\lt 0$, and as $(-1,-1,1,0)$ if $Hy-x=0$. In the last case take arbitrary $k_4>0$. For $y\lt 1$, use the last three constructions in Table 1. At $y=1$, use its second construction. The ratios $J_i/d_i$ are positive whenever $d_i\ne0$ and the zero cases are exact. This proves (20).

The closure and hull follow from the two triangles. All six points in (16) remain in their union: the last point lies on the lower triangle edge if $b\ge a$ and the upper edge if $a\ge b$. The pathway argument therefore gives (21) for both orders.

When $a=b$, the set is $\{u>0,\ u+|v|\lt a\}$ and is convex. If $a\ne b$, the two-triangle union has a genuine triangular indentation; its hull area is $\max(a,b)(a+b)/2$, whereas its own area is $(a^2+b^2)/2$. Their strictly positive difference is (22). A convex set has convex closure, so $\mathcal R_{a,b}$ cannot be convex in that case.

### 9. Sharp distance and a bounded-rate obstruction

Area alone does not measure how far a misleading target can lie from every realizable concentration. We use the fixed coordinate norm


$$
\|(u,v)\|_\infty=\max(|u|,|v|).
$$


A distance $\delta$ in this norm corresponds to allowing a multiplicative factor $e^\delta$ in each concentration, simultaneously.

**Theorem 8.** Suppose $0\lt a\lt b$. For every point of the open gap, that is, every $(u,v)\in\mathcal P$ with $v>0$ and $u+v>a$,


$$
\operatorname{dist}_\infty((u,v),\overline{\mathcal R})
=\min\left(v,\frac{u+v-a}{2}\right). \tag{23}
$$


Consequently,


$$
\max_{z\in\mathcal P}\operatorname{dist}_\infty(z,\overline{\mathcal R})
=\rho:=\frac{a(b-a)}{a+b}, \tag{24}
$$


attained at $z_*=(a+\rho,\rho)$. Over the strict interior of $\mathcal P$, $\rho$ is a supremum. For arbitrary $a,b>0$, the value is $\min(a,b)|a-b|/(a+b)$.

#### Proof

Every point of $T_-$ has second coordinate at most zero, so its distance from $(u,v)$ is at least $v$. The hull $\mathcal P$ implies $0\le u\le b$, so $(u,0)$ lies in $T_-$. Thus the distance to $T_-$ is exactly $v$.

Every point $(U,V)$ of $T_+$ obeys $U+V\le a$, so its distance is at least $\delta=(u+v-a)/2$. When $\delta\le v$, choose


$$
(U,V)=\left(\frac{u-v+a}{2},\,\frac{v-u+a}{2}\right).
$$


Both coordinates are nonnegative: the second follows from $\delta\le v$, and the first follows from $v\le a$, which holds in $\mathcal P$. Their sum is $a$. This point belongs to $T_+$ and is at distance $\delta$. If $\delta>v$, the point $(u,0)\in T_-$ gives the smaller distance. These two cases prove (23) without assuming that one projection lies on the relevant segment in every case.

The set $\mathcal P\setminus\overline{\mathcal R}$ is precisely the gap specified in (23); all other points have distance zero. In this gap, if the distance is at least $d$, then (23) implies $v\ge d$ and $u+v\ge a+2d$. Hence


$$
au+bv=a(u+v)+(b-a)v\ge a^2+(a+b)d.
$$


The hull inequality $au+bv\le ab$ gives $d\le\rho$. At $(a+\rho,\rho)$, both terms in (23) equal $\rho$, and the hull inequality is an equality. This proves (24). Interior points converge to this point from within the gap. Reflection $v\mapsto-v$ and exchange of $a,b$ prove the other order; $a=b$ has no gap.

At the explicit witness (13), formula (23) gives the distance


$$
\frac{\log2}{4}. \tag{25}
$$


Thus a simultaneous log-coordinate error smaller than $\log2/4$ cannot make this target stationary, even with unrestricted positive kinetic tuning. The corresponding concentration factor is $2^{1/4}$.

Scaling both drives by a common positive factor scales $\rho$ by that factor. Arbitrarily large logarithmic discrepancies are therefore possible when the chemical drive is allowed to increase. No unbounded discrepancy at fixed $a,b$ is claimed.

**Proposition 9.** The failure of scalar certification in Proposition 4 persists if all four prefactors are restricted to the common finite box


$$
1/2046\le k_i\le6. \tag{26}
$$


Every system in this box contracts at rate at least $1/2046$ in the stated time units.

#### Proof

Both exact realizing vectors in Section 5 belong to (26). Every scalar affine bound valid over the stationary states realized by this restricted box holds at both endpoints and hence at their logarithmic midpoint. The midpoint is impossible even with unrestricted positive prefactors. Theorem 3 gives the stated uniform contraction bound. This assertion does not characterize the entire box-constrained realizability set or claim that its scalar envelope equals (21).

### 10. Minimal dimensions and kinetic cycle rank

This section uses the established sign-feasibility framework to identify the smallest structural setting in which the above obstruction can occur. The term cycle rank here means the linear dimension of the internal stationary-flux space $\ker S$; it is not the number of graph cycles in an arbitrarily chosen drawing.

Consider any finite collection of reversible reaction pairs with internal stoichiometry $S$. Write the affinities as


$$
\mathcal A(z)=c-S^Tz,
$$


where $c$ is fixed by standard potentials and external activities, and $z$ ranges over the full internal log-concentration space. Suppose each flux is


$$
J_i=k_i f_i(z),\qquad
f_i(z)=h_i(z)(e^{\mathcal A_i(z)}-1),\quad h_i(z)>0,\quad k_i>0. \tag{27}
$$


Mass-action local detailed balance has this form. The prefactors are independent and unrestricted positive numbers.

**Lemma 10 (established feasibility principle).** A given $z$ is stationary-realizable exactly when there exists $J\in\ker S$ with


$$
\operatorname{sign}J_i=\operatorname{sign}\mathcal A_i(z)\quad\text{for every }i, \tag{28}
$$


including equality of the zero supports.

#### Proof

Equation (27) proves necessity. Conversely, if (28) holds, choose $k_i=J_i/f_i(z)>0$ whenever $f_i(z)\ne0$, and arbitrary positive $k_i$ where both are zero. This reconstructs the required fluxes. This principle is included for a self-contained proof, with the framework attributed to [2–5].

**Theorem 11.** In the class (27):

1. With one internal species, the log-realizability set is an open interval, a singleton, or the whole real line.
2. If $\dim\ker S\le1$, the log-realizability set is convex, possibly empty.

Therefore, among full-row-rank open networks of the form (27), two internal species and four reaction pairs are the smallest possible species count and reaction count for nonconvex stationary log-realizability. The family (1) attains these counts.

#### Proof of the one-species statement

For every nonzero scalar column $s_i$, set $\theta_i=c_i/s_i$. The sign of its contribution $s_iJ_i$ is the sign of $\theta_i-z$, because


$$
s_i\mathcal A_i(z)=s_i^2(\theta_i-z).
$$


At each fixed $z$, its nonzero magnitude can be varied over all positive values by varying $k_i$. A balance is possible precisely when both positive and negative contributions occur, or all contributions are zero. If the nonzero columns have more than one threshold, the exact set is


$$
\min_i\theta_i\lt z\lt \max_i\theta_i.
$$


At either endpoint there is at least one strictly nonzero contribution and no opposing one, so the endpoint is excluded. If all thresholds coincide, the exact set is the common singleton. Zero stoichiometric columns do not affect balance. If all columns are zero, every $z$ is stationary for the internal coordinate.

#### Proof of the cycle-rank statement

If $\ker S=\{0\}$, stationarity requires $J=0$, and (28) requires $\mathcal A(z)=0$. This is an affine set.

Otherwise write $\ker S=\operatorname{span}\{q\}$ with $q\ne0$. Any nonzero stationary flux is $J=tq$, and


$$
J\cdot\mathcal A(z)=t\,q\cdot c, \tag{29}
$$


since $Sq=0$. Under (28), every nonzero summand $J_i\mathcal A_i$ is positive. Thus $t(q\cdot c)>0$ whenever $J\ne0$.

If $q\cdot c=0$, no nonzero stationary flux is possible, so the realizability set is again $\mathcal A(z)=0$. If $q\cdot c\ne0$, the sign of $t$ is fixed. For each $q_i\ne0$, condition (28) is the strict affine inequality


$$
\operatorname{sign}(q\cdot c)\,q_i\,\mathcal A_i(z)>0,
$$


and for $q_i=0$ it is the affine equality $\mathcal A_i(z)=0$. These conditions are sufficient by Lemma 10, by choosing any nonzero $t$ of the indicated sign. Their intersection is convex.

Finally, the example has two internal species, four columns and rank two. One internal species is excluded by part 1. For two internal species and full row rank, at most three columns imply $\dim\ker S\le1$, excluded by part 2. All four reaction pairs in (1) have molecularity at most two and all fixed positive-rate systems are globally contracting by Theorem 3.

The theorem concerns the union over kinetics in the full log-concentration space. Intersecting that set with a fixed nonlinear log-image of a conservation class can alter convexity. It also does not apply to coupled activity controls, prescribed net fluxes, or fixed kinetic bounds. The rank and counting statements are elementary consequences of the attributed feasibility principle; global originality for this corollary is not asserted.

### 11. Interpretation and limitations

All scalar chemical-probe bounds can be individually sharp while their intersection contains concentration vectors that cannot coexist in a stationary state. The obstruction persists although the realization dynamics are globally contracting and all listed rates are finite and positive. To certify joint realizability, one must additionally require a sign-compatible stationary flux, using established feasibility methods.

The example does not establish the frequency or severity of the obstruction in measured chemical networks. It does not optimize enzyme cost, bound kinetics in the full characterization, address stochastic copy-number systems, or establish experimental realizability. The manuscript has not undergone external peer review. Its statements have not been verified by a proof assistant. Scoped literature checks do not establish global priority.

### References

1. S. Liang, P. De Los Rios and D. M. Busiello. *Thermodynamic Space of Chemical Reaction Networks*. Physical Review X **16**, 041026 (2026). DOI: [10.1103/g875-ldn5](https://doi.org/10.1103/g875-ldn5). Relevant theory checked in [arXiv:2407.11498v4](https://arxiv.org/html/2407.11498v4), Sections III–IV; formal publication metadata checked separately.
2. W. Liebermeister. *Optimal metabolic states in cells*. Author manuscript, associated with bioRxiv [10.1101/483867](https://doi.org/10.1101/483867), author bibliography listing 2018/2022. [Author PDF](https://www.metabolic-economics.de/metabolic-economics/metabolic/pdf/cba_optimality_problems.pdf), Section 2, Boxes 2–3. The exact PDF-to-bioRxiv-version correspondence was not established.
3. M. P. Gerstl, S. Müller, G. Regensburger and J. Zanghellini. *Flux tope analysis: studying the coordination of reaction directions in metabolic networks*. Bioinformatics **35**(2), 266–273 (2019; online 2018). DOI: [10.1093/bioinformatics/bty550](https://doi.org/10.1093/bioinformatics/bty550). Publisher metadata and accessible indexed text checked; full publisher retrieval was restricted.
4. E. Noor et al. *The Protein Cost of Metabolic Fluxes: Prediction from Enzymatic Rate Laws and Cost Minimization*. PLOS Computational Biology **12**, e1005167 (2016). DOI: [10.1371/journal.pcbi.1005167](https://doi.org/10.1371/journal.pcbi.1005167). Full publisher text available; the fixed-direction log-concentration polytope is the relevant prior construction.
5. M. P. Gerstl et al. *Which sets of elementary flux modes form thermodynamically feasible flux distributions?* FEBS Journal (2016). DOI: [10.1111/febs.13702](https://doi.org/10.1111/febs.13702). Metadata and accessible abstract/indexed passages checked; a full-text access limitation remains.
