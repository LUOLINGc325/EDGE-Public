# Conservative drag spectra and growth limits in multicomponent self-gravitating discs

**Research manuscript.** Collaborative AI-assisted theoretical study, 29 November 2026. The results below are mathematical statements about the specified linear model. No claim of observational validation or external peer review is made.

## Abstract

We study axisymmetric normal modes of positive-pressure, non-drifting, razor-thin mixtures coupled by reciprocal momentum-conserving drag. A bounded operator reduction classifies the complete open right-half-plane spectrum, including continuous species distributions for which the drag has no spectral gap. There is at most one unstable eigenvalue; it is positive, real and algebraically simple. Its existence and every prescribed growth-rate threshold are determined by a scalar susceptibility. The zero-growth boundary depends on the kernel of the drag, while growth rates retain its full spectrum. We derive a sharp growth-rate envelope over reciprocal drag operators and classify its realization by a gas-centred star: finite attainment, limiting attainment, or a uniform positive obstruction. An explicit three-component example has the exact star threshold $207/416$, strictly above the all-graph threshold $183/368$. Finally, a two-component weak-drag transition has a uniform cube-root growth law in a two-thirds-width parameter window. The familiar two-fluid secular-instability threshold is recovered as a prior result; the new contribution is the joint spectral, optimization and topology analysis. The model does not include turbulent diffusion, background drift, vertical stratification, nonlinear collapse or transient amplification.

The continuous-species assertion requires bounded drag and a uniform positive pressure lower bound. The star classification concerns finitely many phases at fixed masses, pressure coefficients and a fixed target rate, with gas hotter than every dust phase. The quoted fractions refer to the prescribed positive rate $\gamma=1/2$, with $\kappa=1$, and do not denote different zero-growth boundaries. The abstract reciprocal-operator class contains physical graph drags; the optimizing operators used for finite mixtures have explicit nonnegative graph realizations. A complementary two-phase strong-drag theorem gives a uniform critical window and its first correction at the locked-fluid threshold. Here dependence on the full drag spectrum includes its spectral subspaces relative to the pressure operator, not just its eigenvalues.

## 1. Problem, scope and related work

A statement that a disc has an exponentially growing mode does not specify whether that growth is fast enough to matter. A second distinction is equally important: the fastest growth allowed by arbitrary reciprocal coupling need not be attainable when gas is the only mediator between dust populations. We ask for both boundaries in one explicitly defined model.

The local problem has a fixed nonzero radial wave number $k$, epicyclic frequency $\kappa>0$, surface masses $m_i>0$, and squared velocity dispersions $c_i^2>0$. All phases share the same background rotation and the same razor-thin gravitational kernel. There is no equilibrium relative drift. Dust pressure is a barotropic fluid closure, not a claim about arbitrary collisionless distribution functions. Drag acts with the same scalar interphase coefficients on radial and azimuthal velocity.

Latter and Rosca [1, Section 2.2] identify coupling of distinct dust species through the gas while treating the species separately in their analysis. The two-fluid no-diffusion stability criterion is already contained in their Section 5.3. A related positive-pressure, uniform-background, no-diffusion benchmark appears in [10, Section 2]; its nonlinear conclusions are not part of the present spectral problem. Shadmehri [2] studies two dust sizes and explicitly motivates a size-distribution treatment, but includes different diffusion and thickness prescriptions. Our theorem does not solve that entire model. Rafikov [3] gives multicomponent thin-disc criteria without drag, so arbitrary component number and scalar gravitational susceptibility are not independently new ideas. Tominaga, Takahashi and Inutsuka [4] show why angular-momentum-conserving diffusion matters and why an overstability in a different closure can be artificial. Their conclusion is not replaced by a claim that we first discovered monotone secular growth.

Longarini et al. [5] distinguish dynamical-time instability from secular growth and use a strong-drag reduction for part of their threshold analysis. A boundary for such a selected scale is not identical to absence of all unstable spectrum. Our rate-dependent criterion makes this distinction exact without alleging an error in their declared dynamical-scale question.

Dissipation-induced instability and singular zero-dissipation limits have a classical theory [6,7]. The recent abstract theorem of Cheng, Lin and Wang [8] permits zero spectral gap in the stiffness but assumes coercive damping on its form domain after reduction. Here it is the positive drag spectrum itself that may accumulate at zero. Our argument uses the special shared radial/azimuthal drag and rank-one gravity. It is not a general replacement for Kelvin–Tait–Chetaev theory.

The main assertions concern the **spectrum in the open right half-plane**. Absence of such spectrum is not asserted to imply decay, a bounded evolution semigroup, or a bound on finite-time amplification. Neutral modes and the imaginary-axis continuous spectrum are outside the classification.

### 1.1 Contribution map

Theorem 3.1 gives the complete right-half-plane reduction. Corollary 4.1 specializes the threshold to connected and disconnected mixtures. Theorem 5.1 gives the sharp prescribed-rate envelope and its equality cases. Theorems 6.1 and 6.2 classify gas-centred-star attainability and give a quantitative obstruction; Proposition 6.3 gives an exact three-component optimum. Theorem 7.1 describes the weak-drag transition, including a uniform critical crossover. Theorem 7.3 supplies the corresponding strong-drag window and its approach to the locked-fluid limit. All numerical checks are auxiliary; the proofs are analytic or exact algebraic identities.

## 2. Model and notation

For finitely many phases, use the mass inner product

$$
\langle f,h\rangle_m=\sum_i m_i\overline{f_i}h_i,\qquad
 M=\sum_i m_i,\qquad w=(1,\ldots,1).
 \tag{2.1}
$$

A reciprocal graph has conductances $\ell_{ij}=\ell_{ji}\ge0$, with

$$
(Df)_i=m_i^{-1}\sum_j\ell_{ij}(f_i-f_j),\qquad
 \langle f,Df\rangle_m=\sum_{i< j}\ell_{ij}|f_i-f_j|^2.
 \tag{2.2}
$$

Thus $D=D^*\ge0$ and $Dw=0$. Its kernel consists of functions constant on each connected component. For a gas-centred star, index the gas by $0$, set $\ell_{0i}=m_i d_i$ for dust $i\ge1$, and set the other conductances to zero. In physical components,

$$
(Df)_i=d_i(f_i-f_0),\quad i\ge1,\qquad
 (Df)_0=m_0^{-1}\sum_{i\ge1}m_i d_i(f_0-f_i).
 \tag{2.3}
$$

The $d_i$ are positive inverse stopping times. When we optimize them, masses and pressure coefficients remain fixed; no additional grain-size law linking pressure and stopping time is imposed.

For the local Fourier convention $\exp(\lambda t+ikx_{\rm rad})$, $m_i=\Sigma_{i0}$ is the unperturbed surface density, $\Omega>0$ is the local angular frequency and $q=-d\log\Omega/d\log r$ is its local logarithmic shear. Let $x_i$ be the radial displacement, $u_i=\dot x_i$, and let $z_i=(2\Omega/\kappa)v_i$ be the rescaled azimuthal velocity, where $\kappa^2=2(2-q)\Omega^2>0$. The continuity equation gives $\delta\Sigma_i=-ikm_i x_i$. The common thin-disc potential then gives the radial gravitational force $2\pi G|k|\sum_jm_jx_j$. With

$$
a_i=k^2c_i^2,\qquad A=\operatorname{diag}(a_i),\qquad
 g=2\pi G|k|,
$$

