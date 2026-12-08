# Endpoint storage and operation accuracy after a reset repeater source

## A common exponent for passive capacity and controlled pumping accuracy

Manuscript dated 5 December 2026.

Appendix B contains the complete mathematical development of the source model, with its hypotheses, proofs, and limitations. The finite-input conversion results below are attributed to the companion manuscript [TL] and established phase-error coding and hypothesis-testing theory.

## Abstract

An end-to-end pair produced by a noisy repeater continues to decohere while further pairs are generated. We account for this downstream storage loss for a complete-reset repeater source whose independent cycles have correlated duration and output quality. The source supplies a phase-Bell coherence $C_n$, a duration $D_n$, and moment pressure $\psi(p)=\lim n^{-1}\log\mathbb E C_n^p$. Its parameters during generation remain fixed; the downstream pair-coherence decay rate is $\kappa_n$.

We compare two specified endpoint architectures at the same source stream, storage noise, and preselected readout convention. A passive bank permits admission and eviction but postpones every collective operation until readout. Keeping the largest current coherences is exactly optimal among all such policies. At the critical lifetime scale $\mathbb E C_n^2/(2\kappa_n\mathbb E D_n)\to s$, we prove a sharp strict-region capacity threshold $b_*=-2\psi'(2)$: bank exponents below $b_*$ lose every fixed Bell-fidelity advantage, whereas exponents above $b_*$ attain $\Phi(\sqrt s)$. A separate perturbation argument proves $0< b_*<-\psi(2)$. Thus quality-based retention uses exponentially fewer stored pairs than retaining all arrivals over a coherence lifetime, but a positive bank exponent remains necessary in the passive class.

Allowing intermediate phase-parity operations changes this endpoint space requirement. An explicit protocol uses one fresh slot and one retained slot per endpoint, starts from a separable retained state, and keeps every measurement branch. Exact second-moment inequalities and a Wasserstein contraction prove a fidelity lower bound $\sqrt{1+2\rho}/(1+\sqrt{1+2\rho})$, where $\rho=\mathbb E C_n^2/(\kappa_n\mathbb E D_n)=2s$. The warm-up is charged in physical time. Both specified architectures have minimal lifetime exponent $-\psi(2)$, while the displayed active protocol has zero retained-slot exponent. This is an architecture separation, not a converse for arbitrary active quantum memories or a total-hardware comparison.

When each executed pump has an independent unflagged phase-attenuation factor $h_n$, define operation error $\epsilon_n=1-h_n^2$ and accuracy exponent $\chi=\lim -n^{-1}\log\epsilon_n$. Over the declared causal class of keep, reset, replacement, and pumping decisions, we prove failure for $\chi< b_*$ and matching quality-selective achievability for $\chi>b_*$. Pumping every arrival instead fails for $\chi<\ell_*$. Thus the strict interval $b_*<\chi<\ell_*$ exhibits an operation-control advantage with the same two quantum slots. A uniform second-moment bound also extends the lifetime obstruction to every controller in that class.

For an independently marked Poisson source, treated separately, we also give an exact finite-capacity formula and a uniform one-threshold Gaussian equivalent, including its critical capacity region. The Poisson formulas are not substituted for the correlated renewal source.

## 1. Source, resource accounting, and main conclusions

### 1.1 The inherited reset source

Fix $0< q,a<1$, $0< b_L,b_R\leq1$, and a probability mass function $\pi$ on $\mathbb N_0$ satisfying

$$
0< c_-q^j\leq\pi_j\leq c_+q^j,\qquad j\geq0.
\tag{1.1}
$$

Within each cycle, $X_1,\ldots,X_n$ are independent and identically distributed with this same law $\pi$. Set

$$
M_n=\max_{i\leq n}X_i,\qquad
V_n=\sum_{i=1}^{n-1}|X_i-X_{i+1}|,\qquad D_n=M_n+1,
\tag{1.2}
$$

$$
C_n=a^{V_n}b_L^{M_n-X_1}b_R^{M_n-X_n}.
\tag{1.3}
$$

The generated pair, after the known source Pauli-frame correction, is

$$
\rho_c=\frac{1+c}{2}\Phi_++\frac{1-c}{2}\Phi_-,
\quad
|\phi_\pm\rangle=\frac{|00\rangle\pm|11\rangle}{\sqrt2},
\quad \Phi_\pm=|\phi_\pm\rangle\langle\phi_\pm|.
\tag{1.4}
$$

Both endpoints know the complete timing record and hence $C_n$. There is no compression or communication budget on this classical record. The source is completely reset after each output. Its cycle stream is exogenous: a downstream target reset or any other controller decision does not alter source operation or the law of future cycles. Consequently the pairs $(D_{n,k},C_{n,k})$ are independent and identically distributed across cycles, while the duration and quality within a cycle are generally correlated.

We explicitly assume the physical phase independence used in the proofs: conditional on all complete cycle histories, the fresh phase bits are independent across cycles, the phase bit in a fresh pair is independent of the retained system's previous phase and measurement history, and source phase noise is independent of the additional downstream storage noise. Merely specifying iid $(D,C)$ and single-pair marginals would not by itself imply these quantum-state properties.

The model and asymptotics of (1.3) are inherited from the source manuscript [Source], which identifies the swap-ASAP source literature [GCT25, KSSvL23]. We do not claim a new raw-generation protocol or an optimization of source scheduling. Appendix B preserves all the source manuscript's statements and proofs, including its endpoint crossover and ideal protected-bank interpretation.

Write

$$
d_n=\mathbb E D_n,\quad \mu_{p,n}=\mathbb E C_n^p,\quad
\mu_n=\mu_{2,n},\quad r_n=d_n^{-1}.
\tag{1.5}
$$

Subscripts $n$ are suppressed when one source length is fixed. All logarithms outside binary entropy are natural.

### 1.2 Downstream storage and the compared architectures

A completed pair stored for age $h$ has coherence $c\,e^{-\kappa h}$. Here $\kappa>0$ is the combined pair-coherence decay rate; a per-qubit rate must be converted to this convention. The additional phase noises are independent of the source and of each other. The source parameters $a,b_L,b_R$ are fixed separately from the downstream rate $\kappa_n$. This is an interface model; it does not assert that one uniform physical memory technology can vary $\kappa_n$ while keeping the source parameters fixed.

A **passive bank of capacity $B$** retains at most $B$ completed pairs. Before readout it may admit, reject, or evict using the available classical records and track Pauli frames. It performs no intermediate collective operation, purification, encoding, or error correction. At readout it may apply arbitrary deterministic LOCC to its finite retained block and must output one pair. All branches contribute to unconditional Bell overlap. When we discuss an unlimited-bank fidelity, we mean the supremum of these finite-bank fidelities, not a physical terminal operation on infinitely many qubits.

The **two-slot streaming protocol** uses one fresh slot and one retained slot at each endpoint. At every completion it performs the operation in Section 5 and releases the measured fresh slot. The retained pair is unprotected between operations and starts in the separable state $\rho_0$; no initial Bell pair is free.

The passive $B$-pair bank also needs one live source port. The comparable endpoint slot counts are $B+1$ and two. The comparison charges endpoint quantum slots only. Source-chain hardware, bandwidth, classical storage and numerical precision, local processing energy, and gate count are uncharged. Operations are instantaneous and classical communication and final Pauli corrections are ideal. Sections 3–5 and the auxiliary Poisson model use ideal operations. Section 6 introduces a specified unflagged phase-attenuation channel after each executed pump and proves an accuracy threshold for that model. Arbitrary gate channels, noisy measurements, and communication latency are outside the proved claims.

### 1.3 Readout and warm-up

The principal readout is a deterministic physical time fixed in advance on a stationary renewal source stream. A uniform phase of the attempt clock gives a continuous-time stationary convention for the integer cycle durations. The source may operate and discard outputs before downstream activation. The bank or retained pair starts at time zero without stored entanglement. Sections 4.4 and 5.5 charge its warm-up.

A second, separately stated convention initializes the source at an ordinary reset-cycle boundary and the retained resource empty or separable, then reads after a deterministic number of complete reset cycles. Its first and subsequent cycle pairs have the original iid law. It does not use the residual first interval after a stationary-clock activation as if that interval had the original cycle law. Neither convention selects a favorable quality history. The stationary limits are attained from empty or separable initialization by running for $T_n$ with $\kappa_nT_n\to\infty$, or after $K_n$ cycles with $K_n\kappa_nd_n\to\infty$. These clock conventions differ, although their strict exponents agree here.

### 1.4 Result map and attribution

Define

$$
(T_p)_{ij}=\sqrt{\pi_i\pi_j}\,a^{p|i-j|},\quad
\Lambda(p)=\lambda_{\max}(T_p),\quad \psi(p)=\log\Lambda(p),
\tag{1.6}
$$

$$
\ell_*=-\psi(2),\qquad b_*=-2\psi'(2).
\tag{1.7}
$$

Section 2 proves $0< b_*<\ell_*$. Let $\Phi$ be the standard normal distribution function.

| Statement | Precise conclusion | Scope and provenance |
| --- | --- | --- |
| Terminal conversion, Proposition 3.1 | $F(c)=\tfrac12[1+\operatorname{TV}(P_c,P_{-c})]$ | Existing result [TL, M1]; proved here for the needed product states |
| Diffuse conversion, Proposition 3.3 | $\max c_i\to0,\ \sum c_i^2\to s$ imply $F\to\Phi(\sqrt s)$ | Existing likelihood-limit dependency [TL, F11] |
| Passive policy, Proposition 4.1 | Keep the $B$ greatest $C_i e^{\kappa t_i}$ | Pathwise optimum for the declared passive class and any arrival stream |
| Renewal bank, Theorem 4.3 | At $\mu/(2\kappa d)\to s$, exponents below $b_*$ give $1/2$, above $b_*$ give $\Phi(\sqrt s)$ | Correlated $(D,C)$, actual aging, all passive admission/eviction policies |
| Streaming, Theorems 5.2–5.4 | At $\mu/(\kappa d)\to\rho$, $\liminf F\geq\sqrt{1+2\rho}/(1+\sqrt{1+2\rho})$ | Explicit two-slot protocol; pumping itself is established |
| Lifetime, Corollary 5.5 | Both declared architectures have minimal exponent $\ell_*$; passive critical-lifetime slot threshold is positive, active two-slot exponent is zero | Fixed fidelity targets; no unrestricted active-memory converse |
| Operation accuracy, Theorem 6.1 | $\chi< b_*$ forces every allowed controller to fidelity $1/2$; $\chi>b_*$ permits the ideal lower bound through quality selection | A specified phase-operation channel, a uniform causal-controller converse, and matching threshold control |
| Active control, Corollary 6.5 | Always-pump fails for $\chi<\ell_*$, while selection succeeds for $\chi>b_*$ | Strict improvement in the interval $b_*<\chi<\ell_*$ at the same source, storage noise, and two slots |
| Auxiliary Poisson bank, Theorems 7.1–7.3 | Exact finite-$B$ law and uniform scalar-threshold fidelity equivalent | Independent Poisson marks only; includes its capacity boundary implicitly |

The strict renewal theorem does not resolve $b=b_*$. The Poisson theorem treats its own boundary through a scalar threshold and does not assert a universal square-root-$n$ window. A complete joint lifetime/capacity frontier is not proved.

The broader primitives have precedents. Noisy two-slot and multiple-memory buffering are analyzed in [DIW24, IDKW26]; noisy eviction and link policies in [CDT22, Khatri21]; memory-limited repeater scalability in [RPL09]; and rank-two pumping's space/time tradeoff in [vLLMN08]. Current distillation scheduling and pumping models include [CCZ26, DLP26, PTT26]. Our resource comparison is narrower than their general subject areas and has the distinct, fully specified hypotheses above. Section 8 and the bibliography identify the scope differences without treating a difference as a proof of novelty.

## 2. Source moment pressure and the two exponents

### Proposition 2.1. Inherited moments and duration bounds

For every fixed real $p>0$,

$$
\lim_{n\to\infty}\frac1n\log\mu_{p,n}=\psi(p).
\tag{2.1}
$$

Moreover $0<\Lambda(p)<1$, $\Lambda(p)$ strictly decreases, and

$$
\mu_{4,n}/\mu_{2,n}\to0,\quad \mu_n\to0,\quad
d_n=\Theta(\log n),\quad \mathbb E D_n^2=O((\log n)^2).
\tag{2.2}
$$

In particular $\mathbb E D_n^2/d_n^2$ is uniformly bounded.

**Proof.** Pointwise,
$$
C_n^p=(a^p)^{V_n}(b_L^p)^{M_n-X_1}(b_R^p)^{M_n-X_n}.
$$
The source manuscript's fixed-parameter endpoint theorem applies to $a^p,b_L^p,b_R^p$ for each real $p>0$. Its displayed integer-moment substitution extends by this elementary identity; no new limiting interchange is needed. Its direct spectral formula handles perfect endpoints. This proves (2.1), with the polynomial and logarithmic factors supplied in the source manuscript.

The compact positive $T_p$ has a simple positive top eigenvalue and a strictly positive eigenvector. Comparing Rayleigh quotients proves strict decrease in $p$, because every off-diagonal entry decreases and at least two Perron coordinates are positive. Comparison with the rank-one $T_0$, of norm one, gives $\Lambda(p)<1$. The strict gap $\Lambda(4)<\Lambda(2)$ and (2.1) prove $\mu_4/\mu_2\to0$.

The envelope gives positive constants $c,C$ such that
$$
cq^m\leq\mathbb P(X\geq m)\leq Cq^m.
$$
Thus
$$
\mathbb P(M_n\geq m)\leq\min(1,nCq^m),\qquad
\mathbb P(M_n< m)\leq e^{-ncq^m}.
\tag{2.3}
$$
Sum the first tail and its first weighted tail, splitting at a constant multiple of $\log n$, for the two upper moment bounds. Set $m$ to a fixed positive fraction of $\log n/|\log q|$ in the second inequality for the lower bound on $d_n$. $\square$

### Proposition 2.2. A separately proved pressure derivative

The function $\psi$ is differentiable on $(0,\infty)$, is convex, and satisfies

$$
\psi'(p)=\frac{\langle v_p,T'_pv_p\rangle}{\Lambda(p)}<0,
\tag{2.4}
$$

where $v_p$ is the normalized positive Perron vector. Consequently

$$
0< b_*=-2\psi'(2)<-\psi(2)=\ell_*.
\tag{2.5}
$$

**Proof.** The derivative entries are
$$
(T_p^{(k)})_{ij}
=\sqrt{\pi_i\pi_j}(|i-j|\log a)^k a^{p|i-j|}.
$$
Around any $p_0>0$, the exponential $a^{p_0|i-j|/2}$ dominates every power of $|i-j|$, while $\sum_{i,j}\pi_i\pi_j=1$. Hence the Taylor series converges in Hilbert-Schmidt norm on a sufficiently small neighborhood: $T_p$ is an analytic compact family. Its simple isolated Perron eigenvalue is differentiable. For just the first derivative, the two Rayleigh inequalities at $p,p+h$, together with continuity of the normalized top vectors, squeeze the difference quotient to $\langle v_p,T'_pv_p\rangle$. Off-diagonal derivatives are strictly negative and Perron coordinates positive, proving (2.4).

Hölder makes $\log\mu_{p,n}$ convex in $p$; its normalized pointwise limit (2.1) is convex. The source manuscript's Theorem 10.4, retained in Appendix B, proves
$$
\Lambda(2)>\Lambda(1)^2.
\tag{2.6}
$$
Therefore
$$
\psi'(2)\geq\psi(2)-\psi(1)>\psi(2)/2.
\tag{2.7}
$$
Together with $\psi'(2)<0$ and $\psi(2)<0$, this gives (2.5). No derivative of a $\Theta$ estimate is taken. This proof does not assert a second derivative, a tilted central limit theorem, or an explicit capacity fluctuation window. $\square$

### 2.3 Inherited endpoint factors in the physical lifetime

Set
$$
\gamma_2=
\frac{\log(\max(b_L^2,qa^2)\max(b_R^2,qa^2))}{\log(qa^4)},
\quad
k_2=\mathbf1_{\{b_L=a\sqrt q\}}+\mathbf1_{\{b_R=a\sqrt q\}}.
\tag{2.8}
$$
Then
$$
\mu_n=\Theta\!\left(\Lambda(2)^{n-1}n^{-\gamma_2}(\log n)^{k_2}\right).
\tag{2.9}
$$
When both endpoints are perfect, $\gamma_2=k_2=0$ and the direct spectral formula supplies this case. At any fixed positive budget $\mu_n/(\kappa_nd_n)$,
$$
\kappa_n^{-1}
=\Theta\!\left(d_n\Lambda(2)^{-(n-1)}
n^{\gamma_2}(\log n)^{-k_2}\right).
\tag{2.10}
$$
The generation duration $d_n=\Theta(\log n)$ is charged. The endpoint threshold $b_s=a\sqrt q$ is a source prefactor boundary, distinct from the bank-capacity exponent $b_*$.

## 3. Terminal finite-input conversion: an attributed dependency

The exact formula, signal bounds, and diffuse limit in this section are Theorem M1, Corollary M2, and Theorem F11 of [TL], with background in finite dephasing-channel coding and binary testing [TBR16] and phase-error coding [BDSW96]. They are supplied with proofs for a self-contained interface and are not counted as new results.

### Proposition 3.1. Exact one-pair fidelity

For independent phase-Bell pairs with known coherences $c_1,\ldots,c_m\in[0,1]$, define
$$
P_c(z)=\prod_{i=1}^m\frac{1+c_i z_i}{2},\qquad
z\in\{-1,1\}^m.
\tag{3.1}
$$
The maximum unconditional Bell overlap of one deterministic LOCC output is
$$
F(c)=\sum_{\{z,-z\}}\max\{P_c(z),P_c(-z)\}
=\frac12[1+\operatorname{TV}(P_c,P_{-c})],
\tag{3.2}
$$
where $\operatorname{TV}(P,Q)=\frac12\sum_z|P(z)-Q(z)|$. One-way LOCC attains it. An empty block has $F=1/2$.

**Proof.** Bilateral CNOTs implement a phase repetition code measuring $m-1$ relative phase signs and retaining one phase bit. Conditional on its syndrome, the two possible phase strings are $z$ and $-z$. Choosing their more probable member gives (3.2). Alice sends her measurement outcomes to Bob, who computes the syndrome and makes a local phase correction. The operation discards no success/failure branch.

