---
title: "Snapshot precision, hidden fluctuations and time-average noise in nonreciprocal sensors"
subtitle: "An exact four-resource region for finite-dimensional isothermal linear dynamics"
date: "29 November 2026"
---

# Abstract

Nonreciprocal linear coupling can suppress the stationary variance of a measured displacement at fixed static response and finite dissipation. We determine how this suppression constrains hidden displacement fluctuations and the noise of a long-time average. For a finite-dimensional, isothermal overdamped system with isotropic diffusion, normalize the susceptibility in the forced and measured direction to one. Let \(0< v<1\) be its stationary variance, \(h\) the total hidden variance, \(\sigma\) the entropy production rate, and \(P_0=2(1+k)\) its zero-frequency noise spectral density. Writing \(a=1-v\), the exact feasible region over all finite dimensions is
\[
k>0,\qquad vhk>(a+k)^2,\qquad
\sigma\ge\frac{a^2(v+h)}{vhk-(a+k)^2}.
\]
Every boundary point has an explicit stable two-dimensional realization; every strictly higher prescribed entropy at the same \(v,h,k\) has a three-dimensional realization. In each fixed dimension greater than two the boundary is an unattained infimum. We derive the full interval of feasible \(P_0\) under fixed hidden-variance and entropy budgets, and the exact minimum hidden variance after eliminating \(P_0\). At entropy budget \(s\), even unlimited hidden variance leaves the sharp, unattained lower limit \(P_0>2+2(1-v)^2/(sv)\). Thus vanishing snapshot variance forces divergent asymptotic noise for the ordinary time-average estimator. At the design minimizing hidden variance, the leading low-frequency noise cost is twice its unrestricted-hidden-resource infimum. A separate finite-frequency construction preserves measured variance, response and noise at finitely many frequencies with nonincreasing hidden variance and entropy, using at most two real coordinates per sampled frequency plus the measured direction. The claims concern an explicitly fixed linear thermal model and ordinary time averages; they do not include full controller costs or all possible trajectory estimators.

# 1. Physical question and relation to existing bounds

**Reading route.** Section 2 fixes the physical normalization and the four measured resources. Lemma 1 separates the entropy cost of a retained subspace from its complement. Theorem 2 applies that identity to a plane determined by the response and proves both necessity and realization. Sections 5--7 turn the region into design criteria and a statement about ordinary time averages. Section 8 is a separate finite-frequency extension. A reader interested first in the design consequence can begin with Corollaries 3--5 and then follow their proof back to Theorem 2.

A nonreciprocal sensor can move fluctuations away from its measured coordinate into auxiliary coordinates. Dechant and Lutz [1] demonstrated arbitrarily large low-frequency response-to-instantaneous-variance ratios at fixed dissipation in a two-coordinate model, together with diverging auxiliary fluctuations. That result raises an inverse design question: for a specified readout variance, how much total fluctuation must be tolerated elsewhere, and what noise remains when the signal is measured by a time average?

The distinction between instantaneous variance and a noise spectrum is essential. Under a constant force \(f\), unit static susceptibility gives mean readout \(f\). A stationary snapshot then has squared signal-to-noise ratio \(f^2/v\). The variance of an average over a long time instead has leading coefficient \(P_0\), not \(v\). General finite-frequency response inequalities [2] already distinguish these observables, and general thermodynamic correlation-time bounds [3] relate dissipation to temporal noise. We do not claim to originate either distinction or a general fluctuation-response principle.

Our question fixes four quantities simultaneously in a finite-dimensional linear thermal model. The principal result is a necessary and sufficient region, with explicit realizing matrices and all strict boundary cases. Its three-resource projection quantifies the minimum total hidden variance at each entropy budget. Its other projection gives a sharp low-frequency noise cost even when the hidden variance may grow without bound. The elementary single inequality in that projection is not the sole contribution: it has a short Cauchy--Schwarz proof, which we also give. The finite-resource joint region and its complete realization are the stronger result.

The subject is the linear theory of active material sensor elements and coupled overdamped displacements. It is a model-level theorem, not an experimentally validated material design. The covariance parametrization, entropy expression, Schur complement and interpolation mechanism used below are established tools [1--4]. Neither the previously observed auxiliary-variance divergence nor its correctly normalized leading static coefficient is claimed as a new phenomenon.

## 1.1 Fixed physical coordinates and units

