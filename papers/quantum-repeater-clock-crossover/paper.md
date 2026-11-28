# Clock-scale crossover for high-fidelity quantum repeater chains

Research manuscript · 28 November 2026

Produced by a collaborative multi-model research system.

## Abstract

We determine how temporal synchronization changes the optimal asymptotic throughput of a quantum repeater chain subject to a strict output-fidelity requirement. Elementary Bell pairs arrive at independent Poisson opportunities, every stored physical qubit undergoes independent Markov phase noise, and controllers may adaptively store, discard, and perform instantaneous deterministic Bell swaps. The operation class consists of monotone interval swaps, with arbitrary buffer capacity and a fixed total generation-rate budget on each edge. An accepted endpoint pair remains unmeasured and must meet its fidelity threshold conditional on the complete classical transcript. For an $n$-edge chain and an allowed total storage exposure $B$, an exact Catalan timing volume gives the universal upper bound

$$
R_n^*\le
\left(\prod_{i=1}^n\lambda_i\right)
\frac{C_n(B/2)^{n-1}}{(n-1)!},
\qquad C_n=\frac{1}{n+1}\binom{2n}{n}.
$$

This coefficient is attained asymptotically as $B\downarrow0$ at fixed $n$. For bounded edge rates, a construction with one memory per edge endpoint matches the upper bound within $\exp[O(\sqrt n)]$. In the homogeneous case,

$$
\log(BR_n^*)=-n\log n+n\log(2e\lambda B)+O(\sqrt n).
$$

For actual synchronized Bernoulli opportunities at spacing $\Delta_n$, calibrated by $p_n=1-e^{-\lambda\Delta_n}$, the critical scale is $\Delta_n\asymp B/n$. If $n\Delta_n/B\to c\in(0,\infty)$, then

$$
\log(BR_{n,\Delta_n}^*)
=-n\log n+n[\log(\lambda B)+\Phi(c)]+o(n),
\qquad
\Phi(c)=\log c+\operatorname{arsinh}(1/c)
                +\frac{\operatorname{arsinh}c}{c}.
$$

We also prove the two adjacent regimes: arbitrarily fine clocks with $n\Delta_n/B\to0$ recover the continuous exponential constant, whereas coarser shrinking clocks are controlled by the simultaneous-success exponent. The results identify a chain-length-dependent condition for a continuous approximation at the level of normalized logarithmic throughput. They concern the stated generation-and-swapping model and do not constitute a capacity theorem for unrestricted quantum repeaters.

## 1. Introduction

Memory noise couples the timing of elementary entanglement generation to the quality of a delivered quantum state. A rate computed without its associated quality condition can therefore answer a different operational question from the rate of individually acceptable states. Here we impose a fidelity threshold on each delivered pair after conditioning on the full observed classical history. We ask for the best long-run throughput over the entire admissible control class, and then examine whether a continuous generation model approximates a synchronized model uniformly as the chain grows.

Several ingredients of this problem have established precedents. Kamin et al. [R1] analyze swapping as soon as possible in the presence of imperfect memories. Goodenough, Coopmans, and Towsley [R2] derive noise statistics, distributions, and approximations for discrete swap-ASAP chains, using the total variation of generation times. They explicitly identify a zero-dephasing simultaneous-success contribution and discuss continuous time as an extension. Neither that timing identity nor the simultaneous-success mechanism is a novelty claim of the present work.

A public proof dossier [R11] reports an all-length earliest-pair optimality result for natural-number ready times, with a Bellman potential $M+\sum_i\max(t_i,t_{i+1})-\sum_i t_i$. This potential equals half the endpoint-inclusive exposure used below. We consequently make no priority claim for pathwise earliest-swap optimality or for that exposure identity. Our physical certificate is proved independently, and our stochastic throughput and joint clock-scale results do not depend on a machine-checked build of the dossier.

Optimal control with memory cutoffs also has substantial prior literature. Shchukin and van Loock [R7] optimize raw waiting times by Markov decision processes, including probabilistic swaps and classical signalling; their supplementary note [14] explicitly discusses fidelity-protecting cutoffs and their possible inclusion at greater computational cost. Iñesta et al. [R8] optimize global policies in finite homogeneous chains with prescribed cutoffs and imperfect memories. Grimbergen et al. [R9] compare probabilistic and deterministic cutoffs; their Appendix D includes strict end-to-end age-threshold selection. Their fixed swap-ASAP policies and finite-chain calculations differ from the optimization over all admissible causal controllers and the joint chain-length/clock-spacing limits studied here. These precedents rule out treating either policy optimization or strict cutoff-based fidelity protection as a new concept here.

Liu, Marano, and Win [R3] study fidelity-qualified entanglement rates with distillation, treating memory decoherence as insignificant in their main model. Mai, La, and Battou [R4] consider a two-link Poisson repeater under strict, probabilistic, and mean fidelity constraints, and identify multi-repeater paths as a future direction. Our chain model addresses a restricted part of that direction: independent phase noise, ideal operations, zero signalling delay, and no purification. Distance-scaling results based on partial nesting [R5] and temporal multiplexing [R6] use different resource conventions and quality criteria. In particular, the first-success timing differences used in [R6] are prior work; that paper's distance optimization and memory-survival model do not impose our full-transcript phase-fidelity constraint at fixed per-edge generation rate.

The relation between clocks and memory has also been studied. Ahmed et al. [R10] use global and local clock counters in a Monte Carlo model of memory-limited entanglement distribution, with simulation step tied to geometry. Our distinction is more specific: actual continuous opportunities versus actual common-tick opportunities, with a joint limit in chain length and tick spacing at fixed generation intensity. It is not a claim that synchronized and asynchronous models have never been compared.

The central result is an explicit clock-scale crossover for the optimal transcript-qualified rate. A continuous timing-volume theorem supplies the reference exponent and its exact small-exposure coefficient. A lattice entropy argument then yields the critical-scale function, with causal constructions proving attainability despite endpoint storage. A separate rounding argument covers arbitrarily small tick spacings without imposing a bound on $|\log\Delta_n|$. Throughout, “optimal” refers only to the operation and resource class defined below; no exact finite-$n$, finite-$B$ optimal policy is claimed.

## 2. Physical model and operational quantity

### 2.1. Opportunities, memories, and allowed operations

There are nodes $0,1,\ldots,n$. Elementary edge $i$ joins nodes $i-1$ and $i$. In the continuous model, edge $i$ has an exogenous homogeneous Poisson opportunity process $\Pi_i$ of rate $\lambda_i\gt 0$. Opportunities are independent across edges. A controller may suppress an opportunity, but each actual elementary generation event must be an admitted point of $\Pi_i$. The parameter $\lambda_i$ is the **total rate budget on edge $i$**, not a rate that is replicated when memory slots are added.

