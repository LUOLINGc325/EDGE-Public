# Exact Safe Policy Exploration and Inefficient Equilibrium Selection in Scalar Linear–Quadratic Games

## Abstract

We study policy learning and equilibrium selection in scalar discrete-time linear–quadratic games with any finite number of players, strictly positive private costs, and a common discount factor. Cost-proportional independent Brownian exploration of the original private-cost gradient has a sharp safety threshold: the unmodified Itô diffusion remains in the finite-cost domain from every initial policy if and only if its noise parameter satisfies \(0\lt \tau\le1\). In that range it has the unique reversible invariant law \(Q^{-1-1/\tau}/Z_\tau\), where \(Q\) is an explicit proper ordinal potential, and every initial law converges to stationarity in total variation. Above the threshold each policy boundary is reachable with positive probability in finite physical time. The proof covers the critical noise, the unbounded policy directions, and extensions to common denominators with unequal boundary orders and to bounded polytopes with multiple constraint normals.

The invariant law need not select socially favorable equilibria. For every symmetric game with \(N\ge3\), a unique Maxwell parameter separates a globally selected equilibrium having the least aggregate private cost among all feedback Nash equilibria from selected equilibria having the greatest such cost. At the transition,
\[
\frac{a_M(N)^2}{N\sigma}=\log N+\log\log N+o(1),
\qquad
\frac{C_{\mathrm{high}}}{C_{\mathrm{low}}}\sim\log N,
\]
while the low equilibrium is asymptotically as efficient as centralized control. The efficiency separation persists on open heterogeneous parameter neighborhoods. At each fixed safe noise level the stationary law admits an exact weighted-product representation. Applying a classical continuous local heavy-tail theorem and proving the required event decomposition gives an explicit collective-control versus single-controller critical window, its mixture probability, and distributional social-cost amplification. The stationary small-noise and large-population limits do not commute.

The deterministic foundation is developed in full: exact best responses and a proper potential, finite equilibrium sets at all parameters, convergence of bounded-gap and randomly activated best responses and continuous learning, complete symmetric equilibrium and physical-stability classifications, and a sharp \(N+1\) heterogeneous attractor bound. The full quadratic/quartic/sextic classification yields exact local gradient exponents \(1/2,3/4,5/6\), sharp policy-distance rates, and optimal Nash-regret exponents. Every degenerate local minimum is the unique global minimum. An exact sextic example gives the globally normalized non-Gaussian policy law and its closed-loop and social-cost corrections. Established Langevin, analytic-splitting, and heavy-tail methods are explicitly attributed; no mixing-rate, joint population/noise approximation, or generic stochastic-gradient covariance model is asserted.

**Keywords:** linear–quadratic games; policy exploration; boundary safety; equilibrium selection; Maxwell transition; heavy-tail condensation; Łojasiewicz exponent.

# 1. Model, scope, and relation to prior work

## 1.1. The normalized game

Let $N\ge1$, $a\in\mathbb R$, $0\lt \gamma\le1$, and $\sigma_i>0$ for every $i\in\{1,\ldots,N\}$. The state and controls are scalar:

$$
x_{t+1}=a x_t+\sum_{i=1}^N u_{i,t},\qquad
\mathcal J_i=\sum_{t=0}^{\infty}\gamma^t(\sigma_i x_t^2+u_{i,t}^2).
$$

Player $i$ uses a stationary linear policy $u_{i,t}=k_i x_t$. Define

$$
r(k)=a+\sum_i k_i,\quad D(k)=1-\gamma r(k)^2,\quad
f_i(k_i)=\sigma_i+k_i^2,
$$

and the finite-cost domain

$$
\mathcal D=\{k\in\mathbb R^N:D(k)>0\}.
$$

For any nonzero initial state, the normalized value coefficient is

$$
J_i(k)=\mathcal J_i/x_0^2=\frac{f_i(k_i)}{D(k)},\qquad k\in\mathcal D.
\tag{1.1}
$$

Outside $\mathcal D$, the cost is infinite. We define an equilibrium using these normalized coefficients, equivalently by requiring the equilibrium inequalities for every initial state. The identically zero initial state alone cannot define the intended problem because it makes all deterministic costs zero.

A **feedback Nash equilibrium**, abbreviated FNE, is a profile at which every stationary linear unilateral deviation has at least the player's current cost. A unilateral choice that makes $r=0$ always has finite cost. Consequently every FNE lies in $\mathcal D$. Within that domain, each player optimizes over an open interval determined by the opponents. The domain is a joint strip, not a Cartesian product of fixed action sets.

We call a profile **plant stable** when $|r(k)|\lt 1$. This is stronger than finite discounted cost when $\gamma\lt 1$. Statements about learning within $\mathcal D$ will retain this distinction throughout.

The normalized model covers dynamics $x_{t+1}=a x_t+\sum_i b_i u_{i,t}$ with $b_i\ne0$ and positive weights $q_i,r_i^{\mathrm{cost}}$, after setting $v_i=b_i u_i$ and $\sigma_i=b_i^2q_i/r_i^{\mathrm{cost}}$. Multiplying player $i$'s objective by a positive constant does not change best responses. The positive diagonal learning gains allowed below also accommodate the corresponding rescaling of raw policy gradients.

The results concern stationary scalar feedback. They do not classify matrix-state games, games with zero or negative state costs, unequal discount factors, or nonstationary equilibrium families.

## 1.2. What is already known, and the remaining increment

Nortmann, Sassano, and Mylvaganam [R1] give a graphical square-root representation of scalar $N$-player FNE and derive existence, uniqueness in some regimes, and the large-$|a|$ count $2^N-1$. Our scalar equilibrium coordinate is their representation specialized to positive costs and a common discount. Salizzoni, Ouhamma, and Kamgarpour [R2] give a polynomial characterization and the three-equilibrium upper bound for two players. Neither representation nor that small-player bound is presented here as new.

Cavalagli, Bemporad, and Zanon [R3] study the discounted $N$-player model. Their symmetric multiplicity analysis uses a root-structure assumption: Assumption 4.2 in the institutional postprint, corresponding to Assumption 1 in the journal version. Our normalized-derivative argument supplies an all-$N$ shape theorem and counts distinct profiles at the exceptional parameter values. Their revised two-player paper, arXiv:2603.13122v3 [R4], already studies local simultaneous-best-response behavior and symmetric two-player formulas. Our general spectral formulas must be read as all-player extensions, not as the first local two-player analysis.

The author-hosted manuscript [R7] already uses an aggregate coordinate for general $N,p$, describes a stationary polynomial of degree at most four, and studies the exact three-player threshold. We attribute those methods and that threshold accordingly. Its explicit discussion of converse enumeration and two-root structure motivates the complete branch analysis here. A minimum-level criterion and a count of distinct feedback vectors are different objects at a double root or a coalescence; our counting conventions are stated explicitly, without inferring an error in another result from that difference alone.

The principal learning comparison is Salizzoni and Kamgarpour [R5], whose institutional record confirms a two-agent scalar gradient-convergence result. We do not claim the first scalar LQ learning-convergence theorem. The full text of [R5] was not obtainable for the literature comparison, so we cannot certify the absence there of a related potential argument. Hosseinirad et al. [R6] study finite-horizon exact-potential structure; that setting and notion differ from the infinite-horizon stationary-policy ordinal potential used here. Substantive publisher-indexed portions of [R6], but not its full PDF, were available.

The deterministic foundation established below is a unified arbitrary-$N$, arbitrary-positive-heterogeneity, full-domain convergence argument for several explicitly distinguished learning rules, with quantitative residual certificates, a complete all-parameter symmetric landscape, and a sharp heterogeneous attractor theorem including its degenerate boundaries. Engwerda's continuous-time branch analysis [R8, R9] and a different-model global learning result of Plank and Zhang [R10] are compared explicitly in Section 9. Source-access limitations prevent an exhaustive priority assertion. The arguments below are mathematical proofs; no completed machine-checked formalization is asserted.


## 1.3. Safe exploration, selection, and the contribution of this paper

The main question is whether a learning rule can explore the entire finite-cost policy domain safely and, if so, which equilibria its stationary distribution favors. We use the original private-cost drift and specify the exploration amplitude explicitly:
\[
 dk_i=-\lambda_i\partial_iJ_i(k)\,dt
       +\sqrt{2\tau\lambda_iJ_i(k)}\,dW_i,
 \qquad \lambda_i>0.
\]
This is policy-space exploration. It is not an assertion about the covariance of an arbitrary noisy policy-gradient estimator or about exogenous state noise in the plant. Theorems S1–S4 identify its exact invariant law, prove a necessary and sufficient boundary-safety criterion, and transfer that criterion beyond quadratic costs and beyond a single aggregate constraint. The global selection results G1–G9 then identify which equilibria that invariant law selects, quantify the associated welfare reversal, and compare population and noise limits. The local results A1–A6 supply sharp accuracy and learning exponents and a fully normalized sextic fluctuation law.

Stochastic selection in potential games has a substantial prior literature. Tatarenko [R11, R12] studies communication/payoff-based learning and continuous-action log-linear learning; Campbell [R15] develops Gibbsian potential-game descriptions. Geometry-dependent and state-dependent Langevin constructions are established in [R13, R14, R26]. In particular, Roberts and Stramer [R26] distinguish formal invariant densities from nonexplosion and analyze a noise-dependent nonexplosion condition in a tempered family. Our safety claim therefore concerns this specified raw private-cost diffusion, its singular finite-cost boundary, the critical equality case, and its unbounded policy directions. The formal zero-current substitution is not offered as a new stochastic method or as a sufficient safety proof.

Noise-assisted learning and selection/welfare separation also predate this paper. Delarue and Vasileiadis [R16] study exploration in linear–quadratic mean-field learning. Delarue and Foguen Tchuendom [R24] compare zero-common-noise, finite-player, and cost-minimizing selectors in a finite-horizon linear–quadratic mean-field game. Penna [R25] gives inefficiency results for noisy best responses, and Başar and Zhu [R18] study efficiency comparisons in differential games. The present distinction is the exact best-to-worst feedback-Nash reversal inside one scalar stationary-policy family, its unique transition level, its diverging efficiency ratio, and the two different iterated limits of its invariant policy law. We make no claim to the first example of inefficient noisy learning or of noise-based LQ equilibrium selection.

The probability mechanism behind the large-population stationary transition is likewise established. Mogul’skii’s nonlattice integro-local theorem [R19] supplies the fixed-window Gaussian-plus-large-jump estimate used here. Critical power-law condensation, logarithmic corrections, and Bernoulli mixture behavior appear in Armendáriz, Grosskinsky, and Loulakis [R21] and in Berger, Birkner, and Yuan [R22]; [R17, R23] give further conditional and large-jump results. Doney’s earlier local theorem [R20] is a lattice antecedent, not the directly invoked continuous result. We verify the continuous hypotheses, extend the estimate to the smooth bounded closed-loop weight, and prove the specific event decomposition and conditional welfare statements needed by the policy model. The asymptotic theorem is used with a fixed one-variable law, equivalently fixed \(q=1+1/\tau\).

Sections 2–9 establish the deterministic game geometry and learning foundation. Sections 10–11 prove exact stochastic safety in the scalar domain and its multiple-constraint extension. Section 12 develops global selection, efficiency, and the stationary population limit. Section 13 gives the exact local exponents and the global sextic law. The final section distinguishes the proved limits from unproved mixing, discretization, and simultaneous-parameter conclusions. Throughout,
\[
 C(k)=\sum_{i=1}^N J_i(k)
\]
denotes the normalized sum of private discounted costs. Other welfare objectives need not have the same ordering.

# 2. Exact best responses, a proper potential, and finite equilibrium sets

We first establish the common structure used by every learning theorem.

**Theorem T1 (global scalar structure).** For every parameter tuple in Section 1, each unilateral finite-cost problem has a unique smooth exact best response. The function

$$
Q(k)=\frac{\prod_i f_i(k_i)}{D(k)}
\tag{2.1}
$$

is an ordinal potential for the original value coefficients, and $P=\log Q$ is an exact potential for their logarithms. Every sublevel of $Q$ is a compact subset of $\mathcal D$. The set of FNE is nonempty and finite, including repeated-cost and degenerate parameter values. Moreover, exact one-coordinate updates satisfy the square identity and uniform decrease bound (2.6) below.

## 2.1. Coordinate optimization

Fix player $i$ and opponents, and put $s=a+\sum_{j\ne i}k_j$. The coordinate problem is

$$
j_i(z;s)=\frac{\sigma_i+z^2}{1-\gamma(s+z)^2},\qquad
z\in I_s=(-s-\gamma^{-1/2},-s+\gamma^{-1/2}).
$$

For $q=\sqrt\gamma(s+z)$, $\theta=\sqrt\gamma s$, define

$$
A_s=\frac{(1-\theta)^2+\gamma\sigma_i}{2},\qquad
B_s=\frac{(1+\theta)^2+\gamma\sigma_i}{2}.
$$

Both coefficients are positive, and direct combination of fractions gives

$$
j_i(z;s)=\gamma^{-1}\left(\frac{A_s}{1-q}+\frac{B_s}{1+q}-1\right).
$$

The value tends to infinity at both endpoints of $I_s$. Differentiating twice gives

$$
\partial_z^2j_i(z;s)
=2\left(\frac{A_s}{(1-q)^3}+\frac{B_s}{(1+q)^3}\right)
\ge2\gamma\sigma_i>0.
\tag{2.2}
$$

The inequality uses $A_s,B_s\ge\gamma\sigma_i/2$ and
$(1-q)^{-3}+(1+q)^{-3}\ge2$. The coordinate problem therefore has exactly one minimizer, lying in its interior.

For an explicit formula, let

$$
A_i(s)=1+\gamma\sigma_i+\gamma s^2,\qquad
\Delta_i(s)=A_i(s)^2-4\gamma s^2.
$$

Since $A_i(s)>2\sqrt\gamma|s|$, the discriminant and the following denominator are strictly positive. The unique best response is

$$
b_i(s)=\frac{2s}{A_i(s)+\sqrt{\Delta_i(s)}}-s.
\tag{2.3}
$$

To verify it, write $u=s+b_i(s)$. The first-order condition is equivalent to
$\gamma s u^2-A_i(s)u+s=0$. Formula (2.3) satisfies this equation, including $s=0$, and $|u|\lt \gamma^{-1/2}$ follows from its denominator. Uniqueness proves the claim. The formula also shows that $b_i$ is smooth on the whole real line.

At any feasible profile, coordinate stationarity is

$$
k_iD(k)+\gamma r(k)f_i(k_i)=0.
\tag{2.4}
$$

By strict coordinate convexity, these equations characterize FNE exactly.

## 2.2. Exact improvement and compactness

Fix $s$, let $b=b_i(s)$, $v=j_i(b;s)$, and $D_s(z)=1-\gamma(s+z)^2$. The quadratic polynomial
$\sigma_i+z^2-vD_s(z)$ vanishes at $b$ together with its derivative. Its leading coefficient is $1+\gamma v$. Hence

$$
j_i(z;s)-j_i(b;s)
=\frac{1+\gamma v}{D_s(z)}(z-b)^2.
\tag{2.5}
$$

For a unilateral update, $C_{-i}(k)=\prod_{j\ne i}f_j(k_j)$ is fixed and positive. Therefore $\Delta Q=C_{-i}\Delta J_i$, and $\Delta P=\Delta\log J_i$. This proves the stated potential properties. The factor $C_{-i}$ depends on the opponents, so the original costs should not be called an exact-potential game on this basis.

Let

$$
S=\prod_i\sigma_i,\qquad
c_* =\min_i\frac{S}{\sigma_i}(1+\gamma\sigma_i)
=S\left(\gamma+\frac1{\sigma_{\max}}\right)>0.
$$

If $T_i k$ replaces coordinate $i$ by (2.3), then $T_i k\in\mathcal D$, and (2.5) gives

$$
Q(k)-Q(T_i k)
=\frac{C_{-i}(k)[1+\gamma J_i(T_i k)]}{D(k)}
   |(T_i k)_i-k_i|^2
\ge c_*\|T_i k-k\|^2.
\tag{2.6}
$$

Here $D(k)\le1$, $J_i(T_i k)\ge\sigma_i$, and $C_{-i}\ge S/\sigma_i$. All denominators are positive. The weaker constant $\gamma S$ is also valid, but we retain $c_*$.

For any nonempty sublevel $K_M=\{k\in\mathcal D:Q(k)\le M\}$, we have $Q\ge S$ and

$$
D(k)\ge\frac{S}{M}>0,\qquad
f_i(k_i)\le\frac{M\sigma_i}{S}.
\tag{2.7}
$$

These inequalities bound every coordinate, including directions with cancellation in their sum, and separate the sublevel from the boundary of $\mathcal D$. A convergent sequence in $K_M$ has a limit satisfying the same strict-domain lower bound; continuity then preserves $Q\le M$. Thus $K_M$ is compact in the ambient Euclidean space and is contained in $\mathcal D$.

A finite-cost profile exists, for example by choosing one player to make $r=0$. Minimize $Q$ on its nonempty compact sublevel. An improving unilateral deviation at a minimizer would decrease $Q$, contradicting minimality. This proves equilibrium existence.

## 2.3. A finite set at every parameter value

If $r=0$ at a stationary profile, (2.4) gives all $k_i=0$, hence $a=0$. If $r>0$, every $k_i\lt 0$ and $a=r-\sum_i k_i>0$. The opposite signs hold when $r\lt 0$. It follows that $a=0$ has only the zero equilibrium, while a nonzero $a$ and its equilibrium closed loop have the same sign.

Reflection reduces the remaining argument to $a>0$. Put

$$
z=\frac{1-\gamma r^2}{2\gamma r}>0.
$$

Equation (2.4) is equivalent to

$$
k_i=-z-\varepsilon_i\sqrt{z^2-\sigma_i},\qquad
\varepsilon_i\in\{-1,1\},\qquad
z\ge z_0:=\sqrt{\max_i\sigma_i}.
$$

The closed loop is $r=\sqrt{z^2+\gamma^{-1}}-z$, and its aggregate equation is

$$
a=(N-1)z+\sqrt{z^2+\gamma^{-1}}
       +\sum_i\varepsilon_i\sqrt{z^2-\sigma_i}.
\tag{2.8}
$$

Conversely, every solution with the stated joint domain reconstructs an FNE. Each policy is real and negative; $r$ is positive and strictly below $\gamma^{-1/2}$; and (2.4) holds. Cancellation of aggregate radicals cannot enlarge this joint domain. Formula (2.8) is attributable background from [R1, R3].

For completeness, finiteness follows by a direct algebraic certificate that does not assume generic parameters. Introduce formal independent variables $Y_0,\ldots,Y_N$, and multiply

$$
\prod_{\eta\in\{-1,1\},\,\varepsilon\in\{-1,1\}^N}
\left((N-1)Z-a+\eta Y_0+\sum_i\varepsilon_iY_i\right).
$$

This polynomial is invariant under each individual sign reversal $Y_i\mapsto-Y_i$. Every monomial therefore has even degree in every $Y_i$. Substitute
$Y_0^2=Z^2+\gamma^{-1}$ and $Y_i^2=Z^2-\sigma_i$. The result is a real polynomial $H(Z)$, including when some costs coincide.

It is not identically zero. At sufficiently large positive $z$, each real conjugate factor has expansion

$$
\left(N-1+\eta+\sum_i\varepsilon_i\right)z-a+O(z^{-1}).
$$

A nonzero linear coefficient makes the factor eventually nonzero. A zero coefficient makes it tend to $-a\ne0$. Their finite product is eventually nonzero. Every solution of (2.8) is a real root of $H$; hence there are finitely many possible $z$ and finitely many policy profiles. Repeated polynomial roots and coincident branch labels do not change that conclusion. The degree bound $\deg H\le2^{N+1}$ is merely a convenient finite bound, not a sharp heterogeneous equilibrium-count claim. This completes the proof of T1.

# 3. Global learning with explicit residual certificates

Write

$$
R_i(k)=b_i\left(a+\sum_{j\ne i}k_j\right)-k_i,
\qquad G_i(k)=\partial_{k_i}J_i(k).
$$

Both vanish simultaneously exactly at FNE. Fix $k^0\in\mathcal D$ and $M=Q(k^0)$. All constants below are finite for the stated positive-cost parameters.

## 3.1. Sequential activation with bounded gaps

**Theorem T2 (deterministic full-sequence convergence).** Let $i_t$ be any activation sequence for which every player appears in every $B$ consecutive activations, for some finite integer $B$. Update only player $i_t$ to its exact best response. Then the entire sequence converges to one FNE. With

$$
L_i=\sqrt{1+\frac1{\gamma\sigma_i}},\qquad
\Lambda=\sum_i L_i^2,
$$

the following explicit bound holds for every integer $T\ge1$:

$$
\min_{0\le t\lt T}\|R(k^t)\|^2
\le \frac{B^2\Lambda(M-S)}{c_*T}.
\tag{3.1}
$$

A fixed cyclic order is the case $B=N$. Bound (3.1) concerns a best residual among the first $T$ profiles, not a last-iterate distance to a chosen equilibrium.

**Proof.** By (2.6), all iterates stay in $K_M$ and

$$
\sum_{t=0}^{\infty}\|k^{t+1}-k^t\|^2
\le\frac{M-S}{c_*}.
\tag{3.2}
$$

Thus each step tends to zero. If $k^{t_\ell}\to\bar k$, each player $j$ updates at some $u_\ell\in[t_\ell,t_\ell+B-1]$. At most $B$ vanishing steps separate those profiles, so both $k^{u_\ell}$ and $k^{u_\ell+1}$ tend to $\bar k$. Continuity of $b_j$ makes $R_j(\bar k)=0$. Every cluster point is an FNE.

There are finitely many FNE by T1. Choose disjoint small balls around that finite set. Eventually every iterate lies in their union, since otherwise compactness would supply a non-FNE cluster point. Eventually the step lengths are shorter than the positive separation between the balls. The sequence can then never change balls. Repeating with smaller radii proves convergence to a single FNE. This supplies the full-sequence step that does not follow from square summability alone.

To prove the residual estimate, first bound the scalar best-response derivative. At its optimum let $u=s+b_i(s)$. When $s\ne0$, stationarity gives opposite signs for $u$ and $b_i(s)$ and

$$
\frac{1-\gamma u^2}{\gamma|u|}
=|b_i(s)|+\frac{\sigma_i}{|b_i(s)|}\ge2\sqrt{\sigma_i}.
$$

Hence $|u|\le U_i=\sqrt{\sigma_i+\gamma^{-1}}-\sqrt{\sigma_i}$. Implicit differentiation of the coordinate first-order equation gives

$$
|b_i'(s)|
=\frac{|b_i(s)|(1+\gamma u^2)}
 {(1-\gamma u^2)(|u|+|b_i(s)|)}