Let \(Z\) be physical displacements, with a common friction \(\gamma>0\), bath temperature \(T>0\), a reference stiffness \(k_0>0\), and a real unit vector \(e\). The dimensional model is
\[
\gamma\,dZ_t=-KZ_t\,dt+F e\,dt+
\sqrt{2\gamma k_BT}\,dW_t.
\tag{1}
\]
All coordinates are even under time reversal. An external actuator maintains the linear nonconservative forces. Under
\[
\tau=k_0t/\gamma,\quad X=\sqrt{k_0/(k_BT)}Z,
\quad A=K/k_0,\quad f=F/\sqrt{k_0k_BT},
\]
the normalized model is
\[
dX_\tau=-AX_\tau\,d\tau+f e\,d\tau+\sqrt2\,dW_\tau.
\tag{2}
\]
Measured and total hidden displacement variances in physical units are \((k_BT/k_0)v\) and \((k_BT/k_0)h\). The dimensional susceptibility is \(\chi/k_0\). Entropy production in units of \(k_B\) per physical time is \((k_0/\gamma)\sigma\); the bath heat rate within this model is \((k_BT k_0/\gamma)\sigma\). The dimensional zero-frequency displacement spectrum is \((\gamma k_BT/k_0^2)P_0\).

The Euclidean coordinate metric and relative displacement units are fixed. Orthogonal coordinate changes preserve this problem; arbitrary rescaling of a hidden coordinate changes the diffusion metric and does not. The hidden resource is a sum of mean-square displacements, not a component count, material volume, hard pathwise range or complete actuator energy. Gaussian displacements have unbounded support. The force matrix is unrestricted apart from stability; additional actuator noise, bandwidth, sparsity and coupling bounds are outside this model.

# 2. Stable covariance parametrization and observables

A real matrix \(A\) is positive stable when every eigenvalue has strictly positive real part. For such \(A\), the unforced stationary process (2) has positive-definite covariance
\[
C=2\int_0^\infty e^{-At}e^{-A^Tt}\,dt,
\qquad AC+CA^T=2I.
\tag{3}
\]
The whole model class is equivalently parametrized by
\[
C=C^T>0,\quad Q^T=-Q,\quad A=(I+Q)C^{-1}.
\tag{4}
\]
Indeed \(Q=AC-I\) is skew by (3). Conversely (4) gives (3), and \(A\) is similar to \(C^{-1/2}(I+Q)C^{-1/2}\), whose Hermitian part is \(C^{-1}>0\). For any nonzero complex eigenvector \(w\) of that similar matrix,
\[
\operatorname{Re}\lambda=
\frac{w^*C^{-1}w}{w^*w}>0.
\tag{5}
\]
This proves stability, invertibility and the stationary realization. All vector spaces are real unless complexification is indicated.

Fix \(\|e\|=1\) and define
\[
\chi=e^TA^{-1}e,\qquad v=e^TCe,
\qquad h=\operatorname{tr}C-v.
\tag{6}
\]
The last quantity is the trace on \(e^\perp\), allowing all cross-covariances. The stationary Gaussian current velocity is \(-QC^{-1}X\); with diffusion \(I\), its mean squared norm gives [1]
\[
\sigma=\mathbb E\|QC^{-1}X\|^2
=\operatorname{tr}(QC^{-1}Q^T)\ge0.
\tag{7}
\]
This fixes the transpose order and thermal normalization.

Use the two-sided angular-frequency convention
\[
\begin{split}
\chi(\omega)&=e^T(A-i\omega I)^{-1}e,\\
P(\omega)&=2e^T(A-i\omega I)^{-1}
(A^T+i\omega I)^{-1}e.
\end{split}
\tag{8}
\]
This is the Fourier transform of the stationary scalar covariance, so that \(v=(2\pi)^{-1}\int_{\mathbb R}P(\omega)\,d\omega\). In particular,
\[
z=A^{-T}e,\qquad \chi=e^Tz,
\qquad P_0=P(0)=2\|z\|^2.
\tag{9}
\]
The main regime throughout Sections 3--7 is
\[
\chi=1,\qquad 0< v<1,
\qquad a=1-v>0,\qquad k=P_0/2-1.
\tag{10}
\]
At equilibrium \(Q=0\), \(\chi=v\); this regime is therefore nonequilibrium. In dimension one it is impossible. Section 8 needs no noise-suppression assumption.

| Symbol | Meaning in the normalized model |
|:--|:--|
| \(e\), \(\chi\) | Unit forced and measured direction; its static susceptibility |
| \(v\) | Stationary variance of the measured displacement |
| \(h\) | Sum of all hidden displacement variances in the fixed coordinate metric |
| \(\sigma\), \(s\) | Actual steady entropy production rate; an upper budget for that rate |
| \(P_0\), \(k\) | Zero-frequency noise spectral density; \(k=P_0/2-1\) when \(\chi=1\) |
| \(a\), \(g\) | Suppression amount \(1-v\); hidden variance within the selected response plane |
| \(\mathcal F\), \(\mathcal H\) | Minimum entropy at fixed \(v,h,k\); minimum hidden variance at fixed \(s,v\) |

In particular, \(h\) counts fluctuations across coordinates, while \(P_0\) retains their temporal effect on the observed coordinate. They have different meanings and cannot be interchanged.

# 3. A general entropy-compression identity

