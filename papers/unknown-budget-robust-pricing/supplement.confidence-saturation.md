# Confidence Saturation and Clean-Risk Tradeoffs in Corruption-Robust Pricing

29 November 2026

## Abstract

We study fixed-valuation pricing with binary feedback and an unknown hard budget of predictably marked corruption rounds. For every horizon $T\ge2$ and every $0<\delta\le1/4$, a uniform regret guarantee $AC+b$ with probability at least $1-\delta$ requires $b\ge c_A F(T,L)$, where $L=\log(1/\delta)$ and $F(T,L)=L\log(1+T/L)$. A previously established exact potential upper bound attains this scale with a fixed corruption coefficient. The new converse covers exponentially and super-exponentially small failure probabilities. An unrestricted-count masking inequality yields a finite-window truncated Laplace constraint. We then construct a policy that grants one leaf a single finite counter credit. In an explicit interior range, it achieves the necessary order of designated clean mean $L\log(T/b)$ while retaining the uniform reliability guarantee. A pathwise bounded cautious search extends this performance to every unknown clean valuation, up to the classical $\log\log T$ clean-learning baseline. The designated clean mean can vanish exactly when $b\ge T/2$. We give explicit conservative constants, distinguish necessary from sufficient parameter ranges, and make no claim about the exact transition at all linear additive budgets.

## 1. Introduction and contribution

Robust pricing algorithms must keep testing whether corrupted feedback has led them to an incorrect price interval. This testing has a cost even on an entirely clean sequence. A high-probability guarantee therefore raises a second question beyond its own regret bound: what clean expected performance can the *same policy* retain?

The answer depends jointly on the failure probability and on the allowed additive tolerance. A policy may know the horizon $T$, the failure probability $\delta$, and the tolerance $b$. It never knows the valuation or the corruption budget. Throughout, the decision to mark a round precedes its fresh price randomness. Marked reports may be chosen after the price is realized. This timing is essential for the upper construction and is preserved in every result.

The robust search framework, persistent counters and partial reductions follow Kalupahana et al. [1]. The geometric-window, same-seed and fixed-cardinality masking construction follows Castiglioni and Stradi [2]. Our new converse uses the full range of masking counts, a truncated Laplace constraint and window-dependent thresholds. The resulting lower bound closes the high-confidence range left beyond the earlier restricted-confidence converse. The saturated *upper* scale was already present in the earlier exact potential estimate [7]; extracting it is not a new algorithm.

The constructive contribution is one global counter-credit grant, optionally preceded by a pathwise bounded cautious initialization. An unbounded or repeatedly renewed credit would not have the same robustness guarantee. Cautious search itself is classical [6]. Here its deterministic duration is paid from the permitted robust tolerance, while its clean cost remains small; the guarded continuation can recover even if corrupted initialization returns a wrong leaf.

The general conflict between expected regret, exploration and tail risk is established in stochastic bandit theory [4,5]. The present statements concern a different finite-horizon model: noiseless threshold feedback with a hard, unknown marked-corruption budget. Gupta et al. [3] give broader contextual robustification results; their unknown-budget guarantee retains a confidence-dependent corruption factor. We do not claim a contextual or stochastic-bandit extension. The distinction is the explicit necessary and attainable joint law within the fixed-valuation model.

## 2. Results and proof guide

All logarithms without a base are natural. Write
\[
L=\log(1/\delta),\qquad L_+=\log(2/\delta),\qquad
F(T,\lambda)=\lambda\log(1+T/\lambda),\qquad H=F(T,L_+).
\]
For $0<\delta\le1/4$, $L\le L_+\le3L/2$.

| Result | Exact scope | Proof location |
|:--|:--|:--|
| Saturated additive necessity | Every fixed $A\ge0$; all $T\ge2$, $0<\delta\le1/4$; $b\ge F(T,L)/[4\kappa K(4K-1)]$ | Section 10 |
| Saturated sufficient bound, inherited | One unknown-budget policy has $\Pr\{R_T\le\min(T,35C+64H)\}\ge1-\delta$ | Section 4.4, (U0) |
| Single-credit guarantee | Credit at most $r$ in total; initial distance $P$; additive cost at most $11P+8r+2h_a(T)+L_++15$ | Section 4 |
| Designated clean tradeoff | At $b\ge200H$, an attaining policy has $\mu_0\le4L_+\log(1+8T/b)$; the lower range is explicit | Sections 5 and 9 |
| Uniform clean upper bound | At $400H\le b\le T$, the same policy has uniform reliability $35C+b$ and $\mu_{\mathrm{cl}}\le100L_+\log(1+T/b)+20\log(2+\log T)$ | Section 6 |
| Exact designated zero endpoint | $\mu_0=0$ is feasible precisely when $b\ge T/2$ | Section 11 |

Here $K=\max\{5,\lceil4A+5\rceil\}$ and $\kappa=1+\log(K-1)$ in the lower bounds. The sufficient construction has coefficient $35$, so the combined matching claim applies to fixed $A\ge35$, not every arbitrarily prescribed smaller coefficient. The explicit matching interior is
\[
400H\le b\le T/(4K^2).
\]
It may be empty for some finite parameter pairs. No result extrapolates the positive interior lower formula to the zero-cost endpoint $b=T/2$.

The upper proof has two accounting layers. A tree-distance inequality controls visits away from the true leaf. A finite-time exponential process controls how long an erroneous low leaf can survive despite one initial credit. A separate concave potential controls probes at the true leaf. The cautious-start proof then separates worst-path duration from clean loss. The converse instead couples two valuations through precommitted masks and converts each covered clean exploration pattern into a strict reliability failure.

The probabilities are quantified separately for each valuation and adversary. They do not assert that all counterfactual adversaries share one success event, nor that one policy works simultaneously for every requested confidence level.

## 3. Model, search policies, and the confidence scale

### 3.1. Pricing and predictable corruption

Fix an integer horizon \(T\ge2\) and a valuation \(v\in[0,1]\).
At round \(t\), the learner posts \(p_t\in[0,1]\). The true sale and the
actual regret are
\[
y_t=\mathbf 1\{p_t\le v\},
\qquad
R_T=\sum_{t=1}^T\bigl(v-p_ty_t\bigr).
\]
Every summand lies in \([0,1]\). The learner observes the reported sale bit;
it does not additionally observe an uncorrupted sale or revenue.

Before the fresh private randomization used to choose the current price, the
adversary selects a mark \(A_t\in\{0,1\}\), based on preceding history and the
current price distribution. If \(A_t=0\), the report must equal \(y_t\).
If \(A_t=1\), the report may be chosen after observing the realized price.
Every marked round counts, including a marked round whose report is truthful.
The global budget \(C\in\{0,\ldots,T\}\) is a fixed deterministic hard bound:
\[
\sum_{t=1}^T A_t\le C\qquad\text{almost surely}.
\]
The learner may know \(T\), a confidence parameter \(\delta\), and a requested
additive tolerance \(b\), but it does not know \(v\) or \(C\). One and the same
policy must satisfy its stated guarantee for every admissible budget,
valuation, and adversary. Adversarial private randomness is permitted, provided
that future learner coins cannot be anticipated.

The designated clean mean and the worst clean mean are, respectively,
\[
\mu_0=\mathbb E_{v=1/2,\,C=0}R_T,
\qquad
\mu_{\mathrm{cl}}=\sup_{v\in[0,1]}\mathbb E_{v,\,C=0}R_T.
\]
They are distinct criteria. An upper bound on \(\mu_0\) does not by itself
provide the same bound on \(\mu_{\mathrm{cl}}\).
The policies below use real-valued state variables and fresh Bernoulli coins.
Their finite-horizon prices, reports, states, and losses are measurable.
All arguments use finite conditional-expectation induction and bounded
finite-horizon quantities.

