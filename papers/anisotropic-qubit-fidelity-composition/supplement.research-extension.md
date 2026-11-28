# Certified prediction of quantum processes from noisy short experiments

## Abstract

We study prediction of controlled quantum processes from reset experiments
using one preparation and one terminal binary measurement. A finite table
can determine exact behavior while leaving prediction from noisy data
unstable. We construct a different output: a finite matrix predictor
together with an observation-only error certificate. Its signed transition
matrices satisfy exactly verifiable mass and contraction constraints and
are fitted by convex optimization. A short observed closure residual
controls every word through horizon $H$ by an explicit polynomial of
degree $d^2-1$, without an unknown singular value, a latent state
description, or an exact-rank assumption. The guarantee holds uniformly
over all true memoryless CPTP libraries and under model selection on the
same valid table event; approximation adapts to a stated stable-anchor
family, not to every low-rank process. Three signed anchors exactly
represent a physical coherent-rotation library for which no finite convex
hull of reachable anchors closes. A complementary positive-anchor
discovery algorithm terminates with an explicit packing bound when its
reported longer queries are allowed. We prove that the ambient horizon
power is unavoidable for honest intervals even at a completely
depolarizing, rank-one behavior, with matching order at fixed calibration
depth. A second construction has primitive unital, entanglement-breaking,
strictly Choi-positive channels and a fixed full-rank probe, yet realizes
one hidden-word deviation among $s^k$ words. Its adaptive squared
prediction risk is $\Theta(\min\{\Delta^2,s^k/T\})$, without a logarithmic
gap, and honest bands pay this exploration cost at the rank-one null.
We retain sharp finite-calibration and precision-dependent alphabet
bounds, and distinguish the inherited finite-word machinery from the
constructive certificate. Rational verification of a fitted noisy example
demonstrates a nontrivial prediction bound beyond the largest queried
word length. The results concern this scalar experimental interface,
with explicit dimension and query costs, rather than unrestricted
tomography or a joint minimax theorem for the entire CPTP class.

## Overview of the results

The central question is operational: given a noisy finite response table,
what predictions can be accompanied by a numerical error bound whose
premises can be checked from that table? Recovering a physically valid
device model is sufficient but unnecessary for this task. An algebraic
predictor can instead act as a verifiable witness to the accuracy of its
own behavioral predictions. Its validity must not depend on a numerical
rank threshold being correct or on the unknown system having a well
conditioned state-space realization.

For a quantum dimension $d$, write $M=d^2-1$. Choose $r$ anchor words,
including the empty word, with largest length $B$. Measure their suffix
responses and their one-letter successor responses through suffix depth
$M-1$. The number of distinct settings is at most
$r(1+s)\sum_{j=0}^{M-1}s^j$, and the greatest query length is $B+M$.
If all entries have error at most $\eta$, a feasible fitted model with
observed Euclidean closure residual $d_\mathrm{obs}$ gives

$$
\sup_{|w|\le H}|\widehat f(w)-p(w)|
\le \min\{1,\sqrt r\,\eta+
    [d_\mathrm{obs}+2\sqrt r\,\eta]S_M(H)\},
\qquad S_M(H)=O_M(H^M).
\tag{O0}
$$

Every quantity on the right is either observed, specified in the
experiment, or exactly checkable. The derivation applies the finite-word
inequality to the residual inside the **one true traceless dynamical
space**, then propagates it along the fitted contraction. This explains
the exponent $M$, in contrast to the $2M$ exponent for comparing two
arbitrary unknown quantum libraries. Coefficients may be signed, and
the clipped evaluator is not asserted to be a CPTP model.

| Result | Guarantee | Precise limitation |
|---|---|---|
| C1--C2, Sections 11--12 | A data-computed, all-word certificate and an oracle for a fixed stable-anchor family; rational feasibility and residual verification | Sound for every true CPTP library, but a small residual is not promised for every small Hankel-rank behavior |
| C5, Section 11.4 | Three signed coordinates close an explicit full-rank coherent-rotation example; no finite positive reachable-anchor model closes exactly | The positive obstruction concerns that anchor family; arbitrary approximation by larger polygons is possible |
| H1, Section 13 | Honest diameter at the rank-one depolarizing null is at least a constant times $\min\{1,(H/L)^M/\sqrt T\}$ for $L\ge M$, $H\ge2L$ | All-CPTP honesty; the matching upper order is established at fixed $L=M$ |
| Theorem 14.1, Section 14 | Matching adaptive risk $\Theta(\min\{\Delta^2,s^k/T\})$ for a strictly regular unital family with $d=2(k+1)$ | Sharp on the displayed subfamily, not a complete ambient minimax formula |
| D1, Section 15 | Positive-anchor discovery with at most $(1+2/\tau)^q$ anchors, where $q\le M$ is the true profile affine dimension | The algorithm need not know $q$, but guaranteed completion permits the explicitly stated longer queries |
| Theorems 1--8 and Appendix A | Sharp full-library calibration depths and horizon powers; alphabet lower bounds at operator-space depth | These foundations are retained; their methods and earlier sources are explicitly credited |

Sections 1--10 give complete proofs of the calibration foundations so
that every analytical ingredient used by the certificate is available
in this manuscript. Sections 11--12 give the main constructive result;
Sections 13--14 identify two different obstructions to stronger honest
adaptation. Section 15 provides the additional, longer-query discovery
guarantee. Section 16 reports reproducible calculations and limitations.
Appendix A retains a complementary alphabet bound with a larger
operator-space word length and a smaller dimension-dependent amplitude.
No single formula is claimed to combine these different bounds into a
sharp global dimension/alphabet/horizon tradeoff.

### Position relative to predictive learning and quantum certification

Weighted-automaton and predictive-state representations are established
frameworks [19--22]. Glaude and Pietquin [19, Algorithm 1 and Theorem 4]
already use residual-cone geometry and constrained convex fits; their
guarantee is supplied a complete residual basis and contains a smallest
singular-value dependence. Wolfe, James and Singh [20, Theorem 3]
bound approximate predictive-state error under conditions stated using
an accurate latent model. Stable-system convex fitting is also prior
work [23]. We do not claim those component ideas. The distinction in
C11 is an observable residual and a coverage guarantee valid for any
true CPTP system, even when its fitted witness class is misspecified.
Fitting quality affects the reported radius, rather than silently
becoming an unverified premise of that coverage.

Finite-marginal spectral reconstruction of correlated quantum states
already predicts longer chains from noisy local information [24]. Its
spectral assumptions and richer marginal-state measurements differ from
the terminal scalar table here. Compressive gate-set tomography [27]
uses low Kraus-rank structure, which is distinct from behavior Hankel
rank. Gate set tomography already uses fiducial sequences with one
native preparation and measurement [17]. Dimension-based gate
certification [28,29] establishes sound tests for specified targets;
the present target is a bound on the entire unknown scalar behavior.
Recent high-quality qubit certification [30] and linearized gate-set
tomography [31] reinforce the need to distinguish these tasks. For
[30] only the indexed abstract and author institutional record were
available; no claim about an unseen theorem is made. The cited scopes
do not establish exhaustive worldwide priority.

Prediction without latent parameter recovery and comparison to an
approximation class are likewise established principles [20,32]. The
honest-inference comparison [25,26] requires care: limitations under
one loss and observation model do not exclude adaptive quantum-state
tomography under another. Our two honest-null bounds concern this
specified controlled, terminal-only experiment. The hidden-word search
mechanism has direct classical precedents in membership-query automata
and partially observed learning [33--35]. Section 14's contribution is
its simultaneous physical regularity, fixed-precision realization,
full-word response law, matching noisy adaptive risk, and honest-null
consequence; Appendix A makes the earlier precision-dependent physical
construction explicit. General matrix-product growth is not claimed as
a new result: Section 8.5 states the reduction to the prior product
bound [16].

## 1. Problem and statements

### 1.1. Experiments and the distinction from tomography

Let $A$ be a finite nonempty alphabet of size $s$. We first study a device library $\Phi=(\Phi_a:a\in A)$ of completely positive, trace-preserving, unital linear maps on $d$ by $d$ complex matrices. Sections 8–9 remove unitality and all common-equilibrium assumptions; this order first establishes the sharper subclass bound and then identifies exactly what changes for general channels. The same map is used whenever its letter is selected. Random gate implementations, when used, are sampled independently at every use. There is no hidden memory shared between shots or channel uses.

Fix a density matrix ρ and a binary effect 0≤E≤I. A word $w=(a_1,\ldots,a_n)$ is in application order, and

$$
 p_\Phi(w)=\operatorname{tr}\!\left[E\,\Phi_{a_n}\cdots\Phi_{a_1}(\rho)\right].
 \tag{1.1}
$$

The empty-word probability is tr(Eρ). Every shot resets to ρ and measures {E,I−E} at the end. Neither intermediate measurements nor different preparations, effects, ancillas or coherent queries are included. Equality of (1.1) for all words is equality of this experimental behavior; it need not imply equality of channels.

Put

$$
 M=d^2-1,\qquad N=2M-1=2d^2-3,
 \qquad
 P_r(n)=\sum_{j=0}^{r-1}3^j\binom{n+j}{j}\quad(r\ge1).
 \tag{1.2}
$$

The dimension d, alphabet size s, horizon H, shot budget T and all word lengths are integers; H and T are positive, and the construction parameter h is real and nonnegative. The alphabet and the full quantum dimension are fixed in dimension-dependent asymptotic notation. In particular, a result polynomial in H at fixed d is not a dimension-efficient calibration algorithm.

### 1.2. Deterministic calibration

**Theorem 1 (unital finite calibration and sharp physical modulus).** Let d≥2. For any two unital channel libraries Φ,Ψ with the same ρ,E, set

$$
 \epsilon_N=\max_{|v|\le N}|p_\Phi(v)-p_\Psi(v)|.
 \tag{1.3}
$$

Then every word w of length n satisfies

$$
 |p_\Phi(w)-p_\Psi(w)|
 \le\min\{1,P_{2M}(n)\epsilon_N\}.
 \tag{1.4}
$$

There are constants $c_d,C_d>0$ and a single explicit full-rank preparation $\rho_d$ and effect $E_d$, independent of H and ε, with the following property. For every H≥2N and 0≤ε≤1, two single-channel libraries using this same probe satisfy $\epsilon_N\le\epsilon$ and

$$
 |p_+(H)-p_-(H)|\ge c_d\min\{1,H^N\epsilon\}.
 \tag{1.5}
$$

The channels in this construction are self-adjoint as Hilbert–Schmidt operators, mixed unitary, and commute with one another. Moreover, for each sufficiently small h>0 another such pair agrees at every length 0,...,N−1 and differs at length N. Consequently N is the smallest universal calibration depth, and $H^N$ is the sharp horizon exponent. For any fixed nonempty alphabet, the same lower bounds apply by assigning the same channel to every letter.

Here and below p(n) denotes the sole word of length n in a one-letter library. The upper bound holds for every probe; sharpness is an existence statement for the specified nondegenerate probe. For example, ρ=I/d or E proportional to I makes every unital behavior constant, and cannot satisfy a nonzero universal lower bound.

Define the worst-case modulus over the stated class by

$$
 \omega_{d,s}(H,\epsilon)=\sup_{\rho,E,\Phi,\Psi:\epsilon_N\le\epsilon}
   \max_{|w|\le H}|p_\Phi(w)-p_\Psi(w)|,
$$

where the two compared libraries in each term use the same probe. The upper bound is uniform over probes, and the lower bound already uses the single fixed probe (4.9). Thus

$$
 \omega_{d,s}(H,\epsilon)
 =\Theta_{d,s}\!\left(\min\{1,H^{2d^2-3}\epsilon\}\right),
 \qquad H\ge2(2d^2-3).
 \tag{1.6}
$$

Only the power and order are claimed sharp. The explicit upper constants and the lower construction's dimension dependence are not claimed optimal.

### 1.3. Statistical calibration

A procedure with budget T chooses, possibly adaptively using previous outcomes and its own randomness, T words of length at most N. Each chosen word yields a fresh binary outcome with probability (1.1). The procedure then predicts all probabilities of words of length at most H. For a specified probe define

$$
 \mathcal R_{d,s,\rho,E}(T,H)
 =\inf_{\mathcal A}\sup_{\Phi}
 \mathbb E_\Phi\!\left[\max_{|w|\le H}
       |\widehat p_{\mathcal A}(w)-p_\Phi(w)|^2\right].
 \tag{1.7}
$$

The supremum is over unital d-dimensional channel libraries. The infimum includes all adaptive choices of allowed short experiments and all estimators, with no computational restriction.

**Theorem 2 (sharp short-experiment risk).** For every d≥2 and s≥1 there are finite positive constants $c_d,C_{d,s}$. For every fixed ρ,E,

$$
 \mathcal R_{d,s,\rho,E}(T,H)
 \le C_{d,s}\min\{1,H^{2N}/T\},\qquad H\ge2N, T\ge1.
 \tag{1.8}
$$

For the same explicit $\rho_d,E_d$ used in Theorem 1,

$$
 \mathcal R_{d,s,\rho_d,E_d}(T,H)
 \ge c_d\min\{1,H^{2N}/T\}.
 \tag{1.9}
$$

The lower bound already holds when all letters implement one time-homogeneous self-adjoint mixed-unitary channel. Thus the horizon exponent in the squared-risk sample requirement is 2N=4d²−6. Constants may depend strongly on d, and the elementary upper procedure samples up to $\sum_{j=1}^N s^j$ distinct settings. No efficient solution of the model-fitting optimization, optimal alphabet dependence, practical dimension-uniform constant, or unrestricted quantum-query lower bound is asserted.

For illustration, d=2 gives calibration depth five, horizon amplification $H^5$, and squared-risk shot exponent ten. These compare two unknown processes. They do not replace the smaller exponents available when one process is a prescribed scalar reference; that distinction is examined in Section 7.

### 1.4. Relation to established results

Finite-dimensional exact equivalence is classical in weighted and probabilistic automata [1] and switched realization theory [2]. Quantum finite-state equivalence also has quadratic-in-Hilbert-dimension finite tests [3]. Measure-once general quantum automata already allow an arbitrary trace-preserving quantum operation at each letter and a terminal accept/reject measurement [18]; the all-CPTP finite-equivalence framework itself is prior work. The different observations and allowed measurements in those models must be retained when comparing their depth bounds with (1.2).

For a single transition matrix, a scalar output sequence satisfies a linear recurrence. Classical Turán power-sum estimates, including de Bruijn's refined bounds, already control later coefficients by finitely many initial coefficients with polynomial degree equal to the recurrence order minus one [4,5]. Finite differences, nearly colliding exponential nodes and corresponding statistical instability are familiar from superresolution and finite-mixture theory [6,7]. We do not claim these mechanisms or the singleton exponent as new general principles.

Numerically stable weighted-automaton minimization already has condition-number-independent bounds when the representation matrices and numerical reduction residuals are provided [8]. Bisimulation work also treats critical undiscounted fixed points and failures of parameter continuity, not only discounted regimes [13, Section 6.1]. Perturbation and finite-sample realization results [9,10] solve related but different identification problems. The input to (1.4) is only a finite table of scalar behavioral discrepancies. No state-coordinate error, Hankel factorization error, separation condition or supplied realization residual appears in it. Section 2 proves a word inequality for arbitrary switching, which includes noncommuting transition libraries; this is the point at which the one-matrix recurrence argument is insufficient.

Gate set tomography already treats gate sequences and can use a single native preparation and measurement, with informationally complete effective probes produced by fiducial words [17, Sections 3.2–3.3]. Thus the use of one native probe is not itself a new experimental architecture. Linear gate set tomography uses an invertible informationally complete Gram matrix, whose conditioning affects finite-sample reconstruction; long-sequence protocols query longer circuits. Our statement concerns behavior prediction even when the fixed interface is incomplete or arbitrarily ill-conditioned, with every allowed query restricted to the specified finite depth. These are different guarantees, not a claim to supersede tomography.

Mixed-unitary neighborhoods of the depolarizing channel and Haar realization constructions are established [11,12]. We use that machinery, with an explicit density and fixed probe, to realize the complete worst-case calibration obstruction in every quantum dimension. The statistical upper and lower arguments use standard least-residual fitting, independent Bernoulli variance, the KL chain rule and two-point testing. Their role is to identify the exact consequence of the deterministic modulus under the stated short-experiment protocol, not to claim a new general testing method.

### 1.5. The full channel class

Theorems 1–2 concern the unital class. Theorems 7–8 show that allowing arbitrary CPTP channels changes the optimal depth and horizon exponent by exactly one. The fixed preparation and measurement in each lower construction are independent of the horizon, error tolerance, shot budget and unknown alternative. The general-channel lower construction uses the maximally mixed preparation, while the unital construction necessarily uses a different, nonconstant probe.

| Class | Sharp calibration depth | Deterministic horizon power | Squared-risk horizon power |
|---|---:|---:|---:|
| Unital; common faithful equilibrium | $2d^2-3$ | $2d^2-3$ | $4d^2-6$ for unital libraries |
| All CPTP channels | $2d^2-2$ | $2d^2-2$ | $4d^2-4$ |

The general mathematical ingredient is Theorem 6: the word inequality holds for an arbitrary common contraction norm and, by Section 8.4, at joint spectral radius at most one. This avoids a Euclidean-contraction assumption that is false for general channels. The physical lower construction in Section 9 uses an interior Choi matrix and an affine shift, in place of the unital Haar construction of Section 4.

## 2. A finite-word inequality for contractions

All spaces in this section are finite-dimensional real Hilbert spaces. Let $A_a$ be contractions on V, let $B:U\to V$ and $C:V\to Y$ be arbitrary linear maps, and use the product convention from (1.1). The empty product is the identity. Let

$$
 \mathscr V=\operatorname{span}\{A_wBu:w\in A^*,\ u\in U\}
 \tag{2.1}
$$

be the reachable space and let

$$
 \mathscr K=\{x\in\mathscr V:CA_wx=0\text{ for every word }w\}
 \tag{2.2}
$$

be its unobservable subspace. Set $r=\dim(\mathscr V/\mathscr K)$. This is the algebraic rank of the infinite block Hankel matrix of the behavior; it is not a thresholded numerical rank.

**Theorem 3 (behavior-rank word inequality).** If r=0, then $CA_wB=0$ for every w. If r≥1 and

$$
 \max_{|v|\le r-1}\|CA_vB\|_{U\to Y}\le\epsilon,
 \tag{2.3}
$$

then for every word w of length n,

$$
 \|CA_wB\|_{U\to Y}\le P_r(n)\epsilon.
 \tag{2.4}
$$

There is no normalization requirement on B or C. Their scales cancel in the proof. In particular, (2.4) has no hidden factor involving an inverse smallest singular value.

### 2.1. Reducing to a minimal contractive realization

The spaces $\mathscr V$ and $\mathscr K$ are invariant under every $A_a$. Invariance of $\mathscr K$ follows by composing an arbitrary future word with that letter in (2.2). Work on $\mathscr V$ and let $W=\mathscr V\cap\mathscr K^\perp$. Define

$$
 \overline A_a=P_WA_a|_W,\qquad
 \overline B=P_WB,\qquad \overline C=C|_W.
 \tag{2.5}
$$

All $\overline A_a$ are contractions. Since the omitted component lies in the invariant space $\mathscr K$, induction gives

$$
 P_W A_w B=\overline A_w\overline B,
 \qquad CA_wB=\overline C\,\overline A_w\overline B.
 \tag{2.6}
$$

The new system is reachable because projections of the spanning vectors in (2.1) span W. It is observable: a vector of W with all future outputs zero belongs to $\mathscr K\cap W$ and is zero. Its dimension is r.

For completeness, define the infinite reachability map from finitely supported input-word families to $\mathscr V$, and the observability map $x\mapsto(CA_ux)_u$. The former is surjective and the latter has kernel $\mathscr K$. Their composition is the block Hankel map, up to the choice of word order. Its rank is $\dim\mathscr V-\dim\mathscr K=r$. These exact realization facts are standard [2]; the orthogonal quotient additionally preserves the common contraction property needed below. We may now replace the original system by (2.5) and write its state dimension as r.

### 2.2. A scaled reachable basis

At step k, after selecting orthonormal $e_1,\ldots,e_{k-1}$ with positive recorded scales $r_1,\ldots,r_{k-1}$, consider the compact candidate set

$$
 \{Bu:\|u\|\le1\}\cup
 \{A_a(r_i e_i):a\in A,\ i\lt k\}.
 \tag{2.7}
$$

Choose $c_k$ whose projection on $V_{k-1}^\perp$ has largest norm, where $V_j=\operatorname{span}(e_1,\ldots,e_j)$. Call that norm $r_k$. If it is positive, define $r_ke_k=P_{V_{k-1}^\perp}c_k$. If it is zero, the current space contains all inputs and is invariant under every transition; reachability then says it is the whole state space. Hence a reachable r-dimensional system produces exactly r positive scales, unless r=0.

The scales are nonincreasing. The residual of an old candidate decreases on enlarging the subspace; a newly added candidate $A_a(r_{k-1}e_{k-1})$ has full norm at most $r_{k-1}$. For $i\lt k$,

$$
 |\langle c_k,e_i\rangle|\le r_i.
 \tag{2.8}
$$

If $c_k$ was already a candidate at step i, its projection residual at that step bounds the left side. Otherwise it was introduced as $A_a(r_je_j)$ for j≥i and has full norm at most $r_j\le r_i$.

We claim $r_ke_k$ is a linear combination of vectors $A_vBu$ with $|v|\le k-1$ and $\|u\|\le1$, with sum of absolute coefficients at most $3^{k-1}$. For k=1 this is a single input vector. In general,

$$
 r_ke_k=c_k-\sum_{i\lt k}
        \frac{\langle c_k,e_i\rangle}{r_i}(r_ie_i).
 \tag{2.9}
$$

The candidate $c_k$ is either an input or one transition applied to a previous scaled basis vector. Its coefficient sum is at most $3^{k-2}$ for k≥2, and its word lengths are at most k−1. By (2.8), each multiplier in the sum has modulus at most one. The combined coefficient sum is at most

$$
 3^{k-2}+\sum_{i=1}^{k-1}3^{i-1}\le3^{k-1}.
 \tag{2.10}
$$

Condition (2.3) therefore implies

$$
 \|Ce_k\|\le 3^{k-1}\epsilon/r_k.
 \tag{2.11}
$$

Small $r_k$ can make this bound large; the next step retains the corresponding scale in the reached state.

### 2.3. Propagating the scales

