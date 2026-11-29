# Seed completeness in dephasing-limited repeater control

## Exact causal-control asymptotics, heterogeneous clocks, and retained endpoint results

**Research manuscript — 29 November 2026.**

### Abstract

We study independent exponential generation tasks whose successes must be retained, with a connected weighted graph cost given by differences of completion times. On a path this is the memory-dephasing cost of an ideal quantum repeater chain with immediate end-user measurements and deterministic immediate swapping. For every predictable activation/pause policy, including policies depending on the rare-success parameter, we derive joint first-success, completion-density, and residual-time constraints. These yield exact optimal leading coefficients for pooled and fully time-binned asymptotic BB84 reward per expected cycle time. Both coefficients are attained by activating a fixed seed until its first success and then activating all remaining tasks. Link rates may be heterogeneous. The constants are finite subset objectives built from root integrals and heterogeneous exponential-maxima means; a cut recurrence computes the integrals. Given these constants, a binned optimizer is among at most n prefixes and a pooled leading optimizer among O(n cubed) candidate subsets. On homogeneous paths, the two-endpoint seed is at least 99.5 percent optimal for binned data and more than 98 percent optimal for pooled data throughout an explicit parameter region, uniformly in chain length. A three-link heterogeneous example has different uniquely optimal leading seeds for the two processing objectives. We retain the exact homogeneous seed laws, discrete counterexamples, unbounded gaps against parallel activation, and a separately defined delayed-reset model. The results do not cover discarded successes, resource reassignment, finite-key corrections, or general physical quantum networks.

## 1. Scope, assumptions, and relation to prior work

### 1.1 Assumption register

Sections 2-9 use the following assumptions. Sections 11-17 explicitly extend A1-A2 to graph synchronization costs and heterogeneous rates while retaining the stated physical interpretation only on a path. Every statement specifies any additional restriction it needs.

| ID | Assumption |
|---|---|
| A1 | The network is a path with \(n\geq2\) elementary links and \(n+1\) nodes. Link indices are \(1,\ldots,n\); \(n\) never denotes the number of intermediate stations. |
| A2 | Each activated, unsuccessful elementary link has an independent exponential success clock of common rate \(\lambda>0\). All successful elementary pairs are initially perfect Bell states. |
| A3 | A success is retained until use. There are no cutoffs, purification rounds, multiplexing, or recycling, except the explicitly defined resets in the delayed policy of Section 9. |
| A4 | Bell swaps are deterministic, ideal, and instantaneous. Whenever the two local qubits needed for a swap exist, the swap is performed immediately. Pauli-frame corrections can be tracked classically. |
| A5 | Each stored qubit has independent pure Markov dephasing: an off-diagonal entry is multiplied by \(e^{-\gamma t}\) after storage for \(t\), with a common \(\gamma>0\). There is no additional bit-flip or gate noise. |
| A6 | The end users measure their elementary-link qubits immediately. Their waiting qubits therefore contribute no quantum-storage dephasing. This is a QKD convention, not a delivered-memory-pair convention. |
| A7 | Until Section 9, activation commands and elementary heralds have no additional latency beyond what is represented in the generation clock. Section 9 states a separate, explicit extra-delay model. |
| A8 | A completed cycle is reset before the next independent cycle. Exactly one end-to-end QKD sample is obtained per completed cycle. |
| A9 | The objective is the ideal asymptotic BB84 secret fraction with zero bit error, normalized to omit any common sifting constant. Finite-key corrections and implementation overheads are excluded. Pooled and fully time-binned objectives are distinguished explicitly. |

The homogeneous assumptions in this register apply to the retained seed results in Sections 2-9. Definition N0 states the larger causal control class used in Sections 11-17. Correlated noise, arbitrary physical heralding networks, and non-exponential opportunity processes remain outside this paper.

### 1.2 Literature target and attribution

Kamin, Shchukin, Schmidt, and van Loock [KSSvL23] already define the three-link “overlapping b” policy used in Section 8. Their final journal version, Appendix E.6, printed page 45, compares it with fully parallel generation and asserts optimality for immediate-measurement chains with at most three links, then conjectures general optimality. Equations (E29), (E31), and (E32), together with the unnumbered immediate-measurement generating function in Appendix E.5 on printed page 44, provide the formulas checked below. Our counterexample addresses an unrestricted reading of that comparison, not every practical regime considered there.

Goodenough, Coopmans, and Towsley [GCT25] already derive arbitrary-length generating functions and analyze key rates with and without binning. Their finite list of explicit symbolic evaluations is not an unresolved arbitrary-length problem. Shchukin and van Loock [SvL22] optimize raw waiting time in a different control problem. A public formalization [TT26] treats the separate greedy-swapping recurrence.

The retained results in Sections 2-9 establish seed-policy classification, an explicit finite-parameter regime, and unbounded comparison for both key-rate objectives. The three-link policy, the adjacent-time dephasing identity, convexity arguments, and the central-binomial integral are not claimed as new ingredients.


### 1.3 Full causal-control extension and close comparisons

Sections 11-17 establish the main extension: all predictable activation/pause controls retaining every success have exact optimal leading coefficients achieved by a fixed seed, even with heterogeneous fixed generation rates. This is proved uniformly over controls that themselves depend on the asymptotic parameter. The path specialization gives explicit approximation factors independent of chain length within a stated length-dependent parameter region. For a connected weighted graph the same theorem is a mathematical synchronization result, with root constants computed by a cut-based subset recurrence. It is not an assertion about general physical quantum networks.

Liu, Marano, and Win [LMW24] already give an all-policy bound, linear program, asymptotic achievability, and finite program support for high-fidelity repeater chains. Their model uses a qubit-pair resource budget and neglects memory decay under a long-coherence assumption. Here the objective is key reward per expected cycle time under strong memory dephasing, fixed link rates, and mandatory retention of each success. We therefore claim neither the first all-policy repeater bound nor the first reduction of a quantum control problem to finite static choices. The exact first-success/time constraint and its matching seed coefficients are the specific new result.

Recent dynamic-generation work [G26] studies reassignment of shared generation resources after success, with queues and cutoff decisions. Those controls change rates through resource reassignment and can discard stored entanglement; they are outside Definition N0. A recent two-link holding-time optimization [MLB26] is a further close comparison; only its official abstract was accessible during the bounded literature search, so an unqualified priority claim against it is not made. Standard Poisson identities [LP17], convexity, graph order-cone integration, and fractional programming [CC62] are credited as tools, not independent novelty claims.

## 2. Dephasing and the two rate objectives

Write \(t_i\) for the successful creation time of elementary link \(i\) in a cycle, and set

\[
D(t_1,\ldots,t_n)=\sum_{i=1}^{n-1}|t_i-t_{i+1}|.
\tag{2.1}
\]

### Proposition M1 — Pathwise coherence under immediate endpoint measurement

Under A1–A6, the conditional end-to-end coherence is

\[
c=e^{-\gamma D}.
\tag{2.2}
\]

Equivalently, after the recorded Pauli frame is accounted for, the virtual two-qubit state is

\[
\rho_c=\frac{1+c}{2}|\Phi^+\rangle\langle\Phi^+|
       +\frac{1-c}{2}|\Phi^-\rangle\langle\Phi^-|.
\tag{2.3}
\]

**Proof.** At the intermediate node between links \(i\) and \(i+1\), the two relevant qubits arrive at \(t_i\) and \(t_{i+1}\). Their local Bell measurement takes place at \(\max(t_i,t_{i+1})\). The sum of their storage durations is therefore \(|t_i-t_{i+1}|\). An earlier swap at another node changes the qubit's remote correlation but does not remove this local qubit or alter its local availability. The end-user qubits have zero storage duration by A6. Independent phase errors combine by parity through ideal swaps, so their coherence factors multiply. Multiplying \(e^{-\gamma t}\) over all stored durations yields (2.2). Pure dephasing introduces no bit error and yields (2.3). \(\square\)

This proposition restates the known physical reduction in a convention that fixes the possible factor-of-two ambiguity: \(\gamma\) is the decay rate of one stored qubit's coherence, and \(D\) is the sum of all internal-qubit storage times.

Let \(h_2(x)=-x\log_2x-(1-x)\log_2(1-x)\), with its continuous endpoint values, and define

\[
f(c)=1-h_2\!\left(\frac{1-c}{2}\right),\qquad 0\leq c\leq1.
\tag{2.4}
\]

For a policy with cycle duration \(T\), define

\[
C=\mathbb E[c],\qquad
Y=\mathbb E[f(c)],\qquad
R_{\mathrm{pool}}=\frac{f(C)}{\mathbb E[T]},\qquad
R_{\mathrm{bin}}=\frac{Y}{\mathbb E[T]}.
\tag{2.5}
\]

The pooled objective combines all samples before estimating the phase-error rate. The binned objective retains the full dephasing-time record and uses separate asymptotic key processing conditioned on that record; arbitrarily fine bins are understood as the ideal limit. Public knowledge of the record is allowed. In neither objective is \(\mathbb E[c]/\mathbb E[T]\) itself the secret-key rate. The renewal-reward normalization in (2.5) remains valid when a cycle's quality and duration are correlated.

### Proposition M2 — Finite bins approximate the fully binned objective

Partition the coherence interval \([0,1]\) into \(M\) intervals of width at most \(1/M\). For each bin \(B\) of positive probability, use its conditional mean coherence \(\overline c_B=\mathbb E[c\mid B]\), and define the finite-bin reward
\(Y^{(M)}=\sum_B\Pr(B)f(\overline c_B)\). Then

\[
0\leq Y-Y^{(M)}\leq\omega_f(1/M)\longrightarrow0,
\tag{2.6}
\]

where
\(\omega_f(\delta)=\sup_{|u-v|\leq\delta}|f(u)-f(v)|\)
is the modulus of continuity of \(f\) on \([0,1]\).

**Proof.** Convexity, established in Lemma L3, gives the nonnegative difference by conditional Jensen. Both \(c\) and its conditional mean lie in the same bin, so their difference is at most \(1/M\). Taking conditional expectations and summing gives the upper bound. Continuity on the compact interval implies uniform continuity, hence \(\omega_f(1/M)\to0\). \(\square\)

Thus the ideal fully binned reward is achievable as a limit of finite-bin asymptotic processing. Every strict comparison of two fully binned rates established below survives for a sufficiently fine finite common partition. The required bin count may depend on the parameters; no uniform finite-bin complexity bound is asserted.

## 3. An exact law for all fixed seed sets

Let \(S\subseteq\{1,\ldots,n\}\) be a nonempty fixed seed set, and let \(s=|S|\). Policy \(\mathcal P_S\) activates exactly the links in \(S\) initially. On the first seed success, it activates all remaining unsuccessful links. Already active unsuccessful seeds continue their attempts. Successful links are retained.

Use the notation

\[
m=n-1,\qquad r=\lambda/\gamma,\qquad
H_k=\sum_{j=1}^k\frac1j,\qquad H_0=0.
\tag{3.1}
\]

For \(k\geq1\), put

\[
J_k(r)=r^k
\int_{[0,\infty)^k}
\exp\!\left[-r\sum_{j=1}^k x_j
             -\sum_{j=1}^k|x_j-x_{j-1}|\right]
\,dx_1\cdots dx_k,\qquad x_0=0,
\tag{3.2}
\]

