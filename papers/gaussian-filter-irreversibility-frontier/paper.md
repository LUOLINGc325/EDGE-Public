---
title: "Calibration and computational limits of Gaussian source irreversibility"
subtitle: "Exact minimum-phase response frontiers and sparse near-white spectral hardness"
date: "29 November 2026"
lang: en
---

# Abstract

An observed time arrow can originate in a source or in unequal channel responses. We characterize what remains identifiable when the observed spectrum is fixed exactly and the unknown responses are real causal finite filters. Requiring each filter to have a stable causal inverse does not, by itself, improve the least compatible Gaussian reversal rate: in every dimension the infimum remains an integral of pointwise diagonal-phase minima. A bound on relative centered log-gain energy changes this conclusion. We prove an exact calibrated variational representation, its scalar Lagrange dual with no gap, and an all-channel critical budget for a zero infimum. When the cycle obstruction vanishes, that budget is the integral of a finite circular-variance problem. For arbitrary two-channel spectra we solve the entire calibrated frontier by a scalar multiplier. A delayed coherent pair has the universal critical budget \(\pi/\sqrt{12}\), an explicit linear branch and an exact parametric remainder, with a quadratic approach to the zero frontier; zero is never attained by a finite minimum-phase filter in that example. The phase problems are physically realizable as infima, with every approximant preserving the full observed spectrum and its calibration budget. Separately, every Hermitian phase-cost direction is realized exactly by the same-covariance Hadamard-inverse class arbitrarily near independence. Hence no fixed strict compact convex outer approximation is uniformly exact there. An independent rational reduction proves inverse-polynomial additive hardness for the integrated rate even on planar degree-eight cross-channel graphs, unit white autospectra, identity instantaneous covariance and covariance support only at lags zero and plus/minus one. The results concern even-parity Gaussian path irreversibility, not physical heat production or finite-sample estimation.

# 1. Question, model and contribution

We ask which source time-reversal rates are compatible with a completely specified multichannel observation when its channel responses are unknown. The distinction is between identifiable properties of all compatible explanations and a value computed after choosing one deconvolution. The Gaussian spectral relative-entropy formula is established [1,2], and Gaussian covariance fitting by phase optimization also has a substantial interferometric literature [21–23]. We use those tools without claiming their invention.

There are two quantitative issues. First, does causality with a causal stable inverse supply enough response information, or must the amplitude response be calibrated? Second, does the restricted coefficient matrix obtained from a covariance and its own inverse make the remaining optimization substantially easier than a general phase problem? The main additions in Sections 8–11 answer both questions at exact, explicitly delimited levels. Sections 2–6 preserve the earlier causal sharpness, noise and low-dimensional results, including their proofs.

The source and observation are zero-mean, real, discrete-time, stationary Gaussian vector processes. Every component is even under reversal. The observed spectral matrix \(S\), on the circle \(\mathbb T=[-\pi,\pi]\), satisfies
\[
 S(-\omega)=\overline{S(\omega)}=S(\omega)^T,
 \qquad 0< mI\preceq S(\omega)\preceq MI,\qquad S\text{ continuous}.
 \tag{1.1}
\]
Hermitian transpose is \(*\); ordinary transpose is \(T\). Unless a stricter class is stated, an admissible response is
\[
 H(\omega)=\operatorname{diag}(h_1(\omega),\ldots,h_n(\omega)),\qquad
 h_i(\omega)=\sum_{k=0}^{L_i}a_{ik}e^{-ik\omega},\quad a_{ik}\in\mathbb R,
 \tag{1.2}
\]
with each \(h_i\) nonzero on the circle. There is no common upper finite order or delay bound. Its compatible source spectrum is
\[
 S_X=H^{-1}SH^{-*}.\tag{1.3}
\]
It is continuous, coercive and conjugate symmetric, hence defines an actual real stationary Gaussian process. Refiltering reproduces the entire observation law exactly.

For Sections 8–10 we impose the stricter minimum-phase condition: in the delay variable \(z=e^{-i\omega}\), each real FIR polynomial has no zero in the closed unit disc. Its causal inverse then has an absolutely summable impulse response. Filter degree, forward gain, inverse gain and source condition number may vary along an approximating sequence. Only the stated relative log-gain energy is bounded; it is prior calibration information, not a quantity inferred from the observed autospectra alone.

The new statements separate three levels of conclusion. Arbitrary minimum-phase responses still allow the old uncalibrated infimum; relative amplitude calibration yields exact positive-certificate thresholds; and the positive numerical optimum in growing dimension has a genuine restricted-input complexity barrier. The exact local matrix realization is an analytic existence theorem. The rational spectral hardness reduction is proved independently and does not use an implicit-function theorem as an algorithm.

## Notation and reading route

The object being bounded is the smallest source reversal rate among all source–response pairs that reproduce the same observed spectrum. A channel response can alter phases without leaving a visible amplitude signature that identifies the source. The calibration assumption restricts how much *relative centered logarithmic gain* the unknown responses may carry. The central issue is whether that amount is enough to explain the whole observed arrow of time.

| Symbol | Meaning |
|---|---|
| \(S,H,S_X\) | Observed spectrum, diagonal response, and compatible source spectrum |
| \(e(A),f(A)\) | Matrix reversal cost and its minimum over channel phases |
| \(\mathcal J(S),\mathcal I(S)\) | Reversal rate and uncalibrated compatible-source infimum |
| \(\mathcal B_n(H)^2=E\) | Relative centered log-gain energy budget |
| \(W_S(E),I_b(S)\) | Calibrated all-channel and two-channel infima, with \(E=b^2\) |
| \(M(A)=A\circ A^{-1}\) | Same-covariance Hadamard-inverse phase cost, without conjugation |

Sections 2–6 establish the observation-class infimum and its low-dimensional geometry. Sections 8–10 show what amplitude-response information changes identification, including all endpoint and realization statements. Section 11 treats the distinct question of numerical difficulty when the channel count grows. Appendix A supplies a finite-window derivation of the spectral rate formula. The results use continuous coercive spectra throughout; each approximation keeps the full observed law, while response order may grow.

# 2. Gaussian reversal rate and diagonal phases

For a positive-definite Hermitian matrix \(A\), define
\[
 e(A)=\frac12\{\operatorname{tr}[(A^T)^{-1}A]-n\},
 \qquad
 f(A)=\min_{D\in\mathcal D_n}e(DAD^*),
 \tag{2.1}
\]
where \(\mathcal D_n\) is the compact group of diagonal unitary matrices. The inverse in (2.1) is **inverse transpose**, not inverse conjugate transpose.

## Proposition 1. Established spectral identity and elementary properties

The source time-reversal relative-entropy rate is
\[
 \mathcal J(S_X)
 =\lim_{N\to\infty}\frac1N
 D_{\rm KL}(\mathcal L(X_0,\ldots,X_{N-1})
 \,\|\,\mathcal L(X_{N-1},\ldots,X_0))
 =\frac1{2\pi}\int_{-\pi}^{\pi}e(S_X(\omega))\,d\omega.
 \tag{2.2}
\]
Moreover:

1. \(e(A)\ge0\), with equality exactly when \(A=A^T\).
2. \(e(BAB)=e(A)\) for any nonsingular real diagonal \(B\).
3. \(f(TAT^*)=f(A)\) for any nonsingular complex diagonal \(T\).
4. \(f\) is continuous on the positive-definite cone and \(f(\overline A)=f(A)\).

**Proof.** The Gaussian relative-entropy-rate formula [1, Theorem 2.2] applies because the two spectra are bounded and coercive. The reversed spectrum is \(S_X^T\). Their determinants agree, so the logarithmic determinant term cancels, giving (2.2) with the stated normalization. A Gaussian process with coercive density is purely nondeterministic, as required by that formula.

For the first assertion, \((A^T)^{-1/2}A(A^T)^{-1/2}\) is positive definite with determinant one. The arithmetic-geometric mean inequality for its eigenvalues gives trace at least \(n\), with equality precisely when it is the identity. Real diagonal congruence leaves the trace in (2.1) unchanged by cyclicity. Factor any complex diagonal \(T\) into positive diagonal amplitude and diagonal unitary phase; minimization over the full phase group gives the third assertion. Joint continuity of \(e(DAD^*)\) and compactness of \(\mathcal D_n\) imply continuity of its minimum. Transposition interchanges a positive matrix ratio with its inverse; for this special pair the traces agree, alternatively conjugation leaves the real scalar \(e(A)\) unchanged directly. Thus \(e(\overline A)=e(A)\) and the same holds after minimization. \(\square\)

The last conjugation statement can be checked without eigenvalue terminology: the conjugate of \(\operatorname{tr}[(A^T)^{-1}A]\) is \(\operatorname{tr}[A^{-1}A^T]\), which equals the original trace by taking a transpose and using cyclicity.

# 3. The sharp causal inference theorem

Let \(\mathcal F_n\) denote the responses (1.2). Define the least compatible source rate
\[
 \mathcal I(S)=\inf_{H\in\mathcal F_n}
 \mathcal J(H^{-1}S H^{-*}).
 \tag{3.1}
\]

## Theorem 2. Causal FIR sharpness

For every spectrum satisfying (1.1),
\[
 \boxed{\mathcal I(S)
 =\frac1{2\pi}\int_{-\pi}^{\pi}f(S(\omega))\,d\omega.}
 \tag{3.2}
\]
For every \(\varepsilon>0\), there are finite-order real causal FIR responses, nonzero on the entire unit circle, and a compatible continuous coercive Gaussian source spectrum that preserve the observed spectrum exactly and have source rate at most the right-hand side plus \(\varepsilon\).

This is an equality of **infima**. It does not assert that a minimizing finite-order response exists.

### Proof

**Lower bound.** At each frequency, \(H^{-1}\) is a nonsingular complex diagonal matrix. Proposition 1 yields
\[
 e(H^{-1}S H^{-*})\ge f(H^{-1}S H^{-*})=f(S).
\]
Integration proves the lower bound.

**Step 1: a nearly minimizing continuous phase response.** On the compact set
\(\mathbb T\times\mathcal D_n\), the map
\[
 g(\omega,D)=e(D S(\omega)D^*)
\]
is uniformly continuous and bounded above by some finite constant \(B\). Partition \([0,\pi]\) into sufficiently short intervals. On each interval choose a phase matrix minimizing \(g\) at one reference frequency, and retain it as a constant phase choice on the interior of that interval. Uniform continuity of both \(g\) and \(f(S(\omega))\) makes its excess over \(f(S(\omega))\) uniformly small there.

Replace the jumps by continuous paths in the phase torus on arbitrarily short transition intervals. Likewise join the endpoint choices to \(I\) on small intervals next to \(0\) and \(\pi\). The total transition length can be made arbitrarily small, so its integrated cost is bounded by \(B\) times that length. No derivative bound is required. Extend to negative frequencies by \(D(-\omega)=\overline{D(\omega)}\). The endpoint choice makes this a continuous periodic diagonal unitary function. Since both \(g\) and its minimum have the conjugation symmetry from Proposition 1, the excess on the negative half-circle equals that on the positive half-circle.

Consequently, for any \(\eta>0\) there is such a continuous \(D\) with
\[
 \frac1{2\pi}\int e(D S D^*)\le
 \frac1{2\pi}\int f(S)+\eta.
 \tag{3.3}
\]

**Step 2: approximate by real Laurent polynomials.** Let
\(F=D^*=\operatorname{diag}(F_i)\). Each scalar \(F_i\) is continuous, unimodular, and satisfies
\(F_i(-\omega)=\overline{F_i(\omega)}\). Its Fourier coefficients are therefore real. Fejér means give real-coefficient Laurent polynomials
\[
 p_i(\omega)=\sum_{k=-L}^{L}b_{ik}e^{-ik\omega},
 \qquad b_{ik}\in\mathbb R,
 \tag{3.4}
\]
which converge uniformly to \(F_i\). Use one common \(L\), enlarging individual degrees if needed. Choose the uniform error \(\rho< 1/2\). Then
\[
 1-\rho\le |p_i(\omega)|\le1+\rho
 \tag{3.5}
\]
at every frequency. In particular, none of these polynomials vanishes on the unit circle.

**Step 3: enforce causality without changing relative phases.** Set
\[
 h_i(\omega)=e^{-iL\omega}p_i(\omega).
 \tag{3.6}
\]
Every exponent now lies between \(0\) and \(2L\), so these are real causal FIR filters. The common factor \(e^{-iL\omega}\) cancels from \(H^{-1}S H^{-*}\). Thus its source spectrum equals \(P^{-1}S P^{-*}\), with \(P=\operatorname{diag}(p_i)\).

As \(\rho\to0\), \(P^{-1}\to F^{-1}=D\) uniformly. The source spectra converge uniformly to \(D S D^*\). Their eigenvalues lie between
\(m/(1+\rho)^2\) and \(M/(1-\rho)^2\); hence all remain in a common compact positive-definite set. Continuity of \(e\) is therefore uniform, and the source rates converge to the rate in (3.3). First take the transition and partition errors small, then choose a sufficiently accurate finite Fejér approximation. This gives excess below any prescribed \(\varepsilon\).

Finally, \(S_X=P^{-1}S P^{-*}\) is a legitimate real Gaussian spectrum with the stated regularity. Equation \(H S_X H^*=S\) holds exactly, including the common delay. The observation law has not been approximately fitted or changed. This completes the upper bound and the theorem. \(\square\)

## Corollary 3. The full absence of a two-channel certificate