We first state the full matrix identity used by both results. Let \(U\) have orthonormal columns spanning a nonzero proper subspace \(S\), and extend it to an orthogonal basis. In that basis write
\[
C=\begin{pmatrix}C_r&B\\B^T&D\end{pmatrix},
\quad Q=\begin{pmatrix}K&L\\-L^T&N\end{pmatrix},
\quad \Delta=D-B^TC_r^{-1}B>0.
\tag{11}
\]
Here \(C_r=U^TCU>0\), \(K=U^TQU\) is skew and \(\Delta\) is the Schur complement.

**Lemma 1 (entropy deficit under orthogonal compression).** With \(\sigma_r=\operatorname{tr}(KC_r^{-1}K^T)\),
\[
\begin{split}
\sigma-\sigma_r={}&
\operatorname{tr}\!\left[(L-KC_r^{-1}B)\Delta^{-1}
(L-KC_r^{-1}B)^T\right]\\
&+\operatorname{tr}\!\left[[-L^T,N]C^{-1}[-L^T,N]^T\right]\ge0.
\end{split}
\tag{12}
\]
Equality holds if and only if
\[
L=0,\qquad N=0,\qquad KC_r^{-1}B=0.
\tag{13}
\]
If \(K\) is invertible these conditions also force \(B=0\); that last assertion is not valid for singular \(K\).

**Proof.** Completion of the positive quadratic form, equivalently the block inverse formula, gives for any row \((x,y)\)
\[
(x,y)C^{-1}(x,y)^T=xC_r^{-1}x^T+
(y-xC_r^{-1}B)\Delta^{-1}(y-xC_r^{-1}B)^T.
\tag{14}
\]
Sum this identity over the retained rows \([K,L]\) of \(Q\), and add the unretained rows \([-L^T,N]\) without modification. This gives (12). Both traces are squared Frobenius norms after multiplication by positive-definite square roots. Vanishing of the second forces \(L=N=0\), after which vanishing of the first is precisely the last condition in (13). These conditions are also sufficient. For the whole space compression is an identity. \(\square\)

No invariance of \(S\) under \(C\), \(Q\), or \(A\) is required.

# 4. Exact four-resource region

For \(0< v<1\), \(k>0\), and \(vhk>(a+k)^2\), define
\[
\mathcal F(v,h,k)=
\frac{a^2(v+h)}{vhk-(a+k)^2},\qquad a=1-v.
\tag{15}
\]

**Theorem 2 (complete feasible region).** Every system (4), (6)--(10) satisfies
\[
k>0,\qquad vhk>(a+k)^2,\qquad
\sigma\ge\mathcal F(v,h,k).
\tag{16}
\]
For each admissible \((v,h,k)\):

1. In dimension two the entropy is necessarily \(\mathcal F(v,h,k)\), and a stable realization exists.
2. In every fixed dimension \(n>2\), the entropy is strictly larger than \(\mathcal F(v,h,k)\), every larger prescribed value is attainable, and the boundary is its infimum.

Consequently (16) is a necessary and sufficient description over the union of all finite dimensions. Two coordinates realize the boundary; three already realize every interior entropy value. These are exact finite-dimensional realizations, not approximate response matching.

## 4.1 Necessity

Since \(e^Tz=1\), \(\|z\|^2\ge1\). If equality held then \(z=e\), and
\[
(I-Q)z=Ce
\tag{17}
\]
would imply \(v=e^TCe=1\), contrary to (10). Thus \(k>0\), and there is a unit vector \(u\perp e\) such that
\[
z=e+\sqrt{k}\,u.
\tag{18}
\]
Compress (17) onto \(S=\operatorname{span}\{e,u\}\). In its ordered orthonormal basis write
\[
C_S=\begin{pmatrix}v&c\\c&g\end{pmatrix},
\qquad Q_S=\begin{pmatrix}0&q\\-q&0\end{pmatrix}.
\]
The two components of (17) give
\[
q=\frac{a}{\sqrt{k}},\qquad
c=\frac{a+k}{\sqrt{k}}.
\tag{19}
\]
Positive definiteness yields \(vgk>(a+k)^2\). Also \(g\le h\), with strict inequality whenever \(n>2\): the covariance restricted to the nonzero complement \(S^\perp\) has positive trace.

Lemma 1 and the explicit inverse of \(C_S\) imply
\[
\sigma\ge\frac{q^2(v+g)}{vg-c^2}
=\mathcal F(v,g,k).
\tag{20}
\]
For every feasible \(g\),
\[
\frac{\partial\mathcal F(v,g,k)}{\partial g}
=-\frac{a^2\big[(a+k)^2+v^2k\big]}
{[vgk-(a+k)^2]^2}<0.
\tag{21}
\]
Hence (20) is at least \(\mathcal F(v,h,k)\), strictly so if \(n>2\). When \(n=2\), the plane is the whole space, so equality is necessary. This proves all necessity and strictness statements.

## 4.2 Boundary realization