An admitted event creates a perfect Bell pair

$$
|\Phi_0\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2}
$$

in two physical memories at the incident nodes. Every stored physical qubit undergoes the Markov phase channel

$$
\mathcal D_t(\rho)
=\frac{1+e^{-\gamma t}}2\,\rho
 +\frac{1-e^{-\gamma t}}2\,Z\rho Z,
\qquad \gamma\gt 0.
\tag{2.1}
$$

The memory-noise processes are independent between physical qubits and have independent increments on disjoint storage intervals. All opportunity processes, all memory-noise processes, and the controller's private randomness are mutually independent.

A pair labelled $[a,b]$ has one qubit at node $a$ and one at node $b$. The allowed quantum merging operation consumes pairs $[a,j]$ and $[j,b]$, where $a\lt j\lt b$, and creates $[a,b]$ by a standard Bell measurement at $j$ and an ideal recorded Pauli-frame correction. This is the **interval-swapping grammar**. Bell measurements are deterministic and instantaneous. Classical information is available without delay.

The controller may choose which available memories to use, when to swap, when to discard, and when to admit opportunities, based on the complete past classical history and independent private randomness. Arbitrary finite or unlimited memory capacity is permitted in the converse. Initial memories are empty. The only quantum operations are the stated generation, storage, Bell swapping, Pauli-frame corrections, and discarding. Thus purification, error correction, extra phase measurements, protected storage, and backtracking paths are outside the operation class. There are almost surely only finitely many admitted pairs in any bounded interval because each total edge rate is finite.

### 2.2. Output quality and throughput

An output is a pair $[0,n]$ whose endpoint qubits remain unmeasured at delivery. The complete classical transcript at delivery comprises the observed generation times and outcomes, all swap outcomes, and all control decisions up to that time. It does not contain the unobserved environmental phase errors. For almost every transcript on which delivery occurs, the corrected conditional output state must have fidelity at least $f\in(1/2,1)$ with $|\Phi_0\rangle$. A delivered pair exits the protocol, cannot be reused, and contributes exactly one unit to the output count.

Set

$$
B=-\frac{\log(2f-1)}{\gamma}\gt 0.
\tag{2.2}
$$

For a causal controller $\pi$, let $N_\pi(T)$ count qualifying deliveries by time $T$. Define

$$
R_n^*(B;\lambda_1,\ldots,\lambda_n)
=\sup_\pi\limsup_{T\to\infty}
\frac{\mathbb E N_\pi(T)}{T}.
\tag{2.3}
$$

The supremum need not be attained. When all rates equal $\lambda$, write $R_n^*(B;\lambda)$. All logarithms below are natural, and logarithms of rates are made dimensionless by an explicit time or rate factor.

The principal symbols are collected here for reference.

| Symbol | Meaning |
|---|---|
| $n$ | Number of elementary edges |
| $\lambda_i$, $\lambda$ | Fixed total continuous opportunity rates |
| $\gamma$, $f$ | Per-qubit phase-decay rate and required Bell fidelity |
| $B$ | Allowed sum of ancestral physical-qubit storage durations |
| $D_*(t)$ | Minimum exposure associated with an elementary timestamp tuple |
| $R_n^*$, $R_{n,\Delta}^*$ | Optimal accepted output rates in the two clock models |
| $\Delta$, $p$ | Actual common-tick spacing and per-edge success probability |
| $c$ | Positive limit of $n\Delta_n/B$ in the critical regime |

## 3. An output-level exposure certificate

For timestamps $t=(t_1,\ldots,t_n)$, define

$$
D_*(t)=\sum_{i=1}^{n-1}|t_{i+1}-t_i|
       +2\max_i t_i-t_1-t_n.
\tag{3.1}
$$

This quantity is invariant under common translation and homogeneous under nonnegative scaling. Writing $M=\max_i t_i$ and $r=\max_i t_i-\min_i t_i$, one has

$$
2r\le D_*(t)
\le\sum_{i=1}^{n-1}|t_{i+1}-t_i|+2r.
\tag{3.2}
$$

For the first inequality, regard $D_*$ as the length of the real path that starts at $M$, visits $t_1,\ldots,t_n$, and returns to $M$. It must reach the minimum and return. The second follows from $M-t_1\le r$ and $M-t_n\le r$.

**Lemma 3.1 (ancestry, storage, and conditional fidelity).** Every output has exactly one elementary ancestor event on each edge. If their times are $t_1,\ldots,t_n$ and $D$ is the sum of all ancestral physical-qubit storage durations, then

$$
D\ge D_*(t),\qquad
F=\frac{1+e^{-\gamma D}}2.
\tag{3.3}
$$

Every accepted output therefore has $D_*(t)\le B$. For a prescribed tuple, local ASAP swaps and delivery at $M$ achieve $D=D_*(t)$.

*Proof.* An elementary pair on edge $i$ has one ancestor on that edge. An interval swap merges two disjoint adjacent edge sets. Induction on the merge tree gives exactly one ancestor per edge in the resulting interval, including the full interval $[0,n]$.

At internal node $i$, the two ancestral physical qubits were created at $t_i$ and $t_{i+1}$. They survive at that node until their mutual Bell measurement at a time $s_i\ge\max(t_i,t_{i+1})$. Their storage sum is

$$
(s_i-t_i)+(s_i-t_{i+1})\ge|t_{i+1}-t_i|.
$$

The surviving endpoint qubits were created at $t_1,t_n$. Delivery at $\tau$ requires $\tau\ge M$, so their storage sum is $2\tau-t_1-t_n\ge2M-t_1-t_n$. Summation proves the exposure bound. It is attained by $s_i=\max(t_i,t_{i+1})$ and $\tau=M$. Earlier swaps at other nodes do not consume these two local physical qubits. At an unmeasured vertex, these qubits belong to two distinct live interval pairs: an interval crossing that vertex could only have been created by consuming them there. Consequently, in chronological order each prescribed measurement joins the two adjacent intervals required by the grammar. Measurements at different nodes act on disjoint physical qubits; simultaneous ones may be serialized without time cost.

To prove the conditional statement, let

$$
|\Phi_z\rangle
=\frac{|00\rangle+(-1)^z|11\rangle}{\sqrt2},
\qquad
|\beta_{ab}\rangle=(I\otimes X^aZ^b)|\Phi_0\rangle,
$$

where $a,b,z\in\{0,1\}$. Direct expansion gives

