# Detecting one unknown helical symmetry throughout a toroidal equilibrium

## Abstract

Quasisymmetry requires a single helical direction to describe magnetic strength throughout the plasma. Fitting the direction separately on each surface can conceal a change of direction with radius. We determine the exact squared error for fitting one unknown primitive helicity across the entire regular foliation in the chosen radial and angular Haar measure, with a freely varying radial profile. A fourth-degree polynomial in the strength gives a two-sided bound for the error, including energy in the purely toroidal angular direction. The zero condition has a second test using three global angular-gradient moments and the purely toroidal spectral energy. For a compact finite-dimensional real-analytic family, a family-dependent finite bandwidth on one interior shell detects the complete zero set. A Łojasiewicz inequality then bounds the physical distance to an exactly quasisymmetric member by a power of the measured error. Identifying that member with a Euclidean-rotational equilibrium requires the hypotheses of the finite-pressure rigidity theorem. We evaluate the same diagnostic on 107 published simulation surfaces. [Finite-pressure rigidity theorem](../../euclidean-rotational-rigidity-exact-quasisymmetry/paper.md)

## 1. What is being measured?

Use a physically marked poloidal and toroidal cycle. Write \((\theta,\zeta)\) for \(2\pi\)-periodic Boozer angles and \(s\in(0,1)\) for normalized flux. Let \(\mu\) be a finite positive radial measure with full support. On each torus use normalized angular Haar measure. With \(b=|B|\) real, write \(b_{m,n}(s)\) for the coefficient of \(\exp(i(m\theta-n\zeta))\). Subtract the angular mean separately on every leaf. The following definitions use the complete spectrum of the centered field in \(L^2(d\mu\,d\theta\,d\zeta/(2\pi)^2)\).

For each unoriented primitive integer line \(h\) with nonzero poloidal index, set
\[
 W_h=\sum_{k\in\mathbb Zh,\ k\ne0}\int |b_k(s)|^2\,d\mu(s),\qquad
 F=\sum_{n\ne0}\int |b_{0,n}(s)|^2\,d\mu(s),\qquad E=F+\sum_h W_h .
\]
If the radial measure has total mass other than one, divide the integrated squared error by its mass to obtain a mean square. Both signs belong to a line. A real sine/cosine amplitude contributes half its squared magnitude to the two signs together. Allow the fitted periodic profile \(f(s,\cdot)\) to change on each surface while holding \(h\) fixed. A radial change of either angular origin multiplies each Fourier coefficient by a phase, preserving the line energies. An integral change of marking transports the directions and the physical meridian together. This precaution matters when identifying the forbidden line; rates inferred from angular Haar measure also depend on the choice of radial measure. The Boozer coframe construction in the [proof appendix](spectral-bounds-and-marked-coframe.md) recovers the angular Haar measure directly from leaf geometry and \(B\).

## 2. Best error, a polynomial test and finite measurements

**Theorem 1.** With \(M=\max_h W_h\) (take \(M=0\) if all vanish), the minimum integrated squared error and a continuous polynomial of degree four are
\[
 D=\inf_{h,f}\|b-f(s,h\cdot(\theta,-\zeta))\|_2^2=E-M,\qquad
 P=E^2-\sum_hW_h^2.
\]
Here the mean has been removed on both sides, or may be freely included in the fit. They satisfy
\[
 ED\ \le\ P\ \le\ D(2E-D)\ \le\ 2ED .
\]
Their common zero set consists of fields with one allowed helicity across all radii, including flux functions. Continuous fields that agree almost everywhere agree on every regular leaf.

**Proof.** Orthogonal projection onto the harmonics on a line minimizes the error for that line. A summable nonnegative family of weights with positive supremum attains the supremum. The two bounds follow from \(M^2\le\sum W_h^2\le M\sum W_h\le ME\). The angular projectors are mutually orthogonal. Polarizing \(\sum_h\|\Pi_h b\|_2^4\) gives a bounded four-linear form by Cauchy–Schwarz, so \(P\) is a continuous polynomial on the real Hilbert space. Its zero set and that of \(D\) coincide also at \(E=0\). These estimates are sharp in the spectrum alone. A single allowed line plus forbidden power attains the upper bound; several equal allowed lines and no forbidden power attain the lower bound. ∎

For truncation at \(|k|\le K\), form \(D_K,E_K\) with the same definitions. Then \(D_K\le D\le D_K+E-E_K\), by applying the orthogonal decomposition before and after truncation for every trial line. An angular \(H^a\) bound controls the missing power by \(K^{-2a}\int\sum |k|^{2a}|b_k|^2d\mu\). No missing spectrum can be estimated from a finite table alone. If \(\mathcal S=\int|\nabla_{\theta,\zeta}b|^2\) is bounded and \(E>D\), every best carrier obeys \(|h|^2\le\mathcal S/(E-D)\). Under strong \(L^2\) convergence and \(D_j\to0\), any non-constant angular mode of the limit forces the optimizing helicities to be eventually equal to its primitive line. Indeed omitting that fixed mode would cost its nonvanishing power.

