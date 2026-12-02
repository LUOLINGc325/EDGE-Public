# Sharp local memory hierarchies in binary POST channels

Time-varying converses, perturbative capacity loss, and finite-horizon thresholds

30 November 2026

# Abstract

We quantify the information-rate cost of restricting an autonomous input of a positive binary POST channel to its last $k$ input symbols, while allowing its transition kernels to vary arbitrarily with time. In the full class where feedback does not increase capacity, either an iid input attains capacity or every fixed finite visible depth has a uniform positive loss. A conditional word minor and a strict entropy-secant argument prove this dichotomy and an explicit finite-horizon converse.

Our sharp local result holds on a four-parameter neighborhood of every informative memoryless binary channel. Let $\sigma$ be the difference between the two optimal input mixtures and let $\delta$ be the largest absolute determinant of the two inverse symbol operators. For each fixed $k$, the optimal rate over the entire time-varying intrinsic $k$-memory class satisfies
$$
C-C_k^{\mathrm{tv}}=\Theta_k(\sigma^2\delta^{2k}),
$$
with bounds uniform over the neighborhood and the physical initial-state law. The matching lower order applies to every admissible input; the upper order is attained by an explicit stationary Markov approximation. A direct comparison with the target conditioned on the physical initial state gives an initialization cost tending to zero at the memoryless limit.

Along a path with $\sigma=\Theta(\varepsilon^s)$ and $\delta=\Theta(\varepsilon^r)$, the sharp loss power is $2s+2rk$. At horizon $N=\lfloor\varepsilon^{-p}\rfloor$ and any fixed positive total-loss tolerance, the minimum visible window is eventually exactly $\max\{0,\lceil(p-2s)/(2r)\rceil\}$ away from critical powers. Explicit binary paths have hierarchies $2k+4$ and $2k+2$. At a fixed channel in the non-iid equality branch with a strictly positive realization, the minimum window for a sufficiently large bounded total loss is $\Theta(\log N)$.

The parameter exponents are sharp; their leading coefficients and the optimal exponential base as $k$ grows at a fixed channel are not determined. The results concern finite-block mutual information and intrinsic visible input memory, not finite-error coding performance or arbitrary hidden-state encoders.


# 1. Problem and relation to existing results

Feedback can be useless for capacity even when the channel has memory. This does not imply that an iid input attains that capacity. The distinction is particularly concrete for a POST channel, whose current state is its preceding output. Earlier work constructs attaining inputs with infinite visible memory [PAW14], and a recent result proves absence of feedback gain for approximately memoryless surjective POST channels [ZCW26]. The inherited binary analysis [BC25] gives a complete finite equality test, a two-hidden-state attaining source, and explicit positive losses for each fixed **stationary** Markov order.

The present question is quantitative and permits a larger class of inputs. Can arbitrary time variation eliminate the loss of using only the last $k$ input symbols? How fast must $k$ grow with the communication horizon if total mutual-information loss, rather than loss per use, is to remain bounded? Near a memoryless channel, can one determine the precise power of the channel perturbation lost by each memory order, after optimizing over this whole input class?

Our new converse answers the first question uniformly over time-varying source kernels, arbitrary initial contexts and zero-probability contexts. It does not obtain this quantifier by stationarizing a nonstationary process: a mixture of stationary $k$-step processes need not itself be $k$-step. Instead, each conditional future input block satisfies a two-row determinant identity. A capacity-optimal target violates that identity by an explicit amount. Inverting the physical block channel and summing conditional relative entropies turns this local obstruction into a finite-horizon converse.

There are substantial prior foundations. Markov orders increasing to infinity approximate finite-state-channel capacity under established hypotheses [CS08]. Canonical Markov approximation with quantitative continuity rates is classical [BFG99, FG02]; [FG02] already permits nonstationary transition kernels. Positive hidden-Markov filtering and entropy convergence also have established treatments [Birch62, Travers14], with extensions allowing some zero transitions [GLT12]. Output-test-distribution divergence bounds and dynamic programming for finite-state-channel converses are prior methods [HS21]. The predecessor [PS25, Lemma 6.1 and Theorem 6.2] already proves a finite-horizon KL/Bellman identity and a conditional-block converse for arbitrary correlated and nonstationary autonomous inputs. We inherit that general bridge; the new obstruction here is the nonlinear restriction to a fixed visible input window inside the equality region. Finite Markov capacity penalties occur in other models, including a small-deletion analysis of the entire first-order class [KM13]. Perturbative comparisons of true capacity with fixed-order Markov capacities also appear for input-constrained binary symmetric and erasure channels [HM09, LH18], and for high-noise finite-state channels [Pfister10]. These precedents rule out claiming that capacity-versus-Markov-capacity expansions are new as a general topic. None of these mechanisms or phenomena is claimed here as a new general discovery.

For a two-dimensional stationary linear representation, the general finite-Markov-order theory reduces any finite order to at most one [BP10, BJGMP26]. It does not by itself exclude that first-order branch or quantify a communication-rate loss. Our entropy-secant argument excludes the non-iid first-order exception under the binary feedback-optimality equations. The combination with the conditional-minor converse gives the full equality-class dichotomy. The explicit upper bound uses classical positive-matrix contraction; it supplies both the fixed-channel visible-window order and, after keeping the emission oscillation and determinant factors, the parameter order in the local hierarchy. It is not a new filtering theorem.

The main quantitative strengthening is local and two-sided. On an open neighborhood of every informative binary memoryless channel, the optimized deficit has the order $\sigma^2\delta^{2k}$ at each fixed $k$. This distinguishes paths along which the optimal input mixtures first separate at different orders, and gives integer window thresholds for polynomially growing horizons. Finite-history entropy Taylor coefficients already stabilize in almost-memoryless and rank-one HMM families [ZDKA06, HM07]. Those expansions concern a given hidden process; our lower bound is uniform over every time-varying finite-window input competing with the attaining process. We claim that optimized two-sided resource statement, not the older order-stabilization mechanism.

The results concern finite-block mutual information. A statement such as $NC-I=O(1)$ is not a claim that a reliable length-$N$ code carries $NC-O(1)$ nats at a specified error probability. Source memory and an encoder's retained message or hidden state are different resources.

# 2. Model, memory resource and notation

