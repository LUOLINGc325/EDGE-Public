---
title: "Integer capacity changes the exponential rate of optimal age scheduling"
subtitle: "Exact relaxation gaps, a universal arithmetic threshold, and the size of resource pools"
date: "26 November 2026"
lang: en
---

# Abstract

We study the age-of-job model with independent Bernoulli arrivals, unit service, a single buffer at each source, and an integer per-slot service capacity. We first obtain an exact optimum over all causal randomized policies by an ordered-path coupling. The resulting stationary age distribution is determined by a finite-source occupancy chain. Our main result classifies the exponential rate of the gap between this true optimum and the mean-capacity relaxation, with the relaxation recalculated at every actual integer capacity. A limiting capacity fraction alone need not determine that rate. At reciprocal fractions \(1/k\), a positive but sublinear capacity remainder creates an additional age layer and can change the dominant exponential mechanism. There is one arrival threshold \(p_\star\in(2/3,3/4)\), independent of \(k\), above which all these reciprocal fractions are sensitive and below which their exponential rates are stable. We give a complete subsequence classification, an explicit odd/even example with distinct exponents, the exact rare-collision prefactor, and every square-root transition window. A separate theorem characterizes when a collection of unequal resource pools has vanishing normalized relaxation loss. The service-generalization result is limited to a fixed-support counterexample to any uniform multiplicative relaxation guarantee.

# 1. Main question and contribution

Replacing instantaneous capacity constraints by time-average constraints is a central relaxation in stochastic scheduling and restless bandits. General square-root and exponential asymptotic guarantees are already available [GGY-LP, GGY-W, HXCW]. Our question concerns a finer feature of a tractable scheduling model: **does the limiting resource fraction determine the exact exponential rate of the true optimality gap?**

The answer is no, even when every comparison uses the correct finite-system relaxation. We prove a complete classification for the homogeneous unit-service age-of-job model. The failure is caused by the presence or absence of an extreme age layer, rather than by comparing an integer budget with a different limiting budget.

Let \(N\) denote the number of sources, \(m\) the integer per-slot capacity, and \(p\in(0,1)\) their common arrival probability. Write \(C_{N,m}(p)\) for the optimal expected time-average total age divided by \(N\). Define

$$
a=1-p,\qquad z=\frac{a}{p},\qquad
L_p(\alpha)=\sum_{j\ge1}[1-\alpha(j+z)]^+,
\qquad x^+=\max\{x,0\}.
\tag{1}
$$

The sum is finite for every \(\alpha>0\). We prove that \(L_p(m/N)\) is the independent-arm mean-capacity relaxation. The gap studied throughout is

$$
\Delta_{N,m}(p)=C_{N,m}(p)-L_p(m/N).
\tag{2}
$$

In particular, the reference value in (2) changes with the actual integer \(m\). It is never replaced by \(L_p(\lim m/N)\).

The rate function governing the capacity-limited regime is

$$
\Lambda_p(\theta)=
\sum_{r\ge1}\log\{1+(e^\theta-1)a^r\},
\qquad
I_p(x)=\sup_{\theta\in\mathbb R}
\{\theta x-\Lambda_p(\theta)\},\quad x\ge0.
\tag{3}
$$

These are the cumulant and rate functions of a classical Bernoulli-cohort law. The law and its infinite-product representation are known tools [AB, LGNS]. The new classification concerns the loss of a capped, optimally controlled system relative to its exact relaxation.

**Principal result.** For every fixed \(p\in(0,1)\) and every integer sequence \(m_N/N\to\alpha\in(0,1)\), the complete limits or subsequence limits of \(-N^{-1}\log\Delta_{N,m_N}(p)\) are given in Theorem 6.2. Nonreciprocal fractions are stable under every \(o(N)\) capacity perturbation. At \(\alpha=1/k< p\), the only additional information required is whether \(N-km_N\) is positive. There is a unique \(p_\star\in(2/3,3/4)\) such that every reciprocal fraction is exponentially sensitive precisely when \(p>p_\star\); Theorem 7.1 gives the exact criterion and both exponents.

This classification is a statement about the true optimum, not merely a selected index policy. Its proof combines an exact scheduling comparison, a stationary coupling to an uncapped thinning chain, and a multiplicative bound for convexity gaps. The positive remainder can be one job or an arbitrary positive \(o(N)\) number of jobs. A zero remainder removes the corresponding cost term completely. Treating these two cases as interchangeable loses the correct exponential rate.

The other results complete this description. Section 8 gives a rare-collision equivalent and its lattice prefactor; Section 9 identifies the primary reflected autoregressive window and every internal Gaussian window; Section 10 gives a necessary and sufficient resource-pooling condition. Section 11 shows that a uniformly bounded nondegenerate service support does not by itself provide a multiplicative hard-capacity guarantee.

## 1.1. Relation to the closest work

Banerjee and Ulukus [BU] introduce the age-of-job scheduling model, local and global service constraints, a geometric-service Whittle policy, and a general-service fallback. Their numerical replication experiment preserves the size and capacity of each local group while scaling the number of groups and the global capacity. We do not attribute a general asymptotic-optimality theorem to that experiment. The local-pooling result below identifies a condition that a future relaxation theorem must address.

Gast, Gaujal and Yan [GGY-W, GGY-LP] establish broad exponential and square-root regimes for restless-bandit policies. Their work explicitly discusses rounding and the distinction between a proportional budget and its integer implementation. Their reoptimization paper [GGY-R, Sections 8.4 and 11.2] also gives arithmetic examples and sufficient conditions for exact rounding. Arithmetic effects themselves are therefore prior art. The present calculation instead matches the relaxation to each actual integer budget and finds two distinct positive exponential rates. The exact-rate question is also distinguished from proving the existence of some positive exponential constant. Hong et al. [HXCW, HXCW-E] weaken structural assumptions in general finite-state models; we do not claim that removing a global-attractor assumption or obtaining an exponential order is new.

Brown and Zhang [BZ] study fluid policies and reoptimization for heterogeneous subproblems with multiple shared constraints. Fu, Moran and Taylor [FMT] study resource competition and reservation under an expanding-resource regime. Those frameworks are broader than the homogeneous pool here. The tradeoff in the present work is an exact all-policy optimum and a complete logarithmic classification, including a universal threshold for arithmetic sensitivity and explicit transition constants. Our result does not extend their heterogeneous, multiresource guarantees. The precise versions and access limits used in this comparison are stated in the references.

The occupancy process belongs to classical finite-source queueing [ET]. Binomial thinning and the stationary infinite-product laws are treated in [AB, LGNS]; reflected autoregressive processes have an established theory [BLM]. We provide the needed constructions so the argument is self-contained, while attributing these tools. The distinctive result is the full rate classification and its single arithmetic threshold for the optimal scheduling loss.

## 1.2. Scope

The main theorems assume identical arrival probabilities, identical age weights, and unit service. They do not give general-service hard-capacity optimality or an infinite-state restless-bandit theorem. Although arbitrary causal policies may create unbounded ages, the optimal policy proved below reaches a uniformly bounded age range when \(m/N\) stays away from zero. Heterogeneous arrivals within a pool, overlapping resource constraints, and general service tails are outside the main classification.

# 2. Scheduling model and the objective

There are \(N\) labeled single-buffer sources. Time is discrete. A busy source has integer age \(d\ge0\); an empty buffer is represented by the ordered value \(-1\). At a slot's start, a policy chooses at most \(m\) busy sources to activate, where \(1\le m< N\). In the main model, one active slot completes a job.