For \(H^1\) strength, set \(G=\int(\nabla b)(\nabla b)^T\) in the fixed angular coframe. Cauchy–Binet gives \(\det G=\tfrac12\sum_{k,\ell}\det(k,\ell)^2 w_k w_\ell\), where \(w_k=\int|b_k|^2d\mu\). In particular \(P\le F^2+2\det G\); vanishing of \(F\) and \(\det G\) is equivalent to a common allowed helicity. A pure forbidden line shows why the additional test \(F=0\) is necessary. At bandwidth \(K\ge1\) one has \(F^2+2\det G\le K^4P\). Increasing angular frequencies can keep \(\det G\) positive while \(D\to0\). A change of direction between disjoint radial bands is detected by the global determinant even when each individual surface has rank-one gradient moments. At a fixed Sobolev bound \(S_a=\sum |k|^{2a}w_k\), \(a>1\), the determinant also obeys \(\det G\le S_1 S_a^{1/a}D^{1-1/a}\). If \(A_\sigma=\sum e^{2\sigma|k|}w_k<\infty\), then for \(D>0\), \(\det G\le S_1D(L^2+2L+2)/(4\sigma^2)\), \(L=\log(A_\sigma/D)\). Project the gradient perpendicular to a maximizing spectral line, interpolate its off-line power, or integrate its exponential tail. Two-mode examples in the appendix attain the power and logarithmic orders. The structure-tensor method for an angular direction predates this application. [Bigün and Granlund, 1987](https://www2.hh.se/staff/josef/publ/publications/bigun87london.pdf)

## 3. From measurements to equilibria

Let \(A\) be a compact class of embedded domains, magnetic fields and scalar pressures with a common marking. Require the physical data and the corresponding centered strengths in the above Hilbert space to vary continuously on \(A\). All limiting members must retain the hypotheses one wants to use. Let \(Z\subset A\) denote the members satisfying exact common-helicity quasisymmetry on the entire regular set.

**Theorem 2.** If \(Z\ne\varnothing\), there is a family-dependent modulus tending to zero with \(D\) that bounds distance in physical data to \(Z\). If \(Z=\varnothing\), then \(\min_A D>0\). Under the physical hypotheses and conclusion of the primary theorem, members of \(Z\) admit a common Euclidean rotation group of their domain, magnetic field and pressure, with the axis of rotation allowed to depend on the member.

**Proof.** The distance \(\sqrt D\) to the union of the Hilbert subspaces is 1-Lipschitz; its zero set equals the union by Theorem 1. On the compact complement of any physical neighborhood of \(Z\), \(D\) has a strictly positive minimum. For a metric on unparametrized physical objects one may take the infimum over admissible identifications, including rigid motions. A comparison in fixed physical markings already bounds that infimum. The last assertion is exactly where the original global classification of equilibria enters. ∎

**Theorem 3.** Suppose \(A\subset\mathbb R^p\) is compact semianalytic. On each of an exhaustion of interior shells require the integrated power of every fixed Fourier mode to extend real-analytically to a parameter neighborhood of \(A\). Use a common smooth positive radial density. Assume continuity as above and that the physical data map is Lipschitz in the physical norm to be bounded. There are an interior shell \(I\), a finite bandwidth \(K\), and constants \(C,\alpha>0\) depending on the family. Exact vanishing of the truncated polynomial \(P_{I,K}\) on that shell is equivalent within \(A\) to global exact quasisymmetry. If \(Z\ne\varnothing\), then
\[
 \mathrm{dist}_{\rm phys}(\lambda,Z)\ \le\ C\,P_{I,K}(\lambda)^\alpha
 \ \le\ C\,P(\lambda)^\alpha
 \ \le\ C'\, D(\lambda)^\alpha.
\]
The shell integrals use the restriction of the global measure without renormalization. Pointwise probes at sufficiently many radii may also determine the zero set under the appendix's continuity and parameter-analyticity assumptions. A numerical interpretation of point probes needs radial interpolation error bounds.

**Proof.** On the increasing interior shells and bandwidths the truncated polynomials are analytic. Their expansion is a sum of products of nonnegative line powers and forbidden powers, so the sequence is monotone with the exhaustion. Its common zero set is \(Z\). At a given parameter, the real analytic local ring is Noetherian. Finitely many truncated tests generate the ideal of all these germs. On a sufficiently small neighborhood the intersection of their real common zero set with the semianalytic parameter set \(A\) has a finite connected real-analytic stratification with every remaining stratum incident to the given point. Every other test vanishes germwise on this zero set. On each incident stratum it thus vanishes on a nonempty relatively open part and, by analytic continuation, on the entire stratum. This gives one neighborhood for all the tests. Compactness and nestedness replace the local selections by a single pair \(I,K\). Apply the compact subanalytic Łojasiewicz inequality on \(A\) to the distance to \(Z\) and the nonnegative analytic test \(P_{I,K}\). Lipschitz continuity passes the estimate to physical data and Theorem 1 supplies the final bound. No angular coordinate is needed on the degenerate magnetic axis; the primary theorem, when invoked, uses its physical axis and boundary hypotheses. ∎ [Bierstone and Milman, Theorem 6.4](https://doi.org/10.1007/BF02699126)

The cutoff, exponent and modulus have no numerical calibration for arbitrary finite-pressure equilibria. For a family without compact control, a sequence may exit the admissible class, for example by losing regularity at its axis or forming a rational plateau. The finite-testing statement requires the specified analytic family. In the unrestricted smooth class an angular perturbation supported outside a prescribed measurement shell is invisible on that shell.

## 4. Analytic and simulation checks

At an elliptic magnetic axis with smooth Cartesian Boozer coordinates, the near-axis best RMS limit is the standard deviation of \(B_0=|B|_\Gamma\) in the measure \(B_0\,dl/\int_\Gamma B_0\,dl\). The error from the limiting standard deviation is at most the \(L^2\) variation of the strength across the shrinking tube, uniformly in all allowed helicities. The reason is that the axis strength, apart from its mean, has purely forbidden angular frequencies, which are orthogonal to every admissible line. For the analytic elliptic-axis example of [the first supplement](axis-strength-uniform-error.md), the certified RMS lies between 0.03540798097054290 and 0.03540798097054331 in the paper's field units; the sharp supremum error is 1/20. The appendix supplies the regularity conditions, rational moments and their truncation error. If near the axis the angular error from the axis profile is at most \(Lr\) in RMS and \(d\mu\ge c r\,dr\) through \(r=\sigma_\Gamma/L\), even the full radially integrated squared error satisfies \(D\ge c\sigma_\Gamma^4/(12L^2)\). This follows by integrating the squared positive part of \(\sigma_\Gamma-Lr\). [Landreman, analytic equilibrium, §3](https://arxiv.org/html/2609.26742v2#S3)

| Published equilibrium | Sampled tori | Best common \((m,n)\) | Captured share \(M/E\) | \(\sqrt{D/\int B_{00}^2\,d\mu}\) |
|---|---:|---:|---:|---:|
| NCSX li383 | 5 | (1,0) | 0.956915 | 1.47618% |
| Landreman–Sengupta–Plunk, §5.3 | 5 | (1,0) | 0.965259 | 1.00390% |
| W7-X standard design | 97 | (1,+5) | 0.497427 | 4.22482% |

These three tests use the published grids, their retained Fourier modes and trapezoidal radial integration. The W7-X direction uses the original file's angles. The \(M/E\) fraction compares only angularly varying power, while the last column normalizes by mean-field power. These angular and radial measures generally differ from Euclidean volume. High-quality confinement can coexist with substantial non-quasisymmetric power. The listed equilibria do not establish the ideal hypotheses or the constants of Theorem 3, and their Fourier tables contain no measured particle or heat flux. [Inputs, checksums, per-surface results and runnable reduction](../reproduction/spectrum-benchmarks.md)

## 5. Relation to prior work and remaining question

Rodríguez, Paul and Bhattacharjee analyzed fixed-helicity spectral errors and physical diagnostics that can detect symmetry without choosing a helicity. Their comparisons show why ordering configurations by one approximate diagnostic can disagree with another. The contribution proved here is a common unknown-helicity projection across radii, its polynomial and finite-family certificates, and a conditional passage to distance in embedded equilibrium data. Compactness and Łojasiewicz are classical ingredients. A transport law or a family-independent rigidity constant would require an additional argument and evidence. [Comparison of measures of quasisymmetry](https://doi.org/10.1017/S0022377821001331) · [Landreman and Paul, optimization benchmark](https://doi.org/10.1103/PhysRevLett.128.035001) · [Fast-ion loss under realistic coil errors](https://doi.org/10.1017/S0022377826102451)

A pressure-bearing shell can have zero or small strength leakage without providing information about the compatibility of its geometry with force balance. Can an entire three-dimensional family of nearly circular flux surfaces sustain finite pressure contrast with bounded magnetic energy? This is a question about force balance and energy in the physical domain. It motivates the third study.
