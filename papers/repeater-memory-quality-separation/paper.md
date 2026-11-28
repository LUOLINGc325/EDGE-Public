# Policy-uniform memory thresholds and raw-quality exponents in unencoded quantum repeater chains

**Weixiang Wen**  
Research manuscript, 28 November 2026.

## Abstract

We study a homogeneous quantum repeater chain with a fixed elementary-generation bandwidth and independent memory dephasing. We allow arbitrary adaptive generation, waiting, discarding and adjacent Bell-swap policies, arbitrarily many storage positions, instantaneous classical communication, deterministic swaps and ideal endpoint memories. We prove a finite-horizon converse by counting the elementary birth-time profiles of delivered pairs. Combining this converse with a regenerative construction gives a necessary and sufficient scale for inverse-polynomial visibility-moment throughput: the per-slot dephasing exponent must satisfy $\beta_n n=O(\log n)$. For every fixed raw visibility threshold and every coherence sequence $\tau_n=1/\beta_n=o(n)$, the logarithm of the optimal raw-output rate, divided by the number of links, converges to $\log p$, where $p$ is the elementary success probability. Thus, at $\tau_n=n/\log n$, an inverse-polynomial flagged hashing benchmark coexists with exponentially small fixed-quality raw-pair throughput. At linear coherence we give explicit excluded and constructive constant regions, leaving the intervening gap unresolved. Replacing dephasing by depolarization changes the conclusion for the summed raw normalized-negativity rate at $n/\log n$ coherence: phase noise permits an inverse-polynomial lower bound, whereas depolarizing noise has an exponential optimum. The raw-output statements apply before endpoint distillation. The temporal-variation statistic, eager swapping construction and Delannoy entropy have prior origins; the contribution is a bound uniform over the admitted policy class and its resource-scale, exact-exponent and noise-model consequences. These are statements about the explicitly restricted unencoded model, not capacities of general quantum networks.

## 1. Question, prior work and scope

Memory noise makes the quality of an elementary entanglement resource depend on how long it waits for its partners. Optimizing a particular cutoff or swap rule therefore does not by itself establish a limit for every controller in a specified operation class. We ask a quantitative question: with the elementary attempt rate fixed, can adaptive scheduling and additional storage positions compensate for a coherence time that grows too slowly with the number of links?

The obstruction associated with imperfect memories is established background. Razavi, Piani and Lütkenhaus [R1] analyzed partial nesting with imperfect memories and obtained exponential degradation without purification. Azuma, Mizutani and Lo [R2] developed general network converses and an application to memory-impaired DLCZ schemes. Their memory application incorporates required heralding storage. Laurenza et al. [R9] studied lossy-node network rate limits and modeled additional memory loss during random waiting in two-link repeater architectures. Thus random-waiting memory limits are also established prior work. We neither claim the first exponential-memory obstruction nor strengthen the general quantum-operation classes of network capacity converses.

The closest analytic setting is the deterministic-swap chain studied by Kamin et al. [R3] and Goodenough, Coopmans and Towsley [R4]. In particular, [R4] already uses the total variation of neighboring elementary generation times, evaluates moments and distributions under swap-ASAP and global cutoff policies, and analyzes binning of the delivered noise. These quantities and constructions are not new here. Finite-chain optimization through Markov decision processes is treated in [R5,R13]. The ideal-storage waiting-time optimum in [R13] addresses a different reward and memory model. Multiplexing can mitigate short memories by increasing the number of generation trials [R6]; our attempt bandwidth is fixed. Encoded architectures, including [R7], use operations outside our model.

Our new object is a finite-time output-counting bound that holds simultaneously for all admitted adaptive controllers. It controls selected histories without asserting that a selected history retains the distribution of an unselected one. The bound determines the optimal inverse-polynomial visibility scale and the exact leading exponent of fixed-quality raw delivery throughout the sublinear-coherence regime. We also derive explicit linear-coherence constant regions from classical Delannoy asymptotics [R10,R11] and compare the two memory channels using the same raw normalized-negativity reward. Neither an optimal action table nor an exact finite-$n$ optimal rate is claimed.

All logarithms are natural unless a subscript $2$ is present. The asymptotic variable $n$ is the number of elementary edges, while the slot duration and $p\in(0,1)$ are fixed. This corresponds to increasing the number of comparable elementary segments. It is not a theorem about refining one fixed-distance fiber into arbitrarily short segments, where both $p$ and the time unit would change.

## 2. Physical and probabilistic model

### Definition 2.1 (sources and controls)

Fix an integer $n\geq1$ and a success probability $p\in(0,1)$. The chain has vertices $0,1,\ldots,n$ and elementary edges $i=1,\ldots,n$. Time is discrete, with slots $t=1,2,\ldots$. On one probability space let

$$
X_{i,t}\sim\operatorname{Bernoulli}(p)
\qquad(i=1,\ldots,n;\ t\geq1)
\tag{2.1}
$$

be mutually independent. These are potential successes. A controller may attempt an edge in a slot or leave it idle. An attempted coordinate with $X_{i,t}=1$ produces one perfect Bell pair, with one physical qubit at each incident vertex. A controller cannot obtain more than one pair at a coordinate or obtain a pair when that coordinate is unsuccessful.

The inventories are empty before slot 1. There is no upper bound on the number of noisy storage positions. A stored pair joins two endpoints of a contiguous chain interval. A permitted Bell swap joins two resource-disjoint adjacent intervals $[a,b]$ and $[b,c]$, consumes their physical qubits at $b$, and produces a pair on $[a,c]$. The other permitted operations are storage, discarding, and virtual Pauli-frame updates. A raw output is the resulting pair on $[0,n]$ at its first declared delivery. A delivered resource cannot be reused.

The controller may depend arbitrarily on the complete available classical history, including generation outcomes, ages and Bell outcomes, and on independent private randomness. It is causal, need not be stationary, and may postpone swaps, restart some or all links, or accumulate an inventory before delivering many outputs. Bell measurements and classical communication are instantaneous and noiseless. Within a slot, successive allowed swaps may be performed in any causally valid order.

Before raw delivery we do not permit filtering, multi-pair purification, quantum error correction, encoded storage, environment observations, noiseless caches, or arbitrary quantum processing other than the specified Bell swaps. Terminal distillation after raw delivery is a separate operation and is not included in the raw-quality count defined below. Merely increasing the number of storage positions does not increase the one-attempt-per-edge-per-slot bandwidth.

### Definition 2.2 (memory channel and state parameter)

Each physical qubit at an internal vertex independently undergoes the Markov phase channel

