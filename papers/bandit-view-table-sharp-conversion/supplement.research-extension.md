# When the privacy input changes the price of bandit learning

## Directed reward pairs, optimal task risks, and stochastic View–Table separation

Research manuscript, 26 November 2026

## Abstract

View privacy tests a bandit policy on fixed reward streams; Table privacy tests it on potential-reward tables whose entries are selected by the policy's actions. Their inequivalence for approximate differential privacy does not itself establish a difference between the best achievable learning performances. We prove such a difference while keeping the stochastic task, transcript, neighboring relation within each input model, and privacy budgets fixed. For every fixed $\beta>1$, the minimax regret of two-armed stochastic bandits under View-$(0,T^{-\beta})$ privacy is $\Theta(\sqrt{T\log T})$, both for Bernoulli rewards and for the class of all reward distributions on $[0,1]$. Under Table privacy with the same budget, the minimax regret is asymptotic to $T/2$. The upper bound uses an action–reward correlation test that almost never triggers on any fixed stream but learns on the stochastic task. A change-of-measure inequality gives the matching View lower bound. The linear Table obstruction persists for positive privacy parameters $\varepsilon_T=O(1/T)$.

We also determine the Table minimax risk exactly on a two-environment deterministic task and the View minimax risk to an additive universal constant. A hypercube transport argument makes the latter logarithmic in $1/\delta$, whereas the former scales as $\min(T,1/\delta)$. An additional construction extends the stochastic upper bound to any finite number of arms through a nonprivate learning baseline. Finally, for every finite reward alphabet with at least two symbols, action count $K\ge2$, and horizon $T\ge2$, we determine the exact local View-to-Table amplification coefficient at every fixed multiplicative privacy factor $\lambda>1$. Its table-specific form counts distinct directed reward pairs and unchanged-row reward patterns. The local conversion theorem is not a claim of the full finite-alphabet frontier at arbitrary error budgets.

## 1. Model and statements of contribution

### 1.1. Causal policies and two input experiments

Fix a horizon $T\ge1$, a finite action set $\mathcal A$ of size $K\ge2$, and a reward space $\mathcal R$. A causal policy has normalized kernels
\[
\pi_t(a_t\mid a_1,r_1,\ldots,a_{t-1},r_{t-1}),\qquad 1\le t\le T.
\]
The action is sampled and disclosed before its reward arrives. The released output is the complete action transcript $A_{1:T}$. Kernels are specified even on zero-probability histories and are Borel measurable when rewards lie in an interval. Latent private state and correlated internal randomization are allowed; the kernels describe their induced causal law.

For a fixed stream $r\in\mathcal R^T$, write
\[
V_r(a_{1:T})=\prod_{t=1}^T\pi_t(a_t\mid a_{ < t},r_{ < t}).
\tag{1}
\]
A fixed table $d=(d_1,\ldots,d_T)$ consists of maps $d_t:\mathcal A\to\mathcal R$ and induces
\[
M_d(a_{1:T})=\prod_{t=1}^T\pi_t(a_t\mid a_{ < t},(d_i(a_i))_{i < t}).
\tag{2}
\]
Neighboring streams differ in at most one coordinate; neighboring tables differ in at most one complete row. Both directions are required. The last reward and last table row have no effect on the disclosed transcript.

For finite probability laws define
\[
H_\lambda(P,Q)=\sum_x[P(x)-\lambda Q(x)]_+,
\qquad \operatorname{TV}(P,Q)=H_1(P,Q).
\tag{3}
\]
View-$(\varepsilon,\delta)$ means $H_{e^\varepsilon}(V_r,V_s)\le\delta$ for all ordered neighboring streams. Table-$(\varepsilon,\delta)$ is the corresponding condition on $M_d,M_e$. For the conversion results we instead write the multiplicative factor $\lambda=e^\varepsilon$ explicitly. These are the fixed-input, whole-transcript definitions of Azize and Basu [AB24]. They are not conditional next-action guarantees.

The causal path identity will be used repeatedly: on a fixed transcript $a$, the Table mass equals the View mass on the fixed stream $(d_i(a_i))_i$. This is a pointwise equality, not a conditional privacy assertion. Marginalizing (1) or (2) gives the same experiment at an earlier horizon. Every privacy claim below holds on the entire stated input domain, even when utility is evaluated on a smaller class.

### 1.2. Stochastic utility and minimax quantifiers

In a stochastic environment $\nu=(\nu_a)_{a\in\mathcal A}$, a reward is independently drawn from $\nu_{A_t}$ after each action, conditionally on the past. Write $\mu_a=\mathbb E\nu_a$ and
\[
R_T(\pi,\nu)=\mathbb E_{\pi,\nu}\sum_{t=1}^T(\mu_* -\mu_{A_t}),
\qquad \mu_* =\max_a\mu_a.
\tag{4}
\]
For a class $\mathcal C$ and $\mathsf P\in\{\mathrm V,\mathrm{Tab}\}$, let
\[
\mathfrak R_{\mathsf P}(T,\varepsilon,\delta;\mathcal C)
=\inf_{\pi:\mathsf P(\varepsilon,\delta)}\sup_{\nu\in\mathcal C}R_T(\pi,\nu).
\tag{5}
\]
The same $\mathcal C$ is used on both sides of every utility comparison. The privacy domain is binary for the Bernoulli class and $[0,1]$ for the bounded-reward class. An upper-bound construction for $[0,1]$ also works on binary inputs, and the lower bounds restrict an arbitrary bounded-domain policy to binary streams. Policies may depend on $T$ and the prescribed privacy budget; no single anytime policy is claimed.

### 1.3. Main results

**Theorem 1 (optimal stochastic task separation).** Let $\mathcal B_2$ be all pairs of Bernoulli laws and $\mathcal P_2$ all pairs of probability laws on $[0,1]$. For every fixed $\beta>1$, with $\delta_T=T^{-\beta}$,
\[
\mathfrak R_{\mathrm V}(T,0,\delta_T;\mathcal B_2)
\asymp_\beta
\mathfrak R_{\mathrm V}(T,0,\delta_T;\mathcal P_2)
\asymp_\beta\sqrt{T\log T},
\tag{6}
\]
whereas for each of these two classes
\[
\mathfrak R_{\mathrm{Tab}}(T,0,\delta_T;\mathcal C)
\sim T/2.
\tag{7}
\]
Here $\asymp_\beta$ denotes two bounds by positive constants depending only on the fixed exponent $\beta$ for all sufficiently large $T$; no exact leading constant is asserted in (6).

