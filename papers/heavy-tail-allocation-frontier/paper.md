# Integer stability in adaptive allocation

## All-arm critical frontiers, exact lattice estimation, and causal Fisher regularization

### Abstract

We study the cost of stabilizing integer-valued statistical outputs, with terminal bandit pull counts as the main example. For a convex reward class containing the deterministic laws at $\pm u$, with mean range bounded by $u$ and an explicit sign-deficit condition, we determine the all-arm lattice-critical frontier. Write $R_0=2uT(1-1/K)$ for the feasible balanced risk. Uniformly over $K\ge2$, $0<\varepsilon\le1/8$ and a sufficient per-arm horizon,
\[
 R_0-R^*_{K,T}\!\left(\sqrt{1/4+\varepsilon}\right)
 \asymp u\left(1+\sqrt{\frac{T}{K\log(8/\varepsilon)}}\right).
\]
The result covers growing arm count, every horizon remainder, and exponentially small excess variance. Its converse uses a count-limited simulation of a changed arm: capping the terminal count at a carefully selected integer limits the informative mixture selectors, while preserving the disjoint pairs forced by half-integer mean crossings. This gives a self-consistent bound in the arm's expected count. A causal pilot policy, systematic fixed-total rounding and an exact worst-risk calculation attain the order. The per-arm quantity $T/K$ governs the exponential transition. A stopped mixture-score identity also yields a matched wider region: for $T/K\ge6/\kappa^2$ and $\sqrt{3/8}\le s\le\kappa\sqrt{T/K}/4$, the same minimax gain is of order $us\sqrt{T/K}$. The two regions meet at $s^2=3/8$.

We also connect an explicit regularization geometry to a genuine causal strategy on a separate, precisely stated reward subclass. For every finite continuous separable penalty with positive interior curvature, the optimal product of deterministic allocation bias and inverse-allocation-weighted Fisher row sensitivity is $\Theta(\sqrt{\log K})$. A quadratic-plus-entropy penalty attains that order. For independent absolutely continuous rewards with a common sub-Gaussian proxy $v$ and Poincaré constant $\kappa_{\mathrm P}$, a decreasing lower-envelope index policy satisfies
\[
 S\le \frac K2+
 \frac{\sqrt{\kappa_{\mathrm P}}}{\lambda}
       \sqrt{\frac{18T}{\alpha}+T^2\epsilon}.
\]
Choosing $\alpha=1/\log K$ and the explicit tuning in Part VIII yields, for $s\ge K$,
\[
 R\le 2UK+6\sqrt{2vKT\log(2KT^3)}
       +32\sqrt{\kappa_{\mathrm P}}\,
                   \frac{T^{3/2}\sqrt{\log K}}s+\frac{2U}T,
 \qquad S\le s.
\]
The proof applies product Poincaré to a globally Lipschitz continuous quota, controls the full gradient on a single common data array, and then compares that quota deterministically with the actual adaptive integer counts. Gaussian and shifted uniform rewards are examples. The theorem does not extend its assumptions to arbitrary sub-Gaussian, Bernoulli or heavy-tailed reward laws.

A complementary Gaussian location problem has an exact solution: among all randomized integer estimators unbiased on any nonempty open parameter interval, adjacent stochastic rounding of the sample mean is pointwise variance-optimal. If the parameter set approaches a half-integer, the excess of the worst variance above $1/4$ is asymptotic to $(16/\sqrt{2\pi})\tau^3e^{-1/(8\tau^2)}$, and the inverse information requirement has an explicit $-12\log\log(1/\varepsilon)$ correction. The complete preceding convex-moment allocation theory is retained. The general growing-$K$ logarithmic minimax gap remains open, and the lattice-critical result measures savings from linear regret rather than claiming sublinear regret there.

### A plain-language summary

The learner must decide how many times to sample each arm. Good rewards encourage more sampling, but this makes the final sample counts depend on random observations. We ask how much regret is unavoidable when the variation of every final count must remain uniformly small.

Integer counts create a particular obstruction. A count whose mean is a half-integer has variance at least one quarter. If its variance is only slightly larger, almost all its probability must stay on two neighboring integers. As the reward environment changes, moving the expected count across several such pairs requires the observations to distinguish increasingly different count laws. The proof measures that information using the number of observations of the changed arm itself. This is why the number of samples per arm, rather than the total horizon alone, appears in the all-arm frontier.

The matching policy first collects a balanced pilot sample, uses only reward signs to move the target quotas, and rounds all quotas together while keeping their total exactly equal to the horizon. Its analysis controls the variance over both reward randomness and the rounding seed. A different tuning gives the wider stable-budget region.

The regularization result asks how a smooth target allocation can become a feasible sequential algorithm. A local information inequality by itself is insufficient. We analyze an actual index policy through a continuous auxiliary allocation, bound its full gradient under a Poincaré assumption on the rewards, and compare it with the actual integer counts. This additional reward assumption is essential. The separate Gaussian integer-estimation result concerns unbiased statistical estimation, not arbitrary bandit counts.

### Main symbols and probability models

| Symbol | Meaning and scope |
| --- | --- |
| \(K,T,q_0=T/K\) | Number of arms, integer horizon and samples per arm |
| \(N_i,S\) | Actual final pull count and worst-environment maximum marginal count standard deviation |
| \(u,R_0=2uT(1-1/K),G=R_0-R^*\) | Endpoint scale, feasible balanced risk and minimax improvement |
| \(\kappa\) in Parts I, VI, VII and IX | Sign-deficit constant; the all-policy lower bounds do not require this extra upper-bound assumption |
| \(\varepsilon=s^2-1/4\) | Excess count-variance budget in the critical model |
| \(U,v,\kappa_{\mathrm P}\) | Mean bound, centered sub-Gaussian proxy and Poincaré constant; Part VIII locally writes the last as \(\kappa\) |
| \(\lambda,\alpha,\epsilon\) in Part VIII | Penalty size, entropy weight and prefix-event failure budget |
| \(\theta,\sigma,\tau=\sigma/\sqrt n\) in Part III | Gaussian location, known observation SD and sample-mean SD |

Parts VI–VII and IX use a convex class containing the deterministic endpoint laws and a fixed total number of observations; their achievability results add the sign-deficit condition. Part VIII uses independent absolutely continuous reward laws with both sub-Gaussian and Poincaré control. Part III uses a Gaussian location experiment and a fixed estimator kernel unbiased on a parameter set containing an open interval. None of these extra assumptions is silently transferred to another model.

### Representative scales

Fix the sign-deficit constant and let \(q_0=T/K\) tend to infinity within the stated horizon conditions. The matched critical theorem gives:

| Variance slack | Minimax improvement \(G\) |
| --- | --- |
| Fixed \(0<\varepsilon\le1/8\) | \(\Theta(u\sqrt{q_0})\) |
| \(\varepsilon=\exp(-\sqrt{q_0})\) | \(\Theta(uq_0^{1/4})\) |
| \(\varepsilon=\exp(-a q_0)\), fixed \(a>0\) | \(\Theta(u)\) |

In the adjoining range \(\sqrt{3/8}\le s\le\kappa\sqrt{q_0}/4\), the improvement is \(\Theta(us\sqrt{q_0})\). At that range's upper endpoint it can be a linear-order improvement when \(K\) is fixed, even though the remaining regret is still of linear order. It should not be described as an \(o(T)\) correction throughout the wider interval.

The causal regularizer bound also has a nontrivial sublinear-regret regime. For fixed positive \(U,v,\kappa_{\mathrm P}\), take \(K=\lceil T^{1/4}\rceil\) and \(s=T^{3/4}\) for sufficiently large \(T\). Corollary C2 applies and gives \(S\le s\) and \(R=O(T^{3/4}\sqrt{\log T})=o(T)\); its exploration term is of lower order \(O(T^{5/8}\sqrt{\log T})\). This illustrates the proved upper bound, not a new matching lower bound or a broader reward class.

### Reading guide and precise scope

The strongest all-arm critical result is the combination of **Part VI, Theorem M1**, and **Part VII, Theorem 1**. Part VI constructs the feasible policy and proves its full-class exact risk. Part VII gives the converse for every randomized nonanticipating policy without symmetrization or monotonicity assumptions. The two-arm result and the more general fixed-observation integer crossing theorem remain in Part I.

**Part II** proves the complete stated separable-regularizer classification and the necessary Gaussian score inequality. **Part VIII** supplies a new causal implementation under its additional Poincaré and sub-Gaussian hypotheses; it is not obtained merely by treating a necessary score inequality as a sufficient variance bound. **Part III** solves the distinct interval-unbiased Gaussian integer-estimation problem. **Part IV** preserves the preceding complete scientific text verbatim, including its proof details and references; descriptions of earlier contributions and open directions in that retained text are local to its version. **Part V** compares the claims with the inspected primary literature. Section and equation labels are local to each part. **Part IX** proves the count-sensitive Fisher interpolation and the matched wider stable region, including the complete stopped-selector experiment and endpoint integration.

For clarity, the sign-deficit parameter is denoted $\kappa$ in Parts I, VI, VII and IX. The unrelated Poincaré constant, written $\kappa$ within Part VIII, is $\kappa_{\mathrm P}$ in this introduction. The bounded mean range $U$ in Part VIII is distinct from the endpoint parameter $u$ of the convex-class minimax model. The two small failure/slack parameters are also local: $\varepsilon$ is excess count variance in the critical frontier, whereas $\epsilon$ in Part VIII controls the probability of the simultaneous reward-prefix event. These distinctions are assumptions, not interchangeable parameter identifications.

Hellinger affinity, data processing, stopped score identities, stochastic rounding, Gaussian completeness, regularized simplex optimization and Poincaré inequalities are classical. Existing allocation-stability work supplies the lower-envelope and count-stabilizer architecture; existing list-replicable estimation supplies small-list rounding and adaptive information transfer. The new conclusions are the count-sensitive unconditional lattice-variance frontier in the native all-arm regret model, the stated Fisher-row classification and its causal realization in the explicit reward subclass, and the exact interval-unbiased Gaussian decision frontier. Source access limits and the bounded nature of the priority comparison are stated explicitly.

---

# Part I. The two-arm near-critical allocation window

## 1. The closed result and the remaining problem

The unrestricted growing-arm logarithmic minimax gap is **not** closed by this
note. The result here solves a different, previously open region of the original
two-arm constrained minimax problem: the second-order improvement over linear
regret when the count-variance budget approaches the critical value $1/4$
from above.

Let $\mathcal P$ be a convex class of integrable reward laws, containing
$\delta_{-u}$ and $\delta_u$, with $|\mathbb E X|\le u$, where $u>0$.
Suppose a known $\kappa\in(0,1]$ satisfies the sign-deficit bounds

\[
 \Pr(X\le0)\le\frac{u-\mathbb E X}{u\kappa},
 \qquad
 \Pr(X>0)\le\frac{u+\mathbb E X}{u\kappa}.
 \tag{1.1}
\]

All policies use independent private randomness and the same nonanticipating
action kernels on every environment. The two arms have independent iid streams
with laws in $\mathcal P$. For deterministic integer horizon $T$, write

\[
 R_T(\pi)=\sup_{P_1,P_2\in\mathcal P}
       (\mu_* -\mu_1)\mathbb E N_1
       +(\mu_* -\mu_2)\mathbb E N_2,
\quad
 S_T(\pi)^2=\sup_{P_1,P_2\in\mathcal P}\operatorname{Var}(N_1).
\]

Because $N_1+N_2=T$, the second count has the same variance. Define

\[
 R_T^*(s)=\inf_{\pi:S_T(\pi)\le s}R_T(\pi),
 \qquad G_T(s)=uT-R_T^*(s).
 \tag{1.2}
\]

The quantity $G_T$ is the optimal improvement over the balanced static regret
$uT$; it is not the regret itself. When $s\ge1/2$, an independently sampled
balanced adjacent-integer quota law has mean counts $T/2,T/2$, variance at most
$1/4$, and worst-case regret $uT$, so $G_T(s)\ge0$.

**Theorem A (the complete near-critical order).** Let

\[
 0<\varepsilon\le\frac18,\qquad
 s^2=\frac14+\varepsilon,\qquad
 T\ge\left\lceil\frac{64}{\kappa^2}\right\rceil.
\]

Then

\[
 \frac{u}{10}\left(1+\sqrt{\frac{T}{\log(8/\varepsilon)}}\right)
 \le G_T(s)
 \le 8u\left(1+\sqrt{\frac{T}{\log(8/\varepsilon)}}\right).
 \tag{1.3}
\]

Both numerical constants are independent of $T,u,\varepsilon,\kappa$ and
the particular reward class. The explicit horizon threshold is a sufficient
condition for the policy's worst-case risk to be attained by deterministic
opposite-sign rewards; it is not asserted to be minimal.

For the original power-moment class
$\mathbb E|X|^p\le u^p, 1< p\le2$, (1.1) holds with
$\kappa=(p-1)/p$. Indeed, if $\theta=\Pr(X>0)$, Hölder gives
$\mathbb E X\le u\theta^{(p-1)/p}$ and
$\mathbb E X\ge-u(1-\theta)^{(p-1)/p}$.
Concavity of $z^\kappa$ gives
$1-z^\kappa\ge\kappa(1-z)$ for $0\le z\le1$, proving both inequalities.
Atoms at zero cause no difficulty. General convex gauges with a supporting
slope $c>1$ at their normalization point satisfy the inherited sufficient
condition $\kappa=1-1/c$; the upper theorem does not presume that every
superlinear gauge has this local supporting-slope property.

The lower bound on $R_T^*$, equivalently the upper bound on $G_T$, needs
only convexity and the deterministic sign laws. Its exact finite-horizon form is

\[
 G_T(s)\le u\left[3+
 \frac{\pi}{\arccos\bigl((2\varepsilon)^{1/(2T)}\bigr)}\right],
 \qquad 0<\varepsilon<1/2.
 \tag{1.4}
\]

There is no assumption that the policy is symmetric, differentiable in rewards,
index-based, deterministic, or statistically efficient.

## 2. An integer-output Hellinger crossing lemma

For probability measures $P,Q$, use the affinity convention

\[
 \mathsf A(P,Q)=\int\sqrt{dP\,dQ}\in[0,1].
\]

It increases under application of a common Markov kernel. This follows directly
from Cauchy--Schwarz on each output fiber; the usual integral version follows
by disintegration or conditional expectation.

**Lemma B (concentration at a half-integer mean).** If an integer-valued
bounded random variable $Z$ has
$\mathbb E Z=k+1/2$ and
$\operatorname{Var}Z\le1/4+\varepsilon$, then

\[
 \Pr\{Z\notin\{k,k+1\}\}\le\frac\varepsilon2.
 \tag{2.1}
\]

**Proof.** For every integer $z$,
$(z-k)(z-k-1)\ge0$, it vanishes on the displayed pair, and it is at least
two off that pair. Also

\[
 \mathbb E[(Z-k)(Z-k-1)]
 =\operatorname{Var}Z-\frac14\le\varepsilon.
\]

Markov's inequality proves (2.1). $\square$

If $P$ and $Q$ satisfy Lemma B at respective means $k+1/2$ and
$\ell+1/2$, with $|k-\ell|\ge2$, their two main support pairs are
disjoint. Put $A=\{k,k+1\}$. Then $P(A^c)\le\varepsilon/2$ and
$Q(A)\le\varepsilon/2$, whence

\[
 \mathsf A(P,Q)
 \le\sqrt{P(A)Q(A)}+\sqrt{P(A^c)Q(A^c)}
 \le\sqrt{2\varepsilon}.
 \tag{2.2}
\]

The sharper $\sqrt{2\varepsilon-\varepsilon^2}$ is also possible for
$0<\varepsilon<1$, but is not needed.

**Lemma C (crossings with a finite information budget).** Let
$P_\phi$, $0\le\phi\le L$, be laws of a bounded integer-valued output,
whose mean $g(\phi)$ is continuous. Suppose

\[
 \operatorname{Var}_{P_\phi}Z\le\frac14+\varepsilon,
 \qquad
 \mathsf A(P_\phi,P_\psi)
 \ge [\cos(|\phi-\psi|)]^T
 \tag{2.3}
\]

whenever $0\le\phi,\psi\le L\le\pi/2$, where $T\ge1$ is an integer
and $0<\varepsilon<1/2$. Then

\[
 |g(L)-g(0)|\le3+
 \frac{2L}{\arccos((2\varepsilon)^{1/(2T)})}.
 \tag{2.4}
\]

**Proof.** Reverse the path if necessary so $g(L)\ge g(0)$. Put
$\delta=\arccos((2\varepsilon)^{1/(2T)})>0$.
Let $h$ be the first half-integer strictly larger than $g(0)$, so
$0< h-g(0)\le1$. If $g(L)< h$, the result is immediate. Otherwise choose
the largest integer $m\ge0$ for which $h+2m\le g(L)$. By continuity,
there are ordered first-hitting parameters

\[
 0<\phi_0<\phi_1<\cdots<\phi_m\le L,
 \qquad g(\phi_j)=h+2j.
\]

No monotonicity of the mean path is needed: reaching a higher listed level
requires first crossing each preceding one. Consecutive selected levels have
disjoint main support pairs, so (2.2) and (2.3) give

\[
 \cos(\phi_{j+1}-\phi_j)^T\le\sqrt{2\varepsilon},
 \qquad \phi_{j+1}-\phi_j\ge\delta.
\]

Consequently $m\delta\le L$. By maximality of $m$,

\[
 g(L)-g(0)< h-g(0)+2(m+1)\le3+2m\le3+2L/\delta.
\]

The same bound is immediate if there are no selected crossings. $\square$

## 3. Exact adaptive affinity and the all-policy lower bound

Use the legal two-arm environment path

\[
 P_{1,q}=q\delta_u+(1-q)\delta_{-u},\qquad
 P_{2,q}=(1-q)\delta_u+q\delta_{-u},\qquad0\le q\le1.
 \tag{3.1}
\]

Let $H_q$ denote the full action/reward history law under a fixed arbitrary
policy, including its independent randomization when needed. For two parameters
$q,q'$, the affinity of the next reward law, for **either selected arm**, is

