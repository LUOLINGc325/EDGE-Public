# Stress-scan tomography of diffusion in complex-fluid tube flow

## Two-radius identifiability, centroid completion, and sharp local resolution

### Abstract

A Taylor–Aris experiment measures a macroscopic spreading rate, whereas a complex fluid can possess several distinct, stress-dependent local diffusion coefficients. We study which of those coefficients are determined by ideal tube-flow measurements. The model is a homogeneous material in a straight circular tube, with a general local stress–shear relation, conservative Fick diffusion, and a reflecting conormal boundary. The unknown radial–axial diffusion block is symmetric and positive definite. At a common wall stress, two distinct tube radii separate the measured effective diffusivity into a radius-independent contribution and a contribution proportional to the fourth power of the radius. We prove that the resulting pressure scans determine the shear law, the radial diffusivity, and the Schur complement of the radial–axial block. No additional radius, and no collection of asymptotic axial cumulant rates, distinguishes tensors with the same two diffusion invariants. The missing coupling is an exact coordinate freedom, rather than an approximation associated with a large Péclet number. For arbitrary rheology, a coordinate obtained by integrating the measured mean flow converts the transverse inverse problem into three integrations; the other diffusion invariant requires one integration. This gives local reconstruction on finite positive-stress windows, an exact description of the information retained about the unscanned core, and matching deterministic recovery rates under a stated finite-smoothness assumption. One additional limiting conditional-centroid profile at the highest scanned stress completes the radial–axial block; we derive its exact moment equation, conormal flux, and spectral convergence. With calibrated flow and geometry, we prove a sharp joint noise rate for the completed block and construct physical material families attaining both lower bounds. We also give a positive single-radius counterexample and explicit noise-amplification constants for the two-radius separation. The results identify the information content of a specified measurement model; they do not derive a microscopic diffusion–viscosity law or establish experimental validity of the Fick closure.

## 1. Question, context, and contribution

Taylor and Aris established the enhancement of longitudinal dispersion when transverse diffusion samples a nonuniform velocity field [1,2]. Generalized Taylor theory already provides effective-transport formulas for spatially varying transverse and longitudinal diffusivities, including cylindrical geometry [3,4]. Using shear dispersion to measure a diffusion coefficient is also established [5]. The present question is more specific: when the local diffusion coefficients are unknown functions of stress, what information is contained in the functions consisting of mean axial velocity and asymptotic axial diffusivity, measured across wall stress and tube radius?

Boyko and Stone recently developed a forward theory for shear-dependent viscosity and diffusivity, using an approximate local Stokes–Einstein relation, and discussed the unresolved physical relation between flow-dependent viscosity and diffusion [6]. Their question motivates an inverse experiment without imposing that relation. We treat the local diffusivity functions as independent unknowns. This does not answer their microscopic constitutive question: it establishes what an idealized macroscopic experiment can, and cannot, identify within an explicit transport equation.

There are two essential distinctions from previous inverse uses of shear dispersion. First, a scalar diffusivity or a prescribed one-parameter diffusion law is not the unknown considered here. We allow three functions in a radial–axial tensor block. Second, our principal data are two long-time coefficients, scanned across stress. Reconstruction from an entire time-dependent concentration signal is a different inverse problem; for example, velocity-profile reconstruction from upstream and downstream concentration histories has already been studied [7].

Spatially resolved long-time structure also has an established literature. Wu, Fu, and Wang examined radial shape functions and curved concentration surfaces in classical tube dispersion [17]. Centered conditional first moments are standard generalized-Taylor cell quantities; Wang and coauthors explicitly interpret a Brenner field in this way and derive its cell equations [16]. We use that established observable for material identification. The additional inverse result concerns completing the unknown tensor block and quantifying its joint noise cost.

The contributions are the following connected results. A two-radius stress scan identifies exactly two diffusion invariants. A coordinate transformation describes the complete remaining tensor freedom and preserves the entire asymptotic axial cumulant-generating function. An identity involving the measured mean flow reduces the inverse problem for arbitrary rheology to a third-order Volterra problem, without a power-law assumption. This reduction yields a finite-window classification and matching upper and lower resolution bounds. An additional spatial conditional-centroid profile then recovers the missing coupling and axial entry. Its exact moment equation yields a spectral convergence estimate, and an explicit physical parameter class supports matching joint noise bounds for the completed block. Classical forward Taylor formulas and capillary-flow inversion are used transparently as background, not relabelled as new discoveries.

## 2. Model and observables

### 2.1. Material law and tube family

Let a tube have radius R>0 and let S>0 denote its wall shear stress. The local shear stress is


$$
\tau=Sr/R,\qquad 0\le r\le R.
$$


The pressure gradient required to maintain this wall stress has magnitude 2S/R. Consequently, comparing different radii at the same S means changing the pressure gradient. The formulas below do not apply to an unadjusted comparison at fixed pressure gradient.

Let $\gamma(\tau)$ be the local shear rate. We assume $\gamma(0)=0$, $\gamma(\tau)>0$ for $\tau>0$, and sufficient local smoothness for the stated derivatives. The velocity is fully developed, axisymmetric, and satisfies no slip:


$$
u_{R,S}(r)=R\int_{r/R}^{1}\gamma(S\rho)\,d\rho.
\tag{2.1}
$$


We do not assume a power law or a Stokes–Einstein relation. If one wishes to restrict to a monotone constitutive relation, the additional condition $\gamma'\ge0$ can be imposed; none of the inverse identities needs it.

The material has a local radial–axial diffusion block


$$
D(\tau)=\begin{pmatrix}a(\tau)&b(\tau)\\ b(\tau)&c(\tau)\end{pmatrix},
\qquad
h(\tau)=a(\tau)^{-1},\qquad
d(\tau)=c(\tau)-\frac{b(\tau)^2}{a(\tau)}.
\tag{2.2}
$$


Thus positive definiteness is equivalent to $a>0$ and $d>0$. On each compact stress range, all coefficients are bounded and the tensor is uniformly positive definite. They are shared by all tubes: dependence on the distance to a wall or on R separately is excluded.

Axis regularity is part of the model. For example, it suffices that a and c have smooth even extensions in stress near zero, and that $b(\tau)=\tau\beta(\tau^2)$ there with smooth $\beta$. These conditions make $b(Sr/R)e_r$ regular at the axis. The velocity field is assumed regular enough for the reflected diffusion and the elementary generator calculations below; smooth coefficients satisfying these conditions suffice. Statements about finite positive-stress windows require only the corresponding interior smoothness.

The identified tensor is the two-by-two radial–axial block. An azimuthal diffusion coefficient does not enter axisymmetric concentration measurements. For a three-dimensional realization, one may choose the transverse block $aI_2$ and the cross vector $be_r$; more general azimuthal coefficients remain outside the identification claim.

### 2.2. Conservative transport and the boundary condition

For an axisymmetric concentration p(r,z,t), the equation is


$$
\partial_t p+u\partial_zp
=\frac1r\partial_r\{r(a\partial_rp+b\partial_zp)\}
+\partial_z(b\partial_rp+c\partial_zp),
\tag{2.3}
$$


with local coefficients evaluated at $Sr/R$. At the wall,


$$
a\partial_rp+b\partial_zp=0\quad(r=R).
\tag{2.4}
$$


This is a conormal no-flux condition. Replacing it by $\partial_rp=0$ when $b\ne0$ changes the model and invalidates the conclusions.

There is no additional transverse advective or potential term. Integrating (2.3) over z gives the radial Fick equation. Its invariant area measure is


$$
\pi_R(dr)=\frac{2r}{R^2}\,dr.
\tag{2.5}
$$


This uniform cross-sectional concentration is a substantive assumption about the transport closure. It differs from closures containing $\partial_r(a p)$ in the radial flux, which can have a nonuniform stationary concentration. Recent orientationally averaged Brownian-rod models provide relevant examples of that distinction [8,9].

Let $(r_t,Z_t)$ denote the reflected diffusion associated with (2.3). The backward generator on axisymmetric functions is


$$
\mathcal L f
=\frac1r\partial_r\{r(a f_r+b f_z)\}
+\partial_z(b f_r+c f_z)+u f_z,
\tag{2.6}
$$


with the same conormal boundary condition on test functions. A concrete construction uses a normally reflected diffusion $X_t$ on the disk $\{|x|\le R\}$, with generator $\nabla_x\cdot(a\nabla_x)$, and an independent one-dimensional Brownian motion B. Smooth coefficients and the smooth disk boundary fit standard reflected-diffusion existence theory [12]. Write $r_t=|X_t|$, and set

$$
\zeta_t-\zeta_0=\int_0^t u(r_s)\,ds+
\int_0^t\sqrt{2d(r_s)}\,dB_s,\qquad
Z_t=\zeta_t+\Phi(r_t),\quad \Phi'=b/a.
$$

