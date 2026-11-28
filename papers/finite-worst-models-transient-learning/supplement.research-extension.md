# Finite minimizing models suffice for bounded robust transient loss

## Arbitrary weakly communicating ambiguity classes without a separation gap

Research manuscript · 28 November 2026

## Abstract

Consider a finite-state, finite-action average-reward Markov decision process whose transition kernel is selected once from an arbitrary ambiguity class. The reward function is shared and known. We prove that a known finite nonempty set of gain-minimizing models suffices for a finite robust transient value, even when the entire ambiguity class is infinite and nonrectangular and the gains of its other members approach the minimum. No optimal-policy irreducibility, common support, compactness, or uniform mixing assumption is imposed. More precisely, every minimizing model retains an explicit finite-family cumulative-shortfall bound up to any prescribed additive tolerance, uniformly in the horizon and initial state; each strictly better model has strictly positive asymptotic expected surplus above the robust gain.

The proof combines two mechanisms. A reward guard extends a finite-reference likelihood controller to misspecified models while making the expected interruption cost arbitrarily small on the reference family. A single capital-limited learning trial then turns positive model-specific gain gaps into positive expected surplus, using a fixed countable distribution of budgets and slopes. We prove the required almost-sure learner property from a published fixed-horizon regret theorem without inserting an unknown bias-span parameter. The resulting guarantee concerns the model infimum after the time limit. It does not assert a uniform finite-horizon bound over all nonminimizing models, a pathwise bounded deficit, or optimal regret against every model's own gain.

## Proof guide

The finite minimizing models provide strategies that can be trusted only when one of those models is actually true. A controller must protect their finite loss budget while still responding to a better, unlisted environment. The proof first constructs a baseline whose additional expected cost on the minimizing family can be made arbitrarily small. Under every other model, that same baseline loses only a sublinear expected amount relative to the robust gain.

A separate learning trial then spends a random but integrable budget. It stops before incurring an uncontrolled deficit. For each better environment, some budget and target slope have positive probability of allowing the trial to continue forever. This supplies positive linear expected surplus. The safe baseline handles all paths on which the trial stops.

Section 2 proves the finite-reference certificate; Section 3 constructs the required learner; Section 4 proves the protected baseline; and Section 5 proves the budgeted trial bounds. Section 6 combines them without interchanging the model infimum and time limit. The appendices retain the exact information-cost example and the finite-aggregation corollary.

## 1. Model, result, and its quantifiers

Let \(S,A\) be finite nonempty sets, and let the known reward be \(r:S\times A\to[0,1]\). A model is a stationary transition kernel \(p(y\mid s,a)\). A controller sees its states and selected actions and uses private randomization independent of the model. Nature selects one kernel before interaction and does not change it. The initial state distribution is common to the models; all guarantees below are uniform over its choice.

Throughout, \(H_t\) denotes the pre-action history, including the controller's internal state and random draws already used, but excluding the fresh draw that samples action \(A_t\). All new random draws are independent of the environment and past draws conditional on their specified distributions. Thus the actual action distribution is a predictable kernel given \(H_t\); on a reference step it is exactly \(\pi_{J_t}(\cdot\mid S_t)\). Including the model-independent randomization in this filtration preserves the likelihood and posterior identities used below. The base learning algorithm can use a fixed deterministic rule for all action ties.

Each kernel in an arbitrary set \(\mathcal P\) is weakly communicating: its states consist of one communicating part and states transient under every stationary policy. Its optimal gain \(g_p\) is constant across initial states, and there is a Bellman bias \(h_p\) satisfying

\[
 g_p+h_p(s)=\max_{a\in A}\left\{r(s,a)+\sum_y p(y\mid s,a)h_p(y)\right\}.
 \tag{M1}
\]

Write \(g=\inf_{p\in\mathcal P}g_p\). We assume that

\[
 \mathcal P_*:=\{p\in\mathcal P:g_p=g\}
       =\{P_1,\ldots,P_m\},\qquad 1\le m<\infty,
 \tag{M2}
\]

and that this finite list and its common gain are supplied to the controller. The other models need not be listed. Supplying the minimizers is a mathematical information assumption, not a claim that minimization over an implicitly described infinite class is computationally available. Select a stationary policy \(\pi_i\) that is optimal from every state in \(P_i\). These policies may induce periodic or multiple recurrent classes.

For a controller \(\pi\), define its expected signed surplus and robust transient value by

\[
 V_{p,s}^{\pi}(T)=\mathbb E_{p,s}^{\pi}\sum_{t< T}(r(S_t,A_t)-g),
 \qquad
 \operatorname{TV}_{\mu}(\pi)
 =\inf_{p\in\mathcal P}\liminf_{T\to\infty}V_{p,\mu}^{\pi}(T).
 \tag{M3}
\]

The order in (M3) is part of the definition. A lower bound on it is weaker than a common lower bound for all pairs \((p,T)\).

**Theorem A (finite minimizing models).** Under (M1)–(M2), let \(C_i^0\) be the finite-reference certificate constants defined in (F6) below. For every \(\eta>0\), one horizon-independent controller \(\pi_\eta\) satisfies

\[
 V_{P_i,s}^{\pi_\eta}(T)\ge-C_i^0-\eta
 \quad(i=1,\ldots,m;\ s\in S;\ T\ge0).
 \tag{M4}
\]

For every \(p\in\mathcal P\setminus\mathcal P_*\), there is a constant \(\kappa_p>0\), independent of the initial state, such that

\[
 \liminf_{T\to\infty}\frac{V_{p,s}^{\pi_\eta}(T)}{T}
       \ge\kappa_p\quad(s\in S).
 \tag{M5}
\]

Consequently,

\[
 \operatorname{TV}_{\mu}(\pi_\eta)
      \ge-\max_i C_i^0-\eta> -\infty
 \tag{M6}
\]

for every initial distribution, and the robust average reward is \(g\).

The controller depends on the finite minimizing family and a universal learner, but not on a positive separation gap or on bounds for the other models. In particular, the theorem permits \(\inf_{p\notin\mathcal P_*}(g_p-g)=0\). It resolves the finite-minimizer extension proposed in Wang and Si [1, Section 5.3, Remark 3], while removing the identifiability or irreducibility hypotheses imposed in their Theorem 3. Their remark already anticipates removing those hypotheses; the contribution here is the complete theorem and its quantitative guarantees. The finite-reference estimate used as an input is recalled with proof in Section 2; that estimate alone does not establish Theorem A.

**Corollary A1 (a singleton requires only its own bias span).** If \(m=1\), choose a Bellman-greedy stationary policy for \(P_1\) and any corresponding optimal Bellman bias \(h_1\). For every \(\eta>0\), the controller can be chosen with

\[
 V_{P_1,s}^{\pi_\eta}(T)\ge-\operatorname{sp}(h_1)-\eta,
 \qquad
 \operatorname{TV}_{\mu}(\pi_\eta)\ge-\operatorname{sp}(h_1)-\eta.
 \tag{M7}
\]

No irreducibility of the selected optimal chain is required. To see this, Bellman equality gives \(a_1=K_{11}h_1-h_1\), so \(c_{11}=0\) and \(b_{11}=-h_1\) form the certificate in (5). Formula (F6) becomes \(C_1^0=\operatorname{sp}(h_1)\), and Theorem A applies. In the precise criterion (M3), this bound contains no hitting-time parameter of the other kernels. It addresses the concern discussed in [1, Remark 3] that such a parameter might be necessary after removing the additional assumptions. It makes no claim about a common lower bound before the time limit or about regret against each better model's own gain.

## 2. Finite-reference certificates and the original bound