the exact linear equations for this closure are

$$
\dot x=u,\qquad
 \dot u=\kappa z-(A-g\,w\otimes w)x-Du,\qquad
 \dot z=-\kappa u-Dz,
 \tag{2.4}
$$

where $(w\otimes w)x=w\langle w,x\rangle_m$.

The abstract proof uses a complex Hilbert space $H$, a nonzero $w\in H$, and bounded self-adjoint operators satisfying

$$
A\ge a_{\min}I>0,\qquad D\ge0,\qquad Dw=0,\qquad
 \kappa>0,\quad g\ge0,\quad M=\|w\|^2.
 \tag{2.5}
$$

The operator in (2.4) is a bounded generator $\mathcal L_g$ on $H^3$. No commutation of $A$ and $D$ is assumed.

For a continuous species distribution, the physical specialization is $H=L^2(X,\mu)$, $0< M=\mu(X)<\infty$, $w=1$, and $A$ multiplication by a measurable $a$ with $0< a_{\min}\le a\le a_{\max}<\infty$ almost everywhere. A gas atom and a continuous dust measure may coexist. "Connected drag" means precisely $\ker D=\operatorname{span}\{w\}$; it does not imply a spectral gap.

Write $P_0$ for the orthogonal projection onto $\ker D$, $P=M^{-1}w\otimes w$, and $Q=I-P$. For real $\lambda>0$, define

$$
B_\lambda=A+\lambda^2I+\lambda D+
              \kappa^2\lambda(\lambda I+D)^{-1},\qquad
 R_D(\lambda)=\langle w,B_\lambda^{-1}w\rangle.
 \tag{2.6}
$$

We use $G_D(\gamma)=1/R_D(\gamma)$ for the gravitational coupling at which the unstable growth rate is exactly $\gamma>0$, and write $G_D(0+)=1/R_D(0+)$ for its zero endpoint.



## 3. Complete unstable-spectrum classification

### Theorem 3.1. Right-half-plane spectrum

Under (2.5), every nonreal $\lambda$ with $\Re\lambda>0$ belongs to the resolvent set of $\mathcal L_g$. The positive-real spectrum is either empty or consists of one algebraically simple eigenvalue. It is nonempty if and only if

$$
gR_D(0+)>1,\qquad
 R_D(0+)=\langle w,(A+\kappa^2P_0)^{-1}w\rangle.
 \tag{3.1}
$$

When it exists, the eigenvalue $\lambda_*$ is the unique solution of

$$
gR_D(\lambda_*)=1.
 \tag{3.2}
$$

For every $\gamma>0$,

$$
\lambda_*>\gamma
 \quad\Longleftrightarrow\quad
 g>G_D(\gamma).
 \tag{3.3}
$$

Here the left side is false if no unstable eigenvalue exists. Equality $g=G_D(\gamma)$ gives the eigenvalue $\gamma$, and $g< G_D(\gamma)$ excludes spectrum with real part at least $\gamma$.

#### Proof: exact resolvent elimination

For $\Re\lambda>0$, $\lambda I+D$ is boundedly invertible. Eliminating $u$ and $z$ in the homogeneous equations yields

$$
T(\lambda)x=0,\qquad
 T(\lambda)=A-gw\otimes w+\lambda^2I+\lambda D+
              \kappa^2\lambda(\lambda I+D)^{-1}.
 \tag{3.4}
$$

This is also a resolvent equivalence, not merely an eigenvector calculation. If

$$
(\lambda I-\mathcal L_g)(x,u,z)=(f_1,f_2,f_3),
$$

then

$$
u=\lambda x-f_1,\qquad
 z=(\lambda I+D)^{-1}(f_3-\kappa\lambda x+\kappa f_1),
$$

and

$$
T(\lambda)x=f_2+(\lambda I+D)f_1+
       \kappa(\lambda I+D)^{-1}f_3+
       \kappa^2(\lambda I+D)^{-1}f_1.
 \tag{3.5}
$$

These bounded operations prove invertibility of $\lambda I-\mathcal L_g$ exactly when $T(\lambda)$ is invertible.

#### Proof: exclusion of nonreal spectrum

Let $\lambda=\sigma+i\tau$, with $\sigma>0$ and $\tau\ne0$. The continuous functional calculus for the bounded self-adjoint operator $D$ gives

$$
\frac{\Im\langle x,T(\lambda)x\rangle}{\tau}
 =2\sigma\|x\|^2+\langle x,Dx\rangle+
 \kappa^2\left\langle x,
 D\big((\sigma I+D)^2+\tau^2I\big)^{-1}x\right\rangle
 \ge2\sigma\|x\|^2.
 \tag{3.6}
$$

Consequently $\|T(\lambda)x\|\ge2\sigma|\tau|\|x\|$. Its range is closed. The adjoint is $T(\overline\lambda)$, and the same bound gives a zero adjoint kernel. The range is therefore dense as well as closed, hence all of $H$. Thus $T(\lambda)$ is boundedly invertible. This excludes point, continuous and residual spectrum simultaneously. It does not require a gap above zero in the spectrum of $D$.

#### Proof: the positive axis

For real $\lambda>0$, $B_\lambda\ge a_{\min}I+\lambda^2I$, so it is positive and invertible. A rank-one inversion identity gives

$$
T(\lambda)^{-1}
 =B_\lambda^{-1}+
 \frac{g}{1-gR_D(\lambda)}
 (B_\lambda^{-1}w)\otimes(B_\lambda^{-1}w)
 \tag{3.7}
$$

whenever the denominator is nonzero. If the denominator is zero, the kernel is exactly the span of $B_\lambda^{-1}w$. The expression is meant on the real axis; its analytic continuation uses the corresponding left and right analytic factors, not complex conjugation of the spectral parameter.

Differentiation at a positive real $\lambda$ gives

$$
B_\lambda'
 =2\lambda I+D+\kappa^2D(\lambda I+D)^{-2}
 \ge2\lambda I,
\qquad
 R_D'(\lambda)
 =-\langle B_\lambda^{-1}w,B_\lambda'B_\lambda^{-1}w\rangle<0.
 \tag{3.8}
$$

Also $R_D(\lambda)\le M/(a_{\min}+\lambda^2)$, so it tends to zero at infinity.

As $\lambda\downarrow0$, the spectral theorem gives
$\lambda(\lambda I+D)^{-1}\to P_0$ strongly. Hence $B_\lambda\to B_0:=A+\kappa^2P_0$ strongly. All inverses are bounded by $a_{\min}^{-1}$; the identity

$$
B_\lambda^{-1}-B_0^{-1}
 =B_\lambda^{-1}(B_0-B_\lambda)B_0^{-1}
$$

then proves strong convergence of the inverses. This proves the limit in (3.1). Strict monotonicity, continuity and the limit at infinity prove (3.1)--(3.3), including the non-strict boundary.

Finally, in a complex neighbourhood of a positive root, let $q(\zeta)=B(\zeta)^{-1}w$ and $\ell_\zeta(v)=\langle w,B(\zeta)^{-1}v\rangle$. These are holomorphic. The exact local inverse is

$$
T(\zeta)^{-1}v=B(\zeta)^{-1}v+
 \frac{g\,q(\zeta)\ell_\zeta(v)}{1-g\ell_\zeta(w)}.
$$