Fix $\|u\|\le1$ and a word prefix of length n; write $x_n=A_{a_n}\cdots A_{a_1}Bu$. Define

$$
 z_k(n)=\|P_{V_{k-1}^\perp}x_n\|/r_k.
 \tag{2.12}
$$

At n=0, every $z_k(0)\le1$ by the candidate maximum. For $i\lt k$, the residual of $A_a(r_ie_i)$ beyond $V_{k-1}$ is at most $r_k$. Split x_n into its first k−1 basis components and its tail. The tail is contracted, and each earlier component contributes at most its normalized magnitude. Consequently

$$
 z_k(n+1)\le z_k(n)+\sum_{i\lt k}z_i(n).
 \tag{2.13}
$$

The binomial identity

$$
 \sum_{i=1}^{k}\binom{n+i-1}{i-1}=\binom{n+k}{k-1}
 \tag{2.14}
$$

and induction show $z_k(n)\le\binom{n+k-1}{k-1}$. Expand x_n in the orthonormal basis and combine this with (2.11):

$$
 \begin{aligned}
 \|Cx_n\|
 &\le\sum_{k=1}^r\|Ce_k\|\,|\langle x_n,e_k\rangle|\\
 &\le\epsilon\sum_{k=1}^r3^{k-1}\binom{n+k-1}{k-1}
 =P_r(n)\epsilon.
 \end{aligned}
 \tag{2.15}
$$

Taking the supremum over $\|u\|\le1$ proves Theorem 3. This proof uses the same contraction norm for every letter, but no commutativity, simultaneous diagonalization or lower bound on a basis scale.

### 2.4. Two systems and scope of the rank statement

For two systems $(A_a,B,C)$ and $(\widetilde A_a,\widetilde B,\widetilde C)$, the difference is realized by

$$
 \mathcal A_a=A_a\oplus\widetilde A_a,
 \quad \mathcal B=\binom{B}{\widetilde B},
 \quad \mathcal C=(C,-\widetilde C).
 \tag{2.16}
$$

The direct sum is contractive even when the summands use different Hilbert inner products. If their dimensions are $d_1,d_2$, the difference Hankel rank is at most $d_1+d_2$. Theorem 3 can thus use the universal depth $d_1+d_2-1$ and polynomial $P_{d_1+d_2}$, or the smaller exact difference rank if it is independently known. A noisy finite table alone does not certify that exact rank, so no automatic statistical rank-adaptation claim is made.

This proof uses a common Hilbert contraction norm. Section 8 proves a broader normed-space version and extends it to the joint spectral-radius boundary. General weighted automata with faster growth can amplify products exponentially; arbitrary stochastic matrices and arbitrary quantum channels are not asserted to be Euclidean contractions.

## 3. Quantum upper bound and a stationary-state extension

### 3.1. Unital channels on traceless Hermitian space

For a unital completely positive map Φ, the Schwarz inequality gives $\Phi(X)^\dagger\Phi(X)\le\Phi(X^\dagger X)$. One direct proof applies Φ entrywise to the positive block matrix with blocks $X^\dagger X,X^\dagger,X,I$ and takes the Schur complement of its lower-right identity block. Trace preservation then gives

$$
 \|\Phi(X)\|_\mathrm{HS}^2\le\operatorname{tr}\Phi(X^\dagger X)
 =\|X\|_\mathrm{HS}^2.
 \tag{3.1}
$$

These are standard channel facts [12]. The real space of traceless Hermitian matrices has dimension M=d²−1 and is invariant. Write $X_0=\rho-I/d$. Unitality and trace preservation yield

$$
 p_\Phi(w)=\operatorname{tr}(E)/d+
         \operatorname{tr}[E\Phi_w(X_0)].
 \tag{3.2}
$$

For two libraries the constant terms agree. Their difference is therefore a scalar behavior on the direct sum of two M-dimensional Hilbert spaces, with contractions $\Phi_a\oplus\Psi_a$, input $(X_0,X_0)$, and readout $(X,Y)\mapsto\operatorname{tr}[E(X-Y)]$. Theorem 3 and monotonicity of $P_r$ in r give (1.4). The cap one follows because both quantities are probabilities. Since $P_{2M}(n)$ is a polynomial of degree N with positive coefficients, it is at most $C_d(n+1)^N$. This proves the upper part of Theorem 1.

### 3.2. A common faithful equilibrium

**Corollary 4 (common stationary state).** The upper bound (1.4) also holds when unitality is replaced by the condition that every map in both libraries preserves the same specified positive definite state σ. Constants do not depend on the smallest eigenvalue of σ.

**Proof.** Set

$$
 \mathcal T_\Phi(X)=\sigma^{-1/2}
     \Phi(\sigma^{1/2}X\sigma^{1/2})\sigma^{-1/2}.
 \tag{3.3}
$$

This is a unital completely positive map and $\operatorname{tr}[\sigma\mathcal T_\Phi(X)]=\operatorname{tr}(\sigma X)$. On Hermitian matrices use the real inner product

$$
 \langle X,Y\rangle_\sigma
 =\tfrac12\operatorname{tr}[\sigma(XY+YX)].
 \tag{3.4}
$$

Positive definiteness of σ makes this a Hilbert inner product. Schwarz and invariance imply $\operatorname{tr}[\sigma\mathcal T_\Phi(X)^2]\le\operatorname{tr}(\sigma X^2)$. The M-dimensional subspace tr(σX)=0 is invariant. Use input $\sigma^{-1/2}\rho\sigma^{-1/2}-I$ and readout $X\mapsto\operatorname{tr}[E\sigma^{1/2}X\sigma^{1/2}]$; the common constant is tr(Eσ). Theorem 3 applies, and its proof is independent of the norms of input and readout. Thus no inverse eigenvalue of σ enters the final bound. □

The common equilibrium is a hypothesis. This corollary does not by itself cover families with different stationary states. Section 9 treats arbitrary memoryless CPTP libraries with one additional calibration degree; an uncontrolled time-dependent environment remains outside the model. The lower bound below uses σ=I/d, so uniform improvements on this larger class are also impossible.

## 4. Physical constructions in every quantum dimension

This section proves the remaining parts of Theorem 1. The mixed-unitary realization technique is a direct application of the Haar-neighborhood principle of [11]; the calibration nodes and common probe are specified explicitly to verify physical admissibility and sharpness in all dimensions.

### 4.1. Adjoint Haar moments

Choose any real Hilbert–Schmidt orthonormal basis $F_0,\ldots,F_{M-1}$ of traceless Hermitian matrices. For a Haar unitary U define

$$
 R(U)_{ab}=\operatorname{tr}(F_aUF_bU^\dagger).
 \tag{4.1}
$$

The matrices R(U) are real orthogonal, and

$$
 \mathbb E R(U)_{ab}=0,
 \qquad
 \mathbb E[R(U)_{ab}R(U)_{cd}]=\frac{\delta_{ac}\delta_{bd}}M.
 \tag{4.2}
$$

Here is a derivation of the second identity. The Haar twirl of $F_b\otimes F_d$ commutes with every $U\otimes U$ and consequently is a linear combination of I and the swap S. This two-copy commutant statement is the standard degree-two unitary-invariance identity [12, Chapter 7]; it also follows by first commuting with diagonal phases and then with permutations and two-coordinate rotations. Its trace is zero, while its swap trace is $\operatorname{tr}(F_bF_d)=\delta_{bd}$. Solving these two linear equations gives

$$
 \mathbb E[(UF_bU^\dagger)\otimes(UF_dU^\dagger)]
 =\frac{\delta_{bd}}{d^2-1}(S-I/d).
 \tag{4.3}
$$

Taking the trace against $F_a\otimes F_c$ gives (4.2). The first identity follows from the one-copy twirl and zero trace. In particular, this proof does not identify arbitrary rotations of the M-dimensional real space with physical qudit conjugations.

### 4.2. A diagonal channel family

Let $b=(b_0,\ldots,b_{M-1})$ with $0\le b_j\le N$, and set

$$
 c=2M^2N,\qquad
 f_b(U)=1-\frac Mc\sum_{j=0}^{M-1}b_jR(U)_{jj}.
 \tag{4.4}
$$

Since $|R(U)_{jj}|\le1$, $f_b\ge1/2$. Its Haar integral is one. By (4.2), the mixed-unitary channel

$$
 \Xi_b(X)=\int f_b(U)UXU^\dagger\,dU
 \tag{4.5}
$$

acts as −diag(b)/c on the traceless basis and fixes I. The integral is in the convex hull of unitary conjugations; in finite-dimensional channel space it also admits a finitely supported representation by the usual convex-hull theorem. No cardinality-optimal representation is required.

For 0≤h≤1/(c+N), define the Euler channel

$$
 S_b(h)=(1-ch)\operatorname{Id}+ch\Xi_b.
 \tag{4.6}
$$

It is mixed unitary, self-adjoint for the Hilbert–Schmidt inner product, and has traceless eigenvalues $1-h(c+b_j)$ in [0,1]. Self-adjointness follows from this real diagonal representation together with the identity eigenspace; it is not an assertion that every unitary in an implementation is self-adjoint.

There is also a continuous-time version:

$$
 L_b=c(\Xi_b-\operatorname{Id}),\qquad
 T_b(h)=e^{hL_b}
 =e^{-ch}\sum_{k=0}^{\infty}\frac{(ch)^k}{k!}\Xi_b^k.
 \tag{4.7}
$$

The series is a convex Poisson mixture of compositions of mixed-unitary channels. Thus $T_b(h)$ is a mixed-unitary channel for every h≥0, with traceless eigenvalues $e^{-h(c+b_j)}$. This constructs a genuine channel semigroup; complete positivity is not inferred merely from real eigenvalues.

### 4.3. One common, nondegenerate probe

Let

$$
 b_j^+=2j,\qquad b_j^-=N-2j,\qquad
 w_j=\frac{\binom N{2j}}{2^{N-1}},
 \quad 0\le j\lt M.
 \tag{4.8}
$$

N is odd, $\sum_jw_j=1$, and $\binom N{N-2j}=\binom N{2j}$. Put

$$
 X=\sum_{j=0}^{M-1}\sqrt{w_j}F_j,\qquad
 \rho_d=I/d+X/(2d),\qquad E_d=I/2+X/4.
 \tag{4.9}
$$

Since $\operatorname{tr}X=0$ and $\|X\|_\mathrm{HS}=1$, $\|X\|_\mathrm{op}\le1$. Hence $\rho_d$ has trace one and eigenvalues at least 1/(2d), while $E_d$ has eigenvalues in [1/4,3/4]. Both are fixed for the whole family; no probe is selected after seeing h or the unknown alternative. If a channel acts diagonally with traceless eigenvalues $\lambda_j$, then

$$
 p(n)=\frac12+\frac1{8d}\sum_{j=0}^{M-1}w_j\lambda_j^n.
 \tag{4.10}
$$

Every probability in the nonnegative-eigenvalue families lies in [1/2,1/2+1/(8d)], safely away from zero and one.

### 4.4. Exact depth and finite-horizon sharpness

Write $\kappa=1/(8d\,2^{N-1})$. For the two Euler channels $S_{b^+}(h),S_{b^-}(h)$, (4.8)–(4.10) give

$$
 \Delta_h(n)=p_+(n)-p_-(n)
 =\kappa\sum_{j=0}^{N}(-1)^j\binom Nj[1-h(c+j)]^n.
 \tag{4.11}
$$

This is an Nth finite difference. It vanishes identically for integer $0\le n\lt N$. At n=N,

$$
 \Delta_h(N)=\kappa N!h^N>0\quad(h>0).
 \tag{4.12}
$$

For n≥N, repeated use of $f(x+1)-f(x)=\int_0^1f'(x+t)\,dt$ gives the exact positive representation

$$
 \Delta_h(n)=\kappa(n)_Nh^N
 \int_{[0,1]^N}[1-h(c+t_1+\cdots+t_N)]^{n-N}\,dt,
 \tag{4.13}
$$

where $(n)_N=n(n-1)\cdots(n-N+1)$. In particular,

$$
 \kappa(n)_Nh^N[1-h(c+N)]^{n-N}
 \le\Delta_h(n)\le\kappa(n)_Nh^N.
 \tag{4.14}
$$

This proves the asserted exact-depth obstruction. For the sharp modulus, choose a positive dimension-dependent constant a satisfying

$$
 a\le\min\{[2(c+N)]^{-1},(\kappa N!)^{-1/N}\},
 \qquad h=a\min\{H^{-1},\epsilon^{1/N}\}.
 \tag{4.15}
$$

For ε=0 use h=0. Otherwise h is legal and (4.12) gives $\epsilon_N=\kappa N!h^N\le\epsilon$. Since H≥2N, $(H)_N\ge(H/2)^N$. Also h(c+N)≤1/2 and Hh(c+N)≤1/2, so log(1−x)≥−2x gives

$$
 [1-h(c+N)]^{H-N}\ge e^{-1}.
 \tag{4.16}
$$

Insert (4.15)–(4.16) in (4.14):

$$
 \Delta_h(H)\ge \kappa 2^{-N}a^Ne^{-1}
       \min\{1,H^N\epsilon\}.
 \tag{4.17}
$$

This completes Theorem 1. The pair commutes because both channels are diagonal in the same Hermitian basis. In particular, the lower bound is not caused by noncommutativity; noncommuting libraries enlarge the class covered by the upper bound without increasing its worst-case horizon power.

### 4.5. A semigroup formula and weak noise

For the two semigroups $T_{b^+}(h),T_{b^-}(h)$, the same probe gives the exact identity

$$
 \Delta_h^\mathrm{sg}(n)
 =\kappa e^{-cnh}(1-e^{-nh})^N.
 \tag{4.18}
$$

This follows directly from the binomial theorem. For nh in a fixed sufficiently small positive interval, it is bounded above and below by dimension-dependent constants times $(nh)^N$. If $h=s_0/H$ with fixed $0\lt s_0\le1/(c+N)$, the horizon-H difference is a positive constant depending on d and $s_0$ while every n≤N difference is $O_d(H^{-N})$. This independently displays the sharp scale in a continuous-time Markovian subclass.

For the Euler channels, $\|S_b(h)-\operatorname{Id}\|_\diamond\le2ch$; for the semigroups, the Poisson representation gives $\|T_b(h)-\operatorname{Id}\|_\diamond\le2(1-e^{-ch})$. Thus the difficult devices can approach the identity channel as H grows. A dimension-independent spectral-gap lower bound is not imposed. The finite-depth exact equality in (4.11) belongs to the Euler family; it is not claimed for the exponential family (4.18).

## 5. Statistical upper bound

Let Q be the set of nonempty words of length at most N and $J=|Q|=\sum_{j=1}^N s^j$. For T≥2J, use $R=\lfloor T/J\rfloor$ independent shots at every word v∈Q, ignoring any remaining budget. Let $\widehat p(v)$ be the empirical mean. Put

$$
 Z=\max_{v\in Q}|\widehat p(v)-p_\Phi(v)|.
 \tag{5.1}
$$

Choose a unital channel library $\widehat\Phi$ minimizing $\max_{v\in Q}|p_\Theta(v)-\widehat p(v)|$. Such a minimizer exists: unital channel Choi matrices form a compact set, a finite product of these sets is compact, and each word probability is continuous in the entries. There are only finitely many possible empirical tables at fixed T, so any fixed choice of a minimizer for each table is a measurable estimator. We assert existence, not an efficient optimization algorithm.

The true library is feasible for comparison, so the minimum residual is at most Z, and

$$
 \max_{v\in Q}|p_{\widehat\Phi}(v)-p_\Phi(v)|\le2Z.
 \tag{5.2}
$$

The empty-word discrepancy is zero. Applying (1.4) to the true and fitted libraries gives a simultaneous bound over every target word:

$$
 \max_{|w|\le H}|p_{\widehat\Phi}(w)-p_\Phi(w)|
 \le\min\{1,2P_{2M}(H)Z\}.
 \tag{5.3}
$$

Independent Bernoulli sampling implies

$$
 \mathbb E Z^2\le\sum_{v\in Q}\mathbb E
       |\widehat p(v)-p_\Phi(v)|^2\le J/(4R).
 \tag{5.4}
$$

Since R≥T/(2J), the expected squared loss in (5.3) is at most

$$
 \min\{1,2J^2P_{2M}(H)^2/T\}.
 \tag{5.5}
$$

For $T\lt 2J$ the constant prediction 1/2 has loss at most 1/4; enlarging $C_{d,s}$ handles this regime because H≥1 and $T\lt 2J$. Equation (1.8) follows from the degree N polynomial bound. The construction does not require learning a channel in operator norm or recovering its internal realization.

A probability-one coverage claim is not inferred from (5.4). If desired, the separate union-bound estimate

$$
 \Pr\{Z>t\}\le2J e^{-2Rt^2}
 \tag{5.6}
$$

provides a finite-sample high-probability simultaneous certificate through (5.3). The minimax MSE statement does not need the logarithmic factor introduced by this confidence calculation.

## 6. Statistical lower bound, including adaptive designs

Use the fixed preparation and effect (4.9), and put the same Euler channel at every letter under each alternative. A word's distribution now depends only on its length. All queries of length less than N have identical distributions by (4.11). At length N the probability difference is $\delta_h=\kappa N!h^N$.

Both success probabilities lie in [1/4,3/4]. For p,q in this interval,

$$
 D_\mathrm{KL}(\operatorname{Bern}(p)\Vert\operatorname{Bern}(q))
 \le\frac{(p-q)^2}{q(1-q)}\le\frac{16}{3}(p-q)^2.
 \tag{6.1}
$$

The first inequality follows by bounding KL by the chi-squared divergence. Conditional on any previous transcript, an adaptive procedure has the same rule for choosing its next query under both hypotheses. Its chosen word has conditional KL at most $(16/3)\delta_h^2$. The chain rule, including any common random seed, therefore gives

$$
 D_\mathrm{KL}(\mathbb P_+^{(T)}\Vert\mathbb P_-^{(T)})
 \le\frac{16}{3}T(\kappa N!)^2h^{2N}.
 \tag{6.2}
$$

Select a>0 depending only on d so that

$$
 a\le[2(c+N)]^{-1},\qquad
 \frac{16}{3}(\kappa N!)^2a^{2N}\le\frac18,
 \qquad h=a\min\{H^{-1},T^{-1/(2N)}\}.
 \tag{6.3}
$$

Then (6.2) is at most 1/8, and Pinsker's inequality gives total variation at most 1/4. The target probabilities at H are separated, by the same lower bound as (4.17), by at least

$$
 D_H=\kappa2^{-N}a^Ne^{-1}
              \min\{1,H^N/\sqrt T\}.
 \tag{6.4}
$$

Any estimator of the target probability induces a test by choosing the nearer of the two target values. A wrong decision implies absolute estimation error at least $D_H/2$. The sum of the two testing error probabilities is at least one minus total variation, so the larger of the two squared risks is at least

$$
 \frac{D_H^2}{8}(1-\operatorname{TV})\ge\frac{3D_H^2}{32}.
 \tag{6.5}
$$

The maximum loss over all target words includes this one repeated-letter target. This proves (1.9), also for adaptive query selection, randomized procedures and arbitrary classical postprocessing. Since different preparations or measurements can reveal other channel directions, no version of (6.5) is asserted for experiments outside (1.7).

## 7. Why comparison with a scalar reference is different

The two-unknown-device problem should not be conflated with testing whether one device follows a prescribed scalar multiplication law. A simple structural case shows that the exponents can differ substantially.

**Proposition 5 (self-adjoint scalar calibration).** Let $R_a$ be self-adjoint contractions on a real Hilbert space and let z be unit. Define $a_a=\langle z,R_az\rangle$ and

$$
 \delta_a=\langle z,R_a^2z\rangle-a_a^2\ge0.
 \tag{7.1}
$$

For a word $w=(a_1,\ldots,a_n)$,

$$
 \left|\langle z,R_{a_n}\cdots R_{a_1}z\rangle
              -\prod_{j=1}^n a_{a_j}\right|
 \le\sum_{i\lt j}\sqrt{\delta_{a_i}\delta_{a_j}}
 \le\binom n2\max_a\delta_a.
 \tag{7.2}
$$

**Proof.** Relative to $z^\perp\oplus\mathbb Rz$ write $R_a$ with transverse block $B_a$, write vector $u_a$, read vector $u_a^{\mathsf T}$ and scalar $a_a$. Self-adjointness makes the two off-diagonal vectors equal, and $\delta_a=\|u_a\|^2$. For longitudinal states $t_j$ and transverse states $x_j$ starting at $t_0=1,x_0=0$, unroll the transverse recursion:

$$
 t_j-a_{a_j}t_{j-1}
 =\sum_{i\lt j}u_{a_j}^T B_{a_{j-1}}\cdots B_{a_{i+1}}
       u_{a_i}\,t_{i-1}.
 \tag{7.3}
$$

All transverse blocks are contractions and $|t_i|\le1$. Each term is at most $\sqrt{\delta_{a_i}\delta_{a_j}}$. Telescope the longitudinal recursion against the scalar product to obtain (7.2). □

This upper bound needs only each repeated two-letter experiment aa. Its quadratic power is necessary. On a qubit choose z perpendicular to $e_1$, put $u=(e_1+z)/\sqrt2$, and let $H_u=2uu^{\mathsf T}-I$ be a half-turn Bloch rotation. The random-unitary channel with Bloch matrix

$$
 R_p=(1-p)I+pH_u
 \tag{7.4}
$$

has a=1−p, δ=p² and $t_n=[1+(1-2p)^n]/2$. The binomial identity gives

$$
 t_n-a^n=\sum_{\substack{j\ge2\\j\ \mathrm{even}}}
       \binom njp^j(1-p)^{n-j}
 \ge\binom n2p^2(1-p)^{n-2}.
 \tag{7.5}
$$

For n≥2 take $p=\tfrac12\min\{n^{-1},\sqrt\epsilon\}$. Then δ≤ε, $(1-p)^{n-2}\ge e^{-1}$, and the difference is at least $e^{-1}\min\{1,n^2\epsilon\}/16$. A self-adjoint library relative to a scalar reference can therefore have a dimension-free quadratic horizon, while comparison of two self-adjoint unknown d-dimensional quantum channels still has the exponent N in Theorem 1. The assumptions and reference information are different.

## 8. Finite calibration in an arbitrary norm

The Hilbert structure permits the particularly simple constants in Theorem 3. The degree and finite depth persist in an arbitrary common contraction norm. This is necessary for treating channels with unrelated stationary states, since their natural common contraction norm is the trace norm on Hermitian matrices.