For \(n\le2\), \(\mathcal I(S)=0\) for every spectrum satisfying (1.1).

**Proof.** At a single frequency there is at most one off-diagonal phase. A diagonal unitary makes that entry real. Thus \(f(S(\omega))=0\) pointwise. Theorem 2 upgrades the pointwise statement to the infimum over causal filters. \(\square\)

This does not assert that every two-channel recording has an exactly reversible source with one fixed prescribed physiological response. It states that, within the explicitly unrestricted FIR class, compatible source rates can approach zero arbitrarily closely.

## An exact false-positive example

Take a reversible white Gaussian source with constant covariance
\[
 R=\begin{pmatrix}1&r\\r&1\end{pmatrix},\quad 0< r< 1,
\]
and causal responses \(H=\operatorname{diag}(1,e^{-i\omega})\). A single-sample delay of the second channel gives
\[
 S_{12}(\omega)=r e^{i\omega},\qquad
 e(S(\omega))=\frac{2r^2\sin^2\omega}{1-r^2},
 \qquad
 \mathcal J(S)=\frac{r^2}{1-r^2}.
 \tag{3.7}
\]
The source rate is exactly zero. The recorded rate diverges as \(r\to1\), while \(\mathcal I(S)=0\). Every fixed \(r< 1\) satisfies coercivity. Thus the ambiguity is not confined to a small perturbative sensor effect.

# 4. Pointwise structure and exact three-channel computation

## Proposition 4. Phase optimization as a quadratic program

For a positive-definite Hermitian \(A\), let
\[
 M(A)=A\circ A^{-1},
 \tag{4.1}
\]
where \(\circ\) means the entrywise product with **no conjugation**. Then
\[
 f(A)=\frac12\left\{
 \min_{|z_1|=\cdots=|z_n|=1}z^*M(A)z-n\right\},
 \qquad M(A)\succeq I.
 \tag{4.2}
\]

**Proof.** If \(D_{ii}=d_i\), trace expansion gives
\[
 \operatorname{tr}[(DAD^*)^{-T}(DAD^*)]
 =\sum_{ij}A_{ij}(A^{-1})_{ij}d_i^2\overline{d_j}^{\,2}.
\]
Put \(z_i=\overline{d_i}^{\,2}\). Squaring is onto the unit circle, so every unit-modulus \(z\) occurs. This proves the optimization identity.

For completeness, the classical Hadamard-inverse inequality [3] has a short block proof. Both
\[
 \begin{pmatrix}A&I\\I&A^{-1}\end{pmatrix},
 \quad
 \begin{pmatrix}A^{-1}&I\\I&A\end{pmatrix}
\]
are positive semidefinite. Their entrywise product is
\(\begin{pmatrix}M&I\\I&M\end{pmatrix}\succeq0\), by the Schur product theorem. Evaluation on \((v,-v)\) gives \(M-I\succeq0\). \(\square\)

Define
\[
 \ell(A)=\frac12\left\{
 \min_{\substack{X=X^*\succeq0\\X_{ii}=1}}
 \operatorname{tr}(M(A)X)-n\right\}.
 \tag{4.3}
\]
The feasible set is the complex correlation elliptope. Since \(zz^*\) is feasible,
\[
 0\le\ell(A)\le f(A).
 \tag{4.4}
\]
Strong semidefinite duality holds because \(X=I\) is strictly feasible:
\[
 \ell(A)=\frac12\left\{
 \max_{\substack{y\in\mathbb R^n\\M(A)-\operatorname{diag}y\succeq0}}
 \sum_i y_i-n\right\}.
 \tag{4.5}
\]
A feasible dual vector is therefore a directly checkable numerical lower certificate. Approximate optimization alone is not a proof of exact feasibility.

## Theorem 5. Exactness through three channels

For every \(n\le3\) and positive-definite Hermitian \(A\),
\[
 \ell(A)=f(A).
 \tag{4.6}
\]

**Proof.** The complex correlation elliptope is compact, and a linear objective attains a minimum at an extreme point. The classical complex rank bound [4] gives \(r^2\le n\) for the rank \(r\) of an extreme point. Here is its perturbation argument. Factor \(X=VV^*\), with \(V\) of full column rank \(r\), and write \(v_i^*\) for its rows. If \(r^2>n\), the real vector space of Hermitian \(r\times r\) matrices has dimension greater than the number of equations \(v_i^*Bv_i=0\). There is a nonzero Hermitian solution \(B\). For sufficiently small \(t>0\), the distinct matrices \(V(I+tB)V^*\) and \(V(I-tB)V^*\) are feasible and average to \(X\), contradicting extremality. Thus \(r^2\le n\). For \(n\le3\), \(r=1\), so the optimal \(X\) is \(zz^*\) with all \(|z_i|=1\), as required. \(\square\)

The rank theorem is not new. The claim is its exact applicability to the sensor-invariant Gaussian reversal functional, together with the causal equality of Theorem 2.

## Proposition 6. The zero set is the classical cycle obstruction

Form the graph whose edges are the nonzero off-diagonal entries of \(A\). Then \(f(A)=0\) exactly when the product of entries along every oriented graph cycle is real. A spanning-forest fundamental-cycle basis suffices.

**Proof.** The minimum in (2.1) is attained, and \(e(B)=0\) exactly for real \(B\). Diagonal phase factors cancel around a cycle, proving necessity. Conversely, choose a spanning forest and fix the vertex phases successively so all tree edges become positive real. Each remaining edge closes a fundamental cycle; its phase is real because the other edges of that cycle are already real. All entries of the transformed matrix are therefore real. This is an application of the established switching criterion [5], not an independent graph-theoretic novelty. \(\square\)

With \(S\) continuous, Theorem 2 and Proposition 6 imply \(\mathcal I(S)>0\) whenever some cycle has a nonreal product at one frequency: by continuity that obstruction persists on an interval. Conversely, if every frequency has only real cycle products, the infimum is zero. This describes the entire zero set, including frequencies where the support graph changes.

# 5. Exact equal-coherence triangle

Let \(C\) be a \(3\times3\) correlation matrix with oriented entries
\[
 C_{12}=r e^{ix},\quad C_{23}=r e^{iy},\quad C_{31}=r e^{iz},
 \quad 0< r< 1.
\]
By conjugation symmetry choose the closure phase
\(\phi=x+y+z\pmod{2\pi}\) in \([0,\pi]\). The admissible domain is
\[
 \Delta=1-3r^2+2r^3\cos\phi>0.
 \tag{5.1}
\]
The conditions \(r< 1\) and \(\Delta>0\) ensure all principal minors are positive.

## Theorem 7. Exact triangle formula and phase branches

Put
\[
 q=|1-r e^{-i\phi}|,\qquad
 \psi=\arg(1-r e^{-i\phi}),\qquad
 \delta=\operatorname{dist}(2\phi+3\psi,2\pi\mathbb Z).
\]
Then \(0\le\delta\le\pi\) and
\[
 f(C)=\frac{3r^2}{\Delta}
 \left[1-r\cos\phi-q\cos(\delta/3)\right].
 \tag{5.2}
\]
Define
\[
 \phi_*(r)=3\arccos(r/2)-\pi.
 \tag{5.3}
\]
An optimizer is a circulant representative with all oriented phases equal to
\[
 t=\begin{cases}
 \phi/3,&0\le\phi\le\phi_*(r),\\
 (\phi+2\pi)/3,&\phi_*(r)\le\phi\le\pi,
 \end{cases}
 \tag{5.4}
\]
restricted throughout to (5.1). At the switching point either branch is optimal. Equivalently,
\[
 f(C)=\frac{6r^2\sin^2t}
 {(1-r\cos t)^2-3r^2\sin^2t}.
 \tag{5.5}
\]

**Proof.** Matrix inversion gives
\[
 e(C)=\frac1\Delta
 \sum_{u\in\{x,y,z\}}
 \left[r^2(1-\cos2u)+
 r^3\{\cos(2u-\phi)-\cos\phi\}\right].
 \tag{5.6}
\]
Since \(1-r e^{-i\phi}=q e^{i\psi}\), the numerator is
\[
 3r^2-3r^3\cos\phi-r^2q\sum_u\cos(2u+\psi).
\]
Diagonal phases permit all edge-phase triples with sum \(\phi\) modulo \(2\pi\). Their doubled phases permit all triples with total \(2\phi+3\psi\) modulo \(2\pi\): a half-phase with the wrong total can be changed by \(\pi\) without changing its double.

For three angles of fixed total \(T\) modulo \(2\pi\),
\[
 \max\sum_{j=1}^3\cos t_j
 =3\cos\left(\operatorname{dist}(T,2\pi\mathbb Z)/3\right).
 \tag{5.7}
\]
Indeed, compactness supplies a maximizer. Stationarity implies equal sines. If the maximizing angles contain both \(\theta\) and \(\pi-\theta\) modulo \(2\pi\), their cosine sum is at most \(1\). A same-angle choice can achieve at least \(3/2\), so a maximizer uses the same angle on all three coordinates. Selecting the best cube root gives (5.7), proving (5.2).

The function \(T(\phi)=2\phi+3\psi(\phi)\) increases from \(0\) to \(2\pi\), because
\[
 T'(\phi)=\frac{2-r\cos\phi-r^2}
 {1-2r\cos\phi+r^2}>0.
\]
The branch changes at \(T=\pi\). Set \(a=\arccos(r/2)\). Substitution of \(\phi=3a-\pi\) and \(\psi=\pi-2a\) solves this equation, and strict monotonicity gives uniqueness. Equation (5.4) follows from the best cube-root choice.

The circulant matrix has eigenvalues
\[
 1+2r\cos t,\qquad 1-r\cos t\pm\sqrt3r\sin t.
\]
Transposition fixes the first eigenvalue and exchanges the latter two in the common Fourier basis. Their ratio contribution to (2.1) gives (5.5). \(\square\)

The closed form covers the full admitted coherence range, including the branch change; it is not a weak-correlation approximation. Apparent singular cancellation in (5.2) makes (5.5) the more stable numerical formula near a determinant boundary.

# 6. Secondary results: noise robustness and the four-channel boundary

This section retains the observation model and all results above. It adds guarantees about independent sensor noise, deterministic spectral error, and the first dimension in which the semidefinite relaxation can be strictly suboptimal for a genuine covariance-derived objective.

## Theorem 8. Unknown independent Gaussian sensor noise does not reduce the sharp bound

Allow the observation
\[
 S=H S_X H^*+N,
 \tag{6.1}
\]
where \(H\in\mathcal F_n\), \(S_X\) is continuous and coercive, and \(N(\omega)\) is a continuous real diagonal nonnegative matrix. This is the spectrum of additive stationary Gaussian noise, independent of the source and independent across channels. The noise may be temporally colored; its magnitude and spectrum need not be known. Then
\[
 \inf_{\substack{H,S_X,N\\S=H S_XH^*+N}}\mathcal J(S_X)
 =\mathcal I(S).
 \tag{6.2}
\]

**Proof.** For any positive-definite Hermitian \(A\) and real positive-semidefinite \(N\),
\[
 e(A+N)\le e(A).
 \tag{6.3}
\]
One way to see this is to use centered proper complex Gaussian laws of covariances \(A\) and \(A^T\). Their relative entropy is
\(\operatorname{tr}[(A^T)^{-1}A]-n=2e(A)\).
Adding an independent proper Gaussian of covariance \(N=N^T\) applies the same stochastic channel to both laws. Relative-entropy data processing gives (6.3). A singular \(N\) follows either directly as a Gaussian channel on a lower-dimensional subspace, or by replacing it with \(N+\delta I\) and taking \(\delta\downarrow0\).

When \(N\) is diagonal, \(DND^*=N\) for every diagonal unitary \(D\). Thus
\[
 f(A+N)\le f(A).
 \tag{6.4}
\]
For every representation (6.1), put \(A=H S_XH^*\). Proposition 1 and (6.4) imply
\(f(S)\le f(A)=f(S_X)\le e(S_X)\).
Integration gives a lower bound by the right side of (3.2). For the opposite inequality, take \(N=0\) and the approximate realizers from Theorem 2. \(\square\)

Only diagonality makes (6.4) immediate for every sensor phase. Correlated measurement noise is not covered. This theorem gives an infimum over the allowed noise class, which includes zero noise; it does not say that a specified positive noise level leaves the optimum unchanged.

## Proposition 9. A deterministic perturbation certificate

If \(A,B\) are Hermitian and
\(mI\preceq A,B\preceq MI\), then
\[
 |f(A)-f(B)|\le
 L_{n,m,M}\|A-B\|_2,\qquad
 L_{n,m,M}=\frac n2\left(\frac1m+\frac M{m^2}\right).
 \tag{6.5}
\]
Consequently, if \(S,\widehat S\) satisfy these same uniform bounds and
\(\sup_\omega\|S(\omega)-\widehat S(\omega)\|_2\le\epsilon\), then
\[
 \mathcal I(S)\ge
 \max\left\{0,\frac1{2\pi}\int\ell(\widehat S(\omega))\,d\omega
 -L_{n,m,M}\epsilon\right\}.
 \tag{6.6}
\]
The sharper integrated-error version replaces \(\epsilon\) by the mean spectral-norm error. For \(n\le3\), the computable integrand \(\ell\) equals \(f\).