The scalar denominator has a simple zero by (3.8). In (3.5), the forcing $(f_1,f_2,f_3)=(0,w,0)$ gives $x=q(\zeta)/(1-g\ell_\zeta(w))$, so the residue is nonzero. The remaining formulas in (3.5) show that its range is the one-dimensional eigenspace generated by
$(q(\lambda_*),\lambda_*q(\lambda_*),-\kappa\lambda_*(\lambda_* I+D)^{-1}q(\lambda_*))$.
Thus the full resolvent has a simple pole with rank-one residue. The Riesz projection has rank one, proving algebraic simplicity. $\square$

### Lemma 3.2. Susceptibility variational principle

For a positive invertible $B$ and nonzero $w$,

$$
\langle w,B^{-1}w\rangle
 =\max_x\{2\Re\langle w,x\rangle-\langle x,Bx\rangle\}.
 \tag{3.9}
$$

The unique maximizing vector is $B^{-1}w$. This follows by completing the square in the $B$-inner product. In particular $B_2\ge B_1>0$ implies
$\langle w,B_2^{-1}w\rangle\le\langle w,B_1^{-1}w\rangle$.
This elementary principle will also identify equality and quantify failure of optimality.



## 4. Mass distribution, connectivity and a genuinely gapless example

### Corollary 4.1. Connected and disconnected disc thresholds

For connected drag on a finite or continuous mixture in Section 2, define

$$
c_H^2=\frac{M}{\int_X c^{-2}\,d\mu}.
 \tag{4.1}
$$

Then an unstable mode exists exactly when

$$
\kappa^2+k^2c_H^2<2\pi GM|k|.
 \tag{4.2}
$$

The instability interval in $|k|$ is nonempty exactly when

$$
Q_H:=\frac{\kappa c_H}{\pi GM}<1.
 \tag{4.3}
$$

If $Q_H<1$, its endpoints are

$$
|k|_\pm=\frac{\pi GM\pm\sqrt{(\pi GM)^2-\kappa^2c_H^2}}{c_H^2}.
 \tag{4.4}
$$

The equality endpoints have no positive growth root. These assertions concern the no-diffusion model only.

For a finite graph with connected components $J$, put
$M_J=\sum_{i\in J}m_i$ and
$c_{H,J}^2=M_J/\sum_{i\in J}m_i/c_i^2$. The exact criterion is

$$
2\pi G|k|\sum_J\frac{M_J}{\kappa^2+k^2c_{H,J}^2}>1.
 \tag{4.5}
$$


#### Proof

For connected drag $P_0=P$. Let $S_0=\langle w,A^{-1}w\rangle$. The rank-one inverse formula yields

$$
R_D(0+)=\frac{S_0}{1+\kappa^2S_0/M},\qquad
 G_D(0+)=\frac1{S_0}+\frac{\kappa^2}{M}.
 \tag{4.6}
$$

Since $S_0=k^{-2}\int c^{-2}\,d\mu$, (4.2) follows. The discriminant of the resulting quadratic in $|k|$ proves (4.3)--(4.4). For disconnected finite graphs, $A$ preserves the component subspaces and $P_0$ is the sum of their mass projections. Applying (4.6) to each block gives (4.5). $\square$

For one gas phase and one dust phase, set $m_d=\delta m_g$ and $c_d^2=\eta c_g^2$. Formula (4.3) becomes

$$
Q_g^2<\frac{(1+\delta)(\delta+\eta)}{\eta},\qquad
 Q_g=\frac{\kappa c_g}{\pi Gm_g}.
 \tag{4.7}
$$

This is the prior two-fluid criterion of [1, equation (43)], expressed with $\kappa$ for the epicyclic frequency. We do not claim (4.7) as new.

### Proposition 4.2. Kernel change and slow unstable modes

Let $D_0$ and $E$ be finite-dimensional graph drags on the same vertices, with the same fixed masses, mass inner product and pressure operator $A$, and suppose $D_\varepsilon=D_0+\varepsilon E$ is connected for every $\varepsilon>0$. Write $G_{\rm con}$ for (4.6) and $G_{\rm dis}$ for the reciprocal of the sum in (4.5), with $a_i=k^2c_i^2$ fixed. Explicitly, writing $S_J=\sum_{i\in J}m_i/a_i$,

$$
G_{\rm dis}=\left[\sum_J\frac{S_J}{1+\kappa^2S_J/M_J}\right]^{-1}.
$$

Then
$G_{\rm con}\le G_{\rm dis}$. Equality holds exactly when

$$
\frac1{M_J}\sum_{i\in J}\frac{m_i}{a_i}
$$

is independent of $J$. If $G_{\rm con}< g< G_{\rm dis}$, every $\varepsilon>0$ has one growing mode, but its rate tends to zero as $\varepsilon\downarrow0$.

#### Proof

Let $P_{\rm dis}$ be the old component projection. Then $P_{\rm dis}-P\ge0$, so inverse order proves the threshold inequality. By the variational principle, equality of the two susceptibilities occurs exactly when
$(P_{\rm dis}-P)(A+\kappa^2P)^{-1}w=0$.
The latter vector is a positive scalar multiple of $A^{-1}w$, yielding the stated equal-component-average condition.

For the limit, at each fixed $\lambda>0$, norm convergence $D_\varepsilon\to D_0$ gives $R_{D_\varepsilon}(\lambda)\to R_{D_0}(\lambda)$. Under the strict upper bound on $g$, $gR_{D_0}(\lambda)<1$. Thus for all sufficiently small $\varepsilon$, (3.3) puts the unstable root below this arbitrary fixed $\lambda$. It is always positive by the lower bound on $g$. $\square$

This is an exact distinction between a connectivity-sensitive asymptotic boundary and a vanishingly slow mode. It is consistent with the classical mechanism of dissipation-induced instability [6,7].

### Example 4.3. A continuous dust spectrum with no drag gap

Give the gas atom mass one and let dust have Lebesgue mass on $s\in(0,1)$. Set $a_g=4$, $a_d(s)=1/4$, $\kappa=1$, and

$$
(Df)_d(s)=s(f_d(s)-f_g),\qquad
 (Df)_g=\int_0^1s(f_g-f_d(s))\,ds.
 \tag{4.8}
$$

This is bounded, self-adjoint and nonnegative on
$\mathbb C\oplus L^2(0,1)$; its quadratic form is
$\int_0^1s|f_d-f_g|^2ds$. Its kernel consists of constants. Unit vectors supported in $(0,\epsilon)$, with gas coordinate zero and zero dust integral, lie orthogonal to constants and have drag energy at most $\epsilon$. Therefore no positive drag gap exists.

Here $M=2$, $S_0=17/4$, and the exact threshold is

$$
g>\frac{25}{34}.
 \tag{4.9}
$$

Theorem 3.1 applies directly to this continuum, not by assuming a uniform gap in a sequence of particle discretizations. The unbounded stopping times in this example are an idealized mathematical limit; the result is not a claim that every astrophysical grain distribution has this tail.



## 5. Sharp envelope over reciprocal drag

Fix $\gamma>0$, and vary bounded self-adjoint $D\ge0$ with $\ker D=\operatorname{span}\{w\}$. In a finite mixture one may instead restrict to connected reciprocal graphs: the infima below are unchanged because the attaining or approximating operators are such graphs.

### Theorem 5.1. Optimal prescribed-rate threshold

For $0<\gamma<\kappa$, set

$$
r=\kappa-\gamma,\qquad
 S_\gamma=\langle w,(A+2\kappa\gamma I)^{-1}w\rangle.
$$

Then