$$
(\langle\beta_{ab}|_{BC}\otimes I_{AD})
\bigl(|\Phi_z\rangle_{AB}|\Phi_w\rangle_{CD}\bigr)
=\frac{(-1)^{aw}}2
(I\otimes X^aZ^b)|\Phi_{z\oplus w}\rangle_{AD}.
\tag{3.4}
$$

Each Bell outcome has probability $1/4$, independent of the input phase bits. After correction, those bits combine by XOR. A storage interval of duration $u$ contributes an independent phase bit whose parity expectation is $e^{-\gamma u}$. Induction over the allowed operations shows that the final phase is the XOR of all ancestral storage bits. Bell records reveal none of them; opportunity records and private random choices are independent of them. Causal choices based on those records therefore do not select favorable latent phase errors. Conditional on the recorded durations, the final parity expectation is the product of the interval expectations, namely $e^{-\gamma D}$. This proves the fidelity formula. Finally, $F\ge f$ implies $D\le B$, hence $D_*\le B$. $\square$

The total-variation structure agrees with the swap-ASAP analyses in [R1, R2]. Endpoint storage is retained here because the output is a still-available quantum pair at the time of delivery.

## 4. Exact continuous timing volumes

Let $C_k=(k+1)^{-1}\binom{2k}{k}$, including $C_0=1$. For $k\ge1$, define a positive closed-path energy

$$
E_k(a)=a_1+\sum_{i=1}^{k-1}|a_{i+1}-a_i|+a_k,
\qquad a\in[0,\infty)^k,
$$

and

$$
f_k(s)=\int_{[0,\infty)^k}e^{-sE_k(a)}\,da,
\qquad f_0(s)=1,\qquad s\gt 0.
$$

Use $E_0=0$ for an empty path.

**Lemma 4.1 (positive-path integral).** For every $k\ge0$,

$$
f_k(s)=\frac{C_k}{(2s)^k}.
\tag{4.1}
$$

*Proof.* Partition the positive orthant by the index $j$ of its unique minimum $u$. Ties have Lebesgue measure zero. Subtracting $u$ from all coordinates leaves a zero at $j$ and separates the remaining energy into left and right positive closed paths:

$$
E_k(a)=2u+E_{j-1}(a_1-u,\ldots,a_{j-1}-u)
              +E_{k-j}(a_{j+1}-u,\ldots,a_k-u).
$$

The change of variables has Jacobian one. Tonelli's theorem and integration in $u$ give

$$
f_k(s)=\frac{1}{2s}\sum_{j=1}^k f_{j-1}(s)f_{k-j}(s).
$$

The Catalan recurrence $C_k=\sum_{j=1}^k C_{j-1}C_{k-j}$ and induction prove the claim, including finiteness. $\square$

**Theorem 4.2 (Catalan timing volume).** For every finite interval $I\subset\mathbb R$ and $B\gt 0$,

$$
\operatorname{vol}_n\{t:\max_i t_i\in I,\ D_*(t)\le B\}
=|I|\,V_n(B),
\qquad
V_n(B)=\frac{C_n(B/2)^{n-1}}{(n-1)!}.
\tag{4.2}
$$

The convention for $n=1$ is $V_1(B)=1$.

*Proof.* For $n\ge2$, partition by the unique maximum index $j$, put $u=t_j$, and set $a_i=u-t_i\ge0$ with $a_j=0$. The Jacobian is one. The energy is the sum of the positive closed-path energies on the two sides of $j$. Thus, for $|I|\gt 0$,

$$
\frac{1}{|I|}
\int_{\{\max t_i\in I\}}e^{-sD_*(t)}\,dt
=\sum_{j=1}^n f_{j-1}(s)f_{n-j}(s)
=\frac{C_n}{(2s)^{n-1}}.
\tag{4.3}
$$

In these translation-quotient coordinates, the sublevel volume is finite by (3.2) and scales as $v_nB^{n-1}$. The identity

$$
e^{-sD_*}=\int_{D_*}^{\infty}s e^{-sb}\,db
$$

and Tonelli's theorem show that the quotient integral in (4.3) equals

$$
v_n\int_0^\infty s e^{-sb}b^{n-1}\,db
=v_n(n-1)!s^{-(n-1)}.
$$

Comparison gives (4.2). The cases $|I|=0$ and $n=1$ are immediate. $\square$

For example,

$$
V_1(B)=1,\quad V_2(B)=B,\quad
V_3(B)=\frac{5B^2}{8},\quad
V_4(B)=\frac{7B^3}{24}.
$$

The weaker total-variation condition alone has quotient volume $(2B)^{n-1}/(n-1)!$. Its ratio to the full volume is

$$
\frac{4^{n-1}}{C_n}\sim\frac{\sqrt\pi}{4}\,n^{3/2}.
$$

Endpoint storage therefore changes the exact coefficient even though it will not change the leading long-chain logarithmic exponent.

## 5. A converse uniform over controllers and buffers

**Theorem 5.1 (continuous throughput converse).** In the model of Section 2,

$$
R_n^*(B;\lambda_1,\ldots,\lambda_n)
\le
\min\left\{\min_i\lambda_i,\
U_n(B)\right\},
\qquad
U_n(B)=\left(\prod_i\lambda_i\right)V_n(B).
\tag{5.1}
$$

*Proof.* Every output consumes its elementary ancestors and exits the system. Different outputs therefore have different ancestor tuples. Lemma 3.1 associates to each delivery by time $T$ a tuple satisfying $D_*\le B$ with maximum timestamp in $[0,T]$. Extending the independent opportunity processes to the whole real line only adds candidate tuples.

For every nonnegative measurable $g$,

$$
\mathbb E\sum_{t_1\in\Pi_1}\cdots\sum_{t_n\in\Pi_n}
g(t_1,\ldots,t_n)
=\left(\prod_i\lambda_i\right)\int_{\mathbb R^n}g(t)\,dt.
\tag{5.2}
$$

For products of interval indicators this follows from independence and the Poisson mean. Extension to nonnegative simple functions and monotone convergence prove the formula generally. Apply it to the indicator of $\{\max t_i\in[0,T],D_*\le B\}$ and use Theorem 4.2:

$$
\mathbb E N_\pi(T)\le T U_n(B).
$$

The count includes candidate tuples that reuse elementary events and cannot all be realized. This enlarges the count and is legitimate in a converse. Separately, one output consumes one distinct event on every edge, so $\mathbb E N_\pi(T)\le\lambda_iT$ for each $i$. Taking the limsup and supremum proves (5.1). $\square$

The argument requires no Markov or stationary form for the controller and no finite buffer bound. Its resource restriction is instead the fixed dominating opportunity rate on each edge.

## 6. Continuous attainability with one memory per edge endpoint