**Proof.** The resolvent identity gives
\(\|(A^T)^{-1}-(B^T)^{-1}\|_2\le\|A-B\|_2/m^2\).
Split the difference of the two traces defining \(e\) into
\[
 \operatorname{tr}[(A^T)^{-1}(A-B)]
 +\operatorname{tr}[((A^T)^{-1}-(B^T)^{-1})B].
\]
The inequality \(|\operatorname{tr}X|\le n\|X\|_2\) proves the corresponding bound for \(e\). Unitary diagonal congruence preserves the spectral bounds and norm error. The same uniform bound therefore holds between the minima over phases, proving (6.5). Integrate and use \(f(\widehat S)\ge\ell(\widehat S)\) and nonnegativity. \(\square\)

This is a conservative deterministic consequence of the main theorem. The assumed error bound is an input; no finite-sample confidence statement has been proved. If \(\widehat S\) has known bounds \(m_0I\preceq\widehat S\preceq M_0I\) and \(\epsilon< m_0\), one may use \(m=m_0-\epsilon\), \(M=M_0+\epsilon\). Numerical integration and dual-feasibility errors must also be subtracted when (6.6) is evaluated approximately.

## Theorem 10. Four channels are the first possible strict SDP gap

There exists a positive-definite \(4\times4\) correlation matrix \(C_\epsilon\) with
\(\|C_\epsilon-I\|_2< 1/1000\) such that
\[
 f(C_\epsilon)-\ell(C_\epsilon)
 \ge \frac{173}{15984000000}>0.
 \tag{6.7}
\]
There are such examples arbitrarily close to \(I\). Combined with Theorem 5, this proves that three is the largest dimension in which (4.3) is exact for every legitimate covariance-derived objective. For every dimension \(n\ge4\), strict examples follow by adjoining independent channels. The corresponding dimension boundary for unrestricted complex unit-modulus objectives is established prior work [12]. The construction below establishes that the restriction to \(C\circ C^{-1}\) does not remove the gap, and provides a quantitative remainder certificate within that class.

### Proof: a four-vector frame

Let \(\zeta=e^{2\pi i/3}\), and define
\[
 U=\begin{pmatrix}
 1&0\\
 1/\sqrt3&\sqrt{2/3}\\
 1/\sqrt3&\sqrt{2/3}\,\zeta\\
 1/\sqrt3&\sqrt{2/3}\,\zeta^2
 \end{pmatrix},\qquad
 G=UU^*,\qquad P=G/2,\qquad Q=I-P.
 \tag{6.8}
\]
Direct calculation gives \(U^*U=2I\), \(G_{ii}=1\), and
\(|G_{ij}|=1/\sqrt3\) for \(i\ne j\). Thus \(P,Q\) are orthogonal projections, \(G\) is a feasible rank-two correlation matrix, and
\[
 \min_{\substack{X\succeq0\\X_{ii}=1}}\operatorname{tr}(QX)=0
 \tag{6.9}
\]
because the nonnegative objective vanishes at \(X=G\).

For every \(w\in\mathbb C^2\), the frame satisfies
\[
 \sum_{i=1}^4 |(Uw)_i|^4=\frac43\|w\|^4.
 \tag{6.10}
\]
To verify this, write \(w=(a,b)\). The last three squared magnitudes are
\(A+2\operatorname{Re}(v\zeta^k)\), with
\(A=|a|^2/3+2|b|^2/3\) and \(v=\sqrt2\,\overline a b/3\).
Use \(\sum\zeta^k=0\) and
\(\sum\operatorname{Re}(v\zeta^k)^2=3|v|^2/2\), then add the first entry \(|a|^4\). This yields (6.10).

Let \(|z_i|=1\), set \(g=z^*Qz\), and write \(u=Pz=Uw\). Orthogonality gives
\[
 \|u-z\|^2=g,\qquad \|u\|^2=4-g,\qquad
 \|w\|^2=(4-g)/2\le2.
\]
By (6.10),
\[
 \sum_i(|u_i|^2-1)^2
 =\frac{(4-g)^2}{3}-2(4-g)+4
 =\frac{(g-1)^2+3}{3}\ge1.
 \tag{6.11}
\]
Each row of \(U\) is a unit vector, so \(|u_i|\le\sqrt2\). Also
\[
 \big||u_i|^2-1\big|
 \le (|u_i|+1)|u_i-z_i|
 \le(\sqrt2+1)|u_i-z_i|.
\]
Summing and using \((\sqrt2+1)^2=3+2\sqrt2< 6\) gives
\(1< 6g\), and in particular
\[
 \min_{|z_i|=1}z^*Qz\ge1/6.
 \tag{6.12}
\]
The constant is deliberately conservative; no claim of the exact minimum of this auxiliary frame problem is needed.

### Proof: embed the gap into a true spectral objective

Set \(a=(2\sqrt3)^{-1/2}\), \(\xi=e^{i\pi/4}\), and
\[
 A=a\begin{pmatrix}
 0&1&1&1\\
 1&0&\overline\xi&\xi\\
 1&\xi&0&\overline\xi\\
 1&\overline\xi&\xi&0
 \end{pmatrix}.
 \tag{6.13}
\]
The matrix is Hermitian, \(A_{ii}=0\), and \(A_{ij}^2=G_{ij}/2\) for \(i\ne j\). Its row absolute sum is \(3a< 2\), hence \(\|A\|_2< 2\). For \(0< \epsilon< 1/2\), let
\[
 C_\epsilon=I+\epsilon A.
 \tag{6.14}
\]
This is a positive-definite correlation matrix. Put
\[
 \alpha_\epsilon=1+\epsilon^2(\sqrt3/2-1/2).
\]
The Neumann expansion, with its actual remainder, gives
\[
 M(C_\epsilon)=\alpha_\epsilon I+\epsilon^2 Q+R_\epsilon,
 \qquad
 \|R_\epsilon\|_2\le\frac{20\epsilon^3}{1-2\epsilon}.
 \tag{6.15}
\]

Here are explicit remainder details. Write
\[
 C_\epsilon^{-1}=I-\epsilon A+\epsilon^2A^2+T_\epsilon,
 \qquad\|T_\epsilon\|_2\le\frac{8\epsilon^3}{1-2\epsilon}.
\]
On the diagonal,
\((A^2)_{ii}=3a^2=\sqrt3/2\), so the remainder is bounded by
\(8\epsilon^3/(1-2\epsilon)\). Off the diagonal,
\[
 (M(C_\epsilon))_{ij}
 =-\epsilon^2A_{ij}^2
 +\epsilon^3A_{ij}(A^2)_{ij}
 +\epsilon A_{ij}(T_\epsilon)_{ij}.
\]
Using \(|A_{ij}|< 1\) and \(\|A^2\|_2< 4\), the off-diagonal remainder is at most
\(4\epsilon^3/(1-2\epsilon)\). The maximum absolute row sum is therefore bounded by the right side of (6.15); the remainder is Hermitian, so this also bounds its spectral norm.

Every feasible \(X\) in (4.3) has trace four, and every unit-modulus \(z\) has squared norm four. Thus the remainder changes either objective by at most \(4\|R_\epsilon\|_2\). The torus objective is at least
\(4\alpha_\epsilon+\epsilon^2/6-4\|R_\epsilon\|_2\), whereas the SDP value is at most \(4\alpha_\epsilon+4\|R_\epsilon\|_2\), using the witness \(X=G\). Consequently,
\[
 f(C_\epsilon)-\ell(C_\epsilon)
 \ge\frac12\left\{\frac{\epsilon^2}{6}
 -\frac{160\epsilon^3}{1-2\epsilon}\right\}.
 \tag{6.16}
\]
This is strictly positive whenever \(0< \epsilon< 1/962\). Taking \(\epsilon=1/2000\) gives exactly (6.7), while
\(\|C_\epsilon-I\|_2< 2\epsilon=1/1000\). Letting \(\epsilon\downarrow0\) proves the arbitrarily weak-correlation assertion.

Appending an identity block preserves both optimization values, since the cost matrix is block diagonal and principal correlation blocks are feasible independently. This extends the counterexample to all \(n\ge4\). \(\square\)

### A genuine real-process spectrum with an integrated gap

The matrix counterexample is not used as a constant complex spectrum on the full frequency circle, which would violate real-process symmetry. Instead choose a continuous nonnegative bump \(b\) on \([0,\pi]\), zero near both endpoints and equal to one on a nonempty closed interval in the interior. Define
\(S(\omega)=I+\epsilon b(\omega)A\) on that half-circle and \(S(-\omega)=\overline{S(\omega)}\). This is a continuous coercive real-process spectrum. On the plateau and its reflected interval, the strict bound (6.7) holds; elsewhere \(f-\ell\ge0\). Thus its integrated SDP lower bound is strictly smaller than the exact causal inference limit. This shows that the four-channel gap is not an isolated nonphysical frequency assignment.

The theorem concerns this particular semidefinite relaxation. It is not a hardness-of-computation theorem, and it does not exclude tighter convex relaxations or exact algorithms in additional structured classes.

## Theorem 11. Sharp coherence envelope and singular-limit behavior

For the triangle of Theorem 7, the largest possible phase-optimized irreversibility at fixed coherence \(r\) is
\[
 \max_{\substack{0\le\phi\le\pi\\
 1-3r^2+2r^3\cos\phi>0}}f(C)
 =\frac{3r^2}{2(1-r^2)},
 \tag{6.17}
\]
uniquely at \(\phi=\phi_*(r)\) on this half-circle. In the full signed convention the symmetric maximizing phase is \(-\phi_*(r)\).

For fixed \(r\),
\[
 f(C)=\frac{2r^2}{3(1-r)^2}\phi^2+O(\phi^4)
 \quad(\phi\to0).
 \tag{6.18}
\]
For \(0< r\le1/2\),
\[
 f(C)=\frac{2r^2}{3(1+r)^2}(\pi-\phi)^2
 +O((\pi-\phi)^4)\quad(\phi\uparrow\pi),
 \tag{6.19}
\]
where the endpoint is interpreted as a one-sided limit when \(r=1/2\).
For \(1/2< r< 1\), put
\[
 \phi_{\max}(r)=\arccos\frac{3r^2-1}{2r^3}.
\]
Then
\[
 \lim_{\phi\uparrow\phi_{\max}(r)}f(C)
 =\frac{4r^2-1}{2(1-r^2)}.
 \tag{6.20}
\]

**Proof.** With \(v=\cos t\), formula (5.5) becomes
\[
 F_r(v)=\frac{6r^2(1-v^2)}
 {1-2rv+4r^2v^2-3r^2},
\quad
 F_r'(v)=
 \frac{12r^3(v-r)(v-1/r)}
 {(1-2rv+4r^2v^2-3r^2)^2}.
 \tag{6.21}
\]
On the first branch, \(v>r\) and \(v\) decreases with \(\phi\), so \(f\) increases strictly. To verify the strict inequality at its limiting branch endpoint, put \(a=\arccos(r/2)\); then
\(\cos(a-\pi/3)=r/4+(\sqrt3/2)\sqrt{1-r^2/4}>r\),
equivalently \(r< 1\). On the second branch, \(v< r< 1/r\) and \(v\) again decreases, so \(f\) decreases strictly. The denominator is positive because it is the product of the two positive exchanged eigenvalues.

At the switch,
\[
 \cos\phi_*=(3r-r^3)/2,\quad
 \Delta_*=(1-r^2)^3,\quad q_*=1-r^2,\quad\delta_*=\pi.
\]
Substitution in (5.2) proves (6.17) and also places the switch strictly inside the positive-definite domain. Taylor expansion of (5.5), using \(t=\phi/3\) or \(t=\pi-(\pi-\phi)/3\), gives (6.18)–(6.19). Finally, at the determinant boundary on the second branch,
\(\cos t\to-1/(2r)\). The eigenvalue fixed by time reversal tends to zero while the two exchanged eigenvalues stay positive. Substitution in (5.5) gives (6.20). No inverse of a singular matrix is used. \(\square\)

The finite boundary limit explains why spectral ill-conditioning alone does not force divergence of the optimized source time arrow. It does not extend the main theorem to singular spectra.


# 7. Relation to the closest literature

The closest technical ingredients have different roles.

- Ferrante, Masiero and Pavon [1] establish the Gaussian time-domain/spectral relative-entropy identity. Seara, Machta and Murrell [2] use a spectral irreversibility factor to resolve nonequilibrium fluctuations. We use these quantities and do not count their definition as new.
- Johnson [3], Li and Tam [4], and Kadyan and Bhattacharjya [5] provide the matrix and switching background underlying Sections 2 and 4. Closure-phase gain cancellation has a long history in interferometry [6].
- Bi and Calhoun [8, version 3] study a cross-spectral witness for shared hidden forcing. Their principal coherence divergence compares a joint spectrum to an independent-channel null; their thermodynamic bridge adds dynamical assumptions. Here the null consists of all source/filter explanations with small **self-reversal** divergence. Consequently, Corollary 3 is a distinction between null models, not a refutation of their restricted claims.
- Xu [9, version 4] is a relevant archived comparison concerning response calibration and aliased spectral branches. An earlier comparison recorded results for a fixed alias-isolating apparatus and continuous-time source rates. The exact version-4 full text could not be retrieved for this continuation, so those detailed theorem-level descriptions have not been independently rechecked here. We do not treat the historical comparison as a current certificate of non-subsumption or priority. The present paper supplies self-contained proofs for single-branch discrete-time spectra and variable diagonal real causal FIR responses, including the stated relative log-gain resource. It makes no claim to settle the two-branch aliasing or fixed-apparatus endpoint problem; rechecking the exact version-4 text remains a literature-access limitation.
- Sinjorgo, Sotirov and Anjos [12] study the complex cut polytope and semidefinite liftings, explicitly identify four variables as the first dimension where the continuous-phase cut body is strictly smaller than the complex elliptope, and develop stronger second-order liftings. Their unrestricted three-to-four boundary is not a new claim of this manuscript. Theorem 10 instead supplies a concrete near-identity correlation matrix whose constrained objective \(C\circ C^{-1}\) retains a certified gap. That four-channel example alone does not establish computational hardness. Section 11 below supplies separate exact cost-realization and rational complexity theorems.
- Schwarz, Kolomeisky and Godec [10] study how memory enters physically consistent reversal and dissipation inference. Our contribution fixes ordinary even-parity Gaussian reversal and varies the measurement response class. No claim is made that this resolves their general coarse-grained physical-reversal problem.
- Neural observations motivate the measurement question [7,11], but no human or animal data are analyzed here. A cycle of pairwise spectra is not a demonstration of a higher-order neural interaction mechanism.