$$
\inf_DG_D(\gamma)=G_*(\gamma)
 :=\frac1{S_\gamma}+\frac{(\kappa-\gamma)^2}{M}.
 \tag{5.1}
$$

The infimum is attained by $D_*=rQ$. More generally, with

$$
B_*=A+2\kappa\gamma I+r^2P,\qquad x_*=B_*^{-1}w,
$$

equality holds exactly when

$$
Dx_*=rQx_*.
 \tag{5.2}
$$

For $\gamma\ge\kappa$,

$$
\inf_DG_D(\gamma)
 =\frac1{\langle w,(A+(\gamma^2+\kappa^2)I)^{-1}w\rangle}.
 \tag{5.3}
$$

It is approached by $D=\epsilon Q$ as $\epsilon\downarrow0$. Within the connected class it is attained exactly when $Aw$ is a scalar multiple of $w$; in that case every admissible $D$ has the same susceptibility at this rate.

#### Proof

Because $D$ is self-adjoint and $Dw=0$, it commutes with $P$ and $Q$. On $P$, the scalar drag contribution is always $\kappa^2$. On $Q$, for $d\ge0$,

$$
\gamma^2+\gamma d+\frac{\kappa^2\gamma}{\gamma+d}
 -2\kappa\gamma
 =\frac{\gamma(d-r)^2}{\gamma+d},\qquad 0<\gamma<\kappa.
 \tag{5.4}
$$

Functional calculus gives the exact operator decomposition

$$
B_\gamma=B_*+E_D,\qquad
 E_D=\gamma(D-rQ)^2(\gamma I+D)^{-1}Q\ge0.
 \tag{5.5}
$$

The inverse-order inequality in Lemma 3.2 proves
$R_D(\gamma)\le R_*:=\langle w,B_*^{-1}w\rangle$. The rank-one inverse formula gives $1/R_*=1/S_\gamma+r^2/M$. Choosing $D=rQ$ makes $E_D=0$. In finite mass coordinates it has conductances
$\ell_{ij}=rm_im_j/M>0$ between every pair, and is therefore a connected reciprocal graph.

For any $D$, write $x_D=B_\gamma^{-1}w$. The variational principle also gives the exact deficit identity

$$
R_*-R_D(\gamma)
 =\langle x_D-x_*,B_*(x_D-x_*)\rangle+
   \langle x_D,E_Dx_D\rangle.
 \tag{5.6}
$$

The first term vanishes only if $x_D=x_*$; the second vanishes then exactly when
$(D-rQ)Qx_*=0$, which is (5.2). Conversely (5.2) gives $E_Dx_*=0$, $B_\gamma x_*=w$, and equality.

For $\gamma\ge\kappa$, the corresponding scalar difference is

$$
\gamma d+\frac{\kappa^2\gamma}{\gamma+d}-\kappa^2
 =\frac{d(\gamma^2+\gamma d-\kappa^2)}{\gamma+d}\ge0.
 \tag{5.7}
$$

It vanishes only at $d=0$, also when $\gamma=\kappa$. This proves the lower bound (5.3); norm continuity along $\epsilon Q$ proves sharpness. Equality is equivalent to $D(A+(\gamma^2+\kappa^2)I)^{-1}w=0$. In the connected class this inverse vector must be proportional to $w$, which is equivalent to $Aw\in\operatorname{span}\{w\}$. $\square$

### Corollary 5.2. A supremal spectral growth rate

The two expressions for $G_*(\gamma)$ agree at $\gamma=\kappa$. They are continuous, strictly increasing for $\gamma>0$, and tend to infinity. Their zero endpoint is

$$
G_*(0+)=\frac1{\langle w,A^{-1}w\rangle}+\frac{\kappa^2}{M}.
$$

For every $g>G_*(0+)$, the unique solution of $g=G_*(\gamma)$ is the supremum of unstable growth rates over connected reciprocal drags. Below $\kappa$ the supremum is attained; at or above $\kappa$ use the equality qualification in Theorem 5.1.

To verify strict monotonicity on the lower branch, let
$T_\gamma=\langle w,(A+2\kappa\gamma I)^{-2}w\rangle$.
Cauchy–Schwarz gives $T_\gamma\ge S_\gamma^2/M$, and hence

$$
G_*'(\gamma)=\frac{2\kappa T_\gamma}{S_\gamma^2}
              -\frac{2(\kappa-\gamma)}M
 \ge\frac{2\gamma}{M}>0.
 \tag{5.8}
$$

The upper branch is strictly increasing by inverse differentiation. The rate intersection $\gamma_*$ is an upper bound by (3.3), and below $\kappa$ the bound is attained. For $\gamma_*\ge\kappa$, every fixed $0<\eta<\gamma_*$ satisfies $G_0(\eta)< G_0(\gamma_*)=g$, where $G_0$ is the zero-drag rate threshold. Norm continuity gives $G_{\epsilon Q}(\eta)\to G_0(\eta)$, so the positive root eventually exceeds $\eta$. It never exceeds $\gamma_*$. This proves approximation of the supremum, including $\gamma_*=\kappa$. This is a bound on **exponential mode rates**, not a bound on the norm of the evolution operator.



## 6. Gas-centred drag: exact attainment and a strict obstruction

We now restrict to finitely many dust phases $i=1,\ldots,n$, $n\ge1$, with $m_i>0$, and assume

$$
a_0>a_i>0\quad (i\ge1),\qquad 0<\gamma<\kappa.
 \tag{6.1}
$$

Thus gas has strictly larger squared pressure frequency than each dust phase. This restriction is substantive and is not silently imposed on Theorem 5.1.

Set

$$
b_i=(a_i+2\kappa\gamma)^{-1},\quad
 S=\sum_{i=0}^{n} m_ib_i,\quad M=\sum_{i=0}^{n}m_i,\quad \bar b=S/M,\quad
 s=(1+r^2S/M)^{-1},\quad r=\kappa-\gamma.
 \tag{6.2}
$$


### Theorem 6.1. Star attainability trichotomy

For positive star rates $d_i$:

1. If every dust phase satisfies $b_i>\bar b$, exactly one positive rate vector attains $G_*(\gamma)$, namely

$$
d_i=r\,\frac{b_i-\bar b}{b_i-b_0}.
    \tag{6.3}
$$

2. If every $b_i\ge\bar b$ and at least one equality holds, the star infimum equals $G_*(\gamma)$, but no strictly positive rate vector attains it. It is attained in the closure allowing zero edges.
3. If $b_j<\bar b$ for at least one dust phase, the infimum over all positive star rates is strictly larger than $G_*(\gamma)$. Theorem 6.2 supplies an explicit uniform gap.

#### Proof of the first two assertions

In physical mass coordinates, $x_{*,i}=s b_i$. Equation (5.2) on dust row $i$ is

$$
d_i s(b_i-b_0)=rs(b_i-\bar b).
$$

Since (6.1) gives $b_i-b_0>0$, it forces exactly (6.3). Conversely, if these dust equations hold, the gas equation follows by summing against masses: both $Dx_*$ and $rQx_*$ have zero mass mean. Thus the complete equality condition is satisfied.

Strict inequalities give the unique positive solution. In the nonnegative boundary case the same formula gives nonnegative rates, including at least one zero. Formula (5.5) remains valid for this disconnected limit because it only uses $Dw=0$. Replacing each zero rate by a positive rate tending to zero and using continuity of the inverse at fixed $\gamma>0$ proves limiting attainment. Uniqueness of (6.3) excludes positive attainment. $\square$