### 3.2. The guarded persistent-counter search

Set
\[
D=\left\lceil\log_2T\right\rceil,
\qquad
\varepsilon=2^{-D}.
\]
Use the complete dyadic tree of depth \(D\). Its nodes represent half-open
intervals \([l,u)\), except that an interval ending at \(1\) includes that
endpoint. Thus every valuation, including a dyadic endpoint and \(v=1\),
has a unique true leaf.

A macro step begins only if at least three physical rounds remain. At an
internal node, perform the following operations in order.

1. If \(l>0\), quote \(l\). A reported non-sale moves to the parent and ends
   the macro step. If \(l=0\), skip this guard.
2. If \(u<1\), quote \(u\). A reported sale moves to the parent and ends the
   macro step. If \(u=1\), skip this guard.
3. If the guards pass, quote \((l+u)/2\). A reported sale selects the right
   child; a reported non-sale selects the left child.

Skipped guards consume no physical round. The root has neither guard that
could require a nonexistent parent. A complete internal macro step uses at
most three prices.

Each ordinary leaf \([l,u)\), meaning a leaf with \(u<1\), has a persistent
counter \(s\ge0\). Fix \(a\ge8\). First quote \(l\). A reported non-sale
moves to the parent without changing the counter. Otherwise set
\[
z=s+1,\qquad
q=q(z)=\min\left\{\frac az,1\right\},\qquad
d=d(z)=\min\left\{z,\frac4q\right\},
\]
and replace the counter by \(z\). In the second physical round draw a fresh
Bernoulli\((q)\) coin \(I\), after that round's mark has been chosen.
If \(I=0\), quote \(l\); a reported non-sale moves to the parent, and either
report leaves the counter at \(z\). If \(I=1\), quote \(u\); a reported sale
moves to the parent and changes the counter to \(z-d\), while a reported
non-sale leaves the policy at the leaf with counter \(z\).
Other leaf counters remain unchanged. In particular, returning to an earlier
leaf does not reset its counter.

The rightmost leaf quotes only its lower endpoint. It moves to the parent
on a reported non-sale, and otherwise stays. It has no counter and no
upper-endpoint probe. When a macro step cannot be started, at most two
remaining rounds are filled with the specified fixed price, and their reports
are ignored. Their total regret is at most two.

The tree, guards, persistent counters, and partial-reduction mechanism use the
robust-pricing framework of Kalupahana et al. [1]. Our modifications concern
the initial state, one counter-credit grant, and a bounded initial search.
They do not change the marking model or the definition of actual regret.

### 3.3. A single credit grant

The credit parameter \(r\ge0\) is a policy parameter. It is granted to at most
one ordinary leaf, at its first initialization. Every other ordinary counter
starts at zero, and no later visit or restart receives another grant.

The **favoured-start policy** \(\mathsf F(a,r)\) starts at the depth-\(D\)
leaf containing \(v_0=1/2\). If this leaf is ordinary, initialize its counter
to \(r\). Fillers quote \(1/2\). For \(D\ge2\), the distinguished leaf is
\[
\left[\frac12,\frac12+2^{-D}\right).
\]
For \(D=1\), it is the rightmost leaf \([1/2,1]\), with no counter. At \(T=2\)
no macro step is started and both fillers quote \(1/2\).
The policy favours a fixed numerical valuation; no assumption is made that
the actual valuation equals it.

The **first-leaf policy** \(\mathsf G(a,r)\) starts at the root. On the first
arrival at any leaf, it spends its sole credit decision. If that leaf is
ordinary, its previously unused counter is set to \(r\). If it is rightmost,
no counter is credited. In either case no later grant is made.
Its fillers may quote zero.

The analysis also permits a fixed arbitrary initial leaf, with credit \(r\)
only at that leaf if it is ordinary. This version is used after the bounded
search in Section 6. A leaf start has initial distance at most \(2D\) from
the true leaf; a root start has initial distance exactly \(D\).

Granting \(r\) to every visited leaf is a different policy and is not covered
by the results below. The restriction to one grant ensures that total external
counter credit is at most \(r\), regardless of the number of corrupted visits.

### 3.4. Potential and confidence notation