### 2.1. Problem, observations, and assumptions

Let \(S\) and \(A\) be finite nonempty sets, and let \(m\ge1\). Model \(i\in\{1,\ldots,m\}\) has transition probabilities \(P_i(y\mid s,a)\). Rewards are the shared, known function \(r:S\times A\to[0,1]\). An adversary chooses one model \(i\) before time zero and uses it throughout.

The initial distribution \(\mu\) is the same in all models. At time \(t\), the controller observes \(S_t\), selects \(A_t\) using its past observations and independent randomization, receives \(r(S_t,A_t)\), and observes \(S_{t+1}\). In particular, selected actions are part of the observed history.

For each candidate \(j\), a stationary randomized policy \(\pi_j(a\mid s)\) is supplied. Fix a threshold \(g\in[0,1]\). The sole reward-feasibility assumption is

\[
 \lim_{T\to\infty}\frac1T
 \mathbb E_s^{j,\pi_j}\sum_{t=0}^{T-1}r(S_t,A_t)\ \ge g
 \quad\text{for every }j\text{ and }s.                 \tag{1}
\]

The limit exists for a finite Markov reward chain, including periodic and multichain chains. Equivalently, every recurrent class of \(P_j^{\pi_j}\) has mean reward at least \(g\). The policies are allowed to differ across models. Assumption (1) does not assume that one policy works in all models, or that the controller can identify the model at zero cost.

For a controller \(\pi\), define the signed expected cumulative deficit

\[
 D_i^\pi(T)=\mathbb E_i^\pi\sum_{t=0}^{T-1}
       \bigl(g-r(S_t,A_t)\bigr).                     \tag{2}
\]

We control (2), not its positive part on each realized path, nor the sum of the positive parts of its individual increments. The distinction permits surplus reward to compensate earlier losses. We assume the supplied finite model list and policies are available exactly for the theorem; finite-precision implementation is a separate question.

### 2.2. Controller and computable theorem

Let \(L_i(t)\) be the likelihood of the observed transitions through time \(t\) under model \(i\), with \(L_i(0)=1\). Define

\[
 W_i(t)=\frac{L_i(t)}{\sum_{k=1}^mL_k(t)}.           \tag{3}
\]

Conditional action probabilities cancel in this expression because the controller is the same history-dependent rule under every model. The action-conditioned transition probabilities must still be used in \(L_i\). Averaging over unobserved actions would describe a different experiment.

Choose \(0<\ell<1/m\). Select a posterior maximizer \(J_0\). For \(t\ge1\), retain \(J_{t-1}\) if \(W_{J_{t-1}}(t)\ge\ell\); otherwise choose any posterior maximizer as \(J_t\). Resolve ties by a fixed rule. Sample \(A_t\) from \(\pi_{J_t}(\cdot\mid S_t)\). At a history impossible under every model, define the rule arbitrarily; such histories have probability zero under every stated environment.

For each ordered pair \(i,j\), write

\[
\begin{aligned}
 K_{ij}(s,y)&=\sum_a\pi_j(a\mid s)P_i(y\mid s,a),\\
 a_j(s)&=g-\sum_a\pi_j(a\mid s)r(s,a),\\
 d_{ij}(s)&=
 1-\sum_a\pi_j(a\mid s)\sum_y
       \sqrt{P_i(y\mid s,a)P_j(y\mid s,a)}.
\end{aligned}                                                     \tag{4}
\]

Here \(a_j\) is signed and \(0\le d_{ij}\le1\). A pairwise certificate consists of \(c_{ij}\ge0\) and a vector \(b_{ij}\in\mathbb R^S\) satisfying the componentwise inequalities

\[
 a_j\ \le\ c_{ij}d_{ij}+b_{ij}-K_{ij}b_{ij}.         \tag{5}
\]

Let \(\operatorname{sp}(b)=\max_s b(s)-\min_s b(s)\), and let
\(B_i=\max_j\operatorname{sp}(b_{ij})\).

**Theorem F (finite-model exact-threshold control).**
Under (1), certificates (5) exist for every ordered pair. The controller above satisfies, for every model \(i\), every \(T\ge1\), and every common initial distribution,

\[
 D_i^\pi(T)\ \le\
 \ell^{-1/2}\sum_{j=1}^m c_{ij}
 +\left(1+\frac{m-1}{1/m-\ell}\right)B_i.            \tag{6}
\]

In particular, \(\ell=1/(2m)\) gives the explicit bound

\[
 D_i^\pi(T)\le
 C_i:=\sqrt{2m}\sum_jc_{ij}
       +\bigl(1+2m(m-1)\bigr)B_i.                  \tag{7}
\]

No irreducibility, aperiodicity, common-support condition, unique optimal action, or complete model identifiability is required. These omissions are part of the statement, not implicit assumptions.

For fixed \(\ell\), a smaller certified right-hand side can be obtained by minimizing over the inequalities (5) and span bounds. Additive shifts of each \(b_{ij}\) do not affect (5). This is a finite linear feasibility/optimization problem once the probabilities and the square-root coefficients in (4) are supplied. For rational input, these coefficients are real algebraic numbers. We make no polynomial bit-complexity claim.

### 2.3. A finite-chain certificate and its exact feasibility criterion

We first isolate the deterministic Markov-chain algebra.

**Lemma F2 (Poisson certificate criterion).**
Let \(K\) be a finite stochastic matrix, \(a\) any real vector, and \(d\ge0\). For each recurrent irreducible class \(C\), let \(\nu_C\) be its stationary probability vector. There exist \(c\ge0\) and \(b\) with

\[
 a\le cd+(I-K)b                                      \tag{8}
\]

if and only if

\[
 \nu_Cd=0\quad\Longrightarrow\quad\nu_Ca\le0
 \quad\text{for every recurrent class }C.             \tag{9}
\]

Moreover the smallest possible \(c\) is attained and is

\[
 c_*=\max\left(0,\ 
       \max_{C:\nu_Cd>0}\frac{\nu_Ca}{\nu_Cd}\right),  \tag{10}
\]

with the second maximum omitted if its index set is empty.

*Proof.* Multiplying (8) by \(\nu_C\) proves (9) and the lower bound (10).

For sufficiency, let

\[
 \Pi=\lim_{n\to\infty}\frac1n\sum_{t=0}^{n-1}K^t
\]

be the finite-chain Cesàro projection. It is stochastic and satisfies
\(\Pi^2=\Pi\), \(K\Pi=\Pi K=\Pi\). Its row at a state is the mixture of recurrent-class stationary laws weighted by absorption probabilities from that state.

Set \(y=a-c_*d\). Conditions (9) and (10) imply that every recurrent-class mean of \(y\) is nonpositive, hence \(\Pi y\le0\). The matrix \(I-K+\Pi\) is invertible. Indeed, if it annihilates \(v\), applying \(\Pi\) gives \(\Pi v=0\), and then \(Kv=v\). The Cesàro definition implies \(\Pi v=v\), so \(v=0\). Finite dimensionality proves invertibility.

Choose \(b=(I-K+\Pi)^{-1}y\). Applying \(\Pi\) gives \(\Pi b=\Pi y\), and therefore

\[
 (I-K)b=y-\Pi y\ge y.
\]

This is (8). The use of Cesàro projection rather than an unqualified infinite sum of \(K^t\) handles periodic classes. \(\square\)

The projection and Poisson argument are standard finite Markov reward algebra. Their role here is a checkable bridge from local statistical discrepancy to long-run and transient loss, not a claim to a new theory of Poisson equations.

**Lemma F3 (feasibility transfers on a zero-information class).**
Under (1), the pair \(K_{ij},a_j,d_{ij}\) satisfies (9).