All spaces in this section are finite-dimensional real normed spaces. Let the transition maps $A_a$ be contractions in one common norm and let $B:U\to V$ and $C:V\to Y$ be arbitrary linear maps. Define the reachable and unobservable spaces as in (2.1)–(2.2), and let $r$ be the exact difference between their dimensions. Set

$$
 q_r=2^r,\qquad g_r=q_r+2,\qquad
 Q_r(n)=q_r\sum_{j=0}^{r-1}[q_rg_r]^j\binom{n+j}{j}.
 \tag{8.1}
$$

**Theorem 6 (normed-space finite-word inequality).** If $r=0$, the behavior is identically zero. If $r\ge1$ and

$$
 \max_{|v|\le r-1}\|CA_vB\|_{U\to Y}\le\epsilon,
$$

then every word of length $n$ satisfies

$$
 \|CA_wB\|_{U\to Y}\le Q_r(n)\epsilon.
 \tag{8.2}
$$

The constants in (8.1) are deliberately coarse. No equivalence constant between the given norm and a Euclidean norm, input or output normalization, smallest singular value, or polyhedral description of the unit ball enters this bound.

### 8.1. Quotients and a distance-adapted basis

The reachable space and its unobservable subspace $\mathscr K$ are invariant. Give the quotient $\mathscr V/\mathscr K$ its quotient norm. The induced transition is contractive because

$$
 \|[A_ax]\|=\inf_{k\in\mathscr K}\|A_ax+k\|
 \le\inf_{k\in\mathscr K}\|A_a(x+k)\|
 \le\|[x]\|.
 \tag{8.3}
$$

The output factors through the quotient since $C\mathscr K=0$. Its behavior is unchanged. Reachability, observability and the Hankel rank follow by the same exact reachability–observability factorization as in Section 2.1. We may therefore assume a reachable $r$-dimensional realization; orthogonal compression is unnecessary.

Construct subspaces $V_k=\operatorname{span}(e_1,\ldots,e_k)$. At step $k$, maximize distance to $V_{k-1}$ over the compact candidate set

$$
 \{Bu:\|u\|\le1\}\cup
 \{A_a(r_i e_i):a\in A,\ i\lt k\}.
 \tag{8.4}
$$

Call a maximizing candidate $c_k$ and its distance $r_k$. When $r_k>0$, choose a best approximation $v_k\in V_{k-1}$ and put

$$
 e_k=(c_k-v_k)/r_k.
 \tag{8.5}
$$

Best approximations exist in a finite-dimensional subspace: a minimizing sequence can be restricted to a bounded closed set, which is compact. It follows that

$$
 \|e_k\|=\operatorname{dist}(e_k,V_{k-1})=1.
 \tag{8.6}
$$

The old-candidate/new-candidate argument used in Section 2.2 still gives $r_1\ge\cdots\ge r_r>0$. Indeed old distances decrease, and a new candidate has norm at most the preceding scale by (8.6) and contractivity. A zero maximal distance would make the current space contain every input and invariant under every transition; reachability then makes it the whole space.

We need an elementary coordinate estimate. If $x=\sum_{j=1}^{l}\alpha_je_j$ and $i\le l$, then

$$
 |\alpha_i|\le2^{l-i}\operatorname{dist}(x,V_{i-1}).
 \tag{8.7}
$$

To prove it, fix $i$ and write $D=\operatorname{dist}(x,V_{i-1})$. For $k\ge i$, (8.6) and the triangle inequality give

$$
 |\alpha_k|
 =\operatorname{dist}\!\left(\sum_{j\le k}\alpha_je_j,V_{k-1}\right)
 \le D+\sum_{j>k}|\alpha_j|.
$$

Descending induction yields $|\alpha_k|\le2^{l-k}D$, including (8.7). This is a bound on finite-dimensional coordinates, not a claim that a metric projection is linear or contractive.

### 8.2. Short-word coefficient bounds

For $i\lt k$, every chosen candidate obeys

$$
 \operatorname{dist}(c_k,V_{i-1})\le r_i.
 \tag{8.8}
$$

A candidate already present at step $i$ satisfies the old maximum bound. A candidate introduced later as $A_a(r_je_j)$, $j\ge i$, has norm at most $r_j\le r_i$. Since $\|c_k-v_k\|=r_k\le r_i$, (8.8) gives $\operatorname{dist}(v_k,V_{i-1})\le2r_i$. Write $v_k=\sum_{i\lt k}\beta_ie_i$ and apply (8.7):

$$
 |\beta_i|\le2^{k-i}r_i\le q_r r_i.
 \tag{8.9}
$$

Equation (8.5) becomes a combination of the candidate $c_k$ and earlier scaled basis vectors, with normalized coefficients bounded by $q_r$. Inductively, $r_ke_k$ is a linear combination of input-word vectors $A_vBu$, with $\|u\|\le1$ and $|v|\le k-1$, whose absolute coefficient sum is at most $g_r^{k-1}$. The initial coefficient sum is one; for $k\ge2$ an upper bound is

$$
 g_r^{k-2}+q_r\sum_{i=1}^{k-1}g_r^{i-1}
 \le g_r^{k-1},
 \tag{8.10}
$$

because $g_r=q_r+2$. Thus the hypothesis of Theorem 6 implies

$$
 \|Ce_k\|\le\epsilon g_r^{k-1}/r_k.
 \tag{8.11}
$$

### 8.3. Distance propagation without orthogonal projections

For a reached state $x_n=A_{a_n}\cdots A_{a_1}Bu$, with $\|u\|\le1$, define

$$
 z_k(n)=\operatorname{dist}(x_n,V_{k-1})/r_k.
 \tag{8.12}
$$

The candidate maximum gives $z_k(0)\le1$. Choose a best approximation $v\in V_{k-1}$ to $x_n$ and write $v=\sum_{i\lt k}\alpha_i e_i$. Applying (8.7) to $v$ and using nested subspaces gives

$$
 \begin{aligned}
 |\alpha_i|
 &\le2^{k-1-i}\operatorname{dist}(v,V_{i-1})\\
 &\le2^{k-1-i}\bigl[\operatorname{dist}(x_n,V_{i-1})
                       +\operatorname{dist}(x_n,V_{k-1})\bigr]\\
 &\le q_r r_i z_i(n).
 \end{aligned}
 \tag{8.13}
$$

The distance to a linear subspace is subadditive. Contractivity of $A_a$ controls $A_a(x_n-v)$ by the best-approximation error itself, without introducing a projection norm. Each earlier basis direction has $\operatorname{dist}(A_ae_i,V_{k-1})\le r_k/r_i$ by (8.4). Consequently

$$
 z_k(n+1)\le z_k(n)+q_r\sum_{i\lt k}z_i(n).
 \tag{8.14}
$$

Put $y_k(n)=z_k(n)/q_r^{k-1}$. For $i\lt k$, $q_r^{1+i-k}\le1$, so $y_k(n+1)\le\sum_{i\le k}y_i(n)$ and $y_k(0)\le1$. The binomial induction from (2.14) gives

$$
 z_k(n)\le q_r^{k-1}\binom{n+k-1}{k-1}.
 \tag{8.15}
$$

Finally, applying (8.7) to $x_n$ in the full basis bounds its $k$th coordinate by $q_r r_kz_k(n)$. Combine this with (8.11) and (8.15), sum over the coordinates, and take the supremum over unit inputs to obtain (8.2). This completes Theorem 6.

### 8.4. The joint spectral-radius boundary

Uniform polynomial growth of matrix products at joint spectral radius one is already available in the September 2026 manuscript [16]. We do not claim that product-growth theorem or its associated conjecture resolution as new. Here we establish a bound from short input–output observations; Section 8.5 makes the reduction to the known product bound explicit.

The same conclusion holds even if no single norm makes the original transitions contractive. Fix any reference operator norm and define

$$
 a_n=\max_{|w|=n}\|A_w\|,\qquad a_0=1,\qquad
 \rho_\mathrm{joint}=\inf_{n\ge1}a_n^{1/n}.
 \tag{8.16}
$$

Submultiplicativity makes this infimum the usual joint spectral radius (with value zero when all products of some fixed length vanish). We include the growth argument needed here. If $\rho_\mathrm{joint}\le1$ and $\beta>1$, choose $m$ with $a_m\lt \beta^m$. Writing $n=qm+j$, $0\le j\lt m$, gives

$$
 a_n\le a_m^q a_j\le C_\beta\beta^n,
 \qquad C_\beta=\max_{0\le j\lt m}a_j\beta^{-j}.
 \tag{8.17}
$$

This also covers $a_m=0$. The norm

$$
 \|x\|_\beta=\sup_w\beta^{-|w|}\|A_wx\|
 \tag{8.18}
$$

is finite, contains the empty-word lower bound $\|x\|$, and satisfies $\|A_ax\|_\beta\le\beta\|x\|_\beta$. Apply Theorem 6 to the transitions $A_a/\beta$ in this norm. Scaling each word by a nonzero number changes neither the reachable space nor the unobservable subspace, so the behavior rank remains $r$. The short outputs have norm at most $\epsilon$ because $\beta^{-|v|}\le1$. Therefore

$$
 \|CA_wB\|\le\beta^{|w|}Q_r(|w|)\epsilon.
$$

The constant $Q_r$ does not depend on $\beta$ or the distortion of (8.18). Letting $\beta\downarrow1$ proves (8.2) for every finite library with $\rho_\mathrm{joint}\le1$. Thus the finite-word certificate extends to the full joint spectral-radius boundary, including marginally stable systems without a common exact contraction norm. No efficient test for this hypothesis is asserted. If the joint spectral radius is greater than one, even a one-dimensional single-letter system can amplify errors exponentially, so this larger scope still has a material growth hypothesis.

### 8.5. Relation to existing uniform product bounds

The publicly posted proof [16, Theorem 1] controls the full norm of every matrix product from dimension, a generator-norm bound and joint spectral radius. It contains no short-observation hypothesis. Nevertheless its result, combined with the calibrated basis above, provides another route to the order in (8.2); the resulting relation must be acknowledged when assessing the new method.

Let $T$ have columns $r_ie_i$. By (8.7), the $k$th coordinate of $T^{-1}x$ has magnitude at most $2^{r-k}\operatorname{dist}(x,V_{k-1})/r_k$. For a column $A_a(r_ie_i)$, if $i\lt k$ the candidate maximum bounds this distance by $r_k$; if $i\ge k$ its full norm is at most $r_i\le r_k$. Every entry of $T^{-1}A_aT$ is therefore at most $2^{r-1}$ in magnitude. The same estimate bounds every coordinate of $T^{-1}Bu$ for a unit input. Finally (8.11) gives $\|C(r_ie_i)\|\le g_r^{i-1}\epsilon$. Thus

$$
 \|T^{-1}A_aT\|_2\le r2^{r-1},\quad
 \|T^{-1}B\|_{U\to\ell^2}\le\sqrt r\,2^{r-1},\quad
 \|CT\|_{\ell^2\to Y}\le\sqrt r\,g_r^{r-1}\epsilon.
 \tag{8.19}
$$

The joint spectral radius is unchanged by similarity. Applying the known uniform product estimate to this transformed library yields a bound of order $C_r(n+1)^{r-1}\epsilon$; for radius strictly below one one may adjoin the identity when using its radius-one formulation. The same limiting-norm argument treats the boundary case. Our distance propagation supplies a direct self-contained proof with the explicit $Q_r$, but the order is not independent of this prior product-growth theory once the calibrated basis is constructed. The physical sharpness and fixed-probe statistical claims still require the separate channel constructions and experiment analysis.

## 9. Arbitrary quantum channels and the extra calibration degree

We now remove unitality and all common-stationary-state assumptions. The preparation, measurement, reset and memory assumptions remain those in Section 1.1. Let $\Phi,\Psi$ be arbitrary completely positive trace-preserving channel libraries on the same $d$-dimensional system. Put

$$
 K=2d^2-2=2M.
 \tag{9.1}
$$

**Theorem 7 (sharp calibration for all channels).** Let $d\ge2$. If $\epsilon_K=\max_{|v|\le K}|p_\Phi(v)-p_\Psi(v)|$, then every length-$n$ word satisfies

$$
 |p_\Phi(w)-p_\Psi(w)|\le\min\{1,Q_{2d^2-1}(n)\epsilon_K\}.
 \tag{9.2}
$$

There is one explicit fixed probe with $\rho_*=I/d$ and $I/4\le E_*\le3I/4$, and a constant $c_d>0$, such that for every integer $H\ge2K$ and $0\le\epsilon\le1$ a pair of single-channel libraries has $\epsilon_K\le\epsilon$ and

$$
 |p_+(H)-p_-(H)|\ge c_d\min\{1,H^K\epsilon\}.
 \tag{9.3}
$$

For every sufficiently small positive construction parameter the same family agrees exactly through length $K-1$ and first disagrees at length $K$. Thus both the depth and the horizon power are sharp for the full channel class. Repeating each channel at every letter extends the lower bound to every nonempty alphabet.

**Theorem 8 (all-channel short-experiment risk).** Define $\mathcal R^\mathrm{all}_{d,s,\rho,E}(T,H)$ as in (1.7), now taking the supremum over all CPTP libraries and permitting queried words of length at most $K$. For fixed $d\ge2,s\ge1$, all integer $H\ge2K,T\ge1$, and every probe,

$$
 \mathcal R^\mathrm{all}_{d,s,\rho,E}(T,H)
 \le C_{d,s}\min\{1,H^{2K}/T\}.
 \tag{9.4}
$$

For the explicit probe in Theorem 7,

$$
 \mathcal R^\mathrm{all}_{d,s,\rho_*,E_*}(T,H)
 \ge c_d\min\{1,H^{2K}/T\}.
 \tag{9.5}
$$

The full-class squared-risk exponent is therefore $2K=4d^2-4$. As in Theorem 2, this is a statistical existence statement with dimension- and alphabet-dependent constants, under a fixed-probe short-experiment interface. It is not an unrestricted tomography bound.

### 9.1. A common trace-norm representation

A positive trace-preserving map is contractive for the trace norm on Hermitian matrices. Indeed, for the positive and negative parts $X=X_+-X_-$,

$$
 \|\Phi(X)\|_1\le\|\Phi(X_+)\|_1+\|\Phi(X_-)\|_1
 =\operatorname{tr}X_++\operatorname{tr}X_-=\|X\|_1.
 \tag{9.6}
$$

On pairs of Hermitian matrices use $\|(X,Y)\|=\|X\|_1+\|Y\|_1$. The difference realization with input $(\rho,\rho)$, transitions $\Phi_a\oplus\Psi_a$, and readout $\operatorname{tr}[E(X-Y)]$ is contractive. It lies in the invariant subspace

$$
 \mathscr Z=\{(X,Y):\operatorname{tr}X=\operatorname{tr}Y\},
 \qquad \dim_{\mathbb R}\mathscr Z=2d^2-1.
 \tag{9.7}
$$

Apply Theorem 6 and the monotonicity of $Q_r(n)$ with respect to integer $r$. This proves (9.2). There is no appeal to a common Euclidean contraction norm or a simultaneous equilibrium. The polynomial degree is $2d^2-2$.

### 9.2. Two physical channels with different equilibria

Fix an orthonormal traceless Hermitian basis $F_0,\ldots,F_{M-1}$. Let

$$
 c=8dM^2,\qquad t_0=0,\qquad t_j=c+j\quad(1\le j\le K),
 \tag{9.8}
$$

and define the interpolation weights

$$
 u_j=\left[\prod_{\ell\ne j}(t_j-t_\ell)\right]^{-1},
 \qquad \eta_j=u_j/u_0,\qquad
 L=\sum_{j=1}^K|\eta_j|.
 \tag{9.9}
$$

Since $K$ is even, $u_0=(\prod_{j=1}^K t_j)^{-1}>0$, $\eta_0=1$, and $\operatorname{sgn}\eta_j=(-1)^j$. Put

$$
 \tau=\frac{c}{16d\sqrt M(c+K)L},\qquad
 Z=\frac1{\sqrt M}\sum_{i=0}^{M-1}F_i,
 \quad \rho_*=I/d,\quad E_*=I/2+Z/4.
 \tag{9.10}
$$

The state is full rank and $\|Z\|_\mathrm{HS}=1$, so $I/4\le E_*\le3I/4$. These choices depend only on $d$ and the fixed basis.

For the plus channel assign $j_i=2i+1$; for the minus channel assign $j_i=2i+2$. In either case set

$$
 b_i=j_i,\qquad
 v_i=4\sqrt M\,\tau|\eta_{j_i}|t_{j_i}/c,
 \qquad V=\sum_i v_iF_i.
 \tag{9.11}
$$

The normalization ensures

$$
 \|V\|_\mathrm{op}\le\|V\|_\mathrm{HS}\le\sum_i|v_i|
 \le\frac{4\sqrt M\tau(c+K)L}{c}=\frac1{4d}.
 \tag{9.12}
$$

Define the complex-linear map

$$
 \Xi_{b,V}(X)=\operatorname{tr}(X)(I/d+V)
       -\frac1c\sum_i b_i\operatorname{tr}(F_iX)F_i.
 \tag{9.13}
$$

Its unnormalized Choi matrix is

$$
 J(\Xi_{b,V})=I\otimes I/d+I\otimes V
             -\frac1c\sum_i b_i F_i^{\mathsf T}\otimes F_i.
 \tag{9.14}
$$

Since $\|F_i\|_\mathrm{op}\le1$ and $b_i\le K$, the final perturbation has operator norm at most $MK/c=1/(4d)$. Equation (9.12) and the lowest eigenvalue $1/d$ of the first term therefore imply $J(\Xi_{b,V})\ge I/(2d)>0$. The Choi criterion [12, Chapter 2] proves complete positivity. Trace preservation follows directly from $\operatorname{tr}V=\operatorname{tr}F_i=0$. Thus $\Xi_{b,V}$ is a channel; the affine term makes it non-unital.

For $0\le h\le1/(c+K)$, let

$$
 S_{b,V}(h)=(1-ch)\operatorname{Id}+ch\Xi_{b,V}.
 \tag{9.15}
$$

This is a convex mixture of channels. Its traceless-coordinate recursion, starting from $\rho_*$, is

$$
 x_{i,n+1}=(1-ht_{j_i})x_{i,n}+chv_i,\qquad x_{i,0}=0.
 \tag{9.16}
$$

Therefore the two fixed-probe probabilities satisfy

$$
 p_\pm(n)=\frac12+\tau\sum_{j\in J_\pm}|\eta_j|
                          [1-(1-ht_j)^n],
 \tag{9.17}
$$

where $J_+$ and $J_-$ are respectively the odd and positive even indices. Every response lies in $[1/4,3/4]$ because this is the spectral interval of the effect.

### 9.3. Interpolation cancellation and the sharp modulus

For a polynomial $f$ of degree at most $K$, Lagrange interpolation shows that its leading coefficient of degree $K$ is $\sum_j u_jf(t_j)$. Consequently

$$
 \sum_{j=0}^K\eta_j t_j^n=0\ (0\le n\lt K),
 \qquad \sum_{j=0}^K\eta_j t_j^K=1/u_0.
 \tag{9.18}
$$

In particular $\sum_{j\ge1}\eta_j=-1$. Subtracting (9.17), using the signs of the weights, gives

$$
 \Delta_h(n)=p_+(n)-p_-(n)
       =\tau\sum_{j=0}^K\eta_j(1-ht_j)^n.
 \tag{9.19}
$$

It vanishes for $n\lt K$. At $n=K$, the leading coefficient of $(1-ht)^K$ is $h^K$ because $K$ is even, and hence

$$
 \Delta_h(K)=A_dh^K,
 \qquad A_d=\tau/u_0>0.
 \tag{9.20}
$$

For integer $n\ge K$, let $P$ be the degree-$K$ interpolation polynomial of $f(t)=(1-ht)^n$ at $t_0,\ldots,t_K$. The function $f-P$ has $K+1$ distinct zeros. Repeated Rolle's theorem gives a point $\xi\in[0,c+K]$ such that $f^{(K)}(\xi)=P^{(K)}=K!\sum_j u_jf(t_j)$. Thus

$$
 \Delta_h(n)=A_d\binom nK h^K(1-h\xi)^{n-K}.
 \tag{9.21}
$$

The existence of $\xi$ is used only to infer the uniform inequalities

$$
 A_d\binom nK h^K[1-h(c+K)]^{n-K}
 \le\Delta_h(n)\le A_d\binom nK h^K.
 \tag{9.22}
$$

Take $a>0$ depending only on $d$ with $a\le[2(c+K)]^{-1}$ and $A_da^K\le1$, and put $h=a\min\{H^{-1},\epsilon^{1/K}\}$. For $\epsilon=0$ use $h=0$. All short-word discrepancies are zero before depth $K$ and are $A_dh^K\le\epsilon$ at that depth. For $H\ge2K$,

$$
 \binom HK\ge\frac{(H/2)^K}{K!},\qquad
 [1-h(c+K)]^{H-K}\ge e^{-1}.
$$

Substitution in (9.22) proves (9.3), with $c_d=A_da^K2^{-K}e^{-1}/K!$. This also proves the exact-depth obstruction.

For each fixed $h>0$, all traceless eigenvalues are strictly below one. Each channel has a unique stationary state $\sigma_\pm=I/d+\sum_i(cv_i/t_{j_i})F_i$. Its traceless perturbation has operator norm at most $\sum_i v_i\le1/(4d)$, so $\sigma_\pm\ge3I/(4d)$: both equilibria are faithful. The response difference nevertheless tends to $\tau$ as $n\to\infty$. Thus the two equilibria have different readouts and cannot be a common stationary state. This identifies the feature excluded by Corollary 4. Also $\|S_{b,V}(h)-\operatorname{Id}\|_\diamond\le2ch$, so weak per-use noise does not remove the obstruction.

### 9.4. Matching statistical risk

For the upper bound, replace $N$ by $K$ in Section 5 and fit over the compact set of all CPTP Choi matrices. If $J=\sum_{j=1}^{K}s^j$ settings are sampled, the same argument gives risk at most

$$
 \min\{1,2J^2 Q_{2d^2-1}(H)^2/T\}
$$

when $T\ge2J$, with the constant predictor covering smaller budgets. The degree of $Q_{2d^2-1}$ is $K$, proving (9.4).

