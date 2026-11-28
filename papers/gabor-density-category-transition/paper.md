---
title: "Critical Gabor phase retrieval: exact range, sharp conditioning, and programmable recoverable subspaces"
author: "Wen Weixiang"
date: "27 November 2026"
lang: en
---

## Abstract

We study individual recovery from complete Gabor magnitude data at and around critical sampling. For a two-dimensional weighted Fourier experiment with one simple zero, we characterize the complete range of its individually unique data: the familiar coefficient balance must be supplemented by square summability of dyadic positive frequency tails. The squared signal norm is comparable to that tail sum. On the same unique class, the best coefficient phase-selection constant is exactly \(\sqrt3\), the inverse is discontinuous at every point, and the sharp finite-band inverse constants grow as \(N\) globally but as \(\sqrt{\log N}\) at every fixed finitely supported target. We determine the exact residual uncertainty under a norm budget, including competitors that are themselves individually unique, and the exact deterministic minimax constants with known signal norm. These statements apply to the Gaussian on every full critical lattice. In a complementary construction, any finite complex phase-retrieving matrix can be realized inside one Schwartz-window critical Gabor experiment, with arbitrary finite-dimensional signal codes, explicit norm bounds, and uniqueness against all ambient \(L^2\) competitors. The construction preserves finite-frame stability within the code. Three simple Zak zeros are necessary and sufficient to admit a completely individually recoverable complex two-dimensional subspace. The paper also includes full proofs of the rectangular density classification, finite-zero local ambiguity, and two-zero sparse-fiber results used for context. All measurements are complete infinite arrays unless explicitly restricted to the constructed code; no unrestricted noisy reconstruction algorithm or external peer review is asserted.

## Reader's guide and principal conclusions

Phase retrieval asks which signals can be determined when a measurement records only a complex coefficient's magnitude. *Individual uniqueness* means that a specified signal has no competitor anywhere in complex \(L^2\), except a constant phase multiple. It is stronger than injectivity after both signals have been restricted to a model. Here the complete measured array is part of every exact uniqueness assertion. The finite-dimensional codes below remain individually unique in this stronger sense; their stability statements do restrict both signals to the code.

The critical experiment has two apparently conflicting features. Its individually unique states can be described exactly, yet recovery on that entire set is unstable. A smooth critical window can nevertheless contain linear spaces of any prescribed finite dimension on which every state is individually unique and recovery is stable within the space. The quantitative results explain precisely which restrictions remove which obstruction.

| Question | Exact statement | Proof location |
|---|---|---|
| Which balanced infinite data actually come from a signal? | The dyadic positive tails belong to \(\ell^2\); their squared sum is comparable to squared signal norm. | Part II, Theorem 1 |
| How much coefficient phase error is hidden by magnitudes? | The optimal universal factor on the unique class is \(\sqrt3\). | Part II, Theorem 2 |
| Does uniqueness alone give continuity? | The inverse is discontinuous at every individually unique state, even with individually unique competitors. | Part II, Theorem 4 |
| How does a finite coefficient band affect conditioning? | Global two-state constant \(\Theta(N)\); constant at each fixed finite-support target \(\Theta(\sqrt{\log N})\). | Part II, Theorem 5 |
| What does an exact norm measurement change? | Pointwise uncertainty vanishes with exact norm; a squared-norm surplus \(\tau\) leaves exactly \(\sqrt\tau\) uncertainty. Uniform positive-noise minimax risk still equals the signal norm. | Part III, E1–E5 |
| Can one critical smooth window realize a recoverable linear model? | Every finite complex phase-retrieving frame transfers to a finite-dimensional code with all-ambient exact uniqueness and explicit restricted stability. | Part IV, Theorem T |
| What is the smallest regular zero count for a two-dimensional complex code? | Exactly three. | Part IV, Section 6 |

The bandwidth \(N\) refers throughout to the Fourier indices of the Zak numerator, equivalently to Gabor coefficient indices. It is not a time-domain Fourier bandwidth of the signal. The parameter \(E\) in the minimax theorem is a norm, while physical squared energy is \(E^2\). Implicit constants may depend on the fixed window; no dimension-independent bound for changing windows is asserted except where a numerical constant is displayed.

### Organization and dependencies

Part I proves the underlying individual-uniqueness classification and records its classical density inputs. Part II gives exact range and sharp conditioning; Part III calibrates the instability by norm information. Part IV constructs the programmable single-window experiments. Part V extends the critical Gaussian conclusions to all full lattices and places the finite-zero model among generic smooth windows. Parts VI and VII provide complete proofs of the earlier finite-zero and two-zero refinements, so no unpublished proof is required from outside this manuscript.

Result numbers, equation numbers, and unqualified section references are local to their named part. References to another part state its name. Bibliography numbers are global. The symbols \(Q\), \(B\), and \(E\) are defined locally: for example, \(Q\) is the torus in Parts I–III and the coding polynomial in Part IV.

The novelty-bearing advances relative to the density classification and finite-zero refinements are the full square-tail range theorem, matching conditioning laws, exact norm-budget and minimax limits, the general physical single-window frame transfer, and the sharp three-zero threshold. Classical compactness, finite-dimensional lifting and polarization, theta identities, metaplectic covariance, and Zak-section topology are used as tools. Their use is not counted as separate new theory.

## Part I. Individual uniqueness at the Gaussian density threshold

### 1. Problem and main result

Let $H=L^2(\mathbb R;\mathbb C)$, with inner product linear in its first argument. Set

$$
\phi(t)=2^{1/4}e^{-\pi t^2},\qquad
T_xf(t)=f(t-x),\qquad M_\omega f(t)=e^{2\pi i\omega t}f(t).
\tag{1.1}
$$

For $a,b>0$, define the Gaussian Gabor coefficient and magnitude maps by

$$
(C_{a,b}f)_{m,n}=\langle f,M_{nb}T_{ma}\phi\rangle,
\qquad \mathcal M_{a,b}f=|C_{a,b}f|,
\qquad (m,n)\in\mathbb Z^2.
\tag{1.2}
$$

These coefficient maps are bounded into $\ell^2(\mathbb Z^2)$. The sampling density is $\rho=(ab)^{-1}$. A signal is **individually unique** if its entire magnitude fiber consists of its global phase orbit:

$$
U_{a,b}=\{f\in H:\ \mathcal M_{a,b}g=\mathcal M_{a,b}f
\Longrightarrow g=\zeta f\text{ for some }|\zeta|=1\},
\qquad A_{a,b}=H\setminus U_{a,b}.
\tag{1.3}
$$

The competitor $g$ ranges over all complex $L^2$ signals. We impose no support, smoothness, energy, or sparsity restriction on it. All category statements use the strong $L^2$ topology. A meagre set is a countable union of nowhere dense sets; a residual set has meagre complement. These topological notions are not probability assertions.

For phase classes, use

$$
d([f],[g])=\min_{|\zeta|=1}\|f-\zeta g\|_2.
\tag{1.4}
$$

The minimum exists by compactness of the unit circle. It is a metric on the phase quotient, and is continuous in its two representatives.

**Theorem 1.1 (rectangular density classification).** For every $a,b>0$:

1. If $ab\lt 1$, the set $U_{a,b}$ is a dense $G_\delta$. The set $A_{a,b}$ is dense and meagre.
2. If $ab=1$, write $c=C_{a,b}f$. Then

$$
f\in U_{a,b}
\quad\Longleftrightarrow\quad
\sum_{m,n}|c_{m,n}|=2\sup_{m,n}|c_{m,n}|.
\tag{1.5}
$$

   The sum is an extended nonnegative sum, so the right side requires $c\in\ell^1$. It holds for $c=0$. The set $U_{a,b}$ contains nonzero signals and is closed nowhere dense. Consequently $A_{a,b}$ is open dense.
3. If $ab>1$, the set $U_{a,b}$ is empty, including at the zero signal.

The distinction is between **individual** uniqueness and global injectivity. No ordinary lattice in this theorem recovers every complex $L^2$ signal from the complete family of single-window Gaussian magnitude samples. The transition in Theorem 1.1 therefore does not contradict the established absence of a lattice density that guarantees global phase retrieval [3,4].

The critical case has a stronger geometric conclusion. Write $Q_\infty=[-1,1]^{\mathbb N}$ with its product topology.

**Theorem 1.2 (critical local fibers).** If $ab=1$, there is a residual set $R_{a,b}\subset H$ such that, for each $f\in R_{a,b}$ and every $\varepsilon>0$, the quotient fiber

$$
\{[g]:\mathcal M_{a,b}g=\mathcal M_{a,b}f,\ d([g],[f])\lt \varepsilon\}
\tag{1.6}
$$

contains an embedded copy of $Q_\infty$ passing through $[f]$. In particular, arbitrarily small exact-data ambiguity is not confined to a single alternate signal or a fixed finite number of phase parameters.

#### 1.1. Relation to the source problem and prior results

Phasebook, Question 8.8, asks about density and category of individually recoverable signals for fixed Gaussian lattice measurements [1]. Wellershoff's latest author version proves that finite Hermite combinations are individually unique on uniformly discrete sampling sets of lower density greater than one; these signals are dense [2]. We use that theorem as an input. Dense ambiguity on lattices is also an existing result [3]. Our oversampled statement is the category consequence of these density results and a compactness mechanism already present in the proof of Alaifari and Grohs [5, Theorem 3.3]. We do not present the inherited density or compactness mechanisms as new inventions.

The principal additional result is the all-signal critical equivalence (1.5), including unrestricted infinite coefficient sequences. The proof isolates a borderline two-dimensional analytic constraint and connects it to exact phase geometry. The closedness and local Hilbert-cube conclusions then describe the critical fibers. Earlier work already constructs infinite-dimensional cones of ambiguous signals [4, Theorems 1.3 and 3.15]; our local conclusion instead concerns a single fixed-data fiber near each signal in a residual set. Linear incompleteness below density one is classical [6,7].

For comparison, Bendory, Eldar, and Boumal establish uniqueness and algorithmic guarantees for finite-dimensional periodic STFT measurements [8]. Our object is an infinite-dimensional, fixed-window lattice experiment, and our conclusions give a density-dependent Baire classification and an exact critical criterion. We do not obtain their algorithmic or convergence guarantees. Recent power-lattice results [9] and multi-window results [10] concern different sampling geometries or measurements; global injectivity in those models is not the question of category for signals at a fixed ordinary lattice.

#### 1.2. Precisely cited background inputs

We use the following established inputs, with the normalization in (1.1):

**Input B1 (Gaussian Gabor density theory).** $C_{a,b}$ has a positive frame lower bound when $ab\lt 1$; its kernel is nonzero when $ab>1$. The positive-density result is the Lyubarskii-Seip-Wallsten theorem; see [6] for a signal-analytic proof, and [7] for the sampling and interpolation density formulation. The kernel conclusion follows from [7, Theorem 1.2] as explained at the end of Section 7. These statements concern linear complex-valued samples. Boundedness for all spacings is verified just below.

**Input B2 (dense individual uniqueness).** If $ab\lt 1$, finite Hermite combinations belong to $U_{a,b}$ and form a dense subset of $H$ [2, Example 1 and its polynomial theorem].

**Input B3 (dense ambiguity).** $A_{a,b}$ is dense for every rectangular lattice [3].

**Input B4 (Jacobi triple product [14]).** For $0\lt q\lt 1$,

$$
\theta_3(z,q)=\sum_{k\in\mathbb Z}q^{k^2}e^{2ikz}
=\prod_{\nu\ge1}(1-q^{2\nu})
(1+q^{2\nu-1}e^{2iz})(1+q^{2\nu-1}e^{-2iz}).
\tag{1.7}
$$

The products converge uniformly on compact subsets in $z$. This classical identity is used only to verify the Gaussian Zak zero explicitly; that verification is given in Section 7. The weighted heat argument, phase classification, and category deduction are proved below. This paper does not claim to reprove the full Gaussian frame or Fock-space density theorems.

**Lemma 1.3 (bounded analysis for every lattice).** For every $a,b>0$, the map $C_{a,b}:H\to\ell^2(\mathbb Z^2)$ is bounded.

**Proof.** Completing the square in the Gaussian inner product gives

$$
|\langle M_{nb}T_{ma}\phi,M_{n'b}T_{m'a}\phi\rangle|
=\exp\!\left[-\frac\pi2\bigl(a^2(m-m')^2+b^2(n-n')^2\bigr)\right].
\tag{1.8}
$$

Its sum over a row is the finite constant
$S_{a,b}=\sum_{p,q}\exp[-\pi(a^2p^2+b^2q^2)/2]$.
For finitely supported coefficients, the elementary Schur bound, obtained from $2|uv|\le |u|^2+|v|^2$, bounds the squared synthesis norm by $S_{a,b}$ times the squared coefficient norm. Synthesis therefore extends boundedly to $\ell^2$, and its Hilbert-space adjoint is the analysis map. $\square$

### 2. Singleton fibers for a discrete frame

Let $T:H_0\to\ell^2(I)$ be the analysis operator of a countable frame on a complex Hilbert space. Thus, for constants $0\lt A\le B\lt \infty$,

$$
A\|x\|^2\le\|Tx\|_2^2\le B\|x\|^2.
\tag{2.1}
$$

Let $M(x)=|Tx|$. The following lemma makes explicit the compactness used in [5]. No global injectivity is assumed.

**Lemma 2.1 (magnitude compactness).** If $(M(x_j))$ converges in $\ell^2$, then $(x_j)$ has a norm-convergent subsequence. Equivalently, the inverse image under $M$ of every compact subset of $\ell^2$ is compact.

**Proof.** Convergence of $M(x_j)$ implies a uniform bound on $\|Tx_j\|_2$. It also gives uniform tail control: for every $\eta>0$, there is a finite $J\subset I$ such that

$$
\sup_j\sum_{i\notin J}|(Tx_j)_i|^2\lt \eta^2.
\tag{2.2}
$$

Indeed, first control the tail of the limiting magnitude vector and all sufficiently late vectors, then enlarge $J$ to control the finitely many early vectors. Finite-dimensional coordinate projections of $(Tx_j)$ are bounded. A finite-net argument with (2.2) makes $(Tx_j)$ totally bounded in $\ell^2$. Extract a Cauchy subsequence. The lower frame bound makes the corresponding $(x_j)$ Cauchy in $H_0$, hence convergent. For the compact-preimage statement, any sequence of preimages has a subsequence whose magnitudes converge; continuity of $M$ makes the preimage closed. In metric spaces, sequential compactness is compactness. $\square$

**Proposition 2.2 (the uniqueness locus is $G_\delta$).** Let $U_T$ be the signals whose $M$-fiber is a single phase orbit. Then $U_T$ is a $G_\delta$ subset of $H_0$.

**Proof.** For $k\ge1$, define

$$
E_k=\{x:\exists y,\ M(y)=M(x),\ d([x],[y])\ge1/k\}.
\tag{2.3}
$$

If $x_j\to x$ and $x_j\in E_k$, choose witnesses $y_j$. Their magnitudes converge to $M(x)$. Lemma 2.1 gives a subsequence converging in norm to some $y$. Continuity gives $M(y)=M(x)$ and $d([x],[y])\ge1/k$. Thus $E_k$ is closed. Every nontrivial fiber has a positive phase distance witness, so $H_0\setminus U_T=\bigcup_{k\ge1}E_k$. $\square$

**Corollary 2.3 (local sequential recovery).** If $x\in U_T$ and $\|M(y_j)-M(x)\|_2\to0$, then $d([y_j],[x])\to0$. More generally, for a compact $K\subset U_T$ and $\eta>0$, there exists $\delta>0$ such that

$$
x\in K,\quad\|M(y)-M(x)\|_2\lt \delta
\quad\Longrightarrow\quad d([y],[x])\lt \eta.
\tag{2.4}
$$

**Proof.** A sequence violating the first assertion has a norm-convergent subsequence by Lemma 2.1. Its limit lies in the fiber of $x$, contradicting the positive distance. For (2.4), take a violating sequence with $x_j\in K$, extract $x_j\to x\in K$, and apply the same argument to $y_j$. $\square$

There is no explicit modulus or Lipschitz estimate in this corollary. Its local use at singleton fibers is consistent with the known infinite-dimensional instability results [5,11,12].

**Proof of Theorem 1.1 for $ab\lt 1$.** Input B1 and Proposition 2.2 make $U_{a,b}$ a $G_\delta$. Input B2 makes it dense. In (2.3), each closed $E_k$ is disjoint from a dense set, and therefore has empty interior. Hence $A_{a,b}$ is meagre. Its density is Input B3. $\square$