*Proof.* Let \(C\) be a recurrent class of \(K_{ij}\) with \(\nu_Cd_{ij}=0\). Positivity of the stationary weights on \(C\), together with \(d_{ij}\ge0\), implies \(d_{ij}(s)=0\) for every \(s\in C\).

For probability vectors \(p,q\), their square-root affinity is at most one, with equality exactly when \(p=q\). Thus, for every \(s\in C\) and every action having \(\pi_j(a\mid s)>0\), the rows \(P_i(\cdot\mid s,a)\) and \(P_j(\cdot\mid s,a)\) coincide. Consequently \(K_{ij}\) and \(K_{jj}\) coincide on \(C\). The class is closed and irreducible for \(K_{jj}\) as well. Starting in \(C\), reference policy \(\pi_j\) in model \(j\) has class mean reward at least \(g\) by (1). This says exactly \(\nu_Ca_j\le0\). Lemma F2 applies. \(\square\)

A candidate need not reveal which model is true on such a class. It is enough that indistinguishability there entails a satisfactory reward.

### 2.4. Expected switches: one bounded-martingale argument

Let \(Q=m^{-1}\sum_i P_i^\pi\) be the law obtained by first selecting the true model uniformly. The posterior coordinates \(W_j(t)\) are bounded \(Q\)-martingales.

Let \(N_T\) count candidate changes at times \(1,\ldots,T-1\). Put \(u=1/m\). At the beginning of every uninterrupted candidate interval, its posterior is at least \(u\). At the end of a completed interval it is below \(\ell\).

Consider the predictable martingale transform

\[
 G_T=-\sum_{t=0}^{T-1}
           \bigl(W_{J_t}(t+1)-W_{J_t}(t)\bigr).       \tag{11}
\]

Its expectation under \(Q\) is zero. On each completed candidate interval, the corresponding telescoping contribution is at least \(u-\ell\). The final unfinished interval contributes at least \(u-1\). Hence, pathwise,

\[
 G_T\ge (u-\ell)N_T+u-1.
\]

It follows that

\[
 \mathbb E_QN_T\le\frac{1-u}{u-\ell}.                \tag{12}
\]

For any nonnegative variable measurable from the finite history,
\(\mathbb E_i Z\le m\mathbb E_Q Z\). Therefore

\[
 \mathbb E_iN_T\le
       \frac{m-1}{1/m-\ell}.                        \tag{13}
\]

Monotone convergence extends (13) to the total number of switches over the infinite run. In particular, that number is finite almost surely in each model. This does not say the final candidate equals the true model.

The proof controls all candidate intervals together. It does not add separate, possibly loose downcrossing bounds for each posterior coordinate.

### 2.5. Information occupation without support assumptions

Fix the true model \(i\) and another candidate \(j\). On histories of positive true-model probability let \(R_{ij}(t)=L_j(t)/L_i(t)\), starting from one. The true likelihood is positive almost surely. The other likelihood may become zero and stay zero.

Conditional on the history and selected action \(a\),

\[
 \mathbb E_i\!\left[\sqrt{R_{ij}(t+1)}\mid H_t,A_t=a\right]
 =\sqrt{R_{ij}(t)}
       \sum_y\sqrt{P_i(y\mid S_t,a)P_j(y\mid S_t,a)}. \tag{14}
\]

Terms with \(P_i=0\) contribute zero, so (14) requires no common support. Averaging the action and telescoping gives a nonnegative drift budget of at most one. Restricting this budget to times at which \(J_t=j\) yields

\[
 \sum_{t< T}\mathbb E_i
 \left[{\bf1}_{\{J_t=j\}}\sqrt{R_{ij}(t)}
                   d_{ij}(S_t)\right]\le1.          \tag{15}
\]

At every active time, \(W_j(t)\ge\ell\); because \(W_i(t)\le1\),

\[
 R_{ij}(t)=W_j(t)/W_i(t)\ge\ell.
\]

Thus

\[
 \mathbb E_i\sum_{t< T}{\bf1}_{\{J_t=j\}}d_{ij}(S_t)
       \le \ell^{-1/2}.                             \tag{16}
\]

The loss normalization is \(1-\text{affinity}\), not twice this quantity. Formula (16) is uniform in \(T\), even though the selected policy adapts to the entire past.

### 2.6. Completing the reward bound

Conditional on \(H_t\), the expected reward deficit at time \(t\) is \(a_{J_t}(S_t)\), and the conditional next-state kernel is \(K_{iJ_t}\). Applying (5) and taking expectations gives

\[
 D_i^\pi(T)\le
 \sum_j c_{ij}\,
   \mathbb E_i\sum_{t< T}{\bf1}_{\{J_t=j\}}d_{ij}(S_t)
 +\mathbb E_i\sum_{t< T}
       \bigl[b_{iJ_t}(S_t)-b_{iJ_t}(S_{t+1})\bigr].  \tag{17}
\]

There is no hidden optional-stopping step in (17): it follows at the deterministic times \(0,\ldots,T-1\) by conditional expectation. The last sum telescopes separately on each uninterrupted candidate interval. Each interval contributes at most \(B_i\), so its entire value is at most \(B_i(N_T+1)\), pathwise.

Substituting (13) and (16) into (17) proves (6), hence (7). This proves Theorem F.

An equivalent proof may stop individual candidate intervals. The deterministic-time derivation is preferable because it immediately makes all integrability requirements transparent.

For later use, denote the right-hand side of (6) by

\[
 C_i^0:=\ell^{-1/2}\sum_jc_{ij}
       +B_i\left(1+\frac{m-1}{1/m-\ell}\right).
 \tag{F6}
\]

The formula is valid for \(m=1\); then the expected-switch term is zero. All constants are computed from the supplied finite reference models and policies. Arbitrary shifts of the certificate potentials leave the inequalities unchanged, so we henceforth normalize each \(b_{ij}\) to lie in \([0,B_i]\).

## 3. A restartable learner with a strong average guarantee

The proof needs two properties of a single learner: sublinear expected regret from every state, and almost-sure lower average reward at least \(g_p\). An expected bound by itself is not sufficient for the second property.

### 3.1 Fixed-horizon input and its parameters

Wei et al. [2, Section 4, Algorithm 1 and Theorem 1] give a finite-horizon algorithm for weakly communicating models, from an arbitrary initial state. They explicitly permit any known upper bound \(B\) on the optimal bias span to replace that span in both algorithm and analysis. Put \(d_S=|S|\), \(d_A=|A|\). For a requested horizon \(n\), set

\[
 B_n=\log(e+n),\qquad \delta_n=(n+1)^{-3},
\]
\[
 H_n=\min\left\{\sqrt{\frac{B_n n}{d_Sd_A}},
 \left(\frac{n}{d_Sd_A\log(4n/\delta_n)}\right)^{1/3}\right\}.
 \tag{L1}
\]

If \(H_n<2\), use a fixed action for this invocation. Otherwise run their algorithm with \(H=H_n\), span upper bound \(B_n\), and failure level \(\delta_n\). This convention defines the invocation on every horizon. It does not claim a regret guarantee when the span upper bound is too small.

For each fixed weakly communicating model \(p\), its finite bias span is eventually bounded by \(B_n\), and \(H_n\ge2\) eventually. Substitution in the published bound gives, for all sufficiently large \(n\),

\[
 \Pr_{p,s}\left\{ng_p-\sum_{t< n}r_t>C n^{3/4}\right\}
       \le(n+1)^{-3},\qquad s\in S,
 \tag{L2}
\]