Thus approximate View and Table privacy have different optimal regret orders on the same natural stochastic task class. The result does not merely exhibit a poorly protected algorithm among otherwise equivalent feasible classes. The View learner is private on every fixed stream, not just on the stochastic instances used to evaluate regret.

The proof is quantitative. Section 3 gives a bounded-reward View learner, Section 4 a change-of-measure lower bound, and Section 5 an exact deterministic-task Table lower bound. Section 6 shows that the linear Table obstruction persists for $0\le\varepsilon_T\le c/T$ with any fixed $c\ge0$ and $T\delta_T\to0$. The zero-epsilon View learner satisfies these positive budgets as well; we do not claim a matching View lower bound at positive $\varepsilon_T$.

**Theorem 2 (two-point risks).** Consider the two deterministic environments
\[
\nu_\theta:\quad R_t=\mathbf1\{A_t=\theta\},\qquad \theta\in\{0,1\},
\quad \mathcal D_2=\{\nu_0,\nu_1\}.
\tag{8}
\]
For $0\le\delta\le1$,
\[
\mathfrak R_{\mathrm{Tab}}(T,0,\delta;\mathcal D_2)
=\frac12\sum_{j=0}^{T-1}(1-j\delta)_+.
\tag{9}
\]
For $0 < \delta\le1$,
\[
\frac12+\frac12\sum_{n=1}^{T-1}(1-2^n\delta)_+
\le\mathfrak R_{\mathrm V}(T,0,\delta;\mathcal D_2)
\le\frac12\min\{T,\lceil\log_2(2/\delta)\rceil\}.
\tag{10}
\]
If $B_T(\delta)=\tfrac12\min\{T,1+\log_2(1/\delta)\}$, then (10) implies
\[
B_T(\delta)-1\le\mathfrak R_{\mathrm V}(T,0,\delta;\mathcal D_2)
\le B_T(\delta)+\tfrac12.
\tag{11}
\]
At $\delta=0$, both risks equal $T/2$. Formula (9) is exact; (10)–(11) do not assert an exact finite-horizon View optimum.

Section 7 gives a $K$-armed test-then-learn construction using a nonprivate baseline. Section 8 establishes the complementary conversion result: for $q$ reward symbols, $K$ actions, $T\ge2$, and every fixed $\lambda>1$, the exact right derivative of the universal same-factor Table envelope at $\delta=0$ is
\[
\min\{K,q(q-1)\}\min(K,q)^{T-2}.
\tag{12}
\]
The stronger theorem identifies the coefficient for each initially prescribed neighboring table pair and provides an explicit nonzero interval of exact equality.

## 2. Relation to prior results

Azize and Basu [AB24, Proposition 1 and Appendix B] defined the two bandit experiments, proved their equivalence for pure privacy and inequivalence for approximate privacy, and obtained a horizon-dependent conversion bound. Their counterexample and causal path comparison are prior results. Exact finite-transcript conversion and a policy that retains a strong baseline's leading regret while failing Table privacy are also distinct from (5): an individual feasible-policy witness does not establish a separation after taking the infimum over all policies. The present operational theorems compare those infima on the same stochastic class.

Azize et al. [AWH+25, Theorems 1–2] determine sharp asymptotic regret behavior for pure global-private Bernoulli bandits through an information quantity interpolating relative entropy and total variation. Pure View and Table privacy coincide in that setting. We neither improve their pure-private algorithms nor use their pure-privacy lower bound as an approximate-privacy theorem. Our lower bounds are proved directly for the definitions in (1)–(3), and the separation uses a vanishing additive budget.

Bun, Gaboardi, and Wagaman [BGW26] establish a task-level oblivious/adaptive continual-observation separation for correlated-vector queries. Their accuracy requirements distinguish oblivious constraint streams from adaptively chosen constraint streams. Our stochastic environment class remains fixed while only the privacy admissibility condition changes. Their discussion of a random-challenge disclosure mechanism also makes clear that rare-event activation by feedback is not a new general idea. Our contribution is its action–reward correlation implementation, quantitative stochastic upper bounds, and matching minimax lower bounds.

Wang and Zhu [WZ24] study approximate privacy and regret under next-action and stochastic data-revision definitions. Those quantified mechanisms must not be silently identified with whole-transcript fixed-stream or fixed-table privacy. We make no unproved implication between their full Definition 3 and (3). In particular, statements about a fixed positive $\delta$ do not settle the regime $\delta_T=T^{-\beta}$ considered here. Denisov et al. [D+22] establish adaptive validity for specified Gaussian mechanisms, while Vadhan and Zhang [VZ23] and Henzinger, Safavi, and Vadhan [HSV26] develop general composition and simulation theories for mechanisms already satisfying their interactive privacy conditions. We do not claim to replace those theories or to convert arbitrary View-private mechanisms into interactively private ones.

The general-$K$ result uses the classical MOSS regret guarantee of Audibert and Bubeck [AuB10]. Its nonprivate learning performance is credited to that work. The new argument controls the time needed to enter such a learner while the complete fixed-stream transcript remains close to a reward-independent law. The concentration inequalities used below are standard; the proofs include the precise forms needed. The novelty comparison is limited to the cited sources and their stated versions, not a certification of global priority.

## 3. A uniformly private View learner for two stochastic arms