An unserved busy job increases its age by one. At a served or empty buffer, the next state is \(0\) with probability \(p\) and \(-1\) with probability \(1-p\). Thus completion precedes the boundary arrival, and a request arriving to a still-busy buffer is discarded. The Bernoulli variables are independent across sources and slots. Policy randomization is independent of future arrivals.

Policies may be nonstationary, randomized, and depend on the full labeled observation history. Let

$$
c(x)=\sum_{i=1}^N x_i^+
$$

for a state vector with empty coordinates \(-1\). From any fixed physical initial state, the criterion is

$$
C_{N,m}(p)=
\frac1N\inf_\pi
\limsup_{T\to\infty}
\frac1T\mathbb E^\pi
\left[\sum_{t=0}^{T-1}c(X_t)\right].
\tag{4}
$$

The limsup in (4) is taken after expectation and may be infinite. We will show that the optimum is finite and independent of the fixed initial state. We do not interchange expectation with a pathwise limsup.

The oldest-first policy, abbreviated OF, serves the \(\min\{m,q\}\) oldest jobs when \(q\) buffers are busy. Tie breaking is arbitrary.

# 3. Exact optimality over all causal policies

## 3.1. Ordered-path coupling

Sort state vectors increasingly and use coordinatewise order. For an action \(u\), let \(D_u(x)\) be the sorted vector obtained by replacing every served coordinate by \(-1\). This is an auxiliary vector before advancing unserved ages and applying boundary arrivals. The OF deletion map is

$$
D_{\rm OF}(x)
=\operatorname{sort}(
\underbrace{-1,\ldots,-1}_{m},
x_1,\ldots,x_{N-m}).
\tag{5}
$$

If fewer than \(m\) buffers are busy, replacing additional empty entries has no physical effect.

**Lemma 3.1 (deletion order).** If \(x\le y\) are sorted and \(u\) is any legal action at \(y\), then
\(D_{\rm OF}(x)\le D_u(y)\).

**Proof.** Formula (5) implies \(D_{\rm OF}(x)\le D_{\rm OF}(y)\). Replacing the largest \(m\) entries of \(y\) gives the smallest possible ordered vector among all replacements of at most \(m\) busy entries. Explicitly, after replacing \(r\le m\) entries, the \(j\)-th remaining order statistic, when \(j>m\), is at least \(y_{j-r}\ge y_{j-m}\); the first \(m\) coordinates of the OF vector are all \(-1\). This proves the second comparison and hence the lemma. \(\square\)

For \(Z\sim\operatorname{Bern}(p)\), put

$$
F(u,Z)=
\begin{cases}
u+1,&u\ge0,\\
Z-1,&u=-1.
\end{cases}
\tag{6}
$$

For each fixed \(Z\), this map is nondecreasing in \(u\). Given independent \(Z_1,\ldots,Z_N\), the one-step ordered state has the same law as
\(\operatorname{sort}(F(D_u(x)_i,Z_i):1\le i\le N)\).

**Theorem 3.2 (ordered-path optimality).** OF and any causal randomized policy \(\pi\), started from ordered states \(x_0\le y_0\), admit a coupling with their correct marginal laws such that \(X_t^{\rm OF}\le X_t^\pi\) for all integer \(t\ge0\), almost surely.

**Proof.** At time \(t\), condition on both histories and the competitor's fresh private randomization. Its action is fixed before the next arrivals. Apply Lemma 3.1 and use a common fresh iid Bernoulli vector in (6). Monotonicity of \(F\) and of sorting preserves the ordered comparison.

Map ranks back to labels by a measurable tie rule in each system. The relabeling depends only on histories and the chosen actions. A fresh iid vector retains its product law under such a past-measurable permutation, so both systems have their prescribed conditional transition kernels. Induct on \(t\); the countable intersection of the resulting probability-one events yields the path assertion. \(\square\)

Thus OF minimizes every finite-horizon expected sum of nonnegative, symmetric, coordinatewise nondecreasing state costs, and it minimizes (4). More generally, the coupling compares every nondecreasing measurable functional of the ordered state path whenever its expectation is defined. This is stochastic path domination under a valid coupling; it is not domination for a common fixed labeled arrival array. The identical arrival laws are essential.

## 3.2. Occupancy and the age histogram

Let \(Q_t\) be the number of busy buffers under OF. Then

$$
Q_{t+1}=(Q_t-m)^+
+\operatorname{Bin}\!\left(N-(Q_t-m)^+,p\right),
\tag{7}
$$

with a fresh conditional binomial draw. This finite chain is irreducible and aperiodic: repeated zero arrivals lead to zero from any state, and a single step from zero reaches every occupancy with positive probability. Denote its unique stationary law by \(\pi_{N,m,p}\).

**Lemma 3.3 (delayed age-tail identity).** For integers \(t\ge j\ge1\),

$$
\#\{i:X_i(t)\ge j\}=(Q_{t-j}-jm)^+.
\tag{8}
$$

**Proof.** Every job of age at least \(j\) at time \(t\) was present at \(t-j\) and survived those \(j\) slots. All jobs arriving later are younger than this original set. OF therefore serves that set until it is exhausted, reducing its cardinality by \(m\) per slot while at least \(m\) remain. The number left is precisely (8). \(\square\)

Every newly arriving job completes within \(\lceil N/m\rceil\) slots under OF. All initially present jobs also leave in at most that many slots. Hence after a finite initial transient the largest age is at most \(\lceil N/m\rceil-1\).

Set

$$
K=\left\lfloor\frac{N-1}{m}\right\rfloor,
\qquad H_{N,m}(q)=\sum_{j=1}^K(q-jm)^+.
\tag{9}
$$

Summing (8), taking expectations, and passing to Cesàro limits proves

$$
C_{N,m}(p)=\frac1N\mathbb E_\pi H_{N,m}(Q).
\tag{10}
$$

The finite initial cost contributes zero to the average. Theorem 3.2 supplies the lower comparison with every full-history policy, including competitors of infinite value. Formula (10) is therefore the true optimum.

The pathwise age cost is generally not \(H_{N,m}(Q_t)\): (8) contains delayed occupancies. Only their stationary expectations combine as in (10). For any nondecreasing holding cost \(f\) with \(f(0)=0\), the same argument gives the exact optimal total stationary cost

$$
\sum_{j=1}^K[f(j)-f(j-1)]\mathbb E_\pi(Q-jm)^+.
\tag{11}
$$

For example, \(N=2,m=1\) gives

$$
C_{2,1}(p)=\frac{p^2}{2(1-p+p^2)}.
\tag{12}
$$

Indeed the stationary probabilities of \(Q=0,1,2\) are respectively
\((1-p)^3/D,\ p(1-p)(2-p)/D,\ p^2/D\), where \(D=1-p+p^2\), and only \(Q=2\) contributes a unit of total age.

# 4. The matching relaxation and a uniform bound

## 4.1. Exact single-arm mean-capacity frontier

Waiting \(n\) slots after a fresh job and then serving it gives expected cycle length \(D_n=n+1/p\), expected total age \(A_n=n(n+1)/2\), and one activation per cycle. These cycles give the frontier vertices \((1/D_n,A_n/D_n)\).

To verify a lower bound against all policies, attach a charge \(\lambda\ge0\) per activation and define

$$
g=\min_{n\ge0}\frac{n(n+1)/2+\lambda}{n+1/p},
\qquad
F_g(x)=\min_{r\ge0}\{r(r-1)/2+(x-g)r\}.
\tag{13}
$$

Both minima are attained. Successive differences in the second minimum are \(r+x-g\), so
\(F_g(x)=\min\{0,x-g+F_g(x+1)\}\).
Set