with a finite constant \(C\). The largest term before absorbing logarithms has order \(n^{2/3}\log^{4/3}n\); the remaining terms have order at most \(n^{1/2}\log^{3/2}n\), with factors depending on the finite cardinalities. Thus the power \(3/4\) is a convenient loose bound. The onset of (L2) may depend on \(p\); the algorithm does not need to know it. The earlier finitely many invocations contribute only a model-dependent finite cost. This avoids treating the known-span UCB-AVG algorithm [3] as if it needed no prior information.

### 3.2 Polynomial blocks and all intermediate times

Define \(\mathsf L\) by restarting the invocation of horizon \(n=k^4\) in block \(k=1,2,\ldots\). Only the learner's internal state and random seed reset; the physical Markov state does not. Conditional on the history at a block start, (L2) applies with that actual state. The unconditional bad-block probabilities are summable. Borel–Cantelli therefore gives finitely many bad blocks almost surely, without an independence assumption.

The sum of eventual good-block regrets through block \(K\) is at most \(C\sum_{k\le K}k^3=O(K^4)\), whereas \(\sum_{k\le K}k^4=\Theta(K^5)\). The regret in an unfinished block is at most its length \((K+1)^4=o(K^5)\), simply because rewards and gain lie in \([0,1]\). We obtain

\[
 \liminf_{T\to\infty}\frac1T\sum_{t< T}r_t\ge g_p
 \quad\text{almost surely.}
 \tag{L3}
\]

For expectation, a block of length \(n\) has regret at most \(Cn^{3/4}+n(n+1)^{-3}\) once (L2) applies. Summing and treating the unfinished block by its length yields

\[
 \max_{s\in S}\mathbb E_{p,s}^{\mathsf L}
          \sum_{t< T}(g_p-r_t)
       \le C_p(1+T^{4/5}).
 \tag{L4}
\]

The finitely many initial blocks and initial states are absorbed in \(C_p<\infty\). A fresh copy of \(\mathsf L\) can start after any history, with (L3)–(L4) conditional on the actual state. No guarantee at an arbitrary data-dependent stopping time is inferred from (L4). The conversion (L1)–(L4) is an elementary argument here; the cited paper supplies the fixed-horizon bound, not this infinite-horizon conversion. PMEVI-DT [4] supplies an alternative no-prior fixed-horizon input, but it is not needed for the construction.

## 4. Protecting the finite reference family while allowing misspecification

### 4.1. Lemma and exact assumptions

Let the finite state and action spaces and the shared reward \(r\in[0,1]\) be as in Section 2. Fix a known finite list of reference models \(P_1,\ldots,P_m\), a threshold \(g\in[0,1]\), and stationary policies \(\pi_j\) satisfying the original all-initial-state threshold feasibility assumption in their own models. For every ordered pair choose a certificate

\[
 a_j\le c_{ij}d_{ij}+(I-K_{ij})b_{ij},\qquad c_{ij}\ge0.
\]

Normalize each potential by a constant so \(0\le b_{ij}\le B_i\), where

\[
 B_i=\max_j\operatorname{sp}(b_{ij}),\quad B=\max_i B_i,
 \quad C=\max_i\sum_j c_{ij}.
\]

These constants depend only on the supplied finite reference family, and all are finite by the proved finite-model certificate lemma. No extra irreducibility is needed for this lemma.

Assume a restartable learner \(\mathsf L\) is available such that, for every alternative kernel \(p\) under consideration with optimal state-independent gain \(g_p\ge g\),

\[
 \max_{s\in S}\mathbb E_{p,s}^{L}
 \sum_{t< n}(g_p-r_t)=o(n)
\]

in the upper-bound sense. Every restart uses fresh algorithmic randomness and resets the learner's internal state; the physical state is its actual current state. Finite-state weakly communicating models admit such learners, by the explicit construction in Section 3. This input is only expected sublinear regret, not a uniform rate over kernels.

**Lemma G (guarded finite-reference baseline).** There exists one history-dependent policy \(\mathsf G_A\), defined without knowledge of the actual kernel, for which:

1. For every reference \(i\), every initial distribution, and every deterministic horizon \(T\),

\[
 \mathbb E_i^G\sum_{t< T}(g-r_t)\le C_i^{G}<\infty.
\]

2. For every fixed alternative \(p\) satisfying the learner assumption, there is a nonnegative nondecreasing function \(e_p(T)=o(T)\), uniform over initial states, such that

\[
 \mathbb E_{p,s}^G\sum_{t< T}(g-r_t)\le e_p(T)
 \quad(s\in S,\ T\ge0).
\]

The second assertion is a pointwise-in-\(p\) expected average-safety statement. It does not claim a uniform transient bound over all alternatives.

### 4.2. Controller

Maintain the uniform-prior reference likelihoods using **all** transitions and observed selected actions, including transitions during learner deployments. Let \(W_j(t)\) be their normalized posterior whenever the denominator is positive. Maintain the original global hysteresis candidate \(J_t\): retain the previous candidate while its posterior is at least \(\ell\), otherwise choose a posterior maximizer, where

\[
 0<\ell< u:=1/m,\qquad \beta=u-\ell>0.
\]

Update \(J_t\) at every time, including learner deployments. Do not reset these likelihoods or the hysteresis candidate at epoch boundaries.

Use epochs

\[
 [b_k,b_{k+1}),\qquad b_k=2^k-1,\quad k=0,1,2,\ldots.
\]

Let \(I_t\) indicate that step \(t\) uses the reference policy \(\pi_{J_t}\) rather than the learner. Define the **observed signed shortfall of reference steps only**

\[
 D_B(t)=\sum_{v< t}I_v\bigl(g-r(S_v,A_v)\bigr).
\]

Let \(q(t)\) count learner deployments started strictly before \(t\); when deciding a new deployment at \(t\), it counts all previous deployments. Let

\[
 f_A(t)=A+(t+1)^{3/4},\qquad A\ge0.
\]

In the formulas below \(f\) abbreviates this \(f_A\). The offset \(A\) is fixed before interaction. It affects only the guard, not the reference likelihoods, supplied certificates, or learner.

At each time \(t\) in an epoch, if a learner deployment has already started in that epoch, continue it to the epoch end. Otherwise:

- If the reference likelihood denominator is zero, run a fresh learner for the remainder of the epoch.
- If \(D_B(t)>f(t)+Bq(t)\), run a fresh learner for the remainder of the epoch.
- Otherwise take a reference step from \(\pi_{J_t}\).

Each epoch has at most one learner deployment. There is no need for a universal-mixture goodness-of-fit statistic.

If the denominator ever becomes zero, all reference likelihoods are zero permanently. Define \(J_t=1\) thereafter merely to give a total internal-state rule, never use its reference policy again, finish the current epoch with a fresh learner, and run a fresh learner at the start of every subsequent epoch. Under each reference model this event has probability zero; under alternatives the deterministic guard and restarted-learner safety proof still apply.

### 4.3. Deterministic guard and alternative-model safety

At any reference step, its pre-step shortfall is at most \(f(t)+B q(t)\), and its one-step increment is at most one. During a learner deployment \(D_B\) is unchanged while \(f\) and \(q\) cannot decrease. Induction gives, on every path and under every kernel,

\[
 D_B(T)\le f(T)+Bq(T)+1.
 \tag{G1}
\]

Since at most one deployment starts per dyadic epoch,

\[
 q(T)\le 1+\lfloor\log_2(T+1)\rfloor.
 \tag{G2}
\]

For a fixed alternative \(p\) let

\[
 R_p(n)=\max\left\{0,\max_s\mathbb E_{p,s}^{L}
              \sum_{t< n}(g-r_t)\right\},\qquad
 \overline R_p(H)=\max_{0\le n\le H}R_p(n).
\]