For admissible \(v,h,k\), choose \(q,c\) from (19) and set
\[
C_2=\begin{pmatrix}v&c\\c&h\end{pmatrix},\qquad
Q_2=\begin{pmatrix}0&q\\-q&0\end{pmatrix},\qquad
A_2=(I+Q_2)C_2^{-1},\qquad e=(1,0)^T.
\tag{22}
\]
The strict feasibility condition in (16) is exactly \(\det C_2>0\), since \(v>0\). Equation (5) proves positive stability. Direct substitution into (17) gives \(A_2^{-T}e=(1,\sqrt{k})^T\), proving \(\chi=1\), \(P_0=2(1+k)\) and entropy \(\mathcal F(v,h,k)\). In a fixed two-dimensional measured basis, the only additional choice is simultaneous reflection of the hidden coordinate, changing the signs of \(q,c\) and the hidden response component.

## 4.3 Every strict interior point

Fix the same \(v,h,k\), and prescribe \(s>\mathcal F(v,h,k)\). Define
\[
g=\frac{s(a+k)^2+a^2v}{svk-a^2}.
\tag{23}
\]
To check the signs, let \(B=(a+k)^2\). Equation (15) implies
\[
\mathcal F(v,h,k)vk-a^2
=\frac{a^2(v^2k+B)}{vhk-B}>0.
\]
Thus the denominator of (23) is positive. Also
\[
g-\frac{B}{vk}=
\frac{a^2(v^2k+B)}{vk(svk-a^2)}>0,
\]
while \(s>\mathcal F(v,h,k)\) is precisely \(g< h\). The active two-dimensional realization (22), with \(h\) replaced by \(g\), has entropy \(s\). Append an independent equilibrium coordinate of covariance \(h-g>0\). The full covariance is \(C_2\oplus(h-g)\), the full skew matrix is \(Q_2\oplus0\), and the extra drift is \(1/(h-g)\). All four prescribed values are unchanged except that total hidden variance becomes exactly \(h\).

For any fixed \(n>3\), distribute \(h-g\) into \(n-2\) equal positive equilibrium variances. As \(s\downarrow\mathcal F(v,h,k)\), these extra variances tend to zero and their damping diverges. The boundary is therefore the infimum in each such dimension but is not attained. No uniform damping or actuator-bandwidth bound is part of this assertion. This completes the proof of Theorem 2. \(\square\)

# 5. Fixed budgets: the full noise interval and its static projection

**Corollary 3 (noise interval).** Fix \(v\in(0,1)\), total hidden variance \(h>0\), and entropy budget \(s>0\). A noise value \(P_0=2(1+k)\) with \(k>0\) is feasible in some finite dimension if and only if
\[
k^2-(vh-2a)k+a^2\left(1+\frac{v+h}{s}\right)\le0.
\tag{24}
\]
If feasible, all such \(k\) form the closed positive interval
\[
k_-\le k\le k_+,\qquad
k_\pm=\frac{vh-2a\pm\sqrt{\Delta}}2,
\tag{25}
\]
where
\[
\Delta=vh(vh-4a)-\frac{4a^2(v+h)}s\ge0.
\tag{26}
\]
Dimension two realizes every point of the interval with \(\sigma\le s\). Fixed dimensions greater than two require strict inequality in (24); their feasible interval is open. If \(\Delta=0\), only dimension two is feasible.

**Proof.** Multiplication of (15) by its positive denominator shows that \(\mathcal F\le s\) is (24). Conversely (24) implies \(vhk-(a+k)^2\ge a^2(v+h)/s>0\), so multiplying back introduces no spurious singular points. Theorem 2 supplies realization and the strict higher-dimensional case. A feasible positive \(k\) forces \(vh>4a\) because \((a+k)^2/k\ge4a\). Conversely \(\Delta\ge0\) with positive \(v,h\) forces \(vh>4a\); thus the root sum \(vh-2a\) and root product are positive. Equations (25)--(26) follow from the quadratic formula. \(\square\)

If \(h\) is an upper budget rather than an exact resource, the same criterion uses that upper budget, because \(\mathcal F\) is strictly decreasing in \(h\). When \(\Delta>0\), interval endpoints exhaust the entropy budget; interior points have a two-dimensional realization with strictly smaller entropy, or a three-dimensional realization at exactly \(s\).

## 5.1 Eliminating zero-frequency noise

For fixed \(v,h\), put \(b=vh-2a\). The denominator in (15) has the exact completion
\[
vhk-(a+k)^2
=\frac{vh(vh-4a)}4-\left(k-\frac b2\right)^2.
\tag{27}
\]
It is positive for some \(k>0\) exactly when \(vh>4a\). Its maximum occurs uniquely at \(k_*=b/2\). Therefore the static three-resource frontier is
\[
vh>4a,\qquad
\sigma\ge\mathcal S(v,h):=
\frac{4a^2(v+h)}{vh(vh-4a)}.
\tag{28}
\]
This is both necessary and sufficient over all finite dimensions. The minimizing system is (22) at \(k_*\). In dimension two, varying \(k\) over the interval where (27) is positive gives a continuous entropy diverging at both endpoints; hence every \(\sigma\ge\mathcal S\) is attainable if \(P_0\) is not prescribed. This does not contradict the unique entropy in dimension two when all of \(v,h,k\) are fixed. For every fixed \(n>2\), only \(\sigma>\mathcal S\) is attained and the same value is the infimum, by Section 4.3.

