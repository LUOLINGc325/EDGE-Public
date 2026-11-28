# Exact Information Frontiers and Strong Converses for Fully Interactive Testing under Joint Privacy and Bit Constraints

Research manuscript • 27 November 2026  
Written mathematical proofs; no external peer review or formal proof verification is claimed.

## Abstract

Consider simple binary testing from independent observations held by separate users. A public protocol may revisit a user after arbitrarily interleaved messages from others, subject to a hard cumulative bit budget for each user. We impose pure local privacy on the entire observed transcript, without requiring a sum of roundwise privacy parameters. On finite or countable input alphabets, the minimum transcript affinity at every order between zero and one equals the product of the optimal single-user affinities under both constraints. The local minima exist, and independent channels attain the global optimum. The proof integrates private randomness and tracks unnormalized history likelihoods together with each user's remaining bits. Finite privacy yields an attained additive maximum for every positive Rényi order, including relative entropy, without a positivity assumption on the input laws. These identities give an exact operational strong-converse power spectrum and an exact Stein threshold; two predetermined local experiments suffice to approach the spectrum to arbitrary accuracy, and suffice exactly for finite local families. An identical private channel also replaces any successful interactive test using at most three times as many samples in the stated small-error regime. A nonnegative dual certificate proves a privacy-only extension to normalized rectangular channels without a causality restriction. Exact three-symbol examples show both the need for two experiments in a strong-converse design and a strict finite-sample Bayes-risk advantage of interaction under finite privacy. Thus the information identities do not assert general equivalence of statistical experiments or identify the unrestricted symmetric Bayes-error exponent.

## 1. Problem, results, and relation to prior work

Distributed testing limits both the number of observations and what each observation holder may reveal. A sequential protocol uses each observation once. A fully interactive protocol can return to an earlier holder after receiving other messages. Such a return uses the same partially disclosed datum; it is not an independent invocation of a fresh channel experiment. Privacy adds a further constraint: exposing the user's random seed to simplify the protocol may destroy the very privacy restriction being analyzed.

The central result, Theorem 8.1, treats the intersection of hard per-user communication and whole-transcript pure privacy. For every fixed affinity order, its optimum over arbitrary finite blackboard protocols is the attained product of the corresponding one-user optima. Theorem 9.1 gives every positive Rényi order and KL at finite privacy, on countable alphabets and even for singular raw input laws. Theorem 10.1 and Corollary 10.5 turn those information identities into an exact strong-converse power exponent and Stein threshold. The underlying exponent transform and two-experiment reduction are inherited from channel-discrimination theory; the new protocol coverage comes from the moment theorem for arbitrary retained-observation revisits.

The communication-only identities and sample comparison appear first in Sections 2–6 and are proved without any privacy assumption. Sections 8–10 enlarge the resource class and give its operational consequences. Section 11 proves a separate privacy-only rectangular-channel extension using a nonnegative dual certificate; this argument has no output-cardinality cap and is not a substitute for the cumulative-bit proof. Section 12 gives exact boundaries: interaction can improve finite-sample Bayes risk under finite privacy, and a central private channel without the local rectangular structure can beat the asserted local information frontier.

### 1.1. Sequential and feedback testing

Kazemi, Pensia, and Jog [KPJ, Theorem 3 and Section 5] compare sequential interaction with identical-channel testing, uniformly in a skewed prior and small target error, and identify the fully interactive blackboard question. We resolve its hard local-bit branch and its intersection with pure local privacy in the precise model below. General convex channel families, expected budgets, and unrestricted global allocation are outside these statements. The constant-three sample comparison uses an elementary refinement of the error–affinity bridge; its constant alone is not the principal contribution.

Tay [Tay12] already proves a finite-sample moment bound for a specified two-message full-feedback architecture and uses further control to identify error exponents. Our moment theorem covers arbitrary interleaving and repeated visits under a total local budget. We do not transfer Tay's architecture-specific tilted-variance argument to this larger class or infer a symmetric Bayes-error exponent merely from affinity tensorization.

Pensia, Jog, and Loh [PJL24] supply the communication-constrained simple-testing baseline and local quantizer analysis. Tsitsiklis [Tsi93] studies likelihood-ratio quantizer structure. Those single-user optimizations remain the local building blocks, not newly solved subproblems. Kazemi and Jog [KJ26] study broadcast information complexity at constant advantage; information cost differs from a per-user worst-case bit bound.

### 1.2. Locally private testing and exact interactive optimality

Pensia, Asadi, Jog, and Loh [PAJL25] analyze noninteractive private-coin simple testing under privacy and communication constraints. Joseph, Mao, Neel, and Roth [JMNR19] already establish matching noninteractive and fully interactive testing rates in their constant-error privacy regime, including broader compound problems. Our claim is therefore not the first absence of a rate advantage from interaction. It is an exact finite-protocol information optimum under the stated simultaneous constraints, together with its arbitrary-revisit operational spectrum.

Kairouz, Oh, and Viswanath [KOV14] prove universal optimality of noninteractive randomized response when each user's input is binary. Their analysis already uses rank-one transcript factors, privacy cones, noncausal relaxation, and linear programming. Our general-alphabet results are objective-specific. They do not establish a universal Blackwell comparison, and the finite-privacy Bayes-risk separation in Section 12 shows why such a claim would be false.

The staircase local-channel method and finite linear program are established in [KOV16]. Ghazi, Nasser, Calmon, and Issa [SPR26] give a sharper exact single-user optimizer for binary testing and discuss interactive extensions as an open direction. Neither staircase representation nor their local optimization algorithm is claimed as new. Duchi and Rogers [DR19] already formulate whole-transcript, potentially noncompositional privacy for arbitrary interaction. We use that privacy scope rather than introducing a different definition.

The technical contribution needed here is a resource-preserving residual envelope. It tracks the local likelihood of an entire history after private randomness has been integrated out, together with the user's remaining bits. Pointwise privacy constraints survive at reachable prefixes. Concatenating residual decompositions respects both the original datum's privacy cone and the finite remaining output budget. This supplies an attained tensorization on countable input alphabets without revealing private coins, assuming fresh data at revisits, or relaxing away the bit limit.

### 1.3. Operational exponents and limits of the conclusions

Han and Kobayashi [HK89] establish the classical strong-converse exponent for a fixed experiment. Hayashi [Hayashi09] optimizes adaptive discrimination of fresh memoryless channel uses and already obtains the strong-converse transform, a support of at most two experiments, and cases where one repeated experiment is insufficient. Section 10 supplies a self-contained transfer argument from the arbitrary-revisit moment identity, including a countable-input privacy instantiation, endpoint cases, and finite-family approximation for infinite channel classes. Its two-experiment phenomenon is an application of that earlier theory.

Bruno, Vandenbroucque, and Esposito [BVE26] derive finite-sample Rényi bounds and apply them to predetermined independent private channels. Our operational result covers arbitrary revisits under the specified joint resources. Its local-KL threshold also identifies the variational threshold posed in their fixed-output private model, after aligning hypothesis conventions. The answer still contains a local optimization; no universally explicit mechanism formula is asserted.

The information optimum depends on the order being optimized. It need not minimize every Bayes risk, optimize every prior, or identify the symmetric Bayes-error exponent of arbitrary protocol sequences. Theorems and examples below keep these distinctions explicit. All comparisons are to the cited technical versions; the manuscript has not undergone external peer review.

### 1.4. Reading guide and notation

All logarithms are natural. The letters $P,Q$ denote the two hypotheses' one-user laws; $T$ is the observable transcript, $R$ the observed public seed, $b_i$ a hard cumulative bit budget, and $\varepsilon_i$ a whole-transcript privacy budget. The affinity order is $0<\lambda<1$; the Rényi order is $\alpha>0$, with order one interpreted as KL divergence. A smaller affinity or a larger Rényi divergence means a larger value of the corresponding information objective, without implying an ordering of every decision risk.

The different alphabet and privacy hypotheses are summarized here to avoid combining results outside their proved scope.

| Result | Local resource restriction | Input laws and alphabets | Exact quantity |
| --- | --- | --- | --- |
| Theorem 3.1 | Hard bits | Finite or countable; arbitrary laws | Minimum fixed-order affinity |
| Theorem 5.1 | Hard bits | Finite; both laws strictly positive | Maximum positive-order Rényi/KL |
| Theorem 8.1 | Hard bits and pure privacy; an infinite privacy budget is allowed | Finite or countable; arbitrary laws | Minimum fixed-order affinity |
| Theorem 9.1 | Hard bits and finite pure privacy | Finite or countable; arbitrary laws | Maximum positive-order Rényi/KL |
| Corollary 10.5 | Identical hard-bit and finite privacy budgets | Finite or countable; arbitrary common laws | Strong-converse power spectrum and Stein threshold |
| Corollary 10.6 | Identical hard-bit budget | Finite; positive common laws | Strong-converse power spectrum and Stein threshold |
| Theorem 11.3 | Pure privacy; no output cap; rectangular channels | Finite; arbitrary laws | Minimum fixed-order affinity |

The proof of the central result can be read directly in Section 8. Section 9 converts its envelope into other information quantities. Section 10 asks an operational question: if a test must make its acceptance probability under $Q$ at most $e^{-nr}$, how quickly must its best acceptance probability under $P$ decay? It proves both a universal bound and attaining product designs. Sections 6 and 12 explain why this result does not identify every finite-sample Bayes risk. The communication-only material in Sections 2–6 is retained with complete proofs.

## 2. Model and elementary facts

### 2.1. Protocols and observations

Fix a positive integer $n$. Sensor $i$ holds one observation in a finite or countable nonempty set $\mathcal X_i$. Under hypothesis $H=1$, the joint law is $\bigotimes_{i=1}^n P_i$; under $H=0$, it is $\bigotimes_{i=1}^n Q_i$. Thus the observations are independent conditional on either hypothesis. Fix integers $b_i\ge0$ and write $B=\sum_i b_i$.

A deterministic admissible protocol is a binary decision tree. Each internal node specifies a sensor $i$ and a binary function of that sensor's observation. These choices may depend on the complete preceding transcript. On every path, sensor $i$ appears at most $b_i$ times. Each leaf is a public stopping point. The communicated transcript is the root-to-leaf bit string. Sender identities, queries, and stopping are determined by the public history, so they reveal no additional private information. The tree has depth at most $B$.

This model permits arbitrary numbers of visits within the stated budgets, adaptive sender order, unequal numbers of bits on different paths, and early stopping. An equivalent variable-length message description must charge all information-bearing delimiters. Input-dependent timing, uncharged silence, and a private choice of the next sender are not extra free channels in this model. Public messages that are deterministic functions of the transcript can be removed without changing the experiment.

A randomized admissible protocol additionally uses public and private random seeds independent of the observations and hypothesis. Its budgets hold on every input and admissible seed execution. Conditional on all seeds, it is a deterministic tree of the kind just defined. Public seeds are part of the observable transcript; private seeds are not. Presampling all randomness covers adaptive use of random bits. The scheduler's choice is determined by the public history and public seeds; private seeds affect the prescribed sender's answer, not an uncharged choice of sender. No agent or fusion centre has an additional private data source.

### 2.2. Affinity and finite-output quantization

For $0<\lambda<1$ and probability laws on a countable set, define

$$
\mathcal B_\lambda(P,Q)=\sum_x P(x)^\lambda Q(x)^{1-\lambda}.
\tag{2.1}
$$

Every positive power of zero is zero. For a transcript with a nondiscrete public seed, use the same integral with densities relative to the sum of its two laws. The value lies in $[0,1]$.

For a positive integer $D$, define the optimal local affinity

$$
a_\lambda(P,Q;D)=
\inf_{q:\mathcal X\to[D]}
\sum_{j=1}^D P(q^{-1}(j))^\lambda Q(q^{-1}(j))^{1-\lambda}.
\tag{2.2}
$$

Empty output cells are allowed. A deterministic $D$-output quantizer is simply such a map $q$.

**Lemma 2.1 (coarsening, mixing, and products).** Affinity increases under a measurable coarsening or stochastic channel, is jointly concave in its two laws, and satisfies

$$
\mathcal B_\lambda\!\left(\bigotimes_i R_i,\bigotimes_i S_i\right)
=\prod_i\mathcal B_\lambda(R_i,S_i).
\tag{2.3}
$$

*Proof.* For nonnegative families $(r_x),(s_x)$, Hölder gives
$\sum_x r_x^\lambda s_x^{1-\lambda}\le(\sum_x r_x)^\lambda(\sum_x s_x)^{1-\lambda}$.
Apply this separately to the cells of a coarsening. For a stochastic channel, apply it to $r_x=P(x)K(y\mid x)$ and $s_x=Q(x)K(y\mid x)$ for each $y$, then sum over $y$. The same inequality, with integration over a mixing seed, gives joint concavity. Product factorization follows by distributing the nonnegative sums; Tonelli justifies countable sums. The integral versions follow from the integral form of Hölder. $\square$

**Lemma 2.2 (attainment and deterministic quantizers).** On a finite or countable alphabet, the infimum in (2.2) is attained. Allowing randomized channels with $D$ outputs does not change its value. Both assertions also hold for finite subprobability masses restricted to a subset of the alphabet.