Because \(g_p\ge g\), the learner assumption gives \(R_p(n)=o(n)\) and hence \(\overline R_p(H)=o(H)\). Conditional on the start history of a deployment, its duration until the epoch boundary or a fixed final horizon \(T\) is determined by the start time. The fresh learner guarantee therefore bounds that deployment's conditional expected shortfall by \(\overline R_p(2^k)\). No optional stopping is applied to the learner's regret theorem.

Summing the at most one deployment in each epoch yields

\[
 \mathbb E_{p,s}^G\sum_{t< T}(g-r_t)
 \le f(T)+B(1+\lfloor\log_2(T+1)\rfloor)+1
       +\sum_{k=0}^{\lfloor\log_2(T+1)\rfloor}
                    \overline R_p(2^k)
       =: e_p(T).
 \tag{G3}
\]

The right side can be set to zero at \(T=0\); elsewhere it is nonnegative and nondecreasing. To check \(e_p(T)=o(T)\), fix \(\varepsilon>0\). Above a fixed \(k_0\), \(\overline R_p(2^k)\le\varepsilon 2^k\). The finite initial sum is \(O_p(1)\), and the remaining geometric sum is at most \(2\varepsilon(T+1)\). The guard offset \(A\) is fixed, and the other terms are sublinear. This proves the second conclusion, uniformly over the finite initial-state set.

### 4.4. Null-family occupation tail, with arbitrary interruptions

Fix a true reference \(i\) and another reference \(j\). Write

\[
 R_{ij}(t)=L_j(t)/L_i(t).
\]

The denominator is positive almost surely under \(i\). Let \(q_t(a\mid H_t)\) denote the actual action distribution, whichever mode the controller uses, and put

\[
 d^{\rm act}_{ij}(t)=1-\sum_a q_t(a|H_t)
                      \sum_y\sqrt{P_i(y|S_t,a)P_j(y|S_t,a)}.
\]

By the action-conditioned likelihood identity,

\[
 Z_{ij}(t)=\sqrt{R_{ij}(t)}\,
       \exp\left(\sum_{v< t}d^{\rm act}_{ij}(v)\right)
\]

is a nonnegative supermartingale starting at one: conditional expectation multiplies by \((1-d)e^d\le1\). Zero likelihoods cause no difficulty.

Let

\[
 I_{ij}(T)=\sum_{t< T} I_t\mathbf1_{\{J_t=j\}}d_{ij}(S_t).
\]

When a reference step with candidate \(j\) is used, \(R_{ij}(t)=W_j(t)/W_i(t)\ge\ell\). If \(I_{ij}(T)>1+x\), at the last such used step \(s< T\) the cumulative actual discrepancy before \(s\) exceeds \(x\), because the last summand is at most one and all actual discrepancies are nonnegative. Thus \(Z_{ij}(s)\ge\sqrt{\ell}e^x\). Ville's inequality gives

\[
 \Pr_i\{I_{ij}(T)>1+x\}\le\ell^{-1/2}e^{-x},
 \quad x\ge0.
 \tag{G4}
\]

This estimate is uniform in \(T\) and in the interruptions. It applies to discrepancies from all actual actions, while only the selected-reference contribution is charged to reward. The original expectation bound also remains valid:

\[
 \mathbb E_i I_{ij}(T)\le\ell^{-1/2}.
 \tag{G5}
\]

### 4.5. Hysteresis switches and the correct probability law

Let \(N(t)\) count candidate changes through time \(t\), whether they occurred in reference or learner mode. Under the mixture law \(Q=m^{-1}\sum_i P_i^G\), the posterior coordinates remain martingales for the **actual entire controller**. Define

\[
 G_t=-\sum_{v< t}\bigl(W_{J_v}(v+1)-W_{J_v}(v)\bigr).
\]

This is a \(Q\)-martingale with increments bounded in absolute value by one. The same completed-interval argument as in the finite-family proof gives

\[
 G_t\ge\beta N(t)-(1-u).
 \tag{G6}
\]

Consequently

\[
 \Pr_i\{N(t)>n\}
 \le m\exp\left(-\frac{(\beta n-(1-u))_+^2}{2t}\right)
 \quad(t\ge1),
 \tag{G7}
\]

where bounds exceeding one can be replaced by one. This uses Azuma under \(Q\) followed by \(P_i\le mQ\) on finite histories; it does **not** incorrectly assert that \(G_t\) is a martingale under \(P_i\). The expected-switch estimate remains

\[
 \mathbb E_i N(t)\le(m-1)/\beta.
 \tag{G8}
\]

### 4.6. Masked reward decomposition

At a reference step with candidate \(j\), define

\[
 \xi_{i,t}=
   \bigl(g-r(S_t,A_t)-a_j(S_t)\bigr)
       +b_{ij}(S_{t+1})-K_{ij}b_{ij}(S_t).
\]

Conditional on the pre-action history its mean is zero under model \(i\), and its absolute value is at most \(1+B_i\). In learner mode use zero. Thus

\[
 M_i(T)=\sum_{t< T}I_t\xi_{i,t}
\]

is a true \(P_i\)-martingale with increments bounded by \(1+B_i\).

The certificate inequality, now pathwise with this noise term, gives

\[
 D_B(T)\le\sum_jc_{ij}I_{ij}(T)
   +\sum_{t< T}I_t\bigl[b_{iJ_t}(S_t)-b_{iJ_t}(S_{t+1})\bigr]
   +M_i(T).
\]

The potential sum telescopes on contiguous reference intervals having a fixed candidate. There are at most \(1+N(T)+q(T)\) such intervals. Hence

\[
 D_B(T)\le\sum_jc_{ij}I_{ij}(T)
       +B_i\bigl(1+N(T)+q(T)\bigr)+M_i(T).
 \tag{G9}
\]

This bound is valid regardless of the lengths and choices of all previous learner deployments.

### 4.7. Summable expected learner time under each null

Let \(F_t\) denote a new learner deployment triggered at \(t\). A zero likelihood denominator has probability zero under \(i\), so it can be omitted in this probability calculation. At a reward trigger, \(q(t)\) counts the earlier deployments. From (G9) and \(B\ge B_i\),

\[
 F_t\ \Longrightarrow\
 \sum_jc_{ij}I_{ij}(t)+B_i(1+N(t))+M_i(t)>f(t).
 \tag{G10}
\]

Take sufficiently large \(t\) that \(f(t)\ge4B\),
\(f(t)\ge8B(1-u)/\beta\), and \(f(t)\ge8C\). Terms with a zero constant are simply absent. If none of

\[
 \sum_jc_{ij}I_{ij}(t)>f(t)/4,\quad
 B_iN(t)>f(t)/4,\quad M_i(t)>f(t)/4
\]

occurs, (G10) is impossible. Using (G4), (G7), and Azuma for \(M_i\) gives

\[
 \Pr_i(F_t)\le
 m\ell^{-1/2}\exp\{-f(t)/(8C)\}
 +m\exp\{-\beta^2 f(t)^2/(128B^2t)\}
 +\exp\{-f(t)^2/(32(1+B)^2t)\},
 \tag{G11}
\]

with the first term omitted if \(C=0\) and the second omitted if \(B=0\). In particular, there are explicit finite constants \(A_0,a,t_0>0\), determined only by the finite reference certificates and \(\ell\) and **independent of the guard offset \(A\)**, with

\[
 \Pr_i(F_t)\le A_0 e^{-a\sqrt{t+1}}\qquad(t\ge t_0).
 \tag{G12}
\]