and \(J_0(r)=1\).

### Theorem T1 — Exact seed coherence and cycle time

For every \(n\geq2\), \(r>0\), and nonempty seed set \(S\),

\[
C_S(r)=\frac1s\sum_{i\in S}J_{i-1}(r)J_{n-i}(r),
\qquad
\mathbb E[T_S]=\frac{H_m+1/s}{\lambda}.
\tag{3.3}
\]

**Proof.** Let \(W\) be the first seed-success time and \(I\) its link index. Independent exponential races give \(W\sim\operatorname{Exp}(s\lambda)\), with \(I\) uniform on \(S\), independent of \(W\). Conditional on \(I\) and \(W\), each unsuccessful seed has an independent \(\operatorname{Exp}(\lambda)\) residual waiting time. Each newly activated link has an independent fresh clock with the same law. Thus all \(n-1\) other completion times, measured from \(W\), are independent \(\operatorname{Exp}(\lambda)\) variables \(X_j\), while the winner has relative time zero.

Translation by \(W\) leaves (2.1) unchanged. Conditional on \(I=i\), its left and right parts involve disjoint independent residual clocks. On each side, substitute \(x=\gamma X\) in the exponential-density integral. The two conditional coherence factors are precisely \(J_{i-1}(r)\) and \(J_{n-i}(r)\). Averaging over \(I\) proves the first identity.

The final completion time is \(W+\max(X_1,\ldots,X_m)\). The maximum has expectation

\[
\begin{aligned}
\mathbb E[\max_jX_j]
&=\int_0^\infty\{1-(1-e^{-\lambda t})^m\}\,dt\\
&=\frac1\lambda\int_0^1\frac{1-(1-u)^m}{u}\,du
=\frac{H_m}{\lambda}.
\end{aligned}
\]

The last equality follows by substituting \(v=1-u\) and summing \(1+v+\cdots+v^{m-1}\). Add \(\mathbb E[W]=1/(s\lambda)\). \(\square\)

Let \(\mathcal P\) denote full parallel generation, \(S=\{1,\ldots,n\}\), and \(\mathcal E\) denote endpoint-triggered generation, \(S=\{1,n\}\). Then

\[
C_{\mathcal P}=\frac1n\sum_{k=0}^mJ_kJ_{m-k},
\qquad C_{\mathcal E}=J_m,
\tag{3.4}
\]

\[
\mathbb E[T_{\mathcal P}]=\frac{H_n}{\lambda},
\qquad
\mathbb E[T_{\mathcal E}]=\frac{H_m+1/2}{\lambda}.
\tag{3.5}
\]

For \(n>2\), endpoint-triggered generation has strictly worse raw throughput, since \(1/2>1/n\). The theorems below compare the full secret-key rates.

## 4. The half-path integral and an explicit error estimate

Define

\[
A_k=\frac{\binom{2k}{k}}{2^k},\qquad k\geq0.
\tag{4.1}
\]

### Lemma L1 — Central-binomial evaluation

For every integer \(k\geq0\),

\[
\int_{[0,\infty)^k}
e^{-\sum_{j=1}^k|x_j-x_{j-1}|}\,dx
=A_k,\qquad x_0=0,
\tag{4.2}
\]

where the zero-dimensional integral is \(1\). Consequently,

\[
\sum_{j=0}^mA_jA_{m-j}=2^m.
\tag{4.3}
\]

**Proof.** On bounded functions on \([0,\infty)\), define

\[
(Lg)(x)=\int_0^\infty e^{-|x-y|}g(y)\,dy.
\]

Since \(\int_0^\infty e^{-|x-y|}\,dy=2-e^{-x}\leq2\), the operator norm is at most \(2\). For \(0\leq t\lt 1/2\), the series

\[
F(t,x)=\sum_{k=0}^{\infty}t^k(L^k1)(x)
\]

converges uniformly in \(x\), is bounded, and satisfies \(F=1+tLF\). By iterating the kernel and applying Tonelli, \((L^k1)(0)\) is the integral in (4.2).

For a bounded continuous \(g\), direct differentiation of

\[
(Lg)(x)=e^{-x}\int_0^x e^y g(y)\,dy
       +e^x\int_x^\infty e^{-y}g(y)\,dy
\]