For the lower bound, give every letter the same channel from (9.15) under each hypothesis. Every query of length below $K$ has identical outcome distributions; at length $K$ the gap is $A_dh^K$. The fixed effect ensures Bernoulli parameters in $[1/4,3/4]$. The adaptive KL chain-rule argument of Section 6 therefore bounds transcript divergence by $(16/3)T A_d^2h^{2K}$. Choose $a\le[2(c+K)]^{-1}$ also satisfying $(16/3)A_d^2a^{2K}\le1/8$, and use

$$
 h=a\min\{H^{-1},T^{-1/(2K)}\}.
 \tag{9.23}
$$

Equation (9.22) separates the target probabilities by a constant times $\min\{1,H^K/\sqrt T\}$, while total variation is at most $1/4$. The same nearest-target test proves (9.5). This completes Theorems 7 and 8.

The dichotomy is exact: allowing unrelated equilibria costs one additional universally necessary calibration depth, one power of deterministic horizon amplification, and two powers in the squared-risk shot requirement. This compares worst cases within two specified classes and does not claim every non-unital device is harder than every unital one.

## 10. Reproducibility, attribution and limits

The finite diagnostic program supplied with this manuscript checks binomial weight normalization, exact cancellation through depth N−1, the first nonzero finite difference, and the positive long-depth inequalities in several dimensions using rational arithmetic. Separate floating-point channel checks test Hermiticity, trace preservation, unitality and Choi positivity for explicit low-dimensional instances. These checks detect implementation errors; the all-dimensional claims follow from the proofs, not from a finite computation. Additional exact tests check the unequal-node interpolation construction, and normed-space diagnostics cover non-Euclidean unit balls.

The finite-word proof is a scaled reachable-space argument. Exact reachable/observable quotients and Hankel rank belong to realization theory; classical one-letter Turán estimates and finite-difference obstructions belong to earlier extrapolation theory. Haar channel realization and the elementary statistical testing inequalities are likewise prior tools. The calibration results established in Sections 1--9 comprise the behavioral inequality under arbitrary noncommuting switching through the joint spectral-radius boundary (including its explicit relationship to the prior product-growth theorem in Section 8.5), the sharp all-dimensional physical distinction between general channels and a shared-equilibrium subclass, and the resulting matching risks for the specified fixed-probe short-circuit protocols. The distance-based argument is needed to pass from Hilbert contractions to all normed contractions; Euclidean norm equivalence alone would insert a factor at each time step and would not yield the stated polynomial. The detailed same-problem literature comparison accompanying this manuscript records accessible versions and remaining access limitations; the present search does not establish worldwide priority.

The following scope distinctions are necessary. The experiment is scalar and reset-based; it does not identify a complete channel. Gate errors are independent across uses. The general physical upper class consists of all fixed memoryless CPTP libraries; unitality or a common faithful stationary state improves the depth and exponent by one, as explicitly proved. A small empirical numerical rank is not substituted for exact behavioral rank. High-dimensional constants and the number of calibration settings are not optimized. The minimax lower bound uses a particular fixed full-rank probe, so it does not apply to a degenerate probe or to unrestricted tomography. The deterministic and statistical theorems are finite-horizon statements; they do not give a vanishing uniform error over all unbounded word lengths for ε>0. Formal proof-assistant verification and external peer review have not been completed.

## 11. Observable certificates for stable anchor predictors

### 11.1. Precise input, output, and inherited ingredient

Let $\Phi=(\Phi_a:a\in A)$ be an unknown library of CPTP maps on $d\times d$
matrices, $d\ge2$, with the experiment interface of Section 1.1: reset to one state $\rho$, apply a word in application order, and
measure one binary effect $E$. Write
$$
p(w)=\operatorname{tr}(E\Phi_w(\rho)),\qquad
M=d^2-1,\quad L=M-1 .
$$
For concatenation $uv$, the word $u$ is applied first:
$\Phi_{uv}=\Phi_v\Phi_u$. No intermediate measurement, ancilla, alternate
preparation, or access to a latent state is used.

Choose a finite ordered set of anchor words
$P=(p_0,\ldots,p_{r-1})$, with $p_0=\varnothing$. Let
$$
 \mathcal{V}_L=\{v:|v|\le L\},\quad J_L=\sum_{\ell=0}^L s^\ell,\quad s=|A|.
$$
The measured word set is the union, with repeated words measured only once,
$$
 \mathcal{W}(P)=\{p_jv,\ p_jav:
             0\le j\lt r,\ a\in A,\ v\in\mathcal{V}_L\}.
\tag{C1}
$$
It has at most $r(1+s)J_L$ words. If anchor depth is at most $B$, the largest
query depth is $B+M$. Thus $B\le M$ fits the all-CPTP calibration depth $2M$, and
$B\le M-1$ fits the unital calibration depth $2M-1$.

For each measured word $u$, the input supplies $\widehat p(u)\in[0,1]$ and a
simultaneous error radius $\eta$:
$$
 \mathcal{E}_\eta=\{\ |\widehat p(u)-p(u)|\le\eta
                       \text{ for every }u\in\mathcal{W}(P)\ \}.
\tag{C2}
$$
The theorem below is deterministic on this event. A finite-sample and
data-dependent-selection construction is given in Section 11.5.

Use row vectors
$$
 y_v=(p(p_jv))_{j=0}^{r-1},\qquad
 z_{a,v}=(p(p_jav))_{j=0}^{r-1}.
\tag{C3}
$$
Hats denote their empirical versions. The readout is $g=y_\varnothing$.

The only inherited analytical ingredient is the finite-word inequality of Theorem 6 in Section 8. For a single contraction library on
an at-most-$M$-dimensional real normed space, with arbitrary input map $B$
and scalar output $C$,
$$
 \max_{|v|\le M-1}\|C A_v B\|\le\delta
 \quad\Longrightarrow\quad
 \|C A_w B\|\le Q_M(|w|)\delta,
$$
where, with $q=2^M$, $g=q+2$,
$$
 Q_M(k)=q\sum_{j=0}^{M-1}[qg]^j {k+j\choose j}.
\tag{C4}
$$
An actual smaller behavior rank is allowed by that theorem but is NOT inferred
from noisy data here. Define the slightly tighter known function
$$
 F_M(k)=
 \begin{cases}
 1,&0\le k\le M-1,\\
 Q_M(k),&k\ge M,
 \end{cases}
 \qquad
 S_M(H)=\sum_{k=0}^{H-1}F_M(k).
\tag{C5}
$$
Then $S_M(H)=O_M((H+1)^M)$. An entirely explicit upper expression is
$$
 S_M(H)\le q\sum_{j=0}^{M-1}[qg]^j {H+j\choose j+1}.
\tag{C6}
$$
The new construction does not claim C4 or matrix-product growth as new.

**Sharper coefficient for qubits and known Hilbert-contracting classes.**
For $d=2$, every traceless Hermitian matrix has eigenvalues $\lambda,-\lambda$,
so $\|X\|_1=\sqrt2\|X\|_\mathrm{HS}$. Therefore trace-norm contraction of
every CPTP map on this subspace is exactly Hilbert--Schmidt contraction.
For ALL qubit CPTP libraries, replace $Q_M(k)$ throughout by the inherited
Hilbert polynomial $P_M(k)=\sum_{j=0}^{M-1}3^j{k+j\choose j}$.
This is not a unitality assumption. The same replacement is valid in a
promised unital class in any dimension, and in the promised common-faithful-
equilibrium class by the similarity/weighted-Hilbert argument of Corollary 4.
For qubits $M=3$, retaining the exact-suffix override in C5 gives
$$
 S_3(H)=H+3{H+1\choose2}+9{H+2\choose3}-108,\qquad H\ge3.
\tag{C6q}
$$
For $H=0,1,2$ it is respectively $0,1,2$. In particular $S_3(6)=465$.
The standalone checker uses this improvement automatically only when $d=2$;
it does not infer unitality or a common equilibrium from a noisy table.

### 11.2. A semidefinite fit with signed transitions

Define the fixed, known predictor class
$$
 \mathcal{T}_r=\{(T_a)_{a\in A}:
             T_a^\top T_a\preceq I_r,\quad
             \mathbf{1}^\top T_a=\mathbf{1}^\top\}.
\tag{C7}
$$
The matrices may have negative entries. The class is nonempty: all identities
are feasible, as are the rank-one matrices
$P_0=\mathbf{1}\mathbf{1}^\top/r$. For a supplied table solve
$$
 \widehat\delta_P=
 \min_{T\in\mathcal{T}_r}
 \max_{a\in A,\ v\in\mathcal{V}_L}
       \|\widehat z_{a,v}-\widehat y_vT_a\|_2 .
\tag{C8}
$$
Each constraint in C8 is a second-order-cone constraint in the matrix entries.
The contraction constraint is the linear matrix inequality
$$
 \begin{pmatrix}I&T_a\\T_a^\top&I\end{pmatrix}\succeq0 .
\tag{C9}
$$
Consequently C8 is a convex semidefinite program, not nonlinear CPTP model
fitting and not a pseudoinverse of a Hankel matrix. The feasible set is compact,
so the minimum exists. In actual computation an exactly verified feasible
candidate with objective at most $\widehat\delta_P+\xi$, $\xi\ge0$, suffices.
The certificate itself remains valid for ANY feasible candidate, even when
optimality or a solver gap is unavailable.

The returned model is the finite matrix evaluator
$$
 \widehat f_T(w)=
 \operatorname{clip}_{[0,1]}
 \left(\widehat y_\varnothing T_{a_n}\cdots T_{a_1}e_0\right).
\tag{C10}
$$
It takes $O(|w|r^2)$ arithmetic operations per word and stores $s$ matrices
and one readout. The result is an evaluator for all words, rather than an
explicit exponentially large list of their values.

#### Theorem C1: completely observable, simultaneous certificate

For every actual CPTP library $\Phi$, every anchor set $P$ containing the
empty word, and every data-dependent feasible choice $T\in\mathcal{T}_r$, define
the *computed* residual
$$
 d_\mathrm{obs}(T)=\max_{a,v}
             \|\widehat z_{a,v}-\widehat y_vT_a\|_2.
$$
On C2, simultaneously for every word $|w|\le H$,
$$
 |\widehat f_T(w)-p(w)|
 \le \min\{1,\ \sqrt r\,\eta+
            [d_\mathrm{obs}(T)+2\sqrt r\,\eta]S_M(H)\}.
\tag{C11}
$$
The same event supports all integer horizons, every feasible matrix candidate,
and every anchor set whose required words belong to the measured table.
No latent anchor state, Gram matrix, inverse singular value, exact-rank test,
or true-system representation is an input to this certificate.

**Proof.** For the proof only, define the unknown linear map
$$
 S:\mathbb R^r\longrightarrow\operatorname{Herm}_d,\quad
 Se_j=\rho_j:=\Phi_{p_j}(\rho).
$$
All $\rho_j$ have trace one. For each letter put
$$
 R_a=\Phi_a S-ST_a .
\tag{C12}
$$
The mass constraint gives
$\operatorname{tr}(R_ax)=
 \mathbf{1}^\top x-\mathbf{1}^\top T_ax=0$.
Thus every residual lies in the $M$-dimensional traceless Hermitian space.
Every CPTP map is a contraction for trace norm on this space: a Hermitian
Jordan decomposition $X=X_+-X_-$ gives
$$
 \|\Phi(X)\|_1\le
 \operatorname{tr}\Phi(X_+)+\operatorname{tr}\Phi(X_-)=\|X\|_1.
$$
This argument does not need unitality or a common equilibrium.

The observable residual identity, with the stated word order, is
$$
 \operatorname{tr}(E\Phi_v R_a)=z_{a,v}-y_vT_a .
\tag{C13}
$$
A row error bounded entrywise by $\eta$ has Euclidean norm at most
$\sqrt r\,\eta$. Since $\|T_a\|_2\le1$, C2 and C13 imply
$$
 \max_{a,|v|\le L}
 \|\,\operatorname{tr}(E\Phi_vR_a)\,\|_{\ell^2\to\mathbb R}
 \le d_\mathrm{obs}(T)+2\sqrt r\,\eta=:\delta .
\tag{C14}
$$
Apply C4 to the one true library $\Phi$, the input map $R_a$, and the output
$\operatorname{tr}(E\,\cdot)$ on traceless Hermitian space. For every suffix
$u$,
$$
 \|\operatorname{tr}(E\Phi_uR_a)\|_{\ell^2\to\mathbb R}
 \le F_M(|u|)\delta .
\tag{C15}
$$
If the reachable quotient has dimension $b\lt M$, the hypotheses through $L$
include those through $b-1$, and monotonicity $Q_b\le Q_M$ justifies the
same displayed bound.

For $w=(a_1,\ldots,a_n)$, write
$x_t=T_{a_t}\cdots T_{a_1}e_0$, $x_0=e_0$, and
$e_t=\Phi_{a_t}\cdots\Phi_{a_1}(\rho)-Sx_t$.
The empty anchor gives $e_0=0$, and C12 yields
$$
 e_t=\Phi_{a_t}e_{t-1}+R_{a_t}x_{t-1},\qquad \|x_t\|_2\le1.
$$
Iterating this equality and applying C15 gives
$$
 |\operatorname{tr}(Ee_n)|
 \le\delta\sum_{t=1}^nF_M(n-t)\|x_{t-1}\|_2
 \le\delta S_M(n).
\tag{C16}
$$
Finally, the readout error
$|(\widehat y_\varnothing-y_\varnothing)x_n|$
is at most $\sqrt r\,\eta$. Clipping cannot increase distance from a number
in $[0,1]$. Monotonicity of $S_M$ proves C11. All choices in the argument
were arbitrary on the same table event, proving simultaneous validity. $\square$

#### Theorem C2: exact restricted-family oracle

Define the population closure residual on the same selected anchor family
$$
 \delta_P^\star=\min_{T\in\mathcal{T}_r}
              \max_{a,v}\|z_{a,v}-y_vT_a\|_2.
\tag{C17}
$$
On C2,
$$
 |\widehat\delta_P-\delta_P^\star|\le2\sqrt r\,\eta.
\tag{C18}
$$
If the fit has verified objective gap $\xi$, its error is at most
$$
 \min\{1,\sqrt r\,\eta+
       [\delta_P^\star+4\sqrt r\,\eta+\xi]S_M(H)\}.
\tag{C19}
$$

**Proof.** For every fixed feasible $T$, the absolute difference between the
empirical and population maximum residual is at most $2\sqrt r\,\eta$, by
the same triangle inequality as C14. Taking the infimum preserves this bound.
Insert the resulting objective bound in C11. $\square$

This is adaptation to an *observable stable-anchor approximation family*.
It is not oracle adaptation to every process of small Hankel rank. In
particular, a noisy table does not establish an upper bound on exact rank.
For any finitely many fitted anchor sets, the algorithm may select the
smallest COMPUTED right side of C11 after observing the same data. Its
simultaneous validity requires no additional sample split.

### 11.3. What the signed condition permits, and what it does not

A useful algebraic fact avoids hidden solver conditions.

#### Lemma C3: reduction to the centered subspace

A real matrix satisfies C7 if and only if
$$
 T=P_0+Z,\qquad Z\mathbf{1}=0,\quad \mathbf{1}^\top Z=0,\quad \|Z\|_2\le1.
\tag{C20}
$$

**Proof.** The mass constraint is $T^\top\mathbf{1}=\mathbf{1}$. If $\|T\|_2\le1$,
then $I-TT^\top\succeq0$. Its quadratic form at $\mathbf{1}$ is zero, so
$(I-TT^\top)\mathbf{1}=0$; hence $T\mathbf{1}=\mathbf{1}$. The orthogonal decomposition
$\mathbb R^r=\operatorname{span}\{\mathbf{1}\}\oplus\mathbf{1}^\perp$ therefore makes
$T$ the direct sum of the identity and a contraction. This is exactly C20.
The converse follows from the same orthogonal decomposition. $\square$

Thus all signed-Hilbert models have the common coefficient center
$\mathbf{1}/r$. This is a restriction of the fitted witness class. We do not
assert that every arbitrary CPTP library has a zero-residual representation
in this class. The certificate is sound for every true CPTP library, while
its numerical usefulness is data dependent.

The signed class is strictly richer than convex combinations of these
anchors. The latter can nevertheless be used in parallel and is sometimes
more suitable for nonunital dynamics with different equilibria.

#### Proposition C4: stochastic LP companion

Replace C7 by $T_a\ge0,\ \mathbf{1}^\top T_a=\mathbf{1}^\top$, and C8 by the
maximum absolute entry of the residual. This is a linear program. The same
proof in coefficient $\ell^1$ norm gives
$$
 |\widehat f_T(w)-p(w)|
 \le\min\{1,\eta+[d_\mathrm{obs}^{(+)}(T)+2\eta]S_M(H)\},
\tag{C21}
$$
and the population-residual oracle uses $\delta_P^{(+)\star}+4\eta+\xi$.
The LP and signed-SDP certificates can be compared and the smaller selected
on one event. Neither family is claimed to contain the other in every
dimension: C7 additionally has a common coefficient center, whereas general
stochastic matrices need not.

The existence of residual convex-hull learning, nonnegative constraints,
signed predictive-state coordinates, and stable-system semidefinite fitting
are prior ideas. The specific guarantee proved here is the finite observation-only residual certificate for arbitrary
unknown CPTP behavior, its noise-uniform selection validity, and the concrete
stable signed construction below.

### 11.4. Coherent rotations and finite convex-anchor separation

Take $d=2$, choose $q=1/2$, and set
$$
 \rho=\tfrac12(I+q\sigma_x),\qquad
 E=\tfrac12I+\tfrac14\sigma_x.
\tag{C22}
$$
The preparation is full rank and the effect has eigenvalues $1/4,3/4$.
Every letter is a unitary rotation about the $z$ axis. The library contains
$b$, of Bloch angle $2\pi/3$, and $a$, of angle $\theta$ with
$\theta/(2\pi)$ irrational. One explicit choice is
$\cos\theta=3/5,\sin\theta=4/5$. Its irrationality follows because otherwise
$e^{i\theta}$ would be a root of unity and
$2\cos\theta=6/5$ a rational algebraic integer, which it is not.

For anchor words $P=(\varnothing,b,b^2)$, write
$\phi_j=2\pi j/3$. Define
$$
 T(t)_{ij}=\frac{1+2\cos(\phi_i-\phi_j-t)}3,\qquad 0\le i,j\lt 3.
\tag{C23}
$$
Then
$$
 T(t)^\top T(t)=I,\quad
 T(t)\mathbf{1}=T(t)^\top\mathbf{1}=\mathbf{1},\quad
 T(t+u)=T(t)T(u).
\tag{C24}
$$
For the actual anchor-state map $S$,
$$
 \Phi_t S=ST(t).
\tag{C25}
$$
Indeed the vectors $\mathbf{1}$, $(\cos\phi_j)_j$, and
$(\sin\phi_j)_j$ are orthogonal, with the latter two having squared norm
$3/2$; C23 acts as identity on the first and as a planar rotation on the
other two. Equivalently, each column sums to one and
$\sum_i T(t)_{ij}e^{i\phi_i}=e^{i(\phi_j+t)}$, which proves C25 directly.
Use $T_a=T(\theta)$, $T_b=T(2\pi/3)$. All residuals in C17 are zero, at
every suffix depth. The model uses three signed coordinates for all horizons.
For $\theta\notin(2\pi/3)\mathbb Z$, $T(\theta)$ must have a negative
entry: a nonnegative orthogonal matrix is a permutation, and the only
permutations in this one-parameter oriented rotation subgroup are its three
cyclic shifts.

#### Proposition C5: finite convex anchors cannot have zero residual

For the same physical library, there is no finite anchor set consisting of
actual reachable words, containing $\varnothing$, and column-stochastic
matrices $W_a,W_b$ with zero C21 population residual, even if anchor lengths
are unbounded.

**Proof.** All anchor states lie on the same Bloch circle of radius $q$.
The two suffix effects at $v=\varnothing,b$ determine both planar Bloch
coordinates: their directions differ by $2\pi/3$. They are included in
$\mathcal{V}_L$, since $L=d^2-2=2$. Zero residual therefore means actual
planar-state equality for each successor anchor and its convex mixture.
The convex hull $K$ of the finitely many anchor Bloch vectors is invariant
under rotation by $\theta$. It contains the initial radius-$q$ vector,
and hence all its iterates. Irrational rotation makes these iterates dense
on the circle, and closedness of $K$ puts the entire circle in $K$.
But a convex hull of finitely many points of that circle omits every
circle point other than its vertices: equality in the strictly convex
Euclidean triangle inequality forces all terms of a convex combination
at norm $q$ to coincide. This is a contradiction. $\square$

For every *fixed* finite anchor set, compactness of the stochastic transition
simplex and continuity of the residual objective give
$\delta_P^{(+)\star}>0$. There is no uniform positive lower bound over all
finite anchor sets: finer circle polygons can approximate the action. This
last distinction must be retained.

The broad phenomenon that coherent rotations require signed rather than
finite positive realizations is established in quantum/probabilistic
automata. C5 is used as an explicit operational separation of these two
computable certificates, not as a first-discovered positive-realization
obstruction.

#### Rational four-anchor version for exact arithmetic

For an entirely rational diagnostic use anchors at
$\phi_j=j\pi/2,\ j=0,1,2,3$, the letter $b$ with angle $\pi/2$, and the
same $a$ with cosine $3/5$, sine $4/5$. Set
$$
 T_a{}_{ij}=\frac14+\frac12\cos(\phi_i-\phi_j-\theta),
$$
and take $T_b$ to be the four-cycle permutation. The centered alternating
direction $(1,-1,1,-1)$ is killed by $T_a$; the remaining centered plane
is rotated. Thus $T_a^\top T_a\preceq I$, the mass constraints are exact,
and C25 holds. All states, probabilities, and matrices are rational in
Bloch coordinates. C5 remains valid using suffixes $\varnothing,b$.
This four-coordinate version is a diagnostic, not a claim that four is
minimal; the exact three-coordinate construction above establishes the
smaller dimension.

### 11.5. Sampling, same-data selection, and stopping

Suppose a finite set $\mathcal{W}_*$ contains the needed words for all anchor
sets to be considered, and has $N$ distinct words. Query each word $n$
times in independent reset shots. The outcomes for a fixed word are
Bernoulli with its true success probability; Hoeffding plus a union bound
gives C2 on the full table with probability at least $1-\alpha$ for
$$
 \eta=\sqrt{\frac{\log(2N/\alpha)}{2n}}.
