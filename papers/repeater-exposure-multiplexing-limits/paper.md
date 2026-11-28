# Sharp memory-exposure gains and multiplexing thresholds in unencoded repeater chains

*Research manuscript · 28 November 2026*

## Abstract

Consider a slotted linear quantum repeater with independent heralded elementary generation, perfect deterministic Bell swaps, and one retained quantum memory per port. The controller may adapt its generation, swapping, discarding, and restarting decisions to the complete revealed history. Every delivered Bell pair must satisfy an individual fidelity threshold, and its endpoint memories remain exposed until delivery. For independent Markovian phase noise, this imposes a bound $2B$ on the total physical memory exposure of the pair's genealogy. We derive a finite failure certificate that applies to every controller in this model. If elementary failure probabilities after multiplexing are $\epsilon_1,\ldots,\epsilon_n$, optimal throughput is bounded below by $\prod_i(1-\epsilon_i)$ and above by a Poisson-binomial lower tail with threshold $(B+1)(B+2)/2$. Consequently, for every fixed $B$ and homogeneous single-mode success probability $p$, the transition between vanishing and nonvanishing throughput occurs in the window $-m\log(1-p)-\log n=O(1)$. We also construct a causal two-slot protocol that realizes the exact memory gain at logarithmic order: for fixed effective link success probability $s\in(0,1)$ and $1\le B\le n/16$, $\log R_n=n\log s+2B\log(n/B)+O_s(B)$, uniformly in $n,B$. For fixed $B$ this is $R_n=\Theta_{B,s}(n^{2B}s^n)$. We give critical-window bounds and the exact diverging rare-failure exponent. The accumulated-exposure formula and multiplexing identity are established ingredients from prior repeater analyses; the proposed contribution consists of the policy-independent obstruction bound, its resource converse, and the matching feasible protocol that identifies the entire leading memory correction. We further characterize heterogeneous chains, match the leading total-attempt allocation cost, and obtain a uniform one-unit-exposure correction when link success varies with chain length. The exact optimal rate within the critical window remains open.

## 1. Question and positioning

Finite-memory repeater policies trade waiting against decoherence. The performance of a particular swap or cutoff policy does not determine whether a more elaborate controller can change the resource scaling. Iñesta, Vardoyan, Scavuzzo, and Wehner explicitly identify joint optimization of discarding and swapping as a direction beyond their prescribed-cutoff model [I23, Discussion]. Their finite-state computations concern short chains. The present question is an asymptotic subproblem of that direction: under a fixed end-to-end exposure budget, can arbitrary adaptive timing and discarding avoid the optical multiplexing scale suggested by completely synchronous attempts?

We study a specific optimistic architecture. It is not the unrestricted LOCC capacity of a quantum network. In particular, purification, error correction, quantum encoding across pairs, and ancillary entanglement are outside the protocol class. The figure of merit is the number of delivered pairs that individually satisfy a fidelity requirement. It is not a secret-key rate computed from a pooled average error rate.

The use of spatial or spectral multiplexing to compensate for imperfect memories is established [C07]. Kamin et al. analyze multiplexed repeater protocols and the replacement of a link success probability by the probability that at least one mode succeeds [K23]. Goodenough, Coopmans, and Towsley derive the accumulated waiting-time expression and exact or asymptotically tight analytics for swap-ASAP protocols, including global cutoffs [G25]. We use these standard ingredients and give an upper bound uniform over the controller's decisions. Earlier imperfect-memory scalability bounds [R09, A16] and time-multiplexing analyses [D21] have different architectures, normalizations, and protocol restrictions. These distinctions are stated in Section 8.

## 2. Model and throughput

### 2.1 Heralded generation and admissible operations

Fix $n\ge1$ elementary edges in a line, numbered $1,\ldots,n$. Time is measured in integer clock slots. Edge $i$ has a front end capable of at most $m_i\ge1$ independent elementary trials per slot, each with success probability $p_i\in(0,1)$. A successful trial supplies an ideal Bell pair. At most one pair is retained from that edge in a slot. Transient optical modes used by the front end are counted through $m_i$; the statement that a port has one retained memory is not a claim that the entire front end contains only one physical mode or qubit.

All potential trial outcomes are independent across edges, slots, and modes. Define

$$
 \epsilon_i=(1-p_i)^{m_i},\qquad s_i=1-\epsilon_i. \tag{2.1}
$$

It is useful to pre-sample the potential availability array

$$
 X_{i,t}=\mathbf1\{\text{at least one potential trial on edge }i
                  \text{ in slot }t\text{ succeeds}\},\qquad
 \Pr(X_{i,t}=1)=s_i. \tag{2.2}
$$

The bounds also extend to a deterministic edge with $s_i=1$; the finite-$m_i$ physical parametrization above has $s_i\lt 1$. Sampling unused trials does not change the actual controller's law. Any pair actually accepted from edge $i$ in slot $t$ necessarily has $X_{i,t}=1$.

Each station has one persistent memory at each of its adjacent ports. At the beginning of a slot the controller may discard unwanted stored links. Generation takes place using available ports, then the controller may perform any allowed Bell swaps and release an end-to-end pair. Because there is one end memory and only one generation phase, at most one end-to-end pair is released per slot. The generation–swap–release order is part of the model.

A swap joins two adjacent, edge-disjoint entangled intervals into their union. It is perfect and deterministic. Classical information is treated as instantaneous; Pauli corrections may be tracked in a classical frame. The controller may use the entire revealed history, including generation outcomes, Bell-measurement outcomes, elapsed times, and independent randomness. It need not be stationary, Markovian, local, or deterministic. It may selectively attempt generation, delay swaps, discard any link, and restart at arbitrary times. It may pipeline disjoint intervals when the port constraints allow it.

We assume empty initial memories. A finite initial inventory can be included without changing the asymptotic rate. No accepted elementary pair can be an ancestor of two released pairs. No purification, coding across pairs, repeated use of an output pair, or external entanglement is allowed. Under these operations, every released pair has a genealogy containing exactly one accepted elementary pair from every edge.

### 2.2 Noise and the individual quality requirement

Each stored physical qubit undergoes the phase-noise semigroup

$$
 \mathcal D_\tau(\rho)=\frac{1+e^{-\gamma\tau}}2\rho
                  +\frac{1-e^{-\gamma\tau}}2 Z\rho Z,
 \qquad\gamma>0. \tag{2.3}
$$

Noise processes are independent between memory qubits and independent of generation. The realizations of the phase noise and any environmental records are unavailable to the controller. Let $E$ be the sum of the storage durations of all physical qubits in a delivered pair's genealogy. Both terminal memories remain stored until actual delivery. With the ideal Bell inputs and swaps above, the corrected output is

$$
 \rho_E=\frac{1+e^{-\gamma E}}2|\Phi^+\rangle\langle\Phi^+|
        +\frac{1-e^{-\gamma E}}2|\Phi^-\rangle\langle\Phi^-|. \tag{2.4}
$$