For the converse, let
$$
\tau=\rho_0^{\otimes m}=2^{-m}\sum_z\Phi_z,\qquad
\Phi_z=\bigotimes_i\Phi_{z_i}.
$$
This is separable across the laboratories. The adjoint effect $M$ of a Bell projector after a deterministic LOCC map satisfies $0\leq M\leq I$ and $\operatorname{Tr}(\tau M)\leq1/2$, because a separable output has Bell overlap at most $1/2$. Hence the diagonal entries $m_z=\langle\phi_z|M|\phi_z\rangle$ obey
$$
0\leq m_z\leq1,\qquad \sum_zm_z\leq2^{m-1}.
$$
Maximizing $\sum_zP_c(z)m_z$ over this larger class selects the largest half of the probabilities.

When every $c_i<1$,
$$
P_c(z)=\left(\prod_i\frac{\sqrt{1-c_i^2}}2\right)
\exp\left(\sum_i z_i\operatorname{atanh}(c_i)\right).
$$
The two scores in each complementary pair are opposite. The larger member in every pair therefore constitutes a largest-half set, allowing arbitrary splitting of ties. If some $c_i=1$, every positive-probability string has a zero-probability complement, and the same conclusion holds directly or by continuity. The converse matches the protocol. Finally $P_{-c}(z)=P_c(-z)$, proving the total-variation equality. $\square$

For countably many common timing labels, condition on the realized finite vector and average. No label class is required to contain many samples. Conditional phase independence is essential and follows here from Section 1.1 and independent downstream noise.

### Proposition 3.2. Monotonicity and signal bounds

The optimum $F(c)$ is nondecreasing in every coordinate. For $S=\sum_i c_i^2$,
$$
1-F(c)\leq\frac12\prod_i\sqrt{1-c_i^2}
\leq\frac12e^{-S/2},
\tag{3.3}
$$
$$
F(c)\leq\frac12+\frac12\sqrt{1-\prod_i(1-c_i^2)}
\leq\frac12+\frac12\sqrt S.
\tag{3.4}
$$

**Proof.** Additional local dephasing can lower any coordinate $c_i$, and cannot improve optimal fidelity. The affinity of $P_c$ and $P_{-c}$ is $\prod_i\sqrt{1-c_i^2}$. The inequality $\min(p,q)\leq\sqrt{pq}$ gives (3.3). Factoring $|p-q|=|\sqrt p-\sqrt q|(\sqrt p+\sqrt q)$ and using Cauchy-Schwarz gives
$\operatorname{TV}(P,Q)\leq\sqrt{1-\operatorname{Aff}(P,Q)^2}$.
Finally $1-\prod_i(1-c_i^2)\leq\sum_i c_i^2$. $\square$

### Proposition 3.3. Diffuse Gaussian fidelity

For a triangular array of finite vectors, if
$$
\max_i c_{n,i}\to0,\qquad \sum_i c_{n,i}^2\to s\in(0,\infty),
\tag{3.5}
$$
then
$$
F(c_n)\to\Phi(\sqrt s).
\tag{3.6}
$$
The average-fidelity conclusion remains true for random arrays when both hypotheses hold in probability. If the signal sum tends to zero in mean, the average fidelity tends to $1/2$.

**Proof.** Under $P_c$, let $Y_i$ be the independent signs and $w_i=\operatorname{atanh}(c_i)$. The likelihood statistic $T=\sum_iw_iY_i$ has
$$
\mathbb ET=\sum_i c_i\operatorname{atanh}(c_i)\to s,\qquad
\operatorname{Var}T=\sum_i(1-c_i^2)\operatorname{atanh}(c_i)^2\to s.
$$
The centered summands have absolute value at most $2\max_iw_i\to0$. Thus the triangular-array Lindeberg condition holds. More quantitatively,
$$
\sum_i\mathbb E|w_i(Y_i-c_i)|^3
\leq2\max_i|w_i|\operatorname{Var}T.
$$
The normalized statistic tends to a standard normal. Reflection symmetry makes (3.2) equal to $\mathbb P(T>0)+\mathbb P(T=0)/2$; continuity of the limit removes ties and gives (3.6). For random arrays, pass from any subsequence to a further almost-sure subsequence of the two hypotheses, apply the deterministic statement, and use boundedness of fidelity. The zero-signal case follows from (3.4) and Jensen. $\square$

## 4. Passive storage for the physical renewal source

### Proposition 4.1. Exact online retention

For any locally finite arrival stream $(t_i,C_i)$ with common decay rate $\kappa$, retaining the $B$ greatest scores
$$
A_i=C_i e^{\kappa t_i}
\tag{4.1}
$$
is optimal at every readout among the passive policies of Section 1.2.

**Proof.** At time $t$, the coherence from arrival $i$ is $e^{-\kappa t}A_i$. Relative rankings never change between arrivals. Inductively, admitting a new score exactly when it exceeds the smallest retained score maintains the $B$ largest scores seen. A rejected or evicted score can never overtake one that dominated it. The resulting ordered coherence vector therefore coordinatewise dominates the vector of any history-dependent, randomized passive policy. Proposition 3.2 gives exact fidelity optimality. Ties can be broken by a fixed rule. The proof works from an empty bank and for stationary top scores. $\square$

The rule uses common exponential decay. It is not an optimum for heterogeneous decay rates, intermediate measurements, or active protection. Ranking can be implemented using log scores; no numerical-precision cost is asserted.

### Proposition 4.2. Renewal signal, covariance, and clock identities

Put $\delta=2\kappa$, $U=C^2$,
$$
\alpha=\mathbb E e^{-\delta D},\qquad
\alpha_2=\mathbb E e^{-2\delta D}.
$$
At completion $k$, the unlimited squared-coherence sum satisfies
$$
Z_k=U_k+e^{-\delta D_k}Z_{k-1}.
\tag{4.2}
$$
Its stationary perpetuity has mean $m$ and variance $V$ given by
$$
m=\frac{\mu}{1-\alpha},
\tag{4.3}
$$
$$
V=\frac{\operatorname{Var}U+
2m\operatorname{Cov}(U,e^{-\delta D})+
m^2\operatorname{Var}(e^{-\delta D})}{1-\alpha_2}.
\tag{4.4}
$$
If $Q_p$ is the sum of the $p$th powers of individual squared coherences at a completion, $p>0$, then
$$
\mathbb E Q_p=\frac{\mu_{2p}}{1-\mathbb E e^{-p\delta D}}.
\tag{4.5}
$$

At a stationary physical time, the age $H$ since the last completion is independent of that last post-completion bank, with
$$
\mathbb E g(H)=d^{-1}\mathbb E\int_0^Dg(u)\,du.
\tag{4.6}
$$
Writing $S$ for the clock-time squared-coherence sum, and $x_i=c_i^2$, gives
$$
\mathbb ES=\frac{\mu}{\delta d},\qquad
\mathbb E\sum_i x_i^p=\frac{\mu_{2p}}{p\delta d}.
\tag{4.7}
$$

**Proof.** Every old squared coherence decays by $e^{-\delta D_k}$ in cycle $k$, followed by addition of $U_k$. The new cycle is independent of the old bank, while $U_k,D_k$ remain correlated. The infinite-past series has mean $\mu\sum_{j\geq0}\alpha^j<\infty$, so is finite almost surely. A second moment is legitimate without an extra assumption: $U\leq1,D\geq1$ bound the stationary series pathwise by $1/(1-e^{-\delta})$.

Condition on the current $(U,D)$ in (4.2). The conditional variance is $e^{-2\delta D}V$, and the conditional mean is $U+me^{-\delta D}$. The total-variance identity proves (4.4). Applying the same mean recurrence with $U^p,p\delta$ proves (4.5).

The next full renewal interval is independent of the bank at the preceding completion. A stationary physical readout length-biases the full interval straddling that time; the forward residual wait follows the equilibrium residual-life law. The bank remains independent of that interval and hence of the stationary age. Formula (4.6) also follows by summing the interval rewards and dividing by the sum of interval lengths, using the strong law first for bounded $g$ and then truncation. In particular
$$
\mathbb E e^{-p\delta H}
=\frac{1-\mathbb E e^{-p\delta D}}{p\delta d},\qquad
\mathbb EH=\frac{\mathbb ED^2}{2d}.
$$
Multiplication of (4.5) by the independent age factor proves (4.7). With a fixed lattice-time sampling convention the integral is replaced by the corresponding discrete sum; the age discrepancy is at most one attempt unit and disappears in the limits below. $\square$

The unlimited sums are comparison variables. Every operational output still uses a finite retained block.

### Theorem 4.3. Sharp passive capacity exponent

Assume
$$
s_n:=\frac{\mu_n}{2\kappa_nd_n}\to s\in(0,\infty),
\qquad \frac{\log B_n}{n}\to b.
\tag{4.8}
$$
For the optimal stationary average fidelity $F_{B_n}^{\mathrm{ren}}$,
$$
b< b_*\ \Longrightarrow\ F_{B_n}^{\mathrm{ren}}\to\tfrac12,
\tag{4.9}
$$
$$
b>b_*\ \Longrightarrow\ F_{B_n}^{\mathrm{ren}}\to\Phi(\sqrt s).
\tag{4.10}
$$
The conclusions hold at a stationary physical time and at a stationary completion epoch, and after the charged warm-up below from an empty bank.

**Proof: unlimited signal concentration.** Let $\delta_n=2\kappa_n$. From (4.8), $\delta_nd_n=\mu_n/s_n\to0$. Since
$0\leq x-(1-e^{-x})\leq x^2/2$ and $\mathbb ED_n^2/d_n^2=O(1)$,
$$
1-\alpha=\delta d(1+o(1)),\quad
1-\alpha_2=2\delta d(1+o(1)),\quad m\to s.
\tag{4.11}
$$
The relative errors are at most a constant times
$\delta\mathbb ED^2/d=O(\mu)\to0$. Bound the numerator in (4.4) by
$$
\operatorname{Var}U\leq\mu_4,\quad
\operatorname{Var}(e^{-\delta D})\leq\delta^2\mathbb ED^2,\quad
|\operatorname{Cov}(U,e^{-\delta D})|
\leq\delta\sqrt{\mu_4\mathbb ED^2}.
$$
After division by a constant multiple of $\delta d$, the three contributions are bounded by constants times
$$
\frac{\mu_4}{\mu},\qquad
\sqrt{\mu_4}\frac{\sqrt{\mathbb ED^2}}d,\qquad
\mu\frac{\mathbb ED^2}{d^2}.
\tag{4.12}
$$
They all tend to zero, proving $Z\to s$ in $L^2$. At clock time $S=e^{-\delta H}Z$ and $\delta\mathbb EH\to0$. The inequality
$$
|e^{-\delta H}Z-s|
\leq|Z-s|+s(1-e^{-\delta H})
$$
then gives $S\to s$ in $L^2$.

The largest individual squared coherence tends to zero in probability. At a completion,
$\mathbb EQ_2=\mu_4/(1-\mathbb Ee^{-2\delta D})\to0$;
at clock time,
$\mathbb E\sum_i x_i^2=\mu_4/(2\delta d)\to0$.
Use $(\max_i x_i)^2\leq\sum_i x_i^2$.

**Proof: the lower-capacity region.** Let $S_B$ be the sum of the largest $B$ squared coherences. Choose $b<\beta< b_*$, set $u_n=e^{-\beta n}$, and fix $p>1$ close to one. Pathwise,
$$
S_B\leq\sum_{x_i>u_n}x_i+B_nu_n,\qquad
\sum_{x_i>u_n}x_i\leq u_n^{1-p}\sum_i x_i^p.
\tag{4.13}
$$
The last expected quantity, using (4.5) or (4.7), has exponential rate
$$
\psi(2p)-\psi(2)+(p-1)\beta.
\tag{4.14}
$$
At $p=1$ the value is zero and its derivative is
$2\psi'(2)+\beta=\beta-b_*<0$. It is negative for a fixed $p>1$ sufficiently close to one. Since $B_nu_n\to0$, we obtain $\mathbb ES_B\to0$. Proposition 3.2 and Jensen give (4.9) for top-$B$, hence for every passive policy.

**Proof: the higher-capacity region.** Choose $b_*<\beta< b$, again let $u_n=e^{-\beta n}$, and let $N_u$ count points above $u$. The bounded expected total signal yields
$$
\mathbb P(N_{u_n}>B_n)
\leq\frac{\mathbb ES}{B_nu_n}\to0,
\tag{4.15}
$$
with $\mathbb EZ$ used at completions. Except on this vanishing-probability event, top-$B_n$ retains all points above $u_n$. For $0< p<1$,
$$
\sum_{x_i\leq u_n}x_i\leq u_n^{1-p}\sum_i x_i^p.
\tag{4.16}
$$
Its expected rate is (4.14), negative for $p<1$ sufficiently close to one because now $\beta-b_*>0$. The omitted signal therefore vanishes in probability. The retained signal tends to $s$, its maximum coherence vanishes, and Proposition 3.3 proves (4.10). All terminal operations use the finite block of size $B_n$. $\square$

### Proposition 4.4. Empty-bank warm-up

On a stationary source stream, initialize an empty bank at time zero and couple it to the infinite-past bank under the same future arrivals. At time $T$, the total squared signal of omitted old pairs is exactly
$$
e^{-2\kappa T}S(0),\qquad
\mathbb E[e^{-2\kappa T}S(0)]=s_n e^{-2\kappa T}.
\tag{4.17}
$$
Adding old points changes a top-$B$ sum by at most their total signal. Thus $\kappa_nT_n\to\infty$ transfers Theorem 4.3 from stationary banks to initially empty banks, uniformly in their capacities.

Alternatively start from a reset completion and read after a deterministic $K_n$ cycles. Couple to a stationary embedded perpetuity. The unlimited signal difference is
$$
e^{-2\kappa\sum_{j=1}^{K_n}D_j}Z_0,
$$
of expectation $\alpha^{K_n}m$. Hence $K_n\kappa_nd_n\to\infty$ suffices. Elapsed time has mean $K_nd_n$ and relative variance
$$
\frac{\operatorname{Var}D_n}{K_nd_n^2}\to0.
$$
The same omitted-signal bound applies to finite banks. Physical-clock and completion-count readouts are separate protocols, neither conditioned on favorable quality. $\square$

## 5. Two-slot streaming with actual storage noise

Entanglement pumping and the special behavior of rank-two Bell mixtures are established [vLLMN08]. Analytic noisy two-slot buffers also predate this work [DIW24]. The protocol below is a particularly transparent phase-parity specialization. Its role here is the explicit finite-resource comparison with the preceding all-passive theorem under the same weak source, noisy waiting, and readout.

### Proposition 5.1. Physical operation and the exact posterior

Let $x\in[-1,1]$ be the retained pair's signed coherence, known from the common classical record. In the next source cycle it actually dephases to
$$
y=e^{-\kappa D}x.
$$
The fresh pair has coherence $c$. Use the fresh pair as the control and the retained pair as the target of bilateral local CNOTs. Measure both fresh qubits in the $X$ basis and communicate their parity $z\in\{-1,1\}$. The retained pair has conditional signed coherence
$$
p_z(y,c)=\frac{1+zyc}{2},\qquad
x'_z=\frac{y+zc}{1+zyc}.
\tag{5.1}
$$

**Proof.** Let $S$ and $R$ denote the old and fresh Bell phase signs. Conditional on the records they are independent, with means $y$ and $c$. Under the bilateral CNOT, the retained phase sign remains $S$, and the fresh phase sign becomes $SR$. Their amplitude-error labels stay zero. Measuring the fresh pair in the $X$ basis reveals $z=SR$. Hence
$$
\mathbb P(SR=z)=\frac{1+zyc}{2},\qquad
\mathbb E[S\mid SR=z]=\frac{y+zc}{1+zyc}.
$$
The measured fresh pair is released and the old physical target register survives. At a branch with zero probability, such as $yc=\pm1$, its assigned posterior is immaterial; all weighted expressions extend continuously. $\square$

All branches are retained. At readout a local $Z$ correction is applied if the known $x$ is negative, giving average Bell overlap
$$
F_{\mathrm{pump}}=\frac{1+\mathbb E|x|}{2}.
\tag{5.2}
$$
The signed record is classical, not a protected quantum register. Without this correction or an equivalent tracked Pauli frame, the signed mean from $x_0=0$ remains zero and would not give the claimed fidelity.

Initialization costs no entanglement:
$$
\rho_0=\frac12|00\rangle\langle00|+\frac12|11\rangle\langle11|
$$
is locally preparable with a shared classical random bit. The fresh slot is exactly the live source port, so the protocol needs two endpoint slots, one fresh and one retained. Storage noise acts throughout every source waiting period.

### Theorem 5.2. Exact moments and finite-cycle bounds

Put
$$
A=e^{-\kappa D},\quad U=C^2,\quad a_2=\mathbb EA^2,\quad
m_k=\mathbb E x_k^2
$$
immediately after the $k$th completion and update, with the completion-count process initialized at an ordinary reset-cycle boundary. Then
$$
m_k=a_2m_{k-1}
+\mathbb E\left[
\frac{U(1-A^2x_{k-1}^2)^2}{1-UA^2x_{k-1}^2}
\right],
\tag{5.3}
$$
and
$$
a_2m_{k-1}+\mu(1-m_{k-1})^2
\leq m_k\leq a_2m_{k-1}+\mu.
\tag{5.4}
$$
No independence of $D$ and $C$ is required.

**Proof.** From (5.1), with $\Delta=x'-y$,
$$
\Delta_z=\frac{zc(1-y^2)}{1+zyc},\qquad
\mathbb E[\Delta\mid y,c]=0,
$$
$$
\mathbb E[\Delta^2\mid y,c]
=\frac{c^2(1-y^2)^2}{1-c^2y^2}.
\tag{5.5}
$$
Independence of the new cycle from the previous retained state gives (5.3). For $w=A^2x^2\in[0,1]$,
$$
(1-w)^2\leq\frac{(1-w)^2}{1-Uw}\leq1.
\tag{5.6}
$$
The upper inequality is equivalent to $w(w-2+U)\leq0$. Since $A\leq1$, the gain in (5.3) is at least $U(1-x^2)^2$. Average over the new cycle, independent of $x$, and apply Jensen to obtain the lower bound in (5.4). The upper bound follows from (5.6). Degenerate zero-weight branches are handled by the continuous weighted expression. $\square$

### Theorem 5.3. Unique steady state and explicit warm-up

The signed update kernel $K$ is a Wasserstein-1 contraction. For every pair of initial biases,
$$
W_1(K(x,\cdot),K(\widetilde x,\cdot))
=a_1|x-\widetilde x|,
\qquad a_1=\mathbb E e^{-\kappa D}<1.
\tag{5.7}
$$
It has a unique invariant probability law, and all initial laws converge to it at rate at most $a_1^k$ in $W_1$. In particular the fidelity error from initialization $x_0=0$ after $k$ completions is at most $a_1^k/2$.