Fix $T\ge2$ and $0 < \delta\le1$. Put
\[
L=\log(4T/\delta),\qquad b_n=\sqrt{2nL}.
\tag{13}
\]
Explore with independent fair actions $A_i\in\{0,1\}$. During exploration observe
\[
X_i=(2A_i-1)(2R_i-1),\qquad S_n=\sum_{i=1}^nX_i.
\tag{14}
\]
After the first $n < T$ for which $|S_n|\ge b_n$, commit to arm $1$ if $S_n>0$ and to arm $0$ if $S_n < 0$ for the remaining rounds. Later rewards are ignored. If there is no crossing, continue uniform exploration through $T$. Since $b_n>0$, there is no sign ambiguity at a crossing. This specifies Borel kernels on all reward histories in $[0,1]$. Deterministic clipping extends the privacy guarantee to arbitrary real input streams if that larger domain is desired; the utility claim remains for $[0,1]$ rewards.

**Lemma 3 (fixed-stream privacy).** The learner is View-$(0,\delta)$ private, in fact for every pair of fixed reward streams, whether neighboring or not.

**Proof.** Couple the learner to the mechanism that discloses $T$ independent fair actions and ignores every reward. For a fixed stream $r$, use these same independent action coins to form the prospective scores $X_i=(2A_i-1)(2r_i-1)$. The variables are independent, mean zero, and lie in $[-1,1]$. Hoeffding's inequality [H63] gives
\[
\Pr_r(|S_n|\ge b_n)\le2\exp(-b_n^2/(2n))=2e^{-L}.
\]
The probability of any crossing before $T$ is at most $2Te^{-L}=\delta/2$. The two complete action sequences agree unless a crossing occurs, so their total variation distance is at most $\delta/2$. The reference action law is the same for every fixed stream. The triangle inequality proves the stated all-pairs bound $\delta$. No statement here conditions on a disclosed action history. $\square$

**Lemma 4 (stochastic regret).** On every pair of reward laws on $[0,1]$, let $\Delta=|\mu_1-\mu_0|$. At $\Delta=0$ regret is zero. If $\Delta>0$, the learner obeys
\[
R_T\le
\min\{T\Delta/2,\ 4(L+1)/\Delta+\Delta\}
+T\Delta\delta/4.
\tag{15}
\]
Consequently, the bounded-reward View minimax risk is at most
\[
\min\left\{T/2,\ \sqrt{2T(L+1)}+1+T\delta/4\right\}.
\tag{16}
\]

**Proof.** Suppose $\mu_1>\mu_0$, the other case following by exchanging the arms. Extend the uniform exploration draws and their stochastic rewards to a latent full sequence, even if the actual algorithm commits earlier. These prospective $X_i$ are iid, are bounded by $1$ in absolute value, and have mean
\[
\tfrac12(2\mu_1-1)-\tfrac12(2\mu_0-1)=\Delta.
\]
This extension is only for probability calculations; the algorithm uses no future reward. A wrong commitment requires $S_n\le-b_n$ at some $n < T$. Hoeffding gives
\[
\Pr(S_n\le-b_n)
\le\exp(-(b_n+n\Delta)^2/(2n))\le e^{-L},
\]
so its probability is at most $\delta/4$ by a union bound.

Let $N$ be the number of uniform-exploration rounds, equal to the crossing time when there is a crossing and otherwise $T$. For
\[
n\ge n_0:=\lceil8L/\Delta^2\rceil
\]
we have $b_n\le n\Delta/2$. If $N>n$, the prospective sum has not crossed at time $n$, hence $S_n < b_n$. Therefore
\[
\Pr(N>n)\le e^{-n\Delta^2/8}\qquad(n_0\le n < T).
\]
The tail-sum identity and $1/(1-e^{-x})\le1+1/x$ for $x>0$ yield
\[
\mathbb EN\le\min\{T,\ 8(L+1)/\Delta^2+2\}.
\tag{17}
\]
The event that round $i$ is still an exploration round is determined before its fresh fair action. Its conditional expected regret is $\Delta/2$, so exploration costs exactly $\Delta\mathbb EN/2$. Correct commitment costs zero and erroneous commitment costs at most $T\Delta$; their combination gives (15).

For nonnegative $a,b$ and $0\le\Delta\le1$,
$\min\{a,b+\Delta\}\le\min\{a,b\}+1$. Apply this with $a=T\Delta/2$ and $b=4(L+1)/\Delta$. Their geometric mean is $\sqrt{2T(L+1)}$. This proves the second expression in (16). The first is attainable by a separate reward-independent fair-arm policy, which is pure View private; the minimax designer can choose the better guaranteed policy. $\square$

For fixed positive gap, (15) is $O(\log(T/\delta)/\Delta+T\Delta\delta)$, without knowledge of the gap or of the means. A small fixed-stream trigger probability is compatible with frequent triggering on a stochastic bandit: the latter's rewards depend on the selected actions. Replacing that adaptive reward mechanism by an independent fixed stream would invalidate the utility calculation.

## 4. A matching stochastic View lower bound

The lower bound applies to arbitrary causal policies, not only to test-then-commit algorithms. It separates an input–output dependence bound from a likelihood calculation.

**Lemma 5 (product-law proximity).** Let a binary-input policy be View-$(0,\delta)$ private. Fix $n\ge1$ with $n < T$ and let $P_r$ be the law of its first $n+1$ actions on an effective fixed stream $r\in\{0,1\}^n$. Put
\[
Q(a)=2^{-n}\sum_rP_r(a),\quad
J(r,a)=2^{-n}P_r(a),\quad
I(r,a)=2^{-n}Q(a).
\tag{18}
\]
Then
\[
\operatorname{TV}(J,I)\le n\delta/2.
\tag{19}
\]