$$
\mathcal Z_a(A)=\frac{1+e^{-\beta a}}2 A+
\frac{1-e^{-\beta a}}2 ZAZ,
\qquad a\in\mathbb N_0,\quad\beta>0.
\tag{2.2}
$$

Here $a$ is the number of slots for which that qubit has been stored since creation, and $Z=\operatorname{diag}(1,-1)$. Independent noise applies to distinct physical memories and to disjoint Markov increments. The endpoint memories at vertices 0 and $n$ are ideal. The dimensionless single-qubit coherence time is $\tau=1/\beta$; a convention in which a stored pair has a specified coherence time may differ by a factor of two.

Write $|\Phi^\pm\rangle=(|00\rangle\pm|11\rangle)/\sqrt2$. After the known Pauli frame is removed, the phase-Bell family is

$$
\rho_P(v)=\frac{1+v}{2}|\Phi^+\rangle\langle\Phi^+|
+\frac{1-v}{2}|\Phi^-\rangle\langle\Phi^-|,
\qquad0\leq v\leq1.
\tag{2.3}
$$

We call $v$ the visibility. Its fidelity to $\Phi^+$ is $(1+v)/2$. The parameter of an output is determined by its public generation and measurement history, not by unobserved realizations of the phase noise.

### Definition 2.3 (rate functionals)

For an admitted policy $\pi$, let $\mathcal O_T^\pi$ be the raw outputs delivered by the end of slot $T$. For fixed $s>0$ and $v_*\in(0,1)$ define

$$
R_{s,T}^{\pi}=\frac1T\mathbb E\sum_{o\in\mathcal O_T^\pi}V_o^s,
\qquad
H_{v_*,T}^{\pi}=\frac1T\mathbb E\sum_{o\in\mathcal O_T^\pi}
\mathbf1\{V_o\geq v_*\}.
\tag{2.4}
$$

The optimal long-run values are

$$
R_s^*(n,\beta)=\sup_\pi\limsup_{T\to\infty}R_{s,T}^{\pi},
\qquad
H_{v_*}^*(n,\beta)=\sup_\pi\limsup_{T\to\infty}H_{v_*,T}^{\pi}.
\tag{2.5}
$$

Policies may vary with $n$. Every converse below is already uniform at finite $T$, so it does not rely on interchanging a limit with a supremum. The constructive policies have actual limiting expected rates. The quality threshold is on a raw pair, before pooling or distilling outputs.

## 3. From physical histories to elementary lineages

### Lemma 3.1 (Bell swapping and public outcomes)

Two independent phase-Bell pairs with visibilities $u,v$, swapped at their common vertex, produce $\rho_P(uv)$ after Pauli-frame correction. Every Bell outcome has probability $1/4$, independently of the hidden phase labels. Conditional on the full public history, live resource-disjoint pairs remain a product of phase-Bell states.

**Proof.** Use binary labels and define

$$
|B_{a,b}\rangle=2^{-1/2}\sum_{x\in\{0,1\}}
(-1)^{bx}|x,x\mathbin\oplus a\rangle.
\tag{3.1}
$$

In particular $B_{0,0}=\Phi^+$ and $B_{0,1}=\Phi^-$. For fixed hidden phase labels $z,w$ on pairs $A B$ and $C D$, contraction of $B C$ against Bell outcome $(a,b)$ gives

$$
(I_A\otimes\langle B_{a,b}|_{BC}\otimes I_D)
(|B_{0,z}\rangle_{AB}\otimes|B_{0,w}\rangle_{CD})
=\frac{(-1)^{aw}}2|B_{a,z\oplus w\oplus b}\rangle_{AD}.
\tag{3.2}
$$

The norm squared is $1/4$ for every $z,w$. The known $(a,b)$ frame can therefore be removed, leaving hidden phase $z\oplus w$. Independent hidden signs have mean product $uv$. Averaging proves the state formula and also shows that selecting or conditioning on a Bell outcome does not reveal a phase label.

Initially all resources are independent. Independent generation and storage preserve product form. A Bell measurement replaces two factors by one factor with the uniform probability just computed; discarding removes a factor. Conditional choices by a controller only choose which of these operations is applied to the state specified by the already known history. Induction over the finite nontrivial events by time $T$ proves the last assertion. There are at most $nT$ elementary resources and each swap or discard consumes resources, so infinitely many nontrivial operations cannot occur within a finite horizon. $\square$

### Lemma 3.2 (lineage, storage and non-reuse)

Every raw output has exactly one elementary ancestor on every edge, with birth times $t=(t_1,\ldots,t_n)$. If $s_i$ is the Bell-measurement time at internal vertex $i$ in this output's ancestry, then

$$
s_i\geq\max(t_i,t_{i+1}),\qquad
S_o=\sum_{i=1}^{n-1}(2s_i-t_i-t_{i+1}),\qquad
V_o=e^{-\beta S_o}\leq e^{-\beta D(t)},
\tag{3.3}
$$

where

$$
D(t)=\sum_{i=1}^{n-1}|t_{i+1}-t_i|.
\tag{3.4}
$$

Different outputs cannot have the same birth-time tuple. Moreover, pathwise,

$$
|\mathcal O_T^\pi|\leq\sum_{t=1}^T X_{1,t}.
\tag{3.5}
$$

**Proof.** Represent a live pair by its swap tree. A leaf is a single elementary edge. Joining adjacent intervals takes the disjoint union of their leaf resources. Induction shows that an interval $[a,c]$ contains one ancestral resource for each of its edges. Its internal cuts occur exactly once: the cut of its final swap and the internal cuts of its two children partition the cuts in the interval.

At cut $i$, the two consumed physical qubits are the internal halves originating from edges $i$ and $i+1$. Earlier swaps at other vertices do not recreate or refresh those physical qubits. Thus they have ages $s_i-t_i$ and $s_i-t_{i+1}$ when consumed, both nonnegative. Equation (2.2) and Lemma 3.1 multiply their coherence factors, which gives the equality for $V_o$. The elementary inequality $2s_i-t_i-t_{i+1}\geq|t_{i+1}-t_i|$ gives the bound.

A physical resource consumed by one swap tree cannot enter another delivered tree. There is at most one resource at each coordinate $(i,t)$. Hence an entire tuple cannot be used twice, and the edge-1 ancestor injects outputs into successful edge-1 coordinates. This proves (3.5), including when a controller delivers a large old inventory in one slot. $\square$

### Lemma 3.3 (attaining the variation cost)

