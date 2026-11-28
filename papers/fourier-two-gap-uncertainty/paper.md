# Joint time–frequency phase retrieval: a sharp product guarantee, critical ambiguities, and locality costs

Research manuscript, 27 November 2026

## Abstract

We study recovery of every complex vector from local entries of its rank-one Gram matrix in the time and discrete Fourier domains. If the circular radii are $a,b$, joint recovery holds in every dimension $d$ whenever $2(a+1)(b+1)>d$, without a nonvanishing-coordinate or arithmetic assumption. The constant is sharp uniformly in dimension. At $d=2(a+1)(b+1)$ we classify all rank-two Hermitian kernel directions: there are exactly $d/2$ real lines, and every nonunique signal fiber has exactly two phase classes. One explicit additional intensity removes every critical ambiguity; both the number of additional measurements and the time-support size of its sensing vector are minimal. An exact decoder uses polynomially many arithmetic operations. Two finite STFT windows realize the data, with $O(d^{3/2})$ scalar intensity samples at square-root widths. Separately, under a strict support-length constraint $m$, the optimum normalized squared ambiguity coverage is $\Theta(m^{-1})$ and can be achieved by logarithmically many unit windows. This compares the best physical local-window experiment to the ideal bands within a polynomial factor. A common Gaussian-packet witness gives an exponential resource lower bound even for adaptive window selection with additive Gaussian intensity noise. The results preserve the earlier sharp two-gap uncertainty principle and its different, linear-width strong-recovery boundary.

## 1. What is determined, and at what cost?

Let $F$ be the positive unitary discrete Fourier transform on $\mathbb Z_d$. For a Hermitian matrix $X$, let $P_aX$ retain entries whose circular row-column distance is at most $a$. The principal data are

$$
\Phi_{a,b}(f)=\bigl(P_a(ff^*),P_b(Fff^*F^*)\bigr).
$$

We always identify vectors that differ by a scalar of modulus one. The radii in the main algebraic result satisfy $a,b\ge0$ and $2a+1,2b+1\le d$; a saturated full band can be handled directly. A zero signal is identified by either main diagonal.

Our principal theorem is the following.

> For every dimension and every pair of allowed radii, $2(a+1)(b+1)>d$ guarantees joint recovery of every signal. At the critical dimensions $d=2AB$, with $a=A-1$ and $b=B-1$, all rank-two obstructions are explicitly classified, and a single additional intensity with exactly $2A$ nonzero sensing coordinates repairs them all.

This is a dimension-uniform sharp guarantee and a complete classification on its critical surface. We do not claim that its strict inequality is necessary for every individual subcritical dimension. In the infinite sequence $d=2L^2$, $L\ge2$, the exact smallest common integer radius for joint recovery is $L$: radius $L-1$ fails and radius $L$ succeeds. Thus the joint radius is of square-root order. By contrast, the strong property that every signal be recoverable from at least one individual exact-strip window has the different condition $m>\lfloor d/4\rfloor$. The two data sets can cooperate even when neither window individually recovers a given signal.

### 1.1 The structural mechanism

The new step is a geometric property of the *first discrepancy diagonal*. If $X=ff^*-gg^*$ has zero main diagonal, then $f$ and $g$ have the same support and differ there by coordinate phases. For the smallest positive displacement $\delta$ carrying a nonzero entry of $X$, each such entry crosses one empty support gap. These gaps have disjoint interiors. If there are $N$ entries on that diagonal, then $N\delta\le d$. The other-domain band imposes $2b+1$ consecutive zero Fourier moments on the same diagonal, so elementary Vandermonde uniqueness forces $N\ge2b+2$. The time band gives $\delta\ge a+1$. Combining these three inequalities proves the product guarantee. Equality in every step supplies the complete critical classification.

The use of a lifted Hermitian difference, Fourier transforms of its cyclic diagonals, and Vandermonde uniqueness is established. Antipodal rank-two blocks, two-class ambiguity fibers and an adjacent-pixel phase repair also have explicit recent precedents [R9,R10]. The contribution here is the disjoint-gap constraint on the first rank-two discrepancy, the resulting joint product threshold, and the equality rigidity that reduces arbitrary critical complementary-band parameters to those block mechanisms. Section 1.4 separates these new geometric steps from the inherited structure.

### 1.2 Exact acquisition, conditioning, and statistical cost

The exact decoder reconstructs missing diagonals in increasing displacement. Entries that bridge an intermediate nonzero signal coordinate follow from a rank-one identity. The remaining unknown entries lie on empty support gaps; there are sufficiently few for the available Fourier moments to determine them. A conservative count is $O(d^4)$ exact arithmetic operations and support tests to recover the Gram matrix, followed by one positive square root to choose a signal representative. This is not a bit-complexity or numerical robustness theorem.

Two explicit short windows, one local in time and the other in the Fourier domain, realize the ideal data through the standard ambiguity multiplier identity. Interpolation reduces the acquisition to $2d(a+b+1)$ scalar intensities. The square-root-width count is $O(d^{3/2})$ within this two-domain locality design, not a globally optimal measurement count among unrestricted phase retrieval schemes.

For noisy acquisition we optimize a different resource. For windows of support length $m$, let

$$
\gamma(\mathcal G)=\min_{|k|_d\lt m,\,r}
\frac{\sum_{g\in\mathcal G}|A_g(k,r)|^2}{\sum_{g\in\mathcal G}\|g\|_2^4}.
$$

We prove a universal upper bound $1/(2m-1)$ and an achievable lower bound $c_*/m$, where $c_*=(86528\pi^2)^{-1}$. The lower bound uses $O(\log(d/\varepsilon))$ independent unit windows and holds simultaneously on the entire allowed strip with probability at least $1-\varepsilon$. The sufficient window count and numerical constant are not claimed optimal. This removes an avoidable window-conditioning loss, while a common separated-packet pair shows that locality itself still permits exponentially small signal separation. The adaptive statistical lower bound explicitly uses independent additive Gaussian noise on squared intensities and an additive fourth-power window-energy budget. It is not a photon-budget or shot-noise statement.

### 1.3 How the complete paper is organized

Part I proves the product threshold, all critical obstructions, the two-point fibers, and the explicit optimal-support repair. Part II gives exact decoding and physical acquisition. Part III proves the support-constrained window design and adaptive noise results. Appendix A retains the full two-gap theorem, attainment constructions and exact strong-recovery result. Appendix B retains the positive quadrature characterization and the earlier quantitative ideal-conditioning bounds needed by the statistical upper bound. The appendices are included with complete proofs, so none of their conclusions is an unproved premise of the new results.

Throughout, universal claims are proved analytically. Exhaustive integer, cyclotomic-polynomial, and finite floating-point checks are described separately. No external peer review, machine-checked proof, or exhaustive global priority certification is asserted.

### 1.4 Relation to existing recovery and stability results

Bartusel [R1, Definition 2.3 and the discussion at the end of Section 2] distinguishes recovery from at least one individual window from recovery from the combined pair. His cross-shaped ambiguity sampling corollary inherits a sufficient common radius of linear order in the dimension. Theorem J1 changes the sufficient scale for that joint geometry to square-root order, while Theorems J4–J6 identify the entire rank-two obstruction at the equality dimensions and remove it with an explicit optimal-support scalar measurement. Appendix A settles the separate strong-recovery question. These statements concern a specified pair of complementary bands; they are not a classification of all possible ambiguity masks.

The lifted kernel criterion and Fourier analysis of cyclic matrix diagonals are established tools. Bojarovska and Flinth [R2, Sections 2–3] use them for Gabor injectivity and sparse recovery. Their sparse-signal theorems impose sparsity and sampling hypotheses different from the arbitrary-signal complementary-band model here. The additional constraint used in J1 is that the first nonzero discrepancy diagonal of a rank-two difference can cross only consecutive support gaps. Its disjoint-gap packing inequality combines with Fourier moments, and its equality case determines the complete obstruction. Likewise, choosing a generic quadratic measurement that avoids finitely many real kernel lines is an elementary consequence once those lines are known. The further content of J6 is the explicit consecutive-support sensing vector, its nonvanishing formula on every line, and the matching lower bound on its support size.

A particularly close recent precedent must be separated explicitly. VESPER–QUORUM [R10, Sections 3–4] classifies every even-dimensional erasure mask contained in the two shifts $0,d/2$ for $d\ge4$, including all rank-two obstruction types. In our critical family, $B=1$ leaves the erasure mask $\{d/2\}\times(\mathbb Z_d\setminus\{0\})$; $A=1$ gives its Fourier exchange. Thus the corresponding endpoint cases with $d\ge4$ are already covered by that half-translation analysis. The single-line experiment in [R9, Theorems 8.4–8.6], in its stated range $n\ge6$, also has the same antipodal rank-two directions, two-phase-class fibers and adjacent-pixel repair with phase $\pi/n$. Its full linear kernel differs from our $A=1$ band kernel, but this does not make the coincident rank-two/fiber/repair mechanism new. Section 9 of [R9] treats another cross-shaped erasure mask, and includes stronger PSD-completeness and stability conclusions in its own models; we do not claim those conclusions here.

For general $A,B\ge2$, our erased ambiguity set is the complement of two observed strips, hence a rectangle rather than a half-translation mask or the cross in [R9]. The additional content is the proof that every critical rank-two discrepancy must nevertheless be supported on one $A$-spaced coset. Compressing to that coset reduces the classification to the known antipodal mechanism in dimension $2B$. The explicit sensor in J6 lifts the corresponding adjacent-pixel phase choice across all $A$ cosets; its novelty is not the phase choice or bare one-intensity principle. The support budget $2A$ is achieved simultaneously across all cosets and is forced by the classification. The main product guarantee, the square-root locality scale and this all-parameter reduction, rather than the already known endpoint blocks, are the structural increment evaluated here.

For a direct comparison to a published reconstruction result, Bendory, Eldar and Boumal [R3, Propositions III.4–III.6] separate nonvanishing, constant-modulus and arbitrary-signal guarantees, with the last involving a sufficiently long admissible window. Their spectral and optimization methods also address robustness. Here all coordinates may vanish, the two windows cooperate at much shorter support radii, and D1 gives an exact algebraic decoder. Our arithmetic bound and interpolation sample count do not imply the numerical guarantees of those algorithms, nor do they improve the minimum number of unrestricted phase retrieval measurements.

Well-conditioned local product recovery is also established. Iwen, Preskitt, Saab and Viswanathan [R4, Section 2] give modulated exponential masks and two-point polarization masks, with quantitative conditioning and angular synchronization. Preskitt and Saab [R5, Proposition 2] give a near-flat local mask with a polynomial condition bound. These are stronger comparators than an exponentially unbalanced window. Under the normalization in P4, the elementary polarization-type family already gives coverage at least $1/(4m)$ using $m$ unit shapes; we include this calculation. Theorem P1 instead achieves the same optimal support-length order with logarithmically many shapes, simultaneously for every allowed shift and frequency. Its small numerical constant is conservative, and it does not establish that logarithmically many shapes are necessary.

Logarithmic auxiliary-window counts by themselves are not new: Salanevich [R6] obtains multiwindow Gabor injectivity with such a count in a different construction. The point of P1 is the combination of strict interval support, the minimum over all lags including single-overlap endpoints, fourth-power energy normalization, and the sharp order $m^{-1}$. Alaifari and Yang [R7, Sections 2–3] use complementary ambiguity coverage for continuous multiwindow reconstruction and analyze noise. We retain that coverage principle and prove a finite support-constrained optimum. P18 then separates the cost of realizing the observed bands from the nonlinear signal-geometry cost, which can remain exponentially bad.

The adaptive lower bound uses the classical separated-packet and two-point testing mechanisms. Its contribution is a single witness pair that bounds every admissible time-local or Fourier-local window, followed by a conditional Gaussian information calculation under a pathwise fourth-power energy budget. The conclusion therefore survives adaptive choices within that experiment. Neither a new general testing inequality nor stability under a different noise model is asserted.

The broader ambiguity-erasure and rank-one completion questions are recorded in the Phasebook survey [R8, Section 8.1]. The present paper answers a specific complementary-strip problem and its critical surface, not all questions in that survey. The comparisons above are limited to the cited primary statements. Recent inaccessible full texts and other possible neighbors are identified in the accompanying literature record rather than treated as excluded prior work. A complete necessity classification at every subcritical triple and a sharp stability rate throughout the new injective region remain open.

### References for Parts I–III