### 3. A two-dimensional multiplier with one simple zero

Let $Q=[0,1)^2$ represent the two-dimensional torus, with normalized Lebesgue measure. Fix $z_0\in(0,1)^2$. Let $W$ be a bounded measurable complex function on $Q$ such that $|W|$ extends continuously to the torus, has its only zero at $z_0$, and obeys

$$
c_0 r(z)\le |W(z)|\le C_0r(z)
\quad\text{when }r(z)\lt r_0,
\qquad r(z)=\operatorname{dist}_{\mathbb T^2}(z,z_0),
\tag{3.1}
$$

for positive constants $c_0,C_0,r_0$. The complex function $W$ need not itself be periodic. This accommodates the quasiperiodic Zak section.

Write $e_k(z)=e^{2\pi i k\cdot z}$. For $h\in L^2(Q)$ set

$$
F=h\overline W,\qquad
c_k=\widehat F(k)=\int_QF(z)e^{-2\pi i k\cdot z}\,dz,
\qquad a_k=c_ke^{2\pi i k\cdot z_0}.
\tag{3.2}
$$

Write $T_Wh=c$ and $M_Wh=|c|$. By Parseval,

$$
\|T_Wh\|_2=\|h\overline W\|_2\le\|W\|_\infty\|h\|_2.
\tag{3.3}
$$

The map $T_W$ is injective, since $W\ne0$ almost everywhere. Its range in Fourier-function coordinates is exactly

$$
\mathcal R_W=\{F\in L^2(Q):F/\overline W\in L^2(Q)\}.
\tag{3.4}
$$

The range condition is a weighted integrability condition. It is not the assertion that an arbitrary $\ell^2$ Fourier series has pointwise sum zero.

**Lemma 3.1 (finite perturbations).** For a trigonometric polynomial $P$, one has $P\in\mathcal R_W$ if and only if $P(z_0)=0$. Consequently, changing finitely many coefficient phases of an admissible $F$ is admissible if and only if

$$
\sum_{k\in J}a_k(e^{i\theta_k}-1)=0.
\tag{3.5}
$$

**Proof.** If $P(z_0)\ne0$, continuity and the upper bound in (3.1) force $|P/W|^2$ to dominate a positive multiple of $r^{-2}$ near $z_0$. Its two-dimensional integral diverges. If $P(z_0)=0$, smoothness gives $|P(z)|\le C_P r(z)$ locally. The lower bound in (3.1) then makes $P/W$ bounded there. Away from the zero, compactness bounds $1/|W|$. This proves the equivalence. The difference polynomial for a finite phase change has value (3.5) at $z_0$. $\square$

On a fixed finite-dimensional space of polynomials vanishing at $z_0$, division by $\overline W$ is a bounded linear map into $L^2(Q)$. This follows either from the proof or from equivalence of norms in finite dimension. Thus all finite phase constructions below give actual continuously varying $L^2$ signals.

### 4. Cancellation at the singular point

**Lemma 4.1 (weighted heat cancellation).** For every $F\in\mathcal R_W$,

$$
\sum_{k\in\mathbb Z^2}a_ke^{-4\pi^2t|k|^2}\longrightarrow0
\qquad(t\downarrow0).
\tag{4.1}
$$

The series is absolutely convergent for each $t>0$.

**Proof.** Let $K_t$ be the torus heat kernel. Its Fourier coefficients are $e^{-4\pi^2t|k|^2}$, and its periodized Gaussian representation gives, for $0\lt t\le1$, a bound of the form

$$
K_t(z)\le C t^{-1}e^{-\operatorname{dist}(z,0)^2/(Ct)}.
\tag{4.2}
$$

Increasing $C$ absorbs the finitely many neighboring Gaussian copies and the uniformly decaying remaining copies. In dimension two this implies

$$
\sup_{0\lt t\le1}\int_Qr(z)^2K_t(z_0-z)^2\,dz\lt \infty,
\tag{4.3}
$$

because the local radial integral is bounded by a constant times
$t^{-2}\int_0^\infty r^3e^{-r^2/(Ct)}dr$. Also, for fixed $\delta>0$,
$\|K_t(z_0-\cdot)1_{\{r\ge\delta\}}\|_2\to0$.

The range condition and (3.1) imply $F/r\in L^2$ near $z_0$. Split the convolution $(K_t*F)(z_0)$ at radius $\delta\lt r_0$. The inside contribution is at most

$$
\left(\int_{r\lt \delta}\frac{|F(z)|^2}{r(z)^2}\,dz\right)^{1/2}
\left(\int_Qr(z)^2K_t(z_0-z)^2\,dz\right)^{1/2}.
\tag{4.4}
$$

The outside contribution tends to zero by ordinary Cauchy-Schwarz. Taking $\limsup_{t\downarrow0}$ in (4.4), then $\delta\downarrow0$, makes the inside contribution zero by absolute continuity of the weighted integral. Finally the Fourier expansion of the convolution is (4.1); absolute convergence follows from Cauchy-Schwarz and the square summability of the Gaussian Fourier weights. $\square$

**Lemma 4.2 (summable coefficients).** If $F\in\mathcal R_W$ and $c\in\ell^1$, then its uniformly convergent Fourier representative satisfies

$$
F(z_0)=\sum_ka_k=0,
\qquad \|c\|_1\ge2\|c\|_\infty.
\tag{4.5}
$$

**Proof.** The Fourier series defines a continuous representative equal to $F$ almost everywhere. A nonzero value at $z_0$ would violate $F/r\in L^2$. For each $j$, the resulting zero-sum identity implies
$|a_j|\le\sum_{k\ne j}|a_k|$. Take the supremum. $\square$

**Lemma 4.3 (one-sign cancellation).** Suppose all the nonzero $a_k$ lie on one real line through zero. After a common phase rotation regard them as real. If they all have the same sign, then $F=0$. If exactly one coefficient has one sign and all others have the opposite sign, then $c\in\ell^1$ and the exceptional coefficient's modulus is the sum of the remaining moduli.

**Proof.** In the first case, change the common sign to positive and apply monotone convergence to (4.1) as $t\downarrow0$. The nonnegative total sum is zero. In the second case, put the exceptional coefficient on the negative side, say $a_j=-p$, $p>0$. Formula (4.1) gives

$$
\sum_{k\ne j}a_ke^{-4\pi^2t|k|^2}
\longrightarrow p.
\tag{4.6}
$$

Monotone convergence yields $\sum_{k\ne j}a_k=p$. The argument also covers a finite number of remaining coefficients. $\square$

### 5. Exact critical uniqueness

**Theorem 5.1 (single-zero criterion).** Under (3.1), a state $h\in L^2(Q)$ is individually unique for $M_W$ if and only if

$$
\|T_Wh\|_1=2\|T_Wh\|_\infty.
\tag{5.1}
$$

The left side is extended-valued, and the zero state is included.

**Proof: sufficiency.** Let $c=T_Wh$ obey (5.1). If $c=0$, injectivity of $T_W$ proves uniqueness. Otherwise $c\in\ell^1$, and its positive supremum is attained. Indeed, an $\ell^2$ sequence has only finitely many entries larger than half its supremum. Choose an attaining index $j$, so

$$
|c_j|=\sum_{k\ne j}|c_k|>0.
\tag{5.2}
$$

For any competitor $\widetilde h$ of the same magnitudes, both coefficient sequences are in $\ell^1$. Lemma 4.2 gives zero sums for their dephased coefficients. Equality in the absolutely convergent complex triangle inequality forces every nonzero term other than $j$ to have the phase opposite to the $j$th term. One direct justification is to rotate the sum to the positive real axis: the nonnegative quantities $|z_k|-\operatorname{Re}z_k$ sum to zero, so each is zero. Thus the relative phases of both complete sequences are identical. They differ by one common unit scalar. Injectivity of $T_W$ gives the same relation between the states.

**Proof: necessity.** We show that every remaining phase configuration produces a distinct admissible same-magnitude state. Suppose first that the nonzero dephased coefficients $a_k$ are not all collinear over $\mathbb R$.

If at least four coefficients are nonzero, choose three indices $J$ including a noncollinear pair, and leave a nonzero coefficient at an index $k_*$ outside $J$. Define

$$
H_J(\theta)=\sum_{k\in J}a_k(e^{i\theta_k}-1),
\qquad H_J:\mathbb R^3\to\mathbb C\simeq\mathbb R^2.
\tag{5.3}
$$

Its derivative at zero has columns $ia_k$ and therefore real rank two. The implicit-function theorem supplies a nonconstant one-dimensional smooth local level curve through zero with $H_J=0$. Restrict phases to a sufficiently small neighborhood of zero, so coordinatewise exponentiation is injective there. Lemma 3.1 turns this curve into actual same-magnitude states. The unchanged nonzero coefficient at $k_*$ forces any possible common phase relating an altered state to the original to be one. Nontrivial points on the curve are therefore genuine ambiguities.

If exactly three coefficients are nonzero, Lemma 4.2 shows that they close to a triangle, $\sum a_k=0$. Replace them by $\overline{a_k}$. The new finite Fourier polynomial still vanishes at $z_0$, so Lemma 3.1, or its polynomial equivalence, makes it admissible. It has the same magnitudes. If $\overline{a_k}=\zeta a_k$ for every nonzero term, all original terms would lie on a single real line, a contradiction. Fewer than three nonzero terms cannot be noncollinear and have zero sum.

Now suppose all nonzero $a_k$ are collinear, and rotate them to be real. If each sign occurs at least twice, select positive terms $p_1,p_2$ and negative terms $-q_1,-q_2$, all strictly nonzero. Put $P=p_1+p_2$, $Q=q_1+q_2$. For any sufficiently small $s>0$, two planar vectors of lengths $p_1,p_2$ can have their sum equal to the positive real number $P-s$, with neither pair collinear. This follows from the strict triangle interval

$$
|p_1-p_2|\lt P-s\lt P.
\tag{5.4}
$$

Similarly, two vectors of lengths $q_1,q_2$ can have sum $Q-s$. Negate that pair. The combined sum of the four modified terms remains $(P-s)-(Q-s)=P-Q$, and each modulus is unchanged. The difference polynomial vanishes at $z_0$. The resulting dephased terms are not all collinear, so this state is not a common phase multiple of the original collinear state.

The only cases left have all terms of one sign, or one sign occurring exactly once. Lemma 4.3 makes the first case the zero state and makes the second case satisfy (5.1). This exhausts finite and infinite supports, without assigning a pointwise sum to an arbitrary $\ell^2$ sequence. $\square$

#### 5.1. Two explicit finite examples

Take $z_0=(1/2,1/2)$ and distinct Fourier indices $j_1=(0,0)$ and $j_2=(1,0)$. The polynomial

$$
F(z)=1+e^{2\pi i z_1}
\tag{5.5}
$$

vanishes at $z_0$. Its two nonzero coefficients both have modulus one; $h=F/\overline W$ is a nonzero individually unique state. Thus critical uniqueness is not empty.

For a finite ambiguous example, place dephased coefficients $(1,i,-1,-i)$ at any four distinct indices. Their sum is zero. Replacing them by $(1,-i,-1,i)$ preserves their magnitudes and zero sum, and is not a common phase change because the first coefficient stays one. Both finite polynomials belong to $\mathcal R_W$. A collinear example is $(1,1,-1,-1)$: replace its first two entries by $3/5+4i/5$ and $3/5-4i/5$, and the last two by their negatives. Every modulus remains one and the total remains zero. These are exact finite witnesses, not a numerical proof of Theorem 5.1.

### 6. Topology and the size of critical fibers

**Proposition 6.1 (closed nowhere dense uniqueness).** The uniqueness set $U_W$ is nonempty, closed, and nowhere dense in $L^2(Q)$. Its complement is open dense.

**Proof.** Nonemptiness includes the zero state and a nonzero two-term polynomial vanishing at $z_0$, as in (5.5) with the appropriate dephasing for a general $z_0$. To show closedness, let $h_n\to h$ with $h_n\in U_W$. Boundedness of $T_W$ gives $c_n\to c$ in $\ell^2$ and hence $\|c_n\|_\infty\to\|c\|_\infty$. Fatou and Theorem 5.1 give

$$
\|c\|_1\le\liminf_n\|c_n\|_1=2\|c\|_\infty.
\tag{6.1}
$$

In particular $c\in\ell^1$. Lemma 4.2 supplies the reverse inequality, so equality holds and $h\in U_W$.

The proof of Theorem 5.1 also shows that all dephased coefficients of a unique state are collinear. Fix two distinct indices $j,k$. Their coefficient functionals are complex-linearly independent: their representing functions are nonzero scalar multiples of $We_j$ and $We_k$, and $W\ne0$ almost everywhere. The map $h\mapsto(a_j,a_k)$ is therefore a surjective continuous linear map onto $\mathbb C^2$, and is open. The real polynomial $\operatorname{Im}(z\overline w)$ is nonzero, so its zero set in $\mathbb C^2$ is closed with empty interior. The preimage also has empty interior, and contains $U_W$. Since $U_W$ is closed, it is nowhere dense. $\square$

**Proposition 6.2 (generic independent phase directions).** There is a residual subset $R_W\subset L^2(Q)$ on which every $a_k$ is nonzero and every pair $a_j,a_k$, $j\ne k$, is noncollinear over $\mathbb R$.

**Proof.** Each nonvanishing condition is open dense because it is the complement of the kernel of a nonzero continuous linear functional. Each pairwise noncollinearity condition is open dense by the surjectivity and polynomial argument in Proposition 6.1. There are only countably many such conditions. Their intersection is dense by the Baire theorem. $\square$

**Theorem 6.3 (Hilbert cubes in exact fibers).** For $h\in R_W$ and every $\varepsilon>0$, the phase-quotient fiber of $M_Wh$, intersected with the $\varepsilon$-ball about $[h]$, contains an embedded Hilbert cube passing through $[h]$.

**Proof.** Fix an anchor index $k_*$ and partition $\mathbb Z^2\setminus\{k_*\}$ into disjoint triples $J_1,J_2,\ldots$. For each triple, the map in (5.3) has rank two at zero. The implicit-function theorem provides a smooth embedded curve $\theta_j(t)$, defined for small real $t$, with $\theta_j(0)=0$ and $H_{J_j}(\theta_j(t))=0$. Select a local coordinate as its parameter, so the curve is injective. Restrict further to make the coordinatewise phase exponentials injective.

Let $P_j(t)$ be the resulting difference polynomial and $v_j(t)=P_j(t)/\overline W$. Division is continuous on this finite-dimensional vanishing-polynomial space. Thus $v_j(0)=0$ and, by choosing $s_j>0$ small enough,

$$
\sup_{|t|\le s_j}\|v_j(t)\|_2\lt \varepsilon2^{-j-1}.
\tag{6.2}
$$

Define, for $u\in Q_\infty$,

$$
\Psi(u)=h+\sum_{j\ge1}v_j(s_ju_j).
\tag{6.3}
$$

The series converges uniformly in $u$ and absolutely in $L^2$. Finite partial sums depend continuously on finitely many coordinates, so the uniform limit is continuous for the product topology. Its image lies within $\varepsilon/2$ of $h$ and contains $h$ at $u=0$.

Applying the bounded coefficient map to (6.3) is legitimate. The difference coefficients of different terms have disjoint supports. At each coordinate there is at most one modification, and it is a phase change. Hence $M_W\Psi(u)=M_Wh$ exactly. The anchor coefficient is unchanged and nonzero.

If $[\Psi(u)]=[\Psi(v)]$, the anchor forces the common phase to be one. Restriction to each triple then identifies the phase vectors, and local injectivity of its curve gives $u_j=v_j$. Thus $u\mapsto[\Psi(u)]$ is continuous and injective. Its compact domain and the Hausdorff phase-quotient metric imply it is a topological embedding. $\square$

The conclusion is about an embedded compact product, not a claim that the entire fiber is a Hilbert manifold or that all ambiguous signals have this local structure. For example, three noncollinear finite coefficients yield a reflected triangle and need not give a nontrivial local curve after quotienting phase.

### 7. The Gaussian critical lattice

For $a>0$, use the unitary Zak transform from $L^2(\mathbb R)$ to $L^2(Q)$,

$$
(Z_af)(x,\omega)=\sqrt a\sum_{k\in\mathbb Z}f(a(x-k))e^{2\pi ik\omega}.
\tag{7.1}
$$

