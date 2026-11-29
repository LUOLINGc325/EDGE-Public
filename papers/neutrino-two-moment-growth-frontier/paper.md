---
title: "Sharp two-moment envelopes for fast neutrino flavor growth"
subtitle: "Complete angular-measure optimization in the collisionless fast limit"
date: "29 November 2026 - Research manuscript v2"
author: "Collaborative research manuscript"
lang: en-US
---

# Abstract

Two-moment neutrino transport retains a density and a flux for each species, whereas fast flavor growth generally depends on the entire angular distribution. We determine the largest temporal growth rate compatible with these data in the local, homogeneous, collisionless, two-flavor fast limit. If the two nonnegative angular measures have interaction-weighted masses \(P,N>0\) and normalized first moments \(a,b\in\overline B_1(0)\subset\mathbb R^3\), put \(r=\sqrt{1-|a|^2}\), \(s=\sqrt{1-|b|^2}\), and
\[
 C(a,b)=
 \begin{pmatrix}
  1-a\cdot b&-s a^{\mathsf T}\\
  -r b&-rs I_3
 \end{pmatrix}.
\]
The supremum over all compatible angular measures and all real wavevectors is exactly \(\sqrt{PN}\|C(a,b)\|_2\). A centered moment inequality gives the upper bound. Measures on two endpoints of a spherical chord attain its intermediate operator-norm optimization. Four affinely independent beam directions then permit a single physical wavevector to realize that norm as a genuine unstable eigenvalue. Equal first moments require a different construction: a resonant pair survives while the other two beams are detuned at large wavevector. This proves the same formula on the full closed moment domain, including pure-beam boundaries. The result is an optimal guarantee from incomplete data, not a reconstruction of the growth rate of a specified neutrino field. For interior moments, the same supremum holds for strictly positive smooth angular densities with exact moment preservation. Compatible data can admit both stable fields and fields arbitrarily close to the envelope. An explicit family proves that angular coalescence and optimization over unbounded wavevectors do not commute. Collisions, the vacuum term, nonlinear saturation, and the sharp envelope at a prescribed wavevector cutoff are outside the scope.

# 1. Problem and relation to previous work

The fast limit of the neutrino mean-field equations supports flavor-coherence waves whose stability depends on the angular distribution of flavor lepton number. The dispersion-relation formulation of Izaguirre, Raffelt and Tamborra [IRT17] expresses the linear problem through a four-dimensional angular integral. We use that established formulation, its kernel \(1-v\cdot w\), and its real frequency and wavevector shifts. None of these is claimed as a new physical model.

Classical two-moment transport supplies the zeroth and first angular moments. Moment-based flavor stability calculations must then specify additional angular information or a closure. Froustey et al. [F24] develop a quantum-moment linear stability analysis with explicit closure assumptions. Subsequent work studies quantum closures and their constraints [K25, FKM25]. Direct comparisons with angularly resolved transport find limitations of reconstructed crossings [C25]. The multi-energy treatment of [F26] includes slow and collisional modes and explains the difficulties of general-wavevector moment calculations. These papers address the prediction or approximation of individual physical backgrounds.

Our question is different and precise: **what is the smallest upper bound on temporal fast growth that is valid for every angular distribution sharing the supplied two moments?** An upper bound without a matching physical construction would not answer this question. In particular, the standard block-operator estimate \(|\operatorname{Im}\omega|\leq\|B\|\), covered by [GLMPT20], does not establish that a single real wavevector can reach the proposed bound.

The geometric-mean scale for positive and negative lepton-number populations and two-beam growth are already familiar [M20, FR24]. Four-beam examples already appear in [AD18], and the existence of fast instabilities for continuous crossing distributions has a general theory [M22]. Recent quasilinear work treats continuous distributions and nonlinear feedback [FR26]; contemporary dispersion studies also examine energy dependence and large-wavevector branches [KD26]. We do not claim a new geometric-mean scale, a solution of nonlinear flavor conversion, or an improvement over quasilinear predictions for a specified background. The contribution established here is the exact optimization over the full angular-measure fiber at fixed species moments, together with a proof of physical spectral attainability in the supremum sense.

Throughout, \(\|\cdot\|_2\) denotes the Euclidean matrix operator norm, not an entrywise norm. Angular integration uses ordinary finite Borel measures on the unit sphere \(S^2\); normalization conventions are absorbed into those measures.

# 2. Exact model and the optimization being solved

## 2.1 The physical mode equation

Let \(\mu,\nu\) be finite nonnegative measures on \(S^2\), and set \(G=\mu-\nu\). Their masses and normalized fluxes are
\[
 \mu(S^2)=P>0,\qquad \nu(S^2)=N>0,\qquad
 \int v\,d\mu(v)=Pa,\qquad \int v\,d\nu(v)=Nb.             \tag{2.1}
\]
Thus \(|a|,|b|\leq1\). The measures describe two effective populations whose difference is the relevant flavor-lepton-number distribution. For an electron-neutrino/electron-antineutrino interpretation, other flavor contributions must cancel or be explicitly included in the two effective positive measures. No separation of the supports of \(\mu\) and \(\nu\) is assumed.

After the usual real mean-field shifts, a temporal plane-wave mode satisfies
\[
 (\omega-k\cdot v)Q(v)
 =-\int_{S^2}(1-v\cdot w)Q(w)\,dG(w),\qquad
 k\in\mathbb R^3,\quad \omega\in\mathbb C.                \tag{2.2}
\]
We consider \(\operatorname{Im}\omega>0\). Equation (2.2) is the collisionless, vacuum-free, locally homogeneous two-flavor fast linear equation. Matter and background-current shifts do not change the imaginary frequency, and optimization over all real physical wavevectors is equivalent to optimization over all shifted \(k\).

The convention is that \(P,N\) include the interaction coefficient \(\sqrt2G_F\) and therefore have frequency units in \(c=\hbar=1\) units. If \(P,N\) instead denote unscaled number densities, the rates below must be multiplied by \(\sqrt2G_F\). There is no hidden angular factor \(4\pi\).