Define
$$
t=\frac{\mu}{1-a_2},\qquad
v(t)=\frac{\sqrt{1+4t}-1}{\sqrt{1+4t}+1}.
\tag{5.8}
$$
The stationary mean overlap satisfies
$$
\frac{\sqrt{1+4t}}{1+\sqrt{1+4t}}
\leq F_{\mathrm{pump}}
\leq\frac{1+\sqrt{\min(1,t)}}2.
\tag{5.9}
$$
If $a_2\geq2\mu$, a cold start also has
$$
v(t)(1-a_2^k)\leq m_k
\leq\frac{\mu(1-a_2^k)}{1-a_2},
\tag{5.10}
$$
$$
F_k\geq\frac12+\frac12v(t)(1-a_2^k).
\tag{5.11}
$$

**Proof of contraction.** Fix $c$. The branch maps
$$
f_-(y)=\frac{y-c}{1-yc},\qquad
f_+(y)=\frac{y+c}{1+yc}
$$
are nondecreasing in $y$, as is the upper-branch probability $p_+(y)=(1+yc)/2$. For $y\leq\widetilde y$, use a common uniform random variable to choose the upper branch when it is at most $p_+(y)$. If both outputs use one branch their order follows from monotonicity. In the only possible mismatched case the smaller prior uses the lower branch and the larger prior uses the upper branch, which also preserves order. The mean output is the prior, by (5.5), so the expected coupled distance is exactly $\widetilde y-y$. Difference of means is also a lower bound on $W_1$, giving equality.

Couple two initial states using the same joint $(D,C)$ and this uniform variable. The preceding decay multiplies their distance by $A$; averaging gives (5.7), even though $D,C$ are correlated. Boundary branches follow by continuity. Integrating this coupling over any optimal input coupling gives contraction of arbitrary input measures by at most $a_1$. The space of probability measures on the compact interval $[-1,1]$ is complete in $W_1$, so the Banach contraction argument gives a unique invariant law and geometric convergence. Its distance from $\delta_0$ is at most one. The function $|x|/2$ is $1/2$-Lipschitz, proving the fidelity bound. Reflection symmetry of the kernel and uniqueness imply a symmetric invariant law.

**Proof of the moment bounds.** In stationarity, (5.4) gives
$$
\mu(1-m)^2\leq(1-a_2)m\leq\mu.
$$
The function $t(1-m)^2-m$ strictly decreases on $[0,1]$ and has root $v(t)$, so
$$
v(t)\leq m\leq\min(1,t).
$$
Now $x^2\leq|x|$ and $\mathbb E|x|\leq\sqrt m$ prove (5.9).

For the cold start, $f(u)=a_2u+\mu(1-u)^2$ is increasing on $[0,1]$ when $a_2\geq2\mu$. Its iterates $y_0=0,\ y_{k+1}=f(y_k)$ satisfy $m_k\geq y_k$ by (5.4), and $0\leq y_k\leq v$ because $f(v)=v$. For $y\leq v$,
$$
v-f(y)=(v-y)[a_2-\mu(2-v-y)]\leq a_2(v-y).
$$
Thus $y_k\geq v(1-a_2^k)$. Iterating the upper linear bound in (5.4) proves the other side of (5.10), and $|x|\geq x^2$ proves (5.11). The auxiliary condition $a_2\geq2\mu$ holds eventually at the long-chain critical scale, but is not needed for the contraction or stationary bounds. $\square$

A perfect fresh pair occurs for the present source on all-equal readiness histories with probability $\sum_j\pi_j^n>0$, and resets the absolute bias to one. That also supplies an elementary regeneration proof for the absolute-bias chain. The contraction and finite-moment bounds are stronger for resource accounting: useful warm-up does not require waiting for this potentially much rarer event.

### Theorem 5.4. Physical-clock fidelity and same-source separation

At stationary physical time,
$$
2F_{\mathrm{clock}}-1
=\frac{1-\mathbb E e^{-\kappa D}}{\kappa d}
(2F_{\mathrm{pump}}-1).
\tag{5.12}
$$
If
$$
\rho_n:=\frac{\mu_n}{\kappa_nd_n}\to\rho\in(0,\infty),
\tag{5.13}
$$
then the prefactor in (5.12) tends to one and
$$
\liminf_{n\to\infty}F_{\mathrm{clock}}
\geq\frac{\sqrt{1+2\rho}}{1+\sqrt{1+2\rho}}>\frac12.
\tag{5.14}
$$
The same lower limit is attained from $\rho_0$ at a deterministic time $T_n$ whenever $\kappa_nT_n\to\infty$, on the stationary source stream. In that comparison the finite-time fidelity discrepancy is at most $e^{-\kappa_nT_n}/2$.

**Proof.** The last post-completion state is independent of the current interval's stationary age, exactly as in Proposition 4.2. Its absolute coherence is multiplied by $e^{-\kappa H}$. Formula (4.6) gives (5.12). Quantitatively,
$$
0\leq F_{\mathrm{pump}}-F_{\mathrm{clock}}
\leq\frac{\kappa\mathbb ED^2}{4d}.
\tag{5.15}
$$
At (5.13), the bounded second-moment duration ratio and $\mu_n\to0$ give
$$
1-a_2=2\kappa_nd_n(1+o(1)),\qquad
t_n\to\rho/2,\qquad
\frac{\kappa_n\mathbb ED_n^2}{d_n}\to0.
$$
Apply (5.9) and (5.12).

For a warm-up at fixed physical time, couple a stationary retained protocol to one initialized at $x_0=0$, using the same future arrivals, timing records, and branch uniforms. Conditional on the complete future arrival times and timing marks and on the two initial priors, the branch coupling preserves their order. Each pump preserves expected ordered distance; decay multiplies it by $e^{-\kappa h}$ over each intervening interval. The product of all decay factors up to time $T$, including the residual interval, is exactly $e^{-\kappa T}$. Therefore
$$
\mathbb E|X_{\mathrm{stat}}(T)-X_0(T)|
\leq e^{-\kappa T}\mathbb E|X_{\mathrm{stat}}(0)|
\leq e^{-\kappa T}.
\tag{5.16}
$$
The full cycle straddling activation is length biased, and its forward residual wait has the equilibrium residual-life law. This residual wait and the upcoming mark may be correlated with the starting age; this causes no problem because the coupling proof conditions on the entire future timing stream and does not assert their independence. Conditional phase independence from Section 1.1 ensures each update still has the law (5.1). Applying the $1/2$-Lipschitz fidelity functional gives the stated error bound. Thus no stationary stored entanglement is given free to the cold-start protocol. $\square$

Combining Theorem 4.3 at $s=\rho/2$ with Theorem 5.4 gives, for every fixed $\beta< b_*$,
$$
F_{\mathrm{passive},\,\lceil e^{n\beta}\rceil}\to\tfrac12,\qquad
\liminf F_{\mathrm{two\ slots}}
\geq\frac{\sqrt{1+2\rho}}{1+\sqrt{1+2\rho}}.
\tag{5.17}
$$
Both sides use the same source and $\kappa_n$, and the same declared readout and warm-up. The pumping protocol is outside the passive converse class because it processes pairs before readout. Equation (5.17) is therefore a comparison of two specified architectures, not a contradiction or a proof of unrestricted active optimality.

### Corollary 5.5. A common lifetime exponent and distinct slot exponents

For each fixed error target $0<\epsilon<1/2$, the choice
$$
\rho\geq\frac12\left[\left(\frac{1-\epsilon}{\epsilon}\right)^2-1\right]
\tag{5.18}
$$
makes the active lower bound at least $1-\epsilon$. A strict constant margin yields an eventual strict finite-$n$ target after the stated warm-up. The passive high-capacity limit at the same $\rho$ is $\Phi(\sqrt{\rho/2})$, a different fidelity curve; choosing a sufficiently large fixed $\rho$ attains any fixed target there as well.

If $\rho_n\to0$, every finite passive bank and this particular active protocol have fidelity tending to $1/2$. Consequently the infimum lifetime exponent for each declared architecture, for a fixed target above $1/2$, is
$$
\ell_*=-\psi(2).
\tag{5.19}
$$
At that lifetime scale the passive capacity threshold is the positive $b_*$, whereas two active endpoint slots have exponent zero.

**Proof.** Equation (5.18) is the algebraic solution of (5.14). For the passive converse at clock time, (4.7) gives $\mathbb ES=\rho_n/2$, so (3.4) bounds every finite-bank fidelity by $1/2+\sqrt{\rho_n/2}/2$, also bounding their supremum.

For the active protocol, it remains to show $t_n=\mu_n/(1-\mathbb Ee^{-2\kappa_nD_n})\to0$ without assuming $\kappa_nd_n\to0$. The bounded ratio $\mathbb ED_n^2/d_n^2$ and Paley-Zygmund give a constant $c>0$ with $\mathbb P(D_n\geq d_n/2)\geq c$. Hence
$$
1-\mathbb Ee^{-2\kappa D}\geq c(1-e^{-\kappa d}).
\tag{5.20}
$$
If $\kappa d\leq1$, this makes $t\leq C\mu/(\kappa d)=C\rho$; if $\kappa d>1$, it makes $t\leq C\mu$. Both tend to zero. The upper bound in (5.9) and the nonincreasing effect of the clock-age factor prove the claim. The same argument controls completion-epoch passive means.

Finally, $d_n$ is subexponential and $n^{-1}\log\mu_n\to-\ell_*$. Any lifetime exponent strictly below $\ell_*$ forces $\rho_n\to0$. A lifetime with exponent $\ell_*$, and a sufficiently large fixed multiplier in (2.10), achieves every chosen fixed target by the active lower bound or by Theorem 4.3 with $b>b_*$. This proves the stated infimum. It is not a lifetime lower bound for all possible active encodings. $\square$

## 6. Quality-selective pumping and a sharp operation-accuracy exponent

The ideal operations of Section 5 can be relaxed in a specified phase-noise model. Non-postselective pumping, its classical biased-walk interpretation, and limitations from noisy local operations are established [Campbell07, JTSL07]. The new result here concerns an exact exponent threshold over the causal action class defined below. It does not attribute those older mechanisms to the present work.

### 6.1 Operation noise and the admissible controller class

Continue to use one fresh source port and one retained pair per endpoint. At each completion the controller may use all previous classical observations, the current duration and quality mark, and additional classical randomness to choose one of four actions:

1. Discard the fresh pair and keep the retained target.
2. Reset the target to the separable state $\rho_0$.
3. Load the fresh raw pair as the target by an ideal free transfer.
4. Execute the bilateral phase-parity update of Proposition 5.1.

The action is chosen before the current pumping parity is observed. After a pumping measurement it may retain the result or discard it to $\rho_0$, depending on the parity. The fresh pair has then been measured, so an outcome-dependent replacement by an unmeasured fresh pair is unavailable. After any completion action the fresh source port is released for the next cycle; a target reset changes only the retained pair, never the exogenous source. The ideal replacement option in action 3 deliberately makes the converse class more permissive.

After every executed pump, an unobserved and unflagged phase channel attenuates the retained signed bias by $h_n\in[0,1]$. Its noise is independent of the source and of the classical history, current parity, and controller randomness available when that channel is applied. Future syndromes may provide information about earlier phase errors; no independence from those future observations is asserted. Thus a posterior $Z$ becomes $h_nZ$. Define
$$
\epsilon_n=1-h_n^2.
\tag{6.1}
$$
The channel is applied only when pumping is executed; it is not a fixed additional time-decay rate. Storage attenuation remains $e^{-\kappa_n t}$, including during every wait.

There is no second retained old pair, protected quantum ancilla, general encoding, operation on an incomplete source cycle, or state outside the phase-Bell family. Final output is the retained pair after the known sign correction. All branches contribute to fidelity, and readout is fixed in advance. This is a specific causal pumping architecture, not arbitrary online LOCC or an arbitrary local-gate noise model.

For $\epsilon_n>0$, suppose
$$
-\frac1n\log\epsilon_n\longrightarrow\chi.
\tag{6.2}
$$
Perfect operations are included with $\chi=\infty$.

### Theorem 6.1. Sharp strict-region gate-accuracy threshold

At the critical lifetime
$$
\frac{\mu_n}{2\kappa_nd_n}\longrightarrow s\in(0,\infty),
\tag{6.3}
$$
the controller class of Section 6.1 satisfies
$$
\chi< b_*\quad\Longrightarrow\quad
\sup_{\mathrm{admissible\ causal\ controllers}}F_n\to\frac12.
\tag{6.4}
$$
The converse holds uniformly over deterministic physical readout times when the target starts at $\rho_0$ on a stationary renewal source stream.

If $\chi>b_*$, there is a fixed quality-threshold policy, using the same two endpoint slots, with
$$
\liminf F_n\geq
\frac{\sqrt{1+4s}}{1+\sqrt{1+4s}}>\frac12
\tag{6.5}
$$
after the charged warm-up $\kappa_nT_n\to\infty$. Both conclusions also hold for deterministic completion-count readouts with the stated warm-up convention. No claim at $\chi=b_*$ follows from the exponent alone.

The proof is divided into the next three propositions.

### Proposition 6.2. A uniform fourth-moment drift bound

For a pre-operation bias $y$, fresh squared coherence $U=c^2$, and $0\leq\epsilon=1-h^2\leq1$, every action in Section 6.1 has conditional fourth-moment increment bounded by
$$
33\,V_\epsilon(U),\qquad
V_\epsilon(U)=\begin{cases}
U\min(1,U/\epsilon),&\epsilon>0,\\
U,&\epsilon=0.
\end{cases}
\tag{6.6}
$$
In particular $V_0(0)=0$; no expression $0/0$ is used. The bound holds for each $y,c$, so the action choice may depend arbitrarily on the permitted classical history and current state.

**Proof.** For the ideal posterior $Z=y+\Delta$, (5.5) and (5.6) give
$$
\mathbb E\Delta=0,\qquad
\mathbb E\Delta^2\leq U,\qquad |\Delta|\leq2c.
\tag{6.7}
$$
For the last inequality,
$$
\frac{1-y^2}{1-|y|c}\leq
\frac{1-y^2}{1-|y|}=1+|y|\leq2,
$$
with the zero-weight endpoint branch interpreted continuously. Expanding the fourth power gives
$$
\begin{aligned}
\mathbb EZ^4-y^4
&=6y^2\mathbb E\Delta^2+
4y\mathbb E\Delta^3+\mathbb E\Delta^4\\
&\leq6y^2U+8|y|U^{3/2}+4U^2\\
&\leq10y^2U+8U^2.
\end{aligned}
\tag{6.8}
$$
The last step uses $8|y|U^{3/2}\leq4y^2U+4U^2$.

First take $\epsilon>0$. Put $\epsilon_4=1-h^4$, so $\epsilon\leq\epsilon_4\leq2\epsilon$. After the noise channel,
$$
\mathbb E(hZ)^4-y^4
\leq-\epsilon_4y^4+10y^2U+8U^2.
$$
Maximizing $-\epsilon_4r^2+10rU$ over $r\geq0$ gives $25U^2/\epsilon_4$. Thus
$$
\mathbb E(hZ)^4-y^4\leq33U^2/\epsilon.
\tag{6.9}
$$
Independently, $h\leq1$ and (6.8) bound the same increment by $18U$. The minimum of these two bounds is at most $33U\min(1,U/\epsilon)$. If $\epsilon=0$, the direct $18U$ bound already gives an increment at most $33V_0(U)$, without division by zero.

An ideal fresh replacement has increment $U^2-y^4\leq U^2\leq V_\epsilon(U)$. Keeping the target has zero increment; resetting has a nonpositive increment. Randomizing over actions chosen before the parity preserves the bound. An outcome-dependent discard to $\rho_0$ after pumping only decreases the fourth moment. $\square$

### Proposition 6.3. Source tilting and a controller-uniform converse

Let
$$
M_{\epsilon,n}=\mathbb E V_{\epsilon_n}(C_n^2).
\tag{6.10}
$$
From separable initialization, every admissible controller at a deterministic physical time $T$ obeys
$$
\mathbb EX(T)^4
\leq\frac{33M_\epsilon}{4\kappa d}
(1-e^{-4\kappa T})
\leq\frac{33M_\epsilon}{4\kappa d}.
\tag{6.11}
$$
At a deterministic completion count $K$, with separable target initialization at an ordinary source reset-cycle boundary, it obeys
$$
\mathbb EX_K^4
\leq33M_\epsilon\,\frac{1-a_4^K}{1-a_4},
\qquad a_4=\mathbb E e^{-4\kappa D}.
\tag{6.12}
$$
If $\chi< b_*$, then $M_{\epsilon,n}/\mu_n\to0$, proving (6.4).

In addition, for every operation factor $h$, including ideal operations, all the same controllers satisfy
$$
\mathbb EX(T)^2
\leq\frac{\mu}{2\kappa d}(1-e^{-2\kappa T})
\tag{6.12a}
$$
from separable initialization at a fixed physical time on the stationary source stream. Hence the finite-source bound combines as
$$
F(T)\leq\frac12+\frac12\min\left\{
1,\sqrt{\frac{\mu}{2\kappa d}},
\left(\frac{33M_\epsilon}{4\kappa d}\right)^{1/4}
\right\},
\tag{6.12b}
$$
where the fourth-moment term uses the definition $V_0(U)=U$ when operations are perfect. The second-moment bound requires only finite $d$ and the declared conditional source independence; it does not require the duration second-moment ratio.


**Proof of the controller bound.** Condition on the entire exogenous stream of arrival times and public timing marks, leaving the independent phase randomness and controller randomness to average. Proposition 6.2 can be iterated between the actual storage intervals, giving
$$
\mathbb E_{\rm phase}X(T)^4
\leq e^{-4\kappa T}\mathbb E_{\rm phase}X(0)^4
+33\sum_{0< t_i\leq T}
e^{-4\kappa(T-t_i)}V_\epsilon(U_i).
\tag{6.13}
$$
This is a conditional-expectation inequality, not a pathwise domination of the actual phase trajectory. It is uniform over policies because each step's conditional increment was bounded at every $y,c$, before averaging the selected action.

A stationary marked renewal process has rate $1/d$ and the iid cycle mark law at an arrival. Consequently the expected weighted marked count in $dt$ is $M_\epsilon\,dt/d$, even when the mark correlates with its preceding duration. This identity can be obtained by the renewal-reward strong law for marked arrival counts and stationarity: the expected counting measure is translation invariant, its constant density is the long-run reward rate, and integration against a nonnegative function follows by approximation with step functions. Integrating $e^{-4\kappa(T-t)}$ on $(0,T]$ and taking $X(0)=0$ proves (6.11).