To see this, represent each phase-noise segment as a random $Z$ error. Bell swapping adds phase-error labels modulo two, while the corrected Bell outcome has probability $1/4$ independent of those labels. Induction through the swaps gives the parity of all independent phase errors. The expectation of its sign is the product of the segment visibilities, namely $e^{-\gamma E}$. Bell outcomes provide no information about this hidden parity, so conditioning a timing or acceptance decision on those outcomes does not change (2.4) conditional on the resulting genealogy and storage durations. This multiplicativity is standard in Bell-diagonal and Pauli-channel repeater analysis [K23, G25].

For a prescribed per-output fidelity $F_*\in(1/2,1]$, define

$$
 B=\left\lfloor\frac{-\log(2F_*-1)}{2\gamma}\right\rfloor. \tag{2.5}
$$

As shown below, $E$ is an even nonnegative integer. Thus the quality requirement is exactly $E/2\le B$. The quantity $B$ measures accumulated exposure, not the largest age of one link and not the number of memories. $F_*=1/2$, zero decoherence, and endpoint measurements before delivery do not produce this finite budget and are excluded.

For a controller $\pi$, write $Y_t^\pi\in\{0,1\}$ for an acceptable output in slot $t$, and set

$$
 R_n(B;\boldsymbol s)
 =\sup_\pi\limsup_{L\to\infty}
       \frac1L\mathbb E_\pi\!\left[\sum_{t=1}^L Y_t^\pi\right]. \tag{2.6}
$$

All logarithms below are natural.

## 3. Finite-chain bounds

For $B\ge0$, let

$$
 K_B=\frac{(B+1)(B+2)}2,\qquad
 P_0=\prod_{i=1}^n s_i,\qquad
 A=\sum_{i=1}^n\frac{\epsilon_i}{s_i}. \tag{3.1}
$$

Let $S=\sum_{i=1}^n Z_i$, where the $Z_i$ are independent Bernoulli variables of means $\epsilon_i$. Define the finite set of nonnegative integer age profiles

$$
 \mathcal A_{n,B}=
 \left\{(a_1,\ldots,a_n):
 a_0=a_{n+1}=0,\quad
 \sum_{i=1}^{n+1}(a_i-a_{i-1})_+\le B\right\},
 \qquad N(n,B)=|\mathcal A_{n,B}|. \tag{3.2}
$$

**Theorem 3.1 (uniform finite-chain converse).** In the model of Section 2,

$$
 P_0\le R_n(B;\boldsymbol s)
 \le \min\left\{\min_i s_i,\ N(n,B)P_0,\ \Pr(S\le K_B-1)\right\}. \tag{3.3}
$$

Furthermore,

$$
 N(n,B)\le\sum_{k=0}^{B}\binom{n+k}{k}^{\!2}
        \le(B+1)\binom{n+B}{B}^{\!2}, \tag{3.4}
$$

and

$$
 \Pr(S\le K_B-1)
 =P_0\sum_{j=0}^{K_B-1}e_j\!\left(
       \frac{\epsilon_1}{s_1},\ldots,
       \frac{\epsilon_n}{s_n}\right)
 \le P_0\sum_{j=0}^{K_B-1}\frac{A^j}{j!}. \tag{3.5}
$$

Here $e_j=0$ for $j>n$, and $e_0=1$. The elementary conservation bound $\min_i s_i$ is included to expose bottlenecks. The proposed substantive converse is the Poisson-binomial tail in (3.3).

### 3.1 Memory geometry and its prior attribution

**Lemma 3.2 (genealogy exposure).** Let a delivered genealogy have elementary birth times $t_1,\ldots,t_n$, internal Bell-swap times $u_1,\ldots,u_{n-1}$, and delivery time $T$. Then

$$
 E=(T-t_1)+(T-t_n)+
       \sum_{i=1}^{n-1}(2u_i-t_i-t_{i+1}), \tag{3.6}
$$

and, for $a_i=T-t_i$,

$$
 E=\sum_{i=0}^{n}|a_{i+1}-a_i|
    +2\sum_{i=1}^{n-1}\bigl(u_i-\max(t_i,t_{i+1})\bigr)
 \ge\sum_{i=0}^{n}|a_{i+1}-a_i|. \tag{3.7}
$$

*Proof.* The two terminal qubits are stored for $T-t_1$ and $T-t_n$. At station $i$, the two qubits used in its Bell measurement are born at $t_i,t_{i+1}$ and retained until $u_i\ge\max(t_i,t_{i+1})$. Summing their lifetimes proves (3.6). Substitute

$$
 2u_i-t_i-t_{i+1}
 =|t_i-t_{i+1}|+2\bigl(u_i-\max(t_i,t_{i+1})\bigr)
$$

and use $a_0=a_{n+1}=0$. For any closed integer sequence, total positive and total negative variation coincide; hence its variation is even. The remaining term in (3.7) is also even. This proves the asserted parity of $E$. ∎

For immediate swaps and delivery at the last birth time, the equality part is the accumulated-exposure expression already stated in [G25, Section 3.1], with earlier related analysis in [K23]. We do not claim it as a new formula. Equation (3.7) uses it as a necessary lower bound for all delayed-swap genealogies in our controller class. In particular, every acceptable output yields a member of $\mathcal A_{n,B}$, and every coordinate satisfies $a_i\le B$.

### 3.2 A finite sequence that excludes every low-cost profile

For a finite word $w=(w_1,\ldots,w_\ell)$ of nonnegative integers, define

$$
 C_w(r)=\min_{b_j\in\mathbb Z_{\ge0},\ b_j\ne w_j}
 \left[(b_1)_++\sum_{j=2}^{\ell}(b_j-b_{j-1})_+
                       +(r-b_\ell)_+\right]. \tag{3.8}
$$

For the empty word set $C_\varnothing(r)=r$. The minimum exists because all costs are nonnegative integers and a sufficiently large constant height is admissible.

**Lemma 3.3 (one forbidden height).** For every word $w$, the function $f(r)=C_w(r)$ is nondecreasing and has increments in $\{0,1\}$. Appending the letter $h$ leaves $f(r)$ unchanged for $r\ne h$, and changes $f(h)$ to

$$
 \begin{cases}
 f(1),&h=0,\\
 \min\{f(h-1)+1,f(h+1)\},&h\ge1.
 \end{cases} \tag{3.9}
$$

*Proof.* For each fixed feasible history, its final extension cost is nondecreasing and one-Lipschitz in the integer endpoint $r$. Taking a minimum preserves both properties. Appending $h$ gives

$$
 C_{wh}(r)=\min_{a\ge0,\ a\ne h}\{f(a)+(r-a)_+\}. \tag{3.10}
$$

Monotonicity and the one-Lipschitz property imply $f(a)+(r-a)_+\ge f(r)$. If $r\ne h$, equality follows by choosing $a=r$. For $r=h\ge1$, choices below $h$ have minimum $f(h-1)+1$, and choices above $h$ have minimum $f(h+1)$. For $h=0$, only the latter choices exist. ∎

Define the triangular word

$$
 W_B=(0)\,(1,0)\,(2,1,0)\cdots(B,B-1,\ldots,0). \tag{3.11}
$$

It has length $K_B$.

**Lemma 3.4 (triangular obstruction).** For every $r\ge0$,

$$
 C_{W_B}(r)=\max\{r,B+1\}. \tag{3.12}
$$

Consequently, if indices $i_1\lt \cdots\lt i_{K_B}$ of an age profile obey $a_{i_j}\ne (W_B)_j$, then its total upward variation, including both zero endpoints, is at least $B+1$.