$$
V(-1)=-g/p,\qquad
V(d)=d+\lambda-g/p+F_g(d+1),\quad d\ge0.
\tag{14}
$$

The envelope in (13) gives \(V(0)=0\). A direct substitution shows the average-cost Bellman equation: activation completes and has continuation \(-zg\), whereas passivity increments \(d\); the displayed identity for \(F_g\) is exactly the minimum of these two actions. At an empty buffer only the Bernoulli transition is available. Moreover, \(F_g(d+1)\) vanishes for all sufficiently large \(d\), so \(V\) is bounded below and has linear growth.

The Bellman inequality can be summed over any causal policy. Its terminal term is legitimate without a stationarity assumption. If \(D_t=X_t^+\), every sample path satisfies

$$
\frac{D_T(D_T-1)}2
\le \sum_{t< T}D_t+\frac{D_0(D_0-1)}2.
\tag{15}
$$

If the current job arrived after time zero, its last \(D_T\) ages supply the left side; if it was present initially, the two triangular sums differ by exactly its accrued ages. Empty endpoints also satisfy the inequality. Thus a finite limsup expected average age implies \(\mathbb E D_T=O(\sqrt T)\), by Jensen's inequality. The linear-growth terminal value divided by \(T\) tends to zero. Infinite-cost competitors require no further argument.

Consequently every admissible policy with mean activation at most \(\alpha\) has average age at least \(g-\lambda\alpha\). Adjacent ratios in (13) exchange optimality at increasing nonnegative charges. At an exchange charge, either adjacent waiting rule is optimal; randomizing between them attains every intervening activation rate in expectation. The always-active rule has age zero and rate \(p\). Interpolating the vertices therefore proves exactly (1), with zero cost for \(\alpha\ge p\).

For a multi-arm time-average relaxation, sum the finite-horizon Bellman inequalities before taking the limit. The total finite-average assumption controls the sum of terminal ages by (15); no interchange of a sum and limsup is used. Independent copies of a suitable mixture attain the average budget \(m\). This proves that the appropriate normalized relaxation is \(L_p(m/N)\).

## 4.2. A uniform concentration estimate

The conditional mean of (7) is \(f(q)=Np+a(q-m)^+\), an \(a\)-contraction. Its unique fixed point is

$$
\bar q=
\begin{cases}
Np,&m\ge Np,\\
N-zm,&m< Np.
\end{cases}
\tag{16}
$$

Conditional variance is at most \(Npa\). Centering conditionally and using stationarity yields

$$
\mathbb E(Q-\bar q)^2
\le a^2\mathbb E(Q-\bar q)^2+Npa,
\qquad
\mathbb E(Q-\bar q)^2\le\frac{N(1-p)}{2-p}.
\tag{17}
$$

Since \(H_{N,m}\) is \(K\)-Lipschitz and \(H_{N,m}(\bar q)/N=L_p(m/N)\),

$$
0\le\Delta_{N,m}(p)
\le\frac{K}{\sqrt N}
\sqrt{\frac{1-p}{2-p}}.
\tag{18}
$$

The finite-pool gap is strictly positive. The invariant occupancy law has full support, and \(0< m< N\), so the first positive-part term in (9) has a strict Jensen gap. Also stationarity gives

$$
\mathbb EQ=N-zm+z\,\mathbb E(m-Q)^+\ge N-zm.
\tag{19}
$$

Convexity and monotonicity of \(H_{N,m}\) then imply
\(\mathbb EH_{N,m}(Q)>H_{N,m}(N-zm)\).
This equals \(NL_p(m/N)\), including when the latter is zero.

# 5. Capped thinning and a multiplicative gap comparison

Put \(V=N-Q\), the number of empty buffers. Equation (7) becomes

$$
V'\mid V\sim\operatorname{Bin}(\min\{V+m,N\},a).
\tag{20}
$$