The present continuation uses several additional established mechanisms. The minimum-phase gain–phase and cepstral correspondence [16,17] is classical. Nonatomic time sharing and convex separation are also established tools for spectral optimization [18,19]; our proof supplies strict feasibility for positive budgets and handles the zero-budget endpoint separately. The circular variance in the zero-rate threshold is a known intrinsic circular mean and projected-integer-lattice problem [20], not a new circular-location algorithm. Gaussian phase fitting already leads to Hadamard-inverse objectives in interferometric estimation [21–23], so this algebraic form is not itself a novelty claim.

Generic continuous complex quadratic hardness is due to earlier optimization work [13]. Equilateral triangle encodings and robust graph-colour propagation are established as well [14]. Section 11's claim is narrower and stronger in its input restrictions: exact realization by one covariance and its own inverse, a uniform consequence for every fixed strict compact convex outer approximation, and an explicit rational real-process reduction with sparse planar lag-one correlations arbitrarily close to independence. The source graph complexity theorem is inherited [15].

The response-calibration contribution is that the precisely defined gain resource has an exact realizable phase formulation, an all-dimensional critical threshold, and a fully solved arbitrary two-channel frontier. Stable causal inversion alone does not restore source-rate identification. Neither this conclusion nor the complexity theorem identifies thermodynamic heat production without a physical dynamical model. Bounded literature searches do not establish worldwide priority or journal acceptance.

# 8. Minimum-phase realization and the missing calibration resource

All frequency integrals in Sections 8–10 use normalized Lebesgue measure \(d\nu=d\omega/(2\pi)\). The minimum-phase convention is in the delay variable \(z=e^{-i\omega}\), so polynomial zeros are outside the closed unit disc.

## Lemma 12. The exact gain–phase norm identity and a density statement

Let \(h_1,h_2\) be real polynomials without zeros in the closed disc. Multiplication by a real nonzero constant does not affect the objective or the budget, so take \(h_i(0)>0\). The quotient has a unique analytic logarithm
\[
 L(z)=\log(h_1(z)/h_2(z))=c+\sum_{j\ge1}a_jz^j,
 \qquad c,a_j\in\mathbb R,
\]
on an open disc of radius greater than one. Put
\[
 u(\omega)=\log|h_1(e^{-i\omega})/h_2(e^{-i\omega})|-c,
 \qquad \theta(\omega)=\operatorname{Im}L(e^{-i\omega}).
\]
Then \(u\) is real even with mean zero, \(\theta\) is real odd, and
\[
 \int u^2\,d\nu=\int\theta^2\,d\nu
 =\frac12\sum_{j\ge1}a_j^2. \tag{C1}
\]
In particular \(c=\int\log|h_1/h_2|\,d\nu\). The identity is the elementary Fourier/Parseval form of the classical minimum-phase gain–phase Hilbert-transform relation; that relation is not a new result.

Conversely, for every real odd \(\theta\in L^2(\nu)\) and every \(\delta>0\), there is a real polynomial \(h\), nonzero in the closed disc and with \(h(0)>0\), such that its normalized analytic-log phase \(\theta_h\) satisfies
\[
 \|\theta_h-\theta\|_2< \delta.
 \tag{C2}
\]
Its centered log-amplitude norm is exactly \(\|\theta_h\|_2\). No degree or gain-range bound is asserted.

**Proof.** The zero-free rational quotient admits an analytic log on a disc containing the closed unit disc. Conjugation symmetry and the positive value at zero make its coefficients real. The real and imaginary boundary parts are \(\sum a_j\cos j\omega\) and \(-\sum a_j\sin j\omega\). Orthogonality proves (C1).

For density, approximate the given odd \(L^2\) function by a real sine polynomial \(p(\omega)\). Choose a real-coefficient polynomial \(P(z)\), with \(P(0)=0\), whose boundary imaginary part is \(p\). The entire function \(g(z)=\exp P(z)\) is nonzero; let \(m_g=\min_{|z|\le1}|g(z)|>0\). Its real Taylor polynomials converge uniformly on the closed disc. Choose one \(h\) so close that \(\|h/g-1\|_\infty< \eta< 1\). Then \(h\) is zero-free throughout the closed disc, \(h(0)=1\), and the analytic logarithm \(\log h-P=\log(h/g)\) tends uniformly to zero. Its imaginary boundary part thus tends uniformly to \(p\). Combining the two approximations proves (C2). This is an actual polynomial construction, not an assumption that arbitrary phases have exact finite-order realizations. \(\square\)

## Theorem 13. Stable causal inverses do not by themselves improve the uncalibrated bound

For every continuous coercive real-process spectrum \(S\) of any finite dimension, let \(\mathcal F_n^{\mathrm{mp}}\) consist of diagonal real strictly minimum-phase FIR responses, with no common upper degree or gain bound. Then
\[
 \inf_{H\in\mathcal F_n^{\mathrm{mp}}}
 \mathcal J(H^{-1}SH^{-*})
 =\int f(S(\omega))\,d\nu.
 \tag{C3}
\]
All inverse responses in this infimum are causal and stable. Every approximating model preserves the complete observed spectrum exactly.

**Proof.** The pointwise lower bound is unchanged. For an upper bound use the finite partition and short transition construction from Theorem 2 to obtain a nearly optimal conjugate-symmetric diagonal phase \(D\). Choose a measurable real odd argument for \(D^*\), ignoring endpoint values and choosing its values on \((0,\pi)\) first. The arguments can be bounded, hence are in \(L^2\), even if they jump at the endpoints or across a branch cut. Apply Lemma 12 to each argument to obtain strictly minimum-phase FIR phases converging in \(L^2\). The phases of the inverse responses converge to those of \(D\) in measure.

At every frequency the positive diagonal amplitudes cancel from \(e\), by Proposition 1. Thus the integrands depend only on the phase factors and the fixed spectrum \(S\). This phase-dependent function is uniformly continuous and bounded on the compact frequency–phase torus. Convergence in measure therefore implies convergence of its integrals (split into a set of small phase error and its complement). This proves the upper bound. For each finite polynomial response, continuity and nonvanishing give a continuous coercive source spectrum, whose exact refiltering is \(S\). There is no need for a uniform condition-number bound on the entire approximating sequence. \(\square\)

Consequently, the causal stable inverse restriction by itself has a negative identification conclusion: that restriction alone does not increase the infimum. A quantitative calibration bound is necessary for the next result. Fixed degree, pointwise gain bounds, known source autospectra and finite-latency restrictions are different assumptions and are not removed by (C3).

# 9. All-channel calibration and the exact zero-certificate threshold

## Theorem 14. A calibrated variational and dual representation in every dimension

Fix \(n\ge2\), let \(P=I-\mathbf1\mathbf1^T/n\), and put
\[
 K=P[-\pi/2,\pi/2]^n\subset\mathbf1^\perp,
 \qquad q(a)=2\|a\|^2,\qquad
 c_S(\omega,a)=e(D_a^*S(\omega)D_a),\quad
 D_a=\operatorname{diag}(e^{ia_j}).
 \tag{G1}
\]
For a strictly minimum-phase FIR response let
\(\ell_i=\log|h_i|-\int\log|h_i|d\nu\), and define
\[
 \mathcal B_n(H)^2=2\int\|P\ell\|^2d\nu
 =\frac2n\sum_{i< j}\int(\ell_i-\ell_j)^2d\nu.\tag{G2}
\]
Thus \(n=2\) is exactly the relative log-gain budget of Theorem 16. Constant per-channel gains and a common frequency-dependent gain do not consume this relative calibration resource.

For every continuous coercive real-process \(S\), every \(b\ge0\), and \(E=b^2\),
\[
 \inf_{\substack{H\in\mathcal F_n^{\mathrm{mp}}\\\mathcal B_n(H)^2\le E}}
 \mathcal J(H^{-1}SH^{-*})
 =\inf_{\substack{a:\mathbb T\to K\ \mathrm{measurable,odd}\\
                         \int q(a)d\nu\le E}}
       \int c_S(\omega,a(\omega))d\nu
 =:W_S(E),\tag{G3}
\]
and
\[
 W_S(E)=\sup_{\lambda\ge0}\left\{
 \int\min_{a\in K}[c_S(\omega,a)+\lambda q(a)]d\nu
 -\lambda E\right\}.\tag{G4}
\]
The value is nonincreasing and convex in \(E\), is continuous for \(E>0\) and right-continuous at zero, and satisfies \(W_S(0)=\mathcal J(S)\). Formula (G4) has zero duality gap. It does not assert that the pointwise minimization is convex or efficiently computable.

**Proof: the physical class.** Let \(\theta_i\) be each normalized analytic-log phase. Applying the Fourier identity (C1) to real linear combinations proves
\(2\int\|P\ell\|^2=2\int\|P\theta\|^2\). Common phases do not change \(e\), and changing an individual phase by an integer multiple of \(\pi\) is a real diagonal sign congruence, which also does not change \(e\).

Start from the centered vector \(P\theta\) at a positive frequency. Reduce each coordinate modulo \(\pi\) into \([-\pi/2,\pi/2]\), choosing a nearest representative. Its Euclidean norm does not increase. Center the resulting vector again; orthogonal projection cannot increase its norm. This gives an action in \(K\) with the same cost and no larger resource. Reflect the choice to negative frequencies to retain oddness. Conversely any bounded measurable odd action in \(K\) can be approximated in \(L^2\) by the phases of actual strictly minimum-phase FIRs, one per coordinate, by Lemma 12. Their projected budgets converge to the desired budget. The set \(K\) is convex and contains zero. If \(E>0\), first scale the target phase by \(1-\eta\) to gain strict resource slack; boundedness and continuity of \(c_S\) make its cost converge as \(\eta\downarrow0\). At \(E=0\), \(P\theta=0\) almost everywhere, so all response phases agree and the rate equals \(\mathcal J(S)\). These facts prove (G3). Each realized filter still reproduces exactly the original spectrum.

**Proof: convexification with a finite-dimensional output.** Work on \((0,\pi)\) with measure \(d\omega/\pi\); odd reflection gives the same full-circle integrals because \(S(-\omega)=\overline{S(\omega)}\). Let \(\mathcal R\) be the set of integral pairs
\[
 (Q,C)=\left(\int q(a)d\nu,\int c_S(\omega,a)d\nu\right)
\]
over measurable actions in \(K\), and let \(\overline{\mathcal R}\) be its closure in \(\mathbb R^2\). It is compact, since \(K\) and the frequency interval are compact and both functions are bounded.

Its convexity can be proved without an exact purification theorem. Take two actions \(a_1,a_2\). The difference of their two-dimensional integrands is integrable. Approximate that difference by a simple function on a finite measurable partition. In each partition cell, choose a measurable subset with a specified fraction \(t\in[0,1]\) of the cell's measure, possible because Lebesgue measure is nonatomic. Use \(a_1\) there and \(a_2\) elsewhere. Its pair of integrals differs from \(t(Q_1,C_1)+(1-t)(Q_2,C_2)\) by at most twice the simple-function approximation error. Passing to the closure proves convexity. The same argument extends from pairs in \(\mathcal R\) to pairs in its closure.

Let \(F(E)=\min\{C:(Q,C)\in\overline{\mathcal R},\ Q\le E\}\). For \(E>0\), approaching a minimizing closure point by actual actions can overshoot \(E\) only by a vanishing amount. If needed, mix its integral pair with the zero action, whose resource is zero, to create arbitrarily small strict slack, and approximate this mixed pair by the preceding measurable constructions. Hence \(F(E)=W_S(E)\). At zero, differentiability of \(e(D_a^*SD_a)\) on a compact set gives a constant \(L\) with
\[
 |c_S(\omega,a)-c_S(\omega,0)|\le L\|a\|.
\]
Thus \(|C-\mathcal J(S)|\le L\sqrt{Q/2}\), including closure points. This gives \(F(0)=\mathcal J(S)=W_S(0)\) and right continuity. Convexity of the attainable closed set gives convexity of the nonincreasing lower value function; continuity on the interior follows, or follows from its secant slopes.

**Proof: the dual.** For every \(\lambda\ge0\), minimizing \(C+\lambda Q\) over the closure gives
\[
 \min_{(Q,C)\in\overline{\mathcal R}}(C+\lambda Q)
 =\int\min_{a\in K}[c_S(\omega,a)+\lambda q(a)]d\nu.
 \tag{G5}
\]
To justify the only nontrivial interchange, take a finite successively finer net in \(K\) and at each frequency choose the smallest-index near-minimizer. These are measurable actions. Uniform continuity on the compact frequency–action set makes their integral costs converge to the integral of the pointwise minimum. Reflection supplies odd controls. The reverse inequality is pointwise.