For general $L^2$ functions this is understood by Fourier-series convergence in $L^2$. Parseval in $\omega$, followed by the change of variables over the translated intervals, gives $\|Z_af\|_2=\|f\|_2$. Conversely the Fourier coefficients in $\omega$ of an arbitrary $L^2(Q)$ function define $f$ on the disjoint intervals $a([0,1)-k)$, proving surjectivity. Thus the map is unitary without requiring pointwise convergence for a general signal.

At $b=1/a$, write $W_a=Z_a\phi$. The Gaussian series converges smoothly on compact sets, and direct reindexing gives

$$
Z_a(M_{n/a}T_{ma}\phi)(x,\omega)
=e^{2\pi i(nx-m\omega)}W_a(x,\omega).
\tag{7.2}
$$

Consequently, for $F=(Z_af)\overline{W_a}$,

$$
(C_{a,1/a}f)_{m,n}=\widehat F(n,-m).
\tag{7.3}
$$

The index permutation does not change the $\ell^1$ or $\ell^\infty$ norm. The dephasing factor at $(1/2,1/2)$ is $(-1)^{n-m}=(-1)^{m+n}$.

**Lemma 7.1 (one Gaussian Zak zero).** The modulus $|W_a|$ is continuous and periodic on $Q$, vanishes only at $z_0=(1/2,1/2)$, and satisfies (3.1).

**Proof.** Put $\alpha=a^2$ and $q=e^{-\pi\alpha}$. Expanding the Gaussian in (7.1) yields

$$
W_a(x,\omega)=2^{1/4}\sqrt a\,e^{-\pi\alpha x^2}
\theta_3\bigl(\pi(\omega-i\alpha x),q\bigr).
\tag{7.4}
$$

In the triple product (1.7), a factor
$1+q^{2\nu-1}e^{2\pi i\omega+2\pi\alpha x}$ can vanish on $0\le x,\omega\lt 1$ only when $x=\nu-1/2$ and $\omega=1/2$. The only possibility is $\nu=1$, $x=\omega=1/2$. The factors with the opposite exponential cannot vanish on this cell, since their nonconstant term has modulus less than one. The factors $1-q^{2\nu}$ never vanish. After removing the vanishing factor, the deviations of the remaining factors from one have a locally uniformly summable tail. Their product is therefore nonzero near this point.

The vanishing factor is

$$
1+\exp(-\pi\alpha+2\pi\alpha x+2\pi i\omega).
\tag{7.5}
$$

Its real derivative at $z_0$ maps $(u,v)$ to $-2\pi\alpha u-2\pi i v$, an invertible real-linear map. Multiplication by the nonzero remaining factors preserves two-sided comparability with Euclidean distance. Periodicity of the modulus follows from
$W_a(x+1,\omega)=e^{2\pi i\omega}W_a(x,\omega)$ and periodicity in $\omega$. This proves all assertions. $\square$

The simple zero is a classical property of the Gaussian Zak transform [13]. The preceding proof fixes the exact normalization and verifies the strength needed here; it is not a separate novelty claim.

**Proofs of the critical parts of Theorems 1.1 and 1.2.** Equations (7.1)-(7.4) identify the Gaussian experiment unitarily with the multiplier model of Section 3. Apply Theorem 5.1, Proposition 6.1, and Theorem 6.3. A unitary map preserves strong topology and the phase-quotient metric. The nonzero unique example (5.5) divided by $\overline{W_a}$ and pulled back by $Z_a^{-1}$ is an actual $L^2(\mathbb R)$ signal. $\square$

**Proof of Theorem 1.1 for $ab>1$.** For clarity, the kernel part of Input B1 follows from Fock interpolation, not merely from failure of a frame lower bound. Under the unitary Bargmann transform, zero Gaussian Gabor samples correspond to an entire Fock function vanishing on $\Lambda=a\mathbb Z+ib\mathbb Z$ (complex conjugation of this rectangular set is immaterial). Choose $z_*\notin\Lambda$. The set $\Lambda\cup\{z_*\}$ remains uniformly discrete and has upper density $1/(ab)\lt 1$. The interpolation theorem [7, Theorem 1.2, with weight parameter $\pi$] supplies a Fock function taking zero on $\Lambda$ and a nonzero value at $z_*$. Its inverse Bargmann transform is a nonzero $v\in\ker C_{a,b}$.

Now $C_{a,b}(f+tv)=C_{a,b}f$ for every real $t$. Choosing $t$ sufficiently large ensures $\|f+tv\|_2\ne\|f\|_2$, so $f+tv$ cannot be a unit-phase multiple of $f$. This includes $f=0$. $\square$

### 8. Qualitative stability and its boundary

At oversampling, Corollary 2.3 says that an individually unique signal is sequentially stable against all $L^2$ competitors when the full magnitude data converge in $\ell^2$. At critical sampling the corresponding statement fails everywhere.

**Proposition 8.1 (critical failure of sequential stability).** For every state $h\in L^2(Q)$ in the multiplier model and every $\delta>0$, there are states $g_\varepsilon$ with

$$
\|M_Wg_\varepsilon-M_Wh\|_2\to0,
\qquad d([g_\varepsilon],[h])\to\delta.
\tag{8.1}
$$

The same statement holds for every critical Gaussian Gabor signal, including individually unique ones.

**Proof.** Let $v_\varepsilon$ be the normalized indicator of a radius-$\varepsilon$ disk about $z_0$. Then $\|v_\varepsilon\|_2=1$, $v_\varepsilon\rightharpoonup0$, and (3.1) gives

$$
\|T_Wv_\varepsilon\|_2=\|v_\varepsilon\overline W\|_2\le C_0\varepsilon.
\tag{8.2}
$$

The weak convergence follows because the $L^2$ mass of any fixed test function on the shrinking disk tends to zero. Put $g_\varepsilon=h+\delta v_\varepsilon$. The pointwise inequality $||z|-|w||\le|z-w|$ gives convergence of the data in (8.1). Finally,

$$
d([h],[g])^2=\|h\|_2^2+\|g\|_2^2-2|\langle h,g\rangle|,
\tag{8.3}
$$

so weak convergence of $v_\varepsilon$ makes the right side tend to $\delta^2$. If $h=0$ the distance is exactly $\delta$. Transfer by $Z_a$ proves the Gaussian assertion. $\square$

Part II strengthens the conclusion to competitors inside the unique locus, and Part III treats exact norms. The proposition just proved is the familiar near-null-vector mechanism for a linear analysis operator without a lower bound. We include it to distinguish uniqueness from recoverability under perturbations, not as a new general instability mechanism. The competitors in this proposition are not required, or proved, to be individually unique. Thus (8.1) is not a claim about continuity of an inverse after restricting its domain to $U_{a,b}$. It also does not analyze recovery under a separately imposed exact signal-norm constraint.

### 9. Scope of the density classification

The sampling-area diagram is exact for a single known Gaussian window, rectangular lattices, the full complex $L^2(\mathbb R)$ class, and complete noiseless magnitude data. For $ab\lt 1$, individually recoverable signals are residual although ambiguity is dense. At $ab=1$, the situation reverses: unique signals form a closed nowhere dense set characterized by an exact norm balance, while generic fibers contain arbitrarily small infinite-dimensional compact products. For $ab>1$, linear invisibility alone prevents every signal from being individually unique.

The criterion (1.5) depends on an infinite sum. It is not a finite-sample test, and it has no tolerance guarantee under noisy measurements. Baire category supplies no distribution-free probabilistic interpretation. The density classification in this part alone does not address real-valued-only competitors, arbitrary lattice shapes, multiple windows, higher-dimensional signal spaces, approximate sparsity, or computational complexity. Part V extends the critical Gaussian assertions to arbitrary full lattices; the other changes of setting are stated separately in their respective parts. Although the multiplier theorem applies beyond the Gaussian example, its two-dimensional simple-zero hypotheses are essential to the proof supplied here. Additional zeros or different vanishing orders impose different phase constraints and are not silently covered.

The abstract result is self-contained apart from classical Fourier analysis, the heat kernel, the implicit-function theorem, and elementary Hilbert-space topology. The oversampled and undersampled portions explicitly retain Inputs B1-B3. These input statements remain explicit dependencies. No kernel-checked proof is claimed.

The exact critical theorem and its abstract argument were checked internally against the stated hypotheses. Finite exact examples and numerical Zak diagnostics accompany the manuscript as reproducibility materials, with their finite scope identified. This version has not undergone external peer review. Literature comparison is limited to the primary materials identified below and in the accompanying source record; no global priority certificate is asserted.


## Part II. Exact measurement range and sharp conditioning

### 0. Model and notation

Let \(Q=\mathbb T^2\), with Haar probability measure. Assume \(W\) is bounded, \(|W|\) is continuous, its unique zero is \(z_0\), and for positive constants \(c,C,r_0\),
\[
 c\,\operatorname{dist}(z,z_0)\le |W(z)|\le C\,\operatorname{dist}(z,z_0)
 \qquad(\operatorname{dist}(z,z_0)\lt r_0).
\]
For \(h\in L^2(Q)\), let
\[
 F=h\overline W,\qquad c_k=\widehat F(k),\qquad
 M(h)=(|c_k|)_{k\in\mathbb Z^2},\qquad
 d(h,g)=\inf_{|\lambda|=1}\|h-\lambda g\|_2.
\]
The quotient range is the class of \(F\) with \(F/\overline W\in L^2\).
We write \(U_W\) for states individually determined, modulo common phase, against all \(L^2(Q)\) competitors by these measurements.

Part I, Theorem 5.1, proves
\[
 h\in U_W\quad\Longleftrightarrow\quad
 \|c\|_1=2\|c\|_\infty.
 \tag{0.1}
\]
For a nonzero unique state choose a maximal coefficient \(j_*\). After multiplying \(F\) by a common phase and dephasing at \(z_0\), its coefficients have the canonical signs
\[
 a_{j_*}=-p,\qquad a_k=q_k\ge0\ (k\ne j_*),\qquad
 \sum_{k\ne j_*}q_k=p.
 \tag{0.2}
\]
Here \(a_k=c_k e^{2\pi i k\cdot z_0}\). Thus, after translation and removal of the unit-modulus carrier \(e_{j_*}\), the weighted numerator is
\[
 P(z)=p-\sum_{\ell\ne0}q_\ell e^{2\pi i\ell\cdot z},
 \qquad q_\ell\ge0,\quad\sum_{\ell\ne0}q_\ell=p.
 \tag{0.3}
\]
The overall sign is immaterial. Frequencies in (0.3) are relative to \(j_*\).
Because \(q\in\ell^1\), this is an everywhere continuous, uniformly convergent Fourier series and \(P(0)=0\).
Continuity and a zero at the singular point alone do **not** ensure \(P/W\in L^2\).

All implicit constants below depend only on \(W\) (and, in fixed-anchor statements, on the specified anchor); they do not depend on \(p,q,N\).

### 1. Exact infinite-support admissibility: square summability of frequency tails

For \(n=0,1,2,\ldots\), define the nonnegative dyadic tails
\[
 t_n=\sum_{|\ell|\ge2^n}q_\ell.
 \tag{1.1}
\]
Use Euclidean norm on \(\mathbb Z^2\); in particular \(t_0=p\).

**Theorem 1 (complete balanced-data range test).**
For \(P\) in (0.3),
\[
 c_W\sum_{n=0}^{\infty}t_n^2
 \ \le\
 \int_Q\frac{|P(z)|^2}{|W(z+z_0)|^2}\,dz
 \ \le\
 C_W\sum_{n=0}^{\infty}t_n^2,
 \tag{1.2}
\]
where the inequalities are valid with extended value \(+\infty\).

Consequently a nonnegative measurement sequence \(m\not\equiv0\) is the data of an individually unique \(L^2\) state if and only if:

1. \(\sum_km_k=2\max_km_k\lt \infty\);
2. after choosing a maximizing index \(j_*\), the tails
   \[
   t_n(m,j_*)=\sum_{|k-j_*|\ge2^n}m_k
   \]
   satisfy \(\sum_n t_n(m,j_*)^2\lt \infty\).

When these conditions hold, (0.2) gives the unique state explicitly by Fourier summation and division by \(\overline W\). When condition 1 holds but condition 2 fails, **no \(L^2\) state at all** has these data. This is an exact range classification for all infinite-support candidate data, not just an estimate for signals already known to exist.

If there are two maximizing indices, equality in condition 1 forces all other measurements to vanish. The two choices give phase-equivalent canonical coefficients, and the criterion is therefore independent of that choice.

#### Proof of the lower estimate

Translate \(z_0\) to zero. Fix an integer \(J\ge1\) so large that the disk of radius \(2^{-J}\) lies within the region of the two-sided linear estimate for \(W\).
Let
\[
 A=\{u\in\mathbb R^2:1/2\lt |u|\lt 1\},\qquad
 A_n=2^{-n}A\quad(n\ge J).
\]
These disjoint annuli fill the punctured disk of radius \(2^{-J}\).
For normalized area measure on \(A\), define
\[
 \kappa(\xi)=\frac1{|A|}\int_A e^{2\pi i\xi\cdot u}\,du.
\]
There is a constant \(\rho\lt 1\) such that
\[
 \operatorname{Re}\kappa(\xi)\le\rho\qquad(|\xi|\ge1).
 \tag{1.3}
\]
Indeed \(\kappa\) is continuous, tends to zero at infinity by the elementary Fourier Riemann--Lebesgue lemma, and has modulus strictly less than one for every \(\xi\ne0\). Equality in the triangle inequality for its defining integral would require \(e^{2\pi i\xi\cdot u}\) to be constant almost everywhere on the open annulus, which is impossible for \(\xi\ne0\). Compactness on \(1\le|\xi|\le R\) and decay outside give (1.3). Also \(\operatorname{Re}\kappa(\xi)\le1\) for every \(\xi\).

Uniform convergence permits termwise averaging, and positivity of \(q_\ell\) gives
\[
 \operatorname{Re}\operatorname{Avg}_{A_n}P
 =\sum_{\ell\ne0}q_\ell
       [1-\operatorname{Re}\kappa(2^{-n}\ell)]
 \ge(1-\rho)t_n.
 \tag{1.4}
\]
Every summand is nonnegative, including those below the threshold.
On \(A_n\), \(|W|\le C2^{-n}\). Jensen's inequality therefore yields
\[
 \int_{A_n}\frac{|P|^2}{|W|^2}
 \ge C^{-2}2^{2n}|A_n|\,|\operatorname{Avg}_{A_n}P|^2
 \ge c_1t_n^2.
 \tag{1.5}
\]
Summing disjoint annuli gives a lower bound by \(c_1\sum_{n\ge J}t_n^2\).

To control the finitely many initial tails, use boundedness of \(W\), Parseval, and the constant Fourier coefficient \(p\):
\[
 \int_Q\frac{|P|^2}{|W|^2}
 \ge \|W\|_\infty^{-2}\|P\|_2^2
 =\|W\|_\infty^{-2}
       \left(p^2+\sum_{\ell\ne0}q_\ell^2\right)
 \ge c_2p^2.
 \tag{1.6}
\]
Since \(t_n\le p\), equations (1.5)--(1.6) imply the full lower estimate in (1.2).

#### Proof of the upper estimate

On \(A_n\), \(|W|\ge c2^{-n-1}\), and
\[
 |P(z)|
 \le\sum_{\ell\ne0}q_\ell|1-e^{2\pi i\ell\cdot z}|
 \le C_1\sum_{\ell\ne0}q_\ell\min\{1,2^{-n}|\ell|\}.
 \tag{1.7}
\]
Let
\[
 b_j=\sum_{2^j\le|\ell|\lt 2^{j+1}}q_\ell
     =t_j-t_{j+1}\quad(j\ge0).
\]
Then
\[
 \sum_\ell q_\ell\min\{1,2^{-n}|\ell|\}
 \le t_n+2\sum_{j=0}^{n-1}2^{j-n}b_j
 \le t_n+2\sum_{r=1}^{n}2^{-r}t_{n-r}
 =:s_n.
 \tag{1.8}
\]
Extend \(t_n=0\) for negative \(n\).
The right side is convolution with the nonnegative sequence \(K_0=1\), \(K_r=2^{1-r}\) for \(r\ge1\), whose \(\ell^1\) norm is three.
The elementary convolution inequality
\[
 \sum_{n\ge0}s_n^2\le9\sum_{n\ge0}t_n^2
 \tag{1.9}
\]
follows, for example, from Cauchy--Schwarz with weights \(K_r\), followed by Tonelli.
Combining (1.7) with the area of \(A_n\) and the lower bound on \(W\) gives
\[
 \int_{A_n}\frac{|P|^2}{|W|^2}\le C_2s_n^2.
\]
On the complement of the small disk, \(1/|W|\) is bounded and \(|P|\le2p\); its contribution is at most \(C_3p^2\).
Summing and using \(p=t_0\) proves the upper estimate. All operations are valid for infinite sums by nonnegativity or uniform convergence.