**[R1]** D. Bartusel. *Uncertainty Principles as a Tool for STFT Phase Retrieval*. arXiv:2605.31507v1, 2026. [Fixed author version](https://arxiv.org/html/2605.31507v1).

**[R2]** I. Bojarovska and A. Flinth. *Phase Retrieval from Gabor Measurements*. Journal of Fourier Analysis and Applications **22** (2016), 542–567. [DOI: 10.1007/s00041-015-9431-0](https://doi.org/10.1007/s00041-015-9431-0). [Author version](https://arxiv.org/pdf/1503.05800).

**[R3]** T. Bendory, Y. C. Eldar and N. Boumal. *Non-Convex Phase Retrieval From STFT Measurements*. IEEE Transactions on Information Theory **64**(1) (2018), 467–484. [DOI: 10.1109/TIT.2017.2745623](https://doi.org/10.1109/TIT.2017.2745623). [Author version](https://arxiv.org/pdf/1607.08218).

**[R4]** M. A. Iwen, B. Preskitt, R. Saab and A. Viswanathan. *Phase retrieval from local measurements: Improved robustness via eigenvector-based angular synchronization*. Applied and Computational Harmonic Analysis **48** (2020), 415–444. [DOI: 10.1016/j.acha.2018.06.004](https://doi.org/10.1016/j.acha.2018.06.004). [Author version](https://users.math.msu.edu/users/iwenmark/Papers/BlockPR_Sub.pdf).

**[R5]** B. Preskitt and R. Saab. *Admissible Measurements and Robust Algorithms for Ptychography*. Journal of Fourier Analysis and Applications **27** (2021). [Author version](https://arxiv.org/pdf/1910.03027). The comparison uses Proposition 2 in the author version.

**[R6]** P. Salanevich. *Injectivity of Multi-window Gabor Phase Retrieval*. SampTA 2023. [DOI: 10.1109/SampTA59647.2023.10301386](https://doi.org/10.1109/SampTA59647.2023.10301386). [Author version](https://arxiv.org/pdf/2307.00834).

**[R7]** R. Alaifari and Y. Yang. *Multiwindow Approaches for Direct and Stable STFT Phase Retrieval*. SIAM Journal on Applied Mathematics **85**(5) (2025), 2376–2398. [DOI: 10.1137/24M1701332](https://doi.org/10.1137/24M1701332). [Fixed author version](https://arxiv.org/html/2410.05486v2).

**[R8]** Allain et al. *Phasebook: a survey of selected open problems in phase retrieval*. Sampling Theory, Signal Processing, and Data Analysis **23**, article 23 (2025). [DOI: 10.1007/s43670-025-00117-0](https://doi.org/10.1007/s43670-025-00117-0).


**[R9]** Anonymous. *Symmetric cyclic ptychography: exact ambiguities and one-intensity repair*. Version 0.2.0-candidate, 4 November 2026. [DOI: 10.5281/zenodo.23941966](https://doi.org/10.5281/zenodo.23941966). [Author release and paper links](https://www.evidencepress.org/releases/symmetric-ptychography-one-intensity-repair/). Unrefereed public manuscript; Sections 8.2–8.3 and 9 were inspected. It explicitly credits the single-line block and fiber structure to [R10].

**[R10]** Eve. *VESPER–QUORUM: Three Arithmetic Tests and the Convex Boundary of WDD Recovery*. Version 6.0.0, 3 October 2026. [Fixed manuscript source](https://huggingface.co/datasets/PureOne/VESPER-QUORUM-WDD/blob/6c2f1b5424d75ca3fc5fdd14c52aecf347a7c015/research/manuscript.tex). Unrefereed public research manuscript; Sections 3–4 and their rank-two classification were inspected. Its half-translation-mask family contains the $A=1$ or $B=1$ critical endpoints of the present model for $d\ge4$, up to Fourier exchange.

# Part I. Joint injectivity and complete critical structure

## I.1. Conventions and exact scope

Let $d\ge2$ and let

$$
(Ff)_r=d^{-1/2}\sum_{j=0}^{d-1}f_j\zeta^{rj},\qquad
\zeta=e^{2\pi i/d}.
$$

For a nonnegative integer $a$ with $2a+1\le d$, let $P_a$ retain the
entries $X_{j,k}$ whose cyclic difference belongs to $\{-a,\ldots,a\}$.
The measurement map considered here is

$$
\mathcal A_{a,b}(X)=(P_aX,P_bFXF^*),\qquad
\Phi_{a,b}(f)=\mathcal A_{a,b}(ff^*).
\tag{J1}
$$

The claim is joint recovery from both domains. Individual-window strong recovery
has a different, linear-width boundary established in Appendix A.
The following universal guarantee does not assert an if-and-only-if criterion
for every triple $(d,a,b)$ below its threshold.

## I.2. The product theorem

**Theorem J1 (joint product guarantee).** Suppose $a,b\ge0$,
$2a+1,2b+1\le d$, and

$$
2(a+1)(b+1)>d.
\tag{J2}
$$

Then $\Phi_{a,b}(f)=\Phi_{a,b}(g)$ implies $g=\lambda f$ for some
$|\lambda|=1$. The statement includes the zero signal. No primality,
nonvanishing-signal, genericity, or lower-amplitude hypothesis is imposed.

### I.2.1 Diagonal Fourier moments

For any matrix $X$, put

$$
c_k(j)=X_{j+k,j},\qquad j,k\in\mathbb Z_d.
$$

For $l\in\mathbb Z_d$, direct expansion gives

$$
(FXF^*)_{r,r-l}
=\frac1d\sum_{k=0}^{d-1}\zeta^{rk}
  \sum_{j=0}^{d-1}c_k(j)\zeta^{lj}.
\tag{J3}
$$

Consequently, if $P_bFXF^*=0$, then Fourier inversion in $r$ gives

$$
\sum_{j=0}^{d-1}c_k(j)\zeta^{lj}=0
\quad\text{for every }k\text{ and }-b\le l\le b.
\tag{J4}
$$

**Lemma J2 (consecutive moments).** A nonzero sequence on $\mathbb Z_d$
whose Fourier moments vanish at $m$ consecutive residues, $m\le d$, has
at least $m+1$ nonzero entries. For $m=d$ no such sequence exists.

**Proof.** If its distinct support nodes are $j_1,\ldots,j_N$, with
$N\le m$, retain the first $N$ moment equations. After scaling each column by
a nonzero phase, their coefficient matrix is
$((\zeta^{j_t})^r)_{0\le r\lt N,1\le t\le N}$. Its Vandermonde determinant
$\prod_{s\lt t}(\zeta^{j_t}-\zeta^{j_s})$ is nonzero. Thus all entries vanish,
a contradiction. $\square$

### I.2.2 The first discrepancy has sparse support

**Lemma J3 (first-discrepancy packing).** Let
$X=ff^*-gg^*\ne0$ and suppose $X_{j,j}=0$ for every $j$. Let
$\delta\in\{1,\ldots,d-1\}$ be the smallest ordinary positive integer
such that $c_\delta\ne0$, and let $N=|\operatorname{supp}c_\delta|$.
Then

$$
\delta\le\lfloor d/2\rfloor,\qquad N\delta\le d.
\tag{J5}
$$

**Proof.** The diagonal identities imply a common support
$S=\operatorname{supp}f=\operatorname{supp}g$ and
$g_j=\lambda_j f_j$ on $S$, with $|\lambda_j|=1$.
For $j,k\in S$,

$$
X_{j,k}=f_j\overline{f_k}(1-\lambda_j\overline{\lambda_k});
\quad X_{j,k}=0\iff\lambda_j=\lambda_k.
\tag{J6}
$$

Fix $j$ with $c_\delta(j)\ne0$. Both $j,j+\delta$ are in $S$.
If an intermediate point $j+t$, $1\le t\lt \delta$, belonged to $S$, the
minimality of $\delta$ would give
$X_{j+t,j}=X_{j+\delta,j+t}=0$. Equation (J6) would force
$\lambda_j=\lambda_{j+t}=\lambda_{j+\delta}$, contradicting
$c_\delta(j)\ne0$. Thus the clockwise open arc from $j$ to
$j+\delta$ contains no support point. Its endpoints are consecutive
members of the cyclically ordered set $S$.

Each of the $N$ nonzero entries therefore corresponds to one of the distinct
cyclic gaps between consecutive members of $S$, of length exactly $\delta$.
The interiors of these arcs are disjoint. All cyclic gap lengths sum to $d$,
so $N\delta\le d$. Hermitian symmetry gives a nonzero diagonal at
$d-\delta$ whenever there is one at $\delta$, whence the minimum is at most
$d/2$. This also covers $\delta=d/2$: the two oppositely oriented half-circle
arcs have disjoint interiors. $\square$

### I.2.3 Proof of Theorem J1

If one signal is zero, equality of the time diagonals makes both zero. Otherwise
put $X=ff^*-gg^*$. Suppose that $X\ne0$. Its diagonal vanishes. Let
$\delta,N$ be as in Lemma J3. Since $P_aX=0$, we have $\delta\ge a+1$.
Equations (J4) and Lemma J2 give $N\ge2b+2$. Consequently

$$
d\ge N\delta\ge(2b+2)(a+1)=2(a+1)(b+1),
\tag{J7}
$$

contradicting (J2). Thus $ff^*=gg^*$. Equality of two nonzero rank-one
positive matrices implies $g=\lambda f$ with $|\lambda|=1$.
$\square$

**General-mask form.** The same proof works if the horizontal Fourier-band
information in (J4) is replaced by a set of moments whose Fourier restriction
annihilates no nonzero sequence with fewer than $\sigma$ nonzero coordinates:
the sufficient condition becomes $\sigma(a+1)>d$. Consecutive $m$-point
frequency sets have $\sigma=m+1$. This extension concerns the explicit
moment measurements; an arbitrary set of physical STFT measurements is not
automatically equivalent to them.

## I.3. Complete critical classification

The leading constant in (J2) cannot be improved as a guarantee uniform in the
dimension. Every obstruction at its equality surface can be described explicitly.
The antipodal-block mechanism and its endpoint cases have the precedents
[R9,R10] detailed in Section 1.4. The geometric step established here is the
reduction of every critical complementary-band discrepancy to one support coset;
the subsequent block calculation is included in full to make that reduction
and all conclusions self-contained.

Let $A,B\ge1$, $d=2AB$, $q=2B$, and use widths
$a=A-1$, $b=B-1$. For $0\le s\lt A$ and $0\le p\lt B$, define unit vectors

$$
u_{s,p}(s+Ai)=q^{-1/2}e^{-2\pi i pi/q},\qquad
v_{s,p}(s+Ai)=(-1)^i u_{s,p}(s+Ai),\quad 0\le i\lt q,
\tag{J8}
$$

and set their other coordinates to zero. These two vectors are orthonormal.
Their Fourier supports are respectively

$$
\{r:r\equiv p\pmod q\},\qquad
\{r:r\equiv p+B\pmod q\}.
\tag{J9}
$$

**Theorem J4 (all critical rank-two obstructions).** The nonzero Hermitian
matrices of rank at most two in $\ker\mathcal A_{A-1,B-1}$ are exactly

$$
X=i\tau\bigl(u_{s,p}v_{s,p}^*-v_{s,p}u_{s,p}^*\bigr),
\qquad \tau\in\mathbb R\setminus\{0\},\quad
0\le s\lt A,\quad0\le p\lt B.
\tag{J10}
$$

Thus their projectivization consists of precisely $AB=d/2$ real lines.

**Proof.** A nonzero Hermitian matrix of rank at most two with zero diagonal
has trace zero and inertia $(1,1)$. Its spectral decomposition therefore writes
it as $ff^*-gg^*$, with independent nonzero vectors $f,g$. Apply the proof of
Theorem J1. Every inequality in

$$
2AB=d\ge N\delta\ge(2B)A
$$

must be an equality. Hence $\delta=A$ and $N=q=2B$. The $q$ consecutive
support gaps supplied by Lemma J3 have length $A$ and already sum to $d$.
There are no additional gaps or additional support points. The common signal
support is one coset
$S_s=\{s,s+A,\ldots,s+(q-1)A\}$.

Compress $X$ to this coset, writing $H_{ij}=X_{s+Ai,s+Aj}$.
For every compressed shift $t$, equations (J4) become

$$
\sum_{j=0}^{q-1}H_{j+t,j}e^{2\pi i lj/q}=0,
\qquad -(B-1)\le l\le B-1.
\tag{J11}
$$

These are all but the one residue $B$ modulo $q$. Fourier inversion therefore
gives $H_{j+t,j}=h_t(-1)^j$ for some coefficients $h_t$.
Equivalently, if $K=F_qHF_q^*$ with the positive unitary Fourier convention,
then $K_{r,r-l}=0$ unless $l=B$. After permuting the coordinates, $K$ is a
direct sum of $B$ Hermitian blocks

$$
\begin{pmatrix}0&z_p\\\overline{z_p}&0\end{pmatrix},
\qquad p=0,\ldots,B-1.
\tag{J12}
$$

Each nonzero block has rank two. Since $\operatorname{rank}K\le2$, exactly
one block is nonzero. Transforming it back yields
$H=z_pu_pv_p^*+\overline{z_p}v_pu_p^*$, where $u_p,v_p$ are the compressed
vectors in (J8). Its $j$-th diagonal equals
$2q^{-1}(-1)^j\operatorname{Re}z_p$. Since the diagonal is zero,
$z_p=i\tau$ for a nonzero real number $\tau$. This proves necessity.

Conversely, every matrix (J10) is Hermitian of rank two. Distinct sites of
$S_s$ have cyclic separation at least $A$, so its time band of radius $A-1$
contains only its zero diagonal. In the Fourier domain its two support cosets
(J9) are separated by at least $B$, so its Fourier band of radius $B-1$ is
zero. Different $s$ have disjoint time supports, and for fixed $s$ different
$p\in\{0,\ldots,B-1\}$ use different unordered pairs of Fourier support
cosets. The resulting real lines are distinct. $\square$

**Corollary J5 (complete critical ambiguity fibers).** Every nontrivial
ambiguity at $d=2AB$, $a=A-1$, $b=B-1$, is, up to independent global phases,
the pair

$$
f=r u_{s,p}+t e^{i\theta}v_{s,p},\qquad
g=r u_{s,p}+t e^{-i\theta}v_{s,p},
\quad r,t>0,\quad \sin\theta\ne0.
\tag{J13}
$$

Every nonunique measurement fiber consists of exactly two global-phase classes.

**Proof.** For an independent pair, the range of $ff^*-gg^*$ is precisely
$\operatorname{span}\{f,g\}$: express it in any basis of this two-dimensional
space and use its inertia $(1,1)$. Thus Theorem J4 confines both signals to the
same $\operatorname{span}\{u_{s,p},v_{s,p}\}$. Writing their coefficients
as $(\alpha,\beta)$ and $(\gamma,\delta)$, equation (J10) forces
$|\alpha|=|\gamma|$, $|\beta|=|\delta|$, and
$\operatorname{Re}(\alpha\overline\beta)=
\operatorname{Re}(\gamma\overline\delta)$.
Both magnitudes are positive for a nontrivial pair. Removing global phases to
make the first coefficients positive real, the possible relative phases have
the same cosine and hence are $\theta$ and $-\theta$. A nontrivial pair has
$\sin\theta\ne0$. Conversely, (J13) gives a nonzero real multiple of (J10).

Each such signal has every coordinate of $S_s$ nonzero and has exactly the two
Fourier support cosets (J9). This determines $s$ and the unordered pair
$\{p,p+B\}$ uniquely. Its only possible partners are consequently the two
relative-phase choices already listed. $\square$

In particular, normalized orthogonal witnesses are
$f=(u_{s,p}-iv_{s,p})/\sqrt2$ and
$g=(u_{s,p}+iv_{s,p})/\sqrt2$.
Their Gram difference is (J10) with $\tau=1$ and Frobenius norm $\sqrt2$.

## I.4. One additional intensity repairs the entire critical boundary

The adjacent-pixel phase choice used below is the one already appearing in
[R9, Theorem 8.6] for the compressed antipodal model. Here it is placed on every
critical support coset, and the support lower bound is proved for all of them.
No first-use claim is made for one-intensity repair or for this phase choice.

**Theorem J6 (sharp one-measurement and support-size repair).** At the critical
parameters of Theorem J4, set $\lambda=e^{i\pi/q}$ and define the unit vector

$$
w_j=\begin{cases}
(2A)^{-1/2},&0\le j\lt A,\\
(2A)^{-1/2}\lambda,&A\le j\lt 2A,\\
0,&2A\le j\lt d.
\end{cases}
\tag{J14}
$$

Then

$$
f\longmapsto \bigl(\Phi_{A-1,B-1}(f),|w^*f|^2\bigr)
\tag{J15}
$$

is injective up to global phase for every signal. One additional intensity is
the least possible number. Moreover, any single measurement vector repairing
all critical ambiguities must have at least $2A$ nonzero entries; (J14)
achieves this minimum and has a consecutive support of length $2A$.

For every critical rank-two null matrix $X$, this particular vector satisfies

$$
\frac{|w^*Xw|}{\|X\|_F}
\ge\frac{\sqrt2}{d}\sin\frac{\pi}{q}.
\tag{J16}
$$

This is a margin on the original exact null directions, not a uniform lower
stability bound on all lifted differences for the augmented experiment.

**Proof.** For the vectors (J8), only the compressed coordinates $i=0,1$
contribute to the two inner products with $w$. Put
$z=e^{-i(2\pi p/q+\pi/q)}$. Then

$$
w^*u_{s,p}=\frac{1+z}{\sqrt{2Aq}},\qquad
w^*v_{s,p}=\frac{1-z}{\sqrt{2Aq}}.
\tag{J17}
$$

For (J10), subtraction gives

$$
w^*Xw=\frac{2\tau}{Aq}
\sin\frac{(2p+1)\pi}{q}
=\frac{2\tau}{d}\sin\frac{(2p+1)\pi}{q}.
\tag{J18}
$$

As $0\le p\lt B$ and $q=2B$, this sine is positive and at least
$\sin(\pi/q)$. Also $\|X\|_F=\sqrt2|\tau|$. This proves (J16).
If two signals agree in the original data and the extra intensity, their
nonzero Gram difference would be one of (J10), contradicted by (J18).
Zero additional intensities do not suffice by the explicit witnesses above.

For the support lower bound, suppose a candidate repair vector $z$ has at
most one nonzero entry in some coset $S_s$. For every $p$, its inner products
with $u_{s,p}$ and $v_{s,p}$ then differ by a real sign (or are both zero).
Thus $z^*i(u_{s,p}v_{s,p}^*-v_{s,p}u_{s,p}^*)z=0$, leaving an ambiguity
unresolved. Each of the $A$ cosets therefore requires at least two nonzero
entries, proving $|\operatorname{supp}z|\ge2A$. In fact, a repair vector
must meet both parity classes of the compressed index in each coset; support
on only one parity again makes the two inner products differ by a sign.
$\square$

Fourier duality gives the corresponding necessary lower bound $2B$ on the
Fourier support of a single universal repair vector. No assertion is made
that the same explicit vector attains both support minima simultaneously.

## I.5. Consequences and boundaries

1. On the infinite family $d=2L^2$, $L\ge2$, the smallest common integer radius
   guaranteeing joint recovery is exactly $m=L$. At $m=L-1$, Theorem J4
   provides ambiguity; at $m=L$, Theorem J1 provides injectivity. Monotonicity
   covers smaller and larger radii respectively. For $L\ge2$, the original
   strong-recovery criterion fails at $m=L$ because $4L\le2L^2$.
   Thus the two domains genuinely cooperate.
2. More generally the universal equal-width sufficient condition is
   $m\ge\lfloor\sqrt{d/2}\rfloor$, subject to the stated cyclic conventions.
   This is sharp as a dimension-uniform integer guarantee along $d=2L^2$.
3. The ambiguity cross corresponding to (J1) has
   $d(2a+2b+2)-(2a+1)(2b+1)$ complex sampling positions. At square-root
   widths its size is of order $d^{3/2}$. This count concerns complex
   ambiguity coefficients. A claim about fewer physical intensity samples
   requires an explicit acquisition and inversion argument.
4. Theorems J1 and J4 do not classify every subcritical triple. In particular,
   the equality construction is not evidence of noninjectivity at every
   dimension satisfying $2(a+1)(b+1)\le d$.
5. The proof uses classical consecutive-node Vandermonde uniqueness. The new
   structural step is that the first nonzero diagonal of a rank-two
   equal-modulus discrepancy packs disjoint support gaps, with exact equality
   rigidity. No new general Fourier uncertainty principle is asserted merely
   for using a Vandermonde matrix.


# Part II. Exact decoding and acquisition

## II.1. Exact reconstruction

Use the positive unitary Fourier transform $F$ and put $G=ff^*$. The input is $P_aG$ and $P_b(FGF^*)$, with circular radii $a,b$. Assume $d\ge2$, $a,b$ are nonnegative integers, $2a+1,2b+1\le d$, and

$$
2(a+1)(b+1)>d. \tag{D1}
$$

For $t\in\mathbb Z_d$ write $c_t(j)=G_{j,j-t}$. If $Y=FGF^*$, direct expansion gives

$$
Y_{q+r,q}=\frac1d\sum_{t=0}^{d-1}e^{2\pi iqt/d}
               \sum_{j=0}^{d-1}c_t(j)e^{2\pi irj/d}.
\tag{D2}
$$

Thus all moments $M_t(r)=\sum_j c_t(j)e^{2\pi irj/d}$, for $-b\le r\le b$ and every $t$, are available by an inverse discrete Fourier transform in $q$. All time coordinate magnitudes are available from the main diagonal.

**Theorem D1 (an exact algebraic decoder).** Under (D1), the input bands determine $G$ using $O(d^4)$ exact complex arithmetic operations and zero tests. One further positive square root and $O(d)$ divisions recover $f$ up to a global phase. Roots of unity are treated as exact available scalars. This is an arithmetic count, not a bit-complexity or noise-stability assertion.

**Proof.** The zero signal is identified from its main diagonal. Otherwise the set $S=\{j:G_{jj}>0\}$ is known exactly. Begin with all diagonals of circular distance at most $a$ and fill positive displacements $t=a+1,\ldots,d-1$ in order; Hermitian symmetry can shorten the list but is unnecessary. For a pair $(j,j-t)$, if either endpoint is outside $S$, the entry is zero. If a point $k\in S$ lies strictly inside the directed cyclic arc from $j-t$ to $j$ of length $t$, put $r=j-k\pmod d$, with $1\le r\lt t$ and $1\le t-r\lt t$. Both required shorter-displacement entries have already been found, and the rank-one identity

$$
G_{j,j-t}=G_{j,k}G_{k,j-t}/G_{k,k} \tag{D3}
$$

determines the entry without division by zero. Every still-unknown entry therefore joins consecutive points of $S$ whose directed gap is exactly $t$. If their number is $s_t$, these cyclic support gaps have disjoint interiors and total length at most $d$, so $s_t t\le d$. Since $t\ge a+1$, (D1) yields

$$
s_t\le\lfloor d/t\rfloor\le2b+1. \tag{D4}
$$

When $s_t>0$, subtract the known entries from the moments $M_t(-b),\ldots,M_t(-b+s_t-1)$. The remaining system has columns at distinct nodes $z_j=e^{2\pi ij/d}$ multiplied by the nonzero factors $z_j^{-b}$. Its $s_t\times s_t$ matrix is Vandermonde and hence invertible. This determines the remaining entries and completes the induction. If $s_t=0$, no linear solve is needed. Finally choose $j_0\in S$, set $f_{j_0}=\sqrt{G_{j_0,j_0}}>0$, and set $f_j=G_{j,j_0}/f_{j_0}$. The resulting vector has the supplied Gram matrix, hence differs from the input signal by a global phase only.

Compute (D2) directly in $O(d^3)$ operations, scan at most $d^3$ triples for (D3), and solve at most $d$ Vandermonde systems of order at most $d$ by elimination. This costs $O(d^4)$ arithmetic operations. Exact zero tests suffice because the data are promised rank-one positive data; no approximate support decision is being made. Very small nonzero $G_{kk}$ can make the procedure poorly conditioned, so the proof gives no uniform robust decoder. $\square$

## II.2. Actual two-window measurements

For $0\le a\lt d/2$, choose a window $g$ supported on $\{0,\ldots,a\}$ whose ambiguity is nonzero throughout $B_a\times\mathbb Z_d$ and zero elsewhere. Such windows exist: $g_j=2^j$ on that interval has a strictly dominant largest term in every nonempty ambiguity sum, and complementary shifts have no overlap. For $a=0$ this is the singleton window. Normalize $g$ if desired. The established ambiguity multiplier identity recovers $P_a(ff^*)$ exactly from a full squared STFT. Construct $h$ in the same way with radius $b$ and use the second physical window $Fh$. Fourier covariance recovers the frequency band, up to the known reversal of frequency indices.

For a fixed shift $x$, the function $l\mapsto |V_gf(x,l)|^2$ is a trigonometric polynomial with exponents $-a,\ldots,a$. Its values at $l=0,\ldots,2a$ determine all $d$ values by an invertible Vandermonde system: multiply by $e^{2\pi ial/d}$ to obtain an ordinary polynomial of degree at most $2a$ at $2a+1$ distinct $d$-th roots. No divisibility assumption is needed. For $Fh$, Fourier covariance gives the analogous bandwidth $b$ in the other STFT coordinate. Therefore

$$
d(2a+1)+d(2b+1)=2d(a+b+1) \tag{D5}
$$

scalar intensity samples suffice for the two-window decoder. The subsampling and nonvanishing-window deconvolution are established linear operations; their use with (D1) gives this acquisition guarantee. No good conditioning or globally minimal sample count is asserted.

In particular, for $a=b=\lfloor\sqrt{d/2}\rfloor$ whenever these radii satisfy $2a+1\le d$, the sufficient sample count is $O(d^{3/2})$ and both windows have support length $O(\sqrt d)$ in their respective domains. In the family $d=2L^2$ with $L\ge2$, Theorem J4 gives failure at $a=b=L-1$, while Theorem J1 gives success at $a=b=L$. By monotonicity, $L$ is the exact minimum common radius for these ideal bands. The case $L=1$ has dimension two and is handled by the saturated full band instead. This model-specific locality conclusion does not compare to the minimum count for unrestricted sensing designs.

# Part III. Optimal local-window coverage and noisy experiments

## III.1. Normalizations

All indices are in \(\mathbb Z_d\), with positive unitary Fourier transform \(F\). For \(g\in\mathbb C^d\), write

\[
A_g(k,r)=\sum_j g_j\overline{g_{j-k}}e^{-2\pi i jr/d}.
\]

For a matrix \(X\), use the linear extension

\[
A_X(k,r)=\sum_jX_{j,j-k}e^{-2\pi i jr/d},\qquad
Q_g(X)(x,l)=\sum_{j,h}X_{jh}\overline{g_{j-x}}g_{h-x}e^{-2\pi i(j-h)l/d}.
\]

Thus \(Q_g(ff^*)=|V_gf|^2\). The unitarily normalized two-dimensional Fourier transform of \(Q_g(X)\), with the harmless sign/permutation convention dictated by these definitions, is

\[
A_X(k,r)\overline{A_g(k,r)}.
\tag{P1}
\]

Consequently

\[
\|Q_g(X)\|_2^2=\sum_{k,r}|A_X(k,r)|^2|A_g(k,r)|^2,
\quad
\sum_{k,r}|A_X(k,r)|^2=d\|X\|_F^2.
\tag{P2}
\]

For the matrix band \(P_aX=(X_{jh}\mathbf1_{\operatorname{dist}(j,h)\le a})_{jh}\),

\[
\sum_{|k|_d\le a,r}|A_X(k,r)|^2=d\|P_aX\|_F^2.
\tag{P3}
\]

These are exact finite Parseval identities. Equation (P1) follows by expanding the intensity and summing first in \(l\), as proved again in Appendix A. They are established Gabor measurement identities, not claimed as a new contribution.

Assume \(1\le m\le\lfloor d/2\rfloor\), and let every window in a family be supported in an interval of \(m\) cyclic coordinates. Its ambiguity support lies in

\[
\Omega_m=\{-(m-1),\ldots,m-1\}\times\mathbb Z_d.
\]

The interval can depend on the window. Translation and modulation change only the phases of its ambiguity function and do not change the conclusions.

For nonzero windows \(\mathcal G=(g_1,\ldots,g_L)\), define their normalized squared ambiguity coverage by

\[
W_{\mathcal G}(k,r)=\frac{\sum_{\ell=1}^L|A_{g_\ell}(k,r)|^2}{\sum_{\ell=1}^L\|g_\ell\|_2^4},
\qquad
\gamma(\mathcal G)=\min_{(k,r)\in\Omega_m}W_{\mathcal G}(k,r).
\tag{P4}
\]

The fourth-power denominator is the additive squared gain for intensity measurements with equal additive noise variance. It is not asserted to coincide with a photon budget or every physical noise model.

## III.2. Sharp support-length order for ambiguity coverage

**Theorem P1 (optimal order, with logarithmically many unit windows).** Put

\[
c_*=(86528\pi^2)^{-1}.
\]

Every finite nonzero family supported on intervals of length \(m\) obeys

\[
\gamma(\mathcal G)\le\frac1{2m-1}.
\tag{P5}
\]

For every \(0\lt \varepsilon\lt 1\) and

\[
L\ge832\log\frac{d(2m-1)}\varepsilon,
\tag{P6}
\]

there is a distribution of unit-norm windows, all supported on \(\{0,\ldots,m-1\}\), such that \(L\) independent samples satisfy

\[
\frac1L\sum_{\ell=1}^L|A_{g_\ell}(k,r)|^2\ge\frac{c_*}{m}
\quad\text{for every }(k,r)\in\Omega_m
\tag{P7}
\]

with probability at least \(1-\varepsilon\). In particular the best coverage over arbitrary numbers and choices of admissible windows has order \(m^{-1}\), uniformly in \(d,m\). The logarithmic sufficient number of windows is not asserted to be necessary.

### III.2.1 Universal upper bound

For each window the finite Moyal identity gives

\[
\sum_{k,r}|A_g(k,r)|^2=d\|g\|_2^4.
\]

All nonzero terms are in \(\Omega_m\), which contains \(d(2m-1)\) points. Thus \(\sum_{\Omega_m}W_{\mathcal G}=d\), so its minimum is at most its average \(1/(2m-1)\). This proves (P5), without assumptions on the shapes, number, or individual energies of the windows.

### III.2.2 The edge-enhanced profile

Set

\[
S_m=\sum_{j=1}^{m}\frac1{\sqrt{j(m+1-j)}},\qquad
p_j=\frac1{S_m\sqrt{(j+1)(m-j)}}\quad(0\le j\lt m).
\tag{P8}
\]

These are probabilities. The function \(x\mapsto[x(m+1-x)]^{-1/2}\) is convex on \((0,m+1)\). Integrating its value on the unit interval centered at each integer shows

\[
S_m\le\int_{1/2}^{m+1/2}\frac{dx}{\sqrt{x(m+1-x)}}\lt \pi.
\tag{P9}
\]

For \(0\le k\lt m\), put \(h=m-k\). Then

\[
\begin{split}
q_k:=\sum_{j=k}^{m-1}p_jp_{j-k}
&=S_m^{-2}\sum_{r=0}^{h-1}
\frac1{\sqrt{(r+k+1)(m-r)(r+1)(h-r)}}\\
&\ge\frac1{\pi^2m}\sum_{r=0}^{h-1}\frac1{\sqrt{(r+1)(h-r)}}
\ge\frac1{\pi^2m}.
\end{split}
\tag{P10}
\]

The last sum is at least \(2h/(h+1)\ge1\), because every product \((r+1)(h-r)\le(h+1)^2/4\). Negative shifts give the same value. This prevents the single-overlap extreme shifts from having the \(m^{-2}\) variance of a flat random window.

### III.2.3 A Gaussian fourth-moment bound

**Lemma P2.** Let \(z\) have independent standard circular complex Gaussian coordinates, and let \(B\) be an arbitrary complex matrix. For \(Q=z^*Bz\),

\[
\mathbb E|Q|^2=|\operatorname{tr}B|^2+\|B\|_F^2,
\qquad
\mathbb E|Q|^4\le13(\mathbb E|Q|^2)^2.
\tag{P11}
\]

**Proof.** The second-moment identity follows by pairing the four Gaussian factors. To prove the fourth-moment inequality without invoking a concentration theorem, first take Hermitian \(H\) with eigenvalues \(\lambda_j\). Unitary invariance gives \(z^*Hz\stackrel{d}=\sum_j\lambda_jE_j\), where \(E_j\) are independent exponential variables of mean one. Write \(t=\sum_j\lambda_j\), \(s^2=\sum_j\lambda_j^2\), and \(s_r=\sum_j\lambda_j^r\). Direct expansion, or the exponential cumulants \((r-1)!\), gives

\[
\mathbb E(z^*Hz)^4=t^4+6t^2s^2+8ts_3+3s^4+6s_4.
\]

Since \(|s_3|\le s^3\), \(s_4\le s^4\), and \(8|t|s^3\le4t^2s^2+4s^4\), this is at most

\[
t^4+10t^2s^2+13s^4\le13(t^2+s^2)^2
=13\{\mathbb E(z^*Hz)^2\}^2.
\]

For general \(B=H+iK\) with Hermitian \(H,K\), put \(S=z^*Hz\), \(T=z^*Kz\). The triangle inequality in \(L^2\), applied to \(S^2,T^2\), yields

\[
\sqrt{\mathbb E|Q|^4}\le\sqrt{\mathbb ES^4}+\sqrt{\mathbb ET^4}
\le\sqrt{13}(\mathbb ES^2+\mathbb ET^2)
=\sqrt{13}\,\mathbb E|Q|^2.
\]

This proves the lemma. \(\square\)

### III.2.4 Random normalized windows

Let \(v_j=\sqrt{p_j}z_j\) for \(0\le j\lt m\), zero elsewhere, and set \(g=v/\|v\|_2\). The denominator is nonzero almost surely. For every \((k,r)\in\Omega_m\), the quadratic form \(A_v(k,r)\) has the matrix \(B\) from Lemma P2 with \(\|B\|_F^2=q_{|k|}\). Its trace may contribute additional positive second moment. Therefore

\[
\mu_{k,r}:=\mathbb E|A_v(k,r)|^2\ge\frac1{\pi^2m}.
\]

Paley–Zygmund and (P11) imply

\[
\Pr\{|A_v(k,r)|^2\ge\mu_{k,r}/2\}\ge\frac1{52}.
\tag{P12}
\]

Also \(\mathbb E\|v\|_2^4=1+\sum_jp_j^2\le2\). Hence Markov's inequality gives \(\Pr\{\|v\|_2^4>208\}\le1/104\). No independence between these two events is used. Their good intersection has probability at least \(1/104\), and on it

\[
|A_g(k,r)|^2\ge\frac1{416\pi^2m}.
\tag{P13}
\]

For each fixed coordinate, the indicators of (P13) for independent windows are independent Bernoulli variables with success probability at least \(1/104\). The elementary multiplicative Chernoff inequality gives

\[
\Pr\{\text{fewer than }L/208\text{ successful windows}\}\le e^{-L/832}.
\tag{P14}
\]

On the complementary event their average squared ambiguity is at least
\(1/(208\cdot416\pi^2m)=c_*/m\).
The union bound over \(d(2m-1)\) coordinates and (P6) prove (P7). Correlations between different ambiguity coordinates do not affect this union bound. \(\square\)

### III.2.5 A simple deterministic comparison

The \(m\) unit windows \(e_0\) and \((e_0+e_k)/\sqrt2\), \(1\le k\lt m\), already give average coverage at least \(1/(4m)\) on \(\Omega_m\). At nonzero displacement \(k\), the corresponding two-point window contributes squared ambiguity \(1/4\) at every frequency; the singleton window covers displacement zero. This is a polarization-style construction, and the idea of using auxiliary windows to expose relative phases is established. The logarithmic random construction reduces the number of distinct shapes needed for the same uniform support-length order; it does not prove a lower bound on that number.

## III.3. Physical experiments inherit the ideal crossed-band geometry at optimal support cost

Let \(a=m_a-1\), \(b=m_b-1\), with \(m_a,m_b\le\lfloor d/2\rfloor\). Let

\[
\mathcal A_{a,b}(X)=(P_aX,P_bFXF^*),\qquad
c_{d,a,b}=\inf_{X=ff^*-hh^*\ne0}\frac{\|\mathcal A_{a,b}(X)\|_2}{\|X\|_F}.
\tag{P15}
\]

Select one unit-window family \(\mathcal G\) of length \(L\) satisfying (P7) with \(m=m_a\), and another \(\mathcal H\) of length \(L\) satisfying it with \(m=m_b\). Use physical windows \(\mathcal G\cup F\mathcal H\). Fourier covariance permutes the ambiguity coordinates, so (P1)–(P3) give, for every matrix \(X\),

\[
\frac1{dL}\left\{\sum_{g\in\mathcal G}\|Q_g(X)\|_2^2+
\sum_{h\in\mathcal H}\|Q_{Fh}(X)\|_2^2\right\}
\ge\frac{c_*}{\max(m_a,m_b)}\|\mathcal A_{a,b}(X)\|_2^2.
\tag{P16}
\]

Conversely, for every family consisting of arbitrary time-interval windows of lengths at most \(m_a\) and arbitrary Fourier-interval windows of lengths at most \(m_b\), and writing \(E=\sum\|g\|_2^4\),

\[
\frac{\sum_g\|Q_g(X)\|_2^2}{dE}
\le\|\mathcal A_{a,b}(X)\|_2^2.
\tag{P17}
\]

Indeed \(|A_g(k,r)|\le\|g\|_2^2\), and its ambiguity support is in the corresponding strip. Add the two types and use that both partial fourth-power sums are at most \(E\).

Consequently, if \(\kappa_*\) is the supremum over all such finite physical families of the restricted singular value after normalization by \(\sqrt{dE}\), then

\[
\sqrt{\frac{c_*}{2\max(m_a,m_b)}}\,c_{d,a,b}
\le\kappa_*\le c_{d,a,b}.
\tag{P18}
\]

The lower bound uses \(E=2L\). It applies to every width pair, including ones not known a priori to be injective. Thus the physical design introduces at most a square-root support-length loss relative to the ideal experiment. No additional window-dependent exponentially small ambiguity factor is needed. Any exact injectivity theorem for the ideal crossed bands transfers to these actual intensities. This statement does not classify which width pairs are injective.

## III.4. A universal obstruction for arbitrary adaptive local-window experiments

The Gaussian packet construction proved in Appendix B has the following useful uniform formulation. Fix \(0\lt \delta\lt 1/4\). For all sufficiently large \(d\), if

\[
a,b\le(1/2-\delta)d,
\]

there are unit vectors \(u,v\), and numbers

\[
\eta_d\le C_\delta\sqrt d\,e^{-c_\delta d},
\tag{P19}
\]

such that \(u,v\) are each within \(\eta_d\) in norm of disjoint, band-separated packets in both time and Fourier domains, and \(|\langle u,v\rangle|\le2\eta_d\). The construction uses the periodized self-Fourier Gaussian and translates/modulates one copy by \(\lfloor d/2\rfloor\). The two truncation intervals have radii \(\lfloor\delta d/4\rfloor\), so their circular separation exceeds both prescribed bandwidths. This is a previously proved packet estimate; no new sharp exponential constant is asserted here.

Multiply \(v\) by a unit scalar so that \(\operatorname{Re}\langle u,v\rangle=0\), and put

\[
f_+=(u+v)/\sqrt2,\qquad f_-=(u-v)/\sqrt2,\qquad
X=f_+f_+^*-f_-f_-^*=uv^*+vu^*.
\tag{P20}
\]

Both signals have norm one. Their lifted distance obeys

\[
\|X\|_F^2=2-2|\langle u,v\rangle|^2\ge2-8\eta_d^2\ge1,
\tag{P21}
\]

for sufficiently large \(d\). Truncating the two packets in either domain gives

\[
\|P_aX\|_F\le4\eta_d,\qquad
\|P_bFXF^*\|_F\le4\eta_d.
\tag{P22}
\]

Every admissible physical window therefore satisfies the same, window-independent witness bound

\[
\|Q_g(f_+f_+^*)-Q_g(f_-f_-^*)\|_2^2
\le16d\|g\|_2^4\eta_d^2.
\tag{P23}
\]

It holds for every shape, translation, modulation and choice between the two locality classes. Thus it also holds when those choices depend on previous observations.

**Theorem P3 (adaptive noisy-experiment lower bound).** Consider any finite sequential procedure. At step \(t\), it chooses a window \(g_t\) measurably from previous observations and independent auxiliary randomness. The chosen window belongs to either of the two locality classes above. It receives its entire \(d\times d\) squared STFT array with independent real Gaussian noise of variance \(\sigma^2>0\) in every entry. Assume

\[
\sum_t\|g_t\|_2^4\le B
\]

on every observation history. Then there are two unit signals for which the observation laws satisfy

\[
D_{\rm KL}(P_+\|P_-)\le\frac{8dB\eta_d^2}{\sigma^2}.
\tag{P24}
\]

In particular, if \(B\le\sigma^2/(16d\eta_d^2)\), every estimator \(\widehat X\) of the rank-one signal matrix has

\[
\sup_{\|f\|_2=1}\mathbb E_f\|\widehat X-ff^*\|_F^2\ge\frac18.
\tag{P25}
\]

**Proof.** Condition on the shared auxiliary randomness and the same observed history. The selected window is then the same deterministic function of that history under both hypotheses. The conditional Gaussian KL is the squared distance of its two mean arrays divided by \(2\sigma^2\). Bound it by (P23), sum using the KL chain rule, and average under \(P_+\). This proves (P24). The assumed budget makes KL at most \(1/2\), so Pinsker's inequality gives total variation at most \(1/2\). If the two target matrices have distance \(\Delta\), the parallelogram identity gives

\[
\|Z-X_+\|_F^2+\|Z-X_-\|_F^2\ge\Delta^2/2.
\]

Integrate against the minimum of the two densities. The sum of the two risks is at least \(\Delta^2(1-\operatorname{TV})/2\); the larger risk is at least half this. Now use \(\Delta\ge1\) from (P21). \(\square\)

For unit-energy windows \(B\) is the number of noisy full spectrograms, even if their shapes are chosen adaptively. Fixed positive noise therefore forces an exponential number in the indicated macroscopic regime. Each spectrogram already contains all \(d^2\) samples; the lower bound does not arise from undersampling frequencies. Arbitrarily many windows with a fixed total fourth-power budget cannot remove it. The theorem does not treat Poisson/shot noise, correlated noise, adaptive nonlinear measurements outside the stated local-window class, or a signal-dependent prior that excludes the two witnesses.

## III.5. Matching exponential order where the Appendix B ideal lower bound applies

In the additional range \(2(a+b)>d\), Appendix B proves

\[
c_{d,a,b}\ge2^{-3d}/(8192d^4).
\tag{P26}
\]

Together with (P16), this gives an explicit physical family with a global lower stability bound, retaining arbitrary signals with zeros. For a statistical upper bound use the two unit-window families of length \(L=O(\log d)\), repeat each measurement \(R\) times, and average. Let \(\widehat X=\widehat f\widehat f^*\) be a measurable choice of global least-squares minimizer over \(\|\widehat f\|_2=1\). A minimizer exists by compactness; a Borel selection exists for this continuous finite-dimensional objective on the compact unit sphere. Equivalently, measurable minimization over successively finer finite nets gives the same risk bound in the limit. The triangle inequality and comparison to the true signal give data residual error at most twice the averaged noise norm. Therefore

\[
\mathbb E\|\widehat X-ff^*\|_F^2
\le\frac{8d\max(m_a,m_b)\sigma^2}{R c_*c_{d,a,b}^2}.
\tag{P27}
\]

There are \(2Ld^2\) independent averaged noise entries, each of variance \(\sigma^2/R\), and the raw squared lower singular value is at least \(dLc_*c_{d,a,b}^2/\max(m_a,m_b)\); these yield (P27). This is an information-theoretic estimator, not an efficient optimization guarantee. With \(2LR\) unit-window observations, (P26) gives an exponential-in-\(d\) upper cost with polynomial prefactors. The universal adaptive lower bound has exponential-in-\(d\) cost as well. For fixed noise variance \(\sigma^2>0\) and a fixed target worst-case mean squared Frobenius error \(0\lt \rho\lt 1/8\), the logarithm of the minimum number of unit-window spectrograms is therefore of order \(d\) throughout the fixed macroscopic range covered by both inequalities. The constants may depend on \(\delta,\sigma,\rho\); the sharp exponential constant is still undetermined.


# Appendix A. The preserved sharp two-gap theorem and strong recovery

## A.1. Problem and contribution

Cardinality uncertainty principles constrain the sizes of the supports of a vector and its Fourier transform. They need not capture the positions of their zero coordinates. This paper studies a geometric constraint: two gaps in the cyclic time support and two gaps in the cyclic frequency support.

The immediate motivation is the strong two-window STFT question in Bartusel [1]. For a window whose ambiguity support is exactly a full vertical strip of radius $m$, a signal is recoverable up to global phase precisely when its support is connected by cyclic steps of length at most $m$ [2]. Bartusel proved a sufficient strong two-window condition $m>(d-1)/3$ in arbitrary dimension and the exact condition $m>(d-1)/4$ in prime dimension. The possible improvement in general dimension is explicitly left open in Remark 2.7(2) of [1].

We prove the following geometric statement, including its converse:

> For positive widths $a,b$, a nonzero vector can have two separating zero gaps of length at least $a$ in time and two of length at least $b$ in frequency if and only if $2(a+b)\le d$.

The locations of the gaps are arbitrary in the exclusion direction. The converse constructs suitable locations; it does not assert a nonzero kernel for every prescribed arrangement at or below the boundary. The content of this appendix is the sharp geometric uncertainty inequality, its all-dimension attainment, and the resulting exact strong recovery boundary. The Fourier ambiguity identity, support connectivity criterion, prime-dimension uncertainty principle, and phase propagation are established ingredients and are not claimed as new.

The support-cardinality product bound [3], the prime-dimension support-sum bound [4], and the arithmetic support-cardinality bounds [7] address different information. For example, in dimension $12$, two time gaps of width $3$ and two frequency gaps of width $4$ are excluded here. Support sizes at most $6$ and $4$ do not contradict the product bound, and prime-dimension results do not apply. This example illustrates the additional geometric information used; it is not a claim that our inequality dominates all cardinality uncertainty principles.

Algorithms and stability estimates for STFT phase retrieval have been developed in [5,6]. This appendix establishes the earlier exact strong-identifiability boundary. The new joint recovery and physical-cost results are stated separately in Parts I–III. The relation to recent finite Fourier matrix results is discussed in Section A.8.

## A.2. Definitions and main results

All indices lie in $\mathbb Z_d=\{0,\ldots,d-1\}$, with arithmetic modulo $d$. We use the unitary Fourier transform

$$
(\mathcal Ff)_r=d^{-1/2}\sum_{j=0}^{d-1}f_j e^{2\pi i rj/d}.
\tag{A.1}
$$

Multiplication by a nonzero scalar and reversal of the frequency indices do not change zero-gap lengths. Thus the unnormalized transform and the negative-exponent convention give the same support statements. Write $\operatorname{supp}f=\{j:f_j\ne0\}$.

**Definition A.2.1 (two separating gaps).** For an integer $a\ge1$, a nonzero vector $f$ has two separating gaps of width $a$ if there are two disjoint cyclic blocks, each containing $a$ consecutive zero coordinates, such that each of the two intervening arcs contains a nonzero coordinate of $f$. Longer zero blocks are permitted. In particular, a vector supported at one point does not have two separating gaps under this definition.

**Theorem A.2.2 (sharp gap inequality).** Let $d\ge4$ and let $a,b$ be positive integers. There exists a nonzero $f\in\mathbb C^d$ such that $f$ has two separating gaps of width $a$ and $\mathcal Ff$ has two separating gaps of width $b$ if and only if

$$
2(a+b)\le d.
\tag{A.2}
$$

The constructed vector can be chosen real and even, with both $f_0$ and $(\mathcal Ff)_0$ nonzero. Neither support consists only of the origin.

The upper bound has a useful matrix form. Let $s,t\ge1$, $s+t+2a=d$, and set

$$
S=\{0,\ldots,s-1\}\cup\{s+a,\ldots,d-a-1\}.
\tag{A.3}
$$

For $b+1\le k\le d-b-1$, set

$$
R=\{k-b,\ldots,k-1\}\cup\{d-b,\ldots,d-1\}.
\tag{A.4}
$$

**Theorem A.2.3 (Fourier matrix form).** If $2(a+b)>d$, the Fourier submatrix with columns in $S$ and rows in $R$ has full column rank. Equivalently, a vector supported in $S$ whose Fourier transform vanishes on $R$ must be zero. No nonvanishing requirement at individual coordinates in $S$ is needed for this assertion.

For a support containing at least two points, list the numbers of zero coordinates between consecutive nonzero coordinates around the circle, and let $G_2(f)$ be the second largest number in that list. Thus two separating gaps of width $a$ exist exactly when $G_2(f)\ge a$. Whenever both supports have at least two points and both second gaps are positive, Theorem A.2.2 gives

$$
G_2(f)+G_2(\mathcal Ff)\le\lfloor d/2\rfloor.
\tag{A.5}
$$

We restrict (A.5) to positive second gaps. It is not a statement about a single large gap paired with a zero second gap.

## A.3. Reflection and zero counting

We first prove Theorem A.2.3. The normalization from arbitrary separating gaps to (A.3)-(A.4) is addressed at the end of this section.

### A.3.1 An antilinear reflection

Put $\zeta=e^{2\pi i/d}$, and use the unnormalized positive-exponent Fourier transform $Ff(r)=\sum_j f_j\zeta^{rj}$ within the proof. Define

$$
(Jf)_u=\overline{f_{s-1-u}},
\tag{A.6}
$$

with the subscript read modulo $d$. The map $J$ is an antilinear involution. The reflection $u\mapsto s-1-u$ reverses the first interval of $S$ and also reverses its second interval: if $u=s+a+v$, $0\le v\lt t$, then

$$
s-1-u\equiv d-a-1-v=s+a+(t-1-v)\pmod d.
$$

Changing variables in the Fourier sum gives

$$
F(Jf)(r)=\zeta^{r(s-1)}\overline{Ff(r)}.
\tag{A.7}
$$

Consequently $J$ preserves the complex kernel consisting of vectors supported in $S$ and with Fourier zeros on $R$. If this kernel contains a nonzero $f$, it contains a nonzero $J$-fixed vector: use $f+Jf$ when this is nonzero, and use $if$ otherwise. Indeed, in the latter case $Jf=-f$ and $J(if)=if$.

We may therefore assume $Jf=f$. Write

$$
P(z)=\sum_{j=0}^{d-1}f_jz^j=A(z)+z^{s+a}B(z),
\tag{A.8}
$$

where $\deg A\le s-1$ and $\deg B\le t-1$. The coefficients, including possible zero endpoint coefficients, satisfy

$$
A_v=\overline{A_{s-1-v}},\qquad
B_v=\overline{B_{t-1-v}}.
\tag{A.9}
$$

### A.3.2 Real trigonometric factors

For real $\theta$, define

$$
U(\theta)=e^{-i(s-1)\theta/2}A(e^{i\theta}),\qquad
V(\theta)=e^{-i(t-1)\theta/2}B(e^{i\theta}).
\tag{A.10}
$$

Reversing the coefficient sums in (A.9) shows that $U$ and $V$ are real-valued. They are real analytic, even when their frequencies are half-integers. Since $s+t+2a=d$, equation (A.8) becomes

$$
e^{-i(s-1)\theta/2}P(e^{i\theta})
=U(\theta)+e^{id\theta/2}V(\theta).
\tag{A.11}
$$

At the Fourier nodes $\theta_r=2\pi r/d$, $e^{id\theta_r/2}=(-1)^r$. For $r\in R$, the left side of (A.11) is zero. Therefore, with $H=UV$,

$$
U(\theta_r)=-(-1)^rV(\theta_r),\qquad
H(\theta_r)=-(-1)^rV(\theta_r)^2.
\tag{A.12}
$$

At adjacent nodes in either frequency block, two nonzero values of $H$ have opposite signs. If a node value is zero, both factors vanish there. Provided neither factor is identically zero, this is a zero of multiplicity at least two for $H$.

### A.3.3 A counting lemma with zero nodes

**Lemma A.3.1.** Let $H$ be a nonzero real analytic function on an interval containing $x_1\lt \cdots\lt x_L$. Suppose that whenever both $H(x_i)$ and $H(x_{i+1})$ are nonzero, they have opposite signs. Suppose also that every zero node has multiplicity at least two. Then $H$ has at least $L-1$ zeros on $[x_1,x_L]$, counted with multiplicity.

**Proof.** Let $Z$ be the number of zero nodes and let $E$ be the number of adjacent pairs with two nonzero node values. Each such pair gives a zero in its open interval by the intermediate value theorem. These $E$ intervals are disjoint and contain no nodes. The zero nodes contribute at least $2Z$. At most $2Z$ of the $L-1$ adjacent pairs touch a zero node, so $E\ge L-1-2Z$. The total multiplicity is at least $E+2Z\ge L-1$. Endpoint zeros are counted with their analytic multiplicities; a sign change outside the interval is not assumed. $\square$

Apply Lemma A.3.1 to each block of $b$ nodes in (A.4). Their closed angle intervals are disjoint subsets of $[0,2\pi)$. Thus $H$ has at least $2b-2$ zeros there, counted with multiplicity.

If $A$ and $B$ are both nonzero, then

$$
H(\theta)=e^{-i(s+t-2)\theta/2}A(e^{i\theta})B(e^{i\theta}).
\tag{A.13}
$$

The nonzero polynomial $AB$ has degree at most $s+t-2=d-2a-2$. The exponential factor never vanishes. The map $\theta\mapsto e^{i\theta}$ is one-to-one on the half-open circle and has nonzero local derivative, so it preserves root multiplicities. Hence

$$
2b-2\le d-2a-2,
$$

contrary to $2(a+b)>d$.

If $A=0$ and $B\ne0$, all $2b$ distinct roots $\zeta^r$, $r\in R$, are zeros of $B$. But $\deg B\le t-1\lt d-2a\lt 2b$, again impossible. The case $B=0$, $A\ne0$ is identical. Both factors zero would mean $f=0$. This proves Theorem A.2.3.

### A.3.4 Arbitrary cyclic positions

Given two separating time gaps, choose an $a$-point block inside each and translate the signal so that one chosen block is $\{d-a,\ldots,d-1\}$. The other then has the form $\{s,\ldots,s+a-1\}$, with $s,t\ge1$, giving (A.3). Translation multiplies Fourier coordinates by nonzero phases and preserves their zero positions.

A modulation of the signal independently shifts its Fourier coordinates and preserves its time support. Place one frequency block at $\{d-b,\ldots,d-1\}$; the other then has the form in (A.4). Both intermediate arcs remain nonempty. These operations justify simultaneous normalization even when an original gap crosses the index boundary. Theorem A.2.3 now proves the exclusion direction of Theorem A.2.2.

## A.4. Attainment in every dimension

### A.4.1 A dimension argument with nonzero origins

Assume $a,b\ge1$ and $2(a+b)\le d$. Put

$$
n=\lfloor d/2\rfloor,\qquad A=a,\qquad B=n-a\ge b.
\tag{A.14}
$$

Both $A$ and $B$ belong to $\{1,\ldots,n-1\}$. Consider the real vector space

$$
E=\{f\in\mathbb R^d:f_j=f_{-j},\quad
\operatorname{supp}f\subseteq\{0\}\cup\{A+1,\ldots,d-A-1\}\}.
\tag{A.15}
$$

Its dimension is $B+1$. If $d=2n$, the central block has $2B-1$ entries, consisting of one fixed midpoint and $B-1$ reflection pairs. If $d=2n+1$, it has $2B$ entries in $B$ pairs. Add the free coordinate at the origin in both cases.

For a real even vector, $Ff$ is real and even. The $B$ real equations

$$
Ff(r)=0,\qquad 1\le r\le B,
\tag{A.16}
$$

therefore have a nonzero solution in $E$, also giving zeros at $-1,\ldots,-B$.

If this solution had $f_0=0$, it would be supported in one interval of length $d-2A-1$. Removing the initial monomial would leave a nonzero polynomial of degree at most $2B-2$ for even $d$, or $2B-1$ for odd $d$. Equation (A.16) gives $2B$ distinct roots of unity, which is impossible. Thus $f_0\ne0$.

If $Ff(0)=0$, then $Ff$ is supported in $\{B+1,\ldots,d-B-1\}$. Apply the same polynomial argument to the inverse Fourier transform and exchange $A,B$. It has $2A$ prescribed zeros but degree at most $2A-2$ or $2A-1$, another contradiction. Thus $Ff(0)\ne0$.

The time support cannot be just the origin, because the Fourier transform of a nonzero point mass has no zeros. The frequency support cannot be just the origin, because its inverse transform would be a nonzero constant. Both domains therefore have a nonzero origin separated on each side from a nonempty central support by gaps of widths $A,B$. These are at least $a,b$, completing Theorem A.2.2.

The solution space of (A.16) in $E$ is exactly one-dimensional. Otherwise a nonzero linear combination would have $f_0=0$, which has just been excluded. In particular, the auxiliary construction normalized by $f_0=1$ is unique. This uniqueness is for the selected even subspace and centered gaps, not for all extremizing signals.

### A.4.2 Explicit interpolation using the original widths

The following formulas give a second construction without increasing $b$ to $B$.

If $d=2n$, set $x_r=\cos(2\pi r/d)$, $1\le r\le b$. Let $P$ be the unique real polynomial of degree at most $b-1$ with

$$
P(x_r)=(-1)^{r+1}.
\tag{A.17}
$$

Expand $P(\cos\theta)=c_0+2\sum_{t=1}^{b-1}c_t\cos(t\theta)$. Set $f_0=1$, $f_n=c_0$, $f_{n-t}=f_{n+t}=c_t$, and all other coordinates to zero. Its central support lies in $[n-b+1,n+b-1]\subseteq[a+1,d-a-1]$, and

$$
Ff(r)=1+(-1)^rP(\cos(2\pi r/d)).
\tag{A.18}
$$

This vanishes at the required positive and negative frequencies. For the Lagrange basis polynomials $L_r$ at the decreasing nodes $x_1>\cdots>x_b$, all numerators in $L_r(1)$ are positive and exactly $r-1$ denominator factors are negative. Hence

$$
P(1)=\sum_{r=1}^b|L_r(1)|\ge1,
\tag{A.19}
$$

and $Ff(0)\ge2$.

If $d=2n+1$, let $Q$ have degree at most $b-1$ and satisfy

$$
Q(x_r)=\frac{(-1)^{r+1}}{\cos(\pi r/d)}.
\tag{A.20}
$$

The denominators are positive. Expand

$$
\cos(\theta/2)Q(\cos\theta)
=2\sum_{t=0}^{b-1}c_t\cos((t+1/2)\theta).
\tag{A.21}
$$

Such an expansion exists because the quotients $\cos((t+1/2)\theta)/\cos(\theta/2)$ are polynomials in $\cos\theta$ with respective degrees $t$ and nonzero leading coefficients; the identity extends across the zeros of the denominator. Set $f_0=1$ and $f_{n-t}=f_{n+1+t}=c_t$. The central support is contained in $[n-b+1,n+b]\subseteq[a+1,d-a-1]$. At the Fourier nodes,

$$
Ff(r)=1+(-1)^r\cos(\pi r/d)Q(\cos(2\pi r/d)).
\tag{A.22}
$$

The prescribed positive frequencies vanish, and evenness gives the negative frequencies. The Lagrange sign argument yields

$$
Q(1)=\sum_{r=1}^b\frac{|L_r(1)|}{\cos(\pi r/d)}>1,
\tag{A.23}
$$

so $Ff(0)>2$. In both parities the central time part is nonempty because the interpolant is nonzero; the central frequency part is nonempty by the point-mass argument used above.

## A.5. Exact strong STFT recovery boundary

For a window $g\in\mathbb C^d$, define

$$
V_gf(k,l)=\sum_{j=0}^{d-1} f_j\overline{g_{j-k}}e^{-2\pi i jl/d},
\qquad B_a=\{-a,\ldots,a\}\subseteq\mathbb Z_d.
\tag{A.24}
$$

A signal is phase retrievable with respect to $g$ if equality of its STFT magnitudes with those of another signal implies multiplication by a single scalar of modulus one. The zero signal is phase retrievable whenever the window is nonzero. A pair of windows has the **strong recovery property** if every signal is phase retrievable with respect to at least one of the two individual windows. This is stronger than injectivity of the map combining both sets of magnitudes.

### A.5.1 The established connectivity criterion

For completeness, we give the finite argument behind the criterion from [2]. Put $C_k(f)_j=f_j\overline{f_{j-k}}$. Expanding the squared magnitude and summing the roots of unity gives the exact identity

$$
\frac1d\sum_{x,l\in\mathbb Z_d}|V_gf(x,l)|^2
e^{2\pi i kl/d}e^{-2\pi i xr/d}
=V_ff(k,r)\overline{V_gg(k,r)}.
\tag{A.24a}
$$

Indeed, the sum in $l$ selects $j-h=k$ in the expanded product. The remaining sum is $\sum_x\sum_j C_k(f)_j\overline{C_k(g)_{j-x}}e^{-2\pi i xr/d}$, which factors after the substitution $u=j-x$. The transform on the left is invertible. Also, $V_ff(k,\cdot)$ is the unnormalized negative-exponent Fourier transform of $C_k(f)$; in the convention (A.1), the exact relation is $V_ff(k,r)=\sqrt d\,(\mathcal F C_k(f))_{-r}$. Thus, if

$$
\operatorname{supp}(V_gg)=B_a\times\mathbb Z_d,
\tag{A.25}
$$

equality of STFT magnitudes is equivalent to equality of all products $f_j\overline{f_{j-k}}$ for $k\in B_a$.

The case $k=0$ fixes all coordinate magnitudes and their support. On this support, draw an edge between two vertices of cyclic distance at most $a$. The remaining products force the relative phase to be constant along every edge, and therefore on every connected component. Conversely, independent phase choices on distinct components preserve all observed products. Hence a nonzero signal is phase retrievable exactly when this graph is connected.

For $1\le a\lt \lfloor d/2\rfloor$, the graph is disconnected exactly when the support has two separating gaps of width $a$. To see this, order the support cyclically. A consecutive spacing of at most $a$ gives an edge; such edges connect the whole support if at most one spacing exceeds $a$. If two spacings exceed $a$, they contain $a$ zero coordinates each. Any path from one intervening arc to the other must cross one of these separations, so no edge of cyclic length at most $a$ can connect the arcs. This proves both directions, including supports of one or two points.

### A.5.2 The full boundary

**Theorem A.5.1.** Let $d\ge4$ and

$$
1\le a,b\le\lfloor(d-2)/2\rfloor.
$$

Suppose windows $g,h$ satisfy

$$
\operatorname{supp}(V_gg)=B_a\times\mathbb Z_d,
\qquad
\operatorname{supp}(V_hh)=B_b\times\mathbb Z_d.
\tag{A.26}
$$

Then $(g,\mathcal Fh)$ has the strong recovery property if and only if $2(a+b)>d$.

**Proof.** Under the conventions (A.1) and (A.24), direct expansion of the Fourier sums gives

$$
V_{\mathcal Fh}(\mathcal Fq)(k,l)
=e^{-2\pi i kl/d}V_hq(l,-k).
\tag{A.26a}
$$

Taking $q=\mathcal F^{-1}f$, this identity implies that recovery of $f$ from the window $\mathcal Fh$ is equivalent to recovery of $\mathcal F^{-1}f$ from $h$. The vector $\mathcal F^{-1}f$ is the index reversal of $\mathcal Ff$, so it has the same cyclic gap lengths. By Section A.5.1, simultaneous failure for the two individual windows is exactly the existence of a nonzero $f$ with the two separating gaps in both domains. Theorem A.2.2 provides the necessary and sufficient condition for that failure. $\square$

These strip hypotheses are nonempty. For each unsaturated width $a$, take $g_j=2^j$ for $0\le j\le a$ and $g_j=0$ otherwise, as in [1]. A shift $k$ with $|k|\le a$ has a nonempty overlap, and the nonzero terms in its ambiguity sum have successive absolute values in ratio $4$. The largest term exceeds the sum of all preceding terms, so no frequency cancellation is possible. Outside $B_a$ there is no overlap. Thus (A.25) holds. This construction is recalled for feasibility, not claimed as a new window design.

**Corollary A.5.2.** Under the same nonsaturated exact-strip assumption with $g=h$ and width $m\ge1$, the pair $(g,\mathcal Fg)$ has the strong recovery property exactly when

$$
m>\lfloor d/4\rfloor.
\tag{A.27}
$$

If a strip radius reaches $\lfloor d/2\rfloor$, it is already the full cyclic set, so that window alone does phase retrieval. These saturated cases are decided directly. Zero widths are outside the stated theorem and are not obtained by substituting zero in (A.2).

If the ambiguity supports merely **contain** the strips in (A.26), the same strict inequality is sufficient: extra measurements preserve injectivity. Necessity then need not hold, because the extra samples may connect additional phases.

## A.6. A sufficient condition for ambiguity sampling

Define the rectangular cross

$$
\Omega_{a,b}=(B_a\times\mathbb Z_d)\cup(\mathbb Z_d\times B_b).
\tag{A.28}
$$

**Corollary A.6.1.** For positive nonsaturated widths satisfying $2(a+b)>d$, the samples $V_ff|_{\Omega_{a,b}}$ determine every $f\in\mathbb C^d$ up to global phase.

**Proof.** The vertical strip determines the local products $C_k(f)$ for $k\in B_a$. Fourier duality makes the horizontal strip equivalent to the corresponding local products of $\mathcal Ff$ for displacements in $B_b$. At least one of the two support graphs is connected by Theorem A.2.2. Coordinate magnitudes and edge products in that graph determine the associated vector up to a global phase, by Section A.5.1. Applying the inverse Fourier transform if necessary proves the assertion. $\square$

In particular, any window with ambiguity support containing this cross performs phase retrieval. The cardinality of the cross is

$$
d^2-(d-2a-1)(d-2b-1).
\tag{A.29}
$$

For $a=b=\lfloor d/4\rfloor+1$ in dimensions where these widths are nonsaturated, the complementary square has asymptotic size $d^2/4$. This is a guarantee for the specified geometry. It is not a guarantee for arbitrary sets of that many missing samples, not an assertion that a single window realizes every prescribed support, and not a necessary sampling threshold. A lower-bound signal in Theorem A.5.1 can have different competitors for the two individual windows; it need not have one competitor producing the same combined data.

## A.7. Boundary examples and reproducible checks

The following examples use the unnormalized transform $F$ from Section A.3. All unlisted coordinates are zero.

* For $d=4$, $a=b=1$, take $f=(1,0,1,0)$ and $Ff=(2,0,2,0)$.
* For $d=6$, $(a,b)=(1,2)$, take $f=(1,0,1,0,1,0)$ and $Ff=(3,0,0,3,0,0)$.
* For $d=8$, $a=b=2$, take

$$
f=(1,0,0,\sqrt2,-1,\sqrt2,0,0),
\qquad Ff=(2\sqrt2,0,0,4,-2\sqrt2,4,0,0).
\tag{A.30}
$$

In each case the origin is a separate component in both relevant support graphs. In particular, at dimensions divisible by four, the equality case $m=d/4$ fails. This is the integer boundary that a direct replacement of the general bound by the prime expression would miss.

The companion program `stft_lower_certificate.py` constructs the unique normalized even vector in Section A.4.1 over the cyclotomic field $\mathbb Q[z]/\Phi_d(z)$. It checks Fourier zeros, nonzero origins, both support graphs, real evenness, and inverse transformation. The program `stft_upper_modular.py` implements the exclusion-side check described below. Reproduction instructions and exact output certificates accompany these programs. Finite examples support reproducibility of the construction; the all-dimension claims follow from Sections A.3 and A.4, not from a finite search.

For the exclusion side, a finite-field certificate can verify a specified Fourier submatrix has full column rank. Choose a prime $p\equiv1\pmod d$ and an element $\omega$ of exact order $d$ in $\mathbb F_p$. A nonzero minor after $\zeta\mapsto\omega$ proves the corresponding algebraic minor is nonzero in characteristic zero. A rank drop modulo one prime, by contrast, does not establish a complex rank drop. This provides a separate way to check ill-conditioned finite examples without assigning mathematical meaning to a floating-point singular-value cutoff.

## A.8. Scope, related results, and remaining questions

Theorem A.2.2 concerns two separating zero gaps in each domain of a finite cyclic Fourier transform. Theorem A.2.3 concerns a specific family of two-interval submatrices with two equally long removed time blocks and two equally long selected frequency blocks. It is not a full-spark theorem for arbitrary Fourier submatrices.

The classical support principles [3,4,7] and the STFT support framework [1,2] are the principal mathematical comparisons. The recent four-interval Riesz basis construction [8] uses finite Fourier minors to select compatible spectra; its choice of spectra and simultaneous basis requirements differ from the fixed two-gap exclusion problem here. Delvaux and Van Barel [9] study rank-deficient Fourier submatrices and support-cardinality tradeoffs, including prime-power cases. The inspected statements do not provide the all-dimension cyclic gap threshold in (A.2). This is a comparison within the material inspected, not a certification of exhaustive priority.

Alternating signs and oscillation counts are classical proof mechanisms. In particular, Eremenko and Novikov [10] discuss spectral gaps, modulation, and sign changes in a continuous Fourier setting. We do not claim a new general oscillation principle. Here the reflection preserves a finite Fourier kernel, and the product of two real factors turns zero sampling nodes into zeros of multiplicity at least two. That specific reduction gives the sharp finite two-gap inequality.

The strong recovery problem and the combined recovery problem remain distinct. The appendix alone gives no sharp joint necessity statement for the cross in (A.28). Part I gives the stronger product guarantee and the complete critical classification; other subcritical dimensions remain unclassified. No theorem in this appendix concerns all of $L^2(\mathbb R)$, continuous compactly supported windows, noisy data, or uniform conditioning as $d$ grows. Appendix B gives quantitative estimates for the matrices in Theorem A.2.3 and the ideal joint map. Parts I–II establish the new product guarantee and exact critical recovery mechanism. A necessary and sufficient classification for every individual subcritical triple remains open.

## Appendix A references

1. D. Bartusel. *Uncertainty Principles as a Tool for STFT Phase Retrieval*. arXiv:2605.31507v1, 29 May 2026. [Fixed version](https://arxiv.org/html/2605.31507v1). Relevant locations: Theorems 2.4 and 2.6, Remark 2.7(2), Corollary 2.8, and Section 3.
2. D. Bartusel. *Injectivity Conditions for STFT Phase Retrieval on $\mathbb Z$, $\mathbb Z_d$ and $\mathbb R^d$*. Journal of Fourier Analysis and Applications 29, 53 (2023). [DOI: 10.1007/s00041-023-10026-2](https://doi.org/10.1007/s00041-023-10026-2). Relevant location: Theorem 2.2.3.
3. D. L. Donoho and P. B. Stark. *Uncertainty Principles and Signal Recovery*. SIAM Journal on Applied Mathematics 49(3), 906-931 (1989). [DOI: 10.1137/0149053](https://doi.org/10.1137/0149053).
4. T. Tao. *An Uncertainty Principle for Cyclic Groups of Prime Order*. Mathematical Research Letters 12(1), 121-127 (2005). [DOI: 10.4310/MRL.2005.v12.n1.a11](https://doi.org/10.4310/MRL.2005.v12.n1.a11). [Author version](https://arxiv.org/abs/math/0308286).
5. T. Bendory, Y. C. Eldar, and N. Boumal. *Non-Convex Phase Retrieval from STFT Measurements*. IEEE Transactions on Information Theory 64(1), 467-484 (2018). [DOI: 10.1109/TIT.2017.2745623](https://doi.org/10.1109/TIT.2017.2745623). [Author version, v3](https://arxiv.org/html/1607.08218v3).
6. R. Alaifari and M. Wellershoff. *Stability Estimates for Phase Retrieval from Discrete Gabor Measurements*. Journal of Fourier Analysis and Applications 27, 6 (2021). [DOI: 10.1007/s00041-020-09802-1](https://doi.org/10.1007/s00041-020-09802-1). [Author version](https://arxiv.org/abs/1901.05296).
7. R. Meshulam. *An Uncertainty Inequality for Finite Abelian Groups*. European Journal of Combinatorics 27(1), 63-67 (2006). [DOI: 10.1016/j.ejc.2004.07.009](https://doi.org/10.1016/j.ejc.2004.07.009). [Author version](https://arxiv.org/abs/math/0312407).
8. D. G. Lee. *Hierarchical Exponential Riesz Bases for Four-Interval Partitions*. Preprints.org 202609.2630, version 3, 20 October 2026. [Fixed version](https://www.preprints.org/manuscript/202609.2630/v3). Relevant locations: Section 4 and Proposition 3. This is a preprint.
9. S. Delvaux and M. Van Barel. *Rank-deficient Submatrices of Fourier Matrices*. Linear Algebra and its Applications 429(7), 1587-1605 (2008). [DOI: 10.1016/j.laa.2008.04.043](https://doi.org/10.1016/j.laa.2008.04.043). [Author report record, TW470](https://www.cs.kuleuven.be/publicaties/rapporten/tw/TW470.abs.html). Relevant location: Theorem 10 of the author report.
10. A. Eremenko and D. Novikov. *Oscillation of Fourier Integrals with a Spectral Gap*. Journal de Mathématiques Pures et Appliquées 83(3), 313-365 (2004). [DOI: 10.1016/S0021-7824(03)00064-3](https://doi.org/10.1016/S0021-7824(03)00064-3). [Author version](https://arxiv.org/abs/math/0301060). Relevant locations: Sections 1-2.

# Appendix B. Positive quadrature and ideal conditioning

## A positive sampling identity for two Fourier intervals

All indices are circular modulo \(d\), with \(F\) the unitary positive-exponent Fourier transform. Write \(P_a X\) for the matrix entries at circular distance at most \(a\), with zero elsewhere. The observation of a vector is the two bands of its phase-product matrix \(ff^*\) and of \(Fff^*F^*\). Write \(c_{d,a,b}\) for the infimum of the Euclidean norm of the observed pair divided by \(\|X\|_F\) over nonzero \(X=ff^*-gg^*\). We work with these ideal phase products. Lifting particular physical intensity measurements to this experiment may introduce additional window-dependent conditioning.

**Theorem B1.** If \(2(a+b)>d\) and \(a,b\ge1\), then
\[
c_{d,a,b}\ge 2^{-3d}/(8192d^4).
\]
For any fixed \(0\lt \delta\lt 1/4\), if also \(a,b\le(1/2-\delta)d\), then \(c_{d,a,b}\le C_\delta \sqrt d\, e^{-c_\delta d}\) for sufficiently large \(d\). Thus the logarithm of the inverse restricted singular value has order \(d\) throughout this macroscopic part of the injective region, in prime and composite dimensions alike. The constants in the two exponential bounds need not agree.

We prove a more general sampling criterion. Put \(s,t\ge1\), \(s+t+2a=d\), \(n=s+t\), and take columns in the two intervals \(S=\{0,\dots,s-1\}\cup\{s+a,\dots,s+a+t-1\}\). For any fixed increasing list \(R\) of frequency indices in \(\{0,\dots,d-1\}\) and \(z_r=e^{2\pi i r/d}\), write \(U_r=e^{-i(s-1)\pi r/d}A(z_r)\) and \(V_r=e^{-i(t-1)\pi r/d}B(z_r)\) where the coefficient vectors of \(A,B\) are the two blocks. The Fourier sum, up to a unit phase and its normalization \(d^{-1/2}\), is \(U_r+(-1)^rV_r\).

**Theorem B2.** There exist nonnegative weights supported on \(R\), of positive total mass, satisfying
\[
\sum_{r\in R}w_r|U_r+(-1)^rV_r|^2
=\sum_{r\in R}w_r(|U_r|^2+|V_r|^2)
\tag{B1}
\]
for all complex \(A,B\) of degrees below \(s,t\), respectively, if and only if the parity sequence of \(R\) contains an alternating subsequence of length \(n\). On any such subsequence of length exactly \(n\) one may take positive barycentric weights; the normalized Fourier restriction then has least singular value at least \(d^{-1}2^{-3d/2}\).

*Proof.* Products \(U_r\overline{V_r}\) span the evaluations of all exponentials with frequencies \(-(n-2)/2,\dots,(n-2)/2\) in steps of one: use individual monomials, and vary their complex multipliers. Therefore cancellation of every cross term is equivalent to annihilation of that centered trigonometric space by the signed weights \((-1)^r w_r\). For increasing nodes \(\theta_j=2\pi r_j/d\), \(j=1,\dots,n\), choose \(w_j=|\prod_{k\ne j}(z_j-z_k)|^{-1}\), where \(z_j=e^{i\theta_j}\). The phase of \(\prod_{k\ne j}(z_j-z_k)\) is a common unimodular constant times \((-1)^{n-j} e^{i(n-2)\theta_j/2}\), by \(e^{ix}-e^{iy}=2i e^{i(x+y)/2}\sin((x-y)/2)\). The leading coefficient in interpolation gives \(\sum_j z_j^\ell/\prod_{k\ne j}(z_j-z_k)=0\) for \(0\le\ell\le n-2\). Alternating parity now gives (B1).

Conversely, suppose the full parity sequence has \(k\le n-2\) changes. Place one angle strictly in each of the \(k\) intervening open gaps where the sign changes. Take the product of the \(k\) half-angle sine factors vanishing there, and add \(n-2-k\) further factors with their common zero outside the closed arc from the first node to the last, within a period. The resulting product is a real trigonometric polynomial of the required centered frequencies, and its signs at all sample nodes coincide with \((-1)^r\) after one overall sign choice. This includes the empty product. The signed weighted sum is strictly positive for any nonzero choice of nonnegative weights, contradicting the annihilation. The empty sampling set admits neither a subsequence nor nonzero weights.

For the quantitative assertion, on \(k\) distinct \(d\)-th roots each Lagrange denominator is at least \(d/2^{d-k}\). Indeed the product over all other \(d-1\) roots has modulus \(d\) and each missing factor is at most two. The coefficient \(\ell^1\)-norm of each numerator is at most \(2^{k-1}\). Hence, interpolating \(A\) on any \(s\) selected roots and \(B\) on any \(t\) roots, Cauchy–Schwarz gives
\[
\|{\rm coeff}(A)\|_2^2+\|{\rm coeff}(B)\|_2^2
\le n\, 2^{2d-2}d^{-2}\sum_{j=1}^n(|U_j|^2+|V_j|^2).
\]
The ratio of largest to smallest positive barycentric weight is at most \(2^{d-1}/d\) by the same product identity. Substituting (B1) and dividing the Fourier sums by \(\sqrt d\) proves the asserted conservative singular-value bound. \(\square\)

For two disjoint frequency runs of \(b\) nodes each, use a circular shift to arrange that neither run wraps around the chosen index interval. This shift is a unitary modulation of the unknown. The two runs contain an alternating subsequence of size at least \(2b-1\): at most one of the two adjacent ends at the join needs to be dropped. With \(2(a+b)>d\) this supplies at least \(n\) nodes. The two time gaps can likewise be translated to the two intervals of Theorem B2, including arbitrary positive lengths of the intervening arcs. Whenever both pairs of gaps are feasible we can therefore use \(k=d^{-1}2^{-3d/2}\) as the uniform lower singular value in the following argument; the same numerical choice is harmless when no such pairs exist.

## From interpolation to phase recovery

For a unit vector \(u\), let \(S(u)\) be its coordinates of magnitude at least \(\tau=k/(16\sqrt d)\). Join vertices in \(S(u)\) whose circular distance is at most \(a\). Form the analogous graph on \(S(Fu)\) with range \(b\). Both vertex sets are nonempty. At least one graph is connected. Indeed, if either graph is disconnected, at least two successive vertex gaps around the circle leave blocks of \(a\) discarded coordinates, or \(b\) for the other graph. A single gap would leave all vertices joined along the rest of the circle. If both graphs were disconnected, select \(U,V\) consisting of two blocks in each domain. Then
\[
\|u_U\|_2\leq\sqrt d\,\tau,\qquad
\|(Fu)_V\|_2\leq\sqrt d\,\tau,\qquad
k\|u_{U^c}\|_2\leq 2\sqrt d\,\tau .
\]
The first bound implies \(\|u_{U^c}\|_2\geq \sqrt{1-k^2/256}\), whereas the last bound implies it is at most \(1/8\). This is a contradiction. When there are no such pairs of blocks, simultaneous disconnectedness is excluded directly.

For a nonzero lifted difference \(X\), exchange its sign if necessary and scale by its operator norm. It has the form \(X'=uu^*-vv^*\) with \(u\perp v\), \(\|u\|_2=1\), \(\|v\|_2\leq1\), allowing \(v=0\). The rank and inertia follow by restricting the quadratic form to the orthogonal complement of each original vector. Work in the domain with connected graph. In that domain suppose the largest observed entry difference is at most \(\epsilon\leq\tau^2/(16d)\). Each \(|v_j|\) on the graph is positive since \(|\,|u_j|^2-|v_j|^2\,|\leq\epsilon\) and \(|u_j|\geq\tau\). Up to a common phase, the phase mismatches between \(u_j,v_j\) have modulus at most \(2d\epsilon/\tau^2\) from the phase mismatch at any chosen root. This follows by adding at most \(d-1\) successive edge bounds. On each edge, the distance of two unit phase products is at most \(2\epsilon/(|u_j||u_k|)\), using \(|z/|z|-w/|w||\leq2|z-w|/|w|\). Each amplitude differs by at most \(\epsilon/\tau\). The error on the connected set is at most \(\sqrt d\,\epsilon/\tau+2d\epsilon/\tau^2\) in Euclidean norm, since the norm of \(v\) is at most one. Off the set it is at most \((1+\sqrt2)\sqrt d\,\tau\), using the diagonal errors. These sum to less than one at the chosen \(\tau,\epsilon\). For orthogonal \(u,v\) the distance after every phase change is at least one, a contradiction. Thus the observation norm of \(X'\) exceeds \(\tau^2/(16d)\). Since \(\|X'\|_F\leq\sqrt2\), rescaling gives the lower bound of Theorem B1.

## Exponential instability within the injective range

Fix \(0\lt \delta\lt 1/4\). There exist \(C_\delta,c_\delta>0\) such that, for every sufficiently large dimension, whenever \(a,b\leq(1/2-\delta)d\),
\[
c_{d,a,b}\ \leq\ C_\delta\sqrt d\, e^{-c_\delta d}.
\tag{B2}
\]
This includes integer widths \(a,b\) a fixed positive fraction above \(d/4\) whose crossed-band observations are injective by Theorem B1.

Set \(w_j=\sum_{\ell\in\mathbb Z}\exp(-\pi(j+\ell d)^2/d)\) for \(j\in\mathbb Z_d\), and let \(u=w/\|w\|_2\). Poisson summation for the real Gaussian gives \(Fw=w\). In detail the Fourier sum over \(j\bmod d\) and \(\ell\) becomes the Fourier series of integer samples of \(e^{-\pi x^2/d}\) at frequency \(k/d\). The latter equals \(\sqrt d\sum_{\ell}e^{-\pi(k+\ell d)^2/d}\), canceling the unitary normalization. On the complement of the radius \(R=\lfloor\delta d/4\rfloor\) arc, \(\|u\|_2\) restricted there is at most \(\eta=C_\delta\sqrt d\, e^{-c_\delta d}\). For sufficiently large \(d\), the squared distance of every such \(j\) from any multiple of \(d\) is at least \(\delta^2d^2/64\). Summing the Gaussian tails over the more distant images only changes the constant, and \(\|w\|_2\geq w_0\geq1\).

Put \(s=t=\lfloor d/2\rfloor\) and \(v=M_tT_su\), a translate and modulation using the Fourier sign convention appropriate for shifting the other-domain center to \(t\). Both \(u\) and \(v\) are concentrated on their respective center arcs in both domains with tail norm at most \(\eta\). The arcs in each domain are separated by more than \((1/2-\delta)d\) for all sufficiently large \(d\), since \(\lfloor d/2\rfloor-2R\geq(1/2-\delta/2)d-1\). Let \(u_0,v_0\) be the two arc truncations in a given domain. Every entry of \(u_0v_0^*+v_0u_0^*\) vanishes within the band there. Each product difference has Frobenius norm at most \(2\eta\) by adding the two one-factor truncation errors. This gives an observation norm of at most \(4\sqrt2\,\eta\) for \(X=uv^*+vu^*\). The time-domain arcs are disjoint, so \(|\langle u,v\rangle|\leq2\eta\) by the same truncation comparison. Therefore
\[
\|X\|_F^2=2+2\operatorname{Re}\langle u,v\rangle^2\geq2-8\eta^2 .
\]
The matrix \(X\) is a lifted difference, obtained from the vectors \((u+v)/\sqrt2\) and \((u-v)/\sqrt2\). This proves (B2).

## Exact ambiguity at divisible dimensions

Write \(d=D_1D_2\) with \(D_i\geq2\). If \(a\lt \lfloor D_1/2\rfloor\) and \(b\lt \lfloor D_2/2\rfloor\), the crossed bands are noninjective. Let \(u\) be the normalized comb on the multiples of \(D_1\), whose Fourier transform is a normalized comb on the multiples of \(D_2\). Translate \(u\) by \(\lfloor D_1/2\rfloor\) and modulate by \(\lfloor D_2/2\rfloor\) to obtain \(v\). The supports are in separate cosets, with minimum distances \(\lfloor D_1/2\rfloor\) and \(\lfloor D_2/2\rfloor\) in the two domains. Thus \(\mathcal A_{a,b}(uv^*+vu^*)=0\) for a nonzero lifted difference. This earlier comb obstruction does not characterize all noninjective widths; Theorem J4 supplies the sharper critical construction and classification.


## Prior work and scope

Bartusel poses a two-window strong recovery problem and uses connectivity of signal supports. The argument here conditions the combined ideal data through a weighted orthogonality identity for two column intervals. Barnett derives exponential lower bounds on condition numbers for contiguous rectangular Fourier blocks. Shah and Urschel determine the exact square contiguous rate and the optimum exponential upper rate for contiguous-column Vandermonde submatrices. Applying contiguous-column control separately to the two intervals leaves possible cancellation between their complex responses. Equation (B1) removes that term by a positive measure, and characterizes exactly when this diagonal cancellation is possible. The bound on each polynomial after separation can use elementary interpolation. Alaifari and Yang study window-dependent multiwindow stability; the ideal observation studied here incurs additional factors when realized by specific windows. Separated packets are a known source of instability. The lower estimate on the full observation is essential to the matching exponential order. The exact exponential constant remains open. Part I supplies a stronger product-width sufficient region and a complete classification at its equality dimensions, while other subcritical dimensions remain unclassified.

- D. Bartusel, *Uncertainty Principles as a Tool for STFT Phase Retrieval*, Remark 2.7. [Source](https://arxiv.org/abs/2605.31507)
- A. H. Barnett, *How Exponentially Ill-Conditioned Are Contiguous Submatrices of the Fourier Matrix?*, SIAM Review 64 (2022). [Source](https://doi.org/10.1137/20M1336837)
- R. Shah and J. Urschel, *On the exponential rate of the condition number of Fourier submatrices and Vandermonde matrices*, 2026, v3. [Source](https://arxiv.org/abs/2604.15135v3)
- R. Alaifari and Y. Yang, *Multiwindow Approaches for Direct and Stable STFT Phase Retrieval*. [Source](https://doi.org/10.1137/24M1701332)


## Reproducibility and exact limits of the conclusions

The principal new injectivity and classification statements are proved by finite algebra, support-gap packing and Vandermonde uniqueness. They do not rely on numerical singular-value thresholds. The companion `code/check_joint_boundary.py` exhausts 85,866 zero/three-phase arrays in dimensions 2 through 8 and checks 612 packing equalities. For 30 critical parameter pairs it verifies 180 zero remainders over integer cyclotomic polynomials and 105 repair-angle nonvanishing conditions. Its separate floating-matrix diagnostic checks 150 critical lines and the repair formula; those numerical residuals are not exact certificates.

The independent implementation `research/verify_decoder.py` checks 1,560 small-dimension decoder instances, using 979 nonempty sparse interpolations. Its largest system has order six and its maximum Gram error is below $7\cdot10^{-14}$. These are floating diagnostics of the formulas and indexing, not a universal complexity or stability proof. The physical-window script checks 131,328 variance-profile pairs, eleven raw-intensity/ambiguity energy identities, and eighteen finite window families; its diagnostics do not prove the high-probability theorem.

The conclusions have four distinct limitations. First, the product guarantee does not classify every subcritical dimension. Second, the explicit repair margin is restricted to the previously exact critical null directions. Third, neither the exact decoder nor the compressed acquisition count provides a uniform numerical stability guarantee. Fourth, the adaptive statistical lower bound uses the stated Gaussian intensity-noise experiment; matching exponential order is established only where Appendix B supplies its global ideal lower bound. In particular, no matching global stability rate is asserted throughout the new square-root-width injective region.

The mathematical results extend the preserved two-gap and ideal-conditioning statements. Established Gabor identities, polarization, sparse Fourier uniqueness, separated Gaussian packets, and the two-point statistical method are attributed to their sources. The novelty comparison is limited to the sources actually inspected, with inaccessible recent versions disclosed in the accompanying source record.