For any fixed collection of one available elementary pair on every edge, the schedule that measures vertex $i$ at $s_i=\max(t_i,t_{i+1})$ is admissible and has $S_o=D(t)$.

**Proof.** At that time its two incident physical qubits exist. If neighboring swaps have already occurred, the two qubits terminate the left and right connected components of the generated path. These components are adjacent and resource-disjoint. Thus the swap is still allowed. Measurements at different vertices use disjoint physical qubits and commute; any ordering resolves simultaneous events. All required Pauli outcomes are known at completion because classical communication is instantaneous. Endpoints incur no additional storage noise. Substitution into (3.3) gives equality. $\square$

The variation identity for eager swapping is consistent with [R3,R4]. Lemma 3.2 is used here for arbitrary admitted schedules and all their output lineages, not only the first-success batch.

## 4. Counting birth-time profiles

### Lemma 4.1 (integer variation ball)

For $m,K\in\mathbb N_0$, let

$$
B_{m,K}=\#\{d\in\mathbb Z^m:\ \textstyle\sum_j|d_j|\leq K\}.
\tag{4.1}
$$

With the usual empty-vector convention,

$$
B_{m,K}=\sum_{r=0}^{\min(m,K)}2^r\binom mr\binom Kr.
\tag{4.2}
$$

If $a_{m,k}$ counts the vectors of norm exactly $k$, then $a_{m,0}=1$ and

$$
a_{m,k}=\sum_{r=1}^{\min(m,k)}2^r\binom mr\binom{k-1}{r-1}\quad(k\geq1),
\qquad
\sum_{k=0}^\infty a_{m,k}z^k=A(z)^m,\quad
A(z)=\frac{1+z}{1-z}\quad(0< z< 1).
\tag{4.3}
$$

Consequently,

$$
B_{m,K}\leq z^{-K}A(z)^m.
\tag{4.4}
$$

**Proof.** Choose the $r$ nonzero coordinates, their signs, and positive magnitudes. Magnitudes summing to $k$ have $\binom{k-1}{r-1}$ compositions; magnitudes summing to at most $K$ have $\binom Kr$ possibilities by adjoining the unused nonnegative remainder. The zero vector gives the $r=0$ term. Each signed coordinate contributes $1+2\sum_{j\geq1}z^j=A(z)$. Absolute convergence and the finite product give (4.3). For $k\leq K$, $z^k\geq z^K$; compare the partial sum with the full nonnegative series to obtain (4.4). These are classical integer-ball counts, equal to the Delannoy numbers [R10,R11]; no novelty is asserted for the enumerative identity itself. $\square$

### Lemma 4.2 (translation anchor and adaptive selection)

For $T\geq1$, the number of tuples $t\in\{1,\ldots,T\}^n$ with $D(t)\leq K$ is at most $T B_{n-1,K}$. For every admitted policy, the expected number of its outputs by $T$ with $D(t)\leq K$ is at most

$$
T p^n B_{n-1,K}.
\tag{4.5}
$$

**Proof.** Prescribe increments $d_i=t_{i+1}-t_i$ and maximum $h=\max_i t_i$. Put $c_1=0$ and $c_j=\sum_{i< j}d_i$. Then the only possible tuple is

$$
t_j=h+c_j-\max_\ell c_\ell.
\tag{4.6}
$$

Thus increments and the maximum determine one tuple, even when the maximum is attained several times. A translated coordinate may be less than 1, which only removes tuples. There are $T$ choices of $h$ and $B_{n-1,K}$ choices of increments.

For a fixed deterministic tuple $t$, the event that the controller delivers a pair with that tuple is contained in $\{X_{i,t_i}=1\ \forall i\}$. The latter event has probability $p^n$, by independence of distinct edge-slot coordinates. Lemma 3.2 says that at most one output has this tuple. Sum these indicator bounds over the deterministic set of tuples. There is no independence assertion about the controller-selected tuple or about different tuples. This argument also bounds a noncausal resource-packing oracle that sees the entire success array but not hidden memory errors. $\square$

## 5. A converse uniform over policies and finite horizons

### Theorem 5.1 (finite-horizon moment and quality bounds)

For every admitted $\pi$, every $T\geq1$, every integer $K\geq0$, and every $s>0$,

$$
R_{s,T}^{\pi}\leq
\min\left\{p,\ p^n B_{n-1,K}+p e^{-s\beta(K+1)}\right\}.
\tag{5.1}
$$

If $\ell_* =\log(1/v_*)$ and $K_* =\lfloor\ell_*/\beta\rfloor$, then

$$
H_{v_*,T}^{\pi}\leq\min\{p,\ p^n B_{n-1,K_*}\}.
\tag{5.2}
$$

These inequalities hold for the corresponding optimal long-run values.

**Proof.** Split outputs according to whether their lineage variation is at most $K$. A low-variation output contributes at most 1; Lemma 4.2 bounds their expected number. A high-variation output has integer variation at least $K+1$, hence contributes at most $e^{-s\beta(K+1)}$ by Lemma 3.2. Bound the expected number of all outputs by $pT$ using (3.5). This gives (5.1); the separate resource bound gives its minimum with $p$.

For (5.2), $V_o\geq v_*$ and $V_o\leq e^{-\beta D(t)}$ imply $D(t)\leq\ell_*/\beta$, hence $D(t)\leq K_*$. Apply Lemma 4.2. The inequalities are independent of $T$ and the policy, so taking the prescribed limsup and then supremum preserves them. $\square$

### Corollary 5.2 (explicit exponential envelope)

Fix $p\in(0,1)$, and define

$$
z_p=\frac{1-p}{2(1+p)},\quad
A_p=\frac{1+z_p}{1-z_p},\quad
b_p=-\log(pA_p),\quad
\varepsilon_p=\frac{b_p}{2\log(1/z_p)}.
\tag{5.3}
$$

These constants satisfy $0< z_p< 1$, $A_p>1$, and $b_p,\varepsilon_p>0$. Uniformly in $n\geq1$, $\beta>0$ and the finite horizon,

$$
R_{s,T}^{\pi}\leq
A_p^{-1} e^{-b_p n/2}+p e^{-s\beta\varepsilon_p n},
\qquad
R_s^*(n,\beta)\leq
A_p^{-1} e^{-b_p n/2}+p e^{-s\beta\varepsilon_p n}.
\tag{5.4}
$$

**Proof.** Here $A_p=(3+p)/(1+3p)$, and $pA_p< 1$ follows from $p^2< 1$. Use $K=\lfloor\varepsilon_p n\rfloor$ in (5.1) and (4.4). Since $K\leq\varepsilon_p n$,