#### Proof of the range assertion

If conditions 1 and 2 hold, form the canonical uniformly convergent series (0.2). Theorem 1 shows that it lies in the weighted range, hence determines a state \(h\in L^2\). Its coefficient magnitudes are \(m\), and (0.1) proves individual uniqueness.

Conversely, if an \(L^2\) state has balanced data as in condition 1, its coefficients are in \(\ell^1\). Its Fourier representative vanishes at \(z_0\). Equality in the triangle inequality at a maximizing coefficient forces exactly the canonical relative phases (0.2). Its weighted norm is therefore the middle expression of (1.2); finiteness implies condition 2. This also proves the no-realization assertion when condition 2 fails. \(\square\)

#### Exact double-tail formula

Tonelli gives the identity
\[
 \sum_{n=0}^{\infty}t_n^2
 =
 \sum_{\ell,m\ne0}q_\ell q_m
 \left(1+\left\lfloor
       \log_2\min\{|\ell|,|m|\}
       \right\rfloor\right).
 \tag{1.10}
\]
The integer lattice ensures \(|\ell|,|m|\ge1\).
Thus the correct energy condition is a quadratic logarithmic interaction, or the logarithmic moment of the minimum of two independent frequency radii. It is generally much weaker than the single-frequency condition \(\sum q_\ell\log(2+|\ell|)\lt \infty\).

#### A sharp family separating the conditions

For any \(\beta>0\), take
\[
 \ell_j=(2^j,0),\qquad
 q_{\ell_j}=p\,[j^{-\beta}-(j+1)^{-\beta}],
 \qquad j\ge1.
 \tag{1.11}
\]
Then \(\sum q=p\), \(t_0=p\), and \(t_n=pn^{-\beta}\) for \(n\ge1\). Therefore
\[
 P/W\in L^2
 \quad\Longleftrightarrow\quad \beta>\tfrac12.
 \tag{1.12}
\]
In contrast,
\[
 \sum_j q_{\ell_j}\log|\ell_j|\lt \infty
 \quad\Longleftrightarrow\quad \beta>1,
 \tag{1.13}
\]
by summation of tails (or telescoping).
For \(\beta=3/4\) the data are realized by a unique \(L^2\) state despite having infinite single logarithmic moment and every positive polynomial frequency moment infinite.
For \(\beta=1/2\), the balanced data belong to both \(\ell^1\) and \(\ell^2\), but do not belong to the measurement range of any \(L^2\) state.

### 2. Exact coefficient geometry of the unique locus

For canonical balanced coefficient sequences \(a,b\), define
\(d_{\ell^2}(a,b)=\inf_{|\lambda|=1}\|a-\lambda b\|_2\).
Dephasing is unitary on \(\ell^2\).

**Theorem 2 (sharp coefficient-space constant).**
For any two individually unique states,
\[
 \|\,|a|-|b|\,\|_2
 \le d_{\ell^2}(a,b)
 \le\sqrt3\,\|\,|a|-|b|\,\|_2.
 \tag{2.1}
\]
The constant \(\sqrt3\) is optimal already on three frequencies.

**Proof.**
The first inequality is the reverse triangle inequality coordinate by coordinate.
Let \(\alpha=|a|,\beta=|b|\), with maximal indices \(j,k\), respectively, and put \(\delta=\alpha-\beta\).
If \(j=k\), align common phases to make the canonical signs identical; the resulting coefficient distance is exactly \(\|\delta\|_2\).

If \(j\ne k\), write
\[
 A=\sum_{i\ne j,k}\alpha_i=\alpha_j-\alpha_k,\qquad
 B=\sum_{i\ne j,k}\beta_i=\beta_k-\beta_j.
\]
Then \(A,B\ge0\) and \(A+B=\delta_j-\delta_k\).
Compare the canonical sequences after changing the sign of the second one. The \(j,k\) errors have magnitudes \(|\delta_j|,|\delta_k|\), and all other errors have magnitudes \(\alpha_i+\beta_i\). Consequently
\[
 \|a+b\|_2^2
 =\delta_j^2+\delta_k^2+
       \sum_{i\ne j,k}(\alpha_i+\beta_i)^2
 \le\delta_j^2+\delta_k^2+(A+B)^2
 \le3(\delta_j^2+\delta_k^2)
 \le3\|\delta\|_2^2.
\]
The zero-state case is immediate. For sharpness, on any three distinct modes take canonical coefficient vectors
\[
 a=(-2,1,1),\qquad b=(1,-2,1).
\]
Their weighted polynomial representatives vanish at \(z_0\), so both are valid unique states.
Their coefficient norms squared are six, their mutual inner product is \(-3\), hence their quotient coefficient distance squared is six, whereas their magnitude distance squared is two. \(\square\)

This shows that the following instability comes from the singular multiplier inversion, not from an uncontrolled phase choice within the unique locus.

### 3. A logarithmically large elementary unique direction

After translation, set
\[
 V_N(z)=1-e^{2\pi iNz_1},\qquad
 v_N=V_N/\overline W,\qquad N\ge2.
\]
Unit carriers and dephasing may be inserted without altering any norm conclusion.

**Lemma 3.**
\[
 c_W\log(N+1)\le\|v_N\|_2^2\le C_W\log(N+1),
 \qquad
 \frac{v_N}{\|v_N\|_2}\rightharpoonup0.
 \tag{3.1}
\]

**Proof of the bounds.**
The upper bound follows from \(|V_N(z)|\le C\min\{1,N|z|\}\), integration of
\(\min\{1,N^2r^2\}\,dr/r\) near zero, and boundedness of \(1/|W|\) away from zero.

For an elementary lower bound, restrict to \(x\in[1/N,\rho]\), \(y\in[0,x]\), where \(\rho>0\) is fixed and small enough. There \(|W(x,y)|^2\le2C^2x^2\), so
\[
 \|v_N\|_2^2
 \ge c\int_{1/N}^{\rho}\frac{1-\cos(2\pi Nx)}x\,dx.
\]
For each integer \(m\) whose interval lies in this range, restrict further to
\([(m+1/6)/N,(m+5/6)/N]\).
On this interval \(1-\cos(2\pi Nx)\ge1/2\), and its contribution is at least a constant times \(1/(m+1)\).
The harmonic sum gives \(c\log N\), with finitely many small \(N\) absorbed into constants.

For weak convergence, on the complement of any fixed disk about the zero, \(1/|W|\) is bounded and \(|V_N|\le2\), so the normalized functions converge to zero in \(L^2\) there.
For any fixed \(f\in L^2\), their pairing inside a disk is bounded by \(\|f1_{\text{disk}}\|_2\). Let the disk shrink after taking the outer-region limit. This proves weak convergence. \(\square\)

### 4. Instability even when every competitor is individually unique

**Theorem 4 (everywhere discontinuity within the unique locus).**
For every \(h\in U_W\) and every prescribed \(\rho>0\), there is a sequence \(h_N\in U_W\) such that
\[
 \|M(h_N)-M(h)\|_2\longrightarrow0,\qquad
 d(h_N,h)\longrightarrow\rho,\qquad
 \|h_N\|_2^2\longrightarrow\|h\|_2^2+\rho^2.
 \tag{4.1}
\]
In particular, the inverse restricted to \(U_W/\mathbb T\) is discontinuous at every point, including zero. This is stronger in its competitor restriction than a general near-null-vector statement for unrestricted \(L^2\) competitors.

**Proof.**
Take the canonical coefficients (0.2), with anchor \(j_*\), and choose \(k_N=j_*+(N,0)\).
Increase the dominant mass \(p\) and the tail coefficient \(q_{k_N}\) by the same positive amount \(s_N\). The new coefficients remain canonically balanced, and their difference is a finite polynomial vanishing at \(z_0\), so the new state is in the weighted range and is unique.
The perturbation is \(s_N\) times a phase/carrier version of \(v_N\).
Choose \(s_N=\rho/\|v_N\|_2\). The measurement distance is exactly \(\sqrt2s_N\to0\), whether or not the old coefficient \(q_{k_N}\) was zero.
The perturbations have norm exactly \(\rho\) and tend weakly to zero.
Thus \(\|h_N\|_2^2\to\|h\|_2^2+\rho^2\) and \(\langle h_N,h\rangle\to\|h\|_2^2\).
The quotient formula
\[
 d(h_N,h)^2=\|h_N\|_2^2+\|h\|_2^2-2|\langle h_N,h\rangle|
\]
gives the distance limit.
At \(h=0\), use the same two-mode construction with any anchor. \(\square\)

Part III determines the exact norm-calibrated limiting radius using this sequence. A fixed exact-norm slice has pointwise continuity, although a uniform modulus still fails.

### 5. Sharp finite-band conditioning: logarithmic at a fixed sparse anchor, linear globally

Let
\[
 K_N=\{k\in\mathbb Z^2:\ |k_1|,|k_2|\le N\},\qquad
 U_N=\{h\in U_W:\operatorname{supp}\widehat{h\overline W}\subset K_N\}.
\]
The bandwidth here concerns **Zak/Fourier measurement coefficients**, not time-domain Fourier bandlimiting of the original Gabor signal.

#### Two division estimates

For every polynomial \(P\) supported in \(K_N\) with \(P(z_0)=0\),
\[
 \|P/\overline W\|_2\le C_W N\,\|\widehat P\|_2.
 \tag{5.1}
\]
Also
\[
 \|P/\overline W\|_2
 \le C_W\sqrt{\log(N+2)}\,\|\widehat P\|_1.
 \tag{5.2}
\]

For (5.1), Cauchy--Schwarz gives
\[
 \|\nabla P\|_\infty
 \le 2\pi\left(\sum_{k\in K_N}|k|^2\right)^{1/2}\|\widehat P\|_2
 \le C N^2\|\widehat P\|_2.
\]
On the disk \(r\lt 1/N\), use \(P(z_0)=0\) and \(|W|\ge cr\); the squared integral is bounded by \(CN^4N^{-2}\|\widehat P\|_2^2=CN^2\|\widehat P\|_2^2\).
On \(1/N\le r\lt r_0\), use \(1/|W|^2\le CN^2\) and Parseval; away from the disk use a fixed positive lower bound on \(|W|\).
For (5.2), subtract the value at \(z_0\) to obtain
\[
 |P(z)|\le C\|\widehat P\|_1\min\{1,Nr\},
\]
then integrate as in Lemma 3.

**Theorem 5 (two different sharp conditioning laws).**

(a) The global quotient Lipschitz constant
\[
 L_N=\sup_{\substack{h,g\in U_N\\M(h)\ne M(g)}}
 \frac{d(h,g)}{\|M(h)-M(g)\|_2}
\]
satisfies
\[
 c_W N\le L_N\le C_W N
 \qquad(N\ge N_W).
 \tag{5.3}
\]

(b) Let \(h\in U_W\) be fixed with finitely supported coefficients (including \(h=0\)).
For \(N\) large enough to contain its support, define
\[
 A_N(h)=\sup_{\substack{g\in U_N\\M(g)\ne M(h)}}
 \frac{d(h,g)}{\|M(g)-M(h)\|_2}.
\]
Then
\[
 c_{W,h}\sqrt{\log(N+2)}
 \le A_N(h)\le C_{W,h}\sqrt{\log(N+2)}.
 \tag{5.4}
\]
In particular, the exponent in (5.4) cannot be used for the global two-state problem (5.3).

#### Upper bound in (a)

Apply Theorem 2 to choose a phase for which the coefficient difference has \(\ell^2\) norm at most \(\sqrt3\) times the magnitude difference.
The difference polynomial vanishes at \(z_0\).
Equation (5.1) gives \(L_N\le C_WN\).

#### Lower bound in (a), including control of the phase quotient

Translate \(z_0\) to zero. For an integer \(m\ge2\), use the Fejér polynomial
\[
 K_m(t)=\frac1m\left|\sum_{r=0}^{m-1}e^{2\pi irt}\right|^2
       =\frac{\sin^2(\pi mt)}{m\sin^2(\pi t)}
\]
with its continuous value \(m\) at integers.
Define
\[
 P_m(x,y)=(1-\cos(2\pi x))K_m(x)^2K_m(y)^2.
 \tag{5.5}
\]
Its Fourier coefficients \(a_k\) are real and satisfy \(a_{-k}=a_k\).
Its support is in \(K_{2m-1}\), and \(P_m(0)=0\), so \(\sum_ka_k=0\).
Put
\[
 F_\pm(z)=\sum_{k\ne0}a_k^\pm(1-e^{2\pi ik\cdot z}).
 \tag{5.6}
\]
Here \(a^+=\max(a,0)\), \(a^-=\max(-a,0)\).
Each \(F_\pm\) has one positive dominant coefficient at zero, all other nonzero coefficients negative, and exact balance.
It vanishes at zero and hence defines a member \(h_\pm=F_\pm/\overline W\in U_{2m-1}\).
Moreover symmetry gives \(F_\pm(z)\ge0\) for every \(z\), by pairing \(k\) with \(-k\). Thus
\[
 \langle h_+,h_-\rangle
 =\int_Q\frac{F_+F_-}{|W|^2}\ge0
\]
is real, and the optimal common phase is \(1\). Since \(F_+-F_-=-P_m\),
\[
 d(h_+,h_-)=\|P_m/\overline W\|_2.
 \tag{5.7}
\]
At all nonzero modes the magnitude difference equals \(a_k\); at zero it equals
\(\sum_{k\ne0}(a_k^+-a_k^-)=-a_0\).
Therefore
\[
 \|M(h_+)-M(h_-)\|_2=\|\widehat P_m\|_2=\|P_m\|_2.
 \tag{5.8}
\]

It remains to estimate the ratio. On a fundamental interval about zero,
\[
 K_m(t)\le C\min\{m,(m t^2)^{-1}\}.
\]
It follows by splitting at \(1/m\) that
\[
 \int_{-1/2}^{1/2}K_m(t)^4\,dt\le C m^3,\qquad
 \int_{-1/2}^{1/2}(1-\cos2\pi t)^2K_m(t)^4\,dt
 \le C m^{-1}.
\]
Hence \(\|P_m\|_2^2\le Cm^2\).
Fix \(0\lt a\lt b\lt 1/2\), say \(a=1/8,b=1/4\).
On the rectangle \(x,y\in[a/m,b/m]\), one has
\(K_m(x),K_m(y)\ge c m\), \(1-\cos2\pi x\ge c/m^2\), and
\(|W(x,y)|\le C/m\), for all sufficiently large \(m\).
Thus \(P_m\ge cm^2\) there and
\[
 \|P_m/\overline W\|_2^2\ge c m^6\cdot m^{-2}=c m^4.
\]
Equations (5.7)--(5.8) give a ratio at least \(cm\).
Choose \(m=\lfloor(N+1)/2\rfloor\) to finish (5.3).
No symmetry assumption on \(W\) was used: nonnegativity of the **numerators** fixed the optimal phase.

#### Upper bound in (b)

Suppose first that \(h\ne0\) has coefficient support \(S\), with \(s=|S|\) and maximal index \(j\).
Let \(g\in U_N\) have maximal index \(k\), and put
\(\alpha=|T_Wh|,\beta=|T_Wg|,\delta=\alpha-\beta\).

If \(j=k\), use the common canonical signs. Let \(t=\sum_{i\notin S}\beta_i\).
The two balance identities imply
\[
 t\le\sum_{i\in S}|\delta_i|.
\]
Since \(\alpha_i=0\) outside \(S\),
\[
 \|a-b\|_1=\sum_{i\in S}|\delta_i|+t
 \le2\sqrt{s}\|\delta\|_2.
 \tag{5.9}
\]

If \(j\ne k\), use the opposite canonical signs as in Theorem 2.
With \(A,B\) defined there, the full \(\ell^1\) coefficient difference is
\[
 |\delta_j|+|\delta_k|+A+B
 \le2(|\delta_j|+|\delta_k|)
 \le2\sqrt2\|\delta\|_2.
 \tag{5.10}
\]
This bound does not require \(k\in S\).
Applying (5.2) to the chosen coefficient difference proves
\[
 A_N(h)\le 2C_W\max\{\sqrt{s},\sqrt2\}\sqrt{\log(N+2)}.
\]
For \(h=0\), \(\|T_Wg\|_1=2\|T_Wg\|_\infty\le2\|T_Wg\|_2\), so (5.2) gives the same order directly.