The exact nonnegative optimality deficit is
\[
\mathcal F(v,h,k)-\mathcal S(v,h)
=\frac{a^2(v+h)(k-b/2)^2}
{\big[vhk-(a+k)^2\big]\,vh(vh-4a)/4}.
\tag{29}
\]
Thus the optimum is certified globally and uniquely, not merely by a stationary derivative.

**Corollary 4 (minimum hidden variance).** For \(s>0\) and \(0< v<1\), the least hidden variance under \(\sigma\le s\) is
\[
\mathcal H(s,v)=\frac{2a}{sv^2}
\left[a+sv+\sqrt{(a+sv)^2+sv^3}\right].
\tag{30}
\]
It is attained in dimension two with \(\sigma=s\), and is a strict lower bound and infimum in each fixed dimension greater than two. At that minimum the noise interval collapses to
\[
k_*=(v\mathcal H-2a)/2,\qquad
P_{0,*}=v(\mathcal H+2).
\tag{31}
\]

**Proof.** Inequality \(\mathcal S(v,h)\le s\) becomes
\[
sv^2h^2-4a(sv+a)h-4a^2v\ge0.
\tag{32}
\]
Its constant term is negative, so it has one positive root, namely (30). The polynomial is negative at \(h=4a/v\), putting that root in the strict feasible region. Equation (26) vanishes there and gives (31). The realizations and strictness follow from Theorem 2. \(\square\)

A finite hidden budget \(H\) requires \(v>4/(H+4)\), even with unlimited entropy. At fixed finite \(s\),
\[
\lim_{v\downarrow0}sv^2\mathcal H(s,v)=4,
\qquad
\lim_{v\downarrow0}svP_{0,*}=4.
\tag{33}
\]
Both limits and their attainable leading coefficients are consistent with the two-coordinate construction in [1] after conversion from its finite-frequency response normalization to the static constraint here. In particular, that construction already implicitly exhibits the \(P_0\sim4/(sv)\) averaging-noise divergence. Neither that example of divergence nor the inverse-square hidden-variance scaling is claimed as new. Their novelty cannot be inferred by comparing unconverted coefficients. The arbitrary-dimensional necessity and finite-parameter joint region are the objects established by this proof.

For fixed \(v\), formula (30) also gives
\[
\lim_{s\to\infty}\mathcal H(s,v)=\frac{4a}{v},
\qquad
\lim_{s\downarrow0}s\mathcal H(s,v)=\frac{4a^2}{v^2}.
\]
Entropy zero is infeasible when \(v<1\). A numerically stable form of the same formula is
\[
\mathcal H(s,v)=\frac{4a(a+sv)}{sv^2}
+\frac{2av}{\sqrt{(a+sv)^2+sv^3}+a+sv}.
\]
For a different prescribed positive susceptibility \(\chi=\kappa\) and \(0< v<\kappa\), replace \(C\) by \(C/\kappa\) and leave \(Q\) unchanged. Then \(v,h,\chi\) are divided by \(\kappa\), while entropy is multiplied by \(\kappa\). Applying (28) and undoing this normalization gives
\[
vh>4\kappa(\kappa-v),\qquad
\sigma\ge\frac{4(\kappa-v)^2(v+h)}
{vh[\,vh-4\kappa(\kappa-v)\,]}.
\]
These are scaling consequences of the same theorem, with the same attainment distinctions.

# 6. A noise cost that unlimited hidden variance cannot remove

**Corollary 5 (sharp low-frequency infimum).** At fixed \(v\in(0,1)\) and \(s>0\), every admissible system with \(\sigma\le s\) obeys
\[
P_0>2+\frac{2(1-v)^2}{sv}.
\tag{34}
\]
The right side is the infimum over all finite-dimensional realizations when no bound is imposed on \(h\). It is not attained for finite positive-definite covariance.

**Proof.** Rearrangement of (24) is equivalent to
\[
svk>a^2,\qquad
h\ge\frac{s(a+k)^2+a^2v}{svk-a^2}.
\tag{35}
\]
To see why the first inequality must be strict, the rearranged inequality is \(h(svk-a^2)\ge s(a+k)^2+a^2v>0\). This proves (34). Conversely let \(k\downarrow a^2/(sv)\) from above, choose equality in (35), and use (22). These are stable two-dimensional systems of entropy exactly \(s\); their \(h\) tends to infinity and their \(P_0\) tends to the stated value. \(\square\)