For a single dust phase the strict inequalities always hold, and
$d_1=r\,m_0/(m_0+m_1)$. Thus the obstruction requires at least two dust populations. Different pressure responses, not merely the number of populations, decide whether the star can realize the all-graph optimum.

### Theorem 6.2. Quantitative gap for a forbidden star realization

For a dust phase $j$ with $b_j<\bar b$, define positive numbers

$$
\alpha=\min_i(a_i+2\kappa\gamma),\quad
 U=s(\bar b-b_j),\quad V=s(b_j-b_0),\quad
 L=m_j^{-1/2}+m_0^{-1/2},
$$

and

$$
\epsilon_j=
 \min\left\{
 \left[\frac{V}{L(\alpha^{-1/2}+\gamma^{-1})}\right]^2,
 \left[\frac{rU\sqrt{m_j}}{1+r/\sqrt{\alpha}}\right]^2
 \right\}.
 \tag{6.4}
$$

For every star with $d_i\ge0$,

$$
R_D(\gamma)\le R_*-\epsilon_j,\qquad
 G_D(\gamma)\ge\frac1{R_*-\epsilon_j}>\frac1{R_*}=G_*(\gamma).
 \tag{6.5}
$$

The denominator in (6.5) is positive. If several dust phases violate the condition, one may replace $\epsilon_j$ by their maximum.

#### Proof

Use mass-orthonormal coordinates, so $w_i=\sqrt{m_i}$ and
$x_{*,i}=s\sqrt{m_i}b_i$. Let

$$
\delta=R_*-R_D,\qquad q=Qx_D,\qquad
 h=(\gamma I+D)^{-1}q,\qquad e=q-\kappa h.
$$

From (5.5),

$$
\langle x_D,E_Dx_D\rangle
 =\gamma\langle e,(\gamma I+D)e\rangle\ge\gamma^2\|e\|^2.
$$

Since $B_*\ge\alpha I$, (5.6) implies

$$
\|x_D-x_*\|\le\sqrt{\delta/\alpha},\qquad
 \|e\|\le\sqrt{\delta}/\gamma.
 \tag{6.6}
$$

At the optimum, $q_{*,j}/\sqrt{m_j}=-U$, while
$q_{*,j}/\sqrt{m_j}-q_{*,0}/\sqrt{m_0}=V$.
Projection onto constants cancels from the difference of physical components. Therefore (6.6) gives

$$
\kappa\left(\frac{h_j}{\sqrt{m_j}}-\frac{h_0}{\sqrt{m_0}}\right)
 \ge V-L\sqrt\delta(\alpha^{-1/2}+\gamma^{-1}),
 \tag{6.7}
$$

and, using $q-\gamma h=(r/\kappa)q+(\gamma/\kappa)e$,

$$
\frac{q_j-\gamma h_j}{\sqrt{m_j}}
 \le-\frac{rU}{\kappa}
 +\frac{\sqrt\delta}{\kappa\sqrt{m_j}}
       (1+r/\sqrt\alpha).
 \tag{6.8}
$$

All quantities are real because the matrices and forcing are real. If $\delta<\epsilon_j$, (6.7) is strictly positive and (6.8) strictly negative. This contradicts the star dust equation

$$
\frac{q_j-\gamma h_j}{\sqrt{m_j}}
 =d_j\left(\frac{h_j}{\sqrt{m_j}}-\frac{h_0}{\sqrt{m_0}}\right),
 \qquad d_j\ge0.
$$

Thus $\delta\ge\epsilon_j>0$. Since $R_D>0$ for, for example, the zero-rate star, the same bound implies $R_*-\epsilon_j>0$. Taking reciprocals proves (6.5). The argument also excludes sequences of positive rates approaching the all-graph optimum; nonattainment alone would not have sufficed. $\square$

### Proposition 6.3. Exact three-component star optimum

Take

$$
\kappa=1,\quad \gamma=\tfrac12,\quad
 (m_0,m_1,m_2)=(1,1,2),\quad
 (a_0,a_1,a_2)=(4,1,\tfrac14).
 \tag{6.9}
$$

Then

$$
G_*=\frac{183}{368},\qquad
 \inf_{d_1,d_2>0}G_D=\frac{207}{416},\qquad
 \frac{207}{416}-\frac{183}{368}=\frac3{9568}>0.
 \tag{6.10}
$$

The star infimum is approached by $d_1\downarrow0$, $d_2=1/6$; it is not attained by a connected positive star. This is a dimensionless structural example, not an observationally fitted disc.

#### Exact certificate

Here $b=(1/5,1/2,4/5)$, $S=23/10$, $M=4$, $\bar b=23/40$. The first dust phase violates $b_1\ge\bar b$. With $p=d_1,q=d_2$, the drag matrix in physical coordinates is

$$
D=\begin{pmatrix}
 p+2q&-p&-2q\\-p&p&0\\-q&0&q
 \end{pmatrix}.
$$

Direct inversion of $B_\gamma$ and multiplication by the mass row $(1,1,2)$ gives $G_D=3P/(4N)$, where

$$
\begin{aligned}
P={}&448p^2q^2+624p^2q+240p^2+
1080pq^2+1584pq+576p\\
&+594q^2+837q+189,\\
N={}&512p^2q^2+960p^2q+336p^2+
1248pq^2+2448pq+864p\\
&+684q^2+1332q+279.
\end{aligned}
 \tag{6.11}
$$

The positive coefficients give $N>0$ on $p,q\ge0$. The following polynomial identity, checkable solely with rational arithmetic, is the global certificate:

$$
416(3P)-207(4N)
 =12\{p^2f_2(q)+pf_1(q)+405(6q-1)^2\},
 \tag{6.12}
$$

where

$$
\begin{aligned}
 f_2(q)&=11264\left(q-\frac{21}{352}\right)^2+\frac{19095}{11}>0,\\
 f_1(q)&=26208\left(q-\frac{29}{364}\right)^2+\frac{11070}{91}>0.
\end{aligned}
 \tag{6.13}
$$

For $p>0$, (6.12) is strictly positive. It is zero at $p=0,q=1/6$. This proves the asserted infimum and its limiting realization. The all-graph value follows from (5.1); their exact difference is (6.10). $\square$

For comparison, the general gap theorem, with its actual $\alpha=5/4$ weakened to $\alpha\ge1$, gives $\epsilon_j\ge16/33489$ and the valid but nonsharp rational bound $G_D\ge33489/67328>183/368$. The exact calculation above identifies the true optimum for this example. The relative separation from the all-graph threshold is $1/1586$, so its role is a sharp structural counterexample, not a claim of a large universal astrophysical effect.



![Prescribed-rate thresholds along $d_1\downarrow0,d_2=1/6$ for the parameters in (6.9). The star values tend to $207/416$, which remains strictly above the all-graph bound $183/368$. The curve is a finite numerical illustration; the exact certificate is (6.11)--(6.13).](figures/star_threshold.png)

## 7. Weak and strong drag: uniform critical transitions

Consider two phases. In an orthonormal basis whose first vector is $w/\sqrt M$, write

$$
A=\begin{pmatrix}a&b\\b&c\end{pmatrix},\qquad
 a>0,\ c>0,\ ac-b^2>0,\ b\ne0,\qquad D=dQ,\quad d>0.
 \tag{7.1}
$$