#### Lower bound in (b)

For \(h=0\), Lemma 3 gives it using two modes.
For \(h\ne0\), choose the same balanced positive perturbation as in Theorem 4, with distant index \(k_N\in K_N\), anchor \(j\in S\), and perturbation direction \(v_N\).
For fixed \(N\), as \(s\downarrow0\),
\[
 \frac{d(h+s v_N,h)^2}{s^2}
 \longrightarrow
 \|v_N\|_2^2-
 \frac{(\operatorname{Im}\langle v_N,h\rangle)^2}{\|h\|_2^2}.
 \tag{5.11}
\]
This is obtained by expanding
\(\|h+s v_N\|^2+\|h\|^2-2|\langle h+s v_N,h\rangle|\).
The normalized \(v_N\) are weakly null by Lemma 3, so the right side of (5.11) is
\((1-o(1))\|v_N\|_2^2\).
The magnitude distance is exactly \(\sqrt2s\).
For each sufficiently large \(N\), take \(s>0\) small enough; Lemma 3 yields
\(A_N(h)\ge c\sqrt{\log N}\).
For a fixed carrier \(j=(j_1,j_2)\), take \(k_N=(N,j_2)\) for all sufficiently large \(N\). Then \(k_N\in K_N\) and \(k_N-j=(N-j_1,0)\), with \(N-j_1\sim N\); after multiplication by the fixed unit-modulus carrier, Lemma 3 applies directly. \(\square\)


## Part III. Exact uncertainty under norm information

### E. Exact local uncertainty with an energy budget

Let H be a complex Hilbert space and \(T:H\to\ell^2(I)\) a bounded linear map, where I is countable. Put M(h)=|Th| and d([h],[g])=min_{|ζ|=1}∥h−ζg∥. Write U for the set of h whose M-fiber is precisely its phase orbit. For f∈U and B≥∥f∥ define

\[
 r_B(\epsilon;f)=\sup\{d([g],[f]):\|g\|\le B,\ \|M(g)-M(f)\|_2\le\epsilon\}.
\]

The analogous r_B^U restricts g to U. These are deterministic worst-case uncertainties about one fixed target; they are not an algorithmic risk or a uniform modulus over all targets.

#### E1. General Hilbert upper bound

For every such T and f,
\[
 \lim_{\epsilon\downarrow0}r_B(\epsilon;f)\le\sqrt{B^2-\|f\|^2}.
\tag{E1}
\]
In particular, magnitude inversion at f is sequentially continuous when competitors obey ∥g∥≤∥f∥. More generally, if ε_n→0 and B_n²→∥f∥² from above, every admissible g_n converges to [f] in the phase quotient.

Proof. A bounded sequence g_n with M(g_n)→M(f) has a weakly convergent subsequence. Bounded coordinate functionals of T and coordinatewise convergence of magnitudes imply that its weak limit g satisfies M(g)=M(f). Thus g=ζf for a unit ζ. Along this subsequence, |⟨g_n,f⟩|→∥f∥². Consequently
\[
 d([g_n],[f])^2=\|g_n\|^2+\|f\|^2-2|\langle g_n,f\rangle|
 \le B^2-\|f\|^2+o(1).
\]
Every hypothetical sequence violating (E1) has such a subsequence, giving a contradiction. Selecting near-maximizers proves (E1) without assuming attainment of the supremum. The same argument covers varying B_n. At f=0, the conclusion follows as well; uniqueness of zero requires ker T={0}. □

This upper mechanism is weak compactness plus the Hilbert norm identity. It is not claimed as a new general compactness principle.

#### E2. Sharpness inside the critical uniqueness locus

Assume the single-simple-zero weighted Fourier model of Part I: Q=𝕋², |W| continuous and bounded, with one zero z₀ and |W(z)| comparable to dist(z,z₀) near z₀; \(T_Wh=\widehat{h\overline W}\). For every f∈U_W and B≥∥f∥,
\[
 \lim_{\epsilon\downarrow0}r_B^U(\epsilon;f)
 =\lim_{\epsilon\downarrow0}r_B(\epsilon;f)
 =\sqrt{B^2-\|f\|^2}.
\tag{E2}
\]
The lower bound can be attained asymptotically by competitors of norm exactly B which are themselves individually unique among all L² competitors.

Proof. For f≠0, Part I, Theorem 5.1, and its equality case give a unit scalar γ, an anchor j, and nonnegative numbers q_k, k≠j, such that the dephased Fourier coefficients are
\[
 a_j=-\gamma p,\qquad a_k=\gamma q_k,
 \qquad p=\sum_{k\ne j}q_k>0.
\]
For f=0 choose an arbitrary j and γ. Choose k_n=j+(n,0), n≥1, and set
\[
 v_n(z)=\gamma\frac{e^{2\pi i k_n\cdot(z-z_0)}-e^{2\pi i j\cdot(z-z_0)}}{\overline W(z)}.
\tag{E3}
\]
The numerator vanishes at z₀, so v_n∈L². Adding t v_n for any t≥0 increases the dominant magnitude and one positive tail magnitude by t. Therefore f+t v_n remains in U_W, by Part I's exact criterion, and
\[
 \|M_W(f+t v_n)-M_Wf\|_2=\sqrt2t.
\tag{E4}
\]

Part II, Lemma 3, applied after removal of the fixed carrier, gives the elementary simple-zero oscillation estimate: A_n:=∥v_n∥² comparable to 1+log|k_n−j|; in particular A_n→∞. The normalized vectors w_n=v_n/√A_n converge weakly to zero. Indeed, away from any fixed small disk about z₀ their L² norm tends to zero, because the numerator is bounded by two and |W| has a positive minimum there. On the disk, Cauchy–Schwarz bounds pairing with any fixed test function by its L² mass on that disk. First let n→∞ and then shrink the disk.

When Δ=B²−∥f∥²>0, choose the positive quadratic root
\[
 t_n=\frac{-b_n+\sqrt{b_n^2+A_n\Delta}}{A_n},
 \qquad b_n=\operatorname{Re}\langle f,v_n\rangle.
\]
Then ∥f+t_n v_n∥=B. Weak convergence implies b_n/√A_n→0, hence t_n√A_n→√Δ and t_n→0. Equation (E4) gives vanishing data discrepancy. Also t_n⟨f,v_n⟩→0, so the phase distance tends to √Δ by the norm identity. The B=∥f∥ case follows from E1 and g=f. These lower examples eventually belong to every positive data tolerance, which proves the limit of the suprema. □

If the allowed squared norm is ∥f∥²+τ, the exact small-data-noise limit is √τ. Thus exact energy calibration restores pointwise continuity at a unique state, while an energy surplus gives a sharp nonzero uncertainty. This statement does not give a modulus depending only on the data error.

#### E3. Exact global deterministic minimax constants

Fix E>0 and let K_E={f∈U_W:∥f∥=E}. A decoder may use the whole nonnegative magnitude array y and the known energy E. For η≥0 put
\[
 \mathfrak R_E(\eta)=\inf_D\sup_{f\in K_E}\ \sup_{y\ge0:\,\|y-M_Wf\|_2\le\eta}
 d([D(y)],[f]),
\]
where D ranges over arbitrary maps from nonnegative \(\ell^2\) arrays to H; no computational or measurability claim is made. If outputs are required to have norm E, denote the corresponding infimum by \(\mathfrak R_E^{\mathrm{sphere}}\). Then
\[
 \mathfrak R_E(0)=\mathfrak R_E^{\mathrm{sphere}}(0)=0,
 \qquad
 \mathfrak R_E(\eta)=E,\quad
 \mathfrak R_E^{\mathrm{sphere}}(\eta)=\sqrt2 E\quad(\eta>0).
\tag{E5}
\]

Proof. Use the directions in equation (E3) with f=0 and normalize v_n to u_n=E v_n/∥v_n∥. Each u_n lies in K_E, its data norm tends to zero, and u_n⇀0. At any positive tolerance, the single reported array y=0 is compatible with all sufficiently late u_n. For v=D(0),
\[
 d([v],[u_n])^2\longrightarrow\|v\|^2+E^2.
\]
This is at least E², or exactly 2E² when ∥v∥=E. The identically zero decoder achieves error E. Any fixed vector of norm E achieves error at most √2 E in the phase quotient. At zero noise the map is injective on phase classes in K_E, so its set-theoretic inverse gives zero error. □

E2 and E5 have different quantifiers. E2 fixes one target before shrinking the data error. E5 allows the target to move to arbitrarily high frequencies as the error decreases. An exact norm does not supply a uniform recovery guarantee on this entire infinite-dimensional unique class.


## Part IV. Programmable finite-dimensional recovery in a critical single window

### 1. Scope and main transfer theorem

Use the unit-period Zak convention
\[
 (Zg)(x,\omega)=\sum_{n\in\mathbb Z}g(x-n)e^{2\pi i n\omega},
\quad W(x+1,\omega)=e^{2\pi i\omega}W(x,\omega),
\quad W(x,\omega+1)=W(x,\omega).
\]
For a critical-lattice measurement, the Gabor coefficients of a signal whose Zak transform is \(h\) are, up to the fixed permutation of their indices, the Fourier coefficients of \(F=h\overline W\).