*Proof.* Before the first block, $C_\varnothing(r)=\max(r,0)$. Suppose the blocks through $(k-1,\ldots,0)$ have produced $f(r)=\max(r,k)$. Processing the next block $k,k-1,\ldots,0$ raises $f(k),f(k-1),\ldots,f(0)$, one at a time, from $k$ to $k+1$, by (3.9); all other coordinates remain unchanged. This proves (3.12) by induction. A subsequence of any real sequence has no larger positive variation, because $(x-z)_+\le(x-y)_++(y-z)_+$. Apply this repeatedly to retain the selected coordinates and both zero endpoints. Their cost is at least $C_{W_B}(0)=B+1$. ∎

### 3.3 Pre-sampling removes adaptive selection bias

Fix a possible output clock $T$. We may extend the potential field (2.2) independently to all integer times; the real controller still starts at time one. This extension can only enlarge the set of candidate ancestral profiles.

Scan edges from left to right, looking for consecutive letters of $W_B$. Before inspecting edge $i$, let $h_i$ be the next required letter, determined only by previous inspected edges; after the word is complete choose $h_i=0$. Inspect the single potential bit $X_{i,T-h_i}$, and put

$$
 Z_i=1-X_{i,T-h_i}. \tag{3.13}
$$

Conditional on everything inspected on earlier edges, $h_i$ is fixed and the relevant field on edge $i$ is independent. Thus $Z_i$ has conditional failure probability $\epsilon_i$. Induction shows that the $Z_i$ are independent Bernoulli variables of the stated means. This reasoning never conditions on a successful output or on birth times selected by the controller.

If $\sum_iZ_i\ge K_B$, the scanner has found failures at increasing edge indices with heights $W_B$. Every actual genealogy must avoid those failed edge–time sites. Lemma 3.4 then excludes every age profile in $\mathcal A_{n,B}$. Consequently

$$
 \Pr(Y_T^\pi=1)\le\Pr(S\lt K_B) \tag{3.14}
$$

for every controller $\pi$ and every $T$. Summing over clocks, taking the limsup and then the supremum proves the tail bound in (3.3). It is not an argument assuming independent selected birth times; selected birth times may be arbitrarily biased by the controller.

### 3.4 Remaining parts of Theorem 3.1

Each fixed profile $a\in\mathcal A_{n,B}$ is available with probability

$$
 \Pr(X_{i,T-a_i}=1\text{ for all }i)=\prod_i s_i=P_0, \tag{3.15}
$$

since the selected bits are on distinct edges. The union bound therefore gives $N(n,B)P_0$. To prove (3.4), write every increment as its positive part minus its negative part. Both parts have the same sum $k\le B$ and have $n+1$ coordinates. There are $\binom{n+k}{k}$ weak compositions of $k$ into $n+1$ coordinates. The pair of compositions determines the profile; counting all such pairs, including incompatible ones, is an upper bound. The second inequality follows from monotonicity in $k$.

Every delivered pair consumes one unique accepted ancestor on edge $i$. Hence, with empty initial memories, the number of outputs by clock $L$ is at most $\sum_{t=1}^L X_{i,t}$. Expected output rate is therefore at most $s_i$.

For the lower bound, discard all incomplete resources after each clock, and deliver precisely when all elementary edges succeed in that clock. All swaps and delivery are immediate, so $E=0$, and the output probability is $P_0$ independently on every clock. This is a causal, memory-feasible policy.

Finally, the Poisson-binomial generating polynomial is

$$
 \mathbb E[z^S]=\prod_i(s_i+\epsilon_i z)
       =P_0\prod_i\left(1+\frac{\epsilon_i}{s_i}z\right). \tag{3.16}
$$

Comparing coefficients proves the equality in (3.5). The inequality $e_j(\boldsymbol x)\le(\sum_i x_i)^j/j!$ for nonnegative $x_i$ follows by expanding the power and retaining tuples with distinct indices. ∎

## 4. Sharp fixed-exposure multiplexing threshold

Here $B$ is fixed while $n$ increases, and link parameters may depend on $n$. Write

$$
 \lambda_n=\sum_{i=1}^n\epsilon_{i,n},\qquad
 \delta_n=\max_{i\le n}\epsilon_{i,n}. \tag{4.1}
$$

**Theorem 4.1 (three asymptotic regimes).**

1. If $\lambda_n\to0$, then $R_n\to1$.
2. If $\lambda_n\to\infty$, then $R_n\to0$.
3. If $\delta_n\to0$ and $\lambda_n\to\lambda\in(0,\infty)$, then

$$
 e^{-\lambda}\le\liminf_nR_n\le\limsup_nR_n
 \le e^{-\lambda}\sum_{j=0}^{K_B-1}\frac{\lambda^j}{j!}. \tag{4.2}
$$

*Proof.* The product inequality $\prod_i(1-\epsilon_i)\ge1-\sum_i\epsilon_i$ and the unit rate ceiling prove the first assertion. For the second, Markov's inequality applied to $e^{-S}$ gives

$$
 \Pr(S\le K_B-1)
 \le \exp\left[K_B-1-(1-e^{-1})\lambda_n\right]\to0. \tag{4.3}
$$

For the third, $\log P_0=-\lambda_n+O(\delta_n\lambda_n)\to-\lambda$. The odds $x_i=\epsilon_i/(1-\epsilon_i)$ obey $\sum_i x_i\to\lambda$ and $\max_i x_i\to0$. For each fixed $j$, the expansion of $(\sum_i x_i)^j$ shows that the terms containing a repeated index have total at most $\binom j2(\max_i x_i)(\sum_i x_i)^{j-1}$. Therefore $e_j(\boldsymbol x)\to\lambda^j/j!$. Apply (3.3) and (3.5). ∎

**Corollary 4.2 (homogeneous optical modes).** Fix $p\in(0,1)$ and put $c=-\log(1-p)>0$. If all edges use $m_n$ modes, then $\epsilon_n=e^{-c m_n}$. Thus

$$
 \begin{array}{lll}
 c m_n-\log n\to+\infty&\Longrightarrow&R_n\to1,\\
 c m_n-\log n\to-\infty&\Longrightarrow&R_n\to0.
 \end{array} \tag{4.4}
$$

If $c m_n-\log n\to s\in\mathbb R$, (4.2) holds with $\lambda=e^{-s}$. For integer $m_n$, a specified finite offset may occur only along suitable subsequences. The invariant formulation is in $n\epsilon_n$, not a rounding-insensitive assertion about every real-valued mode count.

For $B=0$, the two sides coincide: $R_n=P_0$. For positive $B$, (4.2) is an upper and lower bracket. We do not claim that the upper tail is achievable by a causal single-memory policy. An available spacetime path may require simultaneous retention of alternatives that the hardware cannot retain.

## 5. Reliability exponents

**Theorem 5.1 (diverging rare-failure exponent).** For fixed $B$, if $\delta_n\to0$ and $\lambda_n\to\infty$, then

$$
 \frac{\log R_n}{\lambda_n}\longrightarrow-1. \tag{5.1}
$$