For the completion-count protocol initialized at an ordinary source reset-cycle boundary, the next cycle has the original iid law and is independent of the previous retained state. Averaging the pointwise bound instead gives
$\mathbb EX_{k+1}^4\leq a_4\mathbb EX_k^4+33M_\epsilon$.
Iteration proves (6.12). No factorization of $C$ and $D$ within a cycle is used.

For (6.12a), each allowed action has second-moment increment at most $U$: this is (5.5)–(5.6) for a pump, remains true after multiplication by $h^2$, is immediate for fresh replacement, and is nonpositive for reset or zero for keep. Outcome-dependent discard only reduces the moment. Repeat (6.13) with exponent $2$, constant one, and reward $U$; the same marked renewal integral gives (6.12a). Since $\mathbb E|X|\leq\sqrt{\mathbb EX^2}$ and also satisfies (6.16), the minimum of the three valid bounds gives (6.12b).


**Proof of the source-tilting limit.** On source histories define the probability measure
$$
\frac{dQ_n}{dP}=\frac{U_n}{\mu_n},\qquad U_n=C_n^2.
$$
Then
$$
-\frac1n\log U_n\longrightarrow b_*
\quad\hbox{in }Q_n\hbox{-probability}.
\tag{6.14}
$$
To prove it, fix a deviation $\eta>0$. For small fixed $t>0$,
$$
Q_n(U_n>e^{-n(b_*-\eta)})
\leq e^{nt(b_*-\eta)}
\frac{\mu_{2+2t,n}}{\mu_n}.
$$
Its logarithmic rate is
$\psi(2+2t)-\psi(2)+t(b_*-\eta)$,
whose derivative at $t=0$ is $-\eta$, so it is negative for some small $t$. Similarly,
$$
Q_n(U_n< e^{-n(b_*+\eta)})
\leq e^{-nt(b_*+\eta)}
\frac{\mu_{2-2t,n}}{\mu_n},
\quad 0< t<1,
$$
and its rate has derivative $-\eta$. Both tails vanish. This uses fixed neighboring moments and the separately proved first derivative, not a differentiated $\Theta$ estimate or a central limit theorem.

For the low-accuracy converse $\chi< b_*$, the finite exponent assumption in (6.2) makes $\epsilon_n>0$ eventually. Equations (6.2) and (6.14) imply $U_n/\epsilon_n\to0$ in $Q_n$-probability. The integrand is bounded, so
$$
\frac{M_{\epsilon,n}}{\mu_n}
=\mathbb E_{Q_n}\min(1,U_n/\epsilon_n)\to0.
\tag{6.15}
$$
At (6.3), $4\kappa_nd_n\sim2\mu_n/s$, and
$1-a_{4,n}\sim4\kappa_nd_n$ by the duration moment bound. Equations (6.11)–(6.12) therefore make the fourth moments vanish, uniformly over all controllers and all respective readout times. Finally
$$
F=\tfrac12+\tfrac12\mathbb E|X|
\leq\tfrac12+\tfrac12(\mathbb EX^4)^{1/4},
\tag{6.16}
$$
which proves the converse. $\square$

### Proposition 6.4. Matching quality-threshold achievability

Suppose $\chi>b_*$. Choose
$$
b_*<\beta<\chi,\qquad u_n=e^{-\beta n}.
\tag{6.17}
$$
Pump only if $U_n>u_n$; otherwise discard the fresh pair and keep the target. Write
$$
I=\mathbf1_{\{U>u_n\}},\quad p=\mathbb EI,\quad
\mu_g=\mathbb E(UI),\quad a_2=\mathbb Ee^{-2\kappa D}.
$$
This policy attains (6.5).

**Proof.** Equation (6.14) gives $\mu_g/\mu\to1$. Also $p\leq\mu/u_n$, so
$$
\frac{\epsilon_np}{\mu_n}
\leq\frac{\epsilon_n}{u_n}\to0.
\tag{6.18}
$$
For the post-completion second moment, the accepted updates satisfy the same innovation lower bound as (5.4), multiplied by $h^2$. Their extra attenuation of the prior moment loses at most $\epsilon p\,m_k$, because $e^{-2\kappa D}\leq1$. Since the new $(D,C)$ and its acceptance indicator are independent of the previous retained state,
$$
m_{k+1}\geq(a_2-\epsilon p)m_k+
h^2\mu_g(1-m_k)^2.
\tag{6.19}
$$
The current duration and quality were not separated.

The signed transition kernel is still a strict $W_1$ contraction: at an accepted arrival the monotone posterior coupling of Theorem 5.3 has its output distance multiplied by $h$; at a rejected arrival the map is deterministic decay. Its factor is
$$
\mathbb E[e^{-\kappa D}(1-I+hI)]
\leq\mathbb Ee^{-\kappa D}<1.
\tag{6.20}
$$
There is a unique invariant law. Its second moment obeys
$$
t_h(1-m)^2\leq m,\qquad
t_h=\frac{h^2\mu_g}{1-a_2+\epsilon p}.
\tag{6.21}
$$
Here $\chi>b_*>0$ implies $h_n\to1$, while (6.18), (6.3), and $1-a_2\sim2\kappa d$ give $t_h\to s$. The same root calculation as in Theorem 5.3 gives
$$
F_{\rm completion}\geq
\frac{\sqrt{1+4t_h}}{1+\sqrt{1+4t_h}},
\tag{6.22}
$$
The right side converges to $\sqrt{1+4s}/(1+\sqrt{1+4s})$ because $t_h\to s$. Hence the conclusion is the lower-limit bound $\liminf F_{\rm completion}\geq\sqrt{1+4s}/(1+\sqrt{1+4s})$, rather than an exact fidelity limit.

The stationary clock-age factor is still (5.12), because future cycle duration is independent of the last post-completion state. It tends to one. In the physical-clock cold-start coupling, every accepted operation introduces an additional contraction by $h$, while the storage contractions still multiply to $e^{-\kappa T}$. Therefore the fidelity error is at most $e^{-\kappa T}/2$. The completion-count contraction follows from (6.20). This proves the stated warm-up and achievability. $\square$

### Corollary 6.5. Strict improvement over pumping every arrival

If every arrival is pumped, the stationary second moment satisfies
$$
m\leq\frac{h^2\mu}{1-h^2a_2}\leq\frac{\mu}{\epsilon}.
\tag{6.23}
$$
Therefore unconditional pumping loses every fixed fidelity advantage whenever $\chi<\ell_*$. In the nonempty interval
$$
b_*<\chi<\ell_*,
\tag{6.24}
$$
the same two-slot architecture fails under always-pump control but succeeds under the quality threshold of Proposition 6.4. The converse in Proposition 6.3 shows that no admissible history-dependent controller improves that threshold exponent below $b_*$.

**Proof.** Multiply the upper innovation bound in (5.4) by $h^2$ to obtain $m_{k+1}\leq h^2a_2m_k+h^2\mu$. Its stationary bound is (6.23), also controlling a cold start. Since $n^{-1}\log\mu_n\to-\ell_*$, the ratio $\mu_n/\epsilon_n\to0$ for $\chi<\ell_*$. Equation (5.2) and Jensen give fidelity $1/2$. The strict interval exists by Proposition 2.2; Proposition 6.4 supplies the constructive half. $\square$

The same pressure derivative thus determines two different costs at the critical downstream lifetime: the passive bank-capacity exponent and the operation-accuracy exponent of the declared controlled one-target architecture. Selective pumping changes the executed-operation frequency, so this improvement must not be reinterpreted as an identical fixed extra dephasing rate. At $\chi=b_*$, (6.15) and the threshold quantities $\mu_g/\mu,\epsilon p/\mu$ describe finer obstructions and sufficient conditions, but the exponent criterion alone is inconclusive. Constant nonzero operation error has $\chi=0< b_*$ and fails in this class at the critical lifetime. General gate channels, additional quantum registers, and longer-lifetime tradeoffs are outside the result.


## 7. Independently marked Poisson arrivals: a separate exact model

This section assumes a stationary Poisson arrival process of rate $r>0$, with independent common marks $C\in[0,1]$, independent also of arrival times. This is an auxiliary model. Its Poisson point-process formulas are not used in Theorem 4.3 for the physical reset source, where mark and duration can be correlated.

### Theorem 7.1. Exact finite-capacity law

Let $Z=C^2$, $\lambda=r/(2\kappa)$, and $\mu_p=\mathbb EC^p$. At a stationary readout, the squared remaining coherences form a Poisson point process on $(0,1]$ of intensity
$$
\nu(dx)=\lambda\,\mathbb P(Z\geq x)\frac{dx}{x},
\tag{7.1}
$$
with tail intensity
$$
H(x)=\nu([x,1])=\lambda\mathbb E[\log(Z/x)_+].
\tag{7.2}
$$
Assume $\mathbb P(Z>0)>0$, and order the points $X_{(1)}>X_{(2)}>\cdots$. Then
$$
F_B^*=\mathbb EF(\sqrt{X_{(1)}},\ldots,\sqrt{X_{(B)}})
\tag{7.3}
$$
is the exact optimal passive fidelity. The joint density of the ordered largest $B$ points is
$$
e^{-H(x_B)}
\prod_{j=1}^B\frac{\lambda\mathbb P(Z\geq x_j)}{x_j},
\qquad 1\geq x_1>\cdots>x_B>0.
\tag{7.4}
$$
There is no $B!$ factor in this ordered density.

Let $S_B=\sum_{j\leq B}X_{(j)}$ and $N_x=\#\{i:x_i\geq x\}$. Then
$$
S_B=\int_0^1\min(B,N_x)\,dx,
\tag{7.5}
$$
$$
\mathbb ES_B=
\int_0^1\left[
B-e^{-H(x)}
\sum_{k=0}^{B-1}(B-k)\frac{H(x)^k}{k!}
\right]dx,
\tag{7.6}
$$
and, in particular,
$$
F_1^*=\frac12+\frac12\int_0^1[1-e^{-H(u^2)}]\,du.
\tag{7.7}
$$
For the comparison sum $S=\sum_i x_i$,
$$
\mathbb ES=\lambda\mu_2,\qquad
\operatorname{Var}S=\lambda\mu_4/2,
\tag{7.8}
$$
$$
\mathbb E\sum_{x_i\leq x}x_i=\lambda\mathbb E\min(Z,x),\quad
\mathbb E\sum_{x_i>x}x_i=\lambda\mathbb E(Z-x)_+,\quad
\mathbb EN_x\leq\lambda\mu_2/x.
\tag{7.9}
$$

**Proof.** An arrival of age $h$ and mark $Z$ maps to $x=Ze^{-2\kappa h}$. At fixed positive $Z$, the substitution $dh=-dx/(2\kappa x)$ yields (7.1) after averaging the mark. Independent Poisson counts in disjoint source regions give the mapped Poisson process; integrating its intensity gives (7.2).

For every $x>0$, $H(x)<\infty$. If $\mathbb P(Z>0)>0$, some $\eta>0$ has $\mathbb P(Z\geq\eta)>0$, whence $H(x)\to\infty$ as $x\downarrow0$. Thus all finite collections of largest points exist. The intensity is absolutely continuous even when the mark law is discrete, so ties have probability zero. The probability of no additional point above the smallest listed point is $e^{-H(x_B)}$, and the probability density of one point in each of the ordered infinitesimal cells is the product of their intensities. This proves (7.4). Proposition 4.1 and the finite-input formula give (7.3).

The layer-cake identity proves (7.5). Since $N_x$ is Poisson with mean $H(x)$, its truncated expectation gives (7.6); dependence of counts at different thresholds is irrelevant. For $B=1$, the retained coherence is $\sqrt{X_{(1)}}$, whose mean is the integral of its survival probability, proving (7.7).

For a Poisson sum, approximating by independent finite cell counts gives
$\mathbb ES=\int x\,\nu(dx)$ and
$\operatorname{Var}S=\int x^2\,\nu(dx)$.
Tonelli evaluates them as $\lambda\mathbb EZ$ and $\lambda\mathbb EZ^2/2$. These finite moments also show $S<\infty$ almost surely. Restricting the first integral below or above $x$ gives the first two identities in (7.9), and $xN_x\leq S$ gives the last. $\square$

If $Z=0$ almost surely, every fidelity is $1/2$; (7.3) is interpreted by an empty useful block. Equations (7.2)–(7.6) are exact evaluation expressions, not a polynomial-time computational claim.

### Theorem 7.2. Diffuse critical scaling and the same strict exponent

Let the Poisson marks be the inherited $C_n$, and suppose
$$
\mathfrak m_n:=\lambda_n\mu_n\to s\in(0,\infty).
\tag{7.10}
$$
Put
$$
\varepsilon_n=\lambda_n\mu_{4,n}/2\to0.
\tag{7.11}
$$
Then $S_n\to s$ in $L^2$ and the largest individual coherence tends to zero in probability. If $\log B_n/n\to b$, then
$$
b< b_*\Longrightarrow F_{B_n}^*\to\tfrac12,\qquad
b>b_*\Longrightarrow F_{B_n}^*\to\Phi(\sqrt s).
\tag{7.12}
$$

**Proof.** Equation (7.8) gives the $L^2$ assertion because
$\varepsilon_n=\mathfrak m_n\mu_{4,n}/(2\mu_n)\to0$.
For every $\eta>0$,
$$
\mathbb P(\max_i x_i>\eta)\leq H_n(\eta)
\leq\frac{\lambda_n\mu_{4,n}}{2\eta^2}
=\frac{\varepsilon_n}{\eta^2}\to0.
\tag{7.13}
$$
Here $\log(z/\eta)_+\leq z^2/(2\eta^2)$.

For the converse choose $b<\beta< b_*$, $u_n=e^{-\beta n}$. Then
$S_B\leq\sum_{x_i>u_n}x_i+B_nu_n$, while for fixed small $h>0$,
$$
\mathbb E\sum_{x_i>u_n}x_i
\leq\lambda_n u_n^{-h/2}\mu_{2+h,n}.
$$
Its rate $\psi(2+h)-\psi(2)+\beta h/2$ is negative for sufficiently small $h$, by Proposition 2.2. Thus $\mathbb ES_B\to0$.

For achievability choose $b_*<\beta< b$, again with $u_n=e^{-\beta n}$. By (7.9),
$$
\mathbb P(N_{u_n}>B_n)
\leq\frac{\lambda_n\mu_n}{B_nu_n}\to0.
$$
The expected omitted signal below threshold is bounded by
$$
\lambda_n\mathbb E\min(C_n^2,u_n)
\leq\lambda_n u_n^{h/2}\mu_{2-h,n},\quad 0< h<2.
$$
Its rate $\psi(2-h)-\psi(2)-\beta h/2$ is negative for sufficiently small $h$. The retained signal therefore tends to $s$; now use (7.13) and Proposition 3.3. $\square$

At (7.10), the expected number of arrivals during one coherence lifetime is $r_n/\kappa_n=2\lambda_n$, with exponential order $e^{\ell_*n}$. A bank retaining every arrival in such a window uses that count scale. Optimal quality-based retention needs only a capacity exponent strictly above $b_*<\ell_*$, while every smaller exponent loses fixed fidelity. This statement concerns the declared passive model; it does not establish the superiority of passive storage over active processing.

### Theorem 7.3. A uniform one-threshold frontier

Under (7.10), for every deterministic integer $B\geq1$,
$$
\operatorname{Var}(S_B)\leq\varepsilon_n.
\tag{7.14}
$$
Moreover,
$$
\sup_{B\geq1}\left|
F_B^*-\Phi\!\left(\sqrt{\mathbb ES_B}\right)
\right|\to0.
\tag{7.15}
$$
For each real $B>0$, let $x_{n,B}$ be the unique solution
$$
B=\lambda_n\mathbb E[\log(C_n^2/x_{n,B})_+].
\tag{7.16}
$$
Then
$$
\sup_{B\geq1}\left|
F_B^*-\Phi\!\left(
\sqrt{\lambda_n\mathbb E(C_n^2-x_{n,B})_+}
\right)
\right|\to0.
\tag{7.17}
$$
The supremum in (7.17) is over integer capacities. It includes every sequence with $\log B_n/n=b_*+o(1)$, without an unproved tilted central limit theorem.

**Proof of (7.14).** First truncate to $x\geq\eta>0$, where the intensity is finite, and approximate marks by finitely many values $x_j$ with independent Poisson counts of means $q_j$. Approximate each Poisson count by $N$ independent Bernoulli variables of parameter $q_j/N$. Adding or removing one point of value $x_j$ changes the top-$B$ sum by at most $x_j$. The resampling Efron-Stein inequality bounds its variance by
$$
\frac12\sum_{j,\ell}
2(q_j/N)(1-q_j/N)x_j^2
\leq\sum_jq_jx_j^2.
$$
Let $N\to\infty$. For fixed $B$, top-$B$ sums are bounded by $B$, so convergence of the finite count vector also passes their second moments. Refine the mark approximation to obtain
$\operatorname{Var}(S_{B,\eta})\leq\int_\eta^1x^2\nu(dx)$.
Finally $S_{B,\eta}\uparrow S_B$ and $0\leq S_{B,\eta}\leq B$, so $L^2$ convergence passes the bound to
$\int_0^1x^2\nu(dx)=\varepsilon_n$.
This argument uses independent Poisson cells and is not asserted for renewal epochs.

**Proof of (7.15).** For any capacity sequence, (7.14) makes
$S_{B_n}-\mathbb ES_{B_n}\to0$ in probability. Equation (7.13) controls the maximum uniformly in the capacity. The means belong to $[0,\mathfrak m_n]$. If a sequence violates (7.15), take a subsequence on which its mean signals converge to $v\in[0,s]$. For $v=0$, Proposition 3.2 gives limiting fidelity $1/2$; for $v>0$, Proposition 3.3 gives $\Phi(\sqrt v)$. Both contradict the violation. This proves uniformity.

**Proof of the threshold equivalent.** Define
$$
J_n(B)=\int_0^1\min(B,H_n(x))\,dx.
\tag{7.18}
$$
For $N\sim\operatorname{Poisson}(H)$, concavity and the Lipschitz property of the minimum give
$$
0\leq\min(B,H)-\mathbb E\min(B,N)
\leq\min(H,\sqrt H).
\tag{7.19}
$$
The bound by $\sqrt H$ follows from
$\mathbb E|N-H|\leq\sqrt{\operatorname{Var}N}$, and the bound by $H$ follows from nonnegativity. Also
$$
\int_0^1H_n(x)\,dx=\mathfrak m_n,\qquad
H_n(x)\leq\varepsilon_n/x^2.
$$
Split at $0<\eta<1$. Cauchy-Schwarz on $[0,\eta]$, followed by the second bound on $[\eta,1]$, gives
$$
0\leq J_n(B)-\mathbb ES_B
\leq\sqrt{\eta\mathfrak m_n}+\varepsilon_n/\eta.
\tag{7.20}
$$
Taking $\eta=(\varepsilon_n^2/\mathfrak m_n)^{1/3}\leq1$, eventually, proves
$$
\sup_B|J_n(B)-\mathbb ES_B|
\leq2(\mathfrak m_n\varepsilon_n)^{1/3}\to0.
\tag{7.21}
$$