For a complex matrix \(B\in\mathbb C^{b\times d}\), say it does phase retrieval if
\[
 |Ba|=|Ba'|\quad\Longrightarrow\quad a'=\tau a
 \quad (a,a'\in\mathbb C^d,\ |\tau|=1).
\]
Write \(d_{\mathrm{ph}}(a,a')=\min_{|\tau|=1}\|a-\tau a'\|_2\).
All Hilbert-space distances below use the ordinary \(L^2\) norm (and its
quotient by a constant unit phase). The measured **amplitudes** are absolute
values, \(M_g(f)=|C_gf|\); **intensities** are their squares. Stability
estimates use differences of amplitudes, whereas the explicit polarization
reconstruction formulas use intensities.

**Theorem T (critical-window transfer, with all-ambient exact competitors).**
Let \(B\) do phase retrieval and put
\[
 S=\sum_{\ell=1}^{b}\sum_{r=0}^{d-1}|B_{\ell r}|>0,
 \qquad \epsilon=\frac1{4S},\qquad m=2bd+1.
\]
There exist a Schwartz window \(g\), a complex-linear injective map
\(J:\mathbb C^d\to L^2(\mathbb R)\), and \(b\) explicitly selected critical-lattice coefficient indices with the following properties.

1. The Zak transform of \(g\) has exactly \(m\) regular simple zeros, all on one horizontal circle. Its zero set and its modulus are specified by a degree-\(m\) polynomial below.
2. Every \(Ja\) is individually determined, up to a common phase, by its complete single-window critical Gabor magnitudes, among **all** competitors in \(L^2(\mathbb R)\).
3. Every complex Gabor coefficient of \(Ja\) outside a common set of \(m+d\) indices is zero. At the selected \(b\) indices its magnitude is exactly \(\epsilon |(Ba)_\ell|\).
4. The code map obeys the dimension-independent bounds
\[
 \frac{3}{2\sqrt{41}}\|a\|_2\le \|Ja\|_2\le\|a\|_2.
 \tag{T.1}
\]
5. If \(d_{\mathrm{ph}}(a,a')\le \kappa_B\||Ba|-|Ba'|\|_2\), then the restricted code has the explicit stability estimate
\[
 d_{\mathrm{ph}}(Ja,Ja')
 \le \frac{\kappa_B}{\epsilon}
 \|M_g(Ja)-M_g(Ja')\|_{\ell^2}.
 \tag{T.2}
\]
The full magnitude vector on the right may be replaced by the selected \(b\) coordinates.

This is a phase-retrieval/stability **transfer**, not a claim that an arbitrary noninjective frame's fibers are unchanged: the remaining Gabor coefficients can impose additional constraints. Stability in (T.2) is restricted to \(J\mathbb C^d\). No stability against unrestricted noisy competitors is claimed. The window is Schwartz; the code signals are presently guaranteed only to be \(L^2\).
Finite selected samples suffice for recovery under the known code model.
The uniqueness statement against unrestricted \(L^2\) competitors uses the
**entire infinite lattice**, including the exact zeros outside the common
finite support; it is not a finite-sample injectivity assertion on all \(L^2\).

### 2. A polynomial whose roots remain on the unit circle

Place a copy of each row of \(B\) in a disjoint block of coefficients:
\[
 R_{\ell d-r}=B_{\ell r}\quad
 (1\le\ell\le b,\ 0\le r\le d-1),
 \qquad R_{m-j}=-\overline{R_j}\quad(1\le j\le bd),
\]
with \(R_0=R_m=0\). Set
\[
 R(z)=\sum_{j=1}^{m-1}R_jz^j,
 \qquad Q(z)=z^m-1+\epsilon R(z).
 \tag{2.1}
\]
The blocks fill indices \(1,\ldots,bd\), and their reflected copies occupy \(bd+1,\ldots,2bd\); hence there is no inconsistent assignment. We have
\[
 \|R\|_{\ell^1}=2S,\quad
 \epsilon\|R\|_{\ell^1}=\tfrac12,\quad
 Q(z)=-z^m\overline{Q(1/\overline z)}.
 \tag{2.2}
\]

**Lemma 2.1 (simple, separated unit-circle roots).**
The polynomial \(Q\) has exactly \(m\) distinct roots, all on the unit circle. In circular angle coordinates each is within
\(2\arcsin(1/4)/m\) of a different \(m\)th root of unity. Consequently their angular separation is at least
\[
 \frac{2\pi-4\arcsin(1/4)}m.
 \tag{2.3}
\]
At every root \(e^{it}\),
\[
 |Q'(e^{it})|\ge \frac{m(\sqrt{15}-1)}4.
 \tag{2.4}
\]

**Proof.** On the unit circle the self-inversive identity makes
\[
 H(t)=-i e^{-imt/2}Q(e^{it})
     =2\sin(mt/2)-i\epsilon e^{-imt/2}R(e^{it})
\]
real-valued. Its perturbation term has absolute value at most \(1/2\). At
\(t_j=(2j+1)\pi/m\), \(0\le j\lt m\), its sign is \((-1)^j\). Since \(m\) is odd, \(H(t+2\pi)=-H(t)\), so the same sign change occurs across the final circular interval. There is a zero in each of the \(m\) disjoint intervening arcs. A degree-\(m\) polynomial has no further roots counted with multiplicity. Therefore the roots are all distinct and simple. At a zero \(|\sin(mt/2)|\le1/4\); uniqueness in the intervening arcs gives the stated localization and separation.

For the derivative of the perturbation term,
\[
 \left|\frac{d}{dt}\bigl(-i\epsilon e^{-imt/2}R(e^{it})\bigr)\right|
 \le\epsilon\sum_j|j-m/2||R_j|
 \le \frac m2\epsilon\|R\|_1=\frac m4.
\]
At a root the derivative of \(2\sin(mt/2)\) has absolute value at least \(m\sqrt{15}/4\). Also \(|H'(t)|=|Q'(e^{it})|\) there, proving (2.4). \(\square\)

### 3. Smooth physical realization, with a controlled modulus

We use the following elementary version of the Zak-section realization fact. Its topological ingredients are classical and are not counted as a new Chern-class theorem.

**Lemma 3.1 (prescribed odd zero set and modulus).**
Let \(m\) be odd and let \(\zeta_1,\ldots,\zeta_m\) be distinct points of the unit circle. For any polynomial \(Q\) whose unit-circle roots are exactly \(\zeta_1,\ldots,\zeta_m\), each simple, and any fixed \(\omega_0\), there exists a smooth Zak section \(W\) with
\[
 |W(x,\omega)|^2
 =|Q(e^{2\pi i x})|^2+
   |1-e^{2\pi i(\omega-\omega_0)}|^2.
 \tag{3.1}
\]
Its zeros are exactly \((x_j,\omega_0)\), where \(e^{2\pi i x_j}=\zeta_j\), and each zero is regular. Its inverse Zak transform is Schwartz.

**Proof, including the gluing step.** A smooth Zak section has total zero index one. For a fundamental rectangle avoiding its isolated zeros, the horizontal boundary contributions to the phase winding cancel by periodicity in \(\omega\), while the right side differs from the left by \(e^{2\pi i\omega}\), contributing one extra turn. The sum of local indices is therefore one. A regular zero has index \(+1\) or \(-1\). For odd \(m\), choose \((m+1)/2\) of the specified points with index \(+1\), and the others with index \(-1\).

To construct some smooth section with these zeros and indices, begin with a time-frequency translate of the Gaussian Zak section whose one simple index-\(+1\) zero is at one specified positive point. Pair every remaining positive point with a negative one. For each pair choose an embedded disk containing the pair. In a smooth oriented coordinate on a smaller disk, the function
\((z-p)(\overline z-\overline q)\) has exactly those two regular zeros, with opposite indices. On an annulus enclosing both points it has winding number zero and hence a smooth complex logarithm. Interpolating this logarithm to zero with a cutoff gives a smooth periodic torus function, equal to one outside the disk, with exactly those two zeros and no others. Multiplication of the initial Zak section by these finitely many periodic factors produces a smooth Zak section \(W_0\) with precisely the chosen zeros and signs. The disks need not be disjoint: each multiplier has only its own prescribed zeros, and all prescribed points are distinct.

Let \(S(x,\omega)\) denote the right side of (3.1). The hypothesis that these are all the unit-circle roots makes \(S\) strictly positive away from the specified points. Near a root \(x_j\), choose a real local coordinate \(u=x-x_j\). Since the root is simple,
\(Q(e^{2\pi i(x_j+u)})=u A_j(u)\), with \(A_j\) smooth and nonzero. Thus
\[
 V_j(u,v)=u|A_j(u)|+2i\sigma_j\sin(\pi v),
 \qquad v=\omega-\omega_0,
\]
is a smooth local complex function, \(|V_j|^2=S\), and its index is the chosen sign \(\sigma_j\). On a small punctured annulus the quotient \(W_0/V_j\) is nonvanishing with winding number zero. It has a smooth logarithm, and a cutoff interpolates from \(V_j\) on a smaller disk to \(W_0\) outside a larger disk without introducing zeros. The disks in this second step can be chosen disjoint. Call the resulting section \(\widetilde W\). It equals \(V_j\) near each zero. Therefore
\[
 W=\frac{\sqrt S}{|\widetilde W|}\widetilde W
\]
is smooth: the prefactor is identically one near the zeros and is a smooth positive function elsewhere. It is periodic as a scalar multiplier, so the section obeys the required Zak boundary conditions and has the prescribed modulus.

Finally, a smooth Zak section has a Schwartz inverse. Indeed on \(0\le x\le1\), the Fourier coefficients in \(\omega\), together with every \(x\)-derivative, decay faster than every power of their frequency by repeated integration by parts. They define the inverse signal on the translated unit intervals. The differentiated Zak boundary identities identify all derivatives at the endpoints of those intervals. Hence the inverse is globally smooth and every derivative decays faster than every power. \(\square\)

The disk-pair construction is a standard degree-zero gluing argument; the total-index restriction is the usual topological obstruction behind continuous Zak transforms. Enstad's treatment of Zak transforms as sections (J. Math. Pures Appl. 139 (2020), 143–176, DOI 10.1016/j.matpur.2019.12.005) provides the classical source for this section background. No novelty is claimed for the section/Chern machinery in isolation.

### 4. Proof of the transfer theorem

Construct \(Q\) by (2.1), use Lemma 3.1 with \(\omega_0=1/2\), and let \(g=Z^{-1}W\). For \(a=(a_0,\ldots,a_{d-1})\), put
\[
 A_a(z)=\sum_{r=0}^{d-1}a_rz^r,
 \qquad P_a(x,\omega)=Q(e^{2\pi i x})A_a(e^{2\pi i x}),
 \qquad Ja=Z^{-1}\!\left(\frac{P_a}{\overline W}\right).
 \tag{4.1}
\]
Values at the finitely many zeros are immaterial. Formula (3.1) gives
\(|Q(e^{2\pi i x})|/|W(x,\omega)|\le1\), so this defines a bounded complex-linear map and \(\|Ja\|_2\le\|a\|_2\). It is injective because multiplication by the nonzero polynomial \(Q\) is injective.

Write \(q_j\) for the coefficients of \(Q\). The Fourier coefficients of \(P_a\) are precisely
\[
 y_k=\sum_{r=0}^{d-1}q_{k-r}a_r,
 \quad 0\le k\le m+d-1,
 \tag{4.2}
\]
on frequencies \((k,0)\), and are zero elsewhere. At \(k=\ell d\), all indices \(k-r\) lie in the \(\ell\)th coding block. Thus
\[
 y_{\ell d}=\epsilon(Ba)_\ell.
 \tag{4.3}
\]
Neither the coefficient at zero nor any reflected block contributes to these entries.

For the lower norm bound, the first \(d\) convolution entries are \(-a\) plus the convolution by the positive-index coefficients of \(\epsilon R\) in that range. Young's inequality and \(\epsilon S=1/4\) give their norm at least \(3\|a\|_2/4\). Hence \(\|P_a\|_2\ge3\|a\|_2/4\). Also \(\|Q\|_{\infty,\mathbb T}\le2+\epsilon\|R\|_1=5/2\), so (3.1) gives \(\|W\|_\infty\le\sqrt{41}/2\). Since \(P_a=(ZJa)\overline W\), this proves (T.1).

Let \(f\in L^2(\mathbb R)\) have the same complete magnitudes as \(Ja\). All coefficients outside the support in (4.2) are zero. Thus \((Zf)\overline W=P\) for a univariate polynomial \(P(e^{2\pi ix})\) of degree at most \(m+d-1\). Every such admissible polynomial must vanish at each zero of \(W\): otherwise \(|P/W|^2\) dominates a constant times \((u^2+v^2)^{-1}\) near that zero, which is not locally integrable in two dimensions. Conversely a polynomial vanishing at all these regular zeros has bounded ratio locally and is admissible. Therefore \(P(\zeta_j)=0\) for all \(m\) roots, and ordinary polynomial division yields \(P=Q A_{a'}\) for some \(a'\in\mathbb C^d\). Consequently \(f=Ja'\).

At the selected coefficients, magnitude equality and (4.3) imply \(|Ba|=|Ba'|\). The phase-retrieval hypothesis on \(B\) gives \(a'=\tau a\) and \(f=\tau Ja\). This proves the all-ambient exact claim. Finally \(\|J\|\le1\), the assumed finite-frame stability, and (4.3) imply (T.2). \(\square\)

#### 4.1. Finite-frame stability is not an extra existence hypothesis

For completeness, every finite matrix doing phase retrieval has some finite \(\kappa_B\). Let \(\mathcal L(H)_\ell=B_\ell H B_\ell^*\) on Hermitian matrices. On the compact set of Frobenius-unit Hermitian matrices with at most one positive and at most one negative eigenvalue, \(\mathcal L\) has a positive lower bound \(\lambda\): otherwise a nonzero \(H=aa^*-a'a'^*\) in its kernel contradicts phase retrieval. Put \(R_B=\max_\ell\|B_\ell\|_2\). The elementary identities, with \(A=\|a\|\), \(A'=\|a'\|\), \(c=|\langle a,a'\rangle|\), give
\[
 \|aa^*-a'a'^*\|_F^2
 \ge \frac{A^2+(A')^2}{2}
       (A^2+(A')^2-2c)
 \ge\frac{(A+A')^2}{4}d_{\mathrm{ph}}(a,a')^2.
\]
Since
\(\||Ba|^2-|Ba'|^2\|_2\le R_B(A+A')\||Ba|-|Ba'|\|_2\), one may take \(\kappa_B=2R_B/\lambda\). The zero pair is immediate. These are standard finite-dimensional lifting estimates, used here solely to make the transfer quantitative.

### 5. An explicit quadratic-size polarization construction

The frame with rows
\[
 e_j,\quad e_j+e_k,\quad e_j+i e_k
 \qquad(0\le k\lt j\lt d)
\]
has \(d^2\) rows and determines every entry of \(aa^*\) by polarization. A direct estimate is
\[
 d_{\mathrm{ph}}(a,a')\le
 2\sqrt{2(3d-2)}\,\||Ba|-|Ba'|\|_2.
 \tag{5.1}
\]
Indeed the diagonal entries of a Hermitian difference are measured directly; each off-diagonal real or imaginary part is half a pair measurement minus the two corresponding diagonals. The inequality \((u+v+w)^2\le3(u^2+v^2+w^2)\) gives
\(\|H\|_F\le\sqrt{3d-2}\|\mathcal L(H)\|_2\), and \(R_B\le\sqrt2\) in the preceding argument.

For this particular frame, repeated differences allow fewer coding coefficients than the disjoint length-\(d\) blocks. Suppose \(d\ge2\). Start at the index \(s=d\). For each lag \(r=1,\ldots,d-1\), make two consecutive blocks, the first with phase \(\gamma=1\) and the second with \(\gamma=i\). In each block set
\[
 R_s=1,\qquad R_{s+r}=\gamma,
 \qquad s\leftarrow s+d+r.
\]
There are \(2(d-1)\) blocks. Their convolution-output intervals \([s,s+r+d-1]\) are disjoint. The largest assigned index is
\(L=3d(d-1)\). Take
\[
 m=2L+1=6d(d-1)+1,
 \quad R_{m-j}=-\overline{R_j},
 \quad \epsilon=\frac1{16(d-1)}.
 \tag{5.2}
\]
The positive-half coefficient sum is \(4(d-1)\), so \(\epsilon\|R\|_1=1/2\) as before. The unperturbed coefficient \(q_0=-1\) gives \(y_j=-a_j\) for \(0\le j\lt d\). In a lag-\(r\) block,
\[
 y_{s+j}=\epsilon(a_j+\gamma a_{j-r}),
 \qquad r\le j\lt d.
 \tag{5.3}
\]
No earlier or later block contributes, by the disjoint output intervals; no reflected block contributes because all selected indices are at most \(L\). These are precisely the polarization measurements, with the diagonal coordinates unscaled and the pair coordinates scaled by \(\epsilon\). The same polynomial-divisibility proof shows that the resulting code is individually unique among all \(L^2\) competitors. The norm bounds (T.1) still hold (in fact its first \(d\) coefficients equal \(-a\) exactly). The stability constant can be taken as
\[
 32(d-1)\sqrt{2(3d-2)}.
 \tag{5.4}
\]
Thus an arbitrary-dimensional complex code, not just an isolated recoverable vector, is obtained using a single Schwartz window at critical lattice density, \(6d(d-1)+1\) simple zeros, a common data support of \(6d(d-1)+d+1\) indices, and \(d^2\) selected intensities for reconstruction. This is an explicit upper bound; no optimal zero count is claimed. The finite-frame polarization method itself is classical.

### 6. A sharp three-zero example for a two-dimensional code

The general construction is deliberately redundant. Three zeros already suffice in dimension two.
Let
\[
 Z=\{(0,0),(1/4,0),(0,1/4)\}\subset\mathbb T^2,
 \qquad
 \mathcal K=\{(0,0),(1,0),(0,1),(1,1),(2,1)\}.
\]
Any common translation may be used to place all points in the interior of a chosen cell; it merely dephases the coefficients. Choose a smooth Zak section with exactly these three regular zeros, by the prescribed-zero construction in Lemma 3.1 before its special-modulus step. The coefficient evaluation matrix at the zeros is
\[
 E=\begin{pmatrix}
 1&1&1&1&1\\
 1&i&1&i&-1\\
 1&1&i&i&i
 \end{pmatrix}.
\]
Its rank is three, and its kernel consists exactly of
\[
 c(x,y)=\bigl(x+(1+i)y,\ -x-(1+i)y,\ -x-y,\ x,\ y\bigr).
 \tag{6.1}
\]
The corresponding polynomials vanish at all three zeros and therefore define actual \(L^2\) signals by division by \(\overline W\).
For every competitor with the same complete data, the polynomial support is contained in \(\mathcal K\), and admissibility forces its coefficient vector into this same kernel. The four distinct intensity values
\[
 r_1=|x+(1+i)y|^2,\quad r_3=|x+y|^2,
 \quad r_4=|x|^2,\quad r_5=|y|^2
\]
give
\[
 \operatorname{Re}(x\overline y)=\frac{r_3-r_4-r_5}{2},
 \qquad
 \operatorname{Im}(x\overline y)=\frac{r_1-r_3-r_5}{2}.
 \tag{6.2}
\]
They determine the rank-one Hermitian matrix \((x,y)(x,y)^*\), including either coordinate being zero. Every signal in this complex two-dimensional subspace is therefore unique modulo phase among all \(L^2\) competitors. The four-coordinate finite-frame stability constant is at most \(4\sqrt3\), by the same lifting estimate with \(\|H\|_F\le2\|\delta r\|_2\); multiply by the norm of this finite-dimensional division map for signal-space stability.

**Proposition 6.1 (central-symmetry obstruction).**
If a finite simple-zero set satisfies \(Z=2z_0-Z\), then no complex-linear subspace of dimension at least two can consist entirely of individually unique signals for this multiplier experiment. In particular one or two zeros cannot support such a subspace. Together with (6.1), the minimum number of simple zeros allowing a two-dimensional completely individually recoverable complex subspace is exactly three.

**Proof.** On admissible Fourier functions define
\(CF(z)=\overline{F(2z_0-z)}\). It is an antilinear involution preserving the coefficient magnitudes: the new coefficient at \(k\) is \(\overline{c_k}e^{-4\pi i k\cdot z_0}\). It preserves admissibility, since reflection permutes the zeros and the two-sided simple-zero estimates make the reflected weight comparable to the original weight. Thus it induces an antilinear involution \(J_0\) on the signal space, preserving the measured magnitudes.

If every element of a complex subspace \(V\) is individually unique, then \(J_0v\) is a unit multiple of \(v\) for every nonzero \(v\in V\). Choose two independent vectors and rescale their phases so that \(J_0v=v\), \(J_0w=w\). Then \(J_0(v+iw)=v-iw\), which cannot be a scalar multiple of \(v+iw\), a contradiction. A singleton and every pair on a torus are centrally symmetric (choose a midpoint on a lift for the pair). This proves the assertion. \(\square\)

This lower bound does not rely on a generic-dimension heuristic, and the upper construction is a single physical critical-window experiment. For a smooth Zak section the index-one parity rule separately rules out an even number of regular zeros.


## Part V. Full critical lattices and generic smooth windows

### L. Critical Gaussian measurements on any full lattice

Let Λ=Sℤ² for a real 2×2 matrix S with det S=1; a lattice of area one admits an oriented basis of this form. Use time-frequency shifts π(x,ω)=M_ωT_x and the normalized Gaussian φ. Then for every f∈L²(ℝ),
\[
 f\text{ is individually unique from }(|\langle f,\pi(\lambda)\phi\rangle|)_{\lambda\in\Lambda}
 \quad\Longleftrightarrow\quad
 \sum_{\lambda\in\Lambda}|\langle f,\pi(\lambda)\phi\rangle|
 =2\sup_{\lambda\in\Lambda}|\langle f,\pi(\lambda)\phi\rangle|.
\tag{L1}
\]
The sum is extended; zero is included. All single-zero results, including Part III, equations E2–E5 and the critical uniqueness-set topology, transfer to this experiment. Frequency-band bounds refer to the fixed integer coordinates of a chosen lattice basis.

Proof. The usual unitary covariance can be verified using dilation, multiplication by a quadratic phase, and the Fourier transform. Their matrices generate SL₂(ℝ) by elementary elimination. They satisfy U_Sπ(z)U_S^{-1}=e^{iθ(S,z)}π(Sz). The same three operations take a Gaussian to a nonzero scalar multiple of exp(−πqt²), with Re q>0: dilation rescales q by a positive factor, a chirp adds a purely imaginary part, and Fourier transform replaces q by 1/q. Therefore, after a unitary change of signal, the coefficients in L1 are the critical rectangular coefficients for a complex Gaussian g_q.

Its Zak transform has, up to a nonzero scalar, the form
\[
 W_q(x,\omega)=e^{-\pi qx^2}
 \prod_{\nu\ge1}(1-e^{-2\pi q\nu})
 (1+e^{-\pi q(2\nu-1)+2\pi qx+2\pi i\omega})
 (1+e^{-\pi q(2\nu-1)-2\pi qx-2\pi i\omega}).
\tag{L2}
\]
This is the Jacobi product, valid since |e^{-πq}|<1; its nonvanishing factors converge normally on compact sets. In 0≤x<1, comparison of absolute values shows that only the first plus factor at ν=1 can vanish. It forces x=1/2 and then ω=1/2 modulo one. Its real differential at that point is a nonzero scalar times (u,v)↦qu+iv, which is invertible because Re q>0. Hence |W_q| has exactly one simple zero on the torus. The Zak coefficient identity identifies the experiment with the single-zero model of Part I; apply its theorem and undo the unitary map. □

The covariance and Jacobi tools are classical. The contribution of L1 is the extension of the already-proved exact individual criterion and the new stability conclusions to unrestricted critical lattice shapes, not a new metaplectic or theta identity.

### G. Generic Schwartz windows give the finite-zero experiment

Normalize the critical lattice to ℤ². The Zak transform identifies the Schwartz space S(ℝ), with its Fréchet topology, with the smooth functions W on ℝ² obeying
\[
 W(x+1,\omega)=e^{2\pi i\omega}W(x,\omega),
 \qquad W(x,\omega+1)=W(x,\omega).
\tag{G1}
\]
These are smooth sections of the standard degree-one line bundle over the torus. The line-bundle interpretation and its nonzero first Chern class are classical; see Enstad (2020), Example 5.6. We use this background, rather than presenting it as a new topological obstruction.

For completeness, the correspondence follows directly from Fourier series in ω. Smoothness of the Zak series for a Schwartz function follows by termwise differentiated rapid convergence. Conversely, define g(x−k) to be the kth Fourier coefficient of W(x,·), for 0≤x≤1. Repeated integration by parts in ω gives rapid decay in k uniformly with all x derivatives. The twisted boundary identity makes every derivative match at integer boundaries. Thus the reconstructed g is Schwartz, and the two constructions are continuous inverse linear maps for their standard seminorms.

Let G_reg be the set of Schwartz windows whose Zak transform has only nondegenerate zeros (an empty zero set is initially allowed in this definition). Then G_reg is open and dense in S(ℝ), and every window in it has a positive odd finite number of zeros. Every such zero has two-sided linear modulus growth.

Proof of openness and density. Choose a finite collection of local trivializing charts on the compact torus and smooth section-valued bump functions φ₁,…,φ_J such that at least one φ_j is nonzero at every point. For a fixed section W consider W_t=W+∑_j t_jφ_j, with complex parameters t_j. In any chart the joint map (z,t)↦W_t(z) has surjective real derivative in the t coordinates. Its zero set is a smooth manifold. A parameter t is a regular value of the projection of this manifold to parameter space exactly when the derivative of W_t at every zero has rank two; this equivalence is elementary block-matrix linear algebra. Sard's theorem therefore supplies regular parameters arbitrarily close to zero, and the perturbations tend to zero in every specified finite list of C^r seminorms. This proves density in the Fréchet topology. Openness in C¹ follows by compactness: a sequence of nearby sections with a degenerate zero would have zero points converging to a degenerate zero of W. A transverse zero is isolated; a compact discrete zero set is finite. Invertibility of the derivative gives the stated linear bounds by Taylor's formula.

For the count, choose a fundamental square whose boundary avoids the finite zero set. The argument increment around its boundary is 2π: the horizontal contributions cancel by ω-periodicity, and the quotient of the right and left edge values is e^{2πiω}, whose winding is one. Removing small disks about the zeros gives that the sum of their local degrees equals one. Each nondegenerate zero has degree +1 or −1. The number of zeros is therefore positive and odd. □

For each g∈G_reg, apply the arbitrary-finite-zero result proved in Part VI to its Zak section. There are nonzero signals individually unique among all L² competitors. There is also a residual set R_g of signals such that every phase-quotient neighborhood of each f∈R_g contains a Hilbert cube in its exact-data fiber through [f]. This is a generic-window physical realization of the earlier abstract finite-zero ambiguity result. It does not assert a probabilistic statement about random windows, nor stability of the same residual set while g varies, nor that all windows are covered.

The unique set is nowhere dense for each such g. Indeed, select one of the finite phase blocks used in Part VI's proof with a nonzero full-rank determinant and an outside anchor. The set on which that determinant, every coefficient in the chosen block, and the outside anchor coefficient are nonzero is open dense. A smooth finite phase curve exists there. Every block coefficient is nonzero, so a nonconstant phase curve changes the coefficient vector; the unchanged nonzero outside anchor prevents identification by a common phase. Thus all these signals are ambiguous. The unique set is contained in its closed nowhere dense complement. This does not establish that the unique set itself is closed for an arbitrary zero arrangement.


## Part VI. Finite-zero sector structure and local ambiguity

On \(\mathbb T^2\) let \(Z\) be a nonempty finite set. Assume \(|W|\) is continuous, has zeros exactly at \(Z\), and satisfies \(|W(z)|\asymp\operatorname{dist}(z,Z)\) near \(Z\). For \(h\in L^2(\mathbb T^2)\) let \(F=h\overline W\), \(c_k=\widehat F(k)\), and measure \((|c_k|)_k\). Competitors are taken in all of \(L^2\), modulo a common phase.

1. If \(Z=z_0+G\) for a finite subgroup \(G\subset\mathbb T^2\), decompose the modes into cosets of the annihilator \(\Lambda=\{k\in\mathbb Z^2:e^{2\pi i k\cdot g}=1\text{ for all }g\in G\}\). A nonzero signal is unique if and only if exactly one coset has nonzero coefficients and, within that coset, \(\sum_k|c_k|=2\sup_k|c_k|\). The zero signal is unique. The uniqueness locus is nonempty, closed, and nowhere dense.
2. For any arrangement \(Z\), there are nonzero finitely supported unique states. There is also a residual set of states such that, for every neighborhood of a state in the phase quotient, its exact-data fiber within that neighborhood contains an embedded Hilbert cube through the state.

### Proof

Write \(\mathcal R_W=\{F:F/\overline W\in L^2\}\) with the weighted norm \(\|F/\overline W\|_2\). The coefficient map is bounded by Parseval. For a trigonometric polynomial \(P\), membership in \(\mathcal R_W\) holds exactly when \(P\) vanishes at every \(z\in Z\). At a nonzero value the integral of \(|P/W|^2\) diverges as \(\int_0^\epsilon dr/r\). With a zero value at each point, smoothness and the lower bound on \(|W|\) make \(P/W\) locally bounded. Division by \(\overline W\) is thus bounded on each finite-dimensional space of polynomials vanishing at \(Z\).

**Finite subgroup of zeros.** Translation by any \(g\in G\) is bounded on \(\mathcal R_W\), since it preserves distance to \(Z\) and \(|W|\) is comparable to that distance near \(Z\), with positive lower bound away from it. For a character \(\chi\) of \(G\), define
\[
F_\chi(z)=\frac1{|G|}\sum_{g\in G}\overline{\chi(g)}F(z+g).
\]
This is a bounded projection in \(\mathcal R_W\). It keeps exactly the modes whose restrictions to \(G\) equal \(\chi\), and the finitely many projections sum to the identity. The restrictions of torus characters constitute the full dual group, since the restrictions separate points of \(G\). Thus the support sets are precisely the cosets of \(\Lambda\).

Choose a mode \(k_\chi\) in the coset and let \(\pi:\mathbb T^2\to\mathbb T^2/G\) be the quotient. Then \(F_\chi(z)=e^{2\pi i k_\chi\cdot z}U_\chi(\pi z)\) for a function \(U_\chi\) on the quotient torus. The weighted norm of \(F_\chi\) equals the norm of \(U_\chi/\widetilde W\) on this torus, where
\[
\widetilde W(\pi z)=\left(\frac1{|G|}\sum_{g\in G}|W(z+g)|^{-2}\right)^{-1/2}
\]
away from \(\pi(z_0)\), and is zero there. This follows by averaging the weighted integral over translations and using invariance of \(|F_\chi|^2\). The quotient is a two-dimensional torus, and \(\widetilde W\) is continuous with a single linearly vanishing zero. A linear identification with the usual torus preserves this comparability and Haar probability. Fourier coefficients in the coset are exactly those of \(U_\chi\), indexed by the quotient characters after removing \(k_\chi\).

Any active sector may be rotated independently by multiplying its projected function by a unit scalar. Thus two active sectors give distinct competitors modulo global phase. If a single sector is active, all competitors are in that sector by their magnitudes. The one-zero theorem of Part I on the quotient torus gives the stated equality criterion. Each sector's unique subset is closed by boundedness of the projection and Part I's one-zero closedness theorem. Their finite union is closed. For \(|G|>1\) each sector is a proper closed subspace of admissible functions and hence nowhere dense, giving the result for the union. For \(|G|=1\) this is Part I's one-zero result. The nonzero existence proof below applies here too.

**Arbitrary finite arrangements.** Put \(m=|Z|\), enumerate its elements as \(z_1,\ldots,z_m\), and set \(v_k=(e^{2\pi i k\cdot z_j})_{j=1}^m\). Their complex span is \(\mathbb C^m\): a linear functional annihilating every \(v_k\) would yield a finite signed complex measure at \(Z\) annihilating every trigonometric polynomial. Density in continuous functions would make the measure zero. Choose \(m\) modes giving a basis and add a distinct mode. The evaluation matrix on these \(m+1\) modes has a one-dimensional complex kernel. A nonzero vector in the kernel supplies a polynomial in \(\mathcal R_W\). Every competitor with the same magnitudes has support in the same \(m+1\) modes and its polynomial vanishes at \(Z\), so it lies in this kernel. Magnitude equality and nonzero data force the scalar multiplier to be a unit phase. This proves nonzero existence.

For generic local ambiguity, fix one anchor frequency and choose disjoint blocks of \(2m+1\) modes, none containing the anchor, as follows. Given any finite forbidden set, first choose \(m\) basis modes away from it by translating a fixed basis of modes. Such translation multiplies the evaluation matrix by an invertible diagonal matrix. Then choose an arbitrarily large mode shift \(\ell\) with \(D_\ell=\operatorname{diag}(e^{2\pi i\ell\cdot z_j})\) as close to identity as desired, and disjointly shift the basis modes again. Such shifts exist by recurrence on a compact torus: in the sequence of vectors corresponding to modes \((n,0)\), infinitely many terms belong to some ball of any given radius, so differences of their indices are arbitrarily large and their coordinatewise phase quotients close to one. The two copies admit scalar coefficients making their \(2m\) vectors real-linearly independent. In fact, for the unshifted and shifted bases take coefficients \(1\) and \(i\), respectively. At \(D_\ell=I\) the resulting real basis consists of a complex basis and its imaginary multiples. Its determinant stays nonzero for \(D_\ell\) sufficiently close to identity. Add any further mode outside the finite exclusions. Repeating gives the required disjoint blocks.

For a block \(J\) define the finite phase map
\[
\theta\mapsto\sum_{k\in J}c_kv_k(e^{i\theta_k}-1)\in\mathbb C^m .
\tag{1}
\]
Its derivative at zero has full real rank \(2m\) for an open dense set of states. Indeed a full-size minor is a nonzero real polynomial in coefficient real and imaginary parts, by the preceding choice of \(J\). The coefficients can vary freely on finite sets: their functionals are linearly independent since \(\overline W\ne0\) almost everywhere and the characters are independent. Thus the bounded map from \(L^2\) to those coefficients is onto and open. Individual nonvanishing of every coefficient is also open dense. The intersection of these countably many conditions is residual.

At a state in this intersection, (1) has an embedded one-dimensional smooth zero curve through zero in each block by the implicit-function theorem. Take each curve in a small neighborhood where the phase exponentials are coordinatewise injective. Its difference polynomial vanishes at every point of \(Z\), so dividing by \(\overline W\) gives a continuous \(L^2\)-valued curve. For a specified \(\epsilon>0\), restrict the \(j\)th curve to a closed parameter interval around zero on which its norm is less than \(\epsilon 2^{-j-1}\). The sum of the difference curves is uniformly convergent on the compact product of these intervals. Each block changes only its own coefficients and only their phases, so the summed perturbation preserves the exact data. The unchanged nonzero anchor eliminates global-phase identifications, and the restriction to each block recovers the curve parameter. The continuous map from the compact product into the metric phase quotient is injective and therefore an embedding. Its image lies within \(\epsilon\) of the initial state and contains it. \(\square\)


## Part VII. Two-zero sparse fiber counts and regularity


Let \(W\) be measurable on \(\mathbb T^2\) with continuous modulus and exactly two zeros \(z_1,z_2\). Near each zero assume that \(|W|\) is bounded above and below by positive constant multiples of the distance to that zero. Measure the Fourier coefficient magnitudes of \(F=h\overline W\) for \(h\in L^2\). Fix a support \(\mathcal K\) of \(N\) frequencies such that \(e^{2\pi i k\cdot(z_2-z_1)}\) are all distinct on \(\mathcal K\). Every competitor in \(L^2\) with these data has its polynomial supported on \(\mathcal K\), because its Fourier coefficients outside the measured nonzero entries vanish.

**Result.** For \(N=3\) each nonzero admissible signal is unique modulo common phase. For \(N=4\) every fiber has one or two classes, according as its dephased coefficients are collinear over \(\mathbb R\) or not. For \(N=5\) almost every signal in the complex space of admissible polynomials on \(\mathcal K\) has exactly four classes in its data fiber modulo phase. For each \(N\ge 6\), almost every signal has a compact smooth fiber modulo phase of real dimension \(N-5\). At \(N=6\), this fiber is a finite disjoint union of circles.

**Proof.** A polynomial belongs to the weighted range exactly when it vanishes at both zeros. A nonzero value makes its squared ratio to \(|W|\) nonintegrable, while every first-order zero makes that ratio locally bounded. With \(z_0=(z_1+z_2)/2\) on a chosen lift, dephase coefficients by \(e^{2\pi i k\cdot z_0}\). The two evaluations are then \(\sum a_k e^{\pm i\theta_k}\), with \(\theta_k=\pi k\cdot(z_2-z_1)\). Thus they vanish exactly when \(Ba=0\), where \(B\) has real rows \((\cos\theta_k)\) and \((\sin\theta_k)\). Any two columns of \(B\) are independent by the frequency hypothesis.

Choose a real basis matrix \(U\) for \(\ker_{\mathbb R}B\), with row vectors \(u_i\in\mathbb R^{N-2}\). Any \(N-2\) of them are independent. A relation preventing that would give a nonzero vector in the kernel vanishing on those coordinates, leaving at most two independent columns of \(B\). Write \(a=U(x+iy)\). The data squared are \(u_i^T M u_i\), with \(M=xx^T+yy^T\) positive semidefinite of rank at most two. Conversely every such matrix represents a coefficient vector. The zero matrix corresponds to the zero vector. When \(M\) has rank one, these factorizations form one class modulo phase. When its rank is two there are exactly two, since full two-column real factors differ by an orthogonal matrix, the rotations representing global phases and the reflections representing conjugation.

For \(N=3\) the kernel is a complex line. For \(N=4\) the symmetric matrix has dimension two. Three distinct projective directions identify a homogeneous binary quadratic polynomial, since a nonzero one can vanish on at most two projective directions. Thus the data determine \(M\) and its rank gives the claimed counts.

For \(N=5\), the five quadratic evaluation functionals are linearly independent on symmetric \(3\)-by-\(3\) matrices. To see this, for each specified row, take a product of two linear forms, vanishing on two pairs among the other rows, respectively. It vanishes on those four and is nonzero on the specified row because any triple of rows is independent. The data therefore define an affine line \(M+t H\). The matrix \(H\ne0\) vanishes as a quadratic form on all five rows. It is invertible and indefinite: a semidefinite form would have all five rows in a common proper subspace. A singular indefinite form in three variables factors into two real linear factors. Each factor defines a plane containing at most two of these projective points, so their union cannot contain five.

For a generic rank-two input matrix \(M=xx^T+yy^T\), let \(k=x\times y\ne0\). The real algebraic condition \(k^T Hk=0\) has measure zero, since \(H\ne0\) and a nonzero cross product can point in any direction. Outside this set the affine line enters the positive definite cone on exactly one side of zero, by the simple zero eigenvalue and its derivative \(k^THk/\|k\|^2\). Its intersection with the positive semidefinite cone is a bounded interval: the sum of its five evaluations bounds the trace on that cone, since the rows span. The other endpoint has rank two except on a measure-zero subset of input factors. In fact a rank-one endpoint \(zz^T\) would satisfy \(M=zz^T+\tau H\) for some \(\tau\ne0\). Applying this to \(k\) gives \(z\) proportional to \(Hk\) and \(M\) proportional to
\[
 H-\frac{Hkk^TH}{k^THk}.
\]
For each fixed nonisotropic kernel direction \(k\), this is only a single line in the three-dimensional space of positive forms on \(k^\perp\). This exclusion has measure zero among rank-two matrices, using local coordinates consisting of the kernel direction and the entries of the restricted form. It also has measure zero among the pairs \(x,y\), since the rank-two factor map to these local coordinates has an open smooth parameterization by a positive form and the remaining orthogonal rotation of its factor. In the interior of the affine interval all convex combinations with a positive definite matrix are positive definite, so only the two endpoints have rank at most two. Each of those yields two distinct phase classes. \(\square\)

### Regular fibers for \(N\ge 6\)

Write \(K=\ker_{\mathbb R}B\) and consider the squared magnitude map
\[
 \mathcal M:K\times K\longrightarrow\mathbb R^N,\qquad
 \mathcal M(x,y)=(x_i^2+y_i^2)_{i=1}^N .
\]
Partition the coordinates into two disjoint sets \(I,J\) of size at least three. Choose \(x\in K\) supported on \(I\) with all its coordinates on \(I\) nonzero. Such a choice exists because for each \(i\in I\) one can choose two other positions in \(I\). The three columns of \(B\) at those positions have a linear dependence whose coefficient at \(i\) is nonzero, by independence of every pair of columns. Thus the restriction \(x_i=0\) is a proper hyperplane in the subspace of \(K\) supported on \(I\), and the finite union of these hyperplanes does not fill that subspace. Choose \(y\in K\) with support exactly \(J\) by the same argument.

At this \((x,y)\), a real row dependence \(c\in\mathbb R^N\) of the differential of \(\mathcal M\) would satisfy
\[
 c\odot x\in K^\perp=\operatorname{row}_{\mathbb R}B,\qquad
 c\odot y\in K^\perp ,
\]
by testing independent tangent directions for the real and imaginary parts. Here \(\odot\) is coordinatewise multiplication. A row combination of \(B\) vanishing on two columns is zero, since those columns are independent. Apply this to \(c\odot x\) on \(J\) and \(c\odot y\) on \(I\). It follows that \(c\odot x=c\odot y=0\). Each coordinate is nonzero in one factor, so \(c=0\). The differential has rank \(N\). In linear coordinates on \(K\times K\) it has polynomial entries, so some \(N\)-rowed minor is a nonzero polynomial. Its zero locus has Lebesgue measure zero, and the map therefore has rank \(N\) almost everywhere.

By Sard's theorem, the critical values of \(\mathcal M\) have Lebesgue measure zero in \(\mathbb R^N\). Their preimage in the full-rank stratum has measure zero, since local submersion coordinates turn inverse images of null sets into products with Euclidean coordinate domains. These coordinates can be taken on a countable cover. The remaining stratum already has measure zero by the polynomial minor. Hence almost every \((x,y)\) has a regular data value. Its fiber is a smooth submanifold of dimension \(2(N-2)-N=N-4\), closed and bounded by the prescribed magnitudes. A nonempty regular fiber has every magnitude positive, since a coordinate with zero magnitude gives a zero differential row.

The common-phase action on this fiber has a global slice given by making the first coefficient strictly positive real. Along the phase orbit the derivative of the imaginary part of the first coefficient at the slice is its positive real part. Thus the slice is a smooth submanifold of codimension one in the fiber and gives a unique representative in each phase class. It is compact because the first coefficient on it equals the fixed strictly positive measured magnitude. The quotient has the stated dimension \(N-5\). When \(N=6\) the slice is a compact one-dimensional manifold without boundary, hence a finite disjoint union of circles. The argument determines the dimension and smoothness of the entire generic fiber. The number of its components for \(N\ge 6\) remains open here.


## Relation to the verified literature

The category question in *Phasebook*, Question 8.8 [1], and the dense individual-uniqueness theorem of Wellershoff [2] motivate Part I. The latter is an explicit input for above-critical density, so that density theorem is not reproved or claimed here. The present critical exact range and stability statements concern the complete fixed-lattice magnitude operator on complex \(L^2\).

Alaifari and Grohs' continuous-frame inverse-continuity theorem [5] uses a positive lower frame bound. A critical multiplier with a simple zero has no such bound. Severe ill-posedness of continuous Gaussian phase retrieval [15] and the relation between lattice ambiguity and continuous stability [3] are substantial prior obstructions. Neither a general near-null-vector argument nor the observation that infinite-dimensional recovery is nonuniform is a new claim here. The sharper assertions are the balanced-data range characterization, everywhere discontinuity with *unique competitors*, both matching bandwidth laws, and the exact energy-budget and minimax constants in this specified experiment.

Grohs and Rathmair [19] study multivariate continuous Gabor phase retrieval, controlling stability by a Cheeger constant in modulation-space and weighted derivative norms. Their analytic estimates address a different measurement and norm setting; Parts II–III neither improve that theorem nor reproduce its multivariate scope. Jaming and Rathmair [18] give finite noisy-sample recovery by semidefinite programming with data-dependent assumptions. That algorithmic guarantee is beyond the all-ambient claims here. The present model-restricted finite-frame transfer should not be read as an unrestricted finite-data recovery procedure.

Grohs, Liehr and Rathmair [17], Theorems 1.2 and 4.3, already connect finite-dimensional phase retrieval with STFT recovery by multiple windows. Their construction uses a phase-retrieving family in \(\mathbb C^2\) to obtain a multi-window lattice experiment and all-signal uniqueness under its density hypotheses. Part IV instead uses one Schwartz window on the critical lattice, realizes arbitrary finite-dimensional recoverable codes, and uses polynomial divisibility to force every exact ambient competitor into the code. Additional coefficient measurements may further reduce a noninjective finite frame's fibers. Thus the theorem transfers phase retrieval and restricted stability, not arbitrary fiber equivalence. The zero count is an explicit upper bound except for the sharp two-dimensional three-zero result.

Zak sections, the nontrivial line bundle, and the total-index constraint are classical [16]. Part V's openness and density argument is standard transversality. The new consequences use this physical realization together with the nonlinear phase-retrieval statements. Likewise, the real rank-two positive-semidefinite representation in Part VII belongs to conjugate phase retrieval [20], and is not a new lifting method. The specialized exact counts and full generic fiber regularity are retained with their stated two-zero scope. Two regular zeros cannot themselves be the complete zero set of a smooth Zak section, by the odd-index count; that part is an abstract multiplier result.

The comparison was bounded to the primary materials and access levels recorded with the study, as of 27 November 2026. Recent reports on regular-frame common-zero obstructions [21] and finite-dimensional generic measurement thresholds [23] were available only at indexed official-abstract level in this review; the official abstract and metadata of nonlattice sampled recovery [22] were read directly. The recent extended-Gaussian report [24] also identifies the one-simple-Zak-zero background. No detailed theorem comparison or claim of dominance over these reports is made. In particular, existence of nonlattice uniqueness, the complex-Gaussian simple-zero property, and ordinary finite-frame generic thresholds are not proposed here as open problems. The algebraic, analytic, and topological proofs above stand independently of these abstract-only comparisons. No exhaustive priority certification is asserted.

## Reproducibility and scope

The companion exact-arithmetic programs verify finite identities used in the proof: dyadic-tail double sums, the sharp \(\sqrt3\) example, Fejer coefficient decompositions, polynomial frame coding, and the explicit three-zero kernel. Numerical integrations or root calculations are diagnostics, not interval certificates or proofs of infinite-dimensional assertions. Each program's output records its source hash and the finite parameters actually checked. The mathematical statements are justified by the written proofs.

All statements refer to a fixed known window. The square-tail theorem requires one two-dimensional linearly vanishing zero. General finite-zero topology assumes finitely many regular simple zeros. The programmable-window construction supplies a Schwartz window but guarantees only \(L^2\) regularity of its code signals; division may leave angular behavior at a zero. Its window phase is constructed by smooth local logarithm gluing, without an efficiency guarantee. Exact uniqueness uses the entire infinite data array, including zero entries outside the indicated finite support. Stability of the finite code restricts both competitors to that code. Neither approximate sparsity, unrestricted finite-data noisy recovery, changing unknown windows, nor global Lipschitz stability on the infinite unique locus is claimed.

The authorship statement is retained from the underlying study. This manuscript was developed with AI-assisted mathematical research and internal cross-review. These checks do not constitute external peer review or a kernel-checked proof.

## References

[1] M. Allain et al. *Phasebook: a survey of selected open problems in phase retrieval*. Sampling Theory, Signal Processing, and Data Analysis 23, article 23 (2025). DOI: [10.1007/s43670-025-00117-0](https://doi.org/10.1007/s43670-025-00117-0). Author text: [arXiv:2505.15351v1](https://arxiv.org/html/2505.15351v1), Question 8.8.

[2] M. Wellershoff. *On a dense set of functions determined by sampled Gabor magnitude*. Applied and Computational Harmonic Analysis 84, 101884 (2026). DOI: [10.1016/j.acha.2026.101884](https://doi.org/10.1016/j.acha.2026.101884). Mathematical comparison uses the latest author text [arXiv:2507.14556v2](https://arxiv.org/html/2507.14556v2), 17 April 2026.

[3] R. Alaifari, F. Bartolucci, S. Steinerberger, and M. Wellershoff. *On the connection between uniqueness from samples and stability in Gabor phase retrieval*. Sampling Theory, Signal Processing, and Data Analysis 22, article 6 (2024). DOI: [10.1007/s43670-023-00079-1](https://doi.org/10.1007/s43670-023-00079-1). [Accessible full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10794308/).

[4] P. Grohs and L. Liehr. *Non-uniqueness theory in sampled STFT phase retrieval*. SIAM Journal on Mathematical Analysis 55(5), 4695-4726 (2023). DOI: [10.1137/22M1510224](https://doi.org/10.1137/22M1510224). [Author version](https://arxiv.org/abs/2207.05628v2). The global nonuniqueness obstruction is distinct from the individual-uniqueness category classification here.

[5] R. Alaifari and P. Grohs. *Phase retrieval in the general setting of continuous frames for Banach spaces*. SIAM Journal on Mathematical Analysis 49(3), 1895-1911 (2017). DOI: [10.1137/16M1071481](https://doi.org/10.1137/16M1071481). [Author full text](https://www.sam.math.ethz.ch/sam_reports/reports_final/reports2016/2016-21.pdf), Theorem 3.3.

[6] A. J. E. M. Janssen. *Signal analytic proofs of two basic results on lattice expansions*. Applied and Computational Harmonic Analysis 1(4), 350-354 (1994). DOI: [10.1006/acha.1994.1021](https://doi.org/10.1006/acha.1994.1021). [Author full text](https://nuhagphp.univie.ac.at/janssen/data/p066.pdf).

[7] K. Seip and R. Wallsten. *Density theorems for sampling and interpolation in the Bargmann-Fock space II*. Journal fur die reine und angewandte Mathematik 429 (1992). DOI: [10.1515/crll.1992.429.107](https://doi.org/10.1515/crll.1992.429.107), Theorems 1.1-1.2. Comparison relies on the indexed primary text; the direct PDF endpoint was unavailable.

[8] T. Bendory, Y. C. Eldar, and N. Boumal. *Non-Convex Phase Retrieval From STFT Measurements*. IEEE Transactions on Information Theory 64(1), 467-484 (2018). DOI: [10.1109/TIT.2017.2745623](https://doi.org/10.1109/TIT.2017.2745623).

[9] T. Chen, H. Lu, and W. Sun. *Sampling Density for Gabor Phase Retrieval*. [arXiv:2511.13500v4](https://arxiv.org/html/2511.13500v4), 18 November 2026. Comparison concerns its global injectivity results for power lattices, not a claim to reproduce their proofs.

[10] W. Sun and M. Zhou. *Sampling Density for Multi-window STFT Phase Retrieval*. [arXiv:2611.04877v1](https://arxiv.org/html/2611.04877v1), 3 November 2026.

[11] J. Cahill, P. G. Casazza, and I. Daubechies. *Phase retrieval in infinite-dimensional Hilbert spaces*. Transactions of the American Mathematical Society, Series B 3, 63-76 (2016). [arXiv:1601.06411](https://arxiv.org/abs/1601.06411).

[12] W. Alharbi, S. Alshabhi, D. Freeman, and D. Ghoreishi. *Locality and stability for phase retrieval*. Sampling Theory, Signal Processing, and Data Analysis 22, article 10 (2024). DOI: [10.1007/s43670-024-00084-y](https://doi.org/10.1007/s43670-024-00084-y). [Author full text, arXiv:2210.03886](https://arxiv.org/pdf/2210.03886), Theorem 5.2.

[13] A. J. E. M. Janssen. *On generating tight Gabor frames at critical density*. Journal of Fourier Analysis and Applications 9(2), 175-214 (2003). DOI: [10.1007/s00041-003-0011-3](https://doi.org/10.1007/s00041-003-0011-3). [Institutional full text](https://pure.tue.nl/ws/files/3079889/Metis235352.pdf), equation (3.12), printed page 183. The Gaussian simple-zero property is explicitly derived in Section 7 of this manuscript.

[14] NIST Digital Library of Mathematical Functions. [Section 20.5, equations 20.5.3 and 20.5.9](https://dlmf.nist.gov/20.5). Classical theta product identities; consulted 26 November 2026.

[15] R. Alaifari and P. Grohs. *Gabor phase retrieval is severely ill-posed*. Applied and Computational Harmonic Analysis 50 (2021), 401–419. DOI: [10.1016/j.acha.2019.09.003](https://doi.org/10.1016/j.acha.2019.09.003).

[16] U. Enstad. *The Balian–Low theorem for locally compact abelian groups and vector bundles*. Journal de Mathématiques Pures et Appliquées 139 (2020), 143–176. DOI: [10.1016/j.matpur.2019.12.005](https://doi.org/10.1016/j.matpur.2019.12.005). [Author full text](https://arxiv.org/html/1905.06827v2), especially Example 5.6. The sign of the Chern number depends on the bundle convention; the boundary convention in this paper gives total local index +1.

[17] P. Grohs, L. Liehr, and M. Rathmair. *Multi-window STFT phase retrieval: lattice uniqueness*. Journal of Functional Analysis 288(3) (2025), 110733. DOI: [10.1016/j.jfa.2024.110733](https://doi.org/10.1016/j.jfa.2024.110733). [Author full text](https://arxiv.org/html/2207.10620v3), Theorems 1.2 and 4.3.

[18] P. Jaming and M. Rathmair. *Gabor Phase Retrieval via Semidefinite Programming*. Foundations of Computational Mathematics 26 (2026), 245–311. DOI: [10.1007/s10208-024-09683-6](https://doi.org/10.1007/s10208-024-09683-6). [Author manuscript](https://arxiv.org/abs/2310.11214), particularly Theorem 2.8.

[19] P. Grohs and M. Rathmair. *Stable Gabor phase retrieval for multivariate functions*. Journal of the European Mathematical Society 24(5) (2022), 1593–1615. DOI: [10.4171/JEMS/1114](https://doi.org/10.4171/JEMS/1114). [Primary publisher text](https://ems.press/journals/jems/articles/1927958).

[20] L. Evans and C.-K. Lai. *Conjugate Phase Retrieval on \(\mathbb C^M\) by real vectors*. Linear Algebra and its Applications 587 (2020), 45–69. DOI: [10.1016/j.laa.2019.11.001](https://doi.org/10.1016/j.laa.2019.11.001). [Author manuscript](https://arxiv.org/abs/1709.08836), Theorems 2.1–2.4.

[21] J. de Dios Pont, L. Liehr, and M. A. Taylor. *On the existence problem of regular Gabor frames*. [arXiv:2606.26052](https://arxiv.org/abs/2606.26052). Indexed official abstract only; no full-proof dependence.

[22] J. de Dios Pont, J. Greilhuber, L. Liehr, and M. A. Taylor. *Phase retrieval from a uniformly discrete point set*. [arXiv:2609.28341](https://arxiv.org/abs/2609.28341), September 2026. Bibliographic and comparison use is limited to the official abstract and metadata.

[23] Z. Xu. *The Minimal Measurement Number for Almost-Everywhere Complex Phase Retrieval*. [arXiv:2608.15003](https://arxiv.org/abs/2608.15003). Indexed official abstract only; no full-proof dependence.

[24] W. Sun and W. Zhou. *Frame Sets and Zeros of Zak Transforms of Extended Gaussians*. [arXiv:2602.06641v4](https://arxiv.org/abs/2602.06641v4). Official abstract and version history inspected; no full-proof dependence.