Fix a window duration $w\gt 0$. At the start of each window, reset all memories. Each edge admits its first opportunity and then stops generating until the next window, **even if a subsequent swap frees its memory**. Perform each local swap as soon as both selected incident qubits exist. If all edges succeed in the window, deliver at the last success exactly when $D_*\le B$; otherwise discard. After delivery or rejection, wait for the next window.

This causal construction uses two memories at each internal node and one at each endpoint. Each window supplies at most one output. Independent windows give long-run rate equal to success probability divided by $w$; an unfinished boundary window contributes at most one count. Writing $S=\sum_i\lambda_i$, the joint density of first arrivals in $[0,w]^n$ is

$$
\left(\prod_i\lambda_i\right)e^{-\sum_i\lambda_i t_i}
\ge\left(\prod_i\lambda_i\right)e^{-wS}.
$$

Consequently every measurable admissible set $A\subset[0,w]^n$ gives

$$
R_n^*\ge
\left(\prod_i\lambda_i\right)e^{-wS}
\frac{\operatorname{vol}_n(A)}{w}.
\tag{6.1}
$$

### 6.1. Sharp high-fidelity coefficient at fixed chain length

**Theorem 6.1.** For fixed $n$ and fixed positive edge rates,

$$
\lim_{B\downarrow0}\frac{R_n^*(B)}{U_n(B)}=1.
\tag{6.2}
$$

More explicitly, for every $w\gt B/2$,

$$
R_n^*(B)\ge
U_n(B)e^{-wS}\left(1-\frac{B}{2w}\right).
\tag{6.3}
$$

*Proof.* Every feasible quotient shape has range at most $B/2$ by (3.2). A shape of range $r$ has $(w-r)_+$ possible common translations into $[0,w]^n$, measured by translation length. Thus its admissible translation length is at least $w-B/2$, and the full admissible timestamp volume is at least $(w-B/2)V_n(B)$. Equation (6.1) gives (6.3). Choose $w=\sqrt{B/S}$ for sufficiently small $B$, so $wS\to0$ and $B/w\to0$, and use Theorem 5.1. For $n=1$, immediate delivery gives the exact rate $\lambda_1$, consistently with the same conclusion. $\square$

Since $B\sim2(1-f)/\gamma$ as $f\uparrow1$, this establishes a sharp $(1-f)^{n-1}$ leading law at fixed chain length.

### 6.2. A range bound for continuous increments

For $m\ge1$, let $d$ be uniform on the real $\ell^1$ ball

$$
\mathcal B_m(b)=\{d\in\mathbb R^m:\sum_i|d_i|\le b\}.
$$

Put $S_0=0$, $S_j=\sum_{i=1}^j d_i$, and $r(d)=\max_jS_j-\min_jS_j$.

**Lemma 6.2.**

$$
\mathbb E r(d)
\le4b\sqrt{\frac{2m}{(m+1)(m+2)}}
\le\frac{4\sqrt2\,b}{\sqrt m}.
\tag{6.4}
$$

*Proof.* Conditional on the magnitudes, the signs are independent symmetric signs. In that conditional filtration the partial sums are a martingale. Magnitudes are uniform on the simplex $\{x_i\ge0,\sum_i x_i\le b\}$, whose volume is $b^m/m!$. Integrating one coordinate against its cross-section gives

$$
\mathbb E d_i^2
=\frac{\displaystyle
 \int_0^b u^2(b-u)^{m-1}\,du/(m-1)!}
 {b^m/m!}
=\frac{2b^2}{(m+1)(m+2)}.
$$

Hence $\mathbb E|S_m|^2=2mb^2/[(m+1)(m+2)]$. To recall the needed maximal estimate, let $M=\max_j|S_j|$. A first-crossing argument and conditional Jensen give

$$
u\,\Pr(M\ge u)
\le\mathbb E\bigl[|S_m|\mathbf1_{\{M\ge u\}}\bigr].
$$

Integrating in $u$ yields

$$
\mathbb E M^2
\le2\mathbb E(M|S_m|)
\le2\sqrt{\mathbb E M^2\,\mathbb E|S_m|^2},
$$

so $\mathbb E M^2\le4\mathbb E|S_m|^2$. Apply this conditionally on magnitudes and then average. Since $r\le2M$, Cauchy–Schwarz proves (6.4). $\square$

### 6.3. Long-chain asymptotics

**Theorem 6.3.** Fix $B\gt 0$ and assume $0\lt \lambda_i\le\Lambda$ uniformly over a family of chains. For some constant $a_{\Lambda B}\lt \infty$ and all sufficiently large $n$,

$$
U_n(B)e^{-a_{\Lambda B}\sqrt n}
\le R_n^*(B;\lambda_1,\ldots,\lambda_n)
\le U_n(B).
\tag{6.5}
$$

In particular, for fixed homogeneous $\lambda\gt 0$,

$$
\log(BR_n^*(B;\lambda))
=-n\log n+n\log(2e\lambda B)+O_{\lambda B}(\sqrt n).
\tag{6.6}
$$

*Proof.* Write $m=n-1$. Choose $0\lt 2w\lt B$ and $b=B-2w$. For increments $d_i=t_{i+1}-t_i$ in $\mathcal B_m(b)$, the allowed common translation length into the window is $(w-r(d))_+$. Every resulting tuple satisfies $D_*\le b+2w=B$ by (3.2). The change from increments and translation to timestamps has Jacobian one, and $\operatorname{vol}_m\mathcal B_m(b)=(2b)^m/m!$. Lemma 6.2 gives admissible volume at least

$$
\int_{\mathcal B_m(b)}(w-r(d))_+\,dd
\ge\left(w-\frac{4\sqrt2\,b}{\sqrt m}\right)\frac{(2b)^m}{m!}.
\tag{6.7}
$$

Set $w=8\sqrt2\,B/\sqrt m$. For $m\ge2048$, $2w\le B/2$, and the bracket in (6.7) is at least $w/2$. Equation (6.1) implies

$$
R_n^*\ge
\frac{\prod_i\lambda_i}{2}\,
e^{-wS}\frac{[2(B-2w)]^m}{m!}.
\tag{6.8}
$$

Using $C_n\le4^{n-1}=4^m$ and dividing by $U_n(B)$,

$$
\frac{R_n^*}{U_n(B)}
\ge\frac12 e^{-wS}\left(1-\frac{2w}{B}\right)^m.
\tag{6.9}
$$

The bound $S\le\Lambda(m+1)$ and $\log(1-x)\ge-2x$ for $0\le x\le1/2$ show that the logarithm of the right-hand side is at least $-a_{\Lambda B}\sqrt n$. This proves (6.5). Finally,

$$
C_n=\frac{4^n}{\sqrt\pi\,n^{3/2}}(1+O(n^{-1}))
$$