The weak non-strict product inequality \(\sigma vk\ge a^2\) has a simpler argument. From (17), \(a=e^TQ(z-e)\). Since
\[
\|Qe\|^2
=\|QC^{-1/2}C^{1/2}e\|^2\le\sigma v,
\]
Cauchy--Schwarz with \(\|z-e\|^2=k\) gives \(a^2\le\sigma vk\). The strict finite-resource boundary, sharpness, all realizations and full interval (25) require more than this product estimate. We include the short argument to make clear which part is elementary.

At small \(v\), the infimum in (34) has leading coefficient \(2/(sv)\), whereas the hidden-resource-minimizing design in (31) has coefficient \(4/(sv)\). Thus minimizing hidden fluctuation and minimizing long-time average noise are distinct objectives. The factor of two compares two precisely specified optimizations in this model. It is not a factor-of-two improvement over a different paper's normalization.

## 6.1 A nonsingular calibration example

Let \(v=1/2\) and \(h=8\). Then the entropy-minimizing point has
\[
a=1/2,\quad k_*=3/2,\quad
P_0=5,\quad \sigma=\mathcal S(1/2,8)=17/16.
\tag{36}
\]
Equation (22) gives
\[
q=1/\sqrt6,\quad c=2\sqrt6/3,\quad
\det C=4/3,\quad \operatorname{tr}A=51/8,\quad\det A=7/8.
\]
The covariance is strictly positive and the drift strictly stable. At the same \(v\) and entropy budget \(s=17/16\), the infimum with unlimited hidden variance is \(P_0=50/17\); it cannot be reached by any finite \(h\). This example illustrates the two objectives without claiming a fabricated material realization.

![Analytic resource tradeoff. Left: the complete feasible interval of zero-frequency noise at fixed measured variance and entropy budget, plotted against available hidden variance. Its lower edge approaches an unattained limit as the hidden resource diverges. Right: minimizing hidden variance and minimizing averaging noise lead to different small-variance coefficients, four and two respectively. Curves are evaluations of the proved formulas, not experimental data.](figures/resource_tradeoff.png)

# 7. Meaning for the time-average estimator

**Proposition 6 (asymptotic averaging noise).** Let \(Y_t=e^TX_t\) be stationary, at zero force or at any constant force for which (2) is used, and let \(\overline Y_T=T^{-1}\int_0^T Y_t\,dt\). Then
\[
\lim_{T\to\infty}T\operatorname{Var}(\overline Y_T)=P_0.
\tag{37}
\]
Under \(\chi=1\), its stationary mean is \(f\), so (34) is a sharp infimum for the asymptotic variance coefficient of this constant-force estimator at given \(v,s\).

**Proof.** A constant force changes the mean to \(fA^{-1}e\) and leaves covariance unchanged. For \(t\ge0\), the scalar stationary covariance is
\[
R(t)=\operatorname{Cov}(Y_t,Y_0)=e^Te^{-At}Ce.
\]
It is even when extended to negative times. Positive stability implies an exponential upper bound on \(\|e^{-At}\|\) with a possibly dimension-dependent constant, so \(R\) is absolutely integrable. Expanding the double integral for the average gives
\[
T\operatorname{Var}(\overline Y_T)
=2\int_0^T(1-t/T)R(t)\,dt
\longrightarrow 2e^TA^{-1}Ce
\tag{38}
\]
by dominated convergence. Multiplying (3) on the left by \(A^{-1}\) and on the right by \(A^{-T}\) gives
\[
A^{-1}C+CA^{-T}=2A^{-1}A^{-T}.
\]
The two scalar quadratic forms on the left are equal by transposition. Consequently the limit in (38) equals \(2e^TA^{-1}A^{-T}e=2\|z\|^2=P_0\). \(\square\)

The exact finite-time identity is
\[
T\operatorname{Var}(\overline Y_T)
=P_0-\frac2T e^TA^{-2}(I-e^{-AT})Ce.
\tag{39}
\]
It follows by integrating the matrix exponential twice. We assert no universal sign for its correction and no convergence time uniform over the resource frontier. The result concerns the ordinary time average, not every estimator using a full observed trajectory, and not every nonzero-frequency signal. Such distinctions are required when relating the result to general correlation-time and fluctuation-response bounds [2,3].

# 8. Finite-frequency realization with nonincreasing resources

The same compression principle has a consequence outside the static suppression regime. Keep (4), (6)--(8), but do not require \(\chi=1\) or \(v<1\). For any real \(\omega\), put
\[
z_\omega=(A^T+i\omega I)^{-1}e
=(I-Q+i\omega C)^{-1}Ce.
\tag{40}
\]
The inverse exists: the Hermitian part of \(I-Q+i\omega C\) is \(I\). Also \(\chi(\omega)=z_\omega^*e\) and \(P(\omega)=2\|z_\omega\|^2\).