For example choose \(A_0=m\ell^{-1/2}+m+1\), enlarge \(t_0\) so the three conditions hold already with \(f_0(t)=(t+1)^{3/4}\), and use the minimum of the positive exponents in (G11) for \(a\). A finite minimum over reference models is harmless; the displayed universal \(B,C\) already suffice. Increasing the guard offset only increases \(f\) in this bound; no coupling or monotonicity of the resulting policies is assumed.

If a deployment starts at \(t\) in epoch \(k\), its length is at most \(2^k\le t+1\). Therefore the expected total number \(L_\infty\) of learner-mode steps obeys

\[
 \mathbb E_i L_\infty
 \le \sum_{t\ge0}(t+1)\Pr_i(F_t)
 \le\sum_{t< t_0}(t+1)+
 A_0\sum_{t\ge t_0}(t+1)e^{-a\sqrt{t+1}}
 =:K<\infty.
 \tag{G13}
\]

The finite initial sum includes \(t=0\). Every deployment has at least one step, so \(\mathbb E_i q(T)\le K\) as well. This establishes finite expected interruption cost without any circular assumption about how previous fallbacks affect future tests.

Finally take expectations in (G9), use (G5), (G8), and (G13), and bound all learner-mode shortfall by its duration. Then

\[
 \mathbb E_i^G\sum_{t< T}(g-r_t)
 \le \ell^{-1/2}\sum_jc_{ij}
 +B_i\left(1+\frac{m-1}{\beta}+K\right)+K
 =:C_i^G.
 \tag{G14}
\]

This proves the first conclusion. All constants and bounds are uniform over starting states and deterministic horizons. The guard can be restarted after a stopping time using a fresh uniform posterior and zero baseline debt, with the same constants conditional on the actual starting state.

### 4.8. Arbitrarily small extra null-family cost

Let \(K_A\) denote a common upper bound on expected learner-mode duration under all reference models for offset \(A\). For every path \(D_B(t)\le t\), since each charged increment is at most one. If \(t\le A\), then \(f_A(t)>t\), so a reward-triggered deployment is impossible. A zero-denominator deployment still has probability zero under every reference.

Define a uniform envelope

\[
 h(t)=\begin{cases}1,&t< t_0,\\
     \min\{1,A_0 e^{-a\sqrt{t+1}}\},&t\ge t_0.
     \end{cases}
\]

The preceding proof applies to every offset and therefore gives

\[
 \mathbb E_iL_\infty^{(A)}\le
 \sum_{t>A}(t+1)h(t)=:K_A\longrightarrow0
 \quad(A\to\infty).
 \tag{G15}
\]

This conclusion follows from the summable envelope and the deterministic absence of triggers at each fixed early time. It does **not** claim that the entire family of random deployments is monotone in \(A\).

Write the original finite-family certificate bound as

\[
 C_i^0=
 \ell^{-1/2}\sum_j c_{ij}
       +B_i\left(1+\frac{m-1}{\beta}\right).
\]

The guarded controller then satisfies the sharper displayed version of (G14):

\[
 \mathbb E_i^G\sum_{t< T}(g-r_t)
 \le C_i^0+(B_i+1)K_A.
 \tag{G16}
\]

Thus for any prescribed \(\eta>0\), choose one finite offset \(A\) with \((B+1)K_A\le\eta\); this gives the original explicit null-family bound plus at most \(\eta\), while preserving alternative-model \(o(T)\) safety. A concrete choice can be obtained by splitting the explicit tail in (G15) into a finite head and a bounded remainder. No exact optimization of \(A\) is needed.

### 4.9. Degenerate constants and boundary cases

- For \(m=1\), the reference posterior is identically one under its null law and the hysteresis candidate never changes, so \(N(t)=0\) exactly. The formula \((m-1)/\beta=0\) is correct. One may omit the switch-tail term entirely. The controller's alternative-model definition still handles the likelihood denominator becoming zero.
- If \(C=0\), every nonnegative \(c_{ij}\) is zero. The information contribution and its probability bound disappear; no division by \(C\) is used.
- If \(B=0\), all normalized potentials are zero. The interruption allowance \(Bq(t)\) and switch-boundary contribution disappear. The residual reward martingale has increments at most one. The switch-tail term with \(1/B\) is omitted.
- If both \(B=C=0\), only the bounded reward-noise Azuma term is required. The guard and (G15) remain valid.
- \(g=0\) and \(g=1\) are allowed by the lemma. At \(g=0\), signed reference shortfall is nonpositive pathwise. At \(g=1\), the learner assumption may limit which alternatives exist, but no proof step divides by a gain gap.
- A fractional or integer offset \(A\ge0\) is allowed; choosing an integer is enough for any cost tolerance.
- This is a mathematical construction with exactly supplied finite reference models and certificates, as in the baseline theorem. It does not assert bit-complexity or finite-precision implementation guarantees.

## 5. A capital-limited trial converts every positive gap into expected surplus

### 5.1 A pathwise budget inequality

Fix a budget \(b\ge0\) and a slope \(\varepsilon\in(0,1]\). Start a fresh \(\mathsf L\) and put

\[
 Z_t=b+\sum_{u< t}(r_u-g-\varepsilon),\qquad
 \tau=\inf\{t\ge1:Z_t<0\}.
 \tag{W1}
\]

At time \(\tau\), if finite, abandon the trial and start a fresh copy of the guarded controller \(\mathsf G_A\). The unrestricted learner used to define the trial is independent of \(b\) and \(\varepsilon\); these parameters only determine when it stops.

Since \(Z_t\ge0\) before crossing and one increment is at least \(-g-\varepsilon\ge-2\), on every trajectory under every model,

\[
 \sum_{u< T\wedge\tau}(r_u-g)
       \ge\varepsilon(T\wedge\tau)-b-2.
 \tag{W2}
\]

This is a pathwise accounting identity with a bounded overshoot. It requires no learner regret assertion at a stopping time.

If the true kernel is a minimizing model \(P_i\), let \(H_i=\operatorname{sp}(h_i)\) for any optimal Bellman bias. For any bounded stopping time \(\sigma\), (M1) and conditional telescoping imply

\[
 \mathbb E_i\sum_{u<\sigma}(r_u-g)\le H_i.
 \tag{W3}
\]

Apply this only at the bounded time \(T\wedge\tau\) and combine with (W2). Monotone convergence gives

\[
 \mathbb E_i\tau\le\frac{b+2+H_i}{\varepsilon}<\infty.
 \tag{W4}
\]

Thus the trial ends almost surely on each minimizing model. This argument applies Bellman optimality to the actual control and does not use optional stopping for a regret bound.

### 5.2 One fixed distribution covers all positive gaps

Independently draw integers \(k,b\ge1\) with

\[
 \Pr(k)=3\,4^{-k},\qquad \varepsilon=2^{-k},
 \qquad \Pr(\mathcal B=b)=2^{-b}.
 \tag{W5}
\]

These are probability distributions; \(\mathbb E\mathcal B=2\) and \(\mathbb E\varepsilon^{-1}=3\). Both draws are independent of the learner seed. For a fixed model \(p\) with \(\Delta_p=g_p-g>0\), some slope in (W5) satisfies \(\varepsilon<\Delta_p\). By (L3), on an unrestricted run of \(\mathsf L\),

\[
 \sum_{u< t}(r_u-g-\varepsilon)\longrightarrow+\infty
 \quad\text{almost surely.}
\]

Its infimum over nonnegative integer times is finite almost surely. Accordingly, the events that this infimum is at least \(-b\) increase to an event of probability one as \(b\to\infty\). Since there are finitely many initial states, a single finite integer \(b\) makes the survival probability at least \(1/2\) from every state. That budget and the chosen slope have positive mass in (W5). It follows that