*Proof.* We have $\log P_0=-(1+o(1))\lambda_n$ and $A_n=(1+o(1))\lambda_n$. Since $K_B$ is fixed,

$$
 0\le\log R_n-\log P_0
 \le \log\left(\sum_{j=0}^{K_B-1}\frac{A_n^j}{j!}\right)
 =O_B(\log(1+\lambda_n))=o(\lambda_n). \tag{5.2}
$$

This proves (5.1). ∎

In particular, below the logarithmic window but with $m_n\to\infty$, the throughput has logarithm $-(1+o(1))n(1-p)^{m_n}$. The result is uniform over the allowed adaptive controller class; it does not identify a finite-$n$ optimal cutoff or swap rule.

**Theorem 5.2 (sublinear exposure cannot change the fixed-success exponent).** Let $B_n=o(n)$, with arbitrary success parameters $s_{i,n}\in(0,1]$. Then

$$
 0\le\log R_n-\sum_{i=1}^n\log s_{i,n}=o(n). \tag{5.3}
$$

Consequently, for a fixed homogeneous effective success probability $s\in(0,1)$,

$$
 \lim_{n\to\infty}\frac1n\log R_n=\log s. \tag{5.4}
$$

*Proof.* For $B\ge1$, the elementary binomial estimate gives

$$
 \log N(n,B)\le\log(B+1)
       +2B\log\frac{e(n+B)}{B}. \tag{5.5}
$$

Dividing by $n$ and setting $x=B/n\to0$, the right-hand side tends to zero because $x\log(1/x)\to0$. For $B=0$, $N=1$. Apply the product lower bound and the profile-count upper bound. ∎

This is an equality of leading exponential rates. It does not say that memory or adaptive scheduling provides no finite-size improvement. Theorem 5.3 identifies their leading logarithmic size. For linearly growing budgets outside its stated range, neither theorem specifies a full limiting capacity.


### 5.3 A matching causal memory gain

The leading exponential rate in Theorem 5.2 leaves open how much a finite exposure budget can improve throughput. Counting age profiles alone would not settle this: many such profiles cannot be selected online without extra memories. The next construction attains the leading combinatorial gain using exactly one retained memory per port.

**Theorem 5.3 (matching memory–length correction).** Fix $s\in(0,1)$ and write $q=1-s$. For all integers $n,B$ with $1\le B\le n/16$,
$$
 \frac12\left(\frac{q^2n^2}{256B^2}\right)^B s^n
 \ \le\ R_n(B;s,\ldots,s)
 \le (B+1)\binom{n+B}{B}^{2}s^n. \tag{5.6}
$$
In particular,
$$
 \log R_n=n\log s+2B\log(n/B)+O_s(B), \qquad
 1\le B\le n/16, \tag{5.7}
$$
where the implied constant is independent of $n,B$. For every fixed $B\ge1$,
$$
 R_n(B;s,\ldots,s)=\Theta_{B,s}(n^{2B}s^n). \tag{5.8}
$$
For any sequence $B_n\to\infty$ with $B_n=o(n)$, the logarithmic memory gain satisfies
$$
 \frac{\log(R_n/s^n)}{2B_n\log(n/B_n)}\longrightarrow1. \tag{5.9}
$$

*Proof.* The upper bound is (3.3)–(3.4). We construct the lower bound in independent cycles of two slots.

Put $L=\lfloor n/B\rfloor\ge16$. Divide the first $BL$ edges into $B$ consecutive blocks of $L$ edges. In the first slot, attempt generation on every edge. In each block, using local coordinates $1,\ldots,L$, call $[a,b]$ an eligible interval when
$$
 2\le a\le\lfloor L/4\rfloor,\qquad
 \lceil3L/4\rceil\le b\le L-1, \tag{5.10}
$$
all its edges succeed, and its two adjacent edges $a-1,b+1$ fail.

Every eligible interval contains the middle of the block. There can be at most one eligible interval in any realized first-slot pattern: two distinct maximal runs of successful edges cannot both contain the middle, and the two failed guards make each eligible run maximal. Thus the events associated with different choices of $[a,b]$ in a block are disjoint.

If each block contains an eligible interval, immediately swap the elementary pairs within each of the $B$ intervals into a single long Bell pair. Keep those $B$ pairs and discard all other first-slot pairs. Otherwise declare this two-slot cycle unsuccessful and reset at its end. In the second slot, attempt generation on precisely the complement of the kept intervals. If all complementary edges succeed, swap the intervals and newly generated links into the end-to-end pair and deliver immediately. Reset after the cycle in every case.

The controller uses only first-slot observations when deciding what to retain. It needs no future information. An old interval $[a,b]$ occupies the right port of station $a-1$ and the left port of station $b$. The missing guard edge $a-1$ uses the left port of station $a-1$, and the missing guard edge $b+1$ uses the right port of station $b$. These are the unoccupied ports. Interior qubits of each old interval have already been measured, and no new generation is requested on its covered edges. Hence the second-slot generation and all subsequent swaps respect the one-memory-per-port constraint.

Only the two endpoint qubits of each kept interval are stored across the slot boundary. All other qubits in the delivered genealogy are either created and measured in their own slot or created at final delivery. Total exposure is therefore exactly $E=2B$. The required fidelity is met.

For a fixed choice of one eligible interval in each block, let $k$ be the total number of old interval edges. The first-slot event has probability $q^{2B}s^k$: it fixes $k$ successes and $2B$ distinct failed guards, leaving other first-slot bits unrestricted. The second-slot complementary success event has probability $s^{n-k}$ and is independent. Their product is $q^{2B}s^n$, independent of the chosen lengths. Distinct tuples of eligible intervals are mutually exclusive already in the first slot, so their probabilities add.

There are
$$
 J_L=(\lfloor L/4\rfloor-1)
         (L-\lceil3L/4\rceil)\ge L^2/64 \tag{5.11}
$$
eligible choices per block, since each factor is at least $L/8$ when $L\ge16$. Also $L\ge n/(2B)$. Consequently the successful-cycle probability is
$$
 J_L^B q^{2B}s^n
 \ge \left(\frac{q^2 n^2}{256B^2}\right)^B s^n. \tag{5.12}
$$
There is one possible output per two-slot cycle, which proves the lower bound.

Taking logarithms gives
$$
 2B\log(n/B)+B\log(q^2/256)-\log2
 \le \log(R_n/s^n)
 \le 2B\log(n/B)+2B+2B\log(1+B/n)+\log(B+1). \tag{5.13}
$$
For $B\ge1$ and $B/n\le1/16$, both remainder terms have absolute value bounded by a constant depending only on $s$, times $B$. This proves (5.7), then (5.8). In the regime of (5.9), $\log(n/B_n)\to\infty$, so dividing the $O_s(B_n)$ remainder by the principal correction yields zero. ∎

The lower bound is not obtained by taking the union of all offline profiles and asserting implementability. Failed guards supply a unique observable choice of a long stored interval in each block. That uniqueness both makes the protocol causal and preserves the full $n^{2B}$ gain for fixed $B$. No claim is made that this protocol attains the finite-$n$ optimum or the exact multiplicative constant.


## 6. Finite examples and meaningful checks

For zero exposure, $W_0=(0)$, so a single failed edge in the current clock prevents an acceptable output. The rate is exactly $P_0$.