\tag{C26}
$$
Conditional on this one event, every semidefinite/linear fit, anchor-set
selection, sign pattern, and horizon selection made from the table remains
covered. An exact-horizon public certificate is simply
$$
 R_H(P,T)=\min\{1,\sqrt r\,\eta+
                 [d_\mathrm{obs}(T)+2\sqrt r\,\eta]S_M(H)\}
$$
for the signed model, or C21 for the stochastic model.

If a population signed witness has zero residual, $n=\lfloor T/N\rfloor$,
$T\ge2N$, and the solver objective gap is at most $\sqrt r\,\eta$, then
C19 has squared radius
$$
 O\!\left(r\,N\,S_M(H)^2\,\frac{\log(2N/\alpha)}{T}\right).
\tag{C27}
$$
The constant can be made numerical from C19. This is a confidence statement
conditional on the specified operational approximation family, while its
coverage is uniform over the entire true CPTP class. It is not a global
minimax rate for every channel library.

A finite dictionary $\mathcal{P}_*$ of possible anchor words permits choosing
a smaller measured subset P after looking at the same full table. Minimizing
over ALL subsets can be combinatorial; no polynomial-time globally
minimum-anchor claim is made. For any fixed P, C8 has $s r^2+1$ variables,
$sJ_L$ second-order-cone constraints of dimension $r+1$, and $s$
contraction LMIs of size $2r$, plus affine mass constraints. Approximate
convex optimization and exact feasibility verification are separate steps.

A finite *list* of proposed anchor sets of size at most $r_{\max}$ can be
fitted and selected with a number of real-arithmetic operations polynomial
in the combined explicit input, matrix dimensions, and inverse objective
accuracy, as quantified by Theorem O3 in Section 12.2. Its elementary
arithmetic model and feasible approximate projections are explicit;
an exact singular-value decomposition is not a primitive. Outputting one word still costs
$O(Hr^2)$. The dependence on the full suffix set is exponential in
$L=d^2-2$; this is explicitly retained.

For sequentially chosen fresh query blocks, enumerate blocks by j. Before
block j, choose its word and sample size using prior observations, and
allocate failure probability $\alpha_j>0$ with
$\sum_j\alpha_j\le\alpha$, for example
$\alpha_j=6\alpha/(\pi^2j^2)$. Conditional Hoeffding for the fresh block and
a union bound give all reported block intervals simultaneously, even with
adaptive word choices. Reusing data or enlarging a block must use a valid
time-uniform interval or a separate allocated validation block; simply
reusing a fixed-n interval after optional stopping is not justified.
All model selection and stopping using these simultaneously valid intervals
remain sound. A common radius equal to the largest interval radius over
the currently required table gives C11 without further analysis. More
efficient heterogeneous-radius constraints are possible but not claimed
here.

Thus a learner can stop when a verified $R_H\le\varepsilon$; on the
simultaneous event every such stopping declaration is correct. It may fail
to stop under a query-depth/shot cap, and must then return its actual radius
or abstain, not a small-rank label.

### 11.6. Exact feasibility repair and a rational checker

The numerical optimization result is not the certificate. A proposed
rational matrix collection and rational upper residual can be verified by:

1. check $\mathbf{1}^\top T_a=\mathbf{1}^\top$ exactly;
2. check $I-T_a^\top T_a\succeq0$ by exact rational symmetric elimination;
3. recompute every rational row residual from the supplied rational table;
4. check each squared Euclidean row norm is at most the supplied rational
   $d_\mathrm{obs}^2$;
5. recompute C11 with an outward rational bound for $\sqrt r\,\eta$, and
   the exact integer polynomial $S_M(H)$.

A solver termination flag does not replace these checks.

There is a simple valid repair for a nearly feasible numerical transition.
Let $P=I-P_0$, and form $Z=P\widetilde T P$. Obtain a certified rational
upper bound $u\ge\|Z\|_2$. Define
$$
 T_\mathrm{repaired}=P_0+\frac{Z}{\max\{1,u\}}.
\tag{C28}
$$
It satisfies C20 exactly if the arithmetic for Z and the bound is certified.
One must recompute its residual objective after repair. Scaling the entire
matrix $\widetilde T$ would destroy mass preservation and is not valid.

The operator norm upper bound can be certified by rational bisection:
$u\ge\|Z\|_2$ is equivalent to $u^2I-Z^\top Z\succeq0$.
Exact PSD checking can proceed by a positive diagonal pivot and a Schur
complement; a negative diagonal rejects; if all remaining diagonals are
zero, the remainder is PSD exactly when it is the zero matrix. The latter
condition follows from the $2\times2$ principal minors.
This requires polynomially many rational operations. Bit complexity and
numerical conditioning of the *optimization* are not erased by this
checker.

The unavoidable eigenvalue one in C7 is not a failure of relative strict
feasibility: remove the constant direction using C20 and choose $Z=0$.
For rational approximation, approximate the centered candidate, project
with rational P, and shrink using C28. As the approximation improves and the
norm bound is tightened, the repaired feasible matrices approach the
original feasible candidate; residuals vary continuously. Hence arbitrarily
small objective gaps admit certified rational approximants when the table
is rational. A generic exact optimizer need not itself have rational entries.

## 12. Constructive fitting and exact verification

### 12.1. An explicit optimization algorithm

For $r$ anchors let $J=\mathbf1\mathbf1^{\mathsf T}/r$ and let $U$ be
a known orthonormal basis matrix for $\mathbf1^\perp$. Lemma C3
parameterizes the feasible transitions as

$$
T=J+UBU^{\mathsf T},\qquad \|B\|_2\le1.
$$

For each letter, the empirical objective is

$$
f(B)=\max_v\|z_v-y_vJ-y_vUBU^{\mathsf T}\|_2,
$$

where $y_v,z_v$ in this section denote the supplied empirical rows.
The constraints on different letters are independent, so minimizing each
letter's objective minimizes their maximum. If a maximizing row has
nonzero residual $e=z_v-y_vJ-y_vUBU^{\mathsf T}$, then

$$
G=-\frac{(y_vU)^{\mathsf T}(eU)}{\|e\|_2}
$$

is a subgradient. Its Frobenius norm is at most $\|y_vU\|_2$.
Thus $L_f=\max_v\|y_vU\|_2\le\sqrt r$ is a Lipschitz constant when
empirical probabilities lie in $[0,1]$. If $L_f=0$, the objective is
constant in $B$. If the maximal residual is zero, the current point is
optimal and the algorithm can stop.

The Frobenius projection onto the spectral-norm unit ball clips each
singular value to at most one. This follows from the unitary invariance
of the Frobenius norm and Euclidean projection of the singular values.
Start with $B_0=0$. A minimizer has Frobenius norm at most
$R=\sqrt{r-1}$. For a fixed number $k$ of steps, take
$h=R/(L_f\sqrt k)$ and iterate

$$
B_{t+1}=\operatorname{Proj}_{\|\cdot\|_2\le1}(B_t-hG_t),
\qquad 0\le t\lt k.
$$

The case $r=1$ has the unique feasible transition $T=1$ and needs no
optimization. In the other cases, nonexpansiveness of projection and
the subgradient inequality imply

$$
2h[f(B_t)-f(B_*)]
\le\|B_t-B_*\|_F^2-\|B_{t+1}-B_*\|_F^2+h^2L_f^2.
$$

Summing and using convexity for
$\overline B=k^{-1}\sum_{t=0}^{k-1}B_t$ proves

$$
f(\overline B)-\min f\le\frac{RL_f}{\sqrt k}
\le\sqrt{\frac{r(r-1)}k}.
\tag{O1}
$$

The minimum of the average's objective and all retained iterate objectives
is no worse than this bound. Formula O1 counts ideal projection steps.
It does not alone supply a scalar-arithmetic implementation: the exact
singular-value decomposition used to describe a projection need not be
computable by a finite sequence of arithmetic operations and square roots.
The next subsection supplies a feasible approximate projection and carries
its error through the optimization proof.

### 12.2. Polynomial fitting with elementary scalar operations

The scalar operations in this subsection are addition, subtraction,
multiplication, division by a nonzero number, nonnegative square roots,
and comparisons. Each operation has unit cost and real values are stored
exactly. Matrix products are expanded into these operations. No spectral
decomposition, projection, or arbitrary-root oracle is available. This is
an arithmetic count, without a bit-complexity or floating-point stability
claim. The distinction between such a model and approximate spectral
algorithms is also explicit in [36, Section 1.1]. The construction below
uses only a finite matrix polynomial.

#### Lemma O2: a feasible polynomial approximate projection

Let $q\ge1$ and let $A$ be a real $q\times q$ matrix with $\|A\|_2\le2$.
Write $\Pi(A)$ for its Frobenius projection onto the spectral-norm unit
ball, used only in the analysis. Define on $[0,4]$

$$
g(x)=\begin{cases}
1,&0\le x\le1,\\
x^{-1/2},&1\le x\le4,
\end{cases}
\qquad
p_n(x)=\sum_{j=0}^n g(4j/n)\binom nj
                 (x/4)^j(1-x/4)^{n-j},
$$

where $n\ge1$ is an integer. Set

$$
Q_n(A)=A p_n(A^{\mathsf T}A),\qquad
\epsilon_n=\frac2{\sqrt n},\qquad
\widetilde\Pi_n(A)=\frac{Q_n(A)}{1+\epsilon_n}.
$$

Then

$$
\|\widetilde\Pi_n(A)\|_2\le1,\qquad
\|\widetilde\Pi_n(A)-\Pi(A)\|_F
\le\frac{4\sqrt q}{\sqrt n}.
\tag{O2}
$$

The displayed approximate projection is computable with $O(nq^3)$
permitted scalar operations and $O(nq^2)$ storage.

**Proof.** The function $g$ is $1/2$-Lipschitz. On $[1,4]$ this follows
from its derivative; across the joining point, for $x\le1\le y$,

$$
1-y^{-1/2}=\frac{y-1}{\sqrt y(\sqrt y+1)}
\le\frac{y-x}{2}.
$$

If $Z$ is binomial with parameters $n$ and $t=x/4$, its finite mean and
variance identities and Cauchy--Schwarz give

$$
|p_n(x)-g(x)|
\le2\mathbb E|Z/n-t|
\le2\sqrt{\frac{t(1-t)}n}
\le\frac1{\sqrt n}.
$$

This expectation is a finite-sum identity, not a random step in the
algorithm. The singular-value characterization of the projection gives
$\Pi(A)=A g(A^{\mathsf T}A)$. Every eigenvalue of $A^{\mathsf T}A$ lies
in $[0,4]$, and every singular value of $A$ is at most two. Consequently

$$
\|Q_n(A)-\Pi(A)\|_2\le\epsilon_n,
\qquad
\|Q_n(A)-\Pi(A)\|_F\le\sqrt q\,\epsilon_n.
$$

Thus $\|Q_n(A)\|_2\le1+\epsilon_n$, and

$$
\|\widetilde\Pi_n(A)-\Pi(A)\|_F
\le\frac{\sqrt q\,\epsilon_n+
                 \epsilon_n\|\Pi(A)\|_F}{1+\epsilon_n}
\le\frac{2\sqrt q\,\epsilon_n}{1+\epsilon_n}
\le\frac{4\sqrt q}{\sqrt n}.
$$

For the computation, $g(4j/n)=1$ when $4j\le n$, and otherwise equals
$\sqrt{n/(4j)}$; the latter branch has $j>0$. Compute the binomial
coefficients by their integer recurrence. Put $M=A^{\mathsf T}A/4$,
precompute powers zero through $n$ of $M$ and $I-M$, and sum the $n+1$
weighted products $M^j(I-M)^{n-j}$. Ordinary dense multiplication gives
the stated arithmetic and storage counts. Exponent-zero powers mean
$I$, including at spectral endpoints. Spectral decomposition appears only
in the correctness argument. $\square$

An alternative evaluation of the same polynomial is the matrix
de Casteljau recurrence

$$
D_j^{(0)}=g(4j/n)I,\qquad
D_j^{(\ell)}=(I-M)D_j^{(\ell-1)}+M D_{j+1}^{(\ell-1)},
\quad 0\le j\le n-\ell.
$$

Pascal's identity and commutation of $M$ and $I-M$ show by induction that
$D_j^{(\ell)}$ is the corresponding degree-$\ell$ binomial sum with
coefficients $g(4(j+k)/n)$. Hence $D_0^{(n)}=p_n(A^{\mathsf T}A)$.
This evaluation costs $O(n^2q^3)$ operations and $O(nq^2)$ storage.
Both counts are polynomial; their exact-arithmetic identities alone
do not certify either implementation in floating-point arithmetic.

#### Theorem O3: an explicit polynomial fitting algorithm

For any fixed anchor set, empirical table with entries in $[0,1]$, and
requested gap $\xi>0$, a feasible transition collection with empirical
objective at most $\xi$ above the optimum of C8 can be computed in the
elementary model above. Set $\xi_0=\min\{\xi,1\}$. For $r\ge2$ the cost is

$$
O\!\left(sJ_Lr^4\xi_0^{-2}+sr^9\xi_0^{-6}\right).
\tag{O3}
$$

This bound is polynomial in the explicit input, dimensions, and
$\max\{1,1/\xi\}$; the supplied suffix table may itself be exponential
in $d^2$.

**Proof.** Compute $U$ once by Gram--Schmidt on the independent vectors
$e_i-e_r$, $1\le i\le r-1$. All pivots are nonzero and this costs
$O(r^3)$ permitted operations. Treat each letter separately. For
$r=1$ the unique feasible transition is $T=1$. For $L_f=0$ take $B=0$,
which is an exact minimizer. Otherwise let $R=\sqrt{r-1}$ and choose

$$
K=\left\lceil\frac{4r(r-1)}{\xi_0^2}\right\rceil,\qquad
n=\left\lceil\max\left\{16,
          \frac{400r(r-1)K}{\xi_0^2}\right\}\right\rceil,
\qquad h=\frac{R}{L_f\sqrt K}.
\tag{O4}
$$

Ceilings can be found by integer increments and comparisons, with at most
$O(K+n)$ operations. Start with $B_0=0$ and perform $K$ steps

$$
A_t=B_t-hG_t,\qquad B_{t+1}=\widetilde\Pi_n(A_t).
$$

If the maximal residual is zero, the point is already optimal and the
procedure can stop. Otherwise the subgradient in Section 12.1 is computed
using nonzero divisions and permitted operations. Inductively the current
$B_t$ is feasible, and

$$
\|A_t\|_2\le1+hL_f=1+\frac R{\sqrt K}
\le1+\frac{\xi_0}{2\sqrt r}\le2.
$$

Thus Lemma O2 applies at every step. Write $\nu=4R/\sqrt n$. Both
$\Pi(A_t)$ and any minimizer $B_*$ are feasible, so their Frobenius
distance is at most $2R$. Expanding the squared distance after the
approximate projection gives an additional term at most $4R\nu+\nu^2$.
The ideal projection and subgradient inequalities therefore imply

$$
2h[f(B_t)-f(B_*)]
\le\|B_t-B_*\|_F^2-\|B_{t+1}-B_*\|_F^2
       +h^2L_f^2+4R\nu+\nu^2.
$$

Summing, discarding the nonnegative final squared distance, and applying
convexity to $\overline B=K^{-1}\sum_{t=0}^{K-1}B_t$ yields

$$
f(\overline B)-f(B_*)
\le\frac{R^2}{2hK}+\frac{hL_f^2}{2}
                 +\frac{4R\nu+\nu^2}{2h}.
\tag{O5}
$$

The average is feasible by convexity. Since $L_f\le\sqrt r$, the
schedule O4 ensures

$$
\frac{RL_f}{\sqrt K}\le\frac{\xi_0}{2},\qquad
\nu\le R,\qquad
\nu\le\frac{\xi_0}{5\sqrt{rK}}
       \le\frac{\xi_0}{5L_f\sqrt K}.
$$

The first two terms of O5 sum to $RL_f/\sqrt K$. The remaining term obeys

$$
\frac{4R\nu+\nu^2}{2h}
\le\frac52\nu L_f\sqrt K\le\frac{\xi_0}{2}.
$$

Hence the gap is at most $\xi_0\le\xi$. Each step scans $J_L$ rows at
cost $O(J_Lr^2)$ and performs the approximate projection at cost
$O(nr^3)$. The $s$-letter cost is
$O(sK[J_Lr^2+nr^3])$. Substituting
$K=O(r^2\xi_0^{-2})$ and $n=O(r^4\xi_0^{-4})$ proves O3, including the
initial setup costs. The maximum of the separately optimized letter
objectives has the same additive gap. $\square$

The degree and constants are deliberately conservative. This establishes
finite polynomial arithmetic without an exact spectral primitive, a
physical-state oracle, a rank gap, or an inverse singular value.
For a finite list of anchor sets, add their displayed costs. It does not
assert competitive numerical performance, polynomial bit complexity, or
accuracy polynomial in $\log(1/\xi)$.

### 12.3. The distinction between a candidate and a certificate

Floating-point singular values and solver termination are used only to
produce candidate matrices. Convert each candidate to rational entries,
center it, and apply the norm repair of Section 11.6. Then check the exact
mass equations and positive semidefiniteness of $I-T_a^{\mathsf T}T_a$,
and recompute an outward rational upper bound on every observed residual.
The resulting bound is substituted into C11. No optimization-gap claim
is needed for this certificate. An inaccurate fit or a large repair can
make its radius unhelpful, but cannot turn a large residual into a small
certified one. An optional user-specified accuracy threshold is met only
if the computed radius is below that threshold; otherwise the procedure
reports its actual radius or abstains.

Formula O1 is the ideal-projection convergence bound; Theorem O3 supplies
an elementary-arithmetic implementation with its approximation error
included. The reproduced numerical implementation uses floating-point SVD
and does not claim a verified gap from either theorem.
The oracle statement C19 can be used for the mathematical optimum, or
for a candidate whose objective gap is independently justified. The
direct certificate C11 is the guarantee used for the reproduced
floating-point fit.

## 13. The unavoidable horizon cost of honest prediction

The certificate in Section 11 depends on the ambient dimension of the
traceless state space even when the fitted predictor has one coordinate.
We now show that this dependence cannot, in general, be replaced by the
rank of the true behavior. The statement concerns honest confidence
intervals, whose coverage must hold throughout the ambient physical class.
It does not assert a pointwise risk lower bound for an estimator that always
reports the known null value.

### 13.1. A lower bound at a fixed rank-one behavior

**Theorem H1 (honest prediction at the depolarizing null).** Fix an integer
$d\ge2$ and put $m=d^2-1$. There are a full-rank preparation
$\rho_*=I/d$ and an effect $I/4\le E_*\le3I/4$, depending only on $d$,
with the following property. Let $D(X)=\operatorname{tr}(X)I/d$ and
$p_0(n)=1/2$. Consider any adaptive protocol of $T\ge1$ independent reset
shots, whose queries have lengths at most $L$. If its interval $I_T$ for
the probability at horizon $H$ satisfies

$$
\inf_{\Phi\text{ CPTP on }\mathbb C^d}
  \Pr_\Phi\{p_\Phi(H)\in I_T\}\ge1-\alpha,
\qquad 0\lt \alpha\lt 1/4,
\tag{H0}
$$

then a constant $c_{d,\alpha}>0$ exists such that, for $L\ge m$ and
$H\ge2L$,

$$
\Pr_0\!\left\{\operatorname{diam}(I_T)\ge
c_{d,\alpha}\min\!\left(1,\frac{(H/L)^m}{\sqrt T}\right)\right\}
\ge\frac{1-2\alpha}{2}.
\tag{H0a}
$$

If $L\lt m$ and $H\ge2m$, the diameter is instead bounded below by a
positive constant depending only on $d,\alpha$, with null probability
at least $1-2\alpha$, for every $T$. Both assertions hold for every finite
nonempty alphabet by assigning the same channel to every letter. They
also apply to simultaneous bands by considering the interval at one
repeated-letter target.

The true null is completely depolarizing, its behavior Hankel rank is one,
and it has no slowly decaying state mode. The alternatives used below are
nonunital. Thus H1 is an obstruction to honest adaptation over **all CPTP
channels**. It is not an obstruction over the unital-only class with this
maximally mixed preparation, where every behavior is constant.

### 13.2. A single physical alternative with high-order cancellation

Choose a Hilbert--Schmidt-orthonormal traceless Hermitian basis
$F_1,\ldots,F_m$. Each $F_j$ has operator norm at most one. Define

$$
\begin{aligned}
c&=4dm^2,&t_0&=0,&t_j&=c+j\quad(1\le j\le m),\\
u_j&=\left[\prod_{\ell\ne j}(t_j-t_\ell)\right]^{-1},&
\eta_j&=u_j/u_0,&W&=\sum_{j=1}^m|\eta_j|,\\
\tau&=\frac{c}{16d\sqrt m(c+m)W},&
Z&=\frac1{\sqrt m}\sum_{j=1}^m F_j,&
E_*&=I/2+Z/4.
\end{aligned}
$$

Since $\|Z\|_\mathrm{HS}=1$, the stated spectral bounds on $E_*$ hold.
Set

$$
v_j=-\frac{4\sqrt m\,\tau\eta_jt_j}{c},\qquad
V=\sum_{j=1}^m v_jF_j,\qquad
\Xi(X)=\operatorname{tr}(X)(I/d+V)
 -\frac1c\sum_{j=1}^m j\operatorname{tr}(F_jX)F_j.
$$

The estimates

$$
\|V\|_\mathrm{op}\le\sum_j|v_j|\le\frac1{4d},\qquad
\left\|\frac1c\sum_{j=1}^m jF_j^{\mathsf T}\otimes F_j\right\|_\mathrm{op}
\le\frac{m(m+1)}{2c}\le\frac1{4d}
$$

give, in the unnormalized Choi convention,

$$
J(\Xi)=I\otimes I/d+I\otimes V
-\frac1c\sum_{j=1}^m jF_j^{\mathsf T}\otimes F_j
\succeq\frac1{2d}I.
$$

Thus $\Xi$ is completely positive. Tracelessness of $V$ and the $F_j$
proves trace preservation. For $0\le h\le1/(c+m)$ the mixture
$S_h=(1-ch)\operatorname{Id}+ch\Xi$ is CPTP, and for $h>0$ its Choi
matrix is strictly positive. Starting at $I/d$, its coordinates satisfy

$$
x_j(n+1)=(1-ht_j)x_j(n)+chv_j,\qquad x_j(0)=0.
$$

Solving this scalar recursion, and using $\eta_0=1$ and
$\sum_{j=0}^m\eta_j=0$, gives