$$
p^n B_{n-1,K}
\leq A_p^{-1}\exp\{n[\log p+\log A_p+
\varepsilon_p\log(1/z_p)]\}
=A_p^{-1}e^{-b_p n/2}.
$$

Also $K+1>\varepsilon_p n$. This direction of the floor inequality is important when $\beta$ itself varies with $n$: it introduces no $\beta$-dependent prefactor. $\square$

The constants in (5.4) are explicit convenient constants, not claimed optimal exponents.

## 6. A constructive lower bound

### Lemma 6.1 (first-success moments)

Let $G_1,\ldots,G_n$ be independent geometric variables on $\{1,2,\ldots\}$ with success probability $p$, and put $L_n=\max_iG_i$. For two independent variables $G,G'$ with this same law, set

$$
d_p:=\mathbb E|G-G'|=\frac{2(1-p)}{p(2-p)},\qquad
\mathbb E D(G)=(n-1)d_p,
\tag{6.1}
$$

and

$$
\mathbb E L_n\leq
\left\lceil\frac{\log n}{-\log(1-p)}\right\rceil+\frac1p
=:M_p(n).
\tag{6.2}
$$

**Proof.** The minimum of two such geometric variables has success probability $1-(1-p)^2=p(2-p)$. Use $|G-G'|=G+G'-2\min(G,G')$ and $\mathbb E G=\mathbb E G'=1/p$ to obtain (6.1). Linearity of expectation does not require independence of neighboring differences.

For (6.2), $\mathbb P(L_n>t)\leq\min\{1,n(1-p)^t\}$ for $t\in\mathbb N_0$. Sum the tail from $0$ to $a-1$ by 1 and from $a$ onward geometrically, where $a=\lceil\log n/[-\log(1-p)]\rceil$. Since $n(1-p)^a\leq1$, the tail is at most $1/p$. The case $n=1$ has $a=0$ and is included. $\square$

### Lemma 6.2 (regenerative policy and expected rate)

Start each batch with empty inventories. Generate all edges in parallel until their first success, leave a successful edge idle for the rest of the batch, and perform every local Bell measurement as soon as its two incident elementary qubits exist. After the batch completes, begin a new batch in the next slot. Its cycle length is $L_n$ and its delivered visibility is $e^{-\beta D(G)}$. For any bounded nonnegative reward $w$ of that delivered pair, its limiting expected reward per slot is

$$
\frac{\mathbb E w}{\mathbb E L_n}.
\tag{6.3}
$$

**Proof.** Lemma 3.3 gives the visibility and admissibility. The end of a batch is a stopping time for the independent slot vectors. Conditioning on each possible finite ending time shows that subsequent slot vectors have the original independent law. Hence successive pairs of cycle length and reward are independent and identically distributed. Reward and length within a cycle need not be independent.

For completeness, let $L^{(j)},W^{(j)}$ be the cycle pairs, $S_k=\sum_{j=1}^kL^{(j)}$, and $N_T=\max\{k:S_k\leq T\}$. The strong law applied separately to lengths and rewards gives $S_k/k\to\mathbb E L_n$ and $k^{-1}\sum_{j\leq k}W^{(j)}\to\mathbb E w$ almost surely. Since $S_{N_T}\leq T< S_{N_T+1}$, $N_T/T\to1/\mathbb E L_n$. Their product gives the almost-sure reward rate. If $w\leq C$, the completed reward divided by $T$ is at most $C$, because $L^{(j)}\geq1$ and $N_T\leq T$. Dominated convergence gives the expected limit (6.3). $\square$

### Theorem 6.3 (moment achievability)

For every $s>0$,

$$
R_s^*(n,\beta)\geq
\max\left\{p^n,
\frac{e^{-s\beta d_p(n-1)}}{\mathbb E L_n}\right\}
\geq
\frac{e^{-s\beta d_p(n-1)}}{M_p(n)}.
\tag{6.4}
$$

**Proof.** The regenerative policy and Jensen's inequality for the convex function $x\mapsto e^{-s\beta x}$ give

$$
\frac{\mathbb E e^{-s\beta D(G)}}{\mathbb E L_n}
\geq\frac{e^{-s\beta\mathbb E D(G)}}{\mathbb E L_n}.
$$

This is a lower bound, not the substitution of a mean inside an exponential as an equality. For the other lower bound, discard all resources at the end of any slot in which not every edge succeeds. A slot with all $n$ successes has probability $p^n$ and produces one perfect raw output by instantaneous swaps, with no storage cost. $\square$

## 7. The optimal scale for polynomial moment yield

An eventually inverse-polynomial rate sequence means that there exist $a>0$, $c>0$ and $N$ such that the rate is at least $c n^{-a}$ for every $n\geq N$. These constants are independent of $n$; they may depend on the fixed parameters and on the rate sequence under consideration.

### Theorem 7.1 (necessary and sufficient coherence scale)

Fix $p\in(0,1)$ and $s>0$. For any positive sequence $\beta_n$, the following are equivalent:

1. $R_s^*(n,\beta_n)$ has an eventual inverse-polynomial lower bound.
2. A sequence of admitted policies with actual limiting expected rates achieves such a bound.
3. $\beta_n n=O(\log n)$.

Equivalently, the coherence requirement for this notion of polynomial moment yield is $\tau_n=\Omega(n/\log n)$. Moreover, if $\beta_n n/\log n\to\infty$, every policy family has superpolynomially small moment throughput.

**Proof.** If $\beta_n n\leq B\log n$ eventually, (6.4) gives an explicit regenerative rate at least $n^{-s d_pB}/M_p(n)$. For fixed $p$, $M_p(n)=O(\log n)$, so this rate has an eventual inverse-polynomial lower bound. This proves 3 implies 2, and 2 implies 1 is immediate.

Suppose 1 holds with lower bound $c n^{-a}$. The first term of (5.4) is at most $c n^{-a}/2$ for all sufficiently large $n$. Hence $p e^{-s\varepsilon_p\beta_n n}\geq c n^{-a}/2$, and taking logarithms gives

$$
\beta_n n\leq\frac{a\log n+\log(2p/c)}{s\varepsilon_p}.
$$

Thus 1 implies 3. If the ratio in the final claim tends to infinity, multiplying each term in (5.4) by any fixed power of $n$ gives a limit of zero. The same upper bound applies to every policy family. $\square$

If $\beta_n n/\log n$ is only unbounded, rather than tending to infinity, the conclusion is the failure of a uniform eventual inverse-polynomial lower bound. Superpolynomial convergence along the entire sequence need not follow. This qualification covers oscillating coherence schedules.

## 8. The exact raw-quality exponent below linear coherence

### Lemma 8.1 (sublinear profile budgets)

If $K_n\in\mathbb N_0$ and $K_n=o(n)$, then

$$
\log B_{n-1,K_n}=o(n).
\tag{8.1}
$$

**Proof.** For each fixed $0< z< 1$, (4.4) gives

$$
0\leq\frac{\log B_{n-1,K_n}}n
\leq\frac{K_n}n\log(1/z)+\frac{n-1}n\log A(z).
$$

Its limsup is at most $\log A(z)$. Let $z$ decrease to zero; $A(z)\to1$. This order of limits avoids any unproved estimate uniform in a moving tilt. $\square$

### Theorem 8.2 (optimal raw-output exponent)

Fix $p\in(0,1)$ and $v_*\in(0,1)$. At every $n$ and $\beta>0$,

$$
p^n\leq H_{v_*}^*(n,\beta)
\leq\min\{p,\ p^nB_{n-1,\lfloor\tau\ell_*\rfloor}\}.
\tag{8.2}
$$

For every positive sequence $\tau_n=o(n)$,

$$
\lim_{n\to\infty}\frac1n\log H_{v_*}^*(n,1/\tau_n)=\log p.
\tag{8.3}
$$

**Proof.** The upper bound is Theorem 5.1. The all-successes-in-one-slot policy used in Theorem 6.3 gives the lower bound with visibility 1. The threshold budget $\lfloor\tau_n\ell_*\rfloor$ is $o(n)$. Apply Lemma 8.1 to the logarithms of (8.2). $\square$

Thus sublinear coherence does not improve the leading exponential rate of fixed-quality raw delivery over the simultaneous-success strategy. It can improve prefactors or subexponential factors, which are not determined here. This is not a claim that the simultaneous-success policy is exactly optimal at finite $n$.

### Corollary 8.3 (two different rate requirements)

Set $\tau_n=n/\log n$ for $n\geq2$. Then every fixed positive visibility moment has an attainable inverse-polynomial rate, while every fixed raw visibility threshold $v_*\in(0,1)$ has optimal throughput

$$
H_{v_*}^*(n,1/\tau_n)=\exp\{n\log p+o(n)\}.
\tag{8.4}
$$

**Proof.** Apply Theorems 7.1 and 8.2. $\square$

## 9. A flagged hashing-score benchmark

Define a scalar reward for a known phase-Bell visibility by

$$
g(v)=1-h_2\!\left(\frac{1-v}{2}\right),\qquad
h_2(x)=-x\log_2x-(1-x)\log_2(1-x),
\tag{9.1}
$$

using $0\log 0=0$. The familiar ideal asymptotic hashing interpretation of this expression is cited operational background [R8]. In this manuscript the functional being optimized is explicitly the sum of the individual flag-resolved scores, not an unrestricted secret-key or quantum capacity. Finite-key security and general endpoint collective-processing optimality are outside the claims.

### Lemma 9.1 (quadratic comparison)

For $0\leq v\leq1$,

$$
\frac{v^2}{2\log2}\leq g(v)\leq v^2.
\tag{9.2}
$$

**Proof.** For $0\leq v< 1$, differentiate (9.1), expand the absolutely convergent logarithm series and integrate from zero to obtain

$$
g(v)=\frac1{\log2}\sum_{k=1}^\infty
\frac{v^{2k}}{(2k)(2k-1)}.
\tag{9.3}
$$

Continuity of binary entropy at its endpoints and monotone convergence extend this nonnegative series to $v=1$, where $g(1)=1$. The first term gives the lower bound. For the upper bound, use $v^{2k}\leq v^2$ and the coefficient sum $\sum_{k\geq1}[(2k)(2k-1)]^{-1}=\log2$. Both endpoints are included. $\square$

### Theorem 9.2 (hashing-score scale and interpretation)

Let $J^*$ be defined as in (2.5), with reward $g(V_o)$. Then

$$
\frac{R_2^*(n,\beta)}{2\log2}\leq J^*(n,\beta)
\leq R_2^*(n,\beta).
\tag{9.4}
$$

Consequently $J^*(n,\beta_n)$ has an eventual inverse-polynomial lower bound if and only if $\beta_n n=O(\log n)$.

**Proof.** Apply (9.2) to every output, sum, take expectations, limsups and suprema. Positive scalar factors commute with these operations. Theorem 7.1 with $s=2$ gives the equivalence. The explicit regenerative policy achieves the resulting inverse-polynomial lower bound. $\square$

For that policy at each fixed $n$, successive completed cycles are independent. Their integer storage costs form countably many public visibility classes. Restricting to finitely many classes and applying the cited asymptotic hashing construction separately gives the corresponding truncated average score per cycle. Increasing the truncation recovers the full score by monotone convergence. This supplies a conventional ideal-asymptotic achievability interpretation for the construction, with perfect terminal storage and asymptotically many repetitions. It is not a new proof of the hashing coding theorem.

In particular, terminal distillation can turn many low-visibility phase-Bell pairs into fewer high-fidelity pairs. Such processed outputs must not be counted by $H^*$: the elementary one-lineage-per-output property used in its proof no longer applies after a multi-pair transformation.

## 10. Quantitative regions at linear coherence

The counting function in Section 4 is a classical Delannoy number, and its radial logarithmic asymptotic is known [R10,R11]. We include a proof in the present variables to make the later network bounds self-contained. This section does not claim a new enumerative asymptotic.

### Lemma 10.1 (classical profile entropy)

Define $h(0)=0$ and, for $\kappa>0$,

$$
h(\kappa)=\operatorname{arsinh}\kappa+
\kappa\operatorname{arsinh}(1/\kappa).
\tag{10.1}
$$

For every integer sequence $K_m\geq0$ with $K_m/m\to\kappa\geq0$,

$$
\lim_{m\to\infty}\frac{\log B_{m,K_m}}m=h(\kappa).
\tag{10.2}
$$

**Proof.** The case $\kappa=0$ is Lemma 8.1 with an immaterial change of index. For $\kappa>0$, (4.4) gives an upper limit at most $\log A(z)-\kappa\log z$ for every fixed $z\in(0,1)$. The derivative vanishes exactly when $2z/(1-z^2)=\kappa$. This left side is strictly increasing from zero to infinity, so the unique minimizer is

$$
z_\kappa=\frac{\kappa}{1+\sqrt{1+\kappa^2}}.
\tag{10.3}
$$

The expression tends to infinity at either endpoint $z=0,1$. Substitution gives $\log A(z_\kappa)=\operatorname{arsinh}\kappa$ and $-\log z_\kappa=\operatorname{arsinh}(1/\kappa)$, proving the claimed upper bound.

For a lower bound, fix $0< \mu< \kappa$ and let $z=z_\mu$. Give each integer $d$ probability $z^{|d|}/A(z)$, independently in $m$ coordinates. Its absolute value has mean $2z/(1-z^2)=\mu$ and finite variance, by the convergent differentiated geometric series. Choose $0< \delta< \min\{\mu,\kappa-\mu\}$. The event

$$
E_m=\left\{m(\mu-\delta)\leq\sum_j|d_j|\leq m(\mu+\delta)\right\}
$$

has probability tending to one by the weak law of large numbers. For all sufficiently large $m$ it lies within the radius $K_m$. Every vector in this event has probability at most $z^{m(\mu-\delta)}/A(z)^m$, since $0< z< 1$. Therefore

$$
B_{m,K_m}\geq\#E_m\geq
\mathbb P(E_m) A(z)^m z^{-m(\mu-\delta)}.
\tag{10.4}
$$

Taking the lower limit of logarithms divided by $m$, then letting $\delta\downarrow0$ and $\mu\uparrow\kappa$, gives $h(\kappa)$. Continuity on $(0,\infty)$ follows from (10.1); continuity at zero follows from $\kappa\log(1/\kappa)\to0$. This proves (10.2). $\square$

### Lemma 10.2 (concentration of the constructive variation)

For the geometric batch of Section 6, put

$$
u_p=\frac{2(1-p)}{p^2}.
$$

Then, for $n\geq2$,

$$
\operatorname{Var}(D(G))\leq3(n-1)u_p,
\qquad
\frac{D(G)}{n-1}\longrightarrow d_p
\quad\text{in probability}.
\tag{10.5}
$$

**Proof.** Write $Y_i=|G_{i+1}-G_i|$. Nonadjacent $Y_i,Y_j$ are independent because their underlying geometric coordinates are disjoint. The geometric variance is $(1-p)/p^2$, so $\mathbb E Y_i^2=\mathbb E(G_{i+1}-G_i)^2=u_p$. Hence $\operatorname{Var}(Y_i)\leq u_p$, and Cauchy--Schwarz gives $|\operatorname{Cov}(Y_i,Y_{i+1})|\leq u_p$. Summing the $n-1$ variances and at most $n-2$ adjacent covariance pairs gives $\operatorname{Var}(D)\leq(n-1)u_p+2(n-2)u_p\leq3(n-1)u_p$. Chebyshev's inequality and (6.1) prove convergence in probability. $\square$

### Theorem 10.3 (excluded and constructive constant regions)

Fix $v_*\in(0,1)$, write $\ell_*=\log(1/v_*)$, and take $\tau_n=cn$ for a constant $c>0$. Let $\kappa_p$ be the unique positive solution of $h(\kappa_p)=-\log p$. Then

$$
\limsup_{n\to\infty}\frac1n\log H_{v_*}^*(n,1/(cn))
\leq\min\{0,\log p+h(c\ell_*)\}.
\tag{10.6}
$$

In particular, every policy has an exponential raw-quality upper bound if $c\ell_*< \kappa_p$. If $c\ell_*>d_p$, the regenerative policy gives

$$
H_{v_*}^*(n,1/(cn))\geq
\frac{1-o(1)}{\mathbb E L_n}
=\Omega(1/\log n).
\tag{10.7}
$$

The constants satisfy $0< \kappa_p< d_p$. The implicit lower-bound constant may depend on the fixed $p,c,v_*$. The region between these two strict inequalities, including the boundary equalities, is not resolved by this theorem.

**Proof.** Apply Lemma 10.1 with $m=n-1$ and $K_m=\lfloor cn\ell_*\rfloor$ to (8.2). Since $m/n\to1$ and $K_m/m\to c\ell_*$, its exponential term gives (10.6). The separate bound $H^*\leq p$ supplies the zero in the minimum. If the right side is strictly negative, one can choose a strictly negative constant above it and obtain a uniform eventual exponential upper bound.

For the lower bound, a batch qualifies exactly when $D(G)\leq cn\ell_*$. If $c\ell_*>d_p$, Lemma 10.2 shows this event has probability tending to one. Apply Lemma 6.2 with its indicator as reward and use (6.2). No independence between batch duration and acceptance is required.

For existence and uniqueness of $\kappa_p$, differentiation of (10.1) gives $h'(\kappa)=\operatorname{arsinh}(1/\kappa)>0$; moreover $h(0)=0$ and $h(\kappa)\to\infty$. To compare $\kappa_p$ and $d_p$, put $r=1-p$. Direct calculation gives $2r/(1-r^2)=d_p$, so $r$ is the minimizing tilt for $h(d_p)$. Consequently

$$
h(d_p)=\log\frac{2-p}{p}-d_p\log(1-p)>-\log p.
$$

Strict monotonicity yields $\kappa_p< d_p$. $\square$

For example, when $p=v_*=1/2$, the excluded region is $c< 0.3087781623$, whereas the batch construction proves (10.7) for $c>1.9235933879$. These rounded values are evaluations of (10.1), not empirical phase transitions. Fixed-quality polynomial throughput requires at least a linear coherence order; a sufficiently large linear coefficient is sufficient. It would be incorrect to replace these statements by an equivalence with the bare condition $\tau_n=\Omega(n)$, which allows excluded small coefficients. More generally, eventual polynomial raw-quality yield forces $\liminf_n \tau_n/n\geq\kappa_p/\ell_*$: a subsequence uniformly below this constant contradicts (10.6)'s argument applied on that subsequence.

## 11. The same raw entanglement reward under two noise models

A visibility moment is a useful scalar reward, but its entanglement meaning can depend on the noise channel. This section compares phase damping and depolarization using exactly the same functional of the delivered density matrix. It makes no statement about optimal terminal multi-pair distillation.

### Definition 11.1 (depolarizing model and normalized negativity)

In the alternative model replace (2.2), on every internal physical qubit, by

$$
\mathcal D_a(A)=e^{-\beta a}A+
(1-e^{-\beta a})\frac{\operatorname{Tr}A}{2}I_2.
\tag{11.1}
$$

All controls, independent Markov increments, bandwidth and ideal endpoint assumptions are unchanged. The output family is

$$
\rho_D(v)=v|\Phi^+\rangle\langle\Phi^+|+(1-v)I_4/4.
\tag{11.2}
$$

This two-qubit isotropic family is locally unitarily equivalent to the usual Werner family. For either family define the normalized negativity, twice the conventional negativity [R12], by

$$
\nu(\rho)=\|\rho^{\Gamma}\|_1-1,
\tag{11.3}
$$

where $\Gamma$ transposes the second qubit and the trace norm is the sum of singular values. Let $N_P^*$ and $N_D^*$ be the optimal summed raw rewards per slot, defined by the same expectation--limsup--supremum order as (2.5), for the phase and depolarizing models respectively. These definitions do not assert additivity of a many-pair entanglement measure: the reward is expressly the sum over individual raw outputs.

### Lemma 11.2 (depolarizing lineage and raw entanglement formulas)

The depolarizing model has the same lineage parameter $V_o=e^{-\beta S_o}$ and the same bound $V_o\leq e^{-\beta D(t)}$. Bell outcomes are uniform and independent of hidden Pauli labels. For $0\leq v\leq1$,

$$
\nu(\rho_P(v))=v,
\qquad
\nu(\rho_D(v))=\max\{0,(3v-1)/2\}.
\tag{11.4}
$$

Moreover $\rho_D(v)$ is entangled exactly when $v>1/3$.

**Proof.** Using the labels of (3.1), a pure input $B_{r,s}$ and $B_{u,w}$ with measurement result $(a,b)$ contracts to

$$
\frac{(-1)^{w(r\oplus a)+br}}2
|B_{r\oplus a\oplus u,\,s\oplus b\oplus w}\rangle.
\tag{11.5}
$$

All labels in (11.5) are bits. This identity follows by setting the second input's summation bit to $x\oplus r\oplus a$ in (3.1). Its squared norm is $1/4$ for all labels, and the known measurement frame removes $a,b$, leaving the XOR of the input error labels. The Bell probabilities of $\rho_D(q)$ are $a_q=(1+3q)/4$ at $(0,0)$ and $b_q=(1-q)/4$ at each other label. Convolution under XOR gives probability $a_q a_{q'}+3b_q b_{q'}=(1+3qq')/4$ at zero and $(1-qq')/4$ at each other label. Thus a corrected swap multiplies real visibilities. Applying (11.1) to either half of (11.2) multiplies its visibility by $e^{-\beta a}$, because the other marginal is $I_2/2$. The event induction and storage accounting of Lemmas 3.1--3.2 now apply verbatim with Pauli labels.

In the ordered computational basis $00,01,10,11$, the partial transpose of $\rho_P(v)$ has eigenvalues $1/2,1/2,v/2,-v/2$. The partial transpose of $\rho_D(v)$ has eigenvalues $(1+v)/4$ with multiplicity three and $(1-3v)/4$ with multiplicity one. Taking the sum of their absolute values proves (11.4), since these matrices are Hermitian.

For clarity, the separability threshold does not require an unproved converse to the positive-partial-transpose criterion. Let $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$ and $|\pm i\rangle=(|0\rangle\pm i|1\rangle)/\sqrt2$. Direct expansion shows that $\rho_D(1/3)$ is the equally weighted mixture of the six product projectors on

$$
|00\rangle,\quad|11\rangle,\quad|++\rangle,\quad|--\rangle,
\quad|{+i},{-i}\rangle,\quad|{-i},{+i}\rangle.
\tag{11.6}
$$

For $0\leq v\leq1/3$, write $\rho_D(v)=3v\rho_D(1/3)+(1-3v)I_4/4$, which is a convex mixture of product states. For $v>1/3$ its partial transpose has a negative eigenvalue. Every product-state projector stays positive under partial transpose, and so does every convex mixture; thus such a state cannot be separable. $\square$

### Theorem 11.3 (noise-model separation in the raw negativity rate)

For $\tau=1/\beta>0$ put

$$
K_{\rm ent}=\lceil\tau\log3\rceil-1.
\tag{11.7}
$$

Then

$$
N_P^*(n,\beta)=R_1^*(n,\beta),
\qquad
p^n\leq N_D^*(n,\beta)
\leq\min\{p,\ p^n B_{n-1,K_{\rm ent}}\}.
\tag{11.8}
$$

For every positive $\tau_n=o(n)$,

$$
\lim_{n\to\infty}\frac1n\log N_D^*(n,1/\tau_n)=\log p.
\tag{11.9}
$$

In particular, at $\tau_n=n/\log n$ for $n\geq2$ the optimal phase-noise reward admits an inverse-polynomial lower bound, while the optimal depolarizing-noise reward has exponential rate $\log p$. If instead $\tau_n=cn$ with $c>d_p/\log3$, the depolarizing model also has $N_D^*=\Omega(1/\log n)$, with a constant depending on the fixed $p,c$.

**Proof.** The phase identity follows pointwise from (11.4). In the depolarizing case $0\leq\nu(\rho_D(V))\leq\mathbf1\{V>1/3\}$. A positive reward therefore implies $e^{-\beta D(t)}>1/3$, or the strict inequality $D(t)< \tau\log3$. Because $D(t)$ is an integer, this is precisely $D(t)\leq\lceil\tau\log3\rceil-1$. In particular, rounding down without subtracting one when $\tau\log3$ is an integer would not give the exact threshold. Lemma 4.2 bounds the expected number of eligible lineages, and (3.5) gives the separate resource bound. The simultaneous-success policy produces a Bell state with $\nu=1$, giving the lower bound. When $\tau_n=o(n)$, $K_{\rm ent}=o(n)$, and Lemma 8.1 proves (11.9).

At $\tau_n=n/\log n$, use Theorem 7.1 for $N_P^*=R_1^*$ and (11.9) for $N_D^*$. For the final assertion, choose $v_0\in(1/3,1)$ with $c\log(1/v_0)>d_p$, which is possible exactly under the stated strict inequality. By Lemma 10.2 the eager batch has $V\geq v_0$ with probability tending to one. Its reward is then at least $(3v_0-1)/2>0$. Lemma 6.2 and (6.2) give the inverse-logarithmic lower bound. $\square$

The change of channel therefore matters even when both models assign the same decay parameter to the same physical storage cost. The distinction is in the raw-state reward and entanglement threshold. Equation (11.9) is not an upper bound on an arbitrary protocol that processes several raw pairs together before its declared output.

## 12. Boundaries and what is not determined

The argument assumes independent potential generation coordinates, a fixed $p\in(0,1)$, one attempted pair per edge per slot, uniform independent Markov memory noise, resource-disjoint adjacent-subchain swaps and empty initial inventories. An arbitrary initial entangled stock is not covered by the finite-$T$ formula. More source attempts, purification, encoding, noiseless auxiliary storage, correlated noise or environmental side information change the problem. The numerical constants in the exponential envelope are not optimized. The exact optimal rate at finite $n$, its subexponential factor and the critical constant at coherence $\tau_n$ proportional to $n$ remain undetermined. Section 10 bounds that constant but does not close the gap.

Simple degenerate limits are consistent. If $p=0$ there are no outputs. If $p=1$, every slot gives a perfect pair by immediate swapping. For $n=1$, each elementary success is already an endpoint pair, so all the optimal long-run rate functionals above equal $p$. If $\beta=0$, match the $k$th elementary success on every edge and swap as soon as that matched set is available. By time $T$ this delivers $\min_i\sum_{t\leq T}X_{i,t}$ perfect pairs. For fixed $n$, the strong law and bounded convergence give long-run rate $p$, saturating the resource bound. These observations are boundary statements, not substitutions into formulas containing $1/\beta$ or $\log(1-p)$.

Our converses identify a bandwidth-constrained stochastic synchronization obstruction within a stated operation class. They neither rule out scalable encoded repeaters nor compare unrelated hardware models under unequal resources.

## References and access scope

[R1] M. Razavi, M. Piani and N. Lütkenhaus, *Quantum repeaters with imperfect memories: Cost and scalability*, Physical Review A **80**, 032301 (2009). DOI: [10.1103/PhysRevA.80.032301](https://doi.org/10.1103/PhysRevA.80.032301). Author version: [arXiv:0810.5334v2](https://arxiv.org/abs/0810.5334v2).

[R2] K. Azuma, A. Mizutani and H.-K. Lo, *Fundamental rate-loss trade-off for the quantum internet*, Nature Communications **7**, 13523 (2016). DOI: [10.1038/ncomms13523](https://doi.org/10.1038/ncomms13523). [Full main text](https://pmc.ncbi.nlm.nih.gov/articles/PMC5133617/). The journal Supplementary Note 2 was not accessible during this comparison; no claim is made to have checked it.

[R3] L. Kamin, E. Shchukin, F. Schmidt and P. van Loock, *Exact rate analysis for quantum repeaters with imperfect memories and entanglement swapping as soon as possible*, Physical Review Research **5**, 023086 (2023). DOI: [10.1103/PhysRevResearch.5.023086](https://doi.org/10.1103/PhysRevResearch.5.023086). [Author full text](https://arxiv.org/html/2203.10318v1).

[R4] K. Goodenough, T. Coopmans and D. Towsley, *On noise in swap ASAP repeater chains: exact analytics, distributions and tight approximations*, Quantum **9**, 1744 (2025). DOI: [10.22331/q-2025-05-15-1744](https://doi.org/10.22331/q-2025-05-15-1744). [Author full text](https://arxiv.org/html/2404.07146v5).

[R5] Á. G. Iñesta, G. Vardoyan, L. Scavuzzo and S. Wehner, *Optimal entanglement distribution policies in homogeneous repeater chains with cutoffs*, npj Quantum Information **9**, 46 (2023). DOI: [10.1038/s41534-023-00713-9](https://doi.org/10.1038/s41534-023-00713-9).

[R6] O. A. Collins, S. D. Jenkins, A. Kuzmich and T. A. B. Kennedy, *Multiplexed Memory-Insensitive Quantum Repeaters*, Physical Review Letters **98**, 060502 (2007). DOI: [10.1103/PhysRevLett.98.060502](https://doi.org/10.1103/PhysRevLett.98.060502). [Author version](https://arxiv.org/abs/quant-ph/0610036).

[R7] Y. Shi, A. Patil and S. Guha, *Measurement-Based Entanglement Distillation and Constant-Rate Quantum Repeaters over Arbitrary Distances*, Physical Review Letters **135**, 130803 (2025). DOI: [10.1103/2bp8-cdxc](https://doi.org/10.1103/2bp8-cdxc). [Author full text](https://arxiv.org/html/2502.11174v2).

[R8] C. H. Bennett, D. P. DiVincenzo, J. A. Smolin and W. K. Wootters, *Mixed-state entanglement and quantum error correction*, Physical Review A **54**, 3824–3851 (1996). DOI: [10.1103/PhysRevA.54.3824](https://doi.org/10.1103/PhysRevA.54.3824). This is cited operational background for hashing, not a newly proved coding theorem.

[R9] R. Laurenza, N. Walk, J. Eisert and S. Pirandola, *Rate limits in quantum networks with lossy repeaters*, Physical Review Research **4**, 023158 (2022). DOI: [10.1103/PhysRevResearch.4.023158](https://doi.org/10.1103/PhysRevResearch.4.023158). The comparison covers its lossy-node bounds and the random-waiting memory models of its two-link protocols.

[R10] NIST Digital Library of Mathematical Functions, §26.6, *Other Lattice Path Numbers*, equation 26.6.1. [Official source](https://dlmf.nist.gov/26.6). Accessed 28 November 2026. The integer-ball identity in (4.2) is the classical Delannoy formula.

[R11] C. O. Kiselman, *Asymptotic properties of the Delannoy numbers and similar arrays*, preliminary version of 29 March 2012, especially the integer-ball interpretation and Theorem 12.5. [Primary manuscript](https://ias.sabanciuniv.edu/documents/kiselmanpaper.pdf). Its radial log-growth formula is equivalent to (10.1)--(10.2).

[R12] G. Vidal and R. F. Werner, *Computable measure of entanglement*, Physical Review A **65**, 032314 (2002). DOI: [10.1103/PhysRevA.65.032314](https://doi.org/10.1103/PhysRevA.65.032314). Our normalization gives a Bell state value 1. Channel closure under Bell swapping is also established background [R4]; the new comparison here concerns the optimal chain-level rates.

[R13] E. Shchukin and P. van Loock, *Optimal Entanglement Swapping in Quantum Repeaters*, Physical Review Letters **128**, 150502 (2022). DOI: [10.1103/PhysRevLett.128.150502](https://doi.org/10.1103/PhysRevLett.128.150502). [Author version](https://arxiv.org/abs/2109.00793v1).

**Research status.** This is an AI-assisted mathematical research draft. Its theoretical claims concern the stated model; they are not experimental findings. External peer review and machine-checked formal verification have not been completed.