For a fixed pair of measures and wavevector, let
\[
 \gamma(\mu,\nu;k)=
 \sup\bigl(\{0\}\cup
 \{\operatorname{Im}\omega>0:\text{(2.2) has a nonzero mode}\}\bigr).
                                                               \tag{2.3}
\]
This is a temporal modal growth rate. It is not a transient amplification norm. Define
\[
 \Gamma_*(P,N,a,b)
 =\sup_{\substack{\mu,\nu\geq0\text{ satisfying (2.1)}\\ k\in\mathbb R^3}}
       \gamma(\mu,\nu;k).                                   \tag{2.4}
\]
Atomic measures are allowed. This idealized class imposes neither an angular regularity budget nor a bound on \(|k|\).

## 2.2 A lift that does not add nonphysical unstable modes

On \(\mathcal H=L^2(\mu)\oplus L^2(\nu)\), write
\[
 (K_{\alpha\beta}f)(v)=\int(1-v\cdot w)f(w)\,d\beta(w),
 \qquad M_k f(v)=(k\cdot v)f(v),
\]
where the output space is \(L^2(\alpha)\). All these operators are bounded. The lifted operator is
\[
 L_k=
 \begin{pmatrix}
 M_k-K_{\mu\mu}&K_{\mu\nu}\\
 -K_{\nu\mu}&M_k+K_{\nu\nu}
 \end{pmatrix}
 =
 \begin{pmatrix}A&B\\-B^*&D\end{pmatrix},\qquad A=A^*,\ D=D^*.
                                                               \tag{2.5}
\]

**Lemma 2.1 (nonreal spectral equivalence).** For \(\operatorname{Im}\omega\ne0\), a nonzero eigenvector of (2.5) exists if and only if (2.2) has a nonzero mode. This remains true when the two measures overlap.

**Proof.** Suppose \(L_k(x,y)=\omega(x,y)\). Both component equations give the same bounded continuous representative
\[
 R(v)=
 \frac{-\int(1-v\cdot w)x(w)\,d\mu(w)
       +\int(1-v\cdot w)y(w)\,d\nu(w)}
      {\omega-k\cdot v}.
\]
The denominator is bounded away from zero. We have \(x=R\) \(\mu\)-almost everywhere and \(y=R\) \(\nu\)-almost everywhere. Substitution shows that \(R\) satisfies (2.2). If \(R\) vanished \(|G|\)-almost everywhere, its signed integral numerator would vanish everywhere, forcing \(x=y=0\). Conversely, a nonzero mode has this same bounded continuous representative and belongs to both lifted \(L^2\) spaces. It gives a nonzero lifted eigenvector. \(\square\)

For later use, put \(u(v)=(1,v)^{\mathsf T}\) and \(J=\operatorname{diag}(1,-1,-1,-1)\). A nonreal mode is equivalently a zero of
\[
 D_G(\omega,k)=
 \det\left[
 I_4+\int_{S^2}\frac{u(v)u(v)^{\mathsf T}J}{\omega-k\cdot v}\,dG(v)
 \right].                                                    \tag{2.6}
\]
Indeed, setting \(m=\int u(v)Q(v)\,dG(v)\) in (2.2) gives
\(Q(v)=-u(v)^{\mathsf T}Jm/(\omega-k\cdot v)\), and \(m\ne0\).
Equation (2.6) is the established finite-rank dispersion reduction [IRT17], here stated with our sign convention.

# 3. The sharp two-moment theorem

**Theorem 3.1 (complete moment envelope).** Let \(P,N>0\) and \(a,b\in\overline B_1(0)\). With \(r,s,C\) as in the abstract,
\[
 \boxed{\ \Gamma_*(P,N,a,b)=\sqrt{PN}\,\|C(a,b)\|_2.\ }           \tag{3.1}
\]
The upper bound holds for every compatible finite nonnegative angular measure and every real wavevector. For every positive tolerance, a pair of measures with at most two atoms each and a finite real wavevector attains a growth rate within that tolerance of the right side. An optimizer need not exist at a bounded wavevector.

The proof is split into the moment optimization, physical tuning for unequal interior means, a separate equal-mean resonance, and pure-beam boundary cases. This split is essential: four beam directions belonging to two chords through the same mean are always affinely dependent.

## 3.1 The established block spectral bound

**Lemma 3.2.** Every nonreal eigenvalue of (2.5) satisfies
\[
 |\operatorname{Im}\omega|\leq\|B\|.                           \tag{3.2}
\]

**Proof.** Use the complex Hilbert inner product conjugate-linear in its first entry. If \(\omega=\omega_0+i\gamma\) and \(L_k(x,y)=\omega(x,y)\), self-adjointness of \(A,D\) gives
\[
 \gamma\|x\|^2=\operatorname{Im}\langle x,By\rangle,
 \qquad
 \gamma\|y\|^2=\operatorname{Im}\langle x,By\rangle.
\]
For \(\gamma\ne0\), both components are nonzero and have equal norm. Cauchy--Schwarz yields (3.2). \(\square\)

This is a standard consequence of the block structure and is not an originality claim; see [GLMPT20] for general spectral enclosures.

## 3.2 An exact optimization of the cross operator

Write \(\widehat\mu=\mu/P\) and \(\widehat\nu=\nu/N\). They are probability measures with means \(a,b\). Scaling the \(L^2\) spaces gives
\[
 \|K_{\mu\nu}\|=\sqrt{PN}\,\|K_{\widehat\mu\widehat\nu}\|.         \tag{3.3}
\]

**Lemma 3.3 (centered feature constraint).** If \(\rho\) is a probability measure on \(S^2\), its mean is \(a\), and \(f\in L^2(\rho)\) has norm one, put
\[
 c=\int f\,d\rho,\qquad h=\int(v-a)f(v)\,d\rho(v).
\]
Then
\[
 |c|\leq1,\qquad |h|^2\leq(1-|a|^2)(1-|c|^2).                 \tag{3.4}
\]
For a complex vector, \(|h|^2\) is the sum of the squared moduli of its coordinates.