Every positive two-phase star with unequal pressure responses admits this form. Its nonzero drag eigenvalue is $d=d_1(1+m_1/m_0)$; it is not the dust inverse stopping time $d_1$ itself. The case $b=0$ has equal pressure response and no coupling of the gravitational coordinate to the relative coordinate; it is excluded from the singular formulas below.

Set

$$
h=c+\kappa^2,\quad a_*=\frac{b^2}{h},\quad
 C=a_*+h,\quad
 g_c=\frac{a+\kappa^2-b^2/c}{M},\quad
 g_0=\frac{a+\kappa^2-b^2/h}{M}.
 \tag{7.2}
$$

Here $g_c< g_0$. The first is the threshold for every finite $d>0$; the second is the zero-drag threshold. An unstable $\lambda>0$ satisfies

$$
F(\lambda,d,g):=
 (a+\kappa^2-gM+\lambda^2)
 \left(c+\lambda^2+\lambda d+\frac{\kappa^2\lambda}{\lambda+d}\right)
 -b^2=0.
 \tag{7.3}
$$

This is the determinant in (3.4) in the $P,Q$ basis; no low-frequency terms have been discarded.

### Theorem 7.1. Weak-drag critical crossover

For each fixed $g\in(g_c,g_0)$, put

$$
A_g=a+\kappa^2-gM,\qquad
 \theta=\frac{b^2}{A_g}-c\in(0,\kappa^2).
$$

The unique unstable growth rate obeys

$$
\lambda(d,g)
 =d\,\frac{\theta}{\kappa^2-\theta}+O(d^3)
 \qquad(d\downarrow0).
 \tag{7.4}
$$

The error is uniform when $g$ varies over a prescribed compact subinterval of $(g_c,g_0)$.

For the critical window $g=g_0+z d^{2/3}$, define $y(z)>0$ as the unique positive root

$$
C y^3-Mhzy-a_*\kappa^2=0.
 \tag{7.5}
$$

For every compact $K\subset\mathbb R$, there are constants $d_K>0$ and $C_K<\infty$, depending on the fixed coefficients and $K$, such that

$$
\sup_{z\in K}
 \left|\,d^{-1/3}\lambda(d,g_0+z d^{2/3})-y(z)\right|
 \le C_K d^{2/3},\qquad 0< d< d_K.
 \tag{7.6}
$$

In particular,

$$
\lambda(d,g_0)
 =\left(\frac{a_*\kappa^2}{a_*+c+\kappa^2}\right)^{1/3}
  d^{1/3}+O(d).
 \tag{7.7}
$$

The constants are not asserted uniform over vanishing $b$, changing masses or all other physical parameters.

#### Proof of the secular regime

Insert $\lambda=ds$ in (7.3). At $d=0$ the equation becomes

$$
A_g\left(c+\frac{\kappa^2s}{1+s}\right)-b^2=0.
$$

Its unique positive root is $s_0=\theta/(\kappa^2-\theta)$, and the derivative with respect to $s$ is $A_g\kappa^2/(1+s)^2>0$. The remaining terms are analytic in $d^2$ near $s_0>0$. The implicit-function theorem, or the mean-value theorem on a fixed small interval around $s_0$, gives $s=s_0+O(d^2)$. The resulting positive root must be the unique unstable root by Theorem 3.1. On a compact subinterval of $g$, the positive root and derivative are uniformly bounded away from their singular endpoints, proving the uniform error assertion.

#### Proof of the critical window

Let $t=d^{2/3}$, $\lambda=t^{1/2}y$ and $g=g_0+zt$. Multiplication by $\lambda+d>0$, followed by division by $t^{3/2}$, transforms (7.3) into the exact polynomial equation

$$
\mathcal P(t,y,z)=P_0(y,z)+tP_1(y,z)+t^2P_2(y,z)+t^3P_3(y,z)=0,
 \tag{7.8}
$$

where

$$
\begin{aligned}
 P_0&=Cy^3-Mhzy-a_*\kappa^2,\\
 P_1&=y^5+(2a_*+c)y^2-Mz(y^3+c),\\
 P_2&=a_*y+2y^4-2Mzy^2,\\
 P_3&=y^3-Mzy.
\end{aligned}
 \tag{7.9}
$$

This identity includes every term of the full determinant.

For $z\le0$, $P_0(y,z)$ increases strictly for $y>0$, from a negative value to infinity. For $z>0$, its derivative has one positive zero; the polynomial first decreases from its already negative value and then increases to infinity. Thus (7.5) has exactly one positive root for every $z$. At that root,

$$
\partial_yP_0=2Cy^2+\frac{a_*\kappa^2}{y}>0.
 \tag{7.10}
$$

Local implicit continuity and uniqueness make $y(z)$ continuous. On a compact $K$, $y(z)$ has a positive minimum and a finite maximum, and (7.10) has a positive minimum. Choose a uniform small tube around this graph on which the $y$-derivative remains positive. On that tube all polynomials in (7.9) and their derivatives are bounded. For small $t$, $\mathcal P$ has opposite signs at $y(z)\pm Ct$ with a fixed sufficiently large $C$. The intermediate value theorem and the derivative bound give a unique root $y_t(z)$ in the tube and $|y_t(z)-y(z)|\le Ct$ uniformly.

Because $g_0-g_c>0$, for all small enough $t$ the entire compact $z$-window remains above $g_c$. Hence the constructed positive root equals the unique unstable root, proving (7.6). Taking $z=0$ proves (7.7). $\square$

For a fixed $g>g_0$, the positive zero-drag root persists as $d\downarrow0$, by the same nondegenerate-root argument at a positive $\lambda$. Therefore the critical window connects a vanishing secular rate below $g_0$ to a dynamical-rate branch above it. This statement is about the exact system (7.3); it does not relabel the scale chosen in [5] as a mistake.

### Example 7.2. Explicit physical two-phase coefficients

Let $m_0=m_1=1$, $a_{\rm gas}=4$, $a_{\rm dust}=1/4$, and $\kappa=1$. Then

$$
M=2,\quad a=c=\frac{17}{8},\quad |b|=\frac{15}{8},
 \quad g_c=\frac{25}{34},\quad g_0=1,\quad
 a_*=\frac98,\quad C=\frac{17}{4}.
$$

Equation (7.5) becomes

$$
34y^3-50zy-9=0.
 \tag{7.11}
$$

At $g=1$,

$$
\lambda(d,1)=\left(\frac9{34}\right)^{1/3}d^{1/3}+O(d).
 \tag{7.12}
$$

For $g=4/5$, which lies strictly between the two thresholds,

$$
\lambda(d,4/5)=\frac{11}{50}\,d+O(d^3).
 \tag{7.13}
$$

The coefficient in (7.13) follows directly from (7.4). These formulas can be checked against the eigenvalues of the original six-dimensional generator; that numerical comparison is not part of the proof.



![Weak-drag critical crossover for the coefficients in Example 7.2. A finite grid on $z\in[-2,2]$ compares rescaled roots of the full determinant with the positive solution of $34y^3-50zy-9=0$. The uniform statement is proved in Theorem 7.1; the plotted grid does not establish it.](figures/critical_collapse.png)

### Theorem 7.3. Strong-drag critical crossover and the locked limit

Keep (7.1), and define

$$
g_\infty=\frac{a+\kappa^2}{M}>g_0>g_c.
 \tag{7.14}
$$

For each fixed $g_c< g< g_\infty$, let
$A_g=a+\kappa^2-gM>0$ and $\theta=b^2/A_g-c>0$. Then