\[
 \gamma_p:=\min_{s\in S}
    \mathbb E_{p,s}[\varepsilon\mathbf1_{\{\tau=\infty\}}]>0.
 \tag{W6}
\]

The stopping event is evaluated on the counterfactual unrestricted learner path with the same random seed, which agrees with the actual trial until stopping. On a minimizing model, (W4) instead gives \(\mathbb E_i\tau\le3(4+H_i)\).

### 5.3 Joining the trial to an average-safe fallback

Enter the trial with a fixed probability \(q\in(0,1]\), independently of all other randomness. With probability \(1-q\), start \(\mathsf G_A\) immediately. If the trial stops, also start a fresh \(\mathsf G_A\), resetting its posterior, debt, clock, and learner state at the actual physical state. This defines the full controller \(\pi\).

Let \(e_p(T)\) be the nonnegative nondecreasing \(o(T)\) bound for \(\mathsf G_A\) supplied in Section 4. Conditional on the start history at \(\tau\le T\), the remaining horizon \(T-\tau\) is determined. The fallback is therefore invoked only with a deterministic-horizon guarantee. From (W2), including the branch that skips the trial,

\[
 V_{p,s}^{\pi}(T)
   \ge q\mathbb E_{p,s}[\varepsilon(T\wedge\tau)]
            -4q-e_p(T)
   \ge q\gamma_p T-4q-e_p(T)
 \quad(g_p>g).
 \tag{W7}
\]

The factor \(4\) is \(\mathbb E(\mathcal B+2)\). For a minimizing model, the fallback has the sharper bound (G16); dropping the nonnegative term in (W2) yields

\[
 -V_{P_i,s}^{\pi}(T)
 \le C_i^0+(B_i+1)K_A+4q.
 \tag{W8}
\]

The dilution probability \(q\) can make the last cost arbitrarily small without destroying the strictly positive model-specific coefficient in (W7). This is an expectation guarantee. It does not promise that every nonminimizing-model sample path remains in the successful trial.

## 6. Proof of Theorem A

Choose the finite offset \(A\) large enough that \((B_i+1)K_A\le\eta/2\) for every \(i\), which is possible by (G15). Set \(q=\min\{1,\eta/8\}\). Then (W8) proves (M4), while (W7) proves (M5) with \(\kappa_p=q\gamma_p\). Every nonminimizing model has \(V_{p,s}^{\pi}(T)\to+\infty\), and the finitely many minimizing models have the common lower bound in (M4). Taking the time limit separately for each model, then the infimum, proves (M6).

Every model has expected lower average at least \(g\). Conversely, Bellman optimality in any minimizing model bounds every controller's expected average reward above by \(g+H_i/T\). The robust optimum is therefore \(g\), attained by the constructed policy. All statements for initial distributions follow by averaging the uniform-in-state bounds. This completes the proof.

## 7. Scope, limitations, and the role of randomization

The minimizing family is finite but the entire ambiguity class can have arbitrary cardinality and arbitrarily small positive gain gaps. Its members may have different supports, transient states, and different recurrent structures. The proof does not estimate every model or require identification of a model label when its behavior is harmless.

The improvement in (M5) is pointwise in \(p\). Neither \(\kappa_p\) nor the time when the surplus turns positive is uniform over the positive-gap alternatives. There is no exchange of \(\inf_p\) and \(\liminf_T\). The construction does not show that the same bound holds for \(\inf_{p,T}V_p(T)\), nor that regret relative to each better gain \(g_p\) is bounded. These distinctions separate the theorem from ordinary uniformly efficient learning guarantees and from positive-part or high-probability regret criteria.

The supplied finite-model certificate bounds need not be sharp, and the guard offset can be large. The theorem concerns existence, explicit finite-family loss bounds, and uniformity of assumptions, rather than optimal finite-time learning rates or a polynomial description-length bound. Countable random budgets have finite mean but unbounded support. Under a minimizing model the trial stops in finite expected time. Under any fixed better model, some parameter choice has positive probability of never stopping; that contribution is sufficient for positive expected asymptotic surplus, while the fallback prevents a negative linear contribution on the other paths.

The previously proved finite-model theorem and its exact examples remain valid on their own. The new result uses the guard and the trial to address precisely the model-misspecification and accumulated-debt gap that a posterior supported only on \(\mathcal P_*\) leaves unresolved.

## 8. Relation to the strongest verified neighbors

| Work | Verified guarantee and assumptions | Relation to this manuscript |
|---|---|---|
| Agrawal, Teneketzis and Anantharam [5], Theorem 4.2 | Bounded loss for an empty bad-parameter set in a finite-parameter controlled Markov model, under their support and ergodicity conditions. | Finite-model bounded loss is established prior work. Theorem A covers an arbitrary infinite class around a finite minimizing set and removes those recurrent-structure restrictions; its benchmark is the robust gain. |
| Wang and Si [1], Theorem 3 and Remark 3 | Constant transient value for a unique minimizing model with an additional identification or irreducibility condition. The remark anticipates removing those conditions and extending to finite minimizers, and discusses a possible hitting-time cost. | Theorem A proves the finite-minimizer extension with the original quantifiers. Corollary A1 additionally retains a bias-span bound for a singleton without irreducibility, in precisely the signed criterion (M3). |
| Boone and Gaujal [6], Appendix G.4, Proposition 40 | A target-specialized algorithm has bounded expected Bellman-gap regret for a suitable nondegenerate target in a convex product ambient class with an empty confusing set. Proposition 41 concerns almost-sure exploration episodes. | Their structural and performance conditions differ. No convex-product or nondegeneracy hypothesis is transferred into Theorem A. |
| Hajiabolhassan and Ortner [7], Theorems 2 and 5 | These theorems give bounded satisficing regret under strict threshold slack in communicating MDPs; Section 7 leaves the equality case open. Their policy-gap criterion differs from signed cumulative reward. | Theorem A protects the exact robust threshold at finitely many minimizing models; it does not resolve every equality case for their different regret measure. |
| Lattimore and Munos [8], Theorem 3; Jun and Zhang [9] | Structured-bandit bounded regret under specified information separation, or adaptation to bounded-regret instances in a finite hypothesis family. | Pessimistic selection, likelihood information, and bounded regret are not claimed as new ideas. The new composition handles stateful weakly communicating control and the full finite-minimizer boundary. |

Gimelfarb and Kim [10] discuss finite-parameter Thompson sampling and the role of informative actions; the unavailable 2017 original is not used as a theorem input. Bubeck, Perchet and Rigollet [11] give earlier bounded-regret bandit results under their information assumptions. These works further delimit the bounded-learning phenomenon that is already known.

The proof of Theorem A is mathematical. Finite computations can check identities and implementation paths but do not prove the universal statements. The general theorem has not been fully machine-verified.

## Appendix A. Information-dependent constants are necessary

Let \(S=\{0,1\}\), \(A=\{-1,+1\}\), \(r(s,a)=s\), and let the fixed hidden model be \(\theta\in\{-1,+1\}\). For \(0<\delta<1\),

\[
 P_\theta(S_{t+1}=1\mid s,a)=\frac{1+a\theta\delta}{2}. \tag{19}
\]

Both models have gain \(g=(1+\delta)/2\) and Bellman bias \(h(s)=s\), with span one. Write \(Z_t=A_t(2S_{t+1}-1)\). Under either model these are iid signs with
\(P_\theta(Z_t=1)=(1+\theta\delta)/2\), regardless of the controller. The initial state and exogenous random seed carry no model-label information. Conditional on either model, the signs are independent of them; the interaction history is reconstructible from the initial state, the random seed, and the signs.