Itô's formula gives radial–axial covariance $2b\,dt$, axial variance coefficient $2c\,dt$, and axial drift $u+(rb)'/r$, exactly as in (2.6). At the wall the transformed reflection direction is proportional to $(a,b)$ in the radial–axial plane, so its test-function condition is conormal. Thus this construction realizes the stated Fick equation and its boundary condition. The uniform area measure is invariant for the radial generator by integration by parts; compactness, ellipticity, and the Neumann spectral gap make its radial marginal ergodic. We use this process to derive the measured variance from its moments.

The two principal observables are


$$
U(R,S)=\lim_{t\to\infty}\frac{\mathbb E(Z_t-Z_0)}t,
\qquad
K(R,S)=\lim_{t\to\infty}\frac{\operatorname{Var}(Z_t-Z_0)}{2t}.
\tag{2.7}
$$


Bounded deterministic initial positions, or initial distributions with finite second axial moment, suffice. A stationary radial release is convenient but is not necessary for these limits.

## 3. Forward transport and the invisible coupling

### Theorem 3.1. Physical mean and variance

Write


$$
\langle f\rangle_R=\frac2{R^2}\int_0^R r f(r)\,dr,
\qquad U=\langle u\rangle_R,
\qquad F(r)=\int_0^r s[u(s)-U]ds.
\tag{3.1}
$$


Then the limits in (2.7) exist and


$$
K(R,S)=\langle d\rangle_R+
\frac2{R^2}\int_0^R\frac{F(r)^2}{r a(Sr/R)}dr.
\tag{3.2}
$$


The integrand at r=0 is understood by continuity. For b=0, this is the zero-potential cylindrical specialization of the established generalized Taylor formula [3,4]. The role of the argument here is to establish its exact extension to the stated conormal tensor model.

**Proof.** Because $F(R)=0$, the radial function $\psi$, defined up to a constant by


$$
\psi'(r)=-\frac{F(r)/r+b(Sr/R)}{a(Sr/R)},
\tag{3.3}
$$


is bounded and regular at the axis. The test function $z+\psi(r)$ satisfies the conormal condition at R, and direct substitution into (2.6) gives


$$
\mathcal L[z+\psi(r)]
=u+\frac1r\partial_r[-F(r)]=U.
$$


Consequently,


$$
M_t=Z_t-Z_0+\psi(r_t)-\psi(r_0)-Ut
\tag{3.4}
$$


is a continuous martingale. Its quadratic variation is


$$
\langle M\rangle_t
=2\int_0^t[c+2b\psi'+a(\psi')^2](r_s)ds
=2\int_0^t\left[d+\frac{F^2}{r^2a}\right](r_s)ds.
\tag{3.5}
$$


The second equality follows by completing the square and using (3.3). The expectation of the bounded corrector in (3.4), divided by t, tends to zero, proving the mean formula. Ergodicity, or stationarity for a stationary release, gives


$$
t^{-1}\mathbb E M_t^2\longrightarrow
2\left\langle d+F^2/(r^2a)\right\rangle_R.
$$


The corrector difference is bounded. Moreover $\mathbb E M_t^2=O(t)$, so Cauchy–Schwarz bounds its covariance with the corrector by $O(\sqrt t)$. The variance of $Z_t-Z_0-Ut$ therefore differs from $\mathbb E M_t^2$ by $O(\sqrt t)+O(1)$. Division by 2t proves (3.2). This last estimate is necessary: bounded differences alone do not, without a variance-growth bound, justify equality of asymptotic variances. ∎

### Theorem 3.2. Exact coupling freedom and all asymptotic axial cumulants

For fixed R and S, set


$$
\Phi(r)=\int_0^r\frac{b(Ss/R)}{a(Ss/R)}ds,
\qquad \zeta=z-\Phi(r).
\tag{3.6}
$$


In coordinates $(r,\zeta)$, equation (2.3), its generator, and its conormal wall condition become those of the diagonal block $\operatorname{diag}(a,d)$, with the same u. Hence a and d determine the entire asymptotic axial cumulant-generating function. In particular, the coupling b is invisible to every asymptotic axial cumulant rate, at every radius and wall stress.

**Proof.** The coordinate Jacobian has determinant one and leaves the cylindrical volume weight r unchanged. The transformed diffusion block is


$$
\begin{pmatrix}1&0\\-\Phi'&1\end{pmatrix}
\begin{pmatrix}a&b\\b&c\end{pmatrix}
\begin{pmatrix}1&-\Phi'\\0&1\end{pmatrix}
=\begin{pmatrix}a&0\\0&d\end{pmatrix}.
\tag{3.7}
$$


The same conclusion follows by direct differentiation of (2.6): the mixed derivative vanishes, and the apparent additional longitudinal drift cancels because $a\Phi'=b$. The wall condition becomes $a f_r=0$. The advection term is still $u\partial_\zeta$.

Since $\Phi$ is bounded,


$$
e^{-2|k|\|\Phi\|_\infty}
\mathbb E e^{k(\zeta_t-\zeta_0)}
\le \mathbb E e^{k(Z_t-Z_0)}
\le e^{2|k|\|\Phi\|_\infty}
\mathbb E e^{k(\zeta_t-\zeta_0)}.
\tag{3.8}
$$


Thus whenever either logarithmic growth limit exists, both exist and agree. Here the existence of the limit and the assertion about all cumulants can be justified more strongly. Conditional on the radial path, the independent Brownian integral in the preceding construction gives the potential $v_k=ku+k^2d$. The bounded-potential Feynman–Kac identity gives the tilted semigroup with generator