The function $H_n$ is continuous and strictly decreasing below the essential supremum of $C_n^2$, and its limits are infinity at zero and zero at that supremum. Thus (7.16) has a unique solution. Splitting (7.18) at $x_{n,B}$ gives
$$
J_n(B)=Bx_{n,B}+\int_{x_{n,B}}^1H_n(x)\,dx.
$$
Tonelli yields
$$
\int_{x_{n,B}}^1H_n(x)\,dx
=\lambda_n\mathbb E\!\left[
(C_n^2-x_{n,B})_+
-x_{n,B}\log(C_n^2/x_{n,B})_+
\right].
$$
The last term cancels $Bx_{n,B}$, giving
$$
J_n(B)=\lambda_n\mathbb E(C_n^2-x_{n,B})_+.
\tag{7.22}
$$
Combining (7.15), (7.21), and uniform continuity of
$v\mapsto\Phi(\sqrt v)$ on the bounded signal interval proves (7.17). $\square$

For a prescribed fixed target $F_0\in(1/2,1)$, let
$v_0=[\Phi^{-1}(F_0)]^2$. Total signal $s\geq v_0$ is necessary in this diffuse limit. If $s>v_0$, choose the largest threshold $x$ retaining signal
$\lambda_n\mathbb E(C_n^2-x)_+\geq v_0$, with an explicit small positive margin for an eventual strict guarantee; its relaxed capacity is $\lambda_n\mathbb E\log(C_n^2/x)_+$. Integer rounding and finite-$n$ error must then be evaluated using (7.6) or the proved approximation bounds. At $s=v_0$, capturing all the required signal may demand more than an unspecified leading boundary constant; (7.16)–(7.17), rather than a universal guessed constant, govern that issue.

### Proposition 7.4. Poisson warm-up from an empty bank

Starting from an empty bank and running for time $T$ gives intensity
$$
\nu_T(dx)=\lambda\,
\mathbb P(x\leq C^2\leq xe^{2\kappa T})\frac{dx}{x}.
\tag{7.23}
$$
Its unlimited comparison sum satisfies
$$
\mathbb ES_T=\lambda\mu_2(1-e^{-2\kappa T}),\qquad
\operatorname{Var}S_T=\lambda\mu_4(1-e^{-4\kappa T})/2.
\tag{7.24}
$$
At (7.10), if $\kappa_nT_n\to\tau\in(0,\infty]$ and $b>b_*$, the top-$B_n$ fidelity tends to
$$
\Phi\!\left(\sqrt{s(1-e^{-2\tau})}\right).
\tag{7.25}
$$
For $b< b_*$, it still tends to $1/2$. If $\tau=0$, every capacity has limiting fidelity $1/2$.

**Proof.** Integrate the age map over $h\in[0,T]$ to obtain (7.23) and the first two moment integrals (7.24). The truncated process is a subset of the stationary process, so its maximum and every low-capacity signal are dominated by the stationary versions. For $b>b_*$, the same above-threshold counting and below-threshold omitted-signal bounds as in Theorem 7.2 apply by this domination. Equation (7.24) supplies concentration around the new mean. Proposition 3.3 proves (7.25); the zero-$\tau$ case follows from Proposition 3.2. $\square$

## 8. Transferable hypotheses, interpretation, and limits

### Proposition 8.1. An abstract weak-source interface

The renewal, pumping, and operation-noise proofs above do not require the detailed chain representation once the following source hypotheses are available:

- For each $n$, complete cycles $(D_n,C_n)$ are iid, with $D_n\geq1$, $0\leq C_n\leq1$, and the conditional phase independence in Section 1.1.
- With $d_n=\mathbb ED_n$, the ratios $\mathbb ED_n^2/d_n^2$ are bounded, $\mu_n=\mathbb EC_n^2>0$ tends to zero, and $\mu_{4,n}/\mu_n\to0$.
- On an open interval containing $2$, fixed moments have limits
$$
n^{-1}\log\mu_{p,n}\to\psi(p),
$$
where $\psi$ is differentiable at $2$ and $\psi'(2)<0$.

Under these hypotheses, Theorems 4.3, 5.2–5.4, and 6.1 hold with $b_*=-2\psi'(2)$. If in addition $\psi(2)<0$ and $\log d_n=o(n)$, the lifetime statement of Corollary 5.5 holds with $\ell_*=-\psi(2)$. The strict inequality $b_*<\ell_*$, and hence the interval in Corollary 6.5, requires an additional source property; it follows if the pressure exists on $[1,2]$, is convex there, and $\psi(2)>2\psi(1)$. The physical chain in Sections 1–2 verifies every one of these conditions.

**Proof.** The renewal perpetuity uses only iid cycles, $D\geq1$, and bounded $U$. Its critical concentration uses exactly the second duration-moment bound and $\mu_4/\mu\to0$. The threshold estimates and size-biased concentration use only fixed moments near $2$ and their first derivative. The streaming update, contraction, and moment inequalities are finite-source identities. The physical-clock formulas use stationarity of the renewal source, finite duration moments, and its independence from prior retained states. These are precisely the listed hypotheses. The subexponential duration condition translates critical lifetime into exponent $-\psi(2)$. Finally the strict inequality follows from the secant argument (2.7) when the additional pressure property holds. $\square$

For example a deterministic weak mark $C_n=e^{-\alpha n}$ has $\psi(p)=-\alpha p$, so $b_*=\ell_*=2\alpha$. It satisfies a weak-source regime but has no strict selective-versus-always-pump exponent interval. The strict separation proved for the inherited repeater source therefore uses its nontrivial quality distribution, not only the fact that its typical quality is small.

The exact and uniform Poisson statements require only the separately stated independent Poisson model. In particular Theorem 7.3 requires $\lambda_n\mu_n\to s$ and $\mu_{4,n}/\mu_n\to0$, while its strict exponent specialization additionally uses the pressure hypotheses.

### 8.2 What the comparison establishes

At a fixed useful fidelity target, the lifetime exponent is still $\ell_*$. Passive quality-based selection lowers the bank exponent relative to retaining all arrivals, but still requires a positive exponent $b_*$ at that lifetime. Intermediate pumping reduces the endpoint slot count to two. When each executed operation has a phase-attenuation error, the basic always-pump policy requires error exponent at least $\ell_*$; the quality-selective policy succeeds for every exponent above $b_*$, and no controller in the declared class succeeds below $b_*$. Thus the quality record influences both an inventory decision and an active operation decision.

This comparison makes no total-hardware claim. Both architectures share the original source chain, and one source port is included in each endpoint count. It does not optimize scheduling within the source, generation bandwidth, latency, or classical communication. The error target is fixed independently of $n$; bounds with different constants as $\epsilon\downarrow0$ are not equated.

Noisy entanglement buffering and optimization already have substantial literature. The two-memory and multi-memory models in [DIW24, IDKW26] analyze storage noise and purification decisions. [CDT22] proves a noisy-buffer service/eviction optimum in its teleportation model, and [Khatri21] formulates elementary-link decision policies. Those results preclude presenting noisy buffering, a preference for high-quality inventory, or an online two-slot protocol as a new general principle. Rank-two pumping's space/time benefit appears in [vLLMN08]; non-postselective pumping and its noisy-operation limits appear in [Campbell07, JTSL07]. The comparison here concerns a specific asymptotic weak-source family and its policy-uniform thresholds.

Recent scheduling papers [CCZ26, PTT26] include physically noisy storage and explicit operation classes; their Werner-state, scheduling, and throughput tasks should not be replaced by the present phase-Bell model. [DLP26] analyzes a restricted-control pumping transfer map; its stated scope differs from the correlated fresh-quality/waiting-time and all-branch model here. Constant-overhead scrambling-based distillation [GGLK26] supplies a broader collection of distillation resource guarantees for its own input and operation models. A constant that depends on initial input quality cannot be silently assumed uniform as the present $C_n$ tends to zero. None of these scope comparisons alone certifies originality or scientific impact.


The second-moment part of (6.12b) extends the lifetime obstruction to every controller in Section 6.1: $\mu_n/(\kappa_nd_n)\to0$ forces fidelity to $1/2$ uniformly over that class. For ideal operations, the constructive Section 5 then makes $\ell_*$ its exact minimal lifetime exponent. The same achievability holds with the operation errors in Theorem 6.1 when $\chi>b_*$. This does not determine the minimal lifetime at a fixed accuracy exponent below $b_*$; that joint tradeoff remains outside the paper.

### 8.3 Explicit unresolved boundaries

The renewal capacity boundary $b=b_*$, the operation-error boundary $\chi=b_*$, and the full joint capacity/lifetime/operation-error frontier remain open in this paper. The Poisson scalar frontier resolves its own capacity boundary implicitly; it does not transfer the Poisson variance inequality to correlated renewal epochs.

The scalar phase model is essential to the posterior and terminal testing formulas. Bit errors, arbitrary local gate channels, noisy measurements, finite communication delay, multiple retained targets, general active encodings, and source parameter changes with $n$ are not covered. The limited operation-noise result of Section 6 addresses one of these idealizations in its explicit class and does not remove the others.

Appendix A shows that the displayed mark-only streaming policies do not require an infinitely precise persistent numerical record. It counts controller numerical memory under certified input approximations, not the network's full timing-record collection bandwidth or the arithmetic work needed to obtain them. The source moment theorem and its original limitations remain intact in Appendix B.

## References for the main text

The labels in this bibliography refer to the main text and Appendix A. Appendix B retains its original bibliography and local numbering.

**[Source]** *Endpoint-memory scaling laws for swap-ASAP quantum repeater chains: Heterogeneous endpoints and robustness beyond geometric waiting times.* The complete mathematical development appears in Appendix B.

**[TL]** [*Record-limited distillation in rare phase sources: finite-experiment frontiers and fidelity staircases*](../../../repeater-timing-label-compression/paper.en.md) (2026). The specific dependencies are Theorem M1, Corollary M2, and Theorem F11. Its protected endpoint-register assumptions are not silently imported into the storage process here.