For one upward age unit, $W_1=(0,1,0)$: the first failure at age zero forces the path away from zero; a later failure at age one prevents it from remaining on that level through the next required age-zero failure without spending a second upward unit. The finite upper bound is $\Pr(S\le2)$, and the critical rare-failure bound is $e^{-\lambda}(1+\lambda+\lambda^2/2)$.

For two units, $W_2=(0,1,0,2,1,0)$ has six letters. The cost envelope after it is $C(r)=\max(r,3)$. A path that stays at height two can evade the repeated zero/one part, which is why simply extending an alternating binary word would not prove the two-unit claim.

The accompanying exact computation compares direct age-profile enumeration with an independent dynamic program on 12,288 small potential fields. It checks 131,328 old-slot fields for uniqueness and the two-slot probability identity, including a case in the theorem's $L\ge16$ range. It verifies the one-unit snapshot formula for $n=1,\ldots,12$ with rational probabilities, the forbidden-height envelope for $B=0,\ldots,11$, and the eligible-interval counting bound for $16\le L\le256$. Symbolic matrix multiplication checks all four corrected Bell outcomes and single-qubit phase attenuation. All checks pass. They can reveal indexing or boundary errors; they do not replace the universal proofs or establish optimal finite-chain rates.

## 7. Interpretation and limitations

The mode threshold is about a precise rate per clock and a hard fidelity requirement on each delivered pair. It says that a fixed total exposure budget cannot compensate for a diverging expected number of failed elementary edges per clock. A controller can decide where to wait and which successes to preserve, but a sufficiently long sequence of failures at different ages forces more accumulated waiting than the target pair can tolerate.

There are several relevant boundaries. The clock duration and each single-mode $p$ are held fixed as the chain length grows; changing elementary spacing or counting all optical modes as separate channel uses changes the comparison. The classical communication and local operations are instantaneous in the model. The matching lower bound is therefore a mathematical best-case construction, not a promise about a particular deployed fiber network. Nonzero generation or swap infidelity can itself preclude a fixed target quality after sufficiently many swaps and requires separate treatment. Endpoint measurement in a QKD protocol removes the closing age terms and is a different problem. Correlated link failures or temporally correlated generation can invalidate the independent-scan law. Purification and encoding can change the relevant resource model and are expressly excluded. The theorem does not establish an exact critical-window throughput, a general network capacity, or the optimal finite-chain adaptive policy.

## 8. Nearest work and the incremental contribution

- **Multiplexing.** Collins et al. [C07] introduced memory-insensitive multiplexed repeater architectures. The basic benefit of multiple optical opportunities is prior work. The contribution here is a necessity statement, with its leading constant and a critical-window bracket, together with a causal protocol attaining the sharp logarithmic memory gain, for the stated arbitrary-history controller class.
- **Finite-memory scalability.** Razavi, Piani, and Lütkenhaus [R09] analyze optimized partial nesting, memory costs, and distance scaling. Azuma, Mizutani, and Lo [A16] give general network bounds and imperfect-memory applications using a different normalization and architecture. The present result specializes to uncoded deterministic swapping but exposes the full dependence on the residual per-clock failure probabilities and hard total exposure.
- **Protocol analytics.** Kamin et al. [K23] and Goodenough et al. [G25] provide detailed noise, rate, and cutoff analysis. The accumulated waiting expression in Lemma 3.2 is attributed to that line of work. We do not claim to solve the general secret-key-rate conjecture in [K23] or to newly prove its already-reported swap-earliest dephasing statement.
- **Optimal policies with cutoffs.** Iñesta et al. [I23] optimize finite-chain MDP policies under a prescribed cutoff. Their discussion motivates joint discarding/swapping optimization. Our theorem settles an asymptotic necessary-and-sufficient resource scale within an idealized hard-exposure submodel; it does not solve their full finite optimization problem.
- **Time multiplexing and coding.** Dhara et al. [D21] obtain distance-scaling improvements for their time-multiplexed architecture. Choe and König [CK24] prove a logarithmic qubit lower bound for constant-depth fault-tolerant entanglement generation and give a polylogarithmic construction. The existence of logarithmic resource lower bounds is therefore not itself new. Our resources are independent generation opportunities in an uncoded chain with arbitrary temporal scheduling, and the statement supplies an exact failure-sum converse under a fixed fidelity-derived exposure budget.

Dai and Towsley [DT21] optimize finite memory counts and temporal-multiplexing allocation. Their abstract reports polynomial distance scaling with constant average memory slots; a memory count is different from the hard accumulated-dephasing budget here. Haldar et al. [H25] study hardware-aware quasi-local multi-memory policies including classical communication costs. Their results reinforce the physical importance of the signaling delay idealized away in our achievable construction.

These comparisons are bounded literature positioning. They do not certify global priority or any journal's acceptance standard.



## Appendix A. Additional sharp consequences

### A1. Notation and main-bound inputs

For a chain of $n$ edges, put
$$
 \epsilon_i=1-s_i,\qquad
 P_0=\prod_{i=1}^n s_i,\qquad
 \lambda=\sum_{i=1}^n\epsilon_i,\qquad
 \delta=\max_{i\le n}\epsilon_i,\qquad
 K_B=\frac{(B+1)(B+2)}2.
 \tag{A1}
$$
Here $0\lt s_i\le1$. Unless a sequence is explicitly indexed by $n$, these are finite-chain quantities. Throughout Sections A2–A3, $B$ is a fixed nonnegative integer. Write $R_n=R_n(B;\boldsymbol s)$.

The main finite-chain bounds give
$$
 P_0\le R_n
 \le\min\left\{\min_i s_i,\ \Pr(S\le K_B-1)\right\},
 \qquad
 S=\sum_{i=1}^n Z_i,\quad Z_i\sim\operatorname{Bernoulli}(\epsilon_i)
 \text{ independently}.
 \tag{A2}
$$
The exponential-moment estimate gives the useful quantitative consequence
$$
 R_n\le \exp\!\left[K_B-1-\alpha\lambda\right],
 \qquad \alpha=1-e^{-1}.
 \tag{A3}
$$
This upper bound may exceed one; it remains valid and is used only in the directions justified below.

The independent-potential-field construction in Sections 2–5 also gives a stronger observation needed in Section A4: the probability of any output at a fixed clock is at most the probability that the corresponding recent availability array contains a nonnegative integer age profile with upward variation at most $B$. This is a necessary condition on every controller's delivered genealogy. It is not an assertion that every available profile can be chosen by a causal controller.

### A2. Necessary and sufficient heterogeneous conditions

#### A2.1 A positive asymptotic rate

**Theorem A2.1.** Let $B$ be fixed. For a sequence of chains with positive edge success probabilities, the following statements are equivalent:
$$
 \liminf_{n\to\infty} R_n>0;
 \tag{A4}
$$
$$
 \sup_n\lambda_n\lt \infty
 \quad\text{and}\quad
 \inf_n\min_{i\le n}s_{i,n}>0.
 \tag{A5}
$$
Equivalently, the two conditions in (A5) can be required only for sufficiently large $n$. Positivity of the finitely many earlier success probabilities makes these formulations identical.