\le\frac{1+\gamma U_i^2}{1-\gamma U_i^2}
=L_i.
$$

At $s=0$ the derivative is $-\gamma\sigma_i/(1+\gamma\sigma_i)$, and the same bound holds. Thus $b_i$ is globally $L_i$-Lipschitz.

Let $d_v=\|k^{v+1}-k^v\|$, and let $u$ be the first activation of player $i$ at or after $t$. It is at most $t+B-1$. Before that activation coordinate $i$ does not change. The Lipschitz estimate therefore gives

$$
|R_i(k^t)|\le d_u+L_i\sum_{v=t}^{u-1}d_v
\le L_i\sum_{v=t}^{t+B-1}d_v.
$$

By Cauchy--Schwarz and summing in $i$,

$$
\|R(k^t)\|^2\le B\Lambda\sum_{v=t}^{t+B-1}d_v^2.
$$

When this is summed for $0\le t\lt T$, each squared step is counted at most $B$ times. Applying (3.2) proves (3.1). The constants are conservative; no optimal dependence on $N$ or $B$ is asserted. $\square$

## 3.2. Independent random activation

**Theorem T3 (almost-sure convergence and expected residual).** Suppose at each step exactly one player is drawn independently with probabilities $p_i>0$. The sequential exact-best-response iterates converge almost surely to an FNE. If $p_{\min}=\min_i p_i$, then

$$
\min_{0\le t\lt T}\mathbb E\|R(k^t)\|^2
\le\frac{M-S}{c_*p_{\min}T}.
\tag{3.3}
$$

**Proof.** Let $\mathcal F_t$ contain the history up to $k^t$. Conditional on it, (2.6) implies

$$
\mathbb E[Q(k^t)-Q(k^{t+1})\mid\mathcal F_t]
\ge c_*\sum_i p_iR_i(k^t)^2
\ge c_*p_{\min}\|R(k^t)\|^2.
$$

Take expectations, telescope, and use $Q\ge S$. This proves (3.3) and, on letting $T\to\infty$, gives

$$
\mathbb E\sum_{t=0}^{\infty}\|R(k^t)\|^2
\le\frac{M-S}{c_*p_{\min}}\lt \infty.
$$

The nonnegative series is finite almost surely. On that probability-one event all residuals tend to zero, all cluster points in $K_M$ are FNE, and the actual one-coordinate steps tend to zero. The finite-cluster argument used in T2 proves almost-sure full-sequence convergence. The bound is a minimum of expectations; it is not a last-iterate guarantee. $\square$

The proof also applies to history-dependent activation whose conditional probabilities are uniformly bounded below by a positive constant. The stated theorem needs only independent activation. Deterministic activation merely infinitely often, with no bounded gaps, is not asserted by T2.

## 3.3. Continuous raw gradients and continuous best responses

**Theorem T4 (global continuous trajectories).** Let $\lambda_i>0$ be fixed. Each of the following two systems has a unique solution for every $t\ge0$ from every $k^0\in\mathcal D$, remains in $K_M$, and converges as a full trajectory to one FNE:

$$
\dot k_i=-\lambda_iG_i(k)
\quad\text{and}\quad
\dot k_i=\lambda_iR_i(k).
\tag{3.4}
$$

The first includes raw simultaneous policy-gradient flow; the second is continuous best-response relaxation. Set

$$
c_G=\min_i\lambda_iS/\sigma_i,\qquad
\lambda_{\min}=\min_i\lambda_i.
$$

For every $T>0$, the gradient flow satisfies

$$
\min_{0\le t\le T}\|G(k(t))\|^2\le\frac{M-S}{c_GT},\qquad
\min_{0\le t\le T}\|R(k(t))\|^2
\le\frac{M-S}{4\gamma^2\sigma_{\min}^2c_GT}.
\tag{3.5}
$$

For continuous best-response relaxation,

$$
\min_{0\le t\le T}\|R(k(t))\|^2
\le\frac{M-S}{2\gamma S\lambda_{\min}T}.
\tag{3.6}
$$

**Proof.** Coordinate differentiation of $Q=C_{-i}J_i$ gives $\partial_iQ=C_{-i}G_i$. Along the raw-gradient flow,

$$
\dot Q=-\sum_i\lambda_iC_{-i}G_i^2
\le-c_G\|G\|^2.
\tag{3.7}
$$

Along the best-response flow, strong coordinate convexity (2.2) and the zero derivative at the best response give
$G_i(k)(k_i-b_i)\ge2\gamma\sigma_i|R_i(k)|^2$. Thus

$$
\dot Q=\sum_i\lambda_i C_{-i}G_iR_i
\le-2\gamma S\lambda_{\min}\|R\|^2.
\tag{3.8}
$$

Both vector fields are smooth on $\mathcal D$. A local solution cannot leave $K_M$, by the appropriate decrease identity. That compact set is uniformly separated from the domain boundary. The vector field is bounded and Lipschitz on a neighborhood of it, so a solution approaching a finite maximal time has a limit there and can be extended by local existence. Hence the maximal time is infinite.

Integrating (3.7) or (3.8) bounds the integral of the corresponding squared residual. On $K_M$, the residual, its derivative, and the vector field are bounded. Its squared norm along a trajectory consequently has bounded derivative and is uniformly continuous. A nonnegative uniformly continuous function with finite integral tends to zero: otherwise fixed-height peaks would have uniformly positive widths and force an infinite integral. Thus the relevant residual tends to zero. Coordinate strict convexity identifies its zeros with FNE.

The omega-limit set is nonempty and compact. It is connected because it is the intersection of the nested compact connected closures of continuous tail trajectories. It is contained in the finite FNE set, and hence consists of one point. Compactness then implies convergence of the entire trajectory to that point.

Time averaging proves the first inequality in (3.5) and (3.6). Finally (2.2), integrated between $k_i$ and its best response, gives $|G_i(k)|\ge2\gamma\sigma_i|R_i(k)|$. The second inequality in (3.5) follows. $\square$

These theorems do not claim convergence to a social optimum, equal attraction basins, a sharp global rate to a specific equilibrium, or convergence of arbitrary fixed-step discrete gradient descent. Degenerate equilibria are included in the convergence statements because finiteness, rather than hyperbolicity, closes the argument.


## 3.4. Synchronous raw gradients with common backtracking

The following deterministic extension uses the same potential structure and finite equilibrium set. It is separate from the simultaneous best-response iteration analyzed in Section 7.

**Proposition T11 (synchronous policy gradients with Armijo backtracking).** Let \(G_i(k)=\partial_iJ_i(k)\), choose \(0\lt \beta,\vartheta\lt 1\), and start at any \(k^0\in\mathcal D\). At each nonstationary iterate, start with \(s=1\), repeatedly multiply \(s\) by \(\beta\), and accept the first step for which \(k-sG(k)\in\mathcal D\) and
\[
 P(k-sG(k))\le P(k)-\vartheta s\langle\nabla P(k),G(k)\rangle.
 \tag{3.19}
\]
Set \(k^{n+1}=k^n-s_nG(k^n)\); stop if \(G(k^n)=0\). The entire sequence converges to a finite-cost feedback Nash equilibrium, and
\[
 \min_{0\le n\lt T}\|G(k^n)\|^2=O(T^{-1}).
 \tag{3.20}
\]

**Proof.** On the compact initial potential sublevel \(K\Subset\mathcal D\), the identity \(G_i=J_i\partial_iP\) gives \(0\lt m\le J_i\le M\lt \infty\) and
\[
 \|G\|^2\le M\langle\nabla P,G\rangle.
\]
Choose a closed neighborhood of \(K\) inside \(\mathcal D\) on which \(\|\nabla^2P\|\le L\). Boundedness of \(G\) on \(K\) gives a uniform \(s_0>0\) such that the full segment \(k-sG(k)\) stays in that neighborhood for \(0\le s\le s_0\). The descent lemma shows that every positive step below
\[
 \min\left\{s_0,\frac{2(1-\vartheta)}{M(L+1)}\right\}
\]
is acceptable. The backtracking steps therefore have a common positive lower bound \(s_*\), and the iterates remain in \(K\). Summing (3.19) gives
\[
 \sum_{n=0}^{\infty}\|G(k^n)\|^2
 \le\frac{M\,[P(k^0)-\min_KP]}{\vartheta s_*}\lt \infty.
\]
This proves (3.20), \(G(k^n)\to0\), and \(\|k^{n+1}-k^n\|\to0\). Every accumulation point is an equilibrium by coordinate strict convexity, and T1 makes their set finite. If two distinct accumulation points existed, infinitely many passages between disjoint small neighborhoods of those finitely many points would yield an additional accumulation point outside the neighborhoods, contradicting the characterization. Hence the full sequence converges. \(\square\)

This rule requires evaluation of the common potential to select the common step. The proposition gives no guarantee for an arbitrary fixed large step or independent private backtracking tests.

# 4. Complete symmetric equilibrium geometry

Assume from now on $N\ge2$ and $\sigma_i=\sigma>0$. Negative $a$ is handled by negating every policy, and $a=0$ has the unique zero equilibrium. We therefore use $a>0$ and write

$$
c=\frac1{\gamma\sigma},\qquad A=\frac{a}{\sqrt\sigma},\qquad
A_0=N-1+\sqrt{1+c}.
$$

For $t\ge0$ define

$$
H(t)=\sqrt\sigma e^t,\quad L(t)=\sqrt\sigma e^{-t},\quad
r(t)=\sqrt{\sigma\cosh^2t+\gamma^{-1}}-\sqrt\sigma\cosh t,
$$

and, for $0\le m\le N$,

$$
F_m(t)=(N-1)\cosh t+\sqrt{\cosh^2t+c}+(2m-N)\sinh t.
\tag{4.1}
$$

**Theorem T5 (complete symmetric enumeration).** All FNE are obtained by solving $A=F_m(t)$ and assigning $m$ players policy $-H(t)$ and the others policy $-L(t)$. For $1\le m\lt N/2$, there is a unique strict minimum at $t_m>0$; let $A_m=F_m(t_m)$. These thresholds satisfy

$$
0\lt A_1\lt \cdots\lt A_{\lfloor(N-1)/2\rfloor}\lt A_0.
$$

The number of distinct feedback vectors is

$$
\begin{cases}
1+\displaystyle\sum_{m=1}^{\lfloor(N-1)/2\rfloor}
\binom Nm\bigl(\mathbf1_{\{A=A_m\}}+2\mathbf1_{\{A>A_m\}}\bigr),
&0\lt A\lt A_0,\\[3pt]
1+\displaystyle\sum_{m=1}^{\lfloor(N-1)/2\rfloor}\binom Nm,
&A=A_0,\\[3pt]
2^N-1,&A>A_0.
\end{cases}
\tag{4.2}
$$

Empty sums are zero. In particular, for $N=2$ the count is one through $A=A_0$ and three above it. For odd $N\ge3$, the maximal count $2^N-1$ holds exactly on $A_{(N-1)/2}\lt A\lt A_0$ and $A>A_0$; both exceptional endpoints are excluded. For even $N$ it holds exactly when $A>A_0$.

**Proof.** In (2.8) set $z=\sqrt\sigma\cosh t$. The two quadratic roots become $-H(t)$ and $-L(t)$. Their aggregate equation is (4.1). Conversely the reconstruction in T1 proves every resulting profile is an FNE. The equivalent identity

$$
\sqrt\sigma F_m(t)=r(t)+mH(t)+(N-m)L(t)
\tag{4.3}
$$

shows all branch values are positive.

The shape follows from a single derivative calculation:

$$
\frac{F_m'(t)}{\cosh t}=G(t)+2m-N,
\quad
G(t)=(N-1)\tanh t+\frac{\sinh t}{\sqrt{\cosh^2t+c}},
$$

$$
G'(t)=\frac{N-1}{\cosh^2t}
+\frac{(1+c)\cosh t}{(\cosh^2t+c)^{3/2}}>0,
\quad G(0)=0,\quad\lim_{t\to\infty}G(t)=N.
\tag{4.4}
$$

Thus $F_0$ strictly decreases from $A_0$ to zero, and $F_N$ strictly increases from $A_0$ to infinity. They form the two halves of one unique symmetric equilibrium. For $1\le m\lt N/2$, equation $G(t)=N-2m$ has one positive solution $t_m$. The branch strictly decreases before it and strictly increases after it, with
$F_m''(t_m)=\cosh(t_m)G'(t_m)>0$. For $N/2\le m\le N-1$, the branch strictly increases on $(0,\infty)$. At even $N$ and $m=N/2$, only its endpoint derivative is zero.

All mixed branches tend to infinity, by (4.3). The minima lie below $A_0$. Whenever both indices exist,
$F_{m+1}(t)=F_m(t)+2\sinh t$. Evaluating at $t_{m+1}>0$ gives
$A_{m+1}>F_m(t_{m+1})\ge A_m$, proving their strict order.

For $t>0$, the high and low values are distinct. Every mixed root then yields exactly $\binom Nm$ profiles, and different $t,m$ or high-player subsets cannot yield the same vector. At $t=0$, every branch label represents the single symmetric vector $(-\sqrt\sigma,\ldots,-\sqrt\sigma)$. Below $A_0$, each mixed branch with $m\lt N/2$ has zero, one, or two positive roots according as $A$ is below, at, or above its minimum. At $A_0$ it has one positive root in addition to the common endpoint; all other mixed labels have only that endpoint. Above $A_0$, every mixed branch has one positive root. This proves (4.2). Summing binomial coefficients gives the final maximal-count assertions. $\square$

The proof resolves distinct-profile counts at folds and coalescence; roots with algebraic multiplicity would give different quantities. The large-parameter count itself is already known from [R1].

For computation, put $y=\tanh t_m$, $n=N-1$, and $b=N-2m$. The critical equation is

$$
ny+\frac{y}{\sqrt{1+c(1-y^2)}}=b,
\qquad 0\lt y\lt b/n\lt 1.
$$

Equivalently, it is the unique admissible root of

$$
(b-ny)^2(1+c-cy^2)-y^2=0,
\tag{4.5}
$$

with the displayed interval and positive unsquared right-hand condition. Monotonicity supplies certified isolation. Aggregate coordinates and a general quartic stationarity reduction already appear in [R7]; (4.5) is a computational consequence of the shape theorem, not an independent novelty claim.

# 5. Exact physical-stability filtering

The learning theorems operate on finite discounted cost. We now count exactly which symmetric equilibria also stabilize the original plant.

**Theorem T6 (all stability boundaries).** Let

$$
C=\frac{\gamma^{-1}-1}{2\sqrt\sigma},\qquad
\tau=\operatorname{arcosh}(\max\{1,C\}).
$$

A branch equilibrium is plant stable exactly when $\cosh t>C$. If $C\lt 1$, every finite-cost equilibrium is plant stable. If $C=1$, precisely the common $t=0$ profile is excluded. If $C>1$, precisely the roots with $t>\tau$ are stable.

More explicitly, for $1\le m\lt N/2$ define

$$
\begin{aligned}
R_m^{\mathrm{st}}(A)={}&
\mathbf1_{\{\tau\lt t_m,\ A_m\lt A\lt F_m(\tau)\}}\\
&+\mathbf1_{\{\tau\lt t_m,\ A=A_m\}}\\
&+\mathbf1_{\{A>F_m(\max\{\tau,t_m\})\}}.
\end{aligned}
\tag{5.1}
$$

For $N/2\le m\le N-1$, set
$R_m^{\mathrm{st}}(A)=\mathbf1_{\{A>F_m(\tau)\}}$.
The exact number of plant-stable mixed profiles is

$$
\sum_{m=1}^{N-1}\binom Nm R_m^{\mathrm{st}}(A).
\tag{5.2}
$$

Add the unique symmetric equilibrium whenever $C\lt 1$. For $C\ge1$, add it exactly when

$$
0\lt A\lt F_0(\tau)\quad\text{or}\quad A>F_N(\tau).
\tag{5.3}
$$

For $a=0$, the unique zero equilibrium is always plant stable.

**Proof.** The positive closed loop solves $r^2+2\sqrt\sigma\cosh(t)r=\gamma^{-1}$. As its left-hand side is strictly increasing for $r\ge0$, $r\lt 1$ is equivalent to $1+2\sqrt\sigma\cosh t>\gamma^{-1}$. This proves the root test.

Mixed profiles have $t>0$. Their stable domain is therefore $t>\tau$, including when $C\lt 1$ and $\tau=0$. For a branch with a positive minimum, its decreasing interval contributes one stable root exactly when $\tau\lt t_m$ and $A_m\lt A\lt F_m(\tau)$. Its minimum contributes once exactly when $\tau\lt t_m$ and $A=A_m$. Its increasing open interval after $\max\{\tau,t_m\}$ contributes once exactly when $A>F_m(\max\{\tau,t_m\})$. These are (5.1). A monotone mixed branch contributes once exactly when $A>F_m(\tau)$. The strict inequalities exclude both marginal $r=1$ roots and the common endpoint from the mixed count.

The symmetric equilibrium is on $F_0$ below $A_0$, on $F_N$ above it, and at $t=0$ at equality. Their strict monotonicities give (5.3), with the stated automatic-stability exception when $C\lt 1$. $\square$

For $C\ge1$, the stability boundaries can also be written using the two positive roots $H_\tau,L_\tau$ of

$$
x^2-(\gamma^{-1}-1)x+\sigma=0.
$$

Since the boundary closed loop is one, the branch-$m$ boundary is
$a=1+mH_\tau+(N-m)L_\tau$. Repeated roots at $C=1$ are included. These explicit thresholds show why global convergence to a finite-cost FNE need not imply convergence to a plant-stabilizing controller.

# 6. The potential landscape and all degenerate boundaries

The function $P=\log Q$ has exactly the same local minima as $Q$. Its Hessian on the entire feasible strip is

$$
\nabla^2P=\operatorname{diag}(\alpha_i)+\beta\mathbf1\mathbf1^T,
\quad
\alpha_i=\frac{2(\sigma_i-k_i^2)}{(\sigma_i+k_i^2)^2},
\quad
\beta=\frac{2\gamma(1+\gamma r^2)}{(1-\gamma r^2)^2}>0.
\tag{6.1}
$$

At a FNE each diagonal Hessian entry is positive, since it is $\partial_i^2J_i/J_i$ there and (2.2) applies.

**Theorem T7 (complete symmetric landscape).** For $t>0$, a mixed branch with $m$ high-control players has exactly

$$
m-1+\mathbf1_{\{F_m'(t)\lt 0\}}
\tag{6.2}
$$

negative Hessian eigenvalues when $F_m'(t)\ne0$. At a fold it has $m-1$ negative eigenvalues, one zero eigenvalue, and all other eigenvalues positive. The only nondegenerate mixed local minima are the $m=1$ increasing-branch equilibria. The all-low symmetric equilibrium is a strict local minimum; the all-high symmetric equilibrium has $N-1$ negative directions.

Every positive-$t$ fold fails to be a local minimum. At the common endpoint $a_0=\sqrt\sigma A_0$, the symmetric profile fails to be a local minimum when $N\ge3$, but is a strict global minimum when $N=2$.

For $N\ge3$, let $a_1=\sqrt\sigma A_1$. The exact number of local potential minima is

$$
\begin{cases}
1,&0\le |a|\le a_1,\\
N+1,&a_1\lt |a|\lt a_0,\\
N,&|a|\ge a_0.
\end{cases}
\tag{6.3}
$$

For $N=2$ it is one for $|a|\le a_0$ and two above $a_0$. These are finite-cost learning-landscape counts; plant stability must separately be checked by T6.

## 6.1. Inertia from the response matrix

Let $\mathcal B(k)$ denote the simultaneous vector of coordinate best responses, and $M_B$ its Jacobian at a FNE. Differentiating the first-order condition $\partial_iP=0$ along a best response gives

$$
M_B-I=-D_H^{-1}\nabla^2P,
\qquad D_H=\operatorname{diag}((\nabla^2P)_{ii})>0.
\tag{6.4}
$$

The matrix on the right is similar to a symmetric matrix congruent to $-\nabla^2P$. Thus the continuous response linearization has the opposite inertia to the Hessian.

For $a>0$ set

$$
s_i=\frac{(-k_i)(1+\gamma r^2)}{(1-\gamma r^2)(r-k_i)}>0.
$$

Direct implicit differentiation of the coordinate optimality equation gives zero diagonal and off-diagonal entries $-s_i$ in $M_B$. Therefore

$$
M_B=\operatorname{diag}(s)-s\mathbf1^T
\sim \operatorname{diag}(s)-\sqrt s\sqrt s^T.
\tag{6.5}
$$

For a symmetric mixed profile write $l=N-m$ and

$$
s_H=\frac{H(1+\gamma r^2)}{(1-\gamma r^2)(r+H)},\qquad
s_L=\frac{L(1+\gamma r^2)}{(1-\gamma r^2)(r+L)}.
$$

The identity $H+L=(1-\gamma r^2)/(\gamma r)$ yields

$$
1-s_H=\frac{r(L-H)}{(H+L)(r+H)}\lt 0,\qquad
1-s_L=\frac{r(H-L)}{(H+L)(r+L)}>0.
$$

Thus $s_H>1$ and $0\lt s_L\lt 1$. The eigenvalues of $M_B$ are $s_H$ with multiplicity $m-1$, $s_L$ with multiplicity $l-1$, and the eigenvalues of

$$
\begin{pmatrix}
-(m-1)s_H&-ls_H\\
-ms_L&-(l-1)s_L
\end{pmatrix}.
$$

The latter have opposite signs because their determinant is $-(N-1)s_Hs_L$. Put

$$
T_m=(m-1)s_H+(l-1)s_L,\qquad
\lambda_\pm=\frac{-T_m\pm\sqrt{T_m^2+4(N-1)s_Hs_L}}2.
\tag{6.6}
$$

In particular $\lambda_-\lt 0\lt \lambda_+$. To locate $\lambda_+$ relative to one, set $S_t=r+(H+L)/2$. Direct differentiation of (4.3), using $r'= -r(H-L)/(2S_t)$, gives

$$
\frac{d}{dt}(\sqrt\sigma F_m)
=mH-lL-\frac{r(H-L)}{2S_t}.
$$

The determinant lemma, or direct substitution of the displayed formulas for $1-s_H$ and $1-s_L$, now yields

$$
(1-\lambda_+)(1-\lambda_-)
=\frac{2S_t r(H-L)}{(H+L)^2(r+H)(r+L)}
\frac{d}{dt}(\sqrt\sigma F_m).
\tag{6.7}
$$

For clarity, the determinant-lemma calculation uses

$$
1+\frac{m s_H}{1-s_H}+\frac{l s_L}{1-s_L}
=-\frac{2S_t}{r(H-L)}\frac{d}{dt}(\sqrt\sigma F_m),
$$

and multiplies by $(1-s_H)(1-s_L)$; the product equals the left side of (6.7). Every prefactor in (6.7) is positive. It follows that $\lambda_+\lt 1$ on an increasing branch, $\lambda_+=1$ at a fold, and $\lambda_+>1$ on a decreasing branch. Equations (6.4)--(6.6) prove the stated inertia.

For a symmetric unmixed profile, the BR eigenvalues are $s$ with multiplicity $N-1$ and $-(N-1)s$ once. The all-low half has $s\lt 1$, and the all-high half has $s>1$. This proves their inertia. At $a=0$, (6.1) is positive definite directly.

The rank-one Hessian has an additional heterogeneous implication: if two coordinates satisfy $|k_i|>\sqrt{\sigma_i}$, a perturbation supported on those two coordinates with sum zero has strictly negative Hessian quadratic form. Thus no local minimum can have two strictly high-control players even in the heterogeneous game. Threshold coordinates with equality require separate analysis and are not covered by that short argument.

## 6.2. The folds are not minima

Only the $m=1$ fold needs a higher-order argument, because folds with $m\ge2$ already have a negative direction. Fix a high-player subset and regard $k(t)$ and $a(t)=\sqrt\sigma F_m(t)$ as an equilibrium curve. Let $g(k,a)=\nabla_kP(k,a)$. Along this curve $g(k(t),a(t))=0$. At a fold, $a'=0$, so $\nabla_k^2P\,k'=0$.

Differentiate once more and take the inner product with $k'$. The Hessian term vanishes, as do all terms containing $a'$. Since $\partial_ag=\beta\mathbf1$, we obtain

$$
D_k^3P[k',k',k']=-\beta\left(\sum_i k_i'\right)a''.
\tag{6.8}
$$

At the fold $a''>0$ by (4.4). Also
$\sum_i k_i'=-mH+lL=-r(H-L)/(2S_t)\lt 0$, using $a'=0$ in the derivative formula preceding (6.7). The cubic directional derivative (6.8) is therefore strictly positive. Along positive and negative small multiples of the nonzero kernel vector $k'$, the potential difference has opposite signs. The fold is not a local minimum. This conclusion uses the cubic term and cannot be inferred merely from a zero eigenvalue.

## 6.3. The complete coalescence and its two-player exception

Let $u=\sqrt\sigma$ and $k_*=(-u,\ldots,-u)$ at $a=a_0$. On the plane $\sum_i\delta_i=0$, the denominator is unchanged. For $f(x)=\log(\sigma+x^2)$,

$$
f''(-u)=0,\qquad f'''(-u)=u^{-3},\qquad f''''(-u)=3u^{-4}.
$$

When $N\ge3$, choose $\delta=(\varepsilon,\varepsilon,-2\varepsilon,0,\ldots,0)$. The linear term cancels, the quadratic term vanishes, and the cubic term in $P(k_*+\delta)-P(k_*)$ is $-\varepsilon^3/u^3$. Its sign reverses with $\varepsilon$. The merged profile is not a local minimum.

For $N=2$, vanishing of the cubic term on that plane is insufficient by itself, because transverse adjustments can change a quartic conclusion. We instead give an exact global certificate. Put

$$
r_0=\sqrt{\sigma+\gamma^{-1}}-u,\quad a_0=2u+r_0,\quad
D_0=1-\gamma r_0^2=2\gamma r_0u,\quad Q_*=4u^4/D_0,
$$

$$
v=(k_1+k_2+2u)/2,\qquad y=(k_1-k_2)/2,
\qquad D=1-\gamma(a_0+k_1+k_2)^2.
$$

Expanding both sides gives the polynomial identity

$$
D(Q-Q_*)=(v^2-y^2-2uv)^2+4u^2(1+2u/r_0)v^2.
\tag{6.9}
$$

Here $D>0$, $u>0$, and $r_0>0$. Equality forces $v=0$ and then $y=0$. Thus $k_*$ is the unique global minimizer on the entire feasible strip. It is a strict degenerate minimum with a singular Hessian.

## 6.4. Counting the minima and interpreting attraction

Every local minimum lies in the open domain and is stationary; T1 therefore makes it an FNE. For $N\ge3$, the unique symmetric equilibrium remains a minimum below $a_0$. At $a_1$ the new one-high folds are not minima, by (6.8). Above $a_1$ their increasing roots give $N$ strict minima. At $a_0$ the symmetric minimum is lost, while the positive-$t$ one-high increasing roots remain. All other mixed equilibria have a negative direction or a non-minimal fold. This proves (6.3). The two-player conclusion follows from (6.9) and the enumeration in T5.

At any nondegenerate minimum, continuous best-response flow is locally exponentially attracting by (6.4). For raw-gradient flow the linearization is also a negative positive-diagonal multiple of $\nabla^2P$, because $G_i=J_i\partial_iP$ and $\partial_iP=0$ at equilibrium. Thus it has the same inertia. This explains the generic attraction phases for both continuous flows. Their global convergence does not imply that exceptional initial conditions cannot converge to a saddle. No claim about basin volume or random selection probabilities is made. The undamped simultaneous discrete rule has a stricter stability test, treated next.

**Recorded computational illustration.** Figure 1. Complete symmetric branches and exact counts for $N=5$, $\gamma=\sigma=1$. The fold thresholds are $A_1\approx4.3472905105$ and $A_2\approx5.3068598520$, while $A_0=4+\sqrt2\approx5.4142135624$. Dots mark counts at the exceptional parameter values; they are not limits from an adjacent interval. The attracting-equilibrium curve refers specifically to continuous best-response flow. The image is omitted in this version.

# 7. Local simultaneous spectra, damping, and a global obstruction

**Theorem T8 (what simultaneous best responses can and cannot do).** At a symmetric mixed equilibrium with $t>0$, the simultaneous BR spectrum is given by (6.6) together with the repeated $s_H,s_L$ eigenvalues. Every mixed equilibrium with $m\ge2$ is unstable for simultaneous discrete BR. For $m=1$, local exponential stability holds exactly when

$$
s_L\bigl((N-2)+(N-1)s_H\bigr)\lt 1.
\tag{7.1}
$$

The symmetric profile is locally exponentially stable exactly when $(N-1)s\lt 1$. At $a=0$, the unique zero equilibrium has $s=\gamma\sigma/(1+\gamma\sigma)$, and its BR spectrum is again $s$ with multiplicity $N-1$ and $-(N-1)s$ once, as follows by differentiating (2.3) at $s=0$ in the opponents' scalar argument. More generally, for a BR Jacobian with real extreme eigenvalues $\lambda_{\min},\lambda_{\max}$, damped simultaneous updates
$k^+=(1-\alpha)k+\alpha\mathcal B(k)$ are locally exponentially stable exactly when

$$
\lambda_{\max}\lt 1,\qquad 0\lt \alpha\lt \frac{2}{1-\lambda_{\min}}.
\tag{7.2}
$$

The condition applies to the positive-damping regime. Unit-modulus boundary cases are not classified by linearization alone. Finally, simultaneous exact BR can leave the finite-cost domain after one update, even from a plant-stable profile with undiscounted positive costs.

**Proof.** The spectral formulas were proved in Section 6. If $m\ge2$, the repeated eigenvalue $s_H>1$ is already unstable. If $m=1$, the two remaining eigenvalues have characteristic polynomial
$q(\lambda)=\lambda^2+(N-2)s_L\lambda-(N-1)s_Hs_L$. Since one root is negative and one positive, $\lambda_->-1$ is equivalent to
$q(-1)=1-(N-2)s_L-(N-1)s_Hs_L>0$. This condition also implies $q(1)>0$, hence $\lambda_+\lt 1$. The repeated $s_L$ eigenvalues are inside the unit interval. This proves (7.1). The unmixed spectrum immediately proves its stated test.

A damped eigenvalue is $1-\alpha+\alpha\lambda$. Since all BR eigenvalues are real by (6.5), every damped eigenvalue lies strictly between minus one and one exactly under (7.2). If $\lambda_{\max}>1$, no positive damping can make the corresponding eigenvalue smaller than one. At equality it remains one. These are local statements and do not assert global feasibility of simultaneous steps.

For the obstruction, take $N=6$, $\gamma=1$, $\sigma_i=1$, $a=1/2$, and $k^0=0$. Initially $r=1/2$. Each player responding against the old profile chooses

$$
b=\frac{7-\sqrt{65}}4.
$$

This is the feasible root of its coordinate first-order quadratic. If all six update at once, the new closed loop is

$$
r^1=\frac12+6b=\frac{22-3\sqrt{65}}2\lt -1,
$$

because $\sqrt{65}>8$. Thus the next profile has infinite undiscounted cost. This does not conflict with T2--T4, whose update rules and feasibility arguments are different. $\square$

# 8. Deterministic consequences and computational scope

The deterministic learning mechanism uses a scalar shared denominator, positive private numerator factors, exact coordinate minimization or potential descent, and a finite equilibrium set. It requires neither joint convexity nor equilibrium uniqueness. In the symmetric specialization, as many as \(2^N-1\) feedback equilibria coexist, yet only \(N+1\) or \(N\) are local potential minima in the respective regimes. The convergence proofs include folds and coalescence parameters.

Theorems T1–T8 and Proposition T11 guarantee full-sequence or full-trajectory convergence for their explicitly specified deterministic rules. They do not by themselves select a global minimum or a socially preferred equilibrium. The subsequent stochastic and asymptotic sections address stationary global selection and exact local rates; those conclusions use additional arguments and distinct orders of limits. A sharp universal count of every feedback equilibrium for fully heterogeneous costs is not asserted.

Strict positivity of the private state costs is substantive. It supplies unique coordinate minimizers, compact potential sublevels inside the finite-cost domain, and the nonzero factors used in the proofs. Zero-cost, matrix-state, and unequal-discount extensions require additional analysis. Finite discounted cost remains distinct from plant stability when \(\gamma\lt 1\); T6 is the exact symmetric stability filter.

The historical deterministic computation checks 201 symmetric parameter instances, reconstructs 816 representative equilibria, and runs 72 heterogeneous cyclic-learning instances with seed 20261125. These finite diagnostics test stated algebraic and algorithmic consequences and do not prove universal assertions. Exact symbolic checks and floating-point checks are distinguished. Points close to a physical-stability boundary require exact or certified arithmetic.

**Recorded cyclic-learning computation (original Figure 2).** Six representative heterogeneous exact-best-response traces use \(\|R(k)\|_2\), rather than its square, after each full cyclic sweep; each sweep contains \(N\) coordinate activations. The specified stopping tolerance is \(10^{-9}\). Potential decrease does not require this residual to be monotone at every sweep. The image is omitted here; the stated computation and its scope are retained without an assertion of visual verification.

The deterministic comparisons in Section 1 retain their stated source-access limits. The proofs are included so that theorem scope can be assessed directly; computation and uncompiled formal source are not substitutes for them.

# 9. Sharp heterogeneous attractor bounds and complete degenerate classification

We now remove symmetry from the landscape analysis. The objective is the complete set of attracting equilibria, including degenerate ones, rather than a sharp count of all saddle equilibria. The branch-shape mechanism has an important antecedent: for scalar continuous-time regulator games, Engwerda [R9, Lemma 3.2] already gives a decreasing all-low branch and a highest-cost branch with at most a maximum and a minimum, which may merge. That paper attributes the underlying analysis to [R8]. The additional square root in our discrete-time equations requires its own verification. Neither square-root curvature comparisons nor the idea of using a few distinguished branches is claimed as a first here. The results below connect those shapes to the potential Hessian, resolve every degenerate minimum, and give a sharp bound and an exhaustive enumeration of all continuous-learning attractors in the present game.

## 9.1. Candidate branches and the classification theorem

In this section use the local notation

$$
c_\gamma=\gamma^{-1},\qquad
\mu=\max_i\sigma_i,\qquad \zeta=\sqrt\mu,\qquad
\rho(z)=\sqrt{z^2+c_\gamma}-z.
$$

By reflection assume $a>0$. At every equilibrium $z\ge\zeta$, and a coordinate is either low, $k_j=-z+\sqrt{z^2-\sigma_j}$, or high, $k_j=-z-\sqrt{z^2-\sigma_j}$. A high coordinate is **strictly high** when $z^2>\sigma_j$. Define

$$
\begin{aligned}
\Phi_0(z)&=(N-1)z+\sqrt{z^2+c_\gamma}
                   -\sum_j\sqrt{z^2-\sigma_j},\\
\Phi_i(z)&=\Phi_0(z)+2\sqrt{z^2-\sigma_i},\qquad 1\le i\le N,\\
a_c&=\Phi_0(\zeta).
\end{aligned}
\tag{9.1}
$$

Thus $\Phi_0=a$ describes all-low equilibria and $\Phi_i=a$ describes equilibria with player $i$ high and everyone else low. These $N+1$ labels suffice for every possible local minimum, although they do not enumerate all saddles.

**Theorem T9 (complete heterogeneous classification of attractors).** For arbitrary strictly positive costs, every local minimum of $P$ is strict. These minima are exactly the locally asymptotically stable equilibria of each continuous flow in T4, for every choice of positive gains. For $a>0$, the following list is exhaustive.

1. At $z>\zeta$, an all-low equilibrium has positive-definite Hessian. Any equilibrium with at least two strictly high coordinates is not a minimum. At a one-high root $\Phi_i(z)=a$, the classification is

| Condition at the root | Local potential structure |
| --- | --- |
| $\Phi_i'>0$ | Positive-definite Hessian; strict minimum |
| $\Phi_i'\lt 0$ | Exactly one negative Hessian eigenvalue |
| $\Phi_i'=0$, $\Phi_i''\ne0$ | One-dimensional kernel and nonzero reduced cubic term; not a minimum |
| $\Phi_i'=\Phi_i''=0$ | $\Phi_i'''>0$ and a positive reduced quartic term; strict minimum |

2. At $z=\zeta$, any strictly high nonmaximal-cost coordinate rules out a minimum. Otherwise all nonmaximal-cost coordinates are low, the corresponding parameter is $a=a_c$, and only the multiplicity $q=\#\{i:\sigma_i=\mu\}$ remains to be considered. For $q=1$ the Hessian is positive definite; for $q\ge3$ the point is not a minimum. For $q=2$, relabel the two maximum costs as 1 and 2 and set

$$
\mathcal L(z)=(N-1)z+\sqrt{z^2+c_\gamma}
                   -\sum_{j=3}^N\sqrt{z^2-\sigma_j},\qquad
d=\mathcal L'(\zeta).
\tag{9.2}
$$

The endpoint is a strict minimum exactly when $d\ge0$. Its true reduced potential has order four when $d>0$ and order six when $d=0$; if $d\lt 0$, it has a negative quartic term.

For $a=0$ the zero profile is the unique global minimum. For negative $a$, reflect the policies. The word endpoint here refers to a square-root parameter endpoint, not to the boundary $D=0$. The interior condition $\Phi_i'=\Phi_i''=0$ will be called a cusp condition; the classification does not require a claim about a universal multiparameter unfolding.

## 9.2. Branch shape with arbitrary positive costs

For $z>\zeta$,

$$
\Phi_0'(z)=N-1+\frac z{\sqrt{z^2+c_\gamma}}
                     -\sum_j\frac z{\sqrt{z^2-\sigma_j}}\lt 0.
\tag{9.3}
$$

Each term in the sum exceeds one, whereas the positive fraction is below one. Moreover $\Phi_0$ is positive, has endpoint value $a_c$, and tends to zero at infinity. Hence it gives exactly one interior equilibrium for $0\lt a\lt a_c$, and none for $a\ge a_c$.

The one-high branches satisfy $\Phi_i(z)\to\infty$, $\Phi_i'(z)\to2$, and

$$
\Phi_i''(z)=\frac{c_\gamma}{(z^2+c_\gamma)^{3/2}}
-\frac{\sigma_i}{(z^2-\sigma_i)^{3/2}}
+\sum_{j\ne i}\frac{\sigma_j}{(z^2-\sigma_j)^{3/2}}.
\tag{9.4}
$$

For fixed $z$, the map $s\mapsto s/(z^2-s)^{3/2}$ is strictly increasing on $(0,z^2)$. If $i$ is not the unique maximum-cost player, some $j\ne i$ has $\sigma_j\ge\sigma_i$. Its term cancels or exceeds the negative term in (9.4), leaving the strictly positive first term. Thus $\Phi_i''>0$. Such a branch has at most one stationary point, necessarily a strict minimum, and at most one root on its increasing part.

Suppose instead that $i$ is the unique maximum-cost player. Divide (9.4) by $\mu/(z^2-\mu)^{3/2}$ and write

$$
\Psi(z)=-1+\frac{c_\gamma}{\mu}
\left(\frac{z^2-\mu}{z^2+c_\gamma}\right)^{3/2}
+\sum_{j\ne i}\frac{\sigma_j}{\mu}
\left(\frac{z^2-\mu}{z^2-\sigma_j}\right)^{3/2}.
\tag{9.5}
$$

Every nonconstant term is strictly increasing. Indeed, for $b> -\mu$,

$$
\frac d{dz}\left(\frac{z^2-\mu}{z^2+b}\right)^{3/2}
=\frac{3z(\mu+b)\sqrt{z^2-\mu}}{(z^2+b)^{5/2}}>0.
$$

We have $\Psi(\zeta+)=-1$ and
$\Psi(\infty)=(c_\gamma+\sum_{j\ne i}\sigma_j-\mu)/\mu$.
If this last value is nonpositive, $\Phi_i''\lt 0$ everywhere and $\Phi_i'$ decreases from $+\infty$ to 2, remaining positive. If the last value is positive, $\Psi$ has exactly one zero $z_c$. Then $\Phi_i'$ strictly decreases up to $z_c$ and strictly increases afterwards. According as $\Phi_i'(z_c)$ is positive, zero, or negative, $\Phi_i$ is strictly increasing with no stationary point, is strictly increasing with one stationary inflection, or has two stationary points consisting of a maximum followed by a minimum. In the last case it has two increasing intervals separated by a decreasing interval.

At a zero of $\Phi_i''$, differentiation of its product representation yields

$$
\Phi_i'''(z_c)
=\frac{\mu}{(z_c^2-\mu)^{3/2}}\Psi'(z_c)>0.
\tag{9.6}
$$

Thus no higher interior degeneracy is omitted. This is the discrete-time extension of the relevant shape mechanism in [R8, R9].

## 9.3. Interior Hessian and genuine transverse reduction

Let $h_j(x)=\log(\sigma_j+x^2)$ and
$\varphi(r)=2\gamma r/(1-\gamma r^2)$, so $\varphi'(r)=\beta>0$.
On any fixed interior sign branch $k(z)$, let $K(z)=\sum_jk_j(z)$ and $\Phi(z)=\rho(z)-K(z)$. Differentiating the coordinate identities gives

$$
h_j'(k_j(z))=-\frac1z,\qquad
\alpha_jk_j'(z)=\frac1{z^2},\qquad
\beta\rho'(z)=-\frac1{z^2}.
$$

Consequently

$$
1+\beta\sum_j\alpha_j^{-1}
=1+\beta z^2K'(z)=-\beta z^2\Phi'(z).
\tag{9.7}
$$

All-low points have every $\alpha_j>0$, so their Hessian is positive definite. Two negative $\alpha_j$ give a negative quadratic form on a vector supported on those coordinates with sum zero, excluding every point with two strictly high players.

At a one-high point, the principal Hessian block on the low coordinates is positive definite. Eliminating it gives the scalar Schur complement

$$
S_i=\alpha_i+
\frac{\beta}{1+\beta\sum_{j\ne i}\alpha_j^{-1}}
=\frac{\alpha_i(1+\beta\sum_j\alpha_j^{-1})}
       {1+\beta\sum_{j\ne i}\alpha_j^{-1}}.
\tag{9.8}
$$

Since $\alpha_i\lt 0$, equations (9.7)--(9.8) show that $S_i$ has the sign of $\Phi_i'$. This proves the nondegenerate classification and shows that a stationary root has a positive-semidefinite Hessian with a one-dimensional kernel.

At such a root $z_*$, $Hk'(z_*)=0$ and
$K'(z_*)=\rho'(z_*)=-1/(\beta z_*^2)\lt 0$.
The kernel therefore is not contained in $\mathbf1^\perp$. The Hessian restricted to that zero-sum subspace is positive definite. On the subspace the rank-one term vanishes, so the same is true for the restriction of $\operatorname{diag}(\alpha_j)$.

Fix $a_* =\Phi_i(z_*)$ while varying policies. The map
$k=k(z)+\eta$, $\eta\in\mathbf1^\perp$, is an analytic local coordinate system because $K'(z_*)\ne0$. For fixed $z$, the denominator of $P$ is unchanged by $\eta$, and its first derivative in every such direction is $-z^{-1}\sum_j\eta_j=0$. Uniform positive definiteness in a sufficiently small neighborhood gives

$$
P(k(z)+\eta;a_*)\ge V(z)+\lambda\|\eta\|^2,
\qquad V(z)=P(k(z);a_*),\quad \lambda>0.
\tag{9.9}
$$

This eliminates all transverse variables: $k(z)$ is the local minimizing profile for its prescribed sum, so a positive reduced term really proves a full-space minimum.

Direct differentiation gives

$$
V'(z)=K'(z)[\varphi(a_*+K(z))-\varphi(\rho(z))]
      =A(z)[\Phi_i(z)-a_*],
\tag{9.10}
$$

where
$A(z)=-K'(z)\int_0^1\varphi'(\rho(z)+\theta[a_*-\Phi_i(z)])\,d\theta>0$
near $z_*$, and $A(z_*)=1/z_*^2$. Thus, with $u=z-z_*$, a simple stationary point has

$$
V(z)-V(z_*)=\frac{\Phi_i''(z_*)}{6z_*^2}u^3+O(u^4),
$$

whereas a cusp has

$$
V(z)-V(z_*)=\frac{\Phi_i'''(z_*)}{24z_*^2}u^4+O(u^5).
\tag{9.11}
$$

The cubic changes sign. The quartic is strictly positive by (9.6), and (9.9) controls all remaining directions. This proves the entire interior part of T9.

## 9.4. Repeated maximum costs and the sixth-order boundary

At $z=\zeta$, all maximum-cost coordinates equal $-\zeta$ and have $\alpha_j=0$. A strictly high nonmaximum coordinate has $\alpha_j\lt 0$; pairing it with a maximum coordinate in a zero-sum perturbation gives a negative Hessian direction. Hence only the endpoint with all other coordinates low can be a minimum.

For that endpoint, if $q=1$, the quadratic form
$\sum_{\sigma_j\lt \mu}\alpha_j\xi_j^2+\beta(\sum_j\xi_j)^2$
is strictly positive on every nonzero vector. If $q\ge3$, the direction $(1,1,-2)$ supported on three maximum coordinates keeps the denominator fixed and gives
$P(k+u(1,1,-2))-P(k)=-u^3/\zeta^3+O(u^4)$.
It therefore is not a minimum.

It remains to treat $q=2$. This is a full transverse minimization, not an expansion with the other variables artificially fixed. Use coordinates

$$
k_1=-v+x,\quad k_2=-v-x,\quad k_j=y_j\ (j\ge3).
$$

At the endpoint, $x=0$, $v=\zeta$, and
$y_j=-\zeta+\sqrt{\mu-\sigma_j}$.
The Hessian in the transverse variables $(v,y)$ has quadratic form

$$
\sum_{j\ge3}\alpha_j(\delta y_j)^2
+\beta\left(-2\delta v+\sum_{j\ge3}\delta y_j\right)^2>0
$$

for every nonzero transverse vector. The analytic implicit-function theorem therefore gives a unique transverse minimizer $(v_*(x),y_*(x))$. Exchange of players 1 and 2 shows that it is even in $x$, hence analytic in $w=x^2$. On a neighborhood,

$$
P(x,v,y)\ge V(x)+\lambda\|(v,y)-(v_*(x),y_*(x))\|^2,
\quad \lambda>0.
\tag{9.12}
$$

We calculate that actual minimizing path explicitly. Define $z$ by $\varphi(r)=1/z$ on the path. The low-player stationarity equations and the sum constraint imply

$$
y_j(z)=-z+\sqrt{z^2-\sigma_j},\qquad
v(z)=z-\frac{\mathcal L(z)-a_c}{2}.
\tag{9.13}
$$

Let $W=\mu+v(z)^2-w$ and $B=W^2+4\mu w$. The transverse $v$ equation is exactly

$$
E(z,w):=W^2+4\mu w-2zv(z)W=0.
\tag{9.14}
$$

At $(z,w)=(\zeta,0)$, if $v$ is temporarily independent, the partial derivatives are $E_z=-4\zeta^3$, $E_v=0$, and $E_w=2\zeta^2$. Substituting $v=v(z)$ therefore leaves $E_z=-4\zeta^3\ne0$. It follows that

$$
z(w)=\zeta+\frac{w}{2\zeta}+O(w^2),
\tag{9.15}
$$

and $z(w)>\zeta$ for small positive $w$.

Envelope differentiation gives $V'(x)=4x(\mu-v^2+w)/B$. The exact polynomial identity

$$
B-2v^2W=(\mu-v^2+w)(W+2w)
$$

and (9.14) give

$$
V'(x)=
\frac{2x[\mathcal L(z(x^2))-a_c]}
 {z(x^2)[\mu+v(z(x^2))^2+x^2]}.
\tag{9.16}
$$

Its denominator is positive. Also

$$
\mathcal L''(z)=\frac{c_\gamma}{(z^2+c_\gamma)^{3/2}}
+\sum_{j\ge3}\frac{\sigma_j}{(z^2-\sigma_j)^{3/2}}>0.
\tag{9.17}
$$

Since $z(x^2)>\zeta$, the sign of $xV'(x)$ near zero is positive for $d=\mathcal L'(\zeta)\ge0$ and negative for $d\lt 0$. Combining this with (9.12) proves the endpoint classification without relying solely on a truncated expansion. More precisely,

$$
V(x)-V(0)=
\begin{cases}
\displaystyle\frac{d}{8\mu^2}x^4+O(x^6),&d\ne0,\\[3pt]
\displaystyle\frac{\mathcal L''(\zeta)}{48\mu^{5/2}}x^6+O(x^8),&d=0.
\end{cases}
\tag{9.18}
$$

All minima in the classification are strict. For $a=0$, $Q(k)\ge\prod_j\sigma_j=Q(0)$, with equality only at zero. Reflection handles $a\lt 0$.

Finally, strict minima are locally asymptotically stable for both flows in T4. Choose a small closed ball containing no other FNE. Strict minimality gives a positive potential gap on its boundary; a sufficiently small connected sublevel neighborhood cannot leave that ball because the potential decreases. T4 then forces every trajectory in it to converge to the sole FNE there. Conversely, if an equilibrium is not a local minimum, arbitrarily nearby profiles have smaller potential. Their nonincreasing potential prevents convergence to that equilibrium. This proves the claimed equivalence, including quartic and sixth-order minima, and completes T9.

## 9.5. A sharp bound and explicit strictly heterogeneous constructions

**Theorem T10 (sharp number and candidate reduction).** For $N\ge2$, over all parameters allowed in Section 1, the largest possible number of local minima, equivalently of locally asymptotically stable equilibria for either flow in T4, is

$$
\begin{cases}
2,&N=2,\\
N+1,&N\ge3.
\end{cases}
\tag{9.19}
$$

Every bound is attained with positive pairwise-distinct costs and $\gamma=1$. Thus the same bounds are sharp even if only physically stable attractors are counted. All minima can be enumerated using the $N+1$ branches (9.1), at most $N+2$ monotone candidate intervals, and the single possible endpoint profile with its T9 test. This is a bound on the number of scalar candidate problems, not a linear arithmetic or bit-complexity claim.

**Upper-bound proof.** Each nonexceptional one-high branch is strictly convex and has at most one interior minimum-bearing root. Only the unique maximum-cost player can have two such roots. Its first increasing interval starts at the value $a_c$ and lies strictly above that value. Consequently its early root cannot coexist with the all-low interior root, which requires $a\lt a_c$. At $a=a_c$, the endpoint replaces both possibilities. If the maximum branch instead has a stationary inflection, it is strictly increasing through that point and contributes only one root; the cusp must not be counted twice by splitting the increasing interval there. Thus the all-low/endpoint/early-maximum alternatives together contribute at most one, the late maximum branch at most one, and the other $N-1$ players at most one each. This gives $N+1$ when the largest cost is unique.

When the largest cost is repeated, every one-high branch is strictly convex. There are at most $N$ interior minimum-bearing roots plus one all-low or eligible endpoint profile, so the same upper bound holds. T9 excludes all ordinary folds and all other endpoints, and includes the degenerate minima, so no generic-parameter restriction is hidden in the count.

For $N=2$ with distinct costs, let $\sigma_i=\mu>\sigma_j$. Then

$$
\Phi_i'(z)=1+\frac z{\sqrt{z^2+c_\gamma}}
+\frac z{\sqrt{z^2-\mu}}-\frac z{\sqrt{z^2-\sigma_j}}>1.
$$

The maximum branch has only one increasing interval, and the all-low, endpoint, and maximum-branch alternatives contribute exactly one in total. The other branch contributes at most one, giving two. For equal costs, both one-high branches are $z+\sqrt{z^2+c_\gamma}$, strictly increasing from $a_c$; below or at $a_c$ only the all-low or endpoint minimum remains, and above it the two distinct one-high profiles give two. For $N=1$, strict coordinate convexity gives one. This proves all upper bounds.

**Sharpness for every $N\ge3$.** Take $\gamma=1$ and define

$$
h=\frac1{4N^2},\quad \bar z=1+h,\quad
\delta=\bar z^2-1,\quad A_0=N-1+\sqrt2,
$$

$$
B=(N-1)\bar z+\sqrt{\bar z^2+1}-(N-2)\sqrt\delta.
$$

The derivative of $\sqrt{z^2+1}$ is below one, so
$B-A_0\lt Nh-(N-2)\sqrt{2h}\lt 0$ for $N\ge3$.
Choose any $a$ strictly between $B$ and $A_0$, and let
$C_N=\sum_{j=0}^{N-1}\sqrt j$. Choose

$$
0\lt \varepsilon\lt \min\left\{
\frac{\delta}{N-1},\quad
\frac{2\sqrt\delta(a-B)}{N(N-1)},\quad
\left(\frac{A_0-a}{C_N}\right)^2
\right\},\qquad
\sigma_i=1+(i-1)\varepsilon.
\tag{9.20}
$$

All costs are positive and distinct, and $\bar z>\sqrt\mu$. The elementary identity

$$
\sqrt\delta-\sqrt{\delta-j\varepsilon}
=\frac{j\varepsilon}{\sqrt\delta+\sqrt{\delta-j\varepsilon}}
\le\frac{j\varepsilon}{\sqrt\delta}
$$

implies, for every $i$,
$\Phi_i(\bar z)\le B+N(N-1)\varepsilon/(2\sqrt\delta)\lt a$.
At the endpoint,
$a_c\ge A_0-C_N\sqrt\varepsilon>a$.
Hence there is one all-low minimum. Each nonmaximum one-high branch, by convexity, crosses the level $a$ once with positive derivative after $\bar z$. The maximum branch starts above $a$, is below $a$ at $\bar z$, and tends to infinity; its shape from Section 9.2 therefore gives a late positive-derivative crossing. These are $N$ distinct additional positive-definite minima. The upper bound makes the count exactly $N+1$. Both $a$ and $\varepsilon$ may be selected rationally inside the displayed strict intervals.

For $N=2$, take $\gamma=1$, $(\sigma_1,\sigma_2)=(1,2)$, and $a=4$. The maximum branch is strictly increasing from
$a_c=\sqrt2+\sqrt3-1\lt 4$, so contributes one minimum. The other branch has endpoint value $\sqrt2+\sqrt3+1>4$, but
$\Phi_1(3/2)=1+(\sqrt{13}+\sqrt5)/2\lt 4$.
Its strict convexity and divergence give an increasing root and hence a second minimum. For completeness, the one-player problem has one minimum by strict coordinate convexity. All constructions use $\gamma=1$, so finite cost implies physical stability. $\square$

## 9.6. Enumeration, exact degenerate examples, and verification limits

The proof gives the following exhaustive procedure. Reflect to $a>0$, with $a=0$ handled directly. Compute $\mu,\zeta,q,a_c$. Solve the all-low equation on its strictly decreasing interval if $a\lt a_c$. For each nonexceptional $\Phi_i$, its strictly increasing derivative locates at most one minimum; keep only the increasing interval. For the unique maximum branch, use the strictly increasing function $\Psi$ to locate its possible curvature change, then test the minimum of $\Phi_i'$ to obtain either one globally increasing interval, a monotone interval containing a cusp, or two increasing intervals. Solve $\Phi_i=a$ only on those intervals, count a cusp once, and exclude ordinary stationary folds by T9. Finally test the endpoint once, merging every sign label that represents that same policy.

There are at most $N+2$ monotone intervals bearing candidate minima. Each retained root reconstructs its policy explicitly. Physical stability is additionally equivalent to $z>(\gamma^{-1}-1)/2$, since $\rho^2+2z\rho=\gamma^{-1}$. For exact algebraic input, the radical equations and derivative equality tests admit algebraic root isolation with the displayed inequalities imposed; comparisons at folds and cusps require exact or certified arithmetic. Floating-point near-equalities alone are not a boundary certificate. The procedure reduces the number of branches, but does not provide a uniform bit-complexity bound near degeneracy.

The sixth-order and cusp cases actually occur. For a rational sixth-order example, take

$$
N=3,\quad \gamma=\frac45,\quad
(\sigma_1,\sigma_2,\sigma_3)=\left(1,1,\frac{55}{64}\right),\quad
a=\frac{25}{8},\quad k_* =\left(-1,-1,-\frac58\right).
$$

Then $r=1/2$, $D=4/5$, $\zeta=1$, and
$d=2+2/3-8/3=0$,
$\mathcal L''(1)=10/27+440/27=50/3$.
Along the true transverse minimizer with $x=(k_1-k_2)/2$, (9.18) becomes

$$
V(x)-V(0)=\frac{25}{72}x^6+O(x^8).
\tag{9.21}
$$

For a physically stable interior cusp with rational costs, take

$$
N=3,\quad\gamma=1,\quad z_* =\frac5{\sqrt{231}},\quad
\sigma_1=\frac{375}{3721},\quad
\sigma_2=\sigma_3=\frac{1625}{16807},\quad
a_* =\frac{2178\sqrt{231}}{20923}.
$$

Choose player 1 high. The exact ratios

$$
\frac{z_*}{\sqrt{z_*^2+1}}=\frac5{16},\quad
\frac{z_*}{\sqrt{z_*^2-\sigma_1}}=\frac{61}{16},\quad
\frac{z_*}{\sqrt{z_*^2-\sigma_2}}=\frac{49}{16}
$$

give $\Phi_1'(z_*)=\Phi_1''(z_*)=0$ and
$z_*^2\Phi_1'''(z_*)=26413695/32768>0$.
Its closed loop is $11/\sqrt{231}\lt 1$. Thus the fourth- and sixth-order alternatives are not vacuous formal cases.

The additional deterministic computation checks the explicit sharp constructions for $N=2,\ldots,12$, 160 additional generic parameter instances, and exact identities for the transverse reduction and degenerate examples. Its status is a reproducibility check, not a proof of T9--T10 or of untested parameter values. The universal claims rest on the curvature, Hessian, full transverse reduction, and counting arguments above.

This extension remains within the scalar shared-state model. Plank and Zhang [R10] already prove potential-based global policy-gradient convergence in a different finite-horizon stochastic model with distributed policies and pairwise interaction structure. Their result prevents a broad claim to the first general-$N$ LQ potential-based learning theorem; it does not identify the attractor count in the infinite-horizon shared-scalar game studied here. The earlier full-text limitation concerning [R5] remains in force.



# 10. Exact safe policy exploration

## 10.1. The LQ safety threshold

Use the notation of Section 1

\[
r=a+\sum_{i=1}^N k_i,\quad D=1-\gamma r^2,
\quad f_i=\sigma_i+k_i^2,\quad J_i=f_i/D,
\quad Q=\prod_i f_i/D,\quad P=\log Q.
\]

Let all learning gains \(\lambda_i\) be strictly positive and let \(W_i\) be independent Brownian motions. For a noise parameter \(\tau>0\), consider the minimal local strong solution of

\[
 dk_i=-\lambda_i\partial_iJ_i(k)\,dt
       +\sqrt{2\tau\lambda_iJ_i(k)}\,dW_i.
\tag{S1}
\]

It is stopped at its lifetime in the finite-cost domain \(\mathcal D\). There is no reflecting boundary, clipping rule, or additional Itô drift.

**Theorem S1 (sharp stochastic safety and exact selection law).** For every original LQ parameter tuple, every positive gain vector, and every starting point in \(\mathcal D\):

1. If \(0\lt \tau\le1\), the solution of (S1) has infinite lifetime and stays in \(\mathcal D\) at every finite time, almost surely. It has the unique invariant probability
   \[
   \pi_\tau(dk)=Z_\tau^{-1}
   (1-\gamma r^2)^{1+1/\tau}
   \prod_i(\sigma_i+k_i^2)^{-1-1/\tau}
   \mathbf1_{\mathcal D}\,dk.
   \tag{S2}
   \]
   The diffusion is reversible for this law, and its law from every starting point converges to \(\pi_\tau\) in total variation as \(t\to\infty\).
2. If \(\tau>1\), from every starting point there is positive probability of reaching either specified finite-cost boundary \(r=\pm\gamma^{-1/2}\) in finite physical time with all policy coordinates finite. Thus global finite-cost safety fails. Although the expression (S2) is still integrable, it is not an invariant probability for the minimal killed process.
3. The threshold does not depend on \(N,a,\sigma_i,\gamma\), or \(\lambda_i\). It concerns discounted finite-cost safety. It is a statement about physical plant stability only when \(\gamma=1\).

The proof is a specialization of Theorem S2 below. It resolves a genuine trap: an integrable formal zero-current density by itself does not prove that the unstopped SDE exists forever. The critical noise \(\tau=1\) requires a logarithmic boundary cutoff and is included.

## 10.2. A class beyond quadratic games

Fix an integer \(N\ge1\), gains \(\lambda_i>0\), \(a\in\mathbb R\), and a bounded interval \(I=(\ell,u)\). Set

\[
r(k)=a+\sum_i k_i,\qquad \Omega=\{k:r(k)\in I\}.
\]

Let

\[
H(r)=(r-\ell)^{m_-}(u-r)^{m_+}h(r),\qquad m_-,m_+>0,
\tag{S3}
\]

where \(h\) is strictly positive and \(C^3\) on a neighborhood of \([\ell,u]\). Let \(f_i\in C^3(\mathbb R)\) satisfy, for finite positive constants depending on \(i\),

\[
0\lt c_i\le f_i(x)\le C_i(1+x^2),\qquad
\sup_x|f_i'(x)/f_i(x)|\lt \infty.
\tag{S4}
\]

For the particular \(\tau>0\) under consideration, assume

\[
q=1+1/\tau,\qquad
\int_{\mathbb R}f_i(x)^{-q}\,dx\lt \infty.
\tag{S5}
\]

Define costs and a potential by

\[
J_i(k)=\frac{f_i(k_i)}{H(r(k))},\qquad
Q(k)=\frac{\prod_i f_i(k_i)}{H(r(k))},\qquad P=\log Q.
\tag{S6}
\]

Examples of numerators include the original quadratics, positive shifted quadratics, and \(f_i(x)=\sigma_i+(1+x^2)^{p_i/2}\) for any \(1\le p_i\le2\). The denominator may have unequal vanishing orders at its two faces. Thus this is not a reparametrization confined to the original LQ model. No equilibrium-count assertion is made for this general class.

**Theorem S2 (boundary order controls the exploration threshold).** In this class consider exactly the SDE (S1), with costs (S6), and its minimal killed realization.

* If \(\tau\le\min\{m_-,m_+\}\), the solution is conservative from every point of \(\Omega\). Its unique invariant probability is
  \[
  \pi_\tau(dk)=Z_\tau^{-1}Q(k)^{-q}\mathbf1_\Omega\,dk,
  \tag{S7}
  \]
  it is reversible, and all starting-point laws converge to it in total variation.
* If \(\tau>m_+\), the upper face can be reached in finite physical time, with finite coordinates, with positive probability from every starting point. The analogous conclusion holds for \(\tau>m_-\) at the lower face. In particular, global safety from all initial points holds **if and only if** \(\tau\le\min\{m_-,m_+\}\).

All endpoints in this theorem are excluded from the cost domain. The unsafe conclusion does not specify a reflecting or entrance continuation after the first hit. It is not a claim of almost-sure hitting in every general model; the proved positive hitting probability is sufficient for the exact safety classification.

### 10.2.1. Local existence and the exact zero-current identity

All coefficients are locally smooth on \(\Omega\), and the diffusion matrix is positive definite there. Hence the usual stopped SDE construction gives a pathwise unique strong solution up to its lifetime. The domain \(\Omega\) is a connected open slab.

For every \(i\),

\[
\partial_i\log J_i=\partial_iP,
\qquad \partial_iJ_i=J_i\partial_iP.
\tag{S8}
\]

The generator on compactly supported smooth functions is

\[
L\varphi=\sum_i\lambda_iJ_i
 \bigl(\tau\partial_{ii}\varphi-\partial_iP\,\partial_i\varphi\bigr).
\tag{S9}
\]

Write \(\rho=Z^{-1}Q^{-q}\). Because \(\tau(1-q)=-1\),

\[
\partial_i(\tau\lambda_iJ_i\rho)
 =\tau\lambda_iJ_i\rho(1-q)\partial_iP
 =-\lambda_i\partial_iJ_i\rho.
\tag{S10}
\]

Consequently

\[
L\varphi=\rho^{-1}\sum_i
\partial_i(\tau\lambda_iJ_i\rho\,\partial_i\varphi).
\tag{S11}
\]

The density has finite positive mass. Indeed \(H\) is bounded on \(I\), so

\[
0\lt Z\le \|H\|_\infty^q
             \prod_i\int_{\mathbb R}f_i(x)^{-q}\,dx\lt \infty.
\tag{S12}
\]

This computation establishes formal detailed balance; conservativity is proved next rather than inferred from the finite normalizer.

### 10.2.2. The energy estimate that excludes escape to infinity

The symmetric energy form on \(C_c^\infty(\Omega)\) is

\[
\mathcal E(v,v)=\int_\Omega
\tau\sum_i\lambda_iJ_i|\partial_i v|^2\,d\pi_\tau.
\tag{S13}
\]

Its closure is the regular symmetric Dirichlet form of the minimal killed diffusion. This standard local-diffusion identification is the only Dirichlet-form construction fact used below. The coefficients and density are smooth and strictly positive on every compact subset, so the usual local elliptic hypotheses are satisfied.

Let \(A(k)=\sum_i\lambda_i f_i(k_i)\). By (S4), \(A(k)\le C(1+\|k\|^2)\). Choose a smooth radial cutoff \(\psi_R\), equal to one on the ball of radius \(R\), zero outside the ball of radius \(2R\), and with \(\|\nabla\psi_R\|\le C/R\). Then

\[
\mathcal E(\psi_R,\psi_R)
\le C\int_{R\le\|k\|\le2R}
\prod_i f_i(k_i)^{-q}\,dk\longrightarrow0.
\tag{S14}
\]

Here \(H^{q-1}\) is bounded, and \(A/R^2\) is bounded on the annulus. The majorant is integrable by (S5). This estimate is independent of the singularity at either face; a boundary cutoff will make the product compactly supported inside \(\Omega\).

### 10.2.3. Uniform slice control near a face

For a bounded aggregate value \(s\), set

\[
F(s)=\int_{\sum_i k_i=s}
 A(k)\prod_i f_i(k_i)^{-q}\,d\bar k,
\tag{S15}
\]

where \(d\bar k\) means ordinary Lebesgue integration in \(k_1,\ldots,k_{N-1}\) after eliminating the last coordinate. A constant coarea factor is immaterial to all bounds.

Each summand of \(F\) is a convolution with one bounded factor \(f_i^{1-q}\) and \(N-1\) integrable factors \(f_j^{-q}\). More explicitly, eliminate coordinate \(i\) in that summand and use

\[
\lambda_i\int f_i(s-\sum_{j\ne i}k_j)^{1-q}
       \prod_{j\ne i}f_j(k_j)^{-q}\,\prod_{j\ne i}dk_j
\le \lambda_i\|f_i^{1-q}\|_\infty
     \prod_{j\ne i}\|f_j^{-q}\|_1.
\tag{S16}
\]

Thus \(F(s)\le C\) uniformly for all \(s\). This remains true for \(N=1\), interpreted without an integral. The argument needs no finite second moment of \(\pi_\tau\).

### 10.2.4. Boundary cutoffs, including the critical exponent

Let \(v=u-r\) be the distance to the upper face. In a fixed small neighborhood of that face, \(H(r)^{q-1}\asymp v^{m_+/\tau}\). By (S13)--(S16), a cutoff depending on \(v\) has energy at most

\[
C\int_0^{v_0}v^{m_+/\tau}|\chi'(v)|^2\,dv.
\tag{S17}
\]

If \(m_+/\tau>1\), a cutoff changing from zero to one between \(\delta\) and \(2\delta\), with derivative \(O(1/\delta)\), has energy \(O(\delta^{m_+/\tau-1})\to0\).

If \(m_+/\tau=1\), instead use a smooth version of

\[
\chi_\delta(v)=
\begin{cases}
0,&0\lt v\le\delta^2,\\
\log(v/\delta^2)/\log(1/\delta),&\delta^2\lt v\lt \delta,\\
1,&v\ge\delta.
\end{cases}
\tag{S18}
\]

Its energy is at most

\[
\frac{C}{\log(1/\delta)^2}
\int_{\delta^2}^{\delta}\frac{dv}{v}
=\frac{C}{\log(1/\delta)}\longrightarrow0.
\tag{S19}
\]

Smoothing at the joins retains these bounds. The lower face has the same proof with exponent \(m_-/\tau\). Products of the two boundary cutoffs and \(\psi_R\) have energy bounded by a fixed multiple of the sum of the three energies, because all cutoffs lie in \([0,1]\). Choose a diagonal sequence \(v_n\in C_c^\infty(\Omega)\) with

\[
0\le v_n\le1,\qquad v_n\to1\text{ pointwise and in }L^2(\pi_\tau),
\qquad\mathcal E(v_n,v_n)\to0.
\tag{S20}
\]

### 10.2.5. Why zero energy of the exhaustion proves safety

Let \(T_t\) be the minimal killed symmetric contraction semigroup. The spectral theorem for its nonpositive selfadjoint generator gives, for form-domain \(v\),

\[
\|T_tv-v\|_2^2\le t\mathcal E(v,v).
\tag{S21}
\]

Indeed \((1-e^{-t\alpha})^2\le t\alpha\) for \(\alpha\ge0\). Apply this to (S20) and use contraction plus \(v_n\to1\) to obtain \(T_t1=1\) in \(L^2(\pi_\tau)\). Thus lifetime is infinite for almost every initial point with respect to \(\pi_\tau\).

Local ellipticity supplies a transition density for the killed diffusion at every positive time, with respect to Lebesgue measure and hence \(\pi_\tau\). For an arbitrary initial point \(x\) and \(0\lt \varepsilon\lt t\),

\[
T_t1(x)=T_\varepsilon(T_{t-\varepsilon}1)(x)
        =T_\varepsilon1(x).
\]

The last expression tends to one as \(\varepsilon\downarrow0\), by local existence of the SDE around \(x\). Therefore \(T_t1(x)=1\) for **every** initial point. Both escape to infinity and boundary hitting are excluded. Symmetry and conservativity now imply that (S7) really is invariant.

This proof identifies all analytic dependence behind the threshold. It does not rely on a heuristic Bessel analogy, and it includes the joint unbounded-policy and singular-boundary region.

### 10.2.6. Uniqueness and total-variation convergence without a claimed rate

The only zero-energy functions are constants: their weak gradient vanishes, since every energy coefficient is positive, and \(\Omega\) is connected. The spectral theorem therefore gives

\[
\|T_tg-\pi_\tau(g)\|_2\longrightarrow0
\quad(g\in L^2(\pi_\tau)).
\tag{S22}
\]

No spectral gap is asserted. Because \(\pi_\tau\) is a probability, bounded truncation and \(L^1\) contraction extend (S22) to \(L^1\): for every density \(p\in L^1(\pi_\tau)\), \(\|T_tp-1\|_1\to0\). From an arbitrary point \(x\), the law at any positive time \(s\) has such a density \(p_s(x,\cdot)\). Symmetry identifies the density at time \(s+t\) with \(T_tp_s(x,\cdot)\). This proves total-variation convergence from every \(x\).

Any invariant probability acquires a density after a positive time by the same ellipticity fact; applying the preceding \(L^1\) convergence to that invariant density proves uniqueness.

### 10.2.7. Accessibility above the threshold in the actual clock

Set

\[
w_i(k)=\frac{\lambda_i f_i(k_i)}{A(k)},\qquad
\sum_iw_i=1.
\]

In the increasing clock \(d\theta=A/H\,dt\), the full equation becomes

\[
dk_i=w_i\bigl[(\log H)'(r)-(\log f_i)'(k_i)\bigr]d\theta
          +\sqrt{2\tau w_i}\,dB_i.
\tag{S23}
\]

Summing gives

\[
dr=\bigl[(\log H)'(r)+b_\theta\bigr]d\theta
       +\sqrt{2\tau}\,dB,
\qquad
b_\theta=-\sum_iw_i(\log f_i)'(k_i),\qquad |b_\theta|\le C.
\tag{S24}
\]

The aggregate martingale is Brownian because its quadratic variation is \(\theta\). Before either face is approached, every coefficient of (S23) is bounded, even when the coordinates are large; hence there is no other finite-\(\theta\) explosion.

Consider the reference one-dimensional diffusion

\[
dY=(\log H)'(Y)d\theta+\sqrt{2\tau}\,dB.
\tag{S25}
\]

Its scale derivative is \(s'(y)=H(y)^{-1/\tau}\) and its speed density is \(H(y)^{1/\tau}/\tau\). At the upper face,

\[
s'(y)\asymp(u-y)^{-m_+/\tau}.
\]

If \(\tau>m_+\), the scale has a finite upper endpoint. Moreover,

\[
[s(u)-s(y)]\,H(y)^{1/\tau}/\tau\asymp u-y,
\]

which is integrable. The elementary one-dimensional scale/Green test therefore makes the upper endpoint accessible in finite \(\theta\). More concretely, choose any artificial interior lower endpoint \(v\lt r(k_0)\). The probability of reaching \(u\) before \(v\) is

\[
\frac{s(r(k_0))-s(v)}{s(u)-s(v)}>0,
\tag{S26}
\]

and the corresponding exit time is finite on that event. Thus some finite deterministic \(T\) has positive probability of this event occurring before \(T\).

The additional adapted drift \(b_\theta\) in (S24) is uniformly bounded. Girsanov's theorem on the stopped interval \([0,T]\) has a strictly positive density satisfying Novikov's condition. It preserves positivity of the event in (S26). On this event, \(r\to u\) while staying above \(v\). Near \(u\), \((\log H)'(r)=-m_+/(u-r)+O(1)\). The radial equation (S24), bounded \(b_\theta\), and continuous finite-time Brownian limit imply

\[
\int^{\theta_*}\frac{d\theta}{u-r(\theta)}\lt \infty.
\tag{S27}
\]

Otherwise the negative singular radial drift could not have a finite radial limit. Since \(0\lt w_i\le1\), all individual drift integrals in (S23) are finite. Their martingales have bounded quadratic variation up to \(\theta_*\lt \infty\). Every \(k_i\) therefore has a finite limit at the face.

Finally,

\[
t_* =\int_0^{\theta_*}\frac{H(r(\theta))}{A(k(\theta))}\,d\theta
\le\frac{\|H\|_\infty}{\sum_i\lambda_ic_i}\,\theta_*\lt \infty.
\tag{S28}
\]

This is hitting in physical time, not merely in an artificial clock. The lower endpoint is identical. Since every point has positive chance of killing in some finite time, an invariant probability for the irreducible minimal killed process cannot exist. This completes S2 and S1.

## 10.3. An explicit one-player unsafe example

Take \(N=1\), \(a=0\), \(\gamma=1\), \(\sigma>0\), and \(\lambda=1\). On \((-1,1)\),

\[
J(x)=\frac{\sigma+x^2}{1-x^2},\qquad
dx=-\frac{2(1+\sigma)x}{(1-x^2)^2}\,dt
 +\sqrt{\frac{2\tau(\sigma+x^2)}{1-x^2}}\,dW.
\tag{S29}
\]

For \(\tau>1\), both physical scale endpoints are finite, and

\[
\mathbb P_x(X_T=1)
=\frac{\displaystyle\int_{-1}^x
\left(\frac{\sigma+y^2}{1-y^2}\right)^{1/\tau}dy}
{\displaystyle\int_{-1}^1
\left(\frac{\sigma+y^2}{1-y^2}\right)^{1/\tau}dy}.
\tag{S30}
\]

The exit time \(T\) is finite almost surely in this one-dimensional example. Its speed density is proportional to \(J^{-1-1/\tau}\), which is integrable, while the boundary remains accessible. This is a direct counterexample to replacing the safety proof by formal invariant-density normalization.

## 10.4. A reversibility obstruction for unequal private temperatures

Keep the same class but give player \(i\) a positive temperature \(\tau_i\): replace the diffusion coefficient in (S1) by \(\sqrt{2\tau_i\lambda_iJ_i}\).

**Proposition S3.** If \((\log H)''\) is not identically zero, a positive \(C^2\) density making this diffusion reversible exists only if all temperatures \(\tau_i\) are equal. Under (S3), this nonzero-curvature condition necessarily holds. For equal temperatures the formal reversible density is (S7), and the preceding threshold determines whether it is the invariant law of the conservative minimal process.

**Proof.** Reversibility of a diagonal smooth elliptic generator implies zero stationary probability current, and hence

\[
\partial_i\log\rho=-(1+1/\tau_i)\partial_iP.
\tag{S31}
\]

Equality of cross derivatives requires

\[
\left(\frac1{\tau_i}-\frac1{\tau_j}\right)
\partial_{ij}P=0.
\]

For distinct \(i,j\), \(\partial_{ij}P=-(\log H)''(r)\). The asserted conclusion follows. A finite-interval denominator with the two positive boundary exponents in (S3) cannot have identically affine logarithm. For \(N=1\), the condition is vacuous. This proposition excludes reversible laws, not all possible nonequilibrium invariant laws with circulating currents. \(\square\)

## 10.5. Stationary small-noise concentration

For the original LQ model \(P\) is proper and has a finite nonempty set of global minima. The exact density (S2) therefore implies weak-noise concentration on those global minima. The small-noise limit is taken **after** the long-time equilibrium limit; this statement does not interchange \(t\to\infty\) with \(\tau\downarrow0\), and it gives no mixing-time bound.

A general Laplace principle suffices. For every closed set separated from the minimizing set and having a positive potential gap \(\Delta\),

\[
\limsup_{\tau\downarrow0}\tau\log\pi_\tau(F)\le-\Delta.
\tag{S32}
\]

To prove it, upper-bound the numerator by the gap times an integrable fixed-temperature reference measure and lower-bound the normalizer by a small ball on which the excess potential is at most an arbitrary \(\varepsilon>0\). Let \(\varepsilon\downarrow0\). The factor \(Q^{-1}\) in (S2) only changes pre-exponential weights. Section 12 identifies the globally minimizing equilibria and their social costs; Section 13 supplies the degenerate Laplace coefficients.

If the global minima are nondegenerate, their small-noise weights are proportional to \((\det\nabla^2P)^{-1/2}\), because their common \(Q^{-1}\) factor cancels. Degenerate quartic/sextic minima require the full local reduced-potential and coordinate Jacobian, so a Hessian determinant alone is invalid. Theorem A4 below proves that every degenerate local minimum in this game is uniquely globally minimizing.


The zero-current computation, reversible Dirichlet-form construction, scale test, Girsanov change of measure, and spectral-semigroup argument are established tools [R13, R26–R28]. Their use here identifies the exact law and the necessary and sufficient safety threshold of the specified private-cost exploration rule. In particular, integrability of the formal density alone is insufficient, as the explicit unsafe example demonstrates.


# 11. Multiple coupled constraints: a sharp polytope threshold

Singular repulsion from several polyhedral walls and the associated local normal/Bessel analysis have prior treatments, notably Lépingle [R31]. The extension below concerns the variable anisotropic private-cost diffusion and its original physical time; it does not propose a new general multiple-wall boundary method.

The common-denominator cancellation does not require the denominator to depend on one aggregate. The following extension has multiple independent constraint normals, with no scalar aggregate reduction assumed.

Let \(\Omega\subset\mathbb R^N\) be a nonempty bounded full-dimensional open convex polytope. Use an irredundant list of its distinct facets,

\[
\Omega=\{x:s_j(x)>0,\ 1\le j\le M\},\qquad
s_j(x)=n_j\cdot x-b_j,\qquad \|n_j\|=1.
\tag{P1}
\]

Here \(n_j\) points inward. Let

\[
H(x)=h(x)\prod_{j=1}^M s_j(x)^{m_j},\qquad m_j>0,
\tag{P2}
\]

where \(h>0\) is \(C^3\) on a neighborhood of \(\overline\Omega\). Let each \(f_i>0\) be \(C^3\) on a neighborhood of the compact projection of \(\overline\Omega\) onto coordinate \(i\). Fix arbitrary \(\lambda_i>0\), and set

\[
J_i(x)=\frac{f_i(x_i)}{H(x)},\qquad
Q(x)=\frac{\prod_i f_i(x_i)}{H(x)},\qquad P=\log Q.
\tag{P3}
\]

**Theorem S4 (sharp facet-by-facet safety for multiple constraints).** The minimal local solution of

\[
dx_i=-\lambda_i\partial_iJ_i(x)\,dt
        +\sqrt{2\tau\lambda_iJ_i(x)}\,dW_i
\tag{P4}
\]

satisfies the following conclusions.

1. It is conservative from every point of \(\Omega\) if and only if
   \[
   \tau\le\min_{1\le j\le M}m_j.
   \tag{P5}
   \]
   When (P5) holds, its unique invariant probability is \(Z^{-1}Q^{-1-1/\tau}dx\); the diffusion is reversible, and the law from every initial point converges to it in total variation.
2. If \(\tau>m_j\), every nonempty relatively open patch whose closure lies in the relative interior of facet \(j\) is reachable at the lifetime, in finite physical time, with positive probability from every initial point of \(\Omega\). The hit can occur before reaching any other facet.

There is no claim about a separate corner-hitting exponent. The sufficient direction excludes all finite-time boundary hits, including corners, by treating all facets together. The necessary direction is proved at an ordinary relative-interior facet patch. Irredundancy matters: if several listed factors vanish on the same geometric facet, first add their exponents to obtain that facet's effective order.

## 11.1. Exact reversibility and conservativity

Identity (S8) remains valid for **arbitrary** common \(H(x)\): for an own-coordinate derivative, all factors \(f_l(x_l)\) with \(l\ne i\) are constant. Consequently (S10)--(S13) hold unchanged. The normalizer is finite because \(\Omega\) is bounded, all \(f_i\) are bounded above and below by positive constants there, and \(H\) is bounded.

For a cutoff \(\chi(s_j(x))\) near facet \(j\), its energy is bounded by

\[
\mathcal E(\chi,\chi)
\le C\int_{\Omega}
s_j(x)^{m_j/\tau}|\chi'(s_j(x))|^2\,dx
\le C'\int_0^{c_j}v^{m_j/\tau}|\chi'(v)|^2\,dv.
\tag{P6}
\]

The first inequality absorbs the remaining nonnegative slack powers, \(h\), and all numerator factors into bounded coefficients. The second follows by coarea: the \((N-1)\)-dimensional volumes of sections of a bounded polytope are uniformly bounded. This estimate holds even near intersections with other facets; no disjoint-face neighborhood assumption is needed for this direction.

For \(m_j/\tau>1\), use the ordinary thin cutoff in Section 10.2.4. For equality use the logarithmic cutoff (S18). Multiplying the finitely many cutoffs gives \(v_n\in C_c^\infty(\Omega)\), \(0\le v_n\le1\), with \(v_n\to1\) in \(L^2(\pi)\) and energy tending to zero. The product energy is at most a fixed finite multiple of the sum of the individual energies. The argument of Sections 10.2.5–10.2.6 proves conservativity, invariance, uniqueness, and convergence from all points. Thus (P5) suffices.

## 11.2. Localization at one unsafe facet

Suppose \(\tau>m_j=:m\). Choose a point \(x_*\) in the specified relative-interior facet patch. Take a small cylinder with coordinates

\[
v=s_j(x)>0,\qquad y=(I-nn^\top)(x-x_*),\qquad n=n_j,
\tag{P7}
\]

such that its closure meets no other facet and its lower face \(v=0\) lies inside the patch. On this cylinder,

\[
\nabla\log H(x)=\frac{mn}{v}+B(x),
\tag{P8}
\]

where \(B\) is smooth and bounded. Put \(M(x)=\operatorname{diag}(\lambda_i f_i(x_i))\), \(A(x)=n^\top M(x)n\), and \(\ell_i(x_i)=(\log f_i)'(x_i)\). These coefficients and derivatives are bounded on the cylinder, while \(M\) and \(A\) are uniformly positive.

With the clock \(d\theta=A/H\,dt\), (P4) becomes

\[
dx=\left[\frac{mM n}{A v}+c(x)\right]d\theta
       +\sqrt{2\tau}\,\frac{M^{1/2}}{\sqrt A}\,dB_\theta,
\qquad
c=\frac{M}{A}(B-\ell).
\tag{P9}
\]

In particular,

\[
dv=\left(\frac m v+b_\theta\right)d\theta
             +\sqrt{2\tau}\,dW_\theta,
\qquad |b_\theta|\le K,
\tag{P10}
\]

and the tangential equation has a bounded multiple of \(1/v\) as its only singular drift, with bounded diffusion and bounded remaining drift.

To justify a quantitative local comparison without assuming independence of normal and tangential noise, extend the smooth bounded coefficients \(M\) and \(c\) outside the tangential cylinder, preserving uniform positive definiteness and the form (P9), for \(0\lt v\lt v_0\). This is an auxiliary extension only; pathwise uniqueness identifies it with the original process up to leaving the cylinder. Its normal equation still has the form (P10) with a uniform \(K\), and all tangential coefficients multiplying \(1/v\), the regular drift, and the diffusion are globally bounded in the auxiliary tangential variables.

Start at \((v,y)=(\varepsilon,0)\), where \(2\varepsilon\lt v_0\), and stop at

\[
\zeta=L\varepsilon^2\wedge\tau_{v=0}\wedge\tau_{v=2\varepsilon}.
\tag{P11}
\]

The reference normal process \(dV=(m/V)d\theta+\sqrt{2\tau}\,dW\) has dimension \(1+m/\tau\in(1,2)\). Its scale function is proportional to \(v^{1-m/\tau}\). Its probability from \(\varepsilon\) of reaching zero before \(2\varepsilon\) is

\[
p_0=1-2^{-(1-m/\tau)}>0.
\tag{P12}
\]

By Brownian scaling and finite exit time from \((0,2)\), there exists a finite \(L\), depending only on \(m,\tau\), such that the reference process reaches zero before both \(2\varepsilon\) and \(L\varepsilon^2\) with probability at least \(p_0/2\). The bounded adapted drift in (P10) can be removed by Girsanov. If \(Z\) is the change-of-measure density on this stopped time interval, the elementary exponential-martingale estimate gives

\[
\mathbb E Z^2\le\exp\!\left(\frac{K^2L\varepsilon^2}{2\tau}\right).
\]

Cauchy--Schwarz consequently gives the lower bound

\[
\mathbb P(\tau_{v=0}\lt \tau_{v=2\varepsilon},\ \tau_{v=0}\le L\varepsilon^2)
\ge \frac{p_0^2}{4}
\exp\!\left(-\frac{K^2L\varepsilon^2}{2\tau}\right).
\tag{P13}
\]

The event in (P13) alone need not keep the tangential coordinates in the cylinder. That missing localization is addressed next.

## 11.3. Tangential displacement remains small with high probability

Stop (P10) at \(\zeta\). Initially also stop at \(v=\delta>0\) and \(\|y\|=R\). The normal martingale then has mean zero and its stopped normal coordinate lies in \([0,2\varepsilon]\). The estimates below are uniform in these extra stops. The tangential maximal estimate shows that the probability of reaching \(R\) tends to zero as \(R\to\infty\); then monotone convergence permits \(\delta\downarrow0\). This both justifies the auxiliary process up to \(\zeta\) and yields

\[
m\,\mathbb E\int_0^\zeta\frac{d\theta}{v_\theta}
\le\varepsilon+KL\varepsilon^2.
\tag{P14}
\]

In particular the singular drift integral is finite almost surely. Let \(d>0\) be the tangential cylinder radius. The tangential displacement has three terms: a bounded multiple of the integral in (P14), a regular drift of size \(O(L\varepsilon^2)\), and a martingale with expected quadratic variation \(O(L\varepsilon^2)\). Markov's inequality and the \(L^2\) maximal inequality therefore imply, for small enough \(\varepsilon\),

\[
\mathbb P\left(\sup_{0\le\theta\le\zeta}\|y_\theta\|\ge d\right)
\le C_1\frac{\varepsilon+KL\varepsilon^2}{md}
     +C_2\frac{L\varepsilon^2}{d^2}
\longrightarrow0.
\tag{P15}
\]

The constants are uniform in \(\varepsilon\). Choose \(\varepsilon\) so small that (P15) is less than half the positive lower bound in (P13). There is then positive probability of reaching the specified facet patch before leaving the cylinder, before reaching height \(2\varepsilon\), and before finite time \(L\varepsilon^2\). On this event the auxiliary coefficients agree with the original coefficients throughout.

Equation (P14) also proves that every coordinate has a finite limit at the face. The physical time is finite because \(dt=(H/A)d\theta\) and \(H/A\) is bounded above on the local cylinder. Thus the hit occurs at the original SDE lifetime, with no policy-coordinate explosion and no visit to another facet.

## 11.4. From an arbitrary initial point to the local patch

The local success probability remains positive for starting points in a sufficiently small interior ball around \((\varepsilon,0)\); alternatively, the same bounds above can be made uniform for normal heights between \(\varepsilon\) and \(1.1\varepsilon\) and tangential positions of norm at most \(d/4\).

From any initial point in the connected polytope, choose a compact interior tube joining that point to this ball. Coefficients are bounded and uniformly elliptic on a slightly larger compact tube. The positivity of the killed local elliptic transition density, or a finite chain of the usual interior-ball hitting events, gives positive probability of entering the ball before leaving the tube. The strong Markov property then supplies the positive probability of hitting the specified facet patch. This proves the necessary direction of S4 and the facet-specific conclusion.

The proof is local at the relative interior of the unsafe facet and does not infer a corner law from a one-dimensional normal coordinate. The complete threshold follows because the safe direction already treats intersections of any number of facets.


# 12. Global selection, efficiency reversal, and population limits

The stationary law in S1 selects minima of the ordinal potential, whereas social cost is the sum of private values. These two objectives have different orderings. We first solve the global potential comparison, then use the exact invariant law to compare stationary limits. All large-population statements below keep \(\sigma>0\) and \(0\lt \gamma\le1\) fixed. The stationary asymptotics additionally keep \(q=1+1/\tau\) fixed.

## 12.1. Global candidate screening

**Proposition G1 (exchange screening).** At every global minimum, \(\sigma_i>\sigma_j\) implies \(|k_i|\ge|k_j|\). In particular, a strictly high coordinate at a global minimum must belong to a player with maximum private state-cost coefficient. Thus the only global candidates are the all-low branch, the one-high branches of maximum-cost players, and the shared-maximum endpoint when it passes the exact test in T9.

**Proof.** Exchanging coordinates \(k_i=x\) and \(k_j=y\) leaves their sum and the denominator unchanged. The two numerator factors satisfy
\[
 (\sigma_i+x^2)(\sigma_j+y^2)
 -(\sigma_i+y^2)(\sigma_j+x^2)
 =(\sigma_i-\sigma_j)(y^2-x^2).
 \tag{G.1}
\]
If \(\sigma_i>\sigma_j\) and \(|x|\lt |y|\), the exchange strictly decreases \(Q\), contradicting global minimality. At an interior one-high equilibrium, the high magnitude is greater than \(z\) and every low magnitude is less than \(z\). T9 excludes two strictly high coordinates at a local minimum. The remaining list follows from its exhaustive classification. \(\square\)

The screening is an exact global exclusion; it does not assert that every surviving local minimum is global.

## 12.2. A unique Maxwell point and best-to-worst equilibrium reversal

**Theorem G2 (unique symmetric Maxwell transition).** Fix \(N\ge3\), \(\sigma_i=\sigma>0\), and \(0\lt \gamma\le1\). Let
\[
 c=\frac1{\gamma\sigma},\qquad A=\frac a{\sqrt\sigma},
\]
and use \(F_m,t_1,A_1,A_0\) from T5. For \(a\ge0\), there is exactly one \(A_M\in(A_1,A_0)\) with the following properties:

1. For \(0\le A\lt A_M\), the symmetric all-low equilibrium is the unique global minimum of \(Q\).
2. At \(A=A_M\), the symmetric equilibrium and the \(N\) permutations of the stable one-high equilibrium are precisely the global minima.
3. For \(A>A_M\), precisely those \(N\) one-high equilibria are global minima.

The all-low equilibrium selected below \(A_M\) has the least \(C\) among all feedback Nash equilibria. The one-high equilibria selected above \(A_M\) have the greatest \(C\) among all feedback Nash equilibria. Reflection gives the corresponding statements for \(a\lt 0\).

**Proof.** T7 and T9 leave the symmetric low minimum and, when present, the increasing one-high roots as the only possible global minima. The latter have the same potential by permutation symmetry. In the coexistence interval \(A_1\lt A\lt A_0\), let \(t_\ell(A)\) solve \(F_0(t_\ell)=A\), and let \(t_h(A)>t_1\) be the increasing root of \(F_1(t_h)=A\). Since
\[
 F_1(t)=F_0(t)+2\sinh t
\]
and \(F_0\) is decreasing, \(t_h>t_\ell\). Put
\[
 \Delta(A)=P(k_h(A))-P(k_\ell(A)).
\]
Envelope differentiation along stationary profiles gives
\[
 \frac{dP}{da}=\frac{2\gamma r}{1-\gamma r^2}=\frac1z,
 \qquad
 \Delta'(A)=\operatorname{sech}t_h-\operatorname{sech}t_\ell\lt 0.
 \tag{G.2}
\]
At \(A_1\), the fold profile is not a local minimum, whereas the low profile is the only local minimum. Properness implies that it is global and that \(\Delta(A_1)>0\); equality would make the fold global and hence local. At \(A_0\), the merged symmetric profile is not a local minimum for \(N\ge3\), whereas the high profiles are the only local minima. Therefore \(\Delta(A_0)\lt 0\). The continuous strictly decreasing difference has exactly one zero. Outside coexistence the only type of local minimum is necessarily global.

At every feedback equilibrium the first-order identities are
\[
 k_iD+\gamma r(\sigma+k_i^2)=0.
\]
Summing and dividing only by \(D>0\) gives the identity valid at every \(a\),
\[
 \gamma r\,C(k)=a-r.
 \tag{G.3}
\]
For \(a\ne0\), every equilibrium has \(r\ne0\), so
\[
 C(k)=\frac{a-r}{\gamma r}.
 \tag{G.4}
\]
At \(a=0\), the unique equilibrium is \(k=0\), \(r=0\), with \(C=N\sigma\), and the undivided identity (G.3) remains valid.

For \(a>0\), (G.4) strictly decreases with \(r\). The closed loop
\(r=\sqrt{z^2+\gamma^{-1}}-z\) strictly decreases with \(t\). Below \(A_0\), any mixed profile satisfies
\[
 F_m(t)=F_0(t)+2m\sinh t>F_0(t),
\]
so its parameter exceeds \(t_\ell\). Hence the low profile minimizes \(C\) among all equilibria. For every \(m\ge1\), \(F_m(t)\ge F_1(t)\). Beyond \(t_h\), the increasing branch of \(F_1\) is greater than \(A\); therefore no equilibrium has \(t>t_h\). The high profile maximizes \(C\). The comparison also includes the symmetric high profile \(m=N\) above \(A_0\), and counts merged labels and folds only as their actual policy vectors. \(\square\)

For \(N=2\), the switch is continuous at \(A_0\): the unique low minimum is followed by two symmetry-related one-high minima, and the single merged minimum at \(A_0\) is quartic. No first-order coexistence interval is asserted in that case. For \(N\ge3\), \(\Delta(A_M)=0\), with the two strictly specified scalar roots, is an exact one-dimensional definition of the transition. Its strictly negative derivative gives a monotone certification procedure, without a uniform bit-complexity claim near degeneracy.

## 12.3. Diverging inefficiency at the transition

**Theorem G3 (population scale of the Maxwell transition).** For fixed \(\sigma,\gamma\), as \(N\to\infty\),
\[
 \frac{a_M(N)^2}{N\sigma}=\log N+\log\log N+o(1).
 \tag{G.5}
\]
At that point, the two equilibrium types satisfy
\[
 \frac{C_{\mathrm{low}}}{N\sigma}\longrightarrow1,
 \qquad
 \frac{C_{\mathrm{high}}}{N\sigma\log N}\longrightarrow1,
 \qquad
 \frac{C_{\mathrm{high}}}{C_{\mathrm{low}}}\sim\log N.
 \tag{G.6}
\]
The centralized optimum \(C_{\mathrm{opt}}=\min_{\mathcal D}C\) also satisfies \(C_{\mathrm{opt}}/(N\sigma)\to1\). In the different regime of fixed \(N\) and \(a\to\infty\), the selected equilibrium has \(C\sim a^2\), while \(C_{\mathrm{opt}}\sim a^2/N\).

**Proof.** Write \(b=A^2/N\), and first take
\[
 \tfrac12\log N\le b\le2\log N.
\]
These levels lie in coexistence for all sufficiently large \(N\): evaluation of the one-high aggregate at \(e^t=\sqrt N\) gives
\(A_1\le2\sqrt N+O(N^{-1/2})\), whereas \(A_0=N+O(1)\). Set
\(x=e^{-t_\ell}\), \(h=e^{t_h}\), and \(y=r/\sqrt\sigma\). Uniformly on the indicated range,
\[
 y=cx+O(x^3)\quad\text{on the low branch},\qquad
 y=\frac c h+O(h^{-3})\quad\text{on the high branch}.
\]
The aggregate equations become
\[
 A=(N+c)x+O(x^3),\qquad
 A=h+\frac{N-1+c}{h}+O(h^{-3}).
 \tag{G.7}
\]
The second equation uses the outer increasing root. Hence
\[
 h=A[1+O(b^{-1})],\qquad
 x=\frac A{N+c}+O(A^3/N^4).
\]
Substitution into the potential yields the uniform expansions
\[
 \begin{aligned}
 P_{\mathrm{low}}-N\log\sigma&=b+o(1),\\
 P_{\mathrm{high}}-N\log\sigma&=\log(Nb)+O(b^{-1}).
 \end{aligned}
 \tag{G.8}
\]
For the first expansion the error is \(O(b^2/N)\). For the second, use
\(\log(1+h^2)+(N-1)\log(1+h^{-2})-\log D\) and \(h/A=1+O(b^{-1})\). Thus \(\Delta\) is positive at \(b=\frac12\log N\) and negative at \(b=2\log N\). Its unique zero lies in this range and obeys
\[
 b=\log N+\log b+o(1).
\]
This first implies \(b/\log N\to1\), and then proves (G.5).

Equations (G.4) and (G.7), or directly
\(C_{\mathrm{low}}=N\sigma(1+x^2)/D\), give
\[
 C_{\mathrm{low}}/(N\sigma)\to1,\qquad
 C_{\mathrm{high}}/(N\sigma b)\to1.
\]
For the centralized cost, \(C_{\mathrm{opt}}\ge N\sigma\), while the feasible equal allocation \(k_i=-a/N\), with \(r=0\), gives
\[
 C_{\mathrm{opt}}\le N\sigma+\frac{a^2}{N}
                 =N\sigma+\sigma b.
\]
This proves the centralized limit and (G.6).

For fixed \(N\) and large \(a\), the outer high branch gives \(C\sim a^2\). Conversely, \(|r|\lt \gamma^{-1/2}\) and Cauchy–Schwarz yield
\[
 \sum_i k_i^2\ge\frac{(a-r)^2}{N},
\]
so \(C_{\mathrm{opt}}\ge a^2/N+O(a)\). Comparison with \(r=0\) gives the matching upper bound. The ratio therefore tends to \(N\). \(\square\)

## 12.4. A weighted-product formula for the exact stationary law

**Proposition G4 (stationary product representation).** Let \(0\lt \tau\le1\), \(q=1+1/\tau\), and \(\sigma_i=\sigma\). Define \(X_i=-k_i\), \(R=a-\sum_iX_i\), and
\[
 f_q(x)=\frac{\Gamma(q)}{\sqrt\pi\,\Gamma(q-1/2)}
        \sigma^{q-1/2}(\sigma+x^2)^{-q}.
 \tag{G.9}
\]
The stationary distribution in S1 is exactly the law of independent \(f_q\) variables, reweighted and normalized by
\[
 W(R)=(1-\gamma R^2)^q\mathbf1_{\{|R|\lt \gamma^{-1/2}\}}.
 \tag{G.10}
\]
Under the unweighted one-variable law,
\[
 \mathbb EX_i=0,\qquad
 v:=\operatorname{Var}X_i=\frac\sigma{2q-3},\qquad
 f_q(x)\sim c_qx^{-2q},
 \quad c_q=\frac{\Gamma(q)\sigma^{q-1/2}}
 {\sqrt\pi\,\Gamma(q-1/2)}.
 \tag{G.11}
\]

**Proof.** Substitute the product expression for \(Q^{-q}\) into (S2). The normalizing factors in (G.9) are constants and cancel on reweighting. The mean is zero by symmetry; the normalizer and variance follow from the beta integral after \(x=\sqrt\sigma\,u\). The tail follows directly from the density. \(\square\)

The policy coordinates are not independent after reweighting. This exact algebraic representation is the basis for the next application of local heavy-tail theory.

## 12.5. The continuous weighted-window estimate and its event decomposition

**Lemma G5 (fixed-law window decomposition).** Fix \(q\ge2\), \(\sigma>0\), and independent \(X_i\) with density (G.9). Let \(S_N=\sum_iX_i\), and let \(a_N>0\) satisfy
\[
 c_1\log N\le\frac{a_N^2}{Nv}\le c_2\log N
\]
for two fixed positive constants. Put
\[
 G_N=\frac1{\sqrt{2\pi Nv}}e^{-a_N^2/(2Nv)},\qquad
 B_N=Nf_q(a_N),\qquad
 h_N=\frac{\sqrt N}{(\log N)^2},\qquad
 \delta_N=(\log N)^{-1/4}.
 \tag{G.12}
\]
Define the events
\[
 \mathcal S_N=\{\max_i|X_i|\le h_N\},\qquad
 \mathcal B_N=\{\max_iX_i>(1-\delta_N)a_N\}.
\]
For every nonnegative continuous, nonzero, compactly supported weight \(W\),
\[
 \begin{aligned}
 \mathbb E W(a_N-S_N)&\sim(G_N+B_N)\int W(r)\,dr,\\
 \mathbb E[W(a_N-S_N);\mathcal S_N]&\sim G_N\int W(r)\,dr,\\
 \mathbb E[W(a_N-S_N);\mathcal B_N]&\sim B_N\int W(r)\,dr.
 \end{aligned}
 \tag{G.13}
\]
The two events are disjoint for large \(N\); their complement contributes \(o(G_N+B_N)\). For every fixed continuous test function \(\varphi\) on the support of \(W\), the three expressions with \(W\varphi\) in place of \(W\) equal, respectively,
\[
 \begin{aligned}
 &(G_N+B_N)\int W\varphi+o(G_N+B_N),\\
 &G_N\int W\varphi+o(G_N),\\
 &B_N\int W\varphi+o(B_N).
 \end{aligned}
 \tag{G.14}
\]
The additive errors in (G.14) include signed tests with zero integral.

**Proof of the total window estimate.** Mogul’skii [R19, Theorem 2.1] gives, for every fixed \(\Delta>0\), uniformly at these \(a_N\) and bounded shifts \(r\),
\[
 \mathbb P\{S_N\in[a_N+r,a_N+r+\Delta)\}
 \sim\Delta(G_N+B_N).
 \tag{G.15}
\]
Its nonlattice hypothesis follows from the positive density. The right-tail regular-variation index is \(\beta=2q-1>2\). Its local regularity follows from
\(f_q(x)\sim c_qx^{-\beta-1}\), uniformly under bounded shifts. The left-tail truncated second moment is
\(O(t^{-(2q-3)})=o(1/\log t)\). Writing \(V(t)=\mathbb P(X\ge t)\), the local condition is
\[
 V(t)-V(t+\Delta)
 =\mathbb P(t\le X\lt t+\Delta)
 \sim\frac{\Delta\beta V(t)}{t}.
\]
The original Russian printing of condition [D] on p. 839 reverses this difference while retaining a positive right-hand side. The positive difference above is the condition consistent with a decreasing tail; the two-term probability formula in Theorem 2.1 on p. 840 has the positive sign used in (G.15). Both terms in (G.15) change by \(1+o(1)\) under bounded shifts. Step-function upper and lower approximation of \(W\) proves the first line of (G.13). This invokes a fixed-window theorem and does not differentiate interval probabilities.

**Proof of the small-coordinate term.** Truncate each density to \(|x|\le h_N\), without renormalizing. For \(|t|\le C\sqrt{\log N/N}\), set
\[
 M_N(t)=\int_{-h_N}^{h_N}e^{tx}f_q(x)\,dx.
\]
Taylor expansion, using \(|t|h_N=o(1)\), gives uniformly
\[
 N\log M_N(t)=\frac{Nv t^2}{2}+o(1).
 \tag{G.16}
\]
Indeed,
\[
 N\mathbb P(|X|>h_N)
 =O\!\left(N^{3/2-q}(\log N)^{4q-2}\right)=o(1).
\]
The missing second-moment contribution, multiplied by \(Nt^2\), is \(o(1)\). The Taylor remainder is bounded by
\[
 CN|t|^3\mathbb E[|X|^3;|X|\le h_N],
\]
where the truncated third moment is \(O(\log N)\) for \(q=2\) and \(O(1)\) for \(q>2\); the remainder tends to zero. The first two differentiated expansions have errors negligible on the mean and variance scales required below.

Take \(t=a_N/(Nv)\). Under the normalized tilted truncated density, the sum has mean \(a_N+o(\sqrt N)\), variance \(Nv[1+o(1)]\), and a uniform local central limit theorem. Here are the needed Fourier bounds. The one-variable tilted density converges in \(L^1\) to \(f_q\); its centered third absolute moment is \(O(\log N)\), and its total variation is uniformly bounded. Fourier inversion splits into quadratic control near zero, a fixed strict characteristic-function gap away from zero supplied by \(L^1\) convergence, and a uniform \(O(|u|^{-1})\) bound at high frequencies. It follows that the sum density is
\((2\pi Nv)^{-1/2}[1+o(1)]\) on any fixed bounded window around \(a_N\). Undoing the tilt, with \(tr=o(1)\) for bounded \(r\), proves the second line of (G.13).

**Proof of the one-large-coordinate term.** For a fixed \(i\), condition on \(S_{-i}=\sum_{j\ne i}X_j\). Since \(\delta_Na_N/\sqrt N\to\infty\), Chebyshev’s inequality yields
\[
 \mathbb P\{|S_{-i}|\le\delta_Na_N/2\}\to1.
\]
On that event,
\[
 \frac{f_q(a_N-S_{-i}-r)}{f_q(a_N)}\to1
\]
uniformly for bounded \(r\), and the required coordinate exceeds \((1-\delta_N)a_N\). Conversely, on the latter coordinate event its density is at most \(Cf_q(a_N)\); integration over the complementary \(S_{-i}\) event contributes \(o(f_q(a_N))\). Each index therefore contributes
\(f_q(a_N)\int W[1+o(1)]\).

Double-large-coordinate intersections are negligible. The density of the sum of the other \(N-2\) variables is bounded by \(C/\sqrt N\), by the same Fourier argument without truncation. Their combined weighted contribution is consequently at most
\[
 \frac{CN^2}{\sqrt N}
 \mathbb P\{X>(1-\delta_N)a_N\}^2
 =o\bigl(Nf_q(a_N)\bigr).
 \tag{G.17}
\]
The ratio to the last scale is
\(O(N^{3/2-q}(\log N)^{1-q})\to0\). Inclusion-exclusion proves the last line of (G.13). Subtracting the two disjoint nonnegative contributions from the total estimate gives the negligible complement. Applying the same uniform bounds to fixed signed continuous test functions gives (G.14). \(\square\)

The total estimate is an application of classical continuous local large-deviation theory [R19]. Critical Gaussian/large-jump competition and its mixture laws are known more broadly [R20–R23]. The decomposition above states and proves the additional event and weighting details needed for this invariant policy law.

## 12.6. The exact noisy critical window

**Theorem G6 (stationary collective and single-controller mixture).** Fix \(0\lt \tau\le1\), \(q=1+1/\tau\), \(\sigma>0\), \(0\lt \gamma\le1\), and \(s\in\mathbb R\). Set
\[
 \frac{a_N^2}{N\sigma}
 =\log N+\frac{2q}{2q-3}\log\log N+s,
 \tag{G.18}
\]
and define
\[
 K_q=\sqrt{\frac{2q-3}{2}}\frac{\Gamma(q-1/2)}{\Gamma(q)},
 \qquad
 p_q(s)=\frac1{1+K_qe^{-(q-3/2)s}}.
 \tag{G.19}
\]
Under the unique stationary policy law,
\[
 \frac{\max_i(-k_i)}{a_N}
 \Longrightarrow\operatorname{Bernoulli}(p_q(s)).
 \tag{G.20}
\]
Jointly, \(R=a_N+\sum_i k_i\) converges to the density
\[
 \frac{W(r)}{\int W(u)\,du},\qquad
 W(r)=(1-\gamma r^2)^q\mathbf1_{\{|r|\lt \gamma^{-1/2}\}},
 \tag{G.21}
\]
independently of that Bernoulli variable. In the component having a large coordinate, its index is uniform among players and it is the unique coordinate of order \(a_N\).

**Proof.** Direct substitution of (G.18) into (G.12) gives
\[
 \frac{G_N}{B_N}\longrightarrow K_qe^{-(q-3/2)s}.
\]
Apply G5 with (G.10). On \(\mathcal S_N\), \(\max_i|X_i|/a_N\to0\). In the one-large-coordinate term, the proof of G5 gives the distinguished coordinate divided by \(a_N\) tending to one: the other-coordinate sum is \(o(a_N)\), and its conditional product law is unchanged asymptotically on every event whose probability tends to one under the \((N-1)\)-fold product law. In particular the remaining maximum is \(o(a_N)\), because
\[
 N\mathbb P(|X|>\epsilon a_N)\to0
 \quad\text{for every fixed }\epsilon>0.
\]
This establishes uniqueness of the large coordinate. Exchangeability gives its uniform index. Testing both terms in G5 against any bounded continuous function of \(R\) gives the same \(W\)-normalized marginal in each component, proving joint convergence and independence. \(\square\)

The logarithmic correction can be written
\[
 \frac{2q}{2q-3}=\frac{2(1+\tau)}{2-\tau}.
 \tag{G.22}
\]
Its value ranges from the small-noise limit \(1\) to \(4\) at the largest safe noise \(\tau=1\). The theorem is for each fixed \(\tau\); (G.22) does not supply uniform asymptotics as \(\tau\downarrow0\).

## 12.7. Distributional social-cost amplification

**Theorem G7 (welfare in the two stationary components).** In the setting of G6, conditional on the event \(\mathcal S_N\),
\[
 \frac{C}{N\sigma}
 \Longrightarrow\frac{1+1/(2q-3)}{1-\gamma R^2}.
 \tag{G.23}
\]
Conditional on \(\mathcal B_N\),
\[
 \frac{C}{N\sigma\log N}
 \Longrightarrow\frac1{1-\gamma R^2},
 \tag{G.24}
\]
where \(R\) has (G.21). These are convergence-in-distribution statements, not assertions about expectations. Policies sampled from the stationary law need not be Nash equilibria.

**Proof.** Under the small-coordinate tilted product law,
\[
 \frac1N\sum_iX_i^2\longrightarrow v
\]
in probability, including after conditioning on a bounded sum window with weight \(W\). We justify the conditioning. For a fixed cap \(L\), mark one or two coordinates in the Fourier local central limit argument. When the marked coordinates lie in a fixed bounded set, the remaining-sum density divided by the full-sum density tends to one, uniformly on the support of \(W\). The conditional marked-coordinate density is uniformly bounded by a constant times the tilted one-variable density: the remaining-sum density is at most \(C/\sqrt N\), and the full-sum weighted window probability is at least \(c/\sqrt N\). This uniform domination first allows the compact cutoff in the marked coordinates to tend to infinity for the bounded statistic \(\min(X_i^2,L)\). Its conditional empirical first and second moments then converge to their product limits, which proves concentration of that capped empirical average.

To remove the cap, the tilt obeys \(|t|h_N=o(1)\), so the tilted density is at most \(2f_q(x)\) on its truncation interval for all large \(N\). The conditional expected discarded second moment is bounded by
\[
 C\mathbb E[X^2;|X|>\sqrt L],
\]
which tends to zero as \(L\to\infty\). Markov’s inequality finishes the conditional law of large numbers. Undoing the tilt on the bounded sum window changes the weights by \(1+o(1)\).

In the large-coordinate component, the other variables retain their product law in the probability-one sense established in G6. Their squared sum is \(O_{\mathbb P}(N)\), while the exceptional square is \(a_N^2[1+o_{\mathbb P}(1)]\). Now use
\[
 C=\frac{N\sigma+\sum_iX_i^2}{1-\gamma R^2},
 \qquad
 \frac{a_N^2}{N\sigma\log N}\to1.
\]
Together with the joint closed-loop convergence this gives (G.23)–(G.24). The limiting closed-loop law has no boundary atom, so division by \(1-\gamma R^2\) is justified by the continuous mapping theorem. No uniform integrability of the scaled total costs is claimed here. \(\square\)

## 12.8. Noncommuting stationary population and noise limits

**Theorem G8 (two different iterated stationary limits).** Fix \(s>0\), choose
\[
 \frac{a_N^2}{N\sigma}=\log N+\log\log N+s,
\]
and let \(\mu_{N,\tau}\) denote the stationary law in S1 for these parameters. For
\[
 E_N=\{\max_i(-k_i)>a_N/2\},
\]
one has
\[
 \lim_{N\to\infty}\lim_{\tau\downarrow0}\mu_{N,\tau}(E_N)=1,
 \qquad
 \lim_{\tau\downarrow0}\lim_{N\to\infty}\mu_{N,\tau}(E_N)=0.
 \tag{G.25}
\]

**Proof.** G3 places \(a_N\) above the unique Maxwell threshold for all sufficiently large \(N\). For each such fixed \(N\), small-noise concentration is supported on the high global minima. Their high gain equals \(a_N[1+o(1)]\) as \(N\to\infty\), so for all sufficiently large \(N\) every selected minimum lies strictly inside \(E_N\). The inner small-noise limit is therefore one.

For the other order keep \(\tau\), and hence \(q\), fixed. At the present \(a_N\), direct substitution gives
\[
 \frac{G_N}{B_N}
 \sim K_qe^{-(q-3/2)s}(\log N)^{3/2}\longrightarrow\infty.
\]
G5 then places asymptotically all stationary mass on the small-coordinate component, where \(E_N\) cannot occur for large \(N\). Thus the inner population limit is zero for every fixed safe noise, and the outer small-noise limit remains zero. \(\square\)

These are iterated limits of invariant distributions, each taken after the long-time limit of the diffusion. They neither provide a joint \(\tau_N\) scaling theorem nor interchange the long-time limit with population growth or vanishing noise. In particular no population-uniform mixing-time bound follows.

## 12.9. Efficiency separation on open heterogeneous neighborhoods

**Theorem G9 (robust inefficient stationary selection).** Fix \(s>0\), \(\eta\in(0,1)\), \(\sigma>0\), and \(0\lt \gamma\le1\). For each sufficiently large \(N\), choose \(a_N\) as in G8. There is a nonempty open neighborhood \(\mathcal U_N\) of \((a_N,\sigma,\ldots,\sigma,\gamma)\), relative to the admissible parameter space, such that every parameter vector \(p\in\mathcal U_N\) has a strict local-minimum Nash equilibrium \(k_\ell(p)\), and every global potential minimum \(k_g\) at \(p\) satisfies
\[
 \frac{C_p(k_g)}{C_p(k_\ell(p))}\ge(1-\eta)\log N.
 \tag{G.26}
\]
The noise-safety threshold is one throughout \(\mathcal U_N\). Every small-noise stationary limit is supported on these inefficient global minima.

**Proof.** G3 and its branch expansions for fixed \(s>0\) place the equal-cost base point strictly above its Maxwell threshold and strictly below \(A_0\), for all sufficiently large \(N\). Its low local minimum and its \(N\) high global minima are nondegenerate by T7. Their high-to-low social-cost ratio divided by \(\log N\) tends to one. Choose \(N\) large enough that the ratio exceeds \((1-\eta/2)\log N\). The implicit-function theorem continues the low equilibrium as a strict local minimum under sufficiently small changes in all parameters. Coordinate strict convexity from T1 makes it a Nash equilibrium.

Global minimizers cannot escape under these perturbations. On a compact admissible parameter neighborhood with all \(\sigma_i\) and \(\gamma\) bounded below by positive constants, the inequality
\[
 \prod_i\left(1+\frac{k_i^2}{\sigma_i}\right)
 \ge1+\sum_i\frac{k_i^2}{\sigma_i}
\]
gives a uniform coercive lower bound on \(Q\). The positive lower bound on \(\prod_i\sigma_i\) also keeps \(D\) uniformly positive on bounded \(Q\)-sublevels. A continuously varying feasible test profile, for example \(k_i=-a/N\), bounds the global minimum value uniformly. Every sequence of perturbed global minima therefore has a subsequence converging to a global minimum of the equal-cost base point. The latter set consists precisely of its \(N\) high profiles. Continuity of social cost on the common compact finite-cost sublevel gives (G.26) after shrinking \(\mathcal U_N\). S1 supplies the threshold at every parameter vector in this neighborhood, and its small-noise concentration property supplies the final assertion. Equality of learning gains was never needed for the invariant law. \(\square\)

This is a fixed-\(N\) robustness result. It gives no uniform neighborhood radius as \(N\to\infty\), no exact equal-cost Maxwell formula away from symmetry, and no assertion that the selected equilibrium is the very worst equilibrium at every heterogeneous perturbation. The open-set cost separation, rather than those stronger statements, is the consequence of the compactness and continuity argument.


# 13. Exact local exponents and a global sextic fluctuation law

The complete attractor classification in T9 fixes the reduced potential order at every local minimum. This section derives sharp approximation and learning exponents from that classification and connects its degenerate cases to the global stationary measure.

## 13.1. A corank-one analytic normal form

**Lemma A1.** Let \(F\) be real analytic near a strict local minimum \(p\in\mathbb R^d\). Suppose either its Hessian is positive definite, or it has a one-dimensional kernel and is positive definite on its orthogonal complement. In the second case choose a unit kernel vector \(e\), an orthonormal matrix \(U\) for \(e^\perp\), and coordinates
\(k=p+xe+Uy\). Let \(y=h(x)\) be the unique local transverse minimizer. Suppose
\[
 V(x):=F(p+xe+Uh(x))-F(p)=A x^{2m}+O(x^{2m+1}),
 \qquad A>0,\quad m\ge2.
 \tag{A.1}
\]
Then an analytic local diffeomorphism, with an invertible derivative at the origin, puts the potential into the exact form
\[
 F-F(p)=X^{2m}+\|Y\|^2.
 \tag{A.2}
\]
For a positive-definite minimum use \(m=1\) and the ordinary quadratic form in all \(d\) coordinates. Consequently the smallest gradient Łojasiewicz exponent is
\[
 \theta_m=1-\frac1{2m},\qquad
 \|\nabla F(k)\|\ge c\,[F(k)-F(p)]^{\theta_m},
 \tag{A.3}
\]
and the largest local gradient-to-distance exponent is
\[
 \|k-p\|\le C\|\nabla F(k)\|^{1/(2m-1)}.
 \tag{A.4}
\]
The constants and the neighborhood depend on the particular minimum. The exponents do not depend on the dimension.

**Proof.** The analytic implicit-function theorem applies to \(\partial_y F=0\), because its derivative in \(y\) is the positive-definite transverse Hessian. Hence \(h\) is analytic, \(h(0)=0\), and \(h'(0)=0\); the last equality follows from \(He=0\). Write \(y=h(x)+\eta\). The exact second-order integral formula gives
\[
 F(p+xe+U[h(x)+\eta])-F(p)=V(x)+\eta^TB(x,\eta)\eta,
\]
where
\[
 B(x,\eta)=\int_0^1(1-s)\,\partial_{yy}^2F(p+xe+U[h(x)+s\eta])\,ds.
\]
This matrix is analytic and positive definite in a small neighborhood. Its positive matrix square root is analytic there. The map \((x,\eta)\mapsto(x,B(x,\eta)^{1/2}\eta)\) has an invertible derivative and is an analytic local diffeomorphism. Moreover \(V(x)=x^{2m}b(x)\), with analytic \(b(0)=A>0\). The change \(X=x b(x)^{1/(2m)}\) has nonzero derivative, proving (A.2). In the nondegenerate case the same integral-square-root argument uses all coordinates.

For the normal form, the gradient norm is comparable to
\(|X|^{2m-1}+\|Y\|\). Since \(2\theta_m\ge1\), for small \(Y\),
\[
 (|X|^{2m}+\|Y\|^2)^{\theta_m}
 \le C\bigl(|X|^{2m-1}+\|Y\|^{2\theta_m}\bigr)
 \le C'\bigl(|X|^{2m-1}+\|Y\|\bigr).
\]
Analytic coordinate changes with invertible derivatives preserve these comparisons. On \(Y=0\), the energy is exactly \(X^{2m}\) and the gradient norm is comparable to \(|X|^{2m-1}\). Any \(\theta\lt \theta_m\) would require a positive lower bound on \(|X|^{2m-1-2m\theta}\), which fails. The same axis proves the optimality of the exponent in (A.4). Conversely, both \(|X|\) and \(\|Y\|\) are bounded by a constant times \((|X|^{2m-1}+\|Y\|)^{1/(2m-1)}\) near zero. This proves (A.4). \(\square\)

This is the standard finite-dimensional analytic splitting argument [R29, R30]. The reason it gives precise information in this game is the exhaustive verification in T9 that the reduced order is at most six at every attracting equilibrium.

## 13.2. Exact local accuracy and learning exponents

**Theorem A2.** Every locally asymptotically stable equilibrium of either continuous learning rule in T4 has exactly one of the following local classes:

| Potential geometry | \(m\) | Optimal gradient exponent \(\theta_m\) | Optimal local Nash-regret-to-policy exponent | Continuous-time distance upper rate |
|---|---:|---:|---:|---:|
| Positive-definite Hessian | 1 | \(1/2\) | \(1/2\) | exponential |
| Interior cusp or positive quartic double-maximum endpoint | 2 | \(3/4\) | \(1/6\) | \(t^{-1/2}\) |
| Sextic double-maximum endpoint | 3 | \(5/6\) | \(1/10\) | \(t^{-1/4}\) |

Define the normalized unilateral regret
\[
 \mathcal R(k)=\max_i\{J_i(k)-J_i(T_i k)\},
\]
where \(T_i\) replaces player \(i\)'s coordinate by its exact best response. For each specified stable equilibrium \(p\), in a sufficiently small neighborhood,
\[
 \|k-p\|\le C\,\mathcal R(k)^{1/(4m-2)}.
 \tag{A.5}
\]
Each exponent displayed in the table is best possible locally at the indicated geometry. This is an error bound conditional on proximity to the specified equilibrium; it is not a global algorithm for recognizing its basin or selecting it.

**Proof.** Theorem T9 verifies the hypotheses of A1 with \(m=1,2,3\), including genuine minimization over every transverse variable. Near an equilibrium let \(b_i\) be its smooth best-response value. On a compact neighborhood containing the relevant coordinate segments, strict coordinate convexity and smoothness give positive constants \(c,C\) such that
\[
 c|k_i-b_i|\le |\partial_iJ_i(k)|\le C|k_i-b_i|.
\]
The exact identity (2.6)
\[
 J_i(k)-J_i(T_i k)=\frac{1+\gamma J_i(T_i k)}{D(k)}(k_i-b_i)^2
\]
and \(\partial_iJ_i=J_i\partial_iP\) then imply
\[
 c'\|\nabla P(k)\|^2\le\mathcal R(k)\le C'\|\nabla P(k)\|^2.
 \tag{A.6}
\]
Finite-dimensional maximum and Euclidean norms are equivalent; the constants may depend on \(N\). Combining (A.6) with (A.4) yields (A.5). Along the transverse-minimizer path of A1, \(\mathcal R\asymp|x|^{4m-2}\) and \(\|k-p\|\asymp|x|\); thus no larger exponent is possible. \(\square\)

**Theorem A3 (positive-mobility flows).** Let a smooth local flow have the form
\[
 \dot k=-M(k)\nabla P(k),
 \qquad 0\lt m_0I\preceq M(k)\preceq M_0I
 \tag{A.7}
\]
near a stable equilibrium of class \(m\). Every trajectory converging to that equilibrium has, for \(m>1\),
\[
 P(k(t))-P(p)=O\bigl(t^{-m/(m-1)}\bigr),\qquad
 \|k(t)-p\|=O\bigl(t^{-1/(2m-2)}\bigr).
 \tag{A.8}
\]
For \(m=1\) both quantities decrease exponentially. At a corank-one minimum there exist nonstationary trajectories with distance \(\Theta(t^{-1/(2m-2)})\). Thus the algebraic distance exponents are sharp in the positive-mobility flow class and, in particular, for both flows in T4.

**Proof of the upper bounds.** Put \(E=P-P(p)\). Along the flow,
\[
 -\dot E=\nabla P^TM\nabla P\ge m_0c^2E^{2\theta_m}.
\]
Integrating this scalar inequality proves the energy rates. Also
\(\|\dot k\|\le M_0\|\nabla P\|\). Consequently
\[
 -\frac d{dt}E^{1-\theta_m}
 =(1-\theta_m)E^{-\theta_m}\nabla P^TM\nabla P
 \ge c_1\|\dot k\|.
\]
Integration to infinity bounds the remaining path length by \(C E^{1-\theta_m}\), proving the distance rates.

For sharpness an elementary invariant tube suffices. Use the analytic normal form \(F=X^{2m}+\|Y\|^2\); under an invertible coordinate change, positive symmetric mobility remains positive symmetric mobility. At zero write its blocks as \(a,b,b^T,C\), where \(C\succ0\). Put
\[
 h_0(X)=-mC^{-1}b^TX^{2m-1},\qquad R=Y-h_0(X),
 \quad c=2m(a-bC^{-1}b^T)>0.
\]
Taylor expansion of the smooth mobility gives, uniformly in a small neighborhood,
\[
 \dot X=-cX^{2m-1}-2bR+O(X^{2m}+|X|\|R\|+\|R\|^2),
\]
\[
 \dot R=-2CR+O(X^{2m}+|X|\|R\|+\|R\|^2).
\]
In the second equation the derivative \(h_0'(X)\dot X\) is absorbed in the displayed remainder: its pure power is \(X^{4m-3}\), which is of higher order than \(X^{2m}\) for \(m\ge2\), and its mixed terms also satisfy the indicated bound. Choose a sufficiently large fixed \(K\), then a sufficiently small \(\delta>0\). On the lateral boundary of
\[
 0\lt X\lt \delta,\qquad \|R\|\le KX^{2m},
\]
the derivative of \(\|R\|\) is at most \(-\lambda KX^{2m}\), for some \(\lambda>0\), whereas the derivative of the boundary radius \(KX^{2m}\) is only \(O(X^{4m-2})\). The vector field therefore points into this tube. Inside it,
\(\dot X=-cX^{2m-1}+O(X^{2m})\lt 0\), so it also cannot leave through the upper end. Starting at \(0\lt X(0)\lt \delta\), \(R(0)=0\), the scalar inequalities prevent a finite-time hit at zero, and force convergence to zero. Integration yields
\[
 X(t)\sim[(2m-2)ct]^{-1/(2m-2)}.
\]
Since \(Y=O(X^{2m-1})\), this is a genuine nonstationary trajectory with the claimed distance rate. No center-manifold existence theorem is needed. No statement that every trajectory is slow is made: exceptional strong stable directions can converge faster.

For raw policy gradients, \(M_{ii}=\lambda_iJ_i\). For continuous best responses, write
\[
 a_i(k)=\int_0^1 j_i''\bigl(b_i+u(k_i-b_i);s_i\bigr)\,du>0.
\]
Then \(G_i=a_i(k)(k_i-b_i)\), and \(\dot k_i=\lambda_i(b_i-k_i)=-(\lambda_iJ_i/a_i)\partial_iP\). Both mobilities are smooth positive diagonal matrices on a neighborhood of the equilibrium and analytic for this game. Thus (A.7) applies. \(\square\)

**Deterministic exact-response upper rates.** The same distance exponents hold, with \(t\) replaced by the number of complete bounded-gap blocks, for a bounded-gap exact-response trajectory that converges to a stable equilibrium. To see this without assuming that aggregate block steps cannot cancel, let \(d_n\) be the square root of the sum of squared individual steps in block \(n\). The original descent identity and compactness give
\[
 E_n-E_{n+1}\ge a d_n^2,
 \quad \|\nabla P(k^{(n+1)B})\|\le b d_n,
 \quad \text{path length within block }n\le\sqrt B\,d_n.
\]
The middle inequality follows by choosing each coordinate's last exact update in the block, where that coordinate's partial derivative is zero, and using the local Lipschitz gradient to compare it with the block endpoint. A block includes each coordinate because the schedule has gap at most \(B\). Combining the first two inequalities with (A.3) gives
\(E_n-E_{n+1}\ge cE_{n+1}^{2\theta_m}\), the same energy rate. Concavity of \(\phi(s)=Cs^{1-\theta_m}\) yields, after adjusting its constant,
\[
 2d_n\le d_{n-1}+C[\phi(E_n)-\phi(E_{n+1})].
\]
Sum this inequality and use \(d_{n-1}\le C\sqrt{E_{n-1}}\) to bound the remaining block path length. Since \(1-\theta_m\le1/2\), this proves the same distance rates. These are local asymptotic upper bounds, not parameter-uniform iteration complexity or a guarantee of attraction to a minimum from every initialization.

## 13.3. A degenerate attractor is uniquely globally minimizing

**Theorem A4.** Every degenerate local minimum of \(P\) in the model of Section 1 is its unique global minimum. Consequently quartic and sextic global minima never compete with a second equal-depth minimum in the same parameter tuple.

**Proof.** The potential is proper and has finitely many stationary points, so a global minimum exists and must be one of the T9 candidates. At an equilibrium with \(a>0\), all policies are negative. Swapping coordinates \(k_i,k_j\) preserves their sum and hence \(D\). For the two numerator factors, the exact difference between the original and swapped products is
\[
 (\sigma_i+k_i^2)(\sigma_j+k_j^2)
 -(\sigma_i+k_j^2)(\sigma_j+k_i^2)
 =(\sigma_j-\sigma_i)(k_i^2-k_j^2).
 \tag{A.9}
\]
Thus a global minimum cannot have \(\sigma_i\lt \sigma_j\) but \(|k_i|>|k_j|\). At an interior one-high equilibrium, the high coordinate has magnitude greater than \(z\), whereas every low coordinate has magnitude less than \(z\). The high player of any global minimum must therefore have maximum cost. The all-low point and the shared-maximum endpoint remain possible.

An interior degenerate local minimum is a cusp. By the branch-shape theorem in Section 9 it can occur only for a unique maximum-cost player, and that player's branch is strictly increasing on its entire domain, with one stationary inflection. Its cusp level is strictly greater than \(a_c\), because its argument is greater than \(\zeta\). The all-low branch has no root at that level. The maximum-player branch has exactly this one root. All other high-player candidates are excluded globally by (A.9). Therefore the cusp is the only candidate global minimum and is the unique global minimum.

At a degenerate endpoint minimum there are exactly two maximum-cost players and \(a=a_c\). Their two one-high aggregate functions coincide with \(\mathcal L\) from (9.2). We have \(\mathcal L(\zeta)=a_c\), \(\mathcal L'(\zeta)=d\ge0\), and \(\mathcal L''>0\) for \(z>\zeta\). Thus neither maximum-player branch has an interior root at level \(a_c\). The decreasing all-low branch has none either. Every other one-high candidate is globally excluded by (A.9), leaving only the endpoint. Reflection proves the same conclusion for \(a\lt 0\); at \(a=0\) the minimum is nondegenerate. \(\square\)

This theorem is stronger than a local non-Gaussian calculation conditioned on one attraction basin. It allows the local quartic or sextic Laplace law below to describe the complete stationary small-temperature distribution.

## 13.4. Local and global small-noise integrals

Let a probability density be proportional to \(Q^{-1-1/\tau}\) on \(\mathcal D\), with \(\tau>0\). Define
\[
 \varepsilon=\frac{\tau}{1+\tau};
 \qquad Q^{-1-1/\tau}=\exp[-P/\varepsilon].
 \tag{A.10}
\]
All limits in the following statements are \(\tau\downarrow0\), equivalently \(\varepsilon\downarrow0\). The distinction in (A.10) is exact; replacing \(\varepsilon\) by \(\tau\) is permissible only at leading-order asymptotics.

**Lemma A5 (corank-one Laplace coefficient).** Apply A1 to \(F=P\), and let \(H_\perp=U^T\nabla^2P(p)U\). If \(m\ge2\), the integral over any sufficiently small fixed neighborhood containing no other minimum is
\[
 e^{-P(p)/\varepsilon}\varepsilon^{(d-1)/2+1/(2m)}
 \frac{(2\pi)^{(d-1)/2}}{\sqrt{\det H_\perp}}
 \frac{\Gamma(1/(2m))}{mA^{1/(2m)}}[1+o(1)].
 \tag{A.11}
\]
For a nondegenerate minimum the coefficient is the usual
\(e^{-P(p)/\varepsilon}(2\pi\varepsilon)^{d/2}/\sqrt{\det\nabla^2P(p)}\).
In the corank-one case, under local normalization,
\[
 \left(\frac{x}{\varepsilon^{1/(2m)}},
       \frac{y-h(x)}{\sqrt\varepsilon}\right)
 \Longrightarrow (X,Z),
 \tag{A.12}
\]
where \(X\) and \(Z\) are independent, \(X\) has density proportional to \(e^{-AX^{2m}}\), and \(Z\sim N(0,H_\perp^{-1})\).

**Proof.** The map \((x,\eta)\mapsto p+xe+U[h(x)+\eta]\) has Jacobian determinant of absolute value one: its derivative in the orthonormal basis \((e,U)\) is triangular, with diagonal blocks 1 and the identity. Consequently there is no missing transverse-curvature Jacobian. The exponent has the uniform expansion
\[
 P-P(p)=A x^{2m}+O(x^{2m+1})+
 \tfrac12\eta^TH_\perp\eta+o(\|\eta\|^2)
\]
under the displayed scaling. The exact transverse reduction bounds it below by \(c|x|^{2m}+c\|\eta\|^2\) in a small box. Dominated convergence after scaling proves (A.11), because
\(\int_{\mathbb R}e^{-Au^{2m}}du=\Gamma(1/(2m))/(mA^{1/(2m)})\). It also proves (A.12), including independence.

For a unique global minimum, these local conclusions are global. Indeed \(P\) is proper. Also for every \(p_0>1/2\),
\[
 \int_{\mathcal D}e^{-p_0P(k)}dk
 =\int_{\mathcal D}D(k)^{p_0}\prod_i(\sigma_i+k_i^2)^{-p_0}dk
 \le\prod_i\int_{\mathbb R}(\sigma_i+u^2)^{-p_0}du\lt \infty.
\]
Outside a fixed neighborhood of the unique minimizer, \(P-P(p)\) has a strictly positive minimum on any compact sublevel and is still larger outside that sublevel. Factoring a fixed integrable density from the exponent bounds that contribution exponentially in \(1/\varepsilon\). It is negligible compared with every power in (A.11). The same reasoning gives convergence of any fixed polynomial moments whose growth is controlled by a fixed power of \(Q\). \(\square\)

For a finite equal-depth set with several local orders, (A.11) gives the relative masses by comparing the powers of \(\varepsilon\), then the explicit coefficients if the powers agree. This is a general analytic fact. In this particular game A4 precludes a degenerate global minimum from coexisting with another global minimum, so no mixed-order competition is claimed for an actual parameter tuple.

## 13.5. An exact sextic global law and its physical observables

Consider the already established sextic parameters from Section 9.6
\[
 N=3,\qquad \gamma=\frac45,\qquad
 (\sigma_1,\sigma_2,\sigma_3)=\left(1,1,\frac{55}{64}\right),
 \qquad a=\frac{25}{8}.
 \tag{A.13}
\]
The equilibrium
\[
 p=\left(-1,-1,-\frac58\right),\qquad
 r(p)=\frac12,\quad D(p)=\frac45,\quad
 Q(p)=\frac{25}{4}
 \tag{A.14}
\]
is the unique global potential minimum by A4. There is also an elementary independent candidate exclusion: the two maximum-player branches equal \(\mathcal L\), with \(\mathcal L'(1)=0\) and \(\mathcal L''>0\), while the third-player branch, on putting \(t=\sqrt{z^2-1}\), satisfies
\[
 \begin{aligned}
 \Phi_3(z)
 &=2\sqrt{t^2+1}+\sqrt{t^2+9/4}+\sqrt{t^2+9/64}-2t\\
 &\ge\sqrt{16t^2+(31/8)^2}-2t
 \ge\frac{31\sqrt3}{16}>\frac{25}{8}.
 \end{aligned}
 \tag{A.15}
\]
The first inequality is the Euclidean triangle inequality for four vectors, counting the first term twice; the second is the exact minimum of the displayed scalar expression for \(t\ge0\). This verifies that even the nonmaximum one-high branch has no root at this parameter.

Use the original contrast coordinate \(x=(k_1-k_2)/2\), and the true transverse-minimizer path from (9.13)–(9.16). Its expansions are
\[
 \begin{aligned}
 z&=1+\tfrac12x^2-\tfrac18x^4+O(x^6),\\
 v&=1+\tfrac12x^2-\tfrac76x^4+O(x^6),\\
 k_1&=-v+x,\qquad k_2=-v-x,\\
 k_3&=-\tfrac58+\tfrac56x^2+O(x^4),\\
 r&=\tfrac12-\tfrac16x^2+O(x^4),\\
 P-P(p)&=\tfrac{25}{72}x^6+O(x^8),\\
 \sum_iJ_i&=\tfrac{105}{16}+\tfrac{125}{48}x^2+O(x^4),\\
 J_1-J_2&=-5x+O(x^3).
 \end{aligned}
 \tag{A.16}
\]
For verification of the transverse coefficients, set \(w=x^2\), \(L(z)=2z+\sqrt{z^2+5/4}-\sqrt{z^2-55/64}\), \(v=z-[L(z)-25/8]/2\), \(W=1+v^2-w\). The exact minimizing equation is
\(W^2+4w-2zvW=0\). Substitution gives
\(z=1+w/2-w^2/8+53w^3/48+O(w^4)\), and then all terms in (A.16) by ordinary rational Taylor expansion. The sextic coefficient is inherited from (9.21); the remaining expansions specify the physical observables.

**Theorem A6.** For the unique stationary density of S1, written as (A.10), at the fixed parameters (A.13), let
\(X_\varepsilon=x/\varepsilon^{1/6}\). Then jointly
\[
 \left(
 X_\varepsilon,
 \frac{r-1/2}{\varepsilon^{1/3}},
 \frac{\sum_iJ_i-105/16}{\varepsilon^{1/3}},
 \frac{J_1-J_2}{\varepsilon^{1/6}}
 \right)
 \Longrightarrow
 \left(X,-\frac{X^2}{6},\frac{125X^2}{48},-5X\right),
 \tag{A.17}
\]
where \(X\) has the normalized density
\[
 f_X(u)=\frac{3(25/72)^{1/6}}{\Gamma(1/6)}
          \exp\left(-\frac{25}{72}u^6\right).
 \tag{A.18}
\]
At these fixed three-player parameters, the same local domination also proves the following moment expansions; they are separate from the distributional large-population assertions in G7:
\[
 \begin{aligned}
 \mathbb E[r]&=\frac12-\frac{M_2}{6}\varepsilon^{1/3}
                    +o(\varepsilon^{1/3}),\\
 \mathbb E\sum_iJ_i&=\frac{105}{16}+\frac{125M_2}{48}\varepsilon^{1/3}
                    +o(\varepsilon^{1/3}),\\
 M_2&=\left(\frac{72}{25}\right)^{1/3}
              \frac{\Gamma(1/2)}{\Gamma(1/6)}.
 \end{aligned}
 \tag{A.19}
\]
Thus the leading physical closed-loop bias is one-sided and of order \(\varepsilon^{1/3}\), while the policy contrast and cost asymmetry have order \(\varepsilon^{1/6}\). The lower closed-loop multiplier and the larger total private cost coexist; the conclusion is about these exact observables, not a universal welfare statement.

**Proof with the transverse Gaussian and Jacobian accounted for.** The unit kernel vector is
\(e=(1,-1,0)/\sqrt2\), so its orthonormal coordinate is \(\xi=\sqrt2x\). On \(e^\perp\) take \(U\)'s columns as \((1,1,0)/\sqrt2\) and \((0,0,1)\). At (A.14),
\[
 H=\operatorname{diag}(0,0,3/5)+3\mathbf1\mathbf1^T,
 \quad H_\perp=
 \begin{pmatrix}6&3\sqrt2\\3\sqrt2&18/5\end{pmatrix},
 \quad \det H_\perp=18/5.
 \tag{A.20}
\]
The reduced coefficient in the unit coordinate is \(A=25/576\), because \(x^6=\xi^6/8\). Accordingly the complete partition function is
\[
 Z_\varepsilon=
 \left(\frac{25}{4}\right)^{-1/\varepsilon}
 \varepsilon^{7/6}
 \frac{2\pi}{\sqrt{18/5}}
 \frac{\Gamma(1/6)}{3(25/576)^{1/6}}[1+o(1)].
 \tag{A.21}
\]
Equation (A.12) gives an independent Gaussian transverse fluctuation of order \(\sqrt\varepsilon\) around the genuine minimizing path. Because
\(\sqrt\varepsilon=o(\varepsilon^{1/3})\), it contributes nothing to the second and third coordinates of (A.17). Smoothness and (A.16) then prove their limits. It is also smaller than \(\varepsilon^{1/6}\), proving the cost-asymmetry limit. The coefficient in (A.21) includes the factor relating \(x\) and \(\xi\); no unit-kernel or transverse-volume factor is suppressed.

Moment convergence follows from the domination argument in A5. In particular, on \(\mathcal D\),
\(J_i\le (\sigma_i/\prod_j\sigma_j)Q\), so every fixed polynomial in the private costs is controlled by a power of \(Q\). For sufficiently small \(\varepsilon\), the tails remain integrable and are exponentially negligible compared with the polynomial local scales. The moment identity
\(\mathbb E[X^2]=(72/25)^{1/3}\Gamma(1/2)/\Gamma(1/6)\) proves (A.19). \(\square\)

On the same true transverse-minimizer path, the maximum unilateral regret obeys the sharper exact leading law
\[
 \mathcal R(k(x))=\frac{3125}{6912}x^{10}+O(x^{11}).
 \tag{A.22}
\]
Indeed \(\partial_1P=V'(x)/2\), \(\partial_2P=-V'(x)/2\), and \(\partial_3P=0\). Since \(V'(x)=(25/12)x^5+O(x^7)\), \(J_1(p)=J_2(p)=5/2\), and \(\partial_{ii}J_i(p)=J_i(p)H_{ii}=15/2\) for \(i=1,2\), the usual one-dimensional Taylor expansion at the smoothly moving exact best response gives
\[
 J_i(k)-J_i(T_i k)
 =\frac{G_i(k)^2}{2\partial_{ii}J_i(p)}+o(x^{10})
 =\frac{3125}{6912}x^{10}+o(x^{10}).
\]
Analyticity improves the remainder to \(O(x^{11})\); the third regret is exactly zero along the transverse minimizer. This explicitly witnesses the optimal exponent \(1/10\) in A2 at an equilibrium that is also uniquely globally selected at zero temperature.


# 14. Scope, interpretation, and reproducibility

The main stochastic conclusion is exact for the specified continuous-time policy exploration rule. S1 includes the largest safe noise \(\tau=1\), every finite-cost starting policy, arbitrary positive learning gains, and the unbounded directions parallel to the cost-domain boundaries. S2 shows that the threshold is the denominator’s boundary order in a general unbounded slab; S4 treats bounded polytopes with distinct facet normals. It does not follow that an arbitrary discretization preserves those domains, or that arbitrary estimator noise has the same stationary law. Discounted finite-cost safety coincides with physical plant stability only at \(\gamma=1\); otherwise the distinction and the equilibrium filter T6 remain necessary.

Global potential selection is a different question from social-cost optimization. G2 gives an exact equilibrium ordering for symmetric costs, including folds and merged profiles. G3 establishes logarithmically diverging inefficiency at the Maxwell transition; G9 retains a quantitative separation in heterogeneous open neighborhoods without claiming an identical global phase diagram away from symmetry. The stationary policies in G6–G7 are random policies, not equilibrium profiles. Their welfare limits are distributional. The expectation expansions in A6 concern a fixed three-player model and are justified separately by moment domination; they do not imply population-uniform expectation limits.

All stationary population estimates use a fixed \(q=1+1/\tau\). G8 gives two iterated stationary limits, not a simultaneous \(N,\tau\) approximation. Total-variation convergence in S1–S4 has no claimed rate. None of the arguments supplies an annealing schedule, finite-time global-selection guarantee, population-uniform mixing bound, online identification result, or a matrix-state extension. Arbitrary saddle exponents and parameter-uniform constants near degeneracy are also outside the local-rate theorem.

The analytic splitting, gradient Łojasiewicz method, sufficient-decrease/relative-error argument, and degenerate Laplace integration used in Section 13 are standard [R29, R30]. Their model-specific content here is the exhaustive exponent list supplied by T9, the fact that a degenerate attractor is the unique global minimum, and the fully normalized physical-observable law at the sextic parameters. The lower-rate trajectory is proved by an invariant shrinking tube, without invoking a center-manifold theorem. The detailed-balance, Dirichlet-form, and one-dimensional scale tools used in the stochastic section are attributed in Section 10. Multiple-wall repulsion and local normal/Bessel boundary ideas have prior treatments, including Lépingle [R31]; S4 applies them to the private-cost diffusion with variable diagonal anisotropy, proves tangential localization, and restores the original physical clock.

The deterministic numerical diagnostics described in Sections 8 and 9.6 check finitely many reconstructed equilibria and learning trajectories. The continuation’s exact symbolic calculations additionally verify the private-gradient/potential identity, the probability-current cancellation, the one-player derivative, a triangle with several constraint normals, and the sextic transverse and observable coefficients. The triangle uses \(H(x,y)=xy(1-x-y)^2\), \(f_1=2+x^2\), and \(f_2=3+y^2\). In both coordinates the current vanishes identically at symbolic noise and gain parameters. The ordinary and logarithmic cutoff integrals are computed exactly. These checks supplement the written proofs; no stochastic simulation is used as evidence of boundary inaccessibility, and no full machine-checked formalization is claimed.

The literature comparison distinguishes inspected primary theorem statements from metadata or abstract-level comparisons. The specific continuous theorem invoked in G5 was checked in the original source, including its nonlattice and tail assumptions. The available comparison with [R5] does not establish method-level nonoverlap, and several broader learning references were available only at abstract or indexed-excerpt level. The contribution is the proved chain from a sharp safe exploration rule to an exact global equilibrium selector, diverging efficiency loss, and noncommuting stationary limits in this game; no exhaustive priority claim follows from the bibliography.


# References

**[R1]** B. Nortmann, M. Sassano, and T. Mylvaganam. *Feedback Nash equilibria for scalar N-player linear quadratic dynamic games*. Automatica 174 (2025), 112133. DOI: [10.1016/j.automatica.2025.112133](https://doi.org/10.1016/j.automatica.2025.112133). [arXiv:2411.19377](https://arxiv.org/abs/2411.19377). [Institutional full text](https://spiral.imperial.ac.uk/server/api/core/bitstreams/af3f8901-8d0b-43ef-8e5d-be51e6a1aa34/content).

**[R2]** G. Salizzoni, R. Ouhamma, and M. Kamgarpour. *Nash equilibria in scalar discrete-time linear quadratic games*. European Control Conference, 2025. [arXiv:2410.12544v2](https://arxiv.org/abs/2410.12544v2). [Full HTML](https://arxiv.org/html/2410.12544v2).

**[R3]** C. Cavalagli, A. Bemporad, and M. Zanon. *Characterization and computation of feedback Nash equilibria in scalar discounted N-player linear quadratic games*. IEEE Control Systems Letters 10 (2026), 919--924. DOI: [10.1109/LCSYS.2026.3703771](https://doi.org/10.1109/LCSYS.2026.3703771). [Institutional record and full-text files](https://iris.imtlucca.it/handle/20.500.11771/44278). [arXiv:2606.13087](https://arxiv.org/abs/2606.13087). Both journal and postprint numbering are distinguished in Section 1.

**[R4]** C. Cavalagli, A. Bemporad, and M. Zanon. *On Two-Player Scalar Discounted Linear Quadratic Games*. [arXiv:2603.13122v3](https://arxiv.org/abs/2603.13122v3), revised 2 October 2026. The current comparison uses the revised version rather than only the March 2026 first version.

**[R5]** G. Salizzoni and M. Kamgarpour. *On the Convergence of Gradient Descent in Scalar Two-Agent Infinite-Horizon LQ Games*. IEEE Control Systems Letters 9 (2025), 517--522. DOI: [10.1109/LCSYS.2025.3574107](https://doi.org/10.1109/LCSYS.2025.3574107). [EPFL institutional record](https://infoscience.epfl.ch/entities/publication/a616b6f7-61ee-4cfe-84bb-f7e2cc59fa90). Bibliographic identity and two-player scope were verified; full text was unavailable for method-level comparison.

**[R6]** S. Hosseinirad, G. Salizzoni, A. Alian Porzani, and M. Kamgarpour. *On linear quadratic potential games*. Automatica 183 (2026), 112643. DOI: [10.1016/j.automatica.2025.112643](https://doi.org/10.1016/j.automatica.2025.112643). Substantive publisher-indexed text was inspected; the full PDF was not retrieved.

**[R7]** Machina Mathematica, released by Korea Superintelligence Labs. *The exact three-player threshold for maximal multiplicity of feedback Nash equilibria in the symmetric scalar discounted linear-quadratic game*. Author-hosted research manuscript, snapshot 7 September 2026. [Record](https://ideosphere.ai/papers/symfne-oddn). [Full manuscript](https://ideosphere.ai/papers/symfne-oddn-v1.pdf). Its aggregate-coordinate method and general stationary polynomial are prior art; its reported Lean status is not used as evidence of priority or as a substitute for comparison of theorem scopes.

**[R8]** J. Engwerda. *Properties of feedback Nash equilibria in scalar LQ differential games*. Automatica 69 (2016), 364--374. DOI: [10.1016/j.automatica.2016.03.014](https://doi.org/10.1016/j.automatica.2016.03.014). [Institutional record](https://research.tilburguniversity.edu/en/publications/properties-of-feedback-nash-equilibria-in-scalar-lq-differential-/). The branch-shape attribution used here is also explicitly stated and recalled in the accessible full text of [R9].

**[R9]** J. Engwerda. *A Numerical Algorithm to Calculate the Unique Feedback Nash Equilibrium in a Large Scalar LQ Differential Game*. Dynamic Games and Applications 7 (2017), 635--656. DOI and [open full text](https://doi.org/10.1007/s13235-016-0201-7). In particular, Lemma 3.2 states the regulator branch shapes and Theorem 3.4 applies them to equilibrium uniqueness; the model has continuous-time plant dynamics.

**[R10]** P. Plank and Y. Zhang. *Learning Distributed Equilibria in Linear-Quadratic Stochastic Differential Games: An $\alpha$-Potential Approach*. [arXiv:2602.16555v1](https://arxiv.org/abs/2602.16555v1), 18 February 2026. [Full HTML](https://arxiv.org/html/2602.16555v1). The comparison concerns their finite-horizon stochastic game with distributed policies; its global learning results are not claimed as new here.

**[R11]** Tatiana Tatarenko. *Stochastic learning in multi-agent optimization: Communication and payoff-based approaches*. Automatica 99 (2019), 1–12. [Primary record](https://doi.org/10.1016/j.automatica.2018.10.001).

**[R12]** Tatiana Tatarenko. *Independent Log-Linear Learning in Potential Games With Continuous Actions*. IEEE Transactions on Control of Network Systems 5(3) (2018), 913–923. [Primary record](https://doi.org/10.1109/TCNS.2017.2655723).

**[R13]** T. Xifara, C. Sherlock, S. Livingstone, S. Byrne, M. Girolami. *Langevin diffusions and the Metropolis-adjusted Langevin algorithm*. Statistics & Probability Letters 91 (2014), 14–19. [Primary record](https://doi.org/10.1016/j.spl.2014.04.002).

**[R14]** Mark Girolami, Ben Calderhead. *Riemann manifold Langevin and Hamiltonian Monte Carlo methods*. Journal of the Royal Statistical Society: Series B (Statistical Methodology) 73(2) (2011), 123–214. [Primary record](https://doi.org/10.1111/j.1467-9868.2010.00765.x).

**[R15]** Michael J. Campbell. *A Gibbsian approach to potential game theory*. Research preprint  (2005). [Primary record](https://arxiv.org/abs/cond-mat/0502112v2).

**[R16]** François Delarue, Athanasios Vasileiadis. *Exploration Noise for Learning Linear-Quadratic Mean Field Games*. Mathematics of Operations Research 50(3) (2025), 1762–1831. [Primary record](https://doi.org/10.1287/moor.2021.0157).

**[R17]** Inés Armendáriz, Michail Loulakis. *Conditional Distribution of Heavy Tailed Random Variables on Large Deviations of their Sum*. Stochastic Processes and their Applications 121(5) (2011), 1138–1147. [Primary record](https://doi.org/10.1016/j.spa.2011.01.011).

**[R18]** Tamer Basar, Quanyan Zhu. *Prices of Anarchy, Information, and Cooperation in Differential Games*. Research preprint  (2011). [Primary record](https://arxiv.org/abs/1103.2579).

**[R19]** A. A. Mogul’skii. *An integro-local theorem applicable on the whole half-axis to the sums of random variables with regularly varying distributions*. Siberian Mathematical Journal 49(4) (2008), 669–683. [Primary record](https://doi.org/10.1007/s11202-008-0064-2).

**[R20]** R. A. Doney. *A Local Limit Theorem for Moderate Deviations*. Bulletin of the London Mathematical Society 33(1) (2001), 100–108. [Primary record](https://doi.org/10.1112/blms/33.1.100).

**[R21]** Inés Armendáriz, Stefan Grosskinsky, Michail Loulakis. *Zero-range condensation at criticality*. Stochastic Processes and their Applications 123(9) (2013), 3466–3496. [Primary record](https://doi.org/10.1016/j.spa.2013.04.021).

**[R22]** Quentin Berger, Matthias Birkner, Linglong Yuan. *Collective vs. individual behaviour for sums of i.i.d. random variables: appearance of the one-big-jump phenomenon*. Annales de la Faculté des sciences de Toulouse: Mathématiques 33(5) (2024), 1413–1485. [Primary record](https://doi.org/10.5802/afst.1802).

**[R23]** Denis Denisov, A. B. Dieker, Vsevolod Shneer. *Large deviations for random walks under subexponentiality: the big-jump domain*. The Annals of Probability 36(5) (2008), 1946–1991. [Primary record](https://doi.org/10.1214/07-AOP382).

**[R24]** François Delarue, Rinel Foguen Tchuendom. *Selection of equilibria in a linear quadratic mean-field game*. Stochastic Processes and their Applications 130(2) (2020), 1000–1040. [Primary record](https://doi.org/10.1016/j.spa.2019.04.005).

**[R25]** Paolo Penna. *The price of anarchy and stability in general noisy best-response dynamics*. International Journal of Game Theory 47(3) (2018), 839–855. [Primary record](https://doi.org/10.1007/s00182-017-0601-y).

**[R26]** G. O. Roberts and O. Stramer. *Langevin Diffusions and Metropolis–Hastings Algorithms*. Methodology and Computing in Applied Probability 4 (2002), 337–357. DOI: [10.1023/A:1023562417138](https://doi.org/10.1023/A:1023562417138). The readable author preprint, *Tempered Langevin diffusions and algorithms*, dated 5 March 2002, distinguishes formal invariant densities from nonexplosion in Sections 2–3 and includes a one-dimensional criterion in Lemma 3.1. [Author preprint](https://stat.uiowa.edu/sites/stat.uiowa.edu/files/2024-04/Tempered-Langevin-diffusions-algorithms.pdf).

**[R27]** M. Fukushima, Y. Oshima, and M. Takeda. *Dirichlet Forms and Symmetric Markov Processes*. Second revised and extended edition, de Gruyter. DOI: [10.1515/9783110218091](https://doi.org/10.1515/9783110218091). Electronic publication 2010; print edition catalogued 2011.

**[R28]** A. Pilipenko and Y. Prykhodko. *A limit theorem for singular stochastic differential equations*. Modern Stochastics: Theory and Applications 3 (2016), 223–235. DOI: [10.15559/16-VMSTA63](https://doi.org/10.15559/16-VMSTA63). [Publisher full text](https://www.vmsta.org/journal/VMSTA/article/68/text).

**[R29]** H. Attouch, J. Bolte, and B. F. Svaiter. *Convergence of descent methods for semi-algebraic and tame problems: proximal algorithms, forward-backward splitting, and regularized Gauss–Seidel methods*. Mathematical Programming 137 (2013), 91–129. DOI: [10.1007/s10107-011-0484-9](https://doi.org/10.1007/s10107-011-0484-9). [Author full text](https://bolte.perso.math.cnrs.fr/MPA.pdf).

**[R30]** P. M. N. Feehan. *On the Morse–Bott property of analytic functions on Banach spaces with Łojasiewicz exponent one half*. Calculus of Variations and Partial Differential Equations 59 (2020), article 87. DOI: [10.1007/s00526-020-01734-4](https://doi.org/10.1007/s00526-020-01734-4). [arXiv:1803.11319](https://arxiv.org/abs/1803.11319). The finite-dimensional positive-transverse argument required here is given directly in A1.

**[R31]** D. Lépingle. *Boundary behavior of a constrained Brownian motion between reflecting-repellent walls*. Probability and Mathematical Statistics 30(2) (2010), 273–287. [Publisher full text](https://www.math.uni.wroc.pl/~pms/files/30.2/Article/30.2.7.pdf). [arXiv:0910.1820](https://arxiv.org/abs/0910.1820). The comparison concerns multiple polyhedral walls, singular repulsion, and local boundary classification; its constant Brownian covariance and reflecting/repelling formulation differ from the variable private-cost diffusion used in S4.