$$
\lambda(d,g)=\frac{\theta}{d}+O(d^{-3}),\qquad d\to\infty.
 \tag{7.15}
$$

This error is uniform on every prescribed compact subinterval of $(g_c,g_\infty)$.

For each real $z$, let $Y(z)>0$ be the unique positive root

$$
Y^3-MzY-b^2=0.
 \tag{7.16}
$$

For every prescribed compact $K\subset\mathbb R$, uniformly for $z\in K$,

$$
\begin{aligned}
 \lambda(d,g_\infty+zd^{-2/3})
 ={}&d^{-1/3}Y(z)\\
 &-d^{-1}\frac{c(Y(z)^2-Mz)}{3Y(z)^2-Mz}
 +O_K(d^{-5/3}).
\end{aligned}
 \tag{7.17}
$$

In particular,

$$
\lambda(d,g_\infty)
 =|b|^{2/3}d^{-1/3}-\frac c3d^{-1}+O(d^{-5/3}).
 \tag{7.18}
$$

For fixed $g>g_\infty$, put $L=\sqrt{gM-a-\kappa^2}>0$. Then

$$
\lambda(d,g)=L+\frac{b^2}{2L^2d}+O(d^{-2})\longrightarrow L.
 \tag{7.19}
$$

The asymptotic constants depend on the fixed nondegenerate two-phase coefficients. The finite-drag zero-growth threshold remains $g_c$, not $g_\infty$.

#### Proof

First identify the positive root of the complete determinant (7.3). When $A_g\ge0$, both its factors are positive and strictly increasing for $\lambda>0$, and $F(0)=A_gc-b^2<0$ for $g>g_c$. When $A_g<0$, let $L=\sqrt{-A_g}$. Then $F<0$ on $0\le\lambda\le L$, and its two factors are positive and strictly increasing on $\lambda>L$. In both cases $F\to\infty$, so there is exactly one positive root. This also follows from Theorem 3.1, and shows directly why the part of the critical window with $z>0$ cannot use a positive-first-factor argument on the whole positive axis.

For (7.15), substitute $\lambda=v/d$, $\varepsilon=d^{-2}$ in the exact determinant. The equation is

$$
(A_g+\varepsilon v^2)
 \left(c+v+\varepsilon v^2+
 \frac{\kappa^2\varepsilon v}{1+\varepsilon v}\right)-b^2=0.
 \tag{7.20}
$$

At $\varepsilon=0$, its positive root is $v=\theta$, with derivative $A_g>0$. Analytic implicit inversion gives $v=\theta+O(\varepsilon)$. On a fixed compact subinterval of $g$, the root, denominator and derivative have the requisite uniform bounds, proving (7.15).

For the window, set $t=d^{-2/3}$, $\lambda=t^{1/2}y$, $g=g_\infty+zt$. Direct substitution gives the exact identity

$$
(1+t^2y)F=\Xi(t,y,z),
 \tag{7.21}
$$

where

$$
\begin{aligned}
 \Xi={}&y^3-Mzy-b^2+ct(y^2-Mz)\\
 &+t^2\left[2y^2(y^2-Mz)-b^2y\right]\\
 &+(c+\kappa^2)t^3y(y^2-Mz)
   +t^4y^3(y^2-Mz).
\end{aligned}
 \tag{7.22}
$$

Indeed, before clearing the denominator the second factor is
$y+ct+t^2y^2+\kappa^2t^3y/(1+t^2y)$, multiplying $y^2-Mz$, with $b^2$ subtracted. This verifies every power in (7.22).

For $z\le0$, the cubic in (7.16) strictly increases on the positive axis from a negative value to infinity. For $z>0$, it first decreases to a negative minimum and then increases to infinity. Thus the positive root is unique. On the root,

$$
3Y^2-Mz=2Y^2+\frac{b^2}{Y}>0.
 \tag{7.23}
$$

The implicit-function theorem and uniqueness give a continuous, locally analytic positive branch. If $K$ is empty the uniform assertion is vacuous; otherwise its root image is bounded away from zero and infinity, and (7.23) has a positive minimum. In a fixed small tube about this compact root graph, the derivatives of $\Xi$ are bounded and its $y$-derivative stays positive for all sufficiently small $t$. The uniform implicit-function argument gives

$$
Y_t(z)=Y(z)-t\frac{c(Y(z)^2-Mz)}{3Y(z)^2-Mz}+O_K(t^2).
$$

For completeness, the same conclusion follows by differentiating $\Xi(t,Y_t,z)=0$ once in $t$, and bounding its second implicit derivative uniformly on the tube; Taylor's theorem then gives the stated $O_K(t^2)$ remainder. The existence of the local roots follows from opposite signs at the tube boundaries, as in Theorem 7.1. Since $g_\infty-g_c>0$, the entire window is above $g_c$ for uniformly small $t$; since $1+t^2Y_t>0$, the root is a root of (7.3). Positive-root uniqueness identifies it with the actual growth rate. Multiplying by $t^{1/2}$ proves (7.17). At $z=0$, $Y=|b|^{2/3}$ and the correction is $-c/3$, proving (7.18).

For (7.19), multiply (7.3) by $\varepsilon=d^{-1}$ to obtain

$$
(\lambda^2-L^2)
 \left[\lambda+\varepsilon(c+\lambda^2)
       +\frac{\kappa^2\varepsilon^2\lambda}{1+\varepsilon\lambda}\right]
 -b^2\varepsilon=0.
$$

At $(\varepsilon,\lambda)=(0,L)$, the $\lambda$-derivative is $2L^2>0$ and the $\varepsilon$-derivative is $-b^2$. Analytic implicit inversion gives (7.19); the branch lies above $L$ and is the unique positive root already identified. $\square$

### Example 7.4. The strong endpoint for the same two phases

For the physical coefficients in Example 7.2,

$$
g_\infty=\frac{25}{16},\qquad
 64Y^3-128zY-225=0,
 \tag{7.24}
$$

and

$$
\lambda(d,25/16)
 =\left(\frac{225}{64}\right)^{1/3}d^{-1/3}
 -\frac{17}{24}d^{-1}+O(d^{-5/3}).
 \tag{7.25}
$$

For fixed $g=1$, (7.20) has $\theta=1$, so $\lambda(d,1)=d^{-1}+O(d^{-3})$. For fixed $g=2$, (7.19) gives
$\lambda(d,2)=\sqrt{7/8}+(225/112)d^{-1}+O(d^{-2})$.

Ordinary inverse-drag secular growth and the locked-fluid picture are already present in strong-coupling analyses [1,5]. The contribution here is the exact compact-window statement (7.17), with a controlled correction and the same finite-parameter determinant throughout. No claim that cube-root balance or the implicit-function theorem is a new method is intended.

## 8. Interpretation, reproducibility and remaining limits

There are three different boundaries. The zero-growth condition (3.1) depends on which velocity combinations drag can exchange, encoded by $\ker D$. A specified positive growth rate depends on the entire operator $D$, through (2.6). Finally, attaining the best rate can depend on the allowed drag graph, even after all its positive edge weights are free.

The star classification makes the last distinction explicit. The all-graph response vector has components proportional to $b_i=(a_i+2\kappa\gamma)^{-1}$. If a dust component lies below the mass average $\bar b$, while still above the hotter gas response $b_0$, equality would require a negative gas-dust drag coefficient. The deficit estimate converts this sign obstruction into a strictly positive gap, ruling out arbitrarily close positive approximations. It is a constraint from reciprocal momentum exchange, not a numerical optimization failure.