For \(E>0\), the zero action is strictly feasible for the resource inequality. A supporting line of the compact convex attainable set with the added nonnegative resource/cost orthant, or equivalently a subgradient of the convex nonincreasing value function, gives a finite slope \(-\lambda\le0\) and equality in (G4). If the budget exceeds all useful resources, the slope is zero. This explicitly supplies the constraint qualification absent from some overly general time-sharing statements. At \(E=0\), the above Lipschitz estimate yields
\[
 c_S(\omega,a)+\lambda q(a)
 \ge c_S(\omega,0)-L\|a\|+2\lambda\|a\|^2
 \ge c_S(\omega,0)-\frac{L^2}{8\lambda}.
\]
Letting \(\lambda\to\infty\) proves equality at that endpoint as well. Weak duality is immediate for every budget. \(\square\)

The support-function argument is standard convex analysis on a nonatomic domain. Its role here is to show that no additional unproved finite-filter restriction remains after translating the explicitly defined calibration budget. The pointwise optimization in (G4) remains a genuine nonconvex phase problem.

## Theorem 15. The exact all-channel calibration threshold for a zero infimum

For each frequency let
\[
 h_S(\omega)=\min\{q(a):a\in K,\ c_S(\omega,a)=0\},\tag{G6}
\]
with \(h_S=+\infty\) if the set is empty. If \(f(S(\omega))>0\) at any frequency, then \(W_S(E)>0\) for every finite budget, and even the unrestricted infimum is positive. Otherwise \(f(S)\equiv0\), \(h_S\) is bounded and measurable, and
\[
 \boxed{\ W_S(E)=0\quad\Longleftrightarrow\quad
 E\ge E_*(S):=\int h_S(\omega)d\nu.\ }\tag{G7}
\]
At any matrix \(A=S(\omega)\) with \(f(A)=0\), this pointwise critical energy is explicitly determined by its support graph. For every connected component \(V\), choose phases \(\psi_i\) satisfying
\[
 \psi_i-\psi_j=\arg A_{ij}\pmod\pi
\]
on its edges, possible exactly under the real-cycle condition of Proposition 6. Then
\[
 h_S(\omega)=2\sum_V\ 
 \min_{(k_i)\in\mathbb Z^V}
 \sum_{i\in V}\left(\psi_i+\pi k_i-
       \frac1{|V|}\sum_{j\in V}(\psi_j+\pi k_j)\right)^2.
 \tag{G8}
\]
Each minimum in (G8) can be computed by trying at most \(|V|\) circular cuts of the residues \(\psi_i\pmod\pi\). Thus the zero-infimum threshold requires a finite cycle check and finite circular-variance calculation at each frequency, even though evaluating the full positive value in growing dimension is difficult.

**Proof of the threshold.** If \(f(S)\) is positive somewhere, its continuity gives a positive integral and Theorem 13, equation (C3), gives the assertion. Now assume it vanishes everywhere. Each zero set in (G6) is nonempty compact and \(0\le h_S\le n\pi^2/2\). To verify measurability and the threshold without silently interchanging a constrained minimum and an integral, put
\[
 h_t(\omega)=\min_{a\in K}[q(a)+t c_S(\omega,a)]
 \quad(t>0).
\]
These functions are continuous in frequency, increase with \(t\), and are bounded above by \(h_S\). Compactness shows their pointwise limit is exactly \(h_S\): any limit point of minimizing actions as \(t\to\infty\) has zero cost and resource at least the minimum in (G6). Hence \(h_S\) is measurable and \(\int h_t\to\int h_S\).

If a sequence of feasible actions has cost tending to zero, then for every \(t\), \(E+tC\ge\int h_t\). First send \(C\to0\), then \(t\to\infty\), proving \(E\ge E_*\). Conversely choose pointwise minimizing, or uniformly near-minimizing, actions for \(h_t\). Their total costs are at most \((n\pi^2/2+o(1))/t\), and their total resources are at most \(E_*+o(1)\). They therefore give a point of \(\overline{\mathcal R}\) with resource at most \(E_*\) and zero cost. Theorem 14's exact closure argument gives \(W_S(E_*)=0\) when \(E_*>0\); if \(E_*=0\), its zero-resource argument gives \(\mathcal J(S)=0\) directly. This proves (G7), including equality. The zero value need not be attained by a finite response.

**Proof of the graph formula.** The transformed matrix is real precisely when each edge phase is removed modulo \(\pi\). On a connected component, all such real phase vectors are \(\psi_i+\pi k_i+c_V\). The continuous offsets \(c_V\) may be chosen independently on different support components. Minimizing the projected global squared norm over these offsets aligns all component means, so the minimum is the sum of their centered squared norms. This proves (G8); reducing and centering phases as in Theorem 14 ensures its global minimum has a representative in \(K\).

For completeness, a minimum over the integer lifts exists: fix one lift to zero in a component, use any candidate to bound the variance, and observe that this bounds all pairwise differences and hence leaves only finitely many remaining integer choices. For \(m=|V|\ge2\), an optimal set of real lifts must have range strictly less than \(\pi\). If its largest and smallest values differ by at least \(\pi\), at least one differs from their overall mean by at least \(\pi/2\). Shifting that extreme value by \(\pi\) toward the mean changes the centered sum of squares by
\[
 -2\pi|x_i-\bar x|+\pi^2(1-1/m)< 0,
\]
a contradiction. A configuration of lifts with range less than \(\pi\) is obtained by cutting the circle between two consecutive distinct residues and unwrapping into one length-\(\pi\) interval. There are at most \(m\) choices. Evaluate and center each to obtain the exact minimum; identical residues need not be split. A singleton has variance zero. The result is independent of the initial forest phases or their representatives. \(\square\)

The finite circular-cut assertion is an exact pointwise algebraic characterization, not a claim of polynomial bit-complexity for arbitrary real spectra or of a finite-sample confidence guarantee. The full frequency threshold is its integral. Classical cycle switching, integer phase lifting, circular variance, and nonatomic duality remain credited background mechanisms.
# 10. The complete two-channel calibration frontier

## Theorem 16. Exact two-channel inference under relative log-gain calibration

Let \(S\) be any continuous coercive \(2\times2\) real-process spectral matrix. Define
\[
 w(\omega)=\frac{2|S_{12}(\omega)|^2}
 {S_{11}(\omega)S_{22}(\omega)-|S_{12}(\omega)|^2}\ge0.
 \tag{C4}
\]
On the set where \(S_{12}\ne0\), choose the angle of \(S_{12}\) modulo \(\pi\) in \([-\pi/2,\pi/2]\), with an odd measurable choice \(\phi\). Choose values on the positive half-circle and reflect them; at a purely imaginary entry either endpoint representative is valid. Set \(\phi=0\) where \(S_{12}=0\). The weight \(w\) is even and bounded. Let
\[
 b_*^2=\int\phi^2\,d\nu.
 \tag{C5}
\]
For a strictly minimum-phase response pair define its relative log-gain ripple
\[
 \mathcal B(H)^2=
 \int\left(\log|h_1/h_2|-
       \int\log|h_1/h_2|\,d\nu\right)^2d\nu.
 \tag{C6}
\]
The centering removes a constant relative gain, which does not affect the source reversal rate. For \(b\ge0\), the exact calibrated source-rate infimum is
\[
 I_b(S):=\inf_{H\in\mathcal F_2^{\mathrm{mp}},\ \mathcal B(H)\le b}
 \mathcal J(H^{-1}SH^{-*})
 =V_S(b),
 \tag{C7}
\]
where
\[
 V_S(b)=\inf_{\substack{\theta\in L^2(\nu;\mathbb R)\text{ odd}\\
                         \|\theta\|_2\le b}}
 \int w\sin^2(\phi-\theta)\,d\nu.
 \tag{C8}
\]
The following give a complete scalar characterization, without a duality-gap assumption.

1. \(V_S(0)=\int w\sin^2\phi\,d\nu\). Also \(V_S(b)=0\) if and only if \(b\ge b_*\). This includes \(b_*=0\).
2. Suppose \(0< b< b_*\). For \(\lambda>0\) and \(x=|\phi|\), let \(u_\lambda(\omega)\) minimize
   \[
   w(\omega)\sin^2(x-u)+\lambda u^2,
   \qquad 0\le u\le x. \tag{C9}
   \]
   If \(w=0\) or \(x=0\), it is zero. If \(w>0\) and \(0< x< \pi/2\), it is the unique root in \((0,x)\) of
   \[
   \lambda u=\frac w2\sin(2(x-u)). \tag{C10}
   \]
   If \(x=\pi/2\), it is zero when \(\lambda\ge w\); otherwise it is the unique positive root of \(\lambda u=(w/2)\sin2u\).
   There is a unique \(\lambda\) with \(\int u_\lambda^2d\nu=b^2\), and
   \[
   V_S(b)=\int w\sin^2(x-u_\lambda)\,d\nu. \tag{C11}
   \]
3. Equivalently, writing the unrestricted real pointwise minimum below,
   \[
   V_S(b)=\sup_{\lambda\ge0}
   \left[\int\min_{v\in\mathbb R}
   \{w\sin^2(\phi-v)+\lambda v^2\}\,d\nu-\lambda b^2\right].
   \tag{C12}
   \]
   The formulas involve a scalar budget multiplier and scalar roots, not optimization over an unspecified filter family.

**Proof of the FIR/phase equivalence.** A direct inverse of a positive \(2\times2\) matrix gives
\[
 e(D S D^*)=w\sin^2(\arg S_{12}+\arg D_{11}-\arg D_{22}).
 \tag{C13}
\]
For \(D\) given by the inverse response phases, this becomes the integrand of (C8) with \(\theta=\arg h_1-\arg h_2\), the normalized analytic-log phase. Lemma 12 gives \(\mathcal B(H)=\|\theta\|_2\), proving one inequality.

For the reverse inequality when \(b>0\), take an admissible phase in (C8) whose cost approaches the infimum. Replace it, if necessary, by \((1-\epsilon)\theta\) to make its norm strictly below \(b\). The objective changes by at most \(\|w\|_\infty\epsilon\|\theta\|_2\), because \(\sin^2\) is 1-Lipschitz. Lemma 12 then supplies an actual zero-free real FIR \(h_1\), with \(h_2=1\), whose phase is close enough to retain the strict budget and approach the same cost. The exact observed spectrum is retained by defining the source through the inverse filter. For \(b=0\), (C1) forces \(\theta=0\) and constant responses attain the stated value. Hence (C7) holds, including budgets at the critical boundary by approximation from within.

**Proof of the scalar minimization.** Reducing any real phase \(v\) modulo \(\pi\) into \([-\pi/2,\pi/2]\) preserves the cost and does not increase its square. When \(\phi=x\ge0\), replacing a negative representative by its absolute value cannot increase cost because
\[
 \sin^2(x+q)-\sin^2(x-q)=\sin(2x)\sin(2q)\ge0
 \quad(0\le x,q\le\pi/2).
\]
Clipping that absolute value to \([0,x]\) decreases its square and, when clipping occurs, gives zero cost. Reflection deals with \(\phi< 0\). Thus an optimal choice can always be taken with the sign of \(\phi\) and magnitude in \([0,x]\). This pointwise projection preserves oddness when the choice is made on the positive half-circle and reflected.