Define
\[
h_a(x)=
\begin{cases}
x,&0\le x\le a,\\[2mm]
a+a\log(x/a),&x>a.
\end{cases}
\]
The function is increasing, nonnegative, continuously differentiable, and
concave, with
\[
h_a'(x)=\min\left\{1,\frac ax\right\}\qquad(x>0).
\]
It has right derivative \(1\) at zero. For \(s\ge0\),
\[
h_a(s+1)-h_a(s)\ge q(s+1).
\]
Every permitted counter reduction loses at most eight units of potential:
\[
h_a(z)-h_a\bigl(z-d(z)\bigr)\le8.
\]
Indeed, if \(z\le a\), then \(q=1\), \(d=\min\{z,4\}\le4\), and the
potential is \(1\)-Lipschitz. If \(z>a\), then \(d=4z/a\) and
\(z-d\ge z/2>0\). Since \(h_a'(u)\le a/u\) for all \(u>0\),
\[
\begin{aligned}
h_a(z)-h_a(z-d)
&\le a\log\frac{z}{z-d}\\
&=-a\log(1-4/a)
\le8.
\end{aligned}
\]
The last inequality follows from
\(-\log(1-x)\le2x\) for \(0\le x\le1/2\). This argument also covers a
reduction crossing the breakpoint \(a\).

For \(0<\delta<1\), write
\[
L_+=\log(2/\delta),
\qquad
a=8\max\{1,L_+\}.
\]
For the high-confidence range \(0<\delta\le1/4\), we have \(L_+>2\) and
\(a=8L_+\). Let
\[
F(T,\lambda)=\lambda\log(1+T/\lambda),
\qquad
H=F(T,L_+).
\]
The scale \(F(T,\lambda)\) interpolates between logarithmic confidence costs
and the pathwise upper limit \(T\).

## 4. Uniform bounds with one counter credit

### 4.1. Pathwise distance and regret accounting

Let \(P\) be the initial graph distance to the unique true leaf. Let \(S\)
count completed internal macro steps, \(C_s\) count those internal steps
containing at least one marked round, \(E\) count exits from the true leaf,
and \(F\) count exits from wrong leaves.

A clean internal step moves one edge toward the true leaf. If its interval
contains \(v\), both guards pass and the midpoint comparison chooses the
correct child. If the interval does not contain \(v\), a truthful endpoint
comparison returns to the parent. An attacked internal step moves along at
most one edge and can increase distance by at most one. Every wrong-leaf
exit decreases distance by one; every true-leaf exit increases it by one.
Since final distance is nonnegative,
\[
S+F\le P+2C_s+E.
\]
Write \(C_t\) for the number of marked physical rounds at the true leaf.
An exit from that leaf requires a false report, so \(E\le C_t\).
Because \(C_s\le S\), we also obtain
\[
F\le P+C_s+E\le P+C.
\]

A wrong ordinary leaf is **low** if its upper endpoint is at most \(v\),
and **high** if its lower endpoint exceeds \(v\). A wrong rightmost leaf is
high. Let \(B\) count low-leaf second rounds. Split
\[
F=F_1+F_2+F_h
\]
into low-leaf first-round exits, low-leaf second-round exits, and high-leaf
exits. Let \(C_\ell\) count marked low-leaf second rounds, and \(C_h\) count
marked high-leaf first rounds. Choose one marked physical round from each
of the \(C_s\) attacked internal steps. These chosen rounds and the three
categories counted by \(C_t,C_\ell,C_h\) are disjoint. Consequently,
\[
C_s+C_t+C_\ell+C_h\le C.
\tag{U1}
\]
This inequality does not require the categories to exhaust all marks.

Let \(U\) count true-leaf upper-endpoint probes. Internal steps lose at most
\(3S\). A low-leaf second round together with its preceding first round
loses at most two, and an immediate low first-round exit loses at most one.
At a high leaf, an unmarked first round immediately exits, while a marked
first round can be followed by at most one more price. Hence high-leaf loss
is at most \(F_h+2C_h\). All true-leaf lower-endpoint prices together lose
at most \(T\varepsilon\le1\), its upper probes lose at most \(U\), and
the final fillers lose at most two. Retaining two additional constant units,
\[
R_T\le3S+2B+F_1+F_h+2C_h+U+5.
\tag{U2}
\]
The credit grant changes neither a guard nor a movement rule, so these
inequalities apply to every allowed initialization.

### 4.2. A global tail bound for erroneous low-leaf occupation

**Lemma 4.1.** Suppose \(a\ge8\), the initial distance is \(P\), and total
external counter credit is at most \(r\). For
\[
N=\left\lceil4(P+2C+r+1)\right\rceil,
\]
the total number of low-leaf second rounds satisfies
\[
\Pr\{B\ge N\}\le e^{-a/8}.
\tag{U3}
\]
The threshold is used only in the proof; the policy does not know \(C\) or
the true initial distance \(P\).

**Proof.** Stop counting at the \(N\)-th low-leaf second round, or at the
physical horizon if it occurs first. At the \(n\)-th counted round,
\(n\le N\), the total low-leaf counter mass is at most \(n+r\).
This follows because each counted round contributes one unit before a
possible nonnegative reduction, and all external grants together contribute
at most \(r\). The statement holds if the credited leaf is not low, and if
the one grant is made after the process starts. Thus the incremented
counter \(z\) is at most \(N+r\), and the total actual reduction on any
subset of counted rounds is at most \(N+r\).

Call a counted round large and clean when it is unmarked and \(z\ge4\).
Let \(H_c\) count such rounds. A clean counted round with \(z<4\) has
\(q=1\) and must exit. Therefore, on \(\{B\ge N\}\),
\[
H_c\ge N-C-F\ge N-P-2C.
\tag{U4}
\]
If \(N+r< a\), all counted probes have \(q=1\). Every clean counted round
then exits, forcing \(N\le C+F\le P+2C\), a contradiction. The event has
probability zero in this case.

Assume \(N+r\ge a\). On a large clean round,
\[
qd=4,
\qquad
0< d\le\frac{4(N+r)}a.
\]
For \(z\le a\), this follows from \(d=4\); for \(z>a\), it follows from
\(d=4z/a\). Set \(W=4-dI\) on a large clean counted round and \(W=0\)
on other rounds. Given the history just before the fresh coin, the large-clean
status and \(q,d\) are known. For \(\theta\ge0\),
\[
\begin{aligned}
\mathbb E\!\left[e^{\theta W}\mid\mathcal H\right]
&=e^{4\theta}\bigl(1-q+qe^{-\theta d}\bigr)\\
&\le e^{4\theta}
 \left(1-\theta qd+\frac{\theta^2qd^2}{2}\right)\\
&\le e^{2\theta^2d}\\
&\le \exp\!\left(\frac{8\theta^2(N+r)}a\right).
\end{aligned}
\tag{U5}
\]
We used \(e^{-x}\le1-x+x^2/2\), \(qd=4\), and \(1+x\le e^x\).
The quadratic expression is nonnegative because it equals
\(1-q+q(1-\theta d+(\theta d)^2/2)\). Other counted rounds have \(W=0\)
and satisfy the same upper bound.

Let \(\mathcal L_t\le N\) be the stopped count in physical time, and let
\(M_t\) be the sum of the corresponding \(W\)'s. Put
\[
\gamma=\frac{8\theta^2(N+r)}a.
\]
The process
\[
\exp\bigl(\theta M_t-\gamma\mathcal L_t\bigr)
\]
is a nonnegative supermartingale by finite conditional-expectation induction.
On uncounted rounds it is unchanged. The filtration includes the intermediate
stage at which the adversary has chosen the current mark but the learner has
not yet drawn its coin. Consequently,
\[
\mathbb E e^{\theta M_T}
\le \exp\!\left(\frac{8\theta^2(N+r)N}a\right)
\le \exp\!\left(\frac{8\theta^2(N+r)^2}a\right).
\tag{U6}
\]
No conditioning on the future occurrence of another counted round and no
unbounded stopping argument is used.

Let \(X\) be the actual reduction on the large clean counted rounds.
Since \(X\le N+r\), equation (U4) gives, on \(\{B\ge N\}\),
\[
\begin{aligned}
M_T=4H_c-X
&\ge3N-4(P+2C)-r\\
&\ge2(N+r).
\end{aligned}
\tag{U7}
\]
The last step follows from
\(N\ge4(P+2C+r+1)\ge4(P+2C)+3r\). Markov's inequality and (U6), with
\(\theta=a/[8(N+r)]\), yield
\[
\begin{aligned}
\Pr\{B\ge N\}
&\le
\exp\!\left(-2\theta(N+r)
 +\frac{8\theta^2(N+r)^2}a\right)\\
&=e^{-a/8}.
\end{aligned}
\]
Predictable randomized attack schedules satisfy the same conditional bounds,
so the proof includes them. \(\square\)

### 4.3. True-leaf probe concentration

The potential estimates of Section 3.4 are
\[
h_a(s+1)-h_a(s)\ge q(s+1),
\qquad
h_a(z)-h_a(z-d(z))\le8.
\tag{U8}
\]
If the true leaf is credited, that grant occurs before any probe increment
at that leaf. Let \(r_*\in\{0,r\}\) be its credit. A reported sale at its
upper endpoint requires a marked round. If \(Q\) is the sum of conditional
upper-probe probabilities over true-leaf second rounds, telescoping (U8)
therefore gives the pathwise bound
\[
\begin{aligned}
Q
&\le h_a(r_*+T)-h_a(r_*)+8C_t\\
&\le h_a(T)+8C_t.
\end{aligned}
\tag{U9}
\]
The second inequality uses concavity and \(h_a(0)=0\). The final counter
cannot exceed its initial credit plus its number of unit increments.
If the true leaf is rightmost, set \(Q=U=0\).

For a true-leaf probe, its indicator \(I\), conditional on pre-coin history,
has mean \(q\), and
\[
\begin{aligned}
\mathbb E\!\left[e^{I-2q}\mid\mathcal H\right]
&=e^{-2q}\bigl(1+(e-1)q\bigr)\\
&\le e^{(e-3)q}\le1.
\end{aligned}
\]
Multiplying these factors in finite physical time, with factor one on other
rounds, gives \(\mathbb E e^{U-2Q}\le1\). For every \(\lambda>0\),
\[
\Pr\{U>2Q+\lambda\}\le e^{-\lambda}.
\tag{U10}
\]
With \(\lambda=L_+\) and \(a=8\max\{1,L_+\}\), the failure probabilities
in (U3) and (U10) are each at most \(\delta/2\).

### 4.4. Uniform high-probability and expectation guarantees

**Theorem 4.2.** Let \(T\ge2\), \(r\ge0\), \(0<\delta<1\), and
\(a=8\max\{1,\log(2/\delta)\}\). For either single-credit policy, or for
a fixed arbitrary-leaf start with one credit, one has
\[
\Pr\!\left\{
R_T\le35C+11P+8r+2h_a(T)+L_++15
\right\}\ge1-\delta.
\tag{U11}
\]
Here \(P=D\) for \(\mathsf G\), and \(P\le2D\) for a leaf start.
If \(r\) is an integer, the constant \(15\) may be replaced by \(13\).

**Proof.** On the joint success event from Lemma 4.1 and (U10),
\[
2B<2N\le8P+16C+8r+10.
\]
Substituting the distance inequality and (U9)--(U10) into (U2) gives
\[
\begin{aligned}
R_T
&\le11P+16C+8r+2h_a(T)+L_++15\\
&\quad
 +6C_s+19C_t+2C_h-3F+F_1+F_h.
\end{aligned}
\]
Since \(F=F_1+F_2+F_h\), the exit term is nonpositive.
Equation (U1) bounds the last three positive attack terms by \(19C\).
This proves (U11). When \(r\) is an integer,
\(4(P+2C+r+1)\) is integral and the two units of ceiling slack disappear.
\(\square\)

For \(0<\delta\le1/4\), the convenient consequences are
\[
\begin{aligned}
\mathsf F:\quad&
\Pr\{R_T\le35C+8r+100H\}\ge1-\delta,\\
\mathsf G:\quad&
\Pr\{R_T\le35C+8r+68H\}\ge1-\delta.
\end{aligned}
\tag{U12}
\]
The first also holds for an arbitrary initial leaf. To check the constants,
write \(x=T/L_+\). If \(x\le8\), concavity gives
\[
\log(1+x)\ge\frac{x}{8}\log9\ge\frac{x}{8},
\]
so \(h_{8L_+}(T)=T\le8H\). If \(x>8\), then
\[
h_{8L_+}(T)
=8L_+\bigl(1+\log(x/8)\bigr)
\le8L_+\log x\le8H.
\]
The function \(\lambda\mapsto F(T,\lambda)\) is increasing, as its derivative
is \(\log(1+u)-u/(1+u)>0\), where \(u=T/\lambda>0\).
Thus \(H\ge\log(1+T)>1\), and \(D\le3H\).
When \(L_+\le T\), also \(L_+\le2H\). The non-credit terms of (U11)
are then at most \(99H\) for a leaf start and \(66H\) for a root start,
which are bounded by the constants in (U12). When \(L_+>T\), the
pathwise inequality \(R_T\le T\le2H\) suffices.

The same reasoning with \(r=0\), a root start, and the integer-credit
constant \(13\) recovers the saturated upper bound
\[
\Pr\!\left\{
R_T\le\min\{T,35C+64H\}
\right\}\ge1-\delta.
\tag{U0}
\]
Indeed, if \(L_+\le T\), the additive part is at most
\((33+16+2+13)H=64H\); if \(L_+>T\), use \(R_T\le T\).
This is a consequence of the zero-credit potential bound, rather than a
separate algorithmic mechanism.

**Theorem 4.3.** For every \(a\ge8\), each allowed single-credit policy also
satisfies
\[
\mathbb ER_T
\le11C+3P+h_a(T)+\frac23r+5.
\tag{U13}
\]

**Proof.** On a clean low-leaf second round, the net counter change and exit
indicator are \(\Delta=1-dI\) and \(\xi=I\). Conditional on its pre-coin
history,
\[
3+\mathbb E\Delta-3\mathbb E\xi=4-qd-3q\le0.
\]
For \(z<4\), the right side equals \(1-z\le0\); for \(z\ge4\), it equals
\(-3q\le0\). On a marked second round, \(\Delta\le1\) and \(\xi\ge0\),
so the same expression is at most four. Sum over finite physical time.
Initial and injected low-leaf credit totals at most \(r\), while final
counter mass is nonnegative. Hence
\[
3\mathbb EB\le3\mathbb EF_2+4\mathbb EC_\ell+r.
\]
Conditional expectation gives
\[
\mathbb EU=\mathbb EQ\le h_a(T)+8\mathbb EC_t.
\]
Substituting these inequalities and the distance bound into (U2) leaves
positive attack terms
\[
6\mathbb EC_s+11\mathbb EC_t+\frac83\mathbb EC_\ell
 +2\mathbb EC_h\le11C
\]
and exit terms
\[
-2\mathbb EF_1-\mathbb EF_2-2\mathbb EF_h\le0.
\]
The remaining terms give (U13). \(\square\)

The credit is explicit in (U13). An arbitrary-instance expectation guarantee
with an additive term independent of \(r\) is not asserted.

## 5. Clean means and a first joint risk bound

### 5.1. Exact designated-instance mean

**Theorem 5.1.** For \(\mathsf F(a,r)\), let \(v=1/2\) and assume no marked
rounds. If \(T\ge3\), put \(n=\lfloor(T-1)/2\rfloor\). Then
\[
\begin{aligned}
\mathbb ER_T
&=\frac12\sum_{j=1}^{n}
 \min\left\{1,\frac{a}{r+j}\right\}\\
&\le\frac12\bigl[h_a(r+n)-h_a(r)\bigr].
\end{aligned}
\tag{U14}
\]
For \(r>0\),
\[
\mathbb ER_T
\le\frac a2\log(1+n/r)
\le\frac a2\log\!\left(1+\frac{T}{2r}\right).
\tag{U15}
\]
At \(T=2\), the clean regret is zero.

**Proof.** For \(T\ge3\), one has \(D\ge2\). The initial leaf is ordinary,
with lower endpoint \(1/2\) and upper endpoint strictly above \(1/2\).
Its lower price sells with zero loss. Its upper price does not sell and
loses exactly \(1/2\). Honest reports cause neither exit nor decrement.
The counter at the \(j\)-th probe decision is therefore \(r+j\).
Each complete leaf step uses two rounds; the rule requiring three available
rounds before a step gives exactly \(n=\lfloor(T-1)/2\rfloor\) such steps.
Remaining fillers quote \(1/2\) and have zero loss. This proves the identity.
Because \(h_a'\) is nonincreasing, its right-endpoint Riemann sum is bounded
by its integral, giving (U14). Finally \(h_a'(x)\le a/x\) for \(x>0\);
integrating from \(r\) to \(r+n\) proves (U15). The \(T=2\) case consists
only of its two zero-loss fillers. \(\square\)

### 5.2. A uniform clean bound for the root-start policy

For \(\mathsf G(a,r)\), a clean search follows the true path and reaches the
true leaf after at most \(D\) internal steps, losing at most \(3D\).
If that leaf is ordinary, it receives the sole credit, then never exits
or decrements. All lower-endpoint prices together lose at most
\(T\varepsilon\le1\). The expected number of upper probes is at most
\(h_a(r+T)-h_a(r)\), and each costs at most one. Fillers cost at most two.
If the true leaf is rightmost, there are no upper probes. It follows that
\[
\begin{aligned}
\mu_{\mathrm{cl}}
&\le3D+3+h_a(r+T)-h_a(r)\\
&\le3D+3+a\log(1+T/r),\qquad r>0.
\end{aligned}
\tag{U16}
\]
If the horizon ends before a leaf is reached, there are still at most \(D\)
clean internal moves and at most two fillers, so the same bound applies.

### 5.3. Designated-instance reliability tradeoff

**Corollary 5.2.** Let \(0<\delta\le1/4\), \(L_+=\log(2/\delta)\), and
\(H=F(T,L_+)\). For every \(b\ge200H\), the policy
\(\mathsf F(8L_+,b/16)\) satisfies, for every admissible valuation and attack,
\[
\Pr\{R_T\le35C+b\}\ge1-\delta,
\]
and on the designated clean instance,
\[
\mu_0\le4L_+\log(1+8T/b).
\tag{U17}
\]

**Proof.** With \(r=b/16\), the credit charge in (U12) is \(8r=b/2\),
while \(100H\le b/2\). This gives reliability. Equation (U15) with
\(a=8L_+\) gives the clean mean. \(\square\)

Both inequalities concern the same policy. If \(b\) is at most a fixed
fraction of \(T\), its logarithmic mean term is comparable to
\(L_+\log(T/b)\). The condition \(b\ge200H\) is explicit; no assertion of
optimal constants at \(b=\Theta(H)\) is made.

### 5.4. A uniform-clean corollary before the bounded-start refinement

For \(b\ge136H\), choose \(\mathsf G(8L_+,b/16)\). Equations (U12) and
(U16) give
\[
\begin{gathered}
\Pr\{R_T\le35C+b\}\ge1-\delta,\\
\mu_{\mathrm{cl}}
\le3D+3+8L_+\log(1+16T/b).
\end{gathered}
\tag{U18}
\]
If additionally \(\delta\le1/T\) and \(b\le T\), then \(L_+\ge\log T\)
and \(L_+>2\). Since \(D\le2\log T+1\),
\[
3D+3\le6L_++6\le9L_+.
\]
Also \(\log(1+16T/b)\ge\log17>9/4\). Hence
\[
\mu_{\mathrm{cl}}\le12L_+\log(1+16T/b).
\tag{U19}
\]
Outside these additional conditions, equation (U18) is the applicable
corollary. Section 6 removes its extra logarithmic search cost by a different
initialization, throughout a larger explicit confidence range.

## 6. Bounded cautious search and uniform clean risk

### 6.1. An exact dyadic cautious search

Cautious search and its small clean regret are classical in fixed-valuation
pricing; see Kleinberg and Leighton [6]. We use a dyadic version with a
deterministic upper bound on its duration for every report sequence. That
duration is needed when the search itself is corrupted.

For the nominal horizon \(T\), define
\[
w_j=2^{-2^j},\qquad
x_j=w_j^{-1}=2^{2^j},\qquad
J=\min\{j\ge0:x_j\ge\sqrt T\}.
\]
Then \(w_J\le T^{-1/2}\) and \(2^J\le D\). For \(J=0\) the latter is
immediate. For \(J>0\), minimality gives
\[
2^{J-1}<\frac12\log_2T,
\]
so \(2^J<\log_2T\le D\). Thus
\[
\frac{w_J}{\varepsilon}=2^{D-2^J}
\]
is a positive integer.

Initialize by quoting \(1/2\). A reported non-sale gives a putative interval
\([0,1/2)\); a reported sale gives \([1/2,1]\). Its width is \(w_0=1/2\).
The word putative allows this interval to be wrong under corrupted reports.

At intermediate phase \(j< J\), the current interval has width \(w_j\).
Starting from its lower endpoint \(l\), quote
\[
l+w_j^2,\quad l+2w_j^2,\quad\ldots,\quad
l+x_jw_j^2=u.
\]
At the first reported non-sale, say at \(l+kw_j^2\), replace the interval
by
\[
\bigl[l+(k-1)w_j^2,\ l+kw_j^2\bigr),
\]
whose width is \(w_{j+1}=w_j^2\).
If every quote through \(u\) is reported as a sale, terminate the search and
return the depth-\(D\) leaf containing the putative point \(u\), with \(u=1\)
mapped to the rightmost leaf.

If phase \(J\) is reached, its endpoints are multiples of \(\varepsilon\).
Quote
\[
l+\varepsilon,\quad l+2\varepsilon,\quad\ldots,\quad
l+m\varepsilon=u,
\qquad
m=\frac{w_J}{\varepsilon}=2^{D-2^J}.
\]
At the first reported non-sale, return the standard dyadic leaf between that
price and the preceding grid point. If all are reported as sales, return
the leaf containing \(u\), again using the rightmost convention at \(1\).

This routine queries only legal prices and returns a legal leaf even under
inconsistent reports. It is used in the full policy only in the parameter
range where the duration bound below fits within the physical horizon.

### 6.2. Duration, endpoints, and clean loss

**Lemma 6.1.** On every report sequence, the cautious search uses \(\tau\)
rounds satisfying
\[
\begin{aligned}
\tau
&\le1+\sum_{j=0}^{J-1}x_j+2^{D-2^J}\\
&<1+4\sqrt T\le5\sqrt T.
\end{aligned}
\tag{W1}
\]
With no marked rounds, its returned leaf contains \(v\), and
\[
R_{\mathrm{warm}}\le2J+4.
\tag{W2}
\]

**Proof of the duration bound.** For \(j< J\), one has \(x_j<\sqrt T\),
and \(x_{j+1}=x_j^2\ge2x_j\), because \(x_j\ge2\).
The sum preceding \(J\) is therefore less than \(2\sqrt T\), including the
empty case \(J=0\). The final phase uses at most
\[
2^{D-2^J}=2^Dw_J\le2T/\sqrt T=2\sqrt T
\]
rounds. Adding the initial comparison proves (W1), independently of the
reports.

**Proof of clean correctness.** The initial comparison gives the correct
bracket. Within each phase, a sale implies that its quoted price is at most
\(v\), and the first non-sale implies a price strictly above \(v\).
The resulting half-open bracket therefore contains \(v\).
On a clean path an entire phase can accept through its upper endpoint only
when that endpoint is the included endpoint \(1\) and \(v=1\): every other
upper endpoint was earlier rejected or is the rejected initial value \(1/2\).
The early return is consequently also correct. This proves the bracket
invariant and treats exact dyadic endpoints.

**Proof of the loss bound.** The initial quote loses at most \(1/2\).
In an intermediate phase, write \(d=w_j^2\) and \(m=1/w_j\), an integer.
If the first rejection occurs at position \(k\le m\), the preceding sales
have total loss at most
\[
d\sum_{i=1}^{k-1}(k-i)
=\frac{dk(k-1)}2
\le\frac{dm(m-1)}2
\le\frac12.
\]
The rejected quote loses at most one. Thus the phase loses at most two.
If the clean phase accepts its entire upper endpoint, then \(v=u=1\);
the same sales bound applies without the rejection cost.

In the final phase, \(d=\varepsilon\) and \(m=w_J/\varepsilon\).
The preceding sales lose at most
\[
\frac{\varepsilon m^2}{2}
=\frac{w_J^2}{2\varepsilon}\le1,
\]
because \(w_J^2\le1/T\) and \(\varepsilon\ge1/(2T)\).
A possible rejection adds at most one. Combining the initial quote, at most
\(J\) intermediate phases, and the final phase gives the conservative bound
\(2J+4\). Early termination only removes nonnegative phase allowances.
\(\square\)

### 6.3. Robust continuation after the search

After the cautious search returns a leaf, start the guarded persistent-counter
policy there and give that one ordinary leaf credit \(r\); if it is
rightmost, give no counter credit. No later leaf receives a grant. Keep
the original depth \(D\), and use zero-price fillers.

The estimates in Section 4 require only initial distance at most \(2D\),
total external credit at most \(r\), the same guard rules, predictable marks,
and at most \(T\) remaining physical rounds. They therefore hold for any
selected leaf, including an erroneous one.

For clarity, \(C\) continues to denote the fixed global hard budget.
Conditional on a complete warm-search history \(h\) of positive probability,
including the marks already selected, the number \(c(h)\) of consumed marks
is deterministic. Future marks have hard bound \(C-c(h)\), and in particular
hard bound \(C\). We apply Theorem 4.2 with this last deterministic bound.
Thus, for \(0<\delta\le1/4\),
\[
\Pr\!\left\{
R_{\mathrm{after}}\le35C+8r+100H
\ \middle|\ h
\right\}\ge1-\delta.
\tag{W3}
\]
No future realized random attack count is substituted for a deterministic
budget in this conditional statement.

There are only finitely many complete warm-search histories: its reports and
marks are binary, its prices are prescribed by preceding reports, and its
duration is bounded. Future fresh learner coins retain the required
conditional distribution. Conditioning on these histories and summing gives
\[
\Pr\!\left\{
R_T\le35C+8r+100H+5\sqrt T
\right\}\ge1-\delta.
\tag{W4}
\]
The actual warm-search loss is at most its duration on every path, including
when its reported interval is false. Using \(T\) in the subsequent potential
bound is valid because at most \(T\) rounds remain; the leaf approximation
charge is still at most \(T\varepsilon\le1\).

On a clean run the returned leaf is true. Its lower-endpoint prices lose
at most one in total, its upper probes have expected count at most
\[
h_a(r+T)-h_a(r)\le a\log(1+T/r)\qquad(r>0),
\]
and its fillers lose at most two. For \(a=8L_+\),
\[
\mu_{\mathrm{cl}}
\le2J+7+8L_+\log(1+T/r).
\tag{W5}
\]
The clean path never exits its returned leaf, so the credited counter has
no reductions.

### 6.4. A uniform-clean bound over the confidence range

**Theorem 6.2.** Let \(T\ge2\), \(0<\delta\le1/4\),
\(L_+=\log(2/\delta)\), and \(H=F(T,L_+)\). For every real \(b\) such that
\[
400H\le b\le T,
\tag{W6}
\]
there is one policy, knowing \(T,\delta,b\) but not \(C\), for which
\[
\Pr\{R_T\le35C+b\}\ge1-\delta
\tag{W7}
\]
for every valuation and predictable hard-budget adversary, while
\[
\boxed{
\mu_{\mathrm{cl}}
\le100L_+\log(1+T/b)+20\log(2+\log T).
}
\tag{W8}
\]
The constants are not optimized. If (W6) is empty, the theorem makes no
claim for that pair \(T,\delta\).

**Construction and reliability.** Set \(r=b/32\) and \(a=8L_+\).
If \(b<64\sqrt T\), use the first-leaf policy \(\mathsf G(a,r)\).
Its additive term in (U12) is at most
\[
8r+68H\le\frac b4+\frac{68}{400}b< b.
\]
If \(b\ge64\sqrt T\), use the cautious search and then the single-credit
continuation. Since \(b\le T\), this branch implies \(T\ge4096\), so
\(5\sqrt T\le T\) and the full cautious search fits in the horizon.
The additive term in (W4) is at most
\[
8r+100H+5\sqrt T
\le\frac b4+\frac b4+\frac{5b}{64}< b.
\]
Both branches give (W7) with the same corruption coefficient \(35\).
No confidence allocation is needed for the warm search, whose duration bound
is deterministic.

**Clean risk when \(b<64\sqrt T\).** Put
\[
y=\log(1+T/b).
\]
The assumption \(b\le T\) gives \(y\ge\log2\). The branch condition implies
\[
\log T\le2y+2\log64.
\]
Equation (U16) bounds the clean risk by
\[
3D+3+8L_+\log(1+32T/b).
\]
Using \(D\le\log T/\log2+1\),
\[
\begin{aligned}
3D+3
&\le\frac6{\log2}y+42\\
&\le\frac{48}{\log2}y
<96y
\le48L_+y.
\end{aligned}
\]
Here \(\log2>1/2\) and \(L_+>2\).
Moreover,
\[
\log(1+32T/b)\le\log32+y\le6y,
\]
so the probe term is at most \(48L_+y\). The total is bounded by
\(96L_+y\), and hence by the right side of (W8).

**Clean risk when \(b\ge64\sqrt T\).** Equation (W5) and the same logarithm
comparison give
\[
\mu_{\mathrm{cl}}\le2J+7+48L_+y.
\]
For \(T\ge4096\), the definition of \(J\) yields
\[
J\le1+\log_2(\log_2T).
\]
To bound the remainder, write \(z=\log T>\!8\).
Since \(1/2<\log2<1\),
\[
\begin{aligned}
2J+7
&\le9+\frac2{\log2}\bigl(\log z-\log\log2\bigr)\\
&\le13+4\log z\\
&<11\log z
\le20\log(z+2).
\end{aligned}
\]
The strict inequality uses \(\log z>2\). Substituting \(z=\log T\)
proves (W8). \(\square\)

### 6.5. Range of the construction

The bounded cautious search reduces the clean search cost while charging
its worst possible duration to the permitted reliability tolerance \(b\).
The single credit then makes subsequent clean exploration logarithmic in
\(1+T/b\), with a robust cost linear in the granted credit.

The theorem is an explicit upper bound throughout (W6). Matching lower
bounds require their own stated ranges; the construction alone does not
identify optimal constants when \(b=\Theta(H)\), or an exact boundary as
\(b\) approaches \(T\). The favoured-instance guarantee (U17), the root-start
corollaries (U18)--(U19), and the uniform-clean guarantee (W8) retain their
different quantifiers. Every result here uses the predictable marking model
of Section 3.1 and makes no assertion about choosing whether to attack only
after observing the realized price.

## 7. Two-environment formulation of the converse

The horizon is an integer $T\ge2$. The policy may know $T$ and
$0<\delta\le1/4$, but does not know the valuation or the corruption budget.
It may use an arbitrary measurable random seed and arbitrary real prices in
$[0,1]$. Define

\[
L=\ln(1/\delta),\qquad F(T,L)=L\ln(1+T/L).
\]

Let the clean reference environment have valuation $v_0=1/2$. Write
$p_t^0(U)$ and $R_T^0(U)$ for its price and regret. The high environment has
valuation $v_1=1$. For a deterministic marked set
$J\subseteq\{1,\ldots,T\}$, it reports
$\mathbf1\{p_t\le1/2\}$ on marked rounds and its truthful response on
unmarked rounds. Write $R_T^J$ for its actual regret. All these attacks are
fixed before interaction and therefore obey the original, predictable
marking model. Their budget is exactly $|J|$, including marked rounds whose
reports happen to be truthful.

The basic assumption is

\[
\forall J\subseteq[T],\qquad
\Pr\{R_T^J\le A|J|+b\}\ge1-\delta,                 \tag{H}
\]

where $A,b\ge0$. The clean-risk lower bounds need only (H), not a clean
high-probability assumption. The additive-frontier theorem additionally
uses the same policy's guarantee

\[
\Pr\{R_T^0\le b\}\ge1-\delta.                     \tag{C}
\]

Both (H) and (C) follow from a uniform $AC+b$ guarantee in the original
model. Set

\[
K=\max\{5,\lceil4A+5\rceil\},\qquad
\kappa=1+\ln(K-1).
\]

The chosen constants are intentionally explicit and conservative. No
constant is claimed optimal.

## 8. A masking lemma over the full count range

Fix a positive integer $s$ with $s\ge b$ and $Ks\le T$. Let
$I_s=\{s+1,\ldots,Ks\}$ and let

\[
N_s(U)=\#\{t\in I_s:p_t^0(U)>1/2\}.
\]

Independently of the seed, choose a uniformly random $s$-element subset
$M\subset I_s$. The attack set is $J=[s]\cup M$, of size $2s$.
For each fixed seed whose clean high-price set in this window has size
$n\le s$, its probability of being entirely covered by $M$ equals

\[
r_s(n)=\frac{\binom{s}{n}}{\binom{(K-1)s}{n}}
      =\prod_{i=0}^{n-1}\frac{s-i}{(K-1)s-i}.        \tag{L2.1}
\]

The empty product is one. For every integer $1\le n\le s$,

\[
\binom{s}{n}
 =\prod_{i=0}^{n-1}\frac{s-i}{n-i}
 \ge(s/n)^n,
\qquad
\binom{(K-1)s}{n}\le(e(K-1)s/n)^n.
\]

The second inequality follows from $n!\ge(n/e)^n$; for example,
$\sum_{j=1}^n\ln j\ge\int_1^n\ln x\,dx\ge n\ln n-n$.
Consequently,

\[
r_s(n)\ge e^{-\kappa n}\quad(0\le n\le s).       \tag{L2.2}
\]

This is valid up to the full masking budget $n=s$. The inherited
term-by-term proof used only $n\le s/2$.

On the covering event, the clean and attacked-high executions have the
same reports and prices through time $Ks$. This follows by induction for
every original seed: the prefix is masked, all clean high-price rounds in
the window are masked, and the two truthful answers agree at low prices.
Thus, for $n\le s$,

\[
R_T^J\ge\frac{(K-1)s-n}{2}
       \ge\frac{K-2}{2}s
       \ge(2A+3/2)s
       >2As+b.                                    \tag{L2.3}
\]

The final strict inequality uses $b\le s$ and $s>0$. Averaging (H) over
the finitely many fixed masks therefore gives the **exact masking
constraint**

\[
\mathbb E\!\left[r_s(N_s)\mathbf1_{\{N_s\le s\}}\right]
\le\delta,                                        \tag{L2.4}
\]

and hence the **truncated Laplace constraint**

\[
\boxed{\mathbb E\!\left[e^{-\kappa N_s}
                   \mathbf1_{\{N_s\le s\}}\right]\le\delta.}
                                                       \tag{L2.5}
\]

There is no claim that the random mask is allowed to observe the seed.
It is selected independently; the averaging step uses only deterministic
attacks already covered by (H). The clean high-price pattern takes values
in a finite set, so every expectation can equivalently be written using
its exact finite pushforward, without restricting the seed space.

## 9. Finite-window and interior clean-mean lower bounds

From (L2.5),

\[
\mathbb E e^{-\kappa N_s}
 \le\delta+e^{-\kappa s}.
\]

Jensen's inequality yields

\[
\boxed{\mathbb E N_s\ge
\frac1\kappa\ln\frac1{\delta+e^{-\kappa s}}.}      \tag{L3.1}
\]

Because $L\ge\ln4$ and $\kappa s\ge1+\ln4>\ln4$,

\[
\ln\frac1{e^{-L}+e^{-\kappa s}}
\ge\min\{L,\kappa s\}-\ln2
\ge\tfrac12\min\{L,\kappa s\}.
\]

Therefore $\mathbb E N_s\ge\tfrac12\min\{s,L/\kappa\}$.

For any positive integer $s_0\ge b$ and any integer $m\ge0$ satisfying
$K^m s_0\le T$, take $s_j=K^j s_0$, $0\le j< m$. The windows are disjoint
and each clean high price costs exactly $1/2$. With
$\mu=\mathbb E R_T^0$, this proves

\[
\boxed{\mu\ge\frac1{2\kappa}
\sum_{j=0}^{m-1}\ln\frac1{\delta+e^{-\kappa s_j}}
\ge\frac14\sum_{j=0}^{m-1}\min\{s_j,L/\kappa\}.} \tag{L3.2}
\]

This is a finite, all-parameter necessary bound. In particular it retains
the small-window contributions when $L$ exceeds a window length. There is
no restriction $\delta\ge1/T$ or $b\le\sqrt T$.

### A useful explicit Pareto consequence

If

\[
\max\{1,L/\kappa\}\le b\le\frac{T}{4K^2},        \tag{L3.3}
\]

choose $s_0=\lceil b\rceil\le2b$ and
$m=\lfloor\ln(T/s_0)/\ln K\rfloor$. All summands in (L3.2) equal
$L/\kappa$, and

\[
m\ge\frac{\ln(T/(2Kb))}{\ln K}
 \ge\frac{\ln(T/b)}{2\ln K}.
\]

Thus

\[
\boxed{\mu\ge\frac{L}{8\kappa\ln K}\ln(T/b).}    \tag{L3.4}
\]

If $F(T,L)\le b\le T/(4K^2)$, the first part of (L3.3) follows
automatically. Indeed $F(T,L)\ge F(T,1)=\ln(1+T)>1$. If $L\ge T$,
monotonicity of $F$ in $L$ would give $F(T,L)\ge T\ln2>T/(4K^2)$,
which is impossible. Hence $L< T$ and
$F(T,L)\ge L\ln2>L/\kappa$.

This matches the favoured-start upper construction in Section 5
in the range where its uniform additive constant is at least a constant
multiple of $F(T,L)$ and at most a sufficiently small constant fraction
of $T$. It does **not** by itself solve the exact Pareto curve at linear
additive budgets.

## 10. The all-confidence additive converse

Assume both (H) and (C). First, necessarily $b\ge1/2$. If $b<1/2$, the
event $p_1\le1/2$ forces a failure in the uncorrupted valuation-one
environment, while its complementary event forces a failure in the
clean valuation-one-half environment. Their probabilities sum to one,
contradicting $2\delta\le1/2$.

For any admissible geometric windows as above, put

\[
x=\frac{L}{4\kappa},\qquad
h_j=\min\{s_j,x\},\qquad W=\sum_{j=0}^{m-1}h_j.
\]

Equation (L2.5) implies

\[
\Pr\{N_{s_j}\le h_j\}\le\delta e^{\kappa h_j}
\le\delta^{3/4}.                                  \tag{L4.1}
\]

On the clean good event $G=\{R_T^0\le b\}$, whose probability is at
least $1-\delta$, the total window high-price count is at most $2b$.
Thus the total weight of sparse windows obeys

\[
\sum_jh_j\mathbf1_{\{N_{s_j}\le h_j\}}\ge W-2b
\quad\hbox{on }G.
\]

Combining expectations with (L4.1) gives

\[
(1-\delta)(W-2b)\le\delta^{3/4}W.
\]

The same inequality is trivial when $W-2b<0$, so no sign condition is
missing. For $\delta\le1/4$,
$\delta^{3/4}/(1-\delta)\le\sqrt2/3<1/2$.
Consequently,

\[
\boxed{b\ge W/4.}                                \tag{L4.2}
\]

To turn (L4.2) into a uniform closed expression, define

\[
H_x(t)=\int_0^t\min\{1,x/u\}\,du
=\begin{cases}t,&t\le x,\\x+x\ln(t/x),&t>x.
\end{cases}
\]

This is increasing and concave with $H_x(0)=0$, $H_x(t)\le t$, and
$H_x(t)\ge x\ln(1+t/x)$.

If $b\ge T/(3K)$, the conclusion below follows immediately from
$F(T,L)\le T$. Otherwise choose $s_0=\lceil b\rceil$; as $b\ge1/2$,
$s_0\le b+1\le3b< T/K$. Let
$m=\lfloor\ln(T/s_0)/\ln K\rfloor\ge1$ and $t_*=K^m s_0>T/K$.
For each geometric interval,

\[
\int_{s_j}^{Ks_j}\min\{1,x/u\}\,du
\le(K-1)\min\{s_j,x\}.
\]

Hence, using concavity and $s_0\le3b$,

\[
(K-1)W\ge H_x(t_*)-H_x(s_0)
\ge H_x(T)/K-3b.
\]

Together with (L4.2), this gives
$K(4K-1)b\ge H_x(T)$. Finally,

\[
H_x(T)\ge\frac{L}{4\kappa}
             \ln(1+4\kappa T/L)
\ge\frac{F(T,L)}{4\kappa}.
\]

We have proved:

**Theorem 10.1 (all-confidence additive lower bound).** For every integer
$T\ge2$, $0<\delta\le1/4$ and $A\ge0$, every unknown-budget policy
satisfying a uniform $AC+b$ high-probability guarantee in the original
model must obey

\[
\boxed{b\ge c_A F(T,\ln(1/\delta)),\qquad
c_A=\frac1{4\kappa K(4K-1)}.}                     \tag{L4.3}
\]

The lower bound already uses only two valuations and deterministic
precommitted attack sets. It has no asymptotic threshold depending on
$\delta$ and covers $\delta<1/T$, $L\asymp T$, and $L\gg T$.

The inherited upper formula with $a=8\max\{1,\ln(2/\delta)\}$ contains
$h_a(T)$ already, so it yields the corresponding order once combined
with the deterministic bound $R_T\le T$. The newly closed regimes are
not merely a replacement of $\ln T$ by an equivalent expression:
$F(T,L)\asymp L[1+\ln(T/L)]$ for $L\le T$ and
$F(T,L)\asymp T$ for $L\ge T$.

## 11. The exact designated zero-clean-cost endpoint

The fixed policy $p_t=1/2$ for all $t$ has clean-reference regret zero,
and for every valuation and every attack its actual regret is at most
$T/2$. Thus $(\mu,b)=(0,T/2)$ is feasible for every confidence level.

Conversely, if $\mu=\mathbb E R_T^0=0$, nonnegativity of every loss
forces $p_t^0=1/2$ almost surely for every $t$. In the uncorrupted
valuation-one environment, the truthful reports along that same path
also all equal one. Induction using the same seed forces the same
prices and hence regret exactly $T/2$. Thus (H) with $\delta<1$ implies
$b\ge T/2$.

More quantitatively, for $b< T/2$ the clean event of making no price
strictly above $1/2$ is included, by the same coupling, in a failure
event of the uncorrupted high environment. Its probability is at most
$\delta$. Therefore

\[
\boxed{b< T/2\quad\Longrightarrow\quad
\mu\ge(1-\delta)/2.}                              \tag{L5.1}
\]

These facts prevent extrapolating the logarithmic interior formula to
an allegedly positive necessary clean mean at $b=T/2$.



## 12. Joint scope, inherited results and limits

For a fixed corruption coefficient $A\ge35$, put $K=\max\{5,\lceil4A+5\rceil\}$ and $\kappa=1+\log(K-1)$. In the explicit nonempty-when-feasible range
\[
400F(T,L_+)\le b\le T/(4K^2),\qquad 0<\delta\le1/4,
\]
Section 9 requires every admissible policy to have designated clean mean at least $[L/(8\kappa\log K)]\log(T/b)$, while Section 5 constructs one attaining at most $4L_+\log(1+8T/b)$. Hence the designated clean mean has order $L\log(T/b)$ in this interior. Section 6 proves the attainable worst-clean bound $100L_+\log(1+T/b)+20\log(2+\log T)$ for the same uniform $35C+b$ guarantee. Since $L\le L_+\le3L/2$, the logarithmic scales agree up to constants there.

The classical clean-pricing minimax lower bound is $\Omega(\log\log T)$, even without corruption; see Kleinberg and Leighton [6], Theorem 2.2 in the author preliminary version. It averages over a uniform valuation and allows arbitrary randomized policies, hence bounds the worst clean mean from below. This is a cited external theorem, not a new proof here. Combining that published lower bound with Section 9 and $\max(x,y)\ge(x+y)/2$ gives the order $L\log(T/b)+\log\log T$ for the worst clean mean in the stated interior. This comparison is conditional on the explicitly cited classical theorem; the newly proved upper construction and corruption-induced lower bound are separate results. No classification outside the interior is asserted.

For fixed $\delta=1/4$ and $b=T/\log T$, sufficiently large $T$ satisfies the interior conditions. The new policy then has worst clean mean $O(\log\log T)$ while retaining fixed-coefficient robustness. The earlier root-start bound left an unabsorbed $O(\log T)$ search term at these parameters. This example explains the role of the bounded cautious start.

The earlier seven-theorem manuscript [7] established the expectation upper and lower bounds, the restricted-confidence sharp bounds, the finite-window obstruction and cross-risk separation. Its later nine-theorem version also includes an unknown-horizon expectation guarantee and a simultaneous-prefix guarantee applicable at arbitrary stopping times. Those complete manuscripts are retained as companion versions. Their correct claims are not replaced or counted as new here. In particular, unknown-horizon or optional-stopping guarantees are not contributions of the present paper.

Several questions remain open. The explicit constants are conservative; we do not determine the exact feasibility threshold when $b$ is a small multiple of $F$, or the entire transition for linear $b/T$. The zero-cost endpoint in Section 11 is for a designated clean valuation, not for all unknown valuations. The model excludes deciding whether to mark a round after observing its realized price. Contextual pricing and stochastic demand are outside the scope. The literature comparison covers the sources actually inspected and makes no global priority claim.

## References

[1] K. Kalupahana, F. E. Stradi, M. Castiglioni, and A. Marchesi. *Toward Optimal Regret in Robust Pricing: Decoupling Corruption and Time*. arXiv:2605.08290v2, revised 2 November 2026. Algorithm 4 and Theorem 5.5. [Version record](https://arxiv.org/abs/2605.08290v2).

[2] M. Castiglioni and F. E. Stradi. *Decoupling Corruption and Horizon in Robust Contextual Pricing*. arXiv:2607.11210v2, visible version date 2 November 2026. Section 2.2 and Theorem 6.1. [Version record](https://arxiv.org/abs/2607.11210v2). For [1,2], theorem inspection used author v2 manuscripts transmitted through an arXiv mirror when official full-text retrieval was unavailable; this does not certify official byte identity.

[3] A. Gupta, G. Guruganesh, R. Paes Leme, and J. Schneider. *Robust Contextual Pricing*. Advances in Neural Information Processing Systems 38, Main Conference Track, 2025. [DOI: 10.52202/085713-2795](https://doi.org/10.52202/085713-2795). Official proceedings, Theorems 4.1, 5.2 and 6.1.

[4] L. Fan and P. W. Glynn. *The Fragility of Optimized Bandit Algorithms*. Operations Research 73(6):3173–3198, 2025; online 30 December 2024. [DOI: 10.1287/opre.2023.0283](https://doi.org/10.1287/opre.2023.0283). Final metadata was checked against the publisher; theorem inspection used the author manuscript, Theorem 4 and Section 6.1.

[5] D. Simchi-Levi, Z. Zheng, and F. Zhu. *Stochastic Multi-armed Bandits: Optimal Trade-off among Optimality, Consistency, and Tail Risk*. Advances in Neural Information Processing Systems 36, 2023. [Official paper](https://proceedings.neurips.cc/paper_files/paper/2023/file/6ffa1f5ad26addef897dcb938e525db7-Paper-Conference.pdf).

[6] R. Kleinberg and F. T. Leighton. *The Value of Knowing a Demand Curve: Bounds on Regret for On-line Posted-Price Auctions*. FOCS 2003, pp.594–605. The text actually inspected is the [author preliminary version dated 21 July 2004](https://www.cs.cornell.edu/~rdk/papers/oppa.pdf), Theorems 2.1–2.2, pp.6–8; its bytes are not represented as the final conference paper.

[7] *Unknown-budget robust pricing: adaptation bounds, risk tradeoffs, and anytime extensions*. Companion earlier manuscripts, 2026: seven-theorem version and subsequent nine-theorem version. The exact potential upper bound and previous expectation, confidence and anytime results are inherited from these versions.