$$
\Delta_h(n):=p_h(n)-\frac12
=-\tau\sum_{j=1}^m\eta_j[1-(1-ht_j)^n]
=\tau\sum_{j=0}^m\eta_j(1-ht_j)^n.
\tag{H1}
$$

Every probability is in $[1/4,3/4]$, independently of the signs of the
interpolation coefficients. For $h>0$, all traceless eigenvalues of $S_h$
lie in $[0,1)$. Its unique stationary state is
$I/d+\sum_j(cv_j/t_j)F_j$. The perturbation has operator norm at most
$\sum_j|v_j|\le1/(4d)$, so this state is faithful. The construction is a
fixed memoryless physical channel, not merely a signed linear realization.

### 13.3. Cancellation and extrapolation

Lagrange interpolation yields

$$
\sum_{j=0}^m\eta_jt_j^k=0\quad(0\le k\lt m),\qquad
\sum_{j=0}^m\eta_jt_j^m=1/u_0,
\qquad u_0=\frac{(-1)^m}{\prod_{j=1}^m t_j}.
$$

Consequently $\Delta_h(n)=0$ for $n\lt m$. Apply repeated Rolle's theorem
to the degree-$m$ interpolation error of $t\mapsto(1-ht)^n$, exactly as
in Section 9.3. The sign $(-1)^m$ from differentiation cancels the sign
of $u_0$. With $A_d=\tau\prod_{j=1}^m t_j>0$, this gives, for $n\ge m$,

$$
A_d\binom nm h^m[1-h(c+m)]^{n-m}
\le\Delta_h(n)\le A_d\binom nm h^m.
\tag{H2}
$$

At $n=m$ equality gives $\Delta_h(m)=A_dh^m$. For $L\ge m$, choose

$$
h=a\min\!\left\{H^{-1},
 [\binom Lm\sqrt T]^{-1/m}\right\},
$$

where $a>0$ depends only on $d,\alpha$, is at most $[2(c+m)]^{-1}$,
and will be decreased once to meet the testing bound. Every allowed query
then has $|\Delta_h(n)|\le A_da^m/\sqrt T$. Since $H\ge2L\ge2m$,

$$
\binom Hm\ge\frac{H^m}{2^m m!},\qquad
[1-h(c+m)]^{H-m}\ge e^{-1}.
$$

Inserting these bounds into H2 proves

$$
\Delta_h(H)\ge\frac{A_da^m e^{-1}}{2^m m!}
 \min\!\left\{1,\frac{H^m}{\binom Lm\sqrt T}\right\}
\ge c_{d,\alpha}\min\!\left\{1,\frac{(H/L)^m}{\sqrt T}\right\}.
\tag{H3}
$$

The last step uses $\binom Lm\le L^m$ and decreases the constant if needed.

### 13.4. Adaptive data and honest coverage

For Bernoulli parameters $p,q\in[1/4,3/4]$,
$\operatorname{kl}(p\|q)\le(p-q)^2/[q(1-q)]\le(16/3)(p-q)^2$.
Include the protocol's seed, chosen words, and all outcomes in the
transcript. Conditional on the same history, the algorithm uses the same
query kernel under either hypothesis. The adaptive KL chain rule therefore
gives

$$
\operatorname{KL}(P_0\|P_h)
\le\frac{16}{3}T\max_{n\le L}\Delta_h(n)^2
\le\frac{16}{3}A_d^2a^{2m}.
$$

Choose $a$ so the final expression is at most $(1-2\alpha)^2/2$.
Pinsker's inequality then gives
$\operatorname{TV}(P_0,P_h)\le(1-2\alpha)/2$.
Under $P_0$ the interval covers $p_0(H)$ with probability at least
$1-\alpha$. By H0 and total variation, it covers $p_h(H)$ with
probability at least $1-\alpha-\operatorname{TV}(P_0,P_h)$ under the same
null law. Both events hold with probability at least
$(1-2\alpha)/2$. On their intersection the diameter is at least
$\Delta_h(H)$, proving H0a by H3.

When $L\lt m$, all allowed Bernoulli means are exactly $1/2$ under both
hypotheses. Their adaptive transcript laws are identical for every $T$.
Set $h=a/H$ with $H\ge2m$. Equation H2 gives a positive target gap
depending only on $d,\alpha$, and the same intersection argument now has
probability at least $1-2\alpha$. This proves the remaining assertion of
H1. $\square$

### 13.5. Matching certificate when the calibration depth is fixed

Take the single anchor $P=\{\varnothing\}$ and the one-coordinate
transition $T_a=1$ for every letter. For each actual channel put
$D_a=\Phi_a(\rho)-\rho$, a traceless Hermitian vector. If

$$
\max_{a,|v|\le m-1}|p(av)-p(v)|\le\delta,
$$

Theorem 6 gives
$|\operatorname{tr}(E\Phi_u(D_a))|\le Q_m(|u|)\delta$.
The exact telescoping identity

$$
\Phi_{a_H}\cdots\Phi_{a_1}(\rho)-\rho
=\sum_{j=1}^H\Phi_{a_H}\cdots\Phi_{a_{j+1}}
 [\Phi_{a_j}(\rho)-\rho]
$$

therefore proves

$$
|p(w)-p(\varnothing)|
\le\delta\sum_{k=0}^{|w|-1}Q_m(k),\qquad |w|\le H.
\tag{H4}
$$

The right side has horizon degree $m$. On a simultaneous table event with
entrywise radius $\eta$, the entirely observed value

$$
\delta=\max_{a,|v|\le m-1}
 |\widehat p(av)-\widehat p(v)|+2\eta
$$

is valid. If the empty-word readout is estimated, add $\eta$; if $\rho,E$
are known, it is known exactly. The tighter $F_m$ and, when applicable,
the Hilbert polynomial of Section 11 can also be used. At the rank-one
null, the empirical maximum is at most $2\eta$ on the same event, so the
resulting honest radius is $O_d(H^m\eta)$.

For fixed $d$, alphabet, and confidence level, the finite table can be
sampled with $\eta=O_{d,s,\alpha}(T^{-1/2})$; small budgets use the
trivial radius one. Its largest query depth is $L=m$. Hence the order
$\min\{1,H^m/\sqrt T\}$ agrees with H1 in this fixed-depth protocol.
This is a sharp horizon statement at $L=m$, not a jointly sharp upper
bound for arbitrary growing $d,s,L$, or confidence level. In particular,
H1's additional $L^{-m}$ factor for larger $L$ has not been matched by
this particular short-table procedure.

### 13.6. Relation to honest low-rank inference

Testing against nearby indistinguishable alternatives is an established
method for studying honest adaptation; Carpentier and Nickl [25] develop
it for low-rank inference. Positive results for quantum-state confidence
sets [26] use different observations and matrix-rank loss. The specific
conclusion here is the ambient-dimension horizon exponent at a fixed,
regular, rank-one quantum behavior under one reset preparation and one
binary effect, together with the matching observable certificate. The
Choi-interior and interpolation tools are the same tools used in Section 9;
the statistical target is now null-specific honest diameter rather than
worst-case point-estimation risk.

## 14. Exponential exploration under regular quantum dynamics

### 14.1. An exact physical family and its resource frontier

The finite-word certificates above provide guarantees from an explicitly measured table. They do not, by themselves, make the cost of obtaining that table polynomial in the physical dimension. We now exhibit a family for which locating the informative word requires exponentially many experiments, even though every letter is unital, entanglement breaking, strictly Choi positive, and positivity improving. The construction also distinguishes the cost of honest certification at a simple behavior from the risk of an estimator that is allowed to assume that behavior in advance.

Throughout this section, $k$ denotes the hidden-word length, $L$ an optional upper bound on experimental word length, and $H$ the prediction horizon. The depolarizing mixture weight is denoted by $\gamma$. These symbols are distinct from the ambient trace-zero dimension and the statistical error tolerance used in the preceding certificates.

**Theorem 14.1 (Regular quantum realization and matching risk on the specified family).** Fix integers $s\geq 2$ and $k\geq 1$, let $N=s^k$, and fix $0\lt \gamma\lt 1$. There is an explicit family of $s$-letter quantum libraries on dimension

$$
d=2(k+1)
$$

with the same full-rank preparation $\rho$ and the same binary effect $E$, such that the following statements hold.

1. Every letter channel is unital and entanglement breaking. In the unnormalized Choi convention it satisfies
   $$
   J(\Phi_a)\succeq \frac{\gamma}{d}I_{d^2}.
   $$
   Every letter has the unique invariant state $I/d$, and its trace-norm contraction factor on traceless Hermitian operators is at most $1-\gamma$.

2. The family is indexed by a hidden word $u\in[s]^k$ and an amplitude $0\leq\delta\leq\Delta$, where
   $$
   \Delta=\frac{(1-\gamma)^k}{8}.
   $$
   Its complete observable behavior, on the entire free monoid, is
   $$
   p_{u,\delta}(v)=\frac12+\delta\,\mathbf 1\{v=u\},
   \qquad v\in[s]^*.
   \tag{14.1}
   $$

3. Let $T\geq1$ be an integer, and let $H\geq k$. Experiments may adaptively choose arbitrary finite words, with a reset and one binary outcome on each shot. If $\mathcal R_{T,H}$ is the minimax expected squared uniform prediction error over this family, then
   $$
   \frac1{256}\min\!\left\{\Delta^2,\frac NT\right\}
   \ \leq\ \mathcal R_{T,H}
   \ \leq\ 70\min\!\left\{\Delta^2,\frac NT\right\}.
   \tag{14.2}
   $$
   The same bounds hold when the loss takes the supremum over all finite words. The upper bound uses only words of length exactly $k$ and has no logarithmic factor in $N$.

4. The behavior Hankel rank is $k+2$ for every $\delta>0$, and it is one at $\delta=0$. Nevertheless, a confidence band honest over this family must pay an exploration cost of order $N/\delta^2$ before it can certify radius less than $\delta/2$ with high probability at the rank-one null. Precise probability and expected-radius statements appear in Section 14.5.

The minimax upper bound in (14.2) is for this explicitly specified family, whose envelope $\Delta$ is known. It is not an upper bound over the complete class of unital CPTP libraries. The lower bound remains applicable to any larger model class containing the family.

### 14.2. Physical construction and the complete response function

Use the computational basis

$$
\bigl\{|j,\sigma\rangle:
j=0,\ldots,k,\quad \sigma\in\{+1,-1\}\bigr\}.
$$

The stage index advances cyclically modulo $k+1$. Given $u=(u_1,\ldots,u_k)$ and $0\leq\lambda\leq1$, define

$$
t_{j,a}=
\begin{cases}
\mathbf 1\{a=u_{j+1}\},&0\leq j\leq k-2,\\
\lambda\,\mathbf 1\{a=u_k\},&j=k-1,\\
0,&j=k.
\end{cases}
\tag{14.3}
$$

The first case is empty when $k=1$. Define the classical transition matrix $P_a$ by

$$
P_a\bigl((j+1\bmod(k+1),\tau),(j,\sigma)\bigr)
=\frac{1+t_{j,a}\tau\sigma}{2},
\tag{14.4}
$$

with all other entries zero. Each displayed $2\times2$ block has nonnegative entries, and every row and column of that block sums to one. Since the cyclic stage shift permutes the blocks, the full matrix $P_a$ is doubly stochastic.

Let

$$
\begin{aligned}
\Psi_a(X)
  &=\sum_{i,j}P_a(j,i)\langle i|X|i\rangle
        |j\rangle\langle j|,\\
\mathcal D(X)&=\operatorname{tr}(X)\frac Id,\\
\Phi_a&=(1-\gamma)\Psi_a+\gamma\mathcal D.
\end{aligned}
\tag{14.5}
$$

The operators $\sqrt{P_a(j,i)}|j\rangle\langle i|$ form a Kraus representation of $\Psi_a$. Thus $\Psi_a$ is CPTP. Its measure-and-prepare form makes it entanglement breaking, and the double stochasticity of $P_a$ makes it unital. Depolarization has the same properties, so they also hold for $\Phi_a$.

The associated classical transition matrix is

$$
(1-\gamma)P_a+\frac\gamma d\mathbf1\mathbf1^{\mathsf T}.
$$

Every entry is at least $\gamma/d$. Under the unnormalized convention

$$
J(\Phi)=\sum_{i,j}|i\rangle\langle j|
                  \otimes\Phi(|i\rangle\langle j|),
$$

the Choi matrix of $\Phi_a$ is diagonal, with these transition probabilities on its diagonal. Consequently

$$
J(\Phi_a)\succeq\frac\gamma d I_{d^2}.
$$

For every nonzero positive operator $X$,

$$
\Phi_a(X)\succeq\gamma\operatorname{tr}(X)\frac Id\succ0.
$$

Each letter is therefore positivity improving in a single step. For a traceless Hermitian operator $X$, depolarization vanishes, and CPTP trace-norm contractivity gives

$$
\|\Phi_a(X)\|_1
=(1-\gamma)\|\Psi_a(X)\|_1
\leq(1-\gamma)\|X\|_1.
\tag{14.6}
$$

Unitality implies that $I/d$ is invariant. If a state $\sigma$ were also invariant, applying (14.6) to $\sigma-I/d$ would give

$$
\|\sigma-I/d\|_1\leq(1-\gamma)\|\sigma-I/d\|_1,
$$

and hence $\sigma=I/d$. This proves uniqueness directly.

Fix the preparation and the measurement effect as

$$
\begin{aligned}
\rho&=\frac12\left(|0,+\rangle\langle0,+|+\frac Id\right),\\
E&=\frac I2+
   \frac{|k,+\rangle\langle k,+|-|k,-\rangle\langle k,-|}{4}.
\end{aligned}
\tag{14.7}
$$

They satisfy $\rho\succeq I/(2d)$ and $I/4\preceq E\preceq3I/4$. Neither depends on the hidden word, the amplitude, the mixture weight, the number of shots, or the prediction horizon. In particular, all statistical alternatives use the same preparation and measurement.

To calculate the response, let $q$ be a diagonal state and write

$$
z_j=q_{j,+}-q_{j,-}.
$$

Initially $z_0=1/2$, and all other signed differences vanish. A letter $a$ updates them according to

$$
z'_{j+1\bmod(k+1)}=(1-\gamma)t_{j,a}z_j.
\tag{14.8}
$$

Depolarization creates no signed difference. Before step $k$, the only potentially nonzero difference is at the current stage, whereas the effect in (14.7) reads the signed difference at stage $k$. After exactly $k$ letters,

$$
z_k=\frac12(1-\gamma)^k\lambda
          \prod_{j=1}^k\mathbf1\{a_j=u_j\}.
$$

On the following step the coefficient $t_{k,a}=0$ annihilates this difference for every letter. All signed differences then remain zero. Thus, for every finite word $a_1\cdots a_n$, including $n>k$,

$$
\operatorname{tr}\!\left[
E\Phi_{a_n}\cdots\Phi_{a_1}(\rho)\right]
=\frac12+\frac{(1-\gamma)^k\lambda}{8}
       \mathbf1\{(a_1,\ldots,a_n)=u\}.
$$

Setting $\delta=\Delta\lambda$ proves (14.1) and realizes every amplitude in $[0,\Delta]$. At $\delta=0$, every label $u$ produces the same constant observable behavior, although the internal channels need not coincide.

### 14.3. Exact behavior Hankel rank

For a scalar behavior $p$ on the free monoid, let

$$
\mathsf H_p(x,y)=p(xy).
$$

Define $b_u(v)=\mathbf1\{v=u\}$. A row of $\mathsf H_{b_u}$ is nonzero precisely when its index $x$ is a prefix of $u$. For the prefix of length $j$, the row is the indicator of the corresponding suffix of length $k-j$. These $k+1$ suffixes have distinct lengths, so their indicator functions are linearly independent. Therefore

$$
\operatorname{rank}\mathsf H_{b_u}=k+1.
$$

Now suppose $p=1/2+\delta b_u$ with $\delta\ne0$. Every row indexed by a word longer than $k$ is the constant function $1/2$. Subtracting such a row from each of the $k+1$ prefix rows produces the $k+1$ independent suffix indicators. The constant function is independent of their span: every function in that span is supported on a finite set of suffixes, while the free monoid is infinite. Hence

$$
\operatorname{rank}\mathsf H_p=k+2
\qquad(\delta>0).
$$

At $\delta=0$, all rows are the same nonzero constant, and the rank is one. This algebraic rank jump occurs for arbitrarily small positive amplitudes; it does not justify estimating the rank by applying a numerical threshold to empirical singular values.

### 14.4. Matching adaptive prediction risk without a logarithmic loss

On each shot, a protocol chooses a finite word, resets the system to $\rho$, and observes a Bernoulli outcome. The chosen word may depend on all previous outcomes and on an independent random seed. Include the seed and all chosen words in the transcript. For $H\geq k$, define

$$
\ell_H(\widehat p,p)
=\sup_{|v|\leq H}|\widehat p(v)-p(v)|^2,
\qquad
\mathcal R_{T,H}
=\inf_{\mathcal A}\sup_{u,\,0\leq\delta\leq\Delta}
   \mathbb E_{u,\delta}\ell_H(\widehat p_{\mathcal A},p_{u,\delta}).
$$

The arguments below are unchanged if the supremum is over all finite words. By (14.1), every query outside $[s]^k$ has the same Bernoulli$(1/2)$ law under all parameters, and therefore carries no information about $u$ or $\delta$.

#### 14.4.1. Lower bound for arbitrary adaptive protocols

Under the null behavior $p_0\equiv1/2$, let $n_u$ count the queries equal to $u$. Since

$$
\sum_{u\in[s]^k}n_u\leq T,
$$

there exists $u$ with $\mathbb E_0n_u\leq T/N$. Write $\mathbb P_0$ and $\mathbb P_{u,\delta}$ for the full transcript laws. The conditional KL chain rule gives the exact identity

$$
\operatorname{KL}(\mathbb P_0\|\mathbb P_{u,\delta})
=\mathbb E_0n_u\,
  \operatorname{kl}\!\left(
  \operatorname{Ber}\!\left(\frac12\right)
  \middle\|
  \operatorname{Ber}\!\left(\frac12+\delta\right)\right).
\tag{14.9}
$$

The adaptive query kernels make no contribution to the likelihood ratio because, conditional on any observed history, the same randomized protocol is used under both hypotheses. For $0\leq\delta\leq\Delta\leq1/8$,

$$
\operatorname{kl}\!\left(
\operatorname{Ber}\!\left(\frac12\right)
\middle\|
\operatorname{Ber}\!\left(\frac12+\delta\right)\right)
=-\frac12\log(1-4\delta^2)
\leq3\delta^2.
$$

Choose

$$
\delta^2=\min\!\left\{\Delta^2,\frac{N}{24T}\right\}.
$$

Then $\operatorname{KL}(\mathbb P_0\|\mathbb P_{u,\delta})\leq1/8$, so Pinsker's inequality yields

$$
\operatorname{TV}(\mathbb P_0,\mathbb P_{u,\delta})\leq\frac14.
$$

Threshold $\widehat p(u)$ at $1/2+\delta/2$. Whenever the resulting test is wrong, the squared prediction error at $u$ is at least $\delta^2/4$. The larger of the risks under the two hypotheses is therefore at least

$$
\frac{\delta^2}{8}
 \bigl(1-\operatorname{TV}(\mathbb P_0,\mathbb P_{u,\delta})\bigr)
\geq\frac{3\delta^2}{32}
\geq\frac1{256}\min\!\left\{\Delta^2,\frac NT\right\}.
\tag{14.10}
$$

This establishes the lower half of (14.2), without restricting computation, randomization, adaptivity, or the finite lengths of the experimental words.

#### 14.4.2. An adaptive tournament with an independent amplitude estimate

View the $N$ length-$k$ words as Bernoulli arms, at most one of which has mean greater than $1/2$. If $\Delta^2\leq N/T$, output the constant prediction $\widehat p\equiv1/2$. Its risk is at most $\Delta^2$.

It remains to treat $\Delta^2>N/T$. Since $\Delta^2\leq1/64$, this branch implies $T>64N$. Put

$$
M_{\mathrm{pad}}=2^{\lceil\log_2N\rceil},
\qquad
N\leq M_{\mathrm{pad}}\lt 2N,
$$

and pad the candidate set with formal dummy arms whose mean is known to be exactly $1/2$. Run $\log_2M_{\mathrm{pad}}$ rounds of a binary tournament. At round $r\geq1$, independently sample each surviving genuine arm

$$
b_r=\left\lceil\frac{rT}{16M_{\mathrm{pad}}}\right\rceil
\tag{14.11}
$$

times. A dummy arm is assigned its known mean at no observation cost. Pair the survivors, retain the arm with the larger empirical mean in each pair, and break ties deterministically.

At most $M_{\mathrm{pad}}/2^{r-1}$ genuine arms are sampled in round $r$. The total tournament cost is bounded deterministically by

$$
\begin{aligned}
\sum_{r\geq1}\frac{M_{\mathrm{pad}}}{2^{r-1}}
   \left(\frac{rT}{16M_{\mathrm{pad}}}+1\right)
&\leq\frac T4+2M_{\mathrm{pad}}\\
&\leq\frac{3T}{8}.
\end{aligned}
\tag{14.12}
$$

Here $\sum_{r\geq1}r/2^{r-1}=4$, $\sum_{r\geq1}2^{1-r}=2$, and $T>32M_{\mathrm{pad}}$. Thus the budget also permits $n_{\mathrm{amp}}=\lfloor T/2\rfloor$ fresh observations of the final genuine arm. If a dummy wins the tournament, replace it by any fixed genuine arm. Denote the resulting arm by $\widehat u$, let $\overline Y$ be its fresh empirical mean, and set

$$
\widehat\delta
=\Pi_{[0,\Delta]}\!\left(\overline Y-\frac12\right),
\qquad
\widehat p(v)
=\frac12+\widehat\delta\,\mathbf1\{v=\widehat u\}.
\tag{14.13}
$$

Suppose first that $\delta>0$. Conditional on the true arm surviving until round $r$, its competitor is either a baseline genuine arm or a dummy. Hoeffding's inequality bounds the conditional probability of losing that comparison by $\exp(-b_r\delta^2/2)$. A union bound over the elimination rounds of the true arm, rather than over all candidate arms, gives

$$
\begin{aligned}
\Pr\{\widehat u\ne u\}
&\leq\min\!\left\{1,
      \sum_{r\geq1}\exp\!\left(-\frac{rT\delta^2}
                                        {32M_{\mathrm{pad}}}\right)
      \right\}\\