For the nondegenerate two-phase family of Section 7, the weak-drag transition explains why a discontinuous zero-drag stability boundary need not produce an order-one growth rate. At a fixed interior point between the secular and zero-drag boundaries the rate is linear in drag, but near the zero-drag boundary the correct rate is of order $d^{1/3}$, over a parameter width of order $d^{2/3}$. Uniformity on a prescribed rescaled compact window is essential; a fixed-parameter secular expansion cannot be extrapolated to the boundary. At the other end, the strong-drag window is centred at the different threshold $g_\infty>g_0$. Its width is of order $d^{-2/3}$, and the critical rate is of order $d^{-1/3}$. Both statements concern the fixed nondegenerate two-phase family, not a universal scaling over all mixtures.

### 8.1 Verification levels

The exact-arithmetic script `verify_star_exact.py` reconstructs the star susceptibility from the original rational matrix and verifies (6.11)--(6.13), the strict separation and the limiting optimizer. The script `verify_critical_exact.py` checks the weak and strong rescaled determinants and their coefficients directly from (7.3). Reproducible floating-point diagnostics compare susceptibility roots with the full generator, attack the star bound on random finite examples, and illustrate the rescaled crossover. Exact algebraic identities plus their sign arguments certify the indicated parameter families; finite floating-point tests do not prove the infinite-dimensional theorem.

The source descriptions distinguish full texts from abstracts or excerpts. The direct literature comparison includes [1]--[8]; the relevant Section 2 of the full text of [8] was inspected through a mirror consistent with its arXiv identifier and authors; this was not an audit of that entire paper. The broad linear algebra and spectral-calculus tools are standard, and no global priority claim is inferred from a finite search.

### 8.2 Scope that should not be enlarged

All physical predictions in this manuscript are conditional on the barotropic, no-drift, no-diffusion, common razor-thin closure. The pressure lower bound is used in the strong inverse limit and is not optional in the continuum theorem. Unbounded drag operators require a domain analysis not given here. A general nonreciprocal drag or different radial and azimuthal drag operators need not satisfy the imaginary-part identity. Finite thickness with phase-dependent gravitational kernels may destroy the rank-one form. Background drift can introduce other unstable branches, and turbulent diffusion cannot be added by simply reusing the present proof.

The optimization varies stopping rates at fixed masses and dispersions. It does not prove that an arbitrary optimizing set can be produced by a specified grain-size law, turbulence model, collision model or disc environment. The finite-star trichotomy assumes gas is strictly hotter than each dust phase. No continuum-star optimization or complete optimal value for every finite star is claimed; the general result classifies agreement with, or strict separation from, the all-graph bound, and (6.10) solves one exact star example.

Vertical motion affects secular-gravity growth in more realistic discs [9]. Establishing effects on observed rings, nonlinear fragmentation or planet formation would require additional physical modelling and evidence. Spectral results alone do not settle those questions.

## References

[1] H. N. Latter and R. Rosca. *On dust-gas gravitational instabilities in protoplanetary discs*. Monthly Notices of the Royal Astronomical Society **464**, 1923–1935 (2017). [doi:10.1093/mnras/stw2455](https://doi.org/10.1093/mnras/stw2455). Author text: [arXiv:1609.07930](https://arxiv.org/pdf/1609.07930). Relevant sections: 2.2 and 5.3. The single-dust no-diffusion threshold is prior work.

[2] M. Shadmehri. *Analysis of the Instability due to Gas-Dust Friction in Protoplanetary Disks*. Astrophysical Journal **817**, 140 (2016). [doi:10.3847/0004-637X/817/2/140](https://doi.org/10.3847/0004-637X/817/2/140). Author text: [arXiv:1512.04491](https://arxiv.org/pdf/1512.04491). Its diffusion, pressure and thickness choices differ from those of this manuscript.

[3] R. R. Rafikov. *The local axisymmetric instability criterion in a thin, rotating, multicomponent disc*. Monthly Notices of the Royal Astronomical Society **323**, 445–452 (2001). [doi:10.1046/j.1365-8711.2001.04201.x](https://doi.org/10.1046/j.1365-8711.2001.04201.x). Its no-drag multicomponent criterion is a classical comparison.

[4] R. T. Tominaga, S. Z. Takahashi and S. Inutsuka. *Revised Description of Dust Diffusion and a New Instability Creating Multiple Rings in Protoplanetary Disks*. Astrophysical Journal **881**, 53 (2019). [doi:10.3847/1538-4357/ab25ea](https://doi.org/10.3847/1538-4357/ab25ea). Author text: [arXiv:1905.12899](https://arxiv.org/pdf/1905.12899).

[5] C. Longarini, G. Lodato, G. Bertin and P. J. Armitage. *The role of the drag force in the gravitational stability of dusty planet forming disc - I. Analytical theory*. Monthly Notices of the Royal Astronomical Society **519**, 2017–2029 (2023). [doi:10.1093/mnras/stac3653](https://doi.org/10.1093/mnras/stac3653). Author text: [arXiv:2212.04986](https://arxiv.org/pdf/2212.04986). Its stated dynamical-scale focus is respected.

[6] R. Krechetnikov and J. E. Marsden. *Dissipation-induced instabilities in finite dimensions*. Reviews of Modern Physics **79**, 519–553 (2007). [doi:10.1103/RevModPhys.79.519](https://doi.org/10.1103/RevModPhys.79.519). [Author manuscript](https://www.math.ualberta.ca/~rkrechet/files/publications/rmp2007.pdf).

[7] A. M. Bloch, P. S. Krishnaprasad, J. E. Marsden and T. S. Ratiu. *Dissipation induced instabilities*. Annales de l'Institut Henri Poincaré C, Analyse non linéaire **11**, 37–90 (1994). [doi:10.1016/S0294-1449(16)30196-2](https://doi.org/10.1016/S0294-1449(16)30196-2).

[8] M. Cheng, Z. Lin and Y. Wang. *Secular Instability and the Turning-Point Principle for Rigidly Rotating Viscous Stars*. Preprint, [arXiv:2609.10098v1](https://arxiv.org/abs/2609.10098), 9 September 2026. [Read mirror](https://borowiecki.dev/pdf/2609.10098). Relevant distinction: Section 2 assumes coercive damping; its no-gap statement concerns stiffness. This is a preprint, not a claimed journal publication.

[9] R. T. Tominaga, S. Inutsuka and S. Z. Takahashi. *On Secular Gravitational Instability in Vertically Stratified Disks*. Astrophysical Journal **953**, 60 (2023). [doi:10.3847/1538-4357/ace043](https://doi.org/10.3847/1538-4357/ace043). [arXiv:2303.15607](https://arxiv.org/abs/2303.15607). Used for the model-scope limitation; only the abstract and metadata were checked in this study.

[10] R. T. Tominaga, S. Inutsuka and S. Z. Takahashi. *Non-linear development of secular gravitational instability in protoplanetary disks*. Publications of the Astronomical Society of Japan **70**, 3 (2018). [doi:10.1093/pasj/psx143](https://doi.org/10.1093/pasj/psx143). [arXiv:1711.05948](https://arxiv.org/pdf/1711.05948). Its positive-pressure, no-diffusion, uniform-background benchmark supplies an additional model comparison; its nonlinear results are not claimed here.