$$
L_k=L_0+k u+k^2d,\qquad
L_0f=\frac1r(r a f')',
\tag{3.9}
$$

and a fixed Neumann domain. This identity can be checked without a boundary formalism: expand $\exp(\int_0^t v_k(r_s)ds)$ in its absolutely convergent power series and use the Markov property at the ordered time arguments. The resulting operator series is the Duhamel series for $e^{t(L_0+v_k)}$, bounded term by term by $(t\|v_k\|_\infty)^n/n!$. The classical origin of this functional representation is [13].

For real k, $L_k$ is self-adjoint in $L^2(\pi_R)$, has compact resolvent, and has a simple largest eigenvalue because its heat semigroup is positivity improving on the connected disk. The variational characterization is

$$
\lambda(k)=\sup_{f\ne0}
\frac{\langle(ku+k^2d)f^2\rangle_R-
      \langle a(f')^2\rangle_R}{\langle f^2\rangle_R},
\tag{3.10}
$$

where the supremum is over nonzero radial $H^1$ functions. The positive principal spectral projection gives the logarithmic moment growth rate. These are standard compact elliptic spectral facts [14].

The bounded endpoint transformation also admits an exact tilted identity. For a radial initial probability law $\mu$,

$$
\mathbb E_\mu e^{k(Z_t-Z_0)}
=\int e^{-k\Phi(r)}
       [e^{tL_k}e^{k\Phi}](r)\,\mu(dr).
\tag{3.11}
$$

Hence boundary factors affect the spectral amplitude, not its exponential rate. For point initial laws the identity and spectral asymptotics follow after any fixed positive-time smoothing.

For clarity, analyticity is used locally, not inferred from (3.8). A circle separating the simple eigenvalue 0 of $L_0$ from the rest of its spectrum remains in the resolvent set for small complex k: expand

$$
(\xi-L_k)^{-1}
=(\xi-L_0)^{-1}
[I-v_k(\xi-L_0)^{-1}]^{-1}
$$

in a norm-convergent Neumann series on that circle. The associated Riesz projection $P(k)$ is analytic and has rank one, so its eigenvalue $\lambda(k)$ is analytic [15]. The uniform spectral remainder can also be bounded directly. Let $P(0)$ be projection onto constants and let $\lambda_1>0$ be the gap of $-L_0$. If $P(k)f=0$, then

$$
\|P(0)f\|_2\le\|P(0)-P(k)\|\,\|f\|_2=O(|k|)\|f\|_2.
$$

The Poincaré inequality and bounded $v_k$ give, uniformly for small complex k,

$$
\operatorname{Re}\langle f,L_kf\rangle
\le-\{\lambda_1[1-O(|k|^2)]-\|v_k\|_\infty\}\|f\|_2^2
\le-\tfrac12\lambda_1\|f\|_2^2.
$$

The invariant subspace $\ker P(k)$ is preserved by the semigroup, so this energy estimate yields an exponentially decreasing operator norm there. Initial probability measures are handled by fixed positive-time smoothing before the estimate. Together with (3.11), this proves

$$
\mathbb E_\mu e^{k(Z_t-Z_0)}
=e^{t\lambda(k)}A_\mu(k)[1+O(e^{-\kappa t})]
$$

on a sufficiently small complex neighborhood of zero, with analytic nonvanishing $A_\mu$, $A_\mu(0)=1$, and $\kappa>0$. The remainder is locally uniform and analytic. Cauchy's formula then justifies differentiating the logarithm: every axial cumulant divided by t tends to the corresponding derivative of $\lambda$ at zero. No interchange of a merely pointwise limit and derivatives is needed. Every expression for that limiting eigenvalue depends only on a, d, and u. ∎

The theorem concerns rates proportional to t. It does not assert equality of finite-time concentration profiles, finite-time moments, or constant offsets in large-time moments.

For a concrete invisible family, in dimensionless units take


$$
a(\tau)=d(\tau)=1,\qquad
b_\beta(\tau)=\beta\tau,\qquad
c_\beta(\tau)=1+\beta^2\tau^2.
\tag{3.12}
$$


Every real $\beta$ gives a positive definite block with determinant one. All members have identical asymptotic axial cumulant rates. Their coordinate shifts are $\Phi(r)=\beta Sr^2/(2R)$; their finite-time spatial signals need not agree.

## 4. Arbitrary-rheology inversion

### 4.1. Separating geometry from the local material

The mean velocity satisfies


$$
U(R,S)=R V(S),\qquad
V(S)=\int_0^1\rho^2\gamma(S\rho)d\rho
=\frac1{S^3}\int_0^S t^2\gamma(t)dt.
\tag{4.1}
$$


It follows that


$$
\gamma(S)=3V(S)+S V'(S).
\tag{4.2}
$$


This is the classical capillary-flow inversion associated with the Rabinowitsch–Mooney framework [10,11]. We give its short derivation to fix normalizations: interchange the two integrals in the area average of (2.1), substitute $t=S\rho$, and differentiate $S^3V(S)$.

By (3.2), the effective diffusivity has the form


$$
K(R,S)=A(S)+R^4B(S),
\tag{4.3}
$$


where


$$
A(S)=\frac2{S^2}\int_0^S t d(t)dt
\tag{4.4}
$$


and B will be expressed in terms of V and h below. The fourth power is particular to a common-wall-stress comparison: the velocity is proportional to R and the transverse diffusion length is proportional to R.

For two radii $0\lt R_1\lt R_2$, put $\Delta=R_2^4-R_1^4$. From $K_i(S)=K(R_i,S)$,


$$
A=\frac{R_2^4K_1-R_1^4K_2}{\Delta},\qquad
B=\frac{K_2-K_1}{\Delta}.
\tag{4.5}
$$


Additional radii provide a consistency check of (4.3); they are not required for exact recovery of A and B.

### Lemma 4.1. The flow-coordinate identity

Define


$$
W(S)=\int_0^S V(s)ds,\qquad
v_S(\rho)=\int_\rho^1\gamma(S\xi)d\xi,\qquad
H_S(\rho)=\int_0^\rho \xi[v_S(\xi)-V(S)]d\xi.
\tag{4.6}
$$


For $t=S\rho$,


$$
H_S(t/S)=\frac{t^2}{S^3}[W(S)-W(t)],
\tag{4.7}
$$


and therefore


$$
B(S)=\frac2{S^6}\int_0^S
t^3[W(S)-W(t)]^2h(t)dt.
\tag{4.8}
$$


**Proof.** Let $J(t)=\int_0^t s^2\gamma(s)ds=t^3V(t)$. Interchanging the order in the integral defining H yields


$$
2S^3H_S(t/S)
=J(t)+t^2\int_t^S\gamma(s)ds-t^2S V(S).
$$


Using $\gamma(s)=3V(s)+sV'(s)$, integrate once to obtain


$$
\int_t^S\gamma(s)ds
=SV(S)-tV(t)+2\int_t^SV(s)ds.
$$


Substitution cancels the endpoint terms and proves (4.7). In physical coordinates, $F(R\rho)=R^3H_S(\rho)$. The second term of (3.2) consequently equals


$$
2R^4\int_0^1H_S(\rho)^2h(S\rho)\frac{d\rho}{\rho}.
$$


Insert (4.7) and change variables to t to obtain (4.8). ∎

The cancellation in (4.7) is the central general-rheology reduction. Its coordinate W is constructed from the measured mean flow, not from an assumed viscosity model.

### Theorem 4.2. Complete recovery of the observable diffusion block

Ideal mean and effective-diffusivity scans at two distinct radii, for $0\lt S\lt S_{\max}$, determine $\gamma,a,d$ uniquely. In addition to (4.2), the reconstruction formulas are


$$
d(S)=\frac1{2S}\frac{d}{dS}[S^2A(S)]
\tag{4.9}
$$


and


$$
h(S)=\frac1{4S^3}\frac{d}{dS}
\left\{\frac1{V(S)}\frac{d}{dS}
\left[\frac1{V(S)}\frac{d}{dS}(S^6B(S))\right]\right\},
\qquad a(S)=h(S)^{-1}.
\tag{4.10}
$$


Two admissible radial–axial tensor laws produce the same complete two-radius data if and only if they have the same a and d and the same shear law. Their remaining freedom is precisely


$$
b(\tau)\text{ arbitrary subject to admissibility},\qquad
c(\tau)=d(\tau)+\frac{b(\tau)^2}{a(\tau)}.
\tag{4.11}
$$


**Proof.** Formula (4.9) follows from (4.4). Since V>0 for S>0, W is strictly increasing. Write $z=W(S)$, denote its inverse by $S(z)$, and set


$$
q(S)=\frac{S^6B(S)}2,\quad
Q(z)=q(S(z)),\quad
\theta(z)=\frac{S(z)^3h(S(z))}{V(S(z))}.
\tag{4.12}
$$


Equation (4.8), under $y=W(t)$, becomes


$$
Q(z)=\int_0^z(z-y)^2\theta(y)dy,\qquad
Q'''(z)=2\theta(z).
\tag{4.13}
$$


All formulas are classical on positive interior intervals. The integrated form also remains valid at zero when the inverse-coordinate density $\theta$ is only locally integrable; indeed $\theta(y)dy=t^3h(t)dt$.

Thus $h(S)=V(S)Q'''(W(S))/(2S^3)$. Applying $d/dz=V(S)^{-1}d/dS$ and substituting q gives (4.10). This establishes uniqueness of a and d. Conversely, the forward formula (3.2) shows that fixed a and d give identical K, independently of b. Equation (4.11) is exactly the algebraic characterization of all positive definite blocks with those two invariants. Mean data fix the shear law through (4.2). ∎

This is a complete equivalence-class statement for the specified observables. It does not assert that one radius with all possible finite-time data, or even all its asymptotic cumulants, has the same ambiguity in a and d. The single-radius necessity result below concerns the stated mean and effective-diffusivity data.

### Corollary 4.3. Which ideal scans can be generated by the model?

Suppose smooth candidate data satisfy $U(R,S)=RV(S)$ and $K(R,S)=A(S)+R^4B(S)$, with V>0. Recover $\gamma,d,h$ by (4.2), (4.9), and (4.10). These data arise from an admissible model if and only if the following requirements hold:

1. The recovered shear law and diffusion invariants satisfy the positivity, regularity, and shared-material conditions in Section 2.
2. The flow trace satisfies $\lim_{S\downarrow0}S^3V(S)=0$.
3. With $P(S)=S^2A(S)/2$, one has $P(0)=0$.
4. With Q defined in (4.12), its initial traces obey $Q(0)=Q'(0)=Q''(0)=0$.

The traces are understood as one-sided limits. The criterion includes a requirement that the recovered coefficients extend to admissible coefficients at the axis; positivity of formal derivatives alone is insufficient.

**Proof.** Necessity follows from the integral formulas. In particular,


$$
Q''(W(S))=2\int_0^S t^3h(t)dt,
$$


so the zero traces hold for bounded h near zero. For sufficiency, first integrate $(S^3V)'=S^2\gamma$ using the flow trace to recover (4.1). Since $\gamma$ is continuous at zero, this also gives an integrable V there and a well-defined W with W(0)=0. Integrate $P'=Sd$ once with its zero trace to recover (4.4). Integrate $Q'''=2\theta$ three times using the three zero traces to recover (4.13), hence (4.8). Reconstruct the velocity from $\gamma$ and choose, for example, b=0 and c=d. The regularity assumption makes this an admissible physical model. Every other member of the fiber is given by (4.11). ∎

The initial traces matter: differential inverses would otherwise admit spurious homogeneous terms not generated by a tube experiment.

## 5. Necessity of two radii and finite-window information

### Theorem 5.1. One radius is insufficient even with an entire stress scan

For a fixed radius R, there are distinct smooth positive diffusion laws with identical $U(R,S)$ and $K(R,S)$ for every S>0. This remains true when b=0 and the shear law is known.

**Proof by an explicit family.** In dimensionless units, let $\gamma(\tau)=\tau$, so $V(S)=S/4$. For


$$
0\le\varepsilon\lt 384/R^4,\qquad
h_\varepsilon(\tau)=1+\varepsilon,\qquad
d_\varepsilon(\tau)
=1+\left(1-\frac{\varepsilon R^4}{384}\right)\tau^2,
\tag{5.1}
$$


set $a_\varepsilon=1/h_\varepsilon$, $b_\varepsilon=0$, and $c_\varepsilon=d_\varepsilon$. All coefficients are positive and axis regular. Direct evaluation gives


$$
A_\varepsilon(S)
=1+\frac{S^2}{2}\left(1-\frac{\varepsilon R^4}{384}\right),
\qquad
B_\varepsilon(S)=\frac{(1+\varepsilon)S^2}{768}.
\tag{5.2}
$$


The $\varepsilon$-dependent terms cancel in $A_\varepsilon+R^4B_\varepsilon$. The mean velocity is independent of the diffusion coefficients. Hence a single-radius scan cannot distinguish any members of the family. ∎

The ambiguity is in fact infinite dimensional near any strictly admissible background on an interior stress interval. To see this, choose a smooth compactly supported function $\mathcal Q$ of z=W(S), and define


$$
\delta B(S)=\frac{2\mathcal Q(W(S))}{S^6},\qquad
\delta h(S)=\frac{V(S)}{2S^3}\mathcal Q'''(W(S)),
\tag{5.3}
$$



$$
\delta d(S)=-\frac{R^4}{2S}\frac{d}{dS}[S^2\delta B(S)].
\tag{5.4}
$$


The perturbations are compactly supported away from zero. Equations (4.4) and (4.8) give $\delta A=-R^4\delta B$ and the stated $\delta B$, so the single-radius data are unchanged. Sufficiently small multiples preserve positivity. A compactly supported function whose third derivative vanishes is zero; thus this construction supplies an infinite-dimensional family, not only a redundant parameterization.

### Theorem 5.2. Reconstruction from a finite positive-stress window

Suppose two-radius scans and V are known only for $S_0\lt S\lt S_1$, with $S_0>0$. Then $\gamma(S),a(S),d(S)$ are still uniquely determined at every interior stress in that window by the same local formulas. Values below $S_0$ are not generally determined.

If V is independently calibrated on $[0,S_1]$, the entire residual information about the unscanned diffusion core is exactly one moment of d and three moments of h:


$$
M_d=\int_0^{S_0}t d(t)dt,\qquad
M_j=\int_0^{S_0}t^3W(t)^j h(t)dt,\quad j=0,1,2.
\tag{5.5}
$$


More precisely, for fixed calibrated V, two admissible models have identical two-radius data on the window if and only if their a and d agree in the scanned interior and the four quantities in (5.5) agree. The unrestricted b freedom remains.

**Proof.** The inverse expressions involve only local values and derivatives of the observed functions and V, giving interior uniqueness. To describe the remaining information, put $z_0=W(S_0)$. For $z>z_0$,


$$
Q(z)=z^2M_0-2zM_1+M_2
+\int_{z_0}^z(z-y)^2\theta(y)dy.
\tag{5.6}
$$


The unobserved core therefore contributes exactly a quadratic polynomial in the flow coordinate. The corresponding expression for P has the unknown constant $M_d$. From the right-hand traces of Q,


$$
M_0=Q''(z_0)/2,\qquad
M_1=z_0M_0-Q'(z_0)/2,
$$



$$
M_2=Q(z_0)-z_0^2M_0+2z_0M_1,\qquad
M_d=P(S_0).
\tag{5.7}
$$


Equations (5.6) and (5.7) prove both necessity and sufficiency. Smooth perturbations below $S_0$ with these four moments zero give infinitely many different core profiles, and sufficiently small perturbations preserve positivity. If V is not known below $S_0$, interior recovery still holds, but the interpretation of the low-stress quantities as moments of h against a separately known W is not available. ∎

### Corollary 5.3. Finitely many stress settings do not identify unrestricted functions

No finite set of stress settings, even measured at two or more radii without noise, identifies unrestricted smooth a and d.

**Proof.** Choose a stress interval containing none of the finitely many measurement settings. A compactly supported perturbation $\mathcal Q$ in its W-image, with $\delta h$ and $\delta B$ as in (5.3), changes B only in that interval. It leaves all sampled values unchanged. Independently, choose a compactly supported P-perturbation $\mathcal P(S)$ there and set $\delta d=\mathcal P'(S)/S$; then $\delta A=2\mathcal P(S)/S^2$ also vanishes at every sample. Small perturbations preserve admissibility. ∎

This is a nonparametric statement. It does not preclude recovery under a specified finite-dimensional material law, and it does not claim that a finite collection of scalar measurements has no useful quantitative information.

## 6. Sharp deterministic resolution on a positive-stress window

### 6.1. Parameter class and noise model

Fix a compact positive-stress interval $I_S=[S_0,S_1]$, with $S_0>0$, and a strictly interior target interval $J_S$. In this section V is calibrated exactly, is sufficiently smooth, and satisfies $0\lt v_-\le V\le v_+$ on the measurement window. These are conditional inverse-problem guarantees; they are not joint optimal rates when flow, stress, and diffusivity data are all noisy.

Let $I_z=W(I_S)$, $J_z=W(J_S)$, and retain $\theta=S^3h/V$ as a function of z. The two differentiated quantities are


$$
Q'''=2\theta\quad\hbox{on }I_z,
\qquad
P'=\omega\quad\hbox{on }I_S,\qquad \omega(S)=S d(S).
\tag{6.1}
$$


The unknown low-stress core may contribute a quadratic polynomial to Q and a constant to P. We do not require those nuisance terms to be known.

For a positive integer s, use the norm

$$
\|f\|_{C^s(I)}=\max_{0\le j\le s}\|f^{(j)}\|_{L^\infty(I)}.
\tag{6.2}
$$

Consider C^s perturbations, of norm at most M, of a fixed smooth background that is strictly positive on I. Only perturbations preserving positivity are admissible. In the lower bound we use smooth perturbations supported inside J, so that all physical coefficients outside the scanned interior, including their axis behavior, remain unchanged. Smoothness of the calibrated coordinate and multiplication by positive bounded factors make these classes locally equivalent to corresponding finite-smoothness classes for h and d.

The transformed data are observed as $Y+e$, with $\|e\|_\infty\le\delta$. Here $Y=Q$ for the transverse channel and $Y=P$ for the direct channel. No probabilistic error distribution is assumed. Risk is worst-case uniform reconstruction error on J, with the infimum taken over all estimators based on the noisy function on I. Continuous noisy scans are the ideal data model; finite sampling introduces an additional approximation problem not removed by this theorem.

### Theorem 6.1. One and three derivative losses are sharp

For either channel in (6.1), put r=1 or r=3 respectively. For fixed positive background, fixed interior intervals, and sufficiently small noise, the minimax uniform recovery error is bounded above and below by positive constant multiples of


$$
M^{r/(s+r)}\delta^{s/(s+r)}.
\tag{6.3}
$$


The constants may depend on s, the intervals, the calibrated coordinate, and fixed admissibility bounds, but not on $\delta$. In particular, the transverse invariant has exponent $s/(s+3)$, whereas d has exponent $s/(s+1)$. The same exponents hold for h and, under a fixed positive lower bound on h, for a=1/h.

**Proof of the upper bound.** We prove the standard differentiation estimate here to make the noise model explicit. Both cases have the form $Y^{(r)}=c_r f$, with $c_1=1$ and $c_3=2$. Choose a smooth compactly supported kernel K in (-1,1) with integral one and moments zero through order s-1. Such kernels exist: take a positive smooth bump and multiply it by a polynomial of degree at most s-1; solving the moment system is possible because its Gram matrix is positive definite.

Let $f_0$ be the fixed known background, and let $Y_0$ be its true physical data, including the actual low-stress core and the corresponding integration constants. Then $Y_0^{(r)}=c_rf_0$. Any other known antiderivative would give the same upper estimator because its polynomial difference is annihilated; the lower-bound construction below uses this physical $Y_0$. For a bandwidth $\eta$ smaller than the distance from J to the boundary of I, set $K_\eta(x)=\eta^{-1}K(x/\eta)$ and define


$$
\widehat f_\eta(x)=f_0(x)+c_r^{-1}
\int_I K_\eta^{(r)}(x-y)[Y(y)+e(y)-Y_0(y)]dy,\qquad x\in J.
\tag{6.4}
$$


Integration by parts is legitimate on the kernel support and gives the noiseless estimator $f_0+K_\eta*(f-f_0)$. Taylor's formula through order s-1, its integral remainder, and the moment conditions imply

$$
\|K_\eta*(f-f_0)-(f-f_0)\|_{\infty,J}\le C_s M\eta^s.
$$

The noise contribution is at most

$$
|c_r|^{-1}\|K^{(r)}\|_1\delta\eta^{-r}.
$$

Consequently,

$$
\|\widehat f_\eta-f\|_{\infty,J}
\le C(M\eta^s+\delta\eta^{-r}).
\tag{6.5}
$$

Take $\eta=(\delta/M)^{1/(s+r)}$, multiplied by a fixed permissible constant if needed. For sufficiently small $\delta$, its support stays inside I, and (6.3) follows. Differentiating a compactly supported kernel annihilates the unknown polynomial of degree r-1 exactly, so the unscanned-core nuisance terms create no additional bias. Multiplication by V/S^3 or 1/S transfers the estimate to h or d.

**Proof of the lower bound.** Choose an interior point $x_*\in J$ and a nonzero smooth bump $\psi$ supported in (-1,1), with $\psi^{(r)}\not\equiv0$. For small $\eta$, let

$$
v_\eta(x)=\alpha M\eta^s
\psi^{(r)}((x-x_*)/\eta),
$$


$$
E_\eta(x)=c_r\alpha M\eta^{s+r}
\psi((x-x_*)/\eta).
\tag{6.6}
$$

Then $E_\eta^{(r)}=c_r v_\eta$. A fixed sufficiently small $\alpha>0$ ensures $\|v_\eta\|_{C^s}\le M$ for all $\eta\le1$. Because $s\ge1$, its amplitude tends to zero, so adding or subtracting it from the positive background preserves positivity for small $\eta$.

Let $f_\pm=f_0\pm v_\eta$, implemented as perturbations of the fixed physical background. Their true data are $Y_\pm=Y_0\pm E_\eta$. For the transverse channel the compact support and vanishing endpoint derivatives of $E_\eta$ ensure that it is exactly the Volterra response of $v_\eta$, not merely a solution with an unmatched integration constant. It leaves the low-stress moments unchanged. The analogous statement holds for the first-order channel.

Choose $\eta$ so that $\|E_\eta\|_\infty\le\delta$, with $\eta$ a fixed multiple of $(\delta/M)^{1/(s+r)}$. The single observed function $Y_0$ is then compatible with either material under allowed noise. Any estimator makes an error at least $\|v_\eta\|_\infty$ for one of them. Since

$$
\|v_\eta\|_\infty
=\alpha M\eta^s\|\psi^{(r)}\|_\infty,
$$

this is the lower bound in (6.3). The perturbations map to admissible h or d by positive smooth local factors, with unchanged coefficients near the axis. Thus the obstruction occurs within the physical model, not only in an enlarged abstract function space. Finally, inversion h↦1/h is locally bi-Lipschitz under fixed positive upper and lower bounds, so a has the same order. ∎

The lower bound shows that a change of reconstruction algorithm cannot eliminate the third derivative loss. Conversely, three formal derivatives do not imply that reconstruction is unusable: under a specified smoothness bound, regularization achieves the sharp conditional rate. The estimates are interior results. They do not claim uniform conditioning at S=0, where V may vanish and the coefficients in (4.10) are singular.

### 6.2. Noise amplification before differentiation

Suppose the raw effective-diffusivity scans satisfy

$$
\|\widetilde K_i-K_i\|_{\infty,I_S}\le\epsilon,\qquad i=1,2.
$$

The exact algebra (4.5) gives

$$
\|\widetilde A-A\|_\infty
\le\frac{R_1^4+R_2^4}{\Delta}\epsilon,\qquad
\|\widetilde B-B\|_\infty
\le\frac{2}{\Delta}\epsilon.
\tag{6.7}
$$

Both componentwise constants are sharp for unrestricted bounded errors: choose errors of opposite signs at a point, or opposite constant errors over the window.

The transformed noise bounds usable in Theorem 6.1 are therefore

$$
\delta_P\le
\frac{S_1^2(R_1^4+R_2^4)}{2\Delta}\epsilon,
\qquad
\delta_Q\le\frac{S_1^6}{\Delta}\epsilon.
\tag{6.8}
$$

The change to z preserves the supremum norm. Insert $\delta_P$ or $\delta_Q$ into (6.3), together with the appropriate calibrated-coordinate factors.

These explicit constants describe a separate source of poor conditioning: two nearly equal radii make the algebraic separation ill-conditioned even before the differential inverse is applied. This is an exact deterministic statement about the stated measurement model, not a universal recommendation to make one tube arbitrarily large or small. Changing radius can introduce wall effects, finite-particle corrections, or hydrodynamic regimes outside the assumptions. Errors in V, R, or S require a separate analysis; (6.7) and (6.8) do not cover them.

## 7. Recovering the coupling from one spatial centroid profile

### 7.1. A physical conditional moment and its boundary flux

The centered conditional position used here belongs to the established Brenner-field description of generalized Taylor dispersion; see [16, equation (4.7) and the following cell equations]. The calculation below specializes that moment framework to the present Fick tensor and conormal flux. Its role is to justify the observable used in the inverse results.

Fix one tube $(R_*,S_*)$, and use stars on u, F, and U when needed. Release solute at $z=0$ with a uniform cross-sectional distribution. Normalize p as a probability density with respect to $\pi_{R_*}(dr)\,dz$; it still satisfies (2.3). Its zeroth axial moment is

$$
m_0(r,t)=\int_{\mathbb R}p(r,z,t)\,dz=1.
$$

For $t>0$, the conditional axial centroid is therefore

$$
m(r,t)=\mathbb E[Z_t\mid r_t=r]
      =\int_{\mathbb R}z\,p(r,z,t)\,dz.
\tag{7.1}
$$

Values at the axis and wall refer to the continuous version. The point release can equivalently be obtained as a limit of smooth axial releases with zero mean and finite second moment.

Write $a_*(r)=a(S_*r/R_*)$, $b_*(r)=b(S_*r/R_*)$, and

$$
L_0f=r^{-1}(r a_* f')'.
$$

This notation denotes the self-adjoint Neumann generator when a domain is needed, and its differential expression when applied to a smooth function with specified inhomogeneous flux.

### Theorem 7.1. Conditional-centroid limit

The first moment satisfies the actual moment problem

$$
\partial_t m=L_0m+u_*-\frac{(r b_*)'}r,\qquad
a_*m'(R_*,t)=b_*(R_*),\qquad m(\cdot,0)=0.
\tag{7.2}
$$

The initial condition is understood in $L^2(\pi_{R_*})$, and axis regularity is imposed. Its cross-sectional mean is exactly $U_*t$.

There is a unique smooth function g with zero area mean and

$$
L_0g=U_*-u_*+\frac{(r b_*)'}r,\qquad
a_*g'=b_*-\frac{F_*}r,\qquad \langle g\rangle_{R_*}=0.
\tag{7.3}
$$

Let $T_t=e^{tL_0}$ be the homogeneous Neumann semigroup. Then

$$
m(\cdot,t)-U_*t=g-T_tg.
\tag{7.4}
$$

If $\lambda_1>0$ is the first nonzero radial Neumann eigenvalue of $-L_0$, then

$$
\|m(\cdot,t)-U_*t-g\|_2
\le e^{-\lambda_1t}\|g\|_2.
\tag{7.5}
$$

For the smooth coefficients assumed here, every integer $j\ge0$ and every fixed $t_0>0$ also satisfy

$$
\|m(\cdot,t)-U_*t-g\|_{C^j([0,R_*])}
\le C_{j,t_0}e^{-\lambda_1(t-t_0)}\|g\|_2,
\qquad t\ge t_0.
\tag{7.6}
$$

The constants are for the fixed physical coefficients; this is not a uniform finite-observation-time error bound over arbitrary coefficient classes.

**Proof.** Integrating (2.3) over z gives the homogeneous radial equation for $m_0$. The initial uniform marginal, uniqueness, and reflection imply $m_0=1$. Multiplication by z and integration over z give $\int z\,p_z\,dz=-m_0=-1$. The first radial flux therefore becomes $a_*m'-b_*$, while the other mixed term contributes $-b_*m_0'=0$. The advective term contributes $u_*$. This proves the differential equation and the wall flux in (7.2). Smooth axial approximation, or the finite moments of the process constructed in Section 2, justifies the integrations for the point release.

Integrating (7.2) against $\pi_{R_*}$, the two boundary contributions are $2b_*(R_*)/R_*$ and its negative. Thus $\partial_t\langle m\rangle_{R_*}=\langle u_*\rangle_{R_*}=U_*$. Equation (7.3) follows by integrating its differential equation from the axis:

$$
r a_*g'=r b_*-F_*(r).
$$

The right side is regular at zero, and $F_*(R_*)=0$ supplies the wall condition. Integration and the zero-mean normalization give existence and uniqueness.

Now $w=m-U_*t-g$ satisfies the homogeneous Neumann heat equation, has zero mean, and has initial value $-g$ in $L^2$. Hence $w=-T_tg$. In general $g'(R_*)=b_*(R_*)/a_*(R_*)\ne0$: g need not belong to the classical Neumann operator domain. Formula (7.4) uses the bounded semigroup on its $L^2$ initial value, so the incompatibility between the initial derivative of m and its positive-time boundary flux causes no problem.

For completeness, the spectral gap follows from

$$
-\langle f,L_0f\rangle_{R_*}
=\langle a_*(f')^2\rangle_{R_*}
$$

and the Neumann Poincaré inequality on the disk, restricted to mean-zero radial functions. In particular, uniform positivity of a makes $\lambda_1>0$. Applying this inequality to $T_tg$, or expanding in the orthonormal Neumann eigenbasis, proves (7.5). Positive-time elliptic heat smoothing gives a bounded map $T_{t_0}:L^2\to C^j$: repeated elliptic regularity for powers of the smooth Neumann operator, followed by Sobolev embedding on the disk, proves this statement. Factor $T_t=T_{t_0}T_{t-t_0}$ and apply (7.5) to obtain (7.6). This is the standard compact-domain heat-semigroup argument [14], and explicitly places smoothing after positive time. ∎

The limit g is a spatially conditioned observable. It contains information in the bounded part of axial displacement that disappears from every cumulant rate proportional to time.

### 7.2. Forward and backward correctors

The two correctors have different signs and different boundary roles. With a long-wave density expansion $p=C(z,t)+\chi(r)\partial_zC(z,t)+\cdots$ and $\partial_t C=-U\partial_zC+\cdots$, the coefficient of $\partial_zC$ in the forward PDE is

$$
L_0\chi=u-U-\frac{(rb)'}r,\qquad
a\chi'(R)+b(R)=0.
$$

Consequently, choosing zero mean,

$$
a\chi'=F/r-b,\qquad \chi=-g.
\tag{7.7}
$$

This formal density expansion only explains the terminology; Theorem 7.1 derives g independently from an exact moment equation. The backward martingale corrector in (3.3), by contrast, obeys

$$
a\psi'=-F/r-b.
\tag{7.8}
$$

The function $z+\psi$ is a conormal backward test function. Neither replacing g by $\psi$ nor changing the sign of the b term in (7.3) preserves the physical moment problem.

### Theorem 7.2. One highest-stress centroid profile completes the block

Assume ideal two-radius mean and diffusivity scans cover $0\lt S\le S_*$, with the endpoint understood by continuous extension if necessary. In addition, measure the limiting profile g from Theorem 7.1 at the single pair $(R_*,S_*)$. Then the entire radial–axial block is recovered for $0\lt \tau\le S_*$:

$$
r_\tau=\frac{R_*\tau}{S_*},\qquad
b(\tau)=a(\tau)g'(r_\tau)+\frac{F_*(r_\tau)}{r_\tau},
\qquad
c(\tau)=d(\tau)+\frac{b(\tau)^2}{a(\tau)}.
\tag{7.9}
$$

Values at zero follow from the admissible continuous extensions. The required shear law, a, and d come from Theorem 4.2, and $F_*$ is computed from that shear law and the known geometry.

**Proof.** The mapping $\tau\mapsto r_\tau$ covers the stress range of interest. Substituting the reconstructed a in (7.3) gives b pointwise, and the definition of d gives c. Conversely, these coefficients reproduce the measured centroid derivative; its zero mean fixes the integration constant. Thus no coupling freedom remains within this block. At fixed a and d, changing b changes g by

$$
\delta g(r)=\int_0^r\frac{\delta b(S_*s/R_*)}{a(S_*s/R_*)}\,ds
-\left\langle\int_0^{\,\cdot}
\frac{\delta b(S_*s/R_*)}{a(S_*s/R_*)}\,ds\right\rangle_{R_*}.
\tag{7.10}
$$

A zero profile difference forces $\delta b=0$, which verifies injectivity directly. ∎

The additional measurement is one entire spatial function, not one scalar. This sufficiency result does not claim minimality among all possible experimental observables. For a positive-stress subwindow, the same formula recovers b and c on its corresponding radial interval when a, d, and $F_*$ are calibrated there. Computing $F_*$ requires the velocity profile at the chosen highest stress; a mean-flow curve known only on an unrelated restricted window is not silently treated as that calibration. A complete g profile does not upgrade a finite positive-stress K window to identification of a and d in its unscanned core: the core perturbations in Theorem 5.2 can retain their moments while b is adjusted to keep $g'$ fixed. Full-range completion in this theorem therefore requires full-range identification or independent knowledge of a and d.

### 7.3. Joint noise with a physical parameter class

We next make the information cost of this extra profile precise. Fix exact $\gamma$, V, and W on $[0,S_*]$, exact radii $0\lt R_1\lt R_2$ and $R_*>0$, and exact stress calibration. Fix a closed interval $I=[S_0,S_1]\subset(0,S_*)$ and a nondegenerate closed target interval $J\subset\operatorname{int}I$. Put

$$
I_z=W(I),\qquad I_r=(R_*/S_*)I.
$$

Select a known, globally smooth, admissible background block $D_0$ on $[0,S_*]$, with positive upper and lower bounds on $a_0,d_0$. Its actual centroid is $g_0$. Let

$$
\theta_0(z)=\frac{S(z)^3h_0(S(z))}{V(S(z))},\qquad
\omega_0(\tau)=\tau d_0(\tau),\qquad
\ell_0(r)=g_0'(r).
$$


For a fixed integer $s\ge1$ and fixed $M>0$, define $\mathcal C_s(M)$ using three independent smooth perturbations compactly supported in the interiors of $I_z,I,I_r$, respectively:

$$
\theta=\theta_0+v,\quad \omega=\omega_0+w,\quad
\ell=\ell_0+j,\qquad
\max(\|v\|_{C^s},\|w\|_{C^s},\|j\|_{C^s})\le M.
\tag{7.11}
$$

Here $M$ is small enough that $\theta,\omega$ retain common positive bounds. The corresponding material is defined on I by

$$
h(\tau)=\frac{V(\tau)}{\tau^3}\theta(W(\tau)),\qquad
a=h^{-1},\qquad d(\tau)=\frac{\omega(\tau)}{\tau},
$$


$$
b(\tau)=a(\tau)\ell(r_\tau)+\frac{F_*(r_\tau)}{r_\tau},
\qquad c=d+b^2/a,
\tag{7.12}
$$

and equals the background outside I. The functions $\theta,\omega,\ell$ likewise equal their backgrounds outside their respective perturbation supports.

This is an explicit class of physical blocks, not a product relaxation of the experiment. Compact support preserves the axis, wall, and matching regularity. Positive a and d give positive definiteness; their common bounds and the bounded $\ell,F_*/r$ give common ellipticity and coefficient bounds for D. Theorem 7.1 implies that the actual centroid of (7.12) is exactly the zero-mean antiderivative of $\ell$. Thus its three coordinates can vary independently within this local class. The design parameters R* and S* are fixed in this construction; each resulting law is a function of stress alone and is then held fixed across all measurement tubes. The norm in (7.11) is taken in each indicated variable; all coordinate factors and interval lengths are fixed in the result below.

Observe the two raw continuous scans and the complete centroid profile with deterministic errors:

$$
\widetilde K_i(S)=K(R_i,S)+e_i(S),\quad
\|e_i\|_{\infty,I}\le\epsilon\quad(i=1,2),
$$


$$
\widetilde g(r)=g(r)+e_g(r),\qquad
\|e_g\|_{\infty,[0,R_*]}\le\eta.
\tag{7.13}
$$

No errors are assigned to V, geometry, or stress in this theorem. Define $\mathcal R_s(\epsilon,\eta)$ as the infimum over all estimators from (7.13) of the worst-case error

$$
\|\widehat D-D\|_{\infty,J}
=\sup_{\tau\in J}\max\{
|\widehat a-a|,|\widehat b-b|,|\widehat c-c|\},
\tag{7.14}
$$

where the supremum is over $\mathcal C_s(M)$ and all allowed errors.

### Theorem 7.3. Sharp joint resolution for the completed block

For the fixed calibrations, background, M, and intervals above, there are constants $0\lt c\lt C\lt \infty$ such that, for sufficiently small $\epsilon,\eta$,

$$
c\max\{\epsilon^{s/(s+3)},\,\eta^{s/(s+1)}\}
\le\mathcal R_s(\epsilon,\eta)
\le C\max\{\epsilon^{s/(s+3)},\,\eta^{s/(s+1)}\}.
\tag{7.15}
$$

Either noise level may be zero. The constants depend on the fixed radii, including their separation. The theorem gives sharp exponents for raw K and g noise; it does not assert a sharp minimax constant uniform as $R_2\to R_1$.

**Proof of the upper bound.** Apply the exact two-radius separation to $\widetilde K_i$. Its noise bounds are precisely (6.7) and (6.8), with $\Delta=R_2^4-R_1^4$. The background-subtracted estimators from Theorem 6.1 give

$$
\|\widehat h-h\|_{\infty,J}\le C\epsilon^{s/(s+3)},
\qquad
\|\widehat d-d\|_{\infty,J}\le C\epsilon^{s/(s+1)}.
$$

Apply its first-derivative kernel estimate to $\widetilde g-g_0$, now in the radial coordinate, and add $\ell_0$. Since $g'-g_0'=j$, this yields

$$
\|\widehat\ell-\ell\|_{\infty,(R_*/S_*)J}
\le C\eta^{s/(s+1)}.
$$

Kernel supports stay inside the fixed measurement windows at sufficiently small bandwidths. Clip the estimates of h and d to fixed positive intervals containing their true common ranges, and clip $\ell$ to a fixed bounded interval if needed. Projection onto an interval containing the true value does not increase scalar absolute error. Invert $\widehat h$ and use (7.12), with exact $F_*$, to form $\widehat a,\widehat b,\widehat c$. Reciprocal, multiplication, and $b^2/a$ are Lipschitz on the resulting fixed bounded set with positive a. For $0\le\epsilon\le1$, the d error is no larger in order than the h error. Summing the two remaining orders is at most twice their maximum, proving the upper bound. At a zero noise level, the corresponding derivative can be recovered exactly from its noiseless smooth curve.

**First lower bound: dispersion noise.** Choose $z_*\in\operatorname{int}W(J)$ and a smooth nonzero bump $\psi$ supported in (-1,1) with $\psi'''\not\equiv0$. For a small bandwidth $\rho$, set

$$
E_\rho(z)=\alpha M\rho^{s+3}
\psi((z-z_*)/\rho),\qquad
\theta_\pm=\theta_0\pm\tfrac12E_\rho''',
\tag{7.16}
$$

and keep $\omega=\omega_0$, $\ell=\ell_0$. A fixed sufficiently small $\alpha$ ensures the $C^s$ bound; for small $\rho$, both materials lie in $\mathcal C_s(M)$. They are actual blocks (7.12), with $b_\pm=a_\pm\ell_0+F_*/r$. Their complete centroid profiles are identical to $g_0$, since their derivatives and zero means coincide.

Let $Q_0,K_{i,0}$ denote the true data of $D_0$, including its actual low-stress core. Compact support makes $E_\rho$ and its first two derivatives vanish before its support. Thus the full Volterra integral gives $Q_\pm=Q_0\pm E_\rho$, with all integration traces matched. Consequently their raw data obey

$$
K_{i,\pm}(S)-K_{i,0}(S)
=\pm\frac{2R_i^4}{S^6}E_\rho(W(S)).
\tag{7.17}
$$

Choose $\rho$ as a fixed positive constant times $(\epsilon/M)^{1/(s+3)}$, small enough that each right side has supremum at most $\epsilon$ on I. The single observed tuple $(K_{1,0},K_{2,0},g_0)$ is then compatible with either physical material under the noise bounds. The factor $V/\tau^3$ is bounded away from zero on J, and reciprocal inversion is locally bi-Lipschitz under the common h bounds. Hence

$$
\|a_+-a_-\|_{\infty,J}\ge cM\rho^s.
$$

Any estimator incurs at least half this separation for one material, giving $c\epsilon^{s/(s+3)}$ with M fixed. Measuring g exactly does not remove this obstruction.

**Second lower bound: centroid noise.** Fix a and d at their backgrounds. Choose $r_*\in\operatorname{int}((R_*/S_*)J)$ and a smooth bump with $\psi'\not\equiv0$. Set

$$
G_\rho(r)=\alpha M\rho^{s+1}
\psi((r-r_*)/\rho),\qquad
\ell_\pm=\ell_0\pm G_\rho'.
\tag{7.18}
$$

Construct b and c using (7.12). All raw K scans are now exactly unchanged, because a and d are unchanged. The true profiles are

$$
g_\pm=g_0\pm(G_\rho-\langle G_\rho\rangle_{R_*}).
\tag{7.19}
$$

The constant tail caused by zero-mean normalization is permitted; the material perturbation still has compact support because its derivative is $G_\rho'$. Since
\(\|G_\rho-\langle G_\rho\rangle_{R_*}\|_\infty
\le2\|G_\rho\|_\infty\),
take $\rho$ a sufficiently small fixed multiple of $(\eta/M)^{1/(s+1)}$. The same background observation tuple is compatible with both materials, whereas

$$
\|b_+-b_-\|_{\infty,J}
=2\|a_0(\tau)G_\rho'(r_\tau)\|_{\infty,J}
\ge cM\rho^s.
$$

This gives $c\eta^{s/(s+1)}$, even with exact dispersion data. Taking the smaller of the two positive lower-bound constants proves the maximum in (7.15). Both indistinguishability constructions remain inside the stated physical class; no free choice of unphysical transformed data is used. ∎

The result separates two limitations of the completed experiment. The spatial profile resolves the exact tensor coupling freedom, but it cannot improve the third-order resolution limit for a when the coupling is independently unknown. Conversely, perfectly measured diffusion invariants do not remove the derivative noise cost of reconstructing b from a centroid. The theorem concerns the limiting profile in (7.4); extracting it from a finite observation time requires control of the decay term, separately from the noise model (7.13).

## 8. Exact calibration beyond a single power law

A non-power-law example checks the general-rheology factorization without any issue of fractional-power axis regularity. In dimensionless units take

$$
\gamma(\tau)=\tau+\tau^3/3,\qquad
h(\tau)=1+\tau^2/5,\qquad d(\tau)=1+\tau^2/10.
\tag{8.1}
$$

Then

$$
V(S)=S/4+S^3/18,\qquad W(S)=S^2/8+S^4/72,
$$


$$
A(S)=1+S^2/20,
\tag{8.2}
$$

and polynomial integration of (4.8) gives

$$
B(S)=\frac{S^2}{768}
+\frac{11S^4}{21600}
+\frac{13S^6}{194400}
+\frac{S^8}{340200}.
\tag{8.3}
$$


For any real $\beta$, choose

$$
a(\tau)=\frac1{1+\tau^2/5},\qquad
b_\beta(\tau)=\beta\tau,\qquad
c_\beta(\tau)=1+\tau^2/10+\beta^2\tau^2(1+\tau^2/5).
\tag{8.4}
$$

This is a positive definite, axis-regular family with the same h and d. Substitution of (8.2) and (8.3) into the general inverse recovers (8.1) exactly, and all members give $K(R,S)=A(S)+R^4B(S)$.

The companion verification independently expands these polynomial identities in exact rational arithmetic and compares the original corrector-energy integral with the reduced formulas for multiple R, S, and $\beta$. These checks are useful for factors, signs, and geometry normalization. They are finite checks and do not replace the arguments for arbitrary constitutive functions, observation classes, or noise.

The centroid distinguishes members of the same family even though their dispersion scans coincide. With $\rho=r/R_*$, (7.10) gives the explicit difference

$$
g_\beta(R_*\rho)-g_0(R_*\rho)
=\beta R_*S_*
\left[\frac{\rho^2-1/2}{2}
+\frac{S_*^2}{20}(\rho^4-1/3)\right].
\tag{8.5}
$$

Both terms have zero area mean. Its radial derivative is
$\beta S_*\rho(1+S_*^2\rho^2/5)=b_\beta/a$, as required. The complete g, including its common flow contribution, is obtained by integrating $h(b-F_*/r)$ and subtracting its area mean. Exact rational checks also verify that moment equation, wall flux, and reconstruction for representative radii, stresses, and couplings.

The Newtonian normalization is recovered by $\gamma(\tau)=\tau$, $h=d=1$: $U=RS/4$ and $K=1+R^4S^2/768$. Equivalently, $K=1+R^2U^2/48$, the classical cylindrical coefficient in these dimensionless units.

## 9. Interpretation and scope

For continuous ideal stress scans, two distinct radii identify the stress–shear law and two local diffusion invariants. One radius does not identify those two independent functions, even with an entire noiseless stress curve. Further radii test the assumed shared-material scaling but cannot uncover the missing radial–axial coupling. That information also remains absent from all asymptotic axial cumulant rates, because it is an exact bounded coordinate shift.

One spatially resolved conditional-centroid profile supplies the missing information. Its measurement at the highest stress samples the full local stress range within one cross-section. The exact moment equation identifies the coupling through one radial derivative, and the Schur complement then gives the axial entry. This result uses a uniform transverse pulse release and a long-time, mean-subtracted conditional profile. It is a different observable from the rate of mean axial displacement or variance.

A finite positive-stress window recovers coefficients within its interior but retains only finitely many combinations of the unscanned diffusion core when rheology is calibrated. Finitely many stress settings leave infinite-dimensional ambiguity without additional restrictions. Under a declared smoothness bound and exact flow and geometry, the one-derivative and three-derivative channels have different sharp noise-resolution exponents. The completed experiment inherits both: centroid data remove the exact coupling freedom, while independent changes of that coupling can keep the centroid fixed during hard-to-detect changes in radial diffusion. These are deterministic information bounds for continuous bounded-error observations, not experimental confidence intervals or guarantees for noisy flow calibration.

The physical restrictions remain substantial. The material coefficients depend only on local stress and are shared across radii. The tube is straight, flow is steady and fully developed, the wall is reflecting for solute and no slip for fluid, and no adsorption, transverse migration, or radius-dependent confinement correction is included. The closure is conservative Fick diffusion with uniform cross-sectional equilibrium. A different stochastic closure or an orientational model with a nonuniform invariant measure can change the identified quantities and inverse structure. Non-axisymmetric measurements can contain additional information not considered here.

The work does not establish a microscopic Stokes–Einstein law in shear, validate this closure for a particular suspension, or reconstruct the full three-dimensional diffusion tensor. A single centroid function is sufficient for the missing block entries, but its optimality among other possible measurement types is not proved. Finite-time extraction, finite spatial or stress sampling, and joint noise in rheology or geometry require additional analysis.

The novelty assessment is bounded by the sources examined. Generalized forward Taylor formulas, diffusion measurement using shear dispersion, capillary rheological inversion, conditional moments and Brenner fields, reflected-diffusion theory, and analytic spectral perturbation all predate this work. The candidate increment is the combined nonparametric measurement classification, arbitrary-rheology flow-coordinate inverse, exact tensor freedom, finite-window resolution, and its completion by an additional physical moment with matching joint noise bounds. No global priority claim, journal acceptance, external peer review, or completed formal proof verification is asserted.

## References

[1] G. I. Taylor, “Dispersion of soluble matter in solvent flowing slowly through a tube,” Proceedings of the Royal Society of London A 219 (1953), 186–203. DOI: [10.1098/rspa.1953.0139](https://doi.org/10.1098/rspa.1953.0139).

[2] R. Aris, “On the dispersion of a solute in a fluid flowing through a tube,” Proceedings of the Royal Society of London A 235 (1956), 67–77. DOI: [10.1098/rspa.1956.0065](https://doi.org/10.1098/rspa.1956.0065).

[3] A. Alexandre, T. Guérin, and D. S. Dean, “Generalized Taylor dispersion for translationally invariant microfluidic systems,” Physics of Fluids 33 (2021), 082004. DOI: [10.1063/5.0057584](https://doi.org/10.1063/5.0057584). [Author manuscript, arXiv:2105.06212v2](https://arxiv.org/html/2105.06212v2). In particular, Section III.2 gives the cylindrical forward formula.

[4] H. Brenner and L. J. Gaydos, “The constrained Brownian movement of spherical particles in cylindrical pores of comparable radius: Models of the diffusive and convective transport of solute molecules in membranes and porous media,” Journal of Colloid and Interface Science 58(2) (1977), 312–356. DOI: [10.1016/0021-9797(77)90147-3](https://doi.org/10.1016/0021-9797(77)90147-3). Publisher metadata establish the 1977 publication year; the historical attribution and forward formula were checked in the accessible author text of [3].

[5] S. I. Madanshetty, A. Nadim, and H. A. Stone, “Experimental measurement of shear-induced diffusion in suspensions using long time data,” Physics of Fluids 8 (1996), 2011–2018. [Author-hosted article](https://www.princeton.edu/~stonelab/Publications/pdfs/From%20Howard/PhysicsFluids/MadanshettyNadimStone96.pdf).

[6] E. Boyko and H. A. Stone, “Taylor–Aris dispersion in shear-rate-dependent fluid flows,” Journal of Fluid Mechanics 1037 (2026), R4. DOI: [10.1017/jfm.2026.11682](https://doi.org/10.1017/jfm.2026.11682). [Publisher full text](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/tayloraris-dispersion-in-shearratedependent-fluid-flows/5FC24669436484B73801C9A4AB86DD04).

[7] P. R. Shorten and D. J. N. Wall, “Fluid Velocity Profile Reconstruction for Non-Newtonian Shear Dispersive Flow,” Journal of Applied Mathematics and Decision Sciences 5(2) (2001), 87–104. [Original article](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/HOA/JAMDS/Volume5_2/104.pdf).

[8] J. Feng and X. Chu, “Shear alignment and tensorial Taylor–Aris dispersion of Brownian rods in a circular tube,” arXiv:2605.17614v1 (2026). [Author preprint](https://arxiv.org/html/2605.17614v1). Its radial flux and invariant measure differ from those assumed here.

[9] J. Feng and X. Chu, “Dominant-mode closure for transient Taylor dispersion of reduced Brownian-rod transport in plane power-law channels,” Physical Review Fluids 11 (2026), 104501. DOI: [10.1103/y447-xmgm](https://doi.org/10.1103/y447-xmgm).

[10] B. Rabinowitsch, “Über die Viskosität und Elastizität von Solen,” Zeitschrift für Physikalische Chemie 145A(1) (1929), 1–26. DOI: [10.1515/zpch-1929-14502](https://doi.org/10.1515/zpch-1929-14502). Publisher bibliographic metadata were checked; historical full text was not used as an unverified proof dependency.

[11] M. Mooney, “Explicit Formulas for Slip and Fluidity,” Journal of Rheology 2 (1931), 210–222. DOI: [10.1122/1.2116364](https://doi.org/10.1122/1.2116364). [Publisher record](https://pubs.aip.org/sor/rhe/article/2/2/210/417147/Explicit-Formulas-for-Slip-and-Fluidity).

[12] P. L. Lions and A. S. Sznitman, “Stochastic differential equations with reflecting boundary conditions,” Communications on Pure and Applied Mathematics 37(4) (1984), 511–537. DOI: [10.1002/cpa.3160370408](https://doi.org/10.1002/cpa.3160370408). [Publisher record](https://onlinelibrary.wiley.com/doi/10.1002/cpa.3160370408). The construction used here requires normal reflection on a smooth disk; the conormal tensor process is then obtained by the stated coordinate transformation.

[13] M. Kac, “On distributions of certain Wiener functionals,” Transactions of the American Mathematical Society 65(1) (1949), 1–13. DOI: [10.2307/1990512](https://doi.org/10.2307/1990512). [Publisher archive issue](https://www.jstor.org/stable/i308291). Publication metadata were checked against the archive; the bounded-potential identity used in this manuscript is established directly by the convergent series in Section 3.

[14] E. B. Davies, Heat Kernels and Spectral Theory, Cambridge Tracts in Mathematics 92, Cambridge University Press (1989). DOI: [10.1017/CBO9780511566158](https://doi.org/10.1017/CBO9780511566158). [Publisher book record](https://www.cambridge.org/core/books/heat-kernels-and-spectral-theory/39DC7EE2A5DCCE9DEF581D2F52A73E1F). Standard heat-kernel and compact elliptic semigroup background.

[15] T. Kato, Perturbation Theory for Linear Operators, second edition, Classics in Mathematics reprint, Springer (1995). DOI: [10.1007/978-3-642-66282-9](https://doi.org/10.1007/978-3-642-66282-9). In particular, [Chapter VII, “Analytic perturbation theory,” pp. 364–426](https://link.springer.com/chapter/10.1007/978-3-642-66282-9_7), and Chapter IX on semigroup perturbations. The isolated-eigenvalue mechanism needed here is also described explicitly in Section 3.

[16] B. Wang, W. Jiang, L. Zeng, Z. Wu, and P. Wang, “Taylor–Aris dispersion of active particles in oscillatory channel flows,” Journal of Fluid Mechanics 1021 (2025), A3. DOI: [10.1017/jfm.2025.10700](https://doi.org/10.1017/jfm.2025.10700). [Publisher full text](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/tayloraris-dispersion-of-active-particles-in-oscillatory-channel-flows/C6DFBFDB631F35FECFED98F0888CE87E). Equation (4.7) and Section 4.2 provide the conditional-position interpretation and cell-field context.

[17] Z. Wu, X. Fu, and G. Wang, “On spatial pattern of concentration distribution for Taylor dispersion process,” Scientific Reports 6 (2016), 20556. DOI: [10.1038/srep20556](https://doi.org/10.1038/srep20556). [Publisher article](https://www.nature.com/articles/srep20556). A forward study of spatial shape and curved concentration surfaces in classical tube dispersion.