gives \((Lg)''=Lg-2g\) on \(x>0\) and the right-boundary identity \((Lg)'(0)=Lg(0)\). Applying these to \(F=1+tLF\) yields

\[
F_{xx}=(1-2t)F-1,\qquad F_x(t,0)=F(t,0)-1.
\tag{4.4}
\]

Set \(a=\sqrt{1-2t}>0\). Boundedness excludes the growing exponential, so the general bounded solution is

\[
F(t,x)=a^{-2}+B e^{-ax},\qquad
B=\frac{1-a^{-2}}{1+a}.
\]

It follows that \(F(t,0)=a^{-1}=(1-2t)^{-1/2}\). The binomial series has coefficient \(\binom{2k}{k}/2^k=A_k\). Coefficient comparison proves (4.2). Squaring the generating function gives \((1-2t)^{-1}\), whose coefficient of \(t^m\) is \(2^m\), proving (4.3). \(\square\)

This is a standard symmetric random-walk half-line integral. The proof is included to make the present argument independent of an external fluctuation theorem.

### Lemma L2 — Uniform first-order control

For every \(k\geq0\) and \(r>0\),

\[
A_k(1-k^2r)\leq \frac{J_k(r)}{r^k}\leq A_k.
\tag{4.5}
\]

For \(k+\ell=m\),

\[
A_kA_\ell[1-(k^2+\ell^2)r]
\leq\frac{J_k(r)J_\ell(r)}{r^m}
\leq A_kA_\ell.
\tag{4.6}
\]

The lower bounds are valid even when negative; they are useful when positive.

**Proof.** The case \(k=0\) is immediate. For a nonzero-dimensional path, let

\[
V(x)=\sum_{j=1}^k|x_j-x_{j-1}|,\qquad
Q(x)=\sum_{j=1}^k x_j.
\]

Since \(x_0=0\), every \(x_j\leq V(x)\), so \(Q(x)\leq kV(x)\). Homogeneity and Lemma L1 give

\[
\int e^{-aV(x)}\,dx=a^{-k}A_k,\quad a>0,
\qquad
\int V(x)e^{-V(x)}\,dx=kA_k.
\tag{4.7}
\]

Differentiation at \(a=1\) is justified, for example, by domination with a constant multiple of \(e^{-V/2}\), which is integrable by the first identity. Hence \(\int Qe^{-V}\leq k^2A_k\). Integrating
\(1-rQ\leq e^{-rQ}\leq1\) against \(e^{-V}\) proves (4.5).

For the two independent paths, apply the same inequality to \(Q(x)+Q(y)\) under the product measure. The two first-moment bounds give \(k^2+\ell^2\), proving (4.6) without a sign restriction on separate factors. \(\square\)

Define the seed weight

\[
W_S=\frac1s\sum_{i\in S}A_{i-1}A_{n-i}.
\tag{4.8}
\]

Since \(k^2+\ell^2\leq m^2\), Theorem T1 and Lemma L2 imply

\[
r^mW_S(1-m^2r)\leq C_S(r)\leq r^mW_S,
\qquad
\lim_{r\downarrow0}\frac{C_S(r)}{r^m}=W_S.
\tag{4.9}
\]

In particular,

\[
W_{\mathcal E}=A_m,\qquad W_{\mathcal P}=\frac{2^m}{n}.
\tag{4.10}
\]

## 5. Entropy control and the exact binned moment expansion

### Lemma L3 — Entropy series and bounds

For \(0\leq c\leq1\),

\[
f(c)=\frac1{\ln2}
\sum_{j=1}^{\infty}\frac{c^{2j}}{(2j)(2j-1)}.
\tag{5.1}
\]

For \(0\lt c\lt 1\),

\[
\frac{c^2}{2\ln2}\leq f(c)
\leq\frac{c^2}{2(1-c^2)\ln2},
\qquad
f(c)\sim\frac{c^2}{2\ln2}\quad(c\downarrow0).
\tag{5.2}
\]

Moreover \(f\) is convex on \([0,1]\) and strictly convex on \((0,1)\).

**Proof.** Direct differentiation gives

\[
f'(c)=\frac1{2\ln2}\ln\frac{1+c}{1-c},
\qquad
f''(c)=\frac1{(1-c^2)\ln2}>0.
\]

Expand \(f''\) as a geometric series on \(|c|\lt 1\), integrate twice, and use \(f(0)=f'(0)=0\). This gives (5.1) for \(c\lt 1\), and monotone convergence gives its endpoint value at \(c=1\). The lower bound in (5.2) retains the first term. For the upper bound, use \(1/[(2j)(2j-1)]\leq1/2\) and sum \(\frac12\sum_{j\geq1}c^{2j}\). The asymptotic and convexity follow. \(\square\)

For \(m\geq1\), define the positive finite dimension constant

\[
K_m=\frac1{\ln2}\sum_{j=1}^{\infty}
\frac1{(2j)^{m+1}(2j-1)}.
\tag{5.3}
\]

Equivalently, Tonelli and the gamma integral give

\[
K_m=\frac1{\Gamma(m)}
\int_0^\infty t^{m-1}f(e^{-t})\,dt.
\tag{5.4}
\]

### Theorem T2 — Binned reward law and explicit asymptotics

For every seed set \(S\),

\[
Y_S(r)=\frac1{\ln2}
\sum_{j=1}^{\infty}
\frac{C_S(r/(2j))}{(2j)(2j-1)}.
\tag{5.5}
\]

Moreover,

\[
r^mW_SK_m(1-m^2r/2)
\leq Y_S(r)\leq r^mW_SK_m.
\tag{5.6}
\]

In particular,

\[
\frac{R_{S,\mathrm{pool}}}{\lambda}
\sim\frac{W_S^2\,r^{2m}}
{2\ln2\,(H_m+1/s)},
\qquad
\frac{R_{S,\mathrm{bin}}}{\lambda}
\sim\frac{W_SK_m\,r^m}{H_m+1/s}.
\tag{5.7}
\]

**Proof.** Every term of (5.1) is nonnegative. Tonelli therefore permits expectation to pass through the sum:

\[
\mathbb E[f(e^{-\gamma D})]
=\frac1{\ln2}\sum_{j\geq1}
\frac{\mathbb E[e^{-2j\gamma D}]}{(2j)(2j-1)}.
\]

Replacing the dephasing rate \(\gamma\) by \(2j\gamma\) replaces \(r\) by \(r/(2j)\), proving (5.5). Apply (4.9) at that argument. The upper sum is \(r^mW_SK_m\). Each lower factor is at least \(1-m^2r/2\), proving (5.6). Equations (3.3), (4.9), and (5.2) then give (5.7). \(\square\)

The two objectives have different powers of \(r\). In the limit of fixed \(\gamma\) and \(\lambda\downarrow0\), both absolute rates nevertheless vanish. The ratios below describe relative scheduling efficiency in that regime.

## 6. All-length gaps against full parallel generation

Define

\[
b_n=\frac{nA_{n-1}}{2^{n-1}}
=\frac{n\binom{2n-2}{n-1}}{4^{n-1}},
\tag{6.1}
\]

\[
G_n=b_n^2\frac{H_n}{H_{n-1}+1/2},
\qquad
B_n=b_n\frac{H_n}{H_{n-1}+1/2}.
\tag{6.2}
\]

### Theorem T3 — Limiting rate gaps

For every fixed \(n\geq2\),

\[
\lim_{r\downarrow0}
\frac{R_{\mathcal E,\mathrm{pool}}}
     {R_{\mathcal P,\mathrm{pool}}}=G_n,
\qquad
\lim_{r\downarrow0}
\frac{R_{\mathcal E,\mathrm{bin}}}
     {R_{\mathcal P,\mathrm{bin}}}=B_n.
\tag{6.3}
\]

For \(n=2\), both ratios equal \(1\), because the policies coincide. For every \(n\geq3\), \(G_n>1\) and \(B_n>1\). As \(n\to\infty\),

\[
G_n\sim\frac n\pi,\qquad
B_n\sim\sqrt{\frac n\pi}.
\tag{6.4}
\]

**Proof.** Insert (4.10) into (5.7) and cancel the common constants. For \(n=3\), direct evaluation gives

\[
b_3=\frac98,\qquad
G_3=\frac{297}{256},\qquad B_3=\frac{33}{32}.
\tag{6.5}
\]

The exact ratio

\[
\frac{b_{n+1}}{b_n}
=\frac{(n+1)(2n-1)}{2n^2}>1\quad(n>1)
\tag{6.6}
\]

shows \(b_n\geq b_4=5/4\) for \(n\geq4\). Also

\[
\frac{H_n}{H_{n-1}+1/2}
\geq\frac{H_n}{H_n+1/2}
\geq\frac{H_4}{H_4+1/2}=\frac{25}{31}.
\]

Thus \(G_n\geq625/496>1\) and \(B_n\geq125/124>1\) for \(n\geq4\). Finally, the central-binomial asymptotic
\(\binom{2m}{m}/4^m\sim1/\sqrt{\pi m}\), together with
\(H_n/(H_{n-1}+1/2)\to1\), proves (6.4). \(\square\)

### Theorem T4 — Explicit finite-parameter advantage

For \(n\geq3\), \(m=n-1\), and \(0\lt r\leq1/m^2\),

\[
\frac{R_{\mathcal E,\mathrm{pool}}}
     {R_{\mathcal P,\mathrm{pool}}}
\geq G_n(1-m^2r)^2
\left[1-r^{2m}\left(\frac{2^m}{n}\right)^2\right].
\tag{6.7}
\]

For every \(r>0\),

\[
\frac{R_{\mathcal E,\mathrm{bin}}}
     {R_{\mathcal P,\mathrm{bin}}}
\geq (1-m^2r/2)B_n,
\tag{6.8}
\]

with a useful positive bound whenever \(m^2r\lt 2\). In particular, throughout

\[
0\lt r\leq\frac1{100m^2},
\tag{6.9}
\]

both policies satisfy the strict comparisons

\[
\frac{R_{\mathcal E,\mathrm{pool}}}
     {R_{\mathcal P,\mathrm{pool}}}>\frac{49}{50}G_n>1,
\qquad
\frac{R_{\mathcal E,\mathrm{bin}}}
     {R_{\mathcal P,\mathrm{bin}}}\geq\frac{199}{200}B_n>1.
\tag{6.10}
\]

**Proof.** Let \(U=r^m2^m/n\). Equations (4.9) and (4.10) give
\(C_{\mathcal E}\geq A_mr^m(1-m^2r)\) and
\(C_{\mathcal P}\leq U\). In the stated pooled range, the first lower bound is nonnegative and \(U\lt 1\). Use the lower entropy bound for \(\mathcal E\), the upper entropy bound for \(\mathcal P\), and the exact time ratio:

\[
\frac{R_{\mathcal E,\mathrm{pool}}}{R_{\mathcal P,\mathrm{pool}}}
\geq
\frac{C_{\mathcal E}^2}{C_{\mathcal P}^2}
(1-C_{\mathcal P}^2)
\frac{H_n}{H_m+1/2}.
\]

Substitution proves (6.7). When its displayed lower factor is positive, the binned comparison follows by dividing the lower and upper bounds in (5.6); otherwise (6.8) is immediate from positivity of the rate ratio.

In (6.9), \(1-m^2r\geq99/100\). Since \(m\geq2\),
\((2r)^m\leq(1/200)^m\leq1/40000\), so \(U\leq1/120000\). Hence

\[
(99/100)^2(1-1/120000^2)>49/50.
\]

The binned factor is at least \(199/200\). For \(n=3\),
\((49/50)(297/256)>1\) and
\((199/200)(33/32)>1\). For \(n\geq4\), use the lower bounds in the proof of T3:
\((49/50)(625/496)>1\) and
\((199/200)(125/124)>1\). \(\square\)

**Corollary C1 — Failure of a length-independent approximation factor.**
Choose, for example, \(r_n=1/[100(n-1)^2]\). The ratio between the best seed policy and full parallel generation is unbounded as \(n\to\infty\), for both objectives. This follows from (6.4), (6.10), and the optimality result in the next section. It is stronger than merely interchanging two asymptotic limits: an explicit finite parameter is supplied for each chain length.

## 7. Unique optimality among seed policies

### Lemma L4 — Endpoint dominance of the limiting weights

For \(n\geq3\), write \(w_i=A_{i-1}A_{n-i}\). Then

\[
w_1=w_n=A_m,
\qquad
\max_{2\leq i\leq n-1}\frac{w_i}{A_m}
=\frac{m}{2m-1}\leq\frac23.
\tag{7.1}
\]

**Proof.** The successive ratio

\[
\frac{A_{k+1}}{A_k}=\frac{2k+1}{k+1}
=2-\frac1{k+1}
\]

is strictly increasing. Therefore \(A_k\) is strictly log-convex. If \(1\leq a\leq b\), then
\[
\frac{A_{a-1}A_{b+1}}{A_aA_b}
=\frac{A_{b+1}/A_b}{A_a/A_{a-1}}>1.
\]
Thus, among products with \(a+b=m\), the maxima are exactly \(a=0,m\); under the interior constraint \(a,b\geq1\), the maximum is \(A_1A_{m-1}\). Since \(A_1=1\), its ratio to \(A_m\) is \(m/(2m-1)\), bounded by \(2/3\) for \(m\geq2\). \(\square\)

### Theorem T5 — Unique finite-\(r\) optimal seed

Under A1–A9, fix \(n\geq3\) and
\(0\lt r\leq1/[100(n-1)^2]\). Among all nonempty fixed seed sets, the two-endpoint seed \(S=\{1,n\}\) uniquely maximizes both \(R_{\mathrm{pool}}\) and \(R_{\mathrm{bin}}\).

**Proof.** Put \(H=H_m\geq3/2\), and normalize weights by \(A_m\). An endpoint singleton has exactly the same coherence \(J_m\), and therefore the same binned reward by (5.5), as the endpoint pair for every \(r\). Its mean duration \((H+1)/\lambda\) is strictly larger than \((H+1/2)/\lambda\). Both endpoint singletons are thus strictly inferior for every \(r>0\).

For the remaining competing sets, Lemma L4 implies

\[
\frac{W_S}{A_m}\leq
\begin{cases}
2/3,&s=1\ \text{with an interior seed},\\
5/6,&s=2\ \text{and }S\ne\{1,n\},\\
2(s+1)/(3s),&s\geq3.
\end{cases}
\tag{7.2}
\]

The last bound permits at most two endpoint weights equal to \(A_m\) and bounds each of the remaining \(s-2\) weights by \(2A_m/3\).

For \(s>2\), the ratio \((H+1/2)/(H+1/s)\) decreases as \(H\) increases, so it is at most \(4s/(3s+2)\). Consequently the leading pooled score satisfies

\[
\left(\frac{W_S}{A_m}\right)^2
\frac{H+1/2}{H+1/s}
\leq \frac{16(s+1)^2}{9s(3s+2)}
\leq\frac{256}{297},
\quad s\geq3.
\tag{7.3}
\]

The last rational function decreases for \(s>0\): the derivative of
\((s+1)^2/[s(3s+2)]\) has numerator
\(-2(s+1)(2s+1)\). Its maximum over integers \(s\geq3\) is attained at \(3\). For \(s=1,2\), the corresponding bounds are \(4/9\) and \(25/36\), both smaller than \(256/297\).

For the binned leading score, the same calculation gives

\[
\frac{W_S}{A_m}
\frac{H+1/2}{H+1/s}
\leq\frac{8(s+1)}{3(3s+2)}
\leq\frac{32}{33},
\quad s\geq3,
\tag{7.4}
\]

because this rational function is decreasing. The \(s=1,2\) bounds \(2/3\) and \(5/6\) are again smaller.

It remains to transfer these fixed gaps to finite \(r\), uniformly over all seed sets. By (4.9),

\[
C_S\leq W_Sr^m\leq A_mr^m\leq(2r)^m\leq1/40000,
\qquad
C_{\mathcal E}\geq(99/100)A_mr^m.
\]

The entropy bounds yield

\[
\frac{R_{S,\mathrm{pool}}}{R_{\mathcal E,\mathrm{pool}}}
\leq
\frac{256/297}
{(99/100)^2(1-1/40000^2)}\lt 1.
\tag{7.5}
\]

For the binned objective, (5.6) and (7.4) give

\[
\frac{R_{S,\mathrm{bin}}}{R_{\mathcal E,\mathrm{bin}}}
\leq\frac{32/33}{199/200}
=\frac{6400}{6567}\lt 1.
\tag{7.6}
\]

The excluded endpoint singletons were already handled exactly, completing the uniqueness proof. \(\square\)

### Theorem T6 — Independent per-cycle randomization cannot improve the optimum

In the regime of T5, suppose each cycle independently chooses a nonempty seed set \(S\) with probabilities \(\alpha_S\), independently of all generation and dephasing randomness. Whether or not its seed label is retained for key processing, such randomization cannot exceed the endpoint-pair rate for either objective. Equality requires all probability to be assigned to \(\{1,n\}\).

**Proof.** Let \(T_S\) denote the already computed mean duration. If all labels are discarded before pooled processing, the cycle-mixture coherence and mean duration are
\(\sum_S\alpha_SC_S\) and \(\sum_S\alpha_ST_S\). Convexity of \(f\) gives

\[
f\!\left(\sum_S\alpha_SC_S\right)
\leq\sum_S\alpha_Sf(C_S)
\leq R_{\mathcal E,\mathrm{pool}}\sum_S\alpha_ST_S.
\tag{7.7}
\]

If labels are retained, the first expression is replaced directly by the middle one. For binned processing, rewards are linear:

\[
\sum_S\alpha_SY_S
\leq R_{\mathcal E,\mathrm{bin}}\sum_S\alpha_ST_S.
\tag{7.8}
\]

T5 makes the second inequalities strict whenever any inferior seed set has positive probability. Divide by the positive mixture mean duration. \(\square\)

Theorems T5 and T6 do not establish optimality among arbitrary adaptive scheduling, state-dependent cutoffs, or policies with additional switching stages.

## 8. Exact three-link discrete-time counterexample

This section uses a separate, explicitly discrete model. Each activated unsuccessful link succeeds independently in each slot with probability \(p\in(0,1)\); write \(q=1-p\). Each stored internal qubit has per-slot coherence factor \(z\in(0,1)\). The other physical assumptions match A3–A6. At the end of a slot, successes are heralded and swaps are made; newly activated links can first attempt in the following slot.

Full parallel policy \(\mathcal P\) attempts all three links immediately. Endpoint-triggered policy \(\mathcal E\) initially attempts the two outer links, and starts the middle link after the first slot with at least one endpoint success. Simultaneous endpoint successes in that slot are both retained. This is exactly the source's three-link “overlapping b” policy, not a new three-link protocol.

### Proposition D1 — Exact rational coherence and duration

The source formulas [KSSvL23, (E29), (E31), (E32), and the unnumbered immediate-measurement generating function in Appendix E.5, printed page 44] give

\[
C_{\mathcal E}
=\frac{p^3z\{z+q[2-z^2(1+q+q^2z)]\}}
{(1-q^2)(1-qz)(1-q^2z)(1-qz^2)},
\tag{8.1}
\]

\[
C_{\mathcal P}
=\frac{p^3[1+q^2z-2q^3z^2-2q^2z^3+q^3z^4+q^5z^5]}
{(1-q^3)(1-qz)^2(1-q^2z)(1-qz^2)},
\tag{8.2}
\]

\[
T_{\mathcal E}
=\frac{8-3p(3-p)}{p(2-p)^2},
\qquad
T_{\mathcal P}
=\frac3p-\frac3{1-q^2}+\frac1{1-q^3}.
\tag{8.3}
\]

Here \(T\) denotes the mean number of slots.

**Independent verification method.** Represent completed elementary links by a subset \(A\subseteq\{1,2,3\}\). Its per-slot dephasing count is

\[
d(A)=\sum_{i=1}^2
|\mathbf1_{\{i\in A\}}-\mathbf1_{\{i+1\in A\}}|.
\]

For \(\mathcal P\), all unsuccessful links are active. For \(\mathcal E\), only the two endpoints are active when \(A=\varnothing\); after any success, every unsuccessful link is active. Let \(U(A)\) be that active set, \(a=|U(A)|\), and set the terminal remaining coherence \(Q_{\{1,2,3\}}=1\) and terminal remaining mean time \(L_{\{1,2,3\}}=0\). Conditioning on the next slot and moving the zero-success term to the left gives the finite recurrences

\[
Q_A=
\frac{z^{d(A)}
\displaystyle\sum_{\varnothing\ne B\subseteq U(A)}
p^{|B|}q^{a-|B|}Q_{A\cup B}}
{1-z^{d(A)}q^a},
\tag{8.4}
\]

\[
L_A=
\frac{1+
\displaystyle\sum_{\varnothing\ne B\subseteq U(A)}
p^{|B|}q^{a-|B|}L_{A\cup B}}
{1-q^a}.
\tag{8.5}
\]

Backward substitution over the eight subsets gives
\(Q_\varnothing=C\) and \(L_\varnothing=T\), and verifies (8.1)–(8.3). No entropy evaluation is used in these recurrences.

### Proposition D2 — A rational certificate of more than 11% pooled improvement

At

\[
p=\frac1{1000},\qquad z=\frac{99}{100},
\tag{8.6}
\]

endpoint-triggered generation satisfies

\[
\frac{R_{\mathcal E,\mathrm{pool}}}
     {R_{\mathcal P,\mathrm{pool}}}>\frac{111}{100}.
\tag{8.7}
\]

**Proof.** Direct rational substitution into D1 gives

\[
\begin{array}{ll}
C_{\mathcal P}=
\dfrac{9386696054864902594501}
{905390168912927311891501},
&
C_{\mathcal E}=
\dfrac{6271482390356601}
{549495307792353601},
\\[8pt]
T_{\mathcal P}=
\dfrac{10981011997000}{5991004999},
&
T_{\mathcal E}=
\dfrac{7991003000}{3996001}.
\end{array}
\tag{8.8}
\]

Integer cross-multiplication proves the convenient strict rational bounds

\[
C_{\mathcal E}>\frac{114131}{10^7},
\quad C_{\mathcal P}\lt \frac{103676}{10^7},
\quad T_{\mathcal P}>\frac{18329}{10},
\quad T_{\mathcal E}\lt 2000.
\tag{8.9}
\]

By Lemma L3,

\[
\frac{R_{\mathcal E,\mathrm{pool}}}{R_{\mathcal P,\mathrm{pool}}}
\geq\frac{C_{\mathcal E}^2(1-C_{\mathcal P}^2)T_{\mathcal P}}
{C_{\mathcal P}^2T_{\mathcal E}}
>
\frac{1492036165049859273767555391}
{1343589122000000000000000000}.
\tag{8.10}
\]

The final fraction exceeds \(111/100\), because their difference is

\[
\frac{652239629859273767555391}
{1343589122000000000000000000}>0.
\tag{8.11}
\]

This proves (8.7) using rational arithmetic only. \(\square\)

For scale, noncertifying decimal evaluations are

\[
\begin{aligned}
C_{\mathcal P}&\approx0.0103675701119388174,&
C_{\mathcal E}&\approx0.0114131682316867104,\\
T_{\mathcal P}&\approx1832.91651381244324,&
T_{\mathcal E}&\approx1999.75000006256255,\\
R_{\mathcal P,\mathrm{pool}}&\approx4.23022630657736730\times10^{-8},&
R_{\mathcal E,\mathrm{pool}}&\approx4.69884051268344687\times10^{-8}.
\end{aligned}
\]

The actual pooled ratio is approximately \(1.11077757361998690\). The analytical certificate is (8.10)–(8.11), not the decimal evaluation.

### Proposition D3 — A rational certificate for full binning at the same parameters

At (8.6), endpoint-triggered generation also has a strictly larger fully binned rate, with

\[
\frac{R_{\mathcal E,\mathrm{bin}}}
     {R_{\mathcal P,\mathrm{bin}}}
>
\frac{43902085964006}{43671786084829}
>1.
\tag{8.12}
\]

**Proof.** Keep \(p=1/1000\) fixed and regard (8.1)–(8.2) as functions of their coherence argument. Write

\[
L_{\mathcal E}=\sum_{j=1}^5
\frac{C_{\mathcal E}(z^{2j})}{(2j)(2j-1)},
\qquad
U_{\mathcal P}=\sum_{j=1}^5
\frac{C_{\mathcal P}(z^{2j})}{(2j)(2j-1)}
+\frac{C_{\mathcal P}(z^{12})}{10}.
\tag{8.13}
\]

The discrete version of the nonnegative entropy series gives
\(\ln2\,Y_{\mathcal E}\geq L_{\mathcal E}\).
For \(\mathcal P\), the function \(C_{\mathcal P}(u)=\mathbb E[u^D]\) is nondecreasing on \([0,1]\), and \(z^{2j}\leq z^{12}\) for \(j\geq6\). Its omitted series tail is therefore at most

\[
C_{\mathcal P}(z^{12})
\sum_{j=6}^\infty\frac1{(2j)(2j-1)}
\leq
C_{\mathcal P}(z^{12})
\sum_{j=6}^\infty\frac1{2j(j-1)}
=\frac{C_{\mathcal P}(z^{12})}{10}.
\]

Hence \(\ln2\,Y_{\mathcal P}\leq U_{\mathcal P}\).
All quantities in (8.13) are rational. Substitution of (8.6) and integer arithmetic give the strict bounds

\[
L_{\mathcal E}>\frac{17}{10000},
\qquad
U_{\mathcal P}\lt \frac{31}{20000}.
\tag{8.14}
\]

The factor \(\ln2\) cancels from the rate comparison. Using (8.8),

\[
\frac{R_{\mathcal E,\mathrm{bin}}}{R_{\mathcal P,\mathrm{bin}}}
>
\frac{34}{31}\frac{T_{\mathcal P}}{T_{\mathcal E}}
=\frac{43902085964006}{43671786084829}>1.
\]

Equivalently, the final positive difference can be checked as

\[
\frac{17}{10000}T_{\mathcal P}
-\frac{31}{20000}T_{\mathcal E}
=\frac{3915097946009}{239520379860020}>0.
\tag{8.15}
\]

This is a five-term rational certificate with an explicit infinite-tail bound. \(\square\)

The lower ratio in (8.12) is approximately \(1.0052734\); numerical evaluation of the convergent series gives an actual ratio approximately \(1.0139392\). The proof uses the rational lower bound, not that numerical estimate.

### Proposition D4 — The discrete small-\(p\) transition

For fixed \(z\in(0,1)\), as \(p\downarrow0\),

\[
\frac{C_{\mathcal P}}{p^2}\longrightarrow
\frac{(1+z)^2}{3(1-z)^2},
\qquad
\frac{C_{\mathcal E}}{p^2}\longrightarrow
\frac{z(z+2)}{2(1-z)^2},
\tag{8.16}
\]

\[
pT_{\mathcal P}\longrightarrow\frac{11}{6},
\qquad pT_{\mathcal E}\longrightarrow2,
\tag{8.17}
\]

and therefore

\[
\frac{R_{\mathcal E,\mathrm{pool}}}
     {R_{\mathcal P,\mathrm{pool}}}
\longrightarrow
\frac{33z^2(z+2)^2}{16(z+1)^4}.
\tag{8.18}
\]

The limit is greater than \(1\) exactly when

\[
z>z_*=
\sqrt{\frac{\sqrt{33}}{\sqrt{33}-4}}-1
\approx0.814617940441914.
\tag{8.19}
\]

**Proof.** Cancel the first-order factors \(1-q^2\sim2p\) and \(1-q^3\sim3p\) in (8.1)–(8.3), then let \(q\uparrow1\); this gives (8.16)–(8.17). Apply the quadratic entropy asymptotic in (5.2) to obtain (8.18). Its positive square root exceeds \(1\) if and only if
\(\sqrt{33}z(z+2)>4(z+1)^2\).
Since \(z(z+2)=(z+1)^2-1\), this is equivalent to
\((\sqrt{33}-4)(z+1)^2>\sqrt{33}\), proving (8.19). The boundary lies in \((0,1)\) and is unique because the left side is strictly increasing there. As \(z\uparrow1\), the limit in (8.18) tends to \(297/256\), matching T3 for \(n=3\). \(\square\)

The finite example establishes a reversal within the original discrete protocol comparison. It does not say that endpoint activation is superior for every \(p,z\), nor that either policy is globally optimal beyond the policy class of T5.

## 9. Explicit extra activation latency

To avoid an unphysical instantaneous global pause, we use the following separate model, for \(n\geq3\).

**Assumption A10 — Synchronous equal-latency heralding with reset.**
Each initial endpoint success emits a herald carrying its identity and cycle label. Its message reaches every link controller after exactly the same additional delay \(d\geq0\), independent of sender and receiver; shorter routes may be padded by local waiting. The first received herald is therefore the first generated herald. At that common receipt time, all controllers retain only the winning endpoint pair and restart every other link with a fresh independent exponential clock. Any nonwinning seed pair generated during the delay is discarded. Later heralds from that activation stage or an earlier cycle are ignored using their labels. Local switching at receipt is instantaneous.

A10 is an explicitly idealized synchronous signaling model. It requires a common fixed latency and reset capability. It is not a theorem for arbitrary asynchronous propagation networks. The signal need not stop any remote process at the unobserved first-success time.

Let \(\mathcal E_d\) denote this delayed policy, put \(a=\gamma d\), and continue to use \(m=n-1\).

### Theorem T7 — Exact delayed law and pooled threshold

Under A1–A10,

\[
C_{\mathcal E_d}=e^{-a}J_m(r),
\qquad
\mathbb E[T_{\mathcal E_d}]
=\frac{H_m+1/2}{\lambda}+d.
\tag{9.1}
\]

For fixed \(n,\gamma,d\), as \(\lambda\downarrow0\),

\[
\frac{R_{\mathcal E_d,\mathrm{pool}}}
     {R_{\mathcal P,\mathrm{pool}}}
\longrightarrow e^{-2a}G_n.
\tag{9.2}
\]

Thus the limiting ratio exceeds \(1\) exactly for

\[
d\lt \frac{\ln G_n}{2\gamma}.
\tag{9.3}
\]

At equality, the leading limit alone does not decide the finite-\(\lambda\) comparison. For \(0\lt r\leq1/m^2\),

\[
\frac{R_{\mathcal E_d,\mathrm{pool}}}
     {R_{\mathcal P,\mathrm{pool}}}
\geq
e^{-2a}G_n(1-m^2r)^2
\left[1-r^{2m}\left(\frac{2^m}{n}\right)^2\right]
\frac{H_m+1/2}{H_m+1/2+\lambda d}.
\tag{9.4}
\]

**Proof.** The first endpoint success occurs after mean \(1/(2\lambda)\). For the next \(d\) time units, exactly one qubit of the retained winning pair remains stored: its user's qubit was measured immediately. No interior link has yet been activated, and the opposite endpoint's discarded pair cannot participate in the retained chain. At the common receipt time, the other \(m\) links restart independently, giving exactly the anchored residual model of T1. The retained dephasing cost is \(d+D_{\mathrm{res}}\), and the duration is \(W+d+\max_jX_j\). This proves (9.1).

Apply (5.2) and (4.9), noting \(\lambda d\to0\), to obtain (9.2). The criterion (9.3) follows because \(G_n>1\) for \(n\geq3\). The same lower- and upper-entropy comparison as in T4, with the extra coherence and time factors, proves (9.4). \(\square\)

For the binned objective, define

\[
K_m(a)=\frac1{\ln2}\sum_{j=1}^{\infty}
\frac{e^{-2ja}}{(2j)^{m+1}(2j-1)},\qquad a\geq0.
\tag{9.5}
\]

Thus \(K_m(0)=K_m\).

### Theorem T8 — Binned latency law and threshold

Under the same assumptions,

\[
Y_{\mathcal E_d}
=\frac1{\ln2}\sum_{j=1}^{\infty}
\frac{e^{-2ja}J_m(r/(2j))}{(2j)(2j-1)},
\tag{9.6}
\]

\[
r^mA_mK_m(a)(1-m^2r/2)
\leq Y_{\mathcal E_d}
\leq r^mA_mK_m(a).
\tag{9.7}
\]

For fixed \(n,\gamma,d\) and \(\lambda\downarrow0\),

\[
\frac{R_{\mathcal E_d,\mathrm{bin}}}
     {R_{\mathcal P,\mathrm{bin}}}
\longrightarrow
B_n\frac{K_m(a)}{K_m(0)}.
\tag{9.8}
\]

There is a unique \(a_n^*>0\) satisfying

\[
B_nK_m(a_n^*)=K_m(0).
\tag{9.9}
\]

The limiting binned ratio exceeds \(1\) exactly when
\(d\lt a_n^*/\gamma\). In addition,

\[
\frac{R_{\mathcal E_d,\mathrm{bin}}}
     {R_{\mathcal P,\mathrm{bin}}}
\geq
(1-m^2r/2)B_n\frac{K_m(a)}{K_m(0)}
\frac{H_m+1/2}{H_m+1/2+\lambda d}.
\tag{9.10}
\]

**Proof.** Apply the nonnegative entropy series to
\(c=e^{-a}e^{-\gamma D_{\mathrm{res}}}\). This gives (9.6).
Lemma L2 at \(r/(2j)\) gives (9.7). Divide by the exact duration and compare with T2 for \(\mathcal P\), obtaining (9.8) and (9.10). If the lower factor in (9.10) is nonpositive, that bound follows directly from positivity.

The series in (9.5) is dominated uniformly on \(a\geq0\) by its summable \(a=0\) coefficients. Hence \(K_m(a)\) is continuous, tends to zero as \(a\to\infty\), and is strictly decreasing, since every term decreases and the first term decreases strictly. Its value at zero is positive. Since \(B_n>1\), the intermediate value theorem and strict monotonicity give the unique positive solution of (9.9). \(\square\)

The pooled multiplier \(e^{-2a}\) must not be substituted for \(K_m(a)/K_m(0)\) in the binned theorem.

**Corollary C2 — Logarithmic binned latency scale.**
For every \(a\geq0\),

\[
\frac{e^{-2a}}{1+2^{-m}}
\leq\frac{K_m(a)}{K_m(0)}
\leq e^{-2a}.
\tag{9.11}
\]

Consequently,

\[
\frac12\ln B_n-\frac12\ln(1+2^{-m})
\leq a_n^*\leq\frac12\ln B_n,
\tag{9.12}
\]

and
\(a_n^*=\frac12\ln B_n+O(2^{-m})\sim\frac14\ln(n/\pi)\).

**Proof.** Let \(q_j=1/[(2j)^{m+1}(2j-1)]\). Then
\(q_1=2^{-(m+1)}\). For \(j\geq2\),

\[
\frac{q_j}{q_1}
=\frac{j^{-(m+1)}}{2j-1}
\leq 2^{-m}\frac1{j(2j-1)}.
\]

Since
\(\sum_{j=2}^{\infty}1/[j(2j-1)]=2\ln2-1\lt 1\),
we have \(\sum_{j\geq1}q_j\leq q_1(1+2^{-m})\).
The lower bound in (9.11) retains only the first numerator term; the upper bound uses \(e^{-2ja}\leq e^{-2a}\) termwise. Substitute \(a=a_n^*\) and rearrange to obtain (9.12). The asymptotic follows from T3. \(\square\)

Any physical control design must compare its actual delay growth with these bounds. A delay proportional to chain length can erase the asymptotic advantage; the zero-delay unbounded ratio is not a free signaling resource.

## 10. Claim boundaries and interpretation

Within the retained seed analysis, the strongest finite-parameter optimization result is Theorem T5, supported by an exact seed law and explicit bounds. The full causal-control extension follows in Sections 11-17. T4 and C1 show that full parallel activation is not a constant-factor approximation within this model, even when the complete waiting-time record is used for key processing. D2 and D3 give separate exact counterexamples for both objectives in the source's discrete model, so the continuous-time conclusion does not depend on treating exponential clocks as literally identical to geometric slot clocks.

There are three distinct statements that must not be conflated:

1. Immediate swapping minimizes unnecessary storage for a fixed realized set of link-success times.
2. Full parallel activation minimizes completion time under the present retained-success model.
3. Full parallel activation maximizes the secret-key rate.

Our proofs are consistent with the first two and disprove an unrestricted form of the third. Changing the activation policy changes the joint law of success times, and the secret fraction is nonlinear in the resulting phase-error statistics.

The exact finite-parameter optimization theorem T5 is confined to the seed family. Theorem N9 below identifies optimal leading values over the larger retained-success causal class; it does not give exact finite-parameter feedback optimality. We do not prove a globally optimal repeater protocol, positive practical key rates in the rare-success limit, a bound on quantum capacity, or robustness to correlated/non-Markov noise. The binned theorem prevents the comparison from being an artifact solely of discarding the waiting-time record, but it does not remove the other idealizations.

## 11. Model, notation, and the precise extension

Let \(V=\{1,\ldots,n\}\), \(n\ge2\), and \(m=n-1\). Fix positive numbers \(a_i\), a reference generation rate \(\lambda_0\), and a dephasing scale \(\gamma\). A pending task \(i\) succeeds at rate \(\lambda_i=\lambda_0a_i\) while active and at rate zero while paused. Put \(r=\lambda_0/\gamma\). The independent potential opportunities are homogeneous Poisson processes of the corresponding rates. A controller accepts a potential opportunity precisely when that task is active and has not previously succeeded.

### Definition N0 (admissible causal controls)

An admissible control uses only time, observed successes, and independent internal randomization. Its activation indicators are predictable and take values in \(\{0,1\}\). It may switch any unfinished task on and off arbitrarily often. Each success is retained; it is neither discarded nor regenerated. There is no multiplexing, no early termination, and no reset before all tasks succeed. If \(\tau_i\) is the accepted success time, \(T=\max_i\tau_i\) must satisfy \(\mathbb ET\lt \infty\). Independent copies of the same control and independent clocks are used in subsequent cycles. Denote this class by \(\Pi\). A control may depend on all model parameters, including \(r\).

Independent randomization can be encoded by an initial random variable \(U\), independent of every Poisson process. The full proof filtration is the usual augmentation of the filtration generated by \(U\) and all potential opportunities up to time \(t\). Controls based on the smaller observable history are predictable in this filtration. They do not observe future opportunities or the unaccepted potential points of paused tasks. The completion and first-success times are stopping times. Potential opportunities while a task is paused are discarded by the model, not stored for later acceptance.

Let \(G=(V,E,b)\) be a finite connected undirected graph, with positive edge weights \(b_e\), and set

\[
D_G(t)=\sum_{\{u,v\}\in E}b_{uv}|t_u-t_v|,
\qquad c=\exp[-\gamma D_G(\tau)].
\tag{11.1}
\]

Use the same \(f\), \(C\), \(Y\), \(R_{\rm pool}\), and \(R_{\rm bin}\) as (2.4)-(2.5). On a path with \(b_e=1\), (11.1) is exactly the retained-pair, immediate-end-measurement model of Proposition M1, now with heterogeneous generation rates. Weighted paths also permit different positive internal memory-decay rates relative to \(\gamma\). A general graph in this section is a mathematical synchronization cost on tasks; no claim identifies it with an arbitrary physical quantum network.

For a root \(i\), let \(D_i(x)\) be \(D_G\) with coordinate \(i\) fixed to zero and the other \(m\) coordinates equal to \(x\in[0,\infty)^m\). Define

\[
\begin{split}
z_i&=\int_{[0,\infty)^m}e^{-D_i(x)}\,dx,\quad
P_a=\prod_{j=1}^n a_j,\quad v_i=\frac{P_a}{a_i}z_i,\\
h_i&=\mathbb E\max_{j\ne i}E_j,
\qquad E_j\text{ independent with law }\operatorname{Exp}(a_j),\\
M_i&=\int\Bigl(\sum_{j\ne i}a_jx_j\Bigr)e^{-D_i(x)}\,dx,
\qquad \mu=\max_i M_i/z_i .
\end{split}
\tag{11.2}
\]

All these constants are strictly positive and finite; this is proved below. They depend on the fixed shape parameters \(G,b,a\), not on \(r\). The constant \(K_m\) is (5.3). For a nonempty seed \(S\subseteq V\), write

\[
A_S=\sum_{i\in S}a_i,\quad
Z_S=\sum_{i\in S}z_i,\quad
d_S=1+\sum_{i\in S}a_ih_i,\quad
\overline v_S=\frac{P_a Z_S}{A_S},
\tag{11.3}
\]

and

\[
B_* = \max_{\varnothing\ne S\subseteq V}\frac{P_a Z_S}{d_S},
\qquad
Q_* = \max_{\varnothing\ne S\subseteq V}
\frac{P_a^2 Z_S^2}{A_Sd_S}.
\tag{11.4}
\]

A seed policy activates exactly \(S\) up to the first success, then activates every remaining task permanently. The seed maximizing \(B_*\) need not maximize \(Q_*\).

## 12. Three inequalities valid for every causal control

Put \(W=\min_i\tau_i\), and let \(I\) be the unique first-success label. Simultaneous jumps have probability zero. Write \(p_i=\Pr(I=i)\) and \(t=\lambda_0\mathbb EW\). The results in this section also hold conditionally on an initial controller random seed. The Poisson strong Markov property, compensation, and Campbell identities are classical tools [LP17]; their use does not assume independence of the controlled completion times.

### Lemma N1 (first-success probability caps)

For every \(\pi\in\Pi\),

\[
p_i=\lambda_0a_i\mathbb E\int_0^W\alpha_i(s)\,ds
\le a_it,\qquad \sum_i p_i=1,
\qquad t\ge\frac1{\sum_i a_i}>0.
\tag{12.1}
\]

Here \(\alpha_i(s)\) is the predictable activation indicator before task \(i\) succeeds.

**Proof.** Integrate the accepted-jump process for label \(i\) up to and including \(W\). Its value is \(\mathbf1_{\{I=i\}}\). Until \(W\), no task has previously succeeded, and the predictable intensity is \(\lambda_0a_i\alpha_i(s)\). The process \(\mathbf1_{\{s\le W\}}\) is predictable. Compensation for the bounded stopping horizons \(W\wedge L\), followed by monotone convergence, gives the equality. The integral is at most \(W\), which is integrable because \(W\le T\). Sum the inequalities and use almost-sure completion. \(\square\)

### Lemma N2 (conditional domination of the entire completion vector)

Conditionally on the complete proof history at \(W\), on \(I=i\), let \(X_j=\tau_j-W\), \(j\ne i\). Its regular conditional law is dominated by

\[
\Bigl(\prod_{j\ne i}\lambda_0a_j\Bigr)\,dx
\quad\text{on }[0,\infty)^m.
\tag{12.2}
\]

In particular it has a density bounded by that constant almost everywhere. Equivalently, for any nonnegative Borel function \(g\),

\[
\mathbb E[g(X)\mid\mathcal F_W]
\le\Bigl(\prod_{j\ne i}\lambda_0a_j\Bigr)\int g(x)\,dx
\quad\text{on }\{I=i\}.
\tag{12.3}
\]

**Proof.** Let \(P_j^W\) be the point measure of potential opportunities strictly after \(W\), shifted by \(W\). The vector Poisson process has the strong Markov property with respect to the enlarged filtration containing the independent \(U\). Thus, conditionally on \(\mathcal F_W\), the \(P_j^W\) are independent Poisson point measures with their original rates. A successful time \(X_j\) is one of the points of \(P_j^W\), irrespective of how the predictable controller selected it. For any nonnegative \(g\), pathwise

\[
g(X)\le \int g(x)\bigotimes_{j\ne i}P_j^W(dx_j).
\tag{12.4}
\]

For a bounded rectangle, the conditional expectation of the product point measure is the product of its intensity measures, by conditional independence. Simple-function approximation and monotone convergence extend this equality to every nonnegative Borel \(g\), proving (12.3). There is no sum over success orders and no factorial factor. To obtain a common measure domination statement, first use the countable algebra of bounded rational half-open boxes, discard the union of its conditional null sets, and extend the measure inequality to Borel sets. Radon-Nikodym then gives (12.2). The existence of a regular conditional law follows because the completed vector takes values in a standard Borel Euclidean space; a kernel version may first be taken on the underlying uncompleted standard realization. \(\square\)

The controlled coordinates \(X_j\) can be highly dependent. Product structure is used only for the unaccepted future opportunity processes.

### Lemma N3 (residual time and joint reward constraints)

For every \(\pi\in\Pi\),

\[
\mathbb E[T-W\mid\mathcal F_W]\ge h_i/\lambda_0
\quad\text{on }\{I=i\},
\qquad
\mathbb ET\ge\frac{t+\sum_i p_ih_i}{\lambda_0}.
\tag{12.5}
\]

Moreover,

\[
C_\pi\le r^m\sum_i p_iv_i,
\qquad
Y_\pi\le r^mK_m\sum_i p_iv_i.
\tag{12.6}
\]

**Proof.** After \(W\), let \(E'_j\) be the first potential opportunity of task \(j\ne i\). Conditionally on \(\mathcal F_W\), these are independent exponentials of rates \(\lambda_0a_j\), and \(X_j\ge E'_j\) pathwise. Thus \(T-W\ge\max_{j\ne i}E'_j\), which proves the conditional expectation and then (12.5). In fact the argument gives the conditional distributional bound
\(\Pr(T-W\le u\mid\mathcal F_W)\le\prod_{j\ne i}(1-e^{-\lambda_0a_ju})\).

For coherence, translate the winner to zero, use Lemma N2, and scale the remaining times by \(\gamma\). This gives the conditional upper bound \(r^m v_i\), and averaging gives the first inequality in (12.6). The nonnegative entropy series in Lemma L3 and one-homogeneity give

\[
\int f(e^{-D_i(x)})\,dx
=\frac{z_i}{\ln2}\sum_{j\ge1}\frac{(2j)^{-m}}{(2j)(2j-1)}
=K_mz_i.
\tag{12.7}
\]

Tonelli justifies the exchange. Apply Lemma N2 to this integrand to prove the binned inequality. \(\square\)

## 13. Exact geometric constants and seed performance

### Lemma N4 (finite root volumes and explicit moments)

Let \(b_{\min}=\min_{e\in E}b_e\) and \(a_{\max}=\max_i a_i\). Then

\[
0\lt z_i\lt \infty,\qquad 0\lt M_i\lt \infty,
\qquad \mu\le a_{\max}m^2/b_{\min}.
\tag{13.1}
\]

**Proof.** For each coordinate \(x_j\), use a path from root \(i\) to \(j\). Its total variation is at least \(x_j\), and hence \(D_i(x)\ge b_{\min}x_j\). In particular \(D_i(x)\ge(b_{\min}/m)\sum_jx_j\), which proves integrability. The integrand is positive, so the integral is positive. Also
\(\sum_{j\ne i}a_jx_j\le(a_{\max}m/b_{\min})D_i(x)\).
One-homogeneity gives \(\int e^{-sD_i}=s^{-m}z_i\). Differentiation at \(s=1\), justified by the preceding exponential domination (or a dominated difference quotient), gives \(\int D_ie^{-D_i}=mz_i\). These two facts prove (13.1). \(\square\)

### Proposition N5 (ordered-cone and subset formulas)

For a nonempty proper subset \(S\subsetneq V\), let
\(c_G(S)=\sum_{u\in S,v\notin S,\{u,v\}\in E}b_{uv}>0\)
and \(a(V\setminus S)=\sum_{v\notin S}a_v\). Define

\[
F_r(V)=1,\qquad
F_r(S)=\frac{\sum_{v\notin S}F_r(S\cup\{v\})}
{c_G(S)+r\,a(V\setminus S)}\quad(r\ge0).
\tag{13.2}
\]

Then

\[
F_r(\{i\})=\int e^{-D_i(x)-r\sum_{j\ne i}a_jx_j}\,dx,
\quad z_i=F_0(\{i\}),
\quad M_i=-\left.\frac{d}{dr}F_r(\{i\})\right|_{r=0}.
\tag{13.3}
\]

Also

\[
h_i=\sum_{\varnothing\ne J\subseteq V\setminus\{i\}}
\frac{(-1)^{|J|+1}}{\sum_{j\in J}a_j}.
\tag{13.4}
\]

**Proof.** Except on coordinate-equality sets of Lebesgue measure zero, order the \(m\) free times. Include the root as the first vertex at time zero. If \(S\) is the set already reached and \(g\ge0\) is the next gap, then all edges crossing \(S\) contribute \(c_G(S)g\), and the weighted coordinate sum contributes \(a(V\setminus S)g\). The change from times to consecutive gaps has Jacobian one. Integrating a gap contributes the reciprocal denominator in (13.2); summing over the choice of the next vertex gives its numerator. This proves (13.2)-(13.3), including the derivative identity by Lemma N4. Finally integrate \(1-\prod_{j\ne i}(1-e^{-a_ju})\) over \(u\ge0\) and expand its finite product to obtain (13.4). \(\square\)

The subset recursion uses \(O(n2^n)\) arithmetic operations for all roots once the cuts are available; it is not a polynomial-time claim in \(n\), and arithmetic counts do not suppress rational bit lengths. The ordering-cone integration and exponential inclusion-exclusion are standard techniques, used here to evaluate the constants of the control theorem.

### Proposition N6 (exact seed formulas and common error control)

For every nonempty \(S\),

\[
\mathbb ET_S=\frac{d_S}{\lambda_0 A_S},\qquad
C_S(r)=\frac{r^mP_a}{A_S}\sum_{i\in S}F_r(\{i\}),
\tag{13.5}
\]

and

\[
(1-\mu r)r^m\overline v_S\le C_S(r)\le r^m\overline v_S,
\tag{13.6}
\]

\[
(1-\mu r/2)r^mK_m\overline v_S
\le Y_S(r)\le r^mK_m\overline v_S.
\tag{13.7}
\]

The lower inequalities remain true if the displayed factors are negative.

**Proof.** The first race has rate \(\lambda_0A_S\), with winning probabilities \(a_i/A_S\). Conditionally on the winner, all other tasks are continuously active thereafter and their remaining times are independent exponentials of the original rates. The expected residual maximum is \(h_i/\lambda_0\). This gives the duration in (13.5). The density product after rescaling and the identity \(a_i(P_a/a_i)=P_a\) give the coherence formula. Integrating \(1-rQ\le e^{-rQ}\le1\), where \(Q=\sum_{j\ne i}a_jx_j\), yields \(z_i-rM_i\le F_r(\{i\})\le z_i\), and hence (13.6). Finally apply the exact nonnegative entropy moment expansion (5.5) with (13.6) at \(r/(2j)\). Each first-order factor is at least \(1-\mu r/2\), giving (13.7). \(\square\)

## 14. Complete reduction of causal controls at leading order

### Lemma N7 (convex perspective and vertex reduction)

Let \(\psi\) be a finite continuous convex function on \([0,q]\), with \(\psi(0)=0\) and \(\psi\ge0\). On \(0\le x_i\le a_i\), let \(A(x)=\sum_i x_i\), and define

\[
L(x)=A(x)\psi\left(r^m\frac{\sum_i x_iv_i}{A(x)}\right)
\quad(A(x)>0),\qquad L(0)=0,
\tag{14.1}
\]

where \(r^m\max_i v_i\le q\). Then \(L\) is continuous and convex on this box. For positive \(h_i\),

\[
\frac{L(x)}{1+\sum_i x_ih_i}
\le\max_{\varnothing\ne S\subseteq V}
\frac{A_S\psi(r^m\overline v_S)}{d_S}.
\tag{14.2}
\]

**Proof.** If \(A(x),A(y)>0\), the argument of \(\psi\) at a convex combination is the convex combination of their arguments with weights proportional to their respective total masses. Jensen's inequality therefore gives convexity after multiplying by the combined mass. Zero mass follows by continuity: the argument stays in a compact interval and \(L(x)\to0\) as \(A(x)\to0\). Every point in the box is a convex combination of its vertices \(x^S_i=a_i\mathbf1_{\{i\in S\}}\); explicitly the coefficients can be taken as the product Bernoulli probabilities with parameters \(x_i/a_i\). Convexity bounds the numerator by the corresponding combination of vertex numerators. The denominator is the same combination of positive vertex denominators. The ratio is consequently at most the largest vertex ratio. The empty vertex has numerator zero. This is the standard convex-perspective argument, not a new principle of convex analysis. \(\square\)

### Theorem N8 (uniform finite-parameter upper envelopes)

Every \(\pi\in\Pi\) satisfies, for all \(r>0\),

\[
R_{\pi,\mathrm{bin}}\le\lambda_0r^mK_mB_*.
\tag{14.3}
\]

If \(q=r^m\max_i v_i\le1\), then

\[
R_{\pi,\mathrm{pool}}\le
\lambda_0\max_{\varnothing\ne S\subseteq V}
\frac{A_S f(r^m\overline v_S)}{d_S}.
\tag{14.4}
\]

If additionally \(q\lt 1\), the simpler bound is

\[
R_{\pi,\mathrm{pool}}
\le \frac{\lambda_0r^{2m}Q_*}{2\ln2\,(1-q^2)}.
\tag{14.5}
\]

These inequalities are uniform over controls chosen as arbitrary functions of \(r\).

**Proof.** For the \(p_i,t\) of Lemma N1, set \(x_i=p_i/t\). Then \(0\le x_i\le a_i\), \(A(x)=1/t\), and \(p_i=x_i/A(x)\). Lemma N3 implies

\[
R_{\pi,\mathrm{bin}}
\le\lambda_0r^mK_m\frac{\sum_i x_iv_i}{1+\sum_i x_ih_i}.
\tag{14.6}
\]

The ratio of a linear numerator to a positive affine denominator is at most its largest box-vertex value, by the same convex-combination proof as Lemma N7. Since \(\sum_{i\in S}a_iv_i=P_aZ_S\), this proves (14.3). For the pooled objective, monotonicity of \(f\) and Lemma N3 give the ratio with the convex perspective in Lemma N7, now with \(\psi=f\). The domain condition ensures that every argument is in \([0,1]\); one must not replace \(f\) by a clipped function and assume convexity survives. This proves (14.4). Apply the upper entropy bound (5.2) at each \(r^m\overline v_S\le q\) to obtain (14.5). \(\square\)

### Theorem N9 (sharp seed completeness and explicit relative error)

Let \(S_B\) and \(S_Q\) attain the two finite maxima in (11.4). For \(0\lt \mu r\le1\) and \(q\lt 1\),

\[
1-\mu r/2
\le\frac{R_{S_B,\mathrm{bin}}}{\sup_{\pi\in\Pi}R_{\pi,\mathrm{bin}}}
\le1,
\tag{14.7}
\]

\[
(1-\mu r)^2(1-q^2)
\le\frac{R_{S_Q,\mathrm{pool}}}{\sup_{\pi\in\Pi}R_{\pi,\mathrm{pool}}}
\le1.
\tag{14.8}
\]

The binned bound also holds with a nonnegative left side whenever \(\mu r\le2\), without the condition \(q\lt 1\). For fixed \(G,b,a\),

\[
\lim_{r\downarrow0}
\frac{\sup_{\pi\in\Pi}R_{\pi,\mathrm{bin}}}{\lambda_0r^m}
=K_mB_*,\qquad
\lim_{r\downarrow0}
\frac{\sup_{\pi\in\Pi}R_{\pi,\mathrm{pool}}}{\lambda_0r^{2m}}
=\frac{Q_*}{2\ln2}.
\tag{14.9}
\]

Thus a fixed seed followed by all-on activation attains the exact optimal first-order constant over the entire causal activation/pause class. This does not assert that an exactly optimal finite-\(r\) control is a seed policy.

**Proof.** Proposition N6 and the exact seed duration give
\(R_{S_B,\mathrm{bin}}\ge\lambda_0r^mK_mB_*(1-\mu r/2)\).
Divide by (14.3). For pooling, the lower entropy inequality gives
\(R_{S_Q,\mathrm{pool}}\ge\lambda_0r^{2m}Q_*(1-\mu r)^2/(2\ln2)\).
The factor is valid because \(1-\mu r\ge0\). Divide by (14.5). Both chosen seeds belong to \(\Pi\), proving the upper ratios. Finally \(\mu\) and \(\max_i v_i\) are fixed finite constants, so the matching upper and lower bounds squeeze to (14.9). Uniformity of Theorem N8 legitimizes the supremum over parameter-dependent controls before the limit. \(\square\)

### Proposition N10 (finite selection rules)

For the binned objective, sort the vertices by decreasing

\[
\rho_i=\frac{z_i}{a_ih_i}.
\tag{14.10}
\]

At least one nonempty prefix of this ordering attains \(B_*\). Ties may be ordered arbitrarily. If all \(a_i=1\), then \(h_i=H_m\), and at least one prefix in decreasing \(z_i\) attains each of \(B_*\), \(Q_*\), and the finite pooled upper envelope (14.4).

**Proof.** Remove the common factor \(P_a\) from \(B_*\), and let \(\beta\) be the largest ratio \(Z_S/(1+\sum_{i\in S}a_ih_i)>0\). For an optimizing subset, adding an excluded index with \(z_i>\beta a_ih_i\) would strictly increase the ratio; deleting an included index with \(z_i\lt \beta a_ih_i\) would also increase it. The deletion cannot leave the empty set in this strict case, since a singleton satisfies \(z_i=\beta(1+a_ih_i)>\beta a_ih_i\). Hence all strict-above-threshold indices are included, all strict-below-threshold indices excluded. Adding all equality indices does not change the ratio, giving a prefix under any fixed tie ordering. There is a strict-above-threshold index because \(\sum_{i\in S}(z_i-\beta a_ih_i)=\beta>0\).

Under equal rates, the denominator and \(A_S\) depend only on \(|S|\); for fixed cardinality each objective increases with \(Z_S\). The largest \(Z_S\) is the sum of the largest root volumes, proving the prefix statements. \(\square\)

This is an at-most-\(n\)-candidate selection result after the geometric and clock constants have been supplied. It does not make their computation polynomial in \(n\). Heterogeneous pooling requires a parameter-dependent ordering, as follows; one fixed ordering is not asserted.


### Proposition N10b (polynomial candidate selection for the pooled leading coefficient)

Suppose the positive constants \(a_i,h_i,z_i\) have been supplied exactly. An optimizing seed for \(Q_*\) belongs to a family of at most \(n[n(n-1)+1]\) subsets. This family can be generated with \(O(n^3\log n)\) arithmetic operations by enumerating ratio-order crossings and their prefixes. This operation bound is conditional on the constants; it excludes their computation and does not assert a bit-complexity bound.

**Proof.** Write \(b_i=P_a z_i\), \(c_i=a_i h_i\), \(B_S=\sum_{i\in S}b_i\), and \(D_S=1+\sum_{i\in S}c_i=d_S\). For every nonempty \(S\),

\[
\frac{B_S}{\sqrt{A_SD_S}}
=\max_{u>0}\frac{2\sqrt{u}\,B_S}{uA_S+D_S},
\qquad u_{\rm equality}=D_S/A_S.
\tag{14.11}
\]

This is the arithmetic-geometric mean inequality \(uA_S+D_S\ge2\sqrt{uA_SD_S}\), with the displayed equality case. At fixed \(u>0\), maximizing its right-hand expression over \(S\) is a positive linear-fractional subset problem with item costs \(c_i+ua_i\) and denominator offset one. The threshold proof of Proposition N10 therefore gives an optimizing prefix in decreasing order of

\[
\frac{b_i}{c_i+ua_i}.
\tag{14.12}
\]

The order of two nonidentical ratio functions changes only at a positive root of
\(b_i(c_j+ua_j)=b_j(c_i+ua_i)\), which is linear in \(u\). There are at most \(L=n(n-1)/2\) distinct positive crossing values. Identical ratio functions remain tied and receive a fixed tie-breaking order. Sample every distinct positive crossing and one point in each intervening open interval, including the intervals adjacent to zero and infinity. Sort at each of these at most \(2L+1\) samples and collect all \(n\) nonempty prefixes.

To prove completeness, let \(S_*\) maximize \(B_S^2/(A_SD_S)\) and put \(u_*=D_{S_*}/A_{S_*}\). At \(u_*\), a prefix \(S'\) maximizes the fixed-parameter ratio. If \(u_*\) is a crossing its order was sampled; otherwise its order is constant on one sampled open interval. A threshold-tie block can be included in full, so an optimum is a prefix under the chosen tie order. Equation (14.11) then implies

\[
\sqrt{Q(S')}\ge
\frac{2\sqrt{u_*}\,B_{S'}}{u_*A_{S'}+D_{S'}}
\ge\sqrt{Q(S_*)}.
\tag{14.13}
\]

Since \(S_*\) was globally optimal, equality follows. Evaluate the original rational score on the collected candidates; no numerical maximization over \(u\) is needed.

For rational constants, all positive nonidentical crossings are rational. Use half the smallest crossing, midpoints between successive crossings, and the largest crossing plus one as open-interval representatives. If there are no positive crossings, use one. Parallel unequal ratios produce no crossing; identical functions need only the fixed tie rule. These prescriptions also handle repeated crossings exactly. Computing and sorting the crossings uses \(O(n^2\log n)\) operations; at most \(O(n^2)\) ratio sorts and prefix-sum evaluations use \(O(n^3\log n)\). The root-volume dynamic program remains exponential in general. \(\square\)

Linear-fractional programming is classical [CC62]. The proposition supplies a finite candidate bound for this particular pooled coefficient, rather than a new general theory of fractional optimization.

## 15. Homogeneous paths: a uniform guarantee against all causal activation

### Corollary N11 (endpoint strategy is asymptotically optimal in the full class)

In the physical path model A1-A9, with \(n\ge3\), allow all controls of Definition N0 rather than only seeds. Put \(m=n-1\), \(A=A_m\), and \(H=H_m\). Then

\[
B_* = \frac{A}{H+1/2},\qquad
Q_* = \frac{A^2}{H+1/2},
\tag{15.1}
\]

and both are attained by the two-endpoint seed. For \(q=Ar^m\le1\),

\[
\sup_{\pi\in\Pi}R_{\pi,\mathrm{pool}}
\le\frac{\lambda f(q)}{H+1/2},\qquad
\sup_{\pi\in\Pi}R_{\pi,\mathrm{bin}}
\le\frac{\lambda r^mK_mA}{H+1/2}.
\tag{15.2}
\]

For \(\varepsilon=m^2r\le1\),

\[
\frac{R_{\mathcal E,\mathrm{bin}}}
{\sup_{\pi\in\Pi}R_{\pi,\mathrm{bin}}}\ge1-\varepsilon/2,
\qquad
\frac{R_{\mathcal E,\mathrm{pool}}}
{\sup_{\pi\in\Pi}R_{\pi,\mathrm{pool}}}
\ge(1-\varepsilon)^2(1-\varepsilon^4/16).
\tag{15.3}
\]

In particular, whenever \(0\lt r\le1/[100(n-1)^2]\), the endpoint strategy achieves at least \(199/200\) of the best binned rate and strictly more than \(49/50\) of the best pooled rate in \(\Pi\), for every \(n\ge3\). The approximation factors are independent of \(n\); the stated admissible parameter region depends on \(n\).

**Proof.** The path splits into two independent integration coordinates around the root, so Lemma L1 gives \(z_i=A_{i-1}A_{n-i}\). By Lemma L4 the endpoint weights equal \(A\) and the other weights are at most \(2A/3\). Lemma N1, with common rates, gives \(p_1+p_n\le2t\). Consequently

\[
\sum_i p_iz_i\le
\begin{cases}(2A/3)(1+t),&t\le1/2,\\ A,&t\ge1/2.\end{cases}
\tag{15.4}
\]

Also \(\lambda\mathbb ET\ge H+t\). On \(t\le1/2\), \((1+t)/(H+t)\) is increasing because \(H\ge3/2>1\), so the binned upper bound is maximized at \(t=1/2\). For any nonnegative convex \(\psi\) with \(\psi(0)=0\), convexity gives \(\psi(cq)\le c\psi(q)\) for \(0\le c\le1\). Apply this with \(c=2(1+t)/3\) to obtain the same maximum for pooling with \(\psi=f\), and also for the quadratic leading coefficient with \(\psi(u)=u^2\). On \(t\ge1/2\) the numerator is bounded by its endpoint value and the denominator increases. The endpoint seed attains the resulting leading constants, proving (15.1)-(15.2).

Lemma N4 gives \(\mu\le m^2\). Since \(A_m\le2^m\), for \(0\lt \varepsilon\le1\) and \(m\ge2\),
\(q\le(2\varepsilon/m^2)^m\le\varepsilon^2/4\).
Apply Theorem N9 and this bound to obtain (15.3). At \(\varepsilon\le1/100\), the pooled lower bound exceeds \(49/50\) by direct rational comparison, while the binned lower bound is \(199/200\). \(\square\)

The rates themselves still vanish in the rare-success limit at fixed \(\gamma\). The stronger conclusion is that these decay exponents and leading constants are optimal throughout the entire retained-success causal class. More elaborate activation history cannot remove this bottleneck without changing the stated resources or model. No conclusion here compares to protocols with cutoff, discarded successes, purification, or multiplexing.

## 16. Heterogeneity changes the optimal seed and the processing decision

### Corollary N12 (an exact three-link separation)

Consider a unit-weight path on three task vertices and relative generation rates
\(a=(1,1/2,1)\). Then the first-order optimal binned seed is the full set, whereas the first-order optimal pooled seed is the central task alone. These are strict unique seed choices for their respective leading coefficients.

**Proof.** Here

\[
z=(3/2,1,3/2),\quad h=(7/3,3/2,7/3),\quad P_a=1/2.
\tag{16.1}
\]

There are five seed types up to endpoint reflection. Their coefficients before the common factors \(K_2\) and \(1/(2\ln2)\) are

| Seed type | \(P_aZ_S/d_S\) | \(P_a^2Z_S^2/(A_Sd_S)\) |
|---|---:|---:|
| One endpoint | \(9/40\) | \(27/160\) |
| Center only | \(2/7\) | \(2/7\) |
| Both endpoints | \(9/34\) | \(27/136\) |
| Center and one endpoint | \(15/49\) | \(25/98\) |
| All three | \(24/77\) | \(96/385\) |

Exact cross multiplication gives the asserted strict maxima. Theorem N9 upgrades the two winning seed coefficients to the optimal coefficients over all causal controls. This is not a statement that either seed is an exactly optimal control at every positive \(r\). \(\square\)

### Corollary N13 (different graph geometries give different seed sizes)

For common rates and unit graph weights, a complete graph has \(z_i=1/m!\) at every vertex, and full parallel activation attains both optimal first-order constants. For a star with \(m\ge2\) leaves, the center has \(z_c=1\), each leaf has \(z_\ell=(2^m-1)/m\), and the seed consisting of all leaves attains both optimal first-order constants. Thus the path, star, and complete graph choose respectively two endpoints, all leaves, and all vertices.

**Proof.** In the complete graph each order cone has successive cut sizes \(k(n-k)\), \(1\le k\le m\). Its integral is \(1/(m!)^2\); there are \(m!\) orders, giving \(1/m!\). Equal weights make \(B_S=z_i/(H_m+1/|S|)\) and \(Q_S=z_i^2/(H_m+1/|S|)\), maximized by \(|S|=n\).

For a star rooted at its center, the integral factors into \(m\) unit exponential integrals. Rooting at one leaf and writing the center coordinate as \(y\), integrate the other \(m-1\) leaf coordinates to obtain
\(\int_0^\infty e^{-y}(2-e^{-y})^{m-1}\,dy=(2^m-1)/m\).
Call the latter value \(z\); it is at least \(3/2\), since the sequence increases for \(m\ge2\). For subsets containing only leaves, either leading objective increases with their number. The only remaining top-prefix candidate is the full set. The all-leaf binned value exceeds the full-set value precisely when \(mH_m(z-1)>1\), which holds because \(H_m\ge3/2\) and \(z-1\ge1/2\). The mean root volume of the full set is also strictly lower, so multiplying this comparison by that mean proves the pooled comparison. Proposition N10 excludes all other subsets. \(\square\)

## 17. What has and has not been closed

The new statements remove the original fixed-seed restriction for leading optimal values: Theorem N9 gives the exact coefficients over all history-dependent, randomized activation/pause policies retaining successes, for arbitrary positive fixed rate heterogeneity and connected positive graph costs. The finite-parameter bounds are quantitative; no exchange of a control supremum and an unproved pointwise limit is used. Corollary N11 supplies a nonzero-parameter approximation guarantee whose factor is independent of chain length. Corollary N12 shows that simply retaining the original endpoint prescription under heterogeneity can be wrong, and that pooling versus retaining records changes the optimal first-stage decision.

Poisson point counting, strong Markov restarting, convex perspectives, graph-cut integration, and fractional threshold selection are classical ingredients. The contribution established here is their matching first-success/time tradeoff and the resulting exact seed-completeness theorem for this control class. The distinctions from [SvL22], [GCT25], [LMW24], and recent cutoff literature are stated in Section 1.3; those comparisons delimit the claim rather than certify global priority.

Finite-\(r\) exact feedback optimality, freely discarded successes, non-exponential lifetimes, noisy or probabilistic swaps, positive classical latency in the general control theorem, finite-key security, and a general physical-network interpretation of the graph cost remain outside this result. The earlier explicit delayed-reset model in Section 9 has its own assumptions and is not included in \(\Pi\). Neither asymptotic optimality nor an internal review certifies practical performance or global scholarly priority.

## References

- **[KSSvL23]** L. Kamin, E. Shchukin, F. Schmidt, and P. van Loock, *Exact rate analysis for quantum repeaters with imperfect memories and entanglement swapping as soon as possible*, Physical Review Research **5**, 023086 (2023). [DOI](https://doi.org/10.1103/PhysRevResearch.5.023086). [Final published PDF](https://journals.aps.org/prresearch/pdf/10.1103/PhysRevResearch.5.023086). Exact locations: Appendix E, equations (E29), (E31), (E32), and the unnumbered immediate-measurement generating function in Appendix E.5, printed page 44; Appendix E.6, printed page 45; general optimization discussion in Section IV.D.3.
- **[GCT25]** K. Goodenough, T. Coopmans, and D. Towsley, *On noise in swap ASAP repeater chains: exact analytics, distributions and tight approximations*, Quantum **9**, 1744 (2025). [DOI and article](https://quantum-journal.org/papers/q-2025-05-15-1744/). [arXiv:2404.07146](https://arxiv.org/abs/2404.07146).
- **[SvL22]** E. Shchukin and P. van Loock, *Optimal Entanglement Swapping in Quantum Repeaters*, Physical Review Letters **128**, 150502 (2022). [DOI](https://doi.org/10.1103/PhysRevLett.128.150502).
- **[TT26]** Public research/formalization record, *Kamin–Shchukin–Schmidt–van Loock 2023: swap-earliest dephasing*. [Record](https://www.trureturing.org/research/kamin-shchukin-schmidt-van-loock-2023-swap-earliest-dephasing/), consulted 28 November 2026. Used to delimit the already treated swapping recurrence, not as a peer-reviewed novelty certificate for the present claims.
- **[LP17]** G. Last and M. Penrose, *Lectures on the Poisson Process*, Cambridge University Press (2017), DOI: https://doi.org/10.1017/9781316104477. Author text: https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf. Cited for classical Poisson point-measure identities; the selected-vector domination proof is written out in Lemma N2.
- **[LMW24]** Z. Liu, S. Marano and M. Z. Win, *Establishing High-Fidelity Entanglement in Quantum Repeater Chains*, IEEE Journal on Selected Areas in Communications **42**(7), 1763-1778 (2024), DOI: https://doi.org/10.1109/JSAC.2024.3380092. Author text: https://winslab.lids.mit.edu/wp-content/papercite-data/pdf/liumarwin-j24.pdf.

- **[CC62]** A. Charnes and W. W. Cooper, *Programming with linear fractional functionals*, Naval Research Logistics Quarterly **9**(3-4), 181-186 (1962), DOI: https://doi.org/10.1002/nav.3800090303.
- **[G26]** J. Grimbergen, S. Kar, M. van Hooft, C. Bradley, and S. Wehner, *A Dynamic Multiplexing Policy for a Quantum Repeater*, arXiv:2607.07539 (2026). Official full text: https://arxiv.org/html/2607.07539v1. The model includes dynamic resource reassignment and cutoff controls, unlike the fixed-rate retained-success class here.
- **[MLB26]** V. S. Mai, R. J. La, and A. Battou, *Optimal Holding Times for Entanglement Swapping*, arXiv:2611.06823 (2026). Official record: https://arxiv.org/abs/2611.06823. Abstract consulted; technical full text unavailable during this search. The description is a scope locator, not a claim that an equivalent result is absent.