Let \(W_n=\sum_{t< n}Z_t\) and

\[
 e_n=P_+(W_n<0)+\tfrac12P_+(W_n=0).
\]

With the two model labels equally likely, this is the least error probability at time \(n\). The sign rule, with fair ties, achieves it in both models. The rule and its finite-horizon minimax optimality are established in the symmetric-bandit literature, including Kobzar–Kohn [12, Lemma 3.1]. We supply the following exact occupation calculation and its robust-control interpretation.

Set \(p=(1+\delta)/2\), \(q=(1-\delta)/2\). For the biased walk, its Green function satisfies

\[
 G(0)=\sum_{k\ge0}{2k\choose k}(pq)^k=\frac1\delta,\qquad
 G(-j)=\frac1\delta(q/p)^j,\quad j\ge1.
\]

The second identity follows by hitting \(-j\) and then using the strong Markov property. Tonelli's theorem and a geometric sum give

\[
 \sum_{n\ge0}e_n=\frac12G(0)+\sum_{j\ge1}G(-j)
              =\frac1{2\delta^2}.                   \tag{20}
\]

Because the state reward is received one step after the generating action,

\[
 D_\theta^\pi(T)=g-\mathbb E S_0+
       \delta\sum_{n=0}^{T-2}P_\theta(A_n\ne\theta). \tag{21}
\]

For each model the sum is nondecreasing. Thus its limit exists, and no unjustified interchange of a model infimum and a limit is used. Equal-prior decision lower bounds and the equal-risk sign policy give

\[
 \sup_\pi\min_\theta\liminf_T
 \mathbb E_\theta^\pi\sum_{t< T}(S_t-g)
 =\mathbb E S_0-\frac{1+\delta}{2}-\frac1{2\delta}.   \tag{22}
\]

For \(0<\delta\le1/2\), all transition probabilities are at least \(1/4\). Under every stationary policy the Dobrushin coefficient is at most \(\delta\le1/2\), and the expected hitting time of either prescribed state is at most four. Nevertheless (22) tends to minus infinity as \(\delta\downarrow0\).

This disproves a uniform bound based only on these fixed structural parameters after uniqueness of the worst model is removed. It does not disprove a finite constant for each fixed multi-model instance.

The certificate upper bound has the right inverse-gap order on this family. For a wrong candidate, its chain has stationary mean deficit \(\delta\), while
\(d=1-\sqrt{1-\delta^2}\). Its least \(c\) in (10) is

\[
 \frac{\delta}{1-\sqrt{1-\delta^2}}
 =\frac{1+\sqrt{1-\delta^2}}{\delta}.
\]

The pairwise potentials have span one. For \(m=2\), (7) is therefore of order \(1/\delta\), matching the order of (22), but not its exact leading constant. This is a family-specific sharpness statement, not a general matching lower bound.

## Appendix B. Exact aggregation of infinitely many microscopic kernels

For completeness, the finite-family theorem also preserves its following separate corollary. Let a known map \(\phi:S\to Z\) admit finitely many macro kernels \(Q_1,\ldots,Q_m\) and threshold-feasible macro policies. Rewards on their used actions depend only on \((\phi(s),a)\). Suppose that every microscopic kernel \(P\) has one fixed index \(i\) such that, on those actions,

\[
 \sum_{\phi(y)=z'}P(y\mid s,a)=Q_i(z'\mid\phi(s),a).
\]

Update the finite-model posterior using macro states and the actually selected actions. Conditional even on the full microscopic history, the next macro-state law is the displayed kernel. Induction therefore identifies all finite-dimensional macro-state/action/reward laws with those of model \(i\), and the same finite-family bound applies. The microscopic transition mass can vary arbitrarily inside each macro block, so the family can be infinite. This is a consequence of controlled strong lumpability, not an independent solution of the unrestricted finite-minimizer problem.

## References

1. S. Wang and N. Si. *Non-Rectangular Average-Reward Robust MDPs: Optimal Policies and Their Transient Values*. arXiv:2603.00945v3, 2026. [Full text](https://arxiv.org/html/2603.00945v3). Preprint.
2. C.-Y. Wei, M. Jafarnia-Jahromi, H. Luo, H. Sharma and R. Jain. *Model-free Reinforcement Learning in Infinite-horizon Average-reward Markov Decision Processes*. ICML 2020, PMLR 119. [Official full text](https://proceedings.mlr.press/v119/wei20c/wei20c.pdf).
3. Z. Zhang and Q. Xie. *Sharper Model-free Reinforcement Learning for Average-reward Markov Decision Processes*. COLT 2023; full version arXiv:2306.16394. [Full version](https://arxiv.org/pdf/2306.16394). The span-input assumption is retained in the comparison.
4. V. Boone and Z. Zhang. *Achieving Tractable Minimax Optimal Regret in Average Reward MDPs*. NeurIPS 2024. DOI [10.52202/079017-0840](https://doi.org/10.52202/079017-0840). [Official full text](https://proceedings.neurips.cc/paper_files/paper/2024/file/2f0bb736ccc8551ef5bcc9165c2a4d9e-Paper-Conference.pdf).
5. R. Agrawal, D. Teneketzis and V. Anantharam. *Asymptotically Efficient Adaptive Allocation Schemes for Controlled Markov Chains: Finite Parameter Space*. IEEE Transactions on Automatic Control 34(12), 1249–1259, 1989. DOI [10.1109/9.40770](https://doi.org/10.1109/9.40770). [Author full text](https://web.eecs.umich.edu/~teneket/pubs/AsymptoticallyEfficientMarkovChains-1989.pdf).
6. V. Boone and B. Gaujal. *Logarithmic regret of exploration in average reward Markov decision processes*. COLT 2025, PMLR 291:454–533. [Proceedings](https://proceedings.mlr.press/v291/boone25a.html); [revised full text](https://arxiv.org/html/2502.06480v2).
7. H. Hajiabolhassan and R. Ortner. *Online Regret Bounds for Satisficing in Markov Decision Processes*. Mathematics of Operations Research 51(2), 1097–1119, 2026; first online 2025. DOI [10.1287/moor.2023.0275](https://doi.org/10.1287/moor.2023.0275).
8. T. Lattimore and R. Munos. *Bounded Regret for Finite-Armed Structured Bandits*. NeurIPS 2014. [Official full text](https://proceedings.neurips.cc/paper_files/paper/2014/file/f15f1891ab6f5f5084f9f7ecace711fd-Paper.pdf).
9. K.-S. Jun and C. Zhang. *Crush Optimism with Pessimism: Structured Bandits Beyond Asymptotic Optimality*. NeurIPS 2020. [Official full text](https://papers.nips.cc/paper_files/paper/2020/file/46489c17893dfdcf028883202cefd6d1-Paper.pdf).
10. M. Gimelfarb and M. J. Kim. *Thompson Sampling for Parameterized Markov Decision Processes with Uninformative Actions*. arXiv:2305.07844. [Full text](https://arxiv.org/pdf/2305.07844). Kim's 2017 original article is discussed only to the extent supported by this later primary source; its original full text was not obtained.
11. S. Bubeck, V. Perchet and P. Rigollet. *Bounded regret in stochastic multi-armed bandits*. COLT 2013, PMLR 30:122–134. [Proceedings](https://proceedings.mlr.press/v30/Bubeck13.html).
12. V. A. Kobzar and R. V. Kohn. *A PDE-Based Analysis of the Symmetric Two-Armed Bernoulli Bandit*. arXiv:2202.05767v5, 2023 (first posted 2022). [Full text](https://arxiv.org/pdf/2202.05767v5).
