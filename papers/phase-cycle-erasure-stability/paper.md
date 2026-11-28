---
title: "Phase Recovery with Erased Data: Exact Repair Laws and Uniform Resource Transitions"
author: "Wen Weixiang"
date: "28 November 2026"
lang: en
---

# Abstract

We study phase recovery under erased edge measurements and physically available Wigner distribution deconvolution (WDD) statistics. The cycle theory classifies complex-linear identification, its cubic boundary, noisy calibration, and corank-one obstructions; a separate carrier model has an exact gain-cut criterion. We develop two stronger restoration theories. First, for a complex missing subspace consisting of k replicated coordinate blocks of arbitrary sizes r_c>=2, n=sum r_c>=3, we determine the exact real secant cone. The minimum number of fixed added same-lag real statistics is 2k-2 precisely when the block sizes admit a signed zero sum, and 2k-1 otherwise. This includes every nontrivial arithmetic Fourier-coset erasure with repetition r>=2. The minimal designs simultaneously attain the optimal global lower coefficient sin(pi/(2n)) in orthonormal divided-edge coordinates, and the same design works for every positive amplitude profile and entire amplitude boxes. Exact decoding checks at most two candidates. A separate explicit grid algorithm searches at most two real dimensions and gives global deterministic error C(eta+h) and uniform squared risk O(N^-1), with polynomial sample-dependent real-arithmetic cost. Second, for odd g=2k+1, one real cross-lag statistic is selected from genuinely noisy old data. The exact contrast threshold is R_*=(1+sqrt(k^2-k+1))/k. In a fixed neighborhood of that threshold, put beta=[k-1+2R-kR^2]_+/U^2. We prove risk lower and upper envelopes combining (N beta^2+M)^-1 with (beta+M^-1) exp(-c M beta), uniformly in contrast R, old sample count N, and pilot budget 1<=M<=N; the two exponential constants may differ. An exact family of small collisions inside the closed critical box establishes risk Theta(M^-1) at and above the threshold. Below it, the transition variable N beta^3 gives the optimal budget order beta^-1 log(N beta^3) for reaching the old-data local variance when N beta^3 tends to infinity. These conclusions concern specified retained-statistic experiments, not arbitrary-mask completion, raw-pixel optimality, or a common sharp exponential constant.

# Introduction and reading guide

A linear observation can behave differently on different nonlinear phase constraints, and an exactly calibrated inverse can behave differently when its calibration is allowed to vary. This paper makes both distinctions explicit. The first model is the product-one cycle

$$
P_g=\{p\in\mathbb C^g: |p_j|=1,\ \prod_jp_j=1\},
$$

observed through an arbitrary complex linear map. The second model is a specified graph measurement family: each output mixes two physical edge phases incident to its own unknown carrier vertex. These are different observation classes. Reversing an oriented edge conjugates its phase, which does not preserve complex linearity in the original oriented coordinates; a rank theorem for the first model therefore does not automatically transfer to the second.

The WDD results connect the cycle geometry to a complete delivered physical observation. The calibration is read from that observation and may be noisy. Part V replaces the complete-mask tangent premise by explicit finite tests for its stated critical-cycle architecture. Part VI tests both global collisions and tangent defects without presuming primary injectivity, under its full-support and finiteness hypotheses. The radius $\rho$ bounds the departure of the true calibration from a nominal one; the noise radius $\epsilon$ bounds error in the delivered data. Keeping these quantities separate exposes an exact ambiguity floor and quantifies the benefit of one additional coefficient.

| Part | Observation model and main result | Principal assumptions and units |
| --- | --- | --- |
| I | Complete identification, exact secant geometry, cubic stability, decoding, and fixed-design risk for $Ap$ on $P_g$; calibrated WDD realization | Complex linear rank; orthonormal rows for the sharp design coefficient; exact calibration in the WDD reduction |
| II | Signed cubic transition and finite-chord transition near two different degeneracies | Orthonormal-row cycle measurements; the indicated joint parameter limits |
| III | Jointly noisy WDD calibration, exact uncertainty floor, and one-coefficient repair | Known window, nonvanishing signals, observable calibration, and a critical tangent annihilated by the entire retained mask; additive real Gaussian detector model |
| IV | Gain-cut identification, global stability, minimum budget, and optimal minimal graph designs | One private carrier per nonvanishing two-source output; the exact optimal constant is for normalized powers |
| V | Finite physical-mask certificate, all-lag and one-real-quadrature repair, and explicit window families | Full-support critical primary kernel; individual physical coefficient masks; exact gain/derivative tests or certified nonzero separation |
| VI | Complete finite global-collision and tangent tests beyond primary injectivity; real scalar compression and pilot-budget classification | Full-support corank-one primary; non-pairable moduli for the finite-list theorem; the same-lag theorem also covers pairable kernels; branch-specific fixed positive tubes for the budget classification |
| VII | Exact arithmetic-mask secant cone, sharp parity-dependent real budgets, optimal global stability, whole-box fixed repair, and at-most-two-candidate decoding | Even repetition for the general coset classification; same-lag real-linear statistics; divided-edge normalization for the sharp constant; noiseless real arithmetic for decoding |
| VIII | Explicit noisy-data adaptive cross-lag repair and an exact amplitude-contrast threshold for pilot budgets | Odd length, a fixed nonvanishing amplitude box and three-site window, independent Gaussian pilot exposures; efficient pilot selection, compact-residual statistical estimation |
| IX | Complete unequal-block real secant geometry, signed-partition minimum, sharp stability, and all arithmetic repetition numbers | Every block size at least two and total n>=3; unequal blocks use fixed linear readouts, not necessarily coordinate deletion |
| X | Explicit finite noisy reconstruction in at most two real search dimensions | The fixed geometric completions; known amplitude box; arbitrary additive error; polynomial sample-dependent real arithmetic |
| XI | Jointly uniform contrast/sample/pilot risk bounds and budget crossovers | Fixed odd dimension and window, a fixed contrast neighborhood, known actual box, unit raw-noise pilot directions; distinct constants in the two exponential bounds |

Throughout, $\mathbb T=\{z\in\mathbb C:|z|=1\}$. The notation $a\asymp b$ means two-sided inequalities with positive constants depending only on the stated fixed system, uniformly over the varying parameters in the stated range. All theorem, section, and equation identifiers carry a Part prefix. Thus Theorem I.5.3 is the critical-cycle construction, Theorem II.1 is the signed transition theorem, and Theorem III.4.1 is the joint-calibration modulus theorem. Part V numbers its general certificate in Sections V.1--V.7 and its physical examples in Sections V.8--V.9. Symbols are local to each Part unless a cross-reference explicitly identifies them. In particular, $B$ denotes a null-vector norm in Part I, a restoring coefficient in Part III, and an incidence matrix in Part IV. The original reference identifiers [1]--[19] are retained. References [20]--[23] distinguish the added block-partition and joint-risk results from existing Fourier complexity, optimal-conditioning, weak-identification, and singular-information theories.

## Relation to established methods

The cycle and WDD comparisons are given in Section I.1. The all-signal low-dimensional STFT ambiguity criterion of Bartusel [3] is distinguished from the calibrated-fiber and tube-risk conclusions in Section V.9. The jointly noisy experiment and the graph carrier experiment have different data and assumptions from the STFT algorithmic guarantees of Bendory, Eldar, and Boumal [7]. No improvement of those algorithmic guarantees is asserted.

Weighted angular synchronization already has recovery bounds involving edge noise, missing edges, and graph spectral gaps [10]. In Part IV, an unknown private carrier means that each complex output initially determines only a shifted cosine of a hidden phase difference. The relevant Laplacian consequently depends on the unknown configuration, and uniform recovery requires a condition on every cut. Ordinary graph connectivity alone is insufficient.

Difference-set kernel criteria, prior-dependent measurement questions, and topological or smooth embedding arguments are established in quantum tomography with prior information [11]. The results here calculate explicit conditions for two fixed phase models. Polarization and graph-based phase propagation are also established methods [12]; recovery of two quadrature components is used as elementary algebra. Gain-graph balance and switching are standard concepts [13]. Part IV proves their specific cut-based role in this inverse problem and derives its constrained budget and stability consequences. Self-reference wavefront sensing also uses phase-shifted intensity measurements to extract complex relative phases and propagate them over a graph [14]. Phase shifting and graph propagation themselves are not claimed as new here.

First/second-diagonal disambiguation of discarded DC information is established in the background-removal work of Melnyk and Römer [16]. The comparison in Section VI.11 credits that algebraic use of cross-lag information separately from the obstruction and noise-resource conclusions proved here.

The text gives complete written proofs of its mathematical results. It makes no claim of external peer review, globally certified priority, or completed formal verification.


## New results and comparison boundaries

Part VII treats an unbounded number of interacting missing complex coordinates in a specified Fourier-coset family. Its sharp lower bounds concern fixed real linear same-lag completion; only the explicitly identified two-frequency circle lower bound applies to arbitrary continuous real auxiliary statistics. Part VIII studies a different, adaptive cross-lag experiment and states its sample chronology explicitly. Neither result solves the arbitrary-mask question in Phasebook [1]. Adding a changed acquisition is distinguished from completing missing data without additional measurements. Related arbitrary-mask algebraic decisions [5], even-dimensional half-translation research packages [6], cross-lag background removal [16], and multiwindow recovery [17] have different assumptions and guarantees. We do not claim the first multiple-erasure physical example. Standard information bounds and adaptive Gaussian relative-entropy calculations are credited separately [18,19].

Parts IX--XI strengthen the preceding special cases while preserving their exact statements. The relevant invariant for unequal replication blocks is a signed partition of their physical coordinate counts, rather than the parity of the number of blocks. The complete real-secant construction supplies both necessity and sharp conditioning. The grid in Part X uses the resulting one- or two-dimensional residual space; it is a specified polynomial-sample algorithm, not an efficiency claim for unrestricted Fourier phase retrieval [20]. Its observation normalization and metric also differ from the full-space intensity-map optimum in [21].

The transition theorem in Part XI treats the entire known amplitude box. A fixed-amplitude cubic lower bound does not exhaust that parameter class: an analytic family of nearby amplitude profiles yields exact collisions at every small scale within the closed critical box. Together with a midpoint differential estimate, this produces jointly uniform risk envelopes and the new resource scale N beta^3. General weak-identification uniformity [22], higher-order singular-information rates [23], Gaussian testing, and conditional relative-entropy tools [18,19] are established methods. The contribution is the exact feasible collision geometry, its quantitative coupling to the raw-unit experiment, and the resulting uniform resource law. The lower and upper exponential constants are not asserted equal.

Limits stated within Parts VII and VIII refer to the results established there. Part IX removes the earlier even-repetition restriction; Part X gives a separate constructive noisy decoder for the fixed geometric designs; Part XI completes the critical-box risk order and supplies the joint transition bounds. The cross-lag statistical estimator in Part XI still uses global compact optimization. The constructive same-lag decoder and adaptive cross-lag experiment have different observations and must not be conflated.

All assertions below are written mathematical results. Finite diagnostic checks corroborate selected identities and constructions, and do not replace the general proofs. No external peer-review or completed formal-verification claim is made.

# Part I. Exact geometry of a product-one phase cycle

## I.1. Problem, contribution, and relation to earlier work

Short-time Fourier transform (STFT) intensities can be transformed into Fourier coefficients of correlation diagonals. Dividing by the corresponding window coefficients is the basis of Wigner distribution deconvolution. Zero or deliberately discarded coefficients create a completion problem. The open questions collected in Section 8.1 of *Phasebook* [1], especially Questions 8.1--8.3, distinguish uniqueness, completion of several missing coefficients, and theoretical guarantees for subspace completion. A linear completion equation alone does not decide whether its solutions are unique or stable.

This part treats an explicitly specified part of that problem. Once the magnitudes and one reference correlation diagonal of a nonvanishing signal are known, its remaining freedom is one phase per connected component. A connecting lag that visits the components in one cycle converts their relative phases into

$$
P_g=\left\{p\in\mathbb C^g:|p_j|=1\ (0\le j < g),\quad
\prod_{j=0}^{g-1}p_j=1\right\}. \tag{I.1.1}
$$

Arbitrary retained Fourier coefficients on that lag give a complex linear observation $Ap$. The principal result of this part classifies **every** complex linear map on this particular nonlinear set. The classification includes all zero patterns of a null vector, without excluding an exceptional set of phase configurations.

The results of this part are: a complete injectivity and minimum-rank theorem; the exact closed complex secant cone; a sharp, normalized measurement-design bound; a global cubic stability estimate with a matching obstruction; finite noiseless decoding by two-circle intersection; matching deterministic and Gaussian noise exponents; and a physical local-window realization of the critical case. The last item ensures that the non-Lipschitz injective boundary is present in a concrete erased WDD experiment, rather than only in an abstract matrix example.

WDD lifting, rank-one diagonal identities, and phase propagation along complete correlations are established tools. Forstner, Krahmer, Melnyk, and Sissouno [2] construct lost-subspace completion equations in the one-missing-coefficient setting. We examined their 21-page arXiv version; the 26-page journal version was not obtained. Bartusel [3] describes support-based connectivity and zero-tolerant STFT uniqueness. His subsequent uncertainty-principle paper [4] obtains sufficient conditions from cross-shaped ambiguity supports. These results do not supply the classification of arbitrary linear measurements on $P_g$ or its critical exponent.

Two recent public research packages also require distinction. Yin [5] gives finite algebraic tests for arbitrary WDD masks, including uniform and generic notions. PureOne's VESPER--QUORUM manuscript [6] treats even-dimensional half-translation masks through an arithmetic and positive-semidefinite analysis. We do not claim the first general algebraic decision principle or the first use of angles between kernels and difference sets. The contribution here is the explicit geometry of the calibrated cycle, the resulting closed-form conditions and optimal constants, and the injective cubic boundary. These public packages are cited as prior research artifacts, without implying independent certification of all their claims.

For a published technical comparison, Bendory, Eldar, and Boumal [7] develop STFT spectral initialization and nonconvex recovery under their stated conditions. Their Theorem 10 controls spectral initialization for an admissible window and unit shift, while Theorem 11 proves local gradient convergence under a real constant-modulus signal model and a specified initialization neighborhood. Our exact information and stability boundary concerns a different, erased and calibrated problem; it is not an improvement of those algorithmic guarantees. General finite-frame phase retrieval has its own injectivity-to-stability results [8]. Recent operator-measurement work [9] also distinguishes signed quadratic observations from their unsigned variants; its Example 4.8 already gives finite-dimensional injectivity without Lipschitz stability. We claim the complete cycle classification and the sharp cubic boundary, not the first occurrence of injective non-Lipschitz recovery. Restricting to a nonlinear calibrated fiber and erasing correlation information changes the set of admissible differences.

All mathematical assertions in this part are proved below. The comparisons are limited to the cited sources and versions; no global priority claim is made.

## I.2. Complete identification theorem

All norms without a subscript are Euclidean. The Hermitian adjoint is denoted by $A^*$. Rank and nullity refer to complex linear algebra. We assume $g\ge2$ and allow any number $m\ge0$ of observation coordinates.

For a nonzero $z\in\mathbb C^g$, relabel its coordinates so that

$$
a=|z_0|=\max_j|z_j|,\qquad
b_j=|z_j|\ (j>0),\qquad b=\sum_{j>0}b_j,
\qquad B=\|z\|. \tag{I.2.1}
$$

**Theorem I.2.1 (complete classification).** Let $A:\mathbb C^g\to\mathbb C^m$ be complex linear. Its restriction to $P_g$ is injective if and only if either

1. $\ker A=\{0\}$; or
2. $\ker A=\mathbb Cz$ for some nonzero $z$, and either $a>b$, or $a=b$ with at least three nonzero coordinates of $z$.

In the first case and in the strict-dominance case $a>b$, the inverse is globally Lipschitz on $A(P_g)$. In the equality case with at least three nonzero coordinates, the inverse is globally $1/3$-Hölder, and no exponent greater than $1/3$ is possible. A kernel of dimension at least two, a line with $a < b$, or a line with exactly two equal nonzero moduli always gives an actual pair of distinct points with identical measurements.

**Corollary I.2.2 (minimum complex measurement rank).** Uniform identification on $P_g$ requires $\operatorname{rank}A\ge g-1$. The bound is attained: retaining any $g-1$ coordinates determines the last one by the product constraint. This is a statement about complex linear measurements of $P_g$, not about arbitrary nonlinear encoders or arbitrary real linear maps.

The proofs of the identification assertions follow in Section I.3. Sections I.4 and I.5 prove all the stated stability assertions. For $g=1$, the set is the singleton $\{1\}$ and every observation map is trivially injective; the nontrivial secant and design statements below are not asserted in that case.

## I.3. Unit-circle chords and null spaces

### I.3.1. Exact chord-direction criterion

**Lemma I.3.1 (chord criterion).** A nonzero complex multiple of $z\ne0$ is a chord $p-q$ of $P_g$ if and only if there are

$$
0 < r\le2/a,\qquad \epsilon_j\in\{-1,1\}\quad(z_j\ne0)
$$

such that

$$
\sum_{j:z_j\ne0}\epsilon_j\arcsin(r|z_j|/2)\in\pi\mathbb Z.
\tag{I.3.1}
$$

*Proof.* Suppose $p-q=\lambda z$ and put $r=|\lambda|$. A chord of the unit circle of length $r|z_j|$ subtends a principal half-angle $\alpha_j=\arcsin(r|z_j|/2)$. Its two possible orientations give
$p_j/q_j=\exp(-2i\epsilon_j\alpha_j)$. At a diameter the two signs give the same ratio. Coordinates with $z_j=0$ have $p_j=q_j$. Multiplying the ratios proves necessity.

Conversely, let $t_j=r|z_j|/2$ and $\xi_j=z_j/|z_j|$ on the nonzero coordinates. Define

$$
\widetilde p_j=\xi_j(t_j+i\epsilon_j\sqrt{1-t_j^2}),\qquad
\widetilde q_j=\xi_j(-t_j+i\epsilon_j\sqrt{1-t_j^2}). \tag{I.3.2}
$$

At zero coordinates set both entries to $1$. The two vectors have unit coordinate moduli and difference $rz$. Equation (I.3.1) makes their products equal. Choose a unit scalar $\eta$ whose $g$-th power is the inverse of this common product. Then $p=\eta\widetilde p$ and $q=\eta\widetilde q$ belong to $P_g$ and have nonzero difference $\eta rz$. This also handles every zero coordinate of $z$. $\square$

**Lemma I.3.2 (exact complex secant directions).** A nonzero complex multiple of $z$ is a chord of $P_g$ precisely when $a < b$, or when $z$ has exactly two nonzero coordinates of equal modulus.

*Proof.* The function $f(t)=\arcsin t$ on $[0,1]$ obeys

$$
\sum_j f(t_j)\le f\left(\sum_jt_j\right)
\quad\text{if }t_j\ge0,\ \sum_jt_j\le1, \tag{I.3.3}
$$

with strict inequality if at least two summands are positive. To see this, compare the integrals of the increasing derivative $f'(t)=(1-t^2)^{-1/2}$ on consecutive intervals; endpoints follow by continuity.

If $a>b$, (I.3.3) gives
$\alpha_0>\sum_{j>0}\alpha_j$ and
$\alpha_0+\sum_{j>0}\alpha_j < \pi$ for every admissible $r>0$. No signed sum in (I.3.1) can be zero or a nonzero multiple of $\pi$. The same strict inequalities hold when $a=b$ and at least two minor moduli are positive, by the strict part of (I.3.3). If exactly one minor modulus is positive and equals $a$, opposite signs make (I.3.1) zero.

It remains to consider $a < b$. Define

$$
F(r)=f(ra/2)-\sum_{j>0}f(rb_j/2),\qquad
G(r)=f(ra/2)+\sum_{j>0}f(rb_j/2). \tag{I.3.4}
$$

Since $F'(0)=(a-b)/2 < 0$, $F$ is negative at sufficiently small positive $r$. Put $S=\sum_{j>0}f(b_j/a)$. If $S\le\pi/2$, then $F(2/a)\ge0$, so $F$ has a positive zero. If $S>\pi/2$, then $G(0)=0$ and $G(2/a)>\pi$, so $G$ takes the value $\pi$. Either case gives (I.3.1). $\square$

### I.3.2. More than one complex null direction

**Lemma I.3.3 (higher-nullity obstruction).** Every complex subspace $K\subseteq\mathbb C^g$ of dimension at least two contains a nonzero chord of $P_g$.

*Proof.* If every nonzero vector of $K$ had a unique coordinate of largest modulus, that coordinate's index would be locally constant on the unit sphere of $K$. This sphere is connected, so the index would be fixed. The corresponding coordinate functional has a nonzero kernel on a complex space of dimension at least two, a contradiction. Thus some nonzero $z\in K$ has two tied largest moduli. If its support has two entries, Lemma I.3.2 applies by equality. If it has at least three entries, its largest modulus is strictly less than the sum of the remaining ones, and the same lemma applies. The chord is a complex multiple of $z$ and hence lies in $K$. $\square$

The injectivity part of Theorem I.2.1 now follows from Lemmas 3.2 and 3.3. Full column rank is immediate, and the one-dimensional-kernel alternatives are exhaustive. The coordinate-deletion construction proves the attainment assertion of Corollary I.2.2.

## I.4. Exact stability geometry and optimal design

### I.4.1. The closed complex secant cone

Define

$$
\mathcal C_g=\{v\in\mathbb C^g:2\|v\|_\infty\le\|v\|_1\}.
\tag{I.4.1}
$$

**Proposition I.4.1 (closed complex secant cone).** The closure of
$\{\lambda(p-q):\lambda\in\mathbb C,\ p,q\in P_g\}$ is exactly $\mathcal C_g$.

The complex-scaling qualification is essential. For example, when $g=2$, a raw chord has the form $(d,\overline d)$; the raw normalized chord set is not all unit vectors with equal coordinate moduli.

*Proof.* For any chord $d=p-q$ and any index $j$, the product constraint and repeated triangle inequality imply

$$
|d_j|=\left|1-\prod_{k\ne j}(p_k/q_k)\right|
\le\sum_{k\ne j}|p_k-q_k|. \tag{I.4.2}
$$

Thus every complex multiple of a chord lies in $\mathcal C_g$, which is closed. Conversely, Lemma I.3.2 supplies all strict polygon directions and all two-coordinate equality directions. A boundary vector with at least three nonzero entries can be approximated by strict polygon vectors: slightly decrease its unique largest modulus while keeping its phase. Each approximant is a complex multiple of a chord. The zero vector is immediate. $\square$

Define the sharp lower Lipschitz coefficient

$$
\kappa(A)=\inf_{p\ne q\in P_g}\frac{\|A(p-q)\|}{\|p-q\|}.
\tag{I.4.3}
$$

**Corollary I.4.2 (exact variational coefficient).** For every complex linear $A$,

$$
\kappa(A)=\min_{v\in\mathcal C_g,\ \|v\|=1}\|Av\|. \tag{I.4.4}
$$

*Proof.* The quotient is unchanged by multiplication of its argument by a nonzero complex scalar. Proposition I.4.1 and continuity therefore identify the infimum with the minimum over the compact unit section of the cone. $\square$

It follows that the inverse is Lipschitz exactly for full column rank or a one-dimensional strictly dominant kernel. At an injective equality line, the unit null direction lies in the closed complex cone, so $\kappa(A)=0$. No injectivity claim is lost by taking this closure: some boundary directions are only limiting directions.

### I.4.2. Sharp normalized coefficient

**Theorem I.4.3 (sharp coefficient and optimal design).** Suppose $A\in\mathbb C^{(g-1)\times g}$ has orthonormal rows, $AA^*=I_{g-1}$, and $\ker A=\mathbb Cz$. Then

$$
\boxed{\kappa(A)=\frac{(a-b)_+}{\sqrt g\,\|z\|}.} \tag{I.4.5}
$$

Consequently, among all such measurement matrices the largest possible coefficient is $1/\sqrt g$. It is attained exactly when the null space is a coordinate line. Equivalent rotations of the measurement rows do not change this condition.

*Proof.* Since $A^*A$ is the orthogonal projection onto $z^\perp$,

$$
\|Av\|^2=\|v\|^2-|\langle v,z/B\rangle|^2. \tag{I.4.6}
$$

If $a\le b$, the null direction belongs to $\mathcal C_g$ and (I.4.4) gives zero. Suppose $\delta=a-b>0$. In maximizing the absolute inner product over the unit cone, coordinate phases can be aligned with those of $z$. It remains to optimize nonnegative magnitudes relative to
$w=(a,b_1,\ldots,b_{g-1})$.

Let $n=(1,-1,\ldots,-1)$ and

$$
r=w-\frac{\delta}{g}n. \tag{I.4.7}
$$

All entries of $r$ are nonnegative, and $r_0=\sum_{j>0}r_j$, so all polygon inequalities hold. For every nonnegative polygon vector $v$, $n\cdot v\le0$. Hence
$w\cdot v=r\cdot v+(\delta/g)n\cdot v\le\|r\|\|v\|$,
with equality at $v=r/\|r\|$. Also
$\|r\|^2=B^2-\delta^2/g$. Combining this with (I.4.6) proves (I.4.5). Finally,
$(a-b)/B\le a/B\le1$, and equality requires every minor modulus to vanish. Such coordinate kernels are realized by deleting one coordinate. $\square$

The coefficient is an infimum over pairs and need not be attained by a finite nonzero chord. The normalization $AA^*=I$ cannot be omitted. For general $A$ of rank $g-1$, its smallest nonzero singular value $\sigma$ gives

$$
\|Av\|\ge\sigma\operatorname{dist}(v,\mathbb Cz), \tag{I.4.8}
$$

which is sufficient for the stability results below. Arbitrary rescaling of observations changes their noise units and their Lipschitz constants.

The optimum in Theorem I.4.3 ranges over all matrices with orthonormal rows. It is not an optimal-mask theorem for a fixed physical window or a constrained Fourier acquisition scheme.

## I.5. The injective cubic boundary

### I.5.1. A global chord-defect inequality

**Lemma I.5.1 (cubic chord defect).** For any $p,q\in P_g$, write $d=p-q$. For any distinct indices $i,j\ne0$,

$$
\sum_{k>0}|d_k|-|d_0|
\ge\frac{|d_i||d_j|(|d_i|+|d_j|)}8. \tag{I.5.1}
$$

*Proof.* For unit complex $\alpha,\beta$, put $u=|\alpha-1|$ and $v=|\beta-1|$. Principal half-angles and the sine addition formula give

$$
|\alpha\beta-1|
\le u\sqrt{1-v^2/4}+v\sqrt{1-u^2/4}
\le u+v-uv(u+v)/8, \tag{I.5.2}
$$

where the second inequality uses $\sqrt{1-x}\le1-x/2$ on $[0,1]$. Apply (I.5.2) to $\alpha=p_i/q_i$, $\beta=p_j/q_j$, and use the triangle inequality on all other factors in (I.4.2) for $j=0$. No small-angle restriction is used. $\square$

**Theorem I.5.2 (explicit global critical estimate).** Suppose $\ker A=\mathbb Cz$, $a=b$, and at least three coordinates of $z$ are nonzero. Choose distinct $i,j>0$ with $b_i,b_j>0$, and put

$$
h=\min(b_i,b_j),\quad
K=\frac{b_i b_j(b_i+b_j)}{64\sqrt g},\quad
C=\max\left\{\frac{4B^3}{K}+16g,\ 4g(2B/h+1)\right\}. \tag{I.5.3}
$$

If $\sigma>0$ is the smallest nonzero singular value of $A$, then for all $p,q\in P_g$,

$$
\boxed{\|p-q\|\le(C/\sigma)^{1/3}\|Ap-Aq\|^{1/3}.} \tag{I.5.4}
$$

*Proof.* Decompose $d=p-q=\lambda z+e$ orthogonally, and write $r=|\lambda|$, $E=\|e\|$, $D=\|d\|$. The equality $a=b$ implies

$$
\sum_{k>0}|d_k|-|d_0|\le\|e\|_1\le\sqrt g E. \tag{I.5.5}
$$

If $E\le rh/2$, then $|d_i|\ge rb_i/2$ and $|d_j|\ge rb_j/2$. Lemma I.5.1 gives $E\ge Kr^3$. Since $D\le Br+E$, $(x+y)^3\le4(x^3+y^3)$ for nonnegative $x,y$, and $E\le D\le2\sqrt g$,

$$
D^3\le4B^3r^3+4E^3\le(4B^3/K+16g)E. \tag{I.5.6}
$$

If $E>rh/2$, then $D\le(2B/h+1)E$, whence
$D^3\le4gD\le4g(2B/h+1)E$.
Both cases yield $D^3\le CE$. Applying (I.4.8) gives (I.5.4). $\square$

The displayed constant is explicit and invariant under rescaling $z$, but is not asserted optimal. Its deterioration when one of the last two minor coordinates vanishes is consistent with the two-coordinate ambiguity boundary.

### I.5.2. Optimality of the exponent

**Theorem I.5.3 (exact cubic obstruction).** Under the hypotheses of Theorem I.5.2, there are curves $p^\pm(t)\in P_g$ for which

$$
\|p^+(t)-p^-(t)\|=\Theta(|t|),\qquad
\|Ap^+(t)-Ap^-(t)\|=\Theta(|t|^3)\quad(t\to0). \tag{I.5.7}
$$

Thus no global inverse Hölder exponent greater than $1/3$ is valid.

*Proof.* Set $c_0=a$ and $c_j=-b_j$ for $j>0$, so $\sum_jc_j=0$. On nonzero coordinates choose preliminary phases $p_j^0=z_j/(ic_j)$, and choose any unit phase on the zero coordinates. Multiply by a common unit scalar $\eta$ to obtain $p^*\in P_g$. Then $ip_j^*c_j=\eta z_j$ for every coordinate. Define

$$
p_j^\pm(t)=p_j^*e^{\pm ic_jt}. \tag{I.5.8}
$$

Both products are one. Taylor expansion gives

$$
d(t):=p^+(t)-p^-(t)
=2\eta tz-\frac{it^3}{3}p^*\!\circ c^3+O(t^5). \tag{I.5.9}
$$

Therefore the input norm is $2B|t|+O(|t|^3)$, and
$Ad(t)=-(it^3/3)A(p^*\circ c^3)+O(t^5)$.
The cubic coefficient is nonzero: otherwise $p^*\circ c^3$ would be proportional to $z$, forcing $c_j^2$ to be equal on all nonzero coordinates. But each positive minor modulus is strictly less than $a$ when there are at least two of them. This proves (I.5.7). If an exponent $\alpha>1/3$ held, (I.5.7) would imply a positive multiple of $|t|$ is at most a fixed multiple of $|t|^{3\alpha}$, which is impossible near zero. $\square$

Together, Sections I.3--I.5 prove Theorem I.2.1 in full.

## I.6. Exact decoding and optimal noise exponents

### I.6.1. Finite decoding with exact data

**Proposition I.6.1 (two-circle decoder).** In either injective one-dimensional-kernel case, exact feasible observations can be decoded by a linear solve followed by at most two circle-intersection candidates and $O(g)$ scalar constraint checks.

*Proof.* Precompute a pseudoinverse of $A$ and a null vector $z$. For feasible $y$, set $p^0=A^\dagger y$; every solution of $Ap=y$ is $p^0+\lambda z$. For $z_j\ne0$, its unit-modulus constraint is the circle

$$
|\lambda+p_j^0/z_j|=1/|z_j|. \tag{I.6.1}
$$

At zero coordinates one simply checks $|p_j^0|=1$. If $z$ has one nonzero entry, the other coordinates are fixed and the product constraint fixes the missing coordinate. Otherwise, in each injective case two nonzero moduli are unequal: use the largest and a strictly smaller one. Their circles have different radii. Feasibility excludes coincident centers, since concentric circles with different radii do not intersect. Subtracting the two squared circle equations gives a line, which meets one circle in at most two points. Test these points against every coordinate constraint and the product condition. Theorem I.2.1 guarantees exactly one surviving candidate. $\square$

The count excludes matrix preprocessing and the multiplication $A^\dagger y$. It is an exact-arithmetic statement. Tests of exact equality are not a numerically robust noisy algorithm. The error guarantees below apply to minimum-residual decoders; no polynomial-time global noisy-optimization claim is made.

### I.6.2. Deterministic noise

Let a decoder take values in $\mathbb C^g$ and define

$$
R_A(\varepsilon)=\inf_\Delta\ \sup_{p\in P_g,\ \|e\|\le\varepsilon}
\|\Delta(Ap+e)-p\|. \tag{I.6.2}
$$

**Theorem I.6.2 (deterministic minimax orders).** For fixed $g\ge2$ and fixed $A$, as $\varepsilon\downarrow0$:

- in the Lipschitz cases of Theorem I.2.1, $R_A(\varepsilon)=\Theta(\varepsilon)$;
- in the critical injective case, $R_A(\varepsilon)=\Theta(\varepsilon^{1/3})$;
- in every noninjective case, $R_A(0)>0$.

*Proof.* Compactness of $P_g$ gives a minimum-residual point $\widehat p$ for every observation. If the true noise is at most $\varepsilon$, then
$\|A\widehat p-Ap\|\le2\varepsilon$. The Lipschitz bound or (I.5.4) proves the corresponding upper order.

For the critical lower bound use the two curves of Theorem I.5.3 and select $t$ proportional to $\varepsilon^{1/3}$ so that their output separation is at most $2\varepsilon$. The midpoint of those outputs is compatible with both parameters. Any decoder makes an error at least half their input separation on one of them. For the Lipschitz cases use any nonconstant smooth curve in $P_g$, for example $(e^{it},e^{-it},1,\ldots,1)$, and $t$ proportional to $\varepsilon$; its input separation is linear and its output separation is at most a fixed multiple of $|t|$. A genuine collision gives the same midpoint argument at zero noise. $\square$

All constants may depend on the fixed matrix and dimension. The theorem does not assert uniformity while a strictly dominant kernel approaches the critical or ambiguous boundary.

### I.6.3. Gaussian observations

Identify $\mathbb C^m$ with $\mathbb R^{2m}$. Observe

$$
Y_N=Ap+N^{-1/2}Z,\qquad Z\sim\mathcal N(0,I_{2m}), \tag{I.6.3}
$$

with $A$ known, $g,m$ fixed, and $p\in P_g$. Thus each real noise coordinate has variance $1/N$. This is the distribution of an average of $N$ independent observations with unit real-coordinate noise variance. It is not a Poisson photon-count model.

**Theorem I.6.3 (Gaussian squared-error orders).** Let
$\mathcal R_A(N)=\inf_{\widehat p}\sup_{p\in P_g}\mathbb E_p\|\widehat p(Y_N)-p\|^2$,
where measurable randomized estimators are allowed. In the Lipschitz cases,
$\mathcal R_A(N)=\Theta(N^{-1})$; in the critical injective case,
$\mathcal R_A(N)=\Theta(N^{-1/3})$; and in the noninjective cases the risk is bounded below by a positive constant for every $N$.

*Proof.* To avoid any implicit selection assumption, fix a countable dense subset $\{r_k\}$ of $P_g$. The infimum of the continuous residuals $\|Ar_k-y\|$ is measurable in $y$. Choose the first $k$ whose residual is within $N^{-1}$ of that infimum. This is a measurable estimator and satisfies

$$
\|A\widehat p-Ap\|\le2N^{-1/2}\|Z\|+N^{-1}. \tag{I.6.4}
$$

The squared Lipschitz bound gives $O(N^{-1})$. The squared critical bound gives $O(N^{-1/3})$, using the finite Gaussian moment $\mathbb E\|Z\|^{2/3}$ and $(s+t)^{2/3}\le s^{2/3}+t^{2/3}$.

For completeness, two Gaussian laws with common covariance $N^{-1}I$ and mean separation $v$ have total variation
$2\Phi(\sqrt N\|v\|/2)-1\le\sqrt N\|v\|/\sqrt{2\pi}$.
This follows by rotation onto the direction of $v$, integrating on the separating half-space, and bounding the standard Gaussian density by $1/\sqrt{2\pi}$.
If two parameters are separated by $D$ and their observation laws have total variation at most $1/2$, nearest-parameter testing of any estimator shows that its maximum squared risk is at least $D^2/16$: a wrong decision implies error at least $D/2$, and the sum of the two testing error probabilities is at least one minus total variation. This argument also applies to randomized estimators.

In the critical case take $t=cN^{-1/6}$ in Theorem I.5.3, with a sufficiently small fixed $c>0$. The mean separation is $O(N^{-1/2})$ and $D^2$ has order $N^{-1/3}$. In the Lipschitz cases take a nonconstant smooth curve with $t=cN^{-1/2}$. A noninjective pair has identical Gaussian laws at every $N$. These give the three lower bounds. $\square$

These orders hold as $N\to\infty$ for the supremum risk over the fixed phase fiber, with constants allowed to depend on the fixed matrix and dimensions. The critical lower bound compares two nearby points on opposite sides of a singular direction; it is not a claim about the pointwise risk at the central parameter.

## I.7. Transfer to calibrated WDD with arbitrary retained frequencies

### I.7.1. Measurement conventions

All signal indices lie in $\mathbb Z_n$, and $\omega_n=e^{2\pi i/n}$. We use the unnormalized DFT
$\widehat v(\ell)=\sum_jv_j\omega_n^{-\ell j}$.
For a known window $w$, the physical STFT intensities are

$$
I_x(r,k)=\left|\sum_jx_j\overline{w_{j-r}}\omega_n^{-kj}\right|^2.
\tag{I.7.1}
$$

Set $D_t^x(j)=x_j\overline{x_{j+t}}$ and $G_t(\ell)=\widehat{D_t^w}(\ell)$.

**Lemma I.7.1 (WDD identity and conjugate consistency).** With these conventions,

$$
H_x(t,\ell):=\frac1n\sum_{r,k}I_x(r,k)\omega_n^{-kt-\ell r}
=\widehat{D_t^x}(\ell)\overline{G_t(\ell)}, \tag{I.7.2}
$$

and

$$
\widehat{D_{-t}^x}(\ell)=\omega_n^{-\ell t}
\overline{\widehat{D_t^x}(-\ell)},\qquad
H_x(-t,-\ell)=\overline{H_x(t,\ell)}. \tag{I.7.3}
$$

*Proof.* Expand the squared modulus in (I.7.1). The sum over $k$ in (I.7.2) forces the second signal index to be $j+t$. In the remaining sum over $r$, substitute $v=j-r$ to obtain the two factors in (I.7.2). For (I.7.3), use
$D_{-t}^x(j)=\overline{D_t^x(j-t)}$ and change the DFT index. The second equality also follows directly from reality of the intensity array. $\square$

At every nonzero $G_t(\ell)$ the corresponding signal coefficient is available by division. A retained coefficient mask may intentionally discard other available coefficients. Such an erasure is distinct from an intrinsic zero of the window ambiguity function.

### I.7.2. The calibrated fiber

**Proposition I.7.2 (component and cycle reduction).** Suppose $x_j\ne0$ for all $j$, and its magnitudes and complete $D_s^x$ are known exactly. Put $g=\gcd(n,s)$, with $\gcd(n,0)=n$, and choose a compatible nonvanishing representative $b$. Every signal in this calibrated fiber has the form

$$
x_j=b_j u_c,\qquad c=j\bmod g,\qquad u\in\mathbb T^g. \tag{I.7.4}
$$

For a lag $t$ with $\gcd(t,g)=1$, the edge phases
$p_c=u_c\overline{u_{c+t}}$ give a bijection between component phases modulo their common phase and $P_g$. For any retained frequency set $\mathcal K$,

$$
\widehat{D_t^x}(k)=\sum_cA_{k,c}p_c,\qquad
A_{k,c}=\sum_{j\equiv c\pmod g}b_j\overline{b_{j+t}}\omega_n^{-kj},
\quad k\in\mathcal K. \tag{I.7.5}
$$

*Proof.* Equality of magnitudes makes $x_j/b_j$ a unit scalar. Equality of $D_s$ forces these ratios to agree along every $s$-step cycle, which is exactly one residue class modulo $g$. Conversely, constant phase on each such class preserves both side data. The product of the edge phases telescopes to one. Given $p\in P_g$, set $u_0=1$ and propagate
$u_{c+t}=u_c\overline{p_c}$ along the single $t$-cycle. The product condition closes it and proves uniqueness modulo common phase. Substitution in $D_t$ gives (I.7.5). $\square$

This reduction uses no periodicity assumption on $b$ and permits any retained frequencies. The information being classified is the chosen calibrated fiber and connecting-lag observations. Additional independently informative lags can change the classification.

### I.7.3. Transfer of stability in the object metric

For $u,v\in\mathbb T^g$, let
$\delta(u,v)=\min_{|\eta|=1}\|u-\eta v\|$ and $E(u)_c=u_c\overline{u_{c+t}}$.

**Proposition I.7.3 (cycle metric comparison).** For $g\ge2$ and $\gcd(t,g)=1$,

$$
\sqrt2\sin(\pi/g)\,\delta(u,v)
\le\|E(u)-E(v)\|\le2\delta(u,v). \tag{I.7.6}
$$

The lower coefficient is sharp. If $B_c^2=\sum_{j\equiv c}|b_j|^2$, $B_{\min}=\min_cB_c$, and $B_{\max}=\max_cB_c$, then the corresponding objects satisfy

$$
\frac{B_{\min}}2\|p-q\|
\le d_x(x,y):=\min_{|\eta|=1}\|x-\eta y\|
\le\frac{B_{\max}}{\sqrt2\sin(\pi/g)}\|p-q\|. \tag{I.7.7}
$$

*Proof.* Put $w_c=u_c\overline{v_c}$. The squared edge difference is
$\sum_c|w_c-w_{c+t}|^2$. Substituting the orthogonal Fourier characters $e^{2\pi ikc/g}$ gives eigenvalues $4\sin^2(\pi kt/g)$. Since $\gcd(t,g)=1$, these are a permutation of $4\sin^2(\pi k/g)$; for $g\ge2$ the smallest positive eigenvalue is therefore $4\sin^2(\pi/g)$. Writing $S=\sum_cw_c$, we obtain

$$
\sum_c|w_c-w_{c+t}|^2\ge4\sin^2(\pi/g)(g-|S|^2/g),\qquad
\delta(u,v)^2=2g-2|S|. \tag{I.7.8}
$$

Since $g-|S|^2/g\ge\delta(u,v)^2/2$, the lower bound follows. A first Fourier character in the order of the $t$-cycle has $S=0$ and attains it. The upper bound follows by bounding each edge difference by the sum of its two endpoint differences and summing their squares. Finally the weighted component metric lies between $B_{\min}\delta$ and $B_{\max}\delta$, proving (I.7.7). $\square$

Theorems I.2.1, I.5.2, I.5.3, and I.6.2 therefore transfer to object recovery modulo global phase on this entire fixed fiber, with constants depending on its component energies. The Gaussian orders transfer when Gaussian noise is imposed on the specified complex observations in (I.7.5). Exact magnitudes, exact reference diagonal, and a known window remain assumptions. The results of this part do not give a minimax theorem with noisy reference channels. Part III treats a joint noisy-calibration experiment under additional explicit hypotheses; an unknown window remains outside the present scope.

## I.8. A local-window experiment realizing all three regimes

### I.8.1. The window and the calibrated family

Take $n=9$ and the single fixed local window

$$
w=(1,2,4,8,0,0,0,0,0). \tag{I.8.1}
$$

Its support length is $4 < 9/2$. At $z=\omega_9^{-\ell}$ its nonnegative-lag factors are

$$
\begin{aligned}
G_0(\ell)&=1+4z+16z^2+64z^3,& |G_0|&\ge43,\\
G_1(\ell)&=2+8z+32z^2,& |G_1|&\ge22,\\
G_2(\ell)&=4+16z,& |G_2|&\ge12,\\
G_3(\ell)&=8.&
\end{aligned} \tag{I.8.2}
$$

These bounds follow from the reverse triangle inequality. Negative lags follow from (I.7.3), and the remaining lags have no window overlap. Every coefficient used below is consequently available by exact WDD division.

For a parameter $a>0$, let

$$
r=(a^{-1/2},a^{-1/2},a^{1/2}),\qquad
b_j=r_{j\bmod3},\qquad x_j=b_j u_{j\bmod3}. \tag{I.8.3}
$$

The known magnitudes and $D_3^x(j)=r_{j\bmod3}^2$ define exactly this three-component fiber. Put $\eta=e^{2\pi i/3}$. On lag one, $D_1^x$ is periodic with period three and equals
$(p_0/a,p_1,p_2)$ on one period. Its only possibly nonzero Fourier coefficients are at frequencies $0,3,6$.

**Proposition I.8.1 (one design, three regimes).** Retaining frequencies $0$ and $6$ on lag one gives

$$
y=\frac13\begin{pmatrix}\widehat D_1^x(0)\\\widehat D_1^x(6)\end{pmatrix}
=A_a p,\qquad
A_a=\begin{pmatrix}1/a&1&1\\1/a&\eta&\eta^2\end{pmatrix},\qquad
\ker A_a=\mathbb C(a,\eta,\eta^2). \tag{I.8.4}
$$

For this same window and same coefficient-erasure design, recovery on the calibrated fiber is Lipschitz when $a>2$, injective with sharp inverse exponent $1/3$ when $a=2$, and noninjective when $0 < a < 2$.

*Proof.* Summing the three identical periods gives (I.8.4). Its two rows are independent and annihilate the displayed vector. If $a>2$ its largest modulus dominates the other two. At $a=2$ it is in the injective equality case. If $0 < a < 2$, every largest modulus is strictly less than the sum of the other two. Apply Theorem I.2.1 and Proposition I.7.3. $\square$

This design can be expressed as a mask that retains **all** available coefficients at lags $0,\pm1,\pm2,\pm3$, except the four entries

$$
(t,\ell)=(1,3),(8,6),(2,6),(7,3). \tag{I.8.5}
$$

They form conjugate pairs under $(t,\ell)\mapsto(-t,-\ell)$. On the fiber (I.8.3), $D_2=D_{-1}$ and all diagonals are three-periodic. Thus the additionally retained lag-two coefficients are conjugate and shifted copies of the retained lag-one information, and the lag-zero and lag-three data do not depend on $u$. The full retained array therefore contains exactly the same variable information as (I.8.4), together with fixed and redundant coordinates. The mask is fixed for all $a$.

### I.8.2. Explicit ambiguous and critical pairs

**Proposition I.8.2 (explicit pairs).** For $0 < a < 2$, choose $t=\arccos(-a/2)$ and set

$$
P=(e^{-2it},\eta e^{it},\eta^2e^{it}),\qquad
Q=(e^{2it},\eta e^{-it},\eta^2e^{-it}). \tag{I.8.6}
$$

Then $P,Q\in P_3$, $P\ne Q$, and
$P-Q=2i\sin t\,(a,\eta,\eta^2)$, so $A_aP=A_aQ$.
Corresponding component phases in the gauge $u_0=v_0=1$ are

$$
u=(1,e^{2it},\eta^2e^{it}),\qquad
v=(1,e^{-2it},\eta^2e^{-it}). \tag{I.8.7}
$$

At $a=2$, instead put $t=\pi-h$ with $0 < h < \pi/2$ in the same formulas. Then

$$
\begin{aligned}
\|A_2(P-Q)\|&=2\sqrt2\sin h(1-\cos h),\\
\|P-Q\|&=2\sin h\sqrt{4\cos^2h+2},\\
d_x(x(h),y(h))&=2\sqrt3\sin h.
\end{aligned} \tag{I.8.8}
$$

*Proof.* The coordinate moduli and products in (I.8.6) are immediate. Use
$e^{-2it}-e^{2it}=-4i\sin t\cos t$ and $\cos t=-a/2$ for the ambiguous pair. The recursion in Proposition I.7.2 gives (I.8.7). For the critical pair, $\sin t=\sin h$ and $\cos t=-\cos h$ yield the first two identities in (I.8.8) by direct substitution in (I.8.4). Each physical signal has squared norm $9$, and the magnitude of their inner product is $3(2+\cos2h)$. The quotient distance squared is therefore $18-6(2+\cos2h)=12\sin^2h$. $\square$

The first and third identities give a concrete cubic observation separation and linear object separation. They verify sharpness directly in the physical signal metric. Restoring the discarded lag-one frequency $3$ supplies all three active Fourier rows, an invertible transform of $p$. Thus the full, unmasked experiment distinguishes the displayed ambiguous pairs and removes the critical loss; our claim is about the specified erased observations.

The map $I\mapsto H$ in (I.7.2) is unitary for the Frobenius norm: it is a two-dimensional unnormalized DFT divided by $n$. For the two observations in (I.8.4), (I.8.2) consequently gives

$$
\|\delta y\|\le\|\delta I\|_F/66. \tag{I.8.9}
$$

This is a bound for noise entering these informative coordinates while the calibrated side data remain exact. It does not extend Theorem I.6.3 to jointly noisy reference channels or photon counts. The separate observation model and proof in Part III address jointly noisy retained intensity-transform and calibration channels with additive Gaussian detector noise.

## I.9. Verification and scope of the cycle results

The accompanying reproducible calculations for the cycle model check the finite WDD transform identity, the exact erasure pattern, the explicit ambiguous pairs, the critical formulas, the cubic chord inequality on finite diagnostic samples, and convergence toward the sharp normalized coefficient. Symbolic or exact arithmetic is used where the expressions permit it; floating-point checks are diagnostic. None of these finite checks replaces the general proofs above.

Part I resolves an exact calibrated cycle-completion problem motivated by Questions 8.1--8.3 of [1]. Its $g-1$ bound counts complex linear observations of the reduced phase variables, not raw real detector pixels. Its Gaussian risk is in the fixed model (I.6.3), with dimension and matrix held fixed. Its exact decoder does not establish a globally efficient noisy optimization algorithm.

The following parts extend distinct aspects of this result. Part II analyzes two simultaneous design/noise limits. Part III proves joint noisy-calibration and one-coefficient repair laws for the explicitly stated complete-mask experiment. Part IV classifies a specified carrier graph model and includes coupled graph cycles. Part V gives finite physical-mask tests and cross-lag repair laws under a full-support critical primary-cycle assumption. Part VI treats complete global and tangent obstructions without assuming primary injectivity, under its stated full-support and finiteness conditions. These extensions do not amount to a classification of arbitrary complex linear maps on arbitrary graph phase varieties, arbitrary-mask WDD recovery, signals with zeros, non-coprime connecting lags, blind ptychography, or optimal masks under raw physical acquisition costs.


# Part II. Two transitions beyond fixed-design exponents

The fixed-design results of Part I leave open how their constants and inverse moduli behave when the design itself approaches a degeneracy. The next two theorems concern different limits. Section II.1 keeps all positive minor kernel moduli fixed and crosses the dominance boundary at the scale of a shrinking chord. Section II.2 lets those minor moduli disappear and resolves finite-length chords near a two-coordinate ambiguity. In both sections, orthonormal rows make the observation norm equal to the distance from the complex kernel.

## II.1. The sharp transition across the cubic phase-cycle boundary

When the null-vector dominance deficit is of order $r^2$, chords of length of order $r$ have a sharp rescaled measurement profile of order $r^3$. The profile gives the exact small-noise modulus at the critical point and the size of newly ambiguous chords immediately across the boundary.

### II.1.1. Setting and statement

Use the cycle set $P_g$, the chord criterion of Lemma I.3.1, and the cubic defect inequality of Lemma I.5.1.

Fix $g\ge3$, positive minor moduli $b_j$, $1\le j < g$, and put $b=\sum_{j>0}b_j$. For a fixed signed parameter $\nu\in\mathbb R$, let $A_r$ have orthonormal rows and one-dimensional complex kernel whose generator has moduli $w_r=(b+\nu r^2,b_1,\ldots,b_{g-1})$. Define
$$
 B=\|w_0\|,\qquad C=\frac{b^3-\sum_{j>0}b_j^3}{24}>0.
$$
For chord length $D$ let $m_r(D)$ be the smallest measurement gap over chords of that length, and let $\omega_r(\epsilon)$ be the largest chord length with measurement gap at most $\epsilon$.

**Theorem II.1 (signed cubic transition).** For $t>0$,
$$
 \lim_{r\downarrow0}\frac{m_r(rBt)}{r^3}
   =\frac{|\nu t+C t^3|}{\sqrt g}.
\tag{II.1.1}
$$
For $u>0$,
$$
 \lim_{r\downarrow0}\frac{\omega_r(r^3u)}{rB}=t_+,
 \qquad C t_+^3+\nu t_+=\sqrt g\,u,
\tag{II.1.2}
$$
where $t_+>0$ is the largest nonnegative solution. At the injective boundary $\nu=0$, any fixed critical design with those moduli obeys
$\omega_0(\epsilon)/\epsilon^{1/3}\to B(\sqrt g/C)^{1/3}$.
On the ambiguous side $\nu < 0$, $\omega_r(0)/(rB)\to\sqrt{-\nu/C}$.

### II.1.2. Proof of Theorem II.1

Write $n=(1,-1,\ldots,-1)$. For a chord of moduli $v$, the smallest possible projected distance to the complex kernel is $\operatorname{dist}(v,\mathbb Rw_r)$. This follows from the triangle inequality on the complex inner product, with equality when the coordinate phases align. For any realizable moduli, such alignment of its chord is possible up to an immaterial common phase by Lemma I.3.1. Specifically its signed sum of principal half-angles belongs to $\pi\mathbb Z$, and the lemma gives a chord in every complex direction with those moduli, with magnitude of the scalar multiplier equal to one. Orthonormal rows make projected distance equal to measurement norm.

For small positive $v/r$ approaching $t w_0$, the only signed angle equations are
$$
 G(v)=2\arcsin(v_0/2)-2\sum_{j>0}\arcsin(v_j/2)=0.
\tag{II.1.3}
$$
Indeed the angle sum is small, so the multiple of $\pi$ is zero. At leading order, the only signs balancing $w_0$ are $n$ and $-n$: once the largest index sign is fixed, all the positive minor moduli must have the opposite sign. The finitely many other sign sums stay nonzero after division by $r$, proving the assertion.

For an upper bound at length $D=rBt$, put $B_r=\|w_r\|$, $n_r=n-(n\cdot w_r)w_r/B_r^2$, and $v(\alpha)=\sqrt{D^2-\alpha^2}\,w_r/B_r+\alpha n_r/\|n_r\|$. Close to $\alpha=0$ it has length $D$, all components positive, and projected distance $|\alpha|$. The expansion $2\arcsin(x/2)=x+x^3/24+O(x^5)$ gives
$$
 G(v(0))=r^3(\nu t+C t^3)+o(r^3).
$$
Uniformly for $|\alpha|\le M r^3$ with $M$ fixed, the derivative of $G(v(\alpha))$ tends to $\sqrt g$, since $n_r\to n$. With sufficiently large $M$, the intermediate value and mean value theorems give a zero with $\alpha=-r^3(\nu t+C t^3)/\sqrt g+o(r^3)$. Equation (II.1.3) realizes the chord, proving the upper bound.

For the lower bound take any minimizing chord, which exists by compactness and the preceding construction. Replace its phases by the optimal alignment and put $v=\lambda w_r+e$, $e\perp w_r$. The upper bound gives $\|e\|=O(r^3)$, and its length $rBt$ implies $\lambda=rt+O(r^3)$. Equation (II.1.3) applies, and expansion now gives
$$
 n\cdot e=-r^3(\nu t+C t^3)+o(r^3).
$$
Since $e\perp w_r$, Cauchy–Schwarz bounds its norm from below by $|n\cdot e|/\|n_r\|$. This proves (II.1.1). The estimates hold uniformly for $t$ in compact subintervals of $(0,\infty)$.

To pass from (II.1.1) to the largest chord, take any chord with projected distance at most $r^3u$ and again write its optimally aligned moduli as $\lambda w_r+e$. With $h=\min(b_1,b_2)>0$, either $\|e\|>\lambda h/2$ and $\lambda=O(r^3)$, or the chord-defect inequality of Lemma I.5.1 gives
$$
 \frac{b_1b_2(b_1+b_2)}{64}\lambda^3
 \le \sum_{j>0}v_j-v_0
 \le |\nu|r^2\lambda+\sqrt g\,\|e\|.
$$
Thus $\lambda=O(r)$ in either case, so all such chords have $D=O(r)$. A subsequential positive limit $t$ of $D/(rB)$ must satisfy $|\nu t+C t^3|\le\sqrt g\,u$, by (II.1.1) uniformly near $t$. Its largest solution is $t_+$ as in (II.1.2). For $u>0$, one can approach $t_+$ from below with strict inequality, using the increasing positive branch of the cubic. The constructed chords in the upper bound of (II.1.1) then provide the reverse limit. This proves (II.1.2). If $\nu < 0$ and $u=0$, the upper limit follows by the same reasoning. For the reverse, the continuous equation $G(\lambda w_r)=0$ at $\lambda=rt$ has opposite signs at any two fixed positive $t$ strictly bracketing $\sqrt{-\nu/C}$ and sufficiently close to it. This yields exact null chords with the required asymptotic length. $\square$

### II.1.3. Relation to the fixed-design theorem

Part I proves the fixed-design classification statements and exponents. The signed profile (II.1.1), the sharp critical coefficient, and the shrinking ambiguous diameter concern their joint limit. Balan–Zou supply general finite-frame Lipschitz analysis, and Forstner–Krahmer–Melnyk–Sissouno study lost-subspace inversion in ptychography. The scope here is orthonormal-row linear observations of the calibrated phase cycle with positive fixed minor moduli. See [8], [2], and [1].

## II.2. Finite-chord instability close to a two-coordinate ambiguity

Let $P_g=\{p\in\mathbb C^g:|p_j|=1,\prod_jp_j=1\}$, $g\ge3$. Fix $b>0$, $u_j\ge0$ for $2\le j < g$, $U=\sum_{j\ge2}u_j$, and $\nu\ge U$ with $\nu>0$. For $\eta>0$ let the orthonormal-row measurement $A_\eta$ have a one-dimensional kernel generated by a vector of moduli
$$
 w_\eta=(b+\nu\eta,b,\eta u_2,\ldots,\eta u_{g-1}).
$$
The limiting kernel has two equal nonzero coordinates and genuine ambiguities of order one. Let $m_\eta(D)$ be the smallest measurement gap for chords of length $D$, and $\omega_\eta(\epsilon)$ the largest length with measurement gap at most $\epsilon$. For $0 < x < 2$ put $k(x)=(1-x^2/4)^{-1/2}$ and define
$$
 J(x)=\frac{x}{b}\frac{\nu k(x)-U}{\sqrt{2k(x)^2+g-2}}.
$$

**Theorem II.2 (finite-chord transition and saturation).** For every $0 < D < 2\sqrt2$,
$$
 \eta^{-1}m_\eta(D)\longrightarrow J(D/\sqrt2).
\tag{II.2.1}
$$
The limit is uniform on compact subintervals. For any $v>0$, $\omega_\eta(\eta v)$ tends to $\sqrt2\,J^{-1}(v)$ if $v < J(2^-)=\sqrt2\,\nu/b$, and to $2\sqrt2$ otherwise.

**Proof.** For prescribed chord moduli, alignment of its coordinate phases to the kernel minimizes projected distance by the triangle inequality, and the aligned chord is realizable up to a common phase. The latter follows from the unit-circle chord criterion: some signed sum of the principal half-angles of the moduli is in $\pi\mathbb Z$. Those signs depend only on moduli. To construct endpoints, for chord length $v_j$ choose a chord midpoint perpendicular to its prescribed direction, of modulus $\sqrt{1-v_j^2/4}$ with the selected sign. The endpoints' product ratio is one exactly when the signed condition holds. A common phase then makes both products one.

At length $D=\sqrt2 x$, moduli within $O(\eta)$ of the kernel have the form $v=\lambda w_\eta+e$ with $e\perp w_\eta$, $\|e\|=O(\eta)$, and $\lambda=x/b+O(\eta)$. On compact $x$-subintervals of $(0,2)$, the two large coordinates must have opposite signs in the angle sum: their common nonzero half-angle lies strictly inside $(0,\pi/2)$ and the other angles tend to zero. Make the first sign positive. For any remaining signs $\epsilon_j\in\{\pm1\}$, expand twice the half-angle condition. It gives
$$
 0=\eta\lambda(\nu k(x)+\sum_{j\ge2}\epsilon_j u_j)
        + k(x)(e_0-e_1)+\sum_{j\ge2}\epsilon_j e_j+o(\eta).
$$
The first parenthesis is positive since $\nu\ge U$ and $k(x)>1$. All linear normals have the same norm $\sqrt{2k(x)^2+g-2}$; the smallest defect is with all signs negative. This gives the lower bound in (II.2.1) whenever the measurement gap is $O(\eta)$, while larger gaps require no consideration for the minimum.

For matching attainability choose the normal $n=(k(x),-k(x),-1,\ldots,-1)$, project it orthogonally to $w_\eta$, and perturb the normalized kernel along that direction while staying on the sphere of radius $D$. At zero perturbation the angle defect is $\eta(x/b)(\nu k(x)-U)+o(\eta)$; its derivative in the unit normal direction tends to $\|n\|$. It therefore vanishes at displacement $-\eta J(x)+o(\eta)$ by the intermediate and mean value theorems. At the negative displacement all small-coordinate moduli are nonnegative, since the corresponding projected normal entries are $-1+O(\eta)$. Both large coordinates remain strictly between zero and two. The resulting angle condition realizes the chord. This proves (II.2.1) and its stated uniformity.

Every chord with gap $O(\eta)$ has a subsequential length limit in $[0,2\sqrt2]$, since its aligned moduli approach a multiple of $(b,b,0,\ldots,0)$ and each modulus is at most two. If a sequence tends to the upper endpoint, its two large half-angles tend to $\pi/2$. The remaining angles total $O(\eta)$. If the large signs are opposite, their angle difference is $O(\eta)$; if the same, both deficits from $\pi/2$ are $O(\eta)$. In either case their chord moduli differ by $o(\eta)$, by the vanishing derivative of sine there. Thus $e_0-e_1=-\eta\lambda\nu+o(\eta)$, giving $\liminf\|e\|/\eta\ge\sqrt2\nu/b$. The function $J$ increases continuously from zero to that endpoint: the derivative of $(\nu k-U)/\sqrt{2k^2+g-2}$ with respect to $k$ has positive numerator $\nu(g-2)+2kU$. Combining these facts with attainable inner lengths from (II.2.1) proves the modulus assertion, also at $v=J(2^-)$. $\square$

The pinned cubic transition keeps all positive minor moduli fixed and considers vanishing chord length. Here the minors tend to zero and the critical chords have nonvanishing length, so the inverse sine derivative remains in the profile and the modulus has a finite saturation point. The scope remains the phase-cycle linear experiment. See [8] and [2].


# Part III. Jointly noisy WDD calibration and one-coefficient repair

## III.1. Joint observation and calibration uncertainty

Part I treats a single exactly known calibration fiber. The result below treats the joint observation experiment: magnitudes, a full reference correlation diagonal, and the informative erased-WDD channels are all noisy; the actual calibration value is unknown. A parameter $\rho$ describes the *true calibration's permitted departure from a nominal critical calibration*, not its measurement error.

The sharp orders are

$$
 R(\epsilon,\rho)\asymp \sqrt\rho+\epsilon^{1/3},\qquad
 \mathcal R(N,\rho)\asymp \rho+N^{-1/3}.
$$

Thus every fixed positive calibration neighborhood contains exact indistinguishable physical signals: increasing the number of repeated measurements does not eliminate the $\rho$ floor. Conversely, strict-dominance fibers possess an open neighborhood with a uniformly Lipschitz joint inverse.

Restoring any one available complex coefficient which lifts the critical kernel, at relative signal strength $0 \le \tau \le 1$, gives

$$
 R_\tau(\epsilon,\rho)
 \asymp \min\{\epsilon/\tau,\sqrt\rho+\epsilon^{1/3}\},
\quad
 \mathcal R_\tau(N,\rho)
 \asymp \min\{(N\tau^2)^{-1},\rho+N^{-1/3}\}.
$$

At $\tau=0$, the first entry of either minimum is infinity. In a separate Gaussian pilot acquisition with $M \le N$ repetitions, $\tau=\sqrt{M/N}$ and the second formula becomes $\min\{1/M, \rho+N^{-1/3}\}$. These are uniform constant-factor orders, not an assertion of sharp leading constants or a complete cubic crossover profile.

## III.2. General physical setting and exact assumptions

Fix finite $n$, a known window $w$, and cyclic indices. Define the real intensity array and WDD transform exactly as in Part I:

$$
 I_x(r,k)=\left|\sum_jx_j\overline{w_{j-r}}\omega_n^{-kj}\right|^2,
\quad H_x(t,\ell)=\widehat{D_t^x}(\ell)\overline{G_t(\ell)},
\quad D_t^x(j)=x_j\overline{x_{j+t}}.
$$

The delivered noiseless observation is $F(x)=P U I_x$, where $U$ is the real-isometric representation of the unitary two-dimensional DFT and $P$ retains a conjugacy-consistent coefficient mask. Identify the retained conjugate-symmetric arrays with a finite real Euclidean space $E$, using an orthonormal real basis. Thus $F$ is a continuous, real quadratic homogeneous map, invariant under global phase. The measurement device does **not** deliver the erased coordinates.

Choose a reference lag $s$, put $g=\gcd(n,s)\ge3$, and choose $t$ coprime to $g$. Let

$$
 C(x)=( (|x_j|^2)_j,(D_s^x(j))_j )
$$

with the Euclidean norm on the real and complex coordinates. Fix a nonvanishing nominal representative $b_0$, chosen to have positive-real entries at one chosen root of each $s$-component, and write $C_0=C(b_0)$.

Assume:

**(III.A1) Observable calibration.** There is a fixed bounded real-linear map $L_C:E\to\mathbb R^n\times\mathbb C^n$ with $L_C F(x)=C(x)$. It suffices that all frequencies on lags $0$ and $s$, and their conjugates, are retained and their window factors are nonzero.

**(III.A2) Observable connecting coefficients.** For a fixed frequency set $K$ there is a fixed bounded real-linear readout $L_Y$ such that

$$
 L_Y F(x)=Y(x)=(\widehat{D_t^x}(k))_{k\in K}.
$$

For any representative $b$ and component phases $u$, write $p_c=u_c\overline{u_{c+t}}$. Then

$$
 Y(bu)=A(b)p,\qquad
 A(b)_{k,c}=\sum_{j\equiv c\pmod g}b_j\overline{b_{j+t}}\omega_n^{-kj}.
$$

Theorem I.2.1 applies to $A_0=A(b_0)$: its complex kernel is the line $\mathbb Cz$, its largest modulus equals the sum of its other moduli, and at least three moduli are nonzero. Equivalently there is $K_0 < \infty$ such that

$$
 \|p-q\|^3\le K_0\|A_0(p-q)\|\quad(p,q\in P_g),
\tag{III.2.1}
$$

and the explicit critical phase pair of Theorem I.5.3 exists.

**(III.A3) Full-mask critical-tangent condition.** For at least one critical phase point $p^*$ from Theorem I.5.3, choose $u^*$ lifting $p^*$, choose real $\beta$ with $\beta_c-\beta_{c+t}=c_c$, where $c=(a,-b_1,\ldots,-b_{g-1})$, with $a=|z_0|$ and $b_j=|z_j|$, in the reordered cycle coordinates, and put $x^*=b_0 u^*$, $v=i \beta x^*$ componentwise. Require

$$
 DF(x^*)v=0.
\tag{III.2.2}
$$

Subtracting a constant from $\beta$ does not change (III.2.2), since the added direction is a global-phase tangent. An easy sufficient condition for (III.A3) is that on the *nominal entire fiber*, the full retained array is a fixed bounded affine real-linear function of $A_0 p$. It holds when only the stated anchors and connecting coefficients are delivered. It also holds for the original nine-point full mask, whose extra retained lag-two channels are redundant on that nominal fiber.

Condition (III.A3) must be checked for any additional retained lags. Part V provides a finite certificate and the converse stable case when its full-support critical-primary assumptions hold. The theorem does not claim that all physically possible masks have the same critical loss.

For sufficiently small fixed $\rho_0>0$, define the compact parameter sets

$$
 X_\rho=\{x\in\mathbb C^n:\|C(x)-C_0\|\le\rho\},
 \quad 0\le\rho\le\rho_0.
\tag{III.2.3}
$$

Choose $\rho_0 < \tfrac12\min_j|b_{0,j}|^2$. All entries of every signal in the outer set are bounded above and away from zero. The loss is the true object quotient metric

$$
 d(x,y)=\min_{|\eta|=1}\|x-\eta y\|.
$$

## III.3. An observable Lipschitz calibration section

**Lemma III.3.1.** On the compatible calibrations of $X_{\rho_0}$ there is an explicit section $b(C)$ with $b(C(x))$ in the component-phase orbit of $x$ and

$$
 \|b(C)-b(C')\|\le L\|C-C'\|.
\tag{III.3.1}
$$

In particular $x=b(C(x))u(x)$ for component phases $u(x)$; the section is reconstructed from the observable calibration coordinates.

*Proof.* Fix a spanning path in each $s$-cycle, with root $r$. Set the root representative to the positive number $\sqrt{|x_r|^2}$. For a path from $r$ to $j$ following edges $(k,k+s)$, define

$$
 b_j(C)=\sqrt{|x_j|^2}\prod_{k\text{ on the path}}
 \frac{\overline{D_s^x(k)}}{|D_s^x(k)|}.
\tag{III.3.2}
$$

For compatible data this is exactly $x_j \overline{x_r}/|x_r|$; hence it is the required section. If $m \le |x_j| \le M$ throughout the outer set, then square roots are $1/(2m)$-Lipschitz on the intensity coordinates, and $z/|z|$ is $2/m^2$-Lipschitz on every reference correlation coordinate. A product of unit factors has difference at most the sum of the factor differences. Each path has at most $n-1$ edges. Cauchy--Schwarz and summing over $j$ give, for example, a valid constant

$$
 L=\frac1{2m}+\frac{2Mn}{m^2}.
$$

For $s=0$, each component is a singleton and the empty product is one. This proves (III.3.1). No choice of an unwrapped phase is required. $\square$

The coefficient map $b\mapsto A(b)$ is quadratic and therefore Lipschitz on this fixed bounded set. Let $L_A$ be any valid operator-norm constant. The component/edge metric comparison of Proposition I.7.3 yields

$$
 d(bu,cv)\le\|b-c\|+
 \frac{M\sqrt{n/g}}{\sqrt2\sin(\pi/g)}\|E(u)-E(v)\|.
\tag{III.3.3}
$$

## III.4. General joint modulus theorem

**Theorem III.4.1.** Under (III.A1)--(III.A3), there are positive constants depending only on the fixed nominal system and outer neighborhood such that, uniformly for $\rho \le \rho_0$ and sufficiently small $\epsilon \ge 0$,

$$
 \omega_\rho(\epsilon):=
 \sup_{x,y\in X_\rho,\ \|F(x)-F(y)\|\le\epsilon}d(x,y)
 \asymp \sqrt\rho+\epsilon^{1/3}.
\tag{III.4.1}
$$

There is also the following one-sided upper bound, useful for estimation without knowing $\rho$: whenever $x \in X_\rho$, $y \in X_{\rho_0}$, and $\delta=\|F(x)-F(y)\|$,

$$
 d(x,y)\le C(\sqrt\rho+\delta^{1/3}).
\tag{III.4.2}
$$

*Upper-bound proof.* Put $b=b(C(x))$, $c=b(C(y))$, $p=E(u(x))$, $q=E(u(y))$, and $D=\|p-q\|$. Observable calibration and Lemma III.3.1 give

$$
 \|b-c\|\le L\|L_C\|\delta,
 \qquad \|b-b_0\|\le L\rho.
$$

Use the exact identity

$$
 A_0(p-q)=(A_0-A(b))(p-q)
       +[Y(x)-Y(y)]+[A(c)-A(b)]q.
$$

Since $\|q\|=\sqrt{g}$,

$$
 \|A_0(p-q)\|
 \le L_A L\rho D+
 (\|L_Y\|+L_A L\|L_C\|\sqrt g)\delta.
$$

The critical cubic inequality (III.2.1) gives constants $a,b'>0$ with

$$
 D^3\le a\rho D+b'\delta.
\tag{III.4.3}
$$

Either $D^2 \le 2a \rho$, or $D^3 \le 2b' \delta$. Thus $D \le \sqrt{2a \rho}+(2b' \delta)^{1/3}$. Equation (III.3.3) and the calibration bound prove (III.4.2) for $\delta\le 1$; boundedness of the parameter set extends it to larger $\delta$ after enlarging the constant. The same argument applies to every pair in $X_\rho$.

*Noise-scale lower bound.* In the nominal exact fiber, use the curves of Theorem I.5.3

$x(h)=b_0u^*e^{i\beta h}$ and $x(-h)$.

After removing the weighted mean of $\beta$, their quotient distance is $\Theta(|h|)$. Their full observation difference is $O(h^3)$: it is an odd smooth function of $h$, its first derivative is $2 DF(x^*)v=0$ by (III.A3), and finite quadratic measurements composed with exponentials have bounded third derivative. The selected primary channel in (III.A2) in fact has a nonzero cubic coefficient, but only its upper bound is needed here. Taking $h=c \epsilon^{1/3}$ proves $\omega_\rho(\epsilon)\ge c'\epsilon^{1/3}$.

*Exact calibration-uncertainty lower bound.* Replace the curved pair by the physical straight pair

$$
 x_h^+=x^*+hv,\qquad x_h^-=x^*-hv.
\tag{III.4.4}
$$

Because $F$ is real quadratic,

$$
 F(x_h^+)-F(x_h^-)=2h\,DF(x^*)v=0
\tag{III.4.5}
$$

**exactly, at every $h$**, rather than only to a finite Taylor order. The reference component multiplier in (III.4.4) is $1\pm i\beta_c h$; hence both signals have the same complete calibration, and

$$
 C(x_h^+)=C(x_h^-)=C_0+h^2 C(v).
\tag{III.4.6}
$$

Let $c_v=\|C(v)\|>0$. Subtract the weighted mean of $\beta$, with weights $\sum_{j\equiv c\pmod g}|b_{0,j}|^2$, so $\langle x^*,v\rangle=0$. The nonconstant vector $\beta$ gives $v \ne 0$. For sufficiently small $h$,

$$
 d(x_h^+,x_h^-)=2|h|\|v\|.
\tag{III.4.7}
$$

Indeed both norms squared are $\|x^*\|^2+h^2\|v\|^2$, and their Hermitian inner product is the positive real number $\|x^*\|^2-h^2\|v\|^2$; substitute in the quotient-distance formula. Set $h=\sqrt{\rho/c_v}$. Both signals belong to $X_\rho$ and have identical full observations, proving $\omega_\rho(0)\ge2\|v\|\sqrt{\rho/c_v}$. The maximum of the two lower bounds is at least half their sum, proving (III.4.1). $\square$

This proof does not treat calibration uncertainty as additive observation noise. The square-root term comes from exact collisions whose common *true* calibration moves quadratically away from the nominal calibration. In contrast, actual observation noise affects both the calibration and signal readouts and produces the cube-root term through (III.4.3).

## III.5. Optimal joint recovery, including Gaussian raw-data noise

Define deterministic risk using the joint observation:

$$
 R(\epsilon,\rho)=\inf_\Delta\sup_{x\in X_\rho,\ \|e\|\le\epsilon}
 d(\Delta(F(x)+e),x).
$$

**Corollary III.5.1.** Uniformly in the preceding range,

$$
 R(\epsilon,\rho)\asymp\sqrt\rho+\epsilon^{1/3}.
\tag{III.5.1}
$$

For all $\rho$ simultaneously, a minimum-residual estimator over the single fixed outer set $X_{\rho_0}$ achieves the upper bound. Its residual to the true mean is at most $2 \epsilon$; use (III.4.2). Compactness supplies a minimum. The usual midpoint-of-two-means construction and the triangle inequality on the quotient metric give the lower bound from (III.4.1), with observation tolerance $2 \epsilon$.

Now take $N$ independent raw intensity arrays with additive real standard Gaussian noise, average them, then apply the unitary transform and retain precisely the specified real mask coordinates. The delivered experiment is

$$
 Y_N=F(x)+N^{-1/2}Z,\quad Z\sim\mathcal N(0,I_E).
\tag{III.5.2}
$$

A fixed known positive-definite noise covariance on the retained real subspace gives the same orders by whitening. This is an additive-Gaussian detector model, not photon-count noise and not access to the discarded raw data.

**Corollary III.5.2.** For measurable (possibly randomized) estimators,

$$
 \inf_{\widehat x}\sup_{x\in X_\rho}
 \mathbb E_x d(\widehat x(Y_N),x)^2
 \asymp\rho+N^{-1/3},
\tag{III.5.3}
$$

uniformly for $\rho\le \rho_0$ and sufficiently large $N$. An estimator which does not know $\rho$ achieves the bound.

*Proof.* Fix a countable dense subset of $X_{\rho_0}$. Select the first point whose residual is within $N^{-1}$ of the countable residual infimum. This is measurable and its mean discrepancy is at most $2 N^{-1/2}\|Z\|+N^{-1}$. Square (III.4.2), use $(a+b)^2\le 2a^2+2b^2$, and the finite Gaussian $2/3$ moment to obtain $C(\rho+N^{-1/3})$.

For the $\rho$ lower bound, the pair (III.4.4) has exactly the same Gaussian law for every $N$. For any output, the sum of its two squared quotient losses is at least half the squared pair distance, hence the larger expected risk is at least a quarter of that squared distance. For the $N^{-1/3}$ lower bound, use the nominal curved pair at $h=c N^{-1/6}$. Its squared signal distance is of order $N^{-1/3}$ and its mean separation is at most a sufficiently small constant times $N^{-1/2}$; the elementary equal-covariance Gaussian testing bound gives a fixed positive testing error. This proves the lower bound for arbitrary randomized estimators. Combine the two terms by maximum versus sum. $\square$

**Proposition III.5.3 (robustifiability and additional retained information).** If $A_0$ instead has a globally Lipschitz inverse on $P_g$, with lower coefficient $\kappa_0>0$, assumptions (III.A1)--(III.A2), without the criticality clause in (III.A2), imply that $F$ has a uniformly Lipschitz inverse on a sufficiently small fixed calibration neighborhood. Its deterministic norm risk and Gaussian squared risk have orders $\epsilon$ and $N^{-1}$, respectively. Under the critical hypotheses (III.A1)--(III.A3), every positive neighborhood instead contains the exact collisions of Theorem III.4.1.

*Proof.* In the Lipschitz case the same comparison as in Section III.4 gives

$$
\kappa_0D\le L_A L\rho D+b\delta.
$$

Choose the fixed outer radius small enough that the first right-hand term is at most $\kappa_0D/2$. Equation (III.3.3) then gives a uniform Lipschitz bound for the whole neighborhood. Minimum-residual estimators give the stated upper orders; a smooth nonconstant exact-fiber path gives matching deterministic and Gaussian lower orders by the arguments of Theorems I.6.2--I.6.3. The critical statement is the exact pair (III.4.4)--(III.4.7). $\square$

A nonidentifiability conclusion at the nominal calibration requires that the **full** map $F$ itself be noninjective on that fiber. Noninjectivity of the selected readout $A_0p$ alone is insufficient: extra retained channels may distinguish its collisions. If one imposes the additional hypothesis that, on the entire nominal fiber, $F$ factors as a fixed bounded affine real-linear function of $A_0p$, then nominal injectivity of $F$ is equivalent to that of $A_0p$, because $A_0p$ is also a readout of $F$. For this stronger class only, the single-cycle classification yields a full three-way conclusion: Lipschitz fibers remain stable in a small neighborhood, critical injective fibers have collisions in every positive neighborhood, and noninjective nominal fibers remain nonidentifiable there. The factorization is not an assumption of Theorem III.4.1.

## III.6. Restoration of one omitted complex coefficient

Suppose an available omitted coefficient $B(x)=\widehat{D_t^x}(k_*)$ has row $a_*(b)$ and

$$
 a_*(b_0)z\ne0.
\tag{III.6.1}
$$

Then the stacked matrix $[A_0;a_*(b_0)]$ has full complex column rank. Shrink the fixed outer radius if necessary so its smallest singular value remains uniformly positive for every $b(C)$ in that neighborhood.

The augmented deterministic experiment is

$$
 F_\tau(x)=(F(x),\tau B(x)),\quad 0\le\tau\le1.
\tag{III.6.2}
$$

The complex coefficient is represented by its two real coordinates with a fixed normalization. Conjugate redundancy is not counted as a second independent measurement.

**Theorem III.6.1 (uniform weak-repair order).** Uniformly for small $\rho,\epsilon$ and all $0\le \tau\le 1$,

$$
 R_\tau(\epsilon,\rho)
 \asymp\min\{\epsilon/\tau,\sqrt\rho+\epsilon^{1/3}\}.
\tag{III.6.3}
$$

The minimum-residual estimator over the same fixed outer tube attains this order without knowing $\rho$.

*Upper proof.* The old mean gap is bounded by the augmented mean gap, so (III.4.2) remains valid. For $\tau>0$, read out the unweighted restoring coefficient with error at most $\delta/\tau$. Calibration still has error $O(\delta)$. The uniformly invertible stacked matrix, the identity used in Section III.4 with $b=b(C(x))$, and the bound $\|b-c\|=O(\delta)$ yield

$$
 \|p-q\|\le C(\delta/\tau+\delta)\le C'\delta/\tau.
$$

Equation (III.3.3) transfers this to object distance. Apply both bounds to the same residual minimizer and take their minimum.

*Lower proof.* On the nominal curved pair, the augmented mean gap is at most $C(h^3+\tau h)$. Choose $h=c \min\{\epsilon^{1/3},\epsilon/\tau\}$ to get a compatible pair of distance at least a constant times that minimum. On the straight exact-collision pair, the old mean gap is zero, and because $B$ is quadratic,

$$
 B(x_h^+)-B(x_h^-)=2h\,DB(x^*)v.
$$

Its augmented gap is at most $C \tau h$; its calibration departure is $c_v h^2$. Set $h=c \min\{\sqrt{\rho},\epsilon/\tau\}$. This gives the other lower order. For nonnegative $a,b,c$,

$\max\{\min(a,c),\min(b,c)\}=\min\{\max(a,b),c\}$

and $\max(a,b)$ is comparable to $a+b$. These two pair families prove (III.6.3), including all crossover regimes up to absolute fixed-system constants. $\square$

**Corollary III.6.2 (Gaussian pilot budget).** In

$$
 (Y_N,Z_N)=
 (F(x)+N^{-1/2}\xi,\ \tau B(x)+N^{-1/2}\zeta),
$$

with independent standard Gaussian real noises, the minimax squared object risk is

$$
 \mathcal R_\tau(N,\rho)
 \asymp \min\{(N\tau^2)^{-1},\rho+N^{-1/3}\}.
\tag{III.6.4}
$$

*Proof.* The two upper bounds from Section III.6 apply to the mean discrepancy of the same measurable approximate residual minimizer. Their expected squares are bounded respectively by $C/(N \tau^2)$ and $C(\rho+N^{-1/3})$. For the first lower family take $h=c \min\{N^{-1/6},(\sqrt{N}\tau)^{-1}\}$; its Gaussian squared Mahalanobis separation is bounded because $N(h^6+\tau^2 h^2)$ is bounded. For the exact-collision family take $h=c \min\{\sqrt{\rho},(\sqrt{N}\tau)^{-1}\}$. The old channel contributes zero and the pilot squared separation is bounded. The elementary two-point bound and the maximum/minimum identity finish the proof. $\square$

Here the displayed standard-Gaussian experiment uses fixed orthonormal real coordinates for the pilot, or equivalently a fixed whitened normalization of its two real coordinates. More explicitly, for a non-self-conjugate retained Fourier pair in the unitary transform, the orthonormal real coordinates are $\sqrt2(\Re H,\Im H)$. If $B=\widehat{D_t^x}(k_*)=H/\overline{G_t(k_*)}$ is the deconvolved coefficient, an independent average of $M$ raw standard-Gaussian intensity arrays gives its real-coordinate covariance

$$
\operatorname{Cov}(\Re\widehat B,\Im\widehat B)
=\frac{1}{2|G_t(k_*)|^2M}I_2.
$$

Thus fixed whitening, equivalently multiplying the deconvolved coefficient by $\sqrt2|G_t(k_*)|$ in suitable orthogonal real coordinates, gives the standard pilot convention above. All deterministic bounds and rank conditions are unchanged up to fixed constants by this normalization. With $B$ kept in its unwhitened units, the corresponding fixed covariance gives the same constant-factor risk orders. The window factor is fixed and nonzero.

For an independent pilot average with $M$ repetitions in this whitened convention, multiplication by $\sqrt{M/N}$ puts it in the displayed common noise units, with $\tau=\sqrt{M/N}$. Thus, for $0 < M\le N$,

$$
 \mathcal R(N,M,\rho)\asymp
 \min\{M^{-1},\rho+N^{-1/3}\}.
\tag{III.6.5}
$$

For a fixed nonzero uncertainty radius, a bounded pilot budget leaves a positive floor, while any diverging budget gives consistency. At exact calibration, the pilot begins to improve the critical rate at budget order $N^{1/3}$. Reaching order $N^{-1}$ uniformly requires a pilot budget of order $N$ in this model. These statements concern orders, not asymptotically optimal allocation constants. The restriction $M\le N$ avoids claiming that a single pilot coefficient can estimate all remaining calibration coordinates at a faster rate than the main acquisition.

## III.7. Fully explicit nine-point physical realization

Use the experiment of Section I.8, with $n=9$, $w=(1,2,4,8,0,0,0,0,0)$, complete available lags $0,\pm1,\pm2,\pm3$, and erase exactly

$$
 (t,\ell)=(1,3),(8,6),(2,6),(7,3).
$$

All window factors on the relevant lags are bounded away from zero by (I.8.2). Hence both calibration readouts $|x|^2,D_3$ and connecting frequencies $0,6$ on lag one are bounded linear functions of the delivered raw transform data.

Write $\eta=e^{2\pi i/3}$. At the critical parameter $a=2$, take periodic vectors with the following three entries per period:

$$
 b_0=(1/\sqrt2,1/\sqrt2,\sqrt2),\quad
 u^*=(1,1,-\eta^2),\quad
 x^*=b_0u^*,\quad
 v=i(1,-1,0)\circ x^*.
\tag{III.7.1}
$$

The component root phase gauge used in the general proof is immaterial to this explicit formula. Directly,

$$
 \|x^*\|^2=9,\quad\|v\|^2=3,\quad\langle x^*,v\rangle=0.
$$

The phase velocity induces the critical null edge direction, so $DF(x^*)v=0$ for *every* retained channel. This can also be checked without differentiating: for $x_h^+ - x_h^-$ built from (III.7.1), all nonzero-lag information differences are confined to the four erased coordinates. In particular the lag-one diagonal difference over one period is

$$
 D_1^{x_h^+}-D_1^{x_h^-}=2ih(1,\eta,\eta^2).
\tag{III.7.2}
$$

Its only nonzero Fourier frequency is $\ell=3$. The lag-two difference is the conjugate/shifted version, confined to $\ell=6$, and all lag-zero/lag-three differences vanish. The conjugate partner lags give precisely the other two erasures. Thus the complete delivered arrays are exactly equal.

For $C(x)=(|x|^2,D_3(x))$,

$$
 \|C(x_h^\pm)-C_0\|=\sqrt3\,h^2,
 \quad d(x_h^+,x_h^-)=2\sqrt3\,|h|
 \quad (h^2 < 3).
\tag{III.7.3}
$$

The calibration identity follows because the six entries in classes zero and one have squared magnitudes increased by $h^2/2$, the other three are unchanged, and $D_3=|x|^2$ for these periodic signals. Consequently the exact zero-noise minimax norm risk over $X_\rho$ is at least

$$
 3^{1/4}\sqrt\rho
$$

for small $\rho$, and the Gaussian squared-risk floor is at least $\sqrt{3} \rho$, with these normalization choices. Upper constants are not claimed sharp.

Restoring the omitted lag-one coefficient at frequency three, and its required conjugate partner, adds one independent complex row. At $b_0$, the three frequencies $0,3,6$ form an invertible Fourier matrix times a positive diagonal, so (III.6.1) holds. This is a physical realization of the entire weak-pilot risk law, not an abstract design requiring a freely chosen measurement matrix.


## III.8. Scope of the joint-calibration and repair laws

The proofs require a known window, fixed finite dimension, nonvanishing signals, a complete observable reference calibration, a specified connecting lag, and a critical tangent annihilated by the entire delivered mask. The uncertainty tube concerns the true calibration values. Neither the realized calibration nor its error-free value is supplied by an independent oracle; its observed channels may have noise together with the informative channels.

The quadratic symmetric-pair identity used in (III.4.5) is elementary. Its role here is to turn the cycle's critical tangent into exact physical collisions while controlling the complete calibration and the full retained observation. The resulting uniform uncertainty/noise bounds and the restoration law depend on that complete experiment. No conclusion is asserted for an unknown window, signal zeros, growing dimension, Poisson counts, extra lags without the stated full-mask hypotheses, one-sided calibration sets, or a polynomial-time global residual optimizer. Part V supplies an explicit test for individual physical coefficient masks within its restricted critical-cycle architecture. The extra-lag hypothesis (III.A3) is essential for the critical lower bound; additional informative channels can remove it.


# Part IV. Gain-cut classification for carrier graph measurements

## IV.1. Precise scope

The following results concern a specified class of complex-linear observations on **genuine graph edge phases**. They do not classify arbitrary linear maps on every graph phase variety.

Let $H$ be a loopless finite multigraph on $n\ge2$ hidden vertices, with $m$ labelled edges. Give each edge $e$ an orientation $s(e)\to t(e)$ and introduce one additional, distinct carrier vertex $c_e$. The physical graph $G$ is the bipartite subdivision graph with edges $c_e s(e)$ and $c_e t(e)$. Thus $G$ is simple even when $H$ has parallel edges. Hidden phases are $u_j\in\mathbb T$, carrier phases are $v_e\in\mathbb T$, and all $n+m$ phases are considered modulo their common phase. The physical edge variables are $v_e\overline{u_s}$ and $v_e\overline{u_t}$.

Fix known complex numbers $a_e,b_e$ satisfying

$$
a_eb_e\ne0,\qquad |a_e|\ne|b_e|.
$$

Observe one complex mixture per carrier:

$$
 Y_e=F_e(u,v)=v_e\bigl(a_e\overline{u_{s(e)}}+b_e\overline{u_{t(e)}}\bigr).
 \tag{IV.1}
$$

This is a complex linear map of the $2m$ physical edge phases, with complex row rank exactly $m$: the rows have disjoint labelled edge supports. It is invariant under $(u,v)\mapsto(\eta u,\eta v)$ for $|\eta|=1$.

The nonvanishing envelope assumption is essential. Put

$$
 h_e(u)=a_e\overline{u_s}+b_e\overline{u_t},\quad
 \ell_e=\bigl||a_e|-|b_e|\bigr|>0,\quad M_e=|a_e|+|b_e|.
$$

Then $\ell_e\le|h_e|\le M_e$. If $|a_e|=|b_e|$, some hidden configuration makes $h_e=0$ and its private carrier phase becomes completely unobservable, so uniform identification on the full parameter torus fails.

For $u_j=e^{i\theta_j}$, let $\phi_e=\arg(a_e\overline{b_e})$, taken modulo $2\pi$. The normalized powers are

$$
 f_e(u)=\frac{|Y_e|^2-|a_e|^2-|b_e|^2}{2|a_eb_e|}
       =\cos(\theta_t-\theta_s+\phi_e).
 \tag{IV.2}
$$

All gain-balance statements below are modulo $\pi$, rather than modulo $2\pi$. A cycle uses $+\phi_e$ when it follows the selected orientation and $-\phi_e$ otherwise.

**Remark IV.1.1 (standard polarization acquisition).** These complex mixtures admit an ideal coherent intensity implementation through the standard polarization identity [12]. Put $\alpha_e=\overline{a_e}u_s+\overline{b_e}u_t$ and measure

$$
J_{e,\zeta}=|v_e+\zeta\alpha_e|^2,
\qquad \zeta\in\{1,-1,i,-i\}.
$$

Since $Y_e=v_e\overline{\alpha_e}$,

$$
J_{e,\zeta}=1+|Y_e|^2+2\Re(\overline\zeta Y_e),
\qquad
Y_e=\frac{J_{e,1}-J_{e,-1}+i(J_{e,i}-J_{e,-i})}{4}.
$$

Thus the four intensities and $Y_e$ are equivalent for noiseless identification. If their errors are independent real Gaussian variables of variance $1/N$, the displayed differences have independent real and imaginary errors of variance $1/(8N)$. Fixed normalization gives the Gaussian convention of Proposition IV.3.1; the device may deliver only these differences. Each intensity is the modulus squared of a known three-sparse linear amplitude. This is an ideal acquisition protocol, not an assertion of implemented hardware. Its cost is $4m$ raw real intensity readings per repetition and $m$ delivered complex outputs. No minimality of $4m$, or of any raw detector budget, is asserted.

## IV.2. Exact injectivity criterion

Call a gain subgraph balanced if every cycle has signed gain sum in $\pi\mathbb Z$. Empty subgraphs and forests are balanced. Equivalently, there are real phases $\alpha_j$ with

$$
 \alpha_t-\alpha_s+\phi_e\in\pi\mathbb Z
 \tag{IV.3}
$$

on all its edges. The equivalence follows by assigning $\alpha$ along a spanning forest: each remaining edge is consistent exactly when its fundamental cycle has zero gain modulo $\pi$. Parallel pairs count as cycles of length two.

For a nonempty proper vertex set $S$, write $H_{\rm cut}(S)$ for the spanning subgraph consisting only of edges with one endpoint in $S$ and the other outside $S$.

**Theorem IV.1 (no balanced cut criterion).** The following are equivalent:

1. $F$ identifies every $(u,v)$ modulo common phase.
2. The normalized power map $f$ identifies every $u$ modulo common phase.
3. For every nonempty proper $S$, the graph $H_{\rm cut}(S)$ is unbalanced; equivalently, it contains a cycle whose gain sum is not in $\pi\mathbb Z$.
4. The differential of $f$ has rank $n-1$ at every point of the hidden phase torus modulo common phase.

In particular, within this model class, global injectivity, everywhere differential injectivity, and global bi-Lipschitz recoverability coincide. There is no injective critical Hölder boundary of the type present in the original cyclic-product model.

### Proof of 1 $\Longleftrightarrow$ 2

If $f$ is injective, the powers of $Y$ recover $u$ modulo phase. Then $v_e=Y_e/h_e(u)$ recovers every carrier, consistently modulo the same common phase.

Conversely, suppose $f(u)=f(u')$ for inequivalent hidden configurations. Then $|h_e(u)|=|h_e(u')|>0$. Given any $v$, define

$$
 v'_e=v_e\,h_e(u)/h_e(u').
$$

Every $v'_e$ is a unit scalar, and $F(u,v)=F(u',v')$. These full configurations are not globally phase equivalent because the hidden configurations are not. Thus $F$ cannot be injective.

### Proof of 2 $\Longleftrightarrow$ 3

Take arbitrary real lifts $\theta,\theta'$ and write $\alpha=(\theta+\theta')/2$ and $\beta=(\theta-\theta')/2$. For each edge,

$$
 f_e(\theta)-f_e(\theta')
 =-2\sin(\alpha_t-\alpha_s+\phi_e)
       \sin(\beta_t-\beta_s).
 \tag{IV.4}
$$

If $f(\theta)=f(\theta')$ for inequivalent configurations, the values $e^{2i\beta_j}$ are not all equal. Choose $S$ to be one nonempty proper equivalence class of the relation $\beta_i-\beta_j\in\pi\mathbb Z$. On every crossing edge, $\sin(\beta_t-\beta_s)\ne0$, so (IV.4) implies (IV.3). Therefore $H_{\rm cut}(S)$ is balanced.

Conversely, suppose $H_{\rm cut}(S)$ is balanced, and choose $\alpha$ satisfying (IV.3) on its crossing edges. Choose $0 < c < \pi$ and set $\beta_j=0$ on $S$ and $\beta_j=c$ outside $S$. The configurations $\theta=\alpha+\beta$ and $\theta'=\alpha-\beta$ are inequivalent. On within-part edges the second sine in (IV.4) vanishes; on crossing edges the first vanishes. Hence they have identical $f$. This gives an explicit collision, not merely a zero differential.

The argument also shows that a criterion stated using all nontrivial vertex partitions is equivalent: a balanced multipartition crossing subgraph has a balanced coarser two-part cut, and a cut itself is a partition.

### Proof of 3 $\Longleftrightarrow$ 4

Let $B$ be the $m\times n$ oriented incidence matrix, $(B\theta)_e=\theta_t-\theta_s$. Then

$$
 Df(\theta)=-\operatorname{diag}\bigl(\sin(B\theta+\phi)\bigr)B.
 \tag{IV.5}
$$

Its kernel consists of vectors constant on every component of the graph of active edges $\sin((B\theta)_e+\phi_e)\ne0$. Thus its rank is $n-1$ exactly when that active graph is connected. If it is disconnected, choose a component $S$. Every crossing edge satisfies (IV.3) with $\alpha=\theta$, making that cut balanced. Conversely, if a balanced cut exists, choose $\theta$ satisfying (IV.3) on the crossing edges; the active graph is disconnected. This proves equivalence. $\square$

## IV.3. Explicit global stability, including unknown carriers

For hidden phases use the quotient Euclidean metric

$$
 \delta(u,u')=\min_{|\eta|=1}\|u-\eta u'\|.
$$

Define the nonnegative weighted graph Laplacian

$$
 L(\alpha)=B^T\operatorname{diag}\bigl(\sin^2(B\alpha+\phi)\bigr)B,
 \qquad \mu=\min_{\alpha\in(\mathbb R/2\pi\mathbb Z)^n}\lambda_2(L(\alpha)).
 \tag{IV.6}
$$

Theorem IV.1 implies $\mu>0$ precisely in the injective case. Active-graph connectedness is equivalent to positive $\lambda_2$ at each $\alpha$, and compactness then gives a positive minimum. This is a fixed-dimensional spectral optimization; no polynomial-time complexity in $n$ is asserted.

**Theorem IV.2 (global power stability).** For every $u,u'$,

$$
 \|f(u)-f(u')\|\ge\sqrt{\mu/2}\,\delta(u,u').
 \tag{IV.7}
$$

The formula holds with $\mu=0$ as a trivial inequality as well.

*Proof.* In (IV.4), put $r_j=e^{2i\beta_j}=u_j\overline{u'_j}$. Then

$$
 \|f(u)-f(u')\|^2
 =\sum_e\sin^2((B\alpha)_e+\phi_e)|r_t-r_s|^2
 =r^*L(\alpha)r.
 \tag{IV.8}
$$

If $R=\sum_jr_j$, the Poincaré inequality and the quotient metric identity give

$$
 r^*L(\alpha)r\ge\mu\left(n-\frac{|R|^2}{n}\right),\qquad
 \delta(u,u')^2=2n-2|R|.
$$

Since $n-|R|^2/n=(n-|R|)(1+|R|/n)\ge\delta^2/2$, (IV.7) follows. No choice of real lifts affects the identities. $\square$

For full parameter configurations define

$$
 \Delta((u,v),(u',v'))
 =\min_{|\eta|=1}\sqrt{\|u-\eta u'\|^2+\|v-\eta v'\|^2}.
$$

Let $\ell=\min_e\ell_e$, let $C_h$ be the operator norm of the $m\times n$ matrix with entries $a_e,b_e$ at its two endpoints, and put

$$
 D=\max_e\frac{M_e}{|a_eb_e|},\qquad
 C_F=\ell^{-1}+(1+\ell^{-1}C_h)D\sqrt{2/\mu}.
 \tag{IV.9}
$$

**Corollary IV.3 (full graph stability).** In the injective case,

$$
 \Delta((u,v),(u',v'))\le C_F\,\|F(u,v)-F(u',v')\|.
 \tag{IV.10}
$$

*Proof.* Since $|Y_e|\le M_e$,

$$
 |f_e(u)-f_e(u')|\le\frac{M_e}{|a_eb_e|}|Y_e-Y'_e|.
$$

Equation (IV.7) bounds the hidden distance $\delta$ by $D\sqrt{2/\mu}$ times the observation difference. Choose $\eta$ attaining that hidden distance, and align both $u'$ and $v'$ by $\eta$. The identity

$$
 Y-Y'=(v-\eta v')\circ h(u)
      +(\eta v')\circ\bigl(h(u)-h(\eta u')\bigr)
$$

gives the carrier norm bound $\ell^{-1}(\|Y-Y'\|+C_h\delta)$. Add the hidden norm bound and use $\sqrt{a^2+b^2}\le a+b$. This proves (IV.10). $\square$

The forward map is also globally Lipschitz because it is polynomial in phases on a compact torus; an explicit bound follows from $M_{\max}\|v-\eta v'\|+C_h\|u-\eta u'\|$. Hence $F$ is globally bi-Lipschitz exactly when the gain-cut criterion is satisfied.

**Proposition IV.3.1 (fixed-design statistical orders).** Fix the graph and all mixture coefficients. Identify the raw complex output space $\mathbb C^m$ isometrically with $\mathbb R^{2m}$. For deterministic additive output noise of norm at most $\epsilon$, the minimax error in the full quotient metric $\Delta$ is $\Theta(\epsilon)$ in the injective case. In the Gaussian experiment

$$
Y_N=F(u,v)+N^{-1/2}Z,\qquad Z\sim\mathcal N(0,I_{2m}),
$$

the minimax squared $\Delta$-risk is $\Theta(N^{-1})$. If the cut criterion fails, the deterministic zero-noise risk is positive and the Gaussian risk has a positive lower bound for every $N$.

*Proof.* The full parameter torus is compact. A minimum-residual estimate has mean discrepancy at most $2\epsilon$ in the deterministic experiment, so (IV.10) gives the upper bound. For a measurable Gaussian estimate, fix a countable dense subset of the parameter torus and take the first point whose residual is within $N^{-1}$ of its countable infimum. Its mean discrepancy is at most $2N^{-1/2}\|Z\|+N^{-1}$, and (IV.10), squared and averaged, gives $O(N^{-1})$. For the lower bounds, choose a smooth phase curve whose tangent is not a common-phase direction; its quotient separation is proportional to its parameter spacing, and the smooth forward map has output separation bounded by a constant times that spacing. Spacings proportional to $\epsilon$ and $N^{-1/2}$ give, respectively, a common-noisy-observation pair and a Gaussian pair with total variation bounded away from one. The two-point arguments of Theorems I.6.2--I.6.3 then give the matching orders. If the criterion fails, Theorem IV.1 gives distinct full configurations with identical output laws, yielding positive lower bounds at every noise level. $\square$

This experiment adds Gaussian noise to the raw complex outputs $Y$, not to the normalized powers $f$. The latter nonlinear transformation does not preserve additive homoscedastic Gaussian noise. No growing-graph or simultaneous near-degeneracy risk assertion is made here.

## IV.4. Sharp observation budget and all equality cases

**Theorem IV.4 (sharp minimal design).** Suppose $F$ is injective for all phases. Then

$$
 m\ge 2n-2.
 \tag{IV.11}
$$

If equality holds, $H$ consists exactly of the edges of a spanning tree, each repeated twice. Conversely, any such doubled tree is injective if and only if the two gains on each repeated pair, put in the same orientation, differ by a number not in $\pi\mathbb Z$.

In particular, for $k=n-1$ the minimal designs recover $d=n+m-1=3k$ independent phase parameters from $2k$ complex observations on a simple bipartite physical graph. The $K_{2,2}$ example is $k=1$. This is optimal **within model (IV.1)**; it is not asserted to be the minimum rank among arbitrary complex-linear graph-edge measurements.

*Proof.* Form the underlying graph $R$ whose edges are the vertex pairs joined by at least two $H$-edges. Let its connected components be $C_1,\ldots,C_k$. Inside these components, $H$ has at least $2(n-k)$ edges: each component requires a spanning tree of repeated pairs, and every pair contributes at least two edges.

If $k>1$, between distinct $R$-components an original vertex pair has at most one $H$-edge, otherwise it would be an $R$-edge. Consequently every $H_{\rm cut}(C_i)$ is a simple bipartite graph. By Theorem IV.1 it must contain an unbalanced cycle, so it has at least four edges. Summing these $k$ cut sizes counts every intercomponent edge twice. There are therefore at least $2k$ intercomponent edges, giving $m\ge2(n-k)+2k=2n$. In particular, $k>1$ is impossible whenever $m\le2n-1$.

Therefore $k=1$ whenever an injective design has $m\le2n-2$. A connected $R$ requires at least $n-1$ repeated pairs, giving $m\ge2n-2$. At equality all these lower bounds are equalities: $R$ is a tree, each pair appears exactly twice, and there are no other $H$-edges.

If a repeated tree edge has congruent gains modulo $\pi$, delete that underlying tree edge and take the resulting vertex cut. Its crossing subgraph is precisely the balanced parallel pair, so injectivity fails. If every parallel pair is unbalanced, every nontrivial vertex cut crosses at least one tree edge and hence contains an unbalanced two-cycle. Theorem IV.1 then proves injectivity. $\square$

The same proof gives a strict budget gap: if the repeated-pair graph is disconnected, an injective experiment requires at least $2n$ observations.


### Fixed total parameter dimension

For total phase dimension $d=n+m-1$, (IV.11) is equivalent to $3m\ge2d$. Thus every uniformly identifying experiment in this class satisfies

$$
 m\ge\lceil 2d/3\rceil.
$$

This bound is attained for every integer $d\ge3$. Write $d=3k+r$ with $k\ge1$ and $r\in\{0,1,2\}$. Use a quadrature doubled tree on $n=k+1$ hidden vertices and its $2k$ carriers, then introduce $r$ additional private carriers, each with a nonvanishing two-source mixture on any already-existing hidden pair. The original channels recover the hidden phases; every extra carrier is recovered by dividing its own observation by its known nonzero envelope. The resulting dimensions are $m=2k+r=\lceil2d/3\rceil$ and $d=3k+r$. The $d=1,2$ cases are not forced into this loopless two-source model; direct one-edge observations are a distinct class.

### Concrete family

Take a rooted star of hidden vertices $\{0,1,\ldots,k\}$ and, for each $j=1,\ldots,k$, introduce two carriers $v_{j,0},v_{j,1}$. Set

$$
 Y_{j,0}=v_{j,0}(2\overline{u_0}+\overline{u_j}),\qquad
 Y_{j,1}=v_{j,1}(2\overline{u_0}+i\overline{u_j}).
 \tag{IV.12}
$$

In the gauge $u_0=1$, the two powers recover $\Re(u_j),\Im(u_j)$, up to the harmless sign determined by the selected orientation. Division by the nonzero factors recovers every carrier. The physical graph is $k$ copies of $K_{2,2}$ sharing only the hidden reference vertex. Each cell contains a true cycle; all phases remain unknown, and there is no imposed geometric-progression or high-winding subfamily.


### A coupled eight-observation example

The minimal quadrature-star family above decomposes into independent cells after its common hidden reference phase is fixed. The following example demonstrates that the no-balanced-cut theorem also identifies configurations whose certificate requires a cycle between distinct repeated-edge components. The coupling assertion here means that no unbalanced doubled-spanning-tree certificate exists on the same hidden vertex set; it is not a theorem excluding every possible algebraic decomposition of the inverse problem.

Take hidden vertices $\{0,1,2,3\}$. Put two parallel edges between 0 and 1, with gains $0$ and $\pi/2$ in the common orientation $0\to1$, and two parallel edges between 2 and 3, with gains $0$ and $\pi/2$ in the common orientation $2\to3$. Add all four cross edges from $\{0,1\}$ to $\{2,3\}$, with gains

$$
 \phi_{02}=\phi_{03}=\phi_{12}=0,\qquad
 \phi_{13}=\pi/2.
 \tag{IV.13}
$$

There are $m=8$ edges. The graph $R$ of repeated vertex pairs has exactly the two connected components $\{0,1\}$ and $\{2,3\}$, so it contains no spanning tree and in particular no unbalanced parallel-pair spanning tree.

Every nontrivial cut is unbalanced. If it separates 0 from 1, it contains their parallel pair, whose cycle gain is $\pi/2$ modulo $\pi$. The same holds if it separates 2 from 3. Otherwise the cut is constant on each of the two blocks; because it is nontrivial, it is exactly the cut between the two blocks, up to complementation. Its crossing subgraph is the four-cycle

$$
 0\longrightarrow2\longrightarrow1\longrightarrow3
   \longrightarrow0.
$$

The signed gain sum on this cycle is

$$
 \phi_{02}-\phi_{12}+\phi_{13}-\phi_{03}=\pi/2,
$$

so this remaining cut is unbalanced as well. Theorem IV.1 therefore proves global identification and Theorem IV.2 and Corollary IV.3 give global Lipschitz recovery.

For a literal realization of (IV.1), create a separate carrier vertex $c_e$ for each of these eight labelled hidden edges. Connect $c_e$ to its two hidden endpoints, and choose

$$
 a_e=2,\qquad b_e=e^{-i\phi_e}.
$$

Then $\arg(a_e\overline{b_e})=\phi_e$ and every envelope has magnitude between 1 and 3. The physical graph $G$ is simple, has 12 vertices and 16 edges, and is connected; its cycle-space dimension is $16-12+1=5$. The experiment consists of eight complex-linear mixtures of its edge phases and identifies all eleven vertex-phase degrees of freedom modulo a common phase.

The example attains the sharper lower bound $m\ge2n$ for identifying designs with disconnected $R$, since $m=8=2n$. Its complete identifying certificate cannot be reduced to an unbalanced doubled-tree design on the same hidden vertices: the parallel-pair graph is disconnected, and the nonbalanced four-cycle between its two components is essential to certify their relative hidden phase. Indeed, deleting any one of the four cross observations, together with its private carrier vertex and its two physical edges, makes the whole-block cut a forest. The remaining experiment, with that carrier removed from the parameter space, is noninjective by Theorem IV.1. This is a substantive coupling of the two blocks, rather than an independent-cell product with a fixed common reference.

## IV.5. Exact stability coefficient of minimal designs

Assume $H$ is a doubled tree $T$. Normalize the powers as in (IV.2), so each scalar cosine channel has unit coefficient. For each underlying edge $e$, let its two gains be $\phi_e,\psi_e$ in the same orientation, and set

$$
 w_e=1-|\cos(\phi_e-\psi_e)|\in[0,1].
 \tag{IV.14}
$$

Define the best global lower coefficient

$$
 \kappa_f=\inf_{u\not\sim u'}\frac{\|f(u)-f(u')\|}{\delta(u,u')}.
$$

**Theorem IV.5 (exact coefficient and optimal designs).**

$$
 \boxed{\quad
 \kappa_f^2=
 \inf_{\substack{r\in\mathbb T^n\\|\sum_jr_j| < n}}
 \frac{\sum_{e\in T}w_e|r_s-r_t|^2}
      {2n-2|\sum_jr_j|}.
 \quad}
 \tag{IV.15}
$$

Over all minimal designs with $n\ge2$, the largest possible $\kappa_f$ is exactly 1. It is attained precisely by a star $T$ with every pair in quadrature:

$$
 \phi_e-\psi_e=\pi/2\pmod\pi.
 \tag{IV.16}
$$

For $n=2$, the unique underlying tree is a star, as usual. The normalization is essential: the statement concerns $f$, not arbitrarily rescaled $Y$ or powers.

### Proof of exact formula

For fixed $r=e^{2i\beta}$, the contribution of edge $e$ in the midpoint identity (IV.8) is

$$
 |r_s-r_t|^2\bigl[\sin^2((B\alpha)_e+\phi_e)
                      +\sin^2((B\alpha)_e+\psi_e)\bigr].
$$

The minimum over its midpoint edge angle is $w_e$, because

$$
 \sin^2(x+\phi)+\sin^2(x+\psi)
 =1-\cos(2x+\phi+\psi)\cos(\phi-\psi).
$$

On a tree, all edge midpoint angles can be assigned independently by propagating $\alpha$ from a root. Thus all these minima are attained simultaneously, for every fixed $r$. Conversely, every $\alpha,\beta$ gives actual configurations $e^{i(\alpha+\beta)},e^{i(\alpha-\beta)}$. Their quotient distance denominator is exactly that in (IV.15), establishing the equality of infima. This is an exact secant formula, not just a differential bound.

### Proof of maximality and equality cases

For any tree choose a leaf $l$ and put $r_l=-1$, with all other $r_j=1$. The quotient denominator is $4$ and the numerator is $4w_e$ for the unique incident edge. Hence $\kappa_f\le1$ for every minimal design.

If $T$ is a star with center $0$ and all $w_e=1$, then

$$
 \delta(r,\boldsymbol1)^2
 \le \sum_j|r_j-r_0|^2
 =\sum_{j\ne0}|r_j-r_0|^2.
$$

So (IV.15) gives $\kappa_f\ge1$, and the leaf construction gives equality. If a star has any $w_e < 1$, the same leaf construction gives strict inequality.

It remains to exclude nonstars even when all $w_e=1$; decreasing weights cannot help. For a real mean-zero vector $x$ and $r_j(t)=e^{itx_j}$,

$$
 \frac{\sum_{e\in T}|r_s(t)-r_t(t)|^2}
      {2n-2|\sum_jr_j(t)|}
 \longrightarrow \frac{x^TL_Tx}{\|x\|^2}.
 \tag{IV.17}
$$

Thus $\kappa_f^2\le\lambda_2(L_T)$. A nonstar tree has an internal edge splitting its vertices into sets of sizes $a,b\ge2$. Take $x=b/n$ on one side and $-a/n$ on the other. Its Rayleigh quotient is $n/(ab)$. For $n>4$, $ab\ge2(n-2)>n$, so this is strictly less than $1$. The only nonstar tree at $n=4$ is the four-vertex path, whose second Laplacian eigenvalue is $2-\sqrt2 < 1$, directly obtained from its $4\times4$ characteristic polynomial. There are no nonstars for $n=2,3$. Hence every nonstar gives $\kappa_f < 1$. This proves the complete equality classification. $\square$

The same independent-edge argument also gives

$$
 \min_\alpha\lambda_2(L(\alpha))
 =\lambda_2(L_T(w)),
$$

since the edge weights can reach all their minima simultaneously and Laplacians increase in positive-semidefinite order when weights increase. Equation (IV.15) is generally sharper than the universal lower bound $\sqrt{\lambda_2(L_T(w))/2}$.

## IV.6. Exact finite decision procedure and scope

For exactly representable gains with decidable equality modulo $\pi$, or with an exact equality oracle, the gain-cut criterion is a finite exact decision procedure: enumerate nonempty proper vertex cuts up to complementation and test their crossing subgraphs by propagation modulo $\pi$ and fundamental cycles. Arbitrary floating-point approximations alone do not decide exact equality near a multiple of $\pi$. A balanced cut produces explicit indistinguishable hidden configurations through Theorem IV.1, followed by explicit carrier phases. An unbalanced-cut certificate at every cut proves global injectivity. The worst-case cut enumeration is exponential; no polynomial-time assertion is made.

Parallel pairs are indispensable for any uniformly identifying design in this model. In a simple $H$, every singleton cut is a star, hence a forest and balanced. Even arbitrarily dense simple $H$ therefore cannot give uniform identification from one shifted cosine per edge; the carrier mixtures are not ordinary already-known complex angular-synchronization data.

Gain-graph balance is used in its standard sense [13], while the inverse-problem criterion and its consequences are proved above. Weighted synchronization [10] and polarization [12] provide related graph methods under different observations. The one-cycle theorem of Part I is consistent with these results: reversing a physical edge conjugates its phase and does not preserve complex linearity in the original uniformly oriented product-one coordinates. The present budget theorem is restricted to the private-carrier, two-source experiment.


# Part V. Physical-mask certificates and cross-lag repair

General smooth-embedding and measurement-perturbation stability methods are established in prior-constrained tomography [11,15]. Kech, Vrana, and Wolf [15] also analyze scale-dependent distinguishability near a prior set. The full-tube conclusion below instead uses the observable calibration coordinates and an explicit uniform coefficient-perturbation estimate; it is not inferred from a generic embedding-stability assertion alone.

Part III assumes that the complete retained observation annihilates a critical tangent. This part determines when that hypothesis holds for an explicitly specified family of physical coefficient masks and proves the complementary stable case. A full-support, corank-one critical primary cycle has a finite orbit of singular phase configurations. Every individual physical WDD coefficient transforms along that orbit by one unit-modulus character, so its zero derivative support is common to the entire orbit. A finite calculation from the window, mask, and nominal calibration therefore decides whether the entire joint experiment is stable on an open calibration tube or has the critical uncertainty floor.

The classification also determines whether zero or one available coefficient suffices for repair, or whether repair is impossible with the fixed acquisition menu. One real quadrature suffices whenever its phase avoids an explicit finite grid; the optimal worst critical tangent sensitivity is computed exactly. These statements concern individual physical coefficients or the specified real quadrature. Section V.7 gives a physical counterexample to extending the one-point test to arbitrary linear mixing across lags. Sections V.8--V.9 provide an infinite local-window family and an intrinsic-zero unmasked example, with complete proofs and stated noise units. Unless a fixed-tube finite-information statement is explicitly given, Gaussian asymptotic orders in this part are for sufficiently large $N$. In every weak-pilot minimum, the first term is interpreted as $+\infty$ at $\tau=0$, including at zero deterministic noise.

## V.1. Physical coefficient masks and computable quantities

Use the signal, window, WDD, and calibration notation of Part III. Thus

$$
 H_x(\ell,k)=\overline{G_\ell(k)}
 \sum_{j\in\mathbb Z_n}x_j\overline{x_{j+\ell}}\omega_n^{-kj},
 \qquad C(x)=(|x|^2,D_s^x).
$$

Fix a nonvanishing nominal representative $b$, put $g=\gcd(n,s)\ge 3$, and take a primary lag $t$ coprime to $g$. The current conjugacy-consistent coefficient mask $S$ must contain enough individual channels to read out the full calibration and the chosen primary frequencies $K$. The window factors used in these readouts are nonzero. On the nominal fiber,

$$
 x_j=b_j u_c,\quad c=j\bmod g,\qquad
 p_c=u_c\overline{u_{c+t}},\qquad p\in P_g,
$$

and the primary map is $A p$, with the existing explicit matrix

$$
 A_{k,c}=\sum_{j\equiv c\pmod g}b_j\overline{b_{j+t}}\omega_n^{-kj}.
$$

Assume $\operatorname{rank}_{\mathbb C}A=g-1$, $\ker_{\mathbb C}A=\mathbb Cz$, and that **all coordinates of $z$ are nonzero**. Let $c_*$ be the index of the largest coordinate; keep the physical component labels and cycle order $c\mapsto c+t$. Put

$$
 a=|z_{c_*}|=\sum_{c\ne c_*}|z_c|,
 \quad \varepsilon_{c_*}=1,\quad\varepsilon_c=-1\ (c\ne c_*),
 \quad c_c=\varepsilon_c|z_c|,
 \quad \zeta_c=z_c/|z_c|.
\tag{V.1.1}
$$

Thus $\sum_c c_c=0$, the largest modulus is unique, and the primary map is in the globally injective cubic boundary case. The critical equality in (V.1.1) is a separate hypothesis. Even in a diagonal-Fourier model with one missing frequency and a full-support null vector, full support alone does not imply that equality. A representative can be computed from the nominal calibration $C_0$ by Lemma III.3.1, so the matrix, its criticality test, and the certificate below depend only on the fixed window, mask, and nominal calibration. Choose any one unit scalar $\alpha$ satisfying

$$
 \alpha^g\prod_c\varepsilon_c\zeta_c=1,
$$

and define $p_c^*=\alpha\varepsilon_c\zeta_c$. Lift it uniquely to $u^*$ by fixing $u^*_0=1$ and propagating along the $t$-cycle. Solve the finite real difference equations

$$
 \beta_c-\beta_{c+t}=c_c.
\tag{V.1.2}
$$

A solution exists because $\sum_c c_c=0$ and is unique up to an additive constant. First construct a preliminary solution $\widetilde\beta$, for example by setting $\widetilde\beta_0=0$ and successively subtracting the edge values along the cycle. Throughout the general certificate in Sections V.1--V.7 use its **weighted-centered** representative

$$
 W_c=\sum_{j\equiv c\pmod g}|b_j|^2,\qquad
 \beta_c=\widetilde\beta_c-
       \frac{\sum_d W_d\widetilde\beta_d}{\sum_d W_d}.
\tag{V.1.2a}
$$

Let $x_j^*=b_ju_c^*$ and $v_j=i\beta_cx_j^*$. Then the complex inner product satisfies $\langle x^*,v\rangle=i\sum_cW_c\beta_c=0$. This same centering works at every root-shifted critical signal because all its magnitudes are unchanged. It does not change any difference $\beta_c-\beta_{c+\ell}$, the primary edge tangent, any $J$ below, or the character law. Equivalently it subtracts only a global-phase tangent, which every physical observation annihilates.

For every physically allowed coefficient $(\ell,k)$, compute the explicit scalar

$$
 J_{\ell,k}=
 i\overline{G_\ell(k)}
 \sum_{j\in\mathbb Z_n}
 (\beta_c-\beta_{c+\ell})
 b_j\overline{b_{j+\ell}}
 u_c^*\overline{u_{c+\ell}^*}\omega_n^{-kj},
 \qquad c=j\bmod g.
\tag{V.1.3}
$$

This uses only the fixed window, nominal calibration representative, primary null vector and coefficient index. It is exactly $DH_{\ell,k}(x^*) v$. Adding a constant to $\beta$ does not affect it. The result below proves that its zero/nonzero status does not depend on which of the $g$ choices of $\alpha$ was selected. It is a finite certificate, not an assumption that a full-mask derivative has already been checked over a continuum of points.

The centering fixes the exact quotient-distance normalization needed for the lower bounds. If $S_0=\|x^*\|^2$ and $V_0=\|v\|^2>0$, then

$$
 d(x^*+hv,x^*-hv)^2
 =2(S_0+h^2V_0)-2|S_0-h^2V_0|
 =4h^2V_0\qquad (h^2V_0\le S_0).
\tag{V.1.4}
$$

Indeed $\langle x^*,v\rangle=0$ makes both signal norms squared equal to $S_0+h^2V_0$ and their mutual inner product equal to the real number $S_0-h^2V_0$; minimize over the common phase to obtain (V.1.4). The reference calibration derivative also vanishes along $v$: the magnitude derivative is zero and the endpoints of every reference edge belong to the same component. Consequently $C(x^*+hv)=C(x^*-hv)=C_0+h^2C(v)$. The nonconstant solution of (V.1.2) makes $V_0>0$ and $C(v)\ne0$. These facts apply unchanged at every root-shifted critical signal.

Zero tests in (V.1.3) are mathematical exact tests. For floating-point input a certified separation bound is needed to conclude nonzero; no claim is made of a polynomial-bit-complexity decision procedure, and exact zeros are not inferred from numerical tolerances.

Once the representative, null vector and one root choice are supplied, all $J$ values can be evaluated directly: for each physical lag form the length-$n$ vector $i(\beta_c-\beta_{c+\ell}) x^*_j \overline{x^*_{j+\ell}}$, take its DFT, and multiply by the known conjugate window factors. Thus the certificate consists of finite vector operations and at most $n$ length-$n$ DFTs; it does not require enumerating the $g$ singular points or searching a continuum of phases. This arithmetic description makes no assertion about the bit cost of exact algebraic root selection or numerical zero certification.


## V.2. Complete singular-point and character classification

**Lemma V.2.1 (all singular points of the primary map).** The differential of $p\mapsto A p$ on $P_g$ fails to be injective at precisely the $g$ points

$$
 p_c^{(\omega)}=\omega p_c^*,\qquad \omega\in\mu_g:=\{\omega:\omega^g=1\}.
\tag{V.2.1}
$$

At each such point its real tangent kernel is exactly the real line generated by $i p^{(\omega)}\circ c$. Equivalently, in the component-phase quotient, the kernel is exactly the fixed $\beta$ direction modulo a common phase.

*Proof.* The tangent space of $P_g$ at $p$ is

$$
 T_pP_g=\{i p\circ r:r\in\mathbb R^g,\ \sum_c r_c=0\}.
$$

If a nonzero tangent vector is killed by $A$, then $i p \circ r=\lambda z$ for some nonzero complex $\lambda$. Because every $z_c$ is nonzero, every $r_c$ is nonzero and

$|r_c|=|\lambda| |z_c|$.

Its real signs must balance the moduli. Since the largest modulus equals the sum of all the other positive moduli, the only possible sign patterns are $\varepsilon$ and $-\varepsilon$: once the largest sign is fixed, equality in the signed sum forces all the other signs to be opposite. Hence $r$ is a nonzero real multiple of $c$, and $p$ is a common unit multiple of $\varepsilon \circ \zeta$. Its product constraint gives exactly the $g$ roots in (V.2.1). Conversely at each such point $i p \circ c=i \alpha \omega z$, which is killed by $A$. This also proves that its tangent kernel is exactly one-dimensional. Finally, the map from component phases modulo common phase to edge phases is a smooth torus isomorphism, with derivative $\beta\mapsto (\beta_c-\beta_{c+t})$; (V.1.2) gives the claimed kernel direction. $\square$

**Lemma V.2.2 (multilag character law).** Let $q$ be the inverse of $t$ modulo $g$. The lifts in the gauge $u_0=1$ satisfy

$$
 u_c^{(\omega)}=\omega^{-q c}u_c^*,
\tag{V.2.2}
$$

and every individual WDD coefficient satisfies

$$
 DH_{\ell,k}(x^{(\omega)})[i\beta x^{(\omega)}]
 =\omega^{q\ell}J_{\ell,k}.
\tag{V.2.3}
$$

In particular its derivative vanishes at one primary singular point if and only if it vanishes at all of them.

*Proof.* The right side of (V.2.2) is one at the root times $u^*_0$ and its edge ratios multiply every $p^*_c$ by $\omega^{qt}=\omega$. The exact lifting bijection proves (V.2.2). At physical lag $\ell$, its component phase product changes by

$\omega^{-q c} \omega^{q(c+\ell)}=\omega^{q \ell}$.

The same factor multiplies the full summand of (V.1.3), independently of $j$ and $k$; the real difference $\beta_c-\beta_{c+\ell}$ is unchanged. Pull it out of the sum to obtain (V.2.3). The modulo choices are harmless because $\omega^g=1$. $\square$

The use of one complete complex coefficient, or its full conjugate-consistent real representation, matters: multiplying a complex number by a unit scalar preserves whether it is zero. If a device retains only a selected real projection of a non-self-conjugate coefficient, the same conclusion does not follow without an additional check.


## V.3. Exact recovery dichotomy for a full coefficient mask

Let $F_S$ denote the delivered retained physical WDD vector in its independent real-coordinate representation. Fixed invertible deconvolution or whitening changes constants but not the zero tests. Put $C_0=C(b)$ and

$$
 X_\rho=\{x:\|C(x)-C_0\|\le\rho\}.
$$

**Theorem V.3.1 (finite mask certificate).** Under the assumptions of Section V.1, exactly one of the following occurs.

1. **At least one retained coefficient has $J_{\ell,k} \ne 0$.** The full retained map on the entire nominal phase fiber is globally bi-Lipschitz in the object quotient metric. There is a sufficiently small positive radius $\rho_0$ for which the entire joint map on $X_{\rho_0}$ is globally bi-Lipschitz. Consequently the joint deterministic and Gaussian minimax rates on that tube are of orders $\epsilon$ and $N^{-1}$.
2. **Every retained coefficient has $J_{\ell,k}=0$.** The full map is still globally injective on the nominal fiber because its primary part is injective, but has the sharp cubic inverse exponent there. For sufficiently small fixed outer radius and uniformly in $\rho$ and noise,

$$
 R_S(\epsilon,\rho)\asymp\sqrt\rho+\epsilon^{1/3},
 \qquad\mathcal R_S(N,\rho)\asymp\rho+N^{-1/3}.
\tag{V.3.1}
$$

Every $\rho>0$ contains actual nontrivial exact collisions for the whole retained mask. The constants depend on the fixed physical system and fixed mask. This theorem does not give uniform constants over all windows or all masks.

### V.3.1. Proof of nominal immersion and a global Lipschitz coefficient

Parameterize the nominal fiber by $p \in P_g$ using the fixed root gauge and let $f(p)=F_S(b u(p))$. The lifting map is explicit: in the cycle order $0,t,\ldots,(g-1)t$, each $u_{rt}$ is a product of the conjugates of $p_0,p_t,\ldots,p_{(r-1)t}$. Thus $f$ extends to a finite real polynomial in $p$ and its conjugate and is in particular smooth.

It is globally injective because a fixed bounded linear readout is $A p$, and $A$ is globally injective on $P_g$. Away from the $g$ points in Lemma V.2.1 the primary differential already has zero kernel. At any of the $g$ points its only possible kernel is the $\beta$ direction. Lemma V.2.2 and any nonzero retained $J$ exclude that direction at all of them. Therefore $f$ is an immersion everywhere.

For completeness, immersion and compactness are used quantitatively, not as an unsupported injectivity-to-stability inference. Define

$$
 m=\min_{p\in P_g,\ r\in\mathbb R^g,\ \sum r_c=0,\ \|r\|=1}
 \|Df(p)[i p\circ r]\|>0.
\tag{V.3.2}
$$

The minimum is attained on a compact set and is positive by the proven absence of tangent kernels. If $p,q$ are sufficiently close, write $q=p \circ e^{i \theta}$ with principal small real $\theta$. The product constraints and sufficiently small angles imply $\sum_c\theta_c=0$. Uniform Taylor estimates on the compact torus give

$$
 f(q)-f(p)=Df(p)[i p\circ\theta]+O(\|\theta\|^2).
$$

For a fixed sufficiently small chord threshold $\delta_0$, this has norm at least $(m/2)\|\theta\| \ge (m/2)\|p-q\|$. The constant in the Taylor remainder is uniform because $f$ is a fixed polynomial; one may restrict each $|\theta_c| < \pi/g$ to ensure the sum is zero rather than a nonzero multiple of $2\pi$.

For the remaining pairs $\|p-q\|\ge \delta_0$, use the **already proved global cubic inequality** for the primary channel. If $L_Y F_S=A p$, then

$$
 \|f(p)-f(q)\|\ge
 \frac{\|A(p-q)\|}{\|L_Y\|}
 \ge\frac{\delta_0^2}{K_0\|L_Y\|}\|p-q\|.
$$

Taking the smaller of these two positive coefficients proves a global lower Lipschitz bound in edge coordinates. The fixed-fiber edge/object metric comparison transfers it to the actual quotient distance. The upper Lipschitz bound follows from the explicit monomial lifting, bounded signals and quadratic measurements. This completes the nominal argument with both the near-diagonal and distant-pair cases accounted for.

### V.3.2. Proof of a Lipschitz inverse on the entire true calibration tube

Use a Lipschitz calibration section that passes through the specified, possibly arbitrarily phased, nominal representative $b$. More explicitly, let $b_{\rm pos}(C)$ be the positive-root section of Lemma III.3.1, with a fixed reference-graph root $j_c$ in each component. Put $\gamma_c=b_{j_c}/|b_{j_c}|$ and define

$$
 b(C)_j=\gamma_c\,b_{\mathrm{pos}}(C)_j,
 \qquad c=j\bmod g.
\tag{V.3.2a}
$$

Reference correlations fix a nonvanishing signal on each component up to its root phase, so $b(C_0)=b$. Multiplication by the fixed component phases is an isometry and preserves the positive-root section's Lipschitz constant. No root-phase restriction is therefore imposed on the original representative. Write $a=b(C(x))$, $d=b(C(y))$, and use $p,q$ for their edge phases. Let

$f_a(p)=F_S(a u(p))$.

For all section representatives in a sufficiently small fixed compact neighborhood, two finite constants $K_1,K_2$ satisfy

$$
 \|[f_a(p)-f_a(q)]-[f_b(p)-f_b(q)]\|
 \le K_1\|a-b\|\|p-q\|,
\tag{V.3.3}
$$

$$
 \|f_a(q)-f_d(q)\|\le K_2\|a-d\|.
\tag{V.3.4}
$$

Here the subscript $b$ means the fixed nominal representative. To verify (V.3.3) directly, expand each physical coefficient into terms $a_j \overline{a_{j+\ell}}$ times a monomial in $p,\overline{p}$. The coefficient difference is $O(\|a-b\|)$ on the bounded set. The difference of a degree-$r$ unit-coordinate monomial at $p,q$ is at most the sum of its $r$ factor differences, hence at most a fixed multiple of $\|p-q\|$. Summing the finitely many terms proves (V.3.3). The same expansion without the phase difference proves (V.3.4). Thus no unproved uniform perturbation principle is hidden here.

Put $\Delta=\|F_S(x)-F_S(y)\|$. The observable calibration and its section give

$\|a-d\| \le K_C \Delta$ and $\|a-b\| \le L \rho$ for $x \in X_\rho$.

The exact decomposition and (V.3.3)--(V.3.4), with $\kappa>0$ the nominal edge lower coefficient just proved, yield

$$
 \kappa\|p-q\|
 \le (1+K_2K_C)\Delta+K_1L\rho\|p-q\|.
\tag{V.3.5}
$$

Choose a fixed positive $\rho_0$ with $K_1 L \rho_0 \le \kappa/2$. Absorb the last term. The object metric is bounded by a constant times $\|p-q\|+\|a-d\|$, so

$d(x,y)\le K \Delta$

throughout $X_{\rho_0}$. The quadratic map's direct Lipschitz bound on bounded signals provides the reverse inequality. This proves global bi-Lipschitz recovery on the full tube, including all component phases and jointly varying magnitudes/reference correlations. Its deterministic and Gaussian upper rates follow by measurable approximate residual minimization; a nonconstant smooth exact-fiber path gives the matching ordinary lower rates.

### V.3.3. Proof of the critical branch

If all retained $J$ vanish, (V.1.3) says exactly $DF_S(x^*)v=0$ for the entire mask. Thus condition (III.A3) in Theorem III.4.1 is now certified by finitely many explicit window/mask quantities. The primary channel still supplies the global cubic upper inequality. The curved critical pair stays in $C=C_0$, has signal distance of order $h$ and full-mask mean gap $O(h^3)$; the odd first derivative is zero. The straight quadratic pair $x^*\pm h v$ has *exactly identical* full observations and calibration departure $h^2 C(v)$. The proof of Theorem III.4.1 therefore applies, yielding (V.3.1), the sharp nominal cubic exponent and actual collisions in every open calibration tube.


## V.4. Minimal restoration count over any available coefficient set

Let $\Omega$ be a fixed set of allowable individual coefficient channels, containing $S$; channels are counted modulo conjugacy. Availability includes the known physical window factor and acquisition permissions. It can be all available WDD coefficients or a prescribed physical acquisition menu.

**Theorem V.4.1 (zero/one/impossible).** The minimum number of additional coefficient channels needed for a globally Lipschitz inverse on some entire calibration tube is:

- **zero** if at least one $e \in S$ has $J_e \ne 0$;
- **one** if all $e \in S$ have $J_e=0$ but at least one $e \in \Omega\setminus S$ has $J_e \ne 0$;
- **impossible within $\Omega$** if all $e \in \Omega$ have $J_e=0$.

*Proof.* The first branch is Theorem V.3.1. In the second, every single eligible nonzero $J_e$ removes the tangent kernel at **all** $g$ singular points by the character law, even if the coefficient is at a different physical lag. The proof of the stable branch applies to $S \cup {e}$. Zero added channels cannot work because of the exact collisions in every tube.

In the third branch the same fixed straight pair $x^*\pm h v$ has equal values for every coordinate in the entire available set: each coordinate is quadratic and its derivative along $v$ is zero. Therefore any subset, and even any postprocessing of all those channels, has exactly the same ambiguity. No number of allowable restorations can make the joint model identifiable on an open tube. $\square$

This is not a claim that at most one coefficient repairs an arbitrary phase-retrieval problem. It depends on a critical full-support corank-one primary cycle, observable reference calibration and a coefficient mask. It also does not count raw real detector pixels; a non-self-conjugate WDD coefficient is one complex channel with its required conjugate.


## V.5. The complete weak-pilot law at any restoring lag

Assume the second branch of Theorem V.4.1 and choose any $e \in \Omega\setminus S$ with $J_e \ne 0$; it need not have lag $t$. Let $B_e(x)=H_e(x)$ in a fixed independent real normalization, and define

$$
 F_\tau(x)=(F_S(x),\tau B_e(x)),\quad0\le\tau\le1.
$$

**Theorem V.5.1.** On a sufficiently small fixed outer tube, uniformly for small $\epsilon,\rho$ and all $\tau \in [0,1]$,

$$
 R_\tau(\epsilon,\rho)
 \asymp\min\{\epsilon/\tau,\sqrt\rho+\epsilon^{1/3}\},
\tag{V.5.1}
$$

$$
 \mathcal R_\tau(N,\rho)
 \asymp\min\{(N\tau^2)^{-1},\rho+N^{-1/3}\}.
\tag{V.5.2}
$$

At $\tau=0$ use an infinite first term. The same outer-set approximate residual estimator does not need to know $\rho$.

*Upper proof.* Theorem V.4.1 says $F_1$ has a uniformly Lipschitz inverse on the whole fixed outer tube. For $0 < \tau\le 1$, its Euclidean norm satisfies

$$
 \|F_\tau(x)-F_\tau(y)\|\ge
 \tau\|F_1(x)-F_1(y)\|.
$$

This gives the upper bound $C \Delta/\tau$. The old critical joint bound also applies since the old data are included. Both bounds hold for the same estimator, so take their minimum. Gaussian expected-square bounds use the fixed-dimensional Gaussian second and $2/3$ moments, giving both terms in (V.5.2).

*Lower proof.* The old nominal curved pair has distance $\Theta(h)$, old mean gap $O(h^3)$ and any fixed quadratic pilot gap $O(h)$. Use $h=c \min\{\epsilon^{1/3},\epsilon/\tau\}$ for deterministic observations, or $h=c \min\{N^{-1/6},(\sqrt{N}\tau)^{-1}\}$ for Gaussian ones. The exact straight pair has zero old mean gap, calibration departure $c_v h^2$, signal distance $2h\|v\|$, and **exact** pilot difference $2h J_e$. Use $h=c \min\{\sqrt{\rho},\epsilon/\tau\}$ or $h=c \min\{\sqrt{\rho},(\sqrt{N}\tau)^{-1}\}$. These give respectively the two parts of the lower bound. The identity

$\max\{\min(a,c),\min(b,c)\}=\min\{\max(a,b),c\}$

and $\max(a,b) \le a+b \le 2 \max(a,b)$ combine them into (V.5.1)--(V.5.2). The same Gaussian two-point argument as in Theorem I.6.3 applies to randomized estimators. $\square$

For a separately acquired pilot average with $M\le N$ independent Gaussian exposures, use the fixed orthonormal real or whitened coefficient convention of Section III.6 and normalize by $\tau=\sqrt{M/N}$ to obtain the order

$\min\{M^{-1},\rho+N^{-1/3}\}$.

If instead a proposed coefficient has $J_e=0$, the straight collisions remain exact after restoring it. For all bounded strengths $\tau\le 1$, the curved-pair first derivative is still zero and its full augmented separation remains $O(h^3)$. Its addition therefore leaves both old risk orders unchanged up to fixed-system constants. This distinguishes coefficients that restore the missing tangent information from coefficients that leave it unobserved.


## V.6. A single real Fourier quadrature: exact phase criterion and optimal tangent sensitivity

This strengthens the restoration statement for one specified coefficient. It does **not** extend the coefficient-mask character law to arbitrary real linear combinations across physical lags.

Assume the current mask is in the critical branch of Theorem V.3.1: all its retained $J$ vanish. Select one available omitted coefficient $e=(\ell,k)$ with $J_e \ne 0$, and first suppose its conjugacy orbit has two elements. Thus the independent orthonormal real Fourier coordinates for that orbit are $\sqrt{2} \Re H_e$ and $\sqrt{2} \Im H_e$. For a chosen phase $\theta$ define the single real statistic

$$
 B_\theta(x)=\sqrt2\operatorname{Re}(e^{-i\theta}H_e(x)).
\tag{V.6.1}
$$

The factor $\sqrt{2}$ is the real-isometric Fourier normalization, not an extra measurement. Under unit-variance real white raw-intensity noise, the noise in (V.6.1) has variance one: it is a unit-vector rotation of the orthonormal cosine and sine statistics. Since the coefficient orbit is omitted from the old mask, this statistic is orthogonal to the old retained real Fourier coordinates. It can alternatively be obtained from an independent pilot acquisition with the corresponding fixed covariance normalization.

Put

$$
 L=\frac{g}{\gcd(g,\ell)},\qquad
 Q=\frac{L}{\gcd(L,2)},\qquad
 \phi=\arg J_e.
\tag{V.6.2}
$$

The symbols $Q$ and $q=t^{-1}\bmod g$ used earlier are different; $Q$ counts projective phase directions. For $\ell=0\bmod g$, use $\gcd(g,0)=g$, so $L=Q=1$ (although in the present reference-component setting such a lag has zero tangent derivative and cannot be the selected nonzero $J_e$). Define the finite bad-phase grid, modulo $\pi$, by

$$
 \mathcal B_e=
 \left\{\phi+\frac\pi2+\frac{j\pi}{Q}\pmod\pi:
                  j=0,\ldots,Q-1\right\}.
\tag{V.6.3}
$$

### V.6.1. Exact success and failure phases

**Theorem V.6.1 (necessary and sufficient scalar restoration phase).** The single real statistic $B_\theta$ repairs the entire nominal fiber and some entire positive-radius true calibration tube if and only if

$$
 \theta\notin\mathcal B_e\pmod\pi.
\tag{V.6.4}
$$

For every such fixed good phase, the restored map $(F_S,B_\theta)$ is globally bi-Lipschitz on a sufficiently small fixed tube. If $\theta$ is bad, every positive-radius calibration tube contains a pair of distinct non-phase-equivalent signals with identical values of **both** the complete old mask and the new scalar statistic.

*Proof.* At the primary singular point indexed by $\omega\in\mu_g$, Lemma V.2.2 gives the scalar derivative

$$
 j_\theta^{(\omega)}
 =\sqrt2\operatorname{Re}(e^{-i\theta}\omega^{q\ell}J_e).
\tag{V.6.5}
$$

Because $q$ is coprime to $g$, the numbers $\omega^{q \ell}$ run through all $L$th roots of unity. Their directions modulo sign, equivalently modulo angle $\pi$, are exactly $Q$ equally spaced directions with spacing $\pi/Q$: for even $L$ antipodal roots pair up, while for odd $L$ multiplication by two permutes residues modulo $L$. Therefore one of (V.6.5) vanishes precisely for the grid (V.6.3).

If (V.6.4) holds, the scalar derivative is nonzero on the unique real tangent kernel at **each** of the $g$ primary singular points. Away from those points the primary differential is already injective. Thus the augmented nominal map is an immersion and remains globally injective by its primary part. The explicit local Taylor, distant-pair cubic, and full-tube perturbation/absorption proof in Sections V.3.1--V.3.2 applies verbatim to this real-valued extra channel, giving its global bi-Lipschitz inverse.

If $\theta$ is bad, choose a root $\omega_0$ at which (V.6.5) vanishes. Let $x_0$ be the corresponding critical physical signal and $v_0=i \beta x_0$, adjusted by a global-phase tangent so $\langle x_0,v_0\rangle=0$. Every old retained coefficient has zero derivative there by the critical-branch hypothesis and the character law; the chosen scalar statistic has zero derivative by construction. Both are real quadratic maps. Consequently

$$
 (F_S,B_\theta)(x_0+h v_0)
 =(F_S,B_\theta)(x_0-h v_0)
$$

exactly for all real $h$. Their common calibration is $C_0+h^2 C(v_0)$ and their quotient distance is $2|h| \|v_0\|$ for sufficiently small $h$. Thus they lie in every prescribed positive-radius tube after choosing a sufficiently small nonzero $h$, proving the necessity and the stronger exact nonidentifiability statement. $\square$

### V.6.2. Optimal critical tangent sensitivity

**Theorem V.6.2 (best worst-singular-point tangent sensitivity).** For the unnormalized real projection,

$$
 \max_\theta\min_{\omega\in\mu_g}
 \left|\operatorname{Re}(e^{-i\theta}\omega^{q\ell}J_e)\right|
 =|J_e|\sin\left(\frac\pi{2Q}\right).
\tag{V.6.6}
$$

For the orthonormal statistic (V.6.1) the value is multiplied by $\sqrt{2}$. The optimizing phases are exactly the midpoints of the equally spaced bad grid (V.6.3), modulo $\pi$:

$$
 \theta=\phi+\frac\pi2+
         \frac{(j+1/2)\pi}{Q}\pmod\pi,
 \qquad j=0,\ldots,Q-1.
\tag{V.6.7}
$$

*Proof.* For any angle $\alpha$, $|\cos\alpha|$ equals the sine of its distance, on the circle of circumference $\pi$, from $\pi/2\bmod\pi$. Using the equally spaced projective directions just established,

$$
 \min_{\omega\in\mu_g}
 |\operatorname{Re}(e^{-i\theta}\omega^{q\ell}J_e)|
 =|J_e|\sin\bigl(\operatorname{dist}_{\mathbb R/\pi\mathbb Z}
                         (\theta,\mathcal B_e)\bigr).
$$

The distance to $Q$ equally spaced points is at most half their spacing, namely $\pi/(2Q)$, with equality precisely at the gap midpoints. Sine is increasing on $[0,\pi/2]$; this proves (V.6.6)--(V.6.7), including $Q=1$. $\square$

The speed vector $\beta$ in this optimization is fixed throughout the root orbit. Its object tangent norm is also the same at every root, since the object magnitudes are unchanged. Thus normalization by that common tangent norm merely scales (V.6.6). Nevertheless (V.6.6) optimizes **only this worst critical tangent sensitivity**. It is not an optimization theorem for the global inverse Lipschitz coefficient, the best finite-noise risk constant, or the entire acquisition design. Different channels, nonsingular points and distant pairs can control those other quantities.

### V.6.3. Joint uncertainty/noise law for the scalar pilot

Fix any phase satisfying (V.6.4), and observe

$$
 F_{\tau,\theta}(x)=(F_S(x),\tau B_\theta(x)),
 \qquad0\le\tau\le1.
$$

**Corollary V.6.3 (joint scalar-pilot risk).** On a sufficiently small fixed outer tube, uniformly over small $\rho,\epsilon$ and all such strengths,

$$
 R_{\tau,\theta}(\epsilon,\rho)
 \asymp\min\{\epsilon/\tau,\sqrt\rho+\epsilon^{1/3}\},
\tag{V.6.8}
$$

$$
 \mathcal R_{\tau,\theta}(N,\rho)
 \asymp\min\{(N\tau^2)^{-1},\rho+N^{-1/3}\}.
\tag{V.6.9}
$$

The constants and outer radius may depend on the fixed good $\theta$; they are not asserted uniform as $\theta$ approaches the bad grid.

*Proof.* Theorem V.6.1 gives a globally Lipschitz inverse for $F_{1,\theta}$ on the outer tube, and

$\|F_{\tau,\theta}(x)-F_{\tau,\theta}(y)\| \ge \tau \|F_{1,\theta}(x)-F_{1,\theta}(y)\|$.

This yields the $\Delta/\tau$ upper bound. Ignoring the pilot gives the preceding critical joint upper bound, and both apply to the same fixed-outer-set measurable approximate residual estimator. Taking expected squared bounds in the Gaussian experiment gives both upper terms in (V.6.9).

The nominal curved critical pair has object distance $\Theta(h)$, old gap $O(h^3)$ and scalar gap $O(h)$. The straight critical pair has old gap zero, calibration drift $c_v h^2$, object distance $\Theta(h)$ and scalar gap exactly $2h j_\theta$ at the chosen root. Choosing $h$ by the minima used in Theorem V.5.1 gives the two matching lower terms; the elementary maximum/minimum identity combines them into (V.6.8)--(V.6.9). The Gaussian proof bounds $N(h^6+\tau^2 h^2)$ for the curved pair and $N \tau^2 h^2$ for the straight pair, followed by the two-point testing bound. Only one real pilot-noise coordinate is added, so the finite Gaussian moments and constants remain fixed. $\square$

With an independent scalar pilot average based on $M\le N$ additive-Gaussian exposures, $\tau=\sqrt{M/N}$ yields the same order $\min\{M^{-1},\rho+N^{-1/3}\}$. Therefore, in the stated full-support critical architecture and given any available nonzero $J_e$, **one real Fourier statistic** is sufficient and is minimal among additional real scalar statistics: zero cannot remove the old exact collision. It is not necessary to acquire both quadratures of the complex coefficient.

If $\theta$ belongs to the bad grid, the exact collision above persists for every $\tau$. At that missed singular point the odd curved-pair difference of the scalar quadratic observation also has first derivative zero and is $O(h^3)$. Hence, for all bounded strengths $\tau\le 1$, the old rates $\sqrt{\rho}+\epsilon^{1/3}$ and $\rho+N^{-1/3}$ remain the matching minimax orders. This is an exact success/failure phase criterion, not merely a sufficient choice of a favorable quadrature.

### V.6.4. Self-conjugate coefficient convention

If the selected Fourier coefficient is itself fixed by conjugacy, it is already a real orthonormal coordinate and should **not** be multiplied by $\sqrt{2}$. Its possible character factors are real signs, so every nonzero derivative has the same absolute value at all roots. One real observation then repairs every root directly. An arbitrary rotated $\Re(e^{-i\theta}H_e)$ is just a scalar rescaling of that real observation, not a freely rotatable two-dimensional Fourier direction. The phase optimization (V.6.6) has the corresponding $Q=1$ interpretation, but the normalization and acquisition statement must use this one-dimensional convention.

### V.6.5. Changing the known probe window

“Impossible within the current available coefficient set” in Theorem V.4.1 holds with that physical acquisition menu fixed. If an additional *known* window may be used, a two-point window provides a repair even when the original window has no useful available coefficient.

Indeed all Fourier rows of the primary-lag coefficient map together have full column rank: before the DFT, its $g$ columns have disjoint nonempty supports and nonzero entries $b_j \overline{b_{j+t}}$. Thus some full primary-lag Fourier row $a_k$ satisfies $a_k z \ne 0$, even if the original window masks it intrinsically. Choose the extra known window $w'=e_0+2e_t$. Since $g\ge 3$ and $t$ is invertible modulo $g$, $2t$ cannot vanish modulo $n$; otherwise it would vanish modulo $g$ and imply $g$ divides 2. Therefore $D_t^{w'}=2e_0$ and $G'_t(k)=2$ at every frequency. The chosen previously unavailable signal coefficient now has a nonzero observed critical derivative. A good quadrature from Theorem V.6.1 supplies one real pilot statistic and the same risk law.

This remark changes the allowed window acquisition and is not a contradiction of the fixed-menu impossibility branch. It concerns a known additional probe and its retained statistic; it does not solve unknown-window calibration or count the number of raw detector pixels needed to form that statistic.

## V.7. Boundaries, including an actual failure for cross-lag mixing

### V.7.1. Why the full-support restriction is present

If $z$ has zero coordinates, a tangent-kernel vector has zeros there and does not restrict the corresponding phases. The singular locus need not be the finite orbit (V.2.1). For example, for $g=4$ and $z=(2,1,1,0)$, the critical singular points include the continuum

$$
 p(\eta)=(\eta,-\eta,-\eta,\eta^{-3}),\quad\eta\in\mathbb T.
$$

This follows directly from the tangent characterization. The finite root-orbit proof is therefore unavailable. As a concrete reduced-model illustration, at $t=1$, $b=(1,1,1,1)$, the component lifts are $(1,\eta^{-1},-\eta^{-2},\eta^{-3})$ and one may take $\beta=(0,-2,-1,0)$. The lag-two zero-frequency derivative is $3i(\eta^{-2}-\eta^2)$, which vanishes at some singular points and not others. This example uses an abstract primary projection with kernel $\mathbb C(2,1,1,0)$; it is not asserted to realize that primary projection as a four-point WDD frequency mask. Its role is to show precisely which geometric step fails without full support. Theorems V.3.1, V.4.1, and V.5.1 do not cover kernels with zero coordinates.

### V.7.2. Why arbitrary mixing across lags is excluded

There is a counterexample inside the original nine-point physical system. Let $\omega=e^{2\pi i/3}$. Its two available omitted channels $H_{1,3}$ and $H_{2,6}$ have nonzero derivatives $j_1,j_2$ at the chosen critical point. Under the other root $\omega$, their derivatives become $\omega j_1$ and $\omega^2 j_2$, respectively. Form the mixed complex auxiliary observation

$$
 B=H_{1,3}-\omega^{-1}(j_1/j_2)H_{2,6}.
\tag{V.7.1}
$$

Its derivative at the base point is $j_1(1-\omega^{-1}) \ne 0$, while its derivative at the root-shifted singular point is

$\omega j_1 - \omega^{-1}(j_1/j_2) \omega^2 j_2 = 0$.

Thus a nonzero derivative at one checked point does **not** certify that this cross-lag mixed observation repairs every singular point. The primary map remains injective, but the augmented map has a tangent kernel at the missed point and exact nearby quadratic collisions in true calibration tubes. A full coefficient mask retains each coefficient separately, preventing this cancellation. Full-support alone does not justify treating an arbitrary linear observation of multiple lags as one coefficient. Part VI supplies a different finite test for arbitrary real mixtures by checking every global collision and every tangent defect of its stated primary class.

### V.7.3. Other scope distinctions

- The window is known and the object is nonvanishing. Neither blind window recovery nor signals with zeros are covered.
- Entire physical coefficient masks are allowed, including any number of other lags, but the specified primary map must meet the full-support corank-one critical assumptions.
- The global primary injectivity theorem is essential. A differential certificate alone would not rule out distant exact collisions in an otherwise noninjective model.
- A nonzero derivative certifies the existence of positive Lipschitz constants; the constants can deteriorate as a selected $J$ tends to zero. No uniform lower constant over a family of changing masks/windows is asserted.
- Gaussian noise means an explicitly retained real Fourier observation after unitary transformation of additive Gaussian raw-intensity noise, or an equivalent fixed known covariance. It is not a photon-count theorem.
- The pilot budget statement concerns $M\le N$ and does not claim faster estimation of every calibration coordinate from a single overwhelmingly precise pilot channel.


## V.8. An infinite local-window family with a single real cross-lag repair

### V.8.1. Raw measurement units and conventions

For a length-$g$ signal $x$ and known window $w$, with indices modulo $g$, use

$$
 I_x(r,k)=\left|\sum_{j=0}^{g-1}x_j\overline{w_{j-r}}
                        \omega_g^{-kj}\right|^2,
 \qquad \omega_g=e^{2\pi i/g}.
 \tag{V.8.1}
$$

Write $D_t^x(j)=x_j\overline{x_{j+t}}$, and use the unnormalized one-dimensional DFT. Define

$$
 H_x(t,\ell)=\frac1g\sum_{r,k}I_x(r,k)\omega_g^{-kt-\ell r},
 \qquad G_t(\ell)=\widehat{D_t^w}(\ell).
$$

Direct expansion and summation over $k$ give

$$
 H_x(t,\ell)=\widehat{D_t^x}(\ell)\overline{G_t(\ell)},
 \qquad H_x(-t,-\ell)=\overline{H_x(t,\ell)}.
 \tag{V.8.2}
$$

The transform $U:I\mapsto H$ is unitary for the Frobenius norm: it is the $g\times g$ two-dimensional unnormalized DFT multiplied by $1/g$. Since $I$ is real, $H$ occupies its conjugate-symmetric real subspace. A conjugate coefficient pair has two real degrees of freedom. Equivalently, $\sqrt2\Re H(t,\ell)$ and $\sqrt2\Im H(t,\ell)$ give orthonormal real measurement coordinates for a non-self-conjugate pair.

A mask below means retaining specified Fourier linear combinations of the full raw intensity array and discarding the other combinations. It is an intentional erasure mask, not an assertion that fewer detector pixels were acquired. Window zeros and intentionally discarded coefficients are distinguished throughout.


### V.8.2. An infinite local-window family

Let

$$
 g=2k+1\ge5,\qquad a=g-1=2k,\qquad
 r=a^{-1/2},\qquad h=a^{1/2}.
$$

Take the full, nonvanishing nominal magnitudes

$$
 b=(r,r,h,r,h,\ldots,r,h)
 \tag{V.8.3}
$$

and the real three-site local window

$$
 w=(1,2,4,0,\ldots,0).
 \tag{V.8.4}
$$

For $z=\omega_g^{-\ell}$,

$$
 G_0(\ell)=1+4z+16z^2,\qquad
 G_1(\ell)=2+8z,\qquad G_2(\ell)=4.
 \tag{V.8.5}
$$

Thus $|G_0|\ge11$, $|G_1|\ge6$, and $|G_2|=4$ at every frequency. The negative lags are their conjugate-consistent partners. All other lags have zero window overlap. These formulas also hold when $g=5$: the positive and negative lag-two diagonals are distinct modulo 5, and the three-site support produces no additional positive lag-two term.

The base mask retains all lag-zero coefficients and all lag-one and lag-minus-one coefficients except frequency zero:

$$
 \mathcal K_B=
 \{(0,\ell):\ell\in\mathbb Z_g\}
 \cup\{(1,\ell),(-1,\ell):\ell\ne0\}.
 \tag{V.8.6}
$$

In particular, it intentionally deletes both lag-one DC partners and all available lag-two and lag-minus-two coefficients. The latter are physically available because $G_2$ never vanishes; their erasure is part of the experiment.

Let $B(x)$ denote the retained $H$-array, represented by any orthonormal real coordinates on its conjugate-symmetric subspace. The lag-zero portion has $g$ real degrees of freedom; the lag-plus/minus-one portion has $2(g-1)$. Thus $B$ has $3g-2$ real observation coordinates. Full magnitudes are measured by the lag-zero data, not silently provided by a noiseless external oracle when considering the ambient tube.


### V.8.3. Exact calibrated fiber and its singular points

On the nominal fiber $|x_j|=b_j$, write $x_j=b_ju_j$ with $u\in\mathbb T^g$, modulo common phase. Set

$$
 p_j=u_j\overline{u_{j+1}},\qquad
 P_g=\{p\in\mathbb T^g:\prod_jp_j=1\}.
$$

The edge map is a bijection modulo the common phase. Equation (V.8.3) gives

$$
 D_1^b=(1/a,1,\ldots,1).
$$

After dividing the available lag-one coefficients by their known nonzero window factors, the variable observations are

$$
 A_0p=\left(\sum_{j=0}^{g-1}d_jp_j\omega_g^{-\ell j}\right)_{
                      \ell=1}^{g-1},
 \qquad d=(1/a,1,\ldots,1).
 \tag{V.8.7}
$$

Since precisely the DC row is missing,

$$
 \ker A_0=\mathbb C z,\qquad z=(a,1,\ldots,1).
 \tag{V.8.8}
$$

Its largest modulus $a$ equals the sum of the other $g-1$ moduli. By Theorem I.2.1, $A_0$ is globally injective on $P_g$, has a global cubic inverse bound, and has no larger inverse Hölder exponent than $1/3$. Multiplication by the fixed nonzero $G_1$ factors and addition of constant lag-zero data preserve these properties. Thus $B$ is injective on the nominal magnitude fiber but critically non-Lipschitz there.

Its only singular phase configurations are the $g$ points

$$
 p^{(l)}=\zeta^l p^*,\quad
 p^*=(1,-1,\ldots,-1),\quad
 \zeta=e^{2\pi i/g},\quad 0\le l < g.
 \tag{V.8.9}
$$

Here $g$ is odd, so the product of $p^*$ is one. To check completeness directly, a tangent vector to $P_g$ is $ip\circ c$ for real $c$ with $\sum_jc_j=0$. If it is a nonzero vector of $\ker A_0$, the absolute values of $c$ are proportional to $(a,1,\ldots,1)$. Since $a=g-1$, cancellation of the real $c_j$ forces the largest coordinate to have the opposite sign to every other coordinate; the reverse sign yields the same tangent line. The phases of $p$ must therefore have the pattern of $p^*$, up to a common scalar. The product-one condition restricts this scalar to the $g$ roots in (V.8.9). At each such point the null tangent has real dimension one.

A lift of $p^*$ in the gauge $u_0=1$ is

$$
 u^*=(1,1,-1,1,-1,\ldots,-1),\qquad x^*=b\circ u^*.
$$

Put

$$
 \beta_0=0,\qquad \beta_j=j-g\quad(1\le j < g),\qquad
 v=i\beta\circ x^*.
 \tag{V.8.10}
$$

Then $\beta_j-\beta_{j+1}=(a,-1,\ldots,-1)_j$. The $g$ corresponding lifts are

$$
 x_j^{(l)}=\zeta^{-lj}x_j^*,\qquad
 v_j^{(l)}=i\beta_jx_j^{(l)}.
 \tag{V.8.11}
$$

They have the same nonvanishing nominal magnitudes.


### V.8.4. Exact ambiguities in every positive calibration tube

Define the genuine magnitude tube

$$
 \mathcal T_\rho=
 \{x\in\mathbb C^g:\max_j||x_j|-b_j|\le\rho\}/\mathbb T,
 \qquad 0 < \rho < \min_j b_j.
 \tag{V.8.12}
$$

This is a neighborhood allowing all $g$ magnitudes to vary; it is not a thickening by a common scale alone. It has real dimension $2g-1$, whereas the exact nominal fiber has dimension $g-1$. Here the reference lag may be taken as $s=0$, so $C(x)=(|x|^2,|x|^2)$. On a fixed nonvanishing neighborhood, the amplitude-tube radius in (V.8.12) and the Euclidean squared-magnitude calibration radius of Section V.1 bound each other up to constants depending on the fixed family member. Therefore the joint orders proved above transfer to these amplitude tubes after a fixed change of constants. More explicitly, with $b_{\min}=\min_jb_j$, $b_{\max}=\max_jb_j$, and a fixed outer radius $\rho_0$,

$$
X_{\sqrt2\,b_{\min}\rho}\subseteq\mathcal T_\rho
\subseteq X_{\sqrt{2g}(2b_{\max}+\rho_0)\rho},
\qquad 0\le\rho\le\rho_0.
$$

The right inclusion follows from $\bigl||x_j|^2-b_j^2\bigr|\le(2b_{\max}+\rho_0)\rho$ and the Euclidean norm of the duplicated magnitude vector. For the left inclusion, $|x_j|+b_j\ge b_{\min}$ gives $\bigl||x_j|-b_j\bigr|\le\|C(x)-C_0\|/(\sqrt2b_{\min})$.

For the vector in (V.8.10),

$$
 D(D_0)_{{x^*}}[v]=0,\qquad
 D(D_1)_{{x^*}}[v](j)
   =i(\beta_j-\beta_{j+1})D_1^{x^*}(j)=i
 \tag{V.8.13}
$$

at every $j$. The lag-one derivative is a constant sequence, so its only Fourier component is precisely the omitted DC coefficient. Hence $DB(x^*)[v]=0$.

The quadratic nature of the actual intensity measurements turns this differential null direction into exact finite collisions. Set

$$
 x^\pm(t)=x^*\pm tv=x^*\circ(1\pm it\beta).
 \tag{V.8.14}
$$

The two signals have exactly the same magnitudes,

$$
 |x_j^+(t)|^2=|x_j^-(t)|^2=b_j^2(1+t^2\beta_j^2),
 \tag{V.8.15}
$$

and exactly

$$
 D_1^{x^+(t)}(j)-D_1^{x^-(t)}(j)=2it
 \tag{V.8.16}
$$

at every $j$. Consequently

$$
 B(x^+(t))=B(x^-(t))
 \tag{V.8.17}
$$

for every real $t$, not merely to a finite Taylor order. The signals are not equivalent modulo common phase when $t\ne0$: their coordinate-zero ratio is one, while $\beta$ is nonconstant and their other coordinate ratios differ. Since their magnitude perturbations in (V.8.15) are $O(t^2)$, both belong to every fixed positive tube $\mathcal T_\rho$ for all sufficiently small nonzero $t$. Thus $B$ is noninjective on every genuine positive-radius magnitude tube, despite its globally injective critical behavior on the exact nominal fiber.

Subtracting the energy mean from $\beta$ does not change any derivative in (V.8.13), because the added vector is a common-phase tangent annihilated by every intensity measurement. This optional centering gives a convenient quotient-distance formula. If $\sum_jb_j^2\beta_j=0$, $S_0=\sum_jb_j^2$ and $S_2=\sum_jb_j^2\beta_j^2$, then for $t^2S_2 < S_0$,

$$
 \min_{|\eta|=1}\|x^+(t)-\eta x^-(t)\|
 =2|t|\sqrt{S_2}.
 \tag{V.8.18}
$$

Indeed the two squared norms are $S_0+t^2S_2$ and their Hermitian inner product is the positive real number $S_0-t^2S_2$. Without centering, put $S_1=\sum_jb_j^2\beta_j$; the leading squared quotient distance is $4t^2(S_2-S_1^2/S_0)+O(t^4)$, which is also nonzero because $\beta$ is nonconstant.


### V.8.5. One cross-lag coefficient repairs all singularities

The pilot coefficient is the already physically available lag-two DC value. In phase coordinates it is not an additional linear row acting on $p$:

$$
 \widehat{D_2^x}(0)
 =\sum_j b_jb_{j+2}p_jp_{j+1}
 \quad\text{on the nominal fiber}.
 \tag{V.8.19}
$$

More generally, for nonvanishing $x$,

$$
 D_2^x(j)=\frac{D_1^x(j)D_1^x(j+1)}{|x_{j+1}|^2}.
$$

Thus the cross-lag pilot uses a quadratic coupling of consecutive cycle phases, together with physical amplitudes; it is not merely a new complex linear $p$-row with nonzero dot product against $z$.

**Lemma V.8.1 (exact cross-lag pilot derivative).**

$$
 D\widehat{D_2}_{x^*}(0)[v]=-ig(g-2),\qquad
 DH_{x^*}(2,0)[v]=-4ig(g-2).
 \tag{V.8.20}
$$

*Proof.* The lag-two phase derivative is

$$
 i\sum_j(\beta_j-\beta_{j+2})x_j^*\overline{x_{j+2}^*}.
$$

For $j=0$ and $j=g-1$, the phase difference is $g-2$ and the product $x_j^*\overline{x_{j+2}^*}$ is $-1$. At each of the $k$ odd indices $1,3,\ldots,g-2$ the product is $1/a$; at each of the $k-1$ interior even indices it is $a$. The phase difference at every such interior index is $-2$. The sum without $i$ is therefore

$$
 -2(g-2)-2\left(\frac{k}{a}+(k-1)a\right)
 =-(2k+1)(2k-1)=-g(g-2).
$$

Equation (V.8.5) gives the additional factor $G_2(0)=4$ in raw $H$ units. $\square$

At the other critical configurations, (V.8.11) gives

$$
 DH_{x^{(l)}}(2,0)[v^{(l)}]
 =-4ig(g-2)\zeta^{2l}\ne0.
 \tag{V.8.21}
$$

Consequently retaining $H(2,0)$ and its conjugate partner repairs every critical tangent direction.

In fact, **one real orthonormal Fourier statistic is enough** for every odd $g$ in this family. Define

$$
 J(x)=\sqrt2\,\operatorname{Im}H_x(2,0)
 =-\frac{\sqrt2}{g}\sum_{r,k}I_x(r,k)\sin(4\pi k/g).
 \tag{V.8.22}
$$

Its coefficient vector in the original real intensity array has Euclidean norm one, because

$$
 \frac2{g^2}\sum_{r,k}\sin^2(4\pi k/g)=1.
$$

It is orthogonal to all base-mask coordinates. Its critical derivatives are

$$
 DJ_{x^{(l)}}[v^{(l)}]
 =-4\sqrt2\,g(g-2)\cos(4\pi l/g).
 \tag{V.8.23}
$$

For odd $g$ none of these cosines is zero. Since multiplication by $2$ permutes the residues modulo $g$,

$$
 \min_{0\le l < g}|\cos(4\pi l/g)|
 =\sin\frac{\pi}{2g}>0.
 \tag{V.8.24}
$$

The displayed minimum is an exact, nonvanishing transversality certificate for a single additional real statistic in raw intensity units. It is not a singular-value bound for unit-normalized parameter tangents, since $v^{(l)}$ has its specified, nonunit norm. Here $Q=g$ in Theorem V.6.2, and the chosen imaginary quadrature attains that theorem's optimal worst critical tangent sensitivity for this coefficient. This does not identify the best global inverse Lipschitz coefficient.


### V.8.6. Repair of an entire genuine magnitude tube

Set $Q(x)=(B(x),J(x))$. On the nominal magnitude fiber, $Q$ is globally injective because $B$ already is. Its ambient differential, modulo the global phase direction, is injective at every nominal point:

* If $DQ_x[v]=0$, the complete lag-zero data and nonvanishing $G_0$ imply $D|x_j|^2[v]=0$ for every $j$. Since all $x_j$ are nonzero, $v=i\beta\circ x$ for some real $\beta$.
* At nonsingular phase configurations, the base map already forces $\beta$ to be a common constant.
* At one of the $g$ critical phase configurations, the base tangent kernel modulo the common constant is the one-dimensional span in (V.8.10)--(V.8.11). Equations (V.8.23)--(V.8.24) eliminate it.

This yields the following full local-neighborhood assertion, without assuming exact calibration side channels:

**Proposition V.8.2 (whole-tube repair by one real statistic).** For every fixed odd $g\ge5$ there exists $\rho_g>0$ such that $Q$ is globally bi-Lipschitz on the full magnitude tube $\mathcal T_{\rho_g}$ in the signal quotient Euclidean metric.

*Proof.* Fix the global gauge $x_0>0$ real. This is a single smooth chart on a neighborhood of the nominal fiber because $b_0>0$. The nominal fiber $K$ is compact in this chart. The real differential of $Q$ has rank $2g-1$ at every point of $K$, as proved above, so its least singular value has a positive minimum on $K$. Continuity of the differential gives a neighborhood on which that least singular value remains bounded below. Uniform continuity of the differential, together with the first-order Taylor remainder estimate, supplies a common radius $d_0>0$ and $c>0$ such that

$$
 \|Q(x)-Q(y)\|\ge c\|x-y\|
$$

for all nearby-chart pairs at distance below $d_0$ in a sufficiently small neighborhood of $K$. More explicitly, compare $DQ$ at one endpoint with the integral of the differential along their segment; choosing a common remainder bound smaller than half the minimum singular value proves this local pairwise inequality.

For pairs on $K$ separated by at least $d_0/2$, compactness and injectivity give a positive minimum output distance. Continuity preserves a positive lower bound for all sufficiently near-$K$ pairs that are separated by at least $d_0$. The chart neighborhood may now be reduced to contain a closed tube of positive magnitude radius. Combining the near-pair estimate and the separated-pair estimate proves a global lower Lipschitz bound there. The forward Lipschitz bound follows from the bounded derivative on this compact tube.

Finally the gauge-chart distance and the signal quotient distance are uniformly equivalent when $|x_0|$ is bounded below and the signal norm is bounded above. One direction follows from using the gauge phase; the other follows by aligning two signals optimally and correcting their coordinate-zero phases, whose correction is bounded by their coordinate-zero discrepancy divided by that positive lower bound. Thus the bounds transfer to the quotient metric. $\square$

This proposition proves a positive-radius tube exists; no explicit largest radius or dimension-uniform conditioning is claimed. The window, mask, all singular points, and their pilot transversality have explicit analytic formulas. An admissible numerical or algebraically certified radius can subsequently be obtained from the full finite measurement map; a broad unverified radius is not supplied here.

The addition is minimal as a count of new real statistics: zero additions fail on every positive tube by (V.8.17), while the one statistic in (V.8.22) succeeds on a sufficiently small positive tube. This statement is for this fixed base mask and family, not a universal lower bound for arbitrary ptychographic masks.

**Corollary V.8.3 (uniform uncertainty and real-pilot laws for the family).** For each fixed odd $g\ge5$, uniformly over sufficiently small $\rho,\epsilon$ and $0\le\tau\le1$, the base experiment and the experiment augmented by $\tau J$ satisfy

$$
R_B(\epsilon,\rho)\asymp\sqrt\rho+\epsilon^{1/3},
\qquad \mathcal R_B(N,\rho)\asymp\rho+N^{-1/3},
$$

$$
R_{B,\tau J}(\epsilon,\rho)
\asymp\min\{\epsilon/\tau,\sqrt\rho+\epsilon^{1/3}\},
\qquad
\mathcal R_{B,\tau J}(N,\rho)
\asymp\min\{(N\tau^2)^{-1},\rho+N^{-1/3}\}.
$$

*Proof.* Equations (V.8.7)--(V.8.8) give a full-support critical primary map; (V.8.13) proves that every retained base coefficient has zero critical derivative. The physical coefficient at $(2,0)$ has nonzero derivative by Lemma V.8.1, and its selected real quadrature misses no singular point by (V.8.23)--(V.8.24). Apply Theorem V.3.1 and Corollary V.6.3, then use the local equivalence of the two calibration radii established after (V.8.12). The Gaussian model uses the orthonormal real transform coordinates and independent pilot noise as specified below. $\square$


### V.8.7. Fixed-tube weak-pilot experiment

Fix a tube on which $Q$ is bi-Lipschitz and consider the explicitly defined real Gaussian experiment

$$
 Y_B=B(x)+N^{-1/2}Z_B,\qquad
 Y_J=\tau J(x)+N^{-1/2}Z_J,\qquad 0 < \tau\le1,
 \tag{V.8.25}
$$

with independent standard real Gaussian noises in the orthonormal coordinates. Equivalently, the unscaled pilot $J$ is observed with variance $1/(N\tau^2)$. For each fixed $g$ and tube, its full-signal squared quotient minimax risk has order

$$
 \min\{1,(N\tau^2)^{-1}\}.
 \tag{V.8.26}
$$

For the upper bound, $(B,\tau J)$ has a lower Lipschitz coefficient at least $\tau$ times that of $Q$; a measurable approximate minimum-residual estimator gives $O(1/(N\tau^2))$, and compact diameter gives $O(1)$. For a matching lower bound, use the centered exact base-collision family (V.8.14) in a fixed small interval $|t|\le t_0$ lying inside the tube. Since every measurement is quadratic,

$$
 J(x^+(t))-J(x^-(t))=2t\,DJ_{x^*}[v],
$$

with the nonzero derivative in (V.8.23), while the quotient separation is a fixed positive multiple of $|t|$ by (V.8.18). Choosing $|t|$ proportional to $\min(t_0,1/(\sqrt N\tau))$ keeps the two Gaussian laws a bounded total-variation distance apart, yielding the lower order in (V.8.26). Constants depend on $g$ and the chosen positive tube radius.

The noise qualification is essential: $\tau$ in (V.8.25) means actual reduced pilot information, such as smaller precision or attenuation before a noise source of fixed variance. Merely multiplying a retained statistic and its existing noise by $\tau$ in software does not reduce information and cannot create this risk penalty. Under isotropic Gaussian noise directly on the full raw array followed by the orthonormal mask, the natural unattenuated case is $\tau=1$. No photon-counting or Poisson assertion is made.


## V.9. A natural window zero in the full three-point intensity experiment

The following distinct, full-support window shows that calibration-tube ambiguity need not always be caused by an artificial mask. It is not the window of the original nine-point example, whose unmasked observations retain additional information. Bartusel [3, Theorem 4.1.1] already gives the all-signal full-STFT nonvanishing-window-ambiguity criterion in dimensions two and three. The example below does not claim a first full-data nonuniqueness result. It exhibits a nonvanishing nominal critical fiber that remains globally injective, while every positive true-calibration tube contains exact collisions; the same construction also realizes the matching joint risk orders.

Take $g=3$, $\omega=e^{2\pi i/3}$,

$$
 w=(2,-1,2),\qquad b=(1,1,2).
 \tag{V.9.1}
$$

The window correlations and Fourier coefficients are exactly

$$
 D_0^w=(4,1,4),\qquad
 (G_0(0),G_0(1),G_0(2))=(9,-3\omega^2,-3\omega),
$$

$$
 D_1^w=(-2,-2,4),\qquad
 (G_1(0),G_1(1),G_1(2))=(0,6\omega,6\omega^2).
 \tag{V.9.2}
$$

Thus lag zero has no missing coefficients and lag one has exactly one intrinsic zero, its DC coefficient. The only other lag is minus one, with conjugate information and the corresponding DC zero. There are no extra independent lags available in this three-point model.

On the exact nominal magnitude fiber, $D_1^b=(1,2,2)$. The two retained lag-one frequencies therefore have complex kernel spanned by $(2,1,1)$, the critical injective boundary for $P_3$. Hence the **full unmasked raw STFT intensity map** is globally injective modulo common phase on this exact fiber and has sharp inverse exponent $1/3$ there.

Nevertheless define

$$
 x^*=(1,1,-2),\qquad v=(0,-2i,2i),
$$

$$
 x^+(t)=(1,1-2it,-2+2it),\qquad
 x^-(t)=(1,1+2it,-2-2it).
 \tag{V.9.3}
$$

Their identical squared magnitude vector is

$$
 (1,1+4t^2,4+4t^2).
$$

Their lag-one correlation difference is the constant vector $(4it,4it,4it)$. This difference has only a DC Fourier component, which $G_1(0)=0$ annihilates. Lag-zero differences vanish, and lag-minus-one differences are conjugates and are annihilated as well. By the invertibility of $U$ in (V.8.2),

$$
 I_{x^+(t)}(r,k)=I_{x^-(t)}(r,k)
 \quad\text{for all nine raw entries and every real }t.
 \tag{V.9.4}
$$

For $t\ne0$, the signals are not common-phase equivalent because both first coordinates are one while their other coordinates differ. For sufficiently small $t$ they lie in every positive nominal-magnitude tube. This gives an explicit natural-window counterexample to extending exact-fiber uniqueness or cubic stability to any genuine calibration neighborhood, even with no intentional coefficient erasure.

In the row order $r=0,1,2$ and column order $k=0,1,2$, both exact raw intensity arrays are

$$
 \begin{pmatrix}
 9+36t^2 & 27+12t^2 & 27+12t^2\\
 36+36t^2 & 12t^2 & 12t^2\\
 9 & 27+48t^2 & 27+48t^2
 \end{pmatrix}.
 \tag{V.9.5}
$$

Thus (V.9.4) can be checked without any inverse argument or floating-point root finding.

**Corollary V.9.1 (joint risk and fixed-window impossibility).** Take $s=0$ and $C(x)=(|x|^2,|x|^2)$. Let $\rho$ be the $C$-norm tube radius of Section V.1. In this unmasked three-point experiment, uniformly on sufficiently small such tubes and, for the statistical assertion, sufficiently large $N$,

$$
R_I(\epsilon,\rho)\asymp\sqrt\rho+\epsilon^{1/3},
\qquad
\mathcal R_I(N,\rho)\asymp\rho+N^{-1/3},
$$

for additive real Gaussian noise on the full raw intensity array in the statistical assertion. No restoration of coefficients from this same window can remove the exact tube ambiguity, since the entire raw array is already observed.

*Proof.* Lag zero makes the full calibration observable, and the two nonzero lag-one frequencies give the full-support critical primary kernel $(2,1,1)$. Every physically nonzero coefficient has zero derivative on the displayed critical direction; the only potential missing direction is suppressed by $G_1(0)=0$ and its conjugate. Theorem V.3.1 gives the two risk orders, while the unitary map from real intensities to conjugate-symmetric coefficients preserves the Gaussian norm and covariance. The two intrinsic-zero real Fourier coordinates are parameter-independent pure-noise coordinates; they can be ignored for the upper bound and do not affect the two-point lower bound. If amplitude-tube radii are used instead, the local inclusions after (V.8.12) give the same orders. The fixed-window impossibility also follows directly from the exact equality (V.9.4), or from Theorem V.4.1 with the full available coefficient set. Allowing an additional known window changes the acquisition menu, as explained in Section V.6.5. $\square$


## V.10. Finite diagnostic checks and remaining scope

### V.10.1. Character-law diagnostics


A fixed-seed ($20261128$) NumPy check evaluated the character identity for $g=3,4,5,7,8$, $n=2g$, all coprime primary steps $t$, every $g$th root, and all $n^2$ lag/frequency coordinates. Across 18 parameter configurations the maximum relative discrepancy was $2.17e-14$. Arbitrary nonvanishing representatives, windows and full-support critical modulus vectors were used to test the algebraic character identity; these random configurations are **not** claimed to realize the critical primary kernel as an actual retained WDD mask.

The separate original nine-point physical counterexample in (V.7.1) had mixed-channel derivative magnitude about $428.61$ at the chosen base point and $5.69e-14$ at the root-shifted point, consistent with its proved exact cancellation. These are finite floating diagnostics of formulas only. The singular classification, uniform Lipschitz estimates, tube absorption, minimal-channel statement and statistical risk claims rely on the proofs above and are established by their analytic proofs.


### V.10.2. Exact family and three-point calculations


SymPy exact arithmetic was run independently of the hand simplification for $g=5,7,9,11,13,15,17,19,21$. For each $g$ it constructed $b,x^*,\beta,v$ directly by index, checked every lag-one derivative equals $i$, checked every magnitude difference in (V.8.15) is zero, checked every lag-one finite difference in (V.8.16) is exactly $2it$, and summed the lag-two derivative directly. The resulting values were respectively

$$
 -15i,-35i,-63i,-99i,-143i,-195i,-255i,-323i,-399i,
$$

agreeing with $-ig(g-2)$. These checks supplement the all-$g$ proof in Section V.8.5.

For $g=3$, exact arithmetic with $\omega=(-1+i\sqrt3)/2$ verified every coefficient in (V.9.2), expanded each of the nine STFT amplitudes from (V.8.1), and verified the difference of squared magnitudes between (V.9.3) is the zero polynomial for all nine entries. The resulting common polynomials are exactly (V.9.5). No numerical tolerance, fitting, or inference from sampled $t$-values was used.


### V.10.3. Scope


The infinite family uses a known three-site local window and an explicit active erasure mask. The repaired statistic is a different-lag quadratic phase coupling, not an arbitrary new linear row on the original $p$ coordinates. The ambient ambiguity witnesses use signals with equal perturbed magnitudes, so the failure cannot be blamed on omitting magnitude observations. The three-point example uses a different, full-support signed window whose intrinsic Fourier zero creates the same phenomenon in the full unmasked raw experiment.

The claims concern nonvanishing signals near specified nominal magnitudes, not every arbitrary signal, blind windows, all possible masks, or global phase retrieval on all of $\mathbb C^g$. The calibration-tube radius in the repaired family is positive but not maximized or dimension-uniform. The weak-pilot experiment has its noise precision explicitly defined, and cannot be inferred by digital rescaling of an unchanged noise model. The mathematical assertions are limited to the stated models, fixed normalizations, and fixed finite-dimensional systems.

# Part VI. Global corank-one obstructions, real scalar repair, and pilot budgets

Part V uses a critical primary cycle that is already globally injective. The next results remove that primary-injectivity premise. For a full-support corank-one complex linear primary map, we parameterize every global collision and every tangent defect. The collision list is finite exactly when at least one distinct null-coordinate modulus has odd multiplicity. This includes every odd-dimensional cycle; pairable even-dimensional examples can have collision arcs.

In the finite case, the entire actual observation map is checked against both lists. These conditions characterize injectivity on a whole sufficiently small true-calibration tube, as well as global Lipschitz stability there. If an available observation menu resolves all obstructions, one real linear combination of its omitted coordinates suffices. Unlike the one-point test excluded in Section V.7.2, this construction checks every collision and every tangent. A separate same-primary-lag result applies even to pairable kernels, because the real secants obey an additional product-direction restriction.

The application uses the same three-site window for every odd length and every positive nominal amplitude profile. The statistical distinction is between local tangent defects and distant global aliases. For the branch-specific fixed positive tubes of Section VI.9.2, the required independent scalar-pilot counts for an $N^{-1}$ squared-risk target are zero, logarithmic in $N$, or linear in $N$. Here $N$ counts base observations and $M$ counts independent scalar-pilot observations with $1\le M\le N$. This is a statement about that retained-statistic and exposure model, not a universal shrinking-radius cubic law or an advantage in total raw detector-pixel complexity.

## VI.1. Scope and notation

Let

$$
 P_g=\{p\in\mathbb C^g:|p_j|=1,\ \prod_jp_j=1\},\qquad g\ge3,
$$

and let $A:\mathbb C^g\to\mathbb C^m$ have complex rank $g-1$ and kernel $\mathbb Cz$, where **every coordinate of $z$ is nonzero**. Write

$$
 a_j=|z_j|>0,\quad \zeta_j=z_j/a_j,\quad a=\max_j a_j,
 \quad R=2/a.
$$

There is no dominance, critical-equality, or primary-injectivity hypothesis. The primary map may have global collisions and may have tangent defects.

Call the modulus multiset **pairable** if the multiplicity of every distinct positive modulus is even. Call it **non-pairable** otherwise, meaning that at least one distinct modulus has odd multiplicity. Every odd $g$ is non-pairable. An even-dimensional multiset can also be non-pairable, for example when all its entries are distinct.

The results have three separate layers:

1. Non-pairability is exactly the condition that the primary map has only finitely many ordered non-diagonal collision pairs. Tangent defects are finite for every full-support corank-one kernel, with or without non-pairability.
2. In the non-pairable case, arbitrary additional physical WDD observations can be checked on these finite collision and tangent lists. If the full available observation menu can repair the model, one generic real linear statistic of its omitted coordinates suffices. This statistic is allowed to mix lags because **all** finite obstructions are checked.
3. A useful special case is stronger: one suitably chosen real quadrature of any additional **same-primary-lag** row not annihilating $z$ repairs every full-support corank-one primary map, including pairable kernels. A separate statistical corollary gives logarithmic pilot budgets when the old primary is an immersion and only global branch ambiguity remains.

The weak-noise law for the critical cubic singularity of Parts III and V is not transferred to arbitrary noninjective primaries. In particular a fixed exact collision at nominal calibration causes a nonzero error floor without extra information, even when nominal calibration is known perfectly.

## VI.2. Exact parameterization of all primary collisions

For a sign vector $\varepsilon\in\{+1,-1\}^g$, define

$$
 \theta_j(r)=\arcsin(ra_j/2),\qquad
 f_\varepsilon(r)=\sum_j\varepsilon_j\theta_j(r),
 \quad 0\le r\le R.
\tag{VI.2.1}
$$

**Lemma VI.2.1 (complete ordered-pair parameterization).** All ordered pairs $p \ne q$ in $P_g$ satisfying $Ap=Aq$ are obtained as follows. Choose a sign vector, a number $0 < r\le R$, and an integer $k$ such that

$$
 f_\varepsilon(r)=k\pi.
\tag{VI.2.2}
$$

Choose any of the $g$ unit roots

$$
 \alpha^g\prod_j(\varepsilon_j\zeta_j)=(-1)^k,
\tag{VI.2.3}
$$

and put

$$
 p_j=\alpha\varepsilon_j\zeta_j e^{-i\varepsilon_j\theta_j(r)},
 \qquad
 q_j=\alpha\varepsilon_j\zeta_j e^{i\varepsilon_j\theta_j(r)}.
\tag{VI.2.4}
$$

Then $p-q=-i \alpha r z$. Different choices can represent the same ordered pair, especially at an endpoint; the description is exhaustive rather than asserted one-to-one.

*Proof.* Since the complex kernel is a line, every collision has $p-q=\lambda z$ with $\lambda\ne 0$. Write $\lambda=r e^{i \phi}$. Coordinatewise unit-circle geometry gives $r a_j\le 2$. The midpoint $(p_j+q_j)/2$ is perpendicular to the chord and has magnitude $\sqrt{1-r^2 a_j^2/4}$. Thus for some signs

$$
 p_j=e^{i\phi}\zeta_j\left(ra_j/2+i\varepsilon_j
                   \sqrt{1-r^2a_j^2/4}\right),
$$

and the corresponding formula for $q_j$ has the first term negated. Set $\alpha=i e^{i \phi}$. The elementary identities

$\sin(\theta)+i \varepsilon \cos(\theta)=i \varepsilon e^{-i \varepsilon \theta}$

give (VI.2.4), including the case $\theta=\pi/2$, where the sign is redundant. The ratio of the two coordinate products is $e^{-2i f_\varepsilon(r)}$. Both products can equal one only if (VI.2.2) holds; under that condition either product constraint is exactly (VI.2.3). Conversely (VI.2.2)--(VI.2.4) give unit coordinates, both products one, and the stated nonzero kernel chord. $\square$

Only integers with $|k|\le g/2$ can occur, because every $\theta_j$ lies in $[0,\pi/2]$.

## VI.3. The exact finite-versus-continuous criterion

**Lemma VI.3.1 (when a signed arcsine sum vanishes identically).** Let $b_1,\ldots,b_d$ be the distinct values among the $a_j$, and put

$$
 n_\nu(\varepsilon)=\sum_{j:a_j=b_\nu}\varepsilon_j.
$$

Then $f_\varepsilon$ is identically zero if and only if every $n_\nu(\varepsilon)=0$.

*Proof.* The reverse implication follows by grouping equal moduli. For the forward implication, the Taylor coefficients of $\arcsin x$ at zero in every odd degree are nonzero. Hence an identically zero sum gives

$$
 \sum_{\nu=1}^d n_\nu(\varepsilon)b_\nu^{2r+1}=0,
 \qquad r=0,\ldots,d-1.
\tag{VI.3.1}
$$

The coefficient matrix is a Vandermonde matrix in the distinct positive numbers $b_\nu^2$, multiplied by the invertible diagonal matrix with entries $b_\nu$. It is invertible, so every signed count is zero. $\square$

There exists a sign vector with all these counts zero if and only if every modulus multiplicity is even. This proves that non-pairability is precisely the condition excluding all identically zero branches.

**Lemma VI.3.2 (finitely many roots, including both endpoints).** If $f_\varepsilon$ is not identically zero, its solutions to $f_\varepsilon(r) \in \pi\mathbb Z$ in $0 < r\le R$ form a finite set.

*Proof.* There are only finitely many relevant integers $k$. The function is real analytic on an open interval containing zero and at every interior point of $[0,R)$. An infinite sequence of roots of $f_\varepsilon(r)-k \pi$ accumulating at zero or at an interior point would make that analytic function identically zero. Since $f_\varepsilon(0)=0$, this would force $k=0$ and contradict the hypothesis.

At the potentially singular endpoint $r=R$, use

$$
 r=R\sqrt{1-u^2},\qquad u\ge0.
$$

For a maximal modulus, the arcsine term becomes $\pi/2-\arcsin(u)$. For every smaller modulus it becomes

$\arcsin((b_\nu/a) \sqrt{1-u^2})$,

which is real analytic near $u=0$. These formulas define an analytic extension across zero, agreeing with the original branch for nonnegative $u$. Infinitely many roots accumulating at $r=R$ would therefore make the transformed function constant near zero, hence make $f_\varepsilon$ constant on an interior interval. Analytic continuation on $(0,R)$ and continuity at zero again force it to be identically zero with $k=0$. This is impossible. An infinite root set in the compact interval would have an accumulation point somewhere in that interval, so the root set is finite. $\square$

**Theorem VI.3.3 (exact collision-locus finiteness).** For a full-support corank-one primary map, the set

$$
 \mathcal C_A=\{(p,q)\in P_g^2:p\ne q,\ Ap=Aq\}
\tag{VI.3.2}
$$

is finite if and only if the modulus multiset is non-pairable. It may be empty in the finite case.

If the multiset is pairable, the collision set is a finite union of one-dimensional arcs, together with finitely many additional pairs. The arcs are obtained from the identically zero sign branches in (VI.2.4); each such branch has $k=0$, a fixed finite set of roots $\alpha$, and the free parameter $0 < r\le R$.

*Proof.* Non-pairability, Lemma VI.3.2, the finite sign and integer sets, and the $g$ roots in (VI.2.3) imply finiteness. If the multiset is pairable, choose a sign vector whose signed count is zero in every modulus group. Then $f_\varepsilon(r)=0$ for every $r$, and (VI.2.4) gives a collision for every $0 < r\le R$. These pairs are distinct as $r$ varies because their chord norms are $r\|z\|$.

All remaining sign branches have only finitely many roots by Lemma VI.3.2. The zero branches are analytic for $0 < r < R$ and continuous at $R$. They are also semialgebraic: in (VI.2.4) replace the exponential by $\sqrt{1-r^2 a_j^2/4} \pm i \varepsilon_j r a_j/2$. Thus no higher-dimensional collision component is hidden in the parameterization. $\square$

The finite-list theorem below uses only the non-pairable branch. No one-real-statistic repair theorem for arbitrary auxiliary observations is inferred from the continuous branch.

## VI.4. All primary tangent defects are finite

Let

$$
 \mathcal E_0=\{\varepsilon\in\{\pm1\}^g:
                         \sum_j\varepsilon_j a_j=0\}.
\tag{VI.4.1}
$$

**Lemma VI.4.1 (complete tangent-defect list).** The differential of $p\mapsto Ap$ on $P_g$ has nonzero kernel precisely at points

$$
 p_j=\alpha\varepsilon_j\zeta_j,
 \quad \varepsilon\in\mathcal E_0,
 \quad \alpha^g\prod_j\varepsilon_j\zeta_j=1.
\tag{VI.4.2}
$$

At every such point the real tangent kernel is one-dimensional, generated by

$$
 \xi(p,\varepsilon)=i p\circ(\varepsilon\circ a).
\tag{VI.4.3}
$$

The list is finite, with possible duplicate descriptions. It is empty exactly when no signed modulus sum is zero. This conclusion needs full support but not non-pairability.

*Proof.* Write a tangent vector as $i p \circ r$, where $r$ is real and $\sum_jr_j=0$. If it is nonzero and killed by $A$, then $i p \circ r=\lambda z$ with $\lambda\ne 0$. Full support implies every $r_j\ne 0$ and $|r_j|=|\lambda| a_j$. Its signs give a member of (VI.4.1), and the phase equation gives (VI.4.2). Conversely (VI.4.2) makes (VI.4.3) a nonzero tangent vector and $A \xi=i \alpha A z=0$.

If two such tangent vectors at the same point are in the complex kernel line, their scalar ratio must be real because their coordinate ratios are real and nonzero. The real tangent kernel therefore has dimension one. $\square$

The finite tangent list will be denoted $\mathcal T_A$, with one nonzero generator chosen for each distinct point. Checking redundant generators or duplicate sign descriptions does not change any condition below.

## VI.5. Physical WDD data and the finite obstruction theorem

### VI.5.1. Physical architecture and compatible calibration section

Fix a known window $w$ on $\mathbb Z_n$, a reference step $s$, and $g=\gcd(n,s)\ge 3$. A connecting step $t$ is coprime to $g$. With $\omega_n=e^{2 \pi i/n}$, use

$$
 H_{\ell,k}(x)=\overline{G_\ell(k)}
       \sum_{j\in\mathbb Z_n}x_j\overline{x_{j+\ell}}\omega_n^{-kj},
 \quad G_\ell(k)=\widehat{D_\ell^w}(k),
\tag{VI.5.1}
$$

and $C(x)=(|x|^2,D_s^x)$. All real and imaginary coordinates are interpreted in the independent real Fourier representation, with the usual $\sqrt{2}$ normalization for non-self-conjugate coefficient orbits.

Let $b$ be any nonvanishing nominal representative and $C_0=C(b)$. On its calibration fiber, write

$$
 x_j=b_j u_c,\quad c=j\bmod g,\quad
 p_c=u_c\overline{u_{c+t}},\quad p\in P_g.
\tag{VI.5.2}
$$

Fixing $u_0=1$ gives a unique lift $u(p)$: in the cycle order $0,t,2t,\ldots$, its coordinates are finite products of conjugate edge coordinates. The map from $P_g$ to the signal fiber modulo global phase is a smooth bijection with uniformly equivalent chord metrics. Indeed the monomial lift is Lipschitz; conversely each $p_c$ is a normalized product $x_j \overline{x_{j+t}}/(b_j \overline{b_{j+t}})$, so is Lipschitz in the signal quotient metric on this nonvanishing bounded fiber.

The delivered old data $F(x)$ are any fixed real linear statistics of finitely many WDD coordinates, subject to two observable-readout assumptions:

- $C(x)$ is a bounded linear readout of $F(x)$.
- Selected primary coefficients, after fixed nonzero-factor division, are a bounded linear readout $Y(x)$ and equal $A(b)p$ on the nominal fiber, where

$$
 A(b)_{k,c}=\sum_{j\equiv c\pmod g}
           b_j\overline{b_{j+t}}\omega_n^{-kj}.
\tag{VI.5.3}
$$

The matrix $A=A(b)$ meets the full-support corank-one assumptions in Section VI.1. The observations may contain any further lags, and the additional statistics need not individually be complete complex coefficients. The finite-list theorem checks their whole actual joint map.

For use off the nominal fiber, a calibration section must pass through the specified $b$. Choose a root $j_c$ in each reference component. On compatible calibration data, form the positive-root section by multiplying $\sqrt{|x_j|^2}$ by the normalized conjugate correlations along the forward $s$-path from $j_c$ to $j$. This gives

$b_{\rm pos}(C(x))_j = x_j \overline{x_{j_c}}/|x_{j_c}|$.

Multiply component $c$ by the fixed phase $\gamma_c=b_{j_c}/|b_{j_c}|$, and denote the resulting section by $b(C)$. Then $b(C_0)=b$. On a sufficiently small calibration tube, all amplitudes and reference correlations stay away from zero, so the finite product formula is Lipschitz. Multiplication by the fixed phases preserves its Lipschitz constant.

For $a=b(C(x))$, one has $x=a u(p)$ modulo a global phase and $Y(x)=A(a)p$. Define

$$
 X_\rho=\{x:\|C(x)-C_0\|\le\rho\},\qquad
 d(x,y)=\min_{|\lambda|=1}\|x-\lambda y\|.
\tag{VI.5.4}
$$

For a fixed small outer radius, this is a compact, nonvanishing signal set. The section and edge coordinates are uniformly Lipschitz there in the quotient metric. The calibration is an observed noisy coordinate of the model, not an exact oracle used by the estimator.

### VI.5.2. Finite quantities to check

Assume now that the modulus multiset is non-pairable, and enumerate $\mathcal C_A$ by Section VI.2 and $\mathcal T_A$ by Section VI.4. Put $f(p)=F(b u(p))$. The two finite conditions are

$$
 f(p)-f(q)\ne0\quad\text{for every }(p,q)\in\mathcal C_A,
\tag{VI.G}
$$

$$
 Df(p)\xi\ne0\quad\text{for every }(p,\xi)\in\mathcal T_A.
\tag{VI.T}
$$

For an individual coefficient, the gap in (VI.G) is explicitly

$$
 \overline{G_\ell(k)}\sum_j b_j\overline{b_{j+\ell}}
 [u_c(p)\overline{u_{c+\ell}(p)}-
  u_c(q)\overline{u_{c+\ell}(q)}]\omega_n^{-kj}.
\tag{VI.5.5}
$$

For a defect described by $(p,\varepsilon)$, solve

$$
 \beta_c-\beta_{c+t}=\varepsilon_c a_c,
 \quad\sum_c W_c\beta_c=0,
 \quad W_c=\sum_{j\equiv c}|b_j|^2.
\tag{VI.5.6}
$$

The zero signed sum makes the difference equation solvable; the weighted constraint uniquely centers its constant freedom. At $x=b u(p)$, put $v_j=i \beta_c x_j$. Then $\langle x,v\rangle=0$, and the coefficient tangent statistic in (VI.T) is

$$
 i\overline{G_\ell(k)}\sum_j
 (\beta_c-\beta_{c+\ell})b_j\overline{b_{j+\ell}}
 u_c(p)\overline{u_{c+\ell}(p)}\omega_n^{-kj}.
\tag{VI.5.7}
$$

The derivative of the root-gauged lift may use the solution with $\beta_0=0$; weighted centering changes it only by a global-phase tangent. Every physical observation annihilates that tangent, so (VI.5.7) is exactly the same observable differential while (VI.5.6) supplies the orthogonality needed for the later exact quotient-distance formula.

Real linear statistics use the same real linear combinations of these gaps and derivatives. Unlike the critical one-root certificate, (VI.G)--(VI.T) checks **every** listed obstruction; no common character factor between arbitrary mixtures is presumed.

**Theorem VI.5.1 (finite obstruction criterion for an entire true calibration tube).** Under the preceding physical and non-pairability assumptions, the following are equivalent:

1. Both finite conditions (VI.G) and (VI.T) hold.
2. The full nominal map $f$ is injective and an immersion.
3. The nominal map is globally bi-Lipschitz, and the actual joint map $F$ is globally bi-Lipschitz on $X_{\rho_0}$ for some $\rho_0>0$.
4. The joint map $F$ is injective modulo global phase on $X_{\rho_0}$ for some $\rho_0>0$.

If (VI.G) fails there is a nominal exact collision. If (VI.T) fails, every positive-radius tube contains an exact collision of the full joint quadratic observation, including all observed calibration coordinates.

*Proof, finite injectivity and differential checks.* If two nominal points have equal full observations, their primary readouts agree, so the pair belongs to $\mathcal C_A$ unless the points are equal. Thus (VI.G) is equivalent to nominal injectivity. Outside $\mathcal T_A$ the primary differential is already injective. At a listed point its only kernel is the listed real line; (VI.T) is exactly the condition removing that kernel. This proves the equivalence of 1 and 2.

*Proof, nominal global lower Lipschitz bound.* Because $f$ is a smooth immersion on a compact torus, the explicit tangent minimum

$$
 m_f=\min_{p\in P_g,\ r\in\mathbb R^g,\ \sum r_j=0,\ \|r\|=1}
                   \|Df(p)[i p\circ r]\|
\tag{VI.5.8}
$$

is positive. For close $p,q$, use principal phases $q=p e^{i \theta}$. When close enough, their sum is zero, since the product constraint makes it an integer multiple of $2 \pi$ and all phases are small. A uniform Taylor remainder gives

$\|f(q)-f(p)\| \ge m_f \|\theta\| - K \|\theta\|^2 \ge (m_f/2)\|p-q\|$.

For pairs with $\|p-q\|\ge \delta_0$, compactness and nominal injectivity give a positive minimum gap $\eta_0$. Since $\|p-q\|\le 2 \sqrt{g}$, that gap gives the lower coefficient $\eta_0/(2 \sqrt{g})$ on distant pairs. Combining near and distant cases yields a global coefficient $\kappa>0$. This distant-pair argument uses **full-map** injectivity; no injectivity or cubic bound for the primary map is assumed. The polynomial lift supplies the upper Lipschitz bound, and the edge/object comparison transfers both to the signal quotient metric.

*Proof, whole-tube extension.* Write $a=b(C(x))$, $d_0=b(C(y))$, with edge coordinates $p,q$, and set $f_a(p)=F(a u(p))$. Each coordinate is a finite sum of coefficients $a_j \overline{a_{j+\ell}}$ times unit-coordinate monomials in $p$ and its conjugate. On the fixed bounded section set, telescoping these monomials gives constants $K_1,K_2$ such that

$$
 \|[f_a(p)-f_a(q)]-[f_b(p)-f_b(q)]\|
             \le K_1\|a-b\|\|p-q\|,
\tag{VI.5.9}
$$

$$
 \|f_a(q)-f_{d_0}(q)\|\le K_2\|a-d_0\|.
\tag{VI.5.10}
$$

Let $\Delta=\|F(x)-F(y)\|$. Observable calibration and the section give $\|a-d_0\|\le K_C \Delta$ and $\|a-b\|\le L \rho_0$. The nominal lower bound and the exact addition/subtraction of the terms in (VI.5.9)--(VI.5.10) imply

$$
 \kappa\|p-q\|\le(1+K_2K_C)\Delta
                          +K_1L\rho_0\|p-q\|.
\tag{VI.5.11}
$$

Choose $\rho_0$ so the last coefficient is at most $\kappa/2$, and absorb it. The signal quotient metric is bounded by a constant times $\|p-q\|+\|a-d_0\|$, so $d(x,y)\le K \Delta$ throughout the whole tube. The direct upper bound follows from bounded quadratic observations. This proves 2 implies 3, and 3 immediately implies 4.

*Proof, failure and necessity.* Failure of (VI.G) already violates injectivity on the nominal subset. If (VI.T) fails, use the centered physical vector $v$ in (VI.5.6). It satisfies $DF(x)v=0$, $DC(x)v=0$, $\langle x,v\rangle=0$, and $v\ne 0$. Real homogeneous quadraticity gives

$$
 F(x+hv)=F(x-hv),\qquad
 C(x\pm hv)=C_0+h^2C(v).
\tag{VI.5.12}
$$

Moreover

$$
 d(x+hv,x-hv)^2
 =2(\|x\|^2+h^2\|v\|^2)-2|\|x\|^2-h^2\|v\|^2|
 =4h^2\|v\|^2
\tag{VI.5.13}
$$

for sufficiently small $h$. Here $C(v)\ne 0$ because its magnitude-squared part is nonzero. Choosing arbitrarily small nonzero $h$ produces distinct quotient signals in any positive-radius tube. Thus 4 implies both (VI.G) and (VI.T). $\square$

## VI.6. Zero, one, or impossible: real scalar compression of an arbitrary menu

Let $E(x)\in\mathbb R^m$ collect the omitted available real Fourier coordinates, and let the full menu be $(F,E)$. The old data $F$ retain the calibration and primary readouts. If orthonormal real Fourier coordinates are used, a unit linear combination of $E$ is one unit-variance real statistic under real white Gaussian intensity noise.

For every primary collision unresolved by $F$, form the vector

$$
 v_{p,q}=E(bu(p))-E(bu(q))\in\mathbb R^m.
\tag{VI.6.1}
$$

For every primary tangent defect unresolved by $F$, form

$$
 w_{p,\xi}=D(E\circ(bu))(p)\xi\in\mathbb R^m.
\tag{VI.6.2}
$$

Both lists are finite. Denote their union, with repetitions permitted, by $V$.

**Theorem VI.6.1 (generic one-real-statistic repair).** In the non-pairable case the minimum number of additional real linear statistics of the available coordinates needed for global bi-Lipschitz recovery on some whole calibration tube is:

- **zero**, if the old map already satisfies (VI.G)--(VI.T);
- **one**, if the old map fails but the full menu satisfies (VI.G)--(VI.T);
- **impossible within this menu**, if the full menu fails (VI.G) or (VI.T).

In the middle case every vector in $V$ is nonzero, and a single statistic

$$
 B_a(x)=a\cdot E(x)
\tag{VI.6.3}
$$

works exactly when $a \cdot v \ne 0$ for every $v \in V$. The successful choices are the complement of finitely many proper real hyperplanes. They form an open dense set of full Lebesgue measure; $a$ may be normalized to norm one.

*Proof.* Obstacles already resolved by the old coordinates remain resolved after adding anything. At each unresolved collision or tangent, adding (VI.6.3) resolves it exactly when the corresponding scalar product is nonzero. Theorem VI.5.1 proves the criterion. If the full menu resolves every obstruction, all vectors in $V$ are nonzero, and a finite union of proper hyperplanes cannot cover $\mathbb R^m$. If the full menu fails, it has a nominal exact collision or the straight quadratic collisions in (VI.5.12). These collisions have identical values of the **entire available menu**, so even arbitrary postprocessing of all those data cannot resolve them. Finally zero new coordinates cannot suffice in the middle case. $\square$

There is also a finite deterministic family of candidate directions. If $K=|V|\ge 1$, use

$$
 a(t)=(1,t,\ldots,t^{m-1}),\qquad
 t\in\{0,1,\ldots,K(m-1)\}.
\tag{VI.6.4}
$$

For each nonzero $v$, the dot product is a nonzero polynomial of degree at most $m-1$. Their product is nonzero and has degree at most $K(m-1)$, so at least one of the $K(m-1)+1$ displayed values avoids every root. Normalize that direction if desired. This establishes a finite choice rule once the exact obstacle vectors have been obtained. It supplies no favorable conditioning bound and no polynomial-time bound for obtaining the obstacles.

Theorem VI.6.1 does not contradict the counterexample in Section V.7.2 to checking a cross-lag mixture at only one critical point. That counterexample cancels at a different critical point. Here the chosen direction must avoid **all** collision and tangent hyperplanes. Nor does the theorem mean that one preselected complex coefficient always suffices: its available quadratures might both vanish on an unresolved obstruction. The theorem allows a real linear combination of all omitted available coordinates.

The acquisition count is a count of retained linear statistics. Computing such a statistic from an array may still require acquiring the pixels or coordinates from which it is formed; no raw-detector-pixel saving is asserted without a device implementing that linear statistic.

## VI.7. A stronger same-primary-lag quadrature theorem

This section does **not** require non-pairability. It uses the special linear dependence of a same-primary-lag coefficient on $p$.

**Lemma VI.7.1 (a product constraint on every real secant).** For all $p,q \in P_g$, with $d=p-q$,

$$
 \overline{\prod_j d_j}=(-1)^g\prod_jd_j.
\tag{VI.7.1}
$$

Consequently if $d=\lambda z$ and $z$ has full support, the direction of $\lambda$, modulo $\pi$, belongs to the $g$ equally spaced lines

$$
 \phi_k=\frac\pi2-\frac{\arg(\prod_jz_j)}g+\frac{k\pi}g
                         \pmod\pi,\quad k=0,\ldots,g-1.
\tag{VI.7.2}
$$

The same restriction holds for a limit of normalized real secants lying in the complex kernel line. Not every line in (VI.7.2) need actually be realized by a secant or tangent.

*Proof.* For every coordinate, unit modulus gives $\overline{d_j}=-d_j/(p_j q_j)$. Multiply and use $\prod_jp_j=\prod_jq_j=1$ to obtain (VI.7.1), including coordinates where the chord vanishes. The nonzero product of $z$ then gives (VI.7.2). Equation (VI.7.1) is homogeneous under real normalization and defines a closed set, so it also holds in the closure of normalized secants. $\square$

Let $a_{\rm row}$ be a fixed complex row with $c=a_{\rm row} z \ne 0$. Define

$$
 B_\theta(p)=\operatorname{Re}(e^{-i\theta}a_{\rm row}p),\quad
 s_\theta=\min_k|\cos(\arg c+\phi_k-\theta)|.
\tag{VI.7.3}
$$

**Theorem VI.7.2 (one real same-lag quadrature for every full-support kernel).** If $s_\theta>0$, the real map

$$
 p\longmapsto(Ap,B_\theta(p))
\tag{VI.7.4}
$$

is globally bi-Lipschitz on all of $P_g$, whether or not the primary is injective and whether or not the modulus multiset is pairable. The bad angles excluded by this sufficient construction are the $g$ equally spaced angles $\arg c+\phi_k+\pi/2 \bmod \pi$. Its best sensitivity against all the lines (VI.7.2) is

$$
 \max_\theta s_\theta=\sin(\pi/(2g)),
\tag{VI.7.5}
$$

attained by choosing a midpoint between consecutive excluded angles. This is a conservative line-direction sensitivity optimization, not a claim of optimal global conditioning or a necessary phase condition for a particular $A$.

*Proof by closed secants.* Let $K$ be the compact closure of all normalized nonzero chords $(p-q)/\|p-q\|$. If a vector in $K$ were killed by the real map in (VI.7.4), its primary part would put it in $\mathbb Cz$. Its direction would therefore obey (VI.7.2), while its scalar observation would have absolute value at least a positive multiple of $s_\theta$. This is a contradiction. The continuous norm of the real measurement map has a positive minimum on $K$, which is exactly a global lower Lipschitz bound. The upper bound is linear continuity. Formula (VI.7.5) follows from the half-spacing distance to equally spaced zero lines, as for a scalar projection of equally spaced directions on the projective circle. $\square$

For completeness a quantitative, although deliberately nonsharp, bound can be given without leaving the positive coefficient as a compactness minimum. Normalize $\|z\|=1$, let $\sigma$ be the smallest positive singular value of $A$, put $Z=\prod_jz_j$, and define

$$
 K_z=\frac{\pi\,2^{g-1}\sqrt g}{2g|Z|},\qquad
 L_B=\frac1{|c|s_\theta},
$$

$$
 L_A=\frac1\sigma\max\left\{2,
                 1+\frac{K_z+\|a_{\rm row}\|/|c|}{s_\theta}\right\}.
\tag{VI.7.6}
$$

Then every real chord satisfies

$$
 \|p-q\|\le L_A\|A(p-q)\|+L_B|B_\theta(p)-B_\theta(q)|.
\tag{VI.7.7}
$$

To verify it, decompose $d=\lambda z+e$ with $e$ complex-orthogonal to $z$. Thus $\|e\|\le \|Ad\|/\sigma$. If $|\lambda|\le \|e\|$, then $\|d\|\le 2\|e\|$. Otherwise telescoping the products gives

$$
 |\prod_jd_j-\lambda^gZ|
     \le 2^{g-1}\sqrt g\,|\lambda|^{g-1}\|e\|.
\tag{VI.7.8}
$$

Because the first product lies in $i^g\mathbb R$, the sine of $g \arg(\lambda)+\arg Z-g \pi/2$ has magnitude at most $2^{g-1} \sqrt{g}\|e\|/(|\lambda\|Z|)$. Choose a closest allowed direction in (VI.7.2) and let $\lambda_0$ have that direction and modulus $|\lambda|$. The angle distance is at most $\pi/(2g)$ times that sine magnitude: use $y\le (\pi/2) \sin y$ for $0\le y\le \pi/2$. Hence $|\lambda-\lambda_0|\le K_z\|e\|$. It follows that

$$
 |B_\theta(d)|\ge |c|s_\theta|\lambda|
                   -( |c|K_z+\|a_{\rm row}\|)\|e\|.
$$

Solve for $|\lambda|$, use $\|d\|\le |\lambda|+\|e\|$, and combine the two cases to obtain (VI.7.7). A lower Euclidean observation coefficient is therefore $1/\sqrt{L_A^2+L_B^2}$.

**Physical consequence.** A same-primary-lag coefficient at frequency $k$ restricts to a complex row $a_{\rm row} p$, including its known window factor. If it is available and $a_{\rm row} z\ne 0$, a single good real quadrature repairs the entire nominal fiber. The section/perturbation proof (VI.5.9)--(VI.5.11) then repairs a whole actual calibration tube without any non-pairability assumption. An orthonormal real Fourier statistic multiplies the quadrature by $\sqrt{2}$ when appropriate, which only changes constants.

The condition that such a same-lag coefficient be **available** is substantive: a window may intrinsically zero it. The finite theorem in Sections VI.5--VI.6 remains useful when repair must come from other lags. The product identity is an elementary consequence of the chord geometry of Part I; the product identity alone is not presented as a new general recovery method.

## VI.8. When global branches cost only logarithmically many pilot exposures

The hypothesis here deliberately excludes local primary tangent defects:

$$
 \sum_j\varepsilon_j a_j\ne0
                \quad\text{for every }\varepsilon\in\{\pm1\}^g.
\tag{VI.8.1}
$$

By Lemma VI.4.1, the primary map is then an immersion everywhere. This condition implies non-pairability, but the proof below does not require counting collisions throughout the perturbed tube.

Assume a fixed scalar quadratic pilot $B(x)$ has been chosen so that $(F,B)$ is globally bi-Lipschitz on a sufficiently small fixed outer tube. Such a pilot is supplied by Theorem VI.6.1 whenever its full menu repairs all obstructions, or by Theorem VI.7.2 whenever a suitable same-lag row is available.

### VI.8.1. The old data are uniformly locally Lipschitz on a whole tube

**Lemma VI.8.1.** Under (VI.8.1), after reducing the outer radius there are constants $\eta>0$ and $K < \infty$ such that

$$
 d(x,y) < \eta\quad\Longrightarrow\quad
 d(x,y)\le K\|F(x)-F(y)\|
\tag{VI.8.2}
$$

for every pair in the entire outer tube, although distant exact collisions can remain.

*Proof.* The primary tangent minimum, obtained by replacing $f$ in (VI.5.8) with $p\mapsto Ap$, is positive. The same uniform Taylor argument yields

$\|A(p-q)\|\ge \kappa_{\rm loc} \|p-q\|$ whenever $\|p-q\| < \delta_0$.

For nearby true calibrations, with $a=b(C(x))$, $d_0=b(C(y))$, one has exactly

$$
 A(p-q)=Y(x)-Y(y)
    +(A-A(a))(p-q)+(A(d_0)-A(a))q.
\tag{VI.8.3}
$$

Observable calibration bounds $\|a-d_0\|$ by a constant times the full data gap, and $\|a-b\|\le L \rho_0$. Thus for sufficiently small $\rho_0$, the $\rho_0\|p-q\|$ term in (VI.8.3) is absorbed into $\kappa_{\rm loc}\|p-q\|$. The edge/object comparison gives (VI.8.2) whenever the edge separation is below $\delta_0$. Finally the map from a nonvanishing quotient signal to its section-based edge coordinates is uniformly Lipschitz on the compact outer tube. Choosing $\eta$ small enough ensures that condition from $d(x,y) < \eta$. $\square$

### VI.8.2. Gaussian minimax bounds

Observe independent whitened data

$$
 Y=F(x)+N^{-1/2}Z_0,\qquad
 T=B(x)+M^{-1/2}Z_1,
 \quad 1\le M\le N,
\tag{VI.8.4}
$$

where $Z_0$ is a standard real Gaussian vector of fixed dimension and $Z_1$ an independent standard real Gaussian scalar. Let $R_{N,M}(\rho)$ denote the minimax expected squared quotient error over $X_\rho$, with $0\le \rho\le \rho_0$.

**Theorem VI.8.2 (logarithmic branch-resolution budget).** Suppose (VI.8.1) holds, $(F,B)$ is bi-Lipschitz on the outer tube, and the old map $F$ has at least one pair of distinct signals with the **same nominal calibration** and identical old data. Then there are fixed positive constants, independent of $N,M,\rho$, such that for all sufficiently large $N$ and $1\le M\le N$,

$$
 \frac{c_1}{N}+c_2e^{-C_2M}
 \ \le\ R_{N,M}(\rho)\ \le\
 \frac{C_1}{N}+C_3e^{-c_3M},
 \qquad 0\le\rho\le\rho_0.
\tag{VI.8.5}
$$

The exponent constants on the two sides are not claimed equal. These are upper and lower exponential bounds, not an assertion of a common exponential equivalent. A pilot budget of order $\log N$ is necessary and sufficient, up to fixed system-dependent constants, to attain squared error of order $N^{-1}$ uniformly on these tubes.

*Upper proof.* Minimize the weighted residual over the fixed outer tube, with weights $\sqrt{N}$ and $\sqrt{M}$. A measurable approximate minimizer suffices: fix a countable dense sequence and choose the first point whose squared weighted residual is within one of the infimum over that sequence. Continuity and compactness imply that the true signal's residual bounds that infimum. With $Z=(Z_0,Z_1)$, the weighted mean gap of this estimator therefore satisfies

$$
 \bigl(N\|F(\hat x)-F(x)\|^2
                  +M|B(\hat x)-B(x)|^2\bigr)^{1/2}
                     \le2\|Z\|+1.
\tag{VI.8.6}
$$

On the event $d(\widehat x,x) < \eta$, Lemma VI.8.1 bounds the squared error by $K^2(2\|Z\|+1)^2/N$; its expectation is at most a fixed constant over $N$.

On the complementary event, the augmented lower Lipschitz bound gives

$\|F(\widehat x)-F(x)\|^2+|B(\widehat x)-B(x)|^2 \ge \kappa^2 \eta^2$.

Since $M\le N$, the left side of (VI.8.6) is at least $\sqrt{M} \kappa \eta$. Thus this event is contained in $2\|Z\|+1\ge \sqrt{M} \kappa \eta$, whose probability is bounded by $C e^{-cM}$ in fixed Gaussian dimension, with constants adjusted for bounded small $M$. The tube has a finite diameter, so its contribution to risk is also at most $C e^{-cM}$. This proves the upper bound with one estimator independent of the unknown true radius $\rho$.

*Local lower proof.* Choose a nonconstant smooth phase path inside the nominal fiber. For two nearby parameters at path distance $h$, quotient distance is bounded below by $c|h|$, while both fixed observation maps change by $O(h)$. The Gaussian relative entropy is at most $C(N+M)h^2\le 2CNh^2$. Taking $h=c'/\sqrt{N}$ gives a two-point testing lower bound of order $N^{-1}$. Both parameters lie in every $X_\rho$.

*Global-branch lower proof.* Fix the assumed nominal old-data collision $x_0,x_1$. Its quotient separation $d_0$ is positive. The pilot gap $b_0=|B(x_0)-B(x_1)|$ is positive by augmented injectivity. The base-data laws coincide exactly, and the optimal sum of testing errors for the independent scalar pilot is

$2 \Phi(-b_0 \sqrt{M}/2)$.

Converting any estimator to the nearest of the two quotient parameters bounds its worst squared error below by a fixed positive multiple of this quantity. For $M\ge 1$, the elementary integral of the standard Gaussian density over $[b_0 \sqrt{M}/2,b_0 \sqrt{M}/2+1]$ is at least $c e^{-CM}$. Hence the risk is at least $c e^{-CM}$. Combining the two lower bounds using $\max(a,b)\ge(a+b)/2$ proves the left side of (VI.8.5).

For sufficiency, take $M$ larger than a suitable constant times $\log N$ in the upper bound. Conversely an upper risk bound $K/N$ forces $M$ to be at least a positive constant times $\log N$ by the exponential lower bound. This establishes the stated budget order. $\square$

If the old nominal map is already injective under (VI.8.1), it is an injective immersion, and the tube proof in Theorem VI.5.1 shows that **zero** pilot observations suffice for the ordinary $N^{-1}$ rate on a sufficiently small tube. At the genuine cubic critical configurations treated in Part III, the matched weak-pilot risk instead requires pilot counts of order $N$ to reach $N^{-1}$; those local tangent defects are excluded by (VI.8.1). Thus the zero/logarithmic/linear distinction has explicit different hypotheses, rather than being a universal trichotomy for every corank-one model.

## VI.9. One fixed three-point window, every positive amplitude profile, and all odd lengths

This application does not assume a critical amplitude pattern or a globally injective primary map. Fix **any odd $g=n\ge 5$**, set $s=0$, $t=1$, take **any positive nominal vector $b\in(0,\infty)^g$**, and use the known window

$$
 w=(1,2,4,0,\ldots,0).
\tag{VI.9.1}
$$

Let the old mask contain all lag-zero coefficients and the lag-one coefficients at every frequency **except DC**, together with their conjugate partners at lag minus one. Let the available omitted menu consist of all lag-two coefficients and their conjugate partners. These are different conjugacy orbits from the old data because $g\ge 5$ is odd.

### VI.9.1. Every positive profile admits a single real lag-two repair

**Theorem VI.9.1 (all-positive-amplitude odd-cycle family).** For every such $g,b$, there exists a unit vector $a_b\in\mathbb R^{2g}$ for which the single real statistic

$$
 B_b(x)=\sqrt2\sum_{k=0}^{g-1}
       \bigl((a_b)_{k,R}\operatorname{Re}H_{2,k}(x)
             +(a_b)_{k,I}\operatorname{Im}H_{2,k}(x)\bigr)
\tag{VI.9.2}
$$

augments the old data to a globally bi-Lipschitz map on some entire positive-radius true-amplitude tube about $b$. The vector may be selected by the finite obstruction and polynomial-direction procedure of Section VI.6. It depends on the nominal amplitude profile; no single coefficient or universal fixed vector is asserted to work for every profile.

*Proof of the physical and algebraic premises.* Directly from the window,

$$
 G_0(k)=1+4\omega_g^{-k}+16\omega_g^{-2k},\qquad
 G_1(k)=2+8\omega_g^{-k},\qquad G_2(k)=4.
\tag{VI.9.3}
$$

Their magnitudes are bounded below by $11$, $6$, and $4$, respectively. Thus lag zero observes all amplitudes, all retained primary rows are available, and every proposed lag-two statistic is physically available.

Put $q_j=b_j b_{j+1}>0$. The primary map is the non-DC Fourier matrix multiplied by $\operatorname{diag}(q)$, so it has complex rank $g-1$ and full-support null vector

$$
 z_j=\frac1{b_jb_{j+1}}.
\tag{VI.9.4}
$$

Since $g$ is odd, its modulus multiset is non-pairable for **every** choice of the positive amplitudes. The entire primary collision and tangent lists are therefore finite.

*Proof that the full available menu always repairs.* The full lag-two Fourier data give the entire vector $D_2^x$. Together with amplitudes these already determine any nonvanishing object up to a global phase: the step-two graph is one cycle because $\gcd(g,2)=1$. A positive-root reconstruction propagates along that cycle using the normalized conjugate products $\overline{D_2(j)}/|D_2(j)|$. On every fixed amplitude box $m\le |x_j|\le M$, this finite product reconstruction is Lipschitz, since each $|D_2(j)|\ge m^2$ and square roots of amplitudes squared have bounded derivative. Hence the map $x\mapsto (|x|^2,D_2^x)$ is globally bi-Lipschitz in the quotient metric on that box. Fixed Fourier transforms and the nonzero factors (VI.9.3) preserve this property for the full available menu.

Theorem VI.6.1 now supplies a single real combination of the $2g$ orthonormal lag-two real coordinates that repairs every unresolved collision and tangent. Normalize its coefficient vector to norm one. The tube extension in Theorem VI.5.1 proves the claimed joint conclusion. $\square$

Because the WDD transform is unitary in its orthonormal real representation, (VI.9.2) is a unit-norm real linear statistic of the raw intensity array. Its single-exposure noise variance is one under unit-variance real white intensity noise, and its noise is independent of the orthogonal old retained coordinates if taken from the same array. The independent-pilot model of Section VI.8 can instead use additional exposures. This is **one retained statistic**, not one detector pixel; no acquisition saving beyond the stated statistic/exposure model is asserted.

**Corollary VI.9.2 (exact minimum addition count for this family).** The minimum number of extra real statistics needed for whole-tube bi-Lipschitz recovery is zero exactly when

$$
 \max_j z_j>\sum_{k\ne j_*}z_k,
 \qquad j_*\in\arg\max_jz_j,
\tag{VI.9.5}
$$

and is one otherwise.

*Proof.* In strict dominance, Theorem I.2.1 gives a globally Lipschitz primary inverse; adding the observable amplitude coordinates and using the section perturbation argument preserves that property on a tube. If the maximum equals the sum of the others, full support and $g\ge 3$ put the primary in the injective cubic boundary case, but its tangent defect is killed by **all** old data: lag zero is amplitude-only and the other old coordinates are exactly the primary and its conjugates. The straight quadratic construction gives exact collisions in every tube. If the maximum is smaller, Lemma I.3.2 gives a nominal primary collision, and all old observations coincide there. Thus zero additions fail in either non-strict case, while Theorem VI.9.1 supplies one. $\square$

### VI.9.2. Fixed positive tubes: an exact zero/logarithmic/linear pilot-budget classification

Choose any one repairing statistic $B_b$. For the branch under consideration, choose a fixed tube radius $\rho>0$ below the positive minimum of the radii required for augmented bi-Lipschitz stability and for the applicable old-data stability argument: global stability in the strict-dominance branch, or the uniform local bound of Lemma VI.8.1 in the no-signed-balance branch. In the signed-balance branch choose the radius small enough for the augmented estimate and the exact centered-pair construction. The radius is held fixed as $N$ grows. Let $M\le N$ count independent unit-variance scalar pilot exposures as in (VI.8.4); where a pilot is used, $1\le M\le N$.

**Corollary VI.9.3 (pilot counts for the ordinary parametric rate).** For this physical family, the order of the least pilot budget that can attain squared risk of order $N^{-1}$ is:

| Null-modulus geometry | Old-data behavior | Pilot budget |
| --- | --- | --- |
| Strict dominance (VI.9.5) | Globally stable on a small tube | $0$ |
| No signed sum $\sum_j\varepsilon_jz_j=0$, and no strict dominance | Immersion, with nominal global collisions | $\Theta(\log N)$ |
| At least one signed sum $\sum_j\varepsilon_jz_j=0$ | A genuine tangent defect and exact collisions in every tube | $\Theta(N)$ |

These three alternatives exhaust all positive profiles. Constants may depend on $g,b,B_b,\rho$; the classification makes no uniform-in-profile or shrinking-radius assertion.

*Proof of the first two rows.* Strict dominance gives the zero-pilot conclusion as above. If there is no signed balance and strict dominance fails, the equality boundary is excluded because it is itself a signed balance. Therefore the maximum is strictly smaller than the sum of the other moduli, so Theorem I.2.1 gives a nominal collision. Lemma VI.4.1 gives immersion everywhere, and Theorem VI.8.2 yields the matching logarithmic budget.

*Proof of the third row, without assuming a cubic local singularity.* A signed balance gives a nominal primary tangent defect. All old coordinates kill its centered physical tangent $v$, while augmented immersion forces $DB_b(x^*)v\ne 0$. The exact pair

$x_h^+=x^*+h v$, $x_h^-=x^*-h v$

has identical old data, calibration departure $\|C(v)\| h^2$, squared quotient separation $4h^2\|v\|^2$, and scalar pilot difference exactly $2h DB_b(x^*)v$. Choose

$h=c \min\{\sqrt{\rho},M^{-1/2}\}$

with a sufficiently small fixed constant. The two parameters are inside the tube and their Gaussian pilot relative entropy is bounded by a constant; base data supply no discrimination at all. The usual two-point argument gives

$$
 R_{N,M}(\rho)\ge c\min\{\rho,M^{-1}\}.
\tag{VI.9.6}
$$

For a fixed positive radius and $M\ge 1$, this is at least $c_\rho/M$. Conversely augmented bi-Lipschitz stability and the weighted residual bound (VI.8.6) give $R_{N,M}(\rho)\le C/M$, because $N\ge M$. Thus on this fixed tube

$$
 R_{N,M}(\rho)\asymp_{\rho}M^{-1},\qquad1\le M\le N.
\tag{VI.9.7}
$$

It follows that attaining order $N^{-1}$ requires and is achieved by order $N$ pilot exposures. No cubic exponent was used in this branch, and (VI.9.7) is not asserted uniformly as $\rho$ shrinks to zero. $\square$

### VI.9.3. Three explicit subfamilies with the same window and old mask

All three budget regimes are realized at every odd $g\ge 5$ by simple positive amplitude profiles. For $\kappa>0$, set

$$
 b_0=b_1=\kappa^{-1/2},\qquad
 b_j=\begin{cases}\kappa^{1/2},&j\ge2\text{ even},\\
                   \kappa^{-1/2},&j\ge3\text{ odd}.
       \end{cases}
\tag{VI.9.8}
$$

Then $b_0 b_1=1/\kappa$ and every other adjacent product, including the wraparound product, is one. Hence

$z=(\kappa,1,\ldots,1)$.

- If $\kappa>g-1$, strict dominance gives zero required pilot exposures.
- If $\kappa=1$, all amplitudes are one, and every signed sum of the $g$ unit moduli is an odd nonzero integer. The primary is an immersion but has at least the $g$ diagonal edge phases $p=\xi\boldsymbol1$, $\xi^g=1$, mapping to zero. The corresponding signals are characters $x_j=\xi^{-j}$. Therefore the logarithmic lower and upper pilot budgets apply. The full finite obstruction list, not only these character pairs, is used to choose $B_b$.
- If $\kappa=g-1$, the primary is exactly the full-support cubic boundary case. The fixed-positive-tube budget is linear. In this special subfamily the joint critical estimates of Part III give the finer bound

$$
 R_{N,M}(\rho)\asymp
       \min\{M^{-1},\rho+N^{-1/3}\},\qquad1\le M\le N.
\tag{VI.9.9}
$$

For clarity, the critical lower bound in (VI.9.9) combines the curved nominal pair, with old-data gap $O(h^3)$ and pilot gap $O(h)$, and the straight pair just used. Their Gaussian relative entropies are bounded by $C(Nh^6+Mh^2)$ and $C Mh^2$, respectively. They supply $\min\{N^{-1/3},M^{-1}\}$ and $\min\{\rho,M^{-1}\}$; taking the larger gives (VI.9.9) up to constants. The upper bound uses the critical cubic chord inequality of Theorem I.5.2 with noisy observable calibration, together with the augmented Lipschitz bound after rescaling the scalar pilot by $\sqrt{M/N}$. Thus (VI.9.9) relies specifically on the cubic boundary theorem of Part I and is not extrapolated to every signed-balance profile.

## VI.10. Boundary examples and a small physical realization

### VI.10.1. Three equal moduli: exactly a triple collision, with no tangent defect

Take $g=3$, $z=(1,1,1)$ and

$Ap=(p_1-p_0,p_2-p_0)$.

All modulus multiplicities consist of one odd group, so this is non-pairable. Every signed sum of moduli is one of $\pm1,\pm3$, so the primary is an immersion everywhere. In (VI.2.1), $f_\varepsilon(r)=m \theta$ with $m\in\{\pm1,\pm3\}$ and $0 < \theta\le \pi/2$. The only roots in $\pi\mathbb Z$ occur for $m=\pm3$ at $\theta=\pi/3$. Formula (VI.2.4) gives precisely the three diagonal points

$$
 (1,1,1),\quad(\omega,\omega,\omega),\quad
 (\omega^2,\omega^2,\omega^2),\qquad \omega=e^{2\pi i/3},
\tag{VI.10.1}
$$

all mapping to zero. Thus the complete non-diagonal collision list has six ordered pairs and there are no other collisions. The scalar $\Im p_0$ separates these three points, so augmenting by it is globally bi-Lipschitz.

This example has a direct three-point WDD realization. Set $n=g=3$, $s=0$, $t=1$, $b=(1,1,1)$, and the known window $w=(1,2,0)$. Use all lag-zero coordinates to observe $|x|^2$, and retain primary lag-one frequencies $k=1,2$ and their conjugates. Here $D_1^w=2e_0$, so $G_1(k)=2$ at every frequency; the primary matrix is the two non-DC Fourier rows, with kernel $(1,1,1)$. Also $G_0(k)=1+4 \omega^{-k}$ never vanishes, so the magnitude readout is observable.

The omitted coefficient is $H_{1,0}=2\sum_jp_j$. On the three points (VI.10.1), its imaginary part is $0,+3 \sqrt{3},-3 \sqrt{3}$, so a single normalized imaginary quadrature resolves the entire fiber and a calibration tube. The corresponding object representatives are $x^{(\xi)}=(1,\overline\xi,\overline\xi^{\,2})$ for $\xi\in\{1,\omega,\omega^2\}$. This is a verification example of branch resolution, not a claim that character-signal ambiguities or recovery of a missing DC coefficient are new phenomena.

### VI.10.2. Four equal moduli: a continuous collision curve

For $g=4$, $z=(1,1,1,1)$ and any corank-one $A$ with that kernel, put

$$
 p(\theta)=(e^{-i\theta},e^{-i\theta},-e^{i\theta},-e^{i\theta}),
$$

$$
 q(\theta)=(e^{i\theta},e^{i\theta},-e^{-i\theta},-e^{-i\theta}),
 \qquad0 < \theta\le\pi/2.
\tag{VI.10.2}
$$

Both products are one and $p-q=-2i \sin(\theta) z$. Their chord norm varies, giving a genuine continuum of ordered collision pairs. This is the identically zero sign branch $(+,+,-,-)$. It disproves any unconditional finite-collision assertion for full-support even-dimensional kernels. It does not contradict Theorem VI.7.2: a suitable same-primary-lag real row can still separate every one of these and all other secants.

### VI.10.3. Why full support is essential even for the special scalar theorem

Take $g=3$, $z=(1,1,0)$. For arbitrary $|\alpha|=1$ and $0 < \theta\le \pi/2$, set

$$
 p=(\alpha e^{-i\theta},-\alpha e^{i\theta},-\alpha^{-2}),
 \quad
 q=(\alpha e^{i\theta},-\alpha e^{-i\theta},-\alpha^{-2}).
\tag{VI.10.3}
$$

Their products are one and their chord is $-2i \alpha \sin(\theta) z$. Thus every complex direction along the kernel is an actual real secant. Any one added real linear functional has a nonzero real kernel direction within the complex line, so some pair (VI.10.3) remains a collision. The product constraint loses its direction restriction because $\prod_jz_j=0$. This is why Theorem VI.7.2 does not extend by continuity to kernels with zero coordinates.

## VI.11. Exactness, prior work, and limitations

For algebraic input data, the finite obstacle list admits exact real-algebraic descriptions. One can use the original equations $|p_j|^2=|q_j|^2=1$, $\prod_jp_j=\prod_jq_j=1$, $A(p-q)=0$, and $\|p-q\|^2>0$, split into real and imaginary parts. Non-pairability proves that this real solution set is finite; standard exact real-algebraic elimination and root isolation can describe its points and evaluate the required zero tests. This is an existence of an exact algebraic procedure, not a polynomial bit-complexity claim. The arcsine parameterization is a useful finite mathematical description, not an excuse to treat arbitrary transcendental root tests as decidable. For arbitrary real-oracle inputs, no finite exact equality oracle or effective complexity assertion is made.

The same caution applies to detecting full support, rank, equal moduli, and signed balances. Floating thresholds cannot establish an exact zero, an exact repeated modulus, or an exact cancellation without certified error/separation information. The constants deteriorate near unobservability, zero amplitudes, vanishing kernel coordinates, unresolved hyperplanes, or the limits of the chosen tube. All noise statements are fixed-dimensional additive Gaussian statements with known covariance normalization. No Poisson model, blind-window recovery, efficient global optimization, or uniform-in-dimension constants are claimed.

Melnyk and Römer [16] use first and second correlation diagonals to recover discarded DC information in their background model. The examined preprint's Theorem 10 uses a real linear system; Theorems 11--12 give phase-object ambiguity and uniqueness results under stated window assumptions. Cross-lag consistency, character ambiguities, and DC completion are established ingredients. This part's results concern the specified complete obstruction geometry, whole-calibration-tube recovery, scalar compression, and separate local/global pilot bounds. Compact-embedding and measurement-perturbation tools are also established [11,15].

No theorem is proved here asserting that two generic real statistics repair every pairable continuous collision family. The one-dimensional arc description does not by itself supply that additional conclusion.

## VI.12. Finite diagnostic checks

The finite diagnostic calculations include exact symbolic product/chord checks for the three-point triple alias, the four-point continuous family, and the zero-support counterexample; the physical window correlation arrays and transfer bounds for $g=5,7,9,11$; the null vector and three explicit amplitude regimes; the old-mask character aliases; 700 sampled product-constraint identities; and the equally spaced same-lag line sensitivity for $g=3,\ldots,49$.

The finite numerical diagnostics corroborate formulas and physical indexing. They do not certify a uniform continuum statement, replace the analytic finiteness proof, establish the statistical rates, or constitute an independent audit.



# Part VII. Sharp multiple-erasure recovery and exact decoding

## VII.1. Fixed model and exact scope

Let n=k r, with r an even positive integer at least two, k at least two, and n at least four. Let F be the unitary n-point Fourier transform, with (Fq)_h=n^(-1/2) sum_j q_j exp(-2 pi i h j/n). Erase the k complex frequencies

    K={a,a+r,...,a+(k-1)r} modulo n.

Retain all other complex Fourier coordinates. The parameter is the full phase cycle

    P_n={p in C^n: |p_j|=1, product_j p_j=1}.

An added statistic is an arbitrary real linear functional of the omitted same-lag complex Fourier coordinates. The number m counts independent real scalar statistics, not complex frequencies, detector pixels, or raw optical exposures. The permitted added rows can mix omitted frequencies and their conjugates. They are not required to be complex linear.

Write chi_j=exp(2 pi i a j/n). The complex null space of the retained map is

    V={v: v_j=chi_j lambda_c, c=j mod k, lambda in C^k}.

Each group c has exactly r coordinates. This Fourier aliasing description follows by the invertible k-point Fourier change of coordinates on the erased frequency coefficients. In particular dim_C V=k.

The principal theorem is an exact minimization over all such additional real linear statistics, and its lower bound includes arbitrary real mixing, not just coordinate selection. The sharp result is proved first for equal magnitudes. A single fixed construction then works for every strictly positive amplitude profile, and together with measured magnitudes on entire amplitude boxes. No prior identification assumption on the retained primary map is used.

## VII.2. An exact real secant cone for repeated-coordinate Fourier spaces

For a nonzero vector v, call its real line a secant direction if t v=p-q for some nonzero real t and p,q in P_n. Let S be the union of all such lines together with zero. The inherited identity gives product_j(p_j-q_j) in R because n is even. The following converse is special to V and is the new ingredient enabling exact lower bounds.

**Theorem VII.2.1.** For the space V above,

    S intersect V = {v in V: Im(product_j v_j)=0}
                  = {v(lambda): Im((product_c lambda_c)^r)=0}.

The harmless nonzero real factor product_j chi_j=(-1)^(a(n-1)) explains the second equality. In particular the cone is already closed. Every nonzero vector in the displayed algebraic cone is a positive real multiple of an actual chord; this is stronger than membership in a limiting or complexified cone.

*Necessity.* For each d_j=p_j-q_j, conjugate(d_j)=-d_j/(p_j q_j). Multiplication and the two product-one constraints give conjugate(product d)=(-1)^n product d=product d.

*Sufficiency with a zero coordinate group.* Let v have at least one zero group. On each nonzero group its r coordinate magnitudes agree. Partition that group into r/2 pairs and choose opposite chord-endpoint signs inside each pair. For sufficiently small t>0, put a_j=|v_j|, zeta_j=v_j/a_j and theta_j=arcsin(t a_j/2). On nonzero coordinates define

    p_j=i epsilon_j zeta_j exp(-i epsilon_j theta_j),
    q_j=i epsilon_j zeta_j exp(+i epsilon_j theta_j).

Then p_j-q_j=t v_j. Opposite signs on each equal-modulus pair make the product ratio one. At zero coordinates take p_j=q_j. The phase of one such common coordinate may be chosen so that both total products equal one. Thus every direction with a zero group is an actual real secant, irrespective of its nonzero phases. A nonzero group contains at least two coordinates; the construction never attempts a one-coordinate chord.

*Sufficiency with all groups nonzero.* Partition every equal-modulus group into pairs. Let zeta=product_j zeta_j, which is +1 or -1 under the real-product hypothesis. Initially choose one plus and one minus sign in every pair. The signed angle sum is zero, the sign product is (-1)^(n/2), and i^n times that sign product is one. Therefore the two products in the preceding formulas both equal zeta. If zeta=+1, any sufficiently small positive t gives the required chord.

If zeta=-1, select two distinct coordinate pairs, one containing a largest coordinate modulus A and another of modulus B>0. There are at least two pairs because n>=4. They may lie in the same group. Replace each selected balanced pair by two plus signs. The total sign product is unchanged. The new signed angle sum is

    2 arcsin(t A/2)+2 arcsin(t B/2).

It is zero at t=0 and is strictly greater than pi at t=2/A. Hence at some strictly positive t < 2/A it equals pi. Both endpoint products are then -zeta=1, while p-q=t v still holds. This proves the claim.

The restriction n>=4 is essential to this particular algebraic description. For n=2, the vector (i,i) has real product but is not a real secant of P_2.

## VII.3. Exact minimum added real dimension

Let T denote the full real measurement map after adding m real linear statistics to the retained complex Fourier rows. Its residual real null space E is a real linear subspace of V of dimension at least 2k-m. Injectivity on P_n is equivalent to E meeting the cone in Theorem VII.2.1 only at zero. In that case the compact normalized-secant criterion also gives a global lower Lipschitz bound.

**Theorem VII.3.1 (sharp parity law).** The minimum possible number of additional same-lag real linear statistics is

    m_min = 2k-2,  if k is even;
    m_min = 2k-1,  if k is odd.

Every construction attaining the bound below is globally bi-Lipschitz on all phases. The two-dimensional null space in the even case couples the erased groups by complex conjugation; it is not a direct product of independent corank-one repairs.

*First lower bound: residual dimension cannot exceed two.* If dim_R E>=3, the coordinate map lambda_0:E->C has a nonzero kernel. Thus E contains a nonzero vector with a zero group, which is an actual chord direction by Theorem VII.2.1. Therefore m>=2k-2.

*Odd-k obstruction to a two-dimensional residual space.* Suppose dim_R E=2 and choose a real-linear isomorphism R^2->E. Let ell_c:R^2->C be its c-th group-coordinate map. If any ell_c is singular, there is a nonzero vector with a zero group and therefore a collision. Otherwise every ell_c is a real-linear isomorphism. Along the unit circle each ell_c has nonzero values and winding number +1 or -1 according to the sign of its real determinant. The product

    W(theta)=(product_c ell_c(cos theta,sin theta))^r

has winding number r sum_c sign(det ell_c). When k is odd that sum is an odd integer, hence nonzero. A continuous nonvanishing complex loop of nonzero winding cannot avoid the real axis: if it avoided the real axis, its image, being connected, would lie in one of the two half-planes and admit an argument in an interval of length pi, forcing zero winding. Thus Im W(theta)=0 somewhere. Theorem VII.2.1 gives a collision. Consequently for odd k, m>=2k-1.

*Even-k construction.* Partition the k groups into equal sets J_+,J_-. Choose unit constants c_c such that

    (product_c c_c)^r is purely imaginary.

For example take all c_c=1 except one c_c=exp(i pi/(2r)). Define

    E={v: v_j=chi_j c_c z if c in J_+,
               chi_j c_c conjugate(z) if c in J_-, z in C}.

Every nonzero vector in E has full support. Its product is a nonzero purely imaginary constant times |z|^n, so Theorem VII.2.1 excludes every secant. This E has real dimension two. Choose 2k-2 real rows forming an orthonormal basis of V intersect E-perpendicular in the underlying real Euclidean space. Together with the retained Fourier rows they have kernel exactly E.

*Odd-k construction.* Choose the same unit constants and put

    E={v: v_j=chi_j c_c t, t in R}.

Since n is even, every nonzero vector again has purely imaginary product. The space has real dimension one. An orthonormal basis of V intersect E-perpendicular supplies 2k-1 rows.

These constructions prove both upper bounds and complete the theorem.

**Exact design test.** For an arbitrary two-dimensional candidate residual space parameterized by ell_c(x,y), successful same-lag repair is equivalent to the homogeneous real binary form

    Im((product_c ell_c(x,y))^r)

having no nonzero real zero. Thus the test includes all global collisions and limiting secants. Zero winding is necessary but is not asserted sufficient; the definite binary-form condition is the exact test. It can be checked with real polynomial methods on the two affine projective charts. No favorable bit complexity for arbitrary real input is asserted.

## VII.4. Sharp optimal global conditioning

The next normalization is fixed: after the added rows are installed, all retained and added real measurement rows are orthonormal. Equivalently T is the orthogonal projection onto E-perpendicular followed by an isometry. This is a normalization of divided, unitary Fourier edge data, not an assertion that dividing physical WDD coefficients preserves unit raw-noise variance.

For a linear map T define

    kappa(T)=inf_{p!=q in P_n} ||T(p-q)||/||p-q||.

**Lemma VII.4.1 (flat-vector distance from the product-real cone).** Let n>=4 be even. If ||e||=1, every |e_j|=1/sqrt(n), and product e is nonzero purely imaginary, then for every unit d whose product is real,

    Re ⟨e,d⟩ <= cos(pi/(2n)).

The same inequality holds after replacing e by any other flat unit vector with purely imaginary product.

*Proof.* If any d_j=0, Cauchy-Schwarz gives Re⟨e,d⟩<=sqrt((n-1)/n). This is at most cos(pi/(2n)), since n sin^2(pi/(2n))<=pi^2/(4n) < 1 for n>=4.

Otherwise write d_j=|d_j| exp(i(arg e_j+theta_j)). Multiplying individual coordinates by -1 preserves the real-product constraint and can only increase the real inner product when it changes a negative cosine to a nonnegative one. We may therefore suppose theta_j lies in [-pi/2,pi/2]. The product-phase difference is pi/2 modulo pi, so sum_j |theta_j|>=pi/2. Decrease nonnegative angles |theta_j| if necessary until their sum is pi/2. This increases their cosines squared. For nonnegative a,b with a+b<=pi/2,

    cos^2 a+cos^2 b
      =1+cos(a+b) cos(a-b)
      <=1+cos(a+b)
      =2 cos^2((a+b)/2).

Repeated pair averaging, followed by continuity, therefore gives

    sum_j cos^2 theta_j <= n cos^2(pi/(2n)).

Cauchy-Schwarz in the nonnegative radial variables gives

    Re⟨e,d⟩ = (1/sqrt(n)) sum_j |d_j| cos theta_j
             <= sqrt((1/n) sum_j cos^2 theta_j)
             <= cos(pi/(2n)).

This proves the lemma.

**Theorem VII.4.2 (optimal normalized stability).** The constructions in Theorem VII.3.1 attain

    kappa(T)=sin(pi/(2n)).

Moreover no orthonormally normalized noncomplete same-lag completion of this Fourier-erasure experiment can have a larger global lower coefficient. Thus the exact minimum statistic budgets and the best possible global lower coefficient are attained simultaneously.

*Lower bound for the constructions.* Every unit vector e in the constructed E is flat and has purely imaginary product. Lemma VII.4.1, optimized over unit e in E, gives ||P_E d||<=cos(pi/(2n)) for every unit real secant d. Pythagoras yields ||T d||>=sin(pi/(2n)). This applies to every chord of the full phase cycle, not merely chords lying inside V.

*Equality.* Fix a unit e in E and put d=exp(i pi/(2n)) e. Then product d is real and d belongs to V; Theorem VII.2.1 realizes its real direction by an actual chord. In the odd-k case E is a real line, so i e is real-orthogonal to E. In the even-k construction the equal cardinalities of J_+ and J_- imply iE is real-orthogonal to E: the imaginary part of the Hermitian inner product of any two vectors of E cancels between the equally sized conjugate group sets. Hence ||T d||=sin(pi/(2n)), proving equality.

*Upper bound for every noncomplete design.* Such a design has a nonzero residual real null vector v in V; normalize it. If v has a zero group it is already a real secant and kappa=0. Otherwise rotate v by a common complex phase theta with |theta|<=pi/(2n) until product(exp(i theta)v) is real. The rotated vector remains in V and is an actual secant direction by Theorem VII.2.1. Since T v=0 and ||T||=1,

    ||T(exp(i theta)v)||=|sin theta| ||T(i v)||
                           <=sin(pi/(2n)).

This proves the universal upper bound.

The inverse condition number is asymptotic to 2n/pi and is at most n for n>=2, by sin(pi/(2n))>=1/n. There is no exponentially small unnamed compactness constant in this normalized edge statement.

## VII.5. Explicit two-real-statistic construction for two erased frequencies

Let n=2r>=6 and erase frequencies a and a+r. For this section r may be odd or even. Let c_a,c_{a+r} denote the two missing unitary Fourier edge coefficients. Define the normalized even/odd block coefficients

    alpha=(c_a+c_{a+r})/sqrt(2),
    beta =(c_a-c_{a+r})/sqrt(2).

Choose psi=pi/(2r). Retain the real and imaginary parts of the widely-linear statistic

    W=(beta-exp(i psi) conjugate(alpha))/sqrt(2).

Both real rows have norm one in the omitted four-real-dimensional space and are mutually orthogonal. Its residual null space is beta=exp(i psi) conjugate(alpha). In the spatial edge coordinates a residual vector is proportional to

    chi_j z                    on even j,
    chi_j exp(i psi) conjugate(z) on odd j.

Its coordinate product is a nonzero purely imaginary constant times |z|^n. Therefore the same closed-secant argument repairs all phases with two real statistics. A full complex omitted coefficient would instead leave a complex Fourier line and, at flat magnitudes, still have true ambiguities. The new statistic uses conjugate coupling between the two missing directions.

**Theorem VII.5.1.** For every even n>=6 and equal magnitudes, two is the exact minimum number of additional real continuous statistics required when they are restricted to the same-lag real-linear model; indeed one real continuous auxiliary observation of any kind cannot suffice for this old mask. The above two real linear statistics attain global Lipschitz recovery. They have normalized global lower coefficient sin(pi/(2n)).

*One-statistic lower bound, including nonlinear statistics.* The old-zero fiber contains the circle

    p_j=chi_j z on even j,
    p_j=chi_j gamma conjugate(z) on odd j,
    |z|=1,

where gamma is any unit scalar chosen so that product chi times gamma^r=1. The circle is embedded in P_n, and all its Fourier coordinates outside {a,a+r} vanish. A continuous real-valued function on a circle cannot be injective: its minimum and maximum split the circle into two arcs, on each of which the intermediate value theorem produces the same strict intermediate value. Thus zero or one real additional continuous observation cannot identify this fiber.

For even r the sharp coefficient follows directly from Theorem VII.4.2. For odd r>=3, the full-support part of Theorem VII.2.1 still holds for these two groups. To verify this, let A>=B be their two coordinate magnitudes. Pair all but three coordinates of the A-group and all but one coordinate of the B-group with opposite endpoint signs. Assign plus signs to the three remaining A-coordinates and choose sign s in {+1,-1} on the remaining B-coordinate. The signed angle sum is 3 theta_A+s theta_B, which reaches at least pi at t=2/A and starts at zero. Thus it equals pi at some positive t. The prefactor i^n product epsilon equals (-1)^((3+s)/2): +1 for s=+1, and -1 for s=-1. The choice s=+1 realizes negative product phase, and s=-1 realizes positive product phase. If exactly one group is nonzero and r is odd, let A be its common modulus, take every nonzero endpoint sign to be plus, and set theta=pi/r and t=2 sin(pi/r)/A. Since r>=3, theta lies in (0,pi/2], so the endpoint construction is valid. The signed angle sum is r theta=pi, making the two endpoint products equal; the phase of one common zero coordinate then sets both products to one. This supplies the zero-group construction in this two-group case. The general k-group theorem remains stated only for even r. The rotated flat residual vector used for equality has both groups nonzero. Lemma VII.4.1 gives the lower bound and this explicit full-support chord gives equality.

The two-real minimality statement for odd r therefore uses the displayed circle, not the even-r winding classification.

## VII.6. One fixed design for every positive amplitude profile

The same constructed T acts on the physical edge vector

    q_j=x_j conjugate(x_{j+1}).

For a fixed strictly positive magnitude vector b and phases p in P_n, q_j=b_j b_{j+1}p_j. If q and q' share these magnitudes, then

    product_j(q_j-q'_j)=(product_j b_j b_{j+1}) product_j(p_j-p'_j) in R.

Consequently Lemma VII.4.1 proves, with the exact same fixed T and no dependence of the pilot coefficients on b,

    ||T(q-q')|| >= kappa ||q-q'||,
    kappa=sin(pi/(2n)).

Thus all positive amplitude profiles are identified; in phase-edge distance the coefficient is at least (min_j b_j b_{j+1}) kappa. The construction works also when the retained primary is globally noninjective or has nontrivial tangent defects. Equal magnitudes certify optimality of the uniform edge coefficient and the even-r statistic budget; arbitrary profiles may require fewer statistics, which is not excluded.

This amplitude independence is a consequence of applying the design to q-space. Constructing an amplitude-dependent null plane in p-space would obscure this stronger fact.

## VII.7. Global physical recovery on an entire amplitude box

Fix 0 < m<=M < infinity and the full class of complex signals with m<=|x_j|<=M. Observe

    Q(x)=( |x|^2, T q(x) ).

The output includes measured magnitudes, not an external exact calibration oracle in the noisy experiment. Let d(x,y)=min_{|eta|=1}||x-eta y||. Put

    kappa=sin(pi/(2n)),
    C_n=1/(sqrt(2) sin(pi/n)),
    A=M C_n/(m^2 kappa),
    B=(1+2M A)/(2m).

**Theorem VII.7.1.** Uniformly on the whole amplitude box,

    d(x,y) <= A ||Tq(x)-Tq(y)|| + B || |x|^2-|y|^2 ||,

and

    ||Q(x)-Q(y)|| <= 2 sqrt(2) M d(x,y).

In particular the same finite collection of added real statistics gives global bi-Lipschitz recovery on the entire amplitude box. No small nominal tube and no nominal-amplitude-dependent design are needed. The displayed inverse coefficient grows at most quadratically in n when m,M are fixed.

*Proof.* Write x_j=a_j u_j and y_j=b_j v_j with positive a,b and unit u,v. Let r_j=a_j a_{j+1}, t_j=b_j b_{j+1}, and let p(u)_j=u_j conjugate(u_{j+1}). Then

    ||a-b|| <= (1/(2m)) ||a^2-b^2||,
    ||r-t|| <= 2M ||a-b||.

Compare q(x)=r p(u) first with the hypothetical equal-amplitude edge vector r p(v). The result of Section 6 and ||T||=1 give

    ||p(u)-p(v)||
       <= (1/(m^2 kappa)) [ ||Tq(x)-Tq(y)||+2M||a-b|| ].

For w_j=u_j conjugate(v_j), the cycle Laplacian identity and its second eigenvalue 4 sin^2(pi/n) imply

    min_eta ||u-eta v|| <= C_n ||p(u)-p(v)||.

Indeed, with R=sum w_j, the edge energy is at least 4 sin^2(pi/n)(n-|R|^2/n), while the squared quotient distance is 2n-2|R| and n-|R|^2/n is at least half that distance. Finally

    d(x,y)<=||a-b||+M min_eta||u-eta v||.

Substitution proves the lower inverse estimate. For the forward estimate, align y by any phase and use the elementary coordinate bounds || |x|^2-|y|^2 ||<=2M||x-y|| and ||q(x)-q(y)||<=2M||x-y||, together with ||T||=1. Minimize over the phase.

## VII.8. Literal three-site WDD implementation

For every even n>=6 take the known window w=(1,2,4,0,...,0). With the inherited WDD conventions,

    G_0(h)=1+4 omega^(-h)+16 omega^(-2h),
    G_1(h)=2+8 omega^(-h),

so |G_0(h)|>=11 and 6<=|G_1(h)|<=10. Lag-zero WDD data therefore give |x|^2 by an invertible fixed Fourier transform and division. The lag-one data divided by their known nonzero window factors and sqrt(n) give exactly the unitary Fourier coordinates of q. Lag minus one consists of conjugate partners; it is represented in independent real Fourier coordinates and is not counted twice.

Erase precisely the k lag-one frequencies K and their conjugate partners. The retained primary has complex nullity k. Every added row above is a fixed real linear combination of physically available omitted lag-one coordinates, including their conjugates. Because it uses only omitted coefficient orbits, it is independent of the retained coordinates under real white Gaussian intensity noise before any within-pilot whitening. Its finite-dimensional noise covariance is explicitly determined by the known nonzero window factors and can be whitened; scalar normalization must be included when reporting a physical noise coefficient. The exact kappa theorem is stated in divided unitary edge coordinates and is not falsely advertised as unchanged raw detector variance.

The acquisition model is retention of Fourier statistics from the raw intensity array. The result proves a sharp number of retained real statistics, not a smaller detector pixel count. No unavailable window-zero coefficient is restored. The whole amplitude-box theorem applies directly to the actual nonvanishing signals for this one fixed window.

## VII.9. Relation to the inherited results and residual limits

The general 2k-1 upper bound alone follows by reducing a complex null space to one full-support real line and using the old product identity; it should not be counted as the principal new contribution. The new package is the exact real-secant cone on a nontrivial many-frequency aliasing family, the even/odd sharp lower bounds over all real linear restorations, the optimal global coefficient at those minimal budgets, and the amplitude-independent whole-box WDD construction. The explicit two-frequency construction also shows that a full missing complex coefficient can be an inferior choice to two conjugate-coupled real mixtures of both frequencies.

This does not classify arbitrary Fourier erasure sets, does not claim that the same-lag lower bound applies to arbitrary nonlinear cross-lag observations, and does not turn a retained-statistic budget into a raw detector budget. The two-frequency one-real lower bound is stronger because its circle argument applies to any continuous real auxiliary statistic. For k>2, no matching nonlinear auxiliary budget is asserted. The comparison is limited to the recorded literature and does not certify global priority.

Section VII.10 supplies the exact finite decoder. Its guarantee concerns noiseless real arithmetic, rather than finite-precision noisy reconstruction or polynomial bit complexity.


## VII.10. A finite exact decoder for any number of erased frequencies

### VII.10.1. Observation and computational conventions

Let n=k r>=4, with r even. The phase signal has nonzero amplitudes b_j and physical edge variables q_j=x_j conjugate(x_{j+1}), with cyclic indices. Consequently |q_j|=b_j b_{j+1}=:w_j and product_j q_j=product_j b_j^2>0. The old observation retains the Fourier coordinates outside an arithmetic coset of k erased frequencies. The additional real statistics are the minimal completion from the geometric module. Collect the old and new observations into a real orthogonal projection L onto E-perp, represented in any orthonormal real row basis. The known amplitudes come from the separate, observable lag-zero channel.

For odd k, E is a real line generated by a known full-support flat vector v. For even k, E is a real plane with a known parametrization

    E(z)_j = c_j z                 (j in J_plus),
    E(z)_j = c_j conjugate(z)      (j in J_minus),

where |c_j|=1/sqrt(n), each set has n/2 indices, and the phase of product_j c_j is strictly nonreal. With the optimum design it is purely imaginary. Every nonzero E(z) has nonreal coordinate product. For odd k the analogous real-line product is purely imaginary, because n is even.

The real lift y=L^* Lq is determined by the retained Fourier coordinates and the known real completion coordinates. All vectors compatible with the linear observation are precisely y+E. For an arbitrary dense orthonormal completion basis, the coordinate conversion can cost O(k^2); precomputation alone does not remove this online cost. The following particular choice of basis has a fast lift.

**Lemma VII.10.0 (a fast completion basis).** The optimal residual spaces of Part VII admit an orthonormal completion basis whose linear lift costs O(n log n) real arithmetic operations from the divided retained Fourier statistics and the added real statistics. This excludes acquisition and the transformation of an entire raw intensity array into those statistics.

*Proof.* Identify the omitted k complex Fourier coordinates with R^(2k), using real and imaginary parts with their usual Euclidean norm. The unitary Fourier map carries E to a real subspace E_hat of dimension d=1 for odd k or d=2 for even k. Its displayed spatial generators give an explicit orthonormal basis u_1,...,u_d after a Fourier transform. A Householder reflection H_1 sends u_1 to the last standard basis vector e_(2k): when u_1 is not already e_(2k), take h_1=(u_1-e_(2k))/||u_1-e_(2k)|| and H_1=I-2h_1 h_1^T; otherwise use the identity. If d=2, H_1 u_2 is perpendicular to e_(2k). A second reflection, supported on its orthogonal complement, sends H_1 u_2 to e_(2k-1) while fixing e_(2k), with the same formula and the identity convention when the two vectors coincide. Thus Q=H_2 H_1 (or Q=H_1 when d=1) is orthogonal and sends E_hat onto the last d coordinate axes.

Choose the first 2k-d rows of Q as the added real statistics on the omitted Fourier coordinates. These are admissible real linear statistics with exactly the minimum count proved above, and their common kernel is E_hat. Given their observed values s, the omitted coordinates of the orthogonal lift are Q^T(s,0,...,0). Each reflection needs one dot product and one vector update, hence O(k) arithmetic and O(k) stored coefficients. Combine these coordinates with the retained Fourier coefficients and apply one inverse FFT to obtain y. Construction of the at most two generators and reflections also uses O(n log n) arithmetic once the mask is fixed. The resulting residual E, orthonormal normalization, and all sharp geometric bounds are unchanged. This proves the lemma. QED.

The arithmetic complexity statements count real arithmetic, square roots, and exact comparisons. They are not floating-point stability guarantees, polynomial bit-complexity claims, or exact-decision algorithms for arbitrary real-oracle inputs.

### VII.10.2. At most two candidates, independently of the number of erasures

**Theorem VII.10.1 (finite exact decoder).** Suppose the data are exact and generated by a nonvanishing signal. After the linear lift y and the amplitudes have been computed, the completed observation admits an exact decoder that generates at most two candidates and checks O(n) scalar relations. The final accepted edge vector is unique. Its phase object is then recovered up to a global phase in O(n) operations. The statement holds for every positive amplitude vector and every admissible number k of erased complex Fourier coordinates.

*Proof, odd k.* Every compatible edge vector has the form q=y+t v, t real. Choose any j; full support gives v_j!=0. The equation

    |v_j|^2 t^2 + 2 Re(y_j conjugate(v_j)) t + |y_j|^2-w_j^2 = 0

has at most two real roots. For each root test all n modulus constraints and the complex product identity product q=product b^2. These tests are necessary. They are also sufficient: put p_j=q_j/w_j. Then |p_j|=1 and product p=1, so the phases of a nonvanishing object can be reconstructed by propagation around the cycle. The established global injectivity of L on this fixed-amplitude fiber means that exactly one of the candidates passes all tests.

*Proof, even k.* Write q=y+E(z). At a plus index, the modulus constraint becomes the circle

    |z+a_j|=w_j/|c_j|,       a_j=y_j/c_j.

At a minus index it becomes

    |z+a_j|=w_j/|c_j|,       a_j=conjugate(y_j/c_j).

There must be two distinct centers. Indeed, if every a_j equals a, every compatible edge vector equals E(z+a). This has nonreal coordinate product whenever z+a!=0; the amplitudes are positive, so the zero case is impossible. This contradicts product q=product b^2>0. Hence an O(n) scan finds two distinct centers. Two distinct circles intersect in at most two points. Their intersection is computed from the radical axis and one quadratic equation. Test the resulting candidates against all n circles and the product identity. Existence follows from the hypothesis that the data are generated by a true object, and uniqueness follows from the global injectivity proved in the geometric module. Each candidate check takes O(n) operations.

Finally fix x_0=b_0 positive. The relation q_j=x_j conjugate(x_{j+1}) gives

    x_{j+1}=conjugate(q_j/x_j).

Nonvanishing amplitudes make the divisions legitimate, and the product constraint closes the cycle. This takes O(n) operations and gives the unique object modulo a common phase. QED.

### VII.10.3. Complexity, scope, and noise

The decoder has three separate costs: the physical linear transform and amplitude readout; formation of the real lift, which costs O(n log n) for the explicitly constructed Householder completion in Lemma VII.10.0; and O(n) exact candidate generation, verification, and phase propagation. A generic dense row-basis conversion can instead cost O(k^2), and up to O(n^2); precomputing an arbitrary basis does not imply a fast online lift. The reconstruction involves no enumeration of 2^n sign branches, no search over global collision pairs, and no optimization in a dimension growing with k. No O(n log n) bound is asserted for reading or transforming an entire n-by-n raw intensity array.

The real arithmetic theorem is an exact-data statement. Near tangency of the selected circles, the displayed quadratic formula need not be numerically stable. It must not be cited as a stable noisy algorithm merely because the observation map is bi-Lipschitz. A noise theorem may use a nearest-point estimator and the established global lower Lipschitz coefficient, but that estimator is a separately specified statistical procedure. Efficient, stable finite-precision noisy decoding is not asserted by Theorem VII.10.1.

For algebraic exact input, the formulas generate only finitely many candidates using linear and quadratic operations over the supplied coefficient field; exact verification may be carried out in that field and its quadratic extension. We do not bound bit growth or the cost of algebraic-number equality in this module.

### VII.10.4. What is new relative to the inherited one-direction decoder

The corank-one decoder in Part I treated one missing complex direction. Here an unbounded number k of interacting missing Fourier coordinates is reduced, by the sharp parity-dependent real completion, to one real line or one conjugate-coupled real plane. The proof covers all signals of every positive amplitude profile. The maximum two-candidate count is independent of k. The missing directions are not solved as k independent corank-one problems: the single physical cycle product constraint couples the entire arithmetic coset and rules out the common-circle continuum.

This is a result for the stated arithmetic masks with even repetition number r. It does not solve arbitrary-mask subspace completion, does not reduce the raw camera-pixel count without a statistic-acquiring device, and does not claim global priority beyond the recorded literature search.


# Part VIII. Uniform amplitude-box recovery and the pilot-budget threshold

## VIII.1. Model, exact claims, and what is new

Fix an odd length `g=2k+1>=5`, numbers `0 < m<=U`, and the single physical window
`w=(1,2,4,0,...,0)`. Let

\[
 X_{m,U}=\{x\in\mathbb C^g:m\le |x_j|\le U\}/\mathbb T,
 \qquad d(x,y)=\min_{|\zeta|=1}\|x-\zeta y\|_2.
\]

The old observations retain all lag-zero WDD coefficients and all lag-one
coefficients except DC, together with conjugates. The available pilot menu
contains lag two and its conjugate. We use the same unitary real representation
of raw intensity data as the inherited manuscript: a non-self-conjugate
coefficient contributes `sqrt(2) Re H` and `sqrt(2) Im H`. Consequently white
unit-variance raw intensity noise remains white in these coordinates. The
available lag-two coordinates form a real vector `E(x)` of dimension `2g`.
The old coordinates form `F_w(x)` of dimension `3g-2`.

The experiment has `N` old exposures. After their empirical mean is observed,
the statistician chooses a unit real vector `a` in the lag-two menu. On `M`
additional independent exposures, only the scalar `a.E` is retained. Thus

\[
 Y=F_w(x)+N^{-1/2}Z_0,\qquad
 a=a(Y),\qquad T=a(Y)\cdot E(x)+M^{-1/2}Z_1,
 \qquad 1\le M\le N,                                      \tag{VIII.1.1}
\]

where `Z_0,Z_1` are independent standard real Gaussian variables of their
respective dimensions. The direction is chosen from genuinely observed noisy
old data; it is not supplied the unknown amplitude profile or phase vector.
The retained-statistic count is one. This does not assert that only one detector
pixel was acquired, or that evaluating the statistic avoids acquiring a raw
array when a device does not directly implement the prescribed linear readout.

Here are the new conclusions proved below.

1. **Explicit uniform repair.** A two-branch, `O(g log g)` pilot-design algorithm
   selects one normalized real lag-two statistic from the noisy old data. It
   gives uniform risk `C_{g,m,U}(N^{-1}+M^{-1})` on the entire amplitude box,
   with explicit constants obtainable by arithmetic and elementary functions.
   No nominal profile, collision enumeration, or unquantified generic choice
   enters the design. A noisy reconstruction estimator is specified by compact
   minimum residual; polynomial running time is claimed for pilot design only.
2. **Exact amplitude-contrast boundary.** Put
   \[
   R=U/m,\qquad
   R_*(g)=\frac{1+\sqrt{k^2-k+1}}{k}.                       \tag{VIII.1.2}
   \]
   The whole box is free of all old-data tangent defects if and only if
   `R < R_*`. The exact uniform signed-balance margin below the boundary is
   `[k-1+2R-kR^2]/U^2`.
3. **Uniform resource phase transition.** If `1<=R < R_*`, the minimax risk,
   allowing arbitrary adaptive unit scalar pilot choices, satisfies
   \[
    c/N+c'e^{-CM}\le \mathcal R_{N,M}(m,U)
       \le C'/N+C''e^{-c''M}.                              \tag{VIII.1.3}
   \]
   Thus the least pilot budget for a uniform `O(N^{-1})` squared error is
   `Theta(log N)`. If `R>=R_*`, that budget is `Theta(N)`, even for adaptive
   pilot designs. For `R>R_*`, the full risk is `Theta(M^{-1})` for `1<=M<=N`.
   At `R=R_*`, we prove the sufficient lower bound
   `c min(N^{-1/3},M^{-1})`, not a full `Theta(M^{-1})` risk formula.

The earlier manuscript establishes per-profile scalar existence and
profile-dependent fixed-tube `0/log N/N` classifications. The statements here
concern a single explicitly specified adaptive procedure, an entire given
amplitude box, an exact uniform contrast threshold, and lower bounds against
adaptive unit-variance experiments. The new resource theorem is not obtained by
declaring the old constants uniform.

## VIII.2. The sharp signed-balance margin of an odd amplitude cycle

Write `b_j=|x_j|` and `z_j^(ker)=1/(b_j b_{j+1})`. The old primary map has a
tangent defect somewhere on its phase fiber exactly when
`sum_j sigma_j z_j^(ker)=0` for some signs `sigma_j`. This is the inherited
exact tangent criterion; we now optimize it over a whole amplitude box.

**Theorem VIII.2.1.** For `1<=R<=R_*`,

\[
 \min_{b\in[m,U]^g}\min_{\sigma\in\{\pm1\}^g}
 \left|\sum_j\frac{\sigma_j}{b_jb_{j+1}}\right|
       =\frac{f_k(R)}{U^2},\qquad
 f_k(R)=k-1+2R-kR^2.                                      \tag{VIII.2.1}
\]

For `R>=R_*`, this minimum is zero. When `R>R_*`, a zero can be attained with
every amplitude strictly inside `[m,U]`.

*Proof.* Put `y_j=U/b_j in [1,R]`. After flipping all signs, the number of
negative signs is at most `k`. For each fixed sign vector the polynomial
`sum sigma_j y_j y_{j+1}` is affine in every variable separately, so its
minimum on the cube is attained at a vertex. At a vertex let `A,B,C` be the
numbers of cyclic edges of types high-high, high-low, and low-low. Their weights
are `R^2,R,1`; `A+B+C=2k+1`. A mixed vertex has `B>=2`. The smallest signed sum
with at most `k` negatives is bounded below by the sum of all weights minus
twice the sum of the `k` largest weights.

If `A>=k`, this last expression is
`(A-2k)R^2+BR+C`. Its difference from `f_k(R)` is

\[
 (A-k)(R^2-1)+(B-2)(R-1)\ge0.                            \tag{VIII.2.2}
\]

If `A < k<=A+B`, put `d=k-A`; the difference is

\[
 d(R-1)^2+(B-2)(R-1)\ge0.                               \tag{VIII.2.3}
\]

If `A+B < k`, again put `d=k-A>B`; the difference is

\[
 (R-1)\{d(R+1)-(B+2)\}\ge0.                            \tag{VIII.2.4}
\]

The last inequality follows from `d>=B+1`, `B>=2`, and `R>=1`. At an all-low
or all-high vertex the signed sum is at least `1` or `R^2`. For
`1<=R<=R_*`, `0<=f_k(R)<=1`, so these vertices obey the same lower bound.
Returning from vertices to the cube gives a nonnegative lower bound for every
sign vector with at most `k` negatives. Applying an overall sign flip proves the
lower bound for the absolute value in (VIII.2.1).

For equality, take `k+1` consecutive vertices high and the remaining `k`
vertices low. There are exactly `k` high-high edges, two crossing edges, and
`k-1` low-low edges. Assign negative signs to the high-high edges and positive
signs to all the others. The signed sum is exactly `f_k(R)`. Its first positive
zero is (VIII.1.2). For a larger box, use the same pattern with high/low ratio
`R_*`, which is allowed, and if `R>R_*` multiply all amplitudes by a common
factor that puts both levels strictly inside the box. This proves every claim.
\(\square\)

For example, the exact thresholds are `(1+sqrt(3))/2` for `g=5`,
`(1+sqrt(7))/3` for `g=7`, and `(1+sqrt(13))/4` for `g=9`. The threshold tends
to one as the odd length grows. These are amplitude ratios, not squared-intensity
ratios.

## VIII.3. A uniform scalar DC-completion inequality

We require an elementary quantitative lemma, specialized to the missing DC
direction rather than a general full-support null vector.

Let `P` be orthogonal projection off the constant vector, let
`s_g=sin(pi/(2g))`, and put `theta=pi/(2g)`. For complex `d` satisfying
`prod_j d_j in i^g R`, write `d=t 1+e`, `e=Pd`. Then

\[
 \|d\|\le A_g\|e\|+B_g|\Re(e^{-i\theta}t)|,
 \quad A_g=1+2\sqrt g+2/s_g,\quad B_g=\sqrt g/s_g.        \tag{VIII.3.1}
\]

*Proof.* If `|t|<=2||e||_infinity`, use
`||d||<=||e||+sqrt(g)|t|`. Otherwise all `t+e_j` lie within the disk of
radius `|t|/2` about `t`, so their arguments can be chosen with
`|arg(t+e_j)-arg(t)|<=2|e_j|/|t|`. The product condition implies that some
allowed line of angle `pi/2+l pi/g` lies within
`2||e||/(sqrt(g)|t|)` of `arg(t)`. Let `t_0` have this angle and modulus
`|t|`. Then `|t-t_0|<=2||e||/sqrt(g)`. Every allowed line has absolute
projection onto angle `theta` at least `s_g`, whence
`s_g |t|<=|Re(e^{-i theta}t)|+2||e||/sqrt(g)`. Combine this with
`||d||<=||e||+sqrt(g)|t|`. The stated slightly enlarged coefficient covers
both cases. \(\square\)

For physical adjacent products

\[
 a_j=|x_j|^2,\quad q_j=x_j\overline{x_{j+1}},\quad
 t=g^{-1}\sum_jq_j,\quad z=Pq,
 \quad F(x)=(a,z),                                       \tag{VIII.3.2}
\]

the old whitened coordinates recover `F` by a known real linear map. Its
operator norm is at most one: the window factors obey `|G_0|>=11` and
`|G_1|>=6`, and inverse DFT introduces the usual `1/sqrt(g)` norm factor.
For two signals of equal amplitudes, the inherited unit-circle product identity
gives `prod_j(q_j-q'_j) in i^g R`. Therefore (VIII.3.1) bounds their adjacent-product
distance from `P(q-q')` and one fixed real DC quadrature.

For unequal amplitudes, first replace the second signal's magnitudes by those
of the first without changing its coordinate phases. This changes the signal
by at most `||a-a'||/(2m)` and its adjacent products by at most
`(U/m)||a-a'||`. On fixed amplitudes, divide each adjacent product by
`b_jb_{j+1}>=m^2` and propagate the unit edge phases along a spanning path.
The resulting quotient distance is at most
`Ug m^{-2}` times the adjacent-product distance. Consequently there is an
explicit coefficient `K_0`, bounded by a polynomial in `g,U,m^{-1}`, such that

\[
 d(x,y)\le K_0\{\|F(x)-F(y)\|
             +|\Re(e^{-i\theta}(t(x)-t(y)))|\}.            \tag{VIII.3.3}
\]

For definiteness one may use

\[
 K_0=\frac1{2m}
   +\frac{Ug}{m^2}(A_g+B_g+1)(1+2U/m).                   \tag{VIII.3.4}
\]

Using a larger positive coefficient only weakens this valid estimate. Unlike
the general product-telescoping coefficient in the earlier manuscript, (VIII.3.4)
has polynomial dimension dependence for this physical DC structure.

## VIII.4. Two explicit safe pilot designs

All statements in this section are deterministic. The unknown amplitude and
old data are temporarily used to establish quantitative design margins; Section
5 replaces them by the actual noisy observations and proves robustness.

Write

\[
 v_j=z_j+z_{j+1},\qquad w_j=z_jz_{j+1},\qquad
 D_2(x)_j=x_j\overline{x_{j+2}}.
\]

The central identity is

\[
 a_{j+1}D_2(x)_j=q_jq_{j+1}
      =w_j+t v_j+t^2.                                   \tag{VIII.4.1}
\]

Because `sum v_j=0`, a projection onto `v` removes `t^2` exactly. Because
`g` is odd, the map `z -> v` is invertible, with smallest singular value

\[
 \sigma_g=2\sin(\pi/(2g)).                              \tag{VIII.4.2}
\]

Define `Delta_g=2 sin(pi/(2g)) sin(pi/g)`, and choose the explicit small scale

\[
 \tau=\min\left\{\frac{m^2}{256\sqrt g},
       \frac{m^4\Delta_g}{2^{16}U^2g}\right\}.            \tag{VIII.4.3}
\]

### VIII.4.1. Linear-completion branch

For an anchor signal `x` with `||z(x)||>=tau`, take

\[
 c_j=e^{-i\theta}a_{j+1}(x)\overline{v_j(x)},\qquad
 L_c(y)=\Re\sum_j c_jD_2(y)_j.                          \tag{VIII.4.4}
\]

Here `V=||v(x)||>=sigma_g tau`. Applying (VIII.4.1) to `x,y`, subtracting and using
`sum conjugate(v_j(x))=0`, gives

\[
 L_c(y)-L_c(x)
  =V^2\Re(e^{-i\theta}(t(y)-t(x)))+\mathrm{Rem}.
\]

The remainder is the real part of the sum of

\[
 e^{-i\theta}\langle v(x),w(y)-w(x)
                        +t(y)(v(y)-v(x))\rangle
\]

and

\[
 e^{-i\theta}\sum_j\overline{v_j(x)}
              (a_{j+1}(x)-a_{j+1}(y))D_2(y)_j.
\]

Since `|z_j|<=2U^2`, `|t|<=U^2`, and `|D_2_j|<=U^2`, its absolute value is
at most `7U^2 V (||a(x)-a(y)||+||z(x)-z(y)||)`. Combining with (VIII.3.3)
gives a uniform inverse anchored at `x`, valid for every `y in X_{m,U}`.
The constants involve only `K_0,U,(sigma_g tau)^{-1}`.

### VIII.4.2. Character branch

For `||z||<=4tau`, the radius of the missing DC value is itself determined by
the old data:

\[
 r^2=|t|^2=
       \frac{\sum_j a_ja_{j+1}-\|z\|^2}{g}.              \tag{VIII.4.5}
\]

In this region `r_min=m^2/2<=r<=r_max=2U^2`. The physical identity
`prod_j q_j=prod_j |x_j|^2>0` implies

\[
 g\alpha+\sum_j\arg(1+z_j/(r e^{i\alpha}))=2\pi l,
 \qquad t=re^{i\alpha}.                                \tag{VIII.4.6}
\]

All arguments in (VIII.4.6) are the principal ones, since `|z_j|/r < 1/2`. Its
left derivative with respect to `alpha` lies between `g/2` and `3g/2`.
Indeed the absolute derivative of the second term is at most
`2sqrt(g)||z||/r`, which is smaller than `g/2` by (VIII.4.3). The left side grows
by `2pi g` in one turn. Thus there are exactly `g` roots, labeled so that

\[
 |\alpha_l-2\pi l/g|\le
             \frac{2\|z\|}{\sqrt g r}.                 \tag{VIII.4.7}
\]

The roots are Lipschitz functions of `(r,z)`. For example, put
`Z_max=4tau` and

\[
 A_r=1+\frac{4r_{\max}Z_{\max}}{\sqrt g r_{\min}^2},
 \qquad A_z=\frac{4r_{\max}}{\sqrt g r_{\min}}.
\]

The mean-value theorem applied to (VIII.4.6) shows that equal-labeled DC roots obey
`|t_l-t'_l|<=A_r |r-r'|+A_z ||z-z'||`. Equation (VIII.4.5) gives

\[
 |r-r'|\le
 \frac{2U^2}{m^2\sqrt g}\|a-a'\|
       +\frac{8\tau}{gm^2}\|z-z'\|.                   \tag{VIII.4.8}
\]

Let `K_t` be the sum of the resulting coefficients. This is an explicit
polynomial-bound coefficient, with `sin(pi/(2g))^{-1}<=g` where needed.

Set `phi=pi/(2g)`. The `g` numbers
`cos(4pi l/g-phi)` are all distinct. For two distinct indices their difference
has absolute value at least `Delta_g`: the cosine-difference identity gives
two sine factors with respective minima `sin(pi/(2g))` and `sin(pi/g)`;
oddness of `g` is used for the latter. Equations (VIII.4.3) and (VIII.4.7) show that the
perturbed scalar branch values

\[
 Q_l(a,z)=\Re(e^{-i\phi}t_l(a,z)^2)
\]

remain pairwise separated by at least

\[
 \gamma=\frac{m^4\Delta_g}{8}.                          \tag{VIII.4.9}
\]

In detail the ideal separation is at least `r_min^2 Delta_g`; the total
perturbation of a pair is at most `32 r_max tau/sqrt(g)`, strictly less than
half that value by (VIII.4.3). Each labeled `Q_l` is Lipschitz with coefficient
`K_Q=2 r_max K_t` in the norm `||Delta a||+||Delta z||`.

For two signals in `||z||<=4tau`, if their branch labels agree, (VIII.4.8), edge
reconstruction, and the equal-label estimate bound `d(x,y)` by an explicit
multiple of `||F(x)-F(y)||`. If their labels differ, compare the two branches
at the first signal's `(a,z)` and then move the second branch to the second
data. This gives

\[
 \gamma\le |Q(x)-Q(y)|+K_Q\|F(x)-F(y)\|_1.
\]

The quotient diameter is at most `D_max=2U sqrt(g)`. We have therefore proved
an explicit uniform inverse bound for `(F,Q)` on this entire small-`z` set;
one can take the maximum of the equal-label reconstruction coefficient and
`D_max(1+K_Q)/gamma`.

For an anchor `x` with `||z(x)||<=3tau`, choose

\[
 c_j=e^{-i\phi}a_{j+1}(x).                              \tag{VIII.4.10}
\]

Using (VIII.4.1) and summing gives

\[
 |Q(y)-Q(x)|\le
 |L_c(y)-L_c(x)|/g
     +\frac{8\tau+U^2}{\sqrt g}\|F(x)-F(y)\|_1          \tag{VIII.4.11}
\]

when `||z(y)||<=4tau`. If `||z(y)||>4tau`, then the old-data gap is already
larger than `tau`, so `d(x,y)<=D_max ||F(x)-F(y)||/tau`. Thus this pilot also
gives a uniform inverse anchored at `x`, valid for **every** `y` in the box.

### VIII.4.3. Exact raw-noise normalization

For this window, `G_2(l)=4`, so
`H(2,l)=4 sum_j D_2(j) omega^{-lj}`. Parseval and the `sqrt(2)` real
normalization give

\[
 \|\text{raw real coefficient vector of }L_c\|
       =n(c):=\frac{\|c\|_2}{4\sqrt{2g}}.               \tag{VIII.4.12}
\]

Hence `B_c=L_c/n(c)` is exactly a unit-variance real statistic of a single
raw array. Both constructions have `c!=0`. In the linear branch
`m^2 V<=||c||<=U^2 V`; in the character branch
`m^2 sqrt(g)<=||c||<=U^2 sqrt(g)`. Dividing the preceding inverse estimates
by (VIII.4.12) yields a coefficient `K` such that

\[
 d(x,y)\le K\{\|F(x)-F(y)\|
                 +|B_c(x)-B_c(y)|\}                    \tag{VIII.4.13}
\]

for either safe branch and every `y`. All displayed ingredients are explicit;
`K` can be taken as their maximum after replacing sum norms by `sqrt(2)`
times Euclidean norms. Its bound is polynomial in `g,U,m^{-1}` because
`tau^{-1}`, `gamma^{-1}`, and `sigma_g^{-1}` have that property. This is an
existence of a stated, computable bound, not a claim that the displayed
conservative constants are sharp.

## VIII.5. A genuine noisy-data adaptive design and its uniform risk

Decode `(a_tilde,z_tilde)` linearly from the actual old observation `Y`, then
project `z_tilde` onto the zero-mean subspace and clip every real amplitude
coordinate to `[m^2/2,2U^2]`. Denote the results by `(a_hat,z_hat)`.
Clipping/projection do not increase distance to the true data. Form
`v_hat_j=z_hat_j+z_hat_{j+1}`.

The pilot-design algorithm is:

1. If `||z_hat||>=2tau`, set
   `c_j=exp(-i theta) a_hat_{j+1} conjugate(v_hat_j)`.
2. If `||z_hat|| < 2tau`, set
   `c_j=exp(-i phi) a_hat_{j+1}`.
3. Transform `L_c` to lag-two raw real coordinates and divide by the exact
   norm `n(c)` in (VIII.4.12). Freeze this direction for the independent pilot
   exposures.

The old-data decoding and transformation of `c` to Fourier coordinates need
`O(g log g)` arithmetic operations by FFT; all other steps take `O(g)`.
There is no solving for all collisions or all critical configurations.

The threshold has a safe overlap. If the old-data error is at most `tau/4`,
the linear choice has true `||z||>=7tau/4>tau`, whereas the character choice
has true `||z||<=9tau/4 < 3tau`. Both deterministic proofs therefore apply.
The direction selected at noisy data is close to the same-branch direction
evaluated at the true old data. Normalization of a nonzero vector obeys
`||u/||u||-v/||v||||<=2||u-v||/min(||u||,||v||)`.
For example a common direction-Lipschitz bound on these safe neighborhoods is

\[
 L_a=\max\left\{
       \frac{16U^2(\sqrt g+1)}{m^2\sigma_g\tau},
       \frac{4}{m^2\sqrt g}\right\}.                   \tag{VIII.5.1}
\]

The lag-two menu satisfies
`||E(x)-E(y)||<=L_E d(x,y)` with `L_E=8U sqrt(2g)`, by (VIII.4.12) and the
quadratic product bound. Choose

\[
 \delta_0=\min\{\tau/4,1,(4KL_aL_E)^{-1}\}.             \tag{VIII.5.2}
\]

Whenever the decoded old-data error is at most `delta_0`, perturbing the
pilot direction in (VIII.4.13) changes its right side by at most `d(x,y)/4`.
Absorb this term. Thus the **actually chosen** random direction obeys the
one-sided uniform estimate

\[
 d(x,y)\le 2K\{\|F(x)-F(y)\|
        +|a(Y)\cdot(E(x)-E(y))|\},\qquad y\in X_{m,U}.   \tag{VIII.5.3}
\]

This estimate is anchored at the true signal. It does not claim that one
fixed direction works for every pair in the box simultaneously.

For reconstruction, minimize

\[
 N\|F_w(y)-Y\|^2+M|a(Y)\cdot E(y)-T|^2
\]

over the compact quotient box. A measurable approximate minimizer is obtained
by using a fixed countable dense sequence with the phase of its first coordinate
fixed positive and choosing the first candidate within one of the infimum.
The true signal bounds that infimum, so its weighted mean discrepancy is at
most `2||(Z_0,Z_1)||+1`. On the good old-data event, (VIII.5.3) bounds its squared
loss by a constant times
`(N^{-1}+M^{-1})(2||Z||+1)^2`. On its complement use the finite diameter.
Because the decoded-error operator norm is at most one, Markov's inequality
bounds this probability by `(3g-2)/(N delta_0^2)`. Thus the constant in the
following uniform risk estimate can itself be bounded polynomially in
`g,U,m^{-1}`. Gaussian norm tails will give the sharper exponential bound
needed separately in Section 6. This proves

\[
 \sup_{x\in X_{m,U}}\mathbb E_x d(\widehat x,x)^2
       \le C_{g,m,U}(N^{-1}+M^{-1}).                     \tag{VIII.5.4}
\]

No conditioning on a data-dependent direction falsely treats `Z_0` as
independent of that direction: (VIII.5.3) and the residual bound are pathwise,
and `Z_1` is independent of the entire first stage.

## VIII.6. The uniform logarithmic regime below the contrast boundary

If `R < R_*`, Theorem VIII.2.1 gives the uniform margin

\[
 \beta=\frac{f_k(R)}{U^2}>0.                             \tag{VIII.6.1}
\]

Here is a direct quantitative local bound, rather than a claim that a
profile-dependent constant is uniform. At fixed amplitudes, a real phase
tangent has coordinates `h_j` with `sum h_j=0`, and adjacent-product tangent
`w_j=i q_j h_j`. Write `w=t 1+e`, `e=Pw`. Choosing signs of the real `h_j`
and using `sum h_j=0` gives

\[
 |t|\left|\sum_j\frac{\sigma_j}{|q_j|}\right|
 \le\sum_j\frac{\big||w_j|-|t|\big|}{|q_j|}
 \le m^{-2}\sqrt g\|e\|.
\]

Zero `h_j` cause no difficulty: assign either sign there; the same absolute
error estimate still holds. Equation (VIII.6.1) therefore yields

\[
 \|h\|\le
 m^{-2}\left(1+\frac{g}{m^2\beta}\right)\|Pw\|.         \tag{VIII.6.2}
\]

The observable amplitude derivatives control the radial tangent directions.
Together with finite-path phase reconstruction, (VIII.6.2) supplies a uniform
positive differential lower bound for the old data in a quotient chart.
Such charts can be chosen by fixing the first phase positive and using the
short phase increments for sufficiently nearby signals. On
`m<=|x_j|<=U`, their derivative and second-derivative bounds are explicit
polynomials in `g,U,m^{-1}`. The quadratic measurement second derivatives
are uniformly bounded as well. Taylor's theorem, taking the chart radius
at most half the differential lower bound divided by this second-derivative
bound, gives computable constants `eta>0,K_loc < infinity` such that

\[
 d(x,y) < \eta\quad\Longrightarrow\quad
 d(x,y)\le K_{\rm loc}\|F_w(x)-F_w(y)\|               \tag{VIII.6.3}
\]

for every pair in the box. This argument can equivalently be carried out on
the smooth ambient nonvanishing-signal neighborhood before restricting to the
closed amplitude box; boundary points do not remove tangent control.

The local constants in this section additionally depend on the inverse margin
`beta^{-1}` from (VIII.6.1). They deteriorate as `R` approaches `R_*` from below.
No bound polynomial only in `g,U,m^{-1}`, uniformly up to that boundary, is
asserted for `K_loc`, `eta^{-1}`, or the constants in (VIII.1.3). The polynomial
conditioning claim of Sections 4--5 concerns the augmented adaptive repair,
which remains valid across the boundary.

Use the same estimator as Section 5. On the good first-stage event, split its
loss according to whether it is within `eta` of the truth. The nearby loss
is `O(N^{-1})` by (VIII.6.3) and the weighted residual bound. On the distant event,
(VIII.5.3) forces the weighted mean discrepancy to be at least a positive constant
times `sqrt(M) eta`, because `M<=N`. Gaussian norm tails bound this event
by `C exp(-cM)`. The bad first-stage probability `C exp(-cN)` is absorbed
into the same term. We obtain the upper half of (VIII.1.3), uniformly on the
whole box.

For the lower bound, a nonconstant short smooth phase path at constant
amplitudes gives a local `c/N` bound. Indeed both old and any unit pilot means
change at most a constant times the phase distance; with `M<=N`, the relative
entropy of alternatives at distance `c'/sqrt(N)` is bounded.

There are also two distinct character signals of the same constant amplitude,
`x_j=b exp(-2pi i l j/g)`. All have constant adjacent products, identical
non-DC old data, and the same amplitudes. For any adaptive unit scalar pilot
direction, the squared difference of its means is no greater than
`||E(x)-E(y)||^2`. The Gaussian chain rule therefore bounds total relative
entropy by `C M`, even if a direction is updated using earlier pilot outcomes.
The two-point testing inequality gives risk at least `c exp(-C M)`.
Combining the local and branch bounds using `max(a,b)>=(a+b)/2` proves
the lower half of (VIII.1.3). In particular the logarithmic budget applies uniformly
even though the amplitude profile is not supplied to the experimenter.

## VIII.7. The boundary and the linear-budget regime

At `R=R_*`, take the extremizing amplitudes and signs from Theorem VIII.2.1.
Let `p_j^*=alpha sigma_j`, choosing `alpha` so that `prod p_j^*=1`, and
lift these edge phases to a signal `x^*` of those amplitudes. Solve

\[
 \beta_j-\beta_{j+1}=\frac{\sigma_j}{b_jb_{j+1}}.         \tag{VIII.7.1}
\]

The signed balance is precisely the consistency condition. The solution is
nonconstant; subtracting a constant removes its global-phase part. On the
fixed-amplitude symmetric curves

\[
 x_+(h)_j=x_j^* e^{i\beta_jh},\qquad
 x_-(h)_j=x_j^* e^{-i\beta_jh},                           \tag{VIII.7.2}
\]

the quotient separation is at least `c|h|` for sufficiently small `h`.
The old derivative vanishes: the adjacent-product derivative is the constant
vector `i alpha 1`, which the non-DC projection kills; lag zero is unchanged.
Symmetry cancels all even Taylor terms, hence the old mean gap is `O(h^3)`.
The lag-two menu gap is `O(h)`.

Crucially, (VIII.7.2) stays inside the closed amplitude box even at its boundary.
No straight quadratic perturbation is used at the contrast threshold.
For arbitrary adaptive unit pilot choices the Gaussian chain rule gives

\[
 D_{\rm KL}(P_{+,h}\Vert P_{-,h})\le C(Nh^6+Mh^2).
\]

Choose `h=c min(N^{-1/6},M^{-1/2})`. Two-point testing proves

\[
 \mathcal R_{N,M}(m,U)\ge
          c\min\{N^{-1/3},M^{-1}\},\qquad R=R_*.         \tag{VIII.7.3}
\]

An `O(N^{-1})` risk is consequently impossible unless `M=Omega(N)`; the
uniform procedure with `M=N` proves sufficiency. This conclusion also holds
in every larger box by inclusion.

For `R>R_*`, choose the balanced amplitude profile strictly in the interior,
as Theorem VIII.2.1 permits. Put `v=i beta x^*` and center `beta` by the weights
`|x_j^*|^2`, so that `⟨x^*,v⟩=0`. The straight physical pair

\[
 x_h^\pm=x^*\pm hv                                      \tag{VIII.7.4}
\]

stays in the box for all sufficiently small `h`. Since the old map is real
quadratic and its derivative annihilates `v`, its two old means are exactly
equal. Their quotient squared separation is exactly `4h^2||v||^2` for small
`h`, while the menu difference is `2h DE(x^*)v`. Any adaptive sequence of
unit pilot measurements has relative entropy at most `C M h^2`. Taking
`h=c min(h_0,M^{-1/2})` proves `c_{g,m,U}/M` for all `M>=1` after reducing
the constant. Together with (VIII.5.4) and `M<=N`, this gives

\[
 \mathcal R_{N,M}(m,U)\asymp_{g,m,U}M^{-1},
                      \qquad R>R_*,\quad1\le M\le N.    \tag{VIII.7.5}
\]

The lower proofs allow different unit directions at different pilot exposures
and adaptation to previous outputs. The one-direction algorithm of Section 5
therefore attains the stated orders against this larger competitor class.

## VIII.8. Scope and limits

- All amplitudes in a specified nonvanishing box and all phases are covered;
  the dimension is fixed in the statistical rate statements. The constants
  in the augmented inverse (VIII.4.13), its robust version (VIII.5.3), and risk bound
  (VIII.5.4) have a displayed polynomial bound in `g,U,m^{-1}`. The old-data local
  bound and exponential-regime constants in (VIII.1.3) additionally depend on
  `beta^{-1}` and are only fixed-system constants. No dimension-free asymptotic
  statistical equivalence is claimed.
- The contrast threshold concerns worst-case recovery over the **whole box**.
  An individual strictly dominant profile can still require zero pilots. A
  whole amplitude box contains constant-amplitude character ambiguities, so
  its uniform low-contrast regime requires logarithmically many pilots.
- In this part, the exact contrast threshold has the parametric-budget classification
  and lower bound (VIII.7.3). Part XI proves the stronger whole-box risk order
  and joint transition envelopes; it still does not claim equal exponential constants.
- The old data and pilots use one physical three-point window. Only retained
  Fourier statistics/exposures are counted. There is no detector-pixel saving
  claim and no hidden switch to multiple probe windows.
- The design step is explicit and fast; the stated noisy statistical estimator
  uses global compact optimization. Its computational complexity remains a
  separate question.
- The literature comparison is bounded by the versions and sections actually examined. These results do not establish global priority or replace external peer review.


# Part IX. A complete repair law for unequal replication blocks

## IX.1. Model and a precise distinction from arbitrary Fourier masks

Partition the coordinate set {0,...,n-1} into k nonempty blocks C_1,...,C_k of sizes r_c>=2, where n=sum_c r_c>=3. Thus the excluded smallest single-block case is n=2. The block sizes need not be equal and need not be even. Fix known complex numbers chi_j of modulus one. Define

    V={v in C^n: v_j=chi_j lambda_c for j in C_c,
                         lambda=(lambda_1,...,lambda_k) in C^k}.

The primary measurement A is any complex-linear map with kernel V. For conditioning statements its independent complex rows are orthonormal. An added statistic is a fixed real-linear functional of the missing k complex coordinates, so that after adding m real rows the remaining real kernel is E subset V with dim_R E>=2k-m. All available same-lag coordinates are assumed physically measurable; no unavailable window-zero data are used.

The phase parameter is the complete product-one torus

    P_n={p in C^n: |p_j|=1 for every j, product_j p_j=1}.

This block model includes the arithmetic Fourier-coset masks of the earlier module: a coset of k missing Fourier frequencies in n=kr dimensions produces r copies of each of k spatial block coordinates, after a unit carrier phase chi_j. Unequal blocks are generally implemented by linear combinations of same-lag coordinates. They are not asserted to be literal subsets of Fourier coordinates, and the theorem does not classify arbitrary Fourier masks or arbitrary complex null spaces.

Let S(P_n) be the real cone generated by actual differences p-q, p,q in P_n. The cone includes zero. Equivalently, a nonzero v belongs to this cone when some nonzero real multiple of v is an actual difference. Swapping p and q allows either sign of that multiple.

## IX.2. Exact real secants for every replication partition

**Theorem IX.2.1 (complete real-secant cone).** Under the assumptions above,

    S(P_n) intersect V
       = {v in V: product_j v_j belongs to i^n R}.

Equivalently, writing Chi=product_j chi_j,

    Im(i^(-n) Chi product_c lambda_c^(r_c))=0.

This is an equality with actual chord directions, not just with their closure. The right side is closed. Every zero-coordinate block is included without an additional phase condition.

*Necessity.* For d=p-q and every coordinate, conjugate(d_j)=-d_j/(p_j q_j). Multiplication and the two product-one constraints give

    conjugate(product_j d_j)=(-1)^n product_j d_j.

Its solutions are exactly i^n R. The condition is homogeneous under real scaling.

*A common endpoint construction.* On every nonzero coordinate of v, put a_j=|v_j| and zeta_j=v_j/a_j. For 0 < t<=2/max_j a_j define theta_j(t)=arcsin(t a_j/2). For signs epsilon_j in {+1,-1}, set

    p_j=i epsilon_j zeta_j exp(-i epsilon_j theta_j(t)),
    q_j=i epsilon_j zeta_j exp(+i epsilon_j theta_j(t)).       (IX.2.1)

Then the coordinates have modulus one and p_j-q_j=t v_j. If f(t)=sum_j epsilon_j theta_j(t), their nonzero-coordinate product ratio is exp(-2i f(t)). When f(t) is an integer multiple of pi the two products agree. If v has full support, their actual products are

    i^n (product_j epsilon_j)(product_j zeta_j) exp(∓i f(t)). (IX.2.2)

*Sufficiency when at least one block is zero.* Choose every nonzero-coordinate sign to be plus. A group containing a largest nonzero modulus has at least two coordinates. Consequently the angle sum f(t) is zero at t=0 and is at least pi at t=2/max a. By continuity there is a positive t with f(t)=pi; the endpoint t=2/max a is permitted. The two products over nonzero coordinates agree. Set p_j=q_j on all zero coordinates, using the phase of one such common coordinate to make both total products one. This constructs a chord in precisely the real direction of v. No parity or pairing assumption on the nonzero blocks was used.

*Sufficiency at full support when n is odd.* The asserted product condition implies

    H=i^n product_j zeta_j in {+1,-1}.

If necessary replace v by -v; because n is odd this changes H to -H. We can therefore assume H=-1. Choose all epsilon_j=+1. The maximum-modulus block again has at least two coordinates, so f(t) reaches pi. Formula (IX.2.2) then gives both products equal to H exp(±i pi)=1. If -v was used, swap p and q to obtain the original direction. This step uses actual endpoint exchange and does not identify arbitrary complex rotations with real scaling.

*Sufficiency at full support when n is even.* Again H=i^n product zeta is +1 or -1. If H=-1, all plus signs work as above. If H=+1, make the sign product negative by flipping exactly one sign.

When k>=2, fix a block of largest modulus and flip a coordinate in any different block. Every coordinate in the chosen maximum block remains plus. After collecting terms by block the angle sum has coefficient r_c on every block except the flipped block, where its coefficient is r_c-2>=0. The maximum block contributes at least two copies of pi/2 at t=2/max a, so the sum still reaches pi. The other block need not have strictly smaller modulus; being different from the selected maximum block is enough.

When k=1, the even integer n is at least four. After one sign flip, f(t)=(n-2)arcsin(t a/2), which also reaches pi. In either case the new sign product is -1, so the prefactor in (IX.2.2) is -1. Choosing f(t)=pi gives products one.

The necessity and all sufficiency cases prove the theorem. The case n=2,k=1,r_1=2 really is exceptional: with chi=(1,1), the vector (i,i) satisfies the product-line condition but is not a real chord direction of P_2.

## IX.3. Exact minimum real-statistic budget

Call the replication partition **balanced** if there exist signs s_c in {+1,-1} such that

    sum_c r_c s_c=0.                                        (IX.3.1)

Equivalently, a subset of the blocks has total size n/2. In particular an odd total n is never balanced. Equal block sizes r_c=r are balanced exactly when the number k of missing complex directions is even; no evenness assumption on r is needed for this observation or the results below.

**Theorem IX.3.1 (signed-partition repair law).** The exact minimum number of additional same-lag real-linear statistics needed for injectivity on all of P_n is

    m_min=2k-2,  if the partition is balanced;
    m_min=2k-1,  otherwise.                                (IX.3.2)

The upper-bound constructions are globally bi-Lipschitz. The minimum is taken over arbitrary fixed real linear combinations of the missing complex coordinates, not merely over selected quadratures or complete complex coefficients.

*Dimension lower bound.* If a residual real kernel E subset V has dimension at least three, its coordinate map lambda_1:E->C has a nonzero real kernel. The associated nonzero v has a zero block. By Theorem IX.2.1 it is a real chord direction, contradicting injectivity. Hence m>=2k-2.

*Two-dimensional obstruction when there is no balanced partition.* Suppose E has real dimension two and parameterize it by (x,y) in R^2. Its block maps are real-linear functions ell_c:R^2->C. If any ell_c is singular, it has a nonzero zero and the preceding zero-block obstruction applies. Otherwise every ell_c is a real-linear isomorphism. On the unit circle ell_c has winding number s_c=sign(det_R ell_c), which is +1 or -1: its image is an ellipse traversed with that orientation. This also follows by continuously deforming the positive-definite factor in the real polar decomposition to the identity, leaving either an oriented rotation or a reflection.

Thus the nonvanishing product loop

    Chi product_c ell_c(cos theta,sin theta)^(r_c)

has winding number sum_c r_c s_c. With no balanced partition this is nonzero. A continuous nonvanishing complex loop which avoids the line i^n R would have its connected image in one of the two open half-planes bounded by that line and would therefore admit an argument in an interval of length pi. Such a loop has winding number zero. Hence the product hits i^n R, and Theorem IX.2.1 supplies a collision. The residual dimension must consequently be at most one, proving m>=2k-1 in the unbalanced case.

*Balanced upper bound.* Select signs satisfying (IX.3.1). Choose unit block constants gamma_c so that

    Chi product_c gamma_c^(r_c) = i^(n+1).                 (IX.3.3)

Such constants exist: set all but one to one and take an appropriate unit r_c-th root for the remaining block. Put d_j=chi_j gamma_c for j in C_c, and define the real plane

    E={v(z): v_j(z)=d_j z if s_c=+1,
                       d_j conjugate(z) if s_c=-1,
                       z in C}.                          (IX.3.4)

The positive and negative sign blocks each contain n/2 physical coordinates. Every nonzero vector has full support and

    product_j v_j(z)=i^(n+1)|z|^n.

This never lies on i^n R. Theorem IX.2.1 therefore excludes all real chords from E. Its real dimension is two. Add an orthonormal basis of the real subspace V intersect E-perpendicular; it has dimension 2k-2 and leaves exactly this residual plane.

*Unbalanced upper bound.* Choose the same constants (IX.3.3) and the real line

    E={v(t): v_j(t)=d_j t for all j, t in R}.              (IX.3.5)

Its nonzero products lie on i^(n+1) R, perpendicular to i^n R, for either parity of n and either sign of t. Adding an orthonormal basis of V intersect E-perpendicular uses 2k-1 real statistics. A compact normalized-secant argument, or the explicit coefficient in the next section, proves global Lipschitz recovery.

This completes the sharp upper and lower bounds. The lower-bound proof does not infer sufficiency from zero winding; a balanced partition is used to construct a particular zero-free product plane explicitly.

**Corollary IX.3.2 (all equal multiplicities).** For every Fourier coset with n=kr, r>=2, k>=1 and n>=3, the minimum is 2k-2 when k is even and 2k-1 when k is odd. This includes odd r and odd n. For k=1 the minimum is one. The forbidden n=2 single-block case is not included.

**Finite design selection.** Balancedness can be decided by the usual finite subset-sum recurrence on the positive integer sizes r_c, with target n/2. In the present input model the n physical coordinates are explicit; an O(kn) Boolean dynamic program finds the sign partition or certifies its absence. This elementary preprocessing does not assert polynomial bit complexity for arbitrary real sensing coefficients or for general inverse-problem certification.

## IX.4. Simultaneous exact optimum of the global lower coefficient

Give the combined real map T orthonormal rows: the primary rows span V-perpendicular and the added rows span V intersect E-perpendicular. Thus T is an isometric representation of the orthogonal projection P_(E-perpendicular). Define

    kappa(T)=inf_{p!=q in P_n} ||T(p-q)||/||p-q||.

**Lemma IX.4.1 (product-line angle separation).** Let n>=3. If a unit e has |e_j|=1/sqrt(n) and product e lies in i^(n+1) R without being zero, then every unit d with product d in i^n R satisfies

    Re⟨e,d⟩ <= cos(pi/(2n)).                              (IX.4.1)

*Proof.* If a coordinate of d vanishes, Cauchy-Schwarz gives at most sqrt((n-1)/n), which is below cos(pi/(2n)) because n sin^2(pi/(2n))<=pi^2/(4n) < 1 for n>=3.

Otherwise write each coordinate phase relative to e as theta_j. Replacing a coordinate of d by its negative preserves its allowed product line and can only increase the real inner product when it changes a negative cosine into a nonnegative one. We may therefore reduce all angles to [-pi/2,pi/2]. Their sum is pi/2 modulo pi, so their absolute values sum to at least pi/2. Decrease absolute angles to total pi/2, which only increases their cosines squared. Whenever a,b>=0 and a+b<=pi/2,

    cos^2 a+cos^2 b
      =1+cos(a+b)cos(a-b)
      <=2 cos^2((a+b)/2).

Repeated pair averaging gives sum cos^2(theta_j)<=n cos^2(pi/(2n)). Cauchy-Schwarz in the coordinate magnitudes now proves (IX.4.1).

**Theorem IX.4.2 (sharp coefficient at the sharp budgets).** Both constructions of Theorem IX.3.1 have

    kappa(T)=sin(pi/(2n)).                                (IX.4.2)

No orthonormally normalized completion with any nonzero residual real kernel can have a larger coefficient in this block model. The inverse condition number is at most n.

*Lower bound.* Every unit vector e in either constructed residual space is flat and has product on i^(n+1) R. Apply Lemma IX.4.1 to each unit vector of E and maximize the real inner product to obtain ||P_E d||<=cos(pi/(2n)) for every unit chord. Pythagoras gives the asserted lower bound.

*Attainment.* In a real line, i e is real-orthogonal to E. In the balanced real plane, the n/2 physical coordinates of each conjugation sign make every Hermitian inner product between two vectors of E real. Therefore iE is also real-orthogonal to E. Take a flat unit e in E and put d=exp(i pi/(2n))e. Its product is on i^n R. It belongs to V and so, by Theorem IX.2.1, is a real direction of an actual chord. Its projected norm is exactly sin(pi/(2n)).

*Upper bound for every noncomplete design.* Let v be any unit vector in its nonzero residual E. If a group vanishes, v is already an actual chord direction and kappa=0. Otherwise choose a common phase theta of absolute value at most pi/(2n) which rotates product v onto i^n R. The rotated vector stays in V, hence is an actual chord direction. Since T is real linear, T v=0 and ||T||=1,

    ||T(exp(i theta)v)||=|sin(theta)| ||T(i v)||
                         <=sin(pi/(2n)).

This proves the universal upper bound. Finally sin(pi/(2n))>=1/n follows from sin u>=2u/pi on [0,pi/2].

The result optimizes under the stated orthonormal edge-data normalization. It does not say that arbitrary scaling of physical readouts preserves noise variance.

## IX.5. Positive amplitudes, full calibration regions, and physical meaning

The same fixed T acts on q_j=x_j conjugate(x_{j+1}). On a fixed positive magnitude profile b, write q_j=b_j b_{j+1}p_j with p in P_n. For two signals on that profile,

    product_j(q_j-q'_j)
      =(product_j b_j b_{j+1}) product_j(p_j-p'_j) in i^n R.

Lemma IX.4.1 therefore gives the same coefficient kappa=sin(pi/(2n)) in q-distance for every positive profile. Neither the block constants, the balancedness test, nor the added statistics depend on b.

When magnitudes are measured, this extends to the entire fixed box m<=|x_j|<=M, 0 < m<=M < infinity. For

    Q(x)=(|x|^2,Tq(x)),
    d(x,y)=min_{|eta|=1}||x-eta y||,

put C_n=1/(sqrt(2)sin(pi/n)), A=M C_n/(m^2 kappa), and B=(1+2MA)/(2m). Then

    d(x,y)<=A||Tq(x)-Tq(y)||+B|| |x|^2-|y|^2 ||,           (IX.5.1)
    ||Q(x)-Q(y)||<=2sqrt(2)M d(x,y).                       (IX.5.2)

The proof does not depend on block multiplicities: write x=a u, y=b v; replace b by a in the phase comparison; use ||a-b||<=||a^2-b^2||/(2m), ||a_j a_(j+1)-b_j b_(j+1)||<=2M||a-b||, and the phase-cycle Laplacian bound

    min_eta||u-eta v||<=C_n||p(u)-p(v)||.

The latter follows from its eigenvalue 4sin^2(pi/n) and the identity min_eta||u-eta v||^2=2n-2|sum_j u_j conjugate(v_j)|. Combining these inequalities proves (IX.5.1); bounded quadratic coordinates prove (IX.5.2). Thus a whole amplitude box is covered, rather than only a small nominal calibration tube.

For n>=6, the same known three-site window (1,2,4,0,...) has |G_0|>=11 and 6<=|G_1|<=10. All lag-zero and lag-one data required here are physically available. Retaining appropriate complex linear combinations of the divided lag-one Fourier coefficients implements A with the prescribed block kernel; further real combinations implement the added rows. Unequal-block experiments use such linear combinations, not necessarily literal coefficient-deletion masks. Division and row normalization are fixed, known transforms. Their noise covariance must be retained when expressing a Gaussian or raw-intensity version of a conditioning bound. The statistic count is a retained readout count, not a claim about fewer raw detector pixels.

## IX.6. The finite two-candidate decoder survives unequal blocks

Assume exact feasible data and known positive magnitudes b. Recover a linear lift h with T h=y, chosen in E-perpendicular. Every candidate edge vector has the form h+e(z) in the balanced case or h+t d in the line case. Let R_j=b_j b_{j+1}.

In the plane construction, each coordinate constraint is a circle in the same complex scalar z. For s_c=+1 it is

    |z+conjugate(d_j)h_j|=R_j;

for s_c=-1 it is

    |z+d_j conjugate(h_j)|=R_j.

The coefficients d_j have modulus one. The circle centers cannot all coincide for feasible positive data. If they did, every candidate respecting that common center would be of the form e(w) for some w; its product would be purely imaginary because balancedness forces even n and (IX.3.3) then lies on the imaginary axis. But an actual nonvanishing edge vector has product q=product_j b_j^2>0. This is impossible. Thus two circles with distinct centers exist, and their intersection contains at most two points. Compute those points, and check the remaining magnitudes and product q=product b^2. Exactly one candidate survives by the global injectivity theorem.

In the unbalanced line case any one coordinate gives a genuine quadratic equation in the real t, with strictly positive leading coefficient |d_j|^2=1. It has at most two real solutions. Check the same global conditions and select the unique feasible candidate. This also covers odd n; no plane or purely-imaginary-product argument is used there.

After the known linear lift is available, this is O(n) exact real arithmetic with at most quadratic root extraction and no combinatorial branch tree. Recover signal phases along the cycle after selecting q. Floating-point conditioning, finite precision equality tests and a general bit-complexity guarantee are not included. Computing Fourier statistics from an entire raw n-by-n intensity array has its own acquisition and transform cost; this scalar-decoder count does not erase that cost.

## IX.7. Concrete distinction from the equal-block theorem

For block sizes (2,2,4), k=3 is odd but the partition is balanced (2+2=4); four additional real statistics suffice and are necessary. Thus parity of the number of missing complex directions alone is no longer the correct invariant.

For sizes (2,2,2,4), k=4 is even but no subset has total five; seven additional real statistics are necessary. Thus merely having an even number of missing directions is not sufficient.

For sizes (2,3,5), the partition is balanced (2+3=5), although its multiplicities are unequal and two of them are odd. For (2,3,4), the odd total rules out balancedness and five additional real statistics are necessary. In all four cases the same optimal normalized coefficient sin(pi/(2n)) is attained at the exact minimum.

These are consequences of one complete block-size classification, not separately graded examples. The equal Fourier-coset theorem is the specialization r_c=r. Arbitrary masks, arbitrary weights within a block, and cross-lag nonlinear minimum budgets remain outside the theorem. In particular one cannot substitute arbitrary magnitudes for the repeated coordinate moduli inside V and retain the exact-cone lower proof; the positive-amplitude theorem instead keeps the fixed design in the physical edge q-space and uses the product identity on each amplitude fiber.

The additive signed-partition invariant here concerns a specified replicated-coordinate kernel. It is distinct from the Product Partition reduction for root ambiguities in one-dimensional Fourier magnitude recovery [20]. General optimal-conditioning results for full-space rank-one intensity maps [21] use a different metric and admissible measurement class; they are not contradicted or improved by the within-class optimum proved above.


# Part X. Explicit uniformly stable reconstruction by a low-dimensional grid

## X.1. Experiment and a completely specified finite algorithm

Let n>=3 and 0 < m<=U. Let E be one of the constructed residual real spaces of dimension d in {1,2}, and let L have orthonormal real rows with kernel E. For x in the amplitude box m<=|x_j|<=U, put

    q(x)_j=x_j conjugate(x_{j+1}),
    Q(x)=(a(x),Lq(x)),       a(x)_j=|x_j|^2.

All indices are cyclic. The geometry gives a uniform inverse bound

    d_T(x,z) <= C_inv ||Q(x)-Q(z)||,
    C_inv=sqrt(A^2+B_0^2),
    A=U C_n/(m^2 kappa),
    B_0=(1+2U A)/(2m),
    C_n=1/(sqrt(2) sin(pi/n)),   kappa=sin(pi/(2n)),

where d_T is Euclidean distance modulo global phase. The forward bound is

    ||Q(x)-Q(z)|| <= C_for d_T(x,z),   C_for=2 sqrt(2) U.

Consider arbitrary additive observation error, with no independence assumption:

    Y=(Y_a,Y_L)=Q(x)+e,      eta=||e||.

Fix a known orthonormal real basis e_1,...,e_d of E. Set B=sqrt(n) U^2. Choose a grid step h>0, and on each coordinate of [-B,B] use the grid

    {-B,-B+h,...,-B+floor(2B/h)h} union {B}.

Its Cartesian product has at most (2+2B/h)^d points. Every point of [-B,B]^d is within Euclidean distance sqrt(d)h of a grid point.

The algorithm is as follows.

1. Clip each real Y_a,j to [m^2,U^2] and take its nonnegative square root, obtaining b_hat. Compute the real orthogonal lift y=L^*Y_L.
2. For each grid vector t, put v(t)=y+sum_i t_i e_i. For j=0,...,n-2 set r_j=v_j/|v_j| if v_j is nonzero, and r_j=1 otherwise. Starting with u_0=1, set u_(j+1)=u_j conjugate(r_j). Define the valid candidate x(t)_j=b_hat_j u_j. Its last cyclic edge is automatically the one closing the phase product; the algorithm does not impose an inconsistent independently rounded last edge.
3. Return the first grid candidate minimizing ||Q(x(t))-Y||, in a fixed deterministic ordering. A finite minimum exists. Every candidate belongs to the specified amplitude box, and the algorithm is measurable with the stated zero convention.

This algorithm uses the complete actual augmented forward map to compare the candidates. It does not select the solution by an unobservable phase or amplitude error.

## X.2. Uniform deterministic error bound

**Theorem X.1 (finite stable reconstruction).** For every signal in the whole amplitude box, every additive error e, and every h>0, the preceding finite algorithm satisfies

    d_T(x_hat,x) <= C_dec (eta+h),
    C_dec=C_inv (C_for K+2),
    K=1/(2m)+2 sqrt(2) n U/m^2.

All constants are explicit and bounded by polynomials in n,U,m^(-1) on n>=3. The statement is global and requires neither a nominal amplitude profile nor a small-error event.

*Proof.* Real clipping is nonexpansive relative to any true a_j in the clipping interval. Since the square root has derivative at most 1/(2m) there,

    ||b_hat-b|| <= ||Y_a-a||/(2m) <= eta/(2m).

Write q=L^*Lq+sum_i t_i^* e_i. Orthonormality gives ||t^*||<=||q||<=sqrt(n)U^2=B, so t^* lies in the search cube. Choose a grid point t_0 with ||t_0-t^*||<=sqrt(d)h. Since ||L^*||=1,

    ||v(t_0)-q|| <= eta+sqrt(d)h.

For any nonzero complex q and any v, with the chosen convention when v=0,

    |phase(v)-phase(q)| <= 2|v-q|/|q|.

For v nonzero this follows by adding and subtracting v/|q| and using ||v|-|q||<=|v-q|; for v=0 the left side is at most two and the right side equals two. The true edge phase is p_j=q_j/(b_jb_(j+1)), and |q_j|>=m^2. Thus the vector of the first n-1 phase errors has Euclidean norm at most 2(eta+sqrt(d)h)/m^2.

Choose the representative of the true signal with its first phase equal to one. For the propagated unit phases, telescoping products of unit scalars gives

    |u_hat,j-u_j| <= sum_(l < j)|r_l-p_l|.

Cauchy-Schwarz and sum_(j=0)^(n-1) j=n(n-1)/2 show that the full unit-phase error is at most n times the norm of these n-1 edge errors. Consequently

    d_T(x(t_0),x)
       <= eta/(2m)+2nU(eta+sqrt(d)h)/m^2
       <= K(eta+h),

because d<=2. The residual selected by the algorithm is no larger than that of t_0. Applying the forward bound and then the observation triangle inequality yields

    ||Q(x_hat)-Q(x)||
       <= ||Q(x_hat)-Y||+eta
       <= ||Q(x(t_0))-Q(x)||+2eta
       <= C_for K(eta+h)+2eta.

Finally use the global inverse bound for the two valid box signals x_hat,x. This proves the displayed theorem. No local conditioning of a circle-intersection formula has been used. QED.

## X.3. Gaussian risk and arithmetic cost

Suppose Y=Q(x)+N^(-1/2)Z, where E Z=0 and Z has a known, fixed covariance matrix Sigma with finite trace. The proof only uses its second moment, so Gaussianity is unnecessary for the upper bound. Use h=N^(-1/2). Then

    sup_x E d_T(x_hat,x)^2
       <= 2 C_dec^2 (trace(Sigma)+1)/N.

For fixed n,m,U and fixed observation normalization, this is a uniform parametric squared-error bound over the entire amplitude box. The covariance is the covariance after the specified WDD transform, factor division and real coordinate selection. It must be propagated from the raw noise model rather than silently replaced by an identity matrix. For independent raw Gaussian exposures and the stated nonzero window factors it is known and finite.

For the arithmetic-coset Fourier implementation, the concrete Householder completion gives the linear lift in O(n log n) real arithmetic. Each grid candidate requires O(n) phase propagation and O(n log n) arithmetic to evaluate the completed Fourier measurement. Thus an implementation has cost

    O(n log n * (2+2 sqrt(n)U^2/h)^d),      d<=2,

apart from physical acquisition and transformation of a complete raw intensity array. With h=N^(-1/2), this is polynomial in n,U and N; in the plane case it is O(n log n * (1+n U^4 N)). The line case has the corresponding square-root count. The grid exponent is at most two regardless of the number of erased complex Fourier coordinates.

For the general block-replicated kernel, an explicit orthogonal group-contrast representation likewise avoids a dense matrix: remove the known coordinate phases, apply one real Householder transform to the normalized all-ones vector in each block, and apply at most two additional real Householder reflections to the 2k remaining real block coordinates. These operations together cost O(n). If a user instead supplies an unrelated dense row representation, its coordinate-conversion cost must be added.

The operation count is a real-arithmetic statement. It does not claim polynomial bit complexity for arbitrary real inputs, near-linear dependence on N, or optimal computational complexity. The zero convention makes the formula total; a complete floating-point implementation and its rounding-error certificate are separate from this exact-arithmetic error theorem. An approximate residual minimizer with additive residual tolerance epsilon_alg satisfies the same proof with an additional C_inv epsilon_alg term.

## X.4. Relation to the exact two-candidate decoder

The noiseless decoder enumerates at most two algebraic candidates and is faster in its intended exact-data setting. The present finite grid addresses its previously stated noise limitation. It supplies an explicit search of dimension at most two, a global deterministic error guarantee, and a uniform statistical risk bound without an unspecified global optimization over the signal's n-dimensional phase and amplitude class. The price is a larger, explicitly counted number of candidates as the requested mesh tends to zero. These are different guarantees, and neither is claimed to dominate the other computationally.


# Part XI. Uniform risk through the amplitude-contrast transition

## XI.1. Experiment and uniform statement

Keep the single-window experiment of Part VIII, Sections VIII.1 and VIII.5:
odd `g=2k+1>=5`, window `(1,2,4,0,...,0)`, all lag-zero and non-DC lag-one old
coordinates `F_w`, and the lag-two real coordinate menu `E`. These are the
orthonormal real WDD coordinates of raw white intensity noise. The loss is
the Euclidean quotient metric

\[
 d(x,y)=\min_{|\zeta|=1}\|x-\zeta y\|_2.
\]

Fix `g,U>0` and put

\[
 R_*=\frac{1+\sqrt{k^2-k+1}}{k},\qquad
 f_k(R)=k-1+2R-kR^2.                                    \tag{XI.1}
\]

There is an `epsilon>0`, depending only on `g,U`, such that all statements
below hold uniformly for

\[
 R\in[R_*-\epsilon,R_*+\epsilon],\qquad
 m_R=U/R,\quad X_R=X_{m_R,U},\quad
 \beta(R)=\frac{[f_k(R)]_+}{U^2}.                         \tag{XI.2}
\]

We choose `epsilon < R_*-1`. Thus no zero-contrast or zero-amplitude endpoint
enters this neighborhood. The size of the neighborhood can be reduced to
satisfy the finitely many inequalities in the proofs; it is independent of
`N,M,R` once `g,U` are fixed.

There are `N` old exposures. After observing their empirical mean, a policy can
select a unit real lag-two direction for each of `M` independent pilot exposures,
possibly using previous pilot outcomes. Directions must have norm at most one
in raw orthonormal real coordinates, and each scalar exposure has independent
unit Gaussian noise. The minimax squared risk over all such policies and all
estimators is denoted by `mathcal R_{N,M}(R)`. We require `1<=M<=N`.
The upper bound uses only one direction, chosen from the old data and then held
fixed. The lower bound allows the larger sequentially adaptive policy class.

**Theorem XI.1 (uniform risk envelopes).** There are positive constants
`c_0,c_1,C_0,C_1`, independent of `R,N,M` in the preceding ranges, such that

\[
 \begin{split}
 \frac{c_0}{N\beta^2+M}
  +c_0(\beta+M^{-1})e^{-C_1M\beta}
 &\le \mathcal R_{N,M}(R)\\
 &\le
 \frac{C_0}{N\beta^2+M}
  +C_0(\beta+M^{-1})e^{-c_1M\beta}.
 \end{split}                                             \tag{XI.3}
\]

The constants in the two exponentials need not coincide; (XI.3) is not a common
exponential equivalent. In particular, at the exact boundary and on the upper
side of this neighborhood,

\[
 \mathcal R_{N,M}(R)\asymp_{g,U,\epsilon}M^{-1},
               \qquad R\ge R_*.                         \tag{XI.4}
\]

The exact-boundary assertion is stronger than the earlier lower bound
`min(N^{-1/3},M^{-1})`. Its new ingredient is a family of arbitrarily small
**exact old-data collisions lying within the closed critical amplitude box**.
It does not use a straight perturbation that exits that box.

In the lower part of the neighborhood, the three scales in (XI.3) are explicit:
local information `N beta^2+M`, the squared size `beta` at which small global
collision branches appear, and their pilot discrimination exponent `M beta`.
No profile-dependent fixed-tube constant is relabeled as a uniform constant.

## XI.2. A genuine exact-collision family inside the critical box

We first construct physical endpoints. For a ratio `r` near `R_*`, take the
two-level amplitude profile

\[
 b_j(r)=\begin{cases}
 U/r,&0\le j\le k,\\
 U,&k+1\le j\le2k.
 \end{cases}                                             \tag{XI.5}
\]

Its reciprocal edge weights `z_j(r)=1/(b_j(r)b_{j+1}(r))` have exactly `k`
high-high weights `r^2/U^2`, two crossing weights `r/U^2`, and `k-1` weights
`1/U^2`. Put `sigma_j=-1` on the `k` high-high edges and `sigma_j=+1`
on the other edges. Thus

\[
 \sum_j\sigma_jz_j(r)=\frac{f_k(r)}{U^2}.                 \tag{XI.6}
\]

For `s` near zero define

\[
 \Phi(r,s)=
 (k-1)\arcsin(s/U^2)+2\arcsin(sr/U^2)
                -k\arcsin(sr^2/U^2).                   \tag{XI.7}
\]

All inverse sines are their principal real branches. We take `s` so small
that their arguments have absolute value below `1/2`. The quotient
`Psi(r,s)=Phi(r,s)/s` extends as a real analytic, even function of `s` at zero:

\[
 \Psi(r,s)=\frac{f_k(r)}{U^2}+C_3(r)s^2+O(s^4),\qquad
 C_3(r)=\frac{k-1+2r^3-kr^6}{6U^6}.                      \tag{XI.8}
\]

At `r=R_*`, `C_3(R_*) < 0`. One direct reason is that the positive weights
in the first-order balance (XI.6) are all strictly smaller than `R_*^2/U^2`.
Their total first power equals the total first power of the `k` negative
weights, so their total third power is strictly smaller. Also

\[
 \partial_r\Psi(R_*,0)=\frac{2-2kR_*}{U^2} < 0.             \tag{XI.9}
\]

The analytic implicit-function theorem gives an even analytic solution
`r=r(s)` with `r(0)=R_*` and `Phi(r(s),s)=0`. More precisely,

\[
 r(s)=R_*-a s^2+O(s^4),\quad
 a=\frac{C_3(R_*)}{f'_k(R_*)/U^2}>0,
 \qquad
 \frac{f_k(r(s))}{U^2}=-C_3(R_*)s^2+O(s^4).              \tag{XI.10}
\]

Consequently there are fixed `s_0,a_1,a_2>0` such that, for `0 < s<=s_0`,

\[
 r(s) < R_*,\quad r'(s) < 0,\quad
 a_1s^2\le \beta_s:=\frac{f_k(r(s))}{U^2}\le a_2s^2,
 \quad \beta_s'>0.                                      \tag{XI.11}
\]

Here and below `s_0` may be decreased, preserving all claims.

Choose a single unit scalar `zeta`, independent of `r,s`, satisfying
`(i zeta)^g prod_j sigma_j=1`. For `r=r(s)` define

\[
 p_j^\pm(s)=\zeta\left(\pm s z_j(r(s))
                   +i\sigma_j\sqrt{1-s^2z_j(r(s))^2}\right).
                                                               \tag{XI.12}
\]

Both endpoints have unit modulus. Equivalently,

\[
 p_j^\pm=(i\zeta\sigma_j)
                \exp\bigl(\mp i\sigma_j\arcsin(sz_j)\bigr).
\]

The two products are therefore
`(i zeta)^g prod sigma_j exp(\mp i Phi(r(s),s))=1`.
They are genuine points of the product-one cycle. Lift each to a unit-modulus
object phase vector, fixing the first phase to one and using
`u_{j+1}=u_j conjugate(p_j)`. Multiply by the same amplitude profile
`b(r(s))` to obtain physical signals `x_s^+,x_s^-`.

Their adjacent products satisfy the exact identity

\[
 q_j^+(s)-q_j^-(s)=2s\zeta
                  \quad\hbox{for every }j.              \tag{XI.13}
\]

Thus the non-DC lag-one observations are identical, and the lag-zero
observations are identical because the amplitudes are identical. Hence

\[
 F_w(x_s^+)=F_w(x_s^-).                                  \tag{XI.14}
\]

There are constants `d_1,d_2,L_2>0`, uniform for `0 < s<=s_0`, with

\[
 d_1s\le d(x_s^+,x_s^-)\le d_2s,
 \qquad\|E(x_s^+)-E(x_s^-)\|\le L_2s.                  \tag{XI.15}
\]

For the lower distance bound, adjacent products are `2U`-Lipschitz in quotient
distance, whereas (XI.13) has norm `2sqrt(g)s`; one can take
`d_1=sqrt(g)/U`. For the upper bound, divide the edge difference by the
uniformly positive amplitude products and propagate phase differences along a
spanning path. The menu is a fixed quadratic map on a compact nonvanishing box,
so its Lipschitz bound gives the second inequality. These arguments do not
replace an exact identity by a Taylor approximation.

Finally, the pair lies in `X_R` precisely when its smaller amplitude is at
least `U/R`, that is, when `r(s)<=R`. For `R < R_*` sufficiently close to the
boundary, monotonicity of `f_k` gives the equivalent condition

\[
 \beta_s\ge\beta(R).                                   \tag{XI.16}
\]

For `R>=R_*`, every such pair already lies in `X_R`. In particular every
positive `s<=s_0` supplies an exact collision in the closed critical box.
This proves the endpoint coverage needed for uniform statistical lower bounds.

## XI.3. A uniform differential lower bound and the enlarged local radius

The whole-box result in Part VIII, Theorem VIII.2.1, states that for
`1<=r<=R_*` the least absolute signed sum in the amplitude box
`[U/r,U]^g` is exactly `f_k(r)/U^2`. We need its quantitative consequence at
the midpoint of a pair of physical signals.

**Lemma XI.2 (horizontal differential estimate).** Fix a compact nonvanishing
amplitude range bounded above by `U` and below by a positive `m_0`. Suppose a
signal `u` in this range has signed margin

\[
 b(u):=\min_{\sigma\in\{\pm1\}^g}
             \left|\sum_j\frac{\sigma_j}{|u_j u_{j+1}|}\right|>0.
\]

For any real tangent vector `v` satisfying
`Im ⟨u,v⟩=0`,

\[
 \|DF_w(u)v\|\ge c\,\min\{b(u),1\}\,\|v\|,           \tag{XI.17}
\]

where `c>0` depends only on `g,U,m_0`.

*Proof.* Write `v_j=u_j(alpha_j+i gamma_j)` with real `alpha,gamma`. The
amplitude derivative is `2|u_j|^2 alpha_j`, so the old data control
`||alpha||` by a fixed multiple of `||DF_w(u)v||`. Write
`q_j=u_j conjugate(u_{j+1})`, `h_j=gamma_j-gamma_{j+1}`, and
`w_j=i q_j h_j`. Then `sum h_j=0`, and

\[
 P w=P\,Dq(u)v-P\{q_j(\alpha_j+\alpha_{j+1})\}_j.
\]

The right side is controlled by the same derivative norm with uniform
constants. Decompose `w=t 1+e`, `e=Pw`, and choose signs of `h_j` (either
choice at zero). The identity `sum h_j=0` and reverse triangle inequality give

\[
 b(u)|t|
 \le\sum_j\frac{\big||w_j|-|t|\big|}{|q_j|}
 \le m_0^{-2}\sqrt g\|e\|.
\]

Consequently

\[
 \|h\|\le m_0^{-2}\left(1+\frac{g}{m_0^2 b(u)}\right)\|e\|.
                                                               \tag{XI.18}
\]

The cycle Poincare inequality controls `gamma` modulo a constant by `h` with
coefficient `(2 sin(pi/g))^{-1}`. The horizontal condition is
`sum |u_j|^2 gamma_j=0`, which controls that remaining constant with a factor
at most `1+U^2/m_0^2`. Since `||v||<=U(||alpha||+||gamma||)`, these explicit
bounds give (XI.17). No compactness-only lower-bound claim is used.
\(\square\)

**Lemma XI.3 (square-root-sized local region).** After fixing a sufficiently
small neighborhood in (XI.2), there are constants `rho,c>0`, independent of
`R`, such that for every `R < R_*` in that neighborhood and every `x,y in X_R`,

\[
 d(x,y)^2\le\rho\beta(R)
 \quad\Longrightarrow\quad
 \|F_w(x)-F_w(y)\|\ge c\beta(R)d(x,y).                 \tag{XI.19}
\]

*Proof.* Choose the optimal global phase of `y`, so that `⟨x,y⟩` is real
nonnegative, and set `u=(x+y)/2`, `v=(x-y)/2`. Then

\[
 \|v\|=d(x,y)/2,\qquad\Im\langle u,v\rangle=0,
 \qquad |u_j|^2\ge m_R^2-|v_j|^2,
 \qquad |u_j|\le U.                                    \tag{XI.20}
\]

Put `D=d(x,y)^2`. Whenever `D` is sufficiently small, `u` therefore lies in
the amplitude box with lower endpoint
`m_D=sqrt(m_R^2-D/4)` and ratio

\[
 R_D=\frac{U}{\sqrt{m_R^2-D/4}}.
\]

The derivative of `R_D` in `D` and the derivative of `f_k` are uniformly
bounded in the present compact neighborhood. Hence

\[
 \frac{f_k(R_D)}{U^2}\ge\beta(R)-C D.                   \tag{XI.21}
\]

Choose `rho` small enough that `D<=rho beta` ensures both a positive
uniform midpoint amplitude lower bound and `CD<=beta/2`. Equation (XI.21)
then implies `R_D < R_*` and gives signed margin at least `beta/2` throughout
the enlarged midpoint box by Theorem VIII.2.1. Lemma XI.2 applies to the horizontal
vector `v` at `u`.

Every coordinate of `F_w` is a real quadratic form in the real and imaginary
parts of the object. The centered difference is therefore **exactly**

\[
 F_w(x)-F_w(y)=2DF_w(u)v.                               \tag{XI.22}
\]

Combining (XI.17)--(XI.22) proves (XI.19).
\(\square\)

The radius in (XI.19) is proportional to `sqrt(beta)`, not `beta`. A generic
Taylor remainder argument around one endpoint would lose this scale. It is
the quadratic midpoint identity and the `O(d^2)` change in its amplitude box
that allow the later tail integral to start at squared distance `beta`.

## XI.4. Statistical chronology and the uniform upper envelope

Let the fixed outer box have lower amplitude
`m_out=U/(R_*+epsilon)`. Use the explicit two-branch pilot selector of
Part VIII, Section VIII.5, with parameters `(g,m_out,U)` throughout
the entire neighborhood. Its threshold, noise normalization and safety
constant are fixed once and for all; they are not recalculated from the
unknown true amplitude profile or from `beta`.

The chronology is:

1. Take the `N` old observations and decode their mean into estimated
   amplitude squares and non-DC adjacent products.
2. Apply the stated clipping, overlapping two-branch rule, Fourier transform
   of its coefficients, and exact raw-norm normalization. This gives the
   unit direction `a(Y)` using only observed data.
3. Freeze that direction and collect the `M` independent scalar pilot
   observations. Let `T` be their mean.
4. Minimize the weighted residual over the **known actual box** `X_R`, not
   over the larger outer box used for robust pilot design.

Thus the estimator approximately minimizes

\[
 N\|F_w(y)-Y\|^2+M|a(Y)\cdot E(y)-T|^2,
                     \qquad y\in X_R.                  \tag{XI.23}
\]

The compactness/measurability convention is the one in the earlier module:
use a fixed dense sequence with the first object phase fixed positive, and
choose the first candidate within one of the infimum. No efficient global
decoding runtime is asserted; pilot design itself remains `O(g log g)` after
the retained old-data mean has been supplied.

The robust one-sided inverse established in that module gives constants
`delta_0,K>0`, depending only on the fixed outer box, such that the event

\[
 \mathcal G_N=\{\text{decoded old-data error}\le\delta_0\}
\]

satisfies `P_x(G_N^c)<=C exp(-cN)` uniformly in `x,R`. On this event, for
the **actually selected** random pilot and every `y` in the outer box,

\[
 d(x,y)\le K\{\|F_w(x)-F_w(y)\|
       +|a(Y)\cdot(E(x)-E(y))|\}.                        \tag{XI.24}
\]

The change from decoded old-data norm to whitened old norm only changes the
fixed coefficient. The pilot was normalized in raw units, so the scalar noise
in its mean is exactly `M^{-1/2}Z_1` with `Z_1` independent of the first stage.

For the estimator in (XI.23), put `Z=(Z_0,Z_1)` and

\[
 W^2=N\|F_w(\widehat x)-F_w(x)\|^2
     +M|a(Y)\cdot(E(\widehat x)-E(x))|^2.
\]

The deterministic residual comparison with the true signal gives

\[
 W\le 2\|Z\|+1.                                       \tag{XI.25}
\]

On `G_N`, (XI.24) and `M<=N` always imply

\[
 W^2\ge cM d(\widehat x,x)^2.                           \tag{XI.26}
\]

If also `d(\widehat x,x)^2<=rho beta`, Lemma XI.3 contributes
`W^2>=cN beta^2 d(\widehat x,x)^2`. Taking half the sum of these two
lower bounds yields

\[
 W^2\ge c(N\beta^2+M)d(\widehat x,x)^2
        \quad\text{on the near event}.                  \tag{XI.27}
\]

Equations (XI.25) and (XI.27) give near-event expected squared loss at most
`C/(N beta^2+M)`, uniformly in `R,N,M`.

For the far event put `D=d(\widehat x,x)^2`, `t_0=rho beta`. For every
`t>=t_0`, (XI.25)--(XI.26) and the fixed-dimensional Gaussian norm tail give

\[
 P_x(D>t,\mathcal G_N)\le C e^{-cMt}.                   \tag{XI.28}
\]

The elementary layer-cake identity, with the finite quotient diameter as an
upper endpoint if desired, now gives

\[
 \begin{split}
 E_x[D\mathbf1_{\{D>t_0\}}\mathbf1_{\mathcal G_N}]
 &\le t_0 P_x(D>t_0,\mathcal G_N)
        +\int_{t_0}^{\infty}P_x(D>t,\mathcal G_N)\,dt\\
 &\le C(\beta+M^{-1})e^{-cM\beta}.                      \tag{XI.29}
 \end{split}
\]

The bad-design event costs at most `C exp(-cN)`, since the loss is bounded.
It is absorbed by the local term: throughout the fixed neighborhood
`N beta^2+M<=C'N`, and `exp(-cN)<=C''/N`. This proves the upper envelope
in (XI.3). For `beta=0`, use only (XI.26) and integrate from zero, which gives
`C/M` and agrees with the displayed formula.

All inequalities are pathwise on the good event before expectation is taken.
There is no incorrect conditioning that treats the old noise as independent
of the direction it selected.

## XI.5. Adaptive-testing facts used for both lower terms

Consider two fixed signals `x_0,x_1`. A policy observes the old Gaussian data,
then chooses each pilot direction as a measurable function of its history
(and possibly an independent random seed), with raw norm at most one. At any
common history, the conditional pilot means differ by at most
`||E(x_0)-E(x_1)||`. The Gaussian relative-entropy chain rule therefore gives

\[
 D_{\rm KL}(P_{x_0}\Vert P_{x_1})
 \le\frac N2\|F_w(x_0)-F_w(x_1)\|^2
        +\frac M2\|E(x_0)-E(x_1)\|^2.                   \tag{XI.30}
\]

The selected directions themselves add no information beyond their generating
history. An independent randomization seed contributes zero relative entropy.
The bound also allows history-dependent directions at every exposure, and
policies stopping before `M` exposures can be padded without increasing the
right side.

For any estimator under these two laws, nearest-endpoint classification and
the two-point testing inequality give

\[
 \max_{i=0,1}E_{x_i}d(\widehat x,x_i)^2
 \ge \frac{d(x_0,x_1)^2}{16}
         \exp\{-D_{\rm KL}(P_{x_0}\Vert P_{x_1})\}.      \tag{XI.31}
\]

Indeed on a misclassification the loss is at least one quarter of the squared
endpoint separation; averaging the two risks and using that the sum of test
errors is at least one half of `exp(-KL)` gives (XI.31). Bounds (XI.30)--(XI.31)
apply to the entire adaptive competitor class, not just to the particular
upper-bound selector.

## XI.6. Exact collisions give the uniform branch term and critical risk

Reduce `epsilon` so that the maximal positive `beta(R)` is within the range
of the family (XI.11). Choose a fixed `A>0` large enough that `a_1 A>=1`.
For sufficiently large `M`, set

\[
 s^2=A(\beta+M^{-1}).                                   \tag{XI.32}
\]

By first reducing the neighborhood and then choosing a fixed lower threshold
for `M`, (XI.32) is at most `s_0^2`. If `R < R_*`, equations
(XI.11), (XI.16), and `a_1 A>=1` show that both exact-collision endpoints lie
in `X_R`. If `R>=R_*`, they lie there automatically. Equations
(XI.14)--(XI.15) give

\[
 d(x_s^+,x_s^-)^2\ge c(\beta+M^{-1}),\qquad
 D_{\rm KL}(P_{x_s^+}\Vert P_{x_s^-})\le C(M\beta+1).
\]

Consequently (XI.31) yields

\[
 \mathcal R_{N,M}(R)\ge
             c(\beta+M^{-1})e^{-CM\beta}.               \tag{XI.33}
\]

For the finitely bounded range of smaller `M`, use one fixed small positive
`s` from the family that fits every box in the reduced neighborhood. It has
a positive squared separation and a uniformly bounded relative entropy.
After decreasing `c`, its constant lower bound implies (XI.33) for those
`M` as well. Thus (XI.33) is uniform for all `1<=M<=N`.

At the exact contrast boundary, `beta=0`, this is `c/M`, irrespective of how
large `N` is. Together with the uniform repair upper bound, it proves the
critical part of (XI.4). The obstruction is genuine nonidentifiability of the
old data at a continuum of small scales inside the closed box; it is stronger
than a purely cubic local loss on its extremal fixed-amplitude fiber.

## XI.7. Almost-null local paths give the information term

It remains to prove `c/(N beta^2+M)` when `R < R_*`.
Use the extremal profile `b(R)` of (XI.5), with reciprocal weights `z_j` and
the same signs `sigma_j`. Its signed sum is exactly `beta>0`. Define the
zero-sum edge phase tangent

\[
 h_j=\sigma_jz_j-\beta/g,
                      \qquad \sum_jh_j=0.               \tag{XI.34}
\]

Choose `alpha` with `alpha^g prod sigma_j=1`, set `p_j^*=alpha sigma_j`,
lift to object phases, and solve the cyclic difference equation
`eta_j-eta_{j+1}=h_j`. Center `eta` by the amplitude-square weights. Because
the limiting vector at `R_*` is nonzero, continuity after reducing the fixed
neighborhood supplies a uniform positive lower bound for its nonconstant
phase motion. The fixed-amplitude pair

\[
 x_\pm(t)_j=x_j^*e^{\pm i\eta_jt}                       \tag{XI.35}
\]

therefore satisfies `d(x_+(t),x_-(t))>=c|t|` uniformly for sufficiently
small `|t|`. It remains inside the actual closed amplitude box for every
such `t`.

The adjacent-product derivative at zero is

\[
 i q_j^*h_j=i\alpha
              \left(1-\frac{\beta\sigma_j}{g z_j}\right).
                                                               \tag{XI.36}
\]

The non-DC projection kills the constant part. The remaining derivative is
`O(beta)` uniformly, since the amplitude products are uniformly bounded.
The symmetric difference in (XI.35) has no even powers of `t`, and all third
derivatives are uniformly bounded. Thus

\[
 \|F_w(x_+(t))-F_w(x_-(t))\|
             \le C(\beta|t|+|t|^3),\qquad
 \|E(x_+(t))-E(x_-(t))\|\le C|t|.                       \tag{XI.37}
\]

For any adaptive policy, (XI.30) implies

\[
 D_{\rm KL}(P_{+,t}\Vert P_{-,t})
       \le C\{(N\beta^2+M)t^2+Nt^6\}.                  \tag{XI.38}
\]

Let `I=N beta^2+M`. If `M beta>=1`, choose `t=a/sqrt(I)` with a sufficiently
small fixed `a>0`. The cubic term is uniformly controlled because, writing
`u=N beta^2/M`,

\[
 \frac{N}{(N\beta^2+M)^3}
   =\frac{u}{(M\beta)^2(1+u)^3}\le C.                  \tag{XI.39}
\]

Taking `a` smaller than the fixed allowable path radius bounds the relative
entropy by a universal constant within this fixed-system neighborhood.
Equations (XI.31), (XI.35) prove

\[
 \mathcal R_{N,M}(R)\ge c/I
                      \quad\text{when }M\beta\ge1.     \tag{XI.40}
\]

If `M beta<=1`, the exact-collision bound (XI.33) already gives `c/M`, which
is at least `c/I`. At `beta=0` the same argument applies directly. Combining
this information bound with (XI.33), and replacing the maximum of two lower
bounds by half their sum, proves the lower envelope in Theorem XI.1.

## XI.8. Joint scaling and the pilot-budget crossovers

For `beta>0`, introduce the two scaled asymptotic coordinates

\[
 \lambda=N\beta^3,\qquad t=M\beta.                     \tag{XI.41}
\]

With fixed-system multiplicative constants and the two possibly different
exponential constants retained, (XI.3) reads

\[
 \frac{c}{\lambda+t}+c(1+t^{-1})e^{-C t}
 \le \frac{\mathcal R_{N,M}(R)}{\beta}
 \le \frac{C}{\lambda+t}+C(1+t^{-1})e^{-c t}.            \tag{XI.42}
\]

This notation describes the uniform envelopes, not an exact risk function.

### XI.8.1. Unresolved transition: bounded `lambda`

For any fixed `L < infinity`, if `lambda<=L`, then for every allowed `M`

\[
 \mathcal R_{N,M}(R)\asymp_{g,U,\epsilon,L}M^{-1}.       \tag{XI.43}
\]

If `t<=1`, the branch lower bound is a fixed multiple of `1/M`. If `t>=1`,
the local lower bound satisfies
`beta/(lambda+t)>=beta/((L+1)t)=1/((L+1)M)`. The general repair upper
bound is `C/M`. This proves (XI.43), including all pilot budgets, rather than
only a selected diagonal limit. At `beta=0`, (XI.4) is its continuous limiting
budget regime.

### XI.8.2. Resolved low-contrast side: large `lambda`

Suppose `lambda` tends to infinity. The old-data local variance scale is

\[
 V_{\rm old}=(N\beta^2)^{-1}=\beta/\lambda.             \tag{XI.44}
\]

The least order of pilot budget that reaches a constant multiple of this
scale is

\[
 M\asymp\beta^{-1}\log\lambda.                         \tag{XI.45}
\]

For sufficiency choose `t=A log(lambda)` with a sufficiently large fixed
`A`: the exponential upper term is then `O(beta/lambda)`, and the information
term is no larger than that scale. The budget is feasible for all sufficiently
large `lambda` uniformly over bounded `beta`, because
`M/N=A beta^2 log(lambda)/lambda` tends to zero. It is also smaller than
`N beta^2` by the factor `A log(lambda)/lambda`.

For necessity, achieving `K beta/lambda` is impossible with `t<=1` when
`lambda` is large. For `t>1`, the branch lower bound yields
`c beta exp(-C t)<=K beta/lambda`, hence
`t>=(log(lambda)-O(1))/C`. This proves (XI.45) up to fixed multiplicative
constants, without claiming a common exact logarithmic coefficient.

If `beta` is fixed and positive, (XI.45) reduces to the previous logarithmic
budget order. If `beta` is comparable to `N^{-a}` with `0 < a < 1/3`, it gives

\[
 M\asymp N^a\log N,
 \qquad V_{\rm old}\asymp N^{-1+2a}.                   \tag{XI.46}
\]

At `a=1/3`, `lambda` stays bounded and the complete `M^{-1}` regime (XI.43)
applies. The target in (XI.44) is an inflated local variance when `beta` shrinks;
it must not be mislabeled as a uniform ordinary `N^{-1}` risk.

### XI.8.3. Truly uniform ordinary parametric risk

Along any sequence with `beta->0`, a bound `mathcal R_{N,M}<=K/N` with a
fixed `K` forces `M=Omega(N)` by the information lower term:
`N beta^2+M>=cN`. Taking `M=N` achieves this risk uniformly by the explicit
repair algorithm. This gives the linear budget with a constant genuinely
uniform as the contrast approaches and crosses the critical boundary.

## XI.9. Relation to the retained claims and limits of this addition

This module strengthens the exact-boundary conclusion in the earlier
Part VIII; its previously proved weaker lower bound remains
correct. It supplies the missing joint limit `R->R_*`, `N,M->infinity`
through an explicit exact-collision construction, an enlarged local stability
radius proved from the physical quadratic map, and matching uniform risk
envelopes. It does not assume a profile-specific tube radius or hide its
dependence inside a constant.

The dimension and window are fixed in this transition theorem. Uniformity is
over the displayed contrast neighborhood and over every signal in its entire
amplitude box. No claim is made about arbitrary missing-frequency sets, exact
optimal exponential coefficients, or a polynomial-time global noisy decoder.
The statistical protocol and raw-noise normalization are unchanged. No new
probe window, true-calibration oracle, unrestricted observation scaling, or
extra retained real statistic has been introduced.

General weak-identification and higher-order information theories [22,23] are relevant statistical precedents. The quantitative argument above derives the full-box endpoint geometry and the uniform resource bounds for this particular WDD experiment; it does not assert a new general testing or local-asymptotic-normality principle.


# Overall scope and remaining questions

The common theme is exact recovery geometry for stated phase constraints and stated observations. The cycle model admits an injective cubic boundary; the private-carrier graph model admits no such boundary because its global injectivity criterion is also its everywhere differential injectivity criterion. In the WDD setting, the full-mask critical tangent turns the nominal cubic geometry into exact collisions under two-sided calibration uncertainty, and a single informative restored coefficient gives a quantitative repair law. Under the full-support critical assumptions, Part V replaces the whole-mask premise by a finite character certificate and determines when one real Fourier quadrature repairs the complete experiment. Part VI goes beyond a globally injective primary by checking complete collision and tangent lists and distinguishing local information loss from global branch ambiguity.

The results do not classify arbitrary complex linear measurements of arbitrary graph phase varieties. The carrier-model minimum budget counts its complex outputs, including the independent unknown carriers in its parameter dimension. The optimal graph constant concerns normalized power coordinates; the raw complex outputs have coefficient- and envelope-dependent constants. Neither optimum is an optimality theorem for the number of raw intensity pixels, photon budgets, or all feasible physical masks. The WDD repair calculation uses its stated fixed normalization and additive Gaussian noise convention.

Further questions include optimal acquisition under physical costs, unknown windows, signal zeros, kernels with zero coordinates, pairable continuous collision families with arbitrary auxiliary statistics, growing-dimensional graph families, and other calibration sets. The complete arbitrary-map classification of Part I and the complete gain-cut classification within Part IV's restricted experiment should be kept distinct when approaching these questions.


Parts VII and VIII extend the earlier corank-one analysis along two precise axes: a complete sharp fixed-linear restoration problem for arithmetic coset erasures of unbounded size, and a genuinely observed-data adaptive experiment with an exact amplitude-box resource boundary. Their observation classes differ, and their bounds cannot be exchanged across classes. The general even-repetition theorem, the two-frequency extension, the positive-amplitude upper bound, the equal-amplitude sharpness witnesses, the noiseless decoder, and the Gaussian experiment each retain their stated assumptions.

Parts IX--XI add a complete block-replication classification, a constructive noisy algorithm for the fixed same-lag designs, and jointly uniform contrast-resource risk bounds in the separate adaptive cross-lag experiment. Equal Fourier cosets remain a special case, unequal-block readouts need not be coefficient deletions, and every noise bound retains the covariance dictated by its chosen coordinates. Exact optimal exponential coefficients, globally efficient cross-lag noisy decoding, and arbitrary-mask structural classification remain open within this work.

# References
1. M. Allain et al., *Phasebook: a survey of selected open problems in phase retrieval*, Sampling Theory, Signal Processing, and Data Analysis 23, 23 (2025). DOI: [10.1007/s43670-025-00117-0](https://doi.org/10.1007/s43670-025-00117-0). Publisher full text, especially Section 8.1, Questions 8.1--8.3.
2. A. Forstner, F. Krahmer, O. Melnyk, and N. Sissouno, *Well-conditioned ptychographic imaging via lost subspace completion*, Inverse Problems 36(10), 105009 (2020). DOI: [10.1088/1361-6420/abaf3a](https://doi.org/10.1088/1361-6420/abaf3a). Examined version: [arXiv:2004.04458v1](https://arxiv.org/abs/2004.04458v1), 21 pages; journal full text not obtained.
3. D. Bartusel, *Injectivity Conditions for STFT Phase Retrieval on $\mathbb Z$, $\mathbb Z_d$ and $\mathbb R^d$*, Journal of Fourier Analysis and Applications 29, 53 (2023). DOI: [10.1007/s00041-023-10026-2](https://doi.org/10.1007/s00041-023-10026-2). Publisher full text.
4. D. Bartusel, *Uncertainty Principles as a Tool for STFT Phase Retrieval*, [arXiv:2605.31507v1](https://arxiv.org/abs/2605.31507v1), 29 May 2026. Full preprint.
5. P. Yin, *Exact Uniform and Complex-Zariski Generic Identifiability for Arbitrary Missing-Frequency Masks in Wigner Distribution Deconvolution*, public research package v1.0.1 (2026), [repository](https://github.com/holdonyb/wdd-arbitrary-mask-identifiability). An independently released research artifact, not used as a premise of our proofs.
6. PureOne, *VESPER--QUORUM WDD*, public research release v6.0.0, 3 October 2026, [research package](https://huggingface.co/datasets/PureOne/VESPER-QUORUM-WDD). Public research-card and README descriptions examined in the present comparison; the complete fixed-version LaTeX manuscript was not obtained. Its stated arithmetic-mask and PSD results are not used as premises of our proofs.
7. T. Bendory, Y. C. Eldar, and N. Boumal, *Non-Convex Phase Retrieval From STFT Measurements*, IEEE Transactions on Information Theory 64(1), 467--484 (2018). DOI: [10.1109/TIT.2017.2745623](https://doi.org/10.1109/TIT.2017.2745623). [Author-hosted published PDF](https://www.weizmann.ac.il/math/yonina/sites/math.yonina/files/uploads/publications/Non-Convex%20Phase%20Retrieval%20From_0.pdf).
8. R. Balan and D. Zou, *On Lipschitz analysis and Lipschitz synthesis for the phase retrieval problem*, Linear Algebra and its Applications 496, 152--181 (2016). DOI: [10.1016/j.laa.2015.12.029](https://doi.org/10.1016/j.laa.2015.12.029). [Author preprint](https://arxiv.org/abs/1506.02092).
9. D. Needell, Y. Plan, T. Szczepanski, and Ö. Yılmaz, *Stable phase retrieval from operator measurements*, [arXiv:2611.27085v1](https://arxiv.org/abs/2611.27085v1), 20 November 2026. Full preprint, especially Theorem 1.11 and Example 4.8.

10. F. Filbir, F. Krahmer, and O. Melnyk, *On Recovery Guarantees for Angular Synchronization*, Journal of Fourier Analysis and Applications 27, 31 (2021). DOI: [10.1007/s00041-021-09834-1](https://doi.org/10.1007/s00041-021-09834-1). Publisher full text, including Theorem 4.
11. T. Heinosaari, L. Mazzarella, and M. M. Wolf, *Quantum Tomography under Prior Information*, Communications in Mathematical Physics 318, 355--374 (2013). DOI: [10.1007/s00220-013-1671-8](https://doi.org/10.1007/s00220-013-1671-8). Examined author version: [arXiv:1109.5478v3](https://arxiv.org/abs/1109.5478v3), especially Propositions 2, 3, and 6 and Theorem 5.
12. B. Alexeev, A. S. Bandeira, M. Fickus, and D. G. Mixon, *Phase Retrieval with Polarization*, SIAM Journal on Imaging Sciences 7(1), 35--66 (2014). DOI: [10.1137/12089939X](https://doi.org/10.1137/12089939X). [Author manuscript](https://borisalexeev.com/pdf/phaseless.pdf), especially Section 2 and Lemma 2.1.
13. T. Zaslavsky, *Biased graphs. I. Bias, balance, and gains*, Journal of Combinatorial Theory, Series B 47(1), 32--52 (1989). DOI: [10.1016/0095-8956(89)90063-4](https://doi.org/10.1016/0095-8956(89)90063-4). Cited for the standard gain-graph and balance terminology.

14. N. Yismaw, V. Saragadam, A. C. Sankaranarayanan, and M. S. Asif, *Provable and Robust Wavefront Sensing via Self-Reference Interferometry*, [arXiv:2604.03564v1](https://arxiv.org/abs/2604.03564v1), 4 April 2026. Preprint; cited for phase-shifted relative-phase extraction and graph propagation.

15. M. Kech, P. Vrana, and M. M. Wolf, *The Role of Topology in Quantum Tomography*, Journal of Physics A: Mathematical and Theoretical 48, 265303 (2015). DOI: [10.1088/1751-8113/48/26/265303](https://doi.org/10.1088/1751-8113/48/26/265303). Examined version: [arXiv:1503.00506v2](https://arxiv.org/abs/1503.00506v2), Section III.1, Theorems III.3 and III.6; journal full text not obtained.

16. Oleh Melnyk and Patricia Römer, *Background Removal for Ptychography via Wigner Distribution Deconvolution*, SIAM Journal on Imaging Sciences 17(3), 1978--2014 (2024). DOI: [10.1137/24M1642433](https://doi.org/10.1137/24M1642433). Examined author version: *Background Denoising for Ptychography via Wigner Distribution Deconvolution*, [arXiv:2402.15353v1](https://arxiv.org/abs/2402.15353v1), especially Theorems 10--12; journal full text not obtained.

17. R. Alaifari and Y. Yang, *Multiwindow Approaches for Direct and Stable STFT Phase Retrieval*, SIAM Journal on Applied Mathematics 85(5), 2376--2398 (2025). DOI: [10.1137/24M1701332](https://doi.org/10.1137/24M1701332). Examined author manuscript [arXiv:2410.05486v2](https://arxiv.org/abs/2410.05486v2); publisher metadata and abstract checked, publisher full text not obtained. Its continuous multiwindow setting differs from the finite fixed-window experiment here.

18. V. Castelli and T. M. Cover, *The Relative Value of Labeled and Unlabeled Samples in Pattern Recognition with an Unknown Mixing Parameter*, IEEE Transactions on Information Theory 42(6), 2102--2117 (1996). DOI: [10.1109/18.556600](https://doi.org/10.1109/18.556600). Official abstract and the available initial PDF page were checked; the full proof was not re-examined. Cited only for the established distinction between local parameter information and exponential removal of a discrete labeling ambiguity, not as a premise for our WDD statements.

19. E. Kaufmann, O. Cappé, and A. Garivier, *On the Complexity of Best-Arm Identification in Multi-Armed Bandit Models*, Journal of Machine Learning Research 17(1), 1--42 (2016). [Official article](https://jmlr.org/papers/v17/kaufman16a.html). Lemma 1 and Appendix A were examined as background for history-measurable likelihood-ratio arguments; our continuous linear Gaussian pilot chain is derived directly in Part VIII.

20. M. Huang and Z. Xu, *No existence of a linear algorithm for the one-dimensional Fourier phase retrieval*, Journal of Complexity 86, 101886 (2025). DOI: [10.1016/j.jco.2024.101886](https://doi.org/10.1016/j.jco.2024.101886). Examined author version: [arXiv:2209.05673v1](https://arxiv.org/abs/2209.05673v1), especially Theorem 1.1, Lemma 2.1 and the Product Partition reduction in Sections 2.2--3; publisher-indexed metadata and abstract checked, publisher full text not obtained. Its root-selection complexity problem is distinct from the signed sum of replication counts here.

21. H. Peng, D. Han, and M. Huang, *The condition number in phase retrieval from intensity measurements*, Information and Inference: A Journal of the IMA 15(2), iaag019 (2026). DOI: [10.1093/imaiai/iaag019](https://doi.org/10.1093/imaiai/iaag019). Examined author version: [arXiv:2506.22053v1](https://arxiv.org/abs/2506.22053v1), Sections 1.1--1.3, definitions (1)--(4) and stated optimal-constant results; publisher metadata and abstract checked. No complete proof audit is claimed. Its full-space intensity maps and nuclear-norm lift metric differ from our normalized same-lag projection class.

22. D. W. K. Andrews and X. Cheng, *Estimation and Inference With Weak, Semi-Strong, and Strong Identification*, Econometrica 80(5), 2153--2211 (2012). DOI: [10.3982/ECTA9456](https://doi.org/10.3982/ECTA9456). [Author-institution copy of the published article](https://cowles.yale.edu/sites/default/files/2022-09/p1370.pdf). Examined the introduction, Assumption A, drifting-sequence categories, Theorems 3.1--3.2 and the confidence-set overview. Cited for established uniform weak-identification methodology, not as a premise for the WDD-specific finite-sample risk bounds.

23. A. Rotnitzky, D. R. Cox, M. Bottai, and J. Robins, *Likelihood-based inference with singular information matrix*, Bernoulli 6(2), 243--284 (2000). DOI: [10.2307/3318576](https://doi.org/10.2307/3318576). Examined the original article as an [author-uploaded full text](https://www.researchgate.net/publication/38322350_Likelihood-Based_Inference_with_Singular_Information_Matrix), particularly scalar Theorems 1--2 and the following reparametrization discussion; the [author-institution record](https://openportal.isti.cnr.it/doc?id=people______::9ef2342141836ad0f552f4dc2cc53906) corroborates publication metadata. Higher-order nonregular rates and even-order sign ambiguity are established statistical mechanisms; our additional claim is the physical full-box collision family and joint resource law.