For \(0< x< \pi/2\) and \(w>0\), half the derivative of the objective in (C9) is
\[
 g(u)=\lambda u-\frac w2\sin2(x-u),\quad
 g'(u)=\lambda+w\cos2(x-u),\quad
 g''(u)=2w\sin2(x-u)\ge0.
\]
Since \(g(0)< 0< g(x)\) and \(g'\) is nondecreasing, there is exactly one zero and the objective decreases then increases. This proves the global, rather than merely stationary, characterization. For \(x=\pi/2\), the derivative is \(2\lambda u-w\sin2u\); the strict decrease of \(\sin(2u)/(2u)\) on \((0,\pi/2)\) gives the endpoint rule. The zero cases are immediate.

The selected minimizer is measurable (it is the unique nonnegative minimizer of a continuous scalar objective with measurable parameters), tends to \(x\) as \(\lambda\downarrow0\) wherever \(w>0\), and tends to zero as \(\lambda\to\infty\). It is continuous in \(\lambda>0\), including the \(x=\pi/2,\lambda=w\) threshold. Dominated convergence proves continuity and the limiting values of \(B(\lambda)^2:=\int u_\lambda^2d\nu\). Comparison of two minimization inequalities proves that \(u_\lambda\) is nonincreasing in \(\lambda\); where it is positive the stationarity equation makes the decrease strict. Therefore \(B\) is strictly decreasing on its positive range. The intermediate value theorem yields the unique multiplier for \(0< b< b_*\).

Let \(\theta_\lambda=\operatorname{sgn}(\phi)u_\lambda\), choosing the already specified sign at endpoint phases. Pointwise optimality implies, for every feasible \(\theta\),
\[
 \int w\sin^2(\phi-\theta)\,d\nu+\lambda\|\theta\|_2^2
 \ge \int w\sin^2(\phi-\theta_\lambda)\,d\nu+\lambda b^2.
\]
Consequently \(\theta_\lambda\) globally minimizes (C8). Its residual cost is strictly positive when \(b< b_*\), since it differs from \(\phi\) on a positive-measure set with positive \(w\). For \(b\ge b_*\), choose \(\theta=\phi\) to get zero. This establishes the exact threshold.

The multiplier inequality gives weak duality for (C12), and the just-constructed feasible optimizer gives equality for \(0< b< b_*\). For \(b\ge b_*\) use \(\lambda=0\). At \(b=0\), the pointwise minimum converges to \(w\sin^2\phi\) as \(\lambda\to\infty\), dominated by that integrable function, completing the endpoint. \(\square\)

The budget is an imposed calibration condition. It is not inferred from the observed autospectra alone. In particular, known unit observed autospectra do not give known source autospectra. The theorem does not assert that the relaxed phase optimizer itself is a finite-order filter.

## Theorem 17. Closed delay-family frontier and a sharp positive-certificate threshold

For \(0< r< 1\) and any integer \(k\ge1\), take
\[
 S_{r,k}(\omega)=
 \begin{pmatrix}1&r e^{ik\omega}\\r e^{-ik\omega}&1\end{pmatrix}.
 \tag{C14}
\]
Then
\[
 I_b(S_{r,k})=\frac{2r^2}{1-r^2}\,v(b),
 \quad b_0=\frac1{\sqrt8},\quad b_*=\frac\pi{\sqrt{12}},
 \tag{C15}
\]
independently of \(k\), with the exact branches
\[
 v(b)=\frac12-\frac b{\sqrt2}\quad(0\le b\le b_0),
 \qquad v(b)=0\quad(b\ge b_*).
 \tag{C16}
\]
For \(b_0< b< b_*\), there is a unique \(t\in(0,\pi/2)\) with the following parameters:
\[
 a=\pi/2-t,\quad \lambda=\frac{\sin(2t)}{2t},
\]
\[
 b^2=\frac1{2\pi\lambda^2}
 \left[\frac a2-\frac{\sin4a}{8}
              +\frac{\sin^3(2a)}{6\lambda}\right],
 \tag{C17}
\]
and
\[
 v(b)=\frac2\pi\left[
 \frac a2-\frac{\sin2a}{4}
 +\frac1\lambda\left(\frac{\sin2a}{4}
                   -\frac a4-\frac{\sin4a}{16}\right)\right].
 \tag{C18}
\]
The source-rate lower bound is positive exactly for \(b< b_*\). At and above \(b_*\) its zero value is an infimum and is not attained by any admissible finite FIR pair. In addition,
\[
 v(b)\sim(b_*-b)^2\quad\text{as }b\uparrow b_*.
 \tag{C19}
\]

**Proof.** The weight in (C4) is the constant \(2r^2/(1-r^2)\), and the absolute phase \(|\phi|\) of \(k\omega\) modulo \(\pi\) is uniformly distributed on \([0,\pi/2]\). Thus the phase problem is independent of \(k\). Dividing by the constant weight reduces the pointwise stationarity equation to \(\lambda u=\tfrac12\sin2(x-u)\). Its multiplier is rescaled accordingly; no physical budget changes.

Put \(y=x-u\). Along the globally minimizing branch,
\[
 u=\frac{\sin2y}{2\lambda},\qquad
 x=y+\frac{\sin2y}{2\lambda},\qquad
 dx=\left(1+\frac{\cos2y}{\lambda}\right)dy.\tag{C20}
\]
For \(\lambda\ge1\) this maps \([0,\pi/2]\) increasingly onto itself, with only an endpoint zero derivative when \(\lambda=1\). Integration gives
\[
 b^2=\frac2\pi\int_0^{\pi/2}
 \frac{\sin^2(2y)}{4\lambda^2}
       \left(1+\frac{\cos2y}{\lambda}\right)dy
 =\frac1{8\lambda^2},
\]
\[
 v=\frac2\pi\int_0^{\pi/2}\sin^2y
       \left(1+\frac{\cos2y}{\lambda}\right)dy
 =\frac12-\frac1{4\lambda}.
\]
This proves (C16)'s first branch and \(b_0\).

For \(0< \lambda< 1\), the endpoint phase \(x=\pi/2\) has positive optimizer \(t\), with \(\lambda=\sin2t/(2t)\), so the upper residual is \(a=\pi/2-t\). The derivative in (C20) is positive on \([0,a]\). It suffices to check its endpoint: \(\cos2a=-\cos2t\) and \(\sin2t>2t\cos2t\) for \(0< t< \pi/2\), with the latter immediate when \(\cos2t\le0\) and otherwise following by differentiation. The same two integrals truncated at \(a\) yield (C17)–(C18). Theorem 16 proves that the budget is strictly monotone with the multiplier and hence uniquely determines \(t\). As \(\lambda\downarrow0\), \(u(x)\to x\), giving \(b_*^2=(2/\pi)\int_0^{\pi/2}x^2dx=\pi^2/12\).

If a finite minimum-phase pair attained zero, its continuous unwrapped relative phase would satisfy \(k\omega-\theta(\omega)\in\pi\mathbb Z\) everywhere, since the integrand is continuous and nonnegative. The integer would be constant on the connected interval, forcing \(\theta(\omega)=k\omega-c\). But the normalized analytic-log phase of a real zero-free polynomial quotient is zero at both \(\omega=0\) and \(\omega=\pi\): the quotient is positive on the real segment \([-1,1]\) and its normalized log is real there. This contradicts \(k\ge1\). Therefore no finite response attains the zero infimum.

For the asymptotic, along the selected branch \(0\le y\le a\to0\). Uniformly in \(x\in[0,\pi/2]\), equation (C20) gives
\[
 y=\lambda x+O(\lambda^2),\qquad
 u=x-\lambda x+O(\lambda^2).
\]
One can see the uniform remainder by \(a=O(\lambda)\), following from \(\lambda=\sin2t/(2t)\) at \(t\uparrow\pi/2\), then using \(\sin2y=2y+O(y^3)\). Therefore
\[
 b^2=b_*^2-2\lambda b_*^2+O(\lambda^2),\qquad
 v=\lambda^2 b_*^2+O(\lambda^3).
\]
It follows that \(b_*-b=\lambda b_*+O(\lambda^2)\), proving (C19). \(\square\)

The independence of \(k\) in (C15) relies on allowing filter degree to grow. It is not a fixed-latency or fixed-hardware guarantee. The critical number measures an RMS natural-log relative-amplitude ripple, not a pointwise amplitude ratio or a decibel bound. For example, when \(r=1/2\) and \(b=1/4\), the exact forced source rate is
\[
 I_{1/4}(S_{1/2,k})=\frac13-\frac1{6\sqrt2}>0,
\]
whereas \(b\ge\pi/\sqrt{12}\) permits rates approaching zero with stable causal inverse responses.
# 11. Exact cost realization and sparse spectral hardness

Write \(d\) for the channel count in this section. The Hadamard product \(M(C)=C\circ C^{-1}\) has no conjugation; it is not the real relative-gain array \(C\circ(C^{-1})^T\). Exact local cost realization and rational computational hardness are separate results with separate proofs.

## 11.1. Exact realization of every off-diagonal cost direction

### Theorem 18: exact local cost realization

Let \(Q\) be any Hermitian \(d\times d\) matrix with zero diagonal. Let
\(E=\{(i,j):i< j,\ Q_{ij}\ne0\}\). There are \(t_0>0\) and a real-analytic Hermitian
matrix function \(A(t)\), \(|t|< t_0\), such that

\[
 A(t)_{ii}=0,\quad A(t)_{ij}=0\quad (i< j,\ (i,j)\notin E),
 \qquad C(t)=I+tA(t)\succ0,
\]

and, for every off-diagonal entry,

\[
 \boxed{M(C(t))_{ij}=t^2Q_{ij}.}
 \tag{U1}
\]

For sufficiently small nonzero \(t\), every entry on \(E\) in \(C(t)\) is nonzero;
thus the support is exactly preserved. Also \(\operatorname{diag}C(t)=\mathbf1\) and \(C(t)\to I\).
Consequently the realizations can lie in any specified operator-norm
neighborhood of independence.

#### Proof

For each upper-triangular edge, choose either nonzero complex square root

\[
 (A_0)_{ij}^2=-Q_{ij},
\]

and put \((A_0)_{ji}=\overline{(A_0)_{ij}}\), zero elsewhere including the diagonal.
This is Hermitian. Work in the real vector space \(V_E\) of Hermitian matrices
supported on \(E\) with zero diagonal, using the real and imaginary parts of
the upper-triangular entries as coordinates.

For \(t\ne 0\), define the upper-triangular-coordinate map

\[
 \Phi(t,A)_{ij}
 =t^{-2}(I+tA)_{ij}((I+tA)^{-1})_{ij}.
\]

Near \((0,A_0)\), inversion and the Neumann expansion give

\[
 \Phi(t,A)_{ij}
 =-A_{ij}^{\,2}+t A_{ij}(A^2)_{ij}-t^2A_{ij}(A^3)_{ij}+\cdots.
 \tag{U2}
\]

The apparent singularity is removable, and this is a real-analytic map
at \(t=0\) with \(\Phi(0,A_0)=Q|_E\). Its derivative with respect to \(A\) at that point is

\[
 [D_A\Phi(0,A_0)B]_{ij}=-2(A_0)_{ij}B_{ij}.
 \tag{U3}
\]

Each coordinate block is multiplication by a nonzero complex number, hence
an invertible two-dimensional real-linear map. The real-analytic implicit
function theorem produces a real-analytic \(A(t)\) with \(A(0)=A_0\) and
\(\Phi(t,A(t))=Q|_E\). Entries outside \(E\) vanish in \(C(t)\) and hence in \(M(C(t))\)
exactly, even though the inverse of \(C(t)\) need not be sparse. Continuity
keeps the active entries nonzero and \(I+tA(t)\) positive definite after
shrinking \(t_0\). This proves every assertion. For \(Q=0\), take \(C(t)=I\).
\(\square\)

The statement does **not** prescribe the diagonal of \(M(C(t))\), nor assert
that \(C \mapsto  M(C)\) has an invertible derivative at the identity. It realizes
each prescribed cost direction by a branch after dividing out \(t^2\).

### Corollary 19: exact preservation of the entire phase problem

Define

\[
 a(t)=\frac12\left(\sum_i M(C(t))_{ii}-d\right),\qquad
 \mu(Q)=\min_{|z_i|=1}z^*Qz.
\]

Then

\[
 f(C(t))=a(t)+\frac{t^2}{2}\mu(Q).
 \tag{U4}
\]

Indeed, the diagonal part contributes the same value for every unit-modulus
vector. A nonzero diagonal in an initially supplied Hermitian objective
can be subtracted first, as its trace is also constant on the torus.

### Corollary 20: every strict convex outer approximation fails arbitrarily near independence

Let

\[
 \mathcal K_d=\operatorname{conv}\{zz^*: |z_i|=1\}.
\]

Let \(R\) be a compact convex set of Hermitian matrices with diagonal one and
\(\mathcal K_d\subseteq R\). Define

\[
 \ell_R(C)=\frac12\left(\min_{X\in R}\operatorname{tr}(M(C)X)-d\right).
\]

For any \(\rho >0\), the following are equivalent:

* \(\ell_R(C)=f(C)\) for every positive-definite correlation matrix satisfying
  \(\|C-I\|_2< \rho\);
* \(R=\mathcal K_d\).

The reverse implication is immediate. If \(R\) is strictly larger, strict
separation of a point in \(R\setminus\mathcal K_d\) supplies a Hermitian functional \(Q\) with

\[
 \min_{X\in R}\operatorname{tr}(QX)
 < \min_{X\in\mathcal K_d}\operatorname{tr}(QX).
\]

Subtracting the diagonal of \(Q\) does not affect the gap. Apply Theorem 18
and (U4); the exact gap is \(t^2/2\) times the displayed positive gap. Choose
\(t\) small enough to meet the given neighborhood. \(\square\)

This includes arbitrary data-independent compact convex relaxations on
the pair-correlation matrix, rather than only the first semidefinite
relaxation. It does not rule out instance-dependent algorithms, useful
approximations, special sparse tractable classes, or data-dependent cuts.

## 11.2. Lemma 21. A dimension-explicit perturbation bound

The following independent estimate will make the rational reduction robust.
Let \(A=A^*\), \(A_{ii}=0\), and let

\[
 r\ge \max_i\sum_j |A_{ij}|.
\]

Define

\[
 L(A)=\operatorname{diag}((A^2)_{11},\ldots,(A^2)_{dd})-A\circ A.
\]

The diagonal of \(A\circ A\) is zero, so \(L(A)_{ii}=\sum_j|A_{ij}|^2\).
For real \(t\) with \(|t|r< 1\), put \(C(t)=I+tA\). Then

\[
 M(C(t))=I+t^2L(A)+R(t),\qquad
 \boxed{\|R(t)\|_2\le\frac{2|t|^3r^3}{1-|t|r}.}
 \tag{P1}
\]

To prove this, expand

\[
 C(t)^{-1}=I-tA+t^2A^2+T(t),\quad
 \|T(t)\|_2\le\frac{|t|^3r^3}{1-|t|r}.
\]

The diagonal error is \(T_{ii}\). The off-diagonal error is
\(t^3A_{ij}(A^2)_{ij}+tA_{ij}T_{ij}\). For any row its absolute sum is at most

\[
 \|T\|_2+|t|^3r^3+|t|r\|T\|_2
 =\frac{2|t|^3r^3}{1-|t|r}.
\]

The error is Hermitian, so its operator norm is bounded by this maximum
absolute row sum. This proves (P1). Since every torus vector has norm
\(\sqrt d\), taking minima changes the objective by at most \(d\|R\|_2\) and gives

\[
 \boxed{\left|f(I+tA)-\frac{t^2}{2}\min_{|z_i|=1}z^*L(A)z\right|
 \le\frac{d|t|^3r^3}{1-|t|r}.}
 \tag{P2}
\]

This lemma is valid for both signs of \(t\); the leading cost is quadratic.
For arbitrary \(A\), \(L(A)\) is a sum of positive-semidefinite edge terms,
which is consistent with the classical inequality \(M(C) \succeq  I\).

## 11.3. Robust graph-colouring encoding

Let \(G=(V,E)\) be a simple graph with \(n\ge 2\) vertices and \(m\) edges. Add one
new vertex \(a_e\) for each edge \(e=\{u,v\}\). The resulting graph \(H\) has
\(d=n+m\) vertices and a triangle \((u,v,a_e)\) for each original edge. Its
edges are precisely the three pairs in each such triangle; no pair is
duplicated.

Let \(b_e\) be the \(d\)-vector which is one at \(u,v,a_e\) and zero elsewhere,
and put

\[
 Q=\sum_{e\in E}b_eb_e^T,
 \qquad F_G(z)=z^*Qz
 =\sum_{e=\{u,v\}}|z_u+z_v+z_{a_e}|^2,
 \qquad\mu_G=\min_{|z_i|=1}F_G(z).
 \tag{T1}
\]

Thus \(Q\) is an integer real positive-semidefinite matrix, with off-diagonal
entries zero or one, diagonal \(\deg_G(v)\) at an original vertex and one
at an added vertex, and \(\operatorname{tr}Q=3m\).

### Lemma 22: an explicit gap

\[
 G\text{ is 3-colourable}\Longrightarrow\mu_G=0,
 \qquad
 G\text{ is not 3-colourable}\Longrightarrow
 \mu_G\ge\frac1{64n^2}.
 \tag{T2}
\]

For the first assertion, use the three complex cube roots of unity for
the original vertex colours and give \(a_e\) the unique third colour.
Every triangle sum then vanishes.

For the second assertion it suffices to prove that
\(F_G(z)\le 1/(64n^2)\) yields a proper colouring. Set \(\eta =1/(8n)\).
Every triangle residual has modulus at most \(\eta\). For an original edge,
write \(q=z_v/z_u\). Since \(z_a/z_u\) has modulus one, the reverse triangle
inequality gives

\[
 \big||1+q|-1\big|\le\eta.
\]

Let \(\zeta=\exp(2\pi i/3)\). Because \(|1+q|\le 2\),

\[
 |(q-\zeta)(q-\zeta^2)|
 =|q^2+q+1|
 =\big||1+q|^2-1\big|\le3\eta.
\]

The two roots are separated by \(\sqrt3\); therefore at least one factor has
modulus at least \(\sqrt3/2\), and the other has modulus at most
\(2\sqrt3\eta< 4\eta\). Thus on each edge, \(z_v/z_u\) is within \(4\eta\) of one of
\(\zeta ,\zeta ^2\).

Choose a spanning tree in each component. Fix a root colour zero and
propagate the selected increment \(1\) or \(2\) along its tree edges.
For a vertex at tree distance \(l\), multiplication of unit-modulus factors
and the telescoping-product estimate imply

\[
 |z_v/z_{\rm root}-\zeta^{c(v)}|\le4l\eta.
\]

If the colours on some original edge \(uv\) were equal, this would imply
\(|z_v/z_u-1|\le 8(n-1)\eta\). The same ratio is within \(4\eta\) of \(\zeta\) or \(\zeta ^2\), so

\[
 \sqrt3\le[8(n-1)+4]\eta
 =1-\frac1{2n}< 1,
\]

a contradiction. The propagated colouring is therefore proper. The
minimum is attained on the compact torus, completing (T2). In fact the
uncolourable lower inequality can be made strict, but the weak version
is the only one needed. \(\square\)

**Attribution.** The use of equilateral triangle phase gadgets and robust
propagation is established methodology, not claimed here as a new general
hardness technique. In particular, Kallaugher–Parekh–Thompson–Wang–Yirka [14, Lemma 23] uses an edge-to-triangle construction and circle
rounding for an unsquared-distance objective. The short proof above fixes
the exact squared-residual normalization and constants required for the
present covariance embedding. Generic continuous complex quadratic
hardness was already proved by Zhang–Huang [13]. The incremental claim here is
the restricted covariance-derived objective and the legitimate sparse
real-spectrum realization.

## 11.4. An explicit rational correlation matrix and a real spectrum

Number the vertices of \(H\). Let \(K\) be the real skew-symmetric matrix
whose \(ij\) entry is one for \(i< j\) on an edge of \(H\), minus one for the
transposed entry, and zero otherwise. Set

\[
 A=iK.
\]

This is Hermitian, has zero diagonal, and all its nonzero entries are
\(\pm i\). The graph of its off-diagonal support is exactly \(H\). Write
\(D=\operatorname{diag}(Q)\). Since a vertex belongs to \(Q_{ii}\) edge-triangles and has
\(2Q_{ii}\) neighbors in \(H\), direct entrywise calculation gives

\[
 \operatorname{diag}(A^2)=2D,\qquad
 -A\circ A=Q-D,
 \qquad\boxed{L(A)=Q+D.}
 \tag{S1}
\]

It follows that

\[
 \min_{|z_i|=1}z^*L(A)z=\mu_G+3m.
 \tag{S2}
\]

For a positive rational \(\varepsilon\) with \(\varepsilon r< 1\), define the observed spectrum

\[
 \boxed{S_G(\omega)=I+\varepsilon\sin\omega\,A.}
 \tag{S3}
\]

It is Hermitian, continuous, positive definite, and satisfies
\(S_G(-\omega)=\overline{S_G(\omega)}\) because \(A\) is purely imaginary. It is specified by
the finite **real rational** covariance coefficients

\[
 S_G(\omega)=I+\frac\varepsilon2K(e^{i\omega}-e^{-i\omega}).
 \tag{S4}
\]

Thus all covariance lags except \(0,\pm 1\) vanish, and the lag-zero covariance
is \(I\). In particular, each observed channel is unit-variance white
Gaussian, and distinct channels are independent at the same time. These
properties do not assert that the vector process is first-order Markov.

The causal sharpness theorem applies, giving

\[
 \mathcal I(S_G)=\frac1{2\pi}\int_{-\pi}^{\pi}f(S_G(\omega))\,d\omega.
\]

Apply (P2), use (S2), and use the mean \(\int\sin^2\omega\,d\nu=1/2\). If \(\varepsilon r\le 1/2\), then

\[
 \boxed{\left|\mathcal I(S_G)-\frac{\varepsilon^2}{4}(\mu_G+3m)\right|
 \le2d\varepsilon^3r^3.}
 \tag{S5}
\]

We only used \(\int|\sin\omega|^3d\nu\le1\), so no numerical approximation to \(\pi\) is
present in the threshold construction.

## 11.5. Sparse planar hardness with polynomial bit complexity

Garey–Johnson–Stockmeyer [15, Theorem 2.3 and preceding reductions] establishes NP-completeness of 3-colourability for
planar graphs of maximum degree four. 
Restrict \(G\) to that class. Then \(m\le 2n\), \(d\le 3n\), and \(H\) has maximum
degree at most eight. Adding the third vertex of each triangle inside a
small neighborhood of its old edge preserves planarity. Therefore \(A\)
has maximum absolute row sum at most \(r=8\).

Fix any rational \(0< \rho \le 1/2\), independently of the graph size, and set

\[
 \varepsilon=\frac{\rho}{2^{20}dn^2},\quad
 g=\frac1{64n^2},\quad
 a=\frac{3m\varepsilon^2}{4},\quad
 b=\frac{\varepsilon^2}{1024n^2}.
 \tag{H1}
\]

All these numbers are rational and can be constructed with polynomially
many bit operations. The zero-lag Fourier coefficient is \(I\). Every nonzero scalar entry in either lag-\(\pm1\) coefficient is \(\pm\varepsilon/2\), and there are only linearly many nonzero scalar coefficients in total.

The spectrum satisfies

\[
 \|S_G(\omega)-I\|_2\le8\varepsilon< \rho,
 \qquad (1-\rho)I\preceq S_G(\omega)\preceq(1+\rho)I.
 \tag{H2}
\]

In particular, \(\varepsilon r< 1/2\). The right side of (S5) is
\(1024 d \varepsilon ^3\), which is at most \(b\), since
\(2^{20}dn^2\varepsilon=\rho\le1\).
Combining (T2) and (S5) gives the two disjoint cases

\[
 \begin{aligned}
 G\text{ 3-colourable}:&\quad \mathcal I(S_G)\le a+b,\\
 G\text{ not 3-colourable}:&\quad \mathcal I(S_G)\ge a+3b.
 \end{aligned}
 \tag{H3}
\]

An approximation to the rate with absolute error at most \(b/2\) decides
which case holds by comparison with the rational threshold \(a+2b\).
Because \(n\le d\), a uniform accuracy requirement depending only on the
channel count which is sufficient for this is

\[
 \boxed{\tau_d=\frac{\rho^2}{2^{51}d^8}
 \le \frac b2
 =\frac{\rho^2}{2^{51}d^2n^6}.}
 \tag{H4}
\]

### Theorem 23: restricted integrated-rate approximation is NP-hard

For any fixed positive rational \(\rho \le 1/2\), approximating the least compatible
Gaussian source time-reversal rate \(\mathcal I(S)\) to absolute error \(\tau _d\) in (H4)
is NP-hard even under all the following promises:

* the input is a degree-one matrix trigonometric polynomial specified by
  real rational Fourier coefficients;
* its zero-lag covariance is \(I\) and every channel has flat unit
  autospectrum;
* its eigenvalues lie in \([1-\rho ,1+\rho ]\) for every frequency;
* its cross-channel support graph is planar with maximum degree eight;
* the source/filter class is exactly the arbitrary finite-order
  causal real FIR class.

Indeed, the map above is a polynomial-time reduction from the stated
3-colourability problem. The construction has \(d=n+m=O(n)\) and coefficient
bit length \(O(\log n)\) for fixed \(\rho\). Thresholds also have polynomial bit
length; an algorithm attaining (H4) on this promised class would decide
every input to the NP-complete source problem. \(\square\)

For a version not invoking bounded-degree planar 3-colourability, take
arbitrary simple graphs, use \(r=2n\), \(\varepsilon=\rho/(2^{14}dn^5)\), and obtain the
weaker uniform accuracy \(\rho^2/(2^{39}d^{14})\). The same proof otherwise applies.

## 11.6. Interpretation and boundaries that must remain explicit

1. This is hardness of the **numerical positive optimum**, not hardness
   of deciding whether \(f=0\). The exact zero-cycle test of Proposition 6 remains
   simple. In the reduction the positive offset \(3m \varepsilon ^2/4\) matters;
   colourable inputs do not generally have zero irreversibility.
2. This is not NP-hardness in a fixed dimension of four. Four is the first
   possible strict first-SDP gap; hardness here concerns increasing channel
   count at an explicit inverse-polynomial precision.
3. The theorem does not rule out constant-absolute-precision or constant-
   factor approximation, typical-case efficiency, structured exact
   algorithms, or scientifically useful lower certificates.
4. The precision exponent and constants are deliberately conservative.
   There is no claim of sharp approximation hardness or an optimal degree
   threshold for sparse correlation graphs.
5. The exact local realization theorem supplies analytic matrices, while
   the complexity reduction supplies rational Fourier data independently.
   It would be incorrect to use an unquantified implicit-function theorem
   as a polynomial-time reduction.
6. \(S_G\) specifies a legitimate real stationary Gaussian process. Its
   coefficient matrix is not used as a constant complex spectrum on the
   whole circle. The sine factor is essential to conjugate symmetry.
7. The no-go result for convex outer approximations is about uniform exact
   support functions on a fixed compact relaxation of the correlation
   body. It does not outlaw problem-specific reformulations or stronger
   hierarchies whose feasible body ultimately equals the true body.
8. No inference of physical heat production, unknown reversal parity,
   nonlinear sources, empirical sample complexity, or channel mixing is
   made by these computations.

# 12. Reproduction, scope and unresolved questions

The accompanying scripts check the matrix formulas, the independent graph identities, rational remainder and separation constants, scalar global minima and two coordinates for the calibration integrals. They also compare the circular-cut threshold with finite integer-lift searches and test actual minimum-phase polynomial approximants with exact rational nonvanishing bounds. These are implementation diagnostics and finite checks. General statements rely on the written proofs; a floating-point optimizer is never used as a universal certificate or a hardness proof.

The uncalibrated and calibrated equalities are infima over unbounded finite response orders. They do not supply a given filter order, bounded group delay, uniform peak gain or a prescribed physiological kernel. The gain budget is a centered squared natural-log amplitude resource, not a pointwise gain ratio. A positive calibrated bound assumes that prior resource constraint is true. The full zero-rate threshold is its pointwise circular-lattice quantity integrated over frequency; no finite sample access model or sample complexity claim is made.

The NP-hardness theorem concerns a growing channel count and the explicit inverse-polynomial absolute accuracy in (H4). It does not concern a fixed four-channel problem, a constant additive accuracy, a constant-factor approximation, typical instances, or the easy zero-cycle decision. The positive baseline in the reduction is essential. Exact analytic cost realization alone provides no rational bit complexity, which is why the separate real rational Fourier construction is required.

Singular spectra, channel mixing, aliases, unknown reversal parity, non-Gaussian sources, nonlinear observations and empirical calibration error remain outside this paper. In particular, path relative entropy is not automatically heat dissipation. The results use a specified observation class and do not infer a neural causal mechanism.

This manuscript contains complete written arguments and finite reproducible diagnostics. It has not been externally peer reviewed, and its statements have not yet been verified by the Lean kernel.

# Appendix A. A direct finite-window proof of the Gaussian reversal-rate identity

This appendix expands the standard rate identity used in Proposition 1. It is a self-contained route through matrix Toeplitz approximation once the familiar finite-dimensional Gaussian divergence formula and Gaussian process existence theorem are admitted. It is not counted as a new spectral-entropy result.

For a continuous matrix symbol \(F\), let \(T_N(F)\) be its \(nN\times nN\) block Toeplitz matrix. The \((j,k)\) block is the \((j-k)\)-th Fourier coefficient, for \(0\le j,k< N\). Write \(\|\cdot\|_F\) for Frobenius norm.

First,
\[
 \|T_N(F)\|_2\le\|F\|_\infty.
 \tag{A.1}
\]
Indeed, represent block vectors by vector-valued trigonometric polynomials. The bilinear form of the Toeplitz matrix is the integral of one polynomial against \(F\) times the other. Cauchy-Schwarz and Parseval give (A.1). In particular, if \(F(\omega)\succeq mI\), then \(T_N(F)\succeq mI\).

For two continuous matrix symbols \(F,G\),
\[
 \frac{\|T_N(F)T_N(G)-T_N(FG)\|_F}{\sqrt N}\longrightarrow0.
 \tag{A.2}
\]
For trigonometric polynomials this follows directly from finite convolution: outside a fixed number of boundary block rows, the truncated matrix product equals the full convolution. The boundary error has uniformly bounded operator norm and bounded rank, so its Frobenius norm is \(O(1)\). For general continuous symbols, approximate each uniformly by a trigonometric polynomial. Equation (A.1) bounds the product error uniformly in operator norm by a constant times the approximation error. Since any \(nN\times nN\) matrix has Frobenius norm at most \(\sqrt{nN}\) times its operator norm, the limsup of the normalized error in (A.2) can be made arbitrarily small. This proves (A.2) in the indicated order of limits.

Apply (A.2) with \(F\) continuous coercive and \(G=F^{-1}\). Multiplication by the uniformly bounded inverse of \(T_N(F)\) gives
\[
 \frac{\|T_N(F)^{-1}-T_N(F^{-1})\|_F}{\sqrt N}\longrightarrow0.
 \tag{A.3}
\]
For another continuous symbol \(B\), normalized Frobenius Cauchy-Schwarz and (A.1)–(A.3) imply
\[
 \frac1N\operatorname{tr}(T_N(F)^{-1}T_N(B))
 \longrightarrow
 \frac1{2\pi}\int_{-\pi}^{\pi}\operatorname{tr}(F^{-1}B)\,d\omega.
 \tag{A.4}
\]
To finish this step explicitly, replace \(T_N(F)^{-1}\) by \(T_N(F^{-1})\) using (A.3), and replace the remaining product by \(T_N(F^{-1}B)\) using (A.2). Both normalized trace errors vanish since
\(|\operatorname{tr}R|\le\sqrt{nN}\|R\|_F\). The diagonal blocks of \(T_N(F^{-1}B)\) are all its zeroth Fourier coefficient, which gives the integral in (A.4).

Now let \(\Gamma_N=T_N(S)\) be the real covariance matrix of \(N\) consecutive observations. Reversing their order is a real block permutation \(J_N\), so
\[
 \Gamma_N^{\rm rev}=J_N\Gamma_N J_N^T=T_N(S^T),\qquad
 \det\Gamma_N^{\rm rev}=\det\Gamma_N.
 \tag{A.5}
\]
The finite-dimensional Gaussian divergence therefore has no logarithmic determinant term:
\[
 D_N=\frac12\left\{
 \operatorname{tr}[(\Gamma_N^{\rm rev})^{-1}\Gamma_N]-nN
 \right\}.
 \tag{A.6}
\]
Use (A.4) with \(F=S^T\) and \(B=S\), then divide (A.6) by \(N\). The limit is exactly (2.2). This argument keeps the actual finite-window reversal and needs no uniform limit across different compatible source models.

Finally, the existence assertions used in Theorem 2 have their usual meaning. Fourier coefficients of a continuous conjugate-symmetric positive matrix density form a real positive-definite covariance kernel on \(\mathbb Z\). The centered Gaussian finite-dimensional laws with that kernel are consistent. The Gaussian process extension theorem produces a real stationary process with those marginals. Applying a real FIR filter transforms its covariance by \(S\mapsto HSH^*\). Thus the construction in Theorem 2 supplies actual Gaussian laws, not merely formal matrix-valued functions.



# References

[1] A. Ferrante, C. Masiero and M. Pavon, "Time and Spectral Domain Relative Entropy: A New Approach to Multivariate Spectral Estimation," *IEEE Transactions on Automatic Control* **57**(10), 2561–2575 (2012). DOI: [10.1109/TAC.2012.2190153](https://doi.org/10.1109/TAC.2012.2190153). Author manuscript: [arXiv:1103.5602v2](https://arxiv.org/abs/1103.5602v2), Theorem 2.2.

[2] D. S. Seara, B. B. Machta and M. P. Murrell, "Irreversibility in dynamical phases and transitions," *Nature Communications* **12**, 392 (2021). DOI: [10.1038/s41467-020-20281-2](https://doi.org/10.1038/s41467-020-20281-2). Author manuscript: [arXiv:1911.10696](https://arxiv.org/abs/1911.10696).

[3] C. R. Johnson, "Partitioned and Hadamard Product Matrix Inequalities," *Journal of Research of the National Bureau of Standards* **83**(6), 585–591 (1978). DOI: [10.6028/jres.083.039](https://doi.org/10.6028/jres.083.039).

[4] C.-K. Li and B.-S. Tam, "A Note on Extreme Correlation Matrices," *SIAM Journal on Matrix Analysis and Applications* **15**(3), 903–908 (1994). DOI: [10.1137/S0895479892240683](https://doi.org/10.1137/S0895479892240683).

[5] M. Kadyan and B. Bhattacharjya, "Switching equivalence of Hermitian adjacency matrices of mixed graphs," *Australasian Journal of Combinatorics* **85**(3), 228–247 (2023). [Publisher PDF](https://ajc.maths.uq.edu.au/pdf/85/ajc_v85_p228.pdf), Theorem 2.2 and Corollary 2.5.

[6] C. L. Carilli, B. Nikolic, N. Thyagarajan and K. Gale-Sides, "H I 21-cm Cosmology and the Bispectrum: Closure Diagnostics in Massively Redundant Interferometric Arrays," *Radio Science* **53**(6), 845–865 (2018). DOI: [10.1029/2018RS006537](https://doi.org/10.1029/2018RS006537).

[7] "Temporal irreversibility of neural dynamics as a signature of consciousness," *Cerebral Cortex* **33**(5), 1856–1865 (2023). DOI: [10.1093/cercor/bhac177](https://doi.org/10.1093/cercor/bhac177).

[8] Y. Bi and V. D. Calhoun, "Cross-Spectral Witness for Hidden Nonequilibrium Beyond the Scalar Ceiling," [arXiv:2604.03775v3](https://arxiv.org/abs/2604.03775v3) (2026). Preprint; comparison uses the version-3 observation model, coherence witness, and Appendix J.

[9] Z. Xu, "Phase calibration for fixed spectral measurements: reversibility and rate bounds under two-branch aliasing," Zenodo, version 4 (20 November 2026; manuscript dated 19 November). DOI: [10.5281/zenodo.24393202](https://doi.org/10.5281/zenodo.24393202). Version 4 was inspected in the earlier comparison; its full text was not re-fetched for this continuation. Earlier version 2 was titled "Calibration thresholds for Gaussian spectral irreversibility under two-branch aliasing," DOI: 10.5281/zenodo.23641419.

[10] T. Schwarz, A. B. Kolomeisky and A. Godec, "Consistent Time Reversal and Reliable and Accurate Inference in the Presence of Memory," *Physical Review Letters* **137**, 187401 (2026). DOI: [10.1103/gwf7-6kvr](https://doi.org/10.1103/gwf7-6kvr). Formal published text inspected, including its setup, principal bounds and reversal assumptions.

[11] R. Nartallo-Kaluarachchi et al., "Multilevel irreversibility reveals higher-order organization of nonequilibrium interactions in human brain dynamics," *PNAS* **122**(10), e2408791122 (2025). DOI: [10.1073/pnas.2408791122](https://doi.org/10.1073/pnas.2408791122).

[12] L. Sinjorgo, R. Sotirov and M. F. Anjos, "Cuts and semidefinite liftings for the complex cut polytope," *Mathematical Programming*. DOI: [10.1007/s10107-024-02147-3](https://doi.org/10.1007/s10107-024-02147-3). Primary author manuscript: [arXiv:2402.04731v3](https://arxiv.org/abs/2402.04731v3) (23 August 2024), Introduction and Section 6. The journal DOI was checked; comparisons use the explicit version-3 author text.


[13] S. Zhang and Y. Huang, "Complex Quadratic Optimization and Semidefinite Programming," *SIAM Journal on Optimization* **16**(3), 871–890 (2006). DOI: [10.1137/04061341X](https://doi.org/10.1137/04061341X). [August 2004 author manuscript](https://optimization-online.org/wp-content/uploads/2004/08/947.pdf), Section 3.2, Proposition 3.3 in that version.

[14] J. Kallaugher, O. Parekh, K. Thompson, Y. Wang and J. Yirka, "Complexity Classification of Product State Problems for Local Hamiltonians," *ITCS 2025*, LIPIcs **325**, 63:1–63:32 (2025). DOI: [10.4230/LIPIcs.ITCS.2025.63](https://doi.org/10.4230/LIPIcs.ITCS.2025.63). Lemma 23 supplies related triangle and robust propagation methodology.

[15] M. R. Garey, D. S. Johnson and L. Stockmeyer, "Some simplified NP-complete graph problems," *Theoretical Computer Science* **1**(3), 237–267 (1976). DOI: [10.1016/0304-3975(76)90059-1](https://doi.org/10.1016/0304-3975(76)90059-1). Theorem 2.3 and the planar maximum-degree-four three-colourability result.

[16] T. F. Quatieri Jr. and A. V. Oppenheim, "Iterative Techniques for Minimum Phase Signal Reconstruction from Phase or Magnitude," *IEEE Transactions on Acoustics, Speech, and Signal Processing* **29**(6), 1187–1193 (1981). DOI: [10.1109/TASSP.1981.1163714](https://doi.org/10.1109/TASSP.1981.1163714).

[17] G. R. Reddy and M. N. S. Swamy, "Hilbert transform relations for complex signals," *Signal Processing* **22**(2), 215–219 (1991). DOI: [10.1016/0165-1684(91)90052-K](https://doi.org/10.1016/0165-1684(91)90052-K).

[18] W. Yu and R. Lui, "Dual Methods for Nonconvex Spectrum Optimization of Multicarrier Systems," *IEEE Transactions on Communications* **54**(7), 1310–1322 (2006). DOI: [10.1109/TCOMM.2006.877962](https://doi.org/10.1109/TCOMM.2006.877962).

[19] T. Terlaky and J. Zhu, "Comments on Dual Methods for Nonconvex Spectrum Optimization of Multicarrier Systems," author preprint, 5 July 2007. [Primary manuscript](https://optimization-online.org/wp-content/uploads/2007/07/1715.pdf). The constraint-qualification issue is relevant to the positive-budget Slater condition and the separate zero-budget proof in Section 9.

[20] R. G. McKilliam, B. G. Quinn and I. V. L. Clarkson, "Direction Estimation by Minimum Squared Arc Length," *IEEE Transactions on Signal Processing* **60**(5), 2115–2124 (2012). DOI: [10.1109/TSP.2012.2186444](https://doi.org/10.1109/TSP.2012.2186444). Sections IV.A–B describe the projected-integer-lattice and circular-location formulation.

[21] E. Grosso, F. Bouchard, F. Brigui, G. Ginolhac and A. Breloy, "Interferometric phase linking with Riemannian distances on covariance matrices," *EUSIPCO 2025*. [Conference paper](https://eusipco2025.org/wp-content/uploads/pdfs/0002602.pdf), especially the Gaussian KL phase objective in equation (11).

[22] P. V. H. Vu, A. Breloy, F. Brigui, Y. Yan and G. Ginolhac, "Covariance Fitting Interferometric Phase Linking: Modular Framework and Optimization Algorithms," *IEEE Transactions on Geoscience and Remote Sensing* (2025). DOI: [10.1109/TGRS.2025.3550978](https://doi.org/10.1109/TGRS.2025.3550978). Author manuscript: [arXiv:2403.08646](https://arxiv.org/abs/2403.08646).

[23] A. Monti Guarnieri and S. Tebaldini, "On the Exploitation of Target Statistics for SAR Interferometry Applications," *IEEE Transactions on Geoscience and Remote Sensing* **46**(11), 3436–3443 (2008). DOI: [10.1109/TGRS.2008.2001756](https://doi.org/10.1109/TGRS.2008.2001756).