**[GCT25]** Kenneth Goodenough, Tim Coopmans, and Don Towsley. *On noise in swap ASAP repeater chains: exact analytics, distributions and tight approximations.* Quantum **9**, 1744 (2025). DOI: [10.22331/q-2025-05-15-1744](https://doi.org/10.22331/q-2025-05-15-1744). [Author manuscript](https://arxiv.org/html/2404.07146v5).

**[KSSvL23]** Lars Kamin, Evgeny Shchukin, Frank Schmidt, and Peter van Loock. *Exact rate analysis for quantum repeaters with imperfect memories and entanglement swapping as soon as possible.* Physical Review Research **5**, 023086 (2023). DOI: [10.1103/PhysRevResearch.5.023086](https://doi.org/10.1103/PhysRevResearch.5.023086). [Author manuscript](https://arxiv.org/html/2203.10318v1).

**[BDSW96]** Charles H. Bennett, David P. DiVincenzo, John A. Smolin, and William K. Wootters. *Mixed-state entanglement and quantum error correction.* Physical Review A **54**, 3824–3851 (1996). DOI: [10.1103/PhysRevA.54.3824](https://doi.org/10.1103/PhysRevA.54.3824). [Author manuscript](https://arxiv.org/html/quant-ph/9604024v2).

**[TBR16]** Marco Tomamichel, Mario Berta, and Joseph M. Renes. *Quantum coding with finite resources.* Nature Communications **7**, 11419 (2016). DOI: [10.1038/ncomms11419](https://doi.org/10.1038/ncomms11419). [Author manuscript](https://arxiv.org/pdf/1504.04617). The finite dephasing-channel comparison uses Section V.B and its binary-testing and CSS-code construction.

**[DIW24]** Bethany Davies, Álvaro G. Iñesta, and Stephanie Wehner. *Entanglement buffering with two quantum memories.* Quantum **8**, 1458 (2024). DOI: [10.22331/q-2024-09-03-1458](https://doi.org/10.22331/q-2024-09-03-1458). [Author manuscript](https://arxiv.org/html/2311.10052v3).

**[IDKW26]** Álvaro G. Iñesta, Bethany Davies, Sounak Kar, and Stephanie Wehner. *Entanglement buffering with multiple quantum memories.* npj Quantum Information **12**, 64 (2026). DOI: [10.1038/s41534-025-01161-3](https://doi.org/10.1038/s41534-025-01161-3). [Publisher record](https://www.nature.com/articles/s41534-025-01161-3).

**[CDT22]** Aparimit Chandra, Wenhan Dai, and Don Towsley. *Scheduling Quantum Teleportation with Noisy Memories.* 2022 IEEE International Conference on Quantum Computing and Engineering, pp. 437–446. DOI: [10.1109/QCE53715.2022.00065](https://doi.org/10.1109/QCE53715.2022.00065). [Author manuscript](https://arxiv.org/pdf/2205.06300).

**[Khatri21]** Sumeet Khatri. *Policies for elementary links in a quantum network.* Quantum **5**, 537 (2021). DOI: [10.22331/q-2021-09-07-537](https://doi.org/10.22331/q-2021-09-07-537). [Published text](https://quantum-journal.org/papers/q-2021-09-07-537/pdf/).

**[RPL09]** Mohsen Razavi, Marco Piani, and Norbert Lütkenhaus. *Quantum repeaters with imperfect memories: Cost and scalability.* Physical Review A **80**, 032301 (2009). DOI: [10.1103/PhysRevA.80.032301](https://doi.org/10.1103/PhysRevA.80.032301). [Author manuscript](https://arxiv.org/pdf/0810.5334).

**[vLLMN08]** Peter van Loock, Norbert Lütkenhaus, W. J. Munro, and Kae Nemoto. *Quantum repeaters using coherent-state communication.* Physical Review A **78**, 062319 (2008). DOI: [10.1103/PhysRevA.78.062319](https://doi.org/10.1103/PhysRevA.78.062319). [Author manuscript](https://arxiv.org/pdf/0806.1153). The rank-two pumping comparison is in the author's discussion of unambiguous state preparation.

**[Campbell07]** Earl T. Campbell. *Distributed quantum-information processing with minimal local resources.* Physical Review A **76**, 040302(R) (2007). DOI: [10.1103/PhysRevA.76.040302](https://doi.org/10.1103/PhysRevA.76.040302). [Author manuscript](https://arxiv.org/pdf/0704.1464). This is direct prior work on non-postselective pumping for dominant single-Pauli errors, a biased random-walk interpretation, and the accumulation of other operation errors; those mechanisms are not claimed here.

**[JTSL07]** Liang Jiang, Jacob M. Taylor, Anders S. Sørensen, and Mikhail D. Lukin. *Distributed quantum computation based on small quantum registers.* Physical Review A **76**, 062323 (2007). DOI: [10.1103/PhysRevA.76.062323](https://doi.org/10.1103/PhysRevA.76.062323). [Author-hosted full text](https://jianggroup.yale.edu/sites/default/files/physreva.76.distributed_quantum.pdf). Section VI, especially VI.E, discusses non-postselective pumping, its score process, and the need for a fuller history under operation errors. Its quantitative approximations have their stated parameter scopes.

**[CCZ26]** Siddharth Chander, Xinan Chen, and Allen Zang. *Entanglement Distillation and Swapping Scheduling in Quantum Repeaters with Noisy Memories.* arXiv:2607.24557 (2026). [Author manuscript](https://arxiv.org/pdf/2607.24557). The comparison concerns its Werner-state, finite-pair scheduling model and stated strategy set.

**[DLP26]** Daniel L. Dulog, Yu Liu, and Martin B. Plenio. *Entanglement pumping under limited control in solid-state quantum registers.* arXiv:2611.37529v1 (2026). [Author manuscript](https://arxiv.org/pdf/2611.37529). The comparison uses Sections III–V, including the stated extension boundary for memory relaxation and dephasing.

**[PTT26]** Panagiotis Promponas, Spyros Tserkis, and Leandros Tassiulas. *Online Scheduling for Entanglement Distillation: Learning When to Wait.* arXiv:2611.28373v1 (2026). [Author manuscript](https://arxiv.org/pdf/2611.28373). Its throughput bound is for the specified Werner/DEJMPS and classical-delay operation model, not all LOCC.

**[GGLK26]** Andi Gu, Lorenzo Leone, Kenneth Goodenough, and Sumeet Khatri. *Constant Overhead Entanglement Distillation via Scrambling.* Physical Review Letters **136**, 110805 (2026). DOI: [10.1103/3q4z-llv8](https://doi.org/10.1103/3q4z-llv8). [Author manuscript](https://arxiv.org/html/2502.09483v2). Its use of “passive” refers to detection/postselection and differs from the no-processing-before-readout bank definition here.

## Appendix A. Finite classical numerical memory

This appendix concerns the numerical record of the displayed always-pump and mark-only selective policies. Their gates and measurements do not depend on the signed posterior, so rounding that record does not change the physical quantum process before the final sign correction. The statements do not approximate the optimum over all discontinuous target-dependent controllers.

### A.1 Same-observation stability

Write
$$
p_z(y,c)=\frac{1+zyc}{2},\qquad
f_z(y,c)=\frac{y+zc}{1+zyc}.
$$
For the estimator define $f_z(y,1)=z$, including a branch assigned probability zero by an inaccurate prior. This convention prevents an undefined estimate when the true observation has positive probability but the approximate model assigns it zero.

For $0\leq c<1$ and $y,v\in[-1,1]$, direct subtraction gives
$$
\sum_zp_z(y,c)|f_z(y,c)-f_z(v,c)|
=|y-v|\frac{1-c^2}{1-c^2v^2}
\leq|y-v|.
\tag{A.1}
$$
For $c=1$, the defined posteriors both equal $z$, and the left side is zero. Notice that the expectation uses the true observation law, and both estimates use the same actual syndrome; this is different from the quantile coupling used for invariant-law contraction.

For two likelihood parameters $c,b$, the analogous calculation at fixed $|y|<1$ gives
$$
\sum_zp_z(y,c)|f_z(y,c)-f_z(y,b)|
=|c-b|\frac{1-y^2}{1-y^2b^2}
\leq|c-b|.
\tag{A.2}
$$
The inequality, rather than an undefined $0/0$ expression, remains valid at deterministic priors $y=\pm1$, by checking the two branches with the convention above. Moreover
$$
\operatorname{TV}(p(y,c),p(y,b))=|y||c-b|/2.
$$
To compare a changed prior and likelihood, use the triangle inequality through $f_z(y,b)$, apply (A.2), and change the expectation of the nonnegative distance $|f_z(y,b)-f_z(v,b)|\leq2$ from $p(y,c)$ to $p(y,b)$. The expectation changes by at most twice the total variation. Equation (A.1) then gives
$$
\sum_zp_z(y,c)|f_z(y,c)-f_z(v,b)|
\leq|y-v|+2|c-b|.
\tag{A.3}
$$

### A.2 Rounded updates at completion epochs

Suppose the true attenuation $A=e^{-\kappa D}$, fresh bias $c$, and operation factor $h$ are supplied or computed with absolute errors at most $\delta$, with approximations clipped to $[0,1]$. After each numerical update round the estimated bias to a grid in $[-1,1]$ of mesh at most $\delta$. Use the same actual syndromes in the physical and numerical histories. A public-mark selection policy uses the same supplied mark representation in the reference and implemented policies, as made explicit in A.4.

Initialize this completion-count protocol at an ordinary reset-cycle boundary, so its first and subsequent cycle pairs have the original iid law. Let $e_k=\mathbb E|X_k-\widehat X_k|$. Multiplication by approximate $A$ costs at most $A$ times the previous error plus $\delta$. Equation (A.3) costs at most another $2\delta$ for the fresh-bias approximation. Multiplication by approximate $h$ costs at most $\delta$, and nearest-grid rounding costs at most $\delta/2$. All omitted contraction factors are at most one. Thus
$$
e_{k+1}\leq a_1e_k+\frac92\delta,\qquad
a_1=\mathbb Ee^{-\kappa D}<1.
\tag{A.4}
$$
The next cycle is independent of the previous estimation error; duration and quality within that cycle need not be independent. Skipped arrivals have a smaller attenuation-only cost and satisfy the same bound. From exactly represented zero,
$$
\sup_ke_k\leq\frac{9\delta}{2(1-a_1)}.
\tag{A.5}
$$
If the estimated sign is wrong, the fidelity loss relative to the true sign correction is $|X|$, which is at most $|X-\widehat X|$ on that event. The expected fidelity loss is therefore at most $e_k$. For any specified $\eta>0$, it suffices to choose
$$
\delta\leq\frac{2\eta(1-a_1)}9.
\tag{A.6}
$$

### A.3 A separate bound at a fixed physical time

One must not substitute a random completion count into the unconditional recurrence (A.4). Instead condition on the entire source arrival and timing-mark stream. Under the true syndrome law, each update's conditional expected error is at most the decayed previous error plus $9\delta/2$. Iterating this bound to a deterministic time $T$, and allowing a further absolute error $\delta$ in the final age attenuation, gives
$$
\mathbb E_{\rm phase}|X(T)-\widehat X(T)|
\leq\frac92\delta\sum_{0< t_i\leq T}
e^{-\kappa(T-t_i)}+\delta.
$$
This is again an expectation bound, not a pathwise bound on numerical errors. The stationary renewal occupation identity used in Proposition 6.3 now gives
$$
\mathbb E|X(T)-\widehat X(T)|
\leq\frac{9\delta}{2\kappa d}(1-e^{-\kappa T})+\delta.
\tag{A.7}
$$
Thus $\delta$ of order $\eta\kappa d$, with a suitable fixed small constant, gives fidelity loss at most $\eta$, uniformly in deterministic physical readout time. The same initialization, source stationarity convention, and charged physical warm-up as in the main text are used.

A grid state needs at most $\lceil\log_2(2/\delta+2)\rceil$ bits. At the critical lifetime,
$$
1-a_1\sim\kappa d\sim\mu/(2s),\qquad
\log_2(1/\delta)
=\frac{\ell_*}{\log2}\,n+
O(\log n+\log(1/\eta)).
\tag{A.8}
$$
A constant number of such registers therefore requires $O(n+\log(1/\eta))$ persistent classical numerical bits in addition to the two quantum slots. No entire syndrome list must persist. This counts numerical memory assuming certified input approximations, not the cost of collecting full source histories, evaluating elementary functions, or computing those approximations.

### A.4 A robust threshold from rounded marks

For Theorem 6.1 choose
$$
b_*<\beta<\min(\chi,\ell_*),
$$
possible because $b_*<\ell_*$ and $\chi>b_*$, and put $u_n=e^{-\beta n}$. Accept when the supplied approximation $\widehat c$ satisfies $\widehat c^2>2u_n$. If $|\widehat c-c|\leq\delta_n$ with $\delta_n=O(\mu_n)$, then $\delta_n/\sqrt{u_n}\to0$. For sufficiently large $n$, acceptance implies $U_n>u_n$, while every $U_n>3u_n$ is accepted.

The acceptance probability is therefore at most $\mu_n/u_n$, and its accepted $U_n$-mass divided by $\mu_n$ tends to one by (6.14). Consequently (6.18)–(6.22) hold for this explicitly implemented mark-only policy. The sharp strict-region operation-accuracy theorem survives finite classical precision. The classical error $\delta_n$ and physical operation error $\epsilon_n$ are separate resources.








## Appendix B. Complete mathematical development of the source model

This appendix retains every source proposition, proof, operational qualification, and reference. Its original section numbers and equation labels are local to Appendix B and do not refer to Sections 1–8 of the main text. Editorial history and nonacademic process metadata have been omitted; the mathematical statements and arguments are unchanged.

# Endpoint-memory scaling laws for swap-ASAP quantum repeater chains

## Heterogeneous endpoints and robustness beyond geometric waiting times

Source manuscript dated 28 November 2026.

## Abstract

We study the average coherence delivered by a swap-ASAP quantum repeater chain when its endpoint qubits must remain stored until the complete chain is ready. Link completion times are independent and identically distributed, with any strictly positive probability mass function bounded above and below by constant multiples of a geometric sequence. Internal memories have a common coherence attenuation factor, while the two endpoint memories may differ. An exact expansion over the maximum completion time reduces the observable to finite compressions of a compact positive transfer operator. For an arbitrary strictly positive probability mass function, we prove uniform leading-eigenvector bounds and a matching two-sided estimate for the leading-eigenvalue compression error. These imply a universal endpoint scaling law: the exponential factor depends on the complete waiting-time distribution, whereas the algebraic exponent depends only on its exponential tail and the memory parameters. Each endpoint contributes its own threshold and, exactly at threshold, one logarithmic factor. The equal-endpoint result is recovered as a special case, including its squared logarithm. Uniform two-sided bounds also cover endpoint parameters approaching a threshold in a window of order $1/\log n$. We provide an exact finite-cutoff identity and a probability-tail error certificate. Under explicit additional ideal downstream distillation resources, a second-moment law gives the exact tagged-state yield asymptotically and shifts each endpoint threshold. Retaining timing records gives a strictly better exponential yield rate than discarding every correlated record. The results concern a fixed repeater protocol and its coherence statistic, not an optimization over protocols or a communication-capacity bound.

## 1. Established model and the proposed contribution

The endpoint-storage functional analyzed here is an established model. Goodenough, Coopmans, and Towsley [GCT25, Section 3.1] explicitly display the factor involving the maximum link completion time before omitting endpoint noise from their all-length analytics. Their work already solves the endpoint-free generating-function problem. Kamin, Shchukin, Schmidt, and van Loock [KSSvL23] include stored endpoints in selected short-chain calculations.

The contribution proposed here is a sharp long-chain endpoint scaling law, its extension to unequal endpoints and nongeometric waiting laws with the same exponential tail, and a transferable spectral estimate that proves it. No claim is made that the physical waiting-time functional, the endpoint-free transfer-matrix method, or the general problem of imperfect repeater memories is new. The novelty assessment remains bounded.

### 1.1 Operational assumptions

There are $n\geq2$ elementary links along a path. They start in parallel and complete independently at times $X_1,\ldots,X_n\in\mathbb N_0$, with common probability mass function

$$
\Pr(X_i=j)=\pi_j,\qquad
\pi_j>0,\qquad
\sum_{j=0}^{\infty}\pi_j=1.
$$

The distribution is fixed as $n$ varies. Geometric waiting times are an important special case, but the extended theorem does not assume memorylessness.

Swaps are deterministic and instantaneous. A node swaps when its adjacent resources are available; additional classical signalling delays are excluded. There is no cutoff, purification, error correction, multiplexing, or policy adaptation in the main asymptotic result.

Internal stored qubits undergo independent Markovian phase damping with a single-qubit coherence factor $a\in(0,1)$ per storage round. Left and right endpoint qubits have factors $b_L,b_R\in(0,1]$. The endpoints remain stored until the chain is complete. State generation and local operations are otherwise ideal. These stipulations define the model; they are not claims that all hardware behaves this way.

Set

$$
M_n=\max_{1\leq i\leq n}X_i,\qquad
V_n=\sum_{i=1}^{n-1}|X_i-X_{i+1}|.
$$

At internal node $i$, the earlier resource waits $|X_i-X_{i+1}|$ rounds. The endpoint storage times are $M_n-X_1$ and $M_n-X_n$. The conditional attenuation and its mean are

$$
C_n=a^{V_n}b_L^{M_n-X_1}b_R^{M_n-X_n},
\qquad
G_n(\pi,a,b_L,b_R)=\mathbb E[C_n].
\tag{1.1}
$$

This observable satisfies $0< C_n\leq1$. For ideal Bell pairs subject to the specified independent phase noise, followed by deterministic swaps and Pauli-frame correction, the averaged output fidelity is $(1+G_n)/2$. The fidelity statement is specific to this phase-noise model; the theorem does not identify a general quantum capacity.

A common deterministic shift of all completion times leaves (1.1) unchanged. Thus geometric times supported on positive integers and their zero-based versions give the same observable.

### 1.2 Two levels of waiting-time assumptions

The spectral results in Sections 4–5 require only the strictly positive probability mass function stated above. For the scaling theorem, assume additionally that there exist constants $0< c_-\leq c_+<\infty$ and $q\in(0,1)$ such that

$$
c_-q^j\leq\pi_j\leq c_+q^j
\qquad(j\geq0).
\tag{1.2}
$$

The constants and the distribution are fixed. This includes geometric waiting times $\pi_j=(1-q)q^j$, and also nongeometric laws. For example, for $|\varepsilon|<1$,

$$
\pi_j=\frac{q^j(1+\varepsilon(-1)^j)}
{(1-q)^{-1}+\varepsilon(1+q)^{-1}}
\tag{1.3}
$$

is strictly positive, normalized, and satisfies (1.2). Its hazard is generally not constant. The theorem therefore has content beyond changing a parameter in a geometric distribution.

## 2. Main theorem

Define the operator $T=T(\pi,a)$ on $\ell^2(\mathbb N_0)$ by

$$
T_{ij}=\sqrt{\pi_i\pi_j}\,a^{|i-j|}.
\tag{2.1}
$$

Let $\lambda=\lambda(\pi,a)$ be its largest eigenvalue. Section 4 proves that it is simple and that $0<\lambda<1$.

Under (1.2), set

$$
R=qa^2,\qquad t=qa.
$$

For endpoint factors with $h=b_Lb_R<1$, define

$$
W=\max(b_L,t)\max(b_R,t),\qquad
\gamma=\frac{\log W}{\log R},\qquad
k=\mathbf 1_{\{b_L=t\}}+\mathbf 1_{\{b_R=t\}}.
\tag{2.2}
$$

Because at least one endpoint factor is less than one, $0< W<1$, so $\gamma>0$.

### Theorem 2.1 — Endpoint law under an exponential waiting-time envelope

Under (1.1)–(1.2), for every fixed $a\in(0,1)$ and $b_L,b_R\in(0,1]$ with $b_Lb_R<1$,

$$
G_n(\pi,a,b_L,b_R)
=\Theta\!\left(
\lambda(\pi,a)^{n-1}n^{-\gamma}(\log n)^k
\right).
\tag{2.3}
$$

All comparison constants may depend on the fixed distribution and parameters. No uniformity is claimed when parameters approach the boundary of their ranges or a threshold in (2.2).

Consequently,

$$
\lim_{n\to\infty}G_n(\pi,a,b_L,b_R)^{1/n}
=\lambda(\pi,a).
\tag{2.4}
$$

The full waiting-time distribution affects $\lambda$. Among distributions satisfying (1.2) with the same $q$, the algebraic exponent and the logarithmic power in (2.2) are unchanged.

Each endpoint contributes separately to the prefactor. For reference, the nine regimes can be recorded by the pair $(W,k)$:

| Left endpoint | $b_R>t$ | $b_R=t$ | $b_R< t$ |
|---|---|---|---|
| $b_L>t$ | $(b_Lb_R,0)$ | $(b_Lt,1)$ | $(b_Lt,0)$ |
| $b_L=t$ | $(tb_R,1)$ | $(t^2,2)$ | $(t^2,1)$ |
| $b_L< t$ | $(tb_R,0)$ | $(t^2,1)$ | $(t^2,0)$ |

The table describes the asymptotic of a coherence moment. It does not identify a thermodynamic phase transition or an operating-capacity threshold.

### Corollary 2.2 — Symmetric geometric case

Let $\pi_j=(1-q)q^j$ and $b_L=b_R=b\in(0,1)$. Set

$$
\gamma(b)=\frac{\log(b^2)}{\log(qa^2)},\qquad
\gamma_c=\frac{\log((qa)^2)}{\log(qa^2)}.
$$

Then

$$
G_n=
\begin{cases}
\Theta\!\left(\lambda^{n-1}n^{-\gamma(b)}\right),&b>qa,\\[2pt]
\Theta\!\left(\lambda^{n-1}n^{-\gamma_c}(\log n)^2\right),&b=qa,\\[2pt]
\Theta\!\left(\lambda^{n-1}n^{-\gamma_c}\right),&b< qa.
\end{cases}
\tag{2.5}
$$

For identical internal and endpoint attenuation, $b=a$, the first regime always applies and

$$
\frac{\log(a^2)}{\log(qa^2)}\in(0,1).
$$

The saturated exponent satisfies

$$
\gamma_c
=1+\frac{\log q}{\log(qa^2)}
\in(1,2).
$$

## 3. Exact representation and finite-cutoff certificate

For $m\geq0$, let $T_m$ be the principal compression of $T$ to indices $0,\ldots,m$. For $s\in\{L,R\}$ define

$$
u_{s,m}(i)=\sqrt{\pi_i}\,b_s^{-i},
\qquad
Z_m^{(n)}=u_{L,m}^{\mathsf T}T_m^{n-1}u_{R,m}.
\tag{3.1}
$$

### Lemma 3.1 — Expansion over the maximum

If $h=b_Lb_R<1$, then for every $n\geq1$,

$$
G_n=(1-h)\sum_{m=0}^{\infty}h^m Z_m^{(n)}.
\tag{3.2}
$$

For $n=1$, (1.1) has $C_1=1$, so $G_1=1$.

#### Proof

For every nonnegative integer $M$,

$$
h^M=(1-h)\sum_{m=M}^{\infty}h^m.
$$

Since all summands are nonnegative, monotone convergence permits interchanging sums after substituting this identity into (1.1). For a fixed $m$, summation is over all paths $0\leq X_i\leq m$. The matrix product expands to

$$
u_{L,m}(X_1)
\left(\prod_{i=1}^{n-1}T_{X_iX_{i+1}}\right)
u_{R,m}(X_n)
=
\left(\prod_{i=1}^{n}\pi_{X_i}\right)
a^{V_n}b_L^{-X_1}b_R^{-X_n}.
$$

Multiplication by $h^{M_n}$ restores (1.1), giving (3.2). For $n=1$, the same identity reduces to

$$
(1-h)\sum_{m\geq0}h^m\sum_{i\leq m}\pi_i h^{-i}
=\sum_{i\geq0}\pi_i=1.
$$

$\square$

### Proposition 3.2 — Exact finite maximum and certified error

For an integer $K\geq0$, let

$$
G_{n;\leq K}=\mathbb E[C_n\mathbf 1_{\{M_n\leq K\}}],
\qquad
F_\pi(K)=\sum_{i=0}^{K}\pi_i.
$$

Then

$$
G_{n;\leq K}
=(1-h)\sum_{m=0}^{K-1}h^m Z_m^{(n)}
+h^K Z_K^{(n)},
\tag{3.3}
$$

where the first sum is empty for $K=0$. Moreover,

$$
0\leq G_n-G_{n;\leq K}
\leq1-F_\pi(K)^n
\leq n\bigl(1-F_\pi(K)\bigr).
\tag{3.4}
$$

In the geometric case, the first upper bound is $1-(1-q^{K+1})^n$. Under (1.2), the last upper bound is at most $nc_+q^{K+1}/(1-q)$.

#### Proof

For $0\leq M\leq K$,

$$
h^M=(1-h)\sum_{m=M}^{K-1}h^m+h^K.
$$

Expand as in Lemma 3.1, now over the finite set $M_n\leq K$, to get (3.3). Since $0< C_n\leq1$, the omitted expectation is bounded by $\Pr(M_n>K)=1-F_\pi(K)^n$. The union bound gives the last inequality. The stated tail bounds follow by summing a geometric sequence. $\square$

For exact rational computation, square roots can be avoided. Define

$$
Q_m(i,j)=\pi_j a^{|i-j|},\qquad
\ell_m(i)=\pi_i b_L^{-i},\qquad
r_m(i)=b_R^{-i}.
$$

Diagonal similarity gives

$$
Z_m^{(n)}=\ell_m^{\mathsf T}Q_m^{n-1}r_m.
\tag{3.5}
$$

Thus rational inputs give a rational value for (3.3); a rigorous tail estimate from (3.4) turns it into a finite-sum interval certificate. This is an exact identity, not a claim that floating-point eigenvalues certify the theorem.

## 4. A general positive-operator eigenvector bound

The remainder of this section does **not** require the exponential envelope (1.2). Any strictly positive probability mass function is allowed.

### Lemma 4.1 — Spectral structure

$T$ is positive semidefinite and trace class, with trace one. It has a simple largest eigenvalue $\lambda\in(0,1)$ and a normalized eigenvector $v$ with all coordinates positive. Let $\mu<\lambda$ bound the rest of its spectrum. The finite principal matrices have normalized positive leading eigenvectors $v^{(m)}$ and eigenvalues satisfying

$$
\pi_0\leq\lambda_m\leq\lambda<1,\qquad
\lambda_m\uparrow\lambda,\qquad
v^{(m)}\longrightarrow v\quad\hbox{in }\ell^2,
\tag{4.1}
$$

where finite vectors are extended by zero.

#### Proof

Let $(e_i)_{i\geq0}$ be the standard orthonormal basis. Set

$$
g_0=e_0,\qquad
g_i=a^i e_0+\sqrt{1-a^2}\sum_{r=1}^{i}a^{i-r}e_r.
$$

A geometric sum gives $\langle g_i,g_j\rangle=a^{|i-j|}$ and $\|g_i\|=1$. Thus $T$ is the Gram operator of the vectors $\sqrt{\pi_i}g_i$. Their squared norms sum to one, so the synthesis operator is Hilbert–Schmidt and its Gram operator is positive and trace class, with trace one.

Every entry of $T$ is positive. The compact self-adjoint variational principle gives a maximizing eigenvector at $\lambda\geq T_{00}=\pi_0>0$. Taking absolute values of its coordinates cannot reduce the quadratic form. If a real vector has coordinates of both signs, this change strictly increases the form, because all entries of $T$ are positive. A nonnegative leading eigenvector has every coordinate positive by its eigenvalue equation. Were the top eigenspace multidimensional, it would contain orthogonal eigenvectors, contradicting this sign property. The largest eigenvalue is therefore simple.

Since $\pi_0,\pi_1>0$ and $a<1$, the vectors $\sqrt{\pi_0}g_0$ and $\sqrt{\pi_1}g_1$ are linearly independent. A trace-one positive operator of rank at least two has $\lambda<1$. Compactness and simplicity give a strict gap to the remaining eigenvalues, all of which are nonnegative.

The variational principle yields monotone convergence of the finite leading eigenvalues, using density of finitely supported vectors. Compactness also gives $P_mTP_m\to T$ in operator norm. Consequently

$$
\|Tv^{(m)}-\lambda v^{(m)}\|\to0.
$$

The spectral gap forces the component perpendicular to $v$ to vanish. Positivity selects the positive sign for the remaining component, proving convergence. $\square$

### Lemma 4.2 — Uniform localization for arbitrary positive $\pi$

There exist $c_v,C_v>0$, depending only on $\pi,a$, such that

$$
c_v\sqrt{\pi_i}a^i
\leq v_i^{(m)}
\leq C_v\sqrt{\pi_i}a^i
\qquad(0\leq i\leq m,\ m\geq0).
\tag{4.2}
$$

The same bounds hold for the infinite leading eigenvector $v$.

#### Proof

Write

$$
v_i^{(m)}=\sqrt{\pi_i}a^i w_i^{(m)}.
$$

Suppressing the superscript, the eigenvalue equation becomes

$$
\lambda_m w_i
=\sum_{j=0}^{i}\pi_jw_j
+\sum_{j=i+1}^{m}\pi_j a^{2(j-i)}w_j.
\tag{4.3}
$$

Subtracting adjacent equations gives

$$
\lambda_m(w_{i+1}-w_i)
=(1-a^2)\sum_{j=i+1}^{m}
\pi_j a^{2(j-i-1)}w_j
\geq0.
\tag{4.4}
$$

Thus $w_i$ is nondecreasing. Comparing (4.3) with its zeroth equation multiplied by $a^{-2i}$ also gives

$$
w_i\leq a^{-2i}w_0.
\tag{4.5}
$$

The comparison is coefficientwise: for $j\leq i$, the multiplied zeroth coefficient $a^{2(j-i)}$ is at least one; for $j>i$ the coefficients agree.

Choose a fixed $K\geq1$ such that

$$
Q_K:=\sum_{j\geq K}\pi_j<\pi_0/2,
\qquad
H_K:=\sum_{j=0}^{K-1}\pi_j a^{-2j}<\infty.
$$

For $m\geq K$, use (4.3) at the last coordinate, (4.5) on the head, and monotonicity on the tail:

$$
\lambda_m w_m
=\sum_{j=0}^{m}\pi_jw_j
\leq H_Kw_0+Q_Kw_m.
$$

Since $\lambda_m\geq\pi_0$, this implies $w_m\leq2H_Kw_0/\pi_0$. For $m< K$, (4.5) yields $w_m\leq a^{-2(K-1)}w_0$. Hence a constant $C\geq1$, independent of $m$, satisfies

$$
w_0\leq w_i\leq Cw_0\qquad(0\leq i\leq m).
$$

Normalization gives

$$
1=\sum_{i=0}^{m}\pi_i a^{2i}w_i^2\leq C^2w_0^2,
\qquad
1\geq\pi_0w_0^2.
$$

Therefore $1/C\leq w_0\leq1/\sqrt{\pi_0}$. Taking $c_v=1/C$ and $C_v=C/\sqrt{\pi_0}$ proves (4.2). Passing to each coordinate in Lemma 4.1 proves the infinite-vector bounds. $\square$

## 5. A general two-sided compression-error estimate

For arbitrary strictly positive $\pi$, define

$$
S_m=\sum_{j>m}\pi_j a^{2j}.
$$

### Lemma 5.1 — Leading-eigenvalue error is comparable to a weighted tail

There are constants $d_-,d_+>0$, depending on $\pi,a$ and independent of $m$, such that

$$
d_-S_m\leq\lambda-\lambda_m\leq d_+S_m
\qquad(m\geq0).
\tag{5.1}
$$

#### Upper bound

Let $x=P_mv$ and $y=(I-P_m)v$. From the eigenvalue equation,

$$
\lambda\|x\|^2
=\langle x,T_mx\rangle+\langle x,Ty\rangle.
$$

The variational characterization of $\lambda_m$ gives

$$
\lambda-\lambda_m
\leq\frac{\langle x,Ty\rangle}{\|x\|^2}.
\tag{5.2}
$$

Writing $v_i=\sqrt{\pi_i}a^i w_i$, the cross-block kernel factors:

$$
\langle x,Ty\rangle
=
\left(\sum_{i\leq m}\pi_iw_i\right)
\left(\sum_{j>m}\pi_j a^{2j}w_j\right).
$$

By Lemma 4.2, the first factor is bounded and the second is at most a constant times $S_m$. The denominator in (5.2) is at least $v_0^2\geq c_v^2\pi_0>0$. This proves the upper bound.

#### Lower bound

Extend $v^{(m)}$ by zero and define a unit vector supported in the tail:

$$
z_j=
\begin{cases}
0,&j\leq m,\\
\sqrt{\pi_j}a^j/\sqrt{S_m},&j>m.
\end{cases}
$$

Let $B=\langle v^{(m)},Tz\rangle$ and $d=\langle z,Tz\rangle$. Kernel factorization gives

$$
B=\sqrt{S_m}\sum_{i\leq m}\pi_iw_i^{(m)}
\geq c_v\pi_0\sqrt{S_m}.
$$

Also $0< B\leq\|T\|\leq1$ and $d\geq0$. The two trial-vector components have disjoint supports, so the Rayleigh quotient of $v^{(m)}+Bz$ yields

$$
\begin{aligned}
\lambda-\lambda_m
&\geq
\frac{\lambda_m+2B^2+B^2d}{1+B^2}-\lambda_m\\
&=\frac{B^2(2+d-\lambda_m)}{1+B^2}\\
&\geq \frac{B^2}{2}\\
&\geq\frac{c_v^2\pi_0^2}{2}S_m.
\end{aligned}
$$

This proves the lower bound and the lemma. $\square$

Under the exponential envelope (1.2),

$$
\frac{c_-R^{m+1}}{1-R}
\leq S_m\leq
\frac{c_+R^{m+1}}{1-R}.
$$

Consequently,

$$
\lambda-\lambda_m=\Theta(R^{m+1}),
\tag{5.3}
$$

uniformly in $m$. The weighted-tail form (5.1) is the general spectral result; the geometric exponent in (5.3) uses the additional tail assumption.

## 6. Unequal endpoints: leading overlaps and signed spectral remainder

Assume (1.2) for the rest of the main proof. For $s\in\{L,R\}$, set

$$
A_{s,m}=\langle u_{s,m},v^{(m)}\rangle,\qquad
r_s=\frac{qa}{b_s}.
$$

Lemma 4.2 and (1.2) give

$$
A_{s,m}
=\sum_{i=0}^{m}\pi_i(a/b_s)^i w_i^{(m)}
\asymp \sum_{i=0}^{m}r_s^i.
\tag{6.1}
$$

Here and below, $f_m\asymp g_m$ means two-sided bounds by positive constants independent of $m$.

### Lemma 6.1 — A summable bound on all nonleading modes

For $n\geq2$,

$$
G_n=
(1-h)\sum_{m\geq0}
h^m A_{L,m}A_{R,m}\lambda_m^{n-1}
+\mathcal E_n,
\qquad
|\mathcal E_n|\leq B_0\mu^{n-1},
\tag{6.2}
$$

where $B_0<\infty$ depends on the fixed parameters.

#### Proof

By the min–max principle, the second eigenvalue of $T_m$ is at most $\mu$. Thus

$$
T_m^{n-1}
=\lambda_m^{n-1}v^{(m)}(v^{(m)})^{\mathsf T}+E_m^{(n)},
\qquad
\|E_m^{(n)}\|\leq\mu^{n-1}.
$$

For unequal endpoint vectors, the scalar bilinear remainder need not have a known sign. Its absolute value is bounded by

$$
\left|
u_{L,m}^{\mathsf T}E_m^{(n)}u_{R,m}
\right|
\leq \mu^{n-1}\|u_{L,m}\|\,\|u_{R,m}\|.
\tag{6.3}
$$

It remains to prove that the weighted norms are summable. From (1.2),

$$
\|u_{s,m}\|^2
\leq c_+\sum_{i=0}^{m}(q/b_s^2)^i
\leq c_+(m+1)\max(1,q/b_s^2)^m.
$$

Therefore

$$
h^m\|u_{L,m}\|\,\|u_{R,m}\|
\leq c_+(m+1)d^m,
\qquad
d=\max(b_L,\sqrt q)\max(b_R,\sqrt q).
$$

Because $b_L,b_R\leq1$ and at least one is strictly less than one, $d<1$. Hence

$$
B_0:=(1-h)\sum_{m\geq0}
h^m\|u_{L,m}\|\,\|u_{R,m}\|
\leq\frac{c_+(1-h)}{(1-d)^2}<\infty.
$$

Sum (6.3) in Lemma 3.1 to obtain (6.2). $\square$

For equal endpoints, the remainder is nonnegative and the weighted norm sum is exactly one, recovering the corresponding stronger symmetric-endpoint bound. For unequal endpoints, using the absolute-value bound above is necessary.

### Lemma 6.2 — Exponential comparison for the finite leading eigenvalues

There are constants $c,C>0$ such that for every $m\geq0$ and $n\geq2$,

$$
e^{-CnR^m}
\leq
\left(\frac{\lambda_m}{\lambda}\right)^{n-1}
\leq
e^{-cnR^m}.
\tag{6.4}
$$

#### Proof

Let $\delta_m=\lambda-\lambda_m$. Equations (5.1)–(5.3) bound $\delta_m$ above and below by positive constants times $R^{m+1}$. Moreover $\lambda_m\geq\pi_0>0$. Using

$$
-\frac{x}{1-x}\leq\log(1-x)\leq-x
\qquad(0\leq x<1)
$$

with $x=\delta_m/\lambda$ gives

$$
-\frac{\delta_m}{\pi_0}
\leq
\log(\lambda_m/\lambda)
\leq
-\frac{\delta_m}{\lambda}.
$$

Multiply by $n-1$ and absorb the fixed factor $R$ and the ratio $(n-1)/n$ into constants. $\square$

## 7. The discrete Laplace sum

### Lemma 7.1

Fix $0< R,w<1$, $c>0$, and an integer $j\geq0$. Then

$$
\sum_{m=0}^{\infty}
w^m(m+1)^j e^{-cNR^m}
=\Theta\!\left(
N^{-\beta}(\log N)^j
\right),
\qquad
\beta=\frac{\log w}{\log R},
\tag{7.1}
$$

as $N\to\infty$.

#### Proof

Take

$$
L=\left\lfloor\frac{\log N}{\log(1/R)}\right\rfloor.
$$

Then $1\leq NR^L<1/R$, $w^L\asymp N^{-\beta}$, and $L+1\asymp\log N$. The single term $m=L$ gives the lower bound, since its exponential factor is at least $e^{-c/R}$.

For $m=L+r\geq L$, ignore the exponential factor and use

$$
L+r+1\leq(L+1)(r+1).
$$

This tail is at most

$$
w^L(L+1)^j\sum_{r\geq0}w^r(r+1)^j,
$$

a finite constant times $w^L(L+1)^j$. For $m=L-r< L$, use $NR^{L-r}\geq R^{-r}$ and $m+1\leq L+1$. The prefix is at most

$$
w^L(L+1)^j\sum_{r\geq1}w^{-r}e^{-cR^{-r}}.
$$

The series converges because the negative exponential has an exponentially increasing argument. Combining the bounds proves the lemma. $\square$

## 8. Proof of the main theorem

By Lemmas 6.1–6.2, the positive leading term in (6.2) is bounded above and below by constants times

$$
\lambda^{n-1}
\sum_{m\geq0}
h^m
\left(\sum_{i=0}^{m}r_L^i\right)
\left(\sum_{i=0}^{m}r_R^i\right)
e^{-cnR^m},
\tag{8.1}
$$

with possibly different positive constants $c$ in the two bounds.

For either endpoint $s$,

$$
\sum_{i=0}^{m}r_s^i\asymp
\begin{cases}
1,&b_s>qa,\\
m+1,&b_s=qa,\\
r_s^m,&b_s< qa.
\end{cases}
$$

Therefore the non-exponential weight in (8.1) satisfies

$$
h^m
\left(\sum_{i=0}^{m}r_L^i\right)
\left(\sum_{i=0}^{m}r_R^i\right)
\asymp W^m(m+1)^k,
\tag{8.2}
$$

with precisely $W,k$ from (2.2). Lemma 7.1 gives

$$
(1-h)\sum_{m\geq0}
h^m A_{L,m}A_{R,m}\lambda_m^{n-1}
=\Theta\!\left(
\lambda^{n-1}n^{-\gamma}(\log n)^k
\right).
$$

The absolute remainder from Lemma 6.1 is bounded by $B_0\mu^{n-1}$. Since $\mu<\lambda$, this is smaller than any fixed positive multiple of the displayed leading scale for sufficiently large $n$. Subtracting it therefore preserves the positive lower bound, and adding it preserves the upper bound. This proves (2.3). Taking $n$-th roots proves (2.4). Substituting identical endpoints and the geometric distribution gives Corollary 2.2 and its exponent ranges. $\square$

### 8.1 Uniform bounds through a shrinking endpoint crossover

The constants in Theorem 2.1 need not remain bounded as one uses its separate regime formulas near a threshold. A finite-sum expression avoids that issue.

For $r>0$, define

$$
\mathcal S_\ell(r)=\sum_{i=0}^{\ell}r^i,
\qquad
L_n=\left\lfloor\frac{\log n}{\log(1/R)}\right\rfloor.
$$

### Theorem 8.1 — Uniform endpoint comparison on a compact parameter range

Fix $\pi,a$ satisfying the preceding hypotheses and any compact interval

$$
[\beta_-,\beta_+]\subset(0,1).
$$

There exist constants $0< c< C<\infty$ and $n_0$, independent of $b_L,b_R,n$, such that for every $b_L,b_R\in[\beta_-,\beta_+]$ and $n\geq n_0$,

$$
\begin{aligned}
c\,\lambda^{n-1}h^{L_n}
\mathcal S_{L_n}(qa/b_L)\mathcal S_{L_n}(qa/b_R)
&\leq G_n\\
&\leq
C\,\lambda^{n-1}h^{L_n}
\mathcal S_{L_n}(qa/b_L)\mathcal S_{L_n}(qa/b_R).
\end{aligned}
\tag{8.3}
$$

Thus the endpoint parameters may depend on $n$ within the fixed compact interval.

#### Proof

The constants in the eigenvector, compression-gap, and overlap bounds are independent of $b_L,b_R$. On the compact range, $1-h$ is bounded above and below by positive constants. Put $L=L_n$ and

$$
B_L=h^L\mathcal S_L(r_L)\mathcal S_L(r_R).
$$

The summand $m=L$ in the positive leading sum gives a uniform lower bound proportional to $\lambda^{n-1}B_L$, since $1\leq nR^L<1/R$.

For the upper bound, consider $m=L+j\geq L$. For every $r>0$,

$$
\mathcal S_{L+j}(r)
\leq\mathcal S_L(r)\mathcal S_j(r)
\leq (j+1)\max(1,r)^j\mathcal S_L(r).
$$

The first inequality follows because every power from $0$ through $L+j$ occurs at least once in the product of the two finite sums. Consequently the ratio of the non-exponential weight at $L+j$ to $B_L$ is at most

$$
(j+1)^2
\left[\max(b_L,qa)\max(b_R,qa)\right]^j
\leq (j+1)^2 \rho_+^j,
$$

where $\rho_+=\max(\beta_+,qa)^2<1$. Summing gives a uniform finite bound for the upper tail.

For $m=L-j< L$, both finite sums decrease, while $h^{-j}\leq\beta_-^{-2j}$. The exponential comparison in Lemma 6.2 therefore bounds this part by a constant times

$$
\lambda^{n-1}B_L
\sum_{j\geq1}\beta_-^{-2j}e^{-cR^{-j}},
$$

which converges independently of the endpoint parameters. This proves the desired comparison for the leading term.

The remainder constant in Lemma 6.1 is uniform on the compact interval, since

$$
d\leq\max(\beta_+,\sqrt q)^2<1.
$$

Finally, $\mathcal S_L(r_s)\geq1$ and

$$
B_L\geq \beta_-^{2L}
\geq n^{-\log(\beta_-^2)/\log R}.
$$

Thus the leading lower bound is at least $\lambda^{n-1}$ times a fixed power of $n^{-1}$. The uniformly bounded remainder $O(\mu^{n-1})$ can be absorbed for one $n_0$ valid throughout the compact parameter range. This proves (8.3). $\square$

### Corollary 8.2 — Size of the crossover window

Let

$$
\theta_s=\log(qa/b_s),\qquad
\xi_s=(L_n+1)\theta_s.
$$

For bounded $\xi_s$, uniformly in that bounded range,

$$
\mathcal S_{L_n}(e^{\theta_s})
=(L_n+1)\,\Phi(\xi_s)\left(1+O((L_n+1)^{-1})\right),
\qquad
\Phi(x)=
\begin{cases}
(e^x-1)/x,&x\ne0,\\
1,&x=0.
\end{cases}
\tag{8.4}
$$

This follows directly from the exact finite geometric sum and the uniform expansion of $e^{x/(L_n+1)}-1$ on bounded $x$. In conjunction with Theorem 8.1, it gives uniform two-sided bounds when

$$
|\log(b_s/(qa))|=O(1/\log n).
$$

Formula (8.4) is an exact asymptotic for the finite geometric sum used in the comparison, not an assertion that $G_n$ has a single limiting crossover prefactor. The uncertainty allowed by the two-sided comparison in (8.3) remains.

## 9. Boundary cases and what the theorem does not say

### 9.1 Both endpoints perfect

For $b_L=b_R=1$, the series (3.2) should be replaced by the direct formula

$$
G_n(\pi,a,1,1)=\langle s,T^{n-1}s\rangle,
\qquad s_i=\sqrt{\pi_i}.
$$

With $\alpha=\langle s,v\rangle>0$, the spectral theorem gives

$$
G_n(\pi,a,1,1)
=\alpha^2\lambda^{n-1}+O(\mu^{n-1}).
\tag{9.1}
$$

This endpoint-free spectral behavior is a consistency check with the prior endpoint-free problem, not an additional novelty claim. One perfect endpoint and one imperfect endpoint are already covered by Theorem 2.1.

### 9.2 A single link

For $n=1$, the exponent $V_1$ is zero and both endpoint storage times in this model are zero. Thus $G_1=1$. This finite case does not belong to a large-$n$ scaling statement, but the exact representation and finite-cutoff identity remain valid.

### 9.3 Fixed link parameters

The theorem sends $n$ to infinity while $\pi,a,b_L,b_R$ remain fixed. It applies, for example, when identical elementary-link geometry and time units are retained as a chain is extended. It does not directly describe adding repeaters while holding the total physical distance fixed: in that scenario the link completion distribution and possibly the time-unit noise parameters change with $n$. The proof does not supply uniform estimates for that moving-parameter limit.

### 9.4 Observable and model limitations

The result gives a sharp order for an average coherence observable in a specified protocol. It does not prove that the protocol is optimal, that entanglement quality stays bounded away from zero, or that it achieves a capacity bound. In fact, $\lambda<1$ implies exponential decay of $G_n$ for the fixed model.

Independent timing and independent phase damping are essential assumptions here. Classical heralding delays, correlated readiness, probabilistic swaps, and other memory channels need new analysis. A cutoff is used in Proposition 3.2 only to certify a finite numerical sum; it is not analyzed as an active discard-and-restart protocol.

The theorem establishes $\Theta$ bounds, including the exact logarithmic power, and Theorem 8.1 makes a finite-sum comparison uniform over compact endpoint ranges. Neither establishes convergence of $G_n$ to a single normalized constant. Possible lattice oscillations in that constant are not proved or claimed.

## 10. An ideal distillation interpretation and a shifted endpoint threshold

This section adds a post-processing resource model. After a generation cycle, the output pair is transferred without error to noiseless local storage banks. Arbitrarily many independent cycles can be stored; local multiqubit operations and the required classical communication are ideal. Their duration, storage cost, and gate cost are not charged to generation. For each fixed $n$, the number of independent output pairs tends to infinity before the limit $n\to\infty$ is considered. No finite-block or finite-memory resource bound is established.

These assumptions permit an exact state-distillation interpretation. They are additional resources: the finite noisy memories used during generation do not themselves supply such a distillation bank. The result below is not a hardware-throughput or network-capacity guarantee.

### Proposition 10.1 — Exact ideal distillation with and without timing records

Write $\Phi_\pm=|\phi_\pm\rangle\langle\phi_\pm|$, where $|\phi_\pm\rangle=(|00\rangle\pm|11\rangle)/\sqrt2$. Conditional on a trajectory with coherence $c$, the corrected output state is

$$
\rho_c=\frac{1+c}{2}\Phi_++\frac{1-c}{2}\Phi_-.
$$

Let $h_2$ be binary entropy in bits and set

$$
f(c)=1-h_2((1-c)/2),\qquad 0\leq c\leq1.
$$

The one-way and two-way asymptotic distillable entanglements satisfy

$$
D_\rightarrow(\rho_c)=D_\leftrightarrow(\rho_c)=f(c).
\tag{10.1}
$$

If both parties retain a common classical trajectory label $x$, the flagged state is

$$
\Omega_n=\sum_x P(x)|x\rangle\langle x|_{F_A}
\otimes|x\rangle\langle x|_{F_B}\otimes\rho_{C_n(x)}.
$$

Its exact ideal distillable entanglement per generated pair is

$$
Y_n^{\rm tag}:=D_\rightarrow(\Omega_n)
=D_\leftrightarrow(\Omega_n)=\mathbb E f(C_n).
\tag{10.2}
$$

Tracing out all timing metadata gives $\overline\rho_n=\rho_{G_n}$, with

$$
Y_n^{\rm forget}:=D_\rightarrow(\overline\rho_n)
=D_\leftrightarrow(\overline\rho_n)=f(G_n).
\tag{10.3}
$$

#### Proof

The one-qubit marginal of $\rho_c$ has entropy one, and $S(\rho_c)=h_2((1-c)/2)$. The one-way hashing bound [BDSW96, Section 3.2.3; DW05, Theorem 10] therefore achieves $f(c)$. For the matching upper bound, the separable state

$$
\sigma=(|00\rangle\langle00|+|11\rangle\langle11|)/2
$$

is half the identity on the support of $\rho_c$, so the quantum relative entropy in bits is $D(\rho_c\|\sigma)=f(c)$. Its role as a distillation bound is standard [VP98]; here is the argument needed in this case. Apply any LOCC distillation map to $K$ copies and then measure the projector onto a maximally entangled target of dimension $2^{m_K}$. The same map takes $\sigma^{\otimes K}$ to a separable state, whose target overlap is at most $2^{-m_K}$. If the actual target fidelity is $F_K\geq1-\epsilon_K$, data processing and binary relative entropy imply, for sufficiently small $\epsilon_K$,

$$
K f(c)\geq (1-\epsilon_K)m_K-h_2(\epsilon_K).
$$

Divide by $K$ and let $\epsilon_K\to0$. No two-way rate can exceed $f(c)$, proving (10.1).

For finitely many selected labels, the parties sort many independent copies by label, discard all other copies, and hash each retained class. Typical-frequency bounds give every rate below the sum of $P(x)f(C_n(x))$ over that finite set. Increasing the finite set gives the full expectation by monotone convergence. This constructs rates arbitrarily close to (10.2) without assuming that infinitely many rare labels are all well sampled in a finite block.

For its upper bound, replace every conditional state in $\Omega_n$ by $\sigma$, keeping the same shared classical flags. The resulting state $\Sigma_n$ is separable, and the orthogonal blocks give

$$
D(\Omega_n\|\Sigma_n)=\sum_xP(x)D(\rho_{C_n(x)}\|\sigma)
=\mathbb E f(C_n)\leq1.
$$

The same binary-measurement argument on $K$ copies proves the upper bound. The relative entropy is the bounded sum displayed above, so countably many flags introduce no divergence in this argument. Finally, $\rho_c$ is affine in $c$; tracing the flags and applying (10.1) proves (10.3). $\square$

The forgotten-record comparison requires discarding, or deliberately not using, every correlated timing record. If a coarser record $B$ remains available, the yield is instead $\mathbb E f(\mathbb E[C_n\mid B])$. For example, retaining completion time $M_n$ is still partial flagging. Convexity puts every such yield between (10.3) and (10.2). Qualitative gains from binning and Jensen's inequality are already present in [GCT25, Section 5.2, Eq. (17)], and the role of classical labels in distillable entanglement has a much older history [EFPH00]. Neither idea is claimed as new here.

### Lemma 10.2 — Positive entropy series and moment domination

For $0\leq c\leq1$,

$$
f(c)=\frac1{\ln2}\sum_{j=1}^{\infty}
\frac{c^{2j}}{(2j)(2j-1)},\qquad
\frac{c^2}{2\ln2}\leq f(c)\leq c^2.
\tag{10.4}
$$

Moreover, with $A=1/(2\ln2)$,

$$
0\leq f(c)-Ac^2\leq(1-A)c^4.
\tag{10.5}
$$

#### Proof

For $c<1$, differentiating gives $f'(c)=\ln((1+c)/(1-c))/(2\ln2)$. Expand the logarithm and integrate its locally uniformly convergent series from zero to $c$. Monotone convergence extends the result to $c=1$. The coefficients are positive and sum to $f(1)=1$. Their first term is $A$, and every remaining power is bounded by $c^4$. This proves both inequalities. $\square$

For any integer $r\geq1$, the definition gives the exact moment substitution

$$
\mathbb E C_n^r=G_n(\pi,a^r,b_L^r,b_R^r).
\tag{10.6}
$$

There is no independence assumption between the internal and endpoint storage exponents in this identity. Moment substitution is an established technique in [GCT25]; the new endpoint law supplies its endpoint-dependent prefactors here.

### Theorem 10.3 — Ideal tagged yield and its endpoint law

Assume (1.2), $0< a<1$, and $0< b_L,b_R\leq1$. Then

$$
Y_n^{\rm tag}\sim\frac{G_n(\pi,a^2,b_L^2,b_R^2)}{2\ln2}.
\tag{10.7}
$$

For $b_Lb_R<1$, put

$$
\Lambda_2=\lambda(\pi,a^2),\quad R_2=qa^4,
$$

$$
\gamma_2=
\frac{\log\!\left(\max(b_L^2,qa^2)\max(b_R^2,qa^2)\right)}{\log(qa^4)},
\quad
k_2=\mathbf1_{\{b_L=a\sqrt q\}}+\mathbf1_{\{b_R=a\sqrt q\}}.
$$

Consequently,

$$
Y_n^{\rm tag}
=\Theta\!\left(\Lambda_2^{n-1}n^{-\gamma_2}(\log n)^{k_2}\right).
\tag{10.8}
$$

Thus each endpoint's prefactor threshold is $b_s=a\sqrt q$ for the ideal tagged yield, as compared with $b_s=qa$ for mean coherence. Both observables still decay exponentially. These are different prefactor boundaries, not positive-capacity thresholds.

#### Proof

By (10.5)–(10.6),

$$
0\leq Y_n^{\rm tag}-A G_n(\pi,a^2,b_L^2,b_R^2)
\leq(1-A)G_n(\pi,a^4,b_L^4,b_R^4).
\tag{10.9}
$$

For any $0< u< v<1$, the largest eigenvalue of $T(\pi,u)$ is strictly less than that of $T(\pi,v)$. Indeed, evaluate the second operator on the normalized positive eigenvector of the first. All off-diagonal entries strictly increase, and at least two coordinates of that vector are positive, so its Rayleigh quotient strictly increases. In particular,

$$
\lambda(\pi,a^4)<\lambda(\pi,a^2).
$$

Theorem 2.1 makes the ratio of the right-hand side of (10.9) to its leading second-moment term decay exponentially up to fixed powers and logarithms. When both endpoints are perfect, (9.1) gives the same conclusion directly. This proves (10.7). Applying Theorem 2.1 to the squared parameters gives (10.8). The equivalence (10.7) concerns a ratio of two defined observables; it does not assert an exact constant prefactor for the separate $\Theta$ law (10.8). $\square$

### Theorem 10.4 — Strict exponential separation from discarded records

For every strictly positive probability mass function $\pi$ and $0< a<1$,

$$
\lambda(\pi,a^2)>\lambda(\pi,a)^2.
\tag{10.10}
$$

Under (1.2), for fixed endpoints in $(0,1]$,

$$
\lim_{n\to\infty}
\left(\frac{Y_n^{\rm tag}}{Y_n^{\rm forget}}\right)^{1/n}
=\frac{\lambda(\pi,a^2)}{\lambda(\pi,a)^2}>1.
\tag{10.11}
$$

#### Proof

Define $(P_a\psi)_i=\sum_j\pi_j a^{|i-j|}\psi_j$ and let $\psi_i=v_i(a)/\sqrt{\pi_i}$. Then $P_a\psi=\lambda(\pi,a)\psi$. Lemma 4.2 gives $0<\psi_i\leq Ca^i$, so $\psi$ is bounded. Jensen's inequality with weights $\pi_j$ gives, for every $i$,

$$
\lambda(\pi,a)^2\psi_i^2
\leq\sum_j\pi_j a^{2|i-j|}\psi_j^2
=(P_{a^2}(\psi^2))_i.
$$

At $i=0$ this inequality is strict: the positive values $a^j\psi_j$ tend to zero, while the value at $j=0$ is positive, and every $\pi_j$ is positive. Put $\ell_i=\sqrt{\pi_i}v_i(a^2)$. This positive left eigenvector of $P_{a^2}$ is summable, since $\sum_i\ell_i\leq1$ by Cauchy–Schwarz. Consequently $0<\sum_i\ell_i\psi_i^2<\infty$. Multiply the componentwise inequalities by $\ell_i$ and sum, using Tonelli and the left eigenvalue equation. The strict zeroth summand gives

$$
\lambda(\pi,a)^2\sum_i\ell_i\psi_i^2
<\lambda(\pi,a^2)\sum_i\ell_i\psi_i^2,
$$

which proves (10.10). This is a specialized proof of a spectral convexity phenomenon with classical background [N86], not a claim that spectral log convexity is new.

Finally, $G_n\to0$ and (10.4) give $Y_n^{\rm forget}\sim G_n^2/(2\ln2)$. Combine (10.7), the root limit (2.4), and (9.1) for perfect endpoints, to obtain (10.11). $\square$

For independent complete-reset cycles, generation takes $1+M_n$ rounds under a zero-based time convention. Condition (1.2) implies $\mathbb E(1+M_n)=\Theta(\log n)$: an upper bound follows from $\Pr(M_n>m)\leq\min(1,n c_+q^{m+1}/(1-q))$; a lower bound follows by choosing $m$ proportional to $\log n$ and using $\Pr(M_n\leq m)\leq\exp(-n c_-q^{m+1}/(1-q))$. If ideal downstream processing time is excluded from the generation clock, renewal normalization is $Y_n^{\rm tag}/\mathbb E(1+M_n)$, not $\mathbb E[f(C_n)/(1+M_n)]$. This is a generation-time bookkeeping consequence under the additional ideal bank assumptions, with no asserted finite-resource implementation.


## 11. Mechanism and scope of the extension

The two-sided compression estimate identifies the scale $nR^m$ governing the contribution from a maximum completion time $m$. The dominant range has $m$ of order $\log n/\log(1/R)$. Each endpoint then contributes the overlap

$$
\sum_{i=0}^{m}\pi_i(a/b_s)^i,
$$

which is bounded, linear in $m$, or geometric according to its position relative to $b_s=qa$. This is why two unequal endpoints have separate thresholds and why each critical endpoint supplies one logarithm.

The proof separates a general operator fact from the tail-specific asymptotic. Lemmas 4.2 and 5.1 hold for every strictly positive waiting-time law. Condition (1.2) then gives the geometric decay of the weighted tail and makes the exponent universal across nongeometric laws. The leading spectral factor still retains the complete distribution. Theorem 8.1 also treats finite-size comparisons near the thresholds without using parameter-dependent constants from separate asymptotic regimes. These are extensions beyond the symmetric geometric theorem.

No theorem for polynomially corrected tails, correlated links, or an exact periodic prefactor is proved here.

## 12. Independent consistency checks

The mathematical proof above does not depend on numerics. Useful independent checks are:

1. Expand (3.3) directly for small chains and compare exact rational values using (3.5).
2. Check the weighted-tail exponent in (5.1) against finite-compression calculations without mistaking floating-point cancellation for a spectral certificate.
3. Check all nine unequal-endpoint regimes, particularly the single critical endpoint where the power of $\log n$ is one.
4. Verify that the bilinear nonleading remainder is bounded in absolute value and that its weighted norm sum is finite. The equal-endpoint normalization identity must not be substituted into this step.
5. Keep the physical single-qubit attenuation convention explicit and distinguish a numerical truncation from an actual repeater cutoff policy.

The written proof has not been compiled in Lean.

## References

**[GCT25]** Kenneth Goodenough, Tim Coopmans, and Don Towsley, *On noise in swap ASAP repeater chains: exact analytics, distributions and tight approximations*, Quantum **9**, 1744 (2025). DOI: [10.22331/q-2025-05-15-1744](https://doi.org/10.22331/q-2025-05-15-1744). [Publisher record](https://quantum-journal.org/papers/q-2025-05-15-1744/). [arXiv:2404.07146v5](https://arxiv.org/html/2404.07146v5).

**[KSSvL23]** Lars Kamin, Evgeny Shchukin, Frank Schmidt, and Peter van Loock, *Exact rate analysis for quantum repeaters with imperfect memories and entanglement swapping as soon as possible*, Physical Review Research **5**, 023086 (2023). DOI: [10.1103/PhysRevResearch.5.023086](https://doi.org/10.1103/PhysRevResearch.5.023086). [arXiv:2203.10318v1](https://arxiv.org/html/2203.10318v1).

The physical functional and endpoint omission are discussed in the primary sources above. The bibliography is not an exhaustive priority survey. No completed external peer review is claimed.


**[BDSW96]** Charles H. Bennett, David P. DiVincenzo, John A. Smolin, and William K. Wootters, *Mixed-state entanglement and quantum error correction*, Physical Review A **54**, 3824–3851 (1996). DOI: [10.1103/PhysRevA.54.3824](https://doi.org/10.1103/PhysRevA.54.3824). [Primary manuscript, Section 3.2.3](https://arxiv.org/html/quant-ph/9604024v2).

**[DW05]** Igor Devetak and Andreas Winter, *Distillation of secret key and entanglement from quantum states*, Proceedings of the Royal Society A **461**, 207–235 (2005). DOI: [10.1098/rspa.2004.1372](https://doi.org/10.1098/rspa.2004.1372). [Primary manuscript, Theorem 10](https://arxiv.org/html/quant-ph/0306078v1).

**[VP98]** Vlatko Vedral and Martin B. Plenio, *Entanglement measures and purification procedures*, Physical Review A **57**, 1619–1633 (1998). DOI: [10.1103/PhysRevA.57.1619](https://doi.org/10.1103/PhysRevA.57.1619). [Primary manuscript](https://arxiv.org/html/quant-ph/9707035v2).

**[EFPH00]** J. Eisert, T. Felbinger, P. Papadopoulos, M. B. Plenio, and M. Wilkens, *Classical Information and Distillable Entanglement*, Physical Review Letters **84**, 1611–1614 (2000). DOI: [10.1103/PhysRevLett.84.1611](https://doi.org/10.1103/PhysRevLett.84.1611). [Primary manuscript](https://arxiv.org/html/quant-ph/9907021v2).

**[N86]** Roger D. Nussbaum, *Convexity and log convexity for the spectral radius*, Linear Algebra and its Applications **73**, 59–122 (1986). DOI: [10.1016/0024-3795(86)90233-8](https://doi.org/10.1016/0024-3795(86)90233-8). This is background for the spectral comparison, not a claim that its general theory originates in this manuscript.