All alphabets below are $\{0,1\}$. The physical channel is
$$
Q(y\mid x,s)>0,\qquad s=Y_{i-1},\qquad
a_s=Q(1\mid0,s),\quad b_s=Q(1\mid1,s).
\tag{2.1}
$$
Thus $a_s,b_s\in(0,1)$. Put $d_s=b_s-a_s$ and
$$
Q_s=\begin{pmatrix}1-a_s&1-b_s\\a_s&b_s\end{pmatrix}.
\tag{2.2}
$$
These matrices have output rows and input columns. Output transition matrices instead have current-state rows and next-output columns. Logs are natural, $h$ denotes binary entropy, and $\mathrm{TV}(P,P')=\frac12\|P-P'\|_1$.

An autonomous block input is sampled without observing future channel outputs; conditional on $(Y_0,X_1^N)$, its outputs have law
$$
P(Y_1^N=y_1^N\mid X_1^N=x_1^N,Y_0=s_0)
=\prod_{i=1}^NQ(y_i\mid x_i,y_{i-1}).
\tag{2.3}
$$
For a prescribed initial-state law $\lambda$, write
$$
I_N=I(X_1^N;Y_1^N\mid Y_0).
$$

**Definition 2.1 (intrinsic time-varying visible memory).** An input law has visible memory at most $k$ if, conditional on the initially known state $s_0$, it factors as
$$
P(x_1^N\mid s_0)=P(x_1^{\min(k,N)}\mid s_0)
\prod_{i=k+1}^N K_i(x_i\mid x_{i-k}^{i-1},s_0).
\tag{2.4}
$$
For $k=0$, the first factor is one and the product starts at $i=1$. Every kernel and initial context law may vary with $N,s_0$ and absolute time; zero and one transition probabilities are allowed. For $k\ge N$, the condition imposes no restriction. The kernels use no later channel output.

The factorization is required of the **marginal input law**. A persistent hidden random seed must be integrated out before (2.4) is checked. Calling each conditional-on-seed component iid does not make their mixture zero-memory. Initial-state knowledge is allowed in the converse; the achieving constructions below do not require it.

Let $C$ and $C_f$ be the ordinary nonfeedback and feedback capacities of this connected positive POST channel. We use their established finite-block and stationary-policy characterizations [ZCW26, Section II]. Our principal finite-$N$ inequalities are proved directly from (2.3); these coding interfaces are used only to identify their reference value with operational capacity and to interpret asymptotic rates.

# 3. Finite algebra and information identities

## 3.1 Bellman optimum and its finite-block identity

For $u\in[0,1]$ set
$$
q_s(u)=a_s+d_su,\qquad
f_s(u)=h(q_s(u))-(1-u)h(a_s)-u h(b_s),
$$
and $M_s(v)=\max_u\{f_s(u)+q_s(u)v\}$. There is a unique solution of
$$
M_1(v)-M_0(v)-v=0.
\tag{3.1}
$$
For a nonsingular state the maximizing output probability is
$$
\rho_s=\operatorname{clip}\left(
\frac{e^{v-\kappa_s}}{1+e^{v-\kappa_s}},
[\min(a_s,b_s),\max(a_s,b_s)]\right),\qquad
\kappa_s=\frac{h(a_s)-h(b_s)}{a_s-b_s}.
\tag{3.2}
$$
For a singular state it is $a_s$. To check (3.1), strict concavity in the nonsingular action gives uniqueness of the maximizing output and the envelope derivative $M_s'(v)=\rho_s$. With $m=\min_{y,x,s}Q(y\mid x,s)>0$, the derivative of its left side is at most $-2m$. The same slope bound at clipping points follows by the continuous envelope derivative. Its limits at the two infinities have opposite signs. This proves existence and uniqueness.

Set $V(0)=0,V(1)=v$, $R(s,1)=\rho_s$, $R(s,0)=1-\rho_s$ and $C_f=M_0(v)$. Then
$$
C_f+V(s)=\max_u\{f_s(u)+\mathbb E[V(Y_i)\mid s,u]\}.
\tag{3.3}
$$
The positive matrix $R$ has a unique positive stationary row $\pi$. Write $V_*=|v|$ and, when $d_s\ne0$, $u_s^*=(\rho_s-a_s)/d_s$.

**Lemma 3.1 (finite Bellman identity).** If the optimal action at each nonsingular state is interior, every autonomous input law satisfies
$$
NC_f-I_N
=D\left(P(Y_1^N\mid Y_0)\,\middle\|\,R_{Y_0}^{[N]}\,\middle|\,\lambda\right)
+\mathbb E[V(Y_N)-V(Y_0)].
\tag{3.4}
$$
At boundary optima, the right side is a lower bound.

**Proof.** At a singular state, $q_s(u)=a_s=\rho_s$ is independent of $u$, $f_s(u)=0$, and the local Bellman slack and divergence are both zero. We therefore need only consider nonsingular states. In output coordinates, the function optimized in such a state $s$ is
$$
G_s(q)=h(q)+(v-\kappa_s)q+a_s\kappa_s-h(a_s).
$$
For its maximizing $r=\rho_s$,
$$
G_s(r)-G_s(q)
=D(\mathrm{Ber}(q)\|\mathrm{Ber}(r))-G_s'(r)(q-r).
$$
The second term is zero at an interior optimum and nonnegative at a clipped optimum. Conditional on each actual output history, autonomy gives $q=q_s(P(X_i=1\mid Y_0^{i-1}))$. By (2.3), the chain-rule difference between the output entropy and its entropy conditional on $(X_1^N,Y_0)$ is the sum of the corresponding expected $f_s$. The divergence terms sum by the KL chain rule. The bias terms telescope with the sign in (3.4). No stationarity is needed. $\square$

## 3.2 Inverse words and exact simulation

Assume $d_0d_1\ne0$. Define
$$
A_x(s,y)=Q_s^{-1}(x,y)R(s,y),\qquad
p_s(w)=e_s^{\mathsf T}A_w\mathbf1,
\tag{3.5}
$$
with temporal-order products and $A_\varnothing=I$. Then
$$
A_0+A_1=R,\qquad
\sum_xp_s(wx)=p_s(w).
\tag{3.6}
$$
The exact-simulation condition is
$$
p_s(w)\ge0\quad\text{for both states and every finite word.}
\tag{E}
$$

**Lemma 3.2 (inverse block).** The physical block matrix from a known initial state $s$ is invertible, with inverse entries
$$
(K_s^{(n)})^{-1}(x_1^n,y_1^n)
=\prod_{i=1}^nQ_{y_{i-1}}^{-1}(x_i,y_i).
\tag{3.7}
$$
Its induced $\ell_1$ norm is at most $L^n$, where
$$
L=\max_{s,y}\sum_x|Q_s^{-1}(x,y)|>1.
\tag{3.8}
$$
The exact column norm is
$$
M_{s,n}=\max_{y_1^n}\prod_{i=1}^n c_{y_{i-1},y_i},
\quad c_{s,0}=\frac{a_s+b_s}{|d_s|},\quad
c_{s,1}=\frac{2-a_s-b_s}{|d_s|}.
\tag{3.9}
$$

**Proof.** In the product of the forward matrix and the proposed inverse, summing over $x_1$ identifies the first output coordinates; the next state labels then agree. Repeat through the block. For a fixed output column, absolute summation over the independent input coordinates factors into the product in (3.9). Both displayed column sums exceed one because $a_s,b_s$ lie strictly between zero and one. $\square$

Under (E), each $p_s$ is a consistent probability law, and it produces exactly the Markov output law $R_s^{[n]}$. Put
$$
\mu_*[w]=\pi A_w\mathbf1,\qquad
\zeta_*^n(s,w)=\pi_s p_s(w).
\tag{3.10}
$$
The input words are consistent on both ends because $R\mathbf1=\mathbf1$ and $\pi R=\pi$. A useful finite identity is
$$
\sum_x Q(y\mid x,s)A_x(s,t)=R(s,t)\mathbf1_{\{t=y\}}.
\tag{3.11}
$$
It implies the finite left-consistency relation
$$
\pi_y p_y(w)=\sum_{s,x}\pi_s Q(y\mid x,s)p_s(xw).
\tag{3.12}
$$

**Lemma 3.3 (interior actions in the equality branch).** Under (E), both nonsingular optimal actions lie strictly between zero and one.

**Proof.** Nonsingularity and positivity imply $C_f>0$: a nondegenerate iid input has positive information reward in a positive-probability informative state. Suppose $p_s(x)=0$ for an optimal symbol. The row $e_s^{\mathsf T}A_x$ has nonzero opposite entries and sum zero. If $A_x\mathbf1=0$, both states avoid $x$ and all optimal information rewards are zero, a contradiction. Otherwise $A_x\mathbf1$ is nonconstant. Therefore $p_s(xx)$ is nonzero, while the two length-two extensions of $x$ sum to zero. One is negative, contradicting (E). $\square$

For completeness, (E) is precisely $C=C_f$ in this nonsingular binary class [BC25]. The needed implication can also be seen directly. If a word has $p_s(w)=-\gamma< 0$, the inverse row in (3.7) has nonnegative expectation under every feasible future input, but expectation $-\gamma$ under the target output. If its range is $\omega$, block TV is at least $\gamma/\omega$ and block divergence at least $2\gamma^2/\omega^2$. After the first use, every actual physical state has probability at least $m$. Conditioning on past outputs and summing disjoint blocks in Lemma 3.1 gives a strictly positive asymptotic gap below $C_f$. Conversely, under (E), (3.10)--(3.12) define target input blocks independent of any actual initial state; the finite transfer bound proved in Theorem 6.1 gives loss at most $\log(1/m)+V_*$. Their asymptotic rate is $C_f$. This establishes the equivalence without assuming a limiting almost-simulation is exact.

## 3.3 The inherited two-state realization and bounded determinants

We recall the short construction to specify exactly the hidden-state resource being compared. Let
$$
\mathcal K=\overline{\operatorname{cone}\{A_w\mathbf1:w\text{ finite}\}}.
$$
Under (E), this cone lies in the nonnegative quadrant and is invariant under both symbols. If it is a ray, $A_x\mathbf1=p(x)\mathbf1$ and the target is iid. Otherwise its normalized section is an interval with endpoints $r_\ell=(1-\ell,\ell)^{\mathsf T}$ and $r_u$, where
$$
0\le\ell< \tfrac12< u\le1.
$$
Indeed, if $\mathbf1$ were extreme, its decomposition $A_0\mathbf1+A_1\mathbf1=\mathbf1$ would force every word vector onto that ray. Set
$$
T=(r_\ell\ r_u),\qquad U=T\operatorname{diag}(T^{-1}\mathbf1),\qquad
B_x=U^{-1}A_xU.
\tag{3.13}
$$
Cone invariance gives $B_x\ge0$, while $U\mathbf1=\mathbf1$, $U\ge0$ and $(B_0+B_1)\mathbf1=\mathbf1$. The row $\alpha=\pi U$ is a stationary probability row for $B_0+B_1$, and
$$
\mu_*[w]=\alpha B_w\mathbf1.
\tag{3.14}
$$
Thus a source can emit $x$ and move from hidden state $i$ to $j$ with probability $B_x(i,j)$, never consulting the channel output. This is an edge-emitting realization. Each $B_x$ is substochastic, so its spectral radius is at most one and $|\det A_x|=|\det B_x|\le1$. This construction and the finite cone test are inherited results, not new contributions of this paper. Crucially, $B_x\ge0$ does not imply $B_x>0$.

# 4. A converse for all time-varying visible-memory sources

## 4.1 A conditional minor

For a law $P$ on $k+2$ bits and $j\in\{0,1\}$ define
$$
F_{j,k}(P)=P(0j^k0)P(1j^k)-P(1j^k0)P(0j^k).
\tag{4.1}
$$
Shorter words are prefix events in the same block.

**Lemma 4.1.** Fix a positive-probability output history $H=Y_0^b$ and a complete future block of length $k+2$. If the input satisfies (2.4), its conditional future input law satisfies $F_{j,k}=0$. Moreover, on the probability simplex,
$$
|F_{j,k}(P)-F_{j,k}(P')|\le4\mathrm{TV}(P,P').
\tag{4.2}
$$

**Proof.** Given a future input prefix of length $k+1$, the final input transition is $K_{b+k+2}(\cdot\mid X_{b+2}^{b+k+1},Y_0)$. Conditioning further on $H$ does not change it: $H$ is generated from earlier inputs and earlier innovations, and those are integrated out using (2.4) and (2.3). Hence the prefixes $0j^k$ and $1j^k$ have the same probability of a final zero whenever they occur. A prefix of probability zero has an identically zero extension row, so no division by a context probability is needed. The determinant vanishes. For (4.2), telescope its two products; every event probability changes by at most TV and every factor lies in $[0,1]$. $\square$

This differs from the stationary run identity. For independent but nonidentically distributed $X_1\sim\mathrm{Ber}(1/4)$ and $X_2\sim\mathrm{Ber}(3/4)$, the old run expression $P(00)-P(0)^2$ equals $-3/8$, whereas (4.1) is zero. A mixture of two iid laws selected by a persistent seed can have a nonzero (4.1); such a mixture is not zero-memory under Definition 2.1.

**Lemma 4.2 (target obstruction).** In the exact-simulation class,
$$
F_{j,k}(p_s)=\gamma_s\det(A_j)^k,
\qquad
\gamma_s=\frac{R(s,0)R(s,1)}{d_s}(u_1^*-u_0^*).
\tag{4.3}
$$

**Proof.** Form the matrix with rows $e_s^{\mathsf T}A_0$ and $e_s^{\mathsf T}A_1$, multiply it by $A_j^k$, and then by the matrix with columns $A_0\mathbf1$ and $\mathbf1$. Its determinant is (4.1). The first determinant equals $R(s,0)R(s,1)/d_s$, since its rows are the rows of $Q_s^{-1}$ scaled by the two output probabilities. The last determinant is $(1-u_0^*)-(1-u_1^*)$. Determinant multiplicativity proves (4.3). $\square$

## 4.2 Uniform finite-horizon lower bound

Put
$$
\gamma=\min_s|\gamma_s|,\qquad
\delta=\max_{j\in\{0,1\}}|\det A_j|,\qquad
\beta_k=\frac{\gamma^2\delta^{2k}}{8L^{2(k+2)}}.
\tag{4.4}
$$

**Theorem 4.3 (time-varying memory converse).** Suppose (E), $d_0d_1\ne0$, $u_0^*\ne u_1^*$, and $\delta>0$. For every $N\ge1$, $k\ge0$, every initial-state law and every input satisfying (2.4),
$$
\boxed{
NC-I_N\ge\left\lfloor\frac{N}{k+2}\right\rfloor\beta_k-V_*.
}
\tag{4.5}
$$
Here $C=C_f$, and $\beta_k>0$.

**Proof.** Choose a symbol attaining $\delta$ and condition on a completed output history before a full block. Its actual starting state $s$ is known. Lemmas 4.1--4.2 imply
$$
\mathrm{TV}(P(X_{b+1}^{b+k+2}\mid H),p_s)
\ge\frac{|\gamma_s|\delta^k}{4}.
$$
Both are probability laws; (E) is essential here. The ordinary physical block channel maps them to the actual conditional output block and $R_s^{[k+2]}$. Lemma 3.2 therefore gives output TV at least $|\gamma_s|\delta^k/(4L^{k+2})$. Pinsker's inequality gives block divergence at least $\beta_k$. Partition into disjoint complete blocks. The KL chain rule sums the conditional divergences; the remainder is nonnegative. Lemma 3.1 contributes a bias bounded below by $-V_*$. This proves (4.5). $\square$

The proof needs no stationary averaging, compactness, maximizing source, ergodicity, or positive input context. It is restricted throughout to (E); outside this branch the target inverse law may be signed and the probability-simplex estimate (4.2) cannot be applied to it.

The exact norm in (3.9) may replace $L^{k+2}$ separately for each state, giving the stronger constant
$$
\min_s\frac{\gamma_s^2\delta^{2k}}{8M_{s,k+2}^2}.
\tag{4.6}
$$
The two-state recursion $M_{s,n+1}=\max_y c_{s,y}M_{y,n}$, $M_{s,0}=1$, computes it with linear arithmetic cost in $n$. No universal improvement in the exponent is claimed from this optional refinement.

# 5. The full binary equality-class dichotomy

The determinant hypothesis in Theorem 4.3 is automatic in its non-iid equality class. The key extra fact is specific to feedback-optimal binary channels, rather than general hidden-Markov representations.

**Lemma 5.1 (strict logistic entropy-secant inequality).** Let $0< a< b< 1$, $d\ne0$ and
$$
T_d(p)=\frac{e^d p}{1+(e^d-1)p},\qquad
\kappa(a,b)=\frac{h(b)-h(a)}{b-a}.
$$
Then
$$
\operatorname{sgn}\bigl(\kappa(T_d(a),T_d(b))+d-\kappa(a,b)\bigr)
=\operatorname{sgn}(d).
\tag{5.1}
$$

**Proof.** Let $\mathbb E$ denote uniform averaging on $[a,b]$, $f(p)=h'(p)=-\operatorname{logit}(p)$, and
$$
w(p)=T_d'(p)=\frac{e^d}{(1+(e^d-1)p)^2}>0.
$$
The fundamental theorem of calculus, substitution, and $h'(T_d(p))=h'(p)-d$ give
$$
\kappa(a,b)=\mathbb E f,\qquad
\kappa(T_d(a),T_d(b))+d=\frac{\mathbb E(fw)}{\mathbb Ew}.
$$
The covariance has the exact representation
$$
\mathbb E(fw)-\mathbb Ef\,\mathbb Ew
=\frac1{2(b-a)^2}\int_a^b\!\int_a^b
(f(p)-f(q))(w(p)-w(q))\,dp\,dq.
$$
For $d>0$, both functions are strictly decreasing, so the integrand is positive off the diagonal. It is bounded below by a positive number on a separated pair of closed subintervals, making the integral strictly positive. For $d< 0$, $w$ is strictly increasing and the integral is strictly negative by the same argument. Division by $\mathbb Ew>0$ proves (5.1). $\square$

**Lemma 5.2 (simultaneously singular symbols).** With both state channels nonsingular and both Bellman actions interior, $\det A_0=\det A_1=0$ implies $Q_0=Q_1$.

**Proof.** The two determinant equations, using strictly positive output entries, imply
$$
\frac{R(0,0)R(1,1)}{R(0,1)R(1,0)}
=\frac{\operatorname{odds}(b_1)}{\operatorname{odds}(b_0)}
=\frac{\operatorname{odds}(a_1)}{\operatorname{odds}(a_0)}.
\tag{5.2}
$$
Interior optimality gives $\operatorname{logit}(\rho_s)=v-\kappa_s$, so the log of the left side is $d=\kappa_0-\kappa_1$. Thus $a_1=T_d(a_0)$ and $b_1=T_d(b_0)$. Sort $a_0,b_0$ increasingly; the entropy secant is invariant under exchanging its endpoints. If $d\ne0$, Lemma 5.1 contradicts $\kappa_1+d=\kappa_0$. Hence $d=0$ and both endpoint pairs coincide. $\square$

**Theorem 5.3 (iid or positive loss at every finite visible depth).** Among all strictly positive binary POST channels satisfying $C=C_f$, exactly the following alternatives occur:

1. At least one state channel is singular, or both are nonsingular and $u_0^*=u_1^*$. An iid input attains capacity.
2. Both state channels are nonsingular and $u_0^*\ne u_1^*$. Then $\gamma>0$, $\delta>0$, and every time-varying input of every finite visible depth satisfies (4.5).

In the second branch a two-hidden-state source attains capacity, but no fixed finite intrinsic visible depth attains its information rate, even with arbitrary time variation.

**Proof.** At a singular state the output row and information reward do not depend on the input. Using the informative state's optimal mixture iid at both states preserves the optimal reward and state dynamics; when both states are singular capacity is zero. In the nonsingular common-mixture branch, that same iid law implements both optimal output rows. In the remaining branch, equality implies (E) and Lemma 3.3 gives interiority. If $\delta=0$, Lemma 5.2 makes the two channels identical; their common unique maximizing mixture contradicts $u_0^*\ne u_1^*$. Thus $\delta>0$, and positivity of the factors in (4.3) gives $\gamma>0$. Apply Theorem 4.3 and divide by $N$. The construction in Section 3.3 gives the hidden source. $\square$

For fixed $k$ define, at a fixed initial-state law,
$$
C_k^{\mathrm{tv}}=\limsup_{N\to\infty}\frac1N
\sup_{P\text{ satisfying }(2.4)} I_N.
$$
The theorem gives
$$
C-C_k^{\mathrm{tv}}\ge\frac{\beta_k}{k+2}>0.
\tag{5.3}
$$
It includes every stationary $k$-step source and strengthens the inherited stationary theorem. The infimum memory resource is a window of **observed input symbols**, not the number of hidden generator states or the total memory of a message-carrying encoder.

# 6. A finite reverse-divergence transfer

The next argument avoids infinite-past filtering, stationary extensions and entropy-rate interchanges.

**Theorem 6.1.** Under (E) with nonsingular state channels, let $\mu_N$ be an autonomous input law independent of an arbitrary physical initial-state law $\lambda$. If $\mu_N\ll\mu_{*,N}$, then
$$
\boxed{
NC_f-I_N\le D(\mu_N\|\mu_{*,N})+\log(1/m)+V_*.
}
\tag{6.1}
$$

**Proof.** From (3.12),
$$
\zeta_*^N(s,w)
=\sum_{r,x}\pi_r p_r(xw)Q(s\mid x,r)
\ge m\sum_{r,x}\pi_r p_r(xw)=m\mu_*[w].
\tag{6.2}
$$
Thus, on every target-positive word, $P_*(Y_0=s\mid X_1^N=w)\ge m$. The KL chain rule gives
$$
D(\lambda\otimes\mu_N\|\zeta_*^N)
\le D(\mu_N\|\mu_{*,N})+\log(1/m).
$$
Both joint laws pass through the same physical channel retaining $Y_0$. The target output law is $\pi R^{[N]}$. By data processing and the initial-state KL chain rule,
$$
\begin{aligned}
D(P(Y_1^N\mid Y_0)\|R_{Y_0}^{[N]}\mid\lambda)
&=D(P(Y_0^N)\|\pi R^{[N]})-D(\lambda\|\pi)\\
&\le D(\mu_N\|\mu_{*,N})+\log(1/m).
\end{aligned}
$$
Lemma 3.3 permits the equality in Lemma 3.1; bounding its bias above proves (6.1) directly with $C_f$. The implication (E)$\Rightarrow C=C_f$ in Section 3.2 then identifies $C_f$ with $C$; that identification is not assumed in the proof of (6.1). $\square$

The target initial state is generally correlated with its input block. Equation (6.2) is why an independent actual initial state can be substituted at a constant cost. Incorrectly assuming the target itself has independent initialization would remove a real proof obligation.

# 7. An explicit finite-memory upper bound

Add the hypothesis that (3.14) has a realization $B_0,B_1>0$ entrywise. This is a finite-checkable sufficient hypothesis, not a consequence asserted for every equality-channel boundary.

For a positive matrix $B=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ set
$$
\vartheta(B)=\frac{|\sqrt{ad}-\sqrt{bc}|}{\sqrt{ad}+\sqrt{bc}},\qquad
D(B)=\left|\log\frac{ad}{bc}\right|.
$$
Define
$$
\theta=\max_x\vartheta(B_x)< 1,\quad D=\max_xD(B_x),\quad
\beta=\min_{x,i}(B_x\mathbf1)_i>0,\quad
O=|(B_1\mathbf1)_1-(B_1\mathbf1)_0|,
\quad K=\frac{O^2D^2}{16\beta(1-\beta)}.
\tag{7.1}
$$
Since the symbol sum is stochastic, $\beta\le1/2$.

**Lemma 7.1 (elementary filtering estimate).** After any common input word of length $k\ge1$, hidden posteriors with arbitrary starting priors have next-symbol predictions differing by at most
$$
\frac{OD}{4}\theta^{k-1}.
\tag{7.2}
$$

**Proof.** If a row prior has odds $t$, updating by $B$ produces odds $\Phi_B(t)=(b+dt)/(a+ct)$. Direct differentiation gives
$$
\frac{d\log\Phi_B(t)}{d\log t}
=\frac{t(ad-bc)}{(a+ct)(b+dt)}.
$$
The denominator divided by $t$ is $ab/t+(ad+bc)+cdt$, whose minimum is $(\sqrt{ad}+\sqrt{bc})^2$. This proves the uniform derivative bound $\vartheta(B)$. After the first positive update, even endpoint starting priors give log odds in the interval with endpoints $\log(b/a)$ and $\log(d/c)$, of length $D(B)$. The remaining $k-1$ updates contract that distance by at most $\theta^{k-1}$. The logistic map is $1/4$-Lipschitz, and the emission probability is affine in the hidden posterior with slope of magnitude $O$. $\square$

For $k\ge1$, define the canonical input source by initial context law $\mu_{*,k}$ and transitions
$$
q_k(a\mid w)=\frac{\mu_*[wa]}{\mu_*[w]},\qquad |w|=k.
\tag{7.3}
$$
All denominators are positive. Left consistency shows that $\mu_{*,k}$ is stationary for its context chain. Denote its finite laws by $\mu_N^{(k)}$; they agree with $\mu_*$ through length $k+1$.

**Lemma 7.2.** If $0< \theta< 1$, then
$$
D(\mu_N^{(k)}\|\mu_{*,N})
\le(N-k)_+K\theta^{2(k-1)}.
\tag{7.4}
$$

**Proof.** The first $k$-block divergence is zero. Subsequently the actual transition is (7.3), while the reference transition conditions on the entire finite prefix. Before their common last-$k$ suffix, the corresponding hidden priors may differ arbitrarily, so Lemma 7.1 applies. Both predictions lie in $[\beta,1-\beta]$. The elementary inequality $\log z\le z-1$ gives
$$
D(\mathrm{Ber}(p)\|\mathrm{Ber}(q))
\le\frac{(p-q)^2}{q(1-q)}
\le\frac{(p-q)^2}{\beta(1-\beta)}.
$$
The KL chain rule and the uniform prefix bound prove (7.4). If $N\le k$, the input laws coincide and both sides are zero. $\square$

If $\theta=0$, both positive symbol matrices have rank one. Each next posterior then depends only on the last symbol, so the target is first-order Markov and its canonical source is exact for $k\ge1$. This case is handled directly, without an ambiguous $0^0$ expression. If $O=0$, the target is iid and again exact. The non-iid equality branch of Theorem 5.3 excludes both exceptional cases.

**Theorem 7.3 (constructive finite-horizon upper bound).** Under the positive-realization hypothesis in the non-iid equality branch, for every $N\ge1$, $k\ge1$ and arbitrary independent initial-state law,
$$
\boxed{
NC-I_N(\mu_N^{(k)})
\le(N-k)_+K\theta^{2(k-1)}+B_{\mathrm{init}},
\qquad B_{\mathrm{init}}=\log(1/m)+V_*.
}
\tag{7.5}
$$

**Proof.** Combine Theorem 6.1 and Lemma 7.2. $\square$

Strict positivity of the hidden symbol matrices is used only for this upper bound. For a general sofic source, a finite-order approximation can create longer forbidden words, making reverse KL infinite. We have not established whether every such obstruction can occur in a feedback-optimal POST realization; no counterexample in the present channel class is asserted. The lower theorem and dichotomy do not require the extra positivity assumption.

# 8. The logarithmic visible-window law

Fix a channel in the non-iid equality branch with a positive realization, an initial-state law $\lambda$, and a tolerance $B>B_{\mathrm{init}}$. Define
$$
k_{\min}(N,B;\lambda)=\min\{0\le k\le N:
\exists P\text{ satisfying }(2.4),\ I_N\ge NC-B\}.
\tag{8.1}
$$
The input is allowed to know $Y_0$ in this minimization. The upper construction works independently of it. Existence follows by taking the target $N$-block law and applying (6.1).

**Theorem 8.1.** For every fixed $B>B_{\mathrm{init}}$ and every $\lambda$,
$$
k_{\min}(N,B;\lambda)=\Theta(\log N),\qquad N\longrightarrow\infty.
\tag{8.2}
$$
Constants can be chosen uniformly in $\lambda$. They depend on the fixed channel, the displayed realization and $B$.

**Proof.** Write
$$
b=\frac{\gamma^2}{8L^4},\qquad q=\frac{\delta^2}{L^2}.
$$
Theorem 5.3 gives $\delta>0$; Section 3.3 gives $\delta\le1$; Lemma 3.2 gives $L>1$. Hence $b>0$ and $0< q< 1$. Any feasible input in (8.1) satisfies
$$
b\left\lfloor\frac{N}{k+2}\right\rfloor q^k\le B+V_*.
\tag{8.3}
$$
If $k+2\le N/2$, the floor is at least $N/(2(k+2))$. Taking logs yields
$$
(-\log q)k+\log(k+2)
\ge\log N+\log\frac{b}{2(B+V_*)}.
$$
If $k$ already exceeds a fixed multiple of $\log N$, the required lower bound is immediate; otherwise $\log(k+2)\le\log\log N+O(1)$. If $k+2>N/2$, the lower bound is likewise immediate. Thus
$$
k_{\min}\ge\frac{\log N-\log\log N-O(1)}{-\log q}.
\tag{8.4}
$$
For the upper bound take
$$
k_N=\min\left\{N,
1+\left\lceil\frac{\log\max\{1,NK/(B-B_{\mathrm{init}})\}}{-2\log\theta}\right\rceil\right\}.
\tag{8.5}
$$
If $k_N=N$, the reverse input divergence is zero. Otherwise Theorem 7.3 bounds the excess over $B_{\mathrm{init}}$ by $B-B_{\mathrm{init}}$. This proves feasibility with $k_N=O(\log N)$ and establishes (8.2). $\square$

The tolerance restriction is substantive: an $O(1)$ initialization estimate does not prove feasibility for every arbitrarily small fixed $B$. The theorem concerns the **minimum** sufficient window; it does not prohibit using a much larger window.

Similarly, (5.3) and (7.5), after division by $N$, give
$$
\frac{bq^k}{k+2}\le C-C_k^{\mathrm{tv}}
\le K\theta^{2(k-1)},\qquad k\ge1.
\tag{8.6}
$$
Consequently the smallest visible depth allowing rate loss at most $\epsilon$ is $\Theta(\log(1/\epsilon))$ as $\epsilon\downarrow0$. The upper and lower exponential bases need not match; neither (8.2) nor (8.6) asserts a sharp leading constant or an optimal decay exponent. A context implementation uses at most $2^k$ states, while the inherited target uses two hidden states. There is no contradiction because these are different resource constraints.

# 9. A sharp local hierarchy near every informative memoryless channel

The two preceding exponential bounds have a stronger consequence when the channel itself approaches a memoryless channel. The exponents here describe that parameter limit at each fixed memory order. They do not identify the optimal exponential base in $k$ at a fixed channel.

## 9.1 Uniform local realization and two intrinsic quantities

Fix $a,b\in(0,1)$ with $a\ne b$, and let $Q^\circ$ have both state rows equal to $(a,b)$. At this point $v=0$, and the unique optimal input mixture is interior: the derivatives of the binary mutual-information reward at the two input endpoints are respectively strictly positive and strictly negative, by the positive KL divergences between the distinct output columns. Thus both symbol probabilities $p_x$ are positive.

**Lemma 9.1 (one positive realization on an open neighborhood).** There exist an open four-parameter neighborhood $\mathcal U$ of $Q^\circ$ and a fixed positive invertible row-stochastic matrix
$$
U_h=\begin{pmatrix}1/2&1/2\\1/2-h&1/2+h\end{pmatrix},
\qquad h>0,
\tag{9.1}
$$
such that $B_x(Q)=U_h^{-1}A_x(Q)U_h$ is strictly positive for every $Q\in\mathcal U$. The neighborhood can be chosen with uniform positive lower bounds on physical channel entries, $|d_s|$, the optimal action's distance from the endpoints, and the entries of both $B_x$.

**Proof.** At $Q^\circ$, write $A_x=\mathbf1 r_x$, where $r_x$ may be signed but $r_x\mathbf1=p_x>0$. Since $U_h^{-1}\mathbf1=\mathbf1$,
$$
B_x(Q^\circ)=\mathbf1\bigl(p_x/2-h\,r_x(1),\
p_x/2+h\,r_x(1)\bigr).
$$
Take, for example,
$$
0< h< \min\left\{\frac14,\min_x\frac{p_x}{4(|r_x(1)|+1)}\right\}.
$$
Both entries are positive. In the interior branch the Bellman equation is smooth and its derivative with respect to $v$ is bounded above by a strictly negative number. The implicit function theorem makes $v,\rho_s,u_s^*$ continuous locally (indeed analytic). Inversion of $Q_s$ is continuous because $a\ne b$. Shrink an open neighborhood with compact closure inside this region. Continuity preserves all the asserted strict margins. $\square$

The positive realization proves (E) throughout this neighborhood: $p_s(w)=e_s^{\mathsf T}U_h B_w\mathbf1\ge0$. Absence of feedback gain near an informative memoryless channel is already a prior conclusion [ZCW26]; Lemma 9.1 supplies a convenient common realization for the bounds below, not a new general no-feedback-gain claim.

Define the two channel quantities
$$
\sigma(Q)=|u_1^*(Q)-u_0^*(Q)|,\qquad
\delta(Q)=\max_x|\det A_x(Q)|.
\tag{9.2}
$$
The first measures disagreement between the two optimal input mixtures. The second measures departure of the target symbol operators from rank one. Both vanish at $Q^\circ$. If $\sigma=0$, the target is iid and the optimized rate deficit is zero. If $\sigma>0$, Theorem 5.3 ensures $\delta>0$.

**Theorem 9.2 (local optimized memory hierarchy).** After shrinking $\mathcal U$, there are constants $c,a,M,A>0$, independent of $Q,N,k$ and the physical initial-state law, such that every $Q\in\mathcal U$ with $\sigma>0$ satisfies
$$
\boxed{
\frac{c}{k+2}\sigma^2(a\delta^2)^k
\le C-C_k^{\mathrm{tv}}
\le 4M\sigma^2(A\delta^2)^k,\qquad k\ge0.
}
\tag{9.3}
$$
For each fixed $k$, this is the uniform local comparison
$$
C-C_k^{\mathrm{tv}}=\Theta_k(\sigma^2\delta^{2k}).
\tag{9.4}
$$
The finite-horizon versions are
$$
NC-I_N\ge c\left\lfloor\frac{N}{k+2}\right\rfloor
\sigma^2(a\delta^2)^k-|v|
\tag{9.5}
$$
for every admissible time-varying input, and, for the canonical construction with $k\ge1$,
$$
NC-I_N(\mu_N^{(k)})
\le 4M(N-k)_+\sigma^2(A\delta^2)^k+3M\sigma^2+|v|.
\tag{9.6}
$$
For $k=0$, an iid input satisfies the sharper bound $NC-I_N\le NM\sigma^2+|v|$. When $\sigma=0$, the iid branch is treated directly, with zero asymptotic rate loss.

**Proof.** Let all physical entries be at least $m_0>0$, let $L\le\overline L$, and let all entries of $B_x$ be at least $\eta>0$ on the neighborhood. Shrink it further so that $\delta\le2\eta^2$. The positive margins can be fixed first and kept while shrinking. Set
$$
b_{\mathrm{em}}=(2\eta)(1-2\eta),\quad
M=\frac1{h^2b_{\mathrm{em}}},\quad
T=\frac1{4\eta^2},\quad A=T^2,\quad
a=\overline L^{-2},\quad c=\frac{m_0^4}{8\overline L^4}.
$$
The symbol probabilities have $\beta\ge2\eta$, and the difference of the entries of $B_1\mathbf1=U_h^{-1}(u_0^*,u_1^*)^{\mathsf T}$ is exactly $(u_1^*-u_0^*)/h$. Consequently
$$
O=\sigma/h,\qquad
G:=\frac{O^2}{\beta(1-\beta)}\le M\sigma^2.
$$
For a positive symbol matrix,
$$
\vartheta(B)=\frac{|\det B|}{(\sqrt{ad}+\sqrt{bc})^2}
\le T\delta\le\frac12,
\qquad D(B)=4\operatorname{artanh}\vartheta(B)\le8T\delta.
$$
Here $a,b,c,d$ inside the matrix formula are its four entries, not the fixed neighborhood constants. Thus
$$
K\le4MT^2\sigma^2\delta^2,\qquad
K\theta^{2(k-1)}\le4M\sigma^2(A\delta^2)^k
\quad(k\ge1).
\tag{9.7}
$$
Also $\gamma\ge m_0^2\sigma$, since $R(s,y)\ge m_0$ and $|d_s|\le1$. Substituting into Theorem 4.3 proves (9.5).

It remains to control initialization by a quantity that tends to zero. For each actual physical initial state $s$, the target $p_{s,N}$ has hidden prior $e_s^{\mathsf T}U_h$. By data processing through the same physical block channel,
$$
D(P(Y_1^N\mid s)\|R_s^{[N]})
\le D(\mu_N\|p_{s,N}).
\tag{9.8}
$$
For the canonical input's first $\min(k,N)$ steps, its target-stationary initialization and $e_s^{\mathsf T}U_h$ may give different hidden priors. The first prediction differs by at most $O$. At step $i\ge2$, the common prefix of length $i-1$ bounds the difference by $OD\theta^{i-2}/4$. Their KL contribution is at most
$$
H:=G+\frac{K}{1-\theta^2}
\le\left(1+\frac43\right)M\sigma^2
< 3M\sigma^2.
\tag{9.9}
$$
Indeed $K\le4M\sigma^2(T\delta)^2\le M\sigma^2$ and $\theta\le1/2$. At subsequent steps the common last-$k$ suffix gives (9.7). This remains valid when $N\le k$, with zero tail. Average (9.8) over the initial-state law and apply the Bellman identity to obtain (9.6).

For $k=0$, use iid input with the target one-symbol marginal. That number and every conditional prediction of $p_s$ lie in the same hidden-emission interval. Their distance is at most $O$, so each KL term is at most $G$. This proves the stated iid bound.

Finally take the supremum over the full $N$-dependent time-varying class in (9.5), divide by $N$, and then take the limsup in the definition of $C_k^{\mathrm{tv}}$. The lower bound is uniform before either operation. The upper bounds exhibit feasible sources independent of the physical initial state. Boundary terms vanish after division by $N$, proving (9.3). $\square$

The upper mechanism is related to earlier finite-history stabilization results for almost-memoryless and rank-one hidden-Markov models [ZDKA06, HM07]. In particular, the principle that a longer history captures additional perturbation orders is prior work. Equation (9.3) additionally gives a matching positive lower order for the **best law in the entire time-varying input class**, identifies two POST optimality invariants, and retains a finite-horizon boundary estimate that vanishes at the memoryless limit. It is not a new general HMM entropy-expansion theorem.

## 9.2 Parameter exponents and finite-horizon integer thresholds

**Corollary 9.3.** Let $Q_\varepsilon\in\mathcal U$ approach $Q^\circ$ as $\varepsilon\downarrow0$, and assume
$$
\sigma(Q_\varepsilon)=\Theta(\varepsilon^s),\qquad
\delta(Q_\varepsilon)=\Theta(\varepsilon^r),\qquad r,s>0.
\tag{9.10}
$$
No analyticity assumption on the path is needed. For every fixed $k\ge0$,
$$
C(Q_\varepsilon)-C_k^{\mathrm{tv}}(Q_\varepsilon)
=\Theta_k(\varepsilon^{\,2s+2rk}).
\tag{9.11}
$$
Fix any $B>0$, any $p>0$, and $N_\varepsilon=\lfloor\varepsilon^{-p}\rfloor$. Define the minimum feasible window as in (8.1), using the channel $Q_\varepsilon$. If $p$ is not one of $2s+2rj$, $j=0,1,\ldots$, then, for every sufficiently small $\varepsilon$,
$$
\boxed{
k_{\min}(N_\varepsilon,B;\lambda)
=\max\left\{0,\left\lceil\frac{p-2s}{2r}\right\rceil\right\}.
}
\tag{9.12}
$$
The same cutoff in $\varepsilon$ works for all physical initial-state laws. At a critical power $p=2s+2rj$, the minimum is eventually confined to $\{j,j+1\}$; the theorem does not determine which value holds for a particular tolerance.

**Proof.** Equation (9.11) follows directly from (9.3). For a fixed $k$, if $p>2s+2rk$, the positive term in (9.5) diverges, whereas $|v(Q_\varepsilon)|\to0$ by continuity and $v(Q^\circ)=0$. Hence every admissible $k$-memory law has total loss tending to infinity. If $p< 2s+2rk$, the upper construction in (9.6) has total loss with limsup at most zero: its main term, $\sigma^2$ initialization term and bias span all tend to zero. The lower bound gives liminf at least zero, so the loss tends to zero. The iid estimate handles $k=0$. Nesting of the memory classes now gives (9.12). At a critical power, order $j-1$ fails when $j\ge1$, and order $j+1$ succeeds; the order-$j$ bounds are positive finite constants whose comparison with $B$ is not resolved. $\square$

The shrinking initialization bound is essential here. The fixed constant in (6.1) alone would not prove the assertion for every $B>0$. The statement compares an optimized input resource with an information deficit; it does not establish reliable finite-error coding rates.


# 10. A fully explicit rational example

Take
$$
(a_0,b_0,a_1,b_1)=\left(\tfrac14,\tfrac34,\tfrac3{10},\tfrac7{10}\right).
\tag{10.1}
$$
The inherited exact certificate [BC25] has both optimal output rows $(1-r,r)$, where $r=t/(1+t)$ and
$$
3^9 5^{20}t^{20}-2^{20}7^{14}=0,\qquad
\frac{4763}{5000}< t< \frac{9527}{10000}.
\tag{10.2}
$$
The polynomial is strictly increasing for $t>0$, and its endpoint signs are exact integer comparisons. In particular $487/1000< r< 489/1000< 1/2$, $v=\log t< 0$, and $m=1/4$.

Here
$$
A_0=\begin{pmatrix}\frac32(1-r)&-\frac12r\\
\frac74(1-r)&-\frac34r\end{pmatrix},\quad
A_1=\begin{pmatrix}-\frac12(1-r)&\frac32r\\
-\frac34(1-r)&\frac74r\end{pmatrix},\quad L=\frac52.
$$
Direct multiplication yields
$$
\det A_0=-\frac{r(1-r)}4,\quad \det A_1=\frac{r(1-r)}4,
\quad u_1^*-u_0^*=\frac{2r-1}{4}.
$$
Thus $\delta=r(1-r)/4>3/50$ and
$$
\gamma=\frac{r(1-r)(1-2r)}2>\frac1{400}.
$$
These inequalities already follow from the rough rational bracket. Substitution in (4.5) proves, for every time-varying $k$-memory law,
$$
\boxed{
NC-I_N\ge\frac1{50000000}
\left\lfloor\frac{N}{k+2}\right\rfloor
\left(\frac9{15625}\right)^k-\log(1/t).
}
\tag{10.3}
$$

The cone endpoints $\ell=97/197$, $u=103/203$ give
$$
U=\begin{pmatrix}1/2&1/2\\97/200&103/200\end{pmatrix},\qquad
\alpha=(1-r,r)U,
$$
and the positive symbol matrices
$$
B_0=\begin{pmatrix}
8659r/1200-41/12&8941r/1200-41/12\\
59/12-11041r/1200&59/12-11359r/1200
\end{pmatrix},
\tag{10.4}
$$
$$
B_1=\begin{pmatrix}
47/12-8677r/1200&47/12-8923r/1200\\
11023r/1200-53/12&11377r/1200-53/12
\end{pmatrix}.
\tag{10.5}
$$
Their similarity to $A_x$ is checked by ordinary rational polynomial multiplication. On the exact interval
$$
\frac{4763}{9763}\le r\le\frac{9527}{19527},
$$
all entries are strictly positive, $\beta\ge1/4$ and $O\le1/2$. For each matrix with entries $a,b,c,d$, exact interval products verify
$$
64ad\le289bc,\qquad64bc\le289ad.
$$
These imply $\vartheta(B)\le9/25$. Also
$$
D(B)=4\operatorname{artanh}(\vartheta(B))
\le\frac{4\vartheta(B)}{1-\vartheta(B)^2}
\le\frac{225}{136}< \frac53.
$$
The middle bound follows by integrating $(1-u^2)^{-1}\le(1-z^2)^{-1}$ over $0\le u\le z$. Hence $K\le25/108$ and the constructive upper bound is
$$
\boxed{
NC-I_N(\mu_N^{(k)})
\le\frac{25}{108}(N-k)_+
\left(\frac{81}{625}\right)^{k-1}+\log(4/t),\quad k\ge1.
}
\tag{10.6}
$$
Every constant needed for (10.3)--(10.6) is certified by integer or rational interval arithmetic. The decimal $r\approx0.4878700911$ is illustrative only.

# 11. Two paths with different sharp memory hierarchies

## 11.1 A symmetric perturbation with exponents $2k+4$

Take the whole interval
$$
(a_0,b_0,a_1,b_1)=
\left(\frac14,\frac34,\frac14+\varepsilon,\frac34-\varepsilon\right),
\qquad0< \varepsilon\le\frac1{1000}.
\tag{11.1}
$$
Define exactly
$$
v=h(1/4)-h(1/4+\varepsilon),\quad
r=\frac{e^v}{1+e^v},\quad z=\frac12-r.
\tag{11.2}
$$
Both entropy secant slopes vanish. The interior state maxima are
$\log(1+e^v)-h(a_s)$, so (11.2) solves the Bellman equation. Since
$$
-v=\int_{1/4}^{1/4+\varepsilon}\log\frac{1-p}{p}\,dp,
\qquad \varepsilon< -v< \frac65\varepsilon,
\qquad0< z< \frac3{10}\varepsilon,
\tag{11.3}
$$
the output value $r$ lies strictly inside both physical intervals. The lower logarithmic bound follows from $e< 11/4< 749/251$, and the upper one from $e^{6/5}>401/125>3$; the exponential estimates follow from their positive-term series. Thus this is the exact optimum, rather than a truncated expansion.

Use the same $U$ as in Section 10, with determinant $3/200$. At $\varepsilon=z=0$,
$$
B_0^\circ=\begin{pmatrix}203/800&197/800\\203/800&197/800\end{pmatrix},
\qquad
B_1^\circ=\begin{pmatrix}191/800&209/800\\191/800&209/800\end{pmatrix}.
$$
The exact difference formula is
$$
B_x=B_x^\circ+\frac{M_x}{1200(1-4\varepsilon)},
\tag{11.4}
$$
where
$$
M_0=\begin{pmatrix}
-162364\varepsilon z-1200\varepsilon+1191z&
-167236\varepsilon z+1200\varepsilon+1209z\\
152836\varepsilon z+1200\varepsilon+1191z&
157564\varepsilon z-1200\varepsilon+1209z
\end{pmatrix},
$$
$$
M_1=\begin{pmatrix}
162292\varepsilon z+1200\varepsilon-1173z&
167308\varepsilon z-1200\varepsilon-1227z\\
-152908\varepsilon z-1200\varepsilon-1173z&
-157492\varepsilon z+1200\varepsilon-1227z
\end{pmatrix}.
$$
Direct rational multiplication checks these polynomial identities. Every entry difference is bounded by
$$
\varepsilon\,
\frac{167308(3/10)(1/1000)+1200+1227(3/10)}
{1200(1-4/1000)}< 2\varepsilon.
$$
Consequently every entry of $B_x$ lies in $[23/100,27/100]$. This is a uniform positive-realization certificate, proving (E) and $C=C_f$ on the entire displayed interval.

The exact invariants and norm are
$$
u_1^*-u_0^*=\frac{\varepsilon(2r-1)}{d_0d_1},\quad
\delta=\frac{\varepsilon r(1-r)}{d_0d_1},\quad
\gamma=\frac{\varepsilon r(1-r)(1-2r)}{d_0^2d_1},\quad
L=\frac1{d_1},
\tag{11.5}
$$
where $d_0=1/2$ and $d_1=1/2-2\varepsilon$. In particular,
$$
\sigma\sim2\log3\,\varepsilon^2,\qquad
\delta\sim\varepsilon,\qquad
\gamma\sim\log3\,\varepsilon^2.
\tag{11.6}
$$
For completeness, a deliberately conservative explicit lower estimate is
$$
\beta_k\ge\frac{\varepsilon^4}{2048}
\left(\frac{\varepsilon^2}{8}\right)^k.
\tag{11.7}
$$
Indeed $r(1-r)\ge1/5$, $1-2r=\tanh(-v/2)\ge\varepsilon/4$, $\gamma\ge(2/5)\varepsilon^2$, and $d_1\ge49/100$. Thus
$\gamma^2d_1^4/8\ge\varepsilon^4/2048$ and
$(\delta/L)^2=(2\varepsilon r(1-r))^2\ge\varepsilon^2/8$.
The inequality $\tanh x\ge x/2$ for $0\le x\le1$ follows, for example, from concavity and $\tanh1>1/2$.

The positive realization also gives uniform upper constants
$$
\beta\ge\frac25,\quad O\le200\varepsilon^2,\quad
\theta\le5\varepsilon,\quad D\le21\varepsilon,\quad
G\le\frac{500000}{3}\varepsilon^4,\quad
K\le5000000\varepsilon^6.
\tag{11.8}
$$
Here $O=1600\varepsilon z/[3(1-4\varepsilon)]$ and
$\delta=\varepsilon(1-4z^2)/(1-4\varepsilon)$.
The entry bound in (11.4) gives
$\theta\le\delta/[4(23/100)^2]< 5\varepsilon$.
Then $D\le4\theta/(1-\theta^2)< 21\varepsilon$ and the remaining estimates follow from $\beta(1-\beta)\ge6/25$.
Moreover
$$
H=G+\frac K{1-\theta^2}< 200000\varepsilon^4.
$$

**Theorem 11.1 (fully uniform symmetric-family bounds).** For every channel (11.1), every $N\ge1$, every $k\ge0$ and every initial-state law, all admissible time-varying input laws satisfy
$$
NC-I_N\ge
\frac{\varepsilon^4}{2048}
\left\lfloor\frac{N}{k+2}\right\rfloor
\left(\frac{\varepsilon^2}{8}\right)^k-2\varepsilon.
\tag{11.9}
$$
For $k\ge1$, the canonical source independent of the initial state satisfies
$$
NC-I_N\le
200000(N-k)_+\varepsilon^4(25\varepsilon^2)^k
+200000\varepsilon^4+2\varepsilon;
\tag{11.10}
$$
for $k=0$, an iid source satisfies $NC-I_N\le200000N\varepsilon^4+2\varepsilon$.
Consequently, for every fixed $k\ge0$,
$$
\boxed{
C(Q_\varepsilon)-C_k^{\mathrm{tv}}(Q_\varepsilon)
=\Theta_k(\varepsilon^{2k+4}).
}
\tag{11.11}
$$

**Proof.** Equations (11.7)--(11.8), the direct initialization comparison (9.8)--(9.9), and the finite Bellman identity prove the finite bounds. Taking optimized rates proves (11.11). The exact lower formula also gives the informative coefficient bound
$$
\liminf_{\varepsilon\downarrow0}
\frac{C-C_k^{\mathrm{tv}}}{\varepsilon^{2k+4}}
\ge\frac{(\log3)^2}{128\,4^k(k+2)}>0.
\tag{11.12}
$$
This is a lower bound on the leading coefficient, not a claim that it equals the true coefficient. $\square$

For $N=\lfloor\varepsilon^{-p}\rfloor$, every fixed positive tolerance and all noncritical powers satisfy
$$
k_{\min}=\max\{0,\lceil(p-4)/2\rceil\}
\quad\text{eventually},\qquad p\notin\{4,6,8,\ldots\}.
$$
Thus the optimal finite-window information-loss orders for depths $0,1,2,\ldots$ are respectively $\varepsilon^4,\varepsilon^6,\varepsilon^8,\ldots$.

## 11.2 A transverse perturbation with exponents $2k+2$

The offset of four in (11.11) is a property of the symmetric path, not a universal constant. Instead take
$$
(a_0,b_0,a_1,b_1)=
\left(\frac14,\frac34,\frac14+\varepsilon,\frac34+\varepsilon\right)
\tag{11.13}
$$
for sufficiently small positive $\varepsilon$. It belongs to the neighborhood of Theorem 9.2. Let $g=\log3$. Differentiating the interior Bellman equations at zero gives
$$
\kappa_0'=0,\quad \kappa_1'=-4g,\quad v'=0,\quad
\rho_0'=0,\quad \rho_1'=g.
$$
To check $v'=0$, the two statewise optimized rewards have equal first-order derivative: at the base their input mixture is $1/2$, $h'(1/2)=0$, and $h'(1/4)+h'(3/4)=0$.
Hence
$$
(u_1^*-u_0^*)'=2(g-1),\qquad
(\det A_0)'=(\det A_1)'=1-\frac34g.
\tag{11.14}
$$
The determinant calculation uses the general inverse rows
$$
A_0(s,\cdot)=d_s^{-1}
\bigl(b_s(1-\rho_s),-(1-b_s)\rho_s\bigr),\qquad
A_1(s,\cdot)=d_s^{-1}
\bigl(-a_s(1-\rho_s),(1-a_s)\rho_s\bigr).
$$
Since $1< \log3< 6/5< 4/3$, both coefficients in (11.14) are positive. Therefore $\sigma=\Theta(\varepsilon)$ and $\delta=\Theta(\varepsilon)$, so Theorem 9.2 yields
$$
C(Q_\varepsilon)-C_k^{\mathrm{tv}}(Q_\varepsilon)
=\Theta_k(\varepsilon^{2k+2}).
\tag{11.15}
$$
The corresponding noncritical finite-horizon window thresholds occur at $p=2,4,6,\ldots$. The two examples exhibit different optimal hierarchies in the same neighborhood, distinguished by the order at which the optimal input mixtures separate.


# 12. Verification, interpretation and unresolved limits

The accompanying exact programs separately check the uniform small-parameter positive realization, its polynomial perturbation identity, the transverse-path derivatives, the positive realization and its contraction constants, the target minor identity, the lower-bound constants, and conditional minors for genuinely time-varying sources with zero contexts. An independently implemented enumeration also conditions on the physical output past. Negative controls use the old stationary run expression and mixtures with a persistent seed. Finite-$N$ numerical mutual-information calculations check the sign of the Bellman bias. These checks supplement the universal proofs; finite tables do not establish the all-$N$, all-$k$ conclusions.

The parent analysis identified an explicit discrepancy in a previously proposed first-order BSSC attaining source [KC15]. Its one-step marginals match the proposed output kernel while its longer output law does not. That exact comparison and its original scope are retained in [BC25]. Our new dichotomy supplies a separate full argument for the non-iid binary equality class; it does not reject every result of [KC15], assert a new general hidden-Markov rank theorem, or claim that feedback must increase capacity in that family.

The converse covers all positive binary no-gain channels in the non-iid branch, including equality-cone boundaries. The upper rate and logarithmic resource theorem require the additional positive-realization certificate. The local theorem does determine sharp powers in a channel parameter at every fixed $k$. We do not determine the optimal exponential rate as $k$ grows at a fixed channel, exact leading coefficients of the perturbative deficits, the tolerance-dependent choice at critical horizon powers, a universal upper rate for all boundary realizations, the nonfeedback capacity throughout the strict-gain region, zero-transition physical channels, arbitrary alphabet sizes, or finite-error coding performance. The strict source-memory definition is indispensable.

Literature conclusions are bounded to the versions actually inspected. The final journal metadata for [ZCW26] was verified, while its publisher-version full text was not available; comparison uses its full arXiv v1. No worldwide priority certification or external peer review is claimed. Formal proof status is recorded separately; prior partial algebraic verification does not certify the new finite-horizon results.

# References

- **[ZCW26]** X. Zhang, J. Chen and G. Wang, *Feedback Does Not Increase the Capacity of Approximately Memoryless Surjective POST Channels*, IEEE Transactions on Information Theory 72(11), 8195--8210 (2026). DOI: [10.1109/TIT.2026.3729399](https://doi.org/10.1109/TIT.2026.3729399). Full inspected version: [arXiv:2603.08886v1](https://arxiv.org/html/2603.08886v1).
- **[PAW14]** H. H. Permuter, H. Asnani and T. Weissman, *Capacity of a POST Channel With and Without Feedback*, IEEE Transactions on Information Theory 60(10), 6041--6057 (2014). DOI: [10.1109/TIT.2014.2343232](https://doi.org/10.1109/TIT.2014.2343232). Inspected author preprint: [arXiv:1309.5440v1](https://arxiv.org/abs/1309.5440).
- **[BC25]** *Finite Certificates for Feedback Gains in Binary POST Channels* and *Quantitative Stationary Memory Penalties for Binary POST Channels*, collaborative research manuscripts, 25 November 2026. [Public manuscript](https://github.com/LUOLINGc325/EDGE-Public/blob/bcfd7544ab0648568ef53ffc40655019c5060cea/papers/binary-post-channel-certificates/paper.en.md). No external peer review is claimed.
- **[PS25]** *Local support-rank classification of feedback gain in POST channels*, collaborative research manuscript, 25 November 2026, Lemma 6.1 and Theorem 6.2. [Public manuscript](https://github.com/LUOLINGc325/EDGE-Public/blob/bcfd7544ab0648568ef53ffc40655019c5060cea/papers/post-channel-feedback-support-rank/paper.en.md). No external peer review is claimed.
- **[CS08]** J. Chen and P. H. Siegel, *Markov Processes Asymptotically Achieve the Capacity of Finite-State Intersymbol Interference Channels*, IEEE Transactions on Information Theory 54(3), 1295--1303 (2008). DOI: [10.1109/TIT.2007.915709](https://doi.org/10.1109/TIT.2007.915709).
- **[HS21]** B. Huleihel, O. Sabag, H. H. Permuter, N. Kashyap and S. Shamai, *Computable Upper Bounds on the Capacity of Finite-State Channels*, IEEE Transactions on Information Theory 67(9), 5674--5692 (2021). DOI: [10.1109/TIT.2021.3091691](https://doi.org/10.1109/TIT.2021.3091691).
- **[BFG99]** X. Bressaud, R. Fernandez and A. Galves, *Speed of d-bar-convergence for Markov approximations of chains with complete connections. A coupling approach*, Stochastic Processes and their Applications 83(1), 127--138 (1999). DOI: [10.1016/S0304-4149(99)00025-3](https://doi.org/10.1016/S0304-4149(99)00025-3).
- **[FG02]** R. Fernandez and A. Galves, *Markov approximations of chains of infinite order*, Bulletin of the Brazilian Mathematical Society 33, 295--306 (2002). [Author text](https://users.ime.usp.br/~galves/artigos/ma2.pdf).
- **[GLT12]** S. Gallo, M. Lerasle and D. Y. Takahashi, *Markov Approximations of chains of infinite order in the d-bar-metric*, [arXiv:1107.4353v2](https://arxiv.org/abs/1107.4353), 2012. Theorems 4.1--4.3.
- **[Birch62]** J. J. Birch, *Approximations for the Entropy for Functions of Markov Chains*, Annals of Mathematical Statistics 33(3), 930--938 (1962).
- **[Travers14]** N. F. Travers, *Exponential Bounds for Convergence of Entropy Rate Approximations in Hidden Markov Models Satisfying a Path-Mergeability Condition*, Stochastic Processes and their Applications 124(12), 4149--4170 (2014). DOI: [10.1016/j.spa.2014.07.011](https://doi.org/10.1016/j.spa.2014.07.011).
- **[KM13]** Y. Kanoria and A. Montanari, *Optimal Coding for the Binary Deletion Channel With Small Deletion Probability*, IEEE Transactions on Information Theory 59(10), 6192--6219 (2013). DOI: [10.1109/TIT.2013.2262020](https://doi.org/10.1109/TIT.2013.2262020).
- **[BP10]** M. Boyle and K. Petersen, *Hidden Markov Processes in the Context of Symbolic Dynamics*, [arXiv:0907.1858v2](https://arxiv.org/abs/0907.1858), 2010. Theorem 5.1 and its Heller/Holland attribution.
- **[BJGMP26]** M.-P. Beal, E. Gilburg, V. Juge, J. Mairesse and D. Perrin, *Sofic measures*, [arXiv:2604.11212v2](https://arxiv.org/abs/2604.11212), 19 October 2026. Theorems 4.4 and 5.1.
- **[HM09]** G. Han and B. Marcus, *Asymptotics of input-constrained binary symmetric channel capacity*, Annals of Applied Probability 19(3), 1063--1091 (2009). DOI: [10.1214/08-AAP570](https://doi.org/10.1214/08-AAP570). Inspected published-text preprint: [arXiv:0803.3360v3](https://arxiv.org/abs/0803.3360), Theorem 3.2 and Corollary 3.3.
- **[LH18]** Y. Li and G. Han, *Asymptotics of Input-Constrained Erasure Channel Capacity*, IEEE Transactions on Information Theory 64(1), 148--162 (2018). DOI: [10.1109/TIT.2017.2742498](https://doi.org/10.1109/TIT.2017.2742498). [Inspected author manuscript](https://hkumath.hku.hk/~ghan/Mutual_Information_Concavity_20.pdf), Theorem 3.1. The final journal PDF was not compared page by page.
- **[Pfister10]** H. D. Pfister, *The Capacity of Finite-State Channels in the High-Noise Regime*, [arXiv:1001.1214v1](https://arxiv.org/abs/1001.1214) (2010), Sections 2 and 4. Inspected preprint; the later book-chapter version was not obtained in full.
- **[HM07]** G. Han and B. Marcus, *Derivatives of Entropy Rate in Special Families of Hidden Markov Chains*, IEEE Transactions on Information Theory 53(7), 2642--2652 (2007). DOI: [10.1109/TIT.2007.899467](https://doi.org/10.1109/TIT.2007.899467). [Inspected author text](https://personal.math.ubc.ca/~marcus/pubs_electronic/derivatives_published.pdf), especially Theorem 2.5.
- **[ZDKA06]** O. Zuk, E. Domany, I. Kanter and M. Aizenman, *Taylor Series Expansions for the Entropy Rate of Hidden Markov Processes*, IEEE International Conference on Communications (2006). DOI: [10.1109/ICC.2006.255039](https://doi.org/10.1109/ICC.2006.255039). [Inspected author text](https://home.ttic.edu/~orzuk/publications/ICC_HMP_ZDKA.pdf). The almost-memoryless expansion theorem is a prior mechanism, not a result newly claimed here.
- **[KC15]** C. K. Kourtellaris and C. D. Charalambous, *Capacity of Binary State Symmetric Channel with and without Feedback and Transmission Cost*, [arXiv:1402.0017v2](https://arxiv.org/abs/1402.0017). Theorem 3 and its specified first-order source, with the exact scope comparison preserved in the parent manuscripts.