Compare it with \(W'\mid W\sim\operatorname{Bin}(W+m,a)\). The uncapped chain has stationary law

$$
W\overset d=\sum_{r\ge1}\operatorname{Bin}(m,a^r)
\overset d=\sum_{i=1}^m Z_{p,i},
\qquad
Z_p=\sum_{r\ge1}\xi_r,\quad
\xi_r\sim\operatorname{Bern}(a^r),
\tag{21}
$$

where the variables in each representation are independent. Their summed success probabilities are finite, so the sums are almost surely finite. Each step independently thins all existing cohorts and adds \(m\) new individuals before thinning; the resulting cohort probabilities are again \(a,a^2,\ldots\). This proves invariance. Common thinning contracts expected distance by \(a\), giving uniqueness among finite-mean invariant laws.

The cumulant is (3); the series and all its derivatives converge uniformly on compact \(\theta\)-intervals. In particular,

$$
\mathbb EZ_p=z,\qquad
v_p=\operatorname{Var}(Z_p)=\frac{1-p}{p(2-p)}.
\tag{22}
$$

These cohort and thinning constructions are classical [AB, LGNS].

Couple (20) and its uncapped counterpart with common Bernoulli arrays, starting at zero. Then \(V\le W\). Their stationary ordered coupling can be obtained by taking joint stationary limits: \(V\) has finite support, the uncapped marginals converge with bounded first moments to (21), and common thinning supplies the contraction. For \(D=W-V\), conditional expectation gives

$$
\mathbb E[D'\mid V,W]
=a\{D+(V+m-N)^+\}.
$$

Stationarity therefore implies

$$
\mathbb E(W-V)
=z\,\mathbb E(V+m-N)^+
\le z\,\mathbb E(W+m-N)^+.
\tag{23}
$$

For \(\alpha=m/N< p\), set \(c_j=N-jm>0\), \(1\le j\le K\), and

$$
G_{N,m}(p)=\frac1N\sum_{j=1}^K
\left\{\mathbb E(c_j-W)^+-(c_j-mz)^+\right\}.
\tag{24}
$$

Each term is nonnegative. Since \(c_1>mz\), its first term before division by \(N\) is \(\mathbb E(W-c_1)^+\).

**Theorem 5.1 (gap comparison).** Whenever \(m/N< p\),

$$
G_{N,m}(p)\le\Delta_{N,m}(p)
\le(1+Kz)G_{N,m}(p).
\tag{25}
$$

**Proof.** Replace \(Q\) by \(N-V\) in (10). The corresponding expression for the relaxation is \(N^{-1}\sum_j(c_j-mz)^+\). Since \(V\le W\), each actual positive-part expectation is at least its uncapped counterpart. Their difference is at most \(\mathbb E(W-V)\), because the positive part is 1-Lipschitz. Summing and using (23) gives
\(\Delta\le G+(Kz/N)\mathbb E(W-c_1)^+\le(1+Kz)G\). \(\square\)

For \(m/N\to\alpha< p\), the comparison factor is bounded independently of \(N\). Thus the true optimal gap has exactly the exponential rate of explicit iid-sum convexity gaps. In particular, the argument does not require a large-deviation theorem for the capped Markov chain.

For numerical verification one may also use a cancellation-free expression. Put \(q_*=N-zm\ge m\) and \(j_0=\min\{K,\lfloor q_*/m\rfloor\}\). Equation (19) and the identity \(x^+=x+(-x)^+\) give

$$
\begin{split}
N\Delta_{N,m}(p)
={}&j_0z\,\mathbb E(m-Q)^+
+\sum_{j\le j_0}\mathbb E(jm-Q)^+\\
&+\sum_{j>j_0}\mathbb E(Q-jm)^+.
\end{split}
\tag{26}
$$

All terms on the right are nonnegative.


# 6. The exact exponential-rate classification

Recall the rate function in (3). For \(x>0\) the maximizer is the unique solution of \(\Lambda_p'(\theta)=x\). The function is continuous and strictly convex on \((0,\infty)\), vanishes exactly at z, decreases strictly on \((0,z)\) and increases strictly on \((z,\infty)\). At the endpoint,

\[
 I_p(0)=-\log\Pr(Z_p=0)
 =-\sum_{k\ge1}\log(1-a^k)>0. \tag{27}
\]

These assertions follow from positive variance under every finite exponential tilt, the full nonnegative-integer support of Z, and the endpoint limit of the cumulant transform. In particular, the optimizer tends to minus infinity as \(x\) decreases to zero.

## Lemma 6.1. Moving-threshold excess rates

Let \(m \to  \infty\), let \(W_m=\sum_{i=1}^m Z_{p,i}\), and let integer \(c_m>0\).

1. If \(c_m/m \to  x>z\), then
   \(-m^{-1} \log \mathbb E(W_m-c_m)^+ \to  I_p(x)\).
2. If \(c_m/m \to  x \in (0,z)\), then
   \(-m^{-1} \log \mathbb E(c_m-W_m)^+ \to  I_p(x)\).
3. If \(c_m/m \to  z\), the exponential rate of the appropriate Jensen summand is zero, irrespective of which side of \(mz\) the threshold lies.
4. If \(1 \le  c_m=o(m)\), then
   \(-m^{-1} \log \mathbb E(c_m-W_m)^+ \to  I_p(0)\).

**Proof.** For the first case, for any \(\theta>0\),

\[
 \mathbb E(W_m-c_m)^+
 \le\theta^{-1}\exp\{m\Lambda_p(\theta)-\theta c_m\}.
\]

Optimizing \(\theta\) gives the logarithmic upper bound. For every sufficiently small \(\varepsilon>0\), the event \(W_m/m \in (x+\varepsilon,x+2\varepsilon)\) contributes at least \(m\varepsilon/2\) to the excess for all sufficiently large m, because \(|c_m/m-x|<\varepsilon/2\) eventually. The iid large-deviation lower bound, followed by \(\varepsilon\) decreasing to zero, supplies the reverse inequality. This lower bound can be proved directly by exponentially tilting the iid variables to a mean in that interval and applying the weak law; it uses no unproved large-deviation property of the capped chain. The second case is identical with \(\theta<0\) and an interval below x. At \(x=z\), these same intervals may be taken arbitrarily close to z, so the rate is zero; the elementary order-m upper bound on the expectation gives the other direction. Finally, for case 4,

\[
 \mathbb E(c_m-W_m)^+\ge c_m\Pr(W_m=0)
 \ge e^{-mI_p(0)}.
\]

For any fixed \(\theta<0\),
\(\mathbb E(c_m-W_m)^+ \le  c_m \Pr(W_m< c_m)\) is at most
\(c_m \exp(m \Lambda_p(\theta)-\theta c_m)\).
Divide the logarithm by m, use \(c_m=o(m)\) and \(\log c_m=o(m)\), then let \(\theta\) decrease to minus infinity. This proves the endpoint assertion even when \(c_m\) grows at an arbitrary sublinear rate. If \(c_m=0\), the hinge is identically zero, so case 4 cannot be applied. This exact distinction causes the arithmetic effect below. \(\square\)

## Theorem 6.2. Complete overloaded subsequence classification

Fix \(p \in (0,1)\) and integers \(m_N\) with \(m_N/N \to  \alpha \in (0,p)\). Put
\(e_N=-N^{-1} \log \Delta_{N,m_N}(p)\).

**Nonreciprocal fraction.** If \(1/\alpha\) is not an integer, then

\[
 e_N\longrightarrow
 R_p(\alpha):=\alpha
 \min_{1\le j<1/\alpha}I_p(1/\alpha-j). \tag{28}
\]

This includes internal relaxation vertices, at which the minimum is zero.

**Reciprocal fraction.** If \(\alpha=1/k< p\) for an integer \(k\ge 2\), define

\[
 R_{p,k}^{\mathrm{base}}
 =\frac1k\min_{1\le h\le k-1} I_p(h),
 \qquad
 R_{p,k}^{\mathrm{edge}}=\frac1k I_p(0). \tag{29}
\]

Along every infinite subsequence on which \(N-km_N\le 0\),

\[
 e_N\longrightarrow R_{p,k}^{\mathrm{base}}. \tag{30}
\]

Along every infinite subsequence on which \(N-km_N>0\),

\[
 e_N\longrightarrow
 \min\{R_{p,k}^{\mathrm{base}},R_{p,k}^{\mathrm{edge}}\}. \tag{31}
\]

These statements cover all \(o(N)\) capacity perturbations of \(N/k\), including sublinear perturbations much larger than \(\sqrt{N}\). If both signs occur infinitely often and the rates in (30)--(31) differ, the full rate sequence has no limit.

For completeness, if \(\alpha>p\), the rate is the Bernoulli divergence \(D(\alpha\Vert p)\); if \(\alpha=p\), the rate is zero. Both assertions, for arbitrary capacity sequences with the stated limit, are proved in Section 8.

**Proof.** For nonreciprocal \(\alpha\), the physical hinge set \(J_N=\{j:jm_N< N\}\) is eventually the fixed finite set in (28). Its thresholds satisfy \(c_j/m_N \to 1/\alpha-j>0\). Apply Lemma 6.1 to each Jensen summand in (24); a finite sum has the smallest of the individual exponential rates. The fixed-factor comparison (25) transfers this rate to the actual gap.

For reciprocal \(\alpha\), the hinges \(j=1,\ldots,k-1\) are eventually always present, with limiting threshold ratios \(k-j\). The only possible additional hinge is \(j=k\); it is present exactly when \(N-km_N>0\). Its threshold is a positive sublinear integer, so Lemma 6.1(4) gives \(I_p(0)\) when present. When absent it contributes nothing, not an endpoint rate. This proves all subsequence claims. \(\square\)



# 7. A universal threshold for arithmetic sensitivity

The endpoint comparison in (29) admits an exact one-parameter classification.

## Theorem 7.1. The unique arithmetic threshold

There exists a unique

\[
 p_\star\in(2/3,3/4)
 \quad\text{such that}\quad I_{p_\star}(0)=I_{p_\star}(1). \tag{32}
\]

For every reciprocal resource fraction \(\alpha=1/k< p\), the two possible limiting exponential rates in (30)--(31) differ if and only if \(p>p_\star\). A given sequence has no limiting exponential rate if and only if \(p>p_\star\) and both sign classes occur infinitely often. More precisely:

- If \(p\le p_\star\), adding the endpoint hinge does not change the minimum rate.
- If \(p>p_\star\), then for every \(k\ge 2\),

\[
 R_{p,k}^{\mathrm{base}}=\frac{I_p(1)}{k}
 >\frac{I_p(0)}{k}=R_{p,k}^{\mathrm{edge}}. \tag{33}
\]

At equality \(p=p_\star\), only equality of exponential rates is claimed; polynomial factors or finer corrections may differ.

**Proof.** First suppose \(p\le 1/2\), so \(z\ge 1\). Since \(\alpha=1/k< p\), the grid \(1,\ldots,k-1\) contains points on or below z. In particular, strict convexity and monotonicity give \(I_p(1)< I_p(0)\) when z>1, and \(I_p(1)=0< I_p(0)\) when z=1. Thus the endpoint cannot improve the minimum.

For \(p>1/2\), one has \(z<1\). Hence \(I_p\) is strictly increasing on \([1,\infty)\), so the positive-integer minimum in (29) is exactly \(I_p(1)\), independently of k.

As p increases on \((1/2,1)\), \(I_p(0)\) strictly decreases. Also \(I_p(1)\) strictly increases: at any \(p_1>1/2\) its maximizing tilt is strictly positive, while for every positive tilt \(\Lambda_p(\theta)\) strictly decreases as p increases. Evaluating the variational expression at the old positive maximizer proves strict increase. Both quantities are continuous, by uniformly convergent cumulant series and the positive-variance implicit equation for the maximizer. At \(p \downarrow 1/2\), \(I_p(1)\to 0\) whereas \(I_p(0)\) has a positive limit. At \(p \uparrow 1\), \(I_p(0)\to 0\) and \(I_p(1)\to \infty\): to see the latter, take \(\theta=(1/2)\log(1/a)\) and use \(\Lambda_p(\theta)\le z(e^\theta-1)=O(\sqrt{a})\).

There is therefore exactly one crossing. For a rigorous bracket, at \(p=2/3\), \(a=1/3\),

\[
 I_p(0)\ge\sum_{k\ge1}a^k=\tfrac12.
\]

For positive \(\theta\) the full cumulant is at least that of the first two Bernoulli terms. The resulting two-Bernoulli rate at 1 is attained at \(e^\theta=4\) and equals \(\log(3/2)\), so
\(I_p(1)\le \log(3/2)<1/2\). (The true maximizing tilt for the full law is positive, so no negative-tilt issue arises.) At \(p=3/4\), \(a=1/4\),

\[
 I_p(0)\le\frac{a}{(1-a)^2}=\frac49.
\]

Evaluating the rate at \(\theta=\log4\) and treating the first cumulant term exactly yields

\[
 I_p(1)\ge\log(16/7)-\tfrac14
 \ge\frac{18}{23}-\frac14
 =\frac{49}{92}>\frac49.
\]

Here \(\log x \ge 2(x-1)/(x+1)\) for \(x\ge1\) is the elementary derivative inequality. This proves (32), the bracket, and the classification. \(\square\)

The diagnostic value from convergent series and scalar root finding is approximately
\(p_\star = 0.7145597938568125\). The theorem uses the exact implicit definition and the rigorous bracket, not this decimal as an interval certificate.

## Corollary 7.2. Explicit even/odd exponents

Take \(p=3/4\) and \(m=\lfloor N/2\rfloor\). Then

\[
 \lim_{m\to\infty}-\frac1{2m}\log\Delta_{2m,m}(3/4)
 =\tfrac12I_{3/4}(1),
\]

\[
 \lim_{m\to\infty}-\frac1{2m+1}\log\Delta_{2m+1,m}(3/4)
 =\tfrac12I_{3/4}(0),
\]

and these constants differ strictly. In fact the odd case has the sharper equivalent

\[
 \Delta_{2m+1,m}(3/4)
 \sim\frac1{2m+1}
 \left[\prod_{k\ge1}(1-4^{-k})\right]^m. \tag{34}
\]

**Proof of the equivalent.** For \(N=2m+1\), the second age hinge is
\((Q-2m)^+=\mathbf1_{\{Q=N\}}=\mathbf1_{\{V=0\}}\). The other gap terms in (26) are bounded by constants times \(\mathbb E(W-(m+1))^+\), whose logarithmic rate is \(I_{3/4}(1)\). Since V and W are ordered nonnegative integers,

\[
 0\le\Pr(V=0)-\Pr(W=0)\le\Pr(V\ne W)\le\mathbb E(W-V),
\]

which has the same higher rate by (23). Meanwhile \(\Pr(W=0)=\exp(-m I_{3/4}(0))\) exactly. The strict rate separation established above gives (34). \(\square\)

Numerical diagnostics give \(I_{3/4}(0)\approx 0.3731854421538599\) and
\(I_{3/4}(1)\approx 0.6124590710922699\). These decimals are not needed for strict separation.



# 8. Rare-collision asymptotics and the boundary rate

Fix a limit \(\alpha \in (p,1)\) and \(m_N/N\to \alpha\). Put
\(U_N=(\operatorname{Bin}(N,p)-m_N)^+\) and \(B_N=(Q-m_N)^+\).

One may couple

\[
 B_N'\le U_N+C_N,\qquad C_N\mid B_N\sim\operatorname{Bin}(B_N,a).
\]

The reverse one-step monotonicity gives \(\mathbb E B_N\ge \mathbb E U_N\). In stationarity,

\[
 \mathbb E U_N\le\mathbb E B_N\le\frac1p\mathbb E U_N. \tag{35}
\]

For a constant \(\varepsilon>0\) chosen so \((1+\varepsilon)a^2<1\), Young's inequality and
\(\mathbb E C_N^2=a^2 \mathbb E B_N^2+pa \mathbb E B_N\) give

\[
 \mathbb E B_N^2\le C_p(\mathbb E U_N^2+\mathbb E B_N).
\]

Successive binomial probabilities above \(m_N\) have a ratio uniformly below one, so
\(\mathbb E U_N^2=O(\mathbb E U_N)\). Hence

\[
 \mathbb E B_N^2=O(\mathbb E U_N). \tag{36}
\]

Let \(f_N(b)=\mathbb E[b+\operatorname{Bin}(N-b,p)-m_N]^+\). An exact one-integer coupling gives

\[
 f_N(b+1)-f_N(b)
 =a\Pr\{\operatorname{Bin}(N-b-1,p)\ge m_N-b\}. \tag{37}
\]

For \(b\le \epsilon_0N\) with a sufficiently small fixed \(\varepsilon_0>0\), this difference is exponentially small uniformly in b. For larger b use the elementary Lipschitz bound a. Stationarity, (35)--(36), and splitting at \(\varepsilon_0N\) yield

\[
 0\le\mathbb E B_N-\mathbb E U_N
 =\mathbb E[f_N(B_N)-f_N(0)]
 \le o(1)\mathbb E B_N+
 a\mathbb E[B_N1\{B_N>\epsilon_0N\}]
 =o(\mathbb E U_N).
\]

The higher age hinges are bounded by \(K B_N^2/m_N\), whose expectation is
\(O(\mathbb E U_N/N)\). Consequently,

\[
 C_{N,m_N}(p)=\Delta_{N,m_N}(p)
 \sim\frac1N\mathbb E[\operatorname{Bin}(N,p)-m_N]^+.
 \tag{38}
\]

It follows that

\[
 -\frac1N\log\Delta_{N,m_N}(p)\to
 D(\alpha\Vert p), \tag{39}
\]

where \(D(a||p)=a \log(a/p)+(1-a)\log((1-a)/(1-p))\).

For a sharp lattice equivalent, let \(\alpha_N=m_N/N\) and
\(\rho_N=p(1-\alpha_N)/(\alpha_N(1-p))\). As long as \(\alpha_N\) stays in a compact subset of \((p,1)\), Stirling's formula and the exact binomial adjacent-probability ratio give

\[
 \Delta_{N,m_N}(p)
 \sim\frac{\rho_N}{(1-\rho_N)^2}
 \frac{e^{-N D(\alpha_N\Vert p)}}
 {N\sqrt{2\pi N\alpha_N(1-\alpha_N)}}. \tag{40}
\]

Indeed, after division by \(\Pr(\operatorname{Bin}(N,p)=m_N)\), the upper-excess series tends to
\(\sum_{k\ge 1} k \rho^k=\rho/(1-\rho)^2\); a uniform geometric bound justifies dominated convergence. Keeping \(\alpha_N\) in the exponential is necessary because even an O(1) capacity rounding can alter a finite multiplicative factor.

At \(\alpha=p\) with merely \(m_N/N\to p\), the exponential rate is zero, including perturbations outside the square-root window. On indices with \(m_N/N\ge p\), the relaxation is zero and the one-step binomial lower bound has rate zero. On indices with \(m_N/N< p\), apply the moving-threshold lemma to the first Jensen term in (24), whose threshold divided by m tends to z, and then use (25). The uniform bound (18) supplies the subexponential upper control. Section 9 supplies refined nonzero constants under the stronger square-root-window assumption.



# 9. Every square-root transition window

## 9.1. The primary window

Let

\[
 m_N=pN+\beta\sqrt N+o(\sqrt N),\qquad \beta\in\mathbb R. \tag{41}
\]

Put \(B_N=(Q-m_N)^+\) in stationarity. Its exact recursion is

\[
 B_N'=
 \left[aB_N+(Np-m_N)+\varepsilon_N\right]^+,
\]

where conditional on \(B_N\),
\(\varepsilon_N=\operatorname{Bin}(N-B_N,p)-p(N-B_N)\).

## Theorem 9.1. Primary-window constant

There is a unique invariant probability law with finite second moment for

\[
 X'=[aX-\beta+\sqrt{pa}\,Z]^+,
 \qquad Z\sim N(0,1)\text{ independent of }X. \tag{42}
\]

Writing its variable as \(X_\beta\),

\[
 \frac{B_N}{\sqrt N}\Rightarrow X_\beta,
 \qquad
 \sqrt N\,C_{N,m_N}(p)\to\mathbb EX_\beta,
\]

\[
 \sqrt N\,\Delta_{N,m_N}(p)
 \to\mathbb EX_\beta-(-\beta/p)^+>0. \tag{43}
\]

**Proof.** The random update in (42) is a-Lipschitz in X for common Z. Backwards iteration from zero yields an invariant law; existence of finite second moment follows from \(||X'||_2 \le a||X||_2+||(-\beta+\sqrt{pa}Z)^+||_2\). The same contraction proves uniqueness within the finite-first-moment class. This is the uniqueness class needed below, because all subsequential stationary limits have a bounded second moment.

Equation (17), together with \(m_N-Np=O(\sqrt{N})\), gives a uniform second-moment bound for \(B_N/\sqrt{N}\). Hence its stationary laws are tight. Conditional binomial normal approximation is uniform when \(B_N/\sqrt{N}\) stays in a compact set, because \((N-B_N)/N\to 1\) there. Thus the scaled transition kernels converge uniformly on compact sets, against bounded continuous test functions, to (42). Every subsequential stationary weak limit is invariant for (42): restrict the stationarity integral to a compact set, pass to the locally uniform kernel limit, and then remove the compact restriction using tightness. Uniqueness identifies every subsequential limit. The uniform second-moment bound gives uniform integrability, proving first-moment convergence.

For the higher age hinges,

\[
 \sum_{j\ge2}(Q-jm_N)^+
 \le K B_N\,1\{B_N\ge m_N\}
 \le\frac{K}{m_N}B_N^2.
\]

Its expectation is O(1), which is negligible compared with \(\sqrt N\). Therefore the first age hinge alone gives the limit for C. Near \(\alpha=p\) the only possible nonzero fluid hinge is the first one, and
\(\sqrt{N}L_p(m_N/N)\to (-\beta/p)^+\). This proves (43).

Strict positivity follows from the Gaussian innovation. If \(\beta\ge0\), the invariant law has positive mean. If \(\beta<0\), the identity \(x^+=x+(-x)^+\) gives

\[
 p\mathbb EX_\beta+\beta
 =\mathbb E[-aX_\beta+\beta-\sqrt{pa}Z]^+>0.
\]

Every conditional Gaussian has a nonzero left tail, so the final expectation is strictly positive. \(\square\)

The invariant law has the explicit convergent-supremum representation

\[
 X_\beta\overset d=\sup_{k\ge0}
 \left\{\sqrt{pa}\sum_{i=0}^{k-1}a^iZ_i
 -\frac\beta p(1-a^k)\right\}, \tag{44}
\]

including zero for \(k=0\). This follows by expanding the backward recursion. It is a useful exact characterization, not a claim that the constant has an elementary closed form. Its distribution function for \(x\ge0\) obeys
\(F(x)=\mathbb E \Phi((x+\beta-a X_\beta)/\sqrt{pa})\), including its possible atom at zero.

At \(\beta=0\),

\[
 \frac{\sqrt{pa}}{\sqrt{2\pi}}
 \le\mathbb EX_0
 \le\frac{\sqrt{pa}}{p\sqrt{2\pi}}. \tag{45}
\]

The lower bound uses \(X'\ge (\sqrt{pa}Z)^+\); the upper bound uses
\(X'\le aX+(\sqrt{pa}Z)^+\) and stationarity.



## 9.2. All internal windows

For each integer \(j\ge2\) put

\[
 \alpha_j=\frac1{j+z}=\frac{p}{1+(j-1)p},
 \qquad
 \sigma_j^2=\alpha_j\frac{a}{p(2-p)}. \tag{46}
\]

These are exactly the internal vertices of the independent-arm frontier. Suppose

\[
 m_N=\alpha_jN+\beta\sqrt N+o(\sqrt N),
 \quad\delta=-(j+z)\beta. \tag{47}
\]

## Theorem 9.2. Internal-window equivalent

With \(\phi\) and \(\Phi\) the standard normal density and distribution function,

\[
 \sqrt N\,\Delta_{N,m_N}(p)
 \longrightarrow
 \sigma_j\phi(\delta/\sigma_j)
 +\delta\Phi(\delta/\sigma_j)-\delta^+. \tag{48}
\]

At the vertex itself (\(\beta=0\)) the constant is

\[
 \sqrt{\frac{\alpha_j(1-p)}{2\pi p(2-p)}}>0. \tag{49}
\]

**Proof.** Since \(\alpha_j< p\), (23) makes the cap error exponentially small, uniformly in this square-root window. By the ordinary iid central limit theorem applied to (21),

\[
 \frac{Q-(N-zm_N)}{\sqrt N}
 \Rightarrow N(0,\sigma_j^2).
\]

The second-moment bound (17) ensures uniform integrability. Moreover,
\((N-(j+z)m_N)/\sqrt{N}\to \delta\). The jth hinge therefore has scaled Jensen gap tending to
\(\mathbb E(\delta+\sigma_j Z)^+-\delta^+\), which is the displayed Gaussian formula.

Every other hinge is separated from the limiting mean by a constant times N. Its opposite-tail contribution is \(o(\sqrt{N})\), either by the exponential comparison with W or just the second-moment tail bound; its affine contribution is controlled by \(\mathbb EQ-(N-zm_N)=\mathbb E(W-V)\), which is exponentially small. Summing the fixed finite number of hinges proves (48). The case \(\beta=0\) gives (49). \(\square\)

These windows and the exponential-rate classification coexist: at an exact internal vertex the exponential rate is zero, while its nonzero next-order gap is explicitly of order \(N^{-1/2}\). The primary vertex \(j=1\) is different because the capacity cap is active at the fluctuation scale, so (42), not the unreflected Gaussian law, supplies its constant.

# 10. When unequal local resource pools suffice

Consider a sequence of systems indexed by \(n\). System \(n\) has disjoint pools indexed by \(\ell\), with sizes \(b_{n\ell}\), capacities \(m_{n\ell}\), and common-within-pool arrival probabilities \(p_{n\ell}\). Service is unit length. The only hard constraints are the separate pool capacities; there is no additional binding global capacity. Assume that for one fixed \(\eta>0\),

\[
\eta\le p_{n\ell}\le1-\eta,
\qquad
\eta\le\frac{m_{n\ell}}{b_{n\ell}}\le1-\eta,
\qquad N_n=\sum_\ell b_{n\ell}\longrightarrow\infty.
\tag{50}
\]

Let \(H_n\) be the optimal total expected average age under these hard constraints, and let
\(R_n=\sum_\ell b_{n\ell}L_{p_{n\ell}}(m_{n\ell}/b_{n\ell})\) be the sum of the independent-arm relaxation values.

**Theorem 10.1 (necessary and sufficient pool-size criterion).** Under (50),

\[
\frac{H_n-R_n}{N_n}\longrightarrow0
\quad\Longleftrightarrow\quad
\text{for every fixed integer }M,
\quad \frac1{N_n}\sum_{\ell:b_{n\ell}\le M}b_{n\ell}\longrightarrow0.
\tag{51}
\]

Equivalently, the pool containing a uniformly sampled arm must diverge in size in probability. Quantitatively, for a constant \(A_\eta<\infty\),

\[
0\le H_n-R_n\le A_\eta\sum_\ell\sqrt{b_{n\ell}}.
\tag{52}
\]

**Proof.** Apply the ordered-path coupling separately within each pool. Even if a competing action uses the entire cross-pool history, it is chosen before the next fresh arrival vectors. The same conditional argument therefore compares all pools simultaneously, with independent fresh vectors preserving their joint law. The optimum is the sum of the local OF values.

By (18) and the lower capacity bound in (50), every per-arm local gap is at most \(A_\eta/\sqrt{b_{n\ell}}\), proving (52). Split its size-weighted average at \(M\). The contribution of pools of size at most \(M\) is bounded by \(A_\eta\) times their size-weighted mass, and the remaining contribution is at most \(A_\eta/\sqrt M\). Taking \(n\to\infty\), then \(M\to\infty\), proves sufficiency.

For necessity, fix \(M\). There are only finitely many feasible integer pairs \((b,m)\) with \(b\le M\). For each such pair the local gap is strictly positive by (19) and strict Jensen inequality. It is continuous in \(p\): the finite irreducible transition matrix has polynomial entries, and its unique stationary vector is a continuous function of these entries. Compactness of \([\eta,1-\eta]\) therefore gives a positive lower bound \(d_{M,\eta}\) for all admitted local per-arm gaps. Their total size-weighted mass is at most \((H_n-R_n)/(N_nd_{M,\eta})\), proving necessity. If there are no feasible pairs of size at most \(M\), the claim is immediate. \(\square\)

The criterion concerns the distribution of resource-pool sizes, not merely the number of arms. Repeating a fixed scarce pool retains a strictly positive normalized loss. Arrivals may differ between pools, but heterogeneity within a pool and overlapping constraints are excluded from this theorem.

# 11. A fixed-support service obstruction

This section alone permits nonunit service. Each new job has an independent requirement \(Y\), hidden until completion, with

\[
\Pr(Y=1)=1-\varepsilon,
\qquad \Pr(Y=2)=\varepsilon,
\qquad0<\varepsilon<1.
\tag{53}
\]

Service is preemptive-resume: an activation gives one unit of attained service. Arrival and buffer semantics are unchanged. Fix integers \(b>m\) and \(0< p< m/b\). Let \(H_\varepsilon\) be the optimal total expected average age with hard capacity \(m\), and let \(R_\varepsilon\) be the independent-arm relaxation with expected mean activation at most \(m\).

**Theorem 11.1 (no uniform multiplicative relaxation guarantee).** For every sufficiently small positive \(\varepsilon\),

\[
0< R_\varepsilon
=\frac{bp\varepsilon}{1+p\varepsilon},
\qquad
\infty>H_\varepsilon\ge
\mathbb E(\operatorname{Bin}(b,p)-m)^+>0.
\tag{54}
\]

Consequently \(H_\varepsilon/R_\varepsilon\to\infty\) as \(\varepsilon\downarrow0\), even with fixed arm count, arrival rate, weights, and fixed service support \(\{1,2\}\). The law is nondegenerate for every member of this sequence.

**Proof of the hard lower bound and finiteness.** Conditional on the residual busy set just after a slot's completions, the next busy count has law \(q+\operatorname{Bin}(b-q,p)\). It stochastically dominates \(\operatorname{Bin}(b,p)\), by replacing its \(q\) deterministic occupied indicators with independent Bernoulli indicators. If \(B_t\) is the busy count, at most \(m\) current jobs complete in slot \(t\). Thus the next total age is at least \((B_t-m)^+\). Starting after the first boundary-arrival update, its expectation is at least the positive constant in (54). A finite initial transient has no effect on the average; no recurrence assumption on the competitor is needed.

A periodic round-robin schedule gives every arm a service opportunity in a fixed finite number of slots. Each job requires at most two such opportunities, so ages are uniformly bounded after the initial jobs leave. This proves that the hard optimum is finite.

**Proof of the exact relaxed value.** Always serving a busy arm gives renewal rates

\[
h_\varepsilon=\frac{p\varepsilon}{1+p\varepsilon},
\qquad a_\varepsilon=\frac{p(1+\varepsilon)}{1+p\varepsilon}.
\tag{55}
\]

The mean cycle has length \(1/p+\varepsilon\), age \(\varepsilon\), and service \(1+\varepsilon\). Since \(bp< m\), one has \(ba_\varepsilon\le m\) for all sufficiently small \(\varepsilon\), giving relaxed feasibility.

For completeness, no controller can reduce the single-arm average age below \(g=h_\varepsilon\). Let \(k=0,1\) be attained service and let \((d,k)\) denote a busy state. The functions

\[
V(-1)=-g/p,
\qquad V(d,0)=(1+\varepsilon)d,
\qquad V(d,1)=d-g/p
\tag{56}
\]

satisfy the zero-charge Bellman equation with activation minimizing at every busy state. For \(k=1\), activation completes certainly; for \(k=0\), completion probability is \(1-\varepsilon\). Substitution uses \(g(1/p+\varepsilon)=\varepsilon\). The differences between the passive right-hand side and the active right-hand side are respectively \(d+1+\varepsilon-g\) at \(k=0\) and \(d+1-g\) at \(k=1\), both positive. The empty-state equation is immediate. These values have linear growth, so (15) again supplies the terminal argument for every finite-average causal policy. Sum the finite-horizon inequalities over the \(b\) arms before taking the average. Every relaxed policy has total age at least \(bg\), and the feasible independent always-active policy attains it. This proves equality and positivity in (54). \(\square\)

## 11.1. Replication with local and global constraints

Take a base system with three groups of two arms, capacity one in each group, and global capacity two. Replicate it \(r\) times: there are \(6r\) arms, \(3r\) local capacities of one, and global capacity \(2r\). Fix \(0< p<1/3\) and choose

\[
0<\varepsilon<
\min\left\{1,\frac{1-3p}{2p},\frac{p}{2-p^2}\right\}.
\tag{57}
\]

The first two bounds make the independent always-active policy feasible for all relaxed local and global constraints. Its total relaxed cost is exactly \(6rp\varepsilon/(1+p\varepsilon)\), by (56). Every hard policy has total cost at least \(3rp^2\), by applying the hard lower bound within each two-arm group. The final bound in (57) ensures strict separation, giving

\[
\frac{H_r-R_r}{6r}
\ge\frac{p^2}{2}-\frac{p\varepsilon}{1+p\varepsilon}>0.
\tag{58}
\]

A three-slot periodic schedule serves all six arms of a base system once, with two arms from different groups in each slot; repeating it across replicas respects every hard constraint. Support (53) therefore gives a finite hard value. At \(\varepsilon=0\), the stronger unit-service lower bound is \(3rp^2/(1-p+p^2)\).

This construction shows why fixed local blocks need not disappear from a many-arm benchmark. It is not a counterexample to a universal theorem asserted in [BU]: that source reports numerical scaling observations. Nor is (54) a Whittle-policy failure statement; its lower bound applies to every hard-capacity policy.

# 12. Reproducibility and remaining questions

All universal claims above follow from the displayed arguments. Finite exact checks can separately verify the deletion comparison, one-step arrival coupling, delayed age-tail identity, stationary balance, and single-arm Bellman equations. The stationary chain (7) also provides a direct numerical route: solve its finite balance equations, then evaluate (10). When the gap is very small, evaluating (26) avoids subtracting nearly equal positive costs. Higher-precision arithmetic is required when the stationary probabilities themselves are extremely small.

The accompanying calculations distinguish exact integer or rational checks from floating-point diagnostics. In particular, the decimal approximation to \(p_\star\), the even/odd rate estimates, and plotted convergence are diagnostics. The strict threshold bracket and all asymptotic equivalents are proved analytically. The critical-window constants are invariant expectations or Gaussian formulas, not fitted simulation parameters.

The analysis leaves several substantive extensions open. Heterogeneous sources need a new ordering argument or another characterization of the true optimum. Nonunit service destroys the simple occupancy-age identity and is not covered by the rate classification. A binding global budget above finite local pools requires a relaxation that retains local interaction. Regimes with \(m/N\to0\), \(p\to0\) or \(p\to1\) also require estimates uniform beyond the compact parameter ranges used here. None of these is claimed as a corollary of the homogeneous positive-fraction results.

# References and inspected versions

**[AB]** E.-E. A. A. Aly and N. Bouzar. *Stationary Underdispersed INAR(1) Models Based on the Backward Approach*. REVSTAT–Statistical Journal 23(2):161–187, 2025. DOI: [10.57805/revstat.v23i2.515](https://doi.org/10.57805/revstat.v23i2.515). Inspected: full author manuscript [arXiv:2103.10471v1](https://arxiv.org/abs/2103.10471v1), including the general product construction and binomial-innovation specialization; formal bibliographic metadata verified. Publisher PDF was not available.

**[BLM]** O. Boxma, A. Löpker and M. Mandjes. *On two classes of reflected autoregressive processes*. Journal of Applied Probability 57(2):657–678, 2020. DOI: [10.1017/jpr.2020.6](https://doi.org/10.1017/jpr.2020.6). Inspected: full published version hosted by Eindhoven University of Technology. Its reflected-process framework is related background; its input laws are not asserted to equal the Gaussian law in (42).

**[BU]** S. Banerjee and S. Ulukus. *Preemptive Scheduling for Age of Job Minimization in Task-Specific Machine Networks*. [arXiv:2602.02435v1](https://arxiv.org/abs/2602.02435v1), 2 February 2026. Inspected: full author text, especially the constraint relaxation and Section VIII replication experiment.

**[BZ]** D. B. Brown and J. Zhang. *Fluid Policies, Reoptimization, and Performance Guarantees in Dynamic Resource Allocation*. Operations Research 73(2):1029–1045, 2025; first online 11 December 2023. DOI: [10.1287/opre.2022.0601](https://doi.org/10.1287/opre.2022.0601). Inspected: publisher abstract and metadata, plus the complete 22-page official supplement. The main published PDF was unavailable; the comparison above is limited to the accessible material and does not certify absent theorems in inaccessible text.

**[ET]** M. El-Taha. *A Review of Birth-Death and Other Markovian Discrete-Time Queues*. 2023. DOI: [10.1155/2023/6620393](https://doi.org/10.1155/2023/6620393). Inspected: full publisher text, especially the finite-source queue in Section 7.2. The single-server occupancy chain is classical; no priority is claimed for that chain.

**[FMT]** J. Fu, B. Moran and P. G. Taylor. *A Restless Bandit Model for Resource Allocation, Competition, and Reservation*. Operations Research 70(1):416–431, 2022; first online 12 March 2021. DOI: [10.1287/opre.2020.2066](https://doi.org/10.1287/opre.2020.2066). Inspected: publisher abstract and metadata and complete 78-page author manuscript [arXiv:1804.02100v4](https://arxiv.org/abs/1804.02100v4), 27 March 2020. The author version is not asserted to be pagewise identical to the final publication.

**[GGY-LP]** N. Gast, B. Gaujal and C. Yan. *Linear Program-Based Policies for Restless Bandits: Necessary and Sufficient Conditions for (Exponentially Fast) Asymptotic Optimality*. Mathematics of Operations Research 49(4):2468–2491, 2024. DOI: [10.1287/moor.2022.0101](https://doi.org/10.1287/moor.2022.0101). Inspected: formal metadata and full author manuscript [arXiv:2106.10067v3](https://arxiv.org/abs/2106.10067v3), especially Section 4.2 on rounding.

**[GGY-R]** N. Gast, B. Gaujal and C. Yan. *Reoptimization Nearly Solves Weakly Coupled Markov Decision Processes*. [arXiv:2211.01961v2](https://arxiv.org/abs/2211.01961v2), 6 May 2024. Inspected: full author text, especially Sections 8.4 and 11.2. This citation does not assert a verified final journal placement.

**[GGY-W]** N. Gast, B. Gaujal and C. Yan. *Exponential asymptotic optimality of Whittle index policy*. Queueing Systems 104:107–150, 2023. DOI: [10.1007/s11134-023-09875-x](https://doi.org/10.1007/s11134-023-09875-x). Inspected: publisher metadata and full earlier author manuscript [arXiv:2012.09064v1](https://arxiv.org/abs/2012.09064v1), titled *Exponential Convergence Rate for the Asymptotic Optimality of Whittle Index Policy*. Statements about exact-rate scope and rounding refer to Remark 3.4 and Section 4.4 of that inspected version.

**[HXCW]** Y. Hong, Q. Xie, Y. Chen and W. Wang. *Unichain and Aperiodicity are Sufficient for Asymptotic Optimality of Average-Reward Restless Bandits*. Mathematics of Operations Research, DOI: [10.1287/moor.2024.0678](https://doi.org/10.1287/moor.2024.0678). Inspected: formal metadata and full author text [arXiv:2402.05689v4](https://arxiv.org/abs/2402.05689v4), 30 March 2026. The general result assumes finite state spaces.

**[HXCW-E]** Y. Hong, Q. Xie, Y. Chen and W. Wang. *Achieving Exponential Asymptotic Optimality in Average-Reward Restless Bandits without Global Attractor Assumption*. [arXiv:2405.17882v3](https://arxiv.org/abs/2405.17882v3), 31 October 2026. Inspected: full author text. Its LP-gap and policy-gap distinctions are retained here.

**[LGNS]** C. Lancia, G. Guadagni, S. Ndreca and B. Scoppola. *Asymptotics for the late arrivals problem*. Mathematical Methods of Operations Research 88:475–493, 2018. DOI: [10.1007/s00186-018-0643-3](https://doi.org/10.1007/s00186-018-0643-3). Inspected: publisher full text. Its infinite-product and cohort constructions are background tools rather than new claims of this paper.

The literature comparison is a targeted primary-source assessment of the stated results and inspected versions. It is not an exhaustive priority certification. This is an AI-assisted research manuscript; it has not undergone external peer review, and the written proofs are not accompanied by machine-checked formal proofs.