**Proof.** Prefix privacy follows by extending streams with equal arbitrary rewards and projecting the output; causality removes any dependence on that extension. A path through the reward cube gives
$\operatorname{TV}(P_r,P_s)\le d_H(r,s)\delta$. By convexity,
\[
\begin{split}
\operatorname{TV}(J,I)
&=2^{-n}\sum_r\operatorname{TV}(P_r,Q)\\
&\le2^{-2n}\sum_{r,s}\operatorname{TV}(P_r,P_s)
\le\delta\,\mathbb E d_H(U,U')=n\delta/2,
\end{split}
\]
where $U,U'$ are independent uniform binary words. The bound may exceed one; this does not affect its use as an upper bound. $\square$

For $0 < \gamma\le1/2$, consider the two genuinely stochastic environments
\[
\mu_\theta(a)=\frac{1+\theta\gamma(2a-1)}2,
\qquad a\in\{0,1\},\quad\theta\in\{-1,+1\}.
\tag{20}
\]
Their means are strictly between zero and one, their optimal arms are opposite, and their gaps both equal $\gamma$. Let $\Pi_\theta^{(n+1)}$ denote the action-prefix law under (20).

**Lemma 6 (likelihood-weighted transfer).** With $I,J,Q$ from (18), define, for $p>1$,
\[
m_p(\gamma)=\frac{(1+\gamma)^p+(1-\gamma)^p}{2}.
\]
Then
\[
\operatorname{TV}(\Pi_\theta^{(n+1)},Q)
\le m_p(\gamma)^{n/p}(n\delta/2)^{1-1/p}.
\tag{21}
\]
In particular,
\[
\operatorname{TV}(\Pi_+^{(n+1)},\Pi_-^{(n+1)})
\le\sqrt{2n\delta(1+\gamma^2)^n}.
\tag{22}
\]

**Proof.** Under $J$, rewards are independent fair bits arriving after the corresponding action; (18) is exactly their joint law with the causal action transcript. The likelihood for (20) is
\[
Z_\theta(r,a)=\prod_{i=1}^n
\bigl(1+\theta\gamma(2a_i-1)(2r_i-1)\bigr).
\tag{23}
\]
Consequently, $Z_\theta J$ is the actual joint law in environment $\theta$. Under $I$, the entire action word is independent of the fair reward word. For each fixed $a$, averaging (23) over $r$ gives one. Thus the action marginal of $Z_\theta I$ is $Q$.

Moreover,
\[
\mathbb E_J Z_\theta^p=\mathbb E_I Z_\theta^p=m_p(\gamma)^n.
\tag{24}
\]
For $I$, condition on the entire action word. For $J$, instead condition sequentially before each reward: $(2A_i-1)(2R_i-1)$ is a fresh fair sign. Iterating its conditional $p$th moment gives (24). This second argument does not condition rewards on the complete action transcript.

Let $d=\operatorname{TV}(J,I)$ and let $\eta=|J-I|$ be the absolute difference measure. Then $\eta\le J+I$ and $\eta(\Omega)=2d$. Projection and Hölder's inequality imply
\[
\begin{split}
\operatorname{TV}(\Pi_\theta^{(n+1)},Q)
&\le\tfrac12\int Z_\theta\,d\eta\\
&\le\tfrac12\left(\int Z_\theta^p\,d\eta\right)^{1/p}(2d)^{1-1/p}\\
&\le m_p(\gamma)^{n/p}d^{1-1/p}.
\end{split}
\]
Use (19) for (21). The case $d=0$ follows directly as well. With $p=2$, $m_2=1+\gamma^2$; two applications of (21) and the triangle inequality give (22). $\square$

**Theorem 7 (quantitative minimax lower bound).** If $T\ge2$ and $0 < \delta < 1/(8T)$, then
\[
\mathfrak R_{\mathrm V}(T,0,\delta;\mathcal B_2)
\ge\frac T4\min\left\{\frac12,
\sqrt{\frac{\log(1/(8T\delta))}{T}}\right\}.
\tag{25}
\]

**Proof.** Choose $\gamma$ equal to the minimum in (25). For $1\le n < T$,
\[
2n\delta(1+\gamma^2)^n
\le2T\delta e^{T\gamma^2}\le\tfrac14.
\]
By (22), the two action-prefix laws are within total variation $1/2$. At the first action they are identical. Projecting to $A_t$, the average probability of choosing the wrong arm under the two equiprobable parameters is at least $(1-\operatorname{TV})/2\ge1/4$. Each mistake costs $\gamma$, so the maximum of the two regrets is at least their average, $T\gamma/4$. These environments belong to $\mathcal B_2$. $\square$

For $\delta=T^{-\beta}$ and fixed $\beta>1$, the logarithm in (25) is $(\beta-1)\log T-\log8$, while (16) contains $(\beta+1)\log T+\log4$. This proves (6), including its bounded-reward version. No matching claim for every joint $(T,\delta)$ regime is inferred: the logarithms in the finite bounds differ near the transition $T\delta\asymp1$.

## 5. Exact deterministic-task Table risk and logarithmic View risk

### 5.1. The exact Table formula

**Proof of (9).** At time $t$, the two tables in (8) differ in their first $t-1$ influential rows. Replace these rows one at a time, keep later rows equal, and project the output to $A_t$. The triangle inequality and causality give
\[
\operatorname{TV}(\mathcal L_1(A_t),\mathcal L_0(A_t))
\le\min\{1,(t-1)\delta\}.
\]
The average mistake probability is therefore at least $(1-(t-1)\delta)_+/2$. Summation proves the lower bound for arbitrary Table-private policies.

For attainment choose one fair arm $J$, and independently choose a single sampling time $\tau$ with
\[
\Pr(\tau=j)=\min\{\delta,(1-(j-1)\delta)_+\},\qquad j\ge1.
\tag{26}
\]
For $\delta=0$, set $\tau=\infty$. If $\delta>0$, the probabilities sum to one; the last positive mass may be less than $\delta$. Play $J$ up to and including $\tau$. Ignore every reward except the one at $\tau$, and afterwards play $J$ if that reward was one and $1-J$ if it was zero. Times at or after $T$ can be combined into one unused atom.

For arbitrary neighboring binary tables differing at row $j$, couple the algorithms using the same $(J,\tau)$. Their entire action transcripts can differ only when $\tau=j$, an event of probability at most $\delta$. Thus this policy is globally Table-$(0,\delta)$ private, not merely private on the two utility environments. On each environment in (8), the inferred arm after $\tau$ is correct. Its risk is
\[
\tfrac12\mathbb E\min(\tau,T)
=\tfrac12\sum_{t=1}^T\Pr(\tau\ge t)
=\tfrac12\sum_{j=0}^{T-1}(1-j\delta)_+.
\]
The risks of the two environments are equal, so the minimax upper bound matches. $\square$

Uniform fair actions have worst regret at most $T/2$ on all two-armed bounded environments. For $\delta_T=T^{-\beta}$, $\beta>1$, the lower bound (9) equals
\[
T/2-\delta_TT(T-1)/4
\]
for all sufficiently large $T$. This proves (7) and completes Theorem 1.

### 5.2. A View-private deterministic-task learner

For $1\le M < T$, explore for $M$ independent fair actions. If the observed reward word equals the action word, select arm $1$ thereafter; if it equals the bitwise complement of that word, select arm $0$ thereafter. Otherwise select an independent fair arm and use it throughout the suffix. Ignore all suffix rewards.

For a fixed reward prefix $r$, only the two action words $r$ and $\bar r$ change the fallback suffix law, and each has mass $2^{-M}$. Comparing two distinct noncomplement reward words gives four affected fibers, each having conditional suffix TV $1/2$. Comparing complementary words gives two affected fibers, each with TV one. Thus every pair of fixed streams has distance at most $2^{1-M}$, attained by neighboring reward words; this includes $M=1$. On both environments (8), every exploration trajectory selects the correct subsequent arm, and regret is $M/2$.

For $0 < \delta\le1$, choose $M=\lceil\log_2(2/\delta)\rceil$ if $M < T$, and otherwise choose a completely reward-independent fair arm. This proves the upper bound in (10), including $T=1$.

### 5.3. A hypercube transport lower bound

**Lemma 8 (antipodal diagonal bound).** For $n\ge1$, let $P_r$ be probability laws on pairs $(a,b)\in\{0,1\}^n\times\{0,1\}$, indexed by $r\in\{0,1\}^n$. Suppose their TV distance is at most $\delta$ on every edge of the reward cube. Put $u_r(a)=P_r(a,1)$. Then
\[
\left|\sum_a\bigl(u_a(a)-u_{\bar a}(a)\bigr)\right|
\le2^n\delta.
\tag{27}
\]

**Proof.** For each action word $a$, send one unit from reward vertex $a$ to its antipode $\bar a$, choosing a uniformly random permutation of the $n$ coordinate flips. Give each undirected cube edge an arbitrary fixed orientation. If an edge occurs after $k$ flips from $a$, its absolute signed flow for this commodity is
\[
\frac{k!(n-1-k)!}{n!}
=\frac1{n\binom{n-1}{k}}\le\frac1n.
\tag{28}
\]
The orientation sign is fixed for that commodity. Denote the signed flow by $c_e(a)$. Telescoping along each path and averaging gives
\[
\sum_a(u_a(a)-u_{\bar a}(a))
=\sum_{e=(r,s)}\sum_a c_e(a)(u_r(a)-u_s(a)).
\]
For a given edge, define $f_e(a,b)=c_e(a)\mathbf1\{b=1\}$. Its oscillation is at most $2/n$, so
\[
\left|\mathbb E_{P_r}f_e-\mathbb E_{P_s}f_e\right|
\le(2/n)\operatorname{TV}(P_r,P_s)\le2\delta/n.
\]
There are $n2^{n-1}$ undirected cube edges. Their sum gives (27). The lemma requires no causality assumption. $\square$

Apply Lemma 8 to the first $n+1$ actions of an arbitrary View-private causal policy, with $b=A_{n+1}$. Under $\nu_1$, the reward word along action prefix $a$ is $a$; under $\nu_0$, it is $\bar a$. The path identity therefore shows that the difference between their probabilities of $A_{n+1}=1$ is exactly the sum in (27). Averaging regret over the two parameters gives $(1-2^n\delta)_+/2$ at time $n+1$. The first action costs $1/2$ on average. This proves the lower bound in (10).

For completeness, let $x=\log_2(1/\delta)$. Summing the geometric series up to $n=\min\{T-1,\lfloor x\rfloor\}$ shows that the lower expression in (10) is at least $B_T(\delta)-1$. When $x=\lfloor x\rfloor+z$, $z\in[0,1)$, use the elementary chord bound $2^{1-z}\le2-z$. If the sum is cut off by $T-1$, its geometric subtraction is at most one. The ceiling in the upper expression adds at most $1/2$ to $B_T(\delta)$. At $\delta=0$, the same lower bound without truncation is $T/2$, attained by a reward-independent policy. This completes Theorem 2.

## 6. Robustness of the Table obstruction to positive epsilon

**Proposition 9.** On the deterministic task (8), every Table-$(\varepsilon,\delta)$ policy satisfies
\[
\max_\theta R_T(\pi,\nu_\theta)
\ge\sum_{j=0}^{T-1}\frac{(1-\delta_j)_+}{1+e^{j\varepsilon}},
\quad
\delta_j=\delta\sum_{i=0}^{j-1}e^{i\varepsilon},\quad\delta_0=0.
\tag{29}
\]
If $0\le\varepsilon\le c/T$, then this is at least
\[
\frac{T(1-e^cT\delta)_+}{1+e^c}.
\tag{30}
\]

**Proof.** Repeated substitution of the one-row event inequalities gives group parameters $(j\varepsilon,\delta_j)$ in both directions. For two probability laws with bilateral parameters $(\log\eta,d)$, choose an event maximizing TV and add
$P(E)-\eta Q(E)\le d$ and
$Q(E^c)-\eta P(E^c)\le d$. This gives
\[
\operatorname{TV}(P,Q)\le\min\{1,(\eta-1+2d)/(\eta+1)\}.
\]
Use $j=t-1$ rows and the same average-mistake argument as for (9). If $\varepsilon\le c/T$, then $e^{j\varepsilon}\le e^c$ and $\delta_j\le e^cT\delta$, proving (30). $\square$

For fixed $c$ and $\delta_T=T^{-\beta}$, $\beta>1$, (30) is linear in $T$, while the View policy of Section 3 has sublinear regret and satisfies View-$(\varepsilon_T,\delta_T)$ for every $\varepsilon_T\ge0$. This strengthens the separation beyond the isolated point $\varepsilon=0$. It does not describe the minimax comparison for a fixed positive $\varepsilon$ independent of $T$.

## 7. A test-then-learn construction for any finite number of arms

The two-arm learner identifies a sign. For general $K$, it is enough to detect any action–reward dependence and then use an arbitrary nonprivate learning algorithm. A correct identity of the best arm at the switching time is not needed.

**Lemma 10 (rare fixed-stream switching).** Let a reward-independent reference policy have a stopping rule $\tau$ evaluated using its actions and received rewards. Suppose that for every fixed reward stream, the probability of switching before the last action is at most $\delta/2$. A policy that follows the reference until that time and then uses any causal continuation is View-$(0,\delta)$ private on all pairs of fixed streams.

**Proof.** On each fixed stream, couple to the reference using the same initial random choices. Complete output transcripts agree unless switching occurs; hence their TV distance is at most $\delta/2$. The reference output law does not depend on the stream. Two applications of the triangle inequality give $\delta$. $\square$

Fix $K\ge2$, $T\ge1$, and $0 < \delta\le1$. Assume a nonprivate baseline, when freshly initialized for any horizon $s$, has expected regret at most $B(s,K)$ on every $K$-armed stochastic environment on $[0,1]$. Let $B(0,K)=0$. Set
\[
L_K=\log(2K^2T/\delta),\qquad
b_n=\sqrt{4nL_K/K}+4L_K/3.
\tag{31}
\]
Explore using iid uniform actions. For each unordered pair $a < b$, form
\[
S_n^{ab}=\sum_{i=1}^n R_i\bigl(\mathbf1\{A_i=a\}-\mathbf1\{A_i=b\}\bigr).
\tag{32}
\]
At the first $n < T$ for which some $|S_n^{ab}|\ge b_n$, discard the exploration data and start the baseline for the remaining $T-n$ rounds with fresh randomization. If no test crosses, explore throughout. The baseline may use a different policy for each remaining horizon; it receives only subsequent rewards.

**Theorem 11 (finite-$K$ guarantee).** The constructed policy is View-$(0,\delta)$ private on every pair of fixed streams. Let $D=\max_a\mu_a-\min_a\mu_a$. When $D>0$, its expected exploration length $N$ satisfies
\[
\mathbb EN\le\min\{T,\ K(64L_K+20)/D^2+2\}.
\tag{33}
\]
Its regret satisfies
\[
R_T\le D\mathbb EN+\mathbb E B(T-N,K).
\tag{34}
\]
If $B(s,K)\le C\sqrt{Ks}$ for all $s$, then
\[
R_T\le\bigl(\sqrt{64L_K+20}+C\bigr)\sqrt{KT}+2.
\tag{35}
\]
At $D=0$ all policies have zero regret. A trivial reward-independent policy can be chosen whenever its bound $T$ is better.

**Proof.** On a fixed stream, define all prospective sums (32) along the reference trajectory that continues independent uniform actions through $T$. For each pair their summands are independent and mean zero, are bounded by one in absolute value, and have total variance at most $2n/K$. The reference and actual trajectories coincide up to the switching time. The Bernstein inequality for independent centered variables with bound $b$ and total variance $v$ is
\[
\Pr\!\left(\sum Y_i\ge x\right)
\le\exp\!\left(-\frac{x^2}{2(v+bx/3)}\right).
\tag{36}
\]
In particular the threshold $\sqrt{2vL}+2bL/3$ has probability at most $e^{-L}$. Formula (36) follows by multiplying the standard moment bound
$\mathbb Ee^{sY_i}\le\exp(s^2\mathbb EY_i^2/(2(1-sb/3)))$, obtained from the exponential series and $k!\ge2\cdot3^{k-2}$ for $k\ge2$, then optimizing the Chernoff parameter. It applies in both signs. Our threshold (31) is at least the required threshold with $b=1$. Union over at most $K(K-1)/2$ pairs and $T$ times gives total crossing probability at most $K(K-1)Te^{-L_K}\le\delta/2$. Lemma 10 proves privacy, independently of the baseline's privacy or utility.

For utility take a best–worst pair, oriented so its prospective iid summands have mean $D/K$. Their variance is at most $2/K$, and after centering they are bounded by two. If
\[
n\ge n_0=\lceil64KL_K/D^2\rceil,
\]
then the square-root and constant parts of $b_n$ are each at most $nD/(4K)$, using $D\le1$. No crossing by $n$ therefore implies a downward deviation at least $nD/(2K)$ for this pair. Bernstein with $b=2$ gives
\[
\Pr(N>n)\le e^{-nD^2/(20K)}\qquad(n_0\le n < T).
\]
The tail-sum estimate used for (17) proves (33). Each exploration round has conditional expected regret at most $D$, proving the first term of (34). Conditional on its stopping time and all prior observations, the fresh baseline sees the same stationary arm laws and fresh independent rewards. Its conditional guarantee is $B(T-N,K)$; this justifies the second term without conditioning a private mechanism.

If the baseline has the stated square-root guarantee, its term is at most $C\sqrt{KT}$. The exploration term is at most
\[
\min\{TD,\ K(64L_K+20)/D+2D\}
\le\sqrt{TK(64L_K+20)}+2.
\]
This proves (35). $\square$

MOSS provides a concrete nonprivate choice with $C=25$ in the distribution-free theorem of Audibert and Bubeck [AuB10, Theorem 24, equation (23)]; for horizons shorter than the arm count, a trivial policy satisfies the same loose bound. That classical constant is not improved here. Theorem 11 gives a general-$K$ upper bound, not a matching joint lower bound in $K,T,\delta$.

## 8. Directed reward pairs determine local privacy amplification

This section concerns privacy transfer for arbitrary causal policies, independently of their regret. Fix $T\ge2$ and put $h=T-1$. Let fixed tables $d,e$ differ only at an influential row $j\le h$. Define
\[
\mathscr E_j(d,e)=\{(d_j(a),e_j(a)):d_j(a)\ne e_j(a),\ a\in\mathcal A\},
\quad\ell=|\mathscr E_j(d,e)|,
\]
\[
N=\prod_{\substack{t\le h\\t\ne j}}|\operatorname{im}(d_t)|,
\qquad C(d,e)=\ell N.
\tag{37}
\]
The empty product equals one. If no influential row differs, set $C(d,e)=0$. All these cardinalities are finite even on an infinite reward space. Let $E_{d,e}(\lambda,\delta)$ be the supremum of $H_\lambda(M_d,M_e)$ over all policies with neighboring-stream View bound $(\lambda,\delta)$.

**Theorem 12 (exact local law for prescribed tables).** For every $\lambda\ge1$ and $\delta\ge0$,
\[
E_{d,e}(\lambda,\delta)\le\min\{1,C(d,e)\delta\}.
\tag{38}
\]
If $\lambda>1$ and $C(d,e)>0$, put
\[
b_\lambda=\frac{\lambda(\lambda-1)}{\lambda^2+\lambda+1}.
\]
Then
\[
E_{d,e}(\lambda,\delta)=C(d,e)\delta
\quad\text{for }0\le\delta\le b_\lambda/C(d,e).
\tag{39}
\]
An attaining causal policy has reward-independent first $h$ actions and protects every ordered pair of fixed streams, not just neighbors. Its forward Table defect is $C(d,e)\delta$ and its reverse defect at the same factor is zero. The specified tables are fixed in advance. The displayed interval is sufficient, not asserted maximal.

**Proof of the upper bound.** Partition transcripts by the vector of rewards from the unchanged influential rows; there are at most $N$ vectors. Refine each group by the directed pair $(d_j(a_j),e_j(a_j))$. A loop pair contributes no positive defect. For each of the at most $\ell$ other pairs, insert its two values into the same unchanged reward vector to obtain neighboring fixed streams. On every transcript in this group, the two Table masses equal those View masses by the causal path identity. The positive-part sum restricted to the group is at most the full View divergence $\delta$. Sum over $\ell N$ groups and use normalization to cap the result by one. No group is normalized into a conditional law. $\square$

**Proof of attainment.** Define
\[
s=\frac1{\lambda^2+\lambda+1},\quad c=\lambda s,
\quad u=c+\xi,
\quad0\le\xi\le b_\lambda.
\tag{40}
\]
Then $s\le c\le u\le\lambda^2s < 1$. For Bernoulli terminal channels, every ordered pair among parameters $s,c,u$ is pure $\lambda$-private except the direction $u$ to $s$, whose exact defect is $\xi$. Indeed, the success-atom inequalities follow from $c=\lambda s$ and $u\le\lambda c$, while the strongest reverse failure-atom inequality follows from
\[
1-s=\lambda(1-\lambda^2s).
\tag{41}
\]
For $p\ge q$, the only potentially positive success direction is $p-\lambda q$, and the only potentially positive reverse direction is $1-q-\lambda(1-p)$. This verifies all six ordered comparisons, including $\xi=0$ and $\xi=b_\lambda$.

At each unchanged row choose one representative action for every distinct common reward value and sample it uniformly. At row $j$, choose one representative action for each distinct nonloop directed pair, uniformly. All these first $h$ action choices are independent of each other and of rewards. Let $G$ mean that every unchanged-row received reward equals the common table value assigned to its representative action. If the sensitive representative labels edge $y\to z$, use terminal success parameter $u$ when $G$ holds and $r_j=y$, parameter $s$ when $G$ holds and $r_j=z$, and parameter $c$ otherwise. Encode the terminal bit using two designated actions. Complete zero-probability histories by the same baseline parameter. These kernels are causal; equality tests on finitely many real reward values are Borel measurable.

For a fixed reward stream, at most one of the $N$ unchanged-row action patterns satisfies $G$. If two streams activate the same pattern, a positive $\lambda$-defect is possible only at the unique sensitive representative matching the ordered reward pair. Its probability is $1/(\ell N)$ and its conditional defect is $\xi$. If two streams activate different patterns, every changed channel comparison is between the baseline $c$ and an active parameter $s$ or $u$, hence is pure $\lambda$ by (40)–(41). The same holds if one or both streams activate no pattern. Thus the maximum all-stream defect is exactly $\xi/(\ell N)$, attained by a pair differing at row $j$.

Under $d,e$, every unchanged-row pattern satisfies the tests. The sensitive received symbol is always the directed edge's source under $d$ and target under $e$. The two terminal parameters are respectively $u$ and $s$ at every action prefix. Their forward defect is $\xi$ and reverse defect zero. Set $\xi=C(d,e)\delta$ to prove (39). This argument works for any specified sensitive position, including before later tests. $\square$

**Corollary 13 (all finite alphabets).** If $|\mathcal R|=q\ge2$, set
\[
m=\min(K,q),\quad\ell_*=\min\{K,q(q-1)\},\quad N_*=m^{T-2}.
\tag{42}
\]
The universal same-factor envelope obeys $\mathcal E_q\le\min(1,\ell_*N_*\delta)$ for all budgets. For $\lambda>1$,
\[
\mathcal E_q(K,T,\lambda,\delta)=\ell_*N_*\delta
\quad\text{when }0\le\delta\le b_\lambda/(\ell_*N_*).
\tag{43}
\]
In particular, (12) is its exact right derivative at zero.

**Proof.** There are at most $K$ realized directed pairs and at most $q(q-1)$ distinct nonloop pairs. Each unchanged row has at most $m$ distinct rewards, proving the upper bound by (38). Conversely, assign $\ell_*$ distinct directed pairs to different sensitive actions and use $m$ different rewards on $m$ actions in every other influential row. Apply Theorem 12 to this initially fixed table pair. $\square$

When $K\ge q(q-1)$, the local coefficient is $q(q-1)q^{T-2}$ and no longer increases with $K$. It counts directed alternatives at the changed row, not merely reward symbols. For binary rewards it gives $2^{T-1}$, while the $T=2$, $\lambda=1$ binary envelope has slope one. To check the latter endpoint directly, let $w_a$ be the reward-independent first-action law and let $K_{a,r}$ be its terminal law after reward $r$. Then every neighboring table pair has TV at most $\sum_a w_a\operatorname{TV}(K_{a,0},K_{a,1})=\operatorname{TV}(V_0,V_1)\le\delta$, because reversing the reward direction on an action fiber does not change TV. A deterministic first action and terminal Bernoulli parameters $0$ and $\delta$ attain $\delta$ for $0\le\delta\le1$. This endpoint comparison illustrates why positivity of $\lambda-1$ matters. We do not infer the finite-budget frontier at $\lambda=1$ beyond this example, or at budgets beyond (43), from the local construction.

## 9. Interpretation, verification scope, and open regimes

The main operational comparison keeps stationary stochastic bandit learning unchanged. View privacy constrains counterfactual fixed reward streams; on those streams, action–reward correlation is a rare false alarm. In an actual bandit, actions select reward distributions, so the same statistic carries a persistent mean. This allows a View-private learner to acquire useful data while a same-budget Table-private policy cannot distinguish the relevant potential-reward inputs rapidly enough. The product-law likelihood argument quantifies the remaining statistical cost of the View constraint and yields a matching rate in the polynomial-budget regime.

Several boundaries are material. The two-arm stochastic rate is proved for fixed $\beta>1$ with $\delta_T=T^{-\beta}$, not for all sequences approaching the transition $T\delta_T\asymp1$. The result is a horizon-indexed family, not an anytime construction with a shrinking prefix budget. Positive-epsilon robustness concerns $\varepsilon_T=O(1/T)$, not fixed positive epsilon. The general-$K$ construction is an upper bound; no sharp joint dependence on $K,T,\delta$ is claimed. The exact Table formula concerns the known two-environment deterministic task, while the View formula is determined only up to the explicit constant-width interval (10). The conversion theorem is local in additive error at each fixed $\lambda>1$; it is not the entire finite-alphabet phase diagram.

The derivations are written proofs. Finite rational checks of the directed-pair construction, the deterministic learners, and the likelihood identities are accompanying diagnostics, not proofs over all parameters or proof-assistant certificates. No external peer review or global-priority certification is asserted. The still-open regimes just listed are not counted as completed contributions.

## References

**[AB24]** Achraf Azize and Debabrota Basu. *Concentrated Differential Privacy for Bandits*. IEEE Conference on Secure and Trustworthy Machine Learning, 2024. DOI: [10.1109/SaTML59370.2024.00013](https://doi.org/10.1109/SaTML59370.2024.00013). Definitions, Proposition 1, and Appendix B checked in [arXiv:2309.00557v3](https://arxiv.org/html/2309.00557v3).

**[AWH+25]** Achraf Azize, Yulian Wu, Junya Honda, Francesco Orabona, Shinji Ito, and Debabrota Basu. *Optimal Regret of Bandits under Differential Privacy*. Advances in Neural Information Processing Systems 38, main conference, 2025. DOI: [10.52202/085713-3839](https://doi.org/10.52202/085713-3839). [Official proceedings](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a70522d112322111cbf19c69e927eaf2-Abstract-Conference.html). Definitions, Theorems 1–2, and pure-privacy discussion checked in the published full text.

**[AuB10]** Jean-Yves Audibert and Sébastien Bubeck. *Regret Bounds and Minimax Policies under Partial Monitoring*. Journal of Machine Learning Research 11(94):2785–2836, 2010. [Official article](https://jmlr.org/papers/v11/audibert10a.html). The MOSS distribution-free guarantee is Theorem 24, equation (23).

**[BGW26]** Mark Bun, Marco Gaboardi, and Connor Wagaman. *Separating Oblivious and Adaptive Differential Privacy under Continual Observation*. FORC 2026. DOI: [10.4230/LIPIcs.FORC.2026.22](https://doi.org/10.4230/LIPIcs.FORC.2026.22). Main results and Section 1.3 checked in [arXiv:2603.11029v1](https://arxiv.org/html/2603.11029v1) and the formal proceedings.

**[WZ24]** Siwei Wang and Jun Zhu. *Optimal Learning Policies for Differential Privacy in Multi-armed Bandits*. Journal of Machine Learning Research 25(314):1–52, 2024. [Official article and full text](https://www.jmlr.org/papers/v25/21-1267.html). Definitions 1 and 3 and the stated parameter regimes are distinguished from (1)–(3); no complete equivalence between the definitions is assumed.

**[D+22]** Sergey Denisov, H. Brendan McMahan, John Rush, Adam Smith, and Abhradeep Guha Thakurta. *Improved Differential Privacy for SGD via Optimal Private Linear Operators on Adaptive Streams*. NeurIPS 2022. DOI: [10.52202/068431-0428](https://doi.org/10.52202/068431-0428). [Official proceedings](https://proceedings.neurips.cc/paper_files/paper/2022/hash/271ec4d1a9ff5e6b81a6e21d38b1ba96-Abstract-Conference.html). The comparison concerns Proposition 2.1 and Theorem 2.1.

**[VZ23]** Salil Vadhan and Wanrong Zhang. *Concurrent Composition Theorems for Differential Privacy*. STOC 2023. DOI: [10.1145/3564246.3585241](https://doi.org/10.1145/3564246.3585241). [Author publication page](https://salil.seas.harvard.edu/publications/concurrent-composition-theorems-differential-privacy). The comparison concerns simulation of mechanisms already satisfying interactive privacy.

**[HSV26]** Monika Henzinger, Roodabeh Safavi, and Salil Vadhan. *Concurrent Composition for Differentially Private Continual Mechanisms*. Proceedings of the ACM on Management of Data 4(2), Article 99, PODS 2026. DOI: [10.1145/3801895](https://doi.org/10.1145/3801895). [Author publication page and published PDF](https://salil.seas.harvard.edu/publication/concurrent-composition-differentially-private-continual-mechanisms-0). The cited scope includes adaptive updates and approximate-private composition, not a bandit task-risk comparison.

**[H63]** Wassily Hoeffding. *Probability Inequalities for Sums of Bounded Random Variables*. Journal of the American Statistical Association 58(301):13–30, 1963. DOI: [10.1080/01621459.1963.10500830](https://doi.org/10.1080/01621459.1963.10500830). The bounded-sum inequality is used in Section 3; Bernstein's required form is derived in Section 7.