**Proof.** Since \(\int(v-a)\,d\rho=0\),
\(h=\int(v-a)(f-c)\,d\rho\).
Vector Cauchy--Schwarz gives
\[
 |h|^2\leq
 \left(\int|v-a|^2\,d\rho\right)
 \left(\int|f-c|^2\,d\rho\right)
 =(1-|a|^2)(1-|c|^2).
\]
The first inequality is scalar Cauchy--Schwarz. \(\square\)

If \(r>0\), write \(h=rx\). Then \(|c|^2+|x|^2\leq1\). If \(r=0\), \(h=0\) and take \(x=0\). Apply the same notation \(d,y\) on the other probability space. For unit \(f,g\),
\[
 \langle f,K_{\widehat\mu\widehat\nu}g\rangle
 =
 \overline c\,d-(\overline c\,a+r\overline x)\cdot(db+sy)
 =
 (c,x)^*C(a,b)(d,y).                                         \tag{3.5}
\]
Consequently,
\[
 \|K_{\widehat\mu\widehat\nu}\|\leq\|C(a,b)\|_2.                \tag{3.6}
\]

The next lemma proves that the moment inequality has no hidden relaxation gap.

**Lemma 3.4 (two-point realization).** If \(|a|<1\), every real pair \((c,x)\in\mathbb R\times\mathbb R^3\) with \(c^2+|x|^2=1\) is realized in (3.4) with \(h=rx\) by a probability measure on the endpoints of one chord through \(a\), and a real unit-norm function on those endpoints.

**Proof.** If \(x\ne0\), put \(n=x/|x|\); if \(x=0\), choose any unit \(n\). Define
\[
 d_a=\sqrt{(a\cdot n)^2+r^2},\qquad
 \alpha_\pm=-a\cdot n\pm d_a,\qquad v_\pm=a+\alpha_\pm n.
\]
The endpoints belong to \(S^2\), \(\alpha_+>0>\alpha_-\), and
\(\alpha_+\alpha_-=-r^2\). Give the endpoints probabilities
\[
 p_+=\frac{-\alpha_-}{2d_a},\qquad
 p_-=\frac{\alpha_+}{2d_a}.                                  \tag{3.7}
\]
Then \(p_++p_-=1\), \(E\alpha=0\), and \(E\alpha^2=r^2\).
Thus \(Z=\alpha/r\) has mean zero and variance one. The function
\(f=c+|x|Z\) satisfies
\(Ef=c\), \(E f^2=c^2+|x|^2=1\), and
\(E[(v-a)f]=r|x|n=rx\). \(\square\)

Take real unit left and right singular vectors of the real matrix \(C\), apply Lemma 3.4 independently, and use (3.5). This gives equality in (3.6). At a pure-beam endpoint \(r=0\), the first probability measure is necessarily \(\delta_a\), and the nonzero rows of \(C\) already restrict the left singular vector to its scalar coordinate. The same argument applies with \(s=0\); if both vanish, it is immediate. Therefore
\[
 \sup_{\substack{\widehat\mu,\widehat\nu\text{ with means }a,b}}
 \|K_{\widehat\mu\widehat\nu}\|=\|C(a,b)\|_2.                  \tag{3.8}
\]
This proves the upper bound in Theorem 3.1, but not yet its dynamical lower bound.

# 4. Real-wavevector realization for unequal means

## 4.1 A finite-beam tuning lemma