&=\min\!\left\{1,
      \frac1{\exp(T\delta^2/(32M_{\mathrm{pad}}))-1}
      \right\}.
\end{aligned}
\tag{14.14}
$$

For every $a>0$,

$$
a\min\!\left\{1,\frac1{e^a-1}\right\}\leq1.
$$

Consequently,

$$
\delta^2\Pr\{\widehat u\ne u\}
\leq\frac{32M_{\mathrm{pad}}}{T}
\lt \frac{64N}{T}.
\tag{14.15}
$$

Condition now on the selected arm, before taking the independent amplitude sample. If $\widehat u=u$, projection onto $[0,\Delta]$ cannot increase squared error, and

$$
\mathbb E\bigl[(\widehat\delta-\delta)^2
                \mid\widehat u=u\bigr]
\leq\frac1{4n_{\mathrm{amp}}}.
$$

If $\widehat u\ne u$, its true excess mean is zero, so

$$
\mathbb E\bigl[\widehat\delta^2
                \mid\widehat u\ne u\bigr]
\leq\frac1{4n_{\mathrm{amp}}}.
$$

In the latter event the uniform squared loss is

$$
\max\{\delta^2,\widehat\delta^2\}
\leq\delta^2+\widehat\delta^2.
$$

Therefore

$$
\begin{aligned}
\mathbb E\ell_H(\widehat p,p_{u,\delta})
&\leq\delta^2\Pr\{\widehat u\ne u\}
      +\frac1{4n_{\mathrm{amp}}}\\
&\leq\frac{64N}{T}+\frac1T
\leq\frac{65N}{T}.
\end{aligned}
\tag{14.16}
$$

The bound $1/(4\lfloor T/2\rfloor)\leq1/T$ holds in the present large-budget branch. At $\delta=0$, the same risk bound follows directly from the independent final sample. Combining this branch with the constant-predictor branch proves the upper half of (14.2), with $70$ a convenient rounded constant. The algorithm does not know the hidden word or its amplitude. It uses only the known envelope $\Delta$, and its observation cost is at most $T$ on every transcript.

### 14.5. Honest certification at the rank-one null

Suppose a procedure returns a center function $\widehat p$ and a nonnegative random radius $R$, and is uniformly honest over the family:

$$
\inf_{u\in[s]^k,\,0\leq\delta\leq\Delta}
\Pr_{u,\delta}\!\left\{
\sup_{|v|\leq H}|\widehat p(v)-p_{u,\delta}(v)|\leq R
\right\}
\geq1-\alpha.
$$

Fix $0\lt \delta\leq\Delta$ and $\alpha,\beta\in(0,1)$ with $2\alpha+\beta\lt 1$. Assume that, at the null,

$$
\Pr_0\{R\lt \delta/2\}\geq1-\beta.
\tag{14.17}
$$

Let $A$ be the event that the band contains the entire null behavior and has radius less than $\delta/2$. Then

$$
\Pr_0(A)\geq1-\alpha-\beta.
$$

Under any alternative $p_{u,\delta}$, event $A$ excludes that alternative. Indeed, at its hidden word $u$, containment of the null gives $\widehat p(u)\leq1/2+R$, so the upper endpoint of the band is at most $1/2+2R\lt 1/2+\delta$. Honesty therefore implies $\Pr_{u,\delta}(A)\leq\alpha$. Data processing for KL divergence and (14.9) yield, for every $u$,

$$
\mathbb E_0n_u\,
\operatorname{kl}\!\left(
\operatorname{Ber}\!\left(\frac12\right)
\middle\|
\operatorname{Ber}\!\left(\frac12+\delta\right)\right)
\geq\operatorname{kl}(1-\alpha-\beta\|\alpha).
$$

The monotonicity needed here follows from $1-\alpha-\beta>\alpha$. Summing over all $N$ candidate words and using the one-shot KL bound gives

$$
T\geq\frac{N}{3\delta^2}
          \operatorname{kl}(1-\alpha-\beta\|\alpha).
\tag{14.18}
$$

This requirement is evaluated at the simple true null, whose behavior Hankel rank is one. The confidence band must nevertheless explore the ambient family before certifying a small uniform radius. The conclusion concerns honest coverage; it does not rule out a pointwise estimator chosen specifically for the known null, guarantees conditional on a valid observable certificate, or additional information supplied by other preparation and measurement interfaces.

An expected-radius version follows from the same construction. For $\alpha\leq1/8$, every such honest band satisfies

$$
\mathbb E_0R^2
\geq\frac1{192}\min\!\left\{\Delta^2,\frac NT\right\}.
\tag{14.19}
$$

To prove this, choose $u$ and $\delta$ as in Section 14.4.1, so the transcript laws have total variation distance at most $1/4$. Under the null, the event that the band contains the null has probability at least $1-\alpha$, and the event that it contains $p_{u,\delta}$ has probability at least $1-\alpha-1/4$. Their intersection thus has probability at least

$$
\frac34-2\alpha\geq\frac12.
$$

On that intersection, the interval at $u$ contains two numbers separated by $\delta$, so $R\geq\delta/2$. Consequently

$$
\mathbb E_0R^2\geq\frac{\delta^2}{8}
\geq\frac1{192}\min\!\left\{\Delta^2,\frac NT\right\},
$$

which proves (14.19). This is an expected honest-radius lower bound, not a pointwise minimax lower bound for an estimator that is permitted to assume the null.

### 14.6. Dimension, mixing, and the experimental depth

Choose $\gamma=1/(k+1)$. Then

$$
(1-\gamma)^k
=\left(\frac{k}{k+1}\right)^k
\geq e^{-1},
$$

because $k\log(1+1/k)\leq1$. Hence $\Delta\geq1/(8e)$. For any sufficiently small fixed target squared error, (14.2) requires and, within this family, permits a number of shots proportional to

$$
N=s^k=s^{d/2-1}.
$$

Every letter remains strictly Choi positive and has the common equilibrium $I/d$. Moreover, (14.6) gives convergence to this equilibrium in $O(d\log(1/\varepsilon))$ steps at trace-norm accuracy $\varepsilon$. Thus these regularity properties, even with a mixing scale at most linear in dimension for fixed accuracy, do not suffice for polynomial black-box behavioral calibration.

If $\gamma$ is fixed independently of $k$, the correct frontier retains the attenuation of the observable signal:

$$
\mathcal R_{T,H}
=\Theta\!\left(
\min\!\left\{\frac{(1-\gamma)^{2k}}{64},\frac{s^k}{T}\right\}
\right),
\qquad H\geq k.
\tag{14.20}
$$

The constants implicit in this statement can be chosen universal, as in (14.2). When the requested accuracy is coarser than the attenuated spike, the constant predictor already suffices. Strict positivity and a fixed contraction factor therefore must not be confused with a dimension-independent lower bound on the observable signal.

The roles of experimental and prediction depth are exact for this construction. If $H\lt k$, every target probability is $1/2$, and the prediction risk on the family is zero. If $H\geq k$ but experiments are restricted to length at most $L\lt k$, every transcript law is identical under all parameters. Comparing the null with an amplitude-$\Delta$ alternative then gives a minimax risk bounded below by a universal positive multiple of $\Delta^2$, for every $T$. If $L\geq k$, the tournament above is admissible because it queries only length-$k$ words. Longer queries provide no further information, by the complete response law (14.1).

The physical dimension of the displayed construction is exactly $2(k+1)$. An embedding into an arbitrary larger dimension while retaining all stated regularity properties would require a separate construction; it is not implicit here. Nor does (14.2) claim that $d/2-1$ is the sharp worst-case dimension exponent for the full class of CPTP libraries.

### 14.7. Relation to membership-query and partially observed learning lower bounds

Appendix A gives the complementary physical hidden-word and prescribed-suffix lower bounds under this experiment interface. Writing $D=d^2-1$ and $a_d=(2dD)^{-1}$, its unital construction has hidden-word length $D-1$, signal envelope $a_d^{D-1}/(8d)$, and a strictly positive Choi matrix. Its general CPTP construction has suffix length $D$ and envelope $a_d^D/4$. It also permits arbitrarily long calibration words and uses the same adaptive KL counting argument as Section 14.4.1. Thus neither an alphabet-dependent lower bound nor a physical singleton realization is new here.

The comparison involves a tradeoff. The earlier construction reaches the longer operator-space depths $d^2-2$ and $d^2-1$, but its observable signal decreases strongly with $d$. In the present construction, $d=2(k+1)$ and $\gamma=1/(k+1)$ give the dimension-independent envelope $\Delta\geq1/(8e)$, and hence an exponential obstruction at fixed prediction precision. The lower search exponent $k=d/2-1$ is the cost of this constant-precision construction; the new result does not dominate the earlier lower bound at every dimension and accuracy. Section 14.4 additionally supplies a matching adaptive upper bound without a logarithmic loss for the specified observable family, and Section 14.5 quantifies honest certification at its rank-one null.

The earlier Choi bound $J(\Phi_a)\succeq I_{d^2}/(2d)$ already implies positivity improvement and, for its unital family, uniqueness of the invariant state $I/d$ and a trace-zero contraction factor at most $1/2$: write $\Phi_a=\mathcal D/2+\Psi_a/2$ with $\Psi_a$ CPTP. These regularity consequences alone are therefore not additional claims of this section. The explicit entanglement-breaking realization, the constant-precision regime, and the stated risk and confidence consequences must be assessed with that inheritance made explicit.