**Theorem 7 (sampled response and noise compression).** For any \(m\) prescribed nonzero real frequencies, there is a stable isotropic OU realization of dimension at most \(\min(n,2m+1)\) preserving \(v\), \(\chi(\omega_j)\) and \(P(\omega_j)\) for every \(j\), with no greater \(h\) or \(\sigma\). If a dimension is removed, \(h\) strictly decreases. If the static response and zero-frequency noise are also prescribed, the dimension bound is \(\min(n,2m+2)\).

**Proof.** Take the real subspace
\[
S=\operatorname{span}_{\mathbb R}
\{e,\operatorname{Re}z_{\omega_j},\operatorname{Im}z_{\omega_j}:1\le j\le m\}
\tag{41}
\]
and an orthonormal basis matrix \(U\) of its actual span. Let
\[
C_r=U^TCU,\quad Q_r=U^TQU,\quad e_r=U^Te,
\quad A_r=(I+Q_r)C_r^{-1}.
\]
Positive definiteness, skew symmetry, unit norm of \(e_r\) and stability follow as in Section 2. Since \(e\) and the real and imaginary parts of each \(z_j\) belong to \(S\), writing \(z_j=Uz_j^r\) and compressing its equation gives
\[
(I-Q_r+i\omega_j C_r)z_j^r=C_r e_r.
\tag{42}
\]
The coefficient has Hermitian part \(I\), so this is the adjoint response vector of the reduced model. The real isometry \(U\), extended to complex vectors, preserves both \(z_j^*e\) and \(\|z_j\|\). It therefore preserves both response and noise. It also preserves \(e^TCe\). In the orthogonal block basis, \(h-h_r=\operatorname{tr}D\), positive if any dimension is removed. Lemma 1 gives \(\sigma_r\le\sigma\), with its complete equality conditions (13). Including the one real vector \(z_0\) preserves the static data and adds at most one dimension. Negative frequencies are already preserved by complex conjugation. \(\square\)

This is a new stable OU realization. It is generally not the pathwise projection \(U^TX_t\), which need not be Markov; in general \(A_r\ne U^TAU\). Entropy monotonicity here is proved by (12), not asserted as a path-space coarse-graining identity. When \(Q_r\) is singular, equal entropy may coexist with nonzero covariance cross-block \(B\); omitting that case would give an incorrect equality classification.

For constraints depending only on these finitely sampled observables, any coordinatewise nondecreasing objective in \((h,\sigma)\) therefore has no need for a larger realization to improve its value. This statement reduces the dimension of an optimization; it does not solve the remaining optimization, establish minimality of the bound, preserve a whole band or frequency derivatives, or preserve additional architecture and drift constraints.

Projection interpolation and its structure-preserving variants are classical [4]. The proof uses that mechanism. The specific combination retained here is stationary variance, scalar noise spectrum and response, with both stated OU resources nonincreasing. We do not infer passivity of the measured susceptibility from port-Hamiltonian terminology: measured displacement is not automatically a power-conjugate output.

# 9. Scope, source comparison and verification limits

The exact region holds for all finite dimensions in the specified equal-temperature, equal-friction, linear model. Additional hidden coordinates cannot improve its boundary when total hidden variance is counted. The full force matrix remains unrestricted. These qualifications are material: imposing a coupling cap, relaxation-rate bound, geometry or controller noise changes the feasible set and can invalidate the attainment constructions. Odd variables, inertia, nonlinearity, unequal temperatures and colored baths require different models. No result is inferred for them by silently omitting costs.

The closest physical work [1] supplies the nonequilibrium sensing mechanism and the divergent-auxiliary-fluctuation example. Reference [2] treats substantially broader Markov dynamics and gives \(P_0\ge2\chi^2=2\) for our normalized additive-force perturbation, together with a broadband constraint. Neither result is replaced by our narrower exact resource region. Reference [4] prevents attributing general projection interpolation to this study.

Reference [3, Eq. (9)] bounds correlation time by \(\tau_Y\ge v/[D_Y+\sigma\operatorname{Var}_{\sigma}(Y)]\), where the last variance uses the entropy-weighted stationary distribution. This general bound applies to unbounded linear Gaussian observables; only its subsequent range-based simplification requires bounded observables. Here \(D_Y=1\), and the Gaussian fourth-moment identity gives \(\operatorname{Var}_{\sigma}(Y)=v+2\|Qe\|^2/\sigma\). Its direct substitution therefore yields
\[
P_0\ge\frac{2v^2}{1+\sigma v+2\|Qe\|^2}
\ge\frac{2v^2}{1+3\sigma v}.
\]
This direct consequence neither imposes \(\chi=1\) nor determines the four-resource region. The paper's general variational representation remains a possible analytical tool; we do not claim that its broad framework cannot be used in another derivation.