More quantitatively, if $\lambda\le\Lambda$ and $\min_i s_i\ge d>0$, then
$$
 R_n\ge P_0\ge \exp(-\Lambda/d).
 \tag{A6}
$$
Conversely, a chain satisfying $R_n\ge r>0$ necessarily satisfies
$$
 \min_i s_i\ge r,\qquad
 \lambda\le \frac{K_B-1-\log r}{\alpha}.
 \tag{A7}
$$

*Proof.* The cut conservation bound in (A2) proves the first necessary inequality in (A7). Combining $r\le R_n$ with (A3) and taking logarithms proves the second.

For sufficiency, use
$$
 -\log(1-x)=\int_0^x\frac{du}{1-u}\le\frac{x}{1-x},
 \qquad 0\le x\lt 1.
 \tag{A8}
$$
Thus
$$
 -\log P_0
 \le\sum_i\frac{\epsilon_i}{s_i}
 \le \frac1d\sum_i\epsilon_i
 \le\frac{\Lambda}{d}.
 \tag{A9}
$$
Apply the synchronous protocol lower bound in (A2). This proves (A6).

If $\liminf R_n>0$, choose a fixed $r>0$ such that $R_n\ge r$ for all sufficiently large $n$. Equation (A7) gives the eventual versions of (A5), and a finite prefix causes no difficulty. If (A5) holds, (A6) gives a uniform positive lower bound. ∎

The nondegeneracy condition on the worst edge is necessary. For example, take
$$
 s_{1,n}=1/n,\qquad
 s_{i,n}=1-1/n^2\quad (2\le i\le n),\qquad n\ge2.
 \tag{A10}
$$
Then $\lambda_n\to1$, but $R_n\le s_{1,n}=1/n\to0$. A bounded expected number of current-clock failures does not by itself prevent a nearly dead edge from limiting every output.

#### A2.2 Rate tending to one

**Theorem A2.2.** For fixed $B$,
$$
 R_n\longrightarrow1
 \quad\Longleftrightarrow\quad
 \lambda_n\longrightarrow0.
 \tag{A11}
$$

*Proof.* If $\lambda_n\to0$, the product inequality
$$
 P_0=\prod_i(1-\epsilon_{i,n})\ge1-\sum_i\epsilon_{i,n}
 \tag{A12}
$$
and $P_0\le R_n\le1$ prove the claim.

Conversely, suppose $R_n\to1$. By the cut bound, $1-\delta_n=\min_i s_{i,n}\ge R_n$, so $\delta_n\to0$. Also, $R_n\ge1/2$ eventually, and (A7) makes $\lambda_n$ bounded. If $\lambda_n$ did not tend to zero, a subsequence would have $\lambda_n\to\lambda_*\in(0,\infty)$. On that subsequence, the rare-failure limit in Theorem 4.1 gives
$$
 \limsup R_n
 \le e^{-\lambda_*}\sum_{j=0}^{K_B-1}\frac{\lambda_*^j}{j!}
 \lt 1.
 \tag{A13}
$$
The strict inequality holds because a Poisson random variable of positive mean has positive probability of being at least the finite integer $K_B$. This contradicts $R_n\to1$. ∎

The proof uses fixed $B$: the cutoff $K_B$ in (A13) must remain finite. These equivalences make no assertion for an exposure budget growing without bound.

### A3. Total optical-attempt allocation

The result below concerns the sum of the per-edge generation opportunities available in one clock. It is not a bound on the expected number of trials actually used by a controller, and it does not change the normalization of throughput to rate per physical clock.

Fix single-opportunity success probabilities $p_i\in(0,1)$ and define
$$
 c_i=-\log(1-p_i)>0,\qquad
 \epsilon_i=e^{-c_i m_i},\qquad
 A_c=\sum_{i=1}^n\frac1{c_i},\qquad
 M=\sum_{i=1}^n m_i.
 \tag{A14}
$$
The subscript on $A_c$ distinguishes this resource weight from the odds sum in (3.1). Actual allocations have $m_i\in\mathbb Z_{\ge1}$.

#### A3.1 A converse for any allocation and policy

**Theorem A3.1.** Fix $r\in(0,1)$ and $B\ge0$. If an integer allocation has optimal throughput at least $r$, then, with
$$
 \Lambda_{B,r}=\frac{K_B-1-\log r}{\alpha}>0,
 \tag{A15}
$$
its total resource satisfies
$$
 M\ge
 A_c\log\frac{A_c}{\Lambda_{B,r}}
 +\sum_{i=1}^n\frac{\log c_i}{c_i}.
 \tag{A16}
$$
The elementary lower bound $M\ge n$ may be imposed as well.

*Proof.* Theorem A2.1 gives $\lambda=\sum_i e^{-c_i m_i}\le\Lambda_{B,r}$. Put
$$
 w_i=\frac1{A_c c_i},\qquad \sum_i w_i=1.
 \tag{A17}
$$
Concavity of the logarithm yields
$$
 \sum_i w_i\log\frac{\epsilon_i}{w_i}
 \le \log\!\left(\sum_i w_i\frac{\epsilon_i}{w_i}\right)
 =\log\lambda.
 \tag{A18}
$$
The left-hand side equals
$$
 -\frac{M}{A_c}+\log A_c+
       \frac1{A_c}\sum_i\frac{\log c_i}{c_i}.
 \tag{A19}
$$
Rearranging proves the stronger intermediate inequality
$$
 M\ge A_c\log\frac{A_c}{\lambda}
           +\sum_i\frac{\log c_i}{c_i}.
 \tag{A20}
$$
Since $\lambda\le\Lambda_{B,r}$, (A16) follows. ∎

The constant $\Lambda_{B,r}$ is a convenient consequence of a fixed exponential-moment bound, not a sharp characterization of the finite-chain target-rate constraint. In particular, (A16) can be weak or negative for small chains. The theorem asserts necessity and does not assert equality.

#### A3.2 An explicit sufficient allocation

**Theorem A3.2.** For any $\Lambda\in(0,1)$, the continuous problem
$$
 \min_{m_i\ge0}\ \sum_i m_i
 \quad\text{subject to}\quad
 \sum_i e^{-c_i m_i}\le\Lambda
 \tag{A21}
$$
has the unique minimizer
$$
 m_i^*=\frac{\log(A_c c_i/\Lambda)}{c_i},
 \tag{A22}
$$
with value
$$
 M_{\mathrm{cont}}(\Lambda)
 =A_c\log\frac{A_c}{\Lambda}
       +\sum_i\frac{\log c_i}{c_i}.
 \tag{A23}
$$
For $\widehat m_i=\lceil m_i^*\rceil$, all $\widehat m_i\ge1$ and
$$
 \sum_i e^{-c_i\widehat m_i}\le\Lambda,\qquad
 \sum_i\widehat m_i\le M_{\mathrm{cont}}(\Lambda)+n.
 \tag{A24}
$$
Choosing $\Lambda=1-r$ therefore gives an integer allocation and a causal synchronous protocol of rate at least $r$.

*Proof.* Since $A_c c_i\ge1$ and $\Lambda\lt 1$, every $m_i^*$ is strictly positive. The corresponding failure probabilities are
$$
 \epsilon_i^*=\frac{\Lambda}{A_c c_i}=\Lambda w_i,
 \qquad \sum_i\epsilon_i^*=\Lambda.
 \tag{A25}