Use Euclidean weighted coordinates for finite atomic measures. If positive-population beams have weights \(p_i>0\) and directions \(v_i\), and negative-population beams have weights \(n_j>0\) and directions \(w_j\), define the real matrices
\[
 (K_+)_{ii'}=(1-v_i\cdot v_{i'})\sqrt{p_i p_{i'}},\quad
 (K_-)_{jj'}=(1-w_j\cdot w_{j'})\sqrt{n_j n_{j'}},
\]
\[
 B_{ij}=(1-v_i\cdot w_j)\sqrt{p_i n_j}.                       \tag{4.1}
\]
The lifted matrix is
\[
 L_k=\begin{pmatrix}
 \operatorname{diag}(k\cdot v_i)-K_+&B\\
 -B^{\mathsf T}&\operatorname{diag}(k\cdot w_j)+K_-
 \end{pmatrix}.                                               \tag{4.2}
\]

**Lemma 4.1 (physical tuning).** Suppose there are at most four beam directions in total, they are affinely independent in \(\mathbb R^3\), and all cross-population directions are distinct. Then some real \(k,\omega_0\) make
\(\omega_0+i\|B\|_2\) an eigenvalue of (4.2).

**Proof.** All entries of \(B\) are strictly positive because distinct unit vectors have dot product less than one. Hence there are unit left and right singular vectors \(x,y\) with strictly positive entries such that
\[
 By=\sigma x,\quad B^{\mathsf T}x=\sigma y,\qquad \sigma=\|B\|_2>0.
\]
One elementary justification is that \(BB^{\mathsf T}\) has strictly positive entries; a maximizing vector for its Rayleigh quotient can be replaced by its absolute value, and the eigenvector equation then makes every component positive.

Solve the real linear equations
\[
 k\cdot v_i-\omega_0=(K_+x)_i/x_i,\qquad
 k\cdot w_j-\omega_0=-(K_-y)_j/y_j.                           \tag{4.3}
\]
Affine independence means that the rows \((v_i^{\mathsf T},-1)\) and
\((w_j^{\mathsf T},-1)\) have full row rank. Thus the system has a real solution. It makes \(Ax=\omega_0x\) and \(Dy=\omega_0y\). Direct multiplication gives
\[
 L_k\binom{x}{iy}=(\omega_0+i\sigma)\binom{x}{iy}.
\]
The four diagonal values were not adjusted independently: they all come from one physical \(k\) and one frequency shift. \(\square\)

## 4.2 Density of tunable configurations

Suppose \(|a|,|b|<1\) and \(a\ne b\). Choose the two chords from Lemma 3.4 that realize (3.8), with directions \(n,m\). The affine span of their four endpoints is
\[
 \operatorname{span}_{\mathrm{aff}}\{a,b,a+n,b+m\}.
\]
It has dimension three precisely when
\[
 (b-a)\cdot(n\times m)\ne0.                                  \tag{4.4}
\]
Pairs of unit directions satisfying (4.4) are dense in \(S^2\times S^2\). To see this, in any neighborhood choose \(n\) not parallel to \(b-a\), and then choose \(m\) off the great circle orthogonal to \((b-a)\times n\). The chord weights and endpoints depend continuously on their directions and remain positive.

Perturb the maximizing chord pair to satisfy (4.4). The \(2\times2\) cross matrix converges to the maximizing one, so its norm converges to \(\sqrt{PN}\|C(a,b)\|_2\). Lemma 4.1 realizes the perturbed norm as a genuine unstable eigenvalue. This proves the lower bound in Theorem 3.1 for unequal interior means. The wavevectors solving (4.3) can diverge as the four directions become coplanar; the theorem asserts a supremum.

# 5. Equal means: a resonant pair at large wavevector

Let \(a=b\), \(|a|<1\). By rotation write
\(a=b=t e_3\), \(0\leq t<1\), and \(r=\sqrt{1-t^2}\).
In the scalar and \(e_3\) coordinates,
\[
 C(a,a)\sim
 \begin{pmatrix}r^2&-rt\\-rt&-r^2\end{pmatrix}
 \oplus(-r^2I_2).
\]
The displayed \(2\times2\) block squares to \(r^2I_2\); hence
\[
 \|C(a,a)\|_2=r.                                              \tag{5.1}
\]

For \(0<\varepsilon<\pi/2\), put
\[
 e_\varepsilon=(\sin\varepsilon,0,\cos\varepsilon),\qquad
 f_\varepsilon=(-\sin\varepsilon,0,\cos\varepsilon),
\]
\[
 d=\sqrt{1-t^2\sin^2\varepsilon},\qquad
 \alpha_\pm=-t\cos\varepsilon\pm d,\qquad
 p_+=-\alpha_-/(2d),\quad p_-=\alpha_+/(2d).                   \tag{5.2}
\]
Use positive-population directions \(v_\pm=a+\alpha_\pm e_\varepsilon\)
with weights \(Pp_\pm\), and negative-population directions
\(w_\pm=a+\alpha_\pm f_\varepsilon\) with weights \(Np_\pm\).
The two species have exactly the prescribed masses and common mean.

Set
\[
 q_\varepsilon=(1,0,t\sin\varepsilon/d),\qquad k=Kq_\varepsilon.
                                                                    \tag{5.3}
\]
A direct calculation yields
\[
 q_\varepsilon\cdot v_+
 =q_\varepsilon\cdot w_-=\frac{\sin\varepsilon}{d},             \tag{5.4}
\]
\[
 q_\varepsilon\cdot(v_--v_+)
   =-2\sin\varepsilon(d+t\cos\varepsilon),\qquad
 q_\varepsilon\cdot(w_+-w_-)
   =-2\sin\varepsilon(d-t\cos\varepsilon).                    \tag{5.5}
\]
Both differences are strictly negative, since
\(d^2-t^2\cos^2\varepsilon=1-t^2>0\).

The resonant pair \(v_+,w_-\) has cross coefficient
\[
 g_\varepsilon
 =(1-v_+\cdot w_-)\sqrt{PNp_+p_-}
 =\sqrt{PN}\,r\,\frac{\cos^2\varepsilon}{d}>0.                 \tag{5.6}
\]
For completeness, \(v_+-w_-=(-2t\cos\varepsilon\sin\varepsilon,0,
2d\cos\varepsilon)\), so its squared length is \(4\cos^2\varepsilon\)
and \(1-v_+\cdot w_-=2\cos^2\varepsilon\). Also
\(p_+p_-=r^2/(4d^2)\).

Subtract the common real frequency \(K\sin\varepsilon/d\) from (4.2) and order the two resonant beams first. The resulting matrix has the block form
\[
 \begin{pmatrix}R&F\\H&E_K\end{pmatrix},\qquad
 R=\begin{pmatrix}0&g_\varepsilon\\-g_\varepsilon&0\end{pmatrix},\quad
 E_K=-K\operatorname{diag}(\delta_1,\delta_2)+E_0,              \tag{5.7}
\]
where \(\delta_1,\delta_2>0\) are the magnitudes in (5.5), and
\(E_0,F,H\) do not depend on \(K\). There are no self-coupling diagonal terms because \(1-v\cdot v=0\).

**Lemma 5.1 (resonance survives detuning).** For fixed \(\varepsilon\), (5.7) has an eigenvalue \(z_K\to i g_\varepsilon\) as \(K\to+\infty\).

**Proof.** On every bounded complex set, \(E_K-zI\) is invertible for sufficiently large \(K\), and its inverse converges uniformly to zero. Indeed, with \(\delta=\min(\delta_1,\delta_2)\), a Neumann-series estimate gives
\[
 \|(E_K-zI)^{-1}\|_2
 \leq\frac{1}{K\delta-\|E_0\|_2-|z|}
\]
whenever the denominator is positive. The Schur determinant is
\[
 \det\!\left(R-zI-F(E_K-zI)^{-1}H\right),
\]
which converges locally uniformly to \(z^2+g_\varepsilon^2\).
Choose a circle centered at \(i g_\varepsilon\) with radius strictly between zero and \(g_\varepsilon\). The limiting determinant has one simple zero inside and none on its boundary. Rouché's theorem gives one zero of the Schur determinant inside for all sufficiently large \(K\). Shrinking the radius proves convergence. The eliminated block is invertible there, so these are eigenvalues of the full matrix. \(\square\)

It follows that \(\sup_k\gamma\geq g_\varepsilon\) for this compatible four-beam pair. Finally \(\varepsilon\downarrow0\) gives
\(g_\varepsilon\to\sqrt{PN}\,r\), which equals the upper bound (5.1).
This proves Theorem 3.1 for equal interior means. Both limits use finite measures and finite wavevectors at every approximating stage.

# 6. Pure-beam boundaries and empty populations

If \(|a|=1\), then
\(\int|v-a|^2\,d\widehat\mu=1-|a|^2=0\), so
\(\widehat\mu=\delta_a\). If \(|b|<1\), the cross norm is
\[
 \|B\|^2=PN\,E_{\widehat\nu}(1-a\cdot w)^2.
\]
Its maximum, already supplied by the moment argument, is
\[
 PN\left((1-a\cdot b)^2+1-|b|^2\right),                       \tag{6.1}
\]
attained by the chord through \(b\) parallel to \(a\).
If this chord contains the direction \(a\), perturb its direction slightly.
There are then three distinct sphere points, which cannot be collinear: a line intersects \(S^2\) in at most two points. Lemma 4.1 therefore applies to the one-by-two cross matrix, and its growth converges to the square root of (6.1). If the maximizing chord already avoids \(a\), it can be tuned without a limiting perturbation. The case \(|b|=1,|a|<1\) is symmetric, using \(C(b,a)=C(a,b)^{\mathsf T}\).

If \(|a|=|b|=1\), both measures are pure beams and
\[
 C(a,b)=\operatorname{diag}(1-a\cdot b,0,0,0).
\]
Taking shifted \(k=0\) gives the \(2\times2\) matrix
\[
 \begin{pmatrix}0&(1-a\cdot b)\sqrt{PN}\\
 -(1-a\cdot b)\sqrt{PN}&0\end{pmatrix}.
\]
Its positive growth is \((1-a\cdot b)\sqrt{PN}\), including zero when \(a=b\). This completes the proof of Theorem 3.1.

The theorem assumes positive masses so that normalized means exist. If one population is absent, \(G\) has a single sign and the operator on \(L^2(|G|)\) is self-adjoint. The growth rate is zero. We do not assign an artificial normalized mean to a zero-mass population.

# 7. Explicit checks and special cases

These are consequences of the main formula, not separate claims of a new two-beam mechanism.

**Corollary 7.1 (mass-only bound).** Every compatible mode satisfies
\[
 \gamma\leq2\sqrt{PN}.
\]
The coefficient two is attained by opposite pure beams.

**Proof.** The cross kernel lies in \([0,2]\), so its Hilbert--Schmidt norm is at most \(2\sqrt{PN}\). The operator norm is no larger. Opposite pure beams have cross kernel two, and Section 6 gives equality. \(\square\)

**Corollary 7.2 (equal normalized fluxes).** If \(a=b\), then
\[
 \Gamma_*=\sqrt{PN}\sqrt{1-|a|^2}.                            \tag{7.1}
\]
In particular, two zero-flux populations have envelope \(\sqrt{PN}\), whereas identical pure-beam directions have envelope zero.

**Corollary 7.3 (collinear normalized fluxes).** If \(a=t e\), \(b=u e\) for a unit \(e\) and \(t,u\in[-1,1]\), then
\[
 \Gamma_*=\sqrt{PN}\sqrt{1-tu+|t-u|}.                         \tag{7.2}
\]

**Proof.** In the scalar and \(e\) coordinates, \(C\) has a \(2\times2\) block with determinant \(-rs\) and squared Frobenius norm \(2(1-tu)\). Its squared singular values are
\[
 1-tu\pm\sqrt{(1-tu)^2-r^2s^2}=1-tu\pm|t-u|.
\]
The other two singular values are \(rs\). The larger squared value dominates them: if \(t\geq u\), it is \((1-u)(1+t)\), and
\[
 \frac{r^2s^2}{(1-u)(1+t)}=(1-t)(1+u)\leq1
\]
when the denominator is positive. The last inequality follows from
\((1-t)(1+u)\leq(1-u)(1+u)=1-u^2\).
The zero-denominator endpoint follows directly. Interchange \(t,u\) for the other ordering. \(\square\)

The collinear formula must not be extended by replacing \(|t-u|\) with \(|a-b|\) for noncollinear vectors. The full \(4\times4\) norm is required in general.

# 8. Strictly positive smooth angular densities

Atomic extremizers might suggest that the envelope is an artifact of allowing delta beams. It is not, provided no bound is imposed on the angular density or its derivatives. The proof must keep a chosen finite wavevector fixed while smoothing; selecting an extremizer after choosing a smoothing width would allow its wavevector to diverge too quickly.

## 8.1 Smoothing with exact preservation of the first moment

Let \(d\sigma\) be surface area on \(S^2\), of total area \(4\pi\).
For \(|z|<1\), define the spherical Poisson density
\[
 \mathcal P_z(v)=\frac{1-|z|^2}{4\pi|v-z|^3}.                 \tag{8.1}
\]
It is strictly positive and smooth, has integral one, and has mean \(z\).

Here these facts can be checked directly. Rotate \(z=t e_3\), \(0\lt t<1\).
The transverse coordinates integrate to zero, and
\[
 \int_{-1}^1(1+t^2-2tu)^{-3/2}\,du=\frac{2}{1-t^2},\qquad
 \int_{-1}^1u(1+t^2-2tu)^{-3/2}\,du=\frac{2t}{1-t^2}.
\]
Multiplication by \((1-t^2)/2\) proves normalization and the first moment.
The case \(t=0\) is the uniform density.

For a probability measure \(\rho\) of mean \(a\) and \(0\lt c<1\), define
\[
 (S_c\rho)(v)=\int_{S^2}\mathcal P_{cw}(v)\,d\rho(w).          \tag{8.2}
\]
This is a strictly positive smooth probability density of mean \(ca\).
It converges weakly to \(\rho\) as \(c\uparrow1\). For a direct proof,
outside any fixed spherical neighborhood of \(w\), the denominator in
(8.1) is uniformly bounded away from zero while its numerator tends to
zero. Thus the probability kernels concentrate at \(w\), uniformly in
\(w\). Uniform continuity of a continuous test function on \(S^2\)
then gives weak convergence after integration against \(\rho\).

**Lemma 8.1 (exact-moment positive smoothing).** If \(|a|<1\), every
probability measure of mean \(a\) is a weak limit of strictly positive
smooth densities with mean exactly \(a\).

**Proof.** Choose a constant \(D>0\) with
\((1+1/D)|a|<1\). For \(c\) sufficiently close to one, put
\[
 \eta_c=D(1-c)\in(0,1),\qquad d_c=(c+1/D)a,\qquad
 \rho_c=(1-\eta_c)S_c\rho+\eta_c\mathcal P_{d_c}.              \tag{8.3}
\]
The corrective density exists because \(|d_c|<1\). Its mixture is
strictly positive and smooth. Its mean is
\[
 (1-D(1-c))ca+D(1-c)(c+1/D)a=a.
\]
Since \(\eta_c\to0\), the corrective mass vanishes and
\(\rho_c\) converges weakly to \(\rho\). \(\square\)

This proof uses no inverse angular reconstruction. The small correction is made after a finite-beam mode has been selected.

## 8.2 Persistence of a fixed nonreal mode

**Lemma 8.2 (weak convergence at a fixed wavevector).** Suppose
\(\mu_j,\nu_j\) converge weakly to \(\mu,\nu\), with the respective
masses fixed, and let \(k\) be fixed and real. Every nonreal zero
\(\omega_0\) of (2.6) is approached by zeros for the approximating
measures, within the same open half-plane.

**Proof.** On a compact set of nonreal \(\omega\)'s separated from the
real axis, each entry of
\[
 \frac{u(v)u(v)^{\mathsf T}J}{\omega-k\cdot v}
\]
is continuous in \(v,\omega\) and bounded uniformly. A finite net in
\(\omega\), uniform continuity, and the common mass bound upgrade weak
convergence of the integrals to uniform convergence on this compact
set. Determinants therefore converge locally uniformly.

The limiting determinant is holomorphic off the real axis and is not
identically zero: it tends to one as \(\omega=iR\) tends to imaginary
infinity. Its nonreal zeros are isolated. Take a small circle around
\(\omega_0\), wholly within its half-plane, with no limiting zero on its
boundary and no other limiting zero inside. Rouché's theorem preserves
its positive number of zeros, counted with multiplicity. Shrinking
the circle gives the stated approximation. Each zero corresponds to
a genuine physical mode by (2.6). \(\square\)

**Theorem 8.3 (smooth-class sharpness).** For \(|a|,|b|<1\), the
supremum (3.1) is unchanged if both angular measures are required to
have strictly positive \(C^\infty\) densities with respect to surface
area, while their masses and first moments remain exactly fixed.

**Proof.** Fix a tolerance. Theorem 3.1 first supplies finite measures
and one finite real \(k\) with a nonreal growth rate within that
tolerance of the envelope. Apply Lemma 8.1 separately to the two
normalized measures, and multiply back by \(P,N\). Lemma 8.2, with
this already selected \(k\) fixed, retains an unstable root as close
as desired. The unchanged universal upper bound completes the proof.
\(\square\)

The restriction to interior moments is necessary for this formulation:
a positive density cannot have a unit-length normalized first moment.
There is also no common upper bound on the smooth densities, on their
derivatives, or on the realizing wavevectors along an extremizing
sequence. Smoothness alone does not supply such bounds.

# 9. Stable and nearly maximally unstable backgrounds with the same data

The existence of a noncrossing angular difference is an elementary
moment question. It gives a sharp illustration of what an upper
envelope can and cannot tell us about a specified background. The
limitations of inferring angular crossings from low-order moments
were already emphasized by Johns and Nagakura [JN21]. The purpose
here is to quantify the extremal growth endpoint consistent with
those moments.

**Proposition 9.1 (noncrossing compatibility).** There exist measures
satisfying (2.1) for which \(G=\mu-\nu\) has a single sign if and only if
\[
 |Pa-Nb|\leq|P-N|,                                           \tag{9.1}
\]
where \(P=N\) is interpreted as requiring \(a=b\). Every such
single-sign background has zero temporal growth at every real \(k\).

**Proof.** If \(P>N\), a single-sign \(G\) must be nonnegative,
of mass \(P-N\) and first moment \(Pa-Nb\). Its first moment
has norm at most its mass, proving necessity. Conversely, if (9.1)
holds, choose any positive measure \(\nu\) with mass \(N\) and mean
\(b\), and a positive measure \(\xi\) with mass \(P-N\) and normalized
mean \((Pa-Nb)/(P-N)\). Such measures exist by the chord construction,
with a single atom for a unit mean. Then \(\mu=\nu+\xi\) has the
required moments and \(G=\xi\geq0\). The case \(P\lt N\) follows by
interchanging the populations. If \(P=N\), a single-sign difference
of zero mass must vanish, so \(a=b\); taking
\(\mu=\nu=P\rho\) proves sufficiency.

For a nonzero single-sign \(G\), equation (2.2) is represented on
\(L^2(|G|)\) by a bounded self-adjoint operator
\(M_k\mp K_{|G||G|}\). It has no nonreal eigenvalues. If \(G=0\),
the numerator of (2.2) vanishes and no nonreal mode exists. \(\square\)

We make no claim that (9.1) characterizes the existence of every
possible stable signed-measure background. Crossing-instability
equivalence has an established continuous-distribution theorem [M22];
extending every aspect of that theorem to arbitrary singular measures
is not needed here. The phrase “noncrossing compatibility” is deliberate.

**Corollary 9.2 (sharp two-moment ambiguity).** Whenever (9.1) holds
and \(\|C(a,b)\|_2>0\), the same species masses and fluxes admit both
an exactly stable background and backgrounds whose growth at suitable
real wavevectors is arbitrarily close to
\(\sqrt{PN}\|C(a,b)\|_2\).

This follows from Proposition 9.1 and Theorem 3.1. For equal interior
means \(a=b=m\), the stable background is particularly simple:
\(\mu=P\rho,\ \nu=N\rho\) for any probability measure of mean \(m\).
The difference \((P-N)\rho\) is single-sign or zero. The unstable
sequence from Section 5 has the same two moments and growth
approaching \(\sqrt{PN}\sqrt{1-|m|^2}\). A strictly positive smooth
choice of \(\rho\) exists by (8.1); Theorem 8.3 supplies strictly
positive smooth unstable alternatives. Thus the ambiguity persists
within smooth angular fields, without a shared regularity budget.

The criterion (9.1) and the fact that moments do not determine a
distribution are elementary background. The new quantitative
content in this corollary is the exact upper endpoint supplied by
the complete dynamical envelope.

# 10. Angular coalescence and wavevector optimization do not commute

The same explicit family explains the role of a physical wavelength
restriction. Fix \(P,N>0\), \(0\leq t<1\), and the measures
\(\mu_\varepsilon,\nu_\varepsilon\) of Section 5. Write
\[
 U=\sqrt{PN}\sqrt{1-t^2}>0,\qquad
 A_R(\varepsilon)=
 \sup_{|k|\leq R}\gamma(\mu_\varepsilon,\nu_\varepsilon;k).
\]

**Theorem 10.1 (loss of uniformity in wavevector).** For every finite
nonnegative \(R\),
\[
 \lim_{\varepsilon\downarrow0}A_R(\varepsilon)=0,\qquad
 \lim_{\varepsilon\downarrow0}
       \sup_{k\in\mathbb R^3}\gamma(\mu_\varepsilon,\nu_\varepsilon;k)
       =U.                                                   \tag{10.1}
\]
All members of the family have exactly the same species masses and
normalized first moments \(t e_3\).

**Proof.** As \(\varepsilon\downarrow0\), both normalized measures
converge to
\[
 \rho_0=\frac{1+t}{2}\delta_{e_3}
       +\frac{1-t}{2}\delta_{-e_3}.
\]
Their limiting signed difference is \((P-N)\rho_0\), which is
single-sign or zero. Its nonreal spectrum is empty by Proposition 9.1
and Lemma 2.1, including in the four-component representation with
coincident directions.

The four-dimensional matrices \(L_\varepsilon(k)\) depend
continuously on \(\varepsilon,k\), including at \(\varepsilon=0\).
If the first limit in (10.1) failed, there would be
\(\varepsilon_j\to0\), \(|k_j|\leq R\), and eigenvalues
\(\omega_j\) with \(\operatorname{Im}\omega_j\geq\delta>0\).
The matrices have a uniform norm bound on this parameter set, so
the eigenvalues are bounded. After passing to a subsequence,
\(k_j\to k_*\) and \(\omega_j\to\omega_*\).
Continuity of the finite determinant gives
\(\det(L_0(k_*)-\omega_*I)=0\), while
\(\operatorname{Im}\omega_*\geq\delta\), a contradiction.

For the second limit, Section 5 gives
\[
 U\frac{\cos^2\varepsilon}
       {\sqrt{1-t^2\sin^2\varepsilon}}
 \leq \sup_k\gamma(\mu_\varepsilon,\nu_\varepsilon;k)\leq U.
                                                               \tag{10.2}
\]
The lower bound uses first \(K\to\infty\) at each fixed positive
\(\varepsilon\). Both outer bounds tend to \(U\). \(\square\)

The order of operations matters: optimizing over arbitrary real
wavevectors before taking the angular-coalescence limit retains
positive growth, whereas every fixed bounded-wavevector observation
loses it. This does not determine the sharp envelope at a prescribed
cutoff \(R\), and it does not justify extending the fast collisionless
model to arbitrarily short physical wavelengths.

# 11. Explicit algebra and reproducible diagnostics

## 11.1 A physical four-direction witness

Four-beam models themselves are established tools [AD18]. The
following example checks the signs and the physical-wavevector
requirement of Lemma 4.1 without numerical optimization.

Let \(\varphi=(1+\sqrt5)/2\). Put positive beams at \(e_1,e_2\)
and negative beams at \(e_3,-e_1\), each of mass one. The cross matrix
and a common real wavevector are
\[
 B=\begin{pmatrix}1&2\\1&1\end{pmatrix},\qquad
 k=(\varphi-1,\varphi,-\varphi).
\]
Equation (4.2) becomes
\[
 H=
 \begin{pmatrix}
 \varphi-1&-1&1&2\\
 -1&\varphi&1&1\\
 -1&-1&-\varphi&1\\
 -2&-1&1&1-\varphi
 \end{pmatrix}.
\]
Using \(\varphi^2=\varphi+1\), direct multiplication gives
\[
 H(\varphi,1,i,i\varphi)^{\mathsf T}
   =i\varphi^2(\varphi,1,i,i\varphi)^{\mathsf T},
 \qquad \|B\|_2=\varphi^2.                                  \tag{11.1}
\]
This checks physical tuning for the chosen four directions; it is
not asserted to be the global moment-envelope optimizer for those
particular moment data.

## 11.2 Diagnostic protocol

The accompanying program fixes seed 20261129050719 and records all
parameters, tolerances, software versions, and its own source hash.
It checks 240 random finite angular pairs at 1,200 real wavevectors,
60 norm-maximizing chord constructions, 32 physical tuning systems,
144 equal-mean large-wavevector rows, 34 boundary rows, and 12 exact
symbolic identities. All 24 declared checks passed in the recorded run.

The maximum relative discrepancy for the optimal cross norms was
\(1.12\times10^{-15}\); the physical tuning rate discrepancy was
\(6.80\times10^{-14}\), and the largest normalized eigenvector
residual was \(1.67\times10^{-14}\). One unequal-mean sequence reached
a rate-to-envelope ratio \(0.9999999881\), at
\(|k|\simeq2.56\times10^5\) in the program's interaction units.
That large wavevector illustrates the limitation already present
in the theorem.

![Diagnostic checks of the universal bound, norm-extremizing chords, and real-wavevector tuning. Floating-point samples support checks of the implementation; they do not prove the infinite-dimensional theorem.](figures/num_frontier_checks.png)

The bounded-wavevector search additionally supplies 66 sampled and
numerically refined estimates. Those estimates are lower bounds on
the unknown maximized rate found by the search, not certified upper
bounds. Failure to find growth in such a search does not prove
stability. The proof of Theorem 10.1 is the compactness argument above,
not this numerical plot.

![Noncommuting-limit diagnostics for a fixed-moment family. Bounded-wavevector curves are sampled estimates; the exact conclusion is Theorem 10.1. Plot values at the displayed zero floor do not certify zero growth.](figures/num_noncommuting_limits.png)



# 12. Interpretation and limits

Theorem 3.1 answers a finite-information extremal question. A computation that claims to solve exactly the same collisionless fast model for a distribution with the stated moments cannot have a temporal mode above (3.1). A positive envelope, however, does not prove that a particular background is unstable: the actual high angular moments remain unspecified.

The allowed angular measures can be sharply concentrated, and the construction can require very large \(|k|\). A finite spatial-resolution cutoff, a bound on angular derivatives or amplitudes, collisions, a nonzero vacuum term, boundary conditions, and nonlinear feedback all change the problem. No conclusion here establishes a supernova explosion mechanism, a nucleosynthesis yield, a detectable signal, or a nonlinear saturation fraction.

In particular, the block-norm estimate alone would have been insufficient. The physically essential work is to retain a common real wavevector across all beams and to handle the loss of affine independence at equal means. The complete moment-domain formula depends on both steps.

The proofs in this manuscript are written mathematical arguments. Numerical checks are diagnostic, not substitutes for the optimization proof or the limiting arguments. No Lean theorem has been compiled for this manuscript at this stage, and there has been no external peer review.

# References

[IRT17] I. Izaguirre, G. Raffelt and I. Tamborra, “Fast Pairwise Conversion of Supernova Neutrinos: A Dispersion Relation Approach,” *Physical Review Letters* **118**, 021101 (2017). DOI: [10.1103/PhysRevLett.118.021101](https://doi.org/10.1103/PhysRevLett.118.021101).

[GLMPT20] J. Giribet, M. Langer, F. Martínez Pería, F. Philipp and C. Trunk, “Spectral enclosures for a class of block operator matrices,” *Journal of Functional Analysis* **278**, 108455 (2020). DOI: [10.1016/j.jfa.2019.108455](https://doi.org/10.1016/j.jfa.2019.108455).

[M20] T. Morinaga, H. Nagakura, C. Kato and S. Yamada, “Fast neutrino-flavor conversion in the preshock region of core-collapse supernovae,” *Physical Review Research* **2**, 012046(R) (2020). DOI: [10.1103/PhysRevResearch.2.012046](https://doi.org/10.1103/PhysRevResearch.2.012046).

[F24] J. Froustey et al., “Neutrino fast flavor oscillations with moments: Linear stability analysis and application to neutron star mergers,” *Physical Review D* **109**, 043046 (2024). DOI: [10.1103/PhysRevD.109.043046](https://doi.org/10.1103/PhysRevD.109.043046). Author version: arXiv:2311.11968v3.

[FR24] D. F. G. Fiorillo and G. G. Raffelt, “Fast Flavor Conversions at the Edge of Instability in a Two-Beam Model,” *Physical Review Letters* **133**, 221004 (2024). DOI: [10.1103/PhysRevLett.133.221004](https://doi.org/10.1103/PhysRevLett.133.221004).

[K25] J. P. Kneller et al., “Quantum closures for neutrino moment transport,” *Physical Review D* **111**, 063046 (2025). DOI: [10.1103/PhysRevD.111.063046](https://doi.org/10.1103/PhysRevD.111.063046).

[FKM25] J. Froustey, J. P. Kneller and G. C. McLaughlin, “Quantum maximum entropy closure for small flavor coherence,” *Physical Review D* **111**, 063022 (2025). DOI: [10.1103/PhysRevD.111.063022](https://doi.org/10.1103/PhysRevD.111.063022).

[C25] M. Cornelius et al., “Diagnosing electron-neutrino lepton number crossings in core-collapse supernovae: A comparison of methods,” *Physical Review D* **112**, 063004 (2025). DOI: [10.1103/gqd7-4ynz](https://doi.org/10.1103/gqd7-4ynz).

[F26] J. Froustey et al., “Neutrino flavor instabilities in neutron star mergers with moment transport: Slow, fast, and collisional modes,” *Physical Review D* **113**, 063050 (2026). DOI: [10.1103/htq2-d1t7](https://doi.org/10.1103/htq2-d1t7).

[FR26] D. F. G. Fiorillo and G. G. Raffelt, “Quasilinear Theory of Fast Flavor Instabilities,” *Physical Review Letters* **137**, 171001 (2026). DOI: [10.1103/f1dk-yk6g](https://doi.org/10.1103/f1dk-yk6g).


[AD18] S. Abbar and H. Duan, “Fast neutrino flavor conversion: Roles of dense matter and spectrum crossing,” *Physical Review D* **98**, 043014 (2018). DOI: [10.1103/PhysRevD.98.043014](https://doi.org/10.1103/PhysRevD.98.043014).

[M22] T. Morinaga, “Fast neutrino flavor instability and neutrino flavor lepton number crossings,” *Physical Review D* **105**, L101301 (2022). DOI: [10.1103/PhysRevD.105.L101301](https://doi.org/10.1103/PhysRevD.105.L101301).

[KD26] A. Kost and H. Duan, “Dispersion relations of collective flavor excitations in dense neutrino media,” *Physical Review D* **114**, 103032 (2026). DOI: [10.1103/ypw5-y789](https://doi.org/10.1103/ypw5-y789).

[JN21] L. Johns and H. Nagakura, “Fast flavor instabilities and the search for neutrino angular crossings,” *Physical Review D* **103**, 123012 (2021). DOI: [10.1103/PhysRevD.103.123012](https://doi.org/10.1103/PhysRevD.103.123012).