and Stirling's formula give

$$
\log(BU_n(B))
=-n\log n+n\log(2e\lambda B)+O(\log n).
$$

Combine with (6.5). $\square$

The theorem determines both the $n\log n$ coefficient and the $n$ coefficient. It does not assert $R_n^*/U_n\to1$ as $n\to\infty$, nor determine a next term of order $\sqrt n$.

## 7. Synchronized opportunities and lattice counting

In the synchronized model, opportunities occur at actual common ticks $k\Delta$, $k=1,2,\ldots$. Independently across all edges and ticks, each opportunity is present with probability $p\in(0,1)$. At most one elementary pair per edge can be generated at a tick. A successful pair is born at that tick; all other assumptions of Section 2 remain in force. Same-tick successes may therefore be swapped and delivered with zero storage exposure. This is an actual synchronized model, not a convention that rounds already ageing continuous arrivals.

Write its optimal rate as $R_{n,\Delta}^*(B;p)$. For integers $m,K\ge0$, define

$$
A_m(K)=\#\{u\in\mathbb Z^m:\|u\|_1\le K\}.
$$

**Lemma 7.1 (lattice count).**

$$
A_m(K)=\sum_{j=0}^{\min(m,K)}
2^j\binom mj\binom Kj.
\tag{7.1}
$$

In particular, $A_0(K)=1$.

*Proof.* Choose the $j$ nonzero coordinates and their signs. Their positive integer magnitudes sum to at most $K$. Subtracting one from each magnitude and introducing a nonnegative slack variable gives $\binom Kj$ possible choices by the elementary composition formula. Sum over $j$, including the zero vector. $\square$

**Theorem 7.2 (finite-clock bounds).** Put $K=\lfloor B/\Delta\rfloor$. Then

$$
\frac{p^n}{\Delta}
\le R_{n,\Delta}^*(B;p)
\le \min\left\{\frac p\Delta,\
\frac{p^n}{\Delta}A_{n-1}(K)\right\}.
\tag{7.2}
$$

For fixed $\Delta,p,B$,

$$
\lim_{n\to\infty}\frac1n
\log\bigl(\Delta R_{n,\Delta}^*(B;p)\bigr)=\log p.
\tag{7.3}
$$

*Proof.* Reset at each tick and deliver only on simultaneous success of all $n$ edges. This gives rate $p^n/\Delta$ and satisfies every positive exposure budget.

For the converse, every accepted tuple of tick indices has signed increment vector $u\in\mathbb Z^{n-1}$ satisfying $\|u\|_1\le K$, by Lemma 3.1. Given $u$ and the maximum tick $k$, the tuple is unique: form its partial sums starting at zero, then translate their maximum to $k$. Tied maxima create no multiplicity factor. For each tuple, its $n$ opportunities occur on distinct edges and have joint probability $p^n$, even when some tick indices coincide. There are at most $A_{n-1}(K)$ such candidates per maximum tick. Counting them bounds deliveries as in Theorem 5.1, with initialization only deleting tuples. This proves the lattice upper bound. Event supply gives $p/\Delta$.

At fixed $K$, (7.1) is bounded by a polynomial in $n$ of degree at most $K$. The two bounds in (7.2) then imply (7.3). $\square$

For $B=0$, the same argument gives the exact rate $p^n/\Delta$. The endpoint cases $p=0$ and $p=1$ give rates $0$ and $1/\Delta$, respectively; logarithmic statements use $0\lt p\lt 1$.

## 8. The critical clock scale

We compare shrinking clocks with a fixed Poisson intensity parameter through

$$
p_n=1-e^{-\lambda\Delta_n}.
\tag{8.1}
$$

This calibrates the per-tick probability to the probability of at least one rate-$\lambda$ Poisson opportunity in an interval of duration $\Delta_n$. It does not identify the physical timing within that interval: in the synchronized model the pair is born at the common tick. As $\Delta_n\to0$, its mean opportunity rate $p_n/\Delta_n$ tends to $\lambda$.

### 8.1. Entropy of the lattice ball

For $b\gt 0$, define

$$
h(b)=\operatorname{arsinh}b+b\operatorname{arsinh}(1/b).
\tag{8.2}
$$

**Lemma 8.1 (lattice-volume entropy).** If $K_m$ are nonnegative integers and $K_m/m\to b\in(0,\infty)$, then

$$
\lim_{m\to\infty}\frac1m\log A_m(K_m)=h(b).
\tag{8.3}
$$

*Proof.* For $0\lt z\lt 1$, set

$$
G(z)=\sum_{k\in\mathbb Z}z^{|k|}
=\frac{1+z}{1-z}.
$$

Because $z^r\ge z^K$ whenever $r\le K$,

$$
A_m(K)\le z^{-K}G(z)^m.
\tag{8.4}
$$

The minimizer of $\log G(z)-b\log z$ satisfies