$$
They attain equality in (A18), so the lower bound (A20) with $\lambda\le\Lambda$ is met by (A22). This proves optimality and (A23). Equality requires both $\lambda=\Lambda$ and equality in logarithmic Jensen; strict concavity then forces $\epsilon_i/w_i$ to be constant. This determines (A25) and hence the unique optimizer.

Rounding up reduces each failure probability and increases each resource by less than one. Because $m_i^*>0$, the rounded values meet the physical lower bound of one opportunity per edge. The inequalities in (A24) follow. Finally, the synchronous protocol delivers at rate
$$
 P_0\ge1-\sum_i e^{-c_i\widehat m_i}
       \ge1-\Lambda=r.
 \tag{A26}
$$
∎

The continuous domain in (A21) is deliberately $m_i\ge0$. Some values in (A22) can be less than one; we do not identify (A22) as the optimizer of a different continuous problem with constraints $m_i\ge1$. Ceiling supplies a feasible physical integer allocation directly.

The logarithmic Jensen argument and the associated convex resource allocation are standard mathematical tools; see Boyd and Vandenberghe [BV04] for the convex-optimization background. The specific inference here combines those tools with the all-policy exposure converse. No priority claim is made for Jensen's inequality, the allocation method, or their generic convex-optimization form.

#### A3.3 The leading resource law under bounded link quality

Let
$$
 M_n^{\mathrm{opt}}(B,r)
 =\min\left\{\sum_{i=1}^n m_i:
      m_i\in\mathbb Z_{\ge1},
      R_n\bigl(B;(1-e^{-c_i m_i})_{i=1}^n\bigr)\ge r\right\}.
 \tag{A27}
$$
This minimum exists: Theorem A3.2 provides a feasible integer allocation, and the attainable total costs form a nonempty subset of the positive integers.

**Corollary A3.3.** Suppose fixed constants $c_-,c_+$ satisfy
$$
 0\lt c_-\le c_{i,n}\le c_+\lt \infty
 \quad\text{for all }i,n.
 \tag{A28}
$$
For fixed $B$ and $r\in(0,1)$,
$$
 M_n^{\mathrm{opt}}(B,r)
 =A_{c,n}\log n+O_{B,r,c_-,c_+}(n),
 \qquad A_{c,n}=\sum_{i=1}^n c_{i,n}^{-1}.
 \tag{A29}
$$

*Proof.* Theorems A3.1–A3.2 give the finite sandwich
$$
 A_c\log\frac{A_c}{\Lambda_{B,r}}
    +\sum_i\frac{\log c_i}{c_i}
 \le M_n^{\mathrm{opt}}(B,r)
 \le
 A_c\log\frac{A_c}{1-r}
    +\sum_i\frac{\log c_i}{c_i}+n.
 \tag{A30}
$$
Under (A28), $n/c_+\le A_c\le n/c_-$, so
$A_c\log A_c=A_c\log n+O(n)$.
Also, $\sum_i(\log c_i)/c_i=O(n)$ uniformly. The remaining constants in (A30) multiply $A_c=O(n)$. ∎

Equation (A29) determines the full coefficient of $n\log n$ for this heterogeneous allocation problem. It does not determine the optimal term of order $n$ or an exact optimal online policy. If some $c_i$ vanish or diverge with $n$, the finite bounds (A30) still apply but the simplified remainder in (A29) need not hold.

### A4. Exact offline availability for one exposure unit

Here $B=1$. At a fixed prospective delivery clock $T$, inspect the two potential availability rows
$$
 X_i^{(0)}=X_{i,T},\qquad X_i^{(1)}=X_{i,T-1}.
 \tag{A31}
$$
All these variables are independent, with $\Pr(X_i^{(a)}=1)=s_i$. Define
$$
 Q_{n,1}(\boldsymbol s)
 =\Pr\left(
   \exists\ a_0=a_{n+1}=0,\ a_i\in\{0,1\}:
   \sum_{i=1}^{n+1}(a_i-a_{i-1})_+\le1,
   X_i^{(a_i)}=1\ \forall i
 \right).
 \tag{A32}
$$
Only ages zero and one can occur in (A32), so the two rows suffice.

**Theorem A4.1.** The exact probability of an available age profile with budget one is
$$
 \begin{aligned}
 Q_{n,1}(\boldsymbol s)
 &=P_0\left(1+\sum_i\epsilon_i+
                  \sum_{i\lt j}\epsilon_i\epsilon_j\right)\\
 &=P_0\left[
       1+\lambda+
       \frac{\lambda^2-\sum_i\epsilon_i^2}{2}\right].
 \end{aligned}
 \tag{A33}
$$
Consequently,
$$
 R_n(1;\boldsymbol s)
 \le
 \min\left\{\min_i s_i,
 P_0\left[1+\lambda+
       \frac{\lambda^2-\sum_i\epsilon_i^2}{2}\right]\right\}.
 \tag{A34}
$$

*Proof.* A nonnegative integer profile that starts and ends at zero and has upward variation at most one either is identically zero, or takes the value one on exactly one nonempty consecutive interval and zero elsewhere. Indeed, height two would already cost two, and two separate intervals of height one would require two upward steps. Conversely every such interval profile has cost one.

Let $F=\{i:X_i^{(0)}=0\}$ be the current-row failure set. If $F$ is empty, the all-zero profile is available. If $F$ is nonempty with first and last indices $i\le j$, a feasible profile exists exactly when
$$
 X_k^{(1)}=1\quad\text{for every }i\le k\le j.
 \tag{A35}
$$
Necessity follows because the single old interval must contain all current failures and hence the whole interval $[i,j]$. For sufficiency choose the old interval $[i,j]$ itself. All current bits outside it are successful by the definition of the first and last failure.

Partition the event by the current failure extremes. These cases are mutually exclusive.

- If $F=\varnothing$, the probability is $P_0$.
- If $F=\{i\}$, current success outside $i$, current failure at $i$, and old success at $i$ have joint probability
  $$
   \left(\epsilon_i\prod_{k\ne i}s_k\right)s_i
   =P_0\epsilon_i.
   \tag{A36}
  $$
- If the first and last failures are $i\lt j$, current bits outside $[i,j]$ must succeed, its two current endpoint bits must fail, and its interior current bits are unrestricted. All old bits on $[i,j]$ must succeed. Independence gives
  $$
   \epsilon_i\epsilon_j
   \left(\prod_{k\lt i\ \text{or}\ k>j}s_k\right)
   \left(\prod_{k=i}^{j}s_k\right)
   =P_0\epsilon_i\epsilon_j.
   \tag{A37}
  $$

Summing proves the first identity in (A33). The second is the elementary identity
$2\sum_{i\lt j}\epsilon_i\epsilon_j=\lambda^2-\sum_i\epsilon_i^2$.

Every actual acceptable output has an available profile of cost at most one, by Lemma 3.2. Thus its probability at every clock is at most $Q_{n,1}$; averaging and optimizing gives $R_n\le Q_{n,1}$. Combining with the cut bound yields (A34). ∎