The hidden-word search mechanism has classical antecedents. Balcázar, Díaz, Gavaldà, and Watanabe, *The Query Complexity of Learning DFA*, Theorem 3.1, use the empty language together with singleton languages of length $k$ to establish an exponential lower bound for randomized membership-only learning of complete automata with $k+2$ states. Their [author-hosted paper](https://www.cs.upc.edu/~gavalda/papers/ngc.pdf) contains the theorem and its proof. Thus the singleton-language search obstruction itself is not new.

Chen, Wang, Xiong, Mei, and Bai, *Lower Bounds for Learning in Revealing POMDPs*, ICML 2023, discuss the non-revealing combination lock and its action-sequence search cost, and establish stronger lower bounds for revealing POMDPs; see Sections 1.1 and 5.1–5.2 of the [published paper](https://proceedings.mlr.press/v202/chen23ae/chen23ae.pdf). The terminal-only reset interface and homogeneous unital quantum channels considered here impose different restrictions. The present result is not a general improvement of their POMDP bounds. Conversely, the revealing assumptions studied by Liu, Chung, Szepesvári, and Jin, *When Is Partially Observable Reinforcement Learning Not Scary?*, COLT 2022, support polynomial learning in their setting; see the [official publication page](https://proceedings.mlr.press/v178/liu22f.html). Such observability assumptions are additional information beyond regularity of the internal channels.

The refinement supplied here is a constant-precision, dimension-linear realization of the exact all-word response law that retains the stated regularity properties and is explicitly entanglement breaking. The accompanying statistical results give the matching adaptive squared-risk frontier without a logarithmic loss and an honest-certification obstruction evaluated at a rank-one behavior. Together with the constructive residual certificate, they separate validity and conditional approximation quality from the unavoidable cost of exploring an insufficiently informative experiment family.

## 15. Adaptive discovery of a finite positive-anchor model

This supplementary construction chooses the anchors from data. Its
unconditional termination guarantee allows longer queries than the fixed
short-table theorem, and accounts explicitly for that cost.

### 15.1. Procedure

Retain $M=d^2-1$, $L=M-1$, and the suffix set $\mathcal{V}_L$. For a reachable prefix $u$, define its true profile by
$$
 h_u=(p(uv))_{v\in\mathcal{V}_L}\in[0,1]^{J_L}.
$$

Fix $0\lt \tau\le1$ and a simultaneous entrywise radius $\eta\ge0$. Start with
$P=\{\varnothing\}$. Cache estimates of $h_u(v)$ so the same measured word
always uses the same assigned estimate. At a stage, collect profiles for each
$u\in P$ and each successor $ua$, $a\in A$. For each successor solve
$$
 \widehat d(ua,P)=
 \min_{\lambda\ge0,\ \mathbf{1}^\top\lambda=1}
 \left\|\widehat h_{ua}-\sum_{u'\in P}\lambda_{u'}\widehat h_{u'}\right\|_\infty .
\tag{D1}
$$
This is a rational linear program when the table is rational.

- If every optimum is at most $\tau+2\eta$, stop and retain the corresponding
  coefficient vectors as the columns of the stochastic predictors $T_a$.
- Otherwise choose any successor with larger optimum and add its word $ua$
  to P. No exact latent state or rank is used to make the choice.

At termination the computed positive residual is at most $\tau+2\eta$.
The same-data certificate (C21) therefore gives, for every $|w|\le H$,
$$
 |\widehat f(w)-p_\Phi(w)|
 \le \min\{1,\eta+(\tau+4\eta)S_M(H)\}.
\tag{D2}
$$

### 15.2. Finite termination without a distinguishability condition

Let q be the affine dimension of the set of true reachable profiles
$\{h_u:u\in A^*\}$. This q is an analysis parameter, not a quantity the
procedure claims to identify. The profiles are affine images of density
matrices, so $0\le q\le M$.

#### Theorem D1 (Finite adaptive discovery)

On the event that every used table estimate has error at most $\eta$, the
procedure stops after choosing at most
$$
 \left\lfloor(1+2/\tau)^q\right\rfloor
 \le \left\lfloor(1+2/\tau)^M\right\rfloor
\tag{D3}
$$
anchors. Every anchor has length at most one less than the final anchor count,
and the longest measured word has length at most $r+M-1$, where r is that
count. There are at most $r(1+s)J_L$ distinct measured words.

**Proof.** Uniform entrywise error implies, for any simplex vector $\lambda$,
$$
 \left|
 \left\|\widehat h_{ua}-\sum\lambda_{u'}\widehat h_{u'}\right\|_\infty
 -
 \left\|h_{ua}-\sum\lambda_{u'}h_{u'}\right\|_\infty
 \right|\le2\eta.
$$
Taking the minimum preserves this inequality. A newly selected successor has
true distance greater than $\tau$ from the convex hull of previous true
anchor profiles. It is therefore at distance greater than $\tau$ from
every preceding anchor profile.

All differences $h_u-h_\varnothing$ have infinity norm at most one.
In the q-dimensional affine span, equip the translated vector space with the
restricted infinity norm. The open radius-$\tau/2$ balls about selected
profiles are pairwise disjoint and contained in the radius-$(1+\tau/2)$
ball about $h_\varnothing$. Translation-invariant q-dimensional volume
therefore gives
$$
 r(\tau/2)^q\le(1+\tau/2)^q.
$$
For q=0 every profile is the same and no successor is added, giving r=1.
This proves D3. It also proves termination: any further failed closure test
would add a point violating D3.

Each new anchor is one letter longer than an earlier one, proving the anchor
depth bound by induction. The query count and depth follow from the measured
set C1. Finally D2 follows from C21. $\square$

The termination bound contains no smallest singular value, margin between
distinct states, or reachability probability. The price is the explicit
accuracy-dependent packing bound and potentially long queries. This does
not imply a polynomial guarantee in the quantum dimension.

### 15.3. Certified finite-precision branching

A numerical LP objective by itself cannot justify the “add” branch used in
the packing proof. The distance in D1 has the dual description
$$
 d(z,\operatorname{conv}\{y_i\})
 =\max_{\|a\|_1\le1}\left(a^\top z-\max_i a^\top y_i\right).
\tag{D4}
$$
A rational simplex vector gives an exactly checked upper bound U; a rational
a with $\|a\|_1\le1$ gives an exactly checked lower bound D. Strong LP duality
allows the gap $U-D$ to be reduced to any prescribed $\zeta>0$.

Use the following robust stopping rule instead of assuming an exact optimizer.

- Obtain primal/dual witnesses with $U-D\le\zeta$ for every tested successor.
- If every U is at most $\tau+2\eta+\zeta$, stop.
- Otherwise select a successor with $U>\tau+2\eta+\zeta$. Its lower bound
  obeys $D>\tau+2\eta$, so its true distance is greater than $\tau$ and the
  packing proof applies unchanged.

The final certificate is then
$$
 \min\{1,\eta+(\tau+4\eta+\zeta)S_M(H)\}.
\tag{D5}
$$
Primal/dual witness verification is rational linear algebra and inequalities;
a floating-point optimizer is only a source of candidate witnesses. The
prediction matrix at termination is column stochastic because its checked
columns are the primal simplex witnesses.

D4 is standard convex duality for distance in a norm; it is not claimed as
new. For completeness, every allowed a gives a lower bound by Hölder's
inequality. Equality follows by separating the convex hull from the open
infinity-norm ball of radius strictly below their distance, normalizing the
separating functional in dual one-norm, and taking the limit. Compactness of
the simplex gives attainment.

### 15.4. A genuine finite-sample algorithm

A deterministic ambient upper cap
$$
 \bar r=\left\lceil(1+2/\tau)^M\right\rceil,\qquad
 \bar N=\bar r(1+s)J_L
$$
can be imposed. Stop with “uncertified cap reached” if the cap would be
exceeded. On the simultaneous event this branch never occurs.

For $\eta>0$, each newly requested word is sampled with n fresh reset shots and cache the mean.
Words can be chosen adaptively, because conditional on past observations
the fresh block remains a sample of n Bernoulli trials with that word's
correct mean. Conditional Hoeffding and a union bound over at most
$\bar N$ blocks give all required intervals with probability $1-\alpha$
using
$$
 n\ge\frac{\log(2\bar N/\alpha)}{2\eta^2}.
\tag{D6}
$$
Thus on this event the actual used shot count is at most
$$
 r(1+s)J_L
 \left\lceil\frac{\log(2\bar N/\alpha)}{2\eta^2}\right\rceil ,
\tag{D7}
$$
with r satisfying the smaller actual-q bound D3. The algorithm need not know
q to enjoy this sample-count bound. Its *confidence exponent* remains the
ambient M in $S_M$, consistently with the honest adaptation lower bound.

At a stage with r anchors, there are $sr$ independent LPs, each with r simplex
variables and one radius variable and $2J_L$ residual inequalities.
Only the explicitly measured scalar table is passed to them.

### 15.5. Fixed query-depth caps must be distinguished

If experiments are restricted to length at most $D_{\max}$, an anchor
requires $|u|+M\le D_{\max}$. The same algorithm can stop whenever D2 or D5
is small enough. If its next required anchor violates the cap, it must return
the checked residual and the blocked successor, or abstain. D3 does not turn
into a guarantee of success at a fixed shorter depth.

In particular:

- $D_{\max}=2M$ allows anchors through M and preserves the arbitrary-
  CPTP calibration depth of Section 9.
- The general guaranteed-discovery result instead has
  $D_{\max}\le \bar r+M-1$, a different explicitly costed interface.
- The signed three-anchor coherent-rotation example uses anchor depth two,
  so at d=2 all required queries have length at most five. Its constant
  signed model succeeds inside the original short interface even though
  exact finite convex-anchor closure is impossible.

This construction gives a finite discovery guarantee and a stopping certificate. It does
not claim globally optimal anchor count, equality with Hankel rank, or a
short-query theorem in an interface where longer queries were actually used.

## 16. Reproducible calculations and limits of the guarantees

### 16.1. A noisy table fitted without the physical transitions

The rational four-anchor rotation example in Section 11.4 has alphabet
$\{a,b\}$, anchors $(\varnothing,b,b^2,b^3)$, and suffix depth two.
After identical words are merged, its required table contains 39 words,
with maximum length six. The supplied diagnostic table adds rational
perturbations of absolute size at most $10^{-6}$ to the exact probabilities.
The fitting program receives that table and the anchor specification;
the ideal physical transition matrices are explicitly omitted from its
input. It runs 20,000 projected-subgradient iterations per letter, retains
its best candidate, converts the matrices to rational entries, and applies
centered norm repair. All mass, contraction, and observed residual checks
then use exact rational arithmetic.

This numerical fitter uses floating-point SVD to generate candidates.
It does not run the conservative Bernstein schedule of Theorem O3 or
inherit that schedule's exact-arithmetic objective-gap guarantee.

The observed residual is bounded above by

$$
 d_\mathrm{obs}\le\frac{3985121619}{1125899906842624}
 \lt 3.539500\times10^{-6}.
$$

For qubits, trace norm on traceless Hermitian matrices is proportional to
Hilbert--Schmidt norm, so the Hilbert version of C5 is valid for all
CPTP libraries. It gives $S_3(6)=465$ and $S_3(12)=3414$. With $r=4$
and $\eta=10^{-6}$ the exact outward bounds are

| Target horizon | Greatest query length | Certified uniform probability error |
|---:|---:|---:|
| 6 | 6 | $61711049677749467/17592186044416000000\approx0.00350786705$ |
| 12 | 6 | $226427704179082489/8796093022208000000\approx0.02574184966$ |

The second line extrapolates beyond the longest measured sequence.
These are conditional guarantees for a synthetic bounded-noise table,
not experimental measurements of hardware, a test of empirical coverage,
or a claim of practical shot efficiency at $\eta=10^{-6}$. The finite-shot
theorem instead supplies a valid sampling event via C26. The floating-point
optimization gap is not certified; the final error bounds require only
the exact repaired matrices and their recomputed residual.

The source files `fit_anchor_predictor.py`, `run_anchor_learning.py`,
and `exact_anchor_certificate.py` implement these three distinct steps.
The input table, numerical candidates, repaired rational candidates,
and exact certificates are retained separately. Rechecking a certificate
does not require rerunning the numerical optimizer.

### 16.2. Finite diagnostics and their scope

The rational rotation checks compare the explicit four-anchor model
against its physical response on all 8,191 words through length twelve.
Additional checks cover 2,047 noisy predictions, 294 polynomial-sum
identities, a zero-diagonal PSD rejection, a slightly expansive candidate,
and both valid centered repair and invalid whole-matrix scaling.
These computations test the implementation; C1 is established by its
proof for every word and horizon, not by enumeration.

For the hidden-word construction, rational checks examine 75 libraries,
177 letter channels, 6,003 probabilities, 75 Hankel ranks and 1,020
tournament budgets. The honest-horizon calculation checks interpolation
moments, exact short-word zeros, and the Rolle bounds with rational
arithmetic; low-dimensional floating-point Choi and state-iteration
checks are explicitly distinguished from those exact identities.
Neither finite numerical experiment substitutes for an all-dimensional
proof of complete positivity or coverage.

The separate program `verify_bernstein_projection.py` checks 780 finite
exact identities or comparisons: 360 binomial identities, 144 binomial
inequalities, 270 schedule comparisons, and six cubic-example checks.
These finite checks support debugging; Lemma O2 and Theorem O3 are proved
above independently of them. For 34 fixed matrices and degrees 16, 64,
and 256, float64 direct matrix-power evaluation fails its diagnostic
bounds in 18 of 102 cases, with severe loss of feasibility. The alternative
de Casteljau evaluation meets the same diagnostic bounds in all 102 cases.
The recorded failures are retained. Neither experiment is a uniform
floating-point error analysis or a certified execution of the potentially
large schedule O4. Both evaluated polynomial routines avoid spectral
calls; a separate spectral reference is used only to measure their errors.

### 16.3. The remaining mathematical and practical boundaries

The suffix table can be exponential in $d^2$, and the explicit normed-space
constants can be large. Polynomial computation here refers to the
explicit supplied table, matrix dimensions, and the stated inverse
optimization accuracy in a real-arithmetic model. It is not a claim
of efficient calibration for arbitrary high-dimensional devices.
Theorem O3 specifies elementary scalar operations, including square roots,
and counts them with exact storage. Bit growth, numerical conditioning,
and a verified floating-point objective gap remain outside that theorem.
Selecting a globally smallest anchor subset is not solved. The signed
class has a common coefficient center and therefore is not a universal
zero-residual realization class. The positive discovery procedure has
an unconditional finite bound only when its longer queries are allowed.

The true system is a fixed memoryless library; every shot resets to the
same state and uses the same final effect. Correlated gate errors,
ancilla-assisted experiments, different preparations, and richer
measurements are outside the asserted interface. The lower constructions
use specified nondegenerate probes, not every possible probe. Honest
coverage throughout a physical class is stronger than pointwise good
estimation at a known null. Algebraic Hankel rank is never inferred
from a noisy numerical threshold.

The fixed-depth horizon match in Section 13 and the exact subfamily risk
in Section 14 answer different questions. Their dimension exponents
are not asserted to match the worst-case suffix-table size, nor do they
give a complete joint minimax frontier. These limitations are part of
the statements. External peer review and complete proof-assistant
verification of the manuscript have not been completed.

## Appendix A. Operator-space depth and precision-dependent alphabet bounds

The following complementary construction reaches a larger word length
at the price of a strongly dimension-dependent signal. It is retained
to make the different precision regimes explicit. Its hidden-word and
adaptive-KL mechanisms are also the baseline for the comparison in
Section 14.7. The results do not imply a constant-precision lower bound
with an exponent proportional to $d^2$.

### A.1. Experiment and result

Fix a Hilbert-space dimension $d\ge2$, an alphabet $\mathcal A$ of size $s\ge1$, a full-rank state $\rho$, and a binary effect $0\lt E\lt I$. A word $w=(a_1,\ldots,a_n)$ is in order of application. Its probability is
$$
 p_{\Phi}(w)=\operatorname{tr}\bigl[E\,\Phi_{a_n}\cdots\Phi_{a_1}(\rho)\bigr].
$$
Each calibration shot starts anew in $\rho$, uses a word chosen from the previous binary observations and independent protocol randomization, and ends with the measurement $\{E,I-E\}$. There are $T\ge1$ shots, and word lengths during calibration may be arbitrary. The estimate is a table $\widehat p(w)$ of predictions for all $|w|\le H$. The criterion is the worst-case expectation of $\max_{|w|\le H}|\widehat p(w)-p_{\Phi}(w)|^2$.

Put $M=d^2-1$ and $\delta=(2dM)^{-1}$. For each of the following channel classes a single probe, specified below and depending only on $d$, has this property.

**Theorem A.1 (Precision-dependent alphabet bound).** For general trace-preserving quantum channels let $L=M$ and $\eta=\delta^M/4$. For unital channels let $L=M-1$ and $\eta=\delta^{M-1}/(8d)$. If $H\ge L$, the minimax criterion above is at least
$$
 \frac1{256}\min\{\eta^2,s^L/T\}.
 \tag{A.1}
$$
All witnessing channels have positive definite Choi matrices. For the unital family the change in the probability occurs only at the designated word of length $L$. For the general family the change occurs only on words ending in the designated suffix of length $L$.

Thus even with arbitrarily long calibration words, the alphabet cost of reaching squared accuracy below a fixed multiple of $\eta^2$ can be of order $s^{d^2-1}$ in this experiment. The amplitudes here depend strongly on $d$; (A.1) gives the statistical dependence on alphabet size at its stated precision.

### A.2. Physical channels with a single distinguishing word

Choose a Hilbert–Schmidt orthonormal traceless Hermitian basis $F_1,\ldots,F_M$. Each has operator norm at most one. Let $\mathcal D(X)=(\operatorname{tr}X)I/d$ and set $E=I/2+F_M/4$. The reference library uses $\mathcal D$ at every letter. Its probability is $1/2$ for every word with either of the preparations below, including the empty word.

First consider unital libraries. Use $\rho=I/d+F_1/(2d)$, whose smallest eigenvalue is at least $1/(2d)$. For a designated word $u=(u_1,\ldots,u_{M-1})$ and amplitude multiplier $\gamma\in[0,1]$, define
$$
 \Phi^u_a(X)=\mathcal D(X)+
 \delta\sum_{j=1}^{M-1}\boldsymbol 1\{a=u_j\}\,
                   c_jF_{j+1}\operatorname{tr}(F_jX),\qquad
 c_j=1\ (j\lt M-1),\quad c_{M-1}=\gamma .
 \tag{A.2}
$$
The maps fix $I/d$ and preserve trace. In the convention with input index first, the Choi matrix of $X\mapsto B\operatorname{tr}(A X)$ is $A^{\mathsf T}\otimes B$. Each summand perturbing the Choi matrix of $\mathcal D$ has operator norm at most $\delta$. There are at most $M$ summands, and the Choi matrix of $\mathcal D$ is $I_{d^2}/d$. Therefore the smallest Choi eigenvalue is at least $1/(2d)$.

Starting from the traceless part $F_1/(2d)$, each map sends the $F_j$ coordinate to the $F_{j+1}$ coordinate only if its letter matches $u_j$. Upon reaching $F_M$ it disappears at the next letter. Only the $F_M$ coordinate is read by $E$. Thus the alternative's probabilities are exactly
$$
 p_{\Phi^u}(w)=\frac12+\gamma\eta\,\boldsymbol1\{w=u\}.
 \tag{A.3}
$$

For the full trace-preserving class use the same effect and $\rho=I/d$. Given $u=(u_1,\ldots,u_M)$, define
$$
 \Phi^u_a(X)=\mathcal D(X)+
 \delta\boldsymbol 1\{a=u_1\}F_1\operatorname{tr}X+
 \delta\sum_{j=1}^{M-1}\boldsymbol 1\{a=u_{j+1}\}\,
                 c_jF_{j+1}\operatorname{tr}(F_jX),
 \tag{A.4}
$$
with the same multipliers. The extra Choi summand has operator norm at most $\delta$, so the stated positive lower bound on the spectrum still holds. Trace preservation follows from tracelessness of all $F_j$. After the $k$th letter the $F_1$ coefficient is $\delta\,\boldsymbol 1\{a_k=u_1\}$. Each other coefficient is obtained from its predecessor at step $k-1$, multiplied by $\delta c_j$ and the corresponding match indicator. This recursion gives
$$
 p_{\Phi^u}(w)=\frac12+\gamma\eta\,\boldsymbol1\{w
       \text{ ends in }u\},
 \tag{A.5}
$$
where the indicator is zero for $|w|\lt M$. Every possible calibration shot therefore tests at most one designated word from $\mathcal A^L$.

### A.3. Adaptive statistical lower bound

Let $P_0$ denote the law of the complete calibration transcript under the reference and $P_u$ that under (A.2) or (A.4). Include the independent initial randomization and all selected words in the transcript. The word-selection law at a given history is the same under $P_0$ and $P_u$. Let $N_u$ count the number of selected words that test $u$. By (A.3) or (A.5), $\sum_{u\in\mathcal A^L}N_u\le T$ on every transcript. Hence for at least one $u$ we have $\mathbb E_0N_u\le T/s^L$.

For any $\epsilon=\gamma\eta\le\eta$, the relative-entropy chain rule and the Bernoulli relative entropy give
$$
 D_\mathrm{KL}(P_0\Vert P_u)
 =\mathbb E_0N_u\,D_\mathrm{KL}(\operatorname{Ber}(1/2)\Vert
                                     \operatorname{Ber}(1/2+\epsilon))
 \le 3\epsilon^2 T/s^L .
$$
The final inequality uses $-\tfrac12\log(1-4\epsilon^2)\le3\epsilon^2$ for $\epsilon\le1/4$. Set $\epsilon=\min\{\eta,\sqrt{s^L/(24T)}\}$ so the total variation distance is at most $1/4$ by Pinsker's inequality. At the word $u$, the two probabilities differ by $\epsilon$. Testing which probability is closer to $\widehat p(u)$ has squared error at least $\epsilon^2/4$ whenever the test fails. The sum of the error probabilities under the two laws is at least one minus their total variation. Thus their larger squared risk is at least $3\epsilon^2/32$, which implies (A.1). Since the distinguished word lies within the prediction horizon, the maximum-error criterion gives the same lower bound.

### A.4. Length in the constant-reference construction

For an arbitrary library and a fixed state, the real span of the output states reachable through words of length at most $k$ is an increasing sequence. If two consecutive spans agree, the span is invariant under every channel and never increases again. It starts from a one-dimensional space, so by depth $d^2-1$ it contains every reachable state. If $p_\Phi(w)$ equals a constant $c$ through that depth, the linear functional $X\mapsto\operatorname{tr}[(E-cI)X]$ vanishes on the span and hence on every reachable state. This is especially simple in the unital class: subtract $I/d$ from each output and use the traceless space of dimension $M$. If $c=\operatorname{tr}(E I/d)$, the constant can first be contradicted by depth at most $M-1$. The model in (A.2)–(A.5) reaches these two length limits for its respective constant reference. General comparisons between nonconstant behaviors may have a larger required depth.

## References

[1] W.-G. Tzeng. A Polynomial-Time Algorithm for the Equivalence of Probabilistic Automata. *SIAM Journal on Computing* 21(2), 216–227 (1992). DOI: https://doi.org/10.1137/0221017. This work also treats approximate equivalence of positive probabilistic automata; it is not described here as exclusively an exact-equivalence paper.

[2] M. Petreczky, L. Bako and J. H. van Schuppen. Realization theory of discrete-time linear switched systems. *Automatica* 49(11), 3337–3344 (2013). DOI: https://doi.org/10.1016/j.automatica.2013.07.022. Author manuscript: https://arxiv.org/abs/1103.1343.

[3] Q. Wang, J. Liu and M. Ying. Equivalence checking of quantum finite-state machines. *Journal of Computer and System Sciences* 116, 1–21 (2021). DOI: https://doi.org/10.1016/j.jcss.2020.08.004. Technical reading uses author manuscript arXiv:1901.02173v3 (2022), especially Theorem 3.3 and the finite-dimensional proofs: https://arxiv.org/abs/1901.02173.

[4] N. G. de Bruijn. On Turán's first main theorem. *Acta Mathematica Academiae Scientiarum Hungaricae* 11(3–4), 213–216 (1960). DOI: https://doi.org/10.1007/BF02020939.

[5] D. Batenkov and Y. Yomdin. Taylor domination, Turán lemma, and Poincaré–Perron sequences. *Contemporary Mathematics* 659 (2016). DOI: https://doi.org/10.1090/conm/659/13162. Author offprint: https://dimabatenkov.info/pdf/mordukhovich_taylor_2016.pdf.

[6] L. Demanet and N. Nguyen. The recoverability limit for superresolution via sparsity. Author manuscript (2015). https://math.mit.edu/icg/papers/scaling-superres.pdf. The cited role is the sharp superresolution exponent and finite-difference mechanism, not an equality of experimental models.

[7] P. Heinrich and J. Kahn. Strong identifiability and optimal minimax rates for finite mixture estimation. *The Annals of Statistics* 46(6A), 2844–2870 (2018). DOI: https://doi.org/10.1214/17-AOS1641.

[8] S. Kiefer and B. Wachter. Stability and Complexity of Minimising Probabilistic Automata. *ICALP 2014*, Part II, LNCS 8573, 268–279. DOI: https://doi.org/10.1007/978-3-662-43951-7_23. Author proceedings copy: https://archive.model.in.tum.de/um/bibdb/kiefer/14KW-ICALP.pdf. Especially Proposition 3 and Theorem 4.

[9] S. Oymak and N. Ozay. Revisiting Ho–Kalman based system identification: robustness and finite-sample analysis. *IEEE Transactions on Automatic Control* 67(4), 1914–1928 (2022). DOI: https://doi.org/10.1109/TAC.2021.3083651.

[10] A. Bakshi, A. Liu, A. Moitra and M. Yau. A New Approach to Learning Linear Dynamical Systems. *Proceedings of STOC 2023*, 335–348. DOI: https://doi.org/10.1145/3564246.3585247. Author manuscript: https://arxiv.org/abs/2301.09519.

[11] J. Watrous. Mixing doubly stochastic quantum channels with the completely depolarizing channel. *Quantum Information & Computation* 9(5–6), 406–413 (2009). DOI: https://doi.org/10.26421/QIC9.5-6-4. Publisher PDF: https://www.rintonpress.com/xxqic9/qic-9-56/0406-0413.pdf.

[12] J. Watrous. *The Theory of Quantum Information*. Cambridge University Press (2018). Author prepublication version, Chapters 2, 4 and 7: https://cs.uwaterloo.ca/~watrous/TQI/.

[13] B. Balle, P. Gourdeau and P. Panangaden. Bisimulation Metrics for Weighted Automata. *ICALP 2017*, LIPIcs 80, 103:1–103:14. DOI: https://doi.org/10.4230/LIPIcs.ICALP.2017.103. Extended journal version: *Bisimulation metrics and norms for real-weighted automata*, *Information and Computation* 282, 104649 (2022). DOI: https://doi.org/10.1016/j.ic.2020.104649. The cited work includes discounted perturbation bounds and critical fixed-point behavior (Section 6.1, equation (15), Theorem 27). The distinction is the present finite table-to-finite-horizon certificate, not an absence of earlier critical analysis.

[14] M. Petreczky, J.-P. Ortega, F. Rossmannek and B. Daróczy. Stability of input-output maps and their minimal realizations in state-linear, state-affine, LPV, and linear switched systems. *IEEE Control Systems Letters* 10, 1825–1830 (2026). DOI: https://doi.org/10.1109/LCSYS.2026.3709147. Only the original metadata and abstract were independently available for the current comparison; no unseen theorem is used in the proofs.

[15] P. Chuklanov. Parameterized equivalence checking of quantum circuit generators via weighted automata. arXiv:2611.12049 (2026). https://arxiv.org/abs/2611.12049. The inspected algorithmic error probability concerns randomized exact symbolic equivalence, a different error notion from (1.3).

[16] M. J. Colbrook. *Uniform polynomial product bounds and sharp Hölder continuity of the joint spectral radius*. Publicly posted manuscript, 11 September 2026, Theorem 1 and the approximate-extremal-norm construction. Fixed source revision: https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/0e916df335209819b5bf9bb8ed8f65ea978c049d/references/colbrook-jsr-growth-2026-09-11/manuscripts/uniform_growth_and_holder.tex. This is cited as publicly available prior work; it is not represented as a peer-reviewed journal publication.

[17] E. Nielsen, J. K. Gamble, K. Rudinger, T. Scholten, K. Young and R. Blume-Kohout. Gate Set Tomography. *Quantum* 5, 557 (2021). DOI: https://doi.org/10.22331/q-2021-10-05-557. Official full text: https://quantum-journal.org/papers/q-2021-10-05-557/pdf/.

[18] L. Li, D. Qiu, X. Zou, L. Li, L. Wu and P. Mateus. Characterizations of one-way general quantum finite automata. *Theoretical Computer Science* 419, 73–91 (2012). DOI: https://doi.org/10.1016/j.tcs.2011.10.021. Author full text: https://sqig.math.ist.utl.pt/pub/MateusP/12-LQZLWM-qfamix.pdf, Sections 3.3 and 6.

[19] H. Glaude and O. Pietquin. PAC learning of Probabilistic Automaton based on the Method of Moments. *Proceedings of ICML 2016*, PMLR 48. Official full text: https://proceedings.mlr.press/v48/glaude16.pdf. The comparison uses Algorithm 1 and Theorem 4, including the supplied complete residual basis and singular-value-dependent guarantee.

[20] B. Wolfe, M. R. James and S. Singh. Approximate Predictive State Representations. *Proceedings of AAMAS 2008*, 363--370. Author full text: https://web.eecs.umich.edu/~baveja/Papers/Wolfe_AAMAS08.pdf. The comparison concerns Section 3 and Theorem 3, not a claim that all approximate predictive representations require the same assumptions.

[21] B. Balle, X. Carreras, F. M. Luque and A. Quattoni. Spectral Learning of Weighted Automata: A Forward-Backward Perspective. *Machine Learning* 96, 33--63 (2014). DOI: https://doi.org/10.1007/s10994-013-5416-x. Author version: https://www.cs.upc.edu/~aquattoni/AllMyPapers/mlj_2014.pdf.

[22] A. Kulesza, N. Jiang and S. Singh. Spectral Learning of Predictive State Representations with Insufficient Statistics. *Proceedings of AAAI 2015*, 2715--2721. DOI: https://doi.org/10.1609/AAAI.V29I1.9635. Author full text: https://nanjiang.cs.illinois.edu/files/insufficient_aaai15.pdf.

[23] S. M. Siddiqi, B. Boots and G. J. Gordon. A Constraint Generation Approach to Learning Stable Linear Dynamical Systems. *Advances in Neural Information Processing Systems 20* (NeurIPS 2007). Official full text: https://papers.nips.cc/paper_files/paper/2007/file/13f9896df61279c928f19721878fac41-Paper.pdf. Stable fitting with convex spectral constraints is prior methodology.

[24] M. Fanizza, N. Galke, J. Lumbreras, C. Rouzé and A. Winter. Learning finitely correlated states: stability of the spectral reconstruction. arXiv:2312.07516v3 (2025). https://arxiv.org/abs/2312.07516. The comparison uses the spectral assumptions, Theorem 2.8 and Remark 2.9; no unverified journal publication is assumed.

[25] A. Carpentier and R. Nickl. On signal detection and confidence sets for low rank inference problems. *Electronic Journal of Statistics* 9, 2675--2688 (2015). DOI: https://doi.org/10.1214/15-EJS1087. Author version: https://arxiv.org/abs/1507.03829.

[26] A. Carpentier, J. Eisert, D. Gross and R. Nickl. Uncertainty Quantification for Matrix Compressed Sensing and Quantum Tomography Problems. *Progress in Probability* 74, 385--430 (2019). DOI: https://doi.org/10.1007/978-3-030-26391-1_18. Author version: https://arxiv.org/abs/1504.03234. This is a volume chapter; its observation model and losses differ from the reset-terminal model here.

[27] R. Brieger, I. Roth and M. Kliesch. Compressive Gate Set Tomography. *PRX Quantum* 4, 010325 (2023). DOI: https://doi.org/10.1103/PRXQuantum.4.010325. Author version: https://arxiv.org/abs/2112.05176.

[28] J. Nöller, N. Miklin, M. Kliesch and M. Gachechiladze. Classical certification of quantum gates under the dimension assumption. *Quantum* 9, 1825 (2025). DOI: https://doi.org/10.22331/q-2025-08-08-1825. Official full text: https://quantum-journal.org/papers/q-2025-08-08-1825/pdf/.

[29] J. Nöller, N. Miklin, M. Kliesch and M. Gachechiladze. Sound certification of memory-bounded quantum computers. arXiv:2411.04215v3 (2026). https://arxiv.org/abs/2411.04215. The comparison uses the known-dimension and fixed context-independent model assumptions; a final journal DOI has not been verified.

[30] N. Miklin and collaborators. Sound and Efficient Certification of High-Quality Qubit Operations: Theory and Experiment. arXiv:2608.17005 (2026). https://arxiv.org/abs/2608.17005. Indexed abstract and author institutional record: https://www.spp2514.kit.edu/projects/p3.php. The full text was unavailable to the present comparison; its detailed theorems are neither assumed nor ruled out.

[31] A. Miller, C. Ostrove, J. Hines, N. Siekierski, K. Young, R. Blume-Kohout and T. Proctor. Scalable linearized gate set tomography. arXiv:2605.11158 (2026). https://arxiv.org/abs/2605.11158. The inspected model uses ideal Clifford structure and restricted noise parameters; a final journal DOI has not been verified.

[32] E. Dogariu, A. P. Brahmbhatt and E. Hazan. Universal Learning of Nonlinear Dynamics. *Proceedings of ICML 2026*, PMLR 306, 25720--25762. Official page: https://proceedings.mlr.press/v306/dogariu26a.html. Author version: https://arxiv.org/abs/2508.11990. This provides contextual comparison of online prediction and approximation classes, not a theorem imported into the reset model.

[33] J. L. Balcázar, J. Díaz, R. Gavaldà and O. Watanabe. The Query Complexity of Learning DFA. Author full text: https://www.cs.upc.edu/~gavalda/papers/ngc.pdf. Theorem 3.1 supplies the direct empty-language/singleton membership-query precedent.

[34] F. Chen, H. Wang, C. Xiong, S. Mei and Y. Bai. Lower Bounds for Learning in Revealing POMDPs. *Proceedings of ICML 2023*, PMLR 202. Official full text: https://proceedings.mlr.press/v202/chen23ae/chen23ae.pdf. The terminal-only quantum construction is not a general improvement of their revealing-POMDP bounds.

[35] Q. Liu, A. Chung, C. Szepesvári and C. Jin. When Is Partially Observable Reinforcement Learning Not Scary? *Proceedings of COLT 2022*, PMLR 178. Official page: https://proceedings.mlr.press/v178/liu22f.html. Only the official abstract and metadata are used for the contextual role of revealing assumptions.

[36] A. Sobczyk. Deterministic Complexity Analysis of Hermitian Eigenproblems. *Proceedings of ICALP 2025*, LIPIcs 334, article 131. DOI: https://doi.org/10.4230/LIPIcs.ICALP.2025.131. The elementary arithmetic model is compared with Section 1.1 of the official full text: https://drops.dagstuhl.de/storage/00lipics/lipics-vol334-icalp2025/html/LIPIcs.ICALP.2025.131/LIPIcs.ICALP.2025.131.html.