The recent frequency-domain theory [5, Eqs. (92)--(95)] distinguishes additive-force perturbations from logarithmic-mobility perturbations: the former gives the kinetic response bound and the latter an entropy-production bound. The continuous-system end matter of [6, Eq. (A4) and Table 2] makes the same distinction. The time-domain Langevin theory [7] treats local force, mobility and temperature responses, including finite-time fluctuation inequalities. The entropy bound for a different perturbation cannot simply be applied to the fixed additive-force problem here. In the specific results inspected, these works do not optimize total hidden variance over all stable OU realizations or provide the same necessary and sufficient joint region.

Reference [8, Eqs. (2)--(3)] bounds the mismatch between causal susceptibility and an equilibrium-style reference in finite-state jump processes. Its constants include the minimal stationary probability and reversible spectral gap, so substituting our continuous Gaussian coordinates is not justified. The general spectral bounds in [9] likewise involve variational constants and, in the explicit dissipative version, an observable range. These are relevant neighboring questions; they do not establish the realization classification proved here in the portions inspected.

The low-frequency product inequality alone is elementary, and the known construction already implies an averaging-noise divergence. The proposed increment consists of the exact joint region, arbitrary-dimensional converse, complete finite-budget noise interval, stable realization and sharp tradeoff between the two design objectives. The source comparison establishes a bounded difference from the inspected results; it is not a global priority certification.

The documented review examined the published text of [1] and its earlier author manuscript including Appendix B; the final publisher supplement was not retrievable. It examined publication metadata and the author versions of [2--4], as well as the publisher version of [4] available through the authors' university repository. The final published full text of [2] was not available through the current access route. References [5--9] were assessed from the linked author versions and the specific main-text or supplementary formulas identified above. We have not verified journal publication for [5--9] and do not use them as formally published flagship benchmarks. Version URLs are retained because displayed HTML dates can differ from the arXiv version metadata.

The results are proved analytically above. Supplementary scripts check symbolic identities, explicit realizations, random higher-dimensional instances, sampled-frequency compression and the finite-time expression. Those diagnostics can expose algebra or code errors but do not prove the universal statements. No Lean kernel verification, experimental validation or external journal peer review is claimed.

# References

[1] A. Dechant and E. Lutz, "Fundamental limits on nonequilibrium sensing," *Nature Communications* **16**, 10227 (2025). DOI: [10.1038/s41467-025-65058-7](https://doi.org/10.1038/s41467-025-65058-7). Published open text: [PMC12635388](https://pmc.ncbi.nlm.nih.gov/articles/PMC12635388/). Earlier author manuscript: [arXiv:2407.17831](https://arxiv.org/abs/2407.17831).

[2] A. Dechant, "Finite-Frequency Fluctuation-Response Inequality," *Physical Review Letters* **136**, 207101 (2026). DOI: [10.1103/3hs9-dz3d](https://doi.org/10.1103/3hs9-dz3d). Author manuscript: [arXiv:2510.15228v1](https://arxiv.org/html/2510.15228v1).

[3] A. Dechant, J. Garnier-Brun and S.-i. Sasa, "Thermodynamic Bounds on Correlation Times," *Physical Review Letters* **131**, 167101 (2023). DOI: [10.1103/PhysRevLett.131.167101](https://doi.org/10.1103/PhysRevLett.131.167101). Author manuscript: [arXiv:2303.13038](https://arxiv.org/pdf/2303.13038).

[4] S. Gugercin, R. V. Polyuga, C. Beattie and A. van der Schaft, "Structure-preserving tangential interpolation for model reduction of port-Hamiltonian systems," *Automatica* **48**, 1963--1974 (2012). DOI: [10.1016/j.automatica.2012.05.052](https://doi.org/10.1016/j.automatica.2012.05.052). Author manuscript: [arXiv:1101.3485v2](https://arxiv.org/pdf/1101.3485v2). Published version: [University of Groningen](https://pure.rug.nl/ws/portalfiles/portal/2478681/2012AutomaticaGugercin.pdf).

[5] E. Kwon, H.-M. Chun, H. Park and J. S. Lee, "Nonequilibrium Fluctuation--Response Theory in the Frequency Domain," author preprint [arXiv:2605.05038v1](https://arxiv.org/html/2605.05038v1) (2026).

[6] J. Zheng and Z. Lu, "Thermodynamic and Kinetic Bounds for Finite-frequency Fluctuation-Response," author preprint [arXiv:2602.18631v1](https://arxiv.org/html/2602.18631v1) (2026).

[7] H.-M. Chun, E. Kwon, H. Park and J. S. Lee, "Fluctuation-Response Theory for Nonequilibrium Langevin Dynamics," author preprint [arXiv:2601.16387v1](https://arxiv.org/html/2601.16387v1) (2026).

[8] J. Gu, "Spectral Fluctuation--Dissipation--Response Inequalities," author preprint [arXiv:2604.20362v1](https://arxiv.org/html/2604.20362v1) (2026).

[9] A. Dechant, "Thermodynamic constraints on the power spectral density in and out of equilibrium," author preprint [arXiv:2306.00417v1](https://arxiv.org/pdf/2306.00417v1) (2023).