*Proof.* Enumerate the alphabet. From any sequence of maps to the finite set $[D]$, successive extraction yields a subsequence eventually constant at each fixed input point. Call its coordinatewise limit $q$. For each output $j$, the difference between its output masses is bounded by the mass of the tail once the quantizers agree on a sufficiently long finite prefix. The tail bound is uniform over all quantizers and tends to zero for both measures. Thus all $D$ pairs of output masses converge. The objective is a finite sum of functions $(u,v)\mapsto u^\lambda v^{1-\lambda}$ continuous on the closed nonnegative quadrant. A minimizing sequence therefore has a minimizing limit.

For a stochastic channel $K$, take a uniform seed $U$ and let $q_U(x)$ be the inverse-CDF output of $K(\cdot\mid x)$. This uses the same analytical seed for all input points, but it represents exactly the prescribed channel at each individual input. Joint concavity gives

$$
\mathcal B_\lambda(KP,KQ)
\ge\int_0^1\mathcal B_\lambda((q_u)_\#P,(q_u)_\#Q)\,du
\ge a_\lambda(P,Q;D).
\tag{2.4}
$$

Deterministic channels are included among stochastic ones, so the two infima coincide. Restricting the masses to a subset changes none of the tail or continuity arguments. $\square$

## 3. Exact affinity of arbitrary blackboard protocols

**Theorem 3.1 (exact affinity tensorization).** In the model of Section 2, let $P_\Pi,Q_\Pi$ be the observable transcript laws of an admissible protocol. For every $0<\lambda<1$,

$$
\mathcal B_\lambda(P_\Pi,Q_\Pi)
\ge \prod_{i=1}^n a_\lambda(P_i,Q_i;2^{b_i}).
\tag{3.1}
$$

The lower bound is attained by a noninteractive protocol: sensor $i$ independently applies an optimal deterministic quantizer with at most $2^{b_i}$ outputs. Consequently,

$$
\min_{\Pi\text{ admissible}}\mathcal B_\lambda(P_\Pi,Q_\Pi)
=\prod_{i=1}^n a_\lambda(P_i,Q_i;2^{b_i}).
\tag{3.2}
$$

The optimizing quantizers may depend on $\lambda$. The theorem does not provide one quantizer simultaneously optimizing every order.

### 3.1. The remaining-budget envelope

For $S\subseteq\mathcal X_i$ and integer $k\ge0$, put

$$
V_i(S,k)=\min_{S=A_1\sqcup\cdots\sqcup A_{2^k}}
\sum_{j=1}^{2^k}P_i(A_j)^\lambda Q_i(A_j)^{1-\lambda}.
\tag{3.3}
$$

The measures in (3.3) are **not normalized on $S$**. Empty cells are permitted. Lemma 2.2 supplies attainment, although the lower-bound proof could use infima and near-minimizers.

**Lemma 3.2 (local splitting).** For all $S$ and $k$,

$$
0\le V_i(S,k)\le P_i(S)^\lambda Q_i(S)^{1-\lambda},
\qquad V_i(S,0)=P_i(S)^\lambda Q_i(S)^{1-\lambda}.
\tag{3.4}
$$

The value is nonincreasing in $k$. If $k\ge1$ and $S=A\sqcup C$, then

$$
V_i(S,k)\le V_i(A,k-1)+V_i(C,k-1).
\tag{3.5}
$$

In fact, minimizing the right side of (3.5) over all such binary splits gives equality.

*Proof.* The one-cell partition proves the upper bound; nonnegativity and the $k=0$ identity follow from the definition. Padding by empty cells proves monotonicity. Join optimal partitions of $A$ and $C$, each with at most $2^{k-1}$ cells. Their union has at most $2^k$ cells and proves (3.5). Conversely, split any minimizing $2^k$-cell partition into two groups of at most $2^{k-1}$ cells and let $A,C$ be their unions. Optimizing within each group cannot increase the sum. Combine this with (3.5) to obtain equality of the minima. $\square$

### 3.2. Rectangles and a product potential

**Lemma 3.3 (rectangle representation).** At each node $t$ of a deterministic admissible tree, the inputs producing its history form a Cartesian product $\prod_i S_i(t)$. If the next sender is $j$, its two children replace only $S_j(t)$ by a disjoint split $S_j(t0),S_j(t1)$.

*Proof.* At the root take $S_i=\mathcal X_i$. At a node, the sender and its binary query are already fixed by the preceding history. Conditioning on the next answer therefore intersects only the sender's current set with the corresponding inverse image. This is the inductive assertion. The leaves partition the entire input product, including any unreachable empty rectangles. $\square$

Let $k_i(t)$ be sensor $i$'s unspent bit budget at node $t$, and define

$$
\Phi(t)=\prod_i V_i(S_i(t),k_i(t)).
\tag{3.6}
$$

For an internal node with sender $j$, all other factors are unchanged. That sender's budget drops by one on each branch, so (3.5) gives

$$
\Phi(t0)+\Phi(t1)\ge\Phi(t).
\tag{3.7}
$$

At a terminal node the conditional-independence assumption and Lemma 3.3 give

$$
P_\Pi(t)^\lambda Q_\Pi(t)^{1-\lambda}
=\prod_i P_i(S_i(t))^\lambda Q_i(S_i(t))^{1-\lambda}
\ge\Phi(t).
\tag{3.8}
$$

The last inequality covers early stopping with unused bits.

*Proof of Theorem 3.1 for deterministic protocols.* Sum (3.8) over the leaves and telescope (3.7) upward along the finite tree. The result is
$\mathcal B_\lambda(P_\Pi,Q_\Pi)\ge\Phi(\varnothing)=\prod_i a_\lambda(P_i,Q_i;2^{b_i})$.
Zero-mass sets cause no difficulty because every factor is finite and nonnegative.

To attain equality, take the local minimizers provided by Lemma 2.2. Encode each of their output labels with exactly $b_i$ bits, padding unused labels if needed, and transmit them in a fixed order. The transcript identifies the whole output tuple. Independence and (2.3) give the product in (3.2). A sensor with $b_i=0$ has a constant quantizer and contributes one. $\square$

### 3.3. Randomness and equality certificates

*Randomized protocols.* Conditional on a fixed public seed, average over all private seeds. For each full seed realization the deterministic lower bound holds with the same right side. Joint concavity under marginalization of the hidden seed implies that the actual conditional transcript affinity is no smaller than the average of these deterministic affinities. Finally integrate over the public seed, which has the same distribution under the two hypotheses and is observed. This proves (3.1). Deterministic independent protocols already attain the bound. The argument does not assume that the sender's observation remains unconditioned on a return visit. $\square$

**Proposition 3.4 (exact nonnegative slack and equality).** For a fixed deterministic protocol, let $I$ and $L$ be its internal nodes and leaves. Define

$$
\sigma_t=\Phi(t0)+\Phi(t1)-\Phi(t)\quad(t\in I),
\qquad
\tau_t=P_\Pi(t)^\lambda Q_\Pi(t)^{1-\lambda}-\Phi(t)\quad(t\in L).
\tag{3.9}
$$

Then all these numbers are nonnegative and

$$
\mathcal B_\lambda(P_\Pi,Q_\Pi)
-\prod_i a_\lambda(P_i,Q_i;2^{b_i})
=\sum_{t\in I}\sigma_t+\sum_{t\in L}\tau_t.
\tag{3.10}
$$

Thus equality holds exactly when every listed slack is zero.

*Proof.* In the finite sum of child potentials minus parent potentials, every nonroot internal potential cancels. The surviving terms are $\sum_{t\in L}\Phi(t)-\Phi(\varnothing)$. Add the leaf slacks. Nonnegativity follows from (3.7)--(3.8); a finite sum of nonnegative terms vanishes exactly when each vanishes. $\square$

This is a certificate for a given protocol, not a claim that every optimal protocol must be noninteractive. In particular, zero factors can make a splitting slack vanish without requiring the corresponding local split to be uniquely optimal.

## 4. Finite-sample consequences for binary testing

Now take $P_i=P$, $Q_i=Q$, and $b_i=b$. Under prior $\Pr(H=1)=\pi\le1/2$, the Bayes error of a decision event $E$ is

$$
\pi P_\Pi(E^c)+(1-\pi)Q_\Pi(E).
\tag{4.1}
$$

Write $n_{\rm bb}$ for the least number of sensors for which an admissible blackboard protocol achieves error at most $\delta$. Write $n_{\rm id}^{\rm det}$ for the corresponding minimum when one deterministic $2^b$-output quantizer is applied identically and independently to every observation, followed by an optimal server decision. If identical stochastic channels are permitted, denote that minimum by $n_{\rm id}^{\rm rand}$. A minimum is $+\infty$ when no finite sample size is feasible. These are existence-based integer minima, not unattained risk infima.

### 4.1. A balanced error-affinity inequality

For $0<\delta<\pi$, put $r=\delta/\pi$, $q=1-\pi$, and

$$
\lambda=\frac{\log(q/\delta)}{\log(q/\delta)+\log(\pi/\delta)},
\qquad t=r^\lambda,
\qquad c=\pi^\lambda q^{1-\lambda}.
\tag{4.2}
$$

Then $1/2\le\lambda<1$ and

$$
t=(\delta/q)^{1-\lambda},\qquad ct^2=\delta.
\tag{4.3}
$$

This balancing choice is the one in [KPJ]. The following refinement retains the joint budget of the two kinds of error.

**Lemma 4.1 (weighted error bound).** If a pair of transcript laws $R,S$ admits a test with Bayes error at most $\delta$, then

$$
\mathcal B_\lambda(R,S)\le(2\delta/\pi)^\lambda.
\tag{4.4}
$$

*Proof.* Use an optimal deterministic decision event $E$, and let $\alpha=S(E)$, $\beta=R(E^c)$. Hölder on $E$ and $E^c$ gives

$$
\mathcal B_\lambda(R,S)
\le(1-\beta)^\lambda\alpha^{1-\lambda}
+\beta^\lambda(1-\alpha)^{1-\lambda}
\le\alpha^{1-\lambda}+\beta^\lambda.
\tag{4.5}
$$

Set $u=\pi\beta/\delta$ and $v=q\alpha/\delta$. The error constraint gives $u+v\le1$, and (4.3) turns the last expression into $t(u^\lambda+v^{1-\lambda})$. We claim

$$
u^\lambda+v^{1-\lambda}\le2^\lambda
\quad\text{when }u,v\ge0,\ u+v\le1,\ 1/2\le\lambda<1.
\tag{4.6}
$$

At $\lambda=1/2$, Cauchy--Schwarz proves the claim. Otherwise put $\theta=2(1-\lambda)\in(0,1)$. The two-term Hölder inequality yields

$$
\begin{aligned}
u^\lambda+v^{1-\lambda}
&=(\sqrt u)^\theta u^{1-\theta}+(\sqrt v)^\theta 1^{1-\theta}\\
&\le(\sqrt u+\sqrt v)^\theta(u+1)^{1-\theta}\\
&\le(\sqrt2)^\theta 2^{1-\theta}=2^\lambda.
\end{aligned}
\tag{4.7}
$$

All exponents in this nonendpoint argument are positive, so zero values of $u$ or $v$ are included without a $0^0$ convention. Multiplication by $t=r^\lambda$ proves (4.4). $\square$

### 4.2. A universal sample comparison

**Theorem 4.2 (full-interaction sample comparison).** For finite or countable $\mathcal X$, integer $b\ge1$, $0<\pi\le1/2$, and $0<\delta<\pi/2$, every successful blackboard protocol on $n$ observations has an identical deterministic-quantizer replacement on at most

$$
m=\left\lceil\kappa(r)n\right\rceil,
\qquad
\kappa(r)=\frac{2\log(1/r)}{\log(1/(2r))},
\qquad r=\delta/\pi,
\tag{4.8}
$$

fresh observations. In particular, for $0<\delta\le\pi/16$,

$$
n_{\rm bb}\le n_{\rm id}^{\rm rand}\le n_{\rm id}^{\rm det}
\le\left\lceil\frac83 n_{\rm bb}\right\rceil
\le3n_{\rm bb}.
\tag{4.9}
$$

*Proof.* Fix a successful protocol on $n$ sensors. Zero sensors have error $\pi>\delta$, so $n\ge1$. Let $a=a_\lambda(P,Q;2^b)$ with $\lambda$ from (4.2). Theorem 3.1 and Lemma 4.1 imply

$$
a^n\le(2r)^\lambda.
\tag{4.10}
$$

Take an attaining local quantizer from Lemma 2.2. For its repeated output laws $U,V$, the termwise inequality $\min\{s,t\}\le s^\lambda t^{1-\lambda}$ gives the familiar Chernoff upper bound

$$
e_\pi(U^{\otimes m},V^{\otimes m})\le c a^m.
\tag{4.11}
$$

If $a=0$, one observation already succeeds. Otherwise (4.10) rules out $a=1$, since $2r<1$. The choice (4.8) satisfies
$\lambda m\log(1/(2r))/n\ge2\lambda\log(1/r)$.
Consequently (4.10)--(4.11) give $ca^m\le c r^{2\lambda}=\delta$.

Every identical stochastic scheme is a legal randomized blackboard protocol, and deterministic identical schemes are a subclass of stochastic ones. This proves the first two inequalities in (4.9). For $r\le1/16$, direct division gives $\kappa(r)\le8/3$. Finally $\lceil8n/3\rceil\le3n$ for every positive integer $n$. Apply the result to the existence-minimizing $n_{\rm bb}$. If it is infinite, admissible-class inclusion forces both other complexities to be infinite as well. $\square$

**Corollary 4.3 (threefold replacement without attainment).** Under the assumptions of Theorem 4.2 with $0<\delta\le\pi/16$, the threefold conclusion also follows from the affinity lower bound alone, if the local optimum is only an infimum over implementable quantizers.

*Proof.* Equation (4.10) gives

$$
ca^{3n}\le c(2r)^{3\lambda}
=\delta(8r)^\lambda
\le\delta\,2^{-\lambda}<\delta.
\tag{4.12}
$$

The strict margin permits a sufficiently close local near-minimizer. If $a=0$, choose an appropriately small positive affinity; if $a=1$, no successful finite protocol could have satisfied (4.10). $\square$

**Corollary 4.4 (a single local quantity bounds both complexities).** If $0< a_\lambda(P,Q;2^b)<1$ and $0<\delta<\pi/2$, then

$$
\left\lceil\frac{\lambda\log(\pi/(2\delta))}{\log(1/a_\lambda)}\right\rceil
\le n_{\rm bb}\le n_{\rm id}^{\rm det}
\le\left\lceil\frac{2\lambda\log(\pi/\delta)}{\log(1/a_\lambda)}\right\rceil.
\tag{4.13}
$$

*Proof.* Take logarithms in (4.10) for the lower bound. For the upper bound, insert the displayed integer into (4.11) and use (4.3). $\square$

The coefficient $\kappa(r)$ tends to two as $r\downarrow0$. This is a statement about an upper-bound coefficient, not about the actual optimal efficiency ratio or the necessity of the constant two. The ceiling in (4.8) cannot be discarded. With a fixed positive $n$, that displayed integer is eventually $2n+1$.

### 4.3. Degenerate cases

If $P=Q$, every transcript has identical laws under the two hypotheses and no error below $\pi$ is possible. If $b=0$, the same conclusion holds because no input-dependent communication is allowed. All three complexities are then infinite.

If $P$ and $Q$ are mutually singular and $b\ge1$, a one-bit support-membership quantizer gives zero error, and all three complexities equal one. Conversely, zero optimal local affinity implies singularity by Lemma 2.1 and the definition (2.1).

If $P\ne Q$, there is an event $A$ with $P(A)\ne Q(A)$. Its binary quantizer has affinity strictly below one, by the strict equality condition in Hölder for distinct Bernoulli laws. Repetition therefore gives finite sample complexity. If the original laws are not singular, their affinity is positive; data processing makes every quantized affinity at least this positive number. Thus the logarithms in (4.13) are used only in the nondegenerate case.

## 5. Other exact information identities

These consequences express the reusable scope of the same tree argument; they are not separate claims of solving the local quantization problem.

### 5.1. Rényi divergence

For this subsection assume each $\mathcal X_i$ is finite and $P_i,Q_i$ are strictly positive at every input point. Let $D_\alpha$ be Rényi divergence for $\alpha>0$, $\alpha\ne1$, and let $D_1$ be relative entropy.

**Theorem 5.1 (optimal Rényi information).** For every $\alpha>0$, including $\alpha=1$ by continuity,

$$
\sup_{\Pi\text{ admissible}}D_\alpha(P_\Pi\Vert Q_\Pi)
=\sum_i\max_{q_i:\mathcal X_i\to[2^{b_i}]}
D_\alpha((q_i)_\#P_i\Vert(q_i)_\#Q_i).
\tag{5.1}
$$

*Proof.* For $0<\alpha<1$, the factor $1/(\alpha-1)$ reverses inequalities after taking logarithms in Theorem 3.1. The product becomes the sum in (5.1).

For $\alpha>1$, define instead

$$
U_i(S,k)=\max_{S=\bigsqcup_{j=1}^{2^k} A_j}
\sum_j P_i(A_j)^\alpha Q_i(A_j)^{1-\alpha},
\tag{5.2}
$$

where an empty cell contributes zero. Positivity on a finite alphabet makes every nonempty cell have positive $Q_i$ mass, so all values are finite. The same partition concatenation now gives
$U_i(S,k)\ge U_i(A,k-1)+U_i(S\setminus A,k-1)$,
and the one-cell partition gives $U_i(S,k)\ge P_i(S)^\alpha Q_i(S)^{1-\alpha}$.
The product potential therefore has child sum at most its parent, and each terminal moment is at most its terminal potential. Telescoping gives an upper bound by the product of the local maxima. The function $(p,q)\mapsto p^\alpha q^{1-\alpha}$ is convex for $q>0$ (the perspective of $x^\alpha$), so marginalizing a private random seed cannot increase the moment beyond the mean of the deterministic moments. Conditioning on public seeds completes the randomized case. Independent maximizing quantizers attain the product. Taking the logarithm and dividing by $\alpha-1$ proves (5.1).

For $\alpha=1$, there are only finitely many deterministic trees of depth at most $B$ on the fixed finite alphabets: at a node there are finitely many sender choices and binary functions. The deterministic maximum therefore commutes with the limit $\alpha\to1$. The same is true of each local maximum. Relative entropy is jointly convex, so randomization cannot exceed the deterministic maximum. This proves the $\alpha=1$ assertion. $\square$

The strict positivity restriction in this theorem avoids any interchange involving unbounded likelihood ratios. The affinity theorem itself has no such restriction. Equation (5.1) optimizes separately at each order; it is not Blackwell equivalence of the two families of experiments.

### 5.2. Chernoff information

Define $C(R,S)=\sup_{0<\lambda<1}[-\log\mathcal B_\lambda(R,S)]$, with $-\log0=+\infty$.

**Corollary 5.2 (optimal transcript Chernoff information).** Under the full assumptions of Theorem 3.1,

$$
\sup_{\Pi\text{ admissible}}C(P_\Pi,Q_\Pi)
=\sup_{0<\lambda<1}\sum_i[-\log a_\lambda(P_i,Q_i;2^{b_i})].
\tag{5.3}
$$

In the identical setting this equals
$n\sup_q C(q_\#P,q_\#Q)$, where $q$ has at most $2^b$ outputs.

*Proof.* Theorem 3.1 evaluates the supremum of $-\log\mathcal B_\lambda$ over protocols at every fixed $\lambda$. Suprema over the product of two index sets may be interchanged. In the identical case, the same interchange applies to $q$ and $\lambda$. $\square$

Equation (5.3) evaluates a divergence functional of finite transcript experiments. It does not identify the exact Bayes-risk exponent of every sequence of adaptive protocols. Establishing such an identification would require an additional operational argument.

## 6. Interaction can still improve a fixed-sample Bayes risk

**Proposition 6.1 (an exact strict improvement).** Take two independent sensors with alphabet $\{1,2,3\}$, one bit each, equal prior, and

$$
P=(1,3,6)/10,\qquad Q=(3,4,3)/10.
\tag{6.1}
$$

The smallest Bayes error among all noninteractive protocols, allowing different sensor quantizers and all public or private randomness, is $67/200$. A legal adaptive protocol has error $64/200=8/25$.

*Proof.* Up to output relabeling, every nonconstant deterministic binary quantizer on three points is one of the singleton partitions
$A=\{1\}\mid\{2,3\}$, $B=\{2\}\mid\{1,3\}$, and $C=\{3\}\mid\{1,2\}$.
For quantizers $q_1,q_2$, calculate their risk by

$$
\frac12\sum_{y_1,y_2}
\min\{P(q_1^{-1}(y_1))P(q_2^{-1}(y_2)),
Q(q_1^{-1}(y_1))Q(q_2^{-1}(y_2))\}.
\tag{6.2}
$$

In units of $1/200$, the nine values are

| First sensor / second sensor | $A$ | $B$ | $C$ |
|---|---:|---:|---:|
| $A$ | 68 | 79 | 67 |
| $B$ | 79 | 87 | 70 |
| $C$ | 67 | 70 | 67 |

If one sensor is constant, the best risk is $70/200$; if both are constant, it is $100/200$. These values exhaust deterministic noninteractive protocols. For a randomized one, reveal all its coins to the decoder. Conditional on the coins, its risk is bounded below by the deterministic optimum; hiding coins can only worsen optimal risk. Therefore $67/200$ is also the randomized optimum.

For the adaptive construction, ask sensor 1 whether $X_1\in\{1,2\}$. If yes, ask sensor 2 whether $X_2\in\{1,2\}$. If no, ask sensor 2 whether $X_2=1$. The four leaf likelihood masses, in units of $1/100$, are

| Leaf | $P^{\otimes2}$ mass | $Q^{\otimes2}$ mass | Risk contribution in $1/200$ |
|---|---:|---:|---:|
| yes, yes | 16 | 49 | 16 |
| yes, no | 24 | 21 | 21 |
| no, yes | 6 | 9 | 6 |
| no, no | 54 | 21 | 21 |

Summing the last column gives $64/200$. $\square$

The example does not assert optimality among all adaptive protocols. It suffices to prove strict finite-risk improvement and prevents an overinterpretation of Theorems 3.1 and 4.2. Its risk level is outside the small-error regime of (4.9), which is not needed for this logical distinction.

## 7. Verification and boundaries of the communication-only results

The mathematical proofs above are independent of the computations. The accompanying exact-arithmetic program recomputes Proposition 6.1, including all binary maps and both sensors' different choices. A separately written finite dynamic program directly minimizes leaf affinity over sender choices, local binary splits, and early stopping; it agrees with the product formula on the recorded test instances. Its floating-point checks are diagnostics, not a proof for untested alphabets or all parameters.

Conditional independence is essential to the rectangle-mass factorization. For example, let the two-sensor law under one hypothesis be uniform on $\{(0,0),(1,1)\}$ and under the other be uniform on $\{(0,1),(1,0)\}$. Each single-sensor marginal is the same under both hypotheses, yet transmitting both bits distinguishes the two laws perfectly. Applying (3.1) with the identical marginals would give a false bound; the product-hypothesis assumption excludes this example.

The proofs in Sections 2–6 use a separate hard bit budget for every sensor. Expected budgets, unrestricted global budget allocation, noisy interactive communication links, additional private side information, composite hypotheses, and general constraint sets without a partition-concatenation property are not covered. A fixed $b$-bit message has $2^b$ possible labels; an arbitrary non-power-of-two label budget is not silently substituted for this pathwise bit model. The same observations cannot be reused as independent fresh samples in the replacement argument.

The factor three is a proved upper bound, not an optimality claim. Exact finite-sample Bayes-risk equivalence is false by Proposition 6.1. A single local quantizer need not optimize all priors, errors, or Rényi orders. The joint privacy extensions begin in Section 8. The communication-only statements above keep their original scope and proofs.

## 8. Exact tensorization with joint transcript privacy and communication

The preceding sections concern communication alone. We now impose pure local privacy on the **whole observable interaction** while retaining the same cumulative bit limits. This extension does not reveal users' private coins and does not assume additive composition of roundwise privacy parameters.

### 8.1. Privacy of the complete experiment

Keep the independent observation model of Section 2, including finite or countable nonempty raw alphabets, a fixed finite number of users, a public binary tree, and nonnegative integer budgets $b_i$. Each user has its own private random seed. The observed public random seed $R$ and all private seeds are mutually independent and are independent of the data and hypothesis. More generally, it suffices that, conditional on $R$, the private seeds are independent of one another and of the data and hypothesis. Repeated use of a user's own seed is allowed. Hidden common randomness shared between users and a private observation at the fusion center are excluded. Scheduling, stopping, and all queries are determined by the public history and $R$.

Let $T$ be the complete observable transcript, including $R$. For $\varepsilon_i\in[0,\infty)$, require that for every pair of input tuples $x,x'$ differing only in coordinate $i$ and every measurable transcript event $A$,

$$
 \Pr(T\in A\mid x)\le e^{\varepsilon_i}\Pr(T\in A\mid x').
 \tag{8.1}
$$

The requirement is imposed on all input tuples, not just on a set of full probability under one hypothesis. Setting $\varepsilon_i=\infty$ means that (8.1) is omitted for that user. For finite $\varepsilon_i$, (8.1) protects the user's datum even when the other inputs are fixed. It does not require a decomposition $\sum_t\varepsilon_{i,t}\le\varepsilon_i$. Thus noncompositional local protocols are included, provided their final transcript satisfies (8.1).

For $D\ge1$, let $\mathcal K_{\varepsilon,D}(\mathcal X)$ consist of stochastic channels $K:\mathcal X\to[D]$ satisfying

$$
 K(y\mid x)\le e^{\varepsilon}K(y\mid x')
 \quad(x,x'\in\mathcal X, y\in[D]),
 \tag{8.2}
$$

with the inequalities omitted at $\varepsilon=\infty$. Empty output labels are permitted. For $0<\lambda<1$, write

$$
 a_\lambda(P,Q;\varepsilon,D)
 =\min_{K\in\mathcal K_{\varepsilon,D}}
       \mathcal B_\lambda(PK,QK).
 \tag{8.3}
$$

Here $PK(y)=\sum_xP(x)K(y\mid x)$. Existence of the minimum is proved below. At $\varepsilon=\infty$, joint concavity and the inverse-CDF representation in Lemma 2.2 show that (8.3) equals the deterministic-quantizer optimum (2.2).

**Theorem 8.1 (joint privacy and cumulative-bit identity).** For every $0<\lambda<1$, every finite or countable choice of raw alphabets, arbitrary probability laws $P_i,Q_i$, budgets $b_i\ge0$, and $\varepsilon_i\in[0,\infty]$, the protocols specified above satisfy

$$
 \min_\Pi\mathcal B_\lambda(P_T,Q_T)
 =\prod_{i=1}^n
       a_\lambda(P_i,Q_i;\varepsilon_i,2^{b_i}).
 \tag{8.4}
$$

Independent single-user channels attaining the local minima attain the equality. Each sends its output with exactly $b_i$ bits in a fixed order. Thus (8.4) is an exact finite-sample statement, including heterogeneous laws and resources, arbitrary interleaving and revisits, early stopping, zero input masses, and public and independent private randomness.

The information objective is essential: an optimal channel may depend on $\lambda$, and (8.4) is not a Blackwell-equivalence assertion. Section 12 gives a strict Bayes-risk improvement satisfying nontrivial finite privacy and a one-bit budget.

### 8.2. Factorization after integrating private randomness

**Lemma 8.2 (local history likelihoods).** Fix a public seed. At a public history $h$, there are functions $\ell_i^h:\mathcal X_i\to[0,1]$ such that

$$
 \Pr(h\text{ is reached}\mid x,R)=\prod_i\ell_i^h(x_i).
 \tag{8.5}
$$

If user $j$ speaks at $h$, then

$$
 \ell_j^{h0}+\ell_j^{h1}=\ell_j^h,
 \qquad \ell_i^{h0}=\ell_i^{h1}=\ell_i^h\quad(i\ne j).
 \tag{8.6}
$$

At every history reachable for some input tuple, $\ell_i^h$ satisfies the inequalities of (8.2) with the user's full $\varepsilon_i$.

*Proof.* Presample all private seeds. For fixed $h$, its prescribed public queries and answers determine, separately for each user $i$, the set of private seeds consistent with that user's answers when its datum is $x_i$. Define $\ell_i^h(x_i)$ as the probability of this consistency event under user $i$'s seed law. Independence of private seeds proves (8.5). At the next node, the current sender's consistency event partitions into the two possible answers, proving (8.6). This construction integrates private randomness; it never conditions on a revealed private seed.

The event of reaching $h$ is a measurable function of the full transcript. Hence (8.1) applies to it. For a reachable history, choose the other input coordinates so that $\prod_{j\ne i}\ell_j^h(x_j)>0$. Substitute (8.5) into the two prefix probabilities and cancel this factor. This gives the required pointwise inequality for $\ell_i^h$. Globally unreachable histories can be deleted; alternatively their potential is defined as zero. No statement about an unused factor at such a history is needed.

For a nondiscrete public seed, apply (8.1) to events of the form $\{R\in A,\ h\text{ is reached}\}$ for arbitrary measurable $A$. The conditional inequality follows outside a seed-null set. There are countably many input comparisons, and only finitely many possible bit strings of length at most $B=\sum_i b_i$. Intersect these full-measure sets. On the resulting single full-measure set of public seeds all required comparisons hold simultaneously. Missing nodes in a seed-dependent tree are treated as zero. This proves the conditional assertions needed below. $\square$

Revealing a private seed would generally turn a private randomized mechanism into a nonprivate deterministic one. The conditioning argument in Section 3.3, which is valid for communication alone, is therefore deliberately not used in this proof.

### 8.3. A residual envelope of privacy columns

For $E_i=e^{\varepsilon_i}<\infty$, define the cone

$$
 \mathcal C_i=\{\ell\ge0:\ell(x)\le E_i\ell(x')
                            \text{ for all }x,x'\}.
 \tag{8.7}
$$

At $\varepsilon_i=\infty$, take the entire cone of nonnegative functions. For $\ell\in\mathcal C_i$ with $0\le\ell\le1$ and integer $k\ge0$, set

$$
 V_i(\ell,k)=
 \min_{\substack{\ell=\sum_{z=1}^{2^k}\ell_z\\\ell_z\in\mathcal C_i}}
       \sum_{z=1}^{2^k}(P_i\ell_z)^\lambda(Q_i\ell_z)^{1-\lambda},
 \qquad P_i\ell_z=\sum_xP_i(x)\ell_z(x).
 \tag{8.8}
$$

The measures are unnormalized, and the cone is imposed relative to the original datum. A prefix is not replaced by a newly sampled observation, and its residual privacy constraint is not replaced by a guessed remaining scalar privacy budget.

**Lemma 8.3 (compactness and concatenation).** The minimum in (8.8) exists. Moreover,

$$
 0\le V_i(\ell,k)\le(P_i\ell)^\lambda(Q_i\ell)^{1-\lambda},
 \qquad V_i(\ell,0)=(P_i\ell)^\lambda(Q_i\ell)^{1-\lambda}.
 \tag{8.9}
$$

If $k\ge1$ and $\ell=\ell_0+\ell_1$ with $\ell_0,\ell_1\in\mathcal C_i$, then

$$
 V_i(\ell,k)\le V_i(\ell_0,k-1)+V_i(\ell_1,k-1).
 \tag{8.10}
$$

*Proof.* The decomposition $(\ell,0,\ldots,0)$ is feasible and proves (8.9). Every feasible column lies pointwise between zero and $\ell$. Enumerate the raw alphabet and the finite set of output labels. Diagonal extraction from the compact coordinate intervals gives a pointwise-convergent subsequence of any minimizing sequence. The finite sum constraint and every cone inequality pass to the limit. Dominated convergence against $P_i$ and $Q_i$ makes all output masses converge, and $(u,v)\mapsto u^\lambda v^{1-\lambda}$ is continuous on the closed nonnegative quadrant. Thus the limiting decomposition attains the minimum, including on countably infinite alphabets. Concatenate minimizing decompositions of $\ell_0$ and $\ell_1$, each with at most $2^{k-1}$ columns. Their union is feasible in (8.8), giving (8.10). $\square$

*Proof of Theorem 8.1.* For a good public seed as in Lemma 8.2, let $k_i(h)$ be user $i$'s remaining bit budget and put

$$
 \Phi(h)=\prod_i V_i(\ell_i^h,k_i(h)).
 \tag{8.11}
$$

At a nonterminal reachable node only its sender's column splits and only that sender's budget drops by one. Equations (8.6) and (8.10) give $\Phi(h0)+\Phi(h1)\ge\Phi(h)$. At a terminal history $t$, independence under each hypothesis and (8.5) give

$$
 P_T(t\mid R)^\lambda Q_T(t\mid R)^{1-\lambda}
 =\prod_i(P_i\ell_i^t)^\lambda(Q_i\ell_i^t)^{1-\lambda}
 \ge\Phi(t).
 \tag{8.12}
$$

Sum over leaves and telescope on the finite tree. Since $\ell_i^{\varnothing}=1$, the root value is $\prod_i a_\lambda(P_i,Q_i;\varepsilon_i,2^{b_i})$. This proves the lower bound conditionally on $R$. Because the public seed is observed and has the same distribution under both hypotheses, full affinity is the integral of conditional affinities; integrate the lower bound.

Finally choose one attaining local channel per user. Fixed-length encoding of its at most $2^{b_i}$ outputs obeys the bit bound. The whole transcript is private for user $i$ because changing only $x_i$ changes only that user's channel factor. Product affinity gives equality. $\square$

**Proposition 8.4 (general closed column cones).** The same theorem and proof apply with any pointwise closed cone $\mathcal C_i$ of nonnegative functions that contains the constant one and is closed under addition and nonnegative scaling, provided each terminal local column belongs to $\mathcal C_i$. The local channel minimum is then taken over columns in that cone and at most $2^{b_i}$ outputs.

*Proof.* A reachable prefix column also belongs to the cone. Fix the other inputs so its other-user prefix factors have positive product. Sum the descendant terminal factorizations, then cancel that product. The prefix column is a finite nonnegative linear combination of terminal columns. Compactness, concatenation, and the rest of the proof are unchanged. $\square$

For example, on a finite metric alphabet, constraints $\ell(x)\le e^{\varepsilon d(x,x')}\ell(x')$ define such a cone. Proposition 8.4 yields the same exact joint metric-privacy/bit identity. This is an application of the cone theorem, not a new local optimization algorithm. Arbitrary convex sets of channels need not admit this columnwise closure, so the proposition does not settle every interpretation of an information constraint.

For any fixed conditional-seed tree, the exact nonnegative slack decomposition of Proposition 3.4 also holds with (8.11): sum the child-minus-parent potentials and the terminal gaps in (8.12). Thus the envelope proof additionally supplies a certificate of equality for a specified private protocol. It does not classify all equality protocols as noninteractive.

## 9. All-order information and finite-sample consequences

### 9.1. Exact Rényi and KL information with finite privacy

**Theorem 9.1.** Suppose $\varepsilon_i<\infty$ for every user. On finite or countable raw alphabets, without any positivity requirement on $P_i,Q_i$, for every $\alpha>0$, including $\alpha=1$,

$$
 \max_\Pi D_\alpha(P_T\Vert Q_T)
 =\sum_i\max_{K\in\mathcal K_{\varepsilon_i,2^{b_i}}}
                     D_\alpha(P_iK\Vert Q_iK).
 \tag{9.1}
$$

*Proof.* For $0<\alpha<1$, take logarithms in (8.4) and divide by the negative number $\alpha-1$.

For $\alpha>1$, use the maximizing column envelope

$$
 U_i(\ell,k)=
 \max_{\substack{\ell=\sum_{z=1}^{2^k}\ell_z\\\ell_z\in\mathcal C_i}}
       \sum_z(P_i\ell_z)^\alpha(Q_i\ell_z)^{1-\alpha}.
 \tag{9.2}
$$

A zero column contributes zero. A nonzero pure-privacy column has positive induced masses and ratio in $[e^{-\varepsilon_i},e^{\varepsilon_i}]$, even if the raw laws are singular. Indeed all its pointwise values lie between its infimum and at most $e^{\varepsilon_i}$ times that infimum; a nonzero column has strictly positive infimum by comparison with any positive coordinate. On this cone-bounded-ratio domain the summand in (9.2) extends continuously at $(0,0)$ and is bounded by a constant times the sum of its masses. The compactness proof of Lemma 8.3 therefore gives a maximum.

Concatenation reverses (8.10): $U_i(\ell,k)\ge U_i(\ell_0,k-1)+U_i(\ell_1,k-1)$. The one-column choice gives $U_i(\ell,k)\ge(P_i\ell)^\alpha(Q_i\ell)^{1-\alpha}$. The product potential now has child sum at most its parent, and every terminal moment is at most its potential. Telescoping bounds the transcript moment by the product of the local maxima. Integrating the observed public seed preserves the bound; independent maximizing channels attain it. Logarithms prove (9.1) for $\alpha>1$.

For $\alpha=1$, let $L=dP_T/dQ_T$. Every nonzero transcript factor has a local induced likelihood ratio in the above interval. Hence $|\log L|\le\sum_i\varepsilon_i$ uniformly over all admissible protocols, and likewise $|\log(d(P_iK)/d(Q_iK))|\le\varepsilon_i$ uniformly over local channels. Under $P_T$,

$$
 D_{1+t}(P_T\Vert Q_T)=t^{-1}\log\mathbb E_{P_T}e^{t\log L}.
 \tag{9.3}
$$

Taylor's formula for bounded $\log L$ makes (9.3) converge to $\mathbb E_{P_T}\log L$ uniformly over the whole protocol class as $t\to0$. The same uniform convergence holds for each local class. Suprema therefore commute with this limit. Local KL is continuous on the compact column domain by the same bounded-ratio argument, so its maximum is attained. Independent maximizing local channels again attain equality. $\square$

Finite privacy is a genuine hypothesis of this countable/zero-support all-order statement. At $\varepsilon=\infty$, the full countable affinity result still holds, whereas the original all-order result in Theorem 5.1 retains its finite, strictly positive raw-input assumptions. These two claims are not silently combined into a broader unsupported assertion.

**Corollary 9.2 (Chernoff functional).** With the full scope of Theorem 8.1,

$$
 \sup_\Pi C(P_T,Q_T)
 =\sup_{0<\lambda<1}\sum_i
          -\log a_\lambda(P_i,Q_i;\varepsilon_i,2^{b_i}).
 \tag{9.4}
$$

For identical laws and resources this is $n\sup_K C(PK,QK)$. The proof is the interchange of two suprema, as in Corollary 5.2. Equation (9.4) remains a finite-experiment information identity; it does not by itself prove equality of the symmetric Bayes-error exponents of arbitrary protocol sequences.

### 9.2. Small-error tests under both constraints

For identical $(P,Q,\varepsilon,b)$ define $n_{\rm bb}^{\varepsilon,b}$ and $n_{\rm id}^{\varepsilon,b}$ as in Section 4, with the joint privacy/bit restrictions. The identical scheme may use a stochastic private channel; randomness is usually necessary under finite nonzero privacy.

**Corollary 9.3 (uniform replacement by identical private channels).** For $0<\pi\le1/2$, $0<\delta<\pi/2$, and $r=\delta/\pi$, every successful joint-constrained blackboard test on $n$ observations has a noninteractive replacement on

$$
 m=\left\lceil\frac{2\log(1/r)}{\log(1/(2r))}\,n\right\rceil
 \tag{9.5}
$$

fresh observations, using the same private channel independently at every user. In particular, for $\delta\le\pi/16$,

$$
 n_{\rm bb}^{\varepsilon,b}\le n_{\rm id}^{\varepsilon,b}
 \le\left\lceil\tfrac83n_{\rm bb}^{\varepsilon,b}\right\rceil
 \le3n_{\rm bb}^{\varepsilon,b}.
 \tag{9.6}
$$

*Proof.* Choose $\lambda$ by (4.2) and let $a=a_\lambda(P,Q;\varepsilon,2^b)$. Theorem 8.1 and Lemma 4.1 give $a^n\le(2r)^\lambda$. Repeat an attaining local private channel $m$ times. Its Bayes risk is at most $\pi^\lambda(1-\pi)^{1-\lambda}a^m$, which is at most $\delta$ by exactly the exponent calculation in Theorem 4.2. This proves (9.5), and the elementary integer bounds prove (9.6). If no finite successful protocol exists, class inclusion gives the corresponding infinite complexities. $\square$

The local-quantity lower and upper bounds (4.13) also hold with this constrained $a$ whenever $0< a<1$. If $P=Q$, $b=0$, or $\varepsilon=0$, every allowed transcript is uninformative and error below $\pi$ is impossible. If $P\ne Q$, $b\ge1$, and $\varepsilon>0$, randomized response to an event whose two probabilities differ gives a local affinity below one, so the complexity is finite. At finite $\varepsilon$, all induced likelihood ratios are bounded and no finite number of users gives zero error. At $\varepsilon=\infty$, the singularity statements in Section 4.3 apply unchanged.

This result concerns all stated privacy levels, skewed priors, and small errors. Rate-optimal noninteractive testing under local privacy is already known in the regimes of [JMNR19]. The present assertion is obtained from the exact joint-resource identity and the explicit error-dependent comparison, not from a claim that all local-privacy interaction questions were previously unsolved.

## 10. Exact operational strong-converse spectrum

The all-order information identity determines an operational exponent curve. The relevant quantity is the probability of correctly accepting one hypothesis when the error probability under the other is forced below an exponentially small bound. The result allows arbitrary adaptive revisits to the same private observation and simultaneous pure privacy and cumulative-bit constraints.

The single-experiment strong-converse transform is classical [HK89]. Hayashi's channel-discrimination theorem already gives the optimized transform, a two-input support reduction, and examples where one repeated experiment is insufficient [Hayashi09, Theorem 3 and Section IV]. The contribution here is its arbitrary-revisit resource instantiation through Theorems 5.1 and 9.1. Fresh memoryless channel uses in [Hayashi09] do not themselves describe repeated access to one hidden observation. We give the transfer proof in full to expose the exact hypotheses and endpoint cases.

The recent finite-sample Rényi analysis of Bruno, Vandenbroucque, and Esposito [BVE26, Section VIII] treats independent, predetermined privacy channels. It also formulates a KL-optimized private threshold conjecture after its explicit upper and lower estimates leave a gap. The corollaries below identify that threshold in the corresponding fixed-output model and extend the operational conclusion to the blackboard model of Section 8. The optimization over local channels remains part of the answer; no closed-form optimizer is claimed for every pair of input laws.

This section does not identify the symmetric Bayes-error exponent of arbitrary protocol sequences. The strong-converse power exponent and the symmetric Bayes-error exponent are distinct operational quantities.

### 10.1. A transfer theorem for an arbitrary resource class

Let $\mathcal K$ be a nonempty family of feasible single-sensor experiments. Experiment $K$ has two probability vectors $(p_K,q_K)$ on a finite output alphabet $Y_K$, of size at most a fixed integer $D$. Remove jointly zero labels. Assume the remaining probabilities are strictly positive and that

$$
 |\log(p_K(y)/q_K(y))|\le L<\infty
 \quad(K\in\mathcal K,
 y\in Y_K).
 \tag{SC-1}
$$

There are two substantive hypotheses about the admissible multi-sensor protocol class:

1. Applying arbitrary predetermined local experiments $K_1,\ldots,K_n$, independently on fresh sensors, is admissible; randomized final decisions are allowed.
2. Every admissible protocol $\Pi$, with private randomness marginalized, public randomness included in the observation, and arbitrary allowed revisits, satisfies the resource-specific upper moment bound

$$
 D_\alpha(P_\Pi\Vert Q_\Pi)
 \le n d_\alpha,
 \qquad
 d_\alpha:=\sup_{K\in\mathcal K}
 D_\alpha(p_K\Vert q_K),
 \qquad \alpha>1.
 \tag{SC-2}
$$

Only the upper bound is needed here. It is attained order by order by independent local experiments when the local supremum is attained; nevertheless the operational exponent proof below does not require such attainment for the full family.

A test accepts $P$ with probability function $0\le\varphi\le1$. Its power is $P_\Pi\varphi$, and its type-II error is $Q_\Pi\varphi$. For $r\ge0$, define

$$
 S_n(r):=\sup_{\Pi,\varphi}
 \{P_\Pi\varphi:Q_\Pi\varphi\le e^{-nr}\}.
 \tag{SC-3}
$$

The exponent of interest is the decay rate of power once the demanded type-II exponent is too ambitious. It is **not** the decay rate of the type-I error itself.

**Theorem 10.1 (complete strong-converse exponent).** Under (SC-1)–(SC-2),

$$
 \lim_{n\to\infty}-\frac1n\log S_n(r)
 =E(r)
 :=\sup_{\alpha>1}
 \frac{\alpha-1}{\alpha}(r-d_\alpha).
 \tag{SC-4}
$$

The supremum includes the limits $\alpha\downarrow1$ and $\alpha\to\infty$; its value is nonnegative. For every $n$,

$$
 S_n(r)\le e^{-nE(r)}.
 \tag{SC-5}
$$

For every $\eta>0$, there are two fixed feasible experiments (one may suffice), a fixed time-sharing proportion, and tests applied to the corresponding noninteractive product experiment whose limiting power exponent is at most $E(r)+\eta$. The experiments and the proportion depend on $r,\eta$, not on $n$. If $\mathcal K$ is finite, $\eta=0$ is possible with at most two fixed experiments.

#### Finite-sample converse

Hölder, or binary data processing of Rényi divergence, gives for every $\alpha>1$

$$
 P_\Pi\varphi
 \le (Q_\Pi\varphi)^{(\alpha-1)/\alpha}
 \left(\int (dP_\Pi/dQ_\Pi)^\alpha dQ_\Pi\right)^{1/\alpha}.
 \tag{SC-6}
$$

For a randomized test the same inequality follows by adjoining its independent decision coin, or directly by Hölder with $\varphi^{\alpha/(\alpha-1)}\le\varphi$. Hypothesis (SC-2) and the type-II constraint turn (SC-6) into

$$
 P_\Pi\varphi
 \le \exp\left[-n\frac{\alpha-1}{\alpha}(r-d_\alpha)\right].
 \tag{SC-7}
$$

Optimize over $\alpha$, then over protocols. This proves (SC-5), hence the required lower bound on the exponent. No concentration property of an adaptively tilted transcript is used.

### 10.2. Product-experiment exponent: a type proof

First take a finite subfamily $K_1,\ldots,K_m$. Write $p_j,q_j$ for its output laws and $\ell_j(y)=\log[p_j(y)/q_j(y)]$. Let $w=(w_1,\ldots,w_m)$ be a probability vector. Use $n_j$ independent sensors of experiment $j$, with $\sum_jn_j=n$ and $n_j/n\to w_j$.

For probability vectors $\nu_j$ on the output alphabets, put

$$
 A_w(\nu)=\sum_jw_jD(\nu_j\Vert p_j),
 \qquad
 H_w(\nu)=\sum_jw_j\sum_y\nu_j(y)\ell_j(y).
 \tag{SC-8}
$$

**Lemma 10.2 (type variational formula).** The optimum power exponent for these product experiments equals

$$
 E_w(r)=\min_{\nu_1,\ldots,\nu_m}
 \max\{A_w(\nu),\;r-H_w(\nu)\}.
 \tag{SC-9}
$$

*Achievability proof.* Choose vectors $\nu_j$, and approximate them by empirical $n_j$-types $\nu_{j,n}$ for the positive-weight groups. Ignore zero-weight groups or assign them fixed observations in the type event; their number can be taken zero except for bounded rounding adjustments. Let $T_n$ be the product type class. The elementary multinomial type bound gives

$$
 P(T_n)\ge(n+1)^{-c}\exp[-nA_n],
 \qquad c=\sum_j|Y_j|,
 \tag{SC-10}
$$

where $A_n=\sum_j(n_j/n)D(\nu_{j,n}\Vert p_j)\to A_w(\nu)$. On $T_n$, the likelihood ratio is constant, exactly $e^{nH_n}$, with $H_n\to H_w(\nu)$. Thus

$$
 P(T_n)/Q(T_n)=e^{nH_n}.
 \tag{SC-11}
$$

Accept $P$ on $T_n$ with probability

$$
 t_n=\min\{1,e^{-nr}/Q(T_n)\},
 \tag{SC-12}
$$

and reject elsewhere. This is an allowed independent final randomization. Its type-II error is at most $e^{-nr}$ exactly, including the regimes where deterministic thresholding cannot meet the constraint. Its power satisfies

$$
 \begin{aligned}
 t_nP(T_n)
 &=\min\{P(T_n),e^{-n(r-H_n)}\}\\
 &\ge(n+1)^{-c}
 \exp[-n\max\{A_n,r-H_n\}].
 \end{aligned}
 \tag{SC-13}
$$

Continuity on finite simplices, followed by minimization over $\nu$, proves the achievability half of (SC-9). Jointly zero output labels were removed before taking types; there are no divisions by zero.

To identify the converse and the dual formula, set $s=(\alpha-1)/\alpha\in[0,1)$ and define

$$
 g_j(s)=(1-s)\log\sum_y
 p_j(y)^{1/(1-s)}q_j(y)^{-s/(1-s)}.
 \tag{SC-14}
$$

Extend it continuously by $g_j(0)=0$ and
$g_j(1)=\max_y\ell_j(y)$. The function $g_j$ is convex: it is the perspective of the convex log moment-generating function of $\ell_j$. It is continuous on the closed interval and nonnegative.

Use

$$
 \max\{A,r-H\}
 =\max_{0\le s\le1}\{(1-s)A+s(r-H)\}.
 \tag{SC-15}
$$

The expression is convex and continuous in the finite family of probability vectors $\nu$, and affine in $s$. Both domains are compact and convex. The elementary convex minimax theorem therefore gives

$$
 \begin{aligned}
 E_w(r)
 &=\max_{0\le s\le1}\min_\nu
 \{(1-s)A_w(\nu)+s[r-H_w(\nu)]\}\\
 &=\max_{0\le s\le1}\left\{sr-\sum_jw_jg_j(s)\right\}.
 \end{aligned}
 \tag{SC-16}
$$

For $s<1$, the second equality is the Gibbs variational identity: minimizing $(1-s)D(\nu_j\Vert p_j)-sE_{\nu_j}\ell_j$ gives $-g_j(s)$, attained by the normalized vector proportional to $p_j^{1/(1-s)}q_j^{-s/(1-s)}$. At $s=1$, direct minimization of $-E_{\nu_j}\ell_j$ gives $-\max\ell_j$, so the endpoint is included without an invalid division by $1-s$.

Applying (SC-6) to this product experiment yields exactly the right side of (SC-16) as a converse exponent. Thus (SC-9)–(SC-16) are equalities, completing the lemma. In particular the randomized type construction is asymptotically optimal even in the extreme-rate regime. $\square$

### 10.3. Optimal design and two-experiment reduction

Let

$$
 G_m(s)=\max_{1\le j\le m}g_j(s).
 \tag{SC-17}
$$

Another compact convex minimax interchange applies because the following expression is affine in the time-sharing vector $w$ and concave in $s$:

$$
 \begin{aligned}
 \min_{w\in\Delta_m}E_w(r)
 &=\min_w\max_{0\le s\le1}
 \left[ sr-\sum_jw_jg_j(s)\right]\\
 &=\max_{0\le s\le1}\min_w
 \left[ sr-\sum_jw_jg_j(s)\right]\\
 &=\max_{0\le s\le1}[sr-G_m(s)].
 \end{aligned}
 \tag{SC-18}
$$

This sign/order matters: it is the **maximum local Rényi divergence** inside the transform, and the **minimum over noninteractive time-sharing designs** outside their individual power exponents. One cannot replace time-sharing by an identical quantizer without a separate saddle argument.

**Lemma 10.3 (two-experiment realization).** For a finite local family, at most two predetermined experiments attain the optimized exponent in the preceding display.

*Proof.* Each $g_j$ is differentiable on $(0,1)$. If $a=1/(1-s)$ and $v_{j,a}(y)\propto q_j(y)e^{a\ell_j(y)}$, then

$$
 g_j'(s)=D(v_{j,a}\Vert q_j).
 \tag{SC-19}
$$

Let $s_*$ maximize $sr-G_m(s)$. If $0< s_*<1$, convex subgradient calculus for a finite maximum gives

$$
 r\in\operatorname{conv}\{g_j'(s_*):g_j(s_*)=G_m(s_*)\}.
 \tag{SC-20}
$$

Choose two active indices with derivatives bracketing $r$, and choose a weight $\theta$ making their weighted derivative equal $r$. Their weighted convex function $g_w$ satisfies $g_w(s_*)=G_m(s_*)$ and $g_w'(s_*)=r$. Hence $s_*$ globally maximizes $sr-g_w(s)$, and this two-experiment design attains (SC-18).

If the maximum is at $s_*=0$, then
$r\le G'_{m,+}(0)=\max_jD(p_j\Vert q_j)$. A single maximizing-KL experiment suffices: its concave dual objective is maximized at zero.

If the maximum is at $s_*=1$, put $J=\{j:g_j(1)=G_m(1)\}$. The finite-family left derivative is

$$
 G'_{m,-}(1)=\min_{j\in J}g'_{j,-}(1).
 \tag{SC-21}
$$

The minimum, rather than maximum, occurs because one approaches the endpoint from the left. Here
$g'_{j,-}(1)=-\log q_j\{y:\ell_j(y)=\max\ell_j\}$, a finite number. Choose an active index attaining the minimum. Since $r\ge g'_{j,-}(1)$, its concave dual objective is maximized at one, so a single experiment again suffices. This proves exact two-experiment attainment, with all endpoints covered. $\square$

### 10.4. Infinite local-experiment families

For the full possibly infinite family define $G(s)=\sup_{K\in\mathcal K}g_K(s)$. The uniform likelihood-ratio bound implies

$$
 0\le g_K(s)\le sL\quad(0\le s\le1).
 \tag{SC-22}
$$

Each $g_K$ is convex, nondecreasing, and continuous. The supremum $G$ is convex and continuous in the open interval; (SC-22) gives continuity at zero. At one, monotonicity permits interchange of the increasing limit with the supremum:

$$
 \lim_{s\uparrow1}G(s)
 =\sup_{s<1}\sup_Kg_K(s)
 =\sup_Kg_K(1)=G(1).
 \tag{SC-23}
$$

Thus $G$ is continuous on the compact interval. For every $\eta>0$, choose for each $s$ one experiment whose value at $s$ exceeds $G(s)-\eta/2$. Continuity of that experiment and of $G$ gives a neighborhood on which the gap is below $\eta$. A finite subcover yields a finite family $\mathcal F\subset\mathcal K$ with

$$
 0\le G(s)-G_{\mathcal F}(s)<\eta
 \quad\text{for every }s\in[0,1].
 \tag{SC-24}
$$

By Sections 10.2–10.3, two experiments from $\mathcal F$ attain the exponent

$$
 E_{\mathcal F}(r)=\max_s[sr-G_{\mathcal F}(s)]
 \le E(r)+\eta.
 \tag{SC-25}
$$

Since $\eta$ is arbitrary, this construction and the universal converse prove Theorem 10.1. No compactness of the full channel family or unjustified continuity of $D_\infty$ at a disappearing output label is needed.

### 10.5. Exact Stein threshold and a finite-sample certificate

**Corollary 10.4 (Stein threshold).** Under the assumptions of Theorem 10.1, the threshold is $d_1=\sup_KD(p_K\Vert q_K)$. The strong-converse exponent vanishes for $r\le d_1$ and is positive for $r>d_1$; every fixed type-I tolerance strictly between zero and one has optimal type-II exponent $d_1$. The finite-sample bound (SC-29) holds for every admissible interactive protocol.

*Proof.* Write $d_1=\sup_KD(p_K\Vert q_K)$. Hoeffding's bounded-variable inequality under $p_K$, applied to $\ell_K\in[-L,L]$, gives for $t>0$

$$
 D_{1+t}(p_K\Vert q_K)
 =\frac1t\log E_{p_K}e^{t\ell_K}
 \le D(p_K\Vert q_K)+\frac{tL^2}{2}.
 \tag{SC-26}
$$

Taking suprema proves $d_{1+t}\le d_1+tL^2/2$, so the right limit at one is exactly $d_1$. Theorem 10.1 has $E(r)=0$ for $r\le d_1$, and $E(r)>0$ for $r>d_1$. The former follows from monotonicity of Rényi divergence; the latter from taking sufficiently small positive $t$ in (SC-4) and (SC-26).

For a prescribed $0<\epsilon<1$, let $\beta_n^*(\epsilon)$ be the least type-II error achievable by an admissible protocol/test with power at least $1-\epsilon$. Then

$$
 \lim_{n\to\infty}-\frac1n\log\beta_n^*(\epsilon)=d_1.
 \tag{SC-27}
$$

The converse follows either directly from (SC-6) with $\alpha\downarrow1$ after $n\to\infty$, or from the positive strong-converse exponent. For achievability, choose any local experiment with KL within $\eta$ of $d_1$, repeat it independently, and use the likelihood-ratio test accepting $P$ when the average log ratio is at least $D(p_K\Vert q_K)-\eta$. The weak law under $p_K$ makes its power tend to one, while change of measure bounds its type-II probability by $e^{-n(D-\eta)}$. Let $\eta\downarrow0$.

There is also a finite-sample certificate valid for every interactive protocol. Put $A=\log[1/(1-\epsilon)]$. Equations (SC-6) and (SC-26) give

$$
 -\log\beta_n^*(\epsilon)
 \le nd_1+\frac{ntL^2}{2}+\frac{1+t}{t}A.
 \tag{SC-28}
$$

For $L>0$, optimize at $t=\sqrt{2A/(nL^2)}$ to obtain

$$
 \boxed{\;
 \beta_n^*(\epsilon)
 \ge(1-\epsilon)
 \exp[-nd_1-L\sqrt{2n\log(1/(1-\epsilon))}].
 \;}
 \tag{SC-29}
$$

If $L=0$, every feasible local experiment is identical under the two hypotheses, and (SC-2) forces the same equality for every admissible transcript. The bound reduces to $\beta_n^*(\epsilon)\ge1-\epsilon$. A final randomized decision attains equality. $\square$


### 10.6. Joint privacy and bit constraints; finite nonprivate alphabets

**Corollary 10.5 (joint private operational spectrum).** Let the raw alphabet be finite or countable, let $P,Q$ be arbitrary probability laws, let $b\ge0$ be an integer, and let $0\le\varepsilon<\infty$. Use the full transcript-private blackboard protocol class of Section 8 with identical local budgets $(\varepsilon,b)$. For $\mathcal K=\mathcal K_{\varepsilon,2^b}$ and

$$
 d_\alpha^{\varepsilon,b}
 :=\sup_{K\in\mathcal K_{\varepsilon,2^b}}D_\alpha(PK\Vert QK),
$$

the optimal power $S_n^{\varepsilon,b}(r)$ satisfies

$$
 \lim_{n\to\infty}-\frac1n\log S_n^{\varepsilon,b}(r)
 =\sup_{\alpha>1}\frac{\alpha-1}{\alpha}
       (r-d_\alpha^{\varepsilon,b}).
 \tag{SC-30}
$$

For every $\eta>0$, two fixed channels and a predetermined allocation of sensors achieve a power exponent within $\eta$ of this value. The exact fixed-tolerance Stein exponent is $d_1^{\varepsilon,b}$, and (SC-29) holds with $L=\varepsilon$. These conclusions include input distributions with zero probabilities or disjoint supports. Exact two-channel attainment is asserted in Theorem 10.1 for finite local families; the present channel family need not be finite, so its stated guarantee is arbitrary-accuracy attainment.

*Proof.* For a nonzero column of a pure-$\varepsilon$-private channel, all input values are within a factor $e^\varepsilon$. Averaging first against $P$ and then against $Q$ yields

$$
 e^{-\varepsilon}\le\frac{PK(y)}{QK(y)}\le e^\varepsilon.
 \tag{SC-31}
$$

A zero column contributes zero under both laws and is removed. Thus (SC-1) holds with $L=\varepsilon$, independently of raw support or alphabet size. Theorem 9.1 gives (SC-2) for every admissible blackboard protocol, including its public and private randomness and all revisits. Predetermined independent local channels are admissible. Apply Theorem 10.1 and Corollary 10.4. $\square$

The same transfer theorem applied only to predetermined independent privacy channels gives the fixed-output noninteractive threshold for every specified finite output alphabet, by ordinary product tensorization. After exchanging the hypothesis labels, this is the variational threshold stated as a conjecture in [BVE26, Section VIII]. This implication does not assert that the explicit binary/randomized-response formulas used there attain the local supremum at every privacy level.

**Corollary 10.6 (finite positive laws without privacy).** Let the raw alphabet be finite, assume $P(x),Q(x)>0$ for every input symbol, and impose only a hard local budget of $b$ bits. Then

$$
 E_b(r)=\sup_{\alpha>1}\frac{\alpha-1}{\alpha}
 \left[r-\max_{q:\mathcal X\to[2^b]}
 D_\alpha(q_\#P\Vert q_\#Q)\right]
 \tag{SC-32}
$$

is the optimal arbitrary-revisit power exponent. Two deterministic quantizers with a predetermined allocation achieve it exactly in the exponent. The exact fixed-tolerance Stein exponent is the corresponding maximum quantized KL divergence.

*Proof.* Take the finite family of deterministic quantizers to at most $2^b$ outputs. Every nonempty cell has positive probabilities, and its likelihood ratio lies between the smallest and largest raw likelihood ratios. Thus (SC-1) holds with $L=\max_x|\log(P(x)/Q(x))|$. Theorem 5.1 gives (SC-2). The finite-family parts of Theorem 10.1 and Corollary 10.4 finish the proof. $\square$

Corollary 10.6 retains the finite, strictly positive assumptions of Theorem 5.1. It is not an extension of the countable finite-privacy statement to $\varepsilon=\infty$ without additional hypotheses.

### 10.7. A three-symbol example requiring two deterministic quantizers

The need for two experiments in the strong-converse regime is classical [Hayashi09, Section IV]. The following example realizes it within the present one-bit quantization model using a single three-symbol pair, rather than freely specified unrelated channel experiments.

**Example 10.7.** Let

$$
 P=(3,6,1)/10,\qquad Q=(2,6,2)/10,\qquad b=1.
 \tag{SC-33}
$$

Up to exchanging output labels, the nonconstant deterministic binary quantizers are the three singleton indicators. Denote the indicators of symbols 1 and 3 by $A$ and $C$; their Bernoulli parameters under $(P,Q)$ are $(3/10,1/5)$ and $(1/10,1/5)$. The indicator of symbol 2 is uninformative. Both informative quantizers satisfy

$$
 \sum_y p_j(y)^2/q_j(y)=17/16,\qquad
 g_A(1/2)=g_C(1/2)=\tfrac12\log(17/16).
 \tag{SC-34}
$$

Write $a=g_A'(1/2)$ and $c=g_C'(1/2)$. The derivative formula (SC-19) gives

$$
 \begin{aligned}
 a&=\frac{2}{17/16}
   \left[\frac9{20}\log\frac32+
                 \frac{49}{80}\log\frac78\right]-\log\frac{17}{16},\\
 c&=\frac{2}{17/16}
   \left[\frac1{20}\log\frac12+
                 \frac{81}{80}\log\frac98\right]-\log\frac{17}{16}.
 \end{aligned}
 \tag{SC-35}
$$

Their difference is

$$
 a-c=\frac2{85}\log\frac{2^{64}7^{49}}{3^{126}}>0;
$$

the inequality follows from the indicated integer comparison. Set

$$
 r_*=(a+c)/2,\qquad
 E_* =r_*/2-\tfrac12\log(17/16).
 \tag{SC-36}
$$

Numerically, $a\approx0.1288743347$, $c\approx0.0986186056$, $r_*\approx0.1137464702$, and $E_*\approx0.0265609242$.

The equal-weight function $(g_A+g_C)/2$ is convex, equals the local maximum at $s=1/2$, and has derivative $r_*$ there. Consequently, half the sensors using $A$ and half using $C$ achieve $E_*$, and Corollary 10.6 proves that no arbitrary-revisit protocol improves it. For either single repeated quantizer $j\in\{A,C\}$, the derivative of $sr_*-g_j(s)$ at $s=1/2$ is nonzero. Moving slightly in the appropriate direction therefore increases that dual objective, so

$$
 \max_s[sr_*-g_A(s)]>E_*,\qquad
 \max_s[sr_*-g_C(s)]>E_*.
 \tag{SC-37}
$$

The remaining singleton and constant quantizers have exponent $r_*>E_*$. Thus every design repeating one deterministic quantizer has a strictly worse power exponent than the two-quantizer allocation. This is a strong-converse statement about exponentially small power; it does not claim the same phenomenon for the symmetric Bayes-error exponent. $\square$

## 11. Nonnegative dual certificates and rectangular channels under pure privacy

This section considers **finite input alphabets, finite pure-privacy parameters, and no output-cardinality restriction**, at a fixed affinity order $0<\lambda<1$. Its scope differs from that of the main theorem with simultaneous cumulative bit constraints. The single-user staircase representation and its linear program are established structures from [KOV16]; rank-one transcript factorizations, noncausal relaxations under privacy constraints, and linear-programming methods have antecedents in [KOV14]. We prove a covering-normalization lemma, obtain an optimal coordinatewise nonnegative dual certificate, and extend the exact fixed-order product bound to every normalized rectangular channel. The conclusion is not a comparison for all loss functions.

### 11.1. Normalizing a cover by privacy columns

Let $\mathcal X$ be a nonempty finite set and $1\le r<\infty$. Define the cone of privacy columns by

$$
\mathcal C_r
=\{f\in\mathbb R_+^{\mathcal X}:
f(x)\le r f(x')\text{ for all }x,x'\in\mathcal X\}.
\tag{RD-1}
$$

A finite-output channel satisfies $\log r$-local differential privacy if and only if each of its output columns belongs to $\mathcal C_r$. Zero columns are allowed.

**Lemma 11.1 (normalization of a cover).** If $f_1,\ldots,f_m\in\mathcal C_r$ and $\sum_y f_y\ge\mathbf1$ coordinatewise, there exist $g_1,\ldots,g_m\in\mathcal C_r$ such that

$$
0\le g_y\le f_y,
\qquad
\sum_{y=1}^m g_y=\mathbf1.
\tag{RD-2}
$$

*Proof.* Put $\ell_y=\min_x f_y(x)$, $L=\sum_y\ell_y$, and $T(x)=\sum_y f_y(x)$. If $L>1$, the constant columns $g_y(x)=\ell_y/L$ have all the required properties.

If $L\le1$, define

$$
\rho_x=
\begin{cases}
\dfrac{1-L}{T(x)-L},&T(x)>L,\\[4pt]
0,&T(x)=L,
\end{cases}
\qquad
g_y(x)=\ell_y+\rho_x\bigl(f_y(x)-\ell_y\bigr).
\tag{RD-3}
$$

Since $T(x)\ge1$, we have $0\le\rho_x\le1$. A zero denominator implies $T(x)=L=1$, so $\sum_y g_y(x)=1$ in both cases. Moreover,
$\ell_y\le g_y(x)\le f_y(x)\le r\ell_y$, which implies $g_y(x)\le r g_y(x')$. This proves both the privacy constraint and the coordinatewise domination. $\square$

The construction preserves the common lower bound $\ell_y$ of each column. Simply dividing row $x$ by $T(x)$ need not preserve the same privacy parameter and cannot replace this construction.

### 11.2. A nonnegative dual for the single-user affinity

Fix probability laws $P,Q$ on $\mathcal X$, allowing zero masses. For a nonnegative column $f$, define

$$
F(f)=\langle P,f\rangle^\lambda
      \langle Q,f\rangle^{1-\lambda}.
\tag{RD-4}
$$

The function $F$ is continuous, nonnegative, homogeneous of degree one, concave, and coordinatewise nondecreasing. Write $\bar a_\lambda(P,Q;r)$ for the minimum output affinity over all finite-output $\log r$-private channels. No bound is imposed on the number of outputs.

For $S\subseteq\mathcal X$, let
$v_S=\mathbf1+(r-1)\mathbf1_S$, and put $c_S=F(v_S)$. The staircase representation of [KOV16], specialized to this objective, gives

$$
\bar a_\lambda(P,Q;r)
=\min_{t_S\ge0}
 \left\{\sum_{S\subseteq\mathcal X}c_St_S:
        \sum_{S\subseteq\mathcal X}t_Sv_S=\mathbf1\right\}.
\tag{RD-5}
$$

For completeness, we give the short derivation needed here. Suppose $r>1$ and $f\in\mathcal C_r$ is nonzero. Its minimum $\ell=\min_x f(x)$ is positive, and
$u=(f/\ell-\mathbf1)/(r-1)$ belongs to the cube $[0,1]^{\mathcal X}$. Expressing $u$ as a convex combination of the cube's vertices gives
$f=\ell\sum_S\beta_Sv_S$, where $\beta_S\ge0$ and $\sum_S\beta_S=1$. Concavity and homogeneity imply
$F(f)\ge\ell\sum_S\beta_SF(v_S)$. Thus refining a channel column into these staircase columns cannot increase affinity and does not change the row sums. Conversely, every feasible vector $t$ in (RD-5) defines a private channel with output columns $t_Sv_S$. When $r=1$, every privacy column is constant, and both sides are immediately equal to one.

The finite linear program attains its optimum: its equality constraint and $v_S\ge\mathbf1$ imply $\sum_S t_S\le1$, so its feasible set is compact. An optimal solution can also be chosen with at most $|\mathcal X|$ nonzero columns. Indeed, if an optimal solution has more positive coefficients, their column vectors are linearly dependent. Sufficiently small perturbations in either direction along a nonzero dependence preserve feasibility. Optimality forces the objective's directional derivative to vanish. Moving in one direction until a coefficient first becomes zero therefore preserves the objective. Repetition gives the asserted support bound.

**Proposition 11.2 (an optimal nonnegative certificate).** There exists $\eta\in\mathbb R_+^{\mathcal X}$ such that

$$
\langle\eta,v_S\rangle\le c_S
\quad(S\subseteq\mathcal X),
\qquad
\langle\eta,\mathbf1\rangle=\bar a_\lambda(P,Q;r).
\tag{RD-6}
$$

The same vector satisfies, for every $f\in\mathcal C_r$,

$$
\langle\eta,f\rangle\le F(f).
\tag{RD-7}
$$

*Proof.* Replacing the equality constraint in (RD-5) by the coordinatewise covering constraint $\sum_S t_Sv_S\ge\mathbf1$ leaves the optimal value unchanged. In one direction, every equality-feasible point is covering-feasible. In the other, a covering-feasible point defines columns $f_S=t_Sv_S$. Lemma 11.1 reduces these columns to a private channel. Coordinatewise monotonicity of $F$ shows that the resulting channel objective is no larger than the covering objective, while every channel objective is at least $\bar a_\lambda(P,Q;r)$. The two optimal values are therefore equal.

The covering problem is a finite linear program whose dual is precisely
$\max\{\langle\eta,\mathbf1\rangle:
\eta\ge0,\ \langle\eta,v_S\rangle\le c_S\}$. The primal is feasible and has a finite optimum, so finite-dimensional linear-programming strong duality gives (RD-6). Decompose any privacy column into staircase columns as above. Combining (RD-6), linearity, and the concavity and homogeneity of $F$ yields (RD-7). The zero column satisfies the inequality directly. $\square$

Equation (RD-5) is an established single-user optimization representation. The additional property used in Proposition 11.2 is the equivalence of covering and normalized problems, which permits an optimal **coordinatewise nonnegative** dual certificate. Nonnegativity makes it legitimate to multiply the certificate inequalities in the next subsection. We do not propose a new local mechanism-design algorithm; this staircase representation has $2^{|\mathcal X|}$ candidate columns.

### 11.3. Rectangular channels without a causal implementation requirement

Let $\mathcal X_i$ be nonempty finite sets, let $P_i,Q_i$ be probability laws on them, and let $1\le r_i<\infty$, for $i=1,\ldots,n$. Consider a channel with a finite or countable output set $\mathcal T$ satisfying

$$
M(t\mid x_1,\ldots,x_n)
=\prod_{i=1}^n f_{it}(x_i),
\qquad f_{it}\in\mathcal C_{r_i},
\qquad
\sum_{t\in\mathcal T}M(t\mid x_1,\ldots,x_n)=1.
\tag{RD-8}
$$

For a fixed user, the family $(f_{it})_t$ need not itself sum to one. Normalization is required of the full channel $M$. Equation (RD-8) imposes a rank-one condition on each output tensor and the associated privacy conditions; it does not require that $M$ admit an implementation by a causal local protocol. A related enlargement to a noncausal feasible set appears in the binary-input analysis of [KOV14].

**Theorem 11.3 (exact affinity of rectangular private channels).** For a channel satisfying (RD-8), let $P_M,Q_M$ be the output laws induced by $\bigotimes_iP_i$ and $\bigotimes_iQ_i$, respectively. Then

$$
\mathcal B_\lambda(P_M,Q_M)
\ge\prod_{i=1}^n\bar a_\lambda(P_i,Q_i;r_i).
\tag{RD-9}
$$

Independent use of the optimal single-user private channels attains equality. Thus the right-hand product remains the exact optimum even after enlarging the feasible class to all normalized rectangular channels.

*Proof.* Write
$F_i(f)=\langle P_i,f\rangle^\lambda
\langle Q_i,f\rangle^{1-\lambda}$, and choose a certificate $\eta_i\ge0$ from Proposition 11.2 for each user. Product inputs and (RD-8) give
$P_M(t)=\prod_i\langle P_i,f_{it}\rangle$, and the analogous factorization for $Q_M$. Therefore

$$
\begin{aligned}
\mathcal B_\lambda(P_M,Q_M)
&=\sum_t\prod_i F_i(f_{it})\\
&\ge\sum_t\prod_i\langle\eta_i,f_{it}\rangle\\
&=\sum_{x_1,\ldots,x_n}\prod_i\eta_i(x_i)
       \sum_t\prod_i f_{it}(x_i)\\
&=\prod_i\langle\eta_i,\mathbf1\rangle
 =\prod_i\bar a_\lambda(P_i,Q_i;r_i).
\end{aligned}
\tag{RD-10}
$$

All factors are nonnegative, so the product comparison is valid; Tonelli's theorem justifies exchanging sums when the output set is countable. The penultimate equality uses normalization at each input tuple. The independent product of optimal single-user channels satisfies (RD-8), and its output affinity factors, proving attainment. $\square$

Local protocols with independent private randomness provide one source of such channels. For a fixed public history, the events that the users' private seeds are consistent with that history are independent, producing a product factorization of the transcript column. This argument integrates over the private seeds; it neither reveals nor fixes them. Whole-transcript pure privacy implies the privacy-cone condition for every nonzero local column by fixing the other users' inputs and cancelling their positive factors. When a public seed is observed, the same argument applies for almost every seed, after which one integrates.

The rectangular relaxation and certificates in this section concern only $0<\lambda<1$, finite inputs, and pure privacy without an output-cardinality cap. The quantity $\bar a_\lambda$ in (RD-9) cannot be replaced by the local optimum with at most $2^{b_i}$ outputs; the joint-resource theorem requires the earlier envelope that retains the remaining bit budget. Nor does this dual argument establish all Rényi orders: those results require the separately directed envelopes and endpoint argument given earlier.

## 12. Exact risk and model boundaries

### 12.1. Extreme points of binary-output private channels

To distinguish the optimal affinity from fixed-sample risk, we first establish the required finite-dimensional extreme-point fact. Let $r>1$, and let $\mathcal X$ be finite. A binary-output channel is specified by $z_x=\Pr(Y=1\mid x)$. It satisfies $\log r$-local differential privacy if and only if

$$
0\le z_x\le1,
\qquad z_x\le r z_{x'},
\qquad 1-z_x\le r(1-z_{x'})
\quad(x,x'\in\mathcal X).
\tag{BD-1}
$$

**Lemma 12.1 (binary-output extreme points).** The extreme points of the polytope defined by (BD-1) are exactly the two constant channels and the randomized-response channels associated with nonempty proper subsets $S\subsetneq\mathcal X$:

$$
z_x=
\begin{cases}
r/(r+1),&x\in S,\\
1/(r+1),&x\notin S.
\end{cases}
\tag{BD-2}
$$

*Proof.* Put $a=\min_xz_x$ and $b=\max_xz_x$. If a coordinate lies strictly between $a$ and $b$, one can perturb that coordinate sufficiently slightly in both directions while leaving all other coordinates fixed and preserving the privacy inequalities. Such a point is not extreme. Hence every coordinate of a nonconstant extreme point must equal either $a$ or $b$.

The feasible region for the extrema is

$$
0\le a\le b\le1,
\qquad b\le ra,
\qquad b\le\frac{r-1+a}{r}.
\tag{BD-3}
$$

This is the triangle with vertices $(0,0)$, $(1,1)$, and
$(1/(r+1),r/(r+1))$. If $(a,b)$ is not a vertex, its nontrivial convex decomposition in this triangle gives a nontrivial channel decomposition by keeping fixed which coordinates take the larger value. A constant channel with value strictly between zero and one is not extreme either. Thus only the stated candidates remain.

Conversely, the constant-zero and constant-one channels are plainly extreme. For a channel in (BD-2), take any $x\in S$ and $x'\notin S$. Both privacy inequalities
$z_x=r z_{x'}$ and $1-z_{x'}=r(1-z_x)$ hold with equality. Every component of a feasible convex decomposition must also satisfy equality in these linear inequalities. They fix the two coordinates at $z_x=r/(r+1)$ and $z_{x'}=1/(r+1)$. Considering all such pairs fixes every coordinate, so the decomposition is trivial. $\square$

### 12.2. Strict interactive improvement under finite privacy and one-bit constraints

**Proposition 12.2 (strict separation of fixed-sample Bayes risks).** Suppose that the observations of two users are independent under each hypothesis, with respective common laws

$$
P=(1,3,6)/10,
\qquad Q=(3,4,3)/10
\quad\text{on }\{1,2,3\}.
\tag{BD-4}
$$

The prior is uniform. Each user may transmit at most one bit, and the entire observable transcript must satisfy pure privacy with parameter $\varepsilon=\log5$ for that user. The smallest Bayes risk of any noninteractive protocol is $59/150$, whereas a legal adaptive protocol has risk $353/900$. Thus interaction gives a strict improvement of exactly $1/900$ over the noninteractive optimum in this example.

*Proof.* First consider noninteractive protocols. For a pair of binary-output user channels, the optimal decision risk is

$$
e=\frac12\sum_{y_1,y_2}
\min\{(PK_1)(y_1)(PK_2)(y_2),
       (QK_1)(y_1)(QK_2)(y_2)\}.
\tag{BD-5}
$$

With one channel fixed, this is a concave function of the other channel, since every summand is the minimum of two affine functions. The channel polytopes are compact and the risk is continuous, so a minimum is attained. Holding one channel fixed at a time, replace the other by an extreme point without increasing risk. Both optimal user channels can therefore be chosen among the extreme points in Lemma 12.1. Independent private randomness is already included in the stochastic channels. Public randomness is part of the observable transcript, and conditioning on almost every public seed preserves the privacy constraints. Averaging over that seed consequently cannot reduce risk below the conditional minimum.

For $r=5$, a nonconstant extreme channel reports “yes” with probability $5/6$ on its subset and $1/6$ on its complement. Complementing the subset merely relabels the outputs, so it is enough to consider the three singleton partitions
$A=\{1\}$, $B=\{2\}$, and $C=\{3\}$. Substitution into (BD-5) gives the following nine risks, in units of $1/900$:

| First user / second user | $A$ | $B$ | $C$ |
| --- | ---: | ---: | ---: |
| $A$ | 366 | 390 | 359 |
| $B$ | 390 | 414 | 360 |
| $C$ | 359 | 360 | 354 |

If one user has a constant channel, the minimum risk is $2/5=360/900$; if both users have constant channels, the risk is $1/2$. The enumeration therefore determines the noninteractive optimum exactly:

$$
e_{\mathrm{NI}}^*=\frac{354}{900}=\frac{59}{150}.
\tag{BD-6}
$$

Now construct an adaptive protocol. User 1 applies the stated randomized response to the event $\{1,2\}$. If the report is “yes,” user 2 applies randomized response to $\{1,2\}$; otherwise user 2 applies randomized response to $\{1\}$. Each user transmits exactly one bit. For a fixed complete transcript, the query sent to user 2 is already fixed by the first message. Changing either user's input changes only that user's local response-probability factor, whose ratio is at most five. Summing the resulting leaf inequalities establishes the pure-privacy inequality for every transcript event. Hence the protocol satisfies whole-transcript privacy, not merely a formal per-query condition.

The four leaf probabilities are:

| First, second report | Mass under $P^{\otimes2}$ | Mass under $Q^{\otimes2}$ |
| --- | ---: | ---: |
| yes, yes | $169/900$ | $361/900$ |
| yes, no | $221/900$ | $209/900$ |
| no, yes | $119/900$ | $121/900$ |
| no, no | $391/900$ | $209/900$ |

Taking the smaller mass at each leaf and multiplying by the prior $1/2$ gives

$$
e_{\mathrm{ad}}
=\frac{169+209+119+209}{1800}
=\frac{353}{900}
<\frac{354}{900}=e_{\mathrm{NI}}^*.
\tag{BD-7}
$$

This proves the asserted strict improvement. $\square$

Proposition 12.2 compares the exact noninteractive optimum with an adaptive witness; it does not assert that the witness is optimal among all adaptive protocols. It also does not contradict the product identities for fixed-order information optima: a specified Bayes risk is not one of those individual fixed-order information functionals. The raw input alphabet has three symbols, so the example does not contradict the universal randomized-response optimality of [KOV14] for binary raw inputs. Secret randomness shared between users is outside the local protocol model used here.

### 12.3. Coordinatewise privacy alone does not cover centralized mechanisms

**Proposition 12.3 (a boundary between centralized and local constraints).** There are product hypotheses on two binary users and a centralized mechanism that satisfies pure privacy with parameter $\varepsilon=\log2$ for each user, yet has strictly smaller affinity at order $1/2$ than any local protocol with the same privacy parameters.

*Proof.* Under the first hypothesis both inputs are zero, and under the second both are one. Thus the hypotheses are $\delta_0^{\otimes2}$ and $\delta_1^{\otimes2}$, respectively, with binary raw inputs for each user.

The optimal single-user private affinity is $2\sqrt2/3$. This is also an instance of the binary-input result in [KOV14], and it can be calculated directly from Section 11: when $r=2$, the binary privacy cone is generated by the rays $(2,1)$ and $(1,2)$. Refining each output column into these two rays cannot increase affinity. Normalization forces the total coefficient on each ray to be $1/3$. Each ray has affinity cost $\sqrt2$, so the minimum is exactly $2\sqrt2/3$, attained by ordinary randomized response. Consequently, the minimum affinity for local two-user protocols is

$$
\left(\frac{2\sqrt2}{3}\right)^2=\frac89.
\tag{BD-8}
$$

Consider instead a centralized binary mechanism that reads both inputs directly and satisfies

$$
\begin{array}{c|cccc}
(x_1,x_2)&(0,0)&(0,1)&(1,0)&(1,1)\\ \hline
\Pr(Y=1\mid x_1,x_2)&1/4&1/2&1/2&3/4.
\end{array}
\tag{BD-9}
$$

When two input tuples differ in one coordinate, the probability ratio for output one and the probability ratio for output zero are both at most two. Summing the output inequalities gives the privacy guarantee for every output event. Under the two product hypotheses, the output laws are $\mathrm{Ber}(1/4)$ and $\mathrm{Ber}(3/4)$, whose affinity is

$$
2\sqrt{\frac14\frac34}
=\frac{\sqrt3}{2}<\frac89,
\qquad
\frac34<\frac{64}{81}.
\tag{BD-10}
$$

Finally, the input-probability matrix for output one is not rank one, since

$$
\det\begin{pmatrix}1/4&1/2\\1/2&3/4\end{pmatrix}
=-\frac1{16}\ne0.
\tag{BD-11}
$$

Thus this centralized mechanism does not belong to the rectangular channel class of Section 11 and cannot be used as a local protocol satisfying the same observable-transcript constraints. $\square$

The example distinguishes the transcript factorization supplied by local interaction from the pure-privacy inequalities. Retaining only the bound on output-probability ratios when one user's input changes, while permitting centralized access to all data, enlarges the statistical experiment class and changes the optimum.

## 13. Reproducibility and unresolved boundaries

All general statements are proved in the text. Exact rational arithmetic separately checks the finite-privacy risk table, all binary-channel extreme pairs, complete-transcript privacy inequalities, and the central-privacy witness in Section 12. The strong-converse example also has an exact integer sign certificate and a high-precision evaluation of its displayed logarithmic quantities. These finite computations check the examples; they are not proofs of tensorization over arbitrary inputs or protocols.

The main identities require independent observations under each hypothesis, public scheduling and stopping, and separate hard pathwise bit budgets. The private results additionally require conditional independence of local private randomness given the observed public seed, and pure privacy of the whole transcript. Approximate privacy, correlated observations, hidden common randomness, general uncountable raw alphabets, expected communication constraints, and unrestricted global budget allocation are not covered. Proposition 8.4 applies to its specified closed column cones, not every convex channel class. The privacy-only rectangular result of Section 11 has neither a hard output cap nor an all-order assertion.

The strongest operational conclusion proved here is the exact strong-converse power spectrum and Stein threshold in Section 10. The symmetric Bayes-error exponent for the unrestricted revisiting model remains a separate question. The sample-comparison constant is an upper bound, and the displayed adaptive risks are witnesses rather than claimed optima over all interactive protocols. No single mechanism is asserted to optimize all priors, risks, or information orders. No formal proof assistant verification or external peer review is claimed.

## References

[KPJ] Hadi Kazemi, Ankit Pensia, and Varun Jog. *The Sample Complexity of Distributed Simple Binary Hypothesis Testing under Information Constraints*. arXiv:2506.13686v2, revised 20 November 2026. [Official full text](https://arxiv.org/html/2506.13686v2). The authors report acceptance in IEEE Transactions on Information Theory. DOI listed by the authors' institution: [10.1109/TIT.2026.3740318](https://doi.org/10.1109/TIT.2026.3740318). The inspected technical version is the arXiv v2, not an independently retrieved publisher PDF.

[PJL24] Ankit Pensia, Varun Jog, and Po-Ling Loh. *Communication-Constrained Hypothesis Testing: Optimality, Robustness, and Reverse Data Processing Inequalities*. IEEE Transactions on Information Theory **70**(1), 389--414, 2024. [DOI:10.1109/TIT.2023.3334024](https://doi.org/10.1109/TIT.2023.3334024). [Author manuscript](https://arxiv.org/abs/2206.02765).

[Tay12] Wee Peng Tay. *The Value of Feedback in Decentralized Detection*. IEEE Transactions on Information Theory **58**(12), 7226--7239, 2012. [DOI:10.1109/TIT.2012.2211331](https://doi.org/10.1109/TIT.2012.2211331). [Author manuscript](https://arxiv.org/abs/1108.6121). The finite-moment comparison in Lemma 4 and Appendix C, together with its architecture restrictions, is part of the credited baseline. This comparison uses the [NTU-deposited article](https://hdl.handle.net/10356/96115), available in this [original-paper mirror](https://scispace.com/pdf/the-value-of-feedback-in-decentralized-detection-4gn9w7q598.pdf).

[KJ26] Hadi Kazemi and Varun Jog. *Tight Information Complexity of the Coin Problem in the Broadcast Model*. arXiv:2608.02776v1, 3 August 2026. [Official full text](https://arxiv.org/html/2608.02776v1).

[Tsi93] John N. Tsitsiklis. *Extremal Properties of Likelihood-Ratio Quantizers*. IEEE Transactions on Communications **41**(4), 550--558, 1993. [DOI:10.1109/26.223779](https://doi.org/10.1109/26.223779). Background on single-sensor optimization; not a proof dependency for the results here.

[PAJL25] Ankit Pensia, Amir Reza Asadi, Varun Jog, and Po-Ling Loh. *Simple Binary Hypothesis Testing under Local Differential Privacy and Communication Constraints*. IEEE Transactions on Information Theory **71**(1), 592–617, 2025. [DOI:10.1109/TIT.2024.3461361](https://doi.org/10.1109/TIT.2024.3461361). [Author manuscript](https://arxiv.org/pdf/2301.03566). The technical comparison uses the author manuscript; the publisher PDF was not independently retrieved.

[JMNR19] Matthew Joseph, Jieming Mao, Seth Neel, and Aaron Roth. *The Role of Interactivity in Local Differential Privacy*. Proceedings of the 60th IEEE Symposium on Foundations of Computer Science, 94–105, 2019. [DOI:10.1109/FOCS.2019.00015](https://doi.org/10.1109/FOCS.2019.00015). [Author manuscript](https://arxiv.org/pdf/1904.03564).

[KOV14] Peter Kairouz, Sewoong Oh, and Pramod Viswanath. *Differentially Private Multi-party Computation: Optimality of Non-Interactive Randomized Response*. [arXiv:1407.1546](https://arxiv.org/pdf/1407.1546). Published as *Secure Multi-party Differential Privacy*, Advances in Neural Information Processing Systems **28**, 2008–2016, 2015. [Official proceedings](https://proceedings.neurips.cc/paper/2015/hash/a01610228fe998f515a72dd730294d87-Abstract.html). The technical comparison uses the cited arXiv text.

[KOV16] Peter Kairouz, Sewoong Oh, and Pramod Viswanath. *Extremal Mechanisms for Local Differential Privacy*. Journal of Machine Learning Research **17**(17), 1–51, 2016. [Official full text](https://www.jmlr.org/papers/volume17/15-135/15-135.pdf).

[SPR26] Elena Ghazi, Jawad Nasser, Flavio Calmon, and Ibrahim Issa. *Sort, Partition, Randomize: Optimal Binary Hypothesis Testing under Local Differential Privacy*. [arXiv:2606.07443v1](https://arxiv.org/html/2606.07443v1), 5 June 2026. Preprint; the local optimization and the scope discussion in Section 6 are the relevant comparisons.

[DR19] John Duchi and Ryan Rogers. *Lower Bounds for Locally Private Estimation via Communication Complexity*. Proceedings of the Thirty-Second Conference on Learning Theory, PMLR **99**, 1161–1191, 2019. [Official article and full text](https://proceedings.mlr.press/v99/duchi19a.html).

[HK89] T. S. Han and K. Kobayashi, “The strong converse theorem for hypothesis testing,” *IEEE Transactions on Information Theory* **35**(1), 178–180 (1989). DOI: [10.1109/18.42188](https://doi.org/10.1109/18.42188).

[Hayashi09] M. Hayashi, “Discrimination of two channels by adaptive methods and its application to quantum system,” *IEEE Transactions on Information Theory* **55**(8), 3807–3820 (2009). DOI: [10.1109/TIT.2009.2023726](https://doi.org/10.1109/TIT.2009.2023726). Primary full text: [arXiv:0804.0686](https://arxiv.org/html/0804.0686v1), especially Theorem 3, equation (17), and Section IV.

[BVE26] R. Bruno, A. Vandenbroucque, and A. R. Esposito, “Finite-Sample Binary Hypothesis Testing via Rényi Divergences: Strong Converse and Local Privacy,” [arXiv:2609.27617v1](https://arxiv.org/html/2609.27617v1), submitted 23 September 2026; the authors report an extended ISIT 2026 version submitted to *IEEE Transactions on Information Theory*. The comparison here uses Section VIII, equations (38)–(43), and its concluding KL-threshold conjecture.