The quantity in (A33) is an exact **snapshot feasibility probability**, not an exact throughput. The old interval in its definition can be chosen after observing the current row, whereas an actual controller had to decide what old resource to retain before that row was known. Reuse and port constraints also couple outputs at different clocks. For one edge,
$$
 Q_{1,1}=s(1+\epsilon)=1-\epsilon^2,
 \qquad R_1=s,
 \tag{A38}
$$
so the distinction is strict whenever $0\lt s\lt 1$.

The snapshot identity is sharper at finite $n$ than replacing each $\epsilon_i$ by its odds $\epsilon_i/s_i$ in the Poisson-binomial upper bound of Sections 2–5. It does not invalidate that older bound. For small, dispersed failures with $\lambda\to\lambda_*$, both lead to the same limiting upper bracket
$e^{-\lambda_*}(1+\lambda_*+\lambda_*^2/2)$.

### A5. Uniform rare-output memory gain for budget one

**Theorem A5.1.** Let $n\ge16$, let all edge success probabilities equal $s\in(0,1)$, and put
$$
 \epsilon=1-s,\qquad
 \lambda=n\epsilon,\qquad P_0=s^n.
 \tag{A39}
$$
If $\lambda\ge1$, then
$$
 \frac{\lambda^2}{512}\,P_0
 \le R_n(1;s,\ldots,s)
 \le\frac52\,\lambda^2P_0.
 \tag{A40}
$$
The constants are uniform in both $n$ and $s$.

*Proof.* The explicit causal two-slot construction in Sections 2–5, with $B=1$, proves for every $n\ge16$ and $s\in(0,1)$
$$
 R_n(1;s,\ldots,s)\ge
 \frac12\left(\frac{\epsilon^2 n^2}{256}\right)s^n
 =\frac{\lambda^2}{512}P_0.
 \tag{A41}
$$
The proof uses a first-slot maximal success run crossing the middle of the chain, with two observed failed guards; it stores precisely the two endpoint qubits for one clock and completes the complement in the next clock. Its derivation is pointwise in $s$, even though the logarithmic corollary in Sections 2–5 holds $s$ fixed.

Theorem A4.1 gives
$$
 R_n\le s^n
   \left[1+n\epsilon+\binom n2\epsilon^2\right]
 \le P_0\left(1+\lambda+\lambda^2/2\right).
 \tag{A42}
$$
For $\lambda\ge1$, both $1$ and $\lambda$ are at most $\lambda^2$. This proves the upper bound in (A40). ∎

**Corollary A5.2.** For any sequence of homogeneous chains with $s_n\in(0,1)$ and $\lambda_n=n(1-s_n)\to\infty$,
$$
 \log R_n(1;s_n,\ldots,s_n)
 =n\log s_n+2\log\lambda_n+O(1).
 \tag{A43}
$$
More explicitly, for all sufficiently large $n$,
$$
 -\log512
 \le \log R_n-n\log s_n-2\log\lambda_n
 \le\log(5/2).
 \tag{A44}
$$

*Proof.* The assumption $\lambda_n\to\infty$ implies $n\to\infty$ and eventually $\lambda_n\ge1$, $n\ge16$. Take logarithms in (A40). ∎

No condition that $s_n$ converge, stay bounded away from zero, or tend to one is required. In the special rare-failure regime $\epsilon_n\to0$, (A43) implies the leading exponent in Theorem 5.1. One must not replace $n\log s_n$ in (A43) by $-\lambda_n$ while retaining an $O(1)$ remainder unless the higher-order correction, for example $n\epsilon_n^2$, is also controlled. The exact baseline $n\log s_n$ is what makes this strengthened statement uniform.

### Independent finite check

The accompanying script *check_secondary_snapshot.py* enumerates every two-row availability configuration for $n=1,\ldots,6$, using heterogeneous rational success probabilities. It determines feasibility directly by enumerating binary profiles and their upward variation, then separately evaluates the first/last-failure event. All 5,460 configurations give the same deterministic answer. Exact rational probability sums agree with (A33) for all six chain lengths; results are recorded in *SECONDARY_ENUMERATION.json*. This is a finite indexing and event-partition check, not a substitute for the proof or an independent audit decision.



## References


[A16] K. Azuma, A. Mizutani, and H.-K. Lo, *Fundamental rate-loss trade-off for the quantum internet*, Nature Communications 7, 13523 (2016). DOI: https://doi.org/10.1038/ncomms13523 .

[C07] O. A. Collins, S. D. Jenkins, A. Kuzmich, and T. A. B. Kennedy, *Multiplexed Memory-Insensitive Quantum Repeaters*, Physical Review Letters 98, 060502 (2007). DOI: https://doi.org/10.1103/PhysRevLett.98.060502 .

[CK24] S. H. Choe and R. König, *Long-range data transmission in a fault-tolerant quantum bus architecture*, npj Quantum Information 10, 132 (2024). DOI: https://doi.org/10.1038/s41534-024-00928-4 . Full text: https://www.nature.com/articles/s41534-024-00928-4 .

[D21] P. Dhara et al., *Subexponential rate versus distance with time-multiplexed quantum repeaters*, Physical Review A 104, 052612 (2021). DOI: https://doi.org/10.1103/PhysRevA.104.052612 . Manuscript: https://arxiv.org/abs/2105.01002 .

[G25] K. Goodenough, T. Coopmans, and D. Towsley, *On noise in swap ASAP repeater chains: exact analytics, distributions and tight approximations*, Quantum 9, 1744 (2025). DOI: https://doi.org/10.22331/q-2025-05-15-1744 . Inspected version: https://arxiv.org/html/2404.07146v5 .

[I23] Á. G. Iñesta, G. Vardoyan, L. Scavuzzo, and S. Wehner, *Optimal entanglement distribution policies in homogeneous repeater chains with cutoffs*, npj Quantum Information 9, 46 (2023). DOI: https://doi.org/10.1038/s41534-023-00713-9 . Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC11041801/ .

[K23] L. Kamin, E. Shchukin, F. Schmidt, and P. van Loock, *Exact rate analysis for quantum repeaters with imperfect memories and entanglement swapping as soon as possible*, Physical Review Research 5, 023086 (2023). DOI: https://doi.org/10.1103/PhysRevResearch.5.023086 . Manuscript: https://arxiv.org/abs/2203.10318 .

[R09] M. Razavi, M. Piani, and N. Lütkenhaus, *Quantum repeaters with imperfect memories: Cost and scalability*, Physical Review A 80, 032301 (2009). DOI: https://doi.org/10.1103/PhysRevA.80.032301 . Manuscript: https://arxiv.org/abs/0810.5334 .

[BV04] S. Boyd and L. Vandenberghe, *Convex Optimization*, Cambridge University Press (2004). Authors' book page: https://web.stanford.edu/~boyd/cvxbook/ . All optimization steps used here are proved in Appendix A.

[DT21] W. Dai and D. Towsley, *Entanglement Swapping for Repeater Chains with Finite Memory Sizes*, arXiv:2111.10994v1 (2021). https://arxiv.org/abs/2111.10994 . Comparison above is limited to the inspected primary abstract.

[H25] S. Haldar et al., *Reducing classical communication costs in multiplexed quantum repeaters using hardware-aware quasi-local policies*, Communications Physics (2025). DOI: https://doi.org/10.1038/s42005-025-02029-w .