$$
\frac{zG'(z)}{G(z)}
=\frac{2z}{1-z^2}=b,
$$

so

$$
z_b=\frac{b}{1+\sqrt{1+b^2}}
=e^{-\operatorname{arsinh}(1/b)},
\qquad
\log G(z_b)=\operatorname{arsinh}b.
\tag{8.5}
$$

Taking $z=z_b$ in (8.4) proves the upper limit.

For the lower limit, fix $0\lt b_0\lt b$ and $0\lt \epsilon\lt \min(b_0,b-b_0)$. Let $X_1,\ldots,X_m$ be independent with

$$
\Pr(X_i=k)=\frac{z_{b_0}^{|k|}}{G(z_{b_0})},
\qquad k\in\mathbb Z.
\tag{8.6}
$$

They have mean zero, finite variance, and $\mathbb E|X_i|=b_0$. Chebyshev's inequality gives

$$
\Pr\!\left(m(b_0-\epsilon)\le\sum_i|X_i|
\le m(b_0+\epsilon)\right)\longrightarrow1.
\tag{8.7}
$$

For sufficiently large $m$, all these vectors lie in the ball of radius $K_m$. Each such vector has probability at most

$$
\frac{z_{b_0}^{m(b_0-\epsilon)}}{G(z_{b_0})^m}.
$$

Dividing the event probability by this maximum point probability yields

$$
\liminf_{m\to\infty}\frac1m\log A_m(K_m)
\ge\log G(z_{b_0})-(b_0-\epsilon)\log z_{b_0}.
$$

Let $\epsilon\downarrow0$ and then $b_0\uparrow b$. Equations (8.2) and (8.5) give the lower limit. No local central limit theorem or coefficient asymptotic is needed. $\square$

**Lemma 8.2 (entropy with a range constraint).** Fix $b_0\gt 0$ and $0\lt \epsilon\lt b_0$. Let $X_i$ have the law (8.6), and put $S_0=0$, $S_j=\sum_{i=1}^jX_i$. If $L_m/\sqrt m\to\infty$, then the vectors satisfying $m(b_0-\epsilon)\le\sum_i|X_i|\le m(b_0+\epsilon)$ and

$$
\max_jS_j-\min_jS_j\le L_m/2
\tag{8.8}
$$

jointly have probability tending to one. Their number is at least

$$
\exp\!\left\{
m[\log G(z_{b_0})-(b_0-\epsilon)\log z_{b_0}]+o(m)
\right\}.
\tag{8.9}
$$

*Proof.* The range is at most $2\max_j|S_j|$. For independent centered increments with variance $\sigma^2$, the first index $\tau$ with $|S_\tau|\ge a$ gives

$$
\mathbb E S_m^2
\ge\mathbb E\bigl[S_\tau^2\mathbf1_{\{\tau\le m\}}\bigr]
\ge a^2\Pr\!\left(\max_j|S_j|\ge a\right).
$$

The first inequality follows by conditioning on each event $\{\tau=j\}$: future increments have zero conditional mean and nonnegative conditional second moment. Thus

$$
\Pr\!\left(\max_jS_j-\min_jS_j\gt L_m/2\right)
\le\frac{16m\sigma^2}{L_m^2}\longrightarrow0.
$$

Combine with (8.7). The same maximum-point-probability argument used in Lemma 8.1 proves (8.9). $\square$

### 8.2. Exact critical-scale throughput

**Theorem 8.3 (clock-scale crossover).** Fix $\lambda,B,c\gt 0$. If

$$
\frac{n\Delta_n}{B}\longrightarrow c,
\qquad p_n=1-e^{-\lambda\Delta_n},
$$

then

$$
\log\bigl(BR_{n,\Delta_n}^*(B;p_n)\bigr)
=-n\log n+n[\log(\lambda B)+\Phi(c)]+o(n),
\tag{8.10}
$$

where

$$
\Phi(c)=\log c+\operatorname{arsinh}(1/c)
                  +\frac{\operatorname{arsinh}c}{c}.
\tag{8.11}
$$

The lower bound uses one memory per elementary-edge endpoint.

*Proof.* Let $m=n-1$ and $K_n=\lfloor B/\Delta_n\rfloor$. Then $K_n/m\to1/c$. Theorem 7.2, Lemma 8.1, and

$$
n\log p_n
=-n\log n+n\log(\lambda Bc)+o(n),
\qquad
\log(B/\Delta_n)=O(\log n)
$$

give the upper bound in (8.10), since $\Phi(c)=\log c+h(1/c)$.

For the lower bound, divide time into blocks of $L_n=\lceil n^{3/4}\rceil$ ticks. Use the first-success policy of Section 6, with each edge switched off after its first success until the next block, even if its memories are freed. Swaps and delivery are immediate when possible, and acceptance uses the full exposure $D_*$.

Fix $0\lt b_0\lt 1/c$ and $0\lt \epsilon\lt \min(b_0,1/c-b_0)$. Apply Lemma 8.2 to $m$ increments with $L_m=L_n$. The set $\mathcal G_n$ of good integer increment vectors has

$$
\log|\mathcal G_n|
\ge m[\log G(z_{b_0})-(b_0-\epsilon)\log z_{b_0}]+o(m).
\tag{8.12}
$$

Its vectors satisfy $\|u\|_1\le m(b_0+\epsilon)$ and range $r(u)\le L_n/2$. Since $K_n/m\to1/c$ and $L_n=o(m)$, for all sufficiently large $n$,

$$
\|u\|_1+2L_n\le K_n.
\tag{8.13}
$$

An integer partial-sum vector of range $r$ has exactly $L_n-r$ common translations into $\{1,\ldots,L_n\}$: the translation integer runs from $1-\min S_j$ through $L_n-\max S_j$. Thus every good vector has at least $L_n/2$ translations. Each resulting tuple has

$$
D_*\le\Delta_n(\|u\|_1+2L_n)\le B.
$$

Distinct increment vectors and translations give distinct tuples. For a tuple of first-success indices $k_1,\ldots,k_n$ in the block, independence gives probability

$$
p_n^n(1-p_n)^{\sum_i(k_i-1)}
\ge p_n^n(1-p_n)^{n(L_n-1)}.
$$

These first-success events are disjoint. Divide their total probability by the block duration $L_n\Delta_n$ to obtain

$$
R_{n,\Delta_n}^*
\ge\frac{p_n^n}{2\Delta_n}
(1-p_n)^{n(L_n-1)}|\mathcal G_n|.
\tag{8.14}
$$

The waiting penalty divided by $n$ is exactly

$$
(L_n-1)\log(1-p_n)
=-\lambda\Delta_n(L_n-1)\longrightarrow0.
$$

Use (8.12), take $n\to\infty$, and then let $\epsilon\downarrow0$ and $b_0\uparrow1/c$. The resulting entropy is $h(1/c)$, matching the upper bound. All choices in the block policy use currently observed information, so this is an admissible causal construction. $\square$

### 8.3. Properties of the crossover function

**Proposition 8.4.** The function $\Phi$ is strictly increasing on $(0,\infty)$ and satisfies

$$
\Phi'(c)=\frac{c-\operatorname{arsinh}c}{c^2}\gt 0,
\tag{8.15}
$$

$$
\Phi(c)=\log(2e)+\frac{c^2}{12}
                -\frac{3c^4}{160}+O(c^6)
\quad(c\downarrow0),
\tag{8.16}
$$

and $\Phi(c)=\log c+o(1)$ as $c\to\infty$.

*Proof.* Direct differentiation of (8.11) gives (8.15). Its numerator is positive because

$$
\operatorname{arsinh}c=\int_0^c\frac{dx}{\sqrt{1+x^2}}\lt c.
$$

At zero, use

$$
\operatorname{arsinh}c=c-\frac{c^3}{6}
+\frac{3c^5}{40}+O(c^7),
$$

$$
\operatorname{arsinh}(1/c)
=\log(2/c)+\frac{c^2}{4}
-\frac{3c^4}{32}+O(c^6).
$$

Substitution gives (8.16). At infinity, $\operatorname{arsinh}(1/c)=O(1/c)$ and $\operatorname{arsinh}c=O(\log c)$, proving the final statement. $\square$

At every fixed positive $c$, the coefficient of $n$ in the logarithmic throughput differs from its continuous value. This is an exponential-scale statement, not a controlled relative-error approximation for a particular finite chain.

## 9. The fine-clock and coarse-clock regimes

The critical theorem fixes a positive limiting $c$. To cover clocks much finer than $B/n$, the proof must remain valid even when $|\log\Delta_n|$ grows faster than $n$. We give a separate argument that cancels that term exactly.

**Lemma 9.1 (continuous covering of the lattice ball).** For $\Delta\gt 0$ and $K=\lfloor B/\Delta\rfloor$,

$$
\Delta^m A_m(K)
\le\frac{[2(B+m\Delta)]^m}{m!}.
\tag{9.1}
$$

*Proof.* For each $u\in\mathbb Z^m$ with $\|u\|_1\le K$, take the half-open cube $\Delta u+[0,\Delta)^m$. These cubes are disjoint, have volume $\Delta^m$, and lie in the real $\ell^1$ ball of radius $B+m\Delta$. That ball has volume $[2(B+m\Delta)]^m/m!$. $\square$

**Theorem 9.2 (arbitrarily fine clocks recover the continuous exponent).** Fix $\lambda,B\gt 0$. If $n\Delta_n/B\to0$ and $p_n=1-e^{-\lambda\Delta_n}$, then

$$
\lim_{n\to\infty}
\frac{\log\bigl(BR_{n,\Delta_n}^*(B;p_n)\bigr)+n\log n}{n}
=\log(2e\lambda B).
\tag{9.2}
$$

*Proof.* Put $m=n-1$. Theorem 7.2 and Lemma 9.1 give

$$
R_{n,\Delta_n}^*
\le\left(\frac{p_n}{\Delta_n}\right)^n
\frac{[2(B+m\Delta_n)]^m}{m!}.
\tag{9.3}
$$

The power of $\Delta_n$ cancels exactly because $m+1=n$. Now $p_n/\Delta_n\to\lambda$ and $(B+m\Delta_n)/B\to1$. Stirling's formula proves the upper limit in (9.2), with no restriction on the size of $|\log\Delta_n|$.

For the lower bound, set

$$
w_n=Bn^{-1/3},\qquad
L_n=\left\lceil\frac{w_n}{\Delta_n}\right\rceil,\qquad
W_n=L_n\Delta_n,\qquad
b_n=B-2W_n-2n\Delta_n.
\tag{9.4}
$$

The hypothesis gives $\Delta_n/w_n\to0$, hence $W_n/w_n\to1$, $b_n/B\to1$, and $b_n\gt 0$ eventually. In the ball $\mathcal B_m(b_n)$, retain increment vectors with range at most $W_n/4$. Lemma 6.2 and Markov's inequality show that their fraction tends to one, because

$$
\Pr(r\gt W_n/4)
\le\frac{16\sqrt2\,b_n}{W_n\sqrt m}
=O(n^{-1/6}).
\tag{9.5}
$$

For every retained vector, the common translations into $[0,W_n]^n$ have length at least $3W_n/4$. The increment-and-translation Jacobian is one, so for all sufficiently large $n$ the resulting set of continuous timestamp tuples has volume at least

$$
\frac{W_n}{4}\frac{(2b_n)^m}{m!}.
\tag{9.6}
$$

Round every coordinate upward to its containing tick in $\{\Delta_n,2\Delta_n,\ldots,L_n\Delta_n\}$. Boundary coordinates form a null set. The total variation increases by at most $2m\Delta_n$, and the endpoint term of every rounded tuple is at most $2W_n$. Therefore its full exposure is at most

$$
b_n+2m\Delta_n+2W_n
=B-2\Delta_n\le B.
\tag{9.7}
$$

Each grid tuple has a preimage contained in a single cell of volume $\Delta_n^n$. Hence the number of admissible first-success tuples is at least

$$
\frac{W_n(2b_n)^m}{4m!\Delta_n^n}.
\tag{9.8}
$$

Use blocks of $L_n$ ticks with the same first-success policy as before. Each tuple has probability at least $p_n^n(1-p_n)^{n(L_n-1)}$, and distinct tuples are disjoint events. Dividing by $W_n=L_n\Delta_n$ yields

$$
R_{n,\Delta_n}^*
\ge\frac14
\left(\frac{p_n}{\Delta_n}\right)^n
(1-p_n)^{n(L_n-1)}
\frac{(2b_n)^m}{m!}.
\tag{9.9}
$$

Again the powers of $\Delta_n$ have cancelled exactly. The waiting penalty divided by $n$ is

$$
-\lambda\Delta_n(L_n-1)\longrightarrow0.
$$

Since $p_n/\Delta_n\to\lambda$ and $b_n/B\to1$, Stirling's formula applied to (9.9) gives the matching lower limit. $\square$

**Theorem 9.3 (coarse shrinking clocks).** Fix $\lambda,B\gt 0$. If $\Delta_n\to0$ and $n\Delta_n/B\to\infty$, with the calibration (8.1), then

$$
\log\bigl(\Delta_nR_{n,\Delta_n}^*(B;p_n)\bigr)
=n\log p_n+o(n).
\tag{9.10}
$$

*Proof.* Let $m=n-1$ and $K_n=\lfloor B/\Delta_n\rfloor$. Then $K_n/m\to0$. If $K_n\gt 0$, apply (8.4) with $z=z_{K_n/m}$ to obtain

$$
0\le\frac1m\log A_m(K_n)\le h(K_n/m).
$$

The right-hand side tends to zero, since $\operatorname{arsinh}b\to0$ and $b\operatorname{arsinh}(1/b)\to0$ as $b\downarrow0$. If $K_n=0$, the count equals one. Thus $\log A_m(K_n)=o(n)$, and (7.2) proves (9.10). Also $\Delta_n\gt B/n$ eventually, so $\log(1/\Delta_n)=O(\log n)$; conversion to a $B$-normalized rate introduces only a negligible logarithmic term. $\square$

Equations (6.6), (8.10), (9.2), and (9.10) describe the continuous, critical, finer, and coarser regimes under a common rate calibration. A small per-tick probability alone does not ensure a chain-uniform continuous approximation. The sufficient fine-clock condition is $n\Delta_n/B\to0$ at the level of the normalized logarithmic rate. At any positive critical ratio, the excess coefficient is quantified by $\Phi(c)-\log(2e)$.

For a fixed $\Delta\gt 0$ and fixed $0\lt p\lt 1$, Theorem 7.2 gives

$$
\frac{\log(\Delta R_{n,\Delta}^*)}{n\log n}\longrightarrow0,
$$

whereas the continuous model has $\log(BR_n^*)/(n\log n)\to-1$. Both unnormalized throughputs vanish with $n$. The difference concerns normalized exponents; no interchange or noncommutation of raw iterated limits is asserted. In particular, we have not proved fixed-$n$ convergence of the exact optimal discrete policy problem as $\Delta\downarrow0$.

![Continuous and synchronized clock comparisons. Left: the continuous universal upper bound and the achievable same-tick synchronized lower bound, at the displayed parameters; neither curve is a numerical estimate of the exact finite-chain optimum. Right: the exact critical excess coefficient and its small-parameter expansion.](figures/clock_crossover.png)

## 10. Scope and reproducibility

All policy-uniform claims apply to the interval-swapping grammar with fixed total per-edge opportunity budgets. Additional buffers cannot change the proved logarithmic scaling within that class, while one memory per edge endpoint suffices for the matching constructions. This statement does not hold resource expenditure fixed if adding memories also multiplies the opportunity rate; that is a different model.

The strict conditional-fidelity condition is essential. Averaging over timing records, allowing purification, changing to correlated or non-Markov noise, or providing protected storage changes the problem. Finite communication delays, imperfect generation, and probabilistic swaps are not included in the matching construction. The present results consequently complement finite-chain optimization studies with other physical assumptions rather than subsuming them.

The Catalan formula admits an independent exact finite check. Use the deficit heights $a_i=\max_j t_j-t_i$, as in Section 4, so that $\min_i a_i=0$. Partition this timing quotient by the full strict ordering of these deficit heights; ties form a null set. In a given cone, let $g_k\ge0$ be the successive ordered height gaps, and let $c_k$ be the number of contiguous components of indices whose deficit heights remain above the $k$th level in the index path $1,\ldots,n$. Each component contributes one upward and one downward crossing to the closed-path energy. Summing over height gaps gives exposure $2\sum_{k=1}^{n-1}c_kg_k$, so the cone volume is

$$
\frac{(B/2)^{n-1}}{(n-1)!}
\prod_{k=1}^{n-1}\frac1{c_k}.
$$

The accompanying script validate_catalan_volume.py enumerates all coordinate orders for $1\le n\le8$ and sums these rational weights exactly. The resulting sequence is $1,2,5,14,42,132,429,1430$, equal to $C_n$ in every case. The 46,233 enumerated cones support a reproducible finite check; the recurrence in Section 4 is the proof. The script uses only Python's standard library; the reproduction runner records its output as catalan_volume_check.json.

The lattice count, signed-geometric generating function, and maximal inequalities are classical tools. The clock theorem combines them with an output-level exposure certificate, a policy-uniform event count, and causal admissible constructions. The mathematical claims are the stated theorems within their explicit assumptions, without a general priority claim about those component tools.

## References

[R1] L. Kamin, E. Shchukin, F. Schmidt, and P. van Loock. *Exact rate analysis for quantum repeaters with imperfect memories and entanglement swapping as soon as possible*. Physical Review Research **5**, 023086 (2023). DOI: [10.1103/PhysRevResearch.5.023086](https://doi.org/10.1103/PhysRevResearch.5.023086). Author manuscript: [arXiv:2203.10318](https://arxiv.org/abs/2203.10318).

[R2] K. Goodenough, T. Coopmans, and D. Towsley. *On noise in swap ASAP repeater chains: exact analytics, distributions and tight approximations*. Quantum **9**, 1744 (2025). DOI: [10.22331/q-2025-05-15-1744](https://doi.org/10.22331/q-2025-05-15-1744). Full author manuscript: [arXiv:2404.07146v5](https://arxiv.org/html/2404.07146v5).

[R3] Z. Liu, S. Marano, and M. Z. Win. *Establishing High-Fidelity Entanglement in Quantum Repeater Chains*. IEEE Journal on Selected Areas in Communications **42**(7), 1763–1778 (2024). DOI: [10.1109/JSAC.2024.3380092](https://doi.org/10.1109/JSAC.2024.3380092). [Author-hosted full text](https://winslab.lids.mit.edu/wp-content/papercite-data/pdf/liumarwin-j24.pdf).

[R4] V. S. Mai, R. J. La, and A. Battou. *Optimal Holding Times for Entanglement Swapping*. [arXiv:2611.06823v1](https://arxiv.org/abs/2611.06823), 4 November 2026. Full-text source consulted: [eight-page author-manuscript mirror](https://arxiv.cnoctave.top/pdf/2611.06823).

[R5] M. Razavi, M. Piani, and N. Lütkenhaus. *Quantum repeaters with imperfect memories: cost and scalability*. Physical Review A **80**, 032301 (2009). DOI: [10.1103/PhysRevA.80.032301](https://doi.org/10.1103/PhysRevA.80.032301). Full author manuscript: [arXiv:0810.5334v2](https://arxiv.org/html/0810.5334v2).

[R6] P. Dhara, A. Patil, H. Krovi, and S. Guha. *Subexponential rate versus distance with time-multiplexed quantum repeaters*. Physical Review A **104**, 052612 (2021). DOI: [10.1103/PhysRevA.104.052612](https://doi.org/10.1103/PhysRevA.104.052612). Full author manuscript: [arXiv:2105.01002v2](https://arxiv.org/pdf/2105.01002v2).

[R7] E. Shchukin and P. van Loock. *Optimal entanglement swapping in quantum repeaters*. Physical Review Letters **128**, 150502 (2022). DOI: [10.1103/PhysRevLett.128.150502](https://doi.org/10.1103/PhysRevLett.128.150502). Full author manuscript, including supplementary material: [arXiv:2109.00793](https://arxiv.org/pdf/2109.00793).

[R8] Á. G. Iñesta, G. Vardoyan, L. Scavuzzo, and S. Wehner. *Optimal entanglement distribution policies in homogeneous repeater chains with cutoffs*. npj Quantum Information **9**, 46 (2023). DOI: [10.1038/s41534-023-00713-9](https://doi.org/10.1038/s41534-023-00713-9). [Full text in PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC11041801/).

[R9] J. Grimbergen, S. Haldar, A. G. Inesta, and S. Wehner. *Probabilistic Cutoffs in Homogeneous Quantum Repeater Chains*. [arXiv:2602.14738v1](https://arxiv.org/abs/2602.14738v1), 16 February 2026.

[R10] T. R. Ahmed, F. Nada, A. Hussain, and C. Kupchak. *Entanglement Distribution Modelling With Quantum Memories in a Global and Local Clock System*. IET Quantum Communication **7**, e70036 (2026). DOI and full text: [10.1049/qtc2.70036](https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/qtc2.70036).

[R11] trureturing. *Swapping an earliest adjacent pair minimizes dephasing for every number of segments*. Public proof dossier concerning the conjecture in [R1], accessed 28 November 2026. [Dossier and linked result record](https://www.trureturing.org/research/kamin-shchukin-schmidt-van-loock-2023-swap-earliest-dephasing/).