\[
 a(q,q')=\sqrt{qq'}+\sqrt{(1-q)(1-q')}.
 \tag{3.2}
\]

The policy's conditional action kernel at a given common history is identical
at both parameters. Summing the square-root likelihood over its next action
and reward therefore multiplies the preceding history affinity by exactly
$a(q,q')$. Induction over the deterministic $T$ rounds proves

\[
 \mathsf A(H_q,H_{q'})=a(q,q')^T.
 \tag{3.3}
\]

One can verify this without a likelihood-ratio convention at zero-probability
histories: sum products of square-root path probabilities over the finite action
and sign alphabet. Each terminal leaf has a nonnegative contribution, and each
backward recursion supplies the common factor (3.2). A private random seed can
first be conditioned on and then integrated, since its law is parameter
independent. Equivalently, one may use the prescribed randomized action kernels.

Set $q=\sin^2\phi$, $0\le\phi\le\pi/2$. Then
$a(q,q')=\cos(\phi-\phi')$. As terminal count is a common measurable
function of the history, its affinity is at least (3.3). Its mean $g(q)$
is continuous: the finite-history probabilities are polynomials in $q$ with
fixed nonnegative policy factors. Uniform feasibility supplies the variance
bound on every point of the path. Lemma C with $L=\pi/2$ therefore gives

\[
 g(1)-g(0)\le3+\pi/\delta,
 \quad \delta=\arccos((2\varepsilon)^{1/(2T)}).
 \tag{3.4}
\]

At $q=1$, arm 1 is deterministically $u$ and arm 2 is $-u$; at $q=0$
their roles reverse. Thus every feasible policy has

\[
 \begin{split}
 R_T(\pi)
 &\ge\max\{2u(T-g(1)),\ 2u g(0)\}\\
 &\ge u[T-g(1)+g(0)]
 \ge uT-u(3+\pi/\delta).
 \end{split}
 \tag{3.5}
\]

Infimizing proves (1.4), including nonsymmetric and randomized policies.

### 3.1. General convex experiments, beyond the Bernoulli example

For any two endpoint bandit environments in a convex arm-law class, interpolate
every arm law as $(1-q)P_i^0+qP_i^1$. Generate each requested reward by an
independent Bernoulli$(q)$ selector followed by the corresponding endpoint
law. There are exactly $T$ selectors, even under adaptive arm choices. If the
selectors are added to the history, the one-step affinity equals (3.2), because
the endpoint reward laws, conditional on the selector, do not depend on $q$.
Erasing the selectors and then taking any bounded integer output can only
increase affinity. Continuity follows from the same finite mixture expansion.

Consequently every bounded integer output of this $T$-observation experiment,
with variance at most $1/4+\varepsilon$ throughout the convex model, obeys

\[
 \sup_{\nu}\mathbb E_\nu Z-\inf_{\nu}\mathbb E_\nu Z
 \le3+\frac{\pi}{\arccos((2\varepsilon)^{1/(2T)})}.
 \tag{3.6}
\]

The expression is a bound on mean movement, not a bound on the range of the
random output. It does not require sample independence after conditioning on
the adaptive history; the independent selectors supply the precise chain rule.

## 4. A sharp-in-order rounding estimate with exponentially small excess variance

**Lemma D (nearest-integer rounding).** Suppose a real random variable $W$
has mean $m$ and is centered sub-Gaussian with proxy $v>0$:

\[
 \mathbb E e^{t(W-m)}\le e^{vt^2/2}\quad(t\in\mathbb R).
 \tag{4.1}
\]

Let $J$ be its nearest integer, with either deterministic convention at
half-integer ties. Then

\[
 \operatorname{Var}J
 \le\frac14+
 4\sum_{k=1}^\infty k
     \exp\!\left[-\frac{(k-1/2)^2}{2v}\right]
 \le\frac14+
 \frac{4e^{-1/(8v)}}{(1-e^{-1/v})^2}.
 \tag{4.2}
\]

In particular, for $0< v\le1/8$,

\[
 \operatorname{Var}J\le\frac14+8e^{-1/(8v)}.
 \tag{4.3}
\]

**Proof.** Let $a=\lfloor m\rfloor$, and $Y=J-a$. For every real
$y_0=\mathbb E Y$, $y_0(1-y_0)\le1/4$. Therefore

\[
 \operatorname{Var}J
 =\mathbb E[Y(Y-1)]+y_0(1-y_0)
 \le\frac14+\mathbb E[Y(Y-1)].
 \tag{4.4}
\]

The following exact integer tail identity follows by summing the successive
increments $2k$ of $r(r+1)$:

\[
 \mathbb E[Y(Y-1)]
 =\sum_{k\ge1}2k\{\Pr(Y\le-k)+\Pr(Y\ge k+1)\}.
 \tag{4.5}
\]

On $Y\le-k$, nearest rounding implies $W\le a-k+1/2$, which is at
least $k-1/2$ below $m\ge a$. On $Y\ge k+1$, it implies
$W\ge a+k+1/2$, which is more than $k-1/2$ above $m< a+1$.
The Chernoff bound from (4.1) controls either event by
$\exp(-(k-1/2)^2/(2v))$. This proves the first inequality in (4.2).

For every integer $k\ge1$,

\[
 (k-1/2)^2=\frac14+k(k-1)\ge\frac14+2(k-1).
\]

Thus the sum is at most
$4e^{-1/(8v)}\sum_{k\ge1}k e^{-(k-1)/v}$, giving the geometric-series
expression. For $v\le1/8$, its prefactor
$4/(1-e^{-1/v})^2\le8$, yielding (4.3). $\square$

This is different from adding $1/4$ to the unrounded variance by unbiased
random rounding. Here the excess over $1/4$ is exponentially small in the
inverse signal-noise variance. The proof does not assume a Gaussian input or
invoke an asymptotic approximation.

## 5. An explicit bandit policy attaining the critical order

Choose integers $n\ge1$ and $2L\ge0$ satisfying

\[
 2n+2L=T,\qquad n=T/2-L,
 \tag{5.1}
\]

so $L$ is an integer for even $T$ and a half-integer for odd $T$.
First draw exactly $n$ observations from each arm. Put

\[
 \widehat\theta_i=\frac1n\sum_{j=1}^n\mathbf1_{\{X_{i,j}>0\}},
 \qquad
 W=\frac T2+L(\widehat\theta_1-\widehat\theta_2),
 \qquad N_1=\operatorname{nearest}(W),\quad N_2=T-N_1.
 \tag{5.2}
\]

Finally complete these quotas, ignoring the additional rewards. This is a
nonanticipating feasible policy: $W\in[n,n+2L]$, both endpoints are integers,
and each rounded terminal quota is at least the number $n$ already sampled.

The initial $2n$ sign indicators are independent. Hoeffding's elementary
bounded-variable moment generating function bound gives

\[
 \mathbb E e^{t(W-\mathbb EW)}
 \le\exp\!\left(\frac{t^2L^2}{4n}\right).
 \tag{5.3}
\]

Thus Lemma D applies with proxy $v'=L^2/(2n)$, uniformly over the entire
heavy-tail class, not just over bounded rewards.

**Proposition E (exact risk of the constructed policy).** If

\[
 v'\le v\le1/8,\qquad n\ge\frac{4L}{\kappa},
 \tag{5.4}
\]

then the policy in (5.2) has

\[
 S_T^2\le\frac14+8e^{-1/(8v)},\qquad
 R_T=2un=uT-2uL.
 \tag{5.5}
\]

The equality in (5.5) is the exact worst-case risk of this particular policy;
it is not an assertion of an exact formula for the optimal risk.

**Proof of the risk assertion.** Fix a best label $b$ and the other label
$o$. Write

\[
 \Delta=\mu_b-\mu_o=2u-D,\qquad
 D=(u-\mu_b)+(u+\mu_o)\in[0,2u].
\]

The sign-deficit assumptions imply

\[
 (1-\theta_b)+\theta_o\le\frac D{u\kappa}.
 \tag{5.6}
\]

Before rounding, the best arm's desired count is

\[
 n+2L-L\{(1-\widehat\theta_b)+\widehat\theta_o\}.
\]

For any integer $M$, any $x\ge0$, and either nearest-integer tie convention,
the deficit from rounding $M-x$ is between zero and $2x$: if $x<1/2$
the deficit is zero; if $x\ge1/2$, it is at most $x+1/2\le2x$.
For the second arm the reflected tie convention is still a nearest-integer
convention, so the same fact applies. Therefore

\[
 \mathbb E N_b\ge n+2L-\frac{2LD}{u\kappa}.
 \tag{5.7}
\]

Multiplying the resulting inferior-count bound by the nonnegative gap gives

\[
 \begin{split}
 \Delta(T-\mathbb E N_b)
 &\le(2u-D)\left(n+\frac{2LD}{u\kappa}\right)\\
 &=2un+D\left(\frac{4L}{\kappa}-n\right)
       -\frac{2L D^2}{u\kappa}
 \le2un.
 \end{split}
 \tag{5.8}
\]

At either deterministic opposite-sign environment, the empirical signs are
deterministic, the target is an integer, the best arm receives $n+2L$ pulls,
and the other arm receives $n$. Its regret equals $2un$, proving equality.
The variance assertion is (5.3) and Lemma D. $\square$

For the near-critical target, set

\[
 \ell_\varepsilon=\log(8/\varepsilon),\qquad
 v=\frac1{8\ell_\varepsilon},\qquad
 \Lambda(T,v)=\sqrt{vT+v^2}-v.
 \tag{5.9}
\]

Choose the largest $L\ge0$ on the parity lattice in (5.1) that does not exceed
$\Lambda(T,v)$, when such a value exists. The quadratic identity

\[
 L\le\Lambda(T,v)
 \quad\Longleftrightarrow\quad L^2\le v(T-2L)=2vn
 \tag{5.10}
\]

gives the desired proxy bound. If no nonnegative lattice value exists, use the
critical-budget construction in the next section. The same construction may
also be chosen when it has the smaller stated worst-case regret.

Under $0<\varepsilon\le1/8$, $v<1/16$ and $L\le\sqrt{vT}<\sqrt T/4$.
If $T\ge64/\kappa^2$, then $n\ge T/4\ge4L/\kappa$, $n\ge2$, and
all the conditions of Proposition E hold. Substituting (5.9) in (5.5) gives
$S_T^2\le1/4+\varepsilon$ exactly, with no confidence-failure remainder.

## 6. The inherited unit improvement at the critical budget

For completeness, the special two-arm cases needed from the preceding exact
quota theorem are verified directly. They are **inherited content**, not a new
contribution of this note.

One tournament draws one independent observation from each arm and selects the
larger observation, breaking ties by a fixed rule. If $b$ is a best arm, the
tournament's error probability $e$ satisfies

\[
 e\le\Pr(X_b\le0)+\Pr(X_o>0)\le D/(u\kappa).
 \tag{6.1}
\]

The event implication is valid even when rewards have atoms at zero: on
$X_b>0$ and $X_o\le0$, the best label strictly wins.

If $T=2q+1$, run one tournament and give its winner quota $q+1$, the other
quota $q$. The variance is at most $1/4$; if $q\ge2/\kappa$, its regret
is at most

\[
 (2u-D)(q+e)
 \le2uq+D(2/\kappa-q)-D^2/(u\kappa)\le2uq=u(T-1).
\]

If $T=2q$, run two independent tournaments. Start from quotas $q,q$.
When both tournaments select the same label, transfer one pull from its
opponent to it with probability $1/2$, using an independent coin. Otherwise
keep the quotas unchanged. If a fixed label's single-tournament win probability
is $w$, its count shift is $+1$ with probability $w^2/2$, $-1$ with
probability $(1-w)^2/2$, and zero otherwise. Direct calculation gives variance
exactly $1/4$, for every $w$. For a best arm, the mean shift is
$1/2-e$. If $q\ge1/2+2/\kappa$, the regret is bounded by

\[
 (2u-D)(q-1/2+e)
 \le2u(q-1/2)
   +D(2/\kappa-q+1/2)-D^2/(u\kappa)
 \le u(T-1).
\]

The initial observations are feasible once $q\ge3$. Deterministic sign laws
attain the displayed risks in both cases. The sufficient horizon condition of
Theorem A implies all these conditions. Consequently

\[
 G_T(s)\ge u\quad(s\ge1/2)
 \tag{6.2}
\]

in the horizon range used here.

## 7. Universal constants and consequences

Put $X=\sqrt{T/\ell_\varepsilon}$ and $A=\sqrt{vT}=X/\sqrt8$.
The parity lattice has spacing one, so a selected $L$ satisfies

\[
 L\ge\Lambda(T,v)-1\ge A-v-1\ge A-9/8.
\]

If $A\ge3$, an admissible nonnegative lattice point exists and
$L\ge A/2$. Proposition E yields $G_T\ge uA$, which is at least
$(u/10)(1+X)$. If $A<3$, then $X<3\sqrt8<9$, and (6.2) supplies the
same lower bound. This proves the first half of (1.3).

For the second half put $b=\log(1/(2\varepsilon))\ge\log4$. Then
$\ell_\varepsilon=b+\log16\le3b$, and

\[
 \delta=\arccos(e^{-b/(2T)}).
\]

If $b/(2T)\le1$, the inequalities
$1-\cos\delta\le\delta^2/2$ and
$1-e^{-z}\ge z/2$ for $0\le z\le1$ imply
$\delta^{-1}\le\sqrt{2T/b}$.
If $b/(2T)>1$, then $\delta>1$, so $\delta^{-1}<1$.
Hence in all cases

\[
 \delta^{-1}\le1+\sqrt{2T/b}\le1+\sqrt6X.
\]

Equation (1.4) is therefore at most
$u[3+\pi+\pi\sqrt6X]\le8u(1+X)$, proving Theorem A.

### 7.1. Uniform critical-window classification

For any fixed class with $\kappa>0$, and any sequence
$0<\varepsilon_T\le1/8$,

\[
 G_T\!\left(\sqrt{1/4+\varepsilon_T}\right)
 \asymp u\left(1+\sqrt{\frac{T}{\log(8/\varepsilon_T)}}\right),
 \tag{7.1}
\]

with the universal constants in Theorem A. Thus:

* Fixed positive excess variance gives $\Theta(u\sqrt T)$ improvement,
  whereas the previously solved budget $s=1/2$ gives only $u$.
* If $\varepsilon_T=T^{-a}$ for fixed $a>0$, the improvement is
  $\Theta(u\sqrt{T/\log T})$.
* If $\varepsilon_T=e^{-T^a}$, $0< a<1$, it is
  $\Theta(uT^{(1-a)/2})$.
* If $\log(1/\varepsilon_T)$ is bounded below by a positive multiple of
  $T$, the improvement is $\Theta(u)$. This includes exponentially and
  more rapidly vanishing excess variance.
* The improvement diverges relative to $u$ if and only if
  $\log(1/\varepsilon_T)=o(T)$.

These statements concern a policy informed of the variance budget and the
reward class, under a fixed deterministic horizon. They do not state that
regret itself is sublinear: throughout this window it remains
$uT-O(u\sqrt T)$.

The inherited first-moment theorem provides a separate integrability boundary:
when only $\mathbb E|X|\le u$, the exact two-arm value is $uT$ for every
$s\ge1/2$, so $G_T=0$. It is invalid to insert $\kappa=0$ into Theorem A.

### 7.2. What is new relative to the earlier manuscript

The earlier Section 28 showed a horizon-independent mean-range threshold:
the supremum across all horizons is finite below $1/2$ and infinite above it.
Its construction used unbiased stochastic rounding and obtained a sufficient
horizon of order $L^2/(s^2-1/4)$; it did not supply useful regret bounds.

The new result fixes the finite observation budget, identifies the logarithmic
cost $\log(1/\varepsilon)$ through disjoint half-integer support crossings,
and matches that cost by deterministic nearest rounding with exponentially
small excess variance. The sign-deficit calculation additionally proves an
exact worst-case risk for the proposed quota policy on the original heavy-tail
class. The combination gives a two-sided, uniform near-critical minimax-loss
classification, rather than a restatement of unbounded mean movement.

The inherited growing-$K$ modulus lower bound, Bennett upper bound, and
algorithm-specific $\lambda T\log K$ obstruction remain valid and are not
relabelled as new results. No universal $\log K$ lower bound is proved here.

---

# Part II. Optimal separable Fisher regularization

## 1. Why this surrogate matters, and its exact limitation

The inherited logarithmic index has a genuine deterministic regret cost of
order `lambda T log K`; the old manuscript proves that this is not merely a
loose summation bound. Replacing the entropy penalty by a bounded power penalty
has a different difficulty: small arms can jointly transmit large estimation
noise into one heavily allocated arm. Looking only at an arm's own observations
misses that effect.

We solve the corresponding smooth allocation-map design problem. Its optimal
bias times local standard-deviation sensitivity is of order `sqrt(log K)` over
all finite continuous smooth separable regularizers with strictly positive
interior second derivative. A quadratic
term plus a small entropy term attains the order. Thus neither the old entropy
penalty nor a dimension-free bounded-curvature proposal is optimal for this
surrogate. Turning this map theorem into a causal count-stable policy
requires a separate sufficient variance argument. Part VIII supplies one
under its additional absolute-continuity, sub-Gaussian and Poincaré
assumptions; the map theorem alone is not that argument.

The existing two-arm power-moment rate is already log-free by the inherited
independent-restart theorem (the previous manuscript, Section 26). It is not
counted again as a new result here.

## 2. Definitions

Fix `K>=2`. Write

\[
\Delta_K^\circ=\{p\in(0,1)^K:\sum_i p_i=1\}.
\]

Let `f` be finite and continuous on `[0,1]`, twice continuously differentiable
on `(0,1)`, and strictly convex there, with `f''(t)>0`. Set

\[
F(p)=\sum_i f(p_i),\qquad h(t)=1/f''(t).
\tag{2.1}
\]

No monotonicity or power-growth assumption on `h` is imposed in the main
theorem. Section 5 first gives a short proof under the extra condition that `h`
is nondecreasing; Section 5A removes that condition completely. Neither theorem
is a claim about all nonseparable regularizers or all smooth allocation maps.

At an interior optimum, the regularized allocation rule is

\[
p_f(\mu)=\mathop{\rm argmax}_{p\in\Delta_K}
\{\mu\cdot p-F(p)\}.
\tag{2.2}
\]

Whenever `p` is interior it is attained by taking `mu_i=f'(p_i)`; adding a
common constant to all scores does not affect it. Thus all the local formulas
below are defined on the full open simplex, whether or not every finite score
vector yields an interior optimum. Strict convexity gives uniqueness.

Define its worst deterministic utility bias

\[
B_K(f)=\sup_{p\in\Delta_K^\circ}
\left\{\max_i f'(p_i)-\sum_i p_i f'(p_i)\right\}.
\tag{2.3}
\]

Write `d_i=h(p_i)`, `S=sum_i d_i`, and

\[
H(p)=\operatorname{diag}(d)-dd^{\mathsf T}/S.
\tag{2.4}
\]

The local sampling sensitivity is

\[
C_K(f)=\sup_{p\in\Delta_K^\circ}\max_i
\sum_j \frac{H_{ij}(p)^2}{p_j}.
\tag{2.5}
\]

The weight `1/p_j` is the inverse information weight of observations allocated
in proportions `p_j`. Both suprema may be infinite. Multiplication of `f` by
`c>0` multiplies `B_K` by `c` and divides `C_K` by `c^2`, so `B_K sqrt(C_K)` is
scale invariant. Affine changes to `f` have no effect.

## 3. Exact Jacobian and the meaning of the variance coefficient

**Lemma 1 (all cross-arm derivatives).** At any interior optimum,

\[
\frac{\partial p_i}{\partial\mu_j}=H_{ij}(p).
\tag{3.1}
\]

For the scaled regularizer `lambda F`, the Jacobian is `H/lambda`.

**Proof.** The first-order conditions are `mu_i=f'(p_i)+tau`. Differentiation
gives `dp_i=d_i(dmu_i-dtau)`. Summing the differentials and using `sum dp_i=0`
gives `dtau=(sum_j d_j dmu_j)/S`. Substitution gives (3.1). The constrained
Hessian is positive definite on the tangent space, so the implicit-function
calculation is valid. The scaled case follows by the same calculation. QED.

For fixed `p`, independent Gaussian perturbations with variances
`sigma^2/(T p_j)` therefore produce the following exact infinitesimal limit:
if `mu` has optimum `p` and `Z_j` have those variances, then

\[
\lim_{\varepsilon\downarrow0}
\frac{\operatorname{Var}\{T p_{f,i}(\mu+\varepsilon Z)\}}
     {\varepsilon^2}
=\sigma^2T\sum_j\frac{H_{ij}(p)^2}{p_j}.
\tag{3.2}
\]

The delta-method step follows directly from differentiability on a fixed
neighborhood and Gaussian tails: on that neighborhood use a uniform bound on
the derivative and the first-order remainder; outside it, the allocation is
bounded by one and the Gaussian tail is exponentially small in `1/epsilon^2`.
This gives convergence in second mean and hence of variances. For `lambda F`
the right side is divided by `lambda^2`.

Equation (3.2) is a local, fixed-experiment statement. Sampling each arm exactly
`T p_j` times requires knowing `p`; data-driven allocation and sequential
stopping introduce extra obligations. In particular, (3.2) is not an
Efron--Stein certificate for a bandit policy.

## 4. A mixed regularizer attains square-root-logarithmic cost

For `alpha>0`, take

\[
f_\alpha(t)=\frac{t^2}{2}+\alpha t\log t,\qquad f_\alpha(0)=0.
\tag{4.1}
\]

Then

\[
h_\alpha(t)=\frac{t}{t+\alpha}.
\tag{4.2}
\]

**Theorem 2 (upper bound for the entire simplex).** For every `K>=2`,

\[
B_K(f_\alpha)\le\frac12+\alpha\log K,
\qquad C_K(f_\alpha)\le\frac1\alpha.
\tag{4.3}
\]

Consequently, with `alpha=1/log K`,

\[
B_K(f_\alpha)\sqrt{C_K(f_\alpha)}
\le\frac32\sqrt{\log K}.
\tag{4.4}
\]

**Proof of the bias bound.** Convexity gives
`gradient F(p) dot (e_i-p) <= F(e_i)-F(p)`. Here `F(e_i)=1/2`, while Jensen's
inequality and `sum p_i^2>=1/K` give
`F(p)>=1/(2K)-alpha log K`. Apply this to a maximal coordinate of `p`, which
also maximizes `f_alpha'(p_i)`, and discard the favorable `1/(2K)` term.

**Proof of the full row bound.** Put `d_j=p_j/(p_j+alpha)`, so `0< d_j<1` and

\[
\frac{d_j^2}{p_j}\le\frac{d_j}{\alpha}.
\]

Using all diagonal and off-diagonal entries, rather than just the own-arm one,

\[
\begin{split}
\sum_j\frac{H_{ij}^2}{p_j}
&=\frac{d_i^2(1-d_i/S)^2}{p_i}
  +\frac{d_i^2}{S^2}\sum_{j\ne i}\frac{d_j^2}{p_j}\\
&\le\frac1\alpha\left\{
d_i(1-d_i/S)^2+\frac{d_i^2(S-d_i)}{S^2}\right\}\\
&=\frac{d_i}{\alpha}(1-d_i/S)\le\frac1\alpha.
\end{split}
\tag{4.5}
\]

This proves (4.3) and (4.4). QED.

The map itself can be evaluated by a one-dimensional multiplier solve:

\[
p_i+\alpha\log p_i=\mu_i-\tau-\alpha,
\qquad \sum_i p_i=1.
\tag{4.6}
\]

The left side is strictly increasing from minus infinity to `1`, and the
sum of the inverse branches is strictly decreasing in `tau`, so the required
multiplier is unique. This defines a concrete smooth map; its availability
does not supply the unproved sequential implementation.

## 5. A matching lower bound over all decreasing-curvature separable penalties

**Theorem 3 (a short proof for decreasing curvature).** For `K>=7`,
every `f` satisfying Section 2 for which `h` is nondecreasing obeys

\[
B_K(f)^2 C_K(f)\ge
\frac1{384}\log\frac{K-1}{2}.
\tag{5.1}
\]

Together with (4.4), this proves

\[
\inf_f B_K(f)\sqrt{C_K(f)}=\Theta(\sqrt{\log K})
\quad\text{as }K\longrightarrow\infty
\tag{5.2}
\]

over this decreasing-curvature subclass. Dimension-dependent `f` are allowed in
the infimum and in the lower bound.

**Proof.** Write `B=B_K(f)` and `C=C_K(f)`. If either is infinite the claim is
immediate; `B>0` by strict convexity. Hence suppose both are finite. Since `h`
is nondecreasing, it has a nonnegative limit at zero. This limit must be zero:
otherwise let one coordinate tend to zero while keeping at least two others
in a compact interior interval. Some off-diagonal `H_ij` stays bounded away
from zero while its denominator `p_j` tends to zero, forcing `C=infinity`.

We can therefore use simplex boundary limits in the row formulas, with zero
coordinates contributing zero to `d` and `S`. To lower-bound a row sum it
suffices to retain its nonzero-coordinate terms; any omitted small-coordinate
terms are nonnegative. In the bias formula, `t f'(t)->0` at zero: this follows
from finiteness of the convex function at zero and integrability and
monotonicity of its derivative. Thus boundary limits are legitimate for the
specific bias values below. All displayed boundary vectors can alternatively
be approached by strictly positive vectors and the same inequalities follow
by a limit.

Set

\[
h_0=h(1/4)>0.
\]

At the vector with four equal coordinates `1/4`, a retained row has diagonal
entry `3h_0/4` and three off-diagonal entries `-h_0/4`. Hence

\[
C\ge3h_0^2.
\tag{5.3}
\]

At the vector with one coordinate `1/4` and six coordinates `1/8`, monotonicity
of `h` gives

\[
\begin{split}
B&\ge\frac34\{f'(1/4)-f'(1/8)\}\\
 &=\frac34\int_{1/8}^{1/4}\frac{dt}{h(t)}
 \ge\frac{3}{32h_0}.
\end{split}
\tag{5.4}
\]

We next prove the pointwise estimate, for `0< t<=1/4`,

\[
h(t)\le\max\left\{\frac{h_0}{K-2},\frac{18Ct}{h_0}\right\}.
\tag{5.5}
\]

It is immediate if `h(t)< h_0/(K-2)`. It is also immediate when
`h(t)<=2h_0 t`, by (5.3). In the remaining case put

\[
m=\left\lfloor\frac{h_0}{h(t)}\right\rfloor.
\]

Because `h(t)<=h_0` and `h(t)>=h_0/(K-2)`,
`1<=m<=K-2`. Moreover

\[
\frac{h_0}{2}\le m h(t)\le h_0,
\qquad mt\le\frac{h_0t}{h(t)}<\frac12.
\tag{5.6}
\]

Use the probability vector having `m` coordinates equal to `t`, two equal
coordinates `a=(1-mt)/2`, and any remaining coordinates zero. Then
`1/4< a<1/2` and `h_a=h(a)>=h_0`. Its total reciprocal curvature satisfies

\[
S=2h_a+m h(t)\le3h_a.
\]

In a row corresponding to one of the two `a` coordinates, retaining just the
`m` small-coordinate terms yields

\[
C\ge \frac{h_a^2}{S^2}\frac{m h(t)^2}{t}
\ge\frac{h_0h(t)}{18t}.
\tag{5.7}
\]

Rearrangement proves (5.5).

Finally use the probability vector with one coordinate `1/2` and `K-1`
coordinates

\[
t_0=\frac1{2(K-1)}.
\]

For every `t in [t_0,1/4]`, (5.3) implies
`18Ct/h_0 >= h_0/(K-2)`, so (5.5) reduces to
`h(t)<=18Ct/h_0`. Therefore

\[
\begin{split}
B&\ge\frac12\{f'(1/2)-f'(t_0)\}\\
 &\ge\frac12\int_{t_0}^{1/4}\frac{dt}{h(t)}\\
 &\ge\frac{h_0}{36C}\log\frac{K-1}{2}.
\end{split}
\tag{5.8}
\]

Multiplying the two nonnegative bounds (5.4) and (5.8) gives
`B^2 C >= (1/384) log((K-1)/2)`, as asserted. QED.

## 5A. Removing the curvature-shape hypothesis

**Theorem 4 (all separable penalties).** Let `K>=3` and let `f` satisfy just
the hypotheses of Section 2, without any monotonicity assumption on `h`. Then

\[
B_K(f)^2 C_K(f)\ge\frac1{288}W\left(\frac{9(K-1)}8\right),
\tag{5A.1}
\]

where `W` is the nonnegative inverse of `z -> z exp z`. Consequently (5.2)
holds over **all** finite continuous separable `C^2` penalties satisfying
`f''(t)>0` on `(0,1)`, including dimension-dependent and nonmonotone-curvature
choices. This is the class of Section 2; strict convexity without positive
second derivative is not an additional class claimed here.

**Proof.** As before it suffices to consider `0< B,C< infinity`. First, finiteness
of `C` implies

\[
\lim_{t\downarrow0}h(t)=0
\tag{5A.2}
\]

even without monotonicity. To see this, suppose `t_l ->0` and `h(t_l)>=e>0`.
Use a probability vector containing one fixed coordinate `a=1/4`, `K-2`
coordinates equal to `t_l`, and a last coordinate `3/4-(K-2)t_l`. In a row
associated with a small coordinate, write `R` for the sum of all reciprocal
curvatures except that coordinate. Since `R>=h(1/4)`,

\[
H_{jj}=\frac{h(t_l)R}{h(t_l)+R}
\ge\frac{e h(1/4)}{e+h(1/4)}>0.
\]

The term `H_jj^2/t_l` then diverges, contradicting finite `C`. This proves
(5A.2) and permits the same boundary-limit arguments as before. Again
`t f'(t)->0` follows from finiteness of the convex function at zero.

The bias at the vector `(1/2,1/4,1/4,0,...)` gives

\[
\frac12\int_{1/4}^{1/2}\frac{dt}{h(t)}\le B.
\tag{5A.3}
\]

The interval has length `1/4`. Hence there exists
`a_0 in [1/4,1/2]` with

\[
h_0=h(a_0)\ge\frac1{8B}.
\tag{5A.4}
\]

The vector `(a_0,a_0,1-2a_0,0,...)` has at least two reciprocal curvatures
equal to `h_0`. Therefore a row at one of those coordinates has
`H_ii>=h_0/2`, giving

\[
C\ge\frac{h_0^2}{4a_0}\ge\frac{h_0^2}{2}.
\tag{5A.5}
\]

Set `a=h_0^2/(8C)`, so `0< a<=1/4`. We claim that, for `0< t<=a`,

\[
h(t)\le\max\left\{\frac{h_0}{K-2},\frac{18Ct}{h_0}\right\}.
\tag{5A.6}
\]

First, `h(t)>=h_0` is impossible in this interval. At the vector
`(a_0,1-a_0-t,t,0,...)`, the small-coordinate diagonal entry would be at least
`h_0/2` because the sum of the other reciprocal curvatures is at least `h_0`.
It would follow that
`C>=h_0^2/(4t)>=2C`, a contradiction. Thus `h(t)< h_0`.

If `h(t)< h_0/(K-2)`, (5A.6) is immediate. If `h(t)<=4h_0t`, it follows from
(5A.5), since `4h_0t<=8Ct/h_0`. In the remaining case let
`m=floor(h_0/h(t))`. Then `1<=m<=K-2`,
`h_0/2<=m h(t)<=h_0`, and `mt<=h_0t/h(t)<1/4`.
Use the vector with coordinates `a_0`, `b=1-a_0-mt`, and `m` copies of `t`,
with any remaining coordinates zero. Both `a_0` and `b` are at least `1/4`.
Let `h_*` be the larger of `h(a_0)` and `h(b)`. It satisfies `h_*>=h_0`,
while the total reciprocal curvature is at most `3h_*`. Retaining just the
small-coordinate terms in the row corresponding to `h_*` gives

\[
C\ge\frac{m h(t)^2}{9t}\ge\frac{h_0h(t)}{18t}.
\]

This proves (5A.6), without using monotonicity anywhere.

Let `t_0=1/[2(K-1)]` and `X=B^2C`. If `a<=t_0`, then
(5A.4) implies `X>=(K-1)/256`. In particular
`288X>=log((K-1)/(256X))` holds, since its right side is nonpositive.

If `a>t_0`, then for every `t in [t_0,a]`, (5A.5) gives
`18Ct/h_0>=h_0/(K-2)`. Integrating (5A.6), using the bias at the vector
`(1/2,t_0,...,t_0)`, and then (5A.4), yields

\[
\begin{split}
B&\ge\frac12\int_{t_0}^{a}\frac{dt}{h(t)}
\ge\frac{h_0}{36C}
 \log\frac{h_0^2(K-1)}{4C},\\
X&\ge\frac1{288}\log\frac{h_0^2(K-1)}{4C}
\ge\frac1{288}\log\frac{K-1}{256X}.
\end{split}
\tag{5A.7}
\]

The logarithm in the first line is positive because `a>t_0`; this justifies
the multiplication by the lower bound `B h_0>=1/8` in the second line.
We have proved in both cases

\[
288X\ge\log\frac{K-1}{256X}.
\]

Exponentiating, multiplying by `288X`, and using monotonicity of
`z exp z` on the positive half-line give
`288X>=W(9(K-1)/8)`. This proves (5A.1). The familiar elementary bounds
`log x-log log x <= W(x)<=log x` for sufficiently large `x` (obtained by
substitution into `z exp z`) give the stated logarithmic order. QED.

## 6. The Shannon benchmark and the cross-arm obstruction

For `f(t)=t log t`, we have `h(t)=t` and

\[
\sum_j H_{ij}^2/p_j=p_i(1-p_i),\qquad C_K(f)=1/4.
\tag{6.1}
\]

Its exact bias is

\[
B_K(f)=W((K-1)/e),
\tag{6.2}
\]

where `W` is the nonnegative inverse of `z -> z exp z`. To prove (6.2), fix the
largest coordinate `a`. Entropy is maximized when the other coordinates equal
`(1-a)/(K-1)`, so the bias maximum reduces to
`(1-a)log((K-1)a/(1-a))`, `a in [1/K,1]`. The derivative vanishes precisely
when `log((K-1)a/(1-a))=1/a`. With `z=(1-a)/a` this is
`z exp z=(K-1)/e`, and the objective is `z`. The boundary values are zero and
the derivative changes sign only once, proving the maximum. This elementary
softmax calculation is a comparison, not a priority claim.

Thus entropy has bias-sensitivity product asymptotic to `(1/2)log K`, whereas
Theorems 2 and 4 establish a strict order improvement to `sqrt(log K)` for the
specified surrogate. The lower bound also rules out a dimension-free product
within the entire smooth separable class of Section 2; no curvature-shape
assumption is needed after Theorem 4.

For comparison, the bounded `3/2`-power penalty gives `h(t)` proportional to
`sqrt(t)`. At vectors with one mass near one and very many sufficiently small
positive coordinates, the off-diagonal part of a row can grow with the number
of tiny arms even though its own-coordinate term is bounded. Formula (3.1)
pinpoints the missing term in an own-arm-only stability argument.

## 6A. An exact finite-horizon information bridge for adaptive Gaussian policies

The local coefficient in (2.5) has an exact necessary interpretation for
adaptive policies, separately from the sufficient infinitesimal interpretation
(3.2). The direction of the inequality is essential.

Consider any fixed-horizon randomized bandit policy with `K` independent arm
streams, arm `j` distributed as `N(mu_j,sigma^2)`, where `sigma>0` is known.
Its action kernels and private randomization are independent of the unknown
mean vector. Write `N_j` for terminal counts and `p_j(mu)=E_mu N_j/T`.

**Lemma 5 (multivariate adaptive score constraint).** At every finite mean
vector with `p_j(mu)>0` for all `j`,

\[
\sigma^2 T\sum_{j=1}^K
\frac{(\partial_{\mu_j}p_i(\mu))^2}{p_j(\mu)}
\le\operatorname{Var}_{\mu}(N_i),\qquad 1\le i\le K.
\tag{6A.1}
\]

The assertion is pointwise, so it also holds on any open bounded mean domain
used to stay inside a prescribed moment class. The policy need not have a
symmetric Jacobian or arise from any regularizer.

**Proof.** The score of the complete observed history with respect to `mu_j`
is

\[
Z_j=\frac1{\sigma^2}\sum_{t=1}^T
\mathbf1_{\{A_t=j\}}(X_t-\mu_j).
\tag{6A.2}
\]

At each time the action is determined before observing the next reward, so
these are martingale sums. Their means are zero and

\[
\operatorname{Cov}(Z_j,Z_k)
=\mathbf1_{\{j=k\}}\frac{E_\mu N_j}{\sigma^2}.
\tag{6A.3}
\]

Distinct-time products vanish by conditioning on the later pre-reward
history; same-time products for different arms vanish because an action has
only one label. Likelihood differentiation gives

\[
\partial_{\mu_j}E_\mu N_i
=E_\mu[N_i Z_j].
\tag{6A.4}
\]

For completeness, differentiation is justified even for arbitrary measurable
action kernels: those kernels cancel from the Gaussian likelihood ratio,
the horizon is finite and `0<=N_i<=T`; the adaptive Gaussian score has a
uniform exponential-moment bound on every compact mean neighborhood by
conditioning successively on the past. This supplies an integrable local
dominating function for the likelihood derivative. Independent private seeds
can be included in the observed history without changing the score.

Project the centered variable `N_i-E N_i` onto the mutually orthogonal
variables `Z_j`. Nonnegativity of the variance of the residual gives

\[
\operatorname{Var}_\mu(N_i)\ge
\sigma^2\sum_j
\frac{(\partial_{\mu_j}E_\mu N_i)^2}{E_\mu N_j}.
\]

Substitute `E N_j=T p_j` to obtain (6A.1). If a mean count is zero, its score
is zero and its corresponding derivative is zero; it can be omitted. QED.

In particular, if a policy's **expected allocation map** agrees on an open
mean domain with the optimizer of `mu dot p-lambda F(p)`, then (6A.1) implies

\[
\operatorname{Var}_\mu N_i\ge
\frac{\sigma^2 T}{\lambda^2}
\sum_j\frac{H_{ij}(p_f(\mu/\lambda))^2}
              {p_{f,j}(\mu/\lambda)}.
\tag{6A.5}
\]

Thus the rowwise coefficient is an exact necessary local variance requirement
for that specified mean response, not an artifact of a guessed independent
estimation model. Equation (6A.5) is **not** a sufficient upper variance bound.
The supremum `C_K` from Theorem 4 cannot automatically be substituted on a
bounded mean domain: its witness proportions might require score vectors
outside that domain. Nor is a causal policy realizing a prescribed smooth mean
response established here. These two issues preclude converting Theorem 4 into
an all-policy minimax regret bound by a formal substitution.

For comparison with nonseparable maps, Gaussian perturb-and-max supplies a
classical smooth response of bias at most `tau sqrt(2 log K)` and row
sensitivity at most `1/tau^2`: its allocation probabilities are the gradient of
the Gaussian-smoothed maximum, so their Jacobian is symmetric. The row
coefficient is then the Fisher information of the categorical winner when one
coordinate mean is varied. Data processing bounds it by the information
`1/tau^2` of that Gaussian coordinate. This observation is an established
Gaussian-smoothing comparison, not a new causal construction or a priority
claim. The new theorem above is the matching sharp-order obstruction for all
the specified separable penalties.

## 7. Necessary information and causal sufficiency

The following inference is **not** justified: choose
`lambda proportional to sigma sqrt(T C_K)/s`, combine the bias bound with
(3.2), and declare a bandit policy feasible. Equation (3.2) presumes independent
Gaussian mean noise at deterministic oracle sampling proportions. Real counts
are adaptive and depend on the same rewards; heavy-tail clipping introduces
bias, and running lower envelopes can have abrupt drops. A causal
variance argument must therefore be proved separately. Part VIII provides
one for its stated Poincaré reward class. Extending that argument to the
general clipped heavy-tail model remains unresolved.

One concrete algorithmic candidate is the mixed deterministic count penalty

\[
I_i(n)=U_i(n)-\lambda n/T
       +(\lambda/\log K)\log(T/n).
\tag{7.1}
\]

Its smooth mean-field stationarity corresponds to (4.6), but the old
coordinatewise influence proof uses only the entropy curvature and therefore
loses `log K` again. The exact matrix estimate (4.5) depends on how all other
arms respond to a common multiplier. Existing running-min envelopes may have
arbitrarily steep downward jumps, so their response is not the smooth map
`H`. This part alone does not extend the map bound to those envelopes.
Part VIII instead analyzes a continuous interpolation of the realized
lower envelopes and controls its effective curvature and complete data
gradient under additional reward-law hypotheses.

The classification supplies an order-optimal continuous target within the
stated separable class. It is not a minimax logarithmic lower bound for all
sequential policies; the general growing-arm logarithmic gap remains open.

---

# Part III. Exact Gaussian integer-output estimation

## G1. Experiment and exact pointwise solution

Observe independent variables \(X_1,\ldots,X_n\sim N(\theta,\sigma^2)\), where \(\sigma>0\) is known and the allowed parameter set \(\Theta\subseteq\mathbb R\) contains a nonempty open interval \(I\). An estimator \(Z\) takes values in \(\mathbb Z\) and uses one fixed Markov kernel from the data to \(\mathbb Z\), the same for every \(\theta\in\Theta\). Equivalently, it may use auxiliary randomness independent of the data whose law also does not depend on \(\theta\). It is unbiased and has finite second moment at every \(\theta\in\Theta\). The set \(\Theta\), and in particular \(I\), may be bounded. Put \(\tau=\sigma/\sqrt n\) and write \(g(x)=\{x\}(1-\{x\})\), with fractional part in \([0,1)\).

**Theorem G1 (pointwise optimal integer experiment).** Every such estimator satisfies, at every \(\theta\in\Theta\),
\[
 \operatorname{Var}_\theta Z\ge \tau^2+\mathbb E g(\theta+\tau W),\qquad W\sim N(0,1).
 \tag{G1}
\]
There is one estimator attaining all these inequalities simultaneously: after computing \(Y=\overline X\), output \(\lfloor Y\rfloor+1\) with probability \(\{Y\}\), and \(\lfloor Y\rfloor\) otherwise. Consequently, writing \(\mathcal U_\Theta\) for the stated class, the infimum of the worst-parameter variance is exactly
\[
 V_\Theta(\tau):=\inf_{Z\in\mathcal U_\Theta}\sup_{\theta\in\Theta}
 \operatorname{Var}_\theta Z
 =\tau^2+\sup_{\theta\in\Theta}\mathbb E g(\theta+\tau W).
 \tag{G2a}
\]
Define the unrestricted-phase value
\[
 V(\tau)=\tau^2+\mathbb E g(1/2+\tau W).
 \tag{G2}
\]
Then \(V_\Theta(\tau)\le V(\tau)\). Equality holds whenever \(\overline\Theta\) contains a half-integer; in particular, it holds if \(\overline I\cap(1/2+\mathbb Z)\ne\varnothing\). More generally, the exact equality condition is
\[
 \inf_{\theta\in\Theta}\operatorname{dist}(\theta,1/2+\mathbb Z)=0.
 \tag{G2b}
\]
For bounded \(\Theta\), this is equivalent to its ordinary closure containing a half-integer. The phase condition is needed for the worst-parameter value \(V\), not for the pointwise optimality (G1). No corresponding optimality is claimed for biased estimators, parameter sets without a nonempty open interval, unknown variance, non-Gaussian experiments, or causal bandit allocation.

**Proof.** The residual Gaussian vector \((X_i-\overline X)_{i=1}^n\) is independent of \(\overline X\), and its law does not depend on \(\theta\). The same is true of the auxiliary randomization. Integrating over this common residual-and-randomization kernel defines a parameter-independent measurable function \(m(y)=\mathbb E[Z\mid\overline X=y]\). All normal location densities are positive, so a common version may be used. Finite second moment at any one parameter makes the conditional first and second moments finite for Lebesgue-almost every \(y\); finite second moment at each \(\theta\in\Theta\) supplies the required integrability under that parameter. Unbiasedness gives \(\mathbb E_\theta m(Y)=\theta=\mathbb E_\theta Y\) for every \(\theta\in\Theta\).

For completeness on the open interval, let \(b(y)=m(y)-y\). Choose \(\theta_0\in I\) and \(\delta>0\) such that \((\theta_0-\delta\tau^2,\theta_0+\delta\tau^2)\subseteq I\), and define the finite signed measure
\[
 d\nu(y)=b(y)\exp[-(y-\theta_0)^2/(2\tau^2)]\,dy.
\]
For every real \(t\) with \(|t|<\delta\), completing the square gives
\[
 \int e^{ty}\,d\nu(y)
 =\sqrt{2\pi}\tau e^{t\theta_0+t^2\tau^2/2}
   \mathbb E_{\theta_0+t\tau^2}b(Y)=0.
\]
The analogous integral against \(|\nu|\) is finite, because \(b(Y)\) is absolutely integrable under the shifted parameter \(\theta_0+t\tau^2\in I\). Therefore the bilateral Laplace transform \(F(z)=\int e^{zy}\,d\nu(y)\) is holomorphic on the connected strip \(|\operatorname{Re}z|<\delta\). To justify this assertion, on every compact subset of the strip choose two slightly more extreme real arguments still in the strip; their absolute exponential integrability dominates the integrand and its derivatives. Since \(F\) vanishes on the real interval \((-\delta,\delta)\), the identity theorem makes it zero throughout the strip, hence on the entire imaginary axis. Uniqueness of Fourier transforms of finite signed measures now gives \(\nu=0\). The Gaussian weight is strictly positive, so \(m(y)=y\) for Lebesgue-almost every \(y\), and hence almost surely under every parameter in \(\Theta\). This proves the completeness step using only unbiasedness and integrability on \(I\); no extension of the estimator's integrability outside \(\Theta\) is assumed.

If an integer random variable \(J\) has mean \(y\) and \(k=\lfloor y\rfloor\), then \((J-k)(J-k-1)\ge0\) pointwise. Taking expectations and subtracting \(y^2\) yields
\[
 \operatorname{Var}J\ge(y-k)(k+1-y)=g(y).
\]
Equality holds exactly when \(J\) is supported on \(\{k,k+1\}\); the mean fixes the two probabilities, including the degenerate case of integer \(y\). Conditional application followed by total variance proves (G1), and adjacent stochastic rounding attains it simultaneously for every \(\theta\in\Theta\). Taking the supremum proves (G2a). Lemma G2 below identifies the half-integers as the only maximizing phases. Continuity and periodicity then give (G2b): approaching those phases suffices, while a positive distance from them puts all permitted phases in a compact set with strictly smaller maximum. QED.

## G2. The maximum and two exact representations

**Lemma G2 (half-integer maximum).** For every \(\tau>0\), the periodic function \(x\mapsto\mathbb E g(x+\tau W)\) is strictly increasing on \((0,1/2)\), symmetric about both \(0\) and \(1/2\), and has its maxima exactly at \(1/2+\mathbb Z\).

**Proof.** Periodicity and the two symmetries follow from those of \(g\). Let \(u(x,t)\) be its convolution with a centered Gaussian of variance \(2t\), so \(t=\tau^2/2>0\). The derivative \(w=\partial_xu\), restricted to \(0< x<1/2\), solves \(\partial_t w=\partial_x^2w\) with zero boundary values and initial value \(1-2x\). This follows either by differentiating the periodic Gaussian convolution of the bounded weak derivative of \(g\), or by its Fourier series. The initial value is positive in the open interval. The positive Dirichlet heat kernel therefore gives \(w(x,t)>0\). The harmless mismatch at the left endpoint at time zero is allowed for bounded initial data and does not affect the heat-kernel identity at positive times. This proves the asserted monotonicity and the unrestricted-phase maximum in (G2). QED.

The Fourier series of the continuous periodic parabola is
\[
 g(x)=\frac16-\frac1{\pi^2}\sum_{k=1}^\infty\frac{\cos(2\pi kx)}{k^2}.
\]
Absolute convergence permits convolution term by term, so
\[
 V(\tau)=\tau^2+\frac16-\frac1{\pi^2}\sum_{k=1}^\infty\frac{(-1)^k e^{-2\pi^2k^2\tau^2}}{k^2}.
 \tag{G3}
\]
For small \(\tau\), a nonnegative alternative avoids cancellation. If \(z\in[k-1/2,k+1/2]\), \(k\ge0\), then
\[
 g(1/2+z)-(1/4-z^2)=2kz-k^2
 =2\sum_{j=0}^\infty(z-j-1/2)_+.
\]
Symmetry, \(\mathbb E(\tau W)^2=\tau^2\), and monotone convergence imply
\[
 V(\tau)-\frac14
 =4\sum_{j=0}^\infty\mathbb E(\tau W-j-1/2)_+
 =4\sum_{j=0}^\infty\left[\tau\varphi\!\left(\frac{j+1/2}{\tau}\right)
 -(j+1/2)\overline\Phi\!\left(\frac{j+1/2}{\tau}\right)\right],
 \tag{G4}
\]
where \(\varphi\) and \(\overline\Phi\) are the standard normal density and upper tail. The displayed pointwise identity also holds for \(0\le z<1/2\), with both sides zero; negative \(z\) are handled by symmetry. Gaussian tail bounds justify finiteness of the series, independently of the nonnegative convergence argument.

## G3. Sharp exponential approach to the variance barrier

**Theorem G3 (exact critical information requirement).** The function \(E(\tau)=V(\tau)-1/4\) is continuous, strictly increasing from zero to infinity as \(\tau\) increases from zero to infinity. Moreover,
\[
 E(\tau)\sim \frac{16}{\sqrt{2\pi}}\tau^3e^{-1/(8\tau^2)}
 \qquad(\tau\downarrow0).
 \tag{G5}
\]
Let \(\tau_\varepsilon\) be its unique inverse at \(\varepsilon>0\), and let \(L=\log(1/\varepsilon)\). Then
\[
 \tau_\varepsilon^{-2}
 =8L-12\log L-8\log(2\sqrt\pi)+o(1)
 \qquad(\varepsilon\downarrow0).
 \tag{G6}
\]
For fixed known \(\sigma>0\), assume in addition that \(\overline I\) contains a half-integer, or more generally that \(\Theta\) satisfies (G2b). Then the exact smallest sample size in the class of Theorem G1 with \(\sup_{\theta\in\Theta}\operatorname{Var}_\theta Z\le1/4+\varepsilon\) is
\[
 n_{\min}=\max\{1,\lceil\sigma^2/\tau_\varepsilon^2\rceil\}.
 \tag{G7}
\]
The rounding of \(n_{\min}\) contributes an \(O(1)\) term if (G6) is used for a sample-size expansion. The \(o(1)\) in (G6) is an expansion of continuous information, not a claim about an integer sample size without rounding. Without (G2b), (G5)--(G6) still describe the unrestricted-phase function \(V\), but (G7) need not be the minimum for \(\Theta\); the correct optimal variance is (G2a). In particular, the \(1/4\) worst-parameter barrier and its exponentially small excess cannot be transferred unchanged to a bounded interval whose closure misses every half-integer.

**Proof.** For any \(a>0\), the function \(\tau\mapsto\mathbb E(\tau W-a)_+\) has derivative \(\varphi(a/\tau)>0\). Formula (G4), or dominated convergence on compact positive \(\tau\) intervals, gives continuity and strict increase. The limit at zero follows from Gaussian tails, and (G3) implies \(V(\tau)=\tau^2+1/6+o(1)\) at infinity, proving the range.

For fixed \(a>0\), two integrations by parts in the normal tail give
\[
 \tau\varphi(a/\tau)-a\overline\Phi(a/\tau)
 =\frac{\tau^3}{a^2}\varphi(a/\tau)
 \left[1+O(\tau^2/a^2)\right]
 \quad(\tau\downarrow0).
\]
The \(a=1/2\) term in (G4) gives the leading term in (G5). The sum of all terms with \(a\ge3/2\) is exponentially smaller: each stop-loss expectation is at most \(\tau\varphi(a/\tau)\), and their Gaussian sum divided by \(\tau^3e^{-1/(8\tau^2)}\) tends to zero. Put \(x=1/(8\tau^2)\). Equation (G5) becomes
\[
 \varepsilon=\frac1{2\sqrt\pi}x^{-3/2}e^{-x}(1+o(1)).
\]
Thus \(L=x+(3/2)\log x+\log(2\sqrt\pi)+o(1)\), which first gives \(x/L\to1\) and then
\(x=L-(3/2)\log L-\log(2\sqrt\pi)+o(1)\). This is (G6). Under the stated phase condition, (G2a)--(G2b) identify the optimal worst variance with \(V\); its monotonic inverse and the pointwise optimality in Theorem G1 prove (G7). QED.

## G4. Scaling, interpretation, and limits of the transfer

For outputs in \(h\mathbb Z\), unbiased for the same real mean, divide observations and output by \(h>0\). The parameter set becomes \(\Theta/h\), which contains the nonempty open interval \(I/h\). The optimal worst variance is generally
\[
 h^2 V_{\Theta/h}\!\left(\frac{\sigma}{h\sqrt n}\right)
 =\frac{\sigma^2}{n}
  +h^2\sup_{\theta\in\Theta}\mathbb E g\!\left(
      \frac\theta h+\frac{\sigma}{h\sqrt n}W\right).
\]
It equals \(h^2V(\sigma/(h\sqrt n))\) if and only if
\(\inf_{\theta\in\Theta}\operatorname{dist}(\theta,h(1/2+\mathbb Z))=0\), in particular if \(\overline I\) contains a midpoint of the lattice \(h\mathbb Z\). Under this additional phase condition, the intrinsic worst-parameter barrier is \(h^2/4\). For a target \(s^2>h^2/4\), put \(\varepsilon=(s^2-h^2/4)/h^2\); then the exact minimum sample size is \(\max\{1,\lceil\sigma^2/(h^2\tau_\varepsilon^2)\rceil\}\). At or below \(h^2/4\), no finite sample size attains the target when \(\sigma>0\) and this phase condition holds. Without the phase condition, use the general supremum formula above instead of this barrier or sample-size expression.

The result isolates a distinct statistical cost of requiring a continuously varying unbiased estimand to be represented by lattice-valued random outputs. It matches the exponential scale appearing in the near-critical allocation construction, but it is not an optimality statement for every allocation policy: terminal counts need not be unbiased estimators of a Gaussian location parameter. It also is not a claim to have invented randomized rounding or completeness. The literature comparison must distinguish this exact integer-output Gaussian decision problem from list replicability and from estimating an integer-valued *parameter* with a real-valued estimator.

All formulas above have self-contained arguments apart from the explicitly stated standard uniqueness and positive heat-kernel facts. No empirical diagnostic is used as a substitute for those arguments.

---

# Part IV. Complete established allocation theory

The following scientific text is preserved in full. Its description of its own contributions and open questions refers to that body of results; Parts I–III and VI–IX state subsequent extensions and their limits.

# Stable stochastic allocation under near-integrable tails

## A tail-modulus frontier and exact integer-budget transitions

Research manuscript, 27 November 2026. Written mathematical results; no kernel-checked formalization or external peer review is asserted.

### Abstract

We study stochastic allocation when the terminal number of pulls of every arm must have uniformly bounded standard deviation. For independent rewards satisfying a known constraint $\mathbb E\Phi(|X|/u)\le1$, where $\Phi$ is any continuous strictly increasing convex unbounded function normalized by $\Phi(0)=0$ and $\Phi(1)=1$, define
\[
\rho(a)=a\Phi^{-1}(1/a),\qquad
\psi(a)=\sup_{a\le b\le1}\sqrt{a/b}\,\rho(b).
\]
For $K$ arms, horizon $T$, and standard-deviation budget $s$, the constrained minimax regret is at least $(uT/128)\psi(\min\{1,\max\{K/T,T/s^2\}\})$. An explicit clipped Bernstein lower-envelope policy achieves the same modulus with only displayed logarithmic enlargements of its argument. The upper/lower ratio is bounded by a universal polylogarithmic factor. The envelope $\psi$ also characterizes iid absolute-error mean estimation up to universal constants, giving a common statistical scale for exploration and allocation stability. No monotonicity of $\Phi(x)/x^2$ is needed for this general result; if that ratio is nonincreasing, $\psi=\rho$ and sharper constants hold.

The bounds remove the additional polynomial arm-count loss of direct independent restarts and cover distributions with no finite moment of any order greater than one. For fixed $K$, sublinear constrained minimax regret is possible exactly when the gauge is superlinear and $s/\sqrt T\to\infty$. For known power moments $p_T\downarrow1$, the exact qualitative criterion becomes $((p_T-1)/p_T)\log^+(s_T^2/T)\to\infty$.

At the scale of individual terminal pulls, we independently determine the exact constrained value for every arm count and every horizon remainder, throughout $0\le s\le1/2$, under an explicit sufficient lower bound on the per-arm quota. The formula exhibits discontinuous budget transitions and is attained by jointly feasible one- and two-tournament quota laws. A supporting-slope condition transfers this result to nonpower tail gauges. We also identify $1/2$ as the exact universal threshold for bounded across-environment mean-count movement over all horizons. Under only a first absolute moment, we solve the exact all-horizon, all-budget problem for every $K$ by reducing adaptive experiments to a static integer-quota optimization. The two-arm full-budget rate and its previous exact first-moment boundary are retained with complete statements and proofs.

## 1. Scope and relationship to previous work

Allocation variability and its regret obstruction originate with Chen and Lu [1]. Wang, Ye and Zhong [2] establish a sharp-in-horizon sub-Gaussian trade-off and introduce the lower-envelope index, logarithmic stabilizer, offline prefix representation, and resampling influence argument used here. Those mechanisms, including the factor-nine prefix localization and predictable-visit variance accounting, are attributed to [2]. Our extension verifies a two-scale Bernstein radius, balances clipping bias and variance against the prescribed allocation budget, and proves a single tail-modulus law with many-arm lower bounds, near-integrability criteria, and exact arithmetic transitions.

Bubeck, Cesa-Bianchi and Lugosi [3] provide the finite-moment bandit foundation; Wei and Srivastava [4] supply the robust minimax theorem retained as an explicit input in the inherited two-arm argument. General superlinear moment classes already occur in best-arm identification [5], including near-linear logarithmic moments. Related work studies instance-optimal heavy-tail regret [6] and nonparametric regret tails [7]; neither objective is identified with the free worst-case allocation-SD budget here. The reward class alone is therefore not presented as new. The quantitative result here concerns a free uniform terminal-count standard-deviation budget and the same tail modulus at the competing scales $K/T$ and $T/s^2$. The statements concern known gauges and fixed horizons, not adaptation to an unknown moment assumption.

Modulus characterizations of statistical difficulty are classical [13,14], and Orlicz envelopes also appear in robustness [16]. Recent general-moment mean-estimation work [15] is a close predecessor whose accessible primary abstract includes near-linear moment classes. The explicit iid estimate below is supplied as a self-contained statistical interpretation of the sequential bound, not as a new general minimax principle.

For $p>1$, the macroscopic bounds retain logarithmic gaps and the microscopic exact theorem has an explicit sufficient horizon threshold. The exact minimax curve for arbitrary larger budgets is not determined. All worst-case functionals are separately maximized over the same model class; their worst environments may differ. Negative rewards are allowed, a substantive condition for the exact constants.



## 2. Model and statement

Let K>=2 and T>=1 be integers, let u>0, and fix 1< p<=2. Write r=(p-1)/p. Arm i supplies independent iid rewards with law P_i satisfying E|X_i|^p<=u^p. A policy is a fixed collection of nonanticipating stochastic action kernels, with private randomization independent of the reward array. Let N_i be the terminal count and mu_i the arm mean. Define

\[
R(\pi)=\sup_{(P_i)}\sum_{i=1}^{K}(\mu_* -\mu_i)\mathbb E N_i,
\qquad
S(\pi)=\sup_{(P_i)}\max_i\sqrt{\operatorname{Var}N_i},
\]
\[
\mathfrak R_{K,T,p,u}(s)=\inf_{\pi:S(\pi)\le s}R(\pi).
\]

All means lie in [-u,u]. Feasibility holds at s=0 by a fixed schedule. Since each count lies in [0,T], every policy satisfies S<=T/2. Thus budgets larger than T/2 have exactly the same feasible set as T/2, and all statements below use 0<=s<=T/2. If u=0, all rewards and regrets vanish and the value is zero for every s.

For s>0 set

\[
H=\max\{K/T,\;T/s^2\},\qquad
L=uT\min\{1,H^r\}.
\tag{P2.1}
\]

For s=0 define L=uT. For 2<=K<=T and s>0 also set

\[
\ell=\log(4K^2T^4),\qquad h=1+\log(T/K),\qquad g=1+\log K,
\]
\[
\eta=\max\left\{\frac{K\ell h}{T},\;\frac{4Tg^2}{s^2}\right\}.
\tag{P2.2}
\]

**Theorem 1 (growing-arm full-budget bounds).** For all K,T,p,u,s in the preceding range,

\[
\mathfrak R_{K,T,p,u}(s)\ge \frac{1}{32}L.
\tag{P2.3}
\]

If 2<=K<=T and s>0, there is an explicitly specified policy with S<=s and

\[
R\le 32uT\min\{1,\eta^r\}.
\tag{P2.4}
\]

For s=0 or K>T, a deterministic schedule gives R<=2uT. In particular the two bounds agree up to logarithmic factors throughout the parameter range. More explicitly, in the range 2<=K<=T and s>0, if

\[
D=\max\{\ell h,4g^2\},
\]

then eta<=D H, so (P2.3) and (P2.4) differ by at most 1024 D^r. The numerical constants do not depend on p in (1,2].

The distinction from independent restarts is material when K grows. Ignoring logarithms, the new upper rate is

\[
uT\min\{1,\max\{K/T,T/s^2\}^{r}\},
\]

whereas a direct restart of a K-arm minimax policy gives the larger active expression uT(KT/s^2)^r. The present theorem removes that additional polynomial K factor; it does not remove logarithms or improve the established two-arm polynomial exponent.

## 3. A finite-moment K-arm minimax lower bound

**Lemma 2 (exploration lower bound).** Every policy has

\[
R\ge\frac{uT}{8}\min\{1,(K/T)^r\}.
\tag{P3.1}
\]

**Proof.** On the all-zero instance choose an arm j with m=E_0 N_j<=T/K. Put

\[
\varepsilon=\min\{1/4,K/(4T)\},\qquad B=u\varepsilon^{-1/p}.
\]

Replace only arm j by (1-epsilon) delta_0+epsilon delta_B. All other arms remain zero. The p-th raw moment equals u^p, and the unique optimal arm has mean Delta=u epsilon^r.

Use the same policy randomization in the zero and modified experiments, and independently attach Bernoulli(epsilon) indicators to the successive potential observations of arm j. Until the first success, the observed histories agree. Conditional on the complete zero-instance action path, a success before the horizon occurs with probability 1-(1-epsilon)^{N_j^0}. Thus the probability of a first success is at most epsilon m. The terminal counts differ by at most T, and therefore

\[
\mathbb E_\varepsilon N_j\le m+T\varepsilon m.
\]

The regret on this instance is at least

\[
u\varepsilon^r T\left(1-\frac1K-\frac{T\varepsilon}{K}\right)
\ge\frac{uT}{4}\varepsilon^r.
\]

Here 1/K<=1/2 and T epsilon/K<=1/4. Finally epsilon=(1/4) min{1,K/T} and 4^{-r}>=1/2 because r<=1/2. This gives (P3.1). The argument also covers K>T and policies that skip some labels entirely. It is a direct proof of the usual heavy-tail exploration obstruction, not a new claim to that known mechanism. QED.

## 4. Allocation sensitivity without an arm-count loss

**Lemma 3 (aggregate allocation sensitivity).** For every K>=2, if R<=uT/32, then

\[
R S^{2r}\ge\frac{u}{16}T^{1+r}.
\tag{P4.1}
\]

**Proof.** Every policy has positive worst-case regret: at the first round choose a least-probable label as the deterministic +u arm and make all other arms -u. Its expected first-round loss is at least 2u(1-1/K)>0.

Set a=(16R/(uT))^{1/r} and B=u a^{-1/p}. The regret assumption gives 0< a<=1/4. Write P_q=(1-q) delta_0+q delta_B. At the instance with all K laws P_a, choose j with E N_j<=T/K. Keep arm j at P_a and simultaneously vary all K-1 other arms through P_q, q in [a/2,a]. All these laws remain in the allowed raw-moment class.

Let N_-=sum_{i!=j}N_i=T-N_j and G(q)=E_q N_-. At q=a, G(a)>=T(1-1/K)>=T/2. At q=a/2 all inferior arms have the same gap

\[
\Delta=(a/2)B=8R/T,
\]

so G(a/2)<=T/8. The finite-history likelihood score for the varying arms is

\[
Z_q=\sum_{t=1}^{T}\mathbf1\{A_t\ne j\}\frac{Y_t-q}{q(1-q)},
\qquad Y_t=X_t/B.
\]

The observable alphabet is finite. Differentiating finite-history probabilities, and then using the martingale-difference property of successive Bernoulli score increments, gives

\[
G'(q)=\operatorname{Cov}_q(N_-,Z_q),\quad
\mathbb E_q Z_q=0,\quad
\mathbb E_qZ_q^2=\frac{G(q)}{q(1-q)}.
\]

The crucial identity is Var(N_-)=Var(N_j)<=S^2. Aggregating the inferior labels does not introduce a sum of K variances. The same finite-history support is positive for every interior q; since G(a)>0, G stays positive. Cauchy–Schwarz therefore gives

\[
|\sqrt{G}\,'(q)|\le \frac{S}{2\sqrt{q(1-q)}}.
\]

The difference between the two endpoint square roots is at least sqrt(T)/(2 sqrt(2)). For a<=1/4,

\[
\int_{a/2}^{a}\frac{dq}{2\sqrt{q(1-q)}}
\le\frac{\sqrt a-\sqrt{a/2}}{\sqrt{1-a}}
\le\frac{\sqrt a}{2\sqrt2}.
\]

It follows that S>=sqrt(T/a). Substitute R=(uT/16)a^r to obtain (P4.1). The inherited two-arm score argument is retained; the added point is to vary all inferior laws together while measuring their total count through the single complement N_j. QED.

If R>uT/32, the linear lower branch holds automatically. Otherwise (P4.1), together with S<=s, yields

\[
R\ge\frac{uT}{32}\min\{1,(T/s^2)^r\},
\]

with the natural value uT/32 at s=0 (the small-regret branch is impossible there). Taking the maximum of this bound and Lemma 2 proves (P2.3).

## 5. Truncation and the stabilized Bernstein algorithm

Assume 2<=K<=T. The following construction is first analyzed for arbitrary B>0 and lambda>0. Let

\[
Y_{i,m}=\operatorname{clip}(X_{i,m},[-B,B]),\quad
\nu_i=\mathbb E Y_{i,m},\quad v=u^p B^{2-p}.
\]

The clipped reward arrays remain independent. Pointwise estimates give

\[
|\mu_i-\nu_i|\le b_B:=u^p B^{1-p},\quad
\operatorname{Var}(Y_{i,m})\le\mathbb E Y_{i,m}^2\le v,\quad
|\nu_i|\le u.
\tag{P5.1}
\]

Indeed, |x-clip(x)|<=|x|^p B^{1-p} and clip(x)^2<=B^{2-p}|x|^p. No finite second moment of X is used.

Let ell=log(4K^2 T^4) and define, for n>=1,

\[
q(n)=\sqrt{2v\ell/n}+\frac{2B\ell}{3n},\qquad b(n)=2q(n).
\tag{P5.2}
\]

Initialize with one observation of each arm, in a fixed order. Given n observations of arm i, set

\[
\overline Y_i(n)=\frac1n\sum_{m=1}^{n}Y_{i,m},\quad
U_i(n)=\min_{1\le k\le n}\{\overline Y_i(k)+b(k)\},
\]
\[
I_i(n)=U_i(n)+\lambda\log(T/n).
\tag{P5.3}
\]

At every remaining round choose the label with largest I_i at its current count, breaking exact ties by a fixed deterministic ordering of the labels. No fresh random choice is used in a tie. This is a legitimate nonanticipating policy with known p,u,T,B,lambda. It stores a running minimum and a clipped sum per arm.

The only difference from WYZ's index architecture needed for the proofs below is the two-scale Bernstein radius and the moment-dependent clipping threshold. WYZ's sub-Gaussian clipping choice, which makes bias negligible without much variance inflation, cannot simply be used for the present raw-moment class.

## 6. Concentration and the location of envelope minimizers

Let G be the event that every arm and every prefix n<=T obeys

\[
|\overline Y_i(n)-\nu_i|\le q(n)=b(n)/2.
\tag{P6.1}
\]

Bernstein's inequality applies with variance at most v and centered increment bounded by 2B. It gives probability at most 2 exp(-ell) for the failure of any fixed (i,n) bound in (P6.1). One may use the elementary form

\[
\Pr\left(\left|\frac1n\sum_{m=1}^{n}(Y_m-\mathbb EY_m)\right|
 >\sqrt{2v\ell/n}+\frac{2B\ell}{3n}\right)\le2e^{-\ell}.
\]

This follows from the usual bounded-increment exponential-moment estimate; the stated threshold is the standard Bernstein square-root-plus-linear bound. A union bound gives

\[
\Pr(G^c)\le2KT e^{-\ell}=\frac1{2KT^3}=:\epsilon.
\tag{P6.2}
\]

For k<=n, the radius satisfies

\[
b(k)\ge\sqrt{n/k}\,b(n),
\tag{P6.3}
\]

because its first summand scales as n^{-1/2} and its second as n^{-1}. On G, if k attains the minimum in U_i(n), then

\[
\nu_i+b(k)/2\le\overline Y_i(k)+b(k)
=U_i(n)\le\overline Y_i(n)+b(n)\le\nu_i+3b(n)/2.
\]

Thus b(k)<=3b(n), and (P6.3) implies

\[
k\ge n/9.
\tag{P6.4}
\]

The location argument remains valid for the entire Bernstein radius. It is not legitimate to replace the variance proxy by the range B in the final variance calculation: doing so loses the desired finite-moment exponent.

## 7. Offline representation and a single-observation influence bound

Fix the full clipped reward array. Since U_i is nonincreasing and lambda>0, each I_i(n) is strictly decreasing in n. Associate to the m-th pull of arm i the value I_i(m-1), with I_i(0)=+infinity. Order the KT items by decreasing value and the fixed label tie order. The online algorithm selects exactly the first T items. To see this, its initial items are precisely the K infinities. Subsequently the largest unselected item from each label is the first item after its selected prefix; selecting the largest current index therefore selects the next item of the global order. This induction also proves the required prefix property.

Let Y' be obtained by replacing coordinate (a,m) with an independent copy, and put delta=|Y'_{a,m}-Y_{a,m}|. All other coordinates are identical. On G(Y) intersect G(Y'), the envelope-minimizer bound (P6.4) and evaluation at each array's own minimizer give

\[
I'_a(n)=I_a(n)\quad(n< m),\qquad
|I'_a(n)-I_a(n)|\le9\delta/n\quad(n\ge m).
\tag{P7.1}
\]

All index sequences for labels other than a are unchanged.

Write n=N_a(Y) and n'=N_a(Y'). If n>n', there is an unchanged item selected under Y' but not under Y. Comparing that item's value with the last selected a-item under Y and the first unselected a-item under Y' gives

\[
I_a(n-1)\ge I'_a(n').
\]

If n-n'<=1 there is nothing to prove. Otherwise n-1>n'>=1. Monotonicity of U'_a and the stabilizer yield

\[
\lambda\log((n-1)/n')
\le I'_a(n')-I'_a(n-1)
\le I_a(n-1)-I'_a(n-1)
\le\frac{9\delta}{n-1}.
\]

The last inequality holds also when n-1< m, since the difference is then zero. The inequality log(x/y)>=(x-y)/x for x>=y>0 now gives n-n'-1<=9 delta/lambda. Interchanging arrays handles n'>n in the other orientation, so

\[
|N_a(Y)-N_a(Y')|\le1+9\delta/\lambda.
\tag{P7.2}
\]

Remove the a-items from the common ordered list. The selected items of all other labels form a prefix of that fixed remaining list, whose length is T-N_a. Consequently each other label's count changes by at most the change of N_a. Thus (P7.2) bounds every N_i, not merely N_a.

There is a further causal restriction. The event that the m-th observation of arm a is ever requested is determined before that observation is revealed. The two coupled algorithms have identical histories up to that request, so the request event J_{a,m} is the same for Y and Y'. It is measurable with respect to all other coordinates and independent of the pair (Y_{a,m},Y'_{a,m}). If the request never occurs, the entire histories coincide. Therefore, on the two good events,

\[
|N_i(Y)-N_i(Y')|
\le(1+9\delta/\lambda)\mathbf1_{J_{a,m}}.
\tag{P7.3}
\]

This causality statement is essential: an arbitrary data-dependent event involving the replaced observation could not be factored from delta.

## 8. A K-free allocation-variance certificate

Efron–Stein's independent-coordinate resampling inequality gives

\[
\operatorname{Var}N_i\le\frac12\sum_{a=1}^{K}\sum_{m=1}^{T}
\mathbb E\left[(N_i(Y)-N_i(Y^{(a,m)}))^2\right].
\]

For one coordinate, split into the event that both arrays are good and its complement. The complement has probability at most 2 epsilon; the count difference is at most T there. On the good part use (P7.3), then remove the good-event indicator. Independence of J_{a,m} from the replaced pair gives

\[
\mathbb E[(1+9\delta/\lambda)^2\mathbf1_{J_{a,m}}]
\le\left(1+\frac{9\sqrt{2v}}{\lambda}\right)^2\Pr(J_{a,m}).
\]

Here E delta^2=2 Var(Y_{a,m})<=2v, and Cauchy–Schwarz bounds E delta. Summing the visit probabilities gives exactly

\[
\sum_{a,m}\Pr(J_{a,m})=\sum_a\mathbb E N_a=T.
\]

The bad-event contribution after summing all KT coordinates is KT^3 epsilon=1/2. We have proved the uniform bound

\[
S^2\le\frac{T}{2}\left(1+\frac{9\sqrt{2v}}{\lambda}\right)^2+\frac12.
\tag{P8.1}
\]

There is no hidden K factor. The KT-coordinate tail sum has been included explicitly. Deterministic tie-breaking is why no separate conditional-variance term for a random permutation appears.

## 9. Regret accounting

On G, U_i(n)<=nu_i+3b(n)/2 and U_i(n)>=nu_i+b(n)/2. Since n<=T, the logarithmic stabilizer is nonnegative. The selected arm's index is at least the current index of an arm with maximal clipped mean nu_*. Hence every noninitial selection of arm i at its current count n obeys

\[
\nu_* -\nu_i\le\frac32 b(n)+\lambda\log(T/n).
\tag{P9.1}
\]

The K initial selections cost at most 2uK by (P5.1). For each realized terminal vector with N_i>=1, sum (P9.1) over the preceding count values n=1,...,N_i-1. The elementary sums give

\[
\sum_i\sum_{n=1}^{N_i-1}n^{-1/2}\le2\sum_i\sqrt{N_i}\le2\sqrt{KT},
\]
\[
\sum_i\sum_{n=1}^{N_i-1}\frac1n\le\sum_i(1+\log N_i)
\le K(1+\log(T/K))=Kh.
\]

For the stabilizer, integrate the decreasing function log(T/x) over [0,N_i] to obtain

\[
\sum_{n=1}^{N_i-1}\log(T/n)
\le N_i\left(1+\log(T/N_i)\right).
\]

Summing and using entropy <=log K gives

\[
\sum_i\sum_{n=1}^{N_i-1}\log(T/n)\le T(1+\log K)=Tg.
\tag{P9.2}
\]

The original mean gaps are at most the clipped gaps plus 2b_B. On G^c, original pseudo-regret is bounded by 2uT. Consequently

\[
R\le 2uK+6\sqrt{2v\ell KT}+2BK\ell h
+\lambda Tg+2u^pTB^{1-p}+2uT\epsilon.
\tag{P9.3}
\]

Every term is uniform over the original raw-moment class. This bound includes exploration initialization, both parts of the Bernstein radius, logarithmic regularization, clipping bias, and the failure probability.

## 10. Joint tuning and proof of the upper theorem

If eta>=1, use a deterministic schedule: S=0 and R<=2uT<=32uT min{1,eta^r}. The same schedule handles s=0 and K>T.

Suppose eta<1. Define

\[
B=u\eta^{-1/p},\qquad
v=u^pB^{2-p}=u^2\eta^{-(2-p)/p},\qquad
\lambda=18\sqrt{2vT}/s.
\tag{P10.1}
\]

Since eta>=4Tg^2/s^2 and g>=1, eta<1 implies s>2sqrt(T). From (P8.1),

\[
S^2\le\frac{T}{2}\left(1+\frac{s}{2\sqrt T}\right)^2+\frac12
=\frac T2+\frac{s\sqrt T}{2}+\frac{s^2}{8}+\frac12
\le\frac{s^2}{2}+\frac12\le s^2.
\]

The last step uses s^2>4T>=8. Thus the policy meets the stipulated budget on every instance.

Each contribution in (P9.3), after division by uT, is bounded by a numerical multiple of eta^r:

1. K/T<=eta<=eta^r, so initialization contributes at most 2 eta^r.
2. K ell/T<=eta, so the square-root term contributes at most 6sqrt(2) eta^r.
3. K ell h/T<=eta, so the linear Bernstein term contributes at most 2 eta^r.
4. g sqrt(T)/s<=sqrt(eta)/2, so the stabilizer contributes at most 9sqrt(2) eta^r.
5. The truncation term equals 2 eta^r.
6. Since epsilon=1/(2KT^3)<=K/T<=eta<=eta^r, the bad-event contribution is at most 2 eta^r.

The total is (8+15sqrt(2)) eta^r<32 eta^r. This proves (P2.4), with an absolute constant uniform in p. QED.



## 11. Admissible tail gauges

Let Phi:[0,infinity)->[0,infinity) satisfy:

1. Phi is continuous, strictly increasing, convex, unbounded, Phi(0)=0, and Phi(1)=1.
2. The ratio Phi(x)/x^2 is nonincreasing for x>0.

The optional additional assumption Phi(x)/x -> infinity will be called superlinearity. It is needed only when concluding that the rate tends to zero, not for the finite-sample theorem. The linear function Phi(x)=x and every power Phi(x)=x^p, 1<=p<=2, satisfy the displayed assumptions. The normalized near-linear function Phi(x)=x log(1+x)/log 2 also satisfies them and is superlinear.

Fix u>0 and use the reward class

\[
\mathcal P_{\Phi,u}=\{P:\mathbb E_P\Phi(|X|/u)\le1\}.
\]

All arm streams are independent and iid. Jensen's inequality gives E|X|<=u. For 0< a<=1 define

\[
\rho(a)=a\Phi^{-1}(1/a).
\tag{G1.1}
\]

Convexity and Phi(0)=0 imply that Phi(x)/x is nondecreasing; hence rho is nondecreasing in a. Also rho(1)=1 and a<=rho(a)<=1. For 0< c<=1 and 0< a<=1,

\[
\rho(ca)\ge \sqrt c\,\rho(a),
\tag{G1.2}
\]

To see this, put x=Phi^{-1}(1/a) and y=Phi^{-1}(1/(ca)). Then y>=x and ratio monotonicity gives Phi(y)/Phi(x)<=y^2/x^2. The left side equals 1/c, so y>=x/sqrt(c). This proves (G1.2). Superlinearity is equivalent to rho(a)->0 as a decreases to zero: put x=Phi^{-1}(1/a), so rho(a)=x/Phi(x).

## 12. Theorem 4: the general tail-modulus frontier

Define regret, terminal allocation variability and the constrained value as in Section 2, replacing the power-moment class by P_{Phi,u} for every arm. The metric remains the maximum over arms of their worst-case standard deviation. There are K>=2 arms and T>=1 rounds. Restrict 0<=s<=T/2 without loss of generality; larger budgets have the same feasible policies as T/2. The case u=0 is interpreted separately as all-zero rewards and zero regret.

Let

\[
A=\min\{1,\max\{K/T,T/s^2\}\},
\tag{G2.1}
\]

where A=1 when s=0. Then

\[
\mathfrak R_{K,T,\Phi,u}(s)\ge\frac{uT}{32}\rho(A).
\tag{G2.2}
\]

When 2<=K<=T and s>0 define ell,h,g and eta as follows:

\[
\ell=\log(4K^2T^4),\qquad h=1+\log(T/K),\qquad g=1+\log K,
\]
\[
\eta=\max\left\{K\ell h/T,\;4Tg^2/s^2\right\}.
\tag{G2.3}
\]

An explicit policy satisfies S<=s and

\[
R\le32uT\rho(\min\{1,\eta\}).
\tag{G2.4}
\]

For K>T or s=0, a fixed schedule gives R<=2uT. The constants in (G2.2)–(G2.4) are independent of the gauge Phi. For Phi(x)=x^p, rho(a)=a^{(p-1)/p}; thus this theorem contains the full growing-arm finite-moment rate, with the same lower constant 1/32.

No log-free result is claimed. Nevertheless this is not limited to replacing one power exponent by another: it transfers an arbitrary admissible tail gauge into a concrete allocation–regret modulus.

The logarithmic comparison can be made uniform over all these gauges. Put H=max{K/T,T/s^2} and D=max{ell h,4g^2}; then eta<=D H. From (G1.2),

\[
\rho(\min\{1,DH\})\le\sqrt D\,\rho(\min\{1,H\}).
\tag{G2.5}
\]

If H>=1 this is immediate. If DH<=1, apply (G1.2) with c=1/D. In the remaining case H<1< DH, use rho(H)>=sqrt(H)rho(1)=sqrt(H), so sqrt(D)rho(H)>=1. Thus the upper/lower ratio is at most 1024 sqrt(D), an explicit polylogarithmic factor with constants independent of Phi. Power gauges improve sqrt(D) to D^r by their exact homogeneity.

## 13. Exploration lower bound

On the all-zero instance choose j with E_0 N_j<=T/K. Set a=min{1,K/T}, epsilon=a/4, and B=u Phi^{-1}(1/epsilon). Make arm j equal to B with probability epsilon and zero otherwise; leave the other arms zero. The gauge constraint is exact:

\[
\varepsilon\Phi(B/u)=1.
\]

Its mean is Delta=u rho(epsilon). Under the same policy randomization, histories match the zero instance until the first rare observation from arm j. Exactly as in Lemma 2, that event has probability at most epsilon E_0 N_j. Hence E_j N_j<=T/K+T^2 epsilon/K<=T/K+T/4, and

\[
R\ge\frac{uT}{4}\rho(\varepsilon)
\ge\frac{uT}{8}\rho(\min\{1,K/T\}).
\tag{G3.1}
\]

The second inequality uses (G1.2). This proof covers K>T.

## 14. Variability lower bound by a shared rare-event path

For a feasible policy fix

\[
b=\min\{1,T/s^2\},\qquad a=\min\{1/4,T/s^2\},\qquad B=u\Phi^{-1}(1/a),
\tag{G4.1}
\]

with b=1 and a=1/4 at s=0. Let P_q=(1-q) delta_0+q delta_B, q in [a/2,a]. These laws satisfy E Phi(|X|/u)=q/a<=1. At the all-P_a instance choose a least-pulled label j. Keep its law P_a, and vary every other label through P_q. Let G(q)=E_q(T-N_j).

We have G(a)>=T/2. The finite-history Bernoulli score calculation is unaffected by the form of Phi. The score for all inferior observations has variance G(q)/(q(1-q)), and Var(T-N_j)=Var(N_j)<=s^2. Positivity of G on the interval follows from G(a)>0 and the shared finite-history support. Therefore

\[
|\sqrt{G}\,'(q)|\le\frac{s}{2\sqrt{q(1-q)}}.
\]

For a<=1/4 the integral estimate used in the proof of Lemma 3 and the choice of a give

\[
\sqrt{G(a/2)}\ge\sqrt{G(a)}-\frac{s\sqrt a}{2\sqrt2}
\ge\sqrt{T/2}-\frac{\sqrt T}{2\sqrt2}
=\frac{\sqrt T}{2\sqrt2}.
\]

At s=0 the same statement holds with a stronger estimate. Thus G(a/2)>=T/8 without assuming any upper bound on R. At q=a/2 every inferior arm has gap u rho(a)/2, so R>=uT rho(a)/16. Since a>=b/4, (G1.2) gives

\[
R\ge\frac{uT}{16}\rho(a)
\ge\frac{uT}{32}\rho(\min\{1,T/s^2\}).
\tag{G4.2}
\]

Combining (G3.1) and (G4.2), and using monotonicity of rho, proves (G2.2). This direct proof avoids a small-regret premise and an inverse-modulus argument; strict increase of rho and superlinearity are unnecessary. 

## 15. The two clipping inequalities

For any x>=1 set B=u x and a=1/Phi(x). For the saturated reward Y=clip(X,[-B,B]),

\[
|\mathbb EX-\mathbb EY|\le\frac{u x}{\Phi(x)}=u\rho(a),
\qquad
\operatorname{Var}Y\le\mathbb EY^2\le\frac{u^2x^2}{\Phi(x)}.
\tag{G5.1}
\]

To prove the bias bound, for z=|X|/u>x use monotonicity of Phi(z)/z to obtain z<=x Phi(z)/Phi(x); for z<=x the clipping error is zero. Since |X-Y|<=u z 1{z>x}, expectation gives the first inequality.

For the second, the pointwise inequality

\[
\min\{z,x\}^2\le\frac{x^2}{\Phi(x)}\Phi(z)
\tag{G5.2}
\]

holds for every z>=0. If z<=x, it follows from the assumed monotonicity of Phi(z)/z^2; if z>x, it follows from Phi(z)>=Phi(x). Integrating gives the second part of (G5.1).

This is the exact role of the at-most-quadratic gauge assumption. Omitting it invalidates the displayed second-moment proxy. No second moment is required of the untruncated X.

## 16. Upper bound by the already proved Bernstein sensitivity certificate

If eta>=1, use a deterministic schedule. Its regret is at most 2uT, while rho(1)=1. If eta<1, put

\[
x=\Phi^{-1}(1/\eta),\quad B=u x,\quad v=u^2\eta x^2,
\quad\lambda=18\sqrt{2vT}/s.
\tag{G6.1}
\]

Use the algorithm in Sections 5–9, with this B,v,lambda and with the same Bernstein radius. All assumptions of that proof hold by (G5.1): independent clipped rewards, |Y|<=B, variance at most v, and |E Y|<=E|X|<=u. The good-event probability is still epsilon=1/(2KT^3), and the exact proved variance estimate is

\[
S^2\le\frac T2\left(1+\frac{9\sqrt{2v}}\lambda\right)^2+\frac12.
\]

Since eta<1 implies s>2sqrt(T), the same calculation gives S<=s.

In the regret estimate (P9.3), replace the power-specific bias u^p B^{1-p} by u eta x. Every remaining inequality is numerical. The six terms, divided by uT, are bounded respectively by

\[
2\eta x,\quad6\sqrt2\eta x,\quad2\eta x,
\quad9\sqrt2\eta x,\quad2\eta x,\quad2\eta x.
\]

For initialization and the failure term use x>=1. Their sum is less than 32 eta x=32 rho(eta), proving (G2.4).

The proof has not imported a sub-Gaussian result into a heavy-tailed setting: the elementary clipping bounds verify exactly the variance and bias inputs in the separately proved Bernstein algorithm. Its lower-envelope and influence mechanism nevertheless remains attributed to WYZ, as specified in the opening attribution and Sections 5–9.

## 17. A concrete nonpower example

Take

\[
\Phi(x)=\frac{x\log(1+x)}{\log2}.
\tag{G7.1}
\]

It is continuous, strictly increasing, normalized, and convex; its second derivative is [1/(1+x)+1/(1+x)^2]/log2>0. The ratio Phi(x)/x^2=log(1+x)/(x log2) is decreasing because log(1+x)>x/(1+x) for x>0. It is superlinear.

For a tending to zero, let x=Phi^{-1}(1/a). The defining identity is x log(1+x)=(log2)/a. Taking logarithms gives log x+log log(1+x)=log(1/a)+log log2. The second term is o(log x), so log x/log(1/a)->1. Consequently

\[
\rho(a)=\frac{\log2}{\log(1+x)}
\sim\frac{\log2}{\log(1/a)}.
\tag{G7.2}
\]

Thus, for any polynomial regime with K/T and T/s^2 both tending to zero polynomially in T, the theorem yields

\[
\mathfrak R_{K,T,\Phi,u}(s)
=\Theta\!\left(\frac{uT}{\log\!\bigl(1/\max\{K/T,T/s^2\}\bigr)}\right).
\tag{G7.3}
\]

The constants in this Theta statement are absolute for a fixed polynomial regime bounded away from its critical exponent. The polylogarithmic inflation of eta changes the logarithmic denominator only by O(log log T), so it does not change this rate. No exact multiplicative constant is asserted. This near-integrable class is not covered by any uniform fixed p>1 bound, and the same algorithmic certificate gives its distinct, logarithmically slow learning frontier.

### A family of logarithmic powers

More generally, every 0< beta<=1 gives a globally valid gauge

\[
\Phi_\beta(x)=\frac{x[\log(1+x)]^\beta}{(\log2)^\beta}.
\tag{G7.4}
\]

Its ratio to x^2 is decreasing because beta x/(1+x)< log(1+x). Writing L=log(1+x), its second derivative on x>0 equals

\[
\frac{\beta L^{\beta-2}}{(1+x)^2(\log2)^\beta}
\bigl[(x+2)L+(\beta-1)x\bigr]>0.
\]

The positivity follows from L>x/(1+x) and beta>0. Its derivative tends to zero at the origin, so the convex extension to x=0 is valid. It is superlinear, and the inverse calculation gives

\[
\rho_\beta(a)\sim\frac{(\log2)^\beta}{[\log(1/a)]^\beta}.
\tag{G7.5}
\]

In the same polynomial regimes, the constrained minimax rate is uT/[log(1/H)]^beta up to constants, where H=max{K/T,T/s^2}. This covers distinct rates arbitrarily close to linear regret.

These classes contain distributions outside every fixed p>1 moment class. For example, on x>=e assign density c/[x^2(log x)^{beta+2}], and put the remaining mass at zero. A sufficiently small c>0 makes total mass at most one and E Phi_beta(X)<=1, since the latter tail integrand is bounded by a constant times 1/[x(log x)^2]. For every epsilon>0, however, E X^{1+epsilon}=infinity: its tail integral is proportional to the divergent integral of x^{epsilon-1}/(log x)^{beta+2}. Consequently (G7.5) is not a uniform fixed-power-moment corollary.



## 18. Exact qualitative learning criteria

Fix K>=2, u>0, and let T tend to infinity. The budget s_T is in [0,T/2]. Policies may know the horizon, gauge and budget. The value is the infimum of the same worst-case pseudo-regret over policies satisfying the uniform per-arm count-standard-deviation budget.

### 18.1. A fixed general gauge

Under the gauge hypotheses in Sections 11–17, sublinear constrained minimax regret is possible if and only if BOTH conditions hold:

\[
\lim_{x\to\infty}\frac{\Phi(x)}x=\infty,
\qquad \frac{s_T}{\sqrt T}\longrightarrow\infty.
\]

More precisely, R*_(K,T,Phi,u)(s_T)/(uT) -> 0 if and only if these two conditions hold.

Proof. By convexity and Phi(0)=0, Phi(x)/x is nondecreasing. If it does not tend to infinity, it has a finite limit L>=1. The modulus rho(a)=x/Phi(x), x=Phi^-1(1/a), tends to 1/L>0 as a decreases to zero, and is no smaller than that limit on (0,1]. The lower theorem therefore rules out sublinear regret for every budget sequence.

If s_T/sqrt(T) fails to tend to infinity, some subsequence has T/s_T^2 bounded below by a positive constant (including s_T=0). The lower theorem and positivity of rho at every positive argument again rule out convergence of normalized regret to zero. This does not rely on a fixed positive power moment.

Conversely suppose both conditions hold. With K fixed, K ell h/T=O_K((log T)^2/T) tends to zero, and 4T(1+log K)^2/s_T^2 tends to zero. Hence eta_T tends to zero. Superlinearity is equivalent to rho(a)->0 as a->0. The explicit upper theorem then gives the claimed convergence. QED.

This is a fixed-K theorem. The general growing-K bounds retain their displayed logarithmic gap; this corollary must not be restated as an exact growing-K criterion.

### 18.2. The approach to the first-moment boundary

Let p_T be any known sequence in (1,2], and let r_T=(p_T-1)/p_T. The normalized constrained minimax value tends to zero if and only if

\[
r_T\log^+(s_T^2/T)\longrightarrow\infty,
\]

where log^+(z)=max{0,log z}, with value 0 at z=0. Thus a growing variability budget alone need not suffice when the available moment approaches one.

Proof of necessity. The gauge lower theorem for Phi_T(x)=x^(p_T), with constants independent of p_T, gives

\[
\frac{R^*}{uT}\ge\frac1{32}\min\{1,(T/s_T^2)^{r_T}\}.
\]

Convergence to zero forces r_T log^+(s_T^2/T)->infinity.

Proof of sufficiency. The condition implies s_T^2/T->infinity and r_T log T->infinity, since s_T<=T/2. Both positive quantities

\[
r_T\log\frac{T}{K\ell h},\qquad
r_T\log\frac{s_T^2}{4T(1+\log K)^2}
\]

tend to infinity. For the first, log(K ell h)/log T->0 at fixed K; for the second the removed constant times r_T stays bounded. Their minimum is r_T log(1/eta_T). Consequently eta_T<1 eventually and eta_T^(r_T)->0. The uniform upper constant 32 finishes the proof. QED.

For example, with s_T=T^beta for a fixed 1/2< beta<=1 (with the T/2 cap enforced at beta=1), sublinear regret is equivalent to (p_T-1)log T->infinity. If s_T=sqrt(T)(log T)^gamma with gamma>0, the condition is (p_T-1)log log T->infinity. The assertion concerns minimax classes varying with T and a policy informed of p_T; it is not unknown-moment adaptation.

### 18.3. Nonpower regimes

For Phi_beta(x)=x[log(1+x)]^beta/(log 2)^beta, 0< beta<=1, the new gauge theorem yields the rate uT/[log(1/H_T)]^beta up to constant factors whenever H_T=max{K_T/T,T/s_T^2} decays polynomially, as proved in Sections 11–17. This gives sublinear learning on classes containing laws without any finite moment of order 1+epsilon. No exact leading constant or unknown-gauge adaptation is asserted.


## 19. Model and theorem

There are \(K\ge2\) arms, independent iid rewards within each arm and independent streams across arms. Their laws satisfy
\[
\mathbb E|X_i|^p\le u^p,
\qquad u>0,
\]
with known \(p>1\). Negative rewards are permitted. A fixed nonanticipating randomized policy operates for an integer horizon \(T\ge1\). Its kernels are identical on all environments; all its private seeds are independent of rewards. Write
\[
\mathcal R_T=\sup_\nu\sum_{i=1}^K(\mu_* -\mu_i)\mathbb E_\nu N_i,
\qquad
\mathcal S_T=\sup_\nu\max_i\sqrt{\operatorname{Var}_\nu N_i},
\]
and
\[
\mathfrak R_{K,T,p,u}(s)=\inf_{\pi:\mathcal S_T\le s}\mathcal R_T.
\]
The two suprema may come from different environments. Put
\[
T=Kq+m,\quad 0\le m< K,\quad h=K-m,\quad r=1-1/p.
\]
In particular \(h=K\), not zero, when \(m=0\).

**Theorem 5 (all remainders and all small budgets).** Suppose
\[
q\ge \max\{3,\lceil1+6/r\rceil\}.
\tag{A0}
\]
For every \(0\le s\le1/2\),
\[
\mathfrak R_{K,T,p,u}(s)=2u\bigl(T-C_{K,T}(s)\bigr).
\tag{A1}
\]
For \(0\le s<1/2\), set \(d=(1-\sqrt{1-4s^2})/2\). Then
\[
C_{K,T}(s)=
\begin{cases}
q+d,&Kd< h,\\
q+1+\min\{d,(K-1)d-h\},&Kd\ge h.
\end{cases}
\tag{A2}
\]
At the endpoint,
\[
C_{K,T}(1/2)=
\begin{cases}
q+1/2,&m=0,\\
q+1,&1\le m\le\lfloor(K+1)/2\rfloor,\\
q+3/2,&m>(K+1)/2.
\end{cases}
\tag{A3}
\]
The horizon condition is sufficient and is not claimed necessary or optimal. The lower bounds below hold without it. The proof works for every \(p>1\), not just \(p\le2\).

If \(0< h< K/2\), a new feasible component appears at
\[
d=h/K,\qquad s=\sqrt{(h/K)(1-h/K)}<1/2.
\]
The constrained minimax regret drops there by exactly
\[
2u(1-2h/K).
\tag{A4}
\]
At that point all high-center policies have constant marginal mean counts \(T/K\). This is an integer-allocation transition, not an asymptotic rate improvement. For \(1\le m\le K/2\), the separate endpoint \(s=1/2\) has a drop of \(u\); \(m=0\) has no such endpoint drop.

## 20. General rigidity of bounded integer statistics

For every integer-valued \(Z\) with mean \(g\), putting \(a=\lfloor g\rfloor\) gives
\[
\operatorname{Var}(Z)\ge(g-a)(a+1-g).
\tag{B1}
\]
Indeed \((Z-a)(Z-a-1)\ge0\), and taking expectations gives the assertion. Equality holds precisely when \(Z\in\{a,a+1\}\) almost surely.

For any two admissible environments, interpolate each arm law by the same mixture parameter \(\theta\in[0,1]\). The moment constraint is preserved. Generate \(T\) potential observations from each arm in advance. Coupling the mixture indicators shows that the potential-array law changes in total variation by at most \(KT|\theta-\theta'|\). Applying the fixed policy as a Markov kernel and then the bounded statistic \(N_i\) proves continuity of \(g_i(\theta)=\mathbb E_\theta N_i\). For every interior \(\theta\), the potential-array law dominates both endpoint laws in absolute continuity, and the same is true for the induced count laws. These two facts suffice; no differentiability of the decision kernels is used.

**Lemma 6 (integer cells and critical barriers).** Under a uniform variance cap \(s^2<1/4\), each coordinate has a fixed integer \(k_i\), independent of the environment, such that
\[
g_i(\nu)\in[k_i-d,k_i+d]
\quad\hbox{for every }\nu,
\quad d=(1-\sqrt{1-4s^2})/2.
\tag{B2}
\]
This follows from (B1): the permitted intervals are disjoint, and mixture paths are continuous.

Under the cap (1/4), the following implications hold for any integer \(a\):

1. If \(g_i>a+1/2\) somewhere, then \(g_i\ge a\) everywhere.
2. If \(g_i>a+1\) somewhere, then \(g_i\ge a+1/2\) everywhere.
3. The range of \(g_i\) has diameter at most one.

For the first implication, a path to a value below \(a\) would pass through \(a+1/2\) at an interior parameter. At that parameter (B1) and the cap force the count onto \(\{a,a+1\}\); absolute continuity of both endpoints then rules out the lower endpoint. The second implication uses a path from a value above \(a+1\) to one below \(a+1/2\), giving the same support contradiction at the upper endpoint. For the third, two means more than one apart have an intermediate half-integer strictly between them, and equality in (B1) forces both endpoint distributions onto a common pair of adjacent integers.

Lemma 6 applies to any bounded integer-valued output of a finite experiment whose parameter space has these continuous, endpoint-dominating mixture paths. Its proof is independent of bandit regret or the reward-moment exponent.

## 21. Lower bound for every horizon

Let \(s<1/2\), and use the centers in (B2). If some \(k_b\le q\), give arm \(b\) deterministic reward \(+u\) and every other arm reward \(-u\). Then \(g_b\le q+d\), and
\[
\mathcal R_T\ge2u(T-q-d).
\tag{C1}
\]

Otherwise all centers are at least \(q+1\). Summing (B2) gives
\[
T\ge K(q+1-d),
\quad\hbox{hence }Kd\ge h.
\tag{C2}
\]
At least one center is exactly \(q+1\), since centers all at least \(q+2\) would force the sum of the mean counts above \(T\). Choose a label \(b\) with \(k_b=q+1\). In every environment,
\[
g_b\le q+1+d,
\qquad
g_b=T-\sum_{i\ne b}g_i
\le q+1-h+(K-1)d.
\tag{C3}
\]
The same deterministic sign environment now gives the lower bound associated with the second line of (A2). When \(Kd\ge h\), that line is strictly larger than \(q+d\): its difference is
\[
1+\min\{0,(K-2)d-h\}\ge1-2d>0.
\tag{C4}
\]
Thus the two possible center configurations give exactly the universal lower bound (A2).

At \(Kd=h\), equality in the sum requires all centers to equal \(q+1\) and all mean counts to equal \(q+1-d=T/K\). Every marginal then attains the integer variance lower bound and is supported on \(\{q,q+1\}\). Constant means do not imply that the joint policy is nonadaptive; they are the exact conclusion proved here.

For \(s=1/2\), apply Lemma 6:

* If \(m=0\) and every arm could have mean above \(q+1/2\) somewhere, every arm would have mean at least \(q\) everywhere. Their sum is \(Kq\), so all means would be identically \(q\), a contradiction. Some arm therefore never exceeds \(q+1/2\).
* If \(1\le m\le(K+1)/2\) and every arm could exceed \(q+1\), every arm would have mean at least \(q+1/2\) everywhere. At an environment where one arm exceeds \(q+1\), the total would exceed \(Kq+(K+1)/2\ge T\), a contradiction. Some arm therefore never exceeds \(q+1\).
* For every \(m< K\), if every arm could exceed \(q+3/2\), Lemma 6 with \(a=q+1\) would imply that every arm has mean at least \(q+1\) everywhere, contradicting \(T< K(q+1)\). Some arm never exceeds \(q+3/2\).

Giving the corresponding arm deterministic reward \(+u\) and the rest \(-u\) proves (A3)'s lower bounds.

## 22. A common regret verification for quota policies

Take one independent observation from each arm, and declare its largest observation the tournament winner, with a fixed independent random rule for ties. Fix a best label \(b\), and write
\[
\Delta_i=\mu_b-\mu_i,\qquad D_i=2u-\Delta_i\ge0,
\qquad D=\sum_{i\ne b}D_i.
\]
Let \(e\) be the chance that the tournament winner is not \(b\). Hölder and concavity imply
\[
\Pr(X_b\le0)\le\frac{u-\mu_b}{ur},\qquad
\Pr(X_i\ge0)\le\frac{u+\mu_i}{ur}.
\]
Consequently
\[
e\le D/(ur).
\tag{D1}
\]
The bound may exceed one; no step treats it as a probability equality. When several arms have the best mean, any fixed best label may be used.

All policies below first take at most two observations from every arm, then choose final integer quotas whose sum is exactly \(T\), and finish them. In each case every count is at least \(L\ge2\), so the initial observations are feasible. Suppose that, when the one or two tournament winners all equal \(b\), the conditional expected count of \(b\) is at least \(C\). Its count is always at least \(L\). Independence of the tournaments gives
\[
\mathbb E N_b\ge C-2e(C-L).
\]
Since
\[
R_T=2u(T-\mathbb E N_b)-\sum_{i\ne b}D_i\mathbb E N_i,
\]
we obtain
\[
R_T\le2u(T-C)+[4(C-L)/r-L]D.
\tag{D2}
\]
For all constructions below \(L=q-1\) or \(q\), and \(C-L\le3/2\). Condition (A0) makes the bracket nonpositive. A one-tournament construction also satisfies this conservative two-tournament bound. Thus it remains to give exact quota laws and verify the uniform variance cap. The negative slack \(LD\) makes near-extreme instances no worse than the deterministic sign benchmark; this is why a fixed number of observations can attain the exact minimax constant for sufficiently large quotas.

## 23. Explicit quota laws attaining the lower bound

Write \(w_i\) for the probability that one tournament selects \(i\). Two tournaments are independent. Every subset selection and extra Bernoulli variable below is independent of the observed samples conditional on its listed winners.

### 23.1 The integer-center branch \(Kd< h\)

Choose fixed baseline quotas \(k_i\in\{q,q+1\}\) summing to \(T\). Run two tournaments. If both select \(b\), with probability \(d\) transfer one pull from the cyclic successor of \(b\) to \(b\); otherwise leave all quotas unchanged. Here \(L=q-1\) and on the correct pair of winners the best expected count is at least \(q+d=C\).

For a fixed arm \(i\), the count shift has probabilities \(\alpha=d w_i^2\) at (+1) and \(\beta=d w_{i-1}^2\) at \(-1\). The variance is
\[
f(\alpha,\beta)=\alpha+\beta-(\alpha-\beta)^2.
\]
It is increasing in each argument for \(0\le\alpha,\beta\le d\le1/2\). Since \(w_i+w_{i-1}\le1\), its maximum is bounded by the case \(w_{i-1}=1-w_i\), where
\[
f=\frac d2+\left(\frac d2-d^2\right)(2w_i-1)^2
\le d(1-d)=s^2.
\tag{E1}
\]
This also attains the \(m=0,s=1/2\) case.

### 23.2 The high-center branch with nonpositive winning shift

Assume \(Kd\ge h\) and
\[
v=(K-1)d-h\le0,
\qquad\delta=-v\in[0,d].
\]
Start from \(q+1\) on every arm, so exactly \(h\) deficits of one pull must be assigned. Run one tournament with winner \(b\). Choose \(Z\sim\operatorname{Bernoulli}(\delta)\). If \(Z=1\), assign one deficit to \(b\). Choose a uniform \((h-Z)\)-subset of the other \(K-1\) labels and assign them the remaining deficits. The subset is always feasible: \(1\le h\le K-1\) on this branch.

The winner's deficit probability is \(\delta\); every other arm's is
\[
\frac{h-\delta}{K-1}=d.
\]
For arm \(i\), its unconditional deficit probability is \(\delta w_i+d(1-w_i)\in[0,d]\). Its count is supported on \(\{q,q+1\}\), so its variance is at most \(d(1-d)\). Here \(L=q\), and a correct winner has expected count
\[
C=q+1-\delta=q+1+(K-1)d-h.
\]
At \(Kd=h\), one may equivalently dispense with observations and choose a uniform \(h\)-subset of deficit labels.

### 23.3 The high-center intermediate branch \(0\le v\le d\)

Set \(v=(K-1)d-h\in[0,d]\) and center all counts at \(q+1\). Run two tournaments.

* If both select \(b\), choose \(Z\sim\operatorname{Bernoulli}(v)\), give \(b\) shift \(+Z\), and choose a uniform \((h+Z)\)-subset of the other \(K-1\) arms to receive shift \(-1\). Every other arm has deficit probability \((h+v)/(K-1)=d\).
* If they select two distinct labels \(b,c\), choose \(B\sim\operatorname{Bernoulli}(d-v)\). If \(B=1\), choose one of \(b,c\) uniformly and give it shift \(-1\); otherwise neither is reduced. Choose a uniform \((h-B)\)-subset of the remaining \(K-2\) arms and give them shift \(-1\). Each of \(b,c\) has deficit probability \((d-v)/2\); every other arm has deficit probability
  \[
  \frac{h-d+v}{K-2}=d.
  \]

In this branch \(h\le(K-1)d\le(K-1)/2\), hence \(1\le h\le K-2\); every displayed subset is feasible. On every outcome the total shift is exactly \(-h\), so the count sum is \(T\).

For arm \(i\), put \(t=w_i\). Its positive and negative shift probabilities are
\[
\alpha=v t^2,
\qquad
\beta=d(1-t)^2+(d-v)t(1-t)=(1-t)(d-vt).
\]
Its mean shift is \((d+v)t-d\), and its variance is
\[
f(t)=d(1-d)+(d+v)(2d-1)t+[2v-(d+v)^2]t^2.
\tag{E2}
\]
This is at most \(d(1-d)\): if the quadratic coefficient is nonpositive, its initial derivative is nonpositive and the claim follows; if it is positive, convexity bounds the maximum by the endpoints. The endpoints are \(d(1-d)\) and \(v(1-v)\le d(1-d)\). Here \(L=q\), and a correct pair has expected best count \(C=q+1+v\).

### 23.4 The saturated high-center branch

Assume \(h\le(K-2)d\), and put \(v=d\). On an identical pair of winners \(b\), give \(b\) shift \(Z\sim\operatorname{Bernoulli}(d)\), then assign deficits to a uniform \((h+Z)\)-subset of the others. Their marginal deficit probability is \(a=(h+d)/(K-1)\le d\). On two distinct winners, give both shift zero and assign deficits to a uniform \(h\)-subset of the other \(K-2\) arms. Their deficit probability is \(a_2=h/(K-2)\le d\). The assumptions ensure these subset sizes are feasible.

For each arm \(i\), with \(t=w_i\), the positive shift probability is \(dt^2\), while the negative one is at most \(d(1-t)^2\). Monotonicity of \(f(\alpha,\beta)\) and (E1) bound the variance by \(d(1-d)\). Here \(L=q\), and \(C=q+1+d\). This construction also gives \(C=q+3/2\) at \(s=1/2\) whenever \(m>(K+1)/2\), because the latter integer condition implies \(h\le(K-2)/2\).

### 23.5 Remaining critical endpoint

If \(s=1/2\) and \(1\le m\le\lfloor(K+1)/2\rfloor\), run one tournament, give its winner \(q+1\) pulls, choose \(m-1\) other labels uniformly to also receive \(q+1\), and give the others \(q\). Every coordinate is supported on adjacent integers and has variance at most (1/4). Here \(L=q\) and \(C=q+1\).

All cases satisfy the common regret proof (D2), completing Theorem 5.

## 24. Exact \(p=1\) frontier for every number of arms and every horizon

Now suppose only \(\mathbb E|X_i|\le u\). No large-quota condition is needed. This exact result is distinct from the \(p>1\) theorem and does not arise by substituting \(r=0\) in it.

**Theorem 7 (all first-moment budgets).** Let \(T=Kq+m\), \(f=m/K\), and \(v_*=f(1-f)\). If \(m=0\), or \(s^2\ge v_*\), then
\[
\mathfrak R_{K,T,1,u}(s)=2uT(1-1/K).
\tag{F1}
\]
If \(m>0\) and \(s^2< v_*\), define
\[
d=(1-\sqrt{1-4s^2})/2,
\quad \lambda=\lceil m-Kd\rceil,
\quad
\delta=\min\left\{d,\frac{m-(1-d)\lambda}{K-\lambda}\right\}.
\tag{F2}
\]
Then \(1\le\lambda\le m< K\), and
\[
\mathfrak R_{K,T,1,u}(s)=2u(T-q-\delta).
\tag{F3}
\]
Thus arbitrary-arm first-moment minimax learning is exactly equivalent to a finite static integer-quota variance problem. The formula permits jumps when a new integer-center sum becomes feasible.

### 24.1 Exact reduction to static quota laws

For any feasible adaptive policy, let \(m_i=\mathbb E_0N_i\) on the all-zero environment. Give a label \(b\) minimizing \(m_i\) reward \(+u/\varepsilon\) with probability \(\varepsilon\) and zero otherwise; all other labels receive \(-u/\varepsilon\) with the same probability and zero otherwise. These rewards satisfy the first raw moment constraint. Every all-zero observable history has probability \((1-\varepsilon)^T\) times its zero-environment probability. Retaining only those histories gives
\[
\mathcal R_T\ge2u(1-\varepsilon)^T(T-m_b).
\]
Letting \(\varepsilon\downarrow0\) yields \(\mathcal R_T\ge2u(T-\min_i m_i)\). The zero-environment count vector is an integer quota law with sum \(T\) and coordinate variances at most \(s^2\).

Conversely, any such quota law can be sampled independently at the outset and executed statically. Its uniform count variances remain the same. On every environment its regret is at most \(2u(T-\min_i\mathbb E N_i)\), and deterministic sign environments attain this upper bound. It is therefore enough to maximize the smallest mean coordinate of a static quota law.

### 24.2 The static moment optimization

The smallest mean never exceeds \(T/K\). Equal means are attained by assigning \(q+1\) to a uniform \(m\)-subset and \(q\) to the rest; every variance is \(f(1-f)\). This proves (F1).

Suppose \(s^2< v_*\). Then \(d<\min(f,1-f)\le1/2\). To prove the nontrivial upper bound, consider any quota law with smallest mean \(q+\eta>q\). By (B1), each mean lies in an integer cell with radius \(d\). All its centers are at least \(q\), and at least one equals \(q\), since otherwise their mean sum exceeds \(T\). Let
\[
L=\sum_i(k_i-q),\qquad j=\#\{i:k_i>q\}.
\]
Then
\[
\lambda=\lceil m-Kd\rceil\le L\le m+Kd< K,
\qquad j\le L\le K-1,
\]
and
\[
m\ge L-jd+(K-j)\eta.
\]
For fixed \(L\), the upper bound \((m-L+jd)/(K-j)\) on \(\eta\) is increasing in \(j\), because \(Kd+m-L\ge0\). Hence
\[
\eta\le\frac{m-(1-d)L}{K-L}.
\]
This last expression is decreasing in \(L\), since \(m< K(1-d)\). Thus \(\eta\le[m-(1-d)\lambda]/(K-\lambda)\). A coordinate centered at \(q\) also gives \(\eta\le d\). This proves the upper bound \(\eta\le\delta\).

For attainment, use classical systematic dependent rounding [8], reproduced here for completeness. Choose \(K-\lambda\) target means \(q+\delta\), and choose the remaining \(\lambda\) target means equal to
\[
a=q+\frac{m-(K-\lambda)\delta}{\lambda}.
\]
They sum to \(T\). From the definition of \(\delta\) and \(\lambda\),
\[
1-d\le a-q\le1+d,
\qquad 0\le\delta\le d.
\]
Each target mean therefore has its minimal adjacent-integer variance at most \(d(1-d)\). These minima can be achieved simultaneously with a fixed total, by the following elementary construction.

**Dependent rounding with a fixed sum.** Given nonnegative target means \(\mu_i\) with integer sum \(T\), write \(\mu_i=b_i+f_i\) with integer floors \(b_i\) and \(0\le f_i<1\). Put \(F_0=0,F_i=\sum_{j\le i}f_j\), and sample \(U\) uniformly on \([0,1)\). Set
\[
N_i=b_i+\lfloor F_i+U\rfloor-\lfloor F_{i-1}+U\rfloor.
\tag{F4}
\]
Every increment is zero or one, their sum is the integer \(F_K\), and their expectations equal \(f_i\). Thus \(\sum_iN_i=T\), \(\mathbb E N_i=\mu_i\), and \(\operatorname{Var}N_i=f_i(1-f_i)\). This proves simultaneous feasibility and completes Theorem 7.

For \(K=2\), (F1)–(F3) reduce exactly to the inherited two-arm first-moment parity formula. The new multi-arm formula is not the \(p>1\) formula: at first moment the entire experiment is minimax-equivalent to a static quota law, whereas finite \(p>1\) and sufficiently large \(q\) permit a limited adaptive improvement within an integer cell.



## 25. Transfer of the exact small-budget formula to general gauges

Theorem 5 in fact needs no power-moment inequality beyond the following comparison property. Let \(\mathcal P\) be a convex class of integrable reward laws containing \(\delta_u,\delta_{-u}\), with \(|\mathbb E X|\le u\). Suppose some \(\kappa>0\) satisfies
\[
\Pr(X\le0)\le\frac{u-\mathbb E X}{u\kappa},
\qquad
\Pr(X\ge0)\le\frac{u+\mathbb E X}{u\kappa}
\tag{G1}
\]
for every law in \(\mathcal P\). Then Theorem 5 holds verbatim for the product \(K\)-arm class \(\mathcal P^K\), with the sufficient quota bound
\[
q\ge\max\{3,\lceil1+6/\kappa\rceil\}.
\tag{G2}
\]
The lower bounds use convexity, deterministic sign rewards and the fixed count sum. The upper bounds use only (G1) to prove \(e\le D/(u\kappa)\). All quota and variance identities are unchanged.

Here is a direct Orlicz application. Let \(\Phi:[0,\infty)\to[0,\infty)\) be convex with \(\Phi(1)=1\), and suppose it has a finite supporting slope \(c>1\) at \(1\):
\[
\Phi(x)\ge cx+1-c\qquad(x\ge0).
\tag{G3}
\]
For the class \(\mathbb E\Phi(|X|/u)\le1\), integrating (G3) gives \(\mathbb E|X|\le u\). Put \(a=\Pr(X>0)\). Nonnegativity of \(\Phi\) and (G3) give
\[
1\ge\mathbb E[\mathbf 1_{\{X>0\}}\Phi(|X|/u)]
\ge c\,\mathbb E X_+/u+(1-c)a.
\]
Thus
\[
\mathbb E X/u\le\mathbb E X_+/u
\le1-(1-1/c)\Pr(X\le0).
\]
Applying the same argument to \(-X\) proves (G1) with \(\kappa=1-1/c\). The class is convex and contains both deterministic sign rewards, so (G2) applies. This covers non-power moment conditions which do not imply any \(p>1\) moment.

This extension requires the positive supporting-slope margin. If \(\Phi\) is linear with slope one in a neighborhood to the right of \(1\), the argument gives \(\kappa=0\), and no finite-quota exact theorem is asserted by this corollary. The condition is not silently inferred from eventual superlinear growth.



## 26. Preservation of the two-arm full-budget rate

**Theorem 8 (inherited exact order for two arms).** For each fixed $1< p\le2$, put $r=(p-1)/p$. There is a finite constant $A_p\ge2$ such that, for all $T\ge1$ and $0\le s\le T/2$,
\[
\frac1{32}F_p(T,s)\le\mathfrak R_{2,T,p,u}(s)
\le2A_pF_p(T,s),\qquad
F_p(T,s)=uT\min\{1,(T/s^2)^r\},
\tag{H1}
\]
where $F_p(T,0)=uT$. This is the earlier result, retained here without counting it as a new contribution. The proof uses the external Robust MOSS theorem through its precise established interface. In this section $U=u^p$.

### 26.3. The inherited finite-history score lemma

Fix \(0< b< c<1\), a positive reward amplitude \(B\), and a fixed law for the other arm. For the changing arm \(j\), let
\[
P_q=(1-q)\delta_0+q\delta_B,\qquad q\in[b,c].
\]
Here \(B\) is held fixed as \(q\) changes. Write \(g(q)=\mathbb E_qN_j\). In the application the other arm is also supported on \(\{0,B\}\).

**Lemma H2 (adaptive score and square-root sensitivity).** If the other arm has fixed finite support, then \(g\) is differentiable on \((0,1)\). For
\[
Z_q=\sum_{t=1}^T\mathbf1\{A_t=j\}
\frac{Y_t-q}{q(1-q)},\qquad Y_t=X_t/B\text{ when }A_t=j,
\]
one has
\[
\mathbb E_qZ_q=0,\qquad
\mathbb E_qZ_q^2=\frac{g(q)}{q(1-q)},\qquad
g'(q)=\operatorname{Cov}_q(N_j,Z_q). \tag{H2}
\]
If all instances along \([b,c]\) belong to the model class and \(g\) is positive there, then
\[
\left|(\sqrt g)'(q)\right|
\le\frac{\mathcal S_T}{2\sqrt{q(1-q)}}. \tag{H3}
\]

*Proof.* A finite horizon and finite action/reward alphabets give finitely many observable histories. Each history probability equals a nonnegative, \(q\)-independent product of policy-kernel probabilities and other-arm reward probabilities, times \(q^k(1-q)^{n-k}\), where \(n\) counts pulls of arm \(j\) and \(k\) its successes. Thus bounded-history expectations are finite sums of polynomials. Randomized policies are included through their fixed action kernels; no differentiability of a decision rule is assumed.

Differentiating each nonzero history likelihood yields its logarithmic derivative \(Z_q\). Therefore \(g'(q)=\mathbb E_q[N_jZ_q]\). Reveal the action before its reward at each time. Each score increment has conditional mean zero and conditional second moment \(\mathbf1\{A_t=j\}/[q(1-q)]\). Distinct increments are orthogonal by conditional expectation. Summing gives the first two identities in (H2), and hence the covariance identity. Cauchy–Schwarz now implies
\[
|g'(q)|^2\le \operatorname{Var}_q(N_j)\frac{g(q)}{q(1-q)}
\le \mathcal S_T^2\frac{g(q)}{q(1-q)}.
\]
Divide by \(4g(q)>0\) to obtain (H3). If \(g\) is positive at one interior parameter, the common finite-history support implies positivity throughout any compact subinterval of \((0,1)\): a positive-probability history with \(N_j>0\) retains positive probability. This justifies the divisions used below. No monotonicity of \(g\) is needed. \(\square\)

### 26.4. The inherited active product bound

**Theorem H3 (active-frontier product).** For \(1< p\le2\), if
\[
\mathcal R_T\le uT/32,
\]
then
\[
\mathcal R_T\,\mathcal S_T^{\,2r}\ge
\frac{u}{16}T^{1+r}. \tag{H4}
\]

*Proof.* Set \(R=\mathcal R_T>0\), \(S=\mathcal S_T\), and
\[
a=\left(\frac{16R}{uT}\right)^{1/r},\qquad
B=(U/a)^{1/p}.
\]
Since \(0< r\le1/2\), the assumption gives \(0< a\le1/4\). At the tied instance \((P_a,P_a)\), select a label \(j\) with expected count at least \(T/2\). Hold the other arm at \(P_a\), and vary only arm \(j\) along \(q\in[a/2,a]\). Every instance is admissible because \(qB^p\le aB^p=U\).

With \(g(q)=\mathbb E_qN_j\), one has \(g(a)\ge T/2\). At \(q=a/2\), arm \(j\) is inferior with gap
\[
\Delta=\frac{aB}{2}=\frac{u a^r}{2}=\frac{8R}{T}.
\]
Its expected pseudo-regret is \(\Delta g(a/2)\le R\), so \(g(a/2)\le T/8\). Lemma H2 applies, including positivity. Consequently
\[
\frac{\sqrt T}{2\sqrt2}
\le \sqrt{g(a)}-\sqrt{g(a/2)}
\le S\int_{a/2}^a\frac{dq}{2\sqrt{q(1-q)}}. \tag{H5}
\]
For \(a\le1/4\), the integral is at most
\[
\frac{\sqrt a-\sqrt{a/2}}{\sqrt{1-a}}
\le \frac{2(1-1/\sqrt2)}{\sqrt3}\sqrt a
\le\frac{\sqrt a}{2\sqrt2}. \tag{H6}
\]
For the last constant comparison, squaring positive quantities reduces to \(2025\le2048\). Equations (H5)–(H6) give \(S\ge\sqrt{T/a}\). Since \(R=(uT/16)a^r\), (H4) follows. The endpoint \(q=a\) uses the full allowed moment budget; differentiation is needed only inside the interval. The amplitude \(B\) never changes along the path. \(\square\)

This finite-sample argument requires neither symmetry between arm labels nor compulsory initial exploration. The small-regret assumption is substantive: a deterministic static policy has \(S=0\) and linear regret, and would contradict an unconditional version of (H4).

### 26.5. The independent restart proof

**Input theorem.** Under \(\mathbb E|X|^p\le U=u^p\), known \(p,U\), and two arms, Wei–Srivastava [4, Theorem 7] yield a policy for each integer \(h\ge2\) with worst-case regret at most \(A_pu h^{1/p}\), after absorbing their additive \(4u\) and fixed two-arm factors into \(A_p\). Their parameters can be fixed subject to their stated inequality; their existence and finite constant are all that is used here. For \(h=1\), choose an arm deterministically and use regret at most \(2u\), enlarging \(A_p\) to at least \(2\). This is an externally established theorem, not a newly proved result in this manuscript.

**Lemma H4 (restart reduction).** For every integer \(1\le L\le T\), there is a policy with
\[
\mathcal R_T\le2A_puT L^{-r},\qquad
\mathcal S_T^2\le TL/4. \tag{H7}
\]

*Proof.* Partition the time indices deterministically into full blocks of length \(L\) and, if needed, a final shorter nonempty block. Let the lengths be \(h_1,\ldots,h_m\). Start the input policy afresh in each block, using its own length as horizon. Discard all previous data and use independent private seeds across blocks. A remainder of length one uses the elementary policy just defined.

For any fixed instance, represent rewards by independent calendar-time variables \((X_{i,t})\). This representation has the same observed law as the iid arm model. A block's allocation count depends only on the reward columns in that block and its independent seed. Thus block counts are independent on every fixed instance. For either label, its block count lies in \([0,h_b]\), and
\[
\operatorname{Var}(N_i)
=\sum_b\operatorname{Var}(N_{i,b})
\le\frac14\sum_bh_b^2
\le TL/4.
\]
This proves the variability bound uniformly over instances. Independence must not be inferred for warm starts, shared random seeds or data-dependent block boundaries.

Expected pseudo-regret is additive. With \(q=\lfloor T/L\rfloor\ge1\), its upper bound is
\[
A_pu\sum_bh_b^{1/p}
\le A_pu(q+1)L^{1/p}
\le2A_puT L^{-r}.
\]
The last inequality uses \(q+1\le2T/L\). It also covers zero remainder. Taking the supremum proves (H7). \(\square\)

*Lower bound in Theorem 8.* Fix any feasible policy. If \(R>uT/32\), then \(R\ge F_p(T,s)/32\) since \(F_p(T,s)\le uT\). Otherwise Theorem H3 applies. For \(s=0\) this branch is impossible. For \(s>0\), it gives
\[
R\ge\frac{uT^{1+r}}{16s^{2r}}.
\]
When \(s\le\sqrt T\), this contradicts \(R\le uT/32\); when \(s\ge\sqrt T\), it is at least \(F_p(T,s)/16\). Hence every feasible policy satisfies the required \(1/32\) lower bound, and taking an infimum is legitimate.

*Upper bound in Theorem 8.* If \(s\le\sqrt T\), use deterministic counts \(\lfloor T/2\rfloor,\lceil T/2\rceil\). Then \(S=0\) and \(R\le2u\lceil T/2\rceil\le2uT\).

If \(s\ge\sqrt T\) and \(s\le T/2\), set
\[
L=\lfloor4s^2/T\rfloor.
\]
This regime is nonempty only for \(T\ge4\); it gives \(4\le L\le T\), \(L\ge2s^2/T\), and \(TL/4\le s^2\). Lemma H4 therefore supplies a feasible policy satisfying
\[
R\le2A_puT L^{-r}
\le2^{1-r}A_puT^{1+r}s^{-2r}
\le2A_pF_p(T,s).
\]
For \(T=1,2,3\), every feasible budget belongs to the first regime. This proves (H1) including small horizons and odd horizons. \(\square\)

### Consequences and interpretation

For fixed \(p,U\), any sequence with \(\mathcal R_T=o(T)\) must have \(\mathcal S_T/\sqrt T\to\infty\), by (H4). A sequence with minimax-order regret \(O(uT^{1/p})\) must have \(\mathcal S_T=\Omega(T)\); bounded counts give the matching \(O(T)\) ceiling.

For a polynomial budget \(s=T^\beta\), \(1/2<\beta<1\), the exponent in (H1) is \(1-r(2\beta-1)\). At \(p=2\) the active product becomes \(RS\gtrsim uT^{3/2}\); at \(p=3/2\) it becomes \(RS^{2/3}\gtrsim uT^{4/3}\); at \(p=4/3\), \(RS^{1/2}\gtrsim uT^{5/4}\). These are algebraic specializations, not additional empirical findings. The \(p=2\) class permits finite second moments without sub-Gaussian tails.



## 27. The general convex-moment envelope

### 27.1. Model, modulus and statement

Let $\Phi:[0,\infty)\to[0,\infty)$ be continuous, strictly increasing, convex and unbounded, with $\Phi(0)=0$ and $\Phi(1)=1$. There is **no** monotonicity assumption on $\Phi(x)/x^2$ and no superlinearity assumption. Rewards satisfy $\mathbb E\Phi(|X|/u)\le1$, independently and iid on each arm. Jensen's inequality gives $\mathbb E|X|\le u$. All policy and performance definitions are those of Sections 2–10.

For $0< a\le1$ and $x\ge1$, define
\[
\rho(a)=a\Phi^{-1}(1/a),\qquad
V(x)=\max_{1\le z\le x}\frac{z^2}{\Phi(z)},\qquad
\psi(a)=\sqrt{aV(\Phi^{-1}(1/a))}.
\tag{U1}
\]
The maximum exists and is finite by continuity and positivity on $[1,x]$; $V(x)\ge1$. An equivalent and useful formula is
\[
\psi(a)=\sup_{a\le b\le1}\sqrt{\frac ab}\,\rho(b).
\tag{U2}
\]
It follows by substituting $b=1/\Phi(z)$. Thus the appropriate general modulus is an envelope over intermediate tail probabilities, not always the rare-atom expression $\rho(a)$ alone.

Put
\[
A=\min\{1,\max\{K/T,T/s^2\}\},
\quad \ell=\log(4K^2T^4),\quad h=1+\log(T/K),\quad g=1+\log K,
\]
and, when $2\le K\le T$ and $s>0$, put
\[
\eta=\max\{K\ell h/T,\,4Tg^2/s^2\}.
\tag{U3}
\]
At $s=0$ set $A=1$.

**Theorem 9 (all convex gauges).** For every $K\ge2$, $T\ge1$, $u>0$, and $0\le s\le T/2$,
\[
\mathfrak R_{K,T,\Phi,u}(s)\ge\frac{uT}{128}\psi(A).
\tag{U4}
\]
If $2\le K\le T$ and $s>0$, an explicit policy satisfies $S\le s$ and
\[
R\le40uT\psi(\min\{1,\eta\}).
\tag{U5}
\]
For $K>T$ or $s=0$, a deterministic schedule gives $R\le2uT=2uT\psi(1)$. For $u=0$ the value is zero. Budgets above $T/2$ do not enlarge the feasible set. For $2\le K\le T$ the upper/lower ratio is at most $5120\sqrt D$, where $D=\max\{\ell h,4g^2\}$.

For $\Phi(x)=x^p$ with any $p\ge1$,
\[
\psi(a)=a^{\min\{(p-1)/p,1/2\}}.
\tag{U6}
\]
For gauges satisfying the earlier at-most-quadratic condition, $V(x)=x^2/\Phi(x)$ and $\psi=\rho$ exactly. The earlier sharper constants remain available on that subclass. For $p>2$, the expression $\rho(a)=a^{1-1/p}$ alone would be too small; the envelope correctly gives the square-root obstruction already present among bounded rewards.

### 27.2. Elementary modulus facts

Convexity and normalization imply that $\Phi(x)/x$ is nondecreasing on $x>0$. Hence $a\le\rho(a)\le1$, and $\rho$ is nondecreasing. Formula (U2) gives
\[
\max\{\rho(a),\sqrt a\}\le\psi(a)\le1,
\qquad \psi(1)=1.
\tag{U7}
\]
The function $\psi$ is nondecreasing. Indeed, for $a_1< a_2$ split the supremum in (U2) into $b\ge a_2$, whose terms increase on replacing $a_1$ by $a_2$, and $a_1\le b< a_2$, whose terms are at most $\rho(b)\le\rho(a_2)\le\psi(a_2)$. Since $V$ is nondecreasing,
\[
\psi(ca)\ge\sqrt c\,\psi(a),\qquad 0< c\le1.
\tag{U8}
\]
For $0< a\le1/4$, the restricted envelope obeys
\[
\sup_{a\le b\le1/4}\sqrt{a/b}\,\rho(b)\ge\frac14\psi(a).
\tag{U9}
\]
To prove this, the removed terms $b\ge1/4$ are at most $2\sqrt a$. The retained term $b=1/4$ is at least $\sqrt a/2$, because $\rho(1/4)\ge1/4$. The supremum over all terms is therefore at most four times the retained supremum.

Finally,
\[
\psi(a)\longrightarrow0\ (a\downarrow0)
\quad\Longleftrightarrow\quad
\Phi(x)/x\longrightarrow\infty\ (x\to\infty).
\tag{U10}
\]
If the latter limit is a finite $L\ge1$, then $\rho(a)\to1/L$ and (U7) proves necessity. In the superlinear case, $\rho(a)\to0$. Given $\varepsilon>0$, choose $b_0>0$ so $\rho(b)\le\varepsilon$ for $b\le b_0$. In (U2), these terms are at most $\varepsilon$; the remaining terms are at most $\sqrt{a/b_0}$. This proves sufficiency.

### 27.3. Exploration lower bound: local perturbations at every tail scale

Write $A_E=\min\{1,K/T\}$ and $a=A_E/4$. Fix any $b\in[a,1/4]$ and set
\[
B=u\Phi^{-1}(1/b),\quad \delta=\tfrac14\sqrt{ab},\quad q=b-\delta.
\]
Then $0< q< b\le1/4$, $\delta\le b/4$, and every law $P_t=(1-t)\delta_0+t\delta_B$ for $t\le b$ is admissible.

Under the baseline with all arms distributed as $P_q$, choose a label $j$ with $\mathbb E_0N_j\le T/K$. Change only label $j$ to $P_b$, and denote the new history law by $\mathbb P_j$. For arbitrary history-dependent action kernels the likelihood factors cancel along the fixed action history, giving the exact chain rule
\[
\operatorname{KL}(\mathbb P_0\Vert\mathbb P_j)
=\mathbb E_0N_j\,\operatorname{kl}(q,b).
\]
The elementary bound $\operatorname{kl}(q,b)\le(q-b)^2/[b(1-b)]$ follows from $\log t\le t-1$. Therefore
\[
\operatorname{KL}(\mathbb P_0\Vert\mathbb P_j)
\le \frac TK\frac{a}{12}\le\frac1{48}.
\]
Pinsker's inequality and $0\le N_j\le T$ yield
\[
\mathbb E_jN_j\le T/K+T/\sqrt{96}\le3T/4.
\]
All other labels have gap $B\delta=(u/4)\sqrt{a/b}\rho(b)$. Hence the worst-case regret is at least
\[
\frac{uT}{16}\sqrt{a/b}\rho(b).
\]
Take the supremum over $b$, use (U9), and use (U8) with $a=A_E/4$. This proves
\[
R\ge\frac{uT}{128}\psi(A_E).
\tag{U11}
\]
The proof covers $K>T$ and small horizons as well. Unlike a single endpoint rare-event construction, it retains the intermediate scale where the truncated variance envelope is maximized.

### 27.4. Allocation lower bound at the same local scales

Write $A_S=\min\{1,T/s^2\}$, with $A_S=1$ at $s=0$, and put $a=\min\{1/4,T/s^2\}$, with $a=1/4$ at $s=0$. Thus $a\ge A_S/4$ and $s^2a\le T$. Fix $b\in[a,1/4]$, and define $B,\delta$ as in Section 27.3.

At the tied instance $P_b$ on all labels, choose $j$ with $\mathbb E_bN_j\le T/K$. Keep that label at $P_b$ and vary all other labels together along $P_q$, $b-\delta\le q\le b$. Put $G(q)=\mathbb E_q(T-N_j)$. We have $G(b)\ge T/2$.

The finite-history score calculation in Sections 2–10 applies to the pooled count $T-N_j$. Its score has mean zero and second moment $G(q)/[q(1-q)]$; the score increments at distinct times are orthogonal by conditional centering. Since $\operatorname{Var}(T-N_j)=\operatorname{Var}N_j\le s^2$, Cauchy–Schwarz gives
\[
|G'(q)|\le s\sqrt{G(q)/[q(1-q)]},\qquad
|\sqrt{G(q)}\,'|\le\frac{s}{2\sqrt{q(1-q)}}.
\]
The derivative is legitimate without a differentiability assumption on policy kernels: on this fixed two-point support the finite-history probabilities are polynomials in q times q-independent kernel factors. Positivity of $G$ follows because the finite positive-support experiments have the same support and $G(b)>0$.

On the path, $q\ge3b/4$ and $1-q\ge3/4$, so $q(1-q)\ge b/2$. Integration gives
\[
\sqrt{G(b-\delta)}\ge\sqrt{T/2}-\frac{s\delta}{\sqrt{2b}}
\ge\frac{3\sqrt T}{4\sqrt2}.
\]
Consequently $G(b-\delta)\ge9T/32\ge T/4$. Each inferior label has gap $B\delta$. As in Section 27.3,
\[
R\ge\frac{uT}{16}\sup_{a\le b\le1/4}\sqrt{a/b}\rho(b)
\ge\frac{uT}{128}\psi(A_S)
\tag{U12}
\]
after the supremum, (U9), and (U8). No small-regret premise has been used. The identity for the pooled count prevents an extra K factor. Combining (U11) and (U12), and using monotonicity of $\psi$, proves (U4).

### 27.5. Clipping and the upper bound

For $x\ge1$, let $Y=\operatorname{clip}(X,[-ux,ux])$. The monotonicity of $\Phi(z)/z$ gives the bias bound
\[
|\mathbb EX-\mathbb EY|\le ux/\Phi(x).
\tag{U13}
\]
The definition of V gives the pointwise estimate, for all $z\ge0$,
\[
\min\{z,x\}^2\le1+V(x)\Phi(z).
\]
For $z\le1$ the constant one suffices. For $1\le z\le x$ use the defining maximum; for $z\ge x$ use $x^2\le V(x)\Phi(x)\le V(x)\Phi(z)$. Thus
\[
\operatorname{Var}Y\le\mathbb EY^2\le2u^2V(x).
\tag{U14}
\]
This explicitly replaces the generally false proxy $u^2x^2/\Phi(x)$ when the at-most-quadratic condition is dropped.

If $\eta\ge1$, use a deterministic schedule. If $\eta<1$, choose
\[
x=\Phi^{-1}(1/\eta),\quad B=ux,\quad v=2u^2V(x),\quad
\lambda=18\sqrt{2vT}/s.
\]
Apply the Bernstein lower-envelope policy and certificate already proved in Sections 2–10. Its assumptions hold by (U13)–(U14), and $\eta<1$ implies $s>2\sqrt T$. In particular,
\[
S^2\le\frac T2\left(1+\frac{9\sqrt{2v}}\lambda\right)^2+\frac12\le s^2.
\]
For clarity, setting $z=s/\sqrt T>2$, the right side divided by T is at most $(1+z/2)^2/2+1/(2T)\le z^2$: at z=2 the difference is at least $3/2$, and its derivative is positive thereafter.

The six terms of the already proved regret certificate, divided by $uT$, are bounded by
\[
2\psi(\eta),\quad12\psi(\eta),\quad2\psi(\eta),\quad
18\psi(\eta),\quad2\psi(\eta),\quad2\psi(\eta),
\]
respectively. The square-root term uses $K\ell/T\le\eta$ and $\psi(\eta)^2=\eta V(x)$; the stabilizer uses $4Tg^2/s^2\le\eta$. The linear and bias terms use $\eta x=\rho(\eta)\le\psi(\eta)$; initialization and the failure term use $\eta\le\psi(\eta)$. Their sum is $38\psi(\eta)<40\psi(\eta)$, proving (U5). Since $\eta\le D\max\{K/T,T/s^2\}$, (U8) gives the asserted comparison factor.

### 27.6. A statistical interpretation with a closed nonsequential proof

Let
\[
\mathcal M_n=\inf_{\widehat\mu}\sup_{P:\,\mathbb E_P\Phi(|X|/u)\le1}
\mathbb E_P|\widehat\mu(X_1,\ldots,X_n)-\mu_P|,
\]
where the observations are iid, $n\ge1$, and estimators may use independent private randomization. Then
\[
\frac{u}{128}\psi(1/n)\le\mathcal M_n
\le(1+\sqrt2)u\psi(1/n).
\tag{U15}
\]
For the upper bound, set $a=1/n$, $x=\Phi^{-1}(n)$, and take the empirical mean of clipped observations. By Cauchy–Schwarz its expected centered error is at most $\sqrt{2u^2V(x)/n}=\sqrt2u\psi(a)$; the bias is at most $u\rho(a)\le u\psi(a)$.

For the lower bound take the two distributions $P_q,P_b$ from Section 27.3 with $a=1/(4n)$. Their product KL is at most $1/48$, so their product total variation is at most $1/\sqrt{96}<1/2$. For any estimator, integration against the common part of the two measures and the triangle inequality show that the sum of its two absolute risks is at least the difference of the means times one minus total variation. The larger risk is therefore at least one quarter of the mean gap. That gap is $(u/4)\sqrt{a/b}\rho(b)$. Optimize b and use (U9)–(U8) to obtain the lower constant $1/128$.

Thus the same explicit convex-moment modulus controls iid mean estimation and the two competing effective sample sizes in stable sequential allocation. The iid modulus-of-continuity principle is classical [13,14]; (U15) is given as a self-contained interpretation, not a claim to invent that principle. The sequential assertion is (U4)–(U5), with its explicit logarithmic gap.

### 27.7. Exact qualitative criterion without a quadratic-shape hypothesis

Fix $K\ge2$ and a single gauge obeying only Section 27.1. For any feasible budget sequence,
\[
\mathfrak R_{K,T,\Phi,u}(s_T)/(uT)\longrightarrow0
\quad\Longleftrightarrow\quad
\Phi(x)/x\longrightarrow\infty\ \text{and}\ s_T/\sqrt T\longrightarrow\infty.
\tag{U16}
\]
If $\Phi$ is not superlinear, (U7) and the positive limiting lower bound of $\rho$ rule out sublinear regret. If the budget ratio does not diverge, some subsequence has $A_S$ bounded below; then $\psi(A_S)\ge\sqrt{A_S}>0$. Conversely, for fixed K the displayed exploration term $K\ell h/T$ tends to zero, and the diverging budget ratio makes the stability term tend to zero. Hence $\eta\to0$, (U10) applies, and (U5) proves sufficiency.

This extends the preceding criterion to every normalized continuous increasing convex gauge, including superquadratic gauges and gauges whose quadratic ratio is not monotone. It does not remove growing-K logarithmic losses, unknown-gauge assumptions, or the fixed-horizon model.


## 28. A sharp threshold for mean-count movement

### 28.1. Statement

Fix \(u>0\). Let \(\mathcal P\) be a convex class of reward laws containing the two deterministic laws \(\delta_{-u},\delta_u\). Consider the two-arm iid product model \(\mathcal P^2\), fixed nonanticipating randomized policies, and finite deterministic horizons. Randomization is independent of rewards and policy kernels are the same on all environments. Write
\[
\mathcal S_T(\pi)=\sup_{\nu\in\mathcal P^2}
  \sqrt{\operatorname{Var}_{\nu,\pi}(N_1)}
\]
and
\[
D_T(\pi)=
\sup_{\nu\in\mathcal P^2}\mathbb E_{\nu,\pi}N_1-
\inf_{\nu\in\mathcal P^2}\mathbb E_{\nu,\pi}N_1.
\]
These are a single fixed policy's across-environment mean range and its within-environment variance budget. Define
\[
\mathcal D(s)=
\sup_{T\ge1}\ \sup_{\pi:\mathcal S_T(\pi)\le s}D_T(\pi).
\]

**Theorem 10 (universal mean-range threshold).**
\[
\mathcal D(s)=
\begin{cases}
1-\sqrt{1-4s^2},&0\le s\le1/2,\\
\infty,&s>1/2.
\end{cases}
\tag{Q1}
\]
The finite first line is attained at horizon \(T=4\). In the second line, any prescribed integer mean range \(L\ge1\) is attained by an explicit policy of horizon
\[
T=n+L,\qquad
n\ge \max\left\{1,
\left\lceil\frac{L^2}{4s^2-1}\right\rceil\right\}.
\tag{Q2}
\]
The statement also embeds in a \(K\)-arm model by leaving the other arms unpulled. It is not a useful-regret guarantee for the constructed policies.

### 28.2. The finite side

The integer-output mixture-path argument in Lemma 6 in Section 20 gives
\[
D_T(\pi)\le 2d,\qquad
d=(1-\sqrt{1-4s^2})/2,
\]
for \(s<1/2\). At \(s=1/2\) it gives \(D_T(\pi)\le1\). The required paths exist for every convex reward class: interpolate each arm law, generate finitely many potential observations, and apply the fixed policy kernels. At interior interpolation parameters the observation law dominates both endpoint laws, while the mean output is continuous.

For the matching construction, take two observations from arm 1 first and let \(Y_1,Y_2\) indicate positive rewards. They are independent Bernoulli variables with a common but unknown parameter \(\theta\in[0,1]\). Use a further independent Bernoulli variable with success probability \(d\). Set a target count
\[
N_1=3+J,\qquad
J=
\begin{cases}
1,&Y_1=Y_2=1\text{ and the extra coin succeeds},\\
-1,&Y_1=Y_2=0\text{ and the extra coin succeeds},\\
0,&\text{otherwise}.
\end{cases}
\]
Finish horizon \(T=4\) by pulling arm 1 until it reaches its target, then arm 2. This is feasible because \(2\le N_1\le4\). Put \(N_2=4-N_1\).

For every reward law, including laws with an atom at zero,
\[
\mathbb E J=d(2\theta-1),\qquad
\operatorname{Var}J=
\frac d2+\left(\frac d2-d^2\right)(2\theta-1)^2
\le d(1-d)=s^2.
\tag{Q3}
\]
Thus both counts satisfy the cap uniformly. The deterministic laws \(\delta_{-u}\) and \(\delta_u\) give means \(3-d\) and \(3+d\), respectively, so the mean range is exactly \(2d\). This proves the first line, including both endpoints.

### 28.3. Loss of every horizon-independent range bound above \(1/2\)

Fix \(s>1/2\) and an integer \(L\ge1\). Take the integer \(n\) in (Q2), and first draw \(n\) rewards from arm 1. Define
\[
\widehat\theta=\frac1n\sum_{j=1}^n
 \mathbf1_{\{X_{1,j}>0\}},\qquad
Z=L\widehat\theta.
\]
Conditionally on the observations, round \(Z\) to its two adjacent integers with mean exactly \(Z\): if \(Z=a+f\), \(a=\lfloor Z\rfloor\) and \(0\le f<1\), take \(J=a+1\) with probability \(f\), and \(J=a\) otherwise, using an independent coin. Then
\[
\mathbb E[J\mid\widehat\theta]=L\widehat\theta,\qquad
\operatorname{Var}(J\mid\widehat\theta)=f(1-f)\le1/4.
\]
Choose final quotas
\[
N_1=n+J,\qquad N_2=L-J.
\]
They are nonnegative integers summing to \(T=n+L\), and they are feasible after the initial \(n\) observations because \(0\le J\le L\).

For every arm-1 reward law, with \(\theta=\Pr(X_1>0)\), total variance gives
\[
\operatorname{Var}N_1
\le\frac14+\frac{L^2\theta(1-\theta)}n
\le\frac14+\frac{L^2}{4n}
\le s^2.
\tag{Q4}
\]
The second arm has the same variance and does not affect the quota decision. Moreover
\[
\mathbb E_\theta N_1=n+L\theta.
\tag{Q5}
\]
The deterministic sign laws give \(\theta=0\) and \(1\), so their mean counts differ by exactly \(L\). Since \(L\) is arbitrary, \(\mathcal D(s)=\infty\).

### 28.4. Consequence and exact limitation

The threshold \(s=1/2\) is the final universal integer-cell rigidity threshold under the stated fixed-horizon-independent question. There cannot be a further finite bound on across-environment mean-count range depending only on a larger fixed \(s\), nor a new finite-cell classification of that kind at a larger numerical threshold.

This does not preclude informative bounds that also depend on \(T\), the regret, the experiment's information geometry, or additional restrictions on policies. The policy in Section 28.3 deliberately spends \(n\) initial observations on one arm and can have large regret. Therefore (Q1) neither determines the minimax regret for \(s>1/2\) nor disproves the preceding macroscopic regret–variability bounds.


## 29. A Bennett refinement and a limitation of the stabilizer

### 29.1. The refined policy and bound

All logarithms are natural. Use the model, allowable gauges, and modulus from Sections 11–17:

\[
\rho(a)=a\Phi^{-1}(1/a),\qquad
\ell=\log(4K^2T^4),\qquad g=1+\log K.
\]

For `2<=K<=T`, `u>0`, `0< s<=T/2`, define

\[
h_B=3+\log\bigl(1+\log(4T/K)\bigr),\qquad
\eta_B=\max\left\{\frac{K\ell h_B}{T},\frac{4Tg^2}{s^2}\right\}.
\tag{B1.1}
\]

**Theorem 11 (Bennett refinement).** There is an explicit policy satisfying the uniform budget `S<=s` and

\[
R\le64uT\rho(\min\{1,\eta_B\}).
\tag{B1.2}
\]

The original upper bound remains available, so one can select the smaller of its bound and (B1.2) before running the policy. For a power gauge, (B1.2) is

\[
R\le64uT\min\{1,\eta_B^{(p-1)/p}\},
\]

with an absolute constant uniform over `1< p<=2`. For `K>T`, `s=0`, or `eta_B>=1`, use a deterministic schedule with `S=0` and `R<=2uT`. The cases `u=0`, `K=1`, and budgets above `T/2` have the same elementary interpretations as in the preceding sections.

This replaces an exploration inflation of order `log T * log(T/K)` by `log T * log log(T/K)` when `T/K` grows. It leaves the stability inflation `(1+log K)^2` unchanged. It is a quantitative sharpening; a logarithmic minimax gap remains.

### 29.2. Bennett concentration with an explicit proof

Write

\[
\mathcal H(z)=(1+z)\log(1+z)-z,\quad z\ge0.
\]

This function is continuous, strictly increasing on `(0,infinity)`, and maps that interval onto itself. If `Y` is supported on `[-B,B]` and `Var(Y)<=v`, then its centered version `Z` has `|Z|<=c=2B`. For `t>=0`,

\[
e^{tZ}\le1+tZ+\frac{Z^2}{c^2}(e^{tc}-1-tc).
\]

One proof is that `(e^z-1-z)/z^2 = integral_0^1 (1-r)e^{rz}dr` is increasing in `z`, including negative `z` by continuity at zero. Taking expectations and using `1+x<=e^x` gives

\[
\log\mathbb E e^{tZ}\le\frac v{c^2}(e^{tc}-1-tc).
\]

For independent copies, optimizing the Chernoff bound at `tc=log(1+cq/v)` gives

\[
\Pr\{\overline Y(n)-\mathbb EY\ge q\}
\le\exp\left\{-\frac{nv}{4B^2}\mathcal H(2Bq/v)\right\}.
\]

Apply the same calculation to `-Z` for the lower tail. Thus the radius

\[
q_B(n)=\frac v{2B}\mathcal H^{-1}\left(\frac{4B^2\ell}{nv}\right)
\tag{B2.1}
\]

satisfies

\[
\Pr\{|\overline Y(n)-\mathbb EY|>q_B(n)\}\le2e^{-\ell}.
\tag{B2.2}
\]

The theorem uses a strictly positive deterministic variance proxy `v`; a zero actual variance causes no division by zero.

### 29.3. The inverse radius retains the factor-nine localization

The elementary inequality

\[
\log(1+z)\ge\frac{2z}{2+z}
\tag{B3.1}
\]

follows by differentiating the difference: its derivative is `z^2/[(1+z)(2+z)^2]>=0`. Hence

\[
z\mathcal H'(z)-2\mathcal H(z)
=2z-(z+2)\log(1+z)\le0.
\]

Therefore `H(z)/z^2` is nonincreasing. Inverting gives, for `c>=1`,

\[
\mathcal H^{-1}(cw)\ge\sqrt c\,\mathcal H^{-1}(w).
\]

In particular

\[
q_B(k)\ge\sqrt{n/k}\,q_B(n)\quad(1\le k\le n).
\tag{B3.2}
\]

Set `b(n)=2q_B(n)` and use exactly the preceding policy

\[
U_i(n)=\min_{1\le k\le n}\{\overline Y_i(k)+b(k)\},\qquad
I_i(n)=U_i(n)+\lambda\log(T/n).
\tag{B3.3}
\]

It initializes each arm once and uses a fixed deterministic label order for ties. The union of (B2.2) over all `KT` potential prefixes has failure probability

\[
\varepsilon\le2KT e^{-\ell}=\frac1{2KT^3}.
\tag{B3.4}
\]

On the good event, an envelope minimizer `k` obeys `b(k)<=3b(n)` by comparison with the mean and with the `n`-th candidate. Equation (B3.2) therefore gives `k>=n/9`, exactly as required in WYZ's inherited argument. Under replacement of coordinate `(a,m)` by an independent copy, put `delta=|Y_{a,m}-Y'_{a,m}|`. The two-good-array influence bound remains

\[
|N_i(Y)-N_i(Y')|
\le(1+9\delta/\lambda)\mathbf 1_{\{m\le N_a\}}.
\tag{B3.5}
\]

The request event is the same in both coupled histories and independent of the replaced pair. Consequently the unchanged Efron–Stein accounting gives

\[
S^2\le\frac T2\left(1+\frac{9\sqrt{2v}}\lambda\right)^2+\frac12.
\tag{B3.6}
\]

For clarity, the last `1/2` is the sum over all `KT` replacement coordinates of the two-good-array failure contribution, after the Efron–Stein factor `1/2`: it is `KT^3 epsilon`. No confidence failure or arm factor is omitted. Sections 7–8 prove the entire deterministic and causal chain used in (B3.5)–(B3.6); the sole changed hypothesis needed here was (B3.2).

### 29.4. Integrated Bennett radii: a logarithm becomes a double logarithm

For `w<=1`, let `z=H^{-1}(w)`. Since

\[
\mathcal H(z)=\int_0^z\log(1+t)dt
\ge\frac{z^2}{2(1+z)},
\]

we have `z<=w+sqrt(w^2+2w)<3sqrt(w)`.

For `w>=1`, (B3.1) implies

\[
\mathcal H(z)\ge\tfrac12 z\log(1+z).
\]

Also `H(z)<=z^2/2`, because `H''(z)<=1`. Hence `z>=sqrt(2w)` and `log(1+z)>=log(1+w)/2`. Combining these facts yields

\[
\mathcal H^{-1}(w)\le
\begin{cases}
3\sqrt w,&0< w\le1,\\
4w/\log(1+w),&w\ge1.
\end{cases}
\tag{B4.1}
\]

Put `L=4B^2 ell/v` and suppose `L>=1`, as will always hold under the theorem's tuning. Then

\[
q_B(n)\le
\begin{cases}
8B\ell/[n\log(1+L/n)],&n< L,\\
3\sqrt{v\ell/n},&n\ge L.
\end{cases}
\tag{B4.2}
\]

For every real `L>=1`, the function `1/[x log(1+L/x)]` decreases in `x`. Integral comparison and `t=log(L/x)` give

\[
\begin{split}
\sum_{n=1}^{\lfloor L\rfloor}\frac1{n\log(1+L/n)}
&\le\frac1{\log(1+L)}+
\int_0^{\log L}\frac{dt}{\log(1+e^t)}\\
&\le3+\log(1+\log L).
\end{split}
\tag{B4.3}
\]

To verify the final constant explicitly, bound the denominator by `max(log 2,t)`. If `log L<=log 2`, the integral is at most one. Otherwise it is at most `1+log(log L/log 2)`, and `1/log 2+1-log(log 2)<3`.

For any terminal allocation with all `N_i>=1` and sum `T`, summing the large-`n` branch using `sum_i sqrt(N_i)<=sqrt(KT)`, and summing the small branch by (B4.3), yields

\[
\sum_i\sum_{n=1}^{N_i-1}q_B(n)
\le6\sqrt{v\ell KT}
+8BK\ell[3+\log(1+\log L)].
\tag{B4.4}
\]

This is the closed calculation that sharpens the Bernstein harmonic term.

### 29.5. Tuning for every allowed gauge

Suppose `eta_B<1`. Set

\[
x=\Phi^{-1}(1/\eta_B),\quad B=ux,\quad
v=u^2\eta_B x^2,\quad
\lambda=18\sqrt{2vT}/s.
\tag{B5.1}
\]

The clipping inequalities in Section 15 give `|mu_i-nu_i|<=u eta_B x`, `Var(Y_i)<=v`, and `|nu_i|<=u`. Here

\[
L=4\ell/\eta_B\ge1,
\qquad
L\le4T/(K h_B)\le4T/K.
\]

Thus `3+log(1+log L)<=h_B`. Also `eta_B<1` implies `s>2sqrt(T)`, so exactly the previous substitution into (B3.6) proves `S<=s` including its additive half.

On the good event, each noninitial selection has clipped gap at most `3q_B(n)+lambda log(T/n)`. The logarithmic sum is at most `Tg`, the initial selections cost at most `2uK`, and original-versus-clipped gaps differ by at most twice the clipping bias. Therefore (B4.4) gives

\[
R\le2uK+18\sqrt{v\ell KT}+24BK\ell h_B
+\lambda Tg+2uT\eta_B x+2uT\varepsilon.
\tag{B5.2}
\]

After division by `uT`, the six terms are at most, respectively,

\[
2\eta_Bx,\quad18\eta_Bx,\quad24\eta_Bx,
\quad9\sqrt2\eta_Bx,\quad2\eta_Bx,\quad2\eta_Bx.
\]

Their sum is `(48+9sqrt(2))rho(eta_B)<64rho(eta_B)`. This proves Theorem 11. All constants are independent of `Phi`; no lower power growth of the gauge was introduced.

### 29.6. A real logarithmic loss for the existing index

**Theorem 12 (logarithmic-stabilizer obstruction).** Let `K>=4`, `T>=8K`, `lambda>0`, and let `b(n)` be any common nonincreasing deterministic function. Consider the initialized greedy index `mu_i+b(n)+lambda log(T/n)` on deterministic arms. If `Delta=lambda log(K)/4<=u`, give arm 1 the constant reward `Delta` and all other arms zero. Then

\[
R>\frac{\lambda T\log K}{8}.
\tag{B6.1}
\]

All these laws belong to every normalized gauge class in the preceding theorem, and their count variance is zero.

**Proof.** Deterministic observations make the running-min index equal the displayed index, because `b` is nonincreasing. Let `n_1` be the optimal arm's count. Suppose `n_1>=T/2`. Some other arm has `n_j<=(T-n_1)/(K-1)<=T/[2(K-1)]`. The ordered-prefix representation compares the last selected optimal item with the first unselected item of arm `j`:

\[
\Delta+b(n_1-1)+\lambda\log[T/(n_1-1)]
\ge b(n_j)+\lambda\log(T/n_j).
\]

Now `n_1-1>=3T/8>=n_j`, so monotonicity of `b` gives

\[
\Delta\ge\lambda\log\frac{n_1-1}{n_j}
\ge\lambda\log\frac{3(K-1)}4
\ge\frac\lambda2\log K.
\]

The last inequality holds for `K>=4` (squaring gives `9(K-1)^2>=16K`). This contradicts the definition of `Delta`. Hence `n_1< T/2` and `R=Delta(T-n_1)>lambda T log(K)/8`. QED.

This applies to the Bernstein and Bennett radii. It shows that the logarithmic stabilizer's entropy cost is not solely an artifact of dropping the optimal arm's index term. It does **not** prove that all feasible policies must pay this cost: the example is deterministic and can plainly be learned without that regularization penalty by other policies.



### 29.7. The same improvement for every convex gauge

**Corollary 13 (general-envelope Bennett bound).** Under the hypotheses of Theorem 9, and for $2\le K\le T$, $s>0$, the policy with Bennett radius satisfies
\[
S\le s,\qquad R\le80uT\psi(\min\{1,\eta_B\}).
\tag{B7.1}
\]
When $\eta_B<1$, choose $x=\Phi^{-1}(1/\eta_B)$, $B=ux$, $v=2u^2V(x)$, and $\lambda=18\sqrt{2vT}/s$. The inequalities in Section 27 verify clipping bias and variance. For $1\le z\le x$, convexity gives $\Phi(z)\ge z$, so $z^2/\Phi(z)\le z\le x\le x^2$. Also $V(x)\ge x^2/\Phi(x)=\eta_Bx^2$. Consequently
\[
2\ell\le L=\frac{4B^2\ell}{v}
\le\frac{2\ell}{\eta_B}\le\frac{2T}{Kh_B}\le\frac{4T}{K}.
\]
Thus the radius sum (B4.4) applies with its logarithmic term bounded by $h_B$. The variance certificate is unchanged. The six terms of (B5.2), with clipping bias $u\rho(\eta_B)$ and the present variance proxy, divided by $uT\psi(\eta_B)$, are bounded by
\[
2,\quad18\sqrt2,\quad24,\quad18,\quad2,\quad2.
\]
Their sum is $48+18\sqrt2<80$, proving the result; if $\eta_B\ge1$ use the deterministic branch. The proof of the radius inequality is given in full above. Bennett concentration [11] and its general inverse-scale advantages over Bernstein [12] are established methods; the present refinement concerns their joint use with the specified allocation-variance certificate.


## 30. Inherited short-horizon refinements

These statements retain the earlier, sometimes smaller, sufficient horizon thresholds. They are not counted as new contributions.

### 30.1. The sharper two-arm horizon threshold

**Theorem H14 (inherited two-arm microscopic frontier).** For every $p>1$, put $r=1-1/p$. If
\[
T\ge\max\{6,\lceil1+4/r\rceil\},
\]
then, with $d=(1-\sqrt{1-4s^2})/2$ for $0\le s\le1/2$,
\[
\mathfrak R_{2,T,p,u}(s)=
\begin{cases}
2u(\lceil T/2\rceil-d),&0\le s<1/2,\\
u(T-1),&s=1/2.
\end{cases}
\tag{I1}
\]
The corresponding lower bounds hold for every T; only attainment uses the displayed threshold.

**Proof.** For $s<1/2$, the integer-cell lemma in Section 20 gives a fixed center k for the arm-1 mean. The two deterministic sign environments have inferior means at least $k-d$ and $T-k-d$. Their larger regret is at least $2u(\lceil T/2\rceil-d)$. At $s=1/2$, the same lemma bounds the across-environment mean-count diameter by one. The inferior expected counts on the two sign environments sum to at least $T-1$, giving a regret lower bound $u(T-1)$.

For attainment let $k=\lceil T/2\rceil$, and obtain two independent pairwise comparisons, using two observations of each arm. Start from terminal quotas $(k,T-k)$. If both comparisons favor arm 1, move one count toward it with probability d; if both favor arm 2, move one count toward it with probability d; otherwise keep the baseline. Since $\lfloor T/2\rfloor\ge3$, even the donor has at least two counts, so the initial observations and target quotas are compatible.

If a comparison favors arm 1 with probability t, the signed shift J has probabilities $dt^2$ and $d(1-t)^2$ at $+1$ and $-1$. Hence
\[
\operatorname{Var}J=\frac d2+\left(\frac d2-d^2\right)(2t-1)^2
\le d(1-d)=s^2.
\]
Let $\Delta$ be the mean gap and e the one-comparison error probability. The sign-polarization argument in Section 22 gives $e\le(2u-\Delta)/(ur)$. The expected inferior count is at most $k-d(1-2e)$ whichever label is inferior. Thus its regret is at most
\[
\begin{aligned}
\Delta(k-d)+\frac{2d\Delta}{ur}(2u-\Delta)
&=2u(k-d)+(2u-\Delta)
\left[-(k-d)+\frac{2d\Delta}{ur}\right]\\
&\le2u(k-d).
\end{aligned}
\]
Here $k-d\ge4d/r$ follows from $d\le1/2$ and the stated horizon threshold. For even T this construction at $d=1/2$ also attains $u(T-1)$.

For odd $T=2k+1$ at $s=1/2$, instead make one comparison after one observation from each arm. Give its winner $k+1$ counts and its loser k. Adjacent-integer support guarantees variance at most $1/4$. The regret is at most
\[
\Delta k+\frac{\Delta}{ur}(2u-\Delta)
=2uk+(2u-\Delta)(-k+\Delta/(ur))\le2uk,
\]
since $k\ge2/r$. This proves all of (I1).

### 30.2. The all-horizon finite-sample comparison near the first moment

**Theorem H15 (inherited rare-reward sandwich).** For all $p>1$, $T\ge1$, and feasible s, define
\[
B_{T,s}=\begin{cases}
2(\lceil T/2\rceil-d),&T\text{ odd and }0\le s<1/2,\\
T,&T\text{ even or }s\ge1/2.
\end{cases}
\]
Then
\[
uB_{T,s}\left(\frac r{T+r}\right)^r
\left(\frac T{T+r}\right)^T
\le\mathfrak R_{2,T,p,u}(s)\le uB_{T,s}.
\tag{I2}
\]
Consequently the two bounds are asymptotic whenever $r\log((T+r)/r)\to0$. At fixed T their limit as $p\downarrow1$ agrees with the exact first-moment boundary.

**Proof.** Fix $q\in(0,1)$. Give the two arms rewards $+uq^{-1/p}$ and $-uq^{-1/p}$, respectively, each with probability q and zero otherwise, and also consider the swapped sign assignment. Both moments are admissible and the gap is $2uq^r$. Each zero-reward history has likelihood $(1-q)^T$ times its likelihood on the zero environment, under either sign assignment, because every chosen label independently returns zero with probability $1-q$.

The larger inferior expected count under the zero-environment quota law is at least $T/2$. For odd T and $s<1/2$, the integer variance inequality further gives a lower bound $\lceil T/2\rceil-d$ for that larger count. Indeed the two means sum to T, and their distance from the half-integer $T/2$ is at least $1/2-d$. Retaining only zero histories gives the lower bound $uB_{T,s}q^r(1-q)^T$. Differentiation maximizes it at $q=r/(T+r)$, yielding the first inequality in (I2).

For the upper bound, at even T use deterministic balanced quotas. For odd T and $s<1/2$, mix two adjacent quotas with probability d so the smaller mean count is $\lfloor T/2\rfloor+d$; both variances are $d(1-d)$. For $s\ge1/2$, use the equal mixture, giving both means $T/2$ and variance $1/4$. These static policies give $uB_{T,s}$ because every gap is at most $2u$.

The multiplicative lower factor has logarithm
\[
-r\log((T+r)/r)-T\log(1+r/T)
\ge-r\log((T+r)/r)-r.
\]
The stated assumption implies $r\to0$ (recall $T\ge1$ and $0< r<1$), so this logarithm tends to zero. This proves the asymptotic assertion, without replacing the finite-sample inequality by a merely qualitative criterion.

### 30.3. The smaller divisible and low-center thresholds

**Theorem H16 (inherited balanced-quota refinements).** Let $p>1$, $r=1-1/p$, $T=Kq+m$ and $0\le m< K$. Suppose
\[
q\ge\max\{3,\lceil1/2+2/r\rceil\}.
\tag{I3}
\]
For every $0\le s\le1/2$ a policy satisfies $S\le s$ and
\[
R\le2u(T-q-d).
\tag{I4}
\]
For $m=0$ this bound is exact throughout $0\le s\le1/2$. For arbitrary m it is exact when $s<1/2$ and $K-m>Kd$.

**Proof.** The lower bounds are already proved by the integer-center and endpoint arguments in Section 21, and require no lower bound on q. For the upper bound start from any fixed balanced integer quotas $k_i\in\{q,q+1\}$ summing to T. Obtain two independent tournaments. When both choose i, transfer one count from its cyclic successor to i with probability d. Every final quota is at least $q-1\ge2$, so the initial observations fit the target. If a label and its cyclic predecessor have single-tournament winning probabilities a and b, its count shift has probabilities $da^2,db^2$ at $+1,-1$. For $a+b\le1$, the variance is at most $d(1-d)$ by the calculation of Section 23.1, valid also at $d=1/2$.

Fix a best arm $b_*$, put $D_i=2u-(\mu_* -\mu_i)$ for $i\ne b_*$ and $D=\sum_{i\ne b_*}D_i$. These numbers are nonnegative. If e is the tournament error probability, Section 22 gives $e\le D/(ur)$. The static baseline regret is at most $2u(T-q)-qD$. A transfer toward the true best, with cyclic donor j, improves regret by $2u-D_j$. Its agreement event has probability $(1-e)^2$. The total probability of a false agreement is at most $e^2$, and a false transfer costs at most $2u$. Therefore the net regret increment is at most
\[
-2ud(1-e)^2+dD_j+2ude^2
=-2ud+dD_j+4ude.
\]
Use $D_j\le D$ and $e\le D/(ur)$ to obtain
\[
R\le2u(T-q-d)+[d+4d/r-q]D\le2u(T-q-d),
\]
because $d\le1/2$ and (I3) holds. This proves all claimed ranges without replacing the earlier threshold by the larger sufficient threshold of Theorem 5.

### 30.4. The earlier exceptional nondivisible upper bound

**Proposition H17 (inherited one-loser construction).** Suppose $K\ge4$, $T=Kq+K-1$, $s<1/2$,
\[
d\ge\frac1{K-1},\qquad q+1\ge\frac1{K-1}+\frac2r.
\]
There is a policy with $S\le s$ and
\[
R\le2u(T-q-1).
\tag{I5}
\]
This is the previously established upper bound; no new exactness claim is attached to horizons outside Theorem 5.

**Proof.** Run one tournament. Give $q+1$ terminal counts to every arm except a uniformly chosen tournament loser, who gets q. The displayed threshold forces $q\ge1$, so one observation of each arm fits every quota. A given arm receives the smaller quota with probability $(1-w_i)/(K-1)\le1/(K-1)\le d\le1/2$, where $w_i$ is its winning probability. Hence its variance is at most $d(1-d)$.

Use $D,e$ from the previous proof. The uncorrected vector with all counts $q+1$ has regret $2u(T-q)-(q+1)D$ and total T+1. On a correct tournament the removed loser count reduces regret on average by $2u-D/(K-1)$. On an incorrect tournament it reduces regret by a nonnegative amount. Therefore the expected reduction is at least $2u-D/(K-1)-2ue$, and
\[
R\le2u(T-q-1)+\left[\frac1{K-1}+\frac2r-(q+1)\right]D
\le2u(T-q-1).
\]
All the inherited finite-horizon conclusions thus remain available together with the larger-range formulas proved in this continuation.


## 31. Limits, attribution and verification scope

The general-gauge frontier supplies explicit finite-sample bounds with a polylogarithmic gap. It does not determine the sharp constants or the necessity of the logarithmic factors. Section 27 removes the quadratic-ratio shape restriction by replacing $\rho$ with its variance envelope $\psi$; the stronger earlier constants retain their stated subclass assumptions. Known scale and gauge, independent iid arm streams, and fixed horizon remain essential to the given algorithm. The fixed-$K$ qualitative criteria do not remove the growing-$K$ logarithmic gap. The microscopic exact theorem requires the stated sufficient per-arm horizon and covers $s\le1/2$; the first-moment theorem alone covers every horizon and every feasible budget exactly. The supporting-slope transfer is an extra hypothesis, not a consequence of superlinearity alone. The mean-range threshold in Section 28 concerns a different, explicitly defined functional and does not close the regret frontier above $1/2$.

Earlier results are preserved in Sections 26 and 30, including their sharper short-horizon thresholds, finite-sample rare-reward sandwich, and exceptional nondivisible upper bound. The larger sufficient threshold in Theorem 5 does not supersede these smaller-threshold statements. The newly resolved remainder formulas retain the original model. Our construction does not prove that the worst regret and worst allocation variance occur on the same environment. Finite exact enumeration and numerical diagnostics test implementation and arithmetic cases; the universal statements rest on the written proofs. No Lean theorem or compiled proof package is provided here.

The standard inequalities used are Bernstein concentration, Efron–Stein variance tensorization, Jensen, Hölder and Cauchy–Schwarz. Fixed-total systematic rounding in Section 24 is classical [8]; more general dependent and cumulative rounding guarantees appear in [9,10]. The sample-driven tournament coupling is distinguished from that preexisting rounding operation. The lower-envelope and influence architecture is due to [2], the allocation-variability objective to [1], and the foundational finite-moment comparison to [3]. General convex superlinear constraints are established objects in best-arm identification [5] and in the general-reward bandit literature. This manuscript identifies a constrained worst-case tail-modulus law and exact quota geometry within that literature. Literature access and comparisons are documented separately; no global priority certification or external journal decision is inferred.

## References

[1] Yilun Chen and Jiaqi Lu. *Bandit Allocational Instability*. arXiv:2602.07472v1 (2026). https://arxiv.org/abs/2602.07472

[2] Kaifei Wang, Yinyu Ye and Han Zhong. *Toward the Optimal Regret–Instability Trade-off in Multi-Armed Bandits*. arXiv:2608.17841v1 (2026). https://arxiv.org/abs/2608.17841

[3] Sébastien Bubeck, Nicolò Cesa-Bianchi and Gábor Lugosi. *Bandits With Heavy Tail*. IEEE Transactions on Information Theory 59(11), 7711–7717 (2013). https://doi.org/10.1109/TIT.2013.2277869 . Author version: https://arxiv.org/abs/1209.1727

[4] Lai Wei and Vaibhav Srivastava. *Minimax Policy for Heavy-tailed Bandits*. arXiv:2007.10493v2 (2020), Theorem 7. https://arxiv.org/abs/2007.10493

[5] Shubhada Agrawal, Sandeep Juneja and Peter Glynn. *Optimal $\delta$-Correct Best-Arm Selection for Heavy-Tailed Distributions*. Proceedings of the 31st International Conference on Algorithmic Learning Theory, PMLR 117:61–110 (2020). https://proceedings.mlr.press/v117/agrawal20a.html

[6] Shubhada Agrawal, Sandeep K. Juneja and Wouter M. Koolen. *Regret Minimization in Heavy-Tailed Bandits*. Proceedings of the 34th Conference on Learning Theory, PMLR 134:26–62 (2021). https://proceedings.mlr.press/v134/agrawal21a.html

[7] Subhodip Panda and Shubhada Agrawal. *Regret Tail Characterization of Optimal Bandit Algorithms with Generic Rewards*. arXiv:2604.14876v1 (2026), journal-reference field identifies ISIT 2026. https://arxiv.org/abs/2604.14876

[8] Geoffrey Grimmett. *Stochastic Apportionment*. American Mathematical Monthly 111(4):299–307 (2004). https://doi.org/10.1080/00029890.2004.11920078 . Author version: https://arxiv.org/abs/math/0207033

[9] Rajiv Gandhi, Samir Khuller, Srinivasan Parthasarathy and Aravind Srinivasan. *Dependent Rounding and its Applications to Approximation Algorithms*. Journal of the ACM 53(3):324–360 (2006). https://doi.org/10.1145/1147954.1147956

[10] Paul Gölz, Dominik Peters and Ariel D. Procaccia. *In This Apportionment Lottery, the House Always Wins*. Operations Research 74(1):390–407 (2026; online 2025). https://doi.org/10.1287/opre.2022.0419

[11] George Bennett. *Probability Inequalities for the Sum of Independent Random Variables*. Journal of the American Statistical Association 57(297):33–45 (1962). https://doi.org/10.1080/01621459.1962.10482149

[12] Jon A. Wellner. *The Bennett-Orlicz Norm*. Sankhya A 79:355–383 (2017). https://pmc.ncbi.nlm.nih.gov/articles/PMC6097809/

[13] David L. Donoho and Richard C. Liu. *Geometrizing Rates of Convergence, II*. The Annals of Statistics 19(2):633–667 (1991). https://doi.org/10.1214/aos/1176348114

[14] Yury Polyanskiy and Yihong Wu. *Dualizing Le Cam's method for functional estimation I: General theory*. The Annals of Statistics 54(1):1–24 (2026). https://doi.org/10.1214/25-AOS2498 . Author manuscript: https://people.lids.mit.edu/yp/homepage/data/dual2.pdf

[15] Bart P. G. van Parys and Bert Zwart. *Optimal Estimators for Heavy-Tailed Mean Estimation via Convex Analysis*. arXiv:2606.27899v1 (2026). https://arxiv.org/abs/2606.27899 . Only the primary abstract and metadata were accessible in the present comparison; no theorem-level equivalence is asserted.

[16] Banghua Zhu, Jiantao Jiao and Jacob Steinhardt. *Generalized Resilience and Robust Statistics*. The Annals of Statistics 50(4):2256–2283 (2022). https://doi.org/10.1214/22-AOS2186

---

# Part V. Primary-source positioning of the new results

## V1. What is established here, and what is inherited

The principal allocation conclusion is now the all-arm result obtained by combining Part VI, Theorem M1, with Part VII, Theorem 1. In the original terminal-count variance problem, for $R_0=2uT(1-1/K)$,
\[
 R_0-R^*_{K,T}\!\left(\sqrt{1/4+\varepsilon}\right)
 \asymp
 u\left(1+\sqrt{\frac{T}{K\log(8/\varepsilon)}}\right),
 \qquad 0<\varepsilon\le1/8,
\]
under the explicit sign-deficit condition and $T\ge K\lceil64/\kappa^2\rceil$. Both sides cover growing $K$ and every horizon remainder. The converse caps the changed arm's observed count at the last selected adjacent support pair, giving a finite-selector experiment with a self-consistent observation budget. It does not replace the actual $T$-round bandit by an arbitrary $T/K$-observation model. The upper policy respects causal observation and the exact fixed total. Part I's two-arm and general fixed-observation crossing results remain valid special or companion statements. These results measure second-order savings while the risk itself remains linear.

Part IX further proves $|\sqrt{g(1)}-\sqrt{g(0)}|\le\pi s/2$ along every single-arm mixture path with uniformly bounded count variance. Its score counts only the selectors actually observed by the policy, and the endpoint integration permits zero expected counts. Together with a simpler tuning of the same fixed-total quota policy, it gives
\[
 \frac23us\sqrt{T/K}\le G_{K,T}(s)\le8us\sqrt{T/K}
\]
when $T/K\ge6/\kappa^2$ and $\sqrt{3/8}\le s\le\kappa\sqrt{T/K}/4$. This widens the native matched region beyond small variance slack. The score and Cauchy–Schwarz method are classical; the claim is the stated count-sensitive application and matched full-class regime, with no extension beyond its explicit upper endpoint.

Part II classifies allocation bias versus the complete row functional $C=\sup_p\max_i\sum_jH_{ij}^2/p_j$ among finite continuous separable penalties with positive interior curvature, including nonmonotone reciprocal curvature. Its Gaussian score interpretation is a necessary information inequality. The new Part VIII separately proves a causal upper bound under absolute continuity, a uniform sub-Gaussian proxy and a Poincaré inequality. Its continuous count comparison, global Lipschitz argument, common-array full gradient and tensorization turn the mixed Fisher regularizer into an actual terminal-count variance certificate. The added $K/2$ comparison error and the exploration logarithm are explicit. This does not prove a full-policy $\log K$ lower bound, remove the general minimax logarithmic gap, or extend the causal result to every heavy-tail or sub-Gaussian law.

Part III solves a separate integer-decision problem: interval-unbiased Gaussian estimation. Its pointwise optimization, exact worst-phase expression and sharp inverse calibration use classical completeness and conditional convexity. They do not constrain biased estimators or arbitrary bandit counts.

Part IV is the complete inherited theory. Its two-arm all-budget restart theorem, convex-gauge framework, first-moment boundary and finite-quota refinements are retained without being counted as new.

## V2. Native allocation instability and heavy tails

**[S01]** Yilun Chen and Jiaqi Lu, *Bandit Allocational Instability*, arXiv:2602.07472v1 (2026), introduce the terminal pull-count standard deviation criterion and establish its asymptotic regret tradeoff under active learning. Their concluding discussion leaves arm dependence and logarithmic factors open. Their model and criterion are the direct starting point; this manuscript does not claim to introduce allocation instability. [Primary manuscript](https://arxiv.org/html/2602.07472v1).

**[S02]** Kaifei Wang, Yinyu Ye and Han Zhong, *Toward the Optimal Regret–Instability Trade-off in Multi-Armed Bandits*, arXiv:2608.17841v1 (2026), prove a finite-time product lower bound and an SLE-UCB upper bound with a logarithmic arm factor. Their Assumption 2.1 bounds means by $M$ and imposes a common sub-Gaussian scale; Theorem 3.1 requires $T>K$ and worst regret at most $MT/8$. Section 7 already uses pooled Gaussian counts and the arm with smallest expected allocation, without requiring symmetric policies. Running lower envelopes, pull-count stabilizers, offline prefixes and single-reward sensitivity are inherited architecture. The lower theorem does not resolve the nearly linear-regret region of Part I under its stated regret condition; the upper variance certificate also retains an additive $2\sqrt T$, so it gives no $s\approx1/2$ feasibility certificate. This comparison now uses the primary full text, including its model, main theorems and lower-bound proof. [Primary full text](https://arxiv.org/pdf/2608.17841v1).

**[S03]** Sébastien Bubeck, Nicolò Cesa-Bianchi and Gábor Lugosi, *Bandits With Heavy Tail*, IEEE Transactions on Information Theory 59(11), 7711–7717 (2013), establish robust heavy-tail bandit methods and corresponding lower bounds. The new requirement here is uniform control of final-count variance, and specifically its lattice-critical excess. Truncation and robust estimation themselves are established tools. [Published author copy](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/01/BCL13.pdf); [DOI](https://doi.org/10.1109/TIT.2013.2277869).

**[S04]** Yury Polyanskiy and Yihong Wu, *Dualizing Le Cam's Method for Functional Estimation I: General Theory*, The Annals of Statistics 54(1), 1–24 (2026), give general conditions under which convex duality identifies statistical estimation rates through two-point moduli. This is a benchmark for general statistical structure, not a result being replaced: the additional object here is a bounded integer decision constrained by unconditional variance throughout an adaptive experiment. [Author text](https://people.lids.mit.edu/yp/homepage/data/dual2.pdf); [DOI](https://doi.org/10.1214/25-AOS2498).

General known convex superlinear moment classes already occur in Agrawal, Juneja and Glynn, ALT 2020 [S05], and heavy-tail best-arm and regret theory is further developed by Agrawal, Juneja and Koolen, COLT 2021 [S06]. Wei and Srivastava's Robust MOSS [S07] already supplies a log-free unconstrained heavy-tail minimax rate with moment-dependent constants. These facts rule out counting the distribution class or a routine replacement of UCB by MOSS as a new stability theorem. [S05](https://proceedings.mlr.press/v117/agrawal20a.html); [S06](https://proceedings.mlr.press/v134/agrawal21a.html); [S07](https://arxiv.org/pdf/2007.10493v2).

## V3. Replicability, small lists and the variance barrier

**[S09]** Dixon, Pavan, Vander Woude and Vinodchandran, *List and Certificate Complexities in Replicable Learning*, NeurIPS 2023, already use geometric rounding to produce small sets of possible outputs. In particular their one-dimensional estimation guarantee has the familiar accuracy-squared and logarithmic failure dependence. Thus a two-candidate output and a rounding argument are not new by themselves. [Official full text](https://proceedings.neurips.cc/paper_files/paper/2023/file/61d0a96d4a73b626367310b3ad32579d-Paper-Conference.pdf).

Part I instead controls the quadratic tail mass forced by \(\operatorname{Var}Z\le1/4+\varepsilon\) at every half-integer mean crossing. Disjoint adjacent-integer pairs yield an affinity requirement; repeatedly crossing them consumes the experiment's parameter-angle length. The resulting finite-horizon obstruction applies to every policy in the stated convex model and is matched for the original regret objective. A failure probability for a prescribed small list is not assumed equivalent to this unconditional variance constraint.

**[S10]** Chen, Bastan, Pavan and Vinodchandran, *The Price of List Replicability: Tight Bounds for Bias Estimation*, arXiv:2611.04532v1 (2026), gives list-size-dependent coin-estimation bounds. Its Theorem 3.4 recalls the earlier two-list bound $O(\alpha^{-2}\log(1/\delta))$ in dimension one. Its Theorem 5.11 gives a lower bound $\Omega(\alpha^{-2})$ for that specialization, without identifying a sharp failure-probability factor. Appendix B, Lemma B.2, already proves a likelihood-ratio second-moment bound for arbitrary adaptive coin sampling; together with Lemma 5.6 it yields exponential event-probability transfer. Adaptive information transfer is therefore also prior art. The primary full text has now been checked at these locations. It does not state the same unconditional $\operatorname{Var}Z-1/4$ mean-crossing or allocation-regret conclusion in the inspected results. The narrower distinction is the explicit lattice-variance slack, its general convex-experiment obstruction, and its matched native regret realization. [Primary full text](https://arxiv.org/pdf/2611.04532v1).

The shared-randomness replication criteria in Hopkins, Impagliazzo, Kane, Liu and Ye, *Replicability in High Dimensional Statistics* [S11], and Komiyama, Ito, Yoshida and Koshino, *Replicability is Asymptotically Free in Multi-Armed Bandits* [S12], concern agreement between independent data runs using common random seeds. Such criteria differ from variance over all randomness in a single terminal count. Their geometric and information techniques are relevant neighbors, but their parameters cannot be substituted directly for the \(\varepsilon\) in Theorem A. [S11 author text](https://cseweb.ucsd.edu/~dakane/HighDimensionReplicability); [S12 primary text](https://arxiv.org/pdf/2402.07391).

## V4. Gaussian integer decisions and quantization

**[S14]** Gilles Pagès and Benedikt Wilbertz, *Intrinsic Stationarity for Vector Quantization: Foundation of Dual Quantization*, SIAM Journal on Numerical Analysis 50(2) (2012), develop randomized splitting that preserves the conditional mean and is locally optimal for suitable quantization costs. The adjacent-integer conditional minimization in Part III is an instance of established mean-preserving quantization geometry; no novelty is assigned to that operation. [Full author text](https://arxiv.org/pdf/1010.4642); [DOI](https://doi.org/10.1137/110827041).

Schneeweiss and Komlos, *Probabilistic Rounding and Sheppard's Correction* [S15], already analyze moment corrections under randomized rounding. Gray and Stockham, *Dithered Quantizers*, IEEE Transactions on Information Theory 39(3), 805–812 (1993) [S17], analyze quantizers through characteristic functions. An, arXiv:2102.08483 [S21], also gives Gaussian deterministic-rounding Fourier moment formulas. Exact Fourier descriptions of rounding are therefore background rather than an independent novelty claim. [S21 primary text](https://arxiv.org/pdf/2102.08483). [S15 author text](https://epub.ub.uni-muenchen.de/8661/1/tr045.pdf); [S17 DOI](https://doi.org/10.1109/18.256489).

Part III adds the specified statistical decision optimization: unbiasedness on any nonempty open interval forces the conditional mean given the Gaussian sufficient statistic to equal that statistic almost everywhere. This identifies the optimum over all randomized integer outputs, not merely over a selected rounding family. The exact worst-phase formula and its small-noise inverse then quantify the variance slack, including the logarithmic second term and constant. The completeness principle and Fourier and heat-kernel tools remain classical.

Khan's *A Note on Hammersley's Inequality for Estimating the Normal Integer Mean* (2003) [S13] concerns an integer-valued parameter, whereas here the unknown parameter varies over a real interval and the decision is integer-valued. Carbone and Petri's *Mean Value and Variance of Noisy Quantized Data* (1998) [S16] is a closer neighbor for quantized Gaussian moments. Only primary abstracts and metadata were available for these two papers in the present check, so the comparison distinguishes decision problems without claiming to have ruled out identical intermediate formulas. [S13 DOI](https://doi.org/10.1155/S016117120320822X); [S16 DOI](https://doi.org/10.1016/S0263-2241(98)00018-9).

## V5. Which smoothness functional is new

**[S18]** Epasto, Mahdian, Mirrokni and Zampetakis, *Optimal Approximation–Smoothness Tradeoffs for Soft-Max Functions*, NeurIPS 2020, use the same linear utility approximation error as \(B\). They establish approximation–smoothness tradeoffs with global Rényi-divergence and norm-based smoothness criteria, including dimension-dependent lower bounds. General soft-max tradeoffs and logarithmic dimension costs are thus established prior results. [Official full text](https://proceedings.neurips.cc/paper_files/paper/2020/file/1bd413de70f32142f4a33a94134c5690-Paper.pdf).

The present criterion is specifically the local full-row expression \(\sum_j H_{ij}^2/p_j\); its weights depend on the allocation itself, and it includes cross-arm derivatives. Part II proves the matching \(B^2C=\Theta(\log K)\) order for the stated separable class. No equivalence with the global smoothness assumptions of [S18] is used or asserted. The independent Gaussian score calculation states exactly its necessary stability interpretation and the reachability qualification on bounded mean domains.

**[S19]** Abernethy, Lee and Tewari, *Fighting Bandits with a New Kind of Smoothness*, NeurIPS 2015, already use alternative regularization and differential consistency in adversarial bandits. Their control of diagonal Hessian quantities is distinct from the weighted squared entire row above. **[S20]** Blondel, Martins and Niculae, *Learning with Fenchel–Young Losses*, JMLR 21 (2020), organize regularized simplex prediction, convex duality and Shannon, quadratic and Tsallis examples. Accordingly, neither regularized prediction nor mixing familiar penalties is claimed as a new modeling framework. [S19 official paper](https://proceedings.neurips.cc/paper_files/paper/2015/file/5caf41d62364d5b41a893adc1a9dd5d4-Paper.pdf); [S20 official paper](https://jmlr.org/papers/volume21/19-021/19-021.pdf).

## V6. Scope of the novelty conclusion

Within the inspected primary literature, no source has been identified that explicitly supplies the same native \(1/4+\varepsilon\) variance-constrained allocation window together with its matching minimax regret, or the same full-separable \(B^2C\) classification. This is a bounded literature finding. Some other sources remain available only through primary abstracts, and possible equivalent formulations limit any priority conclusion. The two direct neighbors [S02] and [S10] were subsequently obtained in full; their inspected results and adaptive-information techniques are explicitly accounted for above. The manuscript therefore states the mathematical results and direct comparisons without asserting an exhaustive global first.

The main unresolved problem inherited from Part IV is still the general growing-\(K\) logarithmic minimax gap. The new all-arm critical frontier and the causal Poincaré-subclass theorem enlarge the proved scope without resolving that gap. The Fisher classification is over the stated separable map class, and the Gaussian integer experiment remains restricted by unbiasedness.


## V7. Causal regularization and Poincaré: direct neighbors

**[S23]** Halder, Sengupta, Chowdhury, Praharaj and Khamaru, *Stabilizing Bandits using Regularization: Precise Regret and A Quantitative Central Limit Theorem*, arXiv:2603.10184v2 (2026), analyze regularized stochastic mirror descent. Their Algorithm 3.1 and Theorems 1–2 give a relative stability condition for averaged sampling probabilities, a Berry–Esseen bound, and comparison with a regularized regret benchmark under bounded losses. Regularization as a means of stabilizing bandits is therefore established. Part VIII instead bounds the absolute unconditional variance of the actual terminal count, with all tuning and the discrete-count error explicit. Relative convergence of averaged probabilities is not silently identified with this criterion. [Primary full text, v2](https://arxiv.org/pdf/2603.10184v2).

**[S24]** Perneczky, Abeille and Janz, *Variance-sensitive Thompson sampling for generalised linear bandits, revisited*, arXiv:2606.00431v1 (2026), use Gaussian Poincaré in a frequentist Thompson-sampling regret proof. Their Lemma 4.5 controls a support function of a Gaussian parameter draw; their main theorem assumes a warm-up. Thus Poincaré, almost-everywhere derivatives and Lipschitz approximation in bandit analysis are prior tools. Part VIII applies tensorization over the independent reward table to a continuous terminal allocation, controls its entire Fisher-weighted derivative row, and transfers the variance guarantee to actual integer counts. The stated comparison concerns these different random objects and conclusions; no first use of Poincaré in bandits is claimed. [Primary full text, v1](https://arxiv.org/pdf/2606.00431v1).

Relative to [S02], Part VIII retains the running lower-envelope and monotone index architecture, but supplies a new continuous-allocation comparison with deterministic coordinate error in $[-(K-1),1]$ and a common-array gradient proof. The causal theorem's absolute-continuity and Poincaré hypotheses are stronger than an unrestricted sub-Gaussian model. Neither this restricted theorem nor the static geometry is presented as settling [S02]'s full minimax question.

---

# Part VI. Causal all-arm critical achievability

## M1. Model and exact policy guarantee

Let the convex integrable reward class and its known constants `u>0` and
`0< kappa<=1` satisfy the sign-deficit assumptions in Part I, equation (1.1).
There are `K>=2` independent iid arm streams, a deterministic integer horizon
`T`, and identical parameter-independent nonanticipating policy kernels across
environments. Write

\[
 R_0=2uT(1-1/K),\quad q_0=T/K,\quad
 G_{K,T}(s)=R_0-R^*_{K,T}(s),
 \qquad S(\pi)^2=\sup_\nu\max_i\operatorname{Var}_\nu N_i.
 \tag{M1}
\]

The balanced random adjacent-quota law gives mean counts `q_0` and variances
at most `1/4`, so `R_0` is a feasible reference loss when `s>=1/2`.

**Theorem M1 (all-arm critical achievability).** Suppose

\[
 0<\varepsilon\le1/8,\quad s^2=1/4+\varepsilon,
 \quad T\ge K\left\lceil64/\kappa^2\right\rceil.
 \tag{M2}
\]

Then a causal policy satisfies `S(pi)<=s` and

\[
 G_{K,T}(s)\ge\frac{u}{64}
       \left(1+\sqrt{\frac{T}{K\log(8/\varepsilon)}}\right).
 \tag{M3}
\]

The constant is independent of `K,T,epsilon,kappa,u` and of the reward class.
This is the original `K`-arm worst-regret and marginal count-variance model;
there is no independent-rounding relaxation of the fixed total `sum N_i=T`.
As in the two-arm theorem, the regret itself remains linear in this region.

The proof uses a new application of classical conditional-mean-preserving
fixed-total rounding. Neither stochastic rounding nor systematic dependent
rounding is claimed as a new operation. The quantitative variance-slack bound,
its joint-quota use, and the exact full-class risk calculation are stated below.

## M2. A scalar variance lemma for unbiased rounding

For any real `W` with a finite second moment, an adjacent unbiased rounded
variable `J` has conditional law

\[
 \Pr(J=\lfloor W\rfloor+1\mid W)=\{W\},\qquad
 \Pr(J=\lfloor W\rfloor\mid W)=1-\{W\}.
 \tag{M4}
\]

Only this scalar conditional marginal is required; different coordinates may
be dependently rounded. Put `m=EW`, `X=W-m`, and suppose `X` is centered
sub-Gaussian with proxy `v`, meaning `E exp(tX)<=exp(vt^2/2)` for all real `t`.

**Lemma M2 (exponentially small excess above one quarter).** If
`0< v<=1/2048`, then

\[
 \operatorname{Var}J\le\frac14+32v\exp[-1/(32v)].
 \tag{M5}
\]

If `v=0`, `W` is constant and `Var J<=1/4` directly.

**Proof.** Let `a=floor m`, `x=m-a in [0,1)`, and
`g(w)={w}(1-{w})`. Total variance gives

\[
 \operatorname{Var}J=\operatorname{Var}W+E g(W)
 =x(1-x)+E F_a(W),\quad
 F_a(w)=(w-a)(w-a-1)+g(w).
 \tag{M6}
\]

The following nonnegative, locally finite identity follows by checking each
unit interval; both sides are continuous and affine with the same slopes there:

\[
 F_a(w)=2\sum_{j=0}^{\infty}(w-a-1-j)_+
       +2\sum_{j=0}^{\infty}(a-w-j)_+.
 \tag{M7}
\]

If `x in [1/4,3/4]`, the two boundary distances from `m` are at least `1/4`.
For `d>0`, integration of the Chernoff tail yields

\[
 E(X-d)_+\le\int_d^\infty e^{-t^2/(2v)}dt
 \le\frac{v}{d}e^{-d^2/(2v)},
 \tag{M8}
\]

and the same holds for `-X`. Since
`(j+1/4)^2-(1/4)^2 >= j/2`, (M7) implies

\[
 E F_a(W)\le
 \frac{16v e^{-1/(32v)}}{1-e^{-1/(4v)}}
 \le32v e^{-1/(32v)}.
 \tag{M9}
\]

If instead `x` is outside that central interval, `x(1-x)<=3/16`.
In (M7) the `j=0` terms are at most `2E|X|`. For `z>=0`,
`sum_{j>=1}(z-j)_+ <= z^2/2`, by comparison with the integral over `[0,z]`.
The remaining terms in (M7) are therefore at most `E X^2`.
The sub-Gaussian assumption implies `E X^2<=v`, so

\[
 E F_a(W)\le2\sqrt v+v\le1/16
 \quad(0< v\le1/2048).
 \tag{M10}
\]

Consequently this second case has `Var J<=1/4`. Combining the cases proves
(M5). All termwise expectations in (M7) are justified by nonnegativity and
the finite second moment. QED.

For the explicit choice

\[
 v=\frac1{512\log(8/\varepsilon)},
 \tag{M11}
\]

we have `v<1/2048` because `log(64)>4`, and

\[
 32v e^{-1/(32v)}
 =32v(\varepsilon/8)^{16}\le\varepsilon.
 \tag{M12}
\]

This calculation controls unconditional variance, including the rounding seed;
it does not substitute a high-probability event for a variance constraint.

## M3. Joint integer quotas and the causal policy

Take

\[
 n=\lfloor q_0/2\rfloor,\qquad L=2\sqrt{nv},
 \tag{M13}
\]

with (M11). First sample every arm exactly `n` times, and let
`hat(theta)_i` be its empirical fraction of strictly positive rewards. Define

\[
 W_i=q_0+L\left(\widehat\theta_i-
                    \frac1K\sum_{j=1}^K\widehat\theta_j\right).
 \tag{M14}
\]

The targets always sum to `T`. Set `b_i=floor W_i`, `r_i=W_i-b_i`, and
`c_i=sum_{j<=i}r_j`, with `c_0=0`. Since the total target is an integer,
`c_K=T-sum_i b_i` is a nonnegative integer. Draw a single independent
uniform `U in [0,1)` and set

\[
 N_i=b_i+\lfloor c_i+U\rfloor-\lfloor c_{i-1}+U\rfloor.
 \tag{M15}
\]

Each increment is either zero or one, has conditional expectation `r_i`,
and the increments sum exactly to `c_K`. Thus the conditional marginal of
each `N_i` is (M4), `E[N_i|W]=W_i`, and `sum_i N_i=T` exactly.

Under (M2), `q_0>=64/kappa^2>=64`, `n>=q_0/3`, and `n<=q_0/2`.
Also `L<=sqrt(2q_0v)<=sqrt(q_0/1024)<=q_0/2`. Hence
`W_i>=q_0-L>=q_0/2>=n`; because `n` is an integer, every realized quota
has `N_i>=n`. After computing these quotas, simply finish sampling each arm
up to its quota in a fixed deterministic order. This is a nonanticipating
policy using exactly `T` observations; no rewards observed in the completion
phase affect its quotas.

For each coordinate, (M14) is a sum of `Kn` independent Bernoulli variables.
Hoeffding's lemma gives a centered sub-Gaussian proxy

\[
 v_i=\frac{L^2}{4n}
 \left[(1-1/K)^2+\frac{K-1}{K^2}\right]
 =v(1-1/K)\le v.
 \tag{M16}
\]

Lemma M2 applied with the larger common proxy `v`, followed by (M12), proves
`Var N_i<=1/4+epsilon` simultaneously for every arm and every admissible law.
The dependence between the rounded coordinates does not affect this marginal
calculation and enforces the required exact total.

## M4. Exact worst-case regret of this policy

Write `theta_i=Pr(X_i>0)` and `bar(theta)=K^-1 sum theta_i`. From the exact
conditional means in (M15),

\[
 E N_i=q_0+L(\theta_i-\overline\theta).
 \tag{M17}
\]

**Proposition M3 (exact full-class risk).** Whenever the above policy is
feasible and `q_0>=L/K+2L/kappa`, its worst regret is exactly

\[
 R(\pi)=2u(1-1/K)(T-L).
 \tag{M18}
\]

**Proof.** Choose any best arm `b`. Set
`a=u-mu_b>=0`, `b_i=u+mu_i>=0` for `i!=b`,
`D=(K-1)a+sum_{i!=b}b_i`, and `Delta_i=mu_b-mu_i`.
Then `sum_i Delta_i=2u(K-1)-D` and each `Delta_i` is nonnegative.
The reference sign vector is `e_b`. Define `eta=theta-e_b`; the sign-deficit
assumption gives

\[
 -a/(u\kappa)\le\eta_b\le0,
 \quad0\le\eta_i\le b_i/(u\kappa)\quad(i\ne b).
 \tag{M19}
\]

Put `bar(Delta)=K^-1 sum Delta_i`. At `theta=e_b`, the second term in the
regret expression from (M17) equals `-L bar(Delta)`. Its change for general
`theta` is `L sum_i(Delta_i-bar(Delta)) eta_i`. The best-arm summand is at
most `2(K-1)a/(K kappa)`, and the sum of the others is at most
`2 sum_{i!=b} b_i/kappa`, using `Delta_i<=2u` and discarding favorable
negative coefficients. Thus the whole change is at most `2LD/kappa`.
Consequently

\[
 R_\nu(\pi)\le R_0-2uL(1-1/K)
                 -\left(q_0-L/K-2L/\kappa\right)D.
 \tag{M20}
\]

The last term is nonpositive under the stated condition. When arm `b` is
deterministic `+u` and all others are deterministic `-u`, `D=0` and all
preceding inequalities are equalities. These laws belong to the class. This
proves both directions of (M18). QED.

Under (M2), `L<=sqrt(q_0/1024)`, and `kappa sqrt(q_0)>=8`. Therefore
`3L/kappa<=q_0`; since `kappa<=1` and `K>=2`, this implies the condition of
Proposition M3. Thus this policy saves exactly `2uL(1-1/K)>=uL` relative
to `R_0`.

## M5. A self-contained constant saving for every remainder

A separate one-tournament policy supplies the additive constant without using
any strengthened sign condition at atoms of zero. Sample each arm once and let
`J` maximize the observed indicator `1{X_i>0}`, with fixed
parameter-independent tie-breaking. Set `L_0=1/4` and targets

\[
 W_i=q_0+L_0(1\{J=i\}-1/K),
 \tag{M22}
\]

then apply the same conditional-unbiased fixed-total rounding (M15), and finish
all quotas. Since `q_0>=64`, every quota is at least one.

For completeness, if a real random variable is supported in any interval of
length `L_0<=1/4`, its adjacent unbiased rounded value has variance at most
`1/4`. If the interval lies within one unit cell, the rounded output is supported
on that cell's two endpoints. If it crosses an integer `k`, every input point
is within `L_0` of `k`. Hence its conditional rounding variance is at most
`L_0(1-L_0)`, and its own variance is at most `L_0^2/4` by the elementary
bounded-interval variance inequality. Their sum is
`L_0-3L_0^2/4<=1/4`. Intervals with an integer endpoint are included by either
argument. This proves the claimed budget for (M22) in every remainder case.

Write `w_i=Pr(J=i)` and use the notation `a,b_i,D,Delta_i` from Proposition M3.
The event that the best arm's observation is strictly positive and every other
arm's observation is nonpositive makes it the strict tournament winner. Thus

\[
 1-w_b\le\Pr(X_b\le0)+\sum_{i\ne b}\Pr(X_i>0)
 \le\frac{a+\sum_{i\ne b}b_i}{u\kappa}
 \le\frac{D}{u\kappa}.
 \tag{M23}
\]

The weak/strict inequalities here are exactly the assumptions in (1.1); no
bound on `Pr(X_i>=0)` is being imported. Conditional unbiasedness gives
`E N_i=q_0+L_0(w_i-1/K)`. Therefore

\[
\begin{split}
 R_\nu
 &=q_0\sum_i\Delta_i-
      \frac{L_0}{K}\sum_i\Delta_i+L_0\sum_i\Delta_iw_i\\
 &\le R_0-2uL_0(1-1/K)
      -(q_0-L_0/K-2L_0/\kappa)D.
\end{split}
\tag{M24}
\]

Here `sum_i Delta_i w_i<=2u(1-w_b)<=2D/kappa`. The last coefficient is
nonnegative under (M2), and deterministic opposite-sign arms attain equality.
This policy consequently saves exactly `2uL_0(1-1/K)>=u/4` while obeying the
critical budget itself. The sharper inherited exact critical formulas remain
available in Part IV, but are not needed for this constant-order step.

The policy of M3--M4 also gives, using `n>=q_0/3`,

\[
 G_{K,T}(s)\ge uL
 \ge\frac{u}{\sqrt{384}}
          \sqrt{\frac{q_0}{\log(8/\varepsilon)}}.
 \tag{M21}
\]

The maximum of the two feasible savings is at least half their sum.
As `1/(2 sqrt(384))>1/64` and `1/8>1/64`, (M3) follows. The two candidate
policies have explicit deterministic guarantees depending only on known
parameters, so choosing the better guarantee is itself a parameter-independent
admissible policy. No data-dependent selection between policies is needed.

## M6. Interpretation and nonclaims

This construction works for growing `K` in the exact original product moment
class, including all horizon remainders under (M2). It shows the gain can be
of order `u sqrt(T/[K log(1/epsilon)])`; it does not remove the macroscopic
growing-arm logarithmic regret gap. A matching all-policy converse requires
the count-capped experiment argument developed separately. Until that converse
is written and independently checked, this note is an achievability theorem.

The new proof uses only signs of the pilot rewards, so arbitrary heavy tails
are admitted subject to the sign-deficit condition. Its joint rounding law is
classical and is the same fixed-total marginal construction already attributed
in Part IV. The new scalar inequality is sufficient, with deliberately loose
constants; it is not an exact worst-sub-Gaussian rounding formula. The horizon
and numerical constants are sufficient rather than optimal.

---

# Part VII. Count-sensitive all-arm critical converse

## 1. Model, main conclusion, and scope

Let \(K\ge2\) and \(T\ge1\) be integers. A policy uses \(T\) nonanticipating
actions, with parameter-independent action kernels and independent private
randomness. Conditional on their laws, the \(K\) arms supply independent iid
reward streams. Let \(\mathcal P\) be a convex class of integrable probability
laws containing \(\delta_{-u}\) and \(\delta_u\), where \(u>0\), and assume
\(|\mathbb E_P X|\le u\) for every \(P\in\mathcal P\). Define

\[
 R_{K,T}(\pi)=\sup_{\nu\in\mathcal P^K}
       \sum_{i=1}^K(\mu_*(\nu)-\mu_i(\nu))\mathbb E_\nu N_i,
 \qquad
 S_{K,T}(\pi)^2=\sup_{\nu\in\mathcal P^K}
                  \max_{1\le i\le K}\operatorname{Var}_\nu N_i,
 \tag{1.1}
\]

\[
 R^*_{K,T}(s)=\inf_{\pi:S_{K,T}(\pi)\le s}R_{K,T}(\pi),
 \qquad
 R_0=2uT(1-1/K),\qquad
 G_{K,T}(s)=R_0-R^*_{K,T}(s).
 \tag{1.2}
\]

The reference risk \(R_0\) is feasible for \(s\ge1/2\). To see this, write
\(T=Ka+b\), \(0\le b< K\), independently choose a uniformly random subset of
\(b\) arms, assign quota \(a+1\) to those arms and \(a\) to the others, and
sample the assigned quotas in a fixed order. Each mean count is \(T/K\),
and each count variance is \((b/K)(1-b/K)\le1/4\). Its risk is \(R_0\),
attained by one deterministic \(+u\) arm and \(K-1\) deterministic \(-u\)
arms. Consequently \(G_{K,T}(s)\ge0\) in the stated region.

**Theorem 1 (all-arm critical converse).** For every \(K\ge2\), \(T\ge1\),
and \(0<\varepsilon<1/2\), set

\[
 s^2=\frac14+\varepsilon,\qquad
 \ell=\log\frac1{2\varepsilon},\qquad
 \beta=\frac{\pi^2}{\ell},
 \qquad
 \Psi_\varepsilon(m)=
 3+\frac{\beta}{2}
 +\sqrt{\beta\left(m+\frac72\right)
                  +\frac{\beta^2}{4}+\frac{\pi^2}{2}}.
 \tag{1.3}
\]

Then

\[
 0\le G_{K,T}(s)
 \le \min\left\{
       R_0,\;2u\Psi_\varepsilon(T/K)
       \right\}.
 \tag{1.4}
\]

In particular, if \(0<\varepsilon\le1/8\), then

\[
 \boxed{\quad
 G_{K,T}(s)\le
 28u\left(1+\sqrt{\frac{T}{K\log(8/\varepsilon)}}\right).
 \quad}
 \tag{1.5}
\]

The constants in (1.4)--(1.5) do not depend on \(K,T,u\), the policy, or the
particular reward class. No sign-deficit assumption is needed for the
converse. The proof applies to randomized, asymmetric, fully adaptive
policies. It does not assume that expected counts vary monotonically with
the changed arm's mean.

Part VI, Theorem M1, proves under the stated sign-deficit condition with constant
\(\kappa\in(0,1]\) that, for
\(T\ge K\lceil64/\kappa^2\rceil\) and \(0<\varepsilon\le1/8\),

\[
 G_{K,T}(s)\ge
 \frac{u}{64}
 \left(1+\sqrt{\frac{T}{K\log(8/\varepsilon)}}\right).
 \tag{1.6}
\]

Thus, subject to that upper theorem's assumptions, the original all-arm
critical-window problem has the uniform order

\[
 G_{K,T}\!\left(\sqrt{1/4+\varepsilon}\right)
 \asymp u\left(1+\sqrt{\frac{T}{K\log(8/\varepsilon)}}\right),
 \tag{1.7}
\]

including growing \(K\) and all horizon remainders. Equation (1.7)
follows by combining (1.5) and (1.6). The macroscopic growing-arm logarithmic
regret gap remains outside this result. The risk itself remains linear in
\(T\) in this small-variance region; the quantity in (1.7) is the improvement
over the feasible balanced risk.

## 2. Integer concentration and affinity

For probability measures \(P,Q\), let

\[
 \mathsf A(P,Q)=\int\sqrt{dP\,dQ}\in[0,1]
 \tag{2.1}
\]

denote Hellinger affinity. Applying the same Markov kernel to \(P,Q\)
increases this quantity: the assertion follows by Cauchy--Schwarz on each
output fiber, or by conditional expectation with respect to a common
dominating measure.

**Lemma 2 (half-integer support concentration).** If an integer-valued
random variable \(Z\) has finite variance,

\[
 \mathbb EZ=k+\frac12,\qquad
 \operatorname{Var}Z\le\frac14+\varepsilon,
 \tag{2.2}
\]

then

\[
 \Pr\{Z\notin\{k,k+1\}\}\le\frac{\varepsilon}{2}.
 \tag{2.3}
\]

**Proof.** On the integers, \((z-k)(z-k-1)\) is nonnegative, is zero on
\(\{k,k+1\}\), and is at least two elsewhere. Its expectation is
\(\operatorname{Var}Z-1/4\le\varepsilon\). This proves (2.3).
\(\square\)

Suppose laws \(P,Q\) assign mass at least \(1-\varepsilon/2\) to disjoint
sets \(A,B\), respectively. Partitioning the affinity integral over \(A\)
and \(A^c\) gives

\[
 \begin{split}
 \mathsf A(P,Q)
 &\le \sqrt{P(A)Q(A)}
       +\sqrt{P(A^c)Q(A^c)}\\
 &\le \sqrt{Q(A)}+\sqrt{P(A^c)}
 \le \sqrt{2\varepsilon}.
 \end{split}
 \tag{2.4}
\]

In particular, (2.4) applies to the two count laws when their half-integer
means are \(k+1/2\) and \(k+5/2\). It continues to apply after mapping both
counts to \(\min\{N,c\}\), provided the integer cap satisfies \(c\ge k+3\).
Indeed, both central pairs \(\{k,k+1\}\), \(\{k+2,k+3\}\) are unchanged by
that map, and their retained mass is at least its original value. Their
disjointness is unchanged.

The means after capping need not remain half-integers. We never apply
Lemma 2 to those new means. Lemma 2 is applied to the original count laws,
and only its mass statement is carried through the cap.

## 3. An exact finite observation construction

Fix an arm \(j\), fix the laws of all other arms, and fix two laws
\(P_j^0,P_j^1\) for arm \(j\). Consider the one-arm mixture path

\[
 P_{j,q}=(1-q)P_j^0+qP_j^1,\qquad 0\le q\le1.
 \tag{3.1}
\]

For any fixed policy let \(N_j(q)\) be its terminal count and
\(g(q)=\mathbb E_qN_j\). The symbol \(N_j(q)\) denotes a family of count
laws; the policy has no access to \(q\).

**Lemma 3 (count cap limits the informative observations).** For every
integer \(c\in\{1,\ldots,T\}\), define
\(Z_c(q)=\min\{N_j(q),c\}\). Its law is the image, under one common
parameter-independent Markov kernel, of \(c\) independent
Bernoulli\((q)\) variables and a parameter-independent random seed.
Consequently, for every \(q,q'\in[0,1]\),

\[
 \mathsf A\bigl(\mathcal L_q(Z_c),\mathcal L_{q'}(Z_c)\bigr)
 \ge
 \left(\sqrt{qq'}+\sqrt{(1-q)(1-q')}\right)^c.
 \tag{3.2}
\]

**Proof.** A full independent seed can contain the policy's private
randomness, reward tables for the fixed other arms, and two independent
tables \(X^0_1,\ldots,X^0_T\) and \(X^1_1,\ldots,X^1_T\) with laws
\(P_j^0,P_j^1\). All of these objects have distributions independent of
\(q\). On the \(r\)-th observation of arm \(j\), use an independent
Bernoulli\((q)\) selector \(B_r\) and return \(X^{B_r}_r\). This produces
the required iid mixture stream.

Run the original policy until either horizon \(T\) or its \(c\)-th pull of
arm \(j\), whichever occurs first. If the latter occurs, return \(c\)
immediately; otherwise return the number of pulls of arm \(j\) by horizon
\(T\). This computation needs no selector after \(B_c\). For the same
reward tables and private randomness, it returns exactly
\(\min\{N_j,c\}\): every action before hitting the cap is an original
policy action, and the output is already determined when the cap is hit.
It is unnecessary to prescribe any further actions.

The simulator is a common kernel of the first \(c\) selectors and the
parameter-independent seed. Independent Bernoulli product laws have
affinity
\[
  \left(\sqrt{qq'}+\sqrt{(1-q)(1-q')}\right)^c,
\]
because their affinity factors over the \(c\) coordinates. A common
independent seed does not change it, and mapping to the simulator output
can only increase it. This proves (3.2), including \(q=0,1\) and general
endpoint reward laws. \(\square\)

An equivalent implementation changes the policy so that it never samples
arm \(j\) again after the cap. Its final arm-\(j\) count is the same
\(Z_c\). The halted simulator above makes the required equality explicit
and avoids any assumptions about later action choices.

The mean \(g(q)\) is continuous. One proof is to pre-generate \(T\)
selectors, condition on their binary vector, and integrate the independent
seed. For numbers \(a_b\in[0,T]\), independent of \(q\),

\[
 g(q)=\sum_{b\in\{0,1\}^T}
       a_b\,q^{|b|}(1-q)^{T-|b|}.
 \tag{3.3}
\]

Thus \(g\) is a polynomial, including when the endpoint reward laws are
continuous or unbounded and the policy is randomized. The argument
concerns the bounded count, so no reward-moment interchange is needed.

## 4. A self-consistent mean-movement theorem

**Theorem 4 (one-arm mean movement).** Suppose the original count satisfies

\[
 \operatorname{Var}_q N_j\le\frac14+\varepsilon
 \quad\text{for every }q\in[0,1],
 \qquad 0<\varepsilon<1/2.
 \tag{4.1}
\]

Let

\[
 m=\min\{g(0),g(1)\},\qquad
 r=|g(1)-g(0)|.
 \tag{4.2}
\]

Then

\[
 r\le \min\{T-m,\Psi_\varepsilon(m)\},
 \tag{4.3}
\]

with \(\Psi_\varepsilon\) from (1.3).

More precisely, if \(r>3\), there is an integer
\[
 1\le c\le T,\qquad c\le m+r+\frac12,
 \tag{4.4}
\]
such that
\[
 r<
 3+\frac{\pi}
          {\arccos\bigl((2\varepsilon)^{1/(2c)}\bigr)}.
 \tag{4.5}
\]

**Proof.** If necessary interchange \(P_j^0,P_j^1\), reversing the
parameter path. We may assume \(g(0)=m\) and \(g(1)=m+r\).
Put \(q=\sin^2\phi\), where \(0\le\phi\le\pi/2\). For this parameter,
the selector affinity is

\[
 \sqrt{qq'}+\sqrt{(1-q)(1-q')}
 =\cos|\phi-\phi'|.
 \tag{4.6}
\]

Let \(h\) be the first half-integer strictly above \(m\); thus
\(0< h-m\le1\). If the endpoint is below \(h\), then \(r<1\) and the
conclusion is immediate. Otherwise let \(J\ge0\) be the largest integer
for which

\[
 h+2J\le m+r.
 \tag{4.7}
\]

There are ordered first-hitting parameters

\[
 0<\phi_0<\phi_1<\cdots<\phi_J\le\frac{\pi}{2},
 \qquad g(\sin^2\phi_a)=h+2a.
 \tag{4.8}
\]

Existence and ordering follow from continuity: before attaining a higher
listed level, a continuous path that starts below all listed levels must
attain every lower one. No monotonicity assumption is being made.

Choose the common integer cap

\[
 c=h+2J+\frac12.
 \tag{4.9}
\]

It is the upper integer of the highest selected central pair. Since that
pair's center is a half-integer no larger than \(m+r\le T\), its upper
integer satisfies
\[
 c\le T,\qquad c\le m+r+\frac12.
\]
In the cases where (4.9) is used, \(c\ge1\).

For any consecutive parameters in (4.8), Lemma 2 gives concentration on
two disjoint adjacent-integer pairs. The cap (4.9) fixes both pairs.
Equations (2.4), (3.2), and (4.6) therefore yield

\[
 \left[\cos(\phi_{a+1}-\phi_a)\right]^c
 \le \mathsf A\bigl(\mathcal L_{\phi_a}(Z_c),
                    \mathcal L_{\phi_{a+1}}(Z_c)\bigr)
 \le\sqrt{2\varepsilon}.
 \tag{4.10}
\]

Set
\[
 \delta_c=\arccos\bigl((2\varepsilon)^{1/(2c)}\bigr)>0.
\]
Every one of the \(J\) consecutive angle gaps in (4.8) is at least
\(\delta_c\), so
\[
 J\delta_c\le\frac{\pi}{2}.
 \tag{4.11}
\]
Maximality of \(J\), together with \(h-m\le1\), gives
\[
 r< h-m+2J+2\le3+2J
 \le3+\frac{\pi}{\delta_c}.
 \tag{4.12}
\]
When \(J=0\), the stronger \(r<3\) holds directly. Thus (4.5) covers
every case with \(r>3\).

It remains to solve this bound without an unknown cap on its right side.
For any \(x>0\), if \(\delta=\arccos(e^{-x})\), then
\[
 \delta^2\ge2(1-e^{-x})\ge\frac{2x}{1+x}.
 \tag{4.13}
\]
The first inequality is \(1-\cos\delta\le\delta^2/2\); the second is
\(e^x\ge1+x\). Taking \(x=\ell/(2c)\) gives
\[
 \frac1{\delta_c}\le
 \sqrt{\frac{c}{\ell}+\frac12}.
 \tag{4.14}
\]
For \(r>3\), (4.4), (4.5), and (4.14) imply
\[
 r\le3+\pi\sqrt{\frac{m+r+1/2}{\ell}+\frac12}.
 \tag{4.15}
\]
Both sides after subtracting \(3\) are nonnegative, so squaring (4.15)
and collecting terms yields
\[
 r^2-(6+\beta)r
       +9-\beta(m+1/2)-\frac{\pi^2}{2}\le0.
 \tag{4.16}
\]
The larger root of this quadratic is
\[
 3+\frac{\beta}{2}
    +\sqrt{\beta(m+7/2)+\frac{\beta^2}{4}+\frac{\pi^2}{2}}
 =\Psi_\varepsilon(m).
\]
This also bounds the omitted case \(r\le3\). Finally, \(m+r\le T\)
gives \(r\le T-m\). \(\square\)

This theorem uses the endpoint *count*, through (4.4), as the effective
number of potentially informative observations. Replacing that cap by the
horizon \(T\) recovers a weaker bound with scale
\(\sqrt{T/\log(1/\varepsilon)}\). The cap is what yields the factor \(K\)
in the all-arm result below.

## 5. Proof of the all-arm minimax converse

Fix an arbitrary policy feasible for \(S_{K,T}(\pi)\le s\). At the
environment in which every arm is deterministically \(-u\), the expected
counts sum to \(T\). Select an arm \(j\) with

\[
 m_0=\mathbb E_-N_j\le T/K.
 \tag{5.1}
\]

The selected index may depend on the fixed policy. It is fixed for the
following comparison of environments; no observed data select this index.
Only arm \(j\) varies along

\[
 P_{j,q}=(1-q)\delta_{-u}+q\delta_u,\quad 0\le q\le1,
 \tag{5.2}
\]

while all other arms remain \(\delta_{-u}\). This is a legal path by
convexity. Feasibility of the policy supplies (4.1) at every point on the
path. Write \(g_1=\mathbb E_{q=1}N_j\).

If \(g_1\le m_0\), the endpoint \(q=1\) already has regret
\[
 2u(T-g_1)\ge2u(T-T/K)=R_0,
\]
so \(R_0-R_{K,T}(\pi)\le0\) and the required upper bound on improvement
is automatic. If \(g_1>m_0\), apply Theorem 4 with \(m=m_0\) and
\(r=g_1-m_0\). At \(q=1\), only arm \(j\) is optimal, with gap \(2u\)
to every other arm. Therefore

\[
 \begin{split}
 R_0-R_{K,T}(\pi)
 &\le R_0-2u(T-g_1)\\
 &=2u(g_1-T/K)\\
 &=2u(m_0-T/K+r)\\
 &\le2u r
 \le2u\Psi_\varepsilon(m_0)
 \le2u\Psi_\varepsilon(T/K).
 \end{split}
 \tag{5.3}
\]

The last step uses that \(\Psi_\varepsilon\) is increasing on
\([0,\infty)\). This proof neither symmetrizes the policy nor asserts that
a symmetric policy preserves the count-variance constraint.

Taking the supremum of \(R_0-R_{K,T}(\pi)\) over feasible policies is the
same as subtracting the infimum risk from \(R_0\), whether or not an
optimizer exists. Nonnegativity of regret gives \(G_{K,T}(s)\le R_0\).
Together with the feasible baseline this proves (1.4).

For \(0<\varepsilon\le1/8\), we have
\[
 \ell\ge\log4,\quad \beta=\pi^2/\ell<8,\quad \pi^2/2<5.
\]
Hence
\[
 \begin{split}
 \Psi_\varepsilon(m)
 &\le 7+\sqrt{\beta m+28+16+5}\\
 &\le14+\pi\sqrt{\frac m\ell}.
 \end{split}
 \tag{5.4}
\]
Put \(L_\varepsilon=\log(8/\varepsilon)=\ell+\log16\). Since
\(\ell\ge\log4\), \(L_\varepsilon\le3\ell\). Thus (5.3)--(5.4) give the
slightly stronger numerical bound

\[
 G_{K,T}(s)\le
 u\left[28+2\pi\sqrt{\frac{3T}{K L_\varepsilon}}\right]
 \le28u\left(1+\sqrt{\frac{T}{K L_\varepsilon}}\right),
 \tag{5.5}
\]

which is (1.5). \(\square\)

## 6. Uniform consequences and the small-sample qualification

Under the assumptions and horizon condition shared by (1.5) and (1.6),
write \(q_0=T/K\). The uniform equivalence (1.7) has the following direct
consequences, with constants independent of the varying arm count.

* For any fixed \(0<\varepsilon\le1/8\), the optimal gain is of order
  \(u(1+\sqrt{T/K})\).
* If \(q_0\to\infty\) and
  \(\varepsilon=\exp[-a q_0]\), with fixed \(a>0\), the optimal gain
  remains of order \(u\). The per-arm scale \(T/K\), rather than \(T\),
  determines this transition for growing \(K\).
* More generally, along any sequence satisfying the common assumptions,
  the normalized gain \(G_{K,T}(s)/u\) tends to infinity if and only if
  \(q_0/\log(8/\varepsilon)\) tends to infinity. The use of “tends to
  infinity” on both sides is essential; an arbitrary oscillating sequence
  need not have a limit.
* If \(q_0\to\infty\) and
  \(\varepsilon=\exp[-q_0^\alpha]\), \(0<\alpha<1\), the gain is of
  order \(u q_0^{(1-\alpha)/2}\).

The converse (1.4) is valid even when \(T< K\), but no positive constant
gain lower bound is claimed in that region. For example, when \(T=1\),
the first action has no observed rewards on which to depend. At least one
arm is selected with probability at most \(1/K\); making it the sole
\(+u\) arm proves \(R^*_{K,1}(s)=R_0\) for \(s\ge1/2\), and hence the
gain is exactly zero. The explicit large-\(T/K\) hypothesis in the
achievability theorem prevents this exception.

## 7. Proof dependencies and diagnostic scope

The half-integer concentration and full-horizon affinity crossing ideas
were already used in “lower_bound.md”. The new ingredients in this note are
the cap at the last selected central pair, its exact simulation with at
most that many changed-arm selectors, the resulting self-consistent bound
in the endpoint expected count, and the least-count-arm reduction that
retains the factor \(K\). No claim is made that Hellinger data processing,
independent-product affinity, or the mixture-selector representation is
new in itself.

The companion “multiarm_critical_lower_checks.py” performs finite exact
checks of the cap simulator for explicit adaptive policies and numerical
checks of affinity and scalar constants. Its output is saved in
“multiarm_critical_lower_checks.json”. These finite calculations test
implementation, constants and boundary cases. They do not establish the
universal quantifiers or replace the arguments above.

The proof uses no gradients, regularizers, differentiability assumptions,
Gaussian restrictions, or policy symmetrization. It neither establishes nor
refutes a universal smooth-allocation-map inequality. That separate proposed
route is left unresolved.

---

# Part VIII. Causal Fisher regularization under Poincare control

## 1. Result and exact scope

The mixed regularizer does admit a finite-horizon causal implementation with
an improved stability term on an explicit subclass of reward distributions.
The route below avoids comparing derivatives along different resampling paths:
all squared derivatives are summed at the **same reward array**, using a product
Poincare inequality for a continuous auxiliary allocation. The actual policy
remains the online lower-envelope index policy.

Let `2 <= K <= T`. Arm `i` has an independent iid reward stream with mean
`mu_i in [-U,U]`. Assume the following two properties, with known common
constants `v>0` and `kappa>0`:

1. The reward law is `v`-sub-Gaussian:
   `E exp(t(X-mu_i)) <= exp(v t^2/2)` for every real `t`.
2. It is absolutely continuous and satisfies the one-dimensional Poincare
   inequality

   \[
   \operatorname{Var}(f(X))\le\kappa\,E[f'(X)^2]
   \tag{C1}
   \]

   for locally Lipschitz functions with the indicated integrability.

The Gaussian family `N(mu_i,sigma^2)` has `v=kappa=sigma^2`. A bounded example
is `X=mu_i+Unif[-b,b]`, for which one may take `v=b^2` and
`kappa=4b^2/pi^2`. These are genuine distributional restrictions. Arbitrary
sub-Gaussian or arbitrary bounded laws, in particular Bernoulli laws, are not
covered by the Poincare assumption used here.

Fix `alpha,lambda>0` and `0< epsilon<1`. Set

\[
 \ell=\log(2KT/\epsilon),\qquad
 b(n)=2\sqrt{2v\ell/n},\qquad
 M_i(n)=\min_{1\le k\le n}\{\overline X_i(k)+b(k)\}.
 \tag{C2}
\]

Initialize with one pull of each arm. Subsequently choose the largest current
index

\[
 I_i(n)=M_i(n)-\lambda\left\{\frac nT+
                              \alpha\log\frac nT\right\},
 \qquad n\ge1,
 \tag{C3}
\]

using a fixed deterministic ordering of arm labels to resolve ties. This is a
nonanticipating policy: only already observed prefixes enter the index. The
continuous allocation introduced below is an analysis device and is never
queried by the online policy.

Write `N_i` for the terminal counts,
`S=max_i sqrt(Var N_i)`, and
`R=E sum_i (mu_*-mu_i)N_i`.

**Theorem C1 (finite-horizon causal certificate).** The policy (C2)--(C3)
satisfies

\[
 S\le\frac K2+
       \frac{\sqrt\kappa}{\lambda}
       \sqrt{\frac{18T}{\alpha}+T^2\epsilon},
 \tag{C4}
\]

and

\[
 R\le 2UK+6\sqrt{2v\ell KT}
       +\lambda T\{1+\alpha(1+\log K)\}
       +2UT\epsilon.
 \tag{C5}
\]

All constants are uniform over the specified class. The additive `K/2` in
(C4) is explicit; it has not been replaced by `sqrt(T)` for unrestricted
growing `K`.

**Corollary C2 (square-root-logarithmic stability cost).** Put
`alpha=1/log K`, `epsilon=T^-2`, and suppose `s>=K`. Choose

\[
 \lambda=\frac{2\sqrt\kappa}{s}
                   \sqrt{18T\log K+1}.
 \tag{C6}
\]

Then `S<=s` and

\[
 R\le 2UK+6\sqrt{2vKT\log(2KT^3)}
       +32\sqrt\kappa\,\frac{T^{3/2}\sqrt{\log K}}s
       +\frac{2U}{T}.
 \tag{C7}
\]

In particular, `K<=sqrt(T)` and `s>=sqrt(T)` suffice. This improves the
stabilizer contribution from `log K` to `sqrt(log K)` for a genuine causal
policy on this subclass. The ordinary exploration term, with its displayed
confidence logarithm, remains. This is not a log-free full minimax theorem for
all bounded or all convex-moment reward classes.

## 2. The inherited concentration and top-prefix facts

Let `G` be the event

\[
 |\overline X_i(n)-\mu_i|\le b(n)/2
 \quad\text{for every }i\le K, n\le T.
 \tag{C8}
\]

The sub-Gaussian Chernoff bound and a union bound give
`P(G^c)<=2KT exp(-ell)=epsilon`. If `k` attains the minimum in `M_i(n)`, then
on `G`

\[
 \mu_i+b(k)/2\le M_i(n)\le\mu_i+3b(n)/2.
\]

Since `b(k)/b(n)=sqrt(n/k)`, every minimizing prefix satisfies

\[
 k\ge n/9.
 \tag{C9}
\]

Each `M_i` is nonincreasing and the subtracted penalty in (C3) is strictly
increasing. Thus every index sequence is strictly decreasing, for every
reward array, without restricting to `G`. Give the `m`-th item of arm `i`
the value `I_i(m-1)`, with the first item valued `+infinity`. The online
algorithm selects the first `T` items of the full ordered list, using the
same fixed label order for ties. Indeed, after every selected prefix, each
arm's next item is its largest unselected item, so selecting the largest
current index selects the largest remaining item globally. Induction proves
the claim, including the prefix property.

These two mechanisms, including the factor nine, are inherited from Wang,
Ye and Zhong, *Toward the Optimal Regret--Instability Trade-off in Multi-Armed
Bandits*, arXiv:2608.17841v1, Sections 6.1 and 6.3; they are also proved in
Sections 6--7 of the previous continuation. The new argument starts with the
continuous comparison below, rather than treating these facts as new.

## 3. A continuous allocation with a uniform discrete comparison

Fix the full potential reward array `x in R^(K T)`. Linearly interpolate the
values `M_i(n;x)` between successive positive integers, obtaining a continuous
nonincreasing function `Mtilde_i(q;x)` on `[1,T]`. Keep the penalty itself
continuous:

\[
 J_i(q;x)=\widetilde M_i(q;x)
       -\lambda\{q/T+\alpha\log(q/T)\}.
 \tag{C10}
\]

In particular `J_i(n;x)=I_i(n;x)`. Define

\[
 \mathcal C=\{q\in\mathbb R^K:q_i\ge1,\ \sum_iq_i=T\},
\]

and let `Q(x)` minimize

\[
 \mathcal F_x(q)=
  \sum_i\int_1^{q_i}
   \left[\lambda\{u/T+\alpha\log(u/T)\}
         -\widetilde M_i(u;x)\right]du
 \quad\text{over }\mathcal C.
 \tag{C11}
\]

The objective is continuously differentiable and `lambda/T`-strongly convex:
its derivative in coordinate `i` is `-J_i`, and, for `q'>q`,

\[
 -J_i(q';x)+J_i(q;x)\ge(\lambda/T)(q'-q).
 \tag{C12}
\]

The compact feasible set is nonempty, so `Q` exists uniquely. If `T=K`, it
equals `(1,...,1)` and all variance claims are immediate. Assume `T>K`
henceforth. The KKT conditions give a threshold `eta` such that

\[
 J_i(Q_i;x)=\eta\quad(Q_i>1),\qquad
 J_i(1;x)\le\eta\quad(Q_i=1).
 \tag{C13}
\]

Each `J_i` is continuous and strictly decreasing. The corresponding clipped
inverse is nonincreasing in `eta`, and at least one coordinate exceeds one,
which gives a unique threshold at total allocation `T`.

**Lemma C3 (deterministic integer comparison).** For every reward array and
every fixed label tie order,

\[
 -(K-1)\le N_i(x)-Q_i(x)\le1,
 \qquad 1\le i\le K.
 \tag{C14}
\]

**Proof.** Let `gamma` separate the selected and unselected items of the
offline top-prefix list: all selected values are at least `gamma` and all
unselected values are at most `gamma`. Such a value exists even when items
tie at the cut. For every `N_i>1`,

\[
 J_i(N_i-1;x)\ge\gamma\ge J_i(N_i;x).
\]

For `N_i=1` just the latter inequality is needed. Let `q_i^0` be the inverse
at `gamma`, clipped below at one. The displayed inequalities imply

\[
 \max\{1,N_i-1\}\le q_i^0\le N_i,
 \qquad \sum_iq_i^0\le T.
\]

Lowering the common threshold to the one in (C13) increases every coordinate
and raises the sum to `T`. Thus `Q_i>=q_i^0`, giving `N_i-Q_i<=1`. Since the
two total counts are equal,

\[
 Q_i-N_i=\sum_{j\ne i}(N_j-Q_j)\le K-1.
\]

This proves (C14). At `T=K`, both allocations are identically one, so the
same statement holds without a noninitial cut. QED.

The difference in (C14) lies in an interval of length `K`. Consequently the
elementary bounded-range variance inequality gives

\[
 \operatorname{sd}(N_i-Q_i)\le K/2,
 \qquad
 \operatorname{sd}(N_i)\le\operatorname{sd}(Q_i)+K/2.
 \tag{C15}
\]

This uses a deterministic, uniform comparison. No independence of `N_i` and
`Q_i`, and no rounding variance assertion, is assumed.

## 4. Global Lipschitz control before imposing a good event

For every fixed `q` and two reward arrays `x,x'`, a prefix mean changes by
at most the Euclidean norm of that arm's data difference, because its
coefficient vector has norm `1/sqrt(k)<=1`. Taking the minimum preserves this
Lipschitz bound, and so does the interpolation at fixed `q`. Therefore

\[
 |\widetilde M_i(q;x)-\widetilde M_i(q;x')|
 \le\|x_i-x_i'\|_2.
 \tag{C16}
\]

Let `A_x=gradient F_x` on `C`. By (C12) it is strongly monotone with constant
`lambda/T`, while (C16) gives
`||A_x(q)-A_x'(q)||_2<=||x-x'||_2`. The two variational inequalities for
`Q(x)` and `Q(x')`, added and then combined with strong monotonicity, yield

\[
 (\lambda/T)\|Q(x)-Q(x')\|_2^2
 \le \|x-x'\|_2\,\|Q(x)-Q(x')\|_2.
\]

Hence

\[
 \|Q(x)-Q(x')\|_2\le(T/\lambda)\|x-x'\|_2.
 \tag{C17}
\]

In particular each `Q_i` is globally Lipschitz and differentiable
Lebesgue-almost everywhere, with

\[
 \sum_{a,m}(\partial_{x_{a,m}}Q_i)^2\le T^2/\lambda^2
 \quad\text{almost everywhere on the entire array space}.
 \tag{C18}
\]

This global bound will control bad arrays. A good-event bound alone would
not justify the following Poincare argument.

## 5. The common-array Jacobian and localized prefix gradients

All derivatives in this section are evaluated at one common array `x` where
the relevant Lipschitz functions are differentiable. The exceptional sets
have Lebesgue measure zero and hence probability zero under the assumed
absolutely continuous product laws.

For clarity, the nonsmooth cases can be handled as follows. The finitely
many distinct prefix means plus their deterministic bonuses can tie only
on finitely many hyperplanes. Away from those hyperplanes every `M_i(n)` has
a fixed unique minimizing prefix in a neighborhood of `x`. The interpolation
is then jointly locally Lipschitz in `(x,q)`, piecewise smooth in `q`, with
possible knots only at positive integers. The multiplier `eta(x)` is locally
Lipschitz: choose any coordinate with `Q_j(x)>1`; it remains active locally,
and (C13) writes `eta=J_j(Q_j(x);x)` there. Thus both `Q` and `eta` are
differentiable almost everywhere.

If `Q_i=1` at such a differentiability point, then `gradient Q_i=0` because
`Q_i-1` is everywhere nonnegative. For `Q_i>1` at a noninteger point, ordinary
implicit differentiation applies to (C13). At an integer knot, the
fixed-`q` derivative with respect to the data is the same from both sides.
If `gradient Q_i=0`, either one-sided `q` derivative can be used in the
chain rule. If `gradient Q_i` is nonzero, differentiability of `eta` and
`Q_i` forces the two one-sided `q` derivatives to coincide: apply (C13) in
directions with respectively positive and negative `dQ_i`, and compare the
resulting linear differentials. This supplies the same differential identity
almost everywhere, including knots, without assuming away the boundary
coordinates of the simplex.

Put `p_i=Q_i/T`. For active coordinates let

\[
 r_i=-\partial_qJ_i(Q_i;x),\qquad
 h_i=\frac{\lambda/T}{r_i}.
\]

At a knot use either admissible one-sided derivative as just justified. Since
the interpolation of `M_i` is nonincreasing,

\[
 0< h_i\le\frac{p_i}{p_i+\alpha}<1.
 \tag{C19}
\]

Set `h_i=0` for inactive coordinates. Write

\[
 D=\sum_i h_i>0,\qquad
 H=\operatorname{diag}(h)-\frac{hh^\top}{D},\qquad
 w_a=\nabla_{x_a}\widetilde M_a(Q_a;x),
 \tag{C20}
\]

where `w_a` denotes the derivative with respect to the data while holding the
argument `Q_a` fixed. Differentiating (C13), and using `sum_i dQ_i=0`, gives
the complete block Jacobian

\[
 \nabla_{x_a}Q_i=\frac T\lambda H_{ia}w_a.
 \tag{C21}
\]

In detail, for an infinitesimal data change put `z_a=w_a dot dx_a`. An active
coordinate obeys `dQ_a=(T/lambda)h_a(z_a-d eta)`; an inactive coordinate has
zero differential. Summing gives `d eta=sum_a h_a z_a/D`, proving (C21).
These are effective curvatures of the actual lower-envelope interpolation,
not the curvatures of a guessed mean-response map. Steep decreases in the
envelope make `h_i` smaller, so (C19) still holds.

On `G`, if `q` lies in `[n,n+1]`, the vector
`gradient_(x_a) Mtilde_a(q;x)` is a convex combination of the two prefix
averaging vectors chosen at `n` and `n+1`. By (C9) their squared norms are
at most `9/n` and `9/(n+1)`. Convexity of squared norm and `n>=q/2` give

\[
 \|\nabla_{x_a}\widetilde M_a(q;x)\|_2^2
 \le 9/n\le18/q.
 \tag{C22}
\]

At an integer `q` the stronger `9/q` bound holds directly. Thus (C21) gives

\[
 \sum_{a,m}(\partial_{x_{a,m}}Q_i)^2
 \le\frac{18T}{\lambda^2}
        \sum_a\frac{H_{ia}^2}{p_a}
 \quad\text{on }G.
 \tag{C23}
\]

All rows and weights in this sum come from this same `x` and its single
allocation `Q(x)`.

The following inequality holds for every `h` satisfying (C19), including
inactive zero entries:

\[
 \begin{aligned}
 \sum_a\frac{H_{ia}^2}{p_a}
 &\le\frac1\alpha\left[
      h_i(1-h_i/D)^2+\frac{h_i^2}{D^2}(D-h_i)\right]\\
 &=\frac1\alpha h_i(1-h_i/D)
 \le\frac1\alpha.
 \end{aligned}
 \tag{C24}
\]

Indeed `h_a^2/p_a<=h_a/alpha` follows from (C19), and `h_i<=1` gives the
last inequality. If `h_i=0`, both sides of the row calculation vanish.
Combining (C23)--(C24) proves the decisive good-array bound

\[
 \sum_{a,m}(\partial_{x_{a,m}}Q_i)^2
 \le\frac{18T}{\lambda^2\alpha}.
 \tag{C25}
\]

## 6. Poincare tensorization and the actual terminal-count variance

The independent-coordinate variance tensorization inequality and (C1) imply,
for globally Lipschitz functions of the finite array,

\[
 \operatorname{Var}(F(X))
 \le\sum_{a,m}E\operatorname{Var}_{X_{a,m}}(F\mid X_{-(a,m)})
 \le\kappa E\sum_{a,m}(\partial_{x_{a,m}}F(X))^2.
 \tag{C26}
\]

Conditional application of (C1) proves the second step. Absolute continuity
and Fubini justify using the almost-everywhere derivatives. In this
application `1<=Q_i<=T`, so all required second moments are finite.

Apply (C26) to `Q_i`. On `G` use (C25); on `G^c` use the global bound (C18).
Since `P(G^c)<=epsilon`,

\[
 \operatorname{Var}(Q_i)
 \le\frac\kappa{\lambda^2}
          \left(\frac{18T}{\alpha}+T^2\epsilon\right).
 \tag{C27}
\]

There is no omitted factor `K` in the bad-event term: (C18) already bounds
the squared norm of the gradient with respect to **all** `KT` coordinates.
Finally (C15) proves (C4).

This avoids the invalid step `sum_a sup_path <= sup_path sum_a`: no
independent-coordinate replacement paths appear in (C23)--(C27). Nor is a
static Fisher-information lower bound being used as a variance upper bound.
The inequality direction here comes from a valid product Poincare inequality
for the reward law and the actual globally Lipschitz auxiliary count.

## 7. Regret proof and relation to the static regularizer cost

On `G`, `mu_i+b(n)/2 <= M_i(n) <= mu_i+3b(n)/2`. The function
`g_alpha(p)=p+alpha log p` is increasing and is at most one on `(0,1]`.
Therefore the current index of an optimal arm is at least `mu_*-lambda`.
Whenever the algorithm selects arm `i` at a preceding count `n>=1`,

\[
 \mu_*-\mu_i
 \le\frac32 b(n)+\lambda\{1-n/T+\alpha\log(T/n)\}.
 \tag{C28}
\]

The initialization costs at most `2UK`. For every terminal allocation,

\[
 \sum_i\sum_{n=1}^{N_i-1} n^{-1/2}\le2\sqrt{KT},
\]

and integrating the decreasing logarithm gives

\[
 \sum_i\sum_{n=1}^{N_i-1}\log(T/n)
 \le\sum_iN_i\{1+\log(T/N_i)\}
 \le T(1+\log K).
\]

Sum (C28), use the looser bound `1-n/T<=1`, and note that pseudo-regret is
at most `2UT` on `G^c`. This gives (C5), without hiding the exploration term.

For comparison with `research/algorithm.md`, let
`f_alpha(p)=p^2/2+alpha p log p` and use that file's quantities `B_K` and
`C_K`. The difference between `f_alpha'(p)` and the penalty `g_alpha(p)`
is the constant `alpha`, which does not affect index comparisons. At the
vector with first coordinate `3/4` and all other coordinates
`1/[4(K-1)]`, the bias is at least

\[
 B_K(f_\alpha)\ge\frac18+\frac\alpha4\log K.
 \tag{C29}
\]

To check this directly, its quadratic part is
`3/16-1/[16(K-1)]>=1/8`, and its entropy part is
`(alpha/4)log(3(K-1)) >= (alpha/4)log K`. Since `K>=2`, (C29) implies

\[
 1+\alpha(1+\log K)\le10B_K(f_\alpha).
 \tag{C30}
\]

The variance cost is comparable to `C_K` in the useful tuning range:

\[
 \frac1{16\alpha}\le C_K(f_\alpha)\le\frac1\alpha,
 \qquad 0<\alpha\le2.
 \tag{C31}
\]

The upper bound was proved in the regularizer manuscript and is the special
case of (C24) with `h_i=p_i/(p_i+alpha)`. For the lower bound when
`alpha<=1/2`, use the two-coordinate vector `(alpha,1-alpha)` and approach
zero in any other coordinates. Then `h_1=1/2`, `h_2=1-alpha`, and
`H_11=(1-alpha)/(3-2alpha)>=1/4`; its own row term is at least
`1/(16alpha)`. For `1/2<=alpha<=2`, use `(1/2,1/2)` instead. Its full row
sum is `1/(1+2alpha)^2 >=1/(16alpha)`. The latter scalar inequality holds
throughout the indicated interval. These boundary limits are valid because
`h(p)->0` as `p->0`; omitted row terms are nonnegative.

Consequently (C4)--(C5) imply, for `0< alpha<=2`,

\[
 S\le K/2+\frac{\sqrt\kappa}{\lambda}
       \sqrt{288T C_K(f_\alpha)+T^2\epsilon},
\]

\[
 R\le2UK+6\sqrt{2v\ell KT}
        +10\lambda T B_K(f_\alpha)+2UT\epsilon.
 \tag{C32}
\]

Thus the mixed regularizer's static cost has now been transferred to a
causal policy under the explicit Poincare hypothesis and discrete error.

## 8. Proof of the stated tuning and concrete reward subclasses

For (C6), (C4) gives `S<=K/2+s/2<=s`. With `alpha=1/log K`, the stabilizer
coefficient in (C5) is `2+1/log K<=2+1/log 2`. Also
`18T log K+1<=19T log K` for `T>=K>=2`. Substituting (C6), the numerical
coefficient of `sqrt(kappa) T^(3/2) sqrt(log K)/s` is at most
`2(2+1/log 2)sqrt(19)<32`. Finally `ell=log(2KT^3)` and
`2UT epsilon=2U/T`, proving (C7).

For completeness, the Poincare facts used for the stated examples can be
obtained without an assumption about their interaction with the bandit
history. For a standard Gaussian, define the Ornstein--Uhlenbeck semigroup
`P_t f(x)=E f(e^-t x+sqrt(1-e^-2t)W)`. Gaussian integration by parts gives

\[
 \operatorname{Var}(f(W))
  =2\int_0^\infty E[(P_t f)'(W)^2]dt.
\]

Since `(P_t f)'=e^-t P_t(f')`, Jensen and Gaussian invariance bound the
integrand by `e^-2t E f'(W)^2`. Integration proves (C1) with constant one.
Smooth approximation extends the statement to Lipschitz functions; scaling
and translation give `kappa=sigma^2`. The Gaussian moment generating
function gives the same `v=sigma^2` in (C2).

For a uniform law on an interval of length `2b`, the cosine expansion of a
mean-zero function has derivative energy at least `(pi/(2b))^2` times its
squared-function average, by Parseval. Approximation gives (C1) with
`kappa=4b^2/pi^2`. Hoeffding's elementary bounded-variable moment generating
function inequality gives `v=b^2` for a centered variable in `[-b,b]`.

## 9. Remaining gaps and what this result does not assert

- The theorem is uniform over the stated sub-Gaussian Poincare class. It does
  not establish a uniform bound over all sub-Gaussian distributions, all
  bounded distributions, or the original full convex-moment class. A law
  with atoms does not automatically satisfy the Euclidean-gradient inequality
  (C1); replacing that assumption by bounded support would be a proof error.
- The `K/2` error in (C4) is retained for all `K`. The desired `O(sqrt(T))`
  additive scale follows here only when `K=O(sqrt(T))`. A sharper discrete
  comparison or an alternative variance argument is needed outside that range.
- The confidence logarithm in the exploration term remains. The theorem
  improves a specific stability-driven logarithm and is not presented as the
  full log-free minimax frontier.
- The auxiliary `Q` is not a proposed executable sampler. The actual sampler
  is exactly the causal index (C3); the deterministic top-prefix comparison
  is what transfers the continuous variance upper bound to its integer counts.
- No priority claim is made for mixed regularizers, lower envelopes,
  Poincare inequalities, or continuous resource allocation separately. The
  research increment is their proved combination (C4)--(C7), with the uniform
  discrete comparison and common-array Jacobian calculation.

Finite supporting diagnostics, if recorded, test only their declared finite
cases and do not substitute for these proofs or an independent full review.

---

# Part IX. Count-sensitive Fisher interpolation

## 1. Statements

Fix an integer horizon \(T\ge1\), a policy with the same nonanticipating
action kernels in every environment, and one arm \(j\). Hold the other
arm laws fixed and vary arm \(j\) along

\[
 P_{j,q}=(1-q)P_j^0+qP_j^1,\qquad 0\le q\le1.
 \tag{1.1}
\]

Private randomization is independent of the environment. Arm streams are
independent and iid within each arm. Put

\[
 g(q)=\mathbb E_qN_j,\qquad
 v(q)=\operatorname{Var}_qN_j,\qquad
 \phi(q)=\arcsin\sqrt q.
 \tag{1.2}
\]

No reward-moment assumption is needed in this section, because the count
is bounded by \(T\).

**Theorem F1 (a count-dependent endpoint inequality).** The mean \(g\) is
a polynomial in \(q\). At every \(q\in(0,1)\), there is a centered score
\(Z_q\), formed from the selectors actually used by the policy, such that

\[
 \mathbb E_q Z_q^2=\frac{g(q)}{q(1-q)},\qquad
 g'(q)=\mathbb E_q[(N_j-g(q))Z_q].
 \tag{1.3}
\]

Consequently

\[
 |g'(q)|\le
 \sqrt{\frac{v(q)g(q)}{q(1-q)}}.
 \tag{1.4}
\]

For any \(0\le a< b\le1\),

\[
 \left|\sqrt{g(b)}-\sqrt{g(a)}\right|
 \le
 \frac12\int_a^b
       \frac{\sqrt{v(q)}}{\sqrt{q(1-q)}}\,dq.
 \tag{1.5}
\]

In particular, if \(v(q)\le s^2\) throughout the path, then

\[
 \left|\sqrt{g(b)}-\sqrt{g(a)}\right|
 \le s[\phi(b)-\phi(a)],
 \qquad
 \left|\sqrt{g(1)}-\sqrt{g(0)}\right|\le\frac{\pi s}{2}.
 \tag{1.6}
\]

The identity in (1.3) is the exact information of a stopped experiment
that reveals the mixture selectors. For endpoint laws with overlapping
support, the actual reward history can contain less information; the proof
does not claim equality for its Fisher information. In the specific
Bernoulli sign path used below, the selected-arm reward reveals each used
selector.

For the bandit minimax consequence, let \(K\ge2\), let \(u>0\), and let
\(\mathcal P\) be a convex class of integrable reward laws, containing
\(\delta_{-u},\delta_u\), with \(|\mathbb E_PX|\le u\). Define

\[
 R_{K,T}(\pi)=
 \sup_{\nu\in\mathcal P^K}\sum_{i=1}^K
       (\mu_*(\nu)-\mu_i(\nu))\mathbb E_\nu N_i,\qquad
 S_{K,T}(\pi)^2=
 \sup_{\nu\in\mathcal P^K}\max_i\operatorname{Var}_\nu N_i,
 \tag{1.7}
\]

\[
 R^*_{K,T}(s)=\inf_{\pi:S_{K,T}(\pi)\le s}R_{K,T}(\pi),\quad
 q_0=T/K,\quad R_0=2uT(1-1/K),\quad
 G_{K,T}(s)=R_0-R^*_{K,T}(s).
 \tag{1.8}
\]

**Corollary F2 (all-arm risk and gain bounds).** For every \(s\ge0\),

\[
 R^*_{K,T}(s)\ge
 2u\left[T-\left(\sqrt{q_0}+\frac{\pi s}{2}\right)^2\right]_+,
 \tag{1.9}
\]

\[
 G_{K,T}(s)\le
 \min\left\{R_0,\;
       2u\left(\pi s\sqrt{q_0}+\frac{\pi^2s^2}{4}\right)
      \right\}.
 \tag{1.10}
\]

For \(s\ge1/2\), \(G_{K,T}(s)\ge0\), because balanced random
adjacent-integer quotas have risk \(R_0\) and count variances at most \(1/4\).
For \(s<1/2\), that nonnegativity assertion is not made.

**Theorem F3 (matching on a wider interval).** In addition to the conditions
for Corollary F2, suppose the reward class satisfies the sign-deficit
condition (4.1) for a known \(0<\kappa\le1\). If

\[
 q_0=\frac TK\ge\frac6{\kappa^2},
 \qquad
 \sqrt{\frac38}\le s\le\frac{\kappa\sqrt{q_0}}4,
 \tag{1.11}
\]

then

\[
 \boxed{\qquad
 \frac23\,u s\sqrt{\frac TK}
 \le G_{K,T}(s)
 \le 8u s\sqrt{\frac TK}.
 \qquad}
 \tag{1.12}
\]

The constants in (1.12) are independent of \(K,T,u,s,\kappa\) and the
reward class. The horizon condition makes the displayed interval nonempty;
the theorem includes every horizon remainder. Section 5 gives an exact
policy-risk formula and a more general bound for all
\(1/2< s\le\kappa\sqrt{q_0}/4\) when \(q_0\ge6\).

## 2. Proof of the count score and endpoint inequality

### 2.1. The count is a stopping time in the arm's selector index

Use a parameter-independent seed \(W\) to generate the policy's private
randomness, all reward tables for the other arms, and two independent
endpoint reward tables \(X_r^0,X_r^1\), \(1\le r\le T\), for arm \(j\).
Independently generate \(B_1,\ldots,B_T\) iid Bernoulli\((q)\). On the
\(r\)-th requested observation of arm \(j\), supply \(X_r^{B_r}\).
This constructs its iid mixture stream and the required joint experiment.

Let
\[
 \mathcal F_r=\sigma(W,B_1,\ldots,B_r),\qquad0\le r\le T.
 \tag{2.1}
\]
The terminal number \(N=N_j\) is a bounded stopping time with respect
to these sigma fields. To decide whether \(N\le r\), simulate the policy
with the first \(r\) selectors. All requested other-arm rewards are in
\(W\). If the policy requests the \((r+1)\)-st observation of arm \(j\),
the answer is already no, before that selector is seen. If horizon \(T\)
is reached first, the answer is yes. Thus \(\{N\le r\}\in\mathcal F_r\),
and \(\{N\ge r\}\in\mathcal F_{r-1}\) for \(r\ge1\).

This stopping-time statement concerns the index within arm \(j\)'s stream,
not the calendar round on which its last observation occurs. The policy may
interleave arbitrary other-arm observations and return to arm \(j\).

### 2.2. Exact score identities

For \(q\in(0,1)\), define

\[
 D_r=\frac{B_r-q}{q(1-q)},\qquad
 Z_q=\sum_{r=1}^T{\bf1}_{\{N\ge r\}}D_r.
 \tag{2.2}
\]

The indicators are predictable, and conditional on \(\mathcal F_{r-1}\)
each \(D_r\) has mean zero and second moment \(1/[q(1-q)]\).
Orthogonality of the martingale differences gives

\[
 \mathbb E_qZ_q=0,\qquad
 \mathbb E_qZ_q^2
 =\frac{\sum_{r=1}^T\Pr_q(N\ge r)}{q(1-q)}
 =\frac{g(q)}{q(1-q)}.
 \tag{2.3}
\]

For completeness, differentiating the count expectation is justified without
any likelihood regularity of the endpoint reward laws. Conditional on the
full selector vector \(b\in\{0,1\}^T\), integrate the independent seed and
write \(a_b=\mathbb E[N\mid B=b]\in[0,T]\). These numbers are independent
of \(q\), and

\[
 g(q)=\sum_{b\in\{0,1\}^T}a_b q^{|b|}(1-q)^{T-|b|}.
 \tag{2.4}
\]

Termwise differentiation of this finite sum gives

\[
 g'(q)=\mathbb E_q\left[N\sum_{r=1}^TD_r\right].
 \tag{2.5}
\]

The unused-selector terms vanish separately. In fact,
\(N{\bf1}_{\{N< r\}}\) is \(\mathcal F_{r-1}\)-measurable, because it is
the finite sum
\(\sum_{n=0}^{r-1}n{\bf1}_{\{N=n\}}\). Therefore

\[
 \mathbb E_q[N{\bf1}_{\{N< r\}}D_r]=0.
 \tag{2.6}
\]

Subtracting (2.6) from (2.5) yields
\[
 g'(q)=\mathbb E_q[NZ_q]
       =\mathbb E_q[(N-g(q))Z_q].
 \tag{2.7}
\]
Together with (2.3), Cauchy--Schwarz proves (1.4).

The interpretation of \(Z_q\) as a score can also be checked directly.
Conditional on \(W\), a compatible stopped binary prefix \(b_1,\ldots,b_n\)
has probability \(q^{\sum b_r}(1-q)^{n-\sum b_r}\). Compatibility with the
stopping rule is independent of \(q\). Differentiating its logarithm gives
\(\sum_{r=1}^nD_r=Z_q\). Revealing \(W\) is legitimate for this information
calculation because its marginal distribution is parameter independent.
The argument uses no score contribution from unobserved future selectors.

### 2.3. Integration and endpoints

For \(\eta>0\), (1.4) gives on \(q\in(0,1)\)

\[
 \left|\frac{d}{dq}\sqrt{g(q)+\eta}\right|
 \le
 \frac{\sqrt{v(q)}}{2\sqrt{q(1-q)}}
       \sqrt{\frac{g(q)}{g(q)+\eta}}
 \le
 \frac{\sqrt{v(q)}}{2\sqrt{q(1-q)}}.
 \tag{2.8}
\]

The count is bounded, so \(v(q)\le T^2/4\). The right side is integrable
over \([0,1]\). Integrate first on a closed subinterval of \((0,1)\).
Continuity of \(g\), integrability of the displayed bound, and then
\(\eta\downarrow0\) allow both interval endpoints to be included. This
proves (1.5), including possible zeros of \(g\); no positive-count
assumption is needed.

If \(v(q)\le s^2\), use
\[
 \frac12\int_a^b\frac{dq}{\sqrt{q(1-q)}}
 =\arcsin\sqrt b-\arcsin\sqrt a
 \tag{2.9}
\]
to prove (1.6). \(\square\)

## 3. Reduction to the original all-arm minimax problem

Fix any policy with \(S_{K,T}(\pi)\le s\). At the environment in which
every arm is deterministically \(-u\), select an arm \(j\) whose expected
count \(m_0\) is at most \(q_0=T/K\). Such an arm exists since the counts
sum to \(T\). The index depends on the fixed policy, not on its observed
data.

Keep all other arms at \(\delta_{-u}\), and change arm \(j\) along
\[
 P_{j,q}=(1-q)\delta_{-u}+q\delta_u.
 \tag{3.1}
\]
Convexity makes the whole path admissible, and the uniform stability
constraint bounds its arm-\(j\) variance by \(s^2\). At the endpoint
where this arm is deterministically \(+u\), Theorem F1 gives
\[
 \mathbb E_1N_j
 \le \min\left\{T,\left(\sqrt{m_0}+\frac{\pi s}{2}\right)^2\right\}
 \le \min\left\{T,\left(\sqrt{q_0}+\frac{\pi s}{2}\right)^2\right\}.
 \tag{3.2}
\]
Every other arm has gap \(2u\), so
\[
 R_{K,T}(\pi)
 \ge2u(T-\mathbb E_1N_j)
 \ge2u\left[T-\left(\sqrt{q_0}+\frac{\pi s}{2}\right)^2\right]_+.
 \tag{3.3}
\]
Taking the infimum over feasible policies proves (1.9).

Let \(X=(\sqrt{q_0}+\pi s/2)^2\). If \(X\le T\), subtracting (3.3)
from \(R_0=2u(T-q_0)\) gives \(G\le2u(X-q_0)\). If \(X>T\), that
quantity is larger than \(R_0\), and nonnegative regret supplies the bound
\(G\le R_0\). These two cases give (1.10). The argument works for all
\(s\ge0\), whether or not the feasible balanced risk is available.

The baseline used when \(s\ge1/2\) is explicit: if \(T=Ka+b\),
\(0\le b< K\), independently select a uniform subset of \(b\) arms for
quota \(a+1\), assign quota \(a\) to the others, and sample those quotas.
Each mean count is \(q_0\), each variance is at most \(1/4\), and its
worst risk is exactly \(R_0\).

One useful inverse form of (3.3) is the following necessary condition.
If an actual policy satisfies
\(R_{K,T}(\pi)\le r_0\le R_0\), then
\[
 S_{K,T}(\pi)\ge
 \frac2\pi\left(\sqrt{T-\frac{r_0}{2u}}-\sqrt{\frac TK}\right).
 \tag{3.4}
\]
This follows by using \(g(1)\ge T-r_0/(2u)\) in (1.6).
It is a necessary condition, with no matching claim outside the interval
in Theorem F3.

## 4. A causal quota policy for an arbitrary positive variance slack

Assume now that the known \(\kappa\in(0,1]\) satisfies

\[
 \Pr_P(X\le0)\le\frac{u-\mathbb E_PX}{u\kappa},
 \qquad
 \Pr_P(X>0)\le\frac{u+\mathbb E_PX}{u\kappa}
 \quad(P\in\mathcal P).
 \tag{4.1}
\]

For the power-moment class \(\mathbb E|X|^p\le u^p\), \(1< p\le2\),
the choice \(\kappa=(p-1)/p\) works. Indeed, writing
\(\theta=\Pr(X>0)\), Hölder gives
\(\mu\le u\theta^\kappa\) and
\(\mu\ge-u(1-\theta)^\kappa\); concavity gives
\(1-z^\kappa\ge\kappa(1-z)\) for \(0\le z\le1\).
These two bounds imply (4.1), including atoms at zero.

Let \(q_0=T/K\ge6\), choose any \(s>1/2\), and set

\[
 \varepsilon=s^2-\frac14,\qquad
 n=\left\lfloor\frac{q_0}{2}\right\rfloor,\qquad
 L=2\sqrt{n\varepsilon}.
 \tag{4.2}
\]

The policy first samples each arm \(n\) times. Let
\(\widehat\theta_i\) be its fraction of strictly positive pilot rewards,
and put

\[
 W_i=q_0+L\left(\widehat\theta_i-
                 \frac1K\sum_{j=1}^K\widehat\theta_j\right).
 \tag{4.3}
\]

These real targets sum to \(T\). Round them jointly to adjacent integers
with conditional expectations \(W_i\) and exact total \(T\). For an
explicit construction, write

\[
 b_i=\lfloor W_i\rfloor,\quad r_i=W_i-b_i,\quad
 c_i=\sum_{j=1}^i r_j,\quad c_0=0,
\]
draw one independent \(U\) uniform on \([0,1)\), and set
\[
 N_i=b_i+\lfloor c_i+U\rfloor-\lfloor c_{i-1}+U\rfloor.
 \tag{4.4}
\]
The final sum \(c_K=T-\sum_i b_i\) is an integer. Thus each rounding
increment is either zero or one, has conditional mean \(r_i\), and the
increments sum to \(c_K\). In particular,
\[
 \sum_iN_i=T,\qquad
 \mathbb E[N_i\mid W]=W_i,\qquad
 \operatorname{Var}(N_i\mid W)=r_i(1-r_i)\le\frac14.
 \tag{4.5}
\]

If \(L\le q_0/2\), all targets satisfy \(W_i\ge q_0-L\ge n\).
Since \(n\) is an integer, every rounded quota is at least the pilot
count \(n\). Finish sampling each arm to its quota in a fixed order.
This is a causal \(T\)-round policy; rewards from the completion phase
do not change its quotas.

The empirical sign means are independent, and each has variance at most
\(1/(4n)\). Therefore

\[
 \operatorname{Var}W_i
 \le\frac{L^2}{4n}
       \left[(1-1/K)^2+\frac{K-1}{K^2}\right]
 =\frac{L^2}{4n}(1-1/K).
 \tag{4.6}
\]

By total variance and (4.5),

\[
 \operatorname{Var}N_i
 \le\frac14+\frac{L^2}{4n}(1-1/K)
 =\frac14+(s^2-1/4)(1-1/K)
 \le s^2.
 \tag{4.7}
\]

This is an unconditional variance bound for every admissible environment,
including the rounding randomness and the dependence among the final
quotas. No concentration estimate or small-\(\varepsilon\) approximation
is used.

## 5. Exact risk, feasible range, and matching constants

Write \(\theta_i=\Pr(X_i>0)\) and
\(\bar\theta=K^{-1}\sum_i\theta_i\). Conditional unbiasedness yields

\[
 \mathbb EN_i=q_0+L(\theta_i-\bar\theta).
 \tag{5.1}
\]

**Proposition F4 (exact full-class policy risk).** If the quotas are
feasible and

\[
 q_0\ge L/K+2L/\kappa,
 \tag{5.2}
\]

then the policy just constructed has

\[
 R_{K,T}(\pi)=R_0-2uL(1-1/K).
 \tag{5.3}
\]

**Proof.** Fix an environment and one of its best arms, denoted \(b\).
Let
\[
 a=u-\mu_b,\quad d_i=u+\mu_i\ (i\ne b),\quad
 D=(K-1)a+\sum_{i\ne b}d_i,\quad
 \Delta_i=\mu_b-\mu_i,\quad
 \bar\Delta=K^{-1}\sum_i\Delta_i.
 \tag{5.4}
\]
All \(a,d_i,D,\Delta_i\) are nonnegative, \(\Delta_i\le2u\), and
\(\sum_i\Delta_i=2u(K-1)-D\).

Let \(e_b\) be the vector whose \(b\)-th coordinate is one and whose
others are zero, and write \(\eta=\theta-e_b\). The sign-deficit
condition gives
\[
 -a/(u\kappa)\le\eta_b\le0,\qquad
 0\le\eta_i\le d_i/(u\kappa)\quad(i\ne b).
 \tag{5.5}
\]
From (5.1), the regret at \(\theta=e_b\) equals
\((q_0-L/K)\sum_i\Delta_i\). Its change for general \(\theta\) is
\[
 L\sum_i(\Delta_i-\bar\Delta)\eta_i.
 \tag{5.6}
\]
The best-arm term is at most \(2L(K-1)a/(K\kappa)\), and the other
terms sum to at most \(2L\sum_{i\ne b}d_i/\kappa\), because negative
coefficients can be discarded and \(\Delta_i-\bar\Delta\le2u\).
Thus (5.6) is at most \(2LD/\kappa\). It follows that

\[
 R_\nu(\pi)\le
 R_0-2uL(1-1/K)
 -\bigl(q_0-L/K-2L/\kappa\bigr)D.
 \tag{5.7}
\]

Under (5.2) the last term is nonpositive. The environment with arm \(b\)
deterministically \(+u\) and all others deterministically \(-u\) has
\(D=0\) and \(\theta=e_b\), attaining equality. This proves (5.3).
\(\square\)

Now impose

\[
 q_0\ge6,\qquad \frac12< s\le\frac{\kappa\sqrt{q_0}}4.
 \tag{5.8}
\]

Since \(n\le q_0/2\) and \(\varepsilon< s^2\),

\[
 L\le\sqrt{2q_0}\,s
 \le\frac{\sqrt2\,\kappa q_0}{4}
 \le\frac{3\kappa q_0}{8}.
 \tag{5.9}
\]

In particular \(L< q_0/2\), ensuring causal feasibility. Also, using
\(K\ge2\) and \(\kappa\le1\),

\[
 L/K+2L/\kappa
 \le\frac{3q_0}{8}\left(\frac{\kappa}{2}+2\right)
 \le\frac{15q_0}{16}< q_0.
 \tag{5.10}
\]

Hence Proposition F4 applies throughout (5.8). The exact guaranteed saving
of this particular policy is

\[
 2uL(1-1/K)
 =4u(1-1/K)\sqrt{n(s^2-1/4)}.
 \tag{5.11}
\]

Because \(q_0\ge6\), the floor in (4.2) satisfies
\[
 n\ge q_0/2-1\ge q_0/3.
 \tag{5.12}
\]
Since \(2(1-1/K)\ge1\), equations (5.11)--(5.12) prove the general
lower bound

\[
 G_{K,T}(s)\ge
 \frac{2u}{\sqrt3}\sqrt{q_0(s^2-1/4)}
 \quad\text{under (5.8).}
 \tag{5.13}
\]

If also \(s\ge\sqrt{3/8}\), then
\(s^2-1/4\ge s^2/3\), so (5.13) gives
\[
 G_{K,T}(s)\ge\frac23\,u s\sqrt{q_0}.
 \tag{5.14}
\]
On the same interval, Corollary F2 and \(s/\sqrt{q_0}\le\kappa/4\le1/4\)
give
\[
 G_{K,T}(s)
 \le u s\sqrt{q_0}\left(2\pi+\frac{\pi^2}{8}\right)
 <8u s\sqrt{q_0}.
 \tag{5.15}
\]
The condition \(q_0\ge6/\kappa^2\) ensures
\(\kappa\sqrt{q_0}/4\ge\sqrt{3/8}\) and \(q_0\ge6\).
This proves Theorem F3. \(\square\)

For any other fixed positive slack floor \(\varepsilon_0\), the same proof
gives, whenever (5.8) holds and \(s^2-1/4\ge\varepsilon_0\),

\[
 \frac2{\sqrt3}
       \sqrt{\frac{\varepsilon_0}{1/4+\varepsilon_0}}\,
       u s\sqrt{q_0}
 \le G_{K,T}(s)\le8u s\sqrt{q_0}.
 \tag{5.16}
\]

The coefficient on the left depends on the chosen slack floor. It is not
a uniform positive constant as that floor tends to zero.

## 6. Relation to the critical window and limits of this supplement

Theorem F3 starts at \(s^2-1/4=1/8\), where the sealed critical-window
theorems end. Under their common stronger horizon condition
\(T\ge K\lceil64/\kappa^2\rceil\), the results therefore cover adjacent
regions with explicit uniform orders:

\[
 G_{K,T}(s)\asymp
 \begin{cases}
 u\left(1+\sqrt{q_0/\log(8/\varepsilon)}\right),
       &s^2=1/4+\varepsilon,\quad0<\varepsilon\le1/8,\\[3pt]
 u s\sqrt{q_0},
       &\sqrt{3/8}\le s\le\kappa\sqrt{q_0}/4.
 \end{cases}
 \tag{6.1}
\]

The second line has the separately proved weaker horizon requirement in
(1.11). At the common boundary, the two expressions agree up to numerical
constants. The exact integer threshold at \(s=1/2\) and the rounding
remainder formulas remain the inherited results.

There are three limits to the stated conclusion.

* The Fisher argument alone does not recover the logarithmic penalty as
  \(\varepsilon\downarrow0\). The half-integer support and count-cap
  affinity proof is needed in that region.
* The broad matching theorem stops at
  \(s=\kappa\sqrt{T/K}/4\). The information lower bound (1.9) remains
  valid above it, but (5.9)--(5.10) no longer justify using the displayed
  quota amplitude or its exact worst-case risk. No matching extension
  beyond that endpoint is asserted.
* The improvement in the displayed regions is a correction to a regret
  that remains linear in \(T\). These results do not settle the
  macroscopic growing-arm logarithmic regret gap, nor a universal
  smooth-allocation-map inequality.

All results keep the original exact total \(\sum_iN_i=T\), the uniform
per-arm terminal count-variance constraint, and the full reward class
specified in their hypotheses. No Gaussian restriction, gradient-map
assumption, or policy symmetrization is used.
