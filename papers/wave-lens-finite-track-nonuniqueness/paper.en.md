# Curvature and noise in nonlinear wave-optics lens certification

# Abstract

We study whether calibrated complex diffraction data certify a specified gravitational-lens potential among smooth two-dimensional nonnegative-density alternatives with the same total mass and exterior potential. For a fixed finite matched-frequency design that certifies an affine radial core, we prove a sharp joint law for a compactly perturbed reference $\psi_\epsilon=\psi_b+\epsilon\Phi$, with $\Phi(R)=R^2$ on a positive-density annulus. The anchored feasible-set radius in the normalized potential $L^2$ norm satisfies $\mathfrak R(\epsilon,\delta)\asymp |\epsilon|+\sqrt\delta$ for small curvature parameter and raw complex-data error, with all physical resources and the design fixed. The exact-data ambiguity is therefore linear in the reference departure, and the curvature/noise crossover occurs at $\delta\asymp\epsilon^2$. The lower bound follows from divided observation equations with an invertible limiting radial moment system, rather than an unquantified singular implicit-function argument. For every fixed nonzero quadratic curvature, we also prove that the square-root endpoint fails even with two entire positive finite frequency bands, regardless of their overlap. The new obstruction follows from simultaneous density of two quadratic-phase radial transforms and a physical nonlinear cancellation construction. Exact continuous-band anchored uniqueness may nevertheless persist. Finally, arbitrary finite source positions and deterministic finite adaptive protocols cannot exactly certify a physical polynomial-core nonaffine reference, even when all geometric image data at the queried source-strength pairs are supplied. These statements concern distinct acquisition contracts; they are not a global minimax theorem, a randomized lower bound or a detector-performance prediction.

# Main results and acquisition contracts

The scalar thin-lens model, $\Delta\psi=2\kappa$, is used throughout. All new lower-bound lenses have genuine smooth nonnegative compactly supported mass densities. Compact potential changes keep the total mass, exterior potential and common additive gauge exactly fixed. Source coordinates, positive strengths and frequencies, and complex amplitude/phase calibration are specified data. The comparison class contains arbitrary nonradial perturbations and is not a finite-dimensional parametric lens family.

| Result | Fixed data and model | Proved consequence |
| --- | --- | --- |
| A1, with explicit bounds A10 and A30–A32 | A finite certifying matched design, two distinct subcritical strengths, one source, fixed physical class | $\mathfrak R(\epsilon,\delta)\asymp |\epsilon|+\sqrt\delta$; constants are independent of small $\epsilon,\delta$, but depend on the design |
| QC | A fixed nonzero quadratic radial reference on a positive-density annulus; two different positive strengths; any two positive compact bands | Physical $h_n\to0$ in every preassigned finite $C^s$ norm with $\delta(h_n)/\|h_n\|_2^2\to0$; no uniform square-root endpoint on those continuous bands |
| GF2–GF3 | A physical nonaffine polynomial core and finitely many positive $(a,w,y)$ queries, including deterministic adaptive selection | A nontrivial exact same-transcript family with unchanged queried geometric image information; no design-uniform radius or randomized claim |

The first two results apply to one common family of references. Choose a compact radial cutoff $\Phi$ inside a positive-density disk, equal to $R^2$ on the perturbation annulus. For sufficiently small $|\epsilon|$, all references are physical. If additionally $a_2|\epsilon|\sup_B|\Phi'|\lt (1-a_2b)/2$, both radial delay maps are increasing on the entire disk. The inherited exact two-strength uniqueness theorem then applies to each reference. At $\epsilon=0$ the matched finite observations give a square-root certificate. At fixed nonzero $\epsilon$, the same finite design has ambiguity of order $|\epsilon|$, while the two entire bands identify the reference exactly but cannot satisfy that square-root endpoint. No discontinuity of the exact data maps is asserted; the changing property is their inverse certification behavior.

## Attribution and retained results

The finite convex secant certificate, original polynomial-phase finite-design ambiguity, compact physical potential identity, and exact two-strength anchored uniqueness are inherited and reproduced below. Convexity, exponential-polynomial independence, contraction mapping, Fourier uniqueness, Hahn–Banach separation and the strip maximum principle are established mathematical tools. The new claims are the matching joint physical curvature–noise law, the continuous-band quadratic-reference endpoint obstruction, and the stated extension of finite exact acquisition to arbitrary source positions and deterministic adaptive transcripts. The auxiliary quadratic-pullback argument is proved in full; no claim of a new general Phragmén–Lindelöf principle is made.

For physical context the formally published comparator is Choi, Jung, Lu and Takhistov, *Physical Review Letters* **133**, 101002 (2024), DOI [10.1103/PhysRevLett.133.101002](https://doi.org/10.1103/PhysRevLett.133.101002). Their diffractive discrimination concerns specified bare/dressed primordial-black-hole models. Our nonparametric, calibrated two-strength certification problem does not refute that parametric result and does not inherit its observing forecast. The nearest mathematical references and documented access limits are reproduced in the inherited bibliographies and in the accompanying source record. No absence of a search match is treated as global priority certification.

The quadratic-pullback lemma is related to Heisenberg uniqueness pairs. Huang and Yu [N1] study spectral support on the two coordinate axes and a sum of two one-variable Fourier transforms; their inspected classification uses absolutely continuous, generally noncompact spectra and two continuous bijective graphs. Our concrete lemma uses arbitrary finite compactly supported spectral measures and a local identity on one quadratic parameter curve. We prove the needed statement here rather than infer it by exchanging the support and zero-set roles. Reflection and dynamical arguments are established in [N2]; quadratic-surface/two-hyperplane uniqueness in [N3] provides further background. These mechanisms are not counted as new general methods. The contribution is their application to the continuous-band physical endpoint obstruction, together with the separate sharp joint radius theorem.

## Additional references and bibliographic correction

- [N1] Shanlin Huang and Jiaqi Yu. *Heisenberg uniqueness pairs and the wave equation*. Bulletin of the London Mathematical Society **57**(8), 2286–2310 (2025). DOI [10.1112/blms.70095](https://doi.org/10.1112/blms.70095). Author version: [arXiv:2311.15601](https://arxiv.org/abs/2311.15601), Theorems 1.3–1.4 and equations (2.1)–(2.2).
- [N2] Philippe Jaming and Karim Kellay. *A dynamical system approach to Heisenberg uniqueness pairs*. Journal d'Analyse Mathématique **134**, 273–301 (2018). DOI [10.1007/s11854-018-0010-6](https://doi.org/10.1007/s11854-018-0010-6).
- [N3] Karlheinz Gröchenig and Philippe Jaming. *The Cramér–Wold theorem on quadratic surfaces and Heisenberg uniqueness pairs*. Journal of the Institute of Mathematics of Jussieu **19**(1), 117–135 (2020). DOI [10.1017/S1474748017000457](https://doi.org/10.1017/S1474748017000457).
- [N4] K. Senthil Kumar, R. Thangadurai and M. Waldschmidt. *Liouville numbers and Schanuel's Conjecture*. Archiv der Mathematik **102**(1), 59–70 (2014). DOI [10.1007/s00013-013-0606-0](https://doi.org/10.1007/s00013-013-0606-0). Author version: [arXiv:1312.7154](https://arxiv.org/abs/1312.7154), Proposition 4(1). The one-variable statement says that exponentials of polynomials whose pairwise differences are nonconstant are linearly independent over the rational functions. The finite-source extension GF1 uses this established result after restriction to a suitable affine line; its multivariable formulation is a reduction, not a new general independence principle.


# Part I. New quantitative and structural results

## A sharp joint curvature–noise law for fixed finite lens certification

### 1. Main point and exact quantifiers

The inherited manuscript proved that every finite design has a nontrivial local fiber at a nonaffine polynomial radial reference, while a suitably matched finite design certifies an affine core exactly. It did not control how large the nonaffine fiber is when the reference approaches the affine one.

For a **fixed certifying matched design**, a fixed smooth physical reference family $\psi_\epsilon = \psi_b + \epsilon \Phi$, and fixed physical support/amplitude/regularity budgets, the anchored ambiguity radius satisfies

$$
 c\bigl(|\epsilon|+\sqrt\delta\bigr)
 \le \mathfrak R(\epsilon,\delta)
 \le C\bigl(|\epsilon|+\sqrt\delta\bigr)
 \qquad (|\epsilon|\le\epsilon_0,
          0\le\delta\le\delta_0).
 \tag{A1}
$$

Here $\delta$ is the maximum error in the **actual raw complex amplification samples**, not an error in free delay moments. Every lower-bound witness is a smooth nonnegative-density lens with the same total mass, exterior potential, and additive gauge as its reference. The sample design, supports, smoothness budget, and constants are fixed independently of $\epsilon,\delta$.

The equality-data case is $\mathfrak R(\epsilon,0) \asymp  |\epsilon|$. Thus the finite affine singleton fiber is unstable under nonaffinity, but the physical size of the ambiguity vanishes linearly with the nonaffine reference change. The noise crossover is $\delta \asymp  \epsilon^2$. This is an **anchored certification radius**, not an arbitrary-pair global minimax theorem. Constants may deteriorate with the fixed sampling design; no sample-count-uniform coefficient is claimed.

### 2. Physical class and fixed observations

Translate the known source to $y_0=0$ without loss of generality, put

$$
 R=|x|^2/2,\quad B=\{R\le R_*\},\quad
 d\mu=dx/(2\pi R_*),\quad R_*>0.
$$

Choose an actual global radial lens $\psi_b$ whose smooth compactly supported density is nonnegative and equals $b>0$ on a neighborhood of $B$. On $B$,

$$
 \psi_b=bR+c.
$$

Fix an annulus $0\lt A\lt B_0\lt R_*$ and a nonzero radial cutoff

$$
 \Phi\in C_c^\infty(\operatorname{int}B),
 \qquad \Phi(R)=R^2
 \quad\hbox{on a neighborhood of }[A,B_0].
 \tag{A2}
$$

The notation $B_0$ is a radial endpoint, distinct from the disk $B$. The cutoff is a smooth function of $R$, so it defines a smooth Cartesian function, including near the origin. It may vanish near the origin.

Let $\psi_\epsilon=\psi_b+\epsilon \Phi$. Choose an initial $\bar\epsilon>0$ so that

$$
 \bar\epsilon\,\|\Delta\Phi\|_\infty/2\le b/4.
 \tag{A3}
$$

Then all references $|\epsilon|\le \bar\epsilon$ are genuine physical lenses; their density is at least $3b/4$ on $B$. Compact potential perturbations preserve total mass and exterior potential exactly.

Fix an integer $s\ge 2$, and budgets $H,M>0$. At each reference define the candidate class

$$
 \mathcal C_\epsilon=\left\{h\in C_c^\infty(\operatorname{int}B):
 \|h\|_\infty\le H,\quad \|h\|_{C^s(\mathbb R^2)}\le M,
 \quad \kappa_\epsilon+\tfrac12\Delta h\ge0\right\}.
 \tag{A4}
$$

The same fixed disk and budgets apply at every $\epsilon$. Lower witnesses will in fact be supported in one fixed compact subset of the annulus.

Fix two strengths

$$
 0\lt a_1\lt a_2\lt 1/b,\quad r_i=1-a_i b>0,
 \quad\lambda_i=a_i/r_i,
 \quad d_\lambda=\lambda_2-\lambda_1>0.
$$

Choose distinct positive effective frequencies $k_1,...,k_n$ and real weights $\ell_1,...,\ell_n$ for which

$$
 \phi(t)=-\sum_{j=1}^n\frac{\ell_j}{k_j^2}
                   \cos(k_j(t-t_0)),\qquad
 0\lt m_\phi\le\phi''(t)\le M_\phi
 \quad(t\in J),
 \tag{A5}
$$

where $J$ is a fixed interval containing

$$
 R,\ R-\lambda_i v\quad
 (0\le R\le R_*,\ |v|\le H_{\rm tot}),
 \qquad H_{\rm tot}=H+\bar\epsilon\|\Phi\|_\infty.
$$

The inherited explicit finite-band interpolation construction produces such a design inside any fixed common open effective band; a single effective frequency suffices when its phase range is short. The **raw** samples are

$$
 (a_i,w_{ij}),\qquad w_{ij}=k_j/r_i,
 \qquad i=1,2,\quad 1\le j\le n.
 \tag{A6}
$$

Everything in (A2)–(A6) is fixed before $\epsilon$ and $\delta$ vary. Define

$$
 d_\epsilon(h)=\max_{i,j}
 \left|F_{\psi_\epsilon+h}(w_{ij},0;a_i)
             -F_{\psi_\epsilon}(w_{ij},0;a_i)\right|,
$$

$$
 \mathfrak R(\epsilon,\delta)=
 \sup\{\|h\|_{L^2(\mu)}:
              h\in\mathcal C_\epsilon,
              d_\epsilon(h)\le\delta\}.
 \tag{A7}
$$

The reference response and the source, phase, strength and frequency calibrations are known, exactly as in the inherited finite certificate. If both reference and candidate are measured, their two raw error bounds must be added before using $\delta$.

### 3. Explicit upper bound from the inherited finite certificate

For any total perturbation $v$ relative to $\psi_b$, set

$$
 \mathcal J(v)=\int_B\left\{
 \frac{\phi(R-\lambda_2v)-\phi(R)}{\lambda_2}
 -\frac{\phi(R-\lambda_1v)-\phi(R)}{\lambda_1}
 \right\}d\mu.
$$

The pointwise secant identity, already proved in the inherited manuscript, gives

$$
 c_J\|v\|_2^2\le\mathcal J(v)\le C_J\|v\|_2^2,
 \qquad c_J=m_\phi d_\lambda/2,
 \quad C_J=M_\phi d_\lambda/2.
 \tag{A8}
$$

It is a finite linear functional of the calibrated raw response differences. Therefore

$$
 |\mathcal J(\epsilon\Phi+h)-\mathcal J(\epsilon\Phi)|
 \le E\,d_\epsilon(h),
$$

$$
 E=\frac1{R_*}\sum_{j=1}^n\frac{|\ell_j|}{k_j^3}
             \left(\frac{r_1^2}{a_1}+\frac{r_2^2}{a_2}\right).
 \tag{A9}
$$

The raw normalization in (A9) is exactly the inherited formula (W10); no moment or extrapolation data have been added. For $h$ in (A7),

$$
 c_J\|\epsilon\Phi+h\|_2^2
 \le C_J\epsilon^2\|\Phi\|_2^2+E\delta.
$$

The triangle inequality and $\sqrt{x+y}\le \sqrt{x}+\sqrt{y}$ prove

$$
 \boxed{\quad
 \mathfrak R(\epsilon,\delta)
 \le\left(1+\sqrt{M_\phi/m_\phi}\right)
           \|\Phi\|_2|\epsilon|
       +\sqrt{\frac{2E}{m_\phi d_\lambda}}\,\sqrt\delta .
 \quad} \tag{A10}
$$

This proof applies to the full class (A4), including nonradial candidates. Positivity and smoothness are needed for the physical interpretation, not for this upper estimate.

For the inherited rational two-sample example $R_*=1,b=1/4,a_1=1,a_2=2,k=1$, provided the **total** amplitude is at most $1/16$, one has $m_\phi=23/32$, $M_\phi=1$, $d_\lambda=8/3$, $E=11/16$, so

$$
 \mathfrak R(\epsilon,\delta)
 \le(1+\sqrt{32/23})\|\Phi\|_2|\epsilon|
          +\sqrt{33\delta/46}.
 \tag{A11}
$$

### 4. Desingularized exact equations for the lower bound

The naive Gram inverse in inherited Theorem N1 becomes singular as $\epsilon$ tends to zero for a matched design. Dividing the *equations* by their known vanishing orders, rather than inverting that singular Gram matrix, produces a nonsingular limiting system.

Fix a smooth angular mode

$$
 u_0(R,\theta)=\chi(R)\cos\theta,
 \qquad 0\ne\chi\in C_c^\infty((A,B_0)).
 \tag{A12}
$$

All integrals in this section use $dR\,d\theta/(2\pi)$, unless explicitly stated otherwise. Put

$$
 \beta_{ij}=a_iw_{ij}=k_j\lambda_i,
 \qquad \beta_{2j}-\beta_{1j}=k_jd_\lambda>0.
$$

For a real smooth annular function $U$, define

$$
 L_j(\epsilon,U)=\int e^{ik_jR}
        \int_0^1 U\,e^{-i\epsilon\beta_{1j}(\Phi+tU)}dt,
 \tag{A13}
$$

$$
 C_j(\epsilon,U)=\int e^{ik_jR}
       \int_0^1\!\int_0^1
       U(\Phi+tU)
       e^{-i\epsilon(\beta_{1j}+q(\beta_{2j}-\beta_{1j}))
                       (\Phi+tU)}dq\,dt.
 \tag{A14}
$$

These are smooth, indeed analytic in every finite-dimensional parameterization, including at $\epsilon=0$. If

$$
 E_{ij}(\epsilon,U)=\int e^{ik_jR}
       \frac{e^{-i\epsilon\beta_{ij}(\Phi+U)}
                    -e^{-i\epsilon\beta_{ij}\Phi}}
            {-i\epsilon\beta_{ij}},
$$

with its removable value at zero, then exactly

$$
 E_{1j}=L_j,\qquad
 E_{2j}-E_{1j}=-i\epsilon(\beta_{2j}-\beta_{1j})C_j.
 \tag{A15}
$$

Hence, for $\epsilon\ne 0$, $L_j=C_j=0$ for all $j$ is equivalent to all raw differences for the physical perturbation $h=\epsilon U$ being zero. The raw factor relating $E_{ij}$ to the response is nonzero: with angular averaging as above,

$$
 F_{\psi_\epsilon+\epsilon U}-F_{\psi_\epsilon}
   =-\epsilon a_iw_{ij}^2e^{-ia_iw_{ij}c} E_{ij}.
 \tag{A16}
$$

At $\epsilon=0$, the limiting equations are

$$
 L_j(0,U)=\int e^{ik_jR}U,\qquad
 C_j(0,U)=\int e^{ik_jR}(\Phi U+U^2/2).
 \tag{A17}
$$

Their radial linearization at $U=0$ consists of the moments against

$$
 \cos(k_jR),\ \sin(k_jR),\ R^2\cos(k_jR),\ R^2\sin(k_jR),
 \quad j=1,\ldots,n.
 \tag{A18}
$$

#### Independence lemma

The $4n$ functions in (A18) are real-linearly independent on every nonempty open interval. To see this, convert any real relation into

$$
 \sum_{\omega\in\{\pm k_1,\ldots,\pm k_n\}}
                    (c_\omega+d_\omega z^2)e^{i\omega z}=0.
$$

The relation extends from an interval to the complex plane. Order the distinct real frequencies increasingly and set $z=it$, $t$ tending to positive infinity. Divide by the exponential belonging to the smallest frequency. Its polynomial coefficient tends to zero because every other term is a polynomial times an exponentially decaying factor. A nonzero polynomial cannot tend to zero on this ray. Thus that polynomial coefficient vanishes identically. Repeat for the remaining frequencies. Every coefficient is zero. This also proves the more general independence of polynomial coefficients multiplying exponentials at distinct linear frequencies.

#### A fixed nonsingular radial right inverse

List the functions (A18) in the same real-coordinate order used for $(L_j,C_j)$. Choose $\zeta\in C_c^\infty((A,B_0))$, nonnegative and strictly positive on one open interval, and define

$$
 G_{pq}=\int_A^{B_0}\zeta f_pf_q\,dR,
 \quad
 v_\ell(R)=\zeta(R)\sum_p(G^{-1})_{p\ell}f_p(R).
 \tag{A19}
$$

The independence lemma gives positive definiteness of $G$, and

$$
 \int f_p v_\ell\,dR=\delta_{p\ell}.
 \tag{A20}
$$

This Gram matrix is independent of $\epsilon$. Let

$$
 U(\tau,z)=\tau u_0+\sum_{\ell=1}^{4n}z_\ell v_\ell,
$$

and let $\mathcal F(\epsilon,\tau,z)$ be the vector of real and imaginary parts of all $L_j,C_j$. Its radial derivative in $z$ at $(\epsilon,\tau,z)=(0,0,0)$ is the identity, while its $\tau$ derivative is zero. The following bounds give an explicit parameter box; no unspecified qualitative IFT radius is needed.

### 5. A computable uniform contraction box

Let

$$
 P=\sup_{A\le R\le B_0}|\Phi(R)|,\quad
 \beta=\max_{i,j}\beta_{ij},\quad
 X_2=\frac12\int_A^{B_0}\chi(R)^2\,dR>0,
$$

$$
 B_1=\sum_\ell\int_A^{B_0}|v_\ell(R)|\,dR>0,
 \qquad B_\infty=\sup_R\sum_\ell|v_\ell(R)|>0.
$$

Choose

$$
 r_0=\min\{1,(8B_1)^{-1}\},\qquad
 e_0=\min\{1,[8\beta B_1(P+2)^2]^{-1}\},
 \tag{A21}
$$

$$
 A_0=\frac{X_2}{2}\,[1+\beta(P+2)],
$$

$$
 \tau_0=\min\left\{
       \frac{r_0}{2\|u_0\|_\infty},
       \sqrt{\frac{r_0}{4B_\infty A_0}},1\right\}>0.
 \tag{A22}
$$

For $|\epsilon|\le e_0$, $|\tau|\le \tau_0$, and $\|z\|_\infty\le 2A_0 \tau^2$, one has $\|U\|_\infty\le r_0$. Differentiation of (A13)–(A14) gives, for a radial variation $v$,

$$
 D_UL_j[v]=\int e^{ik_jR}
       e^{-i\epsilon\beta_{1j}(\Phi+U)}v,
$$

$$
 D_UC_j[v]=\int e^{ik_jR}(\Phi+U)
       \int_0^1e^{-i\epsilon(\beta_{1j}+q(\beta_{2j}-\beta_{1j}))
                                     (\Phi+U)}dq\,v.
 \tag{A23}
$$

Use $|e^{ix}-1|\le |x|$. Comparing these derivatives with (A20), their induced real $\ell_\infty$ matrix norm satisfies

$$
 \|D_z\mathcal F-I\|_{\infty\to\infty}
 \le B_1\left[r_0+|\epsilon|\beta(P+r_0+1)^2\right]
 \le\tfrac14\lt \tfrac12.
 \tag{A24}
$$

In the first row type the bound is $B_1 |\epsilon| \beta(P+r_0)$; in the second it is $B_1[r_0+|\epsilon| \beta(P+r_0)^2]$. The displayed common bound is deliberately looser.

At $z=0$, the first angular derivative at $\tau=0$ vanishes for every $\epsilon$. The second derivatives of $L_j$ and $C_j$ have moduli at most $|\epsilon| \beta$ and $1+|\epsilon| \beta(P+r_0)$, respectively, times the integrated squared direction. Taylor's integral remainder therefore gives

$$
 \|\mathcal F(\epsilon,\tau,0)\|_\infty
 \le A_0\tau^2. \tag{A25}
$$

For each $(\epsilon,\tau)$ in the box, the map

$$
 z\longmapsto z-\mathcal F(\epsilon,\tau,z)
$$

maps the closed ball $\|z\|_\infty\le 2A_0 \tau^2$ into itself and has Lipschitz constant at most $1/2$. Banach's contraction theorem gives a unique solution in this ball,

$$
 \mathcal F(\epsilon,\tau,z(\epsilon,\tau))=0,
 \qquad \|z(\epsilon,\tau)\|_\infty\le2A_0\tau^2.
 \tag{A26}
$$

The solution is smooth in the parameters on the interior, by the invertible Jacobian and ordinary local implicit-function theorem; uniqueness patches those local descriptions. It is even in $\tau$ because angular translation by $\pi$ reverses the angular mode and leaves every observation unchanged. Smoothness is not needed for the radius bound, but provides a true family.

### 6. Fixed physical budgets and the exact ambiguity lower bound

Set $\tau=\tau_0/2$, a single fixed positive number. All radial compensation functions and the angular mode are supported in a fixed compact annulus $K$. Write

$$
 U_\epsilon=\tau u_0+\sum_\ell z_\ell(\epsilon,\tau)v_\ell,
 \qquad h_\epsilon=\epsilon U_\epsilon.
 \tag{A27}
$$

For any actual Cartesian derivative norm of finite order $q$, define

$$
 C_q=\tau\|u_0\|_{C^q}
              +2A_0\tau^2\sum_\ell\|v_\ell\|_{C^q},
$$

and similarly

$$
 C_\Delta=\tau\|\Delta u_0\|_\infty
              +2A_0\tau^2\sum_\ell\|\Delta v_\ell\|_\infty.
$$

These are finite explicit constants for fixed smooth functions. Shrink $\epsilon_0$ to any positive number not exceeding

$$
 \bar\epsilon,\ e_0,\ H/C_0,\ M/C_s,
 \quad b/(2C_\Delta).
 \tag{A28}
$$

Then every $h_\epsilon$ is in (A4): it has the stated amplitude and $C^s$ bounds, and its density correction has magnitude at most $b/4$, while the reference has density at least $3b/4$. Hence the new density is at least $b/2$ on the perturbed region and unchanged elsewhere. Zero denominators in redundant bounds can be omitted; the relevant norms here are positive for nonzero compact functions.

Equations (A15)–(A16) prove exact equality of all $2n$ raw samples. Angular–radial orthogonality gives the exact inequality

$$
 \|h_\epsilon\|_{L^2(\mu)}^2
 =\epsilon^2\left[
    \tau^2\|u_0\|_{L^2(\mu)}^2
       +\left\|\sum_\ell z_\ell v_\ell\right\|_{L^2(\mu)}^2\right]
 \ge\epsilon^2\tau^2X_2/R_*.
 \tag{A29}
$$

Consequently

$$
 \boxed{\quad
 \mathfrak R(\epsilon,0)\ge
           c_{\rm curv}|\epsilon|,
 \qquad c_{\rm curv}=\tau\sqrt{X_2/R_*}>0.
 \quad} \tag{A30}
$$

All constants are obtained from finite integrals, a fixed positive-definite Gram matrix, and norms of fixed smooth functions. They are conservative; the theorem makes no numerical claim that the lower constant is favorable for a particular instrument.

The compact-potential identity

$$
 \frac1{2\pi}\int\Delta h(z)\log|x-z|\,dz=h(x),
 \qquad\int\Delta h=0
$$

shows that these density changes generate exactly the prescribed compact potential changes, with unchanged exterior field, total mass, and gauge. Thus (A30) is a physical ambiguity, not merely a signed delay-distribution or linearized kernel construction.

### 7. Matching square-root noise lower bound, uniform in the reference

Use the same nonzero mode $u_0=\chi(R)\cos(\theta)$, but now set $h=t u_0$ without radial compensation. The reference is radial, so the raw compact response difference is

$$
 D_{ij}(t)=\frac{w_{ij}}{2\pi i}e^{-ia_iw_{ij}c}
 \int e^{ik_jR-i\epsilon\beta_{ij}\Phi}
                 (e^{-i\beta_{ij}t u_0}-1)\,dx.
$$

Its first-order term integrates to zero in $\theta$. For real $x$,
$|e^{-ix}-1+ix|\le x^2/2$. Hence, uniformly for every permitted $\epsilon$,

$$
 |D_{ij}(t)|\le
 \frac{a_i^2w_{ij}^3}{4}
                \left(\int_A^{B_0}\chi^2\,dR\right)t^2.
 \tag{A31}
$$

Put

$$
 C_D=\max_{i,j}\frac{a_i^2w_{ij}^3}{4}
                    \int_A^{B_0}\chi^2\,dR>0.
$$

Choose a fixed $t_{\mathrm{noise}}>0$ so that

$$
 t_{\mathrm{noise}}\|u_0\|_\infty\le H,\quad
 t_{\mathrm{noise}}\|u_0\|_{C^s}\le M,\quad
 t_{\mathrm{noise}}\|\Delta u_0\|_\infty/2\le b/4.
$$

Then $t u_0$ is admissible for all $|t|\le t_{\mathrm{noise}}$ and all $|\epsilon|\le \epsilon_0$. Set $\delta_0=C_D t_{\mathrm{noise}}^2$. For $0\le \delta\le \delta_0$, take $t=\sqrt{\delta/C_D}$. This gives

$$
 \boxed{\quad
 \mathfrak R(\epsilon,\delta)\ge
       c_{\rm noise}\sqrt\delta,
 \qquad c_{\rm noise}=\sqrt{X_2/(R_*C_D)}>0.
 \quad} \tag{A32}
$$

Because the radius is nondecreasing in $\delta$, (A30) also remains a lower bound at every $\delta\ge 0$. Therefore

$$
 \mathfrak R(\epsilon,\delta)
 \ge\max\{c_{\rm curv}|\epsilon|,c_{\rm noise}\sqrt\delta\}
 \ge\tfrac12\min\{c_{\rm curv},c_{\rm noise}\}
                     (|\epsilon|+\sqrt\delta).
$$

Together with (A10), this proves (A1).

### 8. Precise consequences and boundaries

1. **Finite-data ambiguity has a proved physical scale.** At every small nonzero $\epsilon$, exact equality of the fixed matched finite observations leaves an ambiguity of order $|\epsilon|$, with all physical and regularity resources fixed. This closes a quantitative gap that the inherited arbitrary-design IFT did not address.
2. **Noise and model departure have a matched crossover.** When $\delta$ is much larger than $\epsilon^2$, the square-root noise term dominates. When it is much smaller, finite-data ambiguity of order $|\epsilon|$ remains even at infinite measurement precision for that fixed design.
3. **Exact continuum uniqueness can coexist.** If $\epsilon_0$ is further shrunk so that $\epsilon_0 a_2 \sup_{[0,R_*]}|\Phi'| \le  r_2/2$, then $1-a_i(b+\epsilon \Phi'(R)) \ge  r_2/2 > 0$ on the **whole disk**, including the cutoff region. The inherited two-strength open-band uniqueness theorem still certifies each radial reference exactly. Thus the finite versus continuum distinction now carries a nonzero quantitative scale. This does not supply a continuum noisy modulus.
4. **No uniform statement over growing designs.** $B_1,B_\infty$, the Gram inverse and hence the lower constant depend on the fixed finite design. As its size grows, the coefficient can tend to zero. The theorem does not prove a universal sample complexity or an instrument-level error floor independent of added samples.
5. **No global minimax upgrade.** The quantity (A7) is the radius of data close to a known reference response. Stability between arbitrary pairs remains a separate problem; the inherited bounded-window non-Hölder obstruction is not contradicted.
6. **No hidden acquisition change.** The two strengths, source location, exterior potential, phase and frequency calibrations remain known. No intensity-only, unknown-strength, uncalibrated or full Einstein-wave claim follows.

### 9. Attribution

The secant certificate and angular quadratic cancellation are inherited. The general contraction/implicit-function theorem and linear independence of exponential polynomials are classical tools. The new result is their exact desingularized combination: a matching, jointly quantified $|\epsilon|+\sqrt{\delta}$ physical ambiguity law for a fixed finite design at nonaffine references approaching an exactly certifiable affine one. The use of a Gram matrix **independent of epsilon**, with divided-difference equations (A13)–(A15), is what avoids merely restating the old qualitative small-radius IFT.



## Continuous-band endpoint instability at quadratic radial references

### 1. Precise claim

Let $R(x)=|x-y_0|^2/2$. Start from a genuine smooth radial lens potential $\psi_0$, whose density $\kappa_0=\Delta\psi_0/2$ is smooth, compactly supported and nonnegative. On a neighbourhood of a closed annulus, assume

$$
 \psi_0(x)=P(R(x)),\qquad
 P(r)=\epsilon r^2+b r+c,\qquad \epsilon\ne0,
$$

and suppose the density has a strictly positive margin on that annulus. Choose a nonempty open radial interval $J$ with compact closure in the annulus. All perturbations below can be supported in a single fixed compact subannulus of this annulus. Fix two distinct positive strengths $a_1,a_2$, and compact positive bands

$$
 I_i=[\omega_i^-,\omega_i^+],\qquad
 0\lt \omega_i^-\lt \omega_i^+\lt \infty,\quad i=1,2.
$$

The relative *raw complex* amplification is exactly

$$
 D_i(w;h)=\frac{w}{2\pi i}\int e^{iw(R-a_i\psi_0)}
                    (e^{-ia_iwh}-1)\,dx.
$$

Take a fixed disk $B=\{R\le R_*\}$ containing the annulus, define the probability measure $d\mu=dx/(2\pi R_*)$ on $B$, and write

$$
 Q(h)=\frac1{2\pi R_*}\int_B h^2\,dx,\qquad
 \delta(h)=\max_{i=1,2}\sup_{w\in I_i}|D_i(w;h)|.
$$

**Theorem QC.** For every preassigned finite $s\ge2$, there are nonzero, nonradial, smooth compactly supported potential differences $h_n$, all supported in one fixed compact annulus, such that

$$
 h_n\longrightarrow0\quad\hbox{in } C^s(\mathbb R^2),\qquad
 \frac{\delta(h_n)}{Q(h_n)}\longrightarrow0.
 \tag{QC1}
$$

Every $\psi_0+h_n$ is a genuine nonnegative smooth compact-density lens and has the same total mass, exterior potential and additive normalization as $\psi_0$. Thus no finite constant $C$, even one depending on this *fixed nonzero* $\epsilon$, the two strengths, and both bands, can make

$$
 Q(h)\le C\delta(h)
 \quad\hbox{or}\quad
 \|h\|_{L^2(\mu)}\le C\sqrt{\delta(h)}
 \tag{QC2}
$$

hold throughout any positive finite-$C^s$ neighbourhood in this physical class. The norm $\delta$ includes the whole continuum of both bands, not merely finitely many measurements. No assumption of band separation is needed.

The theorem does **not** supply a complete noise modulus, rule out every smaller Hölder exponent, or give an explicit lower-bound radius as a function of noise. It treats two strength channels at one known source, with the inherited phase, amplitude and exterior-field calibration assumptions.

### 2. A bounded periodic entire-function lemma

**Lemma QC-A.** Let $H$ be entire, with a nonzero real period $T$, and suppose

$$
 \log^+|H(z)|\le C_0(1+|z|^2),\qquad z\in\mathbb C.
 \tag{QA1}
$$

If $H$ is bounded on one complete vertical line, then it is constant.

*Proof.* Replace the period by its positive absolute value, and let the bounded vertical line be $\operatorname{Re}z=x_0$. By periodicity, the line $\operatorname{Re}z=x_0+T$ has the same bound. Let $M\ge1$ bound $|H|$ on both lines. Work in the strip $x_0\le x\le x_0+T$, and choose any $0\lt k\lt \pi/T$. The function

$$
 B_k(x,y)=\cos(k(x-x_0-T/2))\cosh(ky)
$$

is harmonic and strictly positive on the closed strip. In particular its cosine factor is at least $\cos(kT/2)>0$. For $\eta>0$, apply the maximum principle for subharmonic functions to

$$
 u_\eta(x,y)=\log|H(x+iy)|-\log M-\eta B_k(x,y)
$$

on the finite rectangle $[x_0,x_0+T]\times[-L,L]$. The vertical boundary values are nonpositive. By (QA1), the logarithmic growth on each horizontal side is $O(1+L^2)$, whereas $\eta B_k$ is at least $\eta\cos(kT/2)\cosh(kL)$. Thus the horizontal boundary values are also nonpositive once $L$ is large enough. Zeros of $H$ cause no problem because $\log|H|$ is subharmonic with value $-\infty$ there; alternatively one may use the standard subharmonic maximum principle with this upper-semicontinuous function.

For any fixed point of the strip, take a sufficiently large such rectangle to obtain $\log|H|\le\log M+\eta B_k$. Let $\eta\downarrow0$. Hence $|H|\le M$ on the strip, and periodicity gives the same bound on the whole plane. Liouville's theorem makes $H$ constant. $\square$

This proof is an explicit strip Phragmén–Lindelöf argument. The finite quadratic logarithmic growth is essential to this argument; boundedness on only one vertical line and periodicity alone would not suffice.

### 3. Rigidity of two quadratic pullbacks

Put

$$
 f_i(r)=r-a_iP(r)=-a_i\epsilon r^2+(1-a_i b)r-a_ic.
$$

Its reflection centre is

$$
 c_i=\frac{1-a_ib}{2a_i\epsilon}
     =\frac1{2a_i\epsilon}-\frac b{2\epsilon}.
 \tag{QA2}
$$

Since $a_1\ne a_2$, $c_1\ne c_2$. Let $g_i$ be Fourier transforms of finite complex measures with compact real support, so

$$
 g_i(z)=\int e^{iwz}\,d\nu_i(w),\qquad
 |g_i(t)|\le\|\nu_i\|_{\rm TV}\quad(t\in\mathbb R).
$$

Suppose

$$
 g_1(f_1(r))+g_2(f_2(r))=0
 \tag{QA3}
$$

on any nonempty open real interval. Each side is entire in $r$, so the identity holds for all complex $r$. Define $H(z)=g_1(f_1(z))=-g_2(f_2(z))$. Since $f_i(2c_i-z)=f_i(z)$, the function $H$ is invariant under both reflections. Their composition makes it periodic with nonzero real period

$$
 T_0=2(c_2-c_1)
     =\frac1\epsilon\left(\frac1{a_2}-\frac1{a_1}\right).
 \tag{QA4}
$$

If the supports of $\nu_i$ lie in $[-\Omega,\Omega]$, then

$$
 |H(z)|\le\|\nu_1\|_{\rm TV}
      \exp(\Omega |\operatorname{Im}f_1(z)|)
 \le C\exp(C'(1+|z|^2)).
$$

Moreover $f_1(c_1+iy)=f_1(c_1)+a_1\epsilon y^2$ is real for every real $y$. Therefore $H$ is bounded by $\|\nu_1\|_{\rm TV}$ on that complete vertical line. Lemma QC-A makes $H$ constant. Each nonconstant complex quadratic is onto $\mathbb C$, so each $g_i$ is constant.

In particular, if the measures $\nu_i$ have support avoiding zero, the constants and the measures both vanish. To see this without any support-at-zero ambiguity, if $g_i\equiv C_i$, the compact measure $\nu_i-C_i\delta_0$ has zero Fourier transform. All its moments vanish by differentiation at zero. Polynomials are uniformly dense in continuous functions on a real compact interval containing its support, so the measure vanishes. The stipulated lack of mass at zero then gives $C_i=0$ and $\nu_i=0$.

**Lemma QC-B.** For distinct positive strengths and a nonzero quadratic coefficient, (QA3) forces both such $g_i$ to be constant; if their spectral supports avoid zero, both are zero.

### 4. Dense simultaneous radial linearization, with real duality

Consider the real-linear operator

$$
 \mathcal L:C_c^\infty(J;\mathbb R)\longrightarrow
 X:=C(I_1;\mathbb C)\times C(I_2;\mathbb C),
$$

where $X$ is regarded as a real Banach space with the maximum sup norm, and

$$
 (\mathcal L_i v)(w)=\int_J e^{iwf_i(r)}v(r)\,dr.
 \tag{QA5}
$$

**Lemma QC-C.** The image of $\mathcal L$ is dense in $X$.

*Proof.* Suppose a continuous real-linear functional $\ell$ on $X$ annihilates its image. Applying the real Riesz representation theorem to real and imaginary parts, there are finite signed real measures $\alpha_i,\beta_i$ on $I_i$ such that

$$
 \ell(z_1,z_2)=\sum_i\left(\int\operatorname{Re}z_i\,d\alpha_i
                           +\int\operatorname{Im}z_i\,d\beta_i\right)
                    =\operatorname{Re}\sum_i\int z_i\,d\mu_i,
$$

where $\mu_i=\alpha_i-i\beta_i$. Fubini's theorem is applicable to these compact integrals and finite measures. Thus annihilation of all real test functions $v\in C_c^\infty(J)$ gives

$$
 \operatorname{Re}\sum_i\int_{I_i}e^{iwf_i(r)}\,d\mu_i(w)=0
 \quad(r\in J).
$$

The function is continuous, so distributional vanishing is pointwise. Define the entire functions

$$
 g_i(z)=\frac12\int_{I_i}e^{iwz}\,d\mu_i(w)
       +\frac12\int_{I_i}e^{-iwz}\,d\overline{\mu_i}(w).
 \tag{QA6}
$$

For real $z$, this equals $\operatorname{Re}\int e^{iwz}d\mu_i$. Its spectral measure is the sum of $\mu_i/2$ on $I_i$ and the reflected conjugate $\overline{\mu_i}/2$ on $-I_i$. These supports are disjoint and both avoid zero. Equation (QA3) now holds. Lemma QC-B yields $g_i\equiv0$ and a zero spectral measure; restriction to the positive band gives $\mu_i=0$. Consequently $\alpha_i=\beta_i=0$, and $\ell=0$.

If the image were not dense, the Hahn–Banach separation theorem would provide a nonzero annihilating continuous real-linear functional. None exists, so the image is dense. $\square$

No complex-valued radial perturbation is used. The reflected negative frequencies in (QA6) arise solely from the real dual of complex observations; the physical measured bands remain strictly positive. The smooth test functions can be restricted to any chosen smaller nonempty interval with compact closure in the positive-density annulus, hence the support region is fixed in advance.

### 5. Nonlinear, physical second-order cancellation

Fix a nonzero real $\chi\in C_c^\infty(J)$, and put

$$
 u(R,\theta)=\chi(R)\cos\theta.
$$

It is a globally smooth planar function because its support stays away from the origin. For radial $v\in C_c^\infty(J;\mathbb R)$, take

$$
 h_{t,v}=t u+t^2v(R).
 \tag{QA7}
$$

Use the exact normalized residual

$$
 \mathcal M_i(w;h)=\frac1{-ia_iw}\int_J e^{iwf_i(R)}
       \left\langle e^{-ia_iwh(R,\theta)}-1\right\rangle_\theta\,dR.
$$

Here $\langle\cdot\rangle_\theta$ is normalized angular average. The residual obeys the exact raw relation

$$
 D_i(w;h)=-a_iw^2\mathcal M_i(w;h).
 \tag{QA8}
$$

Define the continuous target

$$
 B_i(w)=-\frac{ia_iw}{4}
              \int_J e^{iwf_i(R)}\chi(R)^2\,dR.
 \tag{QA9}
$$

For any $\eta_n\downarrow0$, Lemma QC-C provides real $v_n\in C_c^\infty(J)$ with

$$
 \max_i\sup_{w\in I_i}|(\mathcal L_i v_n)(w)+B_i(w)|\le\eta_n.
 \tag{QA10}
$$

For completeness, set $z=a_iw$, let $Z=\max_{i,w\in I_i}a_iw$, and write $V=v_n$. For real $h$,

$$
 \left|\frac{e^{-izh}-1}{-iz}-h+\frac{iz}{2}h^2\right|
 \le\frac{z^2}{6}|h|^3.
 \tag{QA11}
$$

The elementary angular identities are

$$
 \langle h_{t,V}\rangle=t^2V,\qquad
 \langle h_{t,V}^2\rangle=\frac{t^2\chi^2}{2}+t^4V^2.
$$

Therefore, uniformly in both bands,

$$
 \mathcal M_i(w;h_{t,V})
   =t^2\big[(\mathcal L_iV)(w)+B_i(w)\big]
     -\frac{ia_iwt^4}{2}\int_J e^{iwf_i(R)}V(R)^2\,dR
     +\mathcal R_i,
$$

with the explicit bound

$$
 |\mathcal R_i|\le\frac{Z^2|J|}{6}t^3
                      (\|u\|_\infty+t\|V\|_\infty)^3
 \quad(t>0).
 \tag{QA12}
$$

Choose $\eta_n=1/n$. For each $n$, choose $t_n>0$ so small that

$$
 t_n\le\frac1n,\quad
 t_n\|v_n(R(\cdot))\|_{C^s(\mathbb R^2)}\le\frac1n,\quad
 t_n\|v_n\|_{L^2(J)}\le\frac1n.
 \tag{QA13}
$$

All norms here are finite; the radial functions extend smoothly by zero. The middle condition includes the sup norm. Additional fixed amplitude, finite-regularity and positive-density proximity budgets can be enforced by decreasing $t_n$ further; this cannot spoil (QA13). Put $h_n=h_{t_n,v_n}$. Then

$$
 \frac{\max_i\|\mathcal M_i(\cdot;h_n)\|_\infty}{t_n^2}
 \le\frac1n+\frac{Z}{2n^2}
       +\frac{Z^2|J|}{6n}(\|u\|_\infty+1/n)^3
 \longrightarrow0.
 \tag{QA14}
$$

The angular/radial cross term in $Q$ vanishes exactly, so

$$
 Q(h_n)=\frac{t_n^2}{2R_*}\int_J\chi^2\,dR
                +\frac{t_n^4}{R_*}\int_Jv_n^2\,dR
 \ge c_\chi t_n^2,
 \qquad c_\chi>0.
 \tag{QA15}
$$

Equations (QA8), (QA14) and (QA15) prove $\delta(h_n)/Q(h_n)\to0$. The nonzero angular component makes each $h_n$ nonradial and nonzero.

Finally,

$$
 \|h_n\|_{C^s}\le t_n\|u\|_{C^s}
       +t_n^2\|v_n(R(\cdot))\|_{C^s}
 \le\|u\|_{C^s}/n+1/n^2\longrightarrow0.
$$

Choose the underlying interval $J$ with closure in a compact positive-density annulus $K$, and put $\kappa_*=\min_K\kappa_0>0$. By shrinking the $t_n$'s if necessary, ensure $\|\Delta h_n\|_\infty\le\kappa_*$. Then $\kappa_0+\Delta h_n/2\ge\kappa_*/2$ on $K$, and the density is unchanged elsewhere. Compact support and the identity

$$
 \frac1{2\pi}\int\Delta h_n(z)\log|x-z|\,dz=h_n(x),
 \qquad \int\Delta h_n=0,
$$

preserve the same exterior potential, gauge and total mass. This completes Theorem QC.

### 6. Exact uniqueness and an arbitrarily small curvature change

The theorem can be combined with the *already proved* common-exterior family in inherited Part I §7.7:

$$
 \psi_\epsilon=\psi_b+\epsilon\chi_0(R)R^2,
$$

where $\psi_b=bR+c$ on a larger positive-density core, and $\chi_0=1$ on the research disk. All sufficiently small $\epsilon$ give legitimate common-exterior, common-mass lenses. Fix $0\lt a_1\lt a_2\lt 1/b$. Under the inherited additional smallness condition

$$
 |\epsilon|\le\frac{1-a_2b}{4a_2R_*},
$$

both $f_i'>0$ on the research disk. Inherited two-strength anchored uniqueness therefore still holds for exact continuous-band data, for every such fixed nonzero $\epsilon$.

For the same fixed bands that admit the affine matched-frequency certificate at $\epsilon=0$, the conclusions are now:

1. At zero curvature, the inherited finite certificate gives $Q\le C\delta$.
2. At every sufficiently small fixed nonzero curvature, the new theorem gives $\delta/Q\to0$ along genuine physical alternatives, even using both entire bands.
3. Exact equality on both open bands nevertheless still forces equality to that same quadratic reference, by inherited exact uniqueness.

The new content is the continuous-data endpoint failure and its quadratic-pullback rigidity/density mechanism. Common-exterior realization, the exact uniqueness theorem, and the finite-data IFT construction are inherited and must retain that attribution.

### 7. Scope and limits

- Real rather than complex perturbations: addressed by the real Riesz dual and reflected-conjugate spectral measures.
- Finite signed measures rather than finitely many frequencies: the annihilator argument explicitly allows arbitrary finite measures supported on the bands.
- No hidden zero-frequency sample: positive bands and their reflected negative copies avoid zero, which kills the constant entire-function exception.
- The strip argument is given with an explicit harmonic barrier and quadratic growth control; it does not invoke an unrestricted Phragmén–Lindelöf principle.
- The nonlinear data are the actual compact raw response, related by (QA8), with no Born approximation substituted for equality.
- Physical positivity and all finite regularity budgets are enforced after the approximation functions are chosen, by a diagonal small-amplitude choice.
- The radial approximants can have very large norms. Hence (QC1) is an endpoint obstruction, **not** a noise-dependent minimax lower rate or an explicit observational cost theorem.
- No claim is made for arbitrary nonpolynomial anchors, more than two strength channels, multiple source positions, uncalibrated waveforms, or intensity-only observations.



## General finite waveform protocols at polynomial-core lenses

### Relation to the inherited paper

This extends Theorem N1 of the inherited finite-band manuscript. The finite-dimensional submersion mechanism and independence of polynomial exponentials are inherited tools; neither is claimed as a new general principle. The added scope is arbitrary source positions, exact preservation of geometric image information at the queried source-strength pairs, and deterministic adaptive acquisition. This note makes no uniform quantitative radius claim and no randomized minimax claim.

### GF1. Independence on a physical patch

Let y₀∈ℝ², R(x)=|x−y₀|²/2, and let a genuine smooth lens ψ₀ have ψ₀(x)=P(R(x)) on a nonempty open annulus A, where P is a real polynomial of degree d≥2 and the physical density κ₀ is strictly positive there. The global nonnegative compactly supported density, common potential gauge and logarithmic far field are assumptions; local Poisson positivity alone is not used as an extension theorem.

Consider a finite list of distinct triples (aⱼ,wⱼ,yⱼ), with aⱼ,wⱼ>0 and yⱼ∈ℝ². Define the real polynomial phases

$$
q_j(x)=w_j|x-y_j|^2/2-a_jw_jP(R(x)).
$$

For signed indices (s,j),(t,k), s,t∈{−1,1}, the difference sqⱼ−tqₖ is constant only if the signed indices and the observation triples coincide. Indeed its homogeneous term of degree 2d first forces saⱼwⱼ=taₖwₖ; the remaining quadratic term then forces swⱼ=twₖ. Positivity gives s=t and wⱼ=wₖ, hence aⱼ=aₖ. The remaining linear term forces yⱼ=yₖ. Thus all 2m signed phases have pairwise nonconstant differences.

The functions cos qⱼ,sin qⱼ are real-linearly independent on every nonempty open subset U⊂A. To prove this, for each nonconstant signed-phase difference take its highest nonzero homogeneous component H. Choose a real vector v avoiding the zero sets of the finitely many nonzero H; the product of these polynomials is nonzero, so such v exists. For any x₀∈U, every difference restricted to x=x₀+tv remains a nonconstant real polynomial in t. A putative relation on U restricts to an interval of this line. Expanding sine and cosine gives a relation among the 2m scalar polynomial exponentials. The inherited Lemma N2, including its explicit complex-ray proof, forces all coefficients to vanish. This proves the local independence without a genericity assumption on the observation triples.

### GF2. A complete smooth exact family for arbitrary finite source positions

Fix any finite s≥2 and any positive finite Cˢ proximity budget. There exist a fixed compact K⊂A and a smooth, nonconstant family ψₜ=ψ₀+hₜ, hₜ∈C∞_c(K), $|t|\lt t_*$, with h₀=0, such that for every listed triple

$$
F_{\psi_t}(w_j,y_j;a_j)=F_{\psi_0}(w_j,y_j;a_j).
$$

All densities κₜ=κ₀+Δhₜ/2 are smooth, nonnegative and compactly supported; all have the same total mass, exterior potential and additive normalization. The family tends to ψ₀ in Cˢ and can fit the chosen proximity budget. It also preserves all geometric images, their delays and complete local potential jets at every queried source-strength pair (aⱼ,yⱼ).

#### Choice of a support avoiding the images

Inside A, the lens equation for the jth source-strength pair is the polynomial vector equation

$$
L_j(x):=x-y_j-a_jP'(R(x))(x-y_0)=0.
$$

Because d≥2, this polynomial vector is not identically zero on any open set. Its zero set is closed with empty interior. A finite union of these zero sets has empty interior (equivalently use the nonzero product of nonzero coordinate polynomials). Choose a ball U with compact closure inside A and disjoint from this union. By compactness, each |Lⱼ| has a positive lower bound on closure U. Also κ₀ has a strictly positive lower bound there.

Choose disjoint balls U₀,U₁ with closures in U and a nonzero smooth real bump b₀ supported in U₀. Write f₂ⱼ₋₁=cos qⱼ, f₂ⱼ=sin qⱼ. Choose a nonnegative cutoff ζ∈C∞_c(U₁) positive on an open ball. By GF1 the matrix

$$
G_{k\ell}=\int\zeta f_kf_\ell\,dx
$$

is positive definite. Define vℓ=ζ∑ᵣ(G⁻¹)ᵣℓ fᵣ. Then vℓ∈C∞_c(U₁) and ∫fₖvℓ=δₖℓ. Let L(h) be the vector with components ∫fₖh. Put

$$
u=b_0-\sum_{\ell=1}^{2m}L(b_0)_\ell v_\ell .
$$

Thus L(u)=0 and u=b₀ on U₀, so u is nonzero.

#### Exact compensation, rather than a linearized null vector

For compact real h define

$$
\mathcal M_j(h)=\frac{1}{-ia_jw_j}\int e^{iq_j(x)}(e^{-ia_jw_jh(x)}-1)\,dx.
$$

The actual raw difference satisfies

$$
D_j(h)=-\frac{a_jw_j^2}{2\pi}\mathcal M_j(h),
\qquad D\mathcal M_j(0)[h]=\int e^{iq_j(x)}h(x)\,dx.
$$

Consequently the map consisting of the real and imaginary parts of Mⱼ(tu+∑zℓvℓ) is smooth, vanishes at (0,0), has identity z-Jacobian there and zero t-derivative there. The finite-dimensional implicit function theorem gives a smooth z(t), with z(0)=z′(0)=0 and z(t)=O(t²), for which all raw residuals vanish exactly. Set hₜ=tu+∑zℓ(t)vℓ. On U₀ it is exactly t b₀, so hₜ≠0 for t≠0, and the parameterized family is injective. For any fixed finite s, the finite collection of smooth basis functions yields ||hₜ||Cˢ≤Cₛ|t| for small |t|.

#### Physical and geometric verification

Shrink t* so that ||Δhₜ||∞ is smaller than the positive density margin on U. The new density is then positive on K and unchanged elsewhere. The compact-potential identity

$$
\frac{1}{2\pi}\int\Delta h_t(z)\log|x-z|\,dz=h_t(x),
\qquad \int\Delta h_t=0
$$

proves the common mass, exterior field and gauge statements under Δψ=2κ. It is the same physical identity already proved in the inherited paper.

Shrink t* further so that aⱼ||∇hₜ||∞ is less than half the positive lower bound of |Lⱼ| on closure U, simultaneously for all j. Neither lens then has an image of any queried source in closure U. Outside K, hₜ vanishes locally; in particular at every image, since K⊂U and U contains none. The lens equation, delays and all local derivatives at every image are therefore identical. This also covers degenerate images and image continua outside U; no finiteness-of-images assumption has been introduced.

Repeated triples are removed before the construction. If the list is empty, any sufficiently small nonzero physical compact perturbation suffices. The family radius and support may depend on the finite list; GF2 provides no design-uniform lower radius.

### GF3. Deterministic adaptive finite acquisition cannot certify such a reference

Consider a deterministic procedure whose queries are positive (a,w,y) triples. At every stage it may choose the next triple, or decide to stop, as an arbitrary function of its previous exact transcript. It may also obtain the complete geometric image data at the finitely many queried source-strength pairs. No continuity or differentiability of the selection or stopping rule is assumed. Suppose the procedure terminates after a finite number m of queries when run on the above polynomial-core reference ψ₀.

There is a different admissible lens ψₜ, in any specified finite Cˢ neighborhood of ψ₀ and with the same mass and exterior potential, on which the procedure has exactly the same entire transcript and stops with exactly the same output.

Proof. If m=0, the initial empty transcript already determines stopping and the output; any nonzero sufficiently small physical compact perturbation has the same empty transcript. For m>0, run the procedure on ψ₀, obtaining its actual finite list of queries. Apply GF2 to this list. The first observation and geometric data coincide. Determinism therefore selects the same second query, whose data also coincide. Induction gives the identical transcript through query m, and the identical stopping decision and output. The alternative is one fixed lens for this full deterministic run, not an alternative changing after each query. This proof does not use continuity of the query map. ∎

This is an anchored impossibility of finite exact certification, not a uniform-error lower bound. The alternative depends on the reference and on the procedure's baseline transcript. For a randomized procedure one may condition on a seed and obtain a seed-dependent alternative, but this does not establish a single alternative hard for the randomized experiment, a distributional lower bound, or a randomized minimax result. Unbounded or truly continuum observations are also outside this finite stopping statement.

### Interpretation alongside the main quantitative results

GF2–GF3 prevent a finite number of extra source positions or deterministic adaptive waveform queries from repairing the exact singleton-fiber property at a polynomial-core nonaffine reference. The matched-design theorem in the companion new note separately supplies a quantitative anchored ambiguity scale near an affine reference; its constants are fixed-design constants and are not claimed uniform over the protocols in GF3. The continuous-band endpoint theorem has its own two-strength, fixed-source acquisition contract. These regimes must remain distinct.


# Part II. Complete retained proofs

The following appendices reproduce the scientific bodies of the preceding manuscripts. Their section numbers, equation tags and attributions remain local to each appendix. Statements there describing a question as unresolved refer to that predecessor; the new results above supersede only the explicitly identified gaps. No earlier result is counted again as a new contribution. Front matter is removed, heading levels are adjusted and strict less-than signs are rendered using the equivalent TeX command to prevent their interpretation as document markup. The mathematical bodies are otherwise preserved. The full text of both original predecessors is included, so references [P1] and [P2] have their proofs within this complete manuscript.


# Appendix A. Inherited finite-band and strength-diverse results

## Part I. Finite-band certification and its obstructions

### Abstract

We consider calibrated complex wave-optics amplification responses at one known source position, relative to specified physical radial lens references. The competing potentials are arbitrary smooth two-dimensional perturbations with fixed support, amplitude and finite regularity bounds, nonnegative mass density, unchanged total mass and unchanged exterior field. For a uniform-density core and two subcritical strengths, the effective frequency is the measured frequency multiplied by the corresponding radial-delay slope. If the effective bands have an open overlap, finitely many deliberately matched positive-frequency samples control the squared potential error linearly in raw response error, with explicit coefficients. In a short-delay regime, two complex samples suffice. Strictly separated effective bands do not support this square-root endpoint even with continuum data, although every smaller Hölder exponent remains possible. Every finite design with distinct effective frequencies has exact physical ambiguity, and a near-matching bound gives an error of order square-root noise plus known frequency mismatch. Beyond the affine core, we prove that every finite positive strength-frequency design has exact physical ambiguity at any admissible nonaffine polynomial radial reference. Such references can be arbitrarily close to a uniform core, with the same mass and exterior field, while retaining two-open-band exact uniqueness. Thus finite-sample certification itself is not stable under these smooth changes of the reference. Endpoint contact, nonpolynomial radial profiles and exact continuum noise moduli remain incompletely classified. Established convexity, extrapolation, exponential independence and implicit-function tools are credited. These results do not forecast detector performance or solve arbitrary-pair reconstruction.

### 1. Question, assumptions and relation to earlier results

A spectrum can distinguish selected lens models without identifying every admissible two-dimensional potential. Existing wave-optics studies make this distinction in different ways. Savastano et al. [S7] discuss general inversion versus symmetry-restricted recovery. Meena [S8] and Chen et al. [S9] analyze degeneracies and calibration transformations. Choi et al. [S10] connect diffraction to discrimination between bare and dressed primordial black holes and to detector-weighted mismatch. None of these claims licenses treating phase, amplitude, source position, exterior potential or lensing strength as known when they are actually nuisance parameters.

Here those quantities are specified assumptions. The observations are raw complex *amplification differences* in the normalization below. If both reference and candidate responses are estimated, the declared measurement error must cover both estimates. We do not assume that a single astronomical source can be assigned arbitrary redshifts or that two strength channels are experimentally available. A known support and amplitude bound is part of the deterministic candidate class. The candidate itself need not be radial, monotone or described by finitely many parameters.

The previous companion, reproduced in Part II without changing its mathematical claims, already proves exact ambiguity-fiber classifications, finite-track criteria, two-strength radial-reference uniqueness, a Wasserstein certificate, an exact uniform-core moment identity and a low-frequency error estimate. Its further predecessors [P1,P2] are retained at their original fixed versions. In particular, two-strength exact uniqueness, the angular perturbation giving second-order response, and the two-moment algebra are inherited. The present question is different and concrete: what can be certified directly from noisy data on fixed strictly positive bands, and what acquisition geometry prevents it?

For an affine reference, the two channels reduce to characteristic phases $R-\lambda_i h$. At a common effective frequency, an exactly observable convex secant gap is available. A finite bandpass trigonometric polynomial can have positive curvature on the entire known delay range. Its curvature approximation causes a relative distortion of the actual squared error, rather than an additive bias independent of the unknown. On separated bands a compactly supported radial second-order correction can instead approximate different cancellation multipliers. This correction destroys the endpoint estimate while respecting the same physical constraints. For generic finite unmatched designs, a finite-dimensional implicit function theorem strengthens small response to exact equality.

The finite-data possibility has a separate structural boundary. For any nonaffine real polynomial radial profile on a positive-density annulus, the signed observation phases are distinct nonconstant polynomial phases. Their exponential functions are independent, making the radial measurement Jacobian surjective for every finite design. Exact nonlinear compensation of an angular perturbation then produces nontrivial physical alternatives. A compact quadratic perturbation of the reference gives this obstruction arbitrarily close to an affine core, with common exterior field and mass. Two open-frequency-band measurements can still identify the same nonaffine reference. This distinguishes exceptional finite certification from continuum uniqueness without discarding the uniform-core results or extending them to a profile they do not cover.

These tools have substantial prior art. Isaev–Novikov [S1] and Batenkov–Demanet–Mhaskar [S2] establish Fourier continuation and extrapolation results under their respective data models. Azaïs–de Castro–Gamboa [S4] and García et al. [S5] use quadratic-isolation certificates to turn noisy moments into geometric error bounds; Schiebinger–Robeva–Recht [S6] prove finite-measurement identification for specified positive atomic objects. Karmakar–Jordan [S12] and Ferreira–Kempf [S13] document bandlimited approximation and its coefficient/energy costs. We do not claim these principles, or square-root stability as a general phenomenon, to be new. The candidate increment is the explicit matched-versus-separated acquisition law, its support-preserving realization by genuine smooth lens densities, and its finite-design consequence for this nonlinear observable.

#### 1.1. Main conclusions and quantifiers

Write $r_i=1-a_i b$, $K_i=r_iI_i$, and $Q=\|\psi-\psi_0\|_{L^2(\mu)}^2$. The first three rows below assume $0\lt a_1\lt a_2\lt 1/b$. The full statements and proofs follow.

| Acquisition regime | Data and conclusion | Exact scope |
|---|---|---|
| Open overlap of effective bands | A fixed finite paired subset gives $Q\le C\delta$; an explicit observable gives a two-sided relative-error certificate | Entire bounded nonradial candidate class; constant computable, possibly very large |
| Strict separation of effective bands | A physical sequence has $\delta(h_n)/Q(h_n)\to0$; every $\alpha\lt 1/2$ still gives $\|h\|_2\le C_\alpha\delta^\alpha$ | Same fixed support, amplitude and any prescribed finite $C^s$ class; full band data in the obstruction |
| Finite effective frequencies all distinct | Nonzero physical $h_t\to0$ give exactly the reference data | Any fixed finite number of acquisitions, including more than two strengths |
| Known near-matching errors bounded by $\rho$ | $\|h\|_2\le C\sqrt\delta+C'\rho$ for fixed design | Actual frequencies, phase and strengths are still calibrated |
| One common effective frequency $k$ and delay half-width $T$ with $kT\lt \pi/2$ | One complex sample per strength suffices | Includes a sufficient case of endpoint contact; no general contact classification |
| Any admissible nonaffine polynomial radial anchor on a positive-density annulus | Every finite positive strength-frequency design has exact nontrivial physical alternatives | Includes arbitrarily small common-exterior perturbations of affine cores; two-open-band uniqueness can persist |

The upper construction applies to arbitrary probability spaces carrying bounded real variables $R,h$; no radial density law is used in its convex secant step. The physical lower constructions in Section 4 exploit the radial/angular product coordinates of a uniform lens core. Section 7 instead starts from an explicitly specified nonaffine physical radial reference and proves a separate finite-design obstruction. This identifies the reusable mathematical mechanisms without claiming that every optical inverse problem or every radial baseline meets the certificate hypotheses.

#### 1.2. What is not being claimed

This paper studies inverse images of specified references. It does not give injectivity between every pair of nearby nonradial lenses, and does not contradict the inherited arbitrary-pair bounded-window instability. It does not establish a full minimax risk, a sharp logarithmic correction, a classification of every repeated-frequency design for affine cores, or robustness to unknown phase, source parameters, strength calibration or exterior mass. Its noisy finite-band upper certificate still assumes an exact uniform core; Section 7 supplies a new finite-sampling obstruction for nonaffine polynomial radial references, not an unproved general noisy certificate. Open overlap and positive separation are two open parameter regimes; their boundary is treated only through a stated sufficient condition.

### 2. Physical model, observations and fixed candidate classes

Use the two-dimensional thin-lens convention
$$
 \Delta\psi=2\kappa,\qquad
 \psi(x)=\frac1\pi\int\kappa(z)\log|x-z|\,dz+C,\qquad
 \kappa\in C_c^\infty(\mathbb R^2),\quad\kappa\ge0.
$$
The additive gauge is common. For $a,w>0$,
$$
 F_\psi(w,y;a)=\frac{w}{2\pi i}\operatorname{Os}
 \int e^{iw(|x-y|^2/2-a\psi(x))}\,dx .
$$
Individual oscillatory integrals use a common convention. Only their compact difference is needed: if $h=\psi-\psi_0$ is compactly supported, then
$$
 D(w,y;a)=\frac{w}{2\pi i}
 \int e^{iw(|x-y|^2/2-a\psi_0(x))}
                (e^{-iwa h(x)}-1)\,dx .
$$
This is an ordinary integral over a fixed compact set. Thus all differentiations and analytic continuations used below can be justified by domination on compact parameter sets; no differentiation of an unregularized individual Fresnel integral is needed.

#### 2.1. One fixed physical class and one measurement norm

Let $R(x)=|x-y_0|^2/2$, $B=\{R\le R_*\}$, $d\mu=dx/(2\pi R_*)$, and let the baseline potential satisfy $\psi_0=bR+c$ on a neighborhood of $B$, where $b>0$. Fix once and for all an annulus $A=\{r_-\lt R\lt r_+\}$, with $0\lt r_-\lt r_+\lt R_*$, an amplitude bound $H>0$, an integer $s\ge2$, and a norm budget $M>0$. We use real smooth perturbations supported in a fixed compact subannulus of $A$ such that
$$
 |h|\le H,\quad \|h\|_{C^s(\mathbb R^2)}\le M,\quad
 \kappa_h:=\kappa_0+\tfrac12\Delta h\ge0 .
$$
The lower constructions L1–L4 lie in arbitrarily small neighborhoods of zero in this fixed $C^s$ class. The class, annulus, frequencies, strengths, $H$, and $M$ are not changed with the noise. These are the affine-reference hypotheses for the finite-band results; the nonaffine-reference theorem N1 has its own explicitly stated physical baseline.

A smooth nonnegative compactly supported radial $\kappa_0$, equal to $b$ on a larger disk, realizes this baseline. Indeed $\Delta(bR)=2b$. The radial harmonic difference is constant on the core because it is smooth at its center. For $h\in C_c^\infty(A)$, adding $\Delta h/2$ to the density has zero total mass, and its logarithmic potential in the same gauge is exactly $h$. This follows either by integrating the two-dimensional fundamental solution against $\Delta h$, or by Green's identity with the compact support. Consequently $\psi_0+h$ has the same exterior potential, total mass, and additive normalization as $\psi_0$. If $\|\Delta h\|_\infty\lt  b$, its density is at least $b/2$ on the perturbed support and nonnegative elsewhere. These statements address genuine physical densities, not arbitrary signed delay measures.

Take $0\lt a_1\lt a_2\lt 1/b$. Set $r_i=1-a_i b>0$, $\lambda_i=a_i/r_i$, and let the raw intervals $I_i=[\omega_i^-,\omega_i^+]$ have positive length and $0\lt \omega_i^-\lt \omega_i^+\lt \infty$. Their effective bands are $K_i=r_iI_i$. Define
$$
 X_i=R-\lambda_i h,\qquad
 Z_i(k;h)=\int_B(e^{ikX_i}-e^{ikR})\,d\mu .
$$
The measured calibrated complex amplification difference is
$$
 D_i(w;h)=\frac{w|B|}{2\pi i}e^{-iwa_ic}Z_i(r_iw;h).
$$
Thus $|D_i(w;h)|=wR_*|Z_i(r_iw;h)|$. The observation norm throughout is
$$
 \delta(h)=\max_{i=1,2}\sup_{w\in I_i}|D_i(w;h)|,\qquad
 Q(h)=\int_B h^2\,d\mu .
$$
Because every band is fixed, compact and strictly positive, the raw and normalized sup norms differ by explicit finite positive constants; no limit toward zero frequency or free delay data is used.



### 3. Finite matched-frequency convex certificates

#### 3.1. Exact physical and observational contract

Use the calibrated compact-difference thin-lens convention of Section 2. Let

$$
 B=\{x:R(x)=|x-y_0|^2/2\le R_*\},\qquad
 d\mu=dx/|B|,\qquad |B|=2\pi R_*.
$$

The specified physical baseline is

$$
 \psi_0=bR+c\quad\hbox{on }B,\qquad b>0.
$$

It may be realized by a global smooth compact nonnegative radial density with a uniform positive core. An admissible candidate is $\psi=\psi_0+h$, where $h$ is continuous and compactly supported in the interior of $B$. Physical candidates additionally have smooth $h$ and nonnegative new Poisson density $\kappa_0+\Delta h/2$; none of the upper-bound proofs replace this physical condition by an assumption of a signed lens. The analysis below in fact holds for the larger continuous candidate class.

Fix two distinct subcritical strengths

$$
 0\lt a_1\lt a_2\lt 1/b,\quad r_i=1-a_i b>0,\quad
 \lambda_i=a_i/r_i,
$$

so that

$$
 0\lt \lambda_1\lt \lambda_2,\qquad
 \lambda_2-\lambda_1=\frac{a_2-a_1}{r_1r_2}.
$$

The measured raw complex difference is

$$
 D_i(w)=F_\psi(w,y_0;a_i)-F_{\psi_0}(w,y_0;a_i).
$$

The known baseline, its exterior field, its additive phase $c$, the source position, and strength/frequency calibration remain part of the contract. At the sampled frequencies the observed relative responses $D_{ij}^{\mathrm{obs}}$ satisfy

$$
 |D_{ij}^{\mathrm{obs}}-D_i(w_{ij})|\le\delta_{ij}.
$$

If both baseline and candidate responses are measured, $\delta_{ij}$ must bound the sum of their errors. An error bound on a normalized response is never substituted for this raw error.

Suppose the two detectors allow positive frequency intervals $I_i\subset(0,\infty)$. The essential common coordinate is the effective radial frequency

$$
 k=r_iw,
$$

not the raw frequency $w$. Assume the intersection

$$
 K=r_1I_1\cap r_2I_2
$$

contains a nonempty interval. Choose a fixed closed subinterval $[u,v]\subset K$, $0\lt u\lt v$. No limit toward zero frequency is taken.

Define

$$
 X_i=R-\lambda_i h.
$$

There must be a known compact interval $J=[t_0-T,t_0+T]$, $T>0$, containing $R,X_1,X_2$ for every candidate in the prior class. For example, $|h|\le H$ gives

$$
 J=[-\lambda_2H,R_*+\lambda_2H],\qquad
 t_0=R_*/2,\qquad T=R_*/2+\lambda_2H.
$$

This bound is independent of the noise level. There is no radiality, monotonicity, smallness, or sign assumption on $h$, and no free observation of delay moments or delay distributions.

#### 3.2. A pointwise secant identity

Let $\phi\in C^2(J)$. Put

$$
 \Gamma_i=\int_B[\phi(X_i)-\phi(R)]\,d\mu,
 \qquad
 \mathcal J_\phi=\frac{\Gamma_2}{\lambda_2}
                 -\frac{\Gamma_1}{\lambda_1},
 \qquad Q=\int_Bh^2\,d\mu.
$$

For each $R,h$, the fundamental theorem of calculus gives

$$
 \frac{\phi(R-\lambda h)-\phi(R)}{\lambda}
 =-h\int_0^1\phi'(R-t\lambda h)\,dt.
$$

Differentiating this identity in $\lambda$ and integrating from $\lambda_1$ to $\lambda_2$ gives the exact representation

$$
 \mathcal J_\phi
 =\int_Bh^2\int_{\lambda_1}^{\lambda_2}\int_0^1
       t\phi''(R-t\lambda h)\,dt\,d\lambda\,d\mu. \tag{W1}
$$

Every intermediate argument lies in the convex hull of $R,X_1,X_2$, hence in $J$. In particular, if

$$
 0\lt m\le\phi''\le M\quad\hbox{on }J,
$$

then

$$
 \frac m2(\lambda_2-\lambda_1)Q
 \le\mathcal J_\phi
 \le\frac M2(\lambda_2-\lambda_1)Q. \tag{W2}
$$

Equivalently, with $\tau=\lambda_1/\lambda_2$, the left-hand certificate multiplied by $\lambda_1$ is the integrated Jensen gap

$$
 (1-\tau)\phi(R)+\tau\phi(X_2)-\phi(X_1),\qquad
 X_1=(1-\tau)R+\tau X_2.
$$

The elementary convexity identity is not separately claimed as new mathematics. Its role is that an exactly band-observable $\phi$ can be made strictly convex on the full fixed physical prior range. Consequently its approximation to a quadratic creates relative distortion, not a fixed additive truncation floor.

#### 3.3. An explicit finite trigonometric polynomial with positive curvature

Choose an integer $n\ge1$, and let

$$
 k_j=u+j\frac{v-u}{n},\quad 0\le j\le n,
 \qquad
 L_j=\prod_{\substack{0\le\ell\le n\\\ell\ne j}}
                 \frac{-k_\ell}{k_j-k_\ell}.
$$

All nodes lie in the measured effective band. These are the Lagrange weights for evaluating a degree-at-most-$n$ polynomial at zero. Thus

$$
 \sum_jL_j=1,\qquad
 \sum_jL_jk_j^q=0\quad(1\le q\le n). \tag{W3}
$$

Set

$$
 q_n(z)=\sum_{j=0}^nL_j\cos(k_jz),\qquad
 \phi_n(t)=-\sum_{j=0}^n\frac{L_j}{k_j^2}
                         \cos(k_j(t-t_0)). \tag{W4}
$$

Then $\phi_n''(t)=q_n(t-t_0)$. The real Lagrange remainder gives

$$
 |q_n(z)-1|
 \le \frac{|z|^{n+1}}{(n+1)!}\prod_{j=0}^nk_j
 \le\frac{(v|z|)^{n+1}}{(n+1)!}. \tag{W5}
$$

For completeness, apply interpolation to the real function $f(k)=\cos(kz)$ at the $n+1$ positive nodes, and evaluate at the exterior point zero. Subtract from $f-p_n$ its value at zero times $\prod_j(k-k_j)/\prod_j(-k_j)$. The resulting function has $n+2$ distinct zeros in $[0,v]$. Repeated Rolle gives a point $\xi\in(0,v)$ with

$$
 f(0)-p_n(0)=\frac{f^{(n+1)}(\xi)}{(n+1)!}
                                    \prod_j(-k_j).
$$

The bound $|f^{(n+1)}|\le|z|^{n+1}$ proves (W5). No bound on the Lagrange coefficient norm multiplies this approximation error. That coefficient norm enters only the measurement-noise amplification.

Define the computable curvature error

$$
 \varepsilon_n=\frac{T^{n+1}}{(n+1)!}\prod_{j=0}^nk_j. \tag{W6}
$$

Because $\varepsilon_n\le(vT)^{n+1}/(n+1)!\to0$, any prescribed $0\lt \varepsilon\lt 1$ is reached by a finite, noise-independent number of nodes. If the selected band endpoints and range bound are rational, (W3) and (W6) are exact rational checks. One may simply take the first $n\ge1$ for which $\varepsilon_n\le\varepsilon$.

A deliberately loose universal choice to obtain $\varepsilon_n\le1/4$ is any $n\ge1$ with $n+1\ge6vT$, because $m!\ge(m/3)^m$ for integers $m\ge1$ implies $(vT)^{n+1}/(n+1)!\le2^{-(n+1)}\le1/4$. It is better to use (W6) when constructing actual coefficients.

The coefficient norm admits an elementary explicit bound. With $\ell=v-u$,

$$
 \sum_j|L_j|
 \le\frac{(2nv/\ell)^n}{n!}
 \le\left(\frac{2ev}{\ell}\right)^n,
 \qquad
 B_n:=\sum_j\frac{|L_j|}{k_j^3}
 \le\frac1{u^3}\left(\frac{2ev}{\ell}\right)^n. \tag{W7}
$$

Indeed the denominator of $L_j$ in absolute value is $(\ell/n)^n j!(n-j)!$, while its numerator is at most $v^n$. Summing $1/[j!(n-j)!]$ gives $2^n/n!$. These bounds honestly show that a narrow common band or a long delay interval can make the noise constant large. The theorem is not a detector-sensitivity forecast.

#### 3.4. Exact finite-sample certificate in raw complex data

At each chosen effective node $k_j$, sample strength $a_i$ at

$$
 w_{ij}=k_j/r_i\in I_i.
$$

Form the known phase-corrected normalized difference

$$
 Z_{ij}=e^{-ik_jt_0}e^{iw_{ij}a_ic}
           \frac{2\pi i}{w_{ij}|B|}D_i(w_{ij}). \tag{W8}
$$

The compact-difference physical identity gives exactly

$$
 Z_{ij}
 =\int_B\big(e^{ik_j(X_i-t_0)}-e^{ik_j(R-t_0)}\big)\,d\mu.
$$

Thus the finite functional

$$
 \Gamma_i=-\sum_j\frac{L_j}{k_j^2}\operatorname{Re}Z_{ij} \tag{W9}
$$

is exactly $\int[\phi_n(X_i)-\phi_n(R)]d\mu$. There is no data extrapolation, low-frequency measurement, moment differentiation, or additive approximation error in (W8)–(W9).

Use the observed raw values in (W8)–(W9) to obtain $\widehat\Gamma_i$ and

$$
 \widehat{\mathcal J}
     =\widehat\Gamma_2/\lambda_2-\widehat\Gamma_1/\lambda_1.
$$

The error bound on each raw datum yields

$$
 |Z_{ij}^{\mathrm{obs}}-Z_{ij}|
 \le\frac{2\pi r_i}{k_j|B|}\delta_{ij},
$$

and therefore

$$
 |\widehat{\mathcal J}-\mathcal J_{\phi_n}|\le e,
 \qquad
 e=\frac{2\pi}{|B|}\sum_j\frac{|L_j|}{k_j^3}
       \left(\frac{r_1^2}{a_1}\delta_{1j}
             +\frac{r_2^2}{a_2}\delta_{2j}\right). \tag{W10}
$$

If $\widehat{\mathcal J}+e\lt 0$, report that the observations are inconsistent with the stated candidate class and error bounds; do not replace that outcome by a zero error certificate. Otherwise, combining (W2), (W5) and (W10), with $\varepsilon_n\lt 1$, gives the rigorous two-sided interval

$$
 \frac{2\max\{0,\widehat{\mathcal J}-e\}}
      {(1+\varepsilon_n)(\lambda_2-\lambda_1)}
 \le Q\le
 \frac{2(\widehat{\mathcal J}+e)}
      {(1-\varepsilon_n)(\lambda_2-\lambda_1)}. \tag{W11}
$$

Under the stated observation error and candidate assumptions, the upper numerator is necessarily nonnegative. The algorithm returns the inconsistency outcome before forming the interval when this fails; no clipping of that upper numerator is permitted. The lower endpoint is clipped only because a negative lower bound is weaker than the known nonnegativity of $Q$.

Equivalently, for $\widehat Q=2\widehat{\mathcal J}/(\lambda_2-\lambda_1)$,

$$
 |\widehat Q-Q|
 \le\varepsilon_n Q+\frac{2e}{\lambda_2-\lambda_1}. \tag{W12}
$$

This is a relative-distortion plus raw-noise bound for the actual squared potential error. The distortion can be chosen in advance without dependence on the eventual noise level. In particular, finitely many exact raw samples equal to the baseline force $Q=0$; continuity and common exterior field then force $\psi=\psi_0$ everywhere. The candidate is not restricted to a finite-dimensional model.

For a uniform bound $|D_i(w_{ij})|\le\delta$ on the true response differences, (W10) with observed values zero gives

$$
 Q\le
 \frac{4\pi B_n}{|B|(1-\varepsilon_n)(\lambda_2-\lambda_1)}
 \left(\frac{r_1^2}{a_1}+\frac{r_2^2}{a_2}\right)\delta. \tag{W13}
$$

Thus the direct physical anchored modulus is $\|h\|_{L^2(\mu)}\le C\sqrt\delta$, with an explicit fixed finite-sample constant. This statement is about distance to the specified uniform-core baseline. It is not an injectivity or stability result between two arbitrary nonradial candidates.

#### 3.5. A single matching frequency when the prior range is short

If one common effective frequency $k\in K$ satisfies $kT\lt \pi/2$, take

$$
 \phi(t)=-\frac{\cos(k(t-t_0))}{k^2}.
$$

Then $\cos(kT)\le\phi''\le1$, so (W2), (W8)–(W11) apply with one node, weight one, $m=\cos(kT)>0$, $M=1$, and $B=k^{-3}$. Therefore **one raw complex sample at each of the two matched strengths** certifies the baseline in this bounded physical class. Neither raw frequency is zero. The two frequencies generally differ.

An explicit rational example is

$$
 R_*=1,\quad b=1/4,\quad a_1=1,\quad a_2=2,\quad
 |h|\le1/16,\quad I_1=I_2=[1,4].
$$

Then $r_1=3/4,r_2=1/2$, $\lambda_1=4/3,\lambda_2=4$, and one may use $k=1$, $w_1=4/3,w_2=2$. The phase interval is $J=[-1/4,5/4]$, so $t_0=1/2,T=3/4$. The elementary bound $\cos z\ge1-z^2/2$ gives a certified curvature lower bound $m=23/32$ on this interval. For true raw differences bounded by $\delta$ at both samples, (W13) gives

$$
 Q\le\frac{33}{46}\delta,
 \qquad \|h\|_{L^2(\mu)}\le\sqrt{33\delta/46}. \tag{W14}
$$

All constants follow directly: $|B|=2\pi$, $\lambda_2-\lambda_1=8/3$, and $r_1^2/a_1+r_2^2/a_2=11/16$. This inequality is in the chosen dimensionless physical normalization. It makes no claim about real instrument precision or a particular observed lens. The class is nonempty: a sufficiently small smooth compact perturbation inside the uniform-density region preserves the physical density.

#### 3.6. Extension to arbitrary noncritical strengths

The subcritical assumption simplifies the main notation but is not necessary for the upper certificate. Suppose $a_1\ne a_2$ are positive and $r_i=1-a_ib\ne0$. Let $\lambda_i=a_i/r_i$, order the two indices so that $\lambda_-\lt \lambda_+$, and suppose

$$
 |r_1|I_1\cap|r_2|I_2
$$

contains an interval. Construct the same $\phi_n$ on a known interval containing $R,X_1,X_2$, use $w_{ij}=k_j/|r_i|$, and replace the phase factor in (W8) by

$$
 e^{-i\operatorname{sgn}(r_i)k_jt_0}e^{iw_{ij}a_ic}.
$$

The real part is still exactly the difference of the two cosines in (W9), because cosine is even. The secant identity (W1) holds for any real ordered $\lambda_-\lt \lambda_+$, including intervals crossing zero, using the removable extension of the secant at zero. All intermediate arguments remain between $R$ and one of the two endpoints. The same certificate therefore holds after replacing $\lambda_2-\lambda_1$ by $|\lambda_2-\lambda_1|$ and using the corresponding sign/order in $\mathcal J$. Formula (W10) is unchanged, since $|r_i|/|\lambda_i|=r_i^2/a_i$.

This extension includes opposite signs of the two radial delay slopes. It does not include a critical strength $r_i=0$; that case has its own direct cosine nonnegativity certificates and should be stated separately if used. No converse or endpoint-touching classification is asserted here.



### 4. Physical lower bounds and the sampling-design boundary

#### 4.2. Strictly separated effective bands: the square-root endpoint fails

**Theorem L1.** Suppose $\operatorname{dist}(K_1,K_2)>0$. In every fixed physical class above there is a sequence of nonzero $h_n\to0$ in $C^s$ such that
$$
 \frac{\delta(h_n)}{Q(h_n)}\longrightarrow0.
$$
In particular, no finite constant $C$ can give $Q(h)\le C\delta(h)$, or equivalently $\|h\|_{L^2(\mu)}\le C\sqrt{\delta(h)}$, uniformly even in an arbitrarily small $C^s$ neighborhood of the baseline. The data here include the full continuum of both allowed bands.

**Proof.** Choose a nonzero real $\chi\in C_c^\infty((r_-,r_+))$, put $g=\chi^2$, and use the radial Fourier convention
$$
 \widehat f(k)=\int_0^{R_*}e^{ikR}f(R)\,dR .
$$
Since the bands are positive and separated, their squared bands $K_1^2,K_2^2$ are disjoint compact intervals. On their union prescribe a continuous function equal to $\lambda_i/4$ on $K_i^2$. Extend it linearly through the intervening gap to the smallest interval $[A_0,B_0]$ containing them. Let $p_n$ be real polynomials with
$$
 \eta_n:=\max_i\sup_{k\in K_i}|p_n(k^2)-\lambda_i/4|\longrightarrow0. \tag{L1}
$$
This requires only polynomial approximation on a real compact interval. An explicit choice is the Bernstein polynomial of the piecewise linear extension $\tau$:
$$
 p_n(z)=\sum_{j=0}^n\tau(A_0+(B_0-A_0)j/n)
 {n\choose j}t^j(1-t)^{n-j},\quad
 t=(z-A_0)/(B_0-A_0).
$$
If $L$ is the Lipschitz constant of $\tau$, binomial variance and Cauchy--Schwarz give
$$
 \sup_{[A_0,B_0]}|p_n-\tau|
 \le L(B_0-A_0)/(2\sqrt n).
$$
Thus this step has a constructive approximation error and introduces no support-changing Fourier projection.

Define a real compactly supported radial function
$$
 v_n=-p_n(-\partial_R^2)g'. \tag{L2}
$$
All derivatives remain in the same fixed compact radial support. Integration by parts, with no boundary terms, gives
$$
 \widehat {v_n}(k)=ikp_n(k^2)\widehat g(k). \tag{L3}
$$
For a small real $\epsilon$, let
$$
 h_{\epsilon,n}(R,\theta)
       =\epsilon\chi(R)\cos\theta+\epsilon^2v_n(R). \tag{L4}
$$
It is a smooth function of $x$: its support is separated from $R=0$, and the bump and all derivatives vanish before either annular boundary.

For each fixed $n$, Taylor's theorem, uniformly on the compact bands, and the angular averages
$\langle\cos\theta\rangle=0$, $\langle\cos^2\theta\rangle=1/2$ yield
$$
 Z_i(k;h_{\epsilon,n})
 =\frac{\epsilon^2}{R_*}
   \left[-i\lambda_i k\widehat {v_n}(k)
         -\frac{\lambda_i^2 k^2}{4}\widehat g(k)\right]
   +\mathcal R_{i,n}(k,\epsilon), \tag{L5}
$$
where for $0\lt |\epsilon|\le1$,
$\sup_{i,k}|\mathcal R_{i,n}|\le C_n|\epsilon|^3$
for a finite $C_n$. To verify this bound directly, use
$|e^{iz}-1-iz+z^2/2|\le |z|^3/6$ for real $z$; the extra quadratic terms involving $\epsilon^2v_n$ are also $O_n(\epsilon^3)$ or smaller. All $\lambda_i,k,\chi,v_n$ are bounded for fixed $n$.

Inserting (L3) into (L5) gives
$$
 Z_i(k;h_{\epsilon,n})
 =\frac{\epsilon^2}{R_*}\lambda_i k^2
       (p_n(k^2)-\lambda_i/4)\widehat g(k)
   +\mathcal R_{i,n}(k,\epsilon). \tag{L6}
$$
This is the new cancellation: the radial second-order correction uses different approximate coefficients on the two disjoint bands. A single uncorrected angular perturbation only gives $O(\epsilon^2)$ data and would not disprove a square-root bound.

Choose $\epsilon_n>0$ so small that
$$
 \epsilon_n\to0,\quad C_n\epsilon_n\to0,\quad
 \epsilon_n^2\|v_n(R(x))\|_{C^s}\to0,\quad
 \epsilon_n\|v_n\|_{L^2(0,R_*)}\to0. \tag{L7}
$$
All of these finitely many conditions can be met for each $n$; for example decrease $\epsilon_n$ until each displayed quantity is at most $1/n$. Also decrease it to place $h_n=h_{\epsilon_n,n}$ in the fixed $H,M$ class and to make $\|\Delta h_n\|_\infty\lt b$. Hence every $h_n$ has a genuine nonnegative smooth compact lens density, unchanged exterior field and total mass.

The angular cross term vanishes exactly, so
$$
 Q(h_{\epsilon,n})
 =\frac{\epsilon^2}{2R_*}\int\chi^2\,dR
   +\frac{\epsilon^4}{R_*}\int v_n^2\,dR. \tag{L8}
$$
In particular $Q(h_n)\ge c_\chi\epsilon_n^2>0$. Equations (L1), (L6), (L7) and the fixed raw multiplier $wR_*$ give
$$
 \delta(h_n)\le C\eta_n\epsilon_n^2+C'_n\epsilon_n^3
                =o(\epsilon_n^2)=o(Q(h_n)).
$$
This proves the theorem. $\square$

The construction works for any preassigned finite $s$, however large. It does not prove the same assertion under one prescribed analytic or Gevrey norm, or a bound on every derivative at once. Those are different prior classes. Nor does L1 assert a sharp logarithmic correction or the complete minimax modulus.

#### 4.3. Exact continuum uniqueness is not lost when bands separate

**Proposition L2.** With the same uniform core and any two distinct subcritical strengths, exact agreement with the baseline on any two nonempty open frequency intervals forces $h=0$.

**Proof.** The common amplitude/support bound makes $Z_i(k)$ an entire function of complex $k$, by differentiation under the integral on compact complex sets. If its values vanish on a nonempty real interval it vanishes identically. In particular
$$
 \Delta_i:=\int_B(X_i^2-R^2)\,d\mu=-Z_i''(0)=0.
$$
Writing $B_h=\int_B Rh\,d\mu$ gives
$$
 \Delta_i=-2\lambda_iB_h+\lambda_i^2 Q,\qquad
 \Delta_2/\lambda_2-\Delta_1/\lambda_1
                     =(\lambda_2-\lambda_1)Q. \tag{L9}
$$
Thus $Q=0$. Continuity and the common exterior imply $h=0$ everywhere. $\square$

This is a self-contained restatement of the previous manuscript's exact two-strength result in its uniform-core special case, not a new contribution. It is included to show why L1 is a stability obstruction rather than exact ambiguity. Section 5 proves every exponent strictly below $1/2$, with explicit constants.

#### 4.4. Finite unpaired designs have exact physical ambiguity

**Theorem L3.** Fix any finite collection of subcritical acquisitions
$$
 (a_j,w_j),\quad 0\lt a_j\lt 1/b,\quad w_j>0,\quad 1\le j\le m.
$$
Put $r_j=1-a_jb$, $\lambda_j=a_j/r_j$, $k_j=r_jw_j$, and suppose the positive effective frequencies $k_j$ are pairwise distinct. Then for all sufficiently small real $t$ there exists a smooth perturbation $h_t$, in the same fixed physical class, satisfying
$$
 D_j(w_j;h_t)=0\quad(1\le j\le m),\qquad
 h_0=0,\quad h_t\ne0\ (t\ne0),\quad
 Q(h_t)=c_\chi t^2+O(t^4).
$$
Thus an arbitrarily large but finite generic unpaired set of raw complex measurements cannot even identify the baseline exactly.

**Proof.** Use $u(R,\theta)=\chi(R)\cos\theta$ as above and consider radial corrections supported in the same annulus. The normalized measurement derivative at zero on a real radial perturbation $v$ is
$$
 DZ_j(0)[v]
   =-\frac{i\lambda_jk_j}{R_*}
          \int e^{ik_jR}v(R)\,dR. \tag{L10}
$$
The $2m$ real functions
$$
 f_{2j-1}(R)=\sin(k_jR),\qquad
 f_{2j}(R)=\cos(k_jR)
$$
are linearly independent on every nonempty radial interval. Indeed a vanishing linear combination is an analytic exponential polynomial with distinct frequencies $\pm k_j$; its derivatives at an interior point give a Vandermonde system with nonzero determinant, so all coefficients vanish.

Choose a smooth bump $\rho\ge0$, compactly supported inside the fixed annulus and strictly positive on a nonempty open subinterval, and put $v_\ell=\rho f_\ell$. The Gram matrix
$$
 G_{\ell q}=\int\rho(R)f_\ell(R)f_q(R)\,dR
$$
is positive definite by that independence. The real Jacobian of the $2m$ real/imaginary measurements on the $v_\ell$'s is obtained from this matrix by nonzero row scalings and signs, so is invertible.

Define the smooth finite-dimensional map
$$
 {\cal M}(t,z)
   =\big(\operatorname{Re}Z_j(k_j;tu+\sum_{\ell=1}^{2m}z_\ell v_\ell),
          \operatorname{Im}Z_j(k_j;tu+\sum_{\ell=1}^{2m}z_\ell v_\ell)
         \big)_{j=1}^m .
$$
It vanishes at $(0,0)$. Its derivative in $z$ there is the invertible matrix just established. The finite-dimensional implicit function theorem gives a smooth $z(t)$, $z(0)=0$, with ${\cal M}(t,z(t))=0$. Because $u$ has zero angular mean, $\partial_t{\cal M}(0,0)=0$; differentiating the identity gives $z'(0)=0$, hence $z(t)=O(t^2)$.

Put $h_t=tu+\sum z_\ell(t)v_\ell$. Its nonzero angular component cannot be canceled by a radial correction, so $h_t\ne0$ for $t\ne0$. It converges to zero in every fixed $C^s$ norm; for small $t$ all amplitude, support, density and exterior conditions are satisfied. The radial/angular $L^2$ cross term is exactly zero, which gives the stated $Q$ expansion. Finally normalized data zero is exactly raw data zero, since every multiplier is nonzero. $\square$

The theorem assumes pairwise distinct effective frequencies. It does not cover arbitrary repeated-frequency designs or claim that every matched design is successful. Repeated acquisition of an identical pair supplies no new information. The positive certificate in Section 3 deliberately uses a different design: the same effective nodes at two different strengths. Its derivative constraints are dependent in exactly the way that makes a positive second-order certificate possible.

#### 4.5. The square-root exponent cannot be improved even in the successful regime

**Proposition L4.** For any fixed finitely many positive-strength compact frequency windows and the fixed uniform-core physical class, no anchored estimate $\|h\|_{L^2(\mu)}\le C\delta(h)^\alpha$ can hold uniformly near zero with $\alpha>1/2$.

**Proof.** Take $h_t=t\chi(R)\cos\theta$. For every acquisition use the direct normalized phase difference $\int e^{iw(1-ab)R}(e^{-iwa h_t}-1)d\mu$, which is defined even when $1-ab=0$; here $\delta$ denotes the maximum raw sup norm over the stated finite collection of windows. Its first derivative vanishes by angular averaging, and $|e^{iz}-1-iz|\le z^2/2$ gives $\delta(h_t)\le C_0t^2$ uniformly over all fixed windows. On the other hand $\|h_t\|_{L^2(\mu)}=c_\chi^{1/2}|t|$. The claimed estimate would imply $|t|\le C'|t|^{2\alpha}$, impossible as $t\to0$. Small $t$ preserves the same physical density and prior class. $\square$

The angular second-order mechanism was already present in the preceding manuscript. Its restatement for raw band data establishes matching sharpness for the new finite-band certificate but is not itself advertised as a new method.

#### 4.6. The design law and its exact boundary of claim

Together, the new upper certificate and L1/L3 show:

- If two effective bands have a nonempty open overlap, a finite deliberately paired subset certifies all candidates in the fixed amplitude class, with $Q$ controlled linearly by raw complex response error.
- If the two effective compact bands have positive distance, even their entire continua do not support such a square-root estimate on any prescribed finite-$C^s$ neighborhood, although exact continuum identification persists.
- If a finite design has all effective frequencies different, it admits an exact physical ambiguity family; adding more generic unmatched points never fixes this at finite size.
- A single matched point already suffices when its frequency times the known half-width of the delay range is less than $\pi/2$. Therefore the endpoint-touching case cannot be assigned to the failure region just because the overlap has no interior. Its general classification is not claimed.
- For equal raw intervals $[\omega_-,\omega_+]$ and $r_1>r_2>0$, an open effective overlap is equivalent to $\omega_+/\omega_->r_1/r_2$; strict separation holds when the inequality is reversed. Equality is the unclassified contact regime with the stated small-aperture sufficient condition.

The observations remain calibrated complex amplification responses at one known source and two strengths. These are not statements about a detector waveform with unknown source parameters, free mass-sheet calibration, or achievable changes in the strength of a single astronomical lens. The mathematical design rule is applicable only when those channels and priors are actually available.


### 5. Every smaller Hölder exponent on arbitrary positive bands

#### 5.1. Physical model and observation assumptions

Let the fixed reference potential satisfy

$$
 \psi_0=bR+c\quad\hbox{on }B,
 \qquad R=|x-y_0|^2/2,\quad 0\le R\le R_*,
 \qquad d\mu=dx/|B|.
$$

Here $b>0$, $|B|=2\pi R_*$, and the reference is a genuine smooth nonnegative compact-density lens with a uniform positive core on a neighbourhood of the permitted perturbation support. A candidate $\psi=\psi_0+h$ agrees outside a compact subset of the interior of $B$, and a fixed, known prior satisfies $|h|\le H\lt \infty$. Physical candidates retain the nonnegative Poisson-density requirement; the upper proof applies to every continuous candidate in this larger bounded class and therefore also to the physical subclass. The external field, source position, phase constant $c$, strengths, and frequency normalization are known and calibrated.

Fix any two distinct positive strengths $0\lt a_1\lt a_2$, and put

$$
 d=a_2-a_1>0,\qquad r_i=1-a_ib.
$$

For each strength, an arbitrary fixed nondegenerate positive frequency band is available:

$$
 I_i=[\omega_i^-,\omega_i^+],\qquad
 0\lt \omega_i^-\lt \omega_i^+\lt \infty.
$$

There is **no** overlap assumption on the raw or effective bands. Define the true raw relative response

$$
 D_i(w)=F_\psi(w,y_0;a_i)-F_{\psi_0}(w,y_0;a_i).
$$

The anchored modulus will be stated for

$$
 \max_i\sup_{w\in I_i}|D_i(w)|\le\delta. \tag{H1}
$$

The proof actually requires only a noise-dependent finite set of explicitly chosen nodes in each band. It therefore also gives a finite design at each positive noise tolerance. The number of nodes increases as the noise tolerance tends to zero. It must **not** be recast as uniqueness from one arbitrary fixed finite unaligned design.

The normalized, phase-corrected compact response is exactly

$$
 g_i(w)=e^{iwa_ic}\frac{2\pi i}{w|B|}D_i(w)
 =\int_B\left[e^{iw(r_iR-a_ih)}-e^{iwr_iR}\right]d\mu. \tag{H2}
$$

Both real delay variables lie in $[-T_i,T_i]$, where one permissible explicit bound is

$$
 T_i=|r_i|R_*+a_iH.
$$

Consequently (H1) implies $|g_i(w)|\le N_i\delta$ on $I_i$, with

$$
 N_i=\frac{2\pi}{\omega_i^-|B|}. \tag{H3}
$$

The factor $1/w$ is retained. A raw-response error is never treated as an equal normalized-response error.

#### 5.2. A self-contained compact-Fourier second-moment bound

Let $\sigma$ be a finite signed real measure supported on $[-T,T]$, with total variation at most $2$. Set

$$
 g(w)=\int e^{iwt}\,d\sigma(t),\qquad
 m_2=\int t^2\,d\sigma(t)=-g''(0).
$$

Suppose $0\lt u\lt v$, $|g(w)|\le K\delta$ for $w\in[u,v]$, and $0\lt \delta\le1$. No measurement at zero is assumed.

For each integer $n\ge2$, choose

$$
 w_j=u+j(v-u)/n,\quad 0\le j\le n,
 \qquad
 \ell_j(w)=\prod_{k\ne j}\frac{w-w_k}{w_j-w_k},
 \qquad b_j=-\ell_j''(0).
$$

Let $C_n=\sum_j|b_j|$ and $S=vT$. Then

$$
 \left|m_2-\sum_jb_j\operatorname{Re}g(w_j)\right|
 \le 2C_n\frac{S^{n+1}}{(n+1)!}, \tag{H4}
$$

and hence

$$
 |m_2|\le C_n\left(K\delta+
                 2\frac{S^{n+1}}{(n+1)!}\right). \tag{H5}
$$

#### Proof of the remainder without a derivative extrapolation assumption

Use the Taylor polynomial at zero

$$
 p_n(w)=\int\sum_{q=0}^n\frac{(iwt)^q}{q!}\,d\sigma(t).
$$

This polynomial is a proof device; its unknown coefficients are not observed data. For real $z$, the integral Taylor remainder of $e^{iz}$, whose real-axis derivatives have modulus one, gives

$$
 \left|e^{iz}-\sum_{q=0}^n\frac{(iz)^q}{q!}\right|
 \le\frac{|z|^{n+1}}{(n+1)!}.
$$

Thus $|g(w_j)-p_n(w_j)|\le2S^{n+1}/(n+1)!$. Polynomial interpolation is exact for $p_n$, so

$$
 p_n''(0)=\sum_j\ell_j''(0)p_n(w_j)=g''(0).
$$

Taking real parts and applying the triangle inequality proves (H4), and (H5) follows from the known nodewise bound. This proof never differentiates noisy data or assumes stable analytic continuation.

#### Explicit noise amplification

At zero,

$$
 |\ell_j''(0)|
 =2|\ell_j(0)|
     \sum_{\substack{k\lt l\\k,l\ne j}}\frac1{w_kw_l}
 \le\frac{n(n-1)}{u^2}|\ell_j(0)|.
$$

The same elementary denominator calculation as in the finite convex-certificate construction gives

$$
 \sum_j|\ell_j(0)|
 \le\frac{(2nv/(v-u))^n}{n!}
 \le\left(\frac{6v}{v-u}\right)^n. \tag{H6}
$$

For clarity, $n!\ge(n/e)^n>(n/3)^n$ follows by integrating $\log x$ and using $e\lt 3$. Also $n(n-1)\le2^n$ for every $n\ge2$: check $n=2,3$, then use $(n+1)/(n-1)\le2$ for the induction. Therefore the purely explicit bound

$$
 C_n\le\frac{A^n}{u^2},\qquad A=\frac{12v}{v-u}>1 \tag{H7}
$$

is valid. All chosen node and derivative weights can also be computed exactly when the band endpoints are rational; (H7) is just a convenient uniform bound.

#### 5.3. Every exponent below one for the second moment

Fix any $\beta\in(0,1)$, define

$$
 q=A^{1/(1-\beta)}>A,
 \qquad L=\log(1/\delta),
 \qquad n=2+\left\lceil\frac{L}{\log q}\right\rceil. \tag{H8}
$$

Then (H5)–(H7) imply the fully explicit bound

$$
 |m_2|\le C_{\beta}(u,v,T,K)\,\delta^\beta, \tag{H9}
$$

where one admissible constant is

$$
 C_{\beta}(u,v,T,K)
 =\frac1{u^2}\left[K A^3+
                2e^{vTq}\frac{A^2}{q^3}\right]. \tag{H10}
$$

The constant may be very large and is not claimed optimal or practically economical.

*Proof.* The elementary exponential series gives, for every $q>0$,

$$
 \frac{S^{n+1}}{(n+1)!}
 \le e^{Sq}q^{-(n+1)}.
$$

Since $2+L/\log q\le n\le3+L/\log q$,

$$
 \delta A^n\le A^3\delta^{1-\log A/\log q}
                =A^3\delta^\beta,
$$

and, because $A/q\lt 1$,

$$
 (A/q)^n\le(A/q)^2
       \delta^{1-\log A/\log q}=(A/q)^2\delta^\beta.
$$

Insert these estimates into

$$
 |m_2|\le u^{-2}\left[K\delta A^n+
            2e^{Sq}q^{-1}(A/q)^n\right].
$$

This proves (H9)–(H10) for every $0\lt \delta\le1$, not merely along a sequence or under an unspecified sufficiently small threshold. No assertion is made at $\beta=1$.

#### 5.4. Anchored potential Hölder bound in any two bands

Apply the signed-measure result to

$$
 \sigma_i=(r_iR-a_ih)_\#\mu-(r_iR)_\#\mu.
$$

Its total variation is at most two. Its second moment is

$$
 \Delta_i=-2a_ir_i\int Rh\,d\mu+a_i^2Q,
 \qquad Q=\int h^2\,d\mu.
$$

The exact identity inherited from the preceding manuscript is

$$
 Q=\frac{r_1\Delta_2/a_2-r_2\Delta_1/a_1}{d}. \tag{H11}
$$

This identity is valid for negative, zero or positive $r_i$. For each fixed $\alpha\in(0,1/2)$, put $\beta=2\alpha$ and let

$$
 C_i=C_{2\alpha}(\omega_i^-,\omega_i^+,T_i,N_i),
 \qquad
 C_Q=\frac{|r_1|C_2/a_2+|r_2|C_1/a_1}{d}.
$$

Then the raw-response condition (H1), or its values at the finite nodes (H8), implies

$$
 \boxed{\quad
 \|\psi-\psi_0\|_{L^2(\mu)}
       \le\sqrt{C_Q}\,\delta^\alpha,
 \qquad 0\lt \delta\le1.\quad} \tag{H12}
$$

This proves the statement for **every fixed exponent $\alpha\lt 1/2$** on arbitrary two nondegenerate strictly positive bands. All constants depend only on the known baseline, the fixed amplitude/support prior, the strengths, the fixed bands and $\alpha$, not on the candidate or $\delta$. When $\delta>1$, the elementary bound $\|h\|_{L^2(\mu)}\le H$ extends the estimate by replacing its constant by $\max(H,\sqrt{C_Q})$. Exact vanishing on both entire bands gives $Q=0$ by taking $\delta\downarrow0$, or directly by sending $n\to\infty$ in (H5).

The result uses only a uniform amplitude bound. Additional finite regularity and physical-density constraints may be imposed without weakening the upper bound. It remains an anchored comparison with the specified uniform-core baseline, not a uniform reconstruction theorem for all pairs of lenses.

#### 5.5. A computable interval from noisy finite data

At the $n_i+1$ nodes in band $i$, suppose observed raw differences satisfy

$$
 |D_{ij}^{\mathrm{obs}}-D_i(w_{ij})|\le\eta_{ij}.
$$

Define

$$
 \widehat\Delta_i
 =\sum_jb_{ij}\operatorname{Re}\left[
 e^{iw_{ij}a_ic}\frac{2\pi i}{w_{ij}|B|}
 D_{ij}^{\mathrm{obs}}\right],
$$

and use the explicit error bound

$$
 E_i=
 \frac{2\pi}{|B|}\sum_j\frac{|b_{ij}|}{w_{ij}}\eta_{ij}
 +2C_{n_i}\frac{(\omega_i^+T_i)^{n_i+1}}{(n_i+1)!}. \tag{H13}
$$

Then $|\widehat\Delta_i-\Delta_i|\le E_i$. Substitution into (H11) gives

$$
 \widehat Q=\frac{r_1\widehat\Delta_2/a_2
                        -r_2\widehat\Delta_1/a_1}{d},
 \qquad
 E_Q=\frac{|r_1|E_2/a_2+|r_2|E_1/a_1}{d},
 \qquad |\widehat Q-Q|\le E_Q. \tag{H14}
$$

If $\widehat Q+E_Q\lt 0$, report that the observations are inconsistent with the candidate and error contract. Otherwise the valid squared-error interval is

$$
 \max(0,\widehat Q-E_Q)\le Q\le\widehat Q+E_Q.
$$

This is a finite, explicitly evaluable procedure. Unlike the matching-frequency convex certificate, it has an additive approximation term, which is driven down by increasing $n_i$ as the noise level decreases. The two procedures must not be conflated.

#### 5.6. Optional almost-square-root upper envelope, not a minimax equality

The exact finite bound (H5) can be optimized over $n$. It implies, for fixed $u,v,T,K$,

$$
 |m_2|\le C\delta
       \exp\left(C'\frac{\log(1/\delta)}
                          {\log\log(1/\delta)}\right)
 \quad\hbox{for sufficiently small }\delta. \tag{H15}
$$

A self-contained choice is $L=\log(1/\delta)$, $n=\lceil2L/\log L\rceil$, when

$$
 L\ge L_0:=\max\{e^{16},(3vT)^4\}.
$$

For such $L$, $\log L\le L^{1/4}$ and hence

$$
 \frac{n+1}{3vT}\ge\frac{2L}{3vT\log L}\ge2\sqrt L.
$$

Consequently

$$
 2\frac{(vT)^{n+1}}{(n+1)!}
 \le2\left(\frac{3vT}{n+1}\right)^{n+1}
 \le2e^{-L}=2\delta,
$$

while $A^n\le A\exp(2\log A\,L/\log L)$. Equations (H5) and (H7) prove (H15), with for example $C=A(K+2)/u^2$, $C'=2\log A$. The zero-support case $T=0$ is trivial. Applying this to (H11) gives a corresponding upper bound

$$
 \|h\|_{L^2(\mu)}
 \le C_0\sqrt\delta\,
       \exp\left(C_1\frac{\log(1/\delta)}
                          {\log\log(1/\delta)}\right). \tag{H16}
$$

The large explicit threshold is only a proof convenience. Using the exact factorial expression in (H13) is preferable in finite calculations. Neither (H15) nor (H16) is claimed to be the sharp modulus; no matching logarithmic or subpower lower factor has been proved here.



### 6. Known near-matching tolerances

#### 6.1. Precise observation contract

Retain the uniform-core setting and, first, the two subcritical strengths

$$
 0\lt a_1\lt a_2\lt 1/b,\qquad r_i=1-a_ib>0,
 \qquad \lambda_i=a_i/r_i,\qquad 0\lt \lambda_1\lt \lambda_2.
$$

The known reference is $\psi_0=bR+c$ on $B=\{R\le R_*\}$, the candidate is $\psi_0+h$, and $\mu=dx/|B|$ is a probability measure. Put

$$
 X_i=R-\lambda_i h,\qquad Q=\int h^2\,d\mu,\qquad s=\sqrt Q.
$$

Assume the fixed prior interval $J=[t_0-T,t_0+T]$ contains $R,X_1,X_2$ for every candidate. The physical nonnegative-density and common-exterior requirements from the main setting remain in force.

Choose a nominal finite common effective-frequency design $k_j\in[u,v]$, $0\lt u\lt v$, and real coefficients $L_j$ such that

$$
 \phi(t)=-\sum_j\frac{L_j}{k_j^2}\cos(k_j(t-t_0)),
 \qquad 1-\varepsilon\le\phi''\le1+\varepsilon
 \quad\hbox{on }J,\qquad 0\le\varepsilon\lt 1. \tag{M1}
$$

The explicit Lagrange construction of Section 3 is one permissible choice. Its number of terms and coefficients are fixed independently of the observation noise.

Actual observed raw frequencies need only satisfy

$$
 \widetilde w_{ij}=\frac{k_j+\xi_{ij}}{r_i},\qquad
 |\xi_{ij}|\le\rho\lt u,\qquad \widetilde w_{ij}\in I_i. \tag{M2}
$$

The actual frequencies $\widetilde w_{ij}$ are calibrated and known when normalizing the complex observations. In particular, their true values are used in the factors $e^{i\widetilde w_{ij}a_ic}$ and $1/\widetilde w_{ij}$. The bound $\rho$ measures the failure of the two actual effective frequencies to equal the chosen common target, rather than an unknown instrumental frequency error. This section does not absorb uncertainty in $a_i,b,c,y_0$, in a baseline prediction, or in the raw frequency calibration itself. Those require separately justified bounds. If the baseline response is itself measured, the raw error below must already include its error.

Let

$$
 D_i(w)=F_\psi(w,y_0;a_i)-F_{\psi_0}(w,y_0;a_i),
 \qquad
 |D_{ij}^{\mathrm{obs}}-D_i(\widetilde w_{ij})|
 \le\eta_{ij}. \tag{M3}
$$

#### 6.2. A response derivative proportional to the actual potential error

For any real effective frequency $k$, define the centered compact response

$$
 V_i(k)=\int\left[e^{ik(X_i-t_0)}-e^{ik(R-t_0)}\right]d\mu.
$$

For positive $k$, the exact raw-response relation is

$$
 V_i(k)=e^{-ikt_0}e^{i(k/r_i)a_ic}
             \frac{2\pi i}{(k/r_i)|B|}D_i(k/r_i). \tag{M4}
$$

Set

$$
 M_\rho=\sqrt{1+(v+\rho)^2T^2}
 \le1+(v+\rho)T.
$$

Then for every nominal node and permitted offset,

$$
 |V_i(k_j+\xi_{ij})-V_i(k_j)|
 \le |\xi_{ij}|\lambda_i M_\rho\,s. \tag{M5}
$$

*Proof.* For fixed $k$, write $f_k(x)=(x-t_0)e^{ik(x-t_0)}$. On the whole interval $J$,

$$
 |f_k'(x)|=|1+ik(x-t_0)|
 \le\sqrt{1+k^2T^2}.
$$

The segment from $R$ to $X_i$ lies in $J$. Consequently

$$
 \left|\partial_k\left[e^{ik(X_i-t_0)}
                        -e^{ik(R-t_0)}\right]\right|
 =|f_k(X_i)-f_k(R)|
 \le\lambda_i|h|\sqrt{1+k^2T^2}.
$$

Bounded delay variables justify differentiating under the integral. Integrate this inequality between $k_j$ and $k_j+\xi_{ij}$, use $|k|\le v+\rho$, and use $\int|h|d\mu\le s$, since $\mu$ is a probability measure. This proves (M5). The factor $s$ is essential: at the anchor, the relative response and its frequency derivative both vanish.

#### 6.3. Observable quadratic inequality

Normalize each actual observation at its actual frequency:

$$
 \widehat V_{ij}=
 e^{-i(k_j+\xi_{ij})t_0}
 e^{i\widetilde w_{ij}a_ic}
 \frac{2\pi i}{\widetilde w_{ij}|B|}D_{ij}^{\mathrm{obs}}.
$$

The coefficient denominators below remain the **nominal** $k_j^2$, because they define the convex function (M1). Define

$$
 \widehat\Gamma_i=-\sum_j\frac{L_j}{k_j^2}
                                      \operatorname{Re}\widehat V_{ij},
 \qquad
 \widehat{\mathcal J}=
       \widehat\Gamma_2/\lambda_2
       -\widehat\Gamma_1/\lambda_1.
$$

The exact nominal functional is

$$
 \Gamma_i=\int[\phi(X_i)-\phi(R)]d\mu
         =-\sum_j\frac{L_j}{k_j^2}\operatorname{Re}V_i(k_j),
 \qquad \mathcal J=\Gamma_2/\lambda_2-\Gamma_1/\lambda_1.
$$

Let

$$
 e_\rho=
 \frac{2\pi}{|B|}\sum_j\frac{|L_j|}{k_j^2}
 \left[
   \frac{r_1^2\eta_{1j}}{a_1(k_j+\xi_{1j})}
  +\frac{r_2^2\eta_{2j}}{a_2(k_j+\xi_{2j})}
 \right], \tag{M6}
$$

and

$$
 B_\xi=M_\rho\sum_j\frac{|L_j|}{k_j^2}
                         (|\xi_{1j}|+|\xi_{2j}|)
 \le2\rho M_\rho\sum_j\frac{|L_j|}{k_j^2}. \tag{M7}
$$

Equations (M3)–(M5) give

$$
 |\widehat{\mathcal J}-\mathcal J|
       \le e_\rho+B_\xi s. \tag{M8}
$$

If only the bound $\rho$ is used for these constants, (M6) is at most

$$
 \overline e_\rho=
 \frac{2\pi}{|B|}\sum_j\frac{|L_j|}{k_j^2(k_j-\rho)}
 \left[\frac{r_1^2}{a_1}\eta_{1j}
       +\frac{r_2^2}{a_2}\eta_{2j}\right]. \tag{M9}
$$

The secant identity from Section 3 supplies

$$
 A Q\le\mathcal J\le A_+Q,
 \quad
 A=\frac{1-\varepsilon}{2}(\lambda_2-\lambda_1)>0,
 \quad
 A_+=\frac{1+\varepsilon}{2}(\lambda_2-\lambda_1).
$$

Therefore, with $U=\widehat{\mathcal J}+e_\rho$,

$$
 A s^2-B_\xi s-U\le0. \tag{M10}
$$

#### Correct consistency branch and upper endpoint

If

$$
 B_\xi^2+4AU\lt 0, \tag{M11}
$$

the observations are inconsistent with the stated candidate and error contract: the left-hand quadratic in (M10) is strictly positive for every real $s$. This is a sufficient inconsistency test; passing it does not prove existence of an admissible lens.

Otherwise, every admissible candidate satisfies

$$
 \boxed{\quad
 s\le\frac{B_\xi+\sqrt{B_\xi^2+4AU}}{2A}.
 \quad} \tag{M12}
$$

This formula is valid even when $U\lt 0$, provided (M11) does not hold. In that case the quadratic also imposes the positive lower root as a lower bound. In particular, **a negative $U$ alone is not an inconsistency certificate once mismatch is allowed**. When $B_\xi=0$, (M11) reduces to $U\lt 0$, exactly as in the matched certificate.

After applying the inconsistency branch, the convenient weaker upper bound is

$$
 \boxed{\quad
 s\le\frac{B_\xi}{A}+
               \sqrt{\frac{\max(U,0)}{A}}.
 \quad} \tag{M13}
$$

For $U\ge0$, use
$\sqrt{B_\xi^2+4AU}\le B_\xi+2\sqrt{AU}$.
For $U\lt 0$ with nonnegative discriminant, the exact upper root is at most $B_\xi/A$. The positive-part notation in (M13) is thus a proven simplification of (M12), never a way to suppress (M11).

For completeness, the other side of (M8) gives the additional lower constraint

$$
 \widehat{\mathcal J}-e_\rho\le A_+s^2+B_\xi s.
$$

If its left side is positive, it yields

$$
 s\ge
 \frac{-B_\xi+\sqrt{B_\xi^2+
        4A_+(\widehat{\mathcal J}-e_\rho)}}{2A_+}.
$$

These scalar inequalities can be intersected with the prior $0\le s\le H$ if desired; no claim of sufficient consistency is made.

#### 6.4. Uniform near-matching stability scale

Suppose the **true** raw relative samples satisfy

$$
 |D_i(\widetilde w_{ij})|\le\delta.
$$

Define the fully explicit raw coefficient

$$
 E_\rho=
 \frac{2\pi}{|B|}\sum_j\frac{|L_j|}{k_j^2(k_j-\rho)}
 \left(\frac{r_1^2}{a_1}+\frac{r_2^2}{a_2}\right).
$$

Constructing the statistic from these true off-target samples gives
$|\widehat{\mathcal J}|\le E_\rho\delta$, and (M10) implies

$$
 \boxed{\quad
 \|h\|_{L^2(\mu)}
 \le \frac{2\rho M_\rho}{A}\sum_j\frac{|L_j|}{k_j^2}
       +\sqrt{\frac{E_\rho}{A}}\,\sqrt\delta.
 \quad} \tag{M14}
$$

For measured rather than true raw values, if $|D_{ij}^{\mathrm{obs}}|\le\delta_{\rm obs}$ and $\eta_{ij}\le\delta_{\rm noise}$, the same displayed bound holds with $\delta=\delta_{\rm obs}+\delta_{\rm noise}$.

Fix any $\rho_0\lt u$. For all $0\le\rho\le\rho_0$, replace $M_\rho,E_\rho$ by $M_{\rho_0},E_{\rho_0}$ to obtain constants independent of both $\rho$ and $\delta$. Thus the precise scale supplied by this upper certificate is

$$
 \|h\|_{L^2(\mu)}\le C_1\rho+C_2\sqrt\delta.
$$

The constants may be large because the nominal convex certificate can have large coefficient norms. No matching lower bound in $\rho$, optimal design claim, or instrument forecast is established here.

#### 6.5. Scope and compatibility with finite-design ambiguity

At $\rho=0$, finitely many exact matched responses identify the special baseline in this bounded class. At nonzero mismatch and zero raw residual, (M14) only restricts the size of any exact ambiguity to an $O(\rho)$ neighbourhood of that baseline. This is compatible with exact local nonuniqueness for unaligned finite designs: a family of arbitrarily small nonzero alternatives can lie inside that neighbourhood. The existence of such alternatives alone does not establish the sharp $\rho$ scale.

The same proof extends to two noncritical positive strengths with either sign of $r_i$: set the positive effective frequency to $|r_i|w$, center the normalized response with the sign $\operatorname{sgn}(r_i)$, order the real slopes $\lambda_i=a_i/r_i$, use $|\lambda_i|$ in (M5), and take the ordered positive slope difference in $A$. Cosine observability is unchanged by the sign, and the raw-noise factors remain $r_i^2/a_i$. Critical $r_i=0$ requires a separate design. The main formulas above already settle the originally proposed subcritical-strength case without relying on that extension.



### 7. Every finite design fails at nonaffine polynomial radial references

#### 7.1. Statement and exact quantifiers

Fix a source position $y_0$, write $R=|x-y_0|^2/2$, and fix an annulus

$$
 \mathcal A=\{x:A\lt R(x)\lt B\},\qquad 0\lt A\lt B\lt \infty.
$$

Let $\psi_0$ be a genuine smooth radial physical potential about $y_0$:

$$
 \Delta\psi_0=2\kappa_0,\qquad
 \kappa_0\in C_c^\infty(\mathbb R^2),\quad \kappa_0\ge0.
$$

Its additive constant is fixed. Suppose on a neighbourhood of the closed annulus it satisfies

$$
 \psi_0(x)=P(R(x)),\qquad P\in\mathbb R[R],
 \quad \deg P\ge2,
 \quad P'(R)+RP''(R)>0. \tag{N1}
$$

The existence of the global physical baseline is part of (N1). Section 7.6 gives sufficient conditions for constructing one and explains why positivity of $P'+RP''$ alone is not a sufficient global extension hypothesis.

**Theorem N1 (every finite design has a nontrivial exact physical family).**
For every integer $m\ge1$ and every list of mutually distinct pairs

$$
 \mathscr D=\{(a_j,w_j):1\le j\le m\},
 \qquad a_j>0,\quad w_j>0,
$$

there exist $t_*>0$ and a smooth family

$$
 \psi_t=\psi_0+h_t,\qquad |t|\lt t_*,
 \qquad h_t\in C_c^\infty(\mathcal A),
 \qquad h_0=0,
$$

such that:

- $h_t\ne0$ and is nonradial whenever $0\lt |t|\lt t_*$;
- $\kappa_t=\kappa_0+\Delta h_t/2$ is smooth, compactly supported and nonnegative;
- all $\psi_t$ have the same total mass, exterior potential and additive normalization as $\psi_0$;
- at the fixed source, all the finite raw complex observations agree exactly:
  $$
   F_{\psi_t}(w_j,y_0;a_j)
   =F_{\psi_0}(w_j,y_0;a_j),\qquad 1\le j\le m;
  $$
- $h_t\to0$ in every prescribed finite $C^s$ norm as $t\to0$, and thus the family can be placed inside any prescribed positive amplitude and finite-regularity proximity budgets.

The family may be taken in the form

$$
 h_t(R,\theta)=t\chi(R)\cos\theta+
                     \sum_{\ell=1}^{2m}z_\ell(t)v_\ell(R),
 \qquad z(0)=z'(0)=0, \tag{N2}
$$

where all $v_\ell$ and the fixed nonzero $\chi$ are smooth with compact support in $(A,B)$. Their supports may be placed inside a fixed smaller annulus before the finite design is chosen. The coefficients, admissible size of $t$, and proximity constants may depend on $P$ and the finite design. No uniform lower bound on $t_*$, and no simultaneous ambiguity for a continuum of frequencies, is asserted.

Repeated observation pairs can simply be removed, so allowing repetitions does not change the nonuniqueness conclusion.

#### 7.2. Polynomial phase separation

Define the real polynomial phases

$$
 q_j(R)=w_jR-a_jw_jP(R).
$$

The $2m$ polynomials $q_1,-q_1,\ldots,q_m,-q_m$ have pairwise nonconstant differences.

Indeed, let $s,t\in\{-1,1\}$. Then

$$
 s q_j-t q_k
   =(s w_j-t w_k)R
    -(s a_jw_j-t a_kw_k)P(R). \tag{N3}
$$

Because $\deg P\ge2$, this is constant only if the coefficient of $P$ is zero and then the coefficient of $R$ is zero. The latter gives $s w_j=t w_k$; positivity of the frequencies forces $s=t$ and $w_j=w_k$. The former then gives $a_j=a_k$. Thus only the identical signed index can have a constant difference. This argument also covers $j=k,s\ne t$. The constant coefficient of $P$ causes no exception.

The nonaffine hypothesis is decisive here. When $P(R)=bR+c$, distinct observations can have the same effective linear frequency $w(1-ab)$, so their phases may differ only by a constant.

#### 7.3. Independence of polynomial exponentials: a complete proof

**Lemma N2.** Let $Q_1,\ldots,Q_N$ be real polynomials whose pairwise differences are nonconstant. Then the entire functions $e^{iQ_\nu(z)}$, $1\le\nu\le N$, are complex-linearly independent. Consequently their restrictions to any nonempty open real interval are complex-linearly independent.

*Proof.* Let $D\ge1$ bound their degrees, and choose the explicit ray angle

$$
 \vartheta=\frac{\pi}{2(D+1)}.
$$

For a difference $Q_\nu-Q_\mu$, let $c z^d$ be its highest-degree term. Here $1\le d\le D$ and $c\in\mathbb R\setminus\{0\}$. Along $z=r e^{i\vartheta}$,

$$
 \operatorname{Re}\bigl(iQ_\nu(z)-iQ_\mu(z)\bigr)
 =-c\sin(d\vartheta)r^d+O(r^{d-1}). \tag{N4}
$$

Since $0\lt d\vartheta\lt \pi/2$, the leading coefficient is nonzero. Thus every such real-part difference tends to either $+\infty$ or $-\infty$, with a fixed sign for all sufficiently large $r$. There are only finitely many pairs, so beyond one radius the real parts have a strict fixed total ordering. In particular there is a unique maximal index $\nu_*$, and for every other index

$$
 \left|e^{iQ_\nu(r e^{i\vartheta})-iQ_{\nu_*}(r e^{i\vartheta})}\right|
 \longrightarrow0.
$$

If $\sum_\nu c_\nu e^{iQ_\nu(z)}\equiv0$, divide by the nonvanishing maximal exponential and let $r\to\infty$. This gives $c_{\nu_*}=0$. Remove that term and repeat in the same fixed ordering; all coefficients vanish. Finally, a relation on an open real interval extends to an entire identity by the identity theorem. This proves the last assertion as well. $\square$

Apply the lemma to the phases from Section 7.2. If real coefficients $\alpha_j,\beta_j$ satisfy

$$
 \sum_j\bigl[\alpha_j\cos q_j(R)+\beta_j\sin q_j(R)\bigr]=0
$$

on an open subinterval of $(A,B)$, expand the sine and cosine:

$$
 \sum_j\frac{\alpha_j-i\beta_j}{2}e^{iq_j(R)}
       +\frac{\alpha_j+i\beta_j}{2}e^{-iq_j(R)}=0.
$$

Lemma N2 forces every coefficient to vanish. Hence the $2m$ real functions

$$
 f_{2j-1}(R)=\cos q_j(R),\qquad
 f_{2j}(R)=\sin q_j(R) \tag{N5}
$$

are linearly independent on every open subinterval of the annulus.

The lemma deliberately uses polynomial phases. It does not prove, and this section does not claim, the same statement for every nonaffine smooth radial profile.

#### 7.4. Full-rank radial Jacobian and exact nonlinear compensation

Choose $\zeta\in C_c^\infty((A,B))$, $\zeta\ge0$, strictly positive on a nonempty open subinterval. Define the Gram matrix

$$
 G_{k\ell}=\int_A^B\zeta(R)f_k(R)f_\ell(R)\,dR.
$$

For any nonzero real vector $c$,

$$
 c^TGc=\int_A^B\zeta(R)
                    \left(\sum_kc_kf_k(R)\right)^2dR>0.
$$

If this integral were zero, continuity would make the combination vanish on the open interval where $\zeta>0$, contradicting (N5). Thus $G$ is positive definite. The radial functions

$$
 v_\ell(R)=\zeta(R)\sum_{s=1}^{2m}(G^{-1})_{s\ell}f_s(R)
 \tag{N6}
$$

satisfy the exact duality equations

$$
 \int_A^B f_k(R)v_\ell(R)\,dR=\delta_{k\ell}. \tag{N7}
$$

All of these functions are real and smooth. Since their support stays away from $R=0$, their radial extensions are smooth on the plane.

The compact raw difference for any smooth $h$ supported in the annulus is

$$
 D_j(h)=\frac{w_j}{2\pi i}
 \int_A^B\int_0^{2\pi}e^{iq_j(R)}
             \bigl(e^{-ia_jw_jh(R,\theta)}-1\bigr)
                                       \,d\theta\,dR. \tag{N8}
$$

Here $dx=dR\,d\theta$. To display the Jacobian without irrelevant nonzero scalar blocks, define the equivalent complex residual

$$
 \mathcal M_j(h)=\frac{1}{-ia_jw_j}
 \int_A^B e^{iq_j(R)}
       \left[\frac1{2\pi}\int_0^{2\pi}
          \bigl(e^{-ia_jw_jh(R,\theta)}-1\bigr)d\theta\right]dR.
 \tag{N9}
$$

The exact relation is

$$
 D_j(h)=-a_jw_j^2\mathcal M_j(h). \tag{N10}
$$

Thus setting $\mathcal M_j=0$ imposes equality of the actual raw response; the normalization neither adds data nor changes the zero constraint.

At the reference, differentiation under the compact integral gives

$$
 D\mathcal M_j(0)[h]
 =\int_A^B e^{iq_j(R)}
                \left[\frac1{2\pi}\int_0^{2\pi}h(R,\theta)d\theta\right]dR.
 \tag{N11}
$$

For radial $h=v_\ell$, equations (N7) make the real Jacobian of $(\mathcal M_j)_{j=1}^m$ the identity. Choose a nonzero $\chi\in C_c^\infty((A,B))$ and put

$$
 u(R,\theta)=\chi(R)\cos\theta.
$$

Its angular average is zero, so (N11) gives $D\mathcal M_j(0)[u]=0$ for every $j$.

Now define a map from $\mathbb R\times\mathbb R^{2m}$ to $\mathbb R^{2m}$ by taking the real and imaginary parts, in the order (N5), of

$$
 \mathcal M_j\left(tu+\sum_{\ell=1}^{2m}z_\ell v_\ell\right).
$$

The map is smooth (indeed real analytic), vanishes at $(0,0)$, has identity derivative in $z$, and has zero derivative in $t$ there. The finite-dimensional implicit function theorem therefore gives a smooth $z(t)$ near zero with

$$
 z(0)=0,\qquad z'(0)=0,\qquad z(t)=O(t^2),
$$

for which all residuals vanish exactly. This proves the equal-data part of (N2). The map is also unchanged by $t\mapsto-t$, by changing $\theta$ to $\theta+\pi$, so local uniqueness permits $z(t)$ to be taken even; evenness is not needed for the main conclusion.

The angular mode of $h_t$ is exactly $t\chi(R)\cos\theta$. A radial compensation cannot cancel it, so $h_t$ is nonzero and nonradial for every sufficiently small nonzero $t$. In any disk containing the annulus, radial-angular orthogonality also gives

$$
 \|h_t\|_{L^2(\mu)}^2
   =t^2\|u\|_{L^2(\mu)}^2+O(t^4),
 \qquad \|u\|_{L^2(\mu)}>0. \tag{N12}
$$

This is exact nonlinear ambiguity, not merely a nontrivial kernel of the linearized observation map.

#### 7.5. Physical positivity, exterior field, and smallness

All perturbation basis functions are supported in one compact subset $K\Subset\mathcal A$. There is a positive margin

$$
 \kappa_*:=\min_K\kappa_0>0.
$$

For each fixed finite $s$, finite dimensionality and $z(t)=O(t^2)$ give

$$
 \|h_t\|_{C^s}\le C_s|t|
$$

for sufficiently small $t$, with constants allowed to depend on the design and baseline. Reduce $t_*$ so that $\|\Delta h_t\|_\infty\le\kappa_*$. Then on $K$,

$$
 \kappa_t=\kappa_0+\tfrac12\Delta h_t\ge\tfrac12\kappa_*>0,
$$

and outside $K$ the density is unchanged. Hence it is a genuine nonnegative compact density, not a signed-density construction.

For completeness, the compact-potential identity is

$$
 \frac1{2\pi}\int_{\mathbb R^2}\Delta h_t(z)
                           \log|x-z|\,dz=h_t(x),
 \qquad \int_{\mathbb R^2}\Delta h_t=0. \tag{N13}
$$

It follows from integration by parts and $\Delta\log|x|=2\pi\delta_0$. Since the physical Poisson convention is $\Delta\psi=2\kappa$, (N13) shows that the Newtonian potential generated by the density change $\Delta h_t/2$ is exactly $h_t$, with no extra exterior harmonic term or additive phase. The total mass is unchanged, and the potential is identical outside $K$. Taking $t$ smaller fits any specified positive amplitude or finite $C^s$ budget. This completes Theorem N1.

#### 7.6. Global physical extension of polynomial annular data

An arbitrary polynomial with $\kappa_P=P'+RP''>0$ on an annulus need not be the restriction of a nonnegative radial lens. A smooth radial physical lens must satisfy

$$
 R P'(R)=\int_0^R\kappa_0(s)\,ds\ge0. \tag{N14}
$$

For example, $P(R)=-100R+R^2$ has $\kappa_P=-100+4R>0$ near $R=30$, while $P'(30)=-40$, so such annular data cannot have the required global extension. The main theorem avoids this problem by starting with an actual physical baseline.

A convenient sufficient extension criterion is

$$
 \kappa_P>0\text{ on a neighbourhood of }[A,B],
 \qquad P'(A)>0. \tag{N15}
$$

To prove it, choose a small collar around $[A,B]$ on which $\kappa_P>0$. Take a nonnegative smooth cutoff $\eta$, equal to one on $[A,B]$, supported in that collar. By narrowing only the collar below $A$, ensure

$$
 c_{\rm collar}:=\int_0^A\eta(R)\kappa_P(R)\,dR
                   \lt  A P'(A).
$$

Choose a nonnegative smooth inner bump $\beta$, supported strictly below the collar and above zero, with $\int\beta=1$, and set

$$
 \kappa_0(R)=\eta(R)\kappa_P(R)
             +\bigl(AP'(A)-c_{\rm collar}\bigr)\beta(R).
$$

This is nonnegative, smooth and compactly supported, equals $\kappa_P$ on $[A,B]$, and has prescribed enclosed mass $AP'(A)$ at $A$. For $A\le R\le B$,

$$
 \int_0^R\kappa_0(s)ds
   =AP'(A)+\int_A^R\kappa_P(s)ds=RP'(R).
$$

The radial potential defined by $\psi_0'(R)=R^{-1}\int_0^R\kappa_0(s)ds$ therefore has derivative $P'(R)$ on the annulus. Choose its global additive constant so that $\psi_0=P$ there. It is smooth at the origin because the constructed density vanishes near the origin, and it has the standard logarithmic far field of a compact radial lens. If equality on a neighbourhood of the closed annulus is desired, apply the construction first to a slightly larger closed interval satisfying the same conditions. This proves a concrete sufficient global realization.

#### 7.7. An arbitrarily small departure from an affine core, within one common exterior class

The finite-design obstruction can occur arbitrarily close to an affine core while preserving even the exterior field across the reference family itself.

Fix $b>0$, a research disk $0\le R\le R_*$, and a larger radius $R_+>R_*$. Start with a smooth compact nonnegative radial density equal to $b$ for $R\le R_+$. Its physical potential is

$$
 \psi_b=bR+c\qquad(0\le R\le R_+).
$$

Choose $\chi_0\in C_c^\infty([0,R_+))$, equal to one on a neighbourhood of $[0,R_*]$, and put

$$
 \Phi(R)=\chi_0(R)R^2,\qquad
 \psi_\epsilon=\psi_b+\epsilon\Phi(R). \tag{N16}
$$

Here smoothness of $\chi_0$ at zero is understood in the radial variable $R$; it can be chosen constant near zero, so $\Phi(R(x))$ is smooth on the plane. The potential perturbation is compactly supported inside the larger positive-density core. Set

$$
 C_\Phi=\sup_{R\ge0}|\Phi'(R)+R\Phi''(R)|\lt \infty.
$$

For $|\epsilon|\le b/(2C_\Phi)$, its new density remains at least $b/2$ on the modified region, and is unchanged elsewhere. Identity (N13) implies that every $\psi_\epsilon$ has the same mass, exterior potential and additive normalization as $\psi_b$. On the research disk,

$$
 P_\epsilon(R)=bR+c+\epsilon R^2,
 \qquad \kappa_\epsilon=b+4\epsilon R. \tag{N17}
$$

These baseline potentials converge to $\psi_b$ in every global finite $C^s$ norm of their compact difference. For every sufficiently small $\epsilon\ne0$, Theorem N1 applies on any fixed interior annulus, and therefore **every finite positive strength-frequency design has nontrivial exact physical alternatives to $\psi_\epsilon$**. The alternatives can satisfy any fixed positive amplitude prior. At $\epsilon=0$, the finite matched-frequency convex certificate from Section 3 does certify the affine anchor under its stated range and sampling hypotheses.

The quantifier order is

$$
 \begin{gathered}
 \text{for every sufficiently small nonzero }\epsilon,\\
 \text{for every finite design }\mathscr D,\\
 \text{there exists a nontrivial local exact family.}
 \end{gathered}
$$

The local family and its admissible parameter radius may depend on both $\epsilon$ and $\mathscr D$. In a design matched for the affine core, the Gram matrix can become singular as $\epsilon\to0$; no uniform inverse bound or uniform ambiguity radius across this limit is supplied. Thus the result does not contradict the finite affine certificate. It shows that the latter's exact singleton-fiber property is not preserved by these arbitrarily small smooth nonaffine changes of the anchor, even with a common exterior field and total mass.

#### 7.8. The same nonaffine anchor retains exact two-band uniqueness

Fix two strengths $0\lt a_1\lt a_2\lt 1/b$. If additionally

$$
 |\epsilon|\le\frac{1-a_2b}{4a_2R_*},
$$

then throughout the research disk

$$
 f_i'(R)=1-a_i(b+2\epsilon R)
 \ge\frac{1-a_2b}{2}>0.
$$

For such $\epsilon$, Part II, Theorem 8.1 applies: exact calibrated raw response equality at these two strengths on any two nonempty open positive frequency intervals forces every continuous compact-difference candidate supported inside the research disk to equal $\psi_\epsilon$. Its hypotheses are now explicitly verified. The theorem uses exact continuum information and gives no stability conclusion by itself.

Consequently one and the same small nonzero quadratic-core anchor has the following two properties:

- every finite list of positive strength-frequency observations admits arbitrarily close nontrivial physical exact alternatives;
- exact open-frequency-band observations at the two fixed subcritical strengths identify that anchor.

This establishes a finite-versus-continuum sampling distinction outside the affine-core case. It does not prove failure of a square-root noisy-band bound for nonaffine cores, and it does not supply a modulus for their continuum data. It also does not classify arbitrary smooth nonpolynomial radial baselines, multiple source positions, intensity-only data, or unknown exterior/phase calibration. Those are separate questions.



### 8. Verification, reuse and scientific limits

The exact rational diagnostic constructs four finite certificates with 3, 8, 15 and 27 nodes per strength. It verifies 53 polynomial interpolation identities, 375 rational secant sandwiches, three invalid-input rejections, and the exact two-sample constant $33/46$. These are finite diagnostic checks; the universal proofs are Sections 3–6. The high, narrow example $[10,10.01]$ with delay half-width one has a weighted raw-noise coefficient norm $B_n=\sum_j|L_j|/k_j^3$ of approximately $10^{93}$, while its ordinary coefficient norm $\sum_j|L_j|$ is approximately $10^{96}$. Accordingly an existence theorem must not be interpreted as a low-cost measurement scheme.

A separate script evaluates raw complex responses of smooth nonnegative-density lens perturbations. It uses the explicit annular bump
$$
 \chi(R)=\exp\{1-(1-z^2)^{-1}\},\qquad z=4(R-1/2),
$$
on $|z|\lt 1$, smoothly continued by zero, and integrates the angular dependence using a Bessel series. Four amplitudes verify the matched two-sample inequality. Three nonlinear solver runs illustrate the unpaired exact-family theorem; their small residuals are numerical evidence only, not its proof. The run at amplitude $5\times10^{-6}$ returns a nonconvergence flag despite its small residual; that flag is retained and no convergence claim is made for it. Gauss–Legendre checks at 160 and 320 radial nodes agree to the recorded tolerance. The formula
$e^{1-y}y^p\le3p!$, $y\ge1$, gives conservative analytic derivative bounds used to certify positive density for the displayed amplitudes. Four symbolic identities separately check moment elimination, the cancellation sign and the rational raw-data constant. There is no claim that numerical quadrature or symbolic manipulation is a proof-assistant verification.

The finite-band upper certificate is transferable to any probability-space phase observation of the form
$$
 Z_i(k)=\mathbb E(e^{ik(R-\lambda_i h)}-e^{ikR})
$$
with known bounded $R,h$, distinct real nonzero $\lambda_i$, a common observable effective band, and known complex phases. The secant identity and trigonometric construction need no radiality or absolute continuity of the underlying probability measure. This statement follows from the exact pointwise proof and dominated integration, and does not assert a new application to an unspecified physical apparatus. The support-preserving lower construction in Section 4 uses additional product coordinates and the physical Poisson margin, which must be checked anew in any other model.

The exact modulus in the separated regime, the general endpoint-contact regime, a sharp lower dependence on near-matching tolerance, and noisy continuum inference for general nonuniform radial baselines remain open within this study. Section 7 does close the stated finite-sampling obstruction for nonaffine polynomial radial profiles. The limits on calibration and channel availability listed in Section 1 are essential. Published detector-oriented discrimination results concern a different contract and are not superseded by a theorem that assumes those nuisance quantities are known.

### 9. Sources for Part I and retained predecessors

The bibliography records publicly verifiable primary versions. A bounded literature search found no paper with the complete matched-band / separated-band / finite-unmatched quantifiers proved here; this is not an exhaustive priority certification. Original method attribution is stated in Section 1.

- **[S1]** Mikhail Isaev, Roman G. Novikov. *Hölder-logarithmic stability in Fourier synthesis*. Inverse Problems 36(12), 125003 (2020). DOI: [10.1088/1361-6420/abb5df](https://doi.org/10.1088/1361-6420/abb5df). [Primary version](https://arxiv.org/pdf/2005.01414). Checked scope: Abstract and problem model; Lemma 2.1, Theorem 2.2, Corollary 2.3; Theorem 3.1 and optimality discussion.

- **[S2]** Dmitry Batenkov, Laurent Demanet, Hrushikesh N. Mhaskar. *Stable soft extrapolation of entire functions*. Inverse Problems 35(1), 015011 (2019). DOI: [10.1088/1361-6420/aaedde](https://doi.org/10.1088/1361-6420/aaedde). [Primary version](https://arxiv.org/pdf/1806.09749). Checked scope: Abstract; Sections 1.1–1.2 data and growth class; Section 2 main upper and minimax statements.

- **[S3]** Roy R. Lederman, Stefan Steinerberger. *Lower Bounds for Truncated Fourier and Laplace Transforms*. Integral Equations and Operator Theory 87(4), 529–543 (2017). DOI: [10.1007/s00020-017-2364-z](https://doi.org/10.1007/s00020-017-2364-z). [Primary version](https://arxiv.org/pdf/1605.03866). Checked scope: Abstract, Section 2.3 Theorem 3, local context.

- **[S4]** Jean-Marc Azaïs, Yohann de Castro, Fabrice Gamboa. *Spike detection from inaccurate samplings*. Applied and Computational Harmonic Analysis 38(2) (2015). DOI: [10.1016/j.acha.2014.03.004](https://doi.org/10.1016/j.acha.2014.03.004). [Primary version](https://arxiv.org/pdf/1301.5873). Checked scope: Abstract and observation model; Definition 2.2; Theorems 2.1–2.2 and Fourier/moment examples.

- **[S5]** Hernán García, Camilo Hernández, Mauricio Junca, Mauricio Velasco. *Approximate super-resolution of positive measures in all dimensions*. Applied and Computational Harmonic Analysis 52, 251–278 (2021). DOI: [10.1016/j.acha.2020.02.001](https://doi.org/10.1016/j.acha.2020.02.001). [Primary version](https://arxiv.org/pdf/1809.05994). Checked scope: Section 1; Definition 4.1; Theorem 4.4 and its proof.

- **[S6]** Geoffrey Schiebinger, Elina Robeva, Benjamin Recht. *Superresolution without separation*. Information and Inference 7(1), 1–30 (2018); online 2017-05-29. DOI: [10.1093/imaiai/iax006](https://doi.org/10.1093/imaiai/iax006). [Primary version](https://arxiv.org/pdf/1506.03144). Checked scope: Section 1 main model and theorems; Section 3.3 noise discussion; conclusions.

- **[S7]** Stefano Savastano, Giovanni Tambalo, Hector Villarrubia-Rojo, Miguel Zumalacárregui. *Weakly lensed gravitational waves: Probing cosmic structures with wave-optics features*. Physical Review D 108, 103532 (2023), published 2023-11-22. DOI: [10.1103/PhysRevD.108.103532](https://doi.org/10.1103/PhysRevD.108.103532). [Primary version](https://arxiv.org/html/2306.05282v2). Checked scope: Abstract; Section V.1 Lens reconstruction, equations 50–51 and context.

- **[S8]** Ashish Kumar Meena. *Which gravitational lensing degeneracies are broken in wave-optics?*. Physical Review D 110, 103024 (2024), published 2024-11-18. DOI: [10.1103/PhysRevD.110.103024](https://doi.org/10.1103/PhysRevD.110.103024). [Primary version](https://arxiv.org/html/2409.00145v2). Checked scope: Sections 3–5, especially local/global transformations, monopole and generalized mass-sheet examples.

- **[S9]** Anson Chen, Paolo Cremonese, Jose María Ezquiaga, David Keitel. *Invariance transformations in wave-optics lensing: Implications for gravitational-wave astrophysics and cosmology*. Physical Review D 110, 123015 (2024), published 2024-12-06. DOI: [10.1103/PhysRevD.110.123015](https://doi.org/10.1103/PhysRevD.110.123015). [Primary version](https://arxiv.org/html/2408.03856v2). Checked scope: Abstract and Section III.2 transformation formula/model; Section IV method and model scope, not independent replication of numerical inference.

- **[S10]** Han Gil Choi, Sunghoon Jung, Philip Lu, Volodymyr Takhistov. *Coexistence Test of Primordial Black Holes and Particle Dark Matter from Diffractive Lensing*. Physical Review Letters 133, 101002 (2024), published 2024-09-05. DOI: [10.1103/PhysRevLett.133.101002](https://doi.org/10.1103/PhysRevLett.133.101002). [Primary version](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.133.101002). Checked scope: Publisher metadata and abstract; author main article and Supplemental Material I.1–I.2 and II.1.


- **[S12]** T. Karmakar and A. N. Jordan. *Beyond Superoscillation: General Theory of Approximation with Bandlimited Functions*. Author version [arXiv:2306.03963](https://arxiv.org/abs/2306.03963); journal DOI [10.1088/1751-8121/ad09ec](https://doi.org/10.1088/1751-8121/ad09ec). Used for attribution of finite-interval bandlimited shape approximation, not as a proof of the lens theorem.

- **[S13]** P. J. S. G. Ferreira and A. Kempf. *Superoscillations: Faster Than the Nyquist Rate*. IEEE Transactions on Signal Processing 54(10), 3732–3740 (2006). DOI [10.1109/TSP.2006.877642](https://doi.org/10.1109/TSP.2006.877642). Used for the distinction between bandlimited approximation and dynamic-range cost.

- **[P1]** *Finite-track physical nonuniqueness of wave-optics gravitational lenses*. Retained predecessor. No claim from it is counted as a Part I increment.

- **[P2]** *Transverse-jet threshold for wave-optics lens identification*. Retained predecessor. Its fixed-strength derivative thresholds remain separate from this finite-frequency problem.

- **[P3]** *Strength diversity, exact ambiguity fibers, and two-strength certification of wave-optics gravitational lenses*. Full earlier companion reproduced as Part II. Its equations, statements and proofs are retained; only document heading levels are changed in this combined presentation.

## Part II. Inherited complete companion

The following complete earlier text preserves the exact scientific baseline. Its theorem and reference numbering is local to Part II. No result in this part is represented as new in Part I. The original independent manuscript is preserved byte for byte at the hash listed under [P3].


### Abstract

We study the exact scalar thin-lens response of a fixed gravitational potential under known lensing-strength variation, with compact potential differences and calibrated complex amplitudes. On a straight source track, the full strength-dependent response is equivalent to its first two weak-strength coefficient fields. These determine an unordered pair of potential values at every reflected pair of points. We classify the complete smooth data fiber at every baseline: reflection-invariant branch choices are admissible exactly when their difference is flat on the switching interface and has compact support. Every such switch preserves nonnegative Poisson density. Line fibers are totally disconnected, whereas point-source data admit continuous physical rearrangement families in a stated nonaxisymmetric class. Separately, two distinct finite positive strengths suffice to identify a specified radial baseline with strictly increasing delay profiles among arbitrary two-dimensional candidates; each single strength can fail in the same physical class. A computable convex-gap certificate gives sharp square-root stability in Wasserstein distance between the two delay distributions. In a uniform-density core, two relative second moments equal the squared potential error through an explicit identity, with a finite low-frequency error certificate. We also supply the nonlinear physical counterpart of the classical finite-line reflection-group criterion and a transverse derivative criterion. Circular means, smooth-root switching, moment transforms and extremal transport principles are established tools and are explicitly credited. The finite-strength conclusions are anchored certification results with known exterior field and phase calibration, not generic two-redshift reconstruction or a detector forecast.

### 1. Question, prior results and scope

Wave-optics lensing can distinguish models that share geometric images, but that fact does not establish unrestricted inverse uniqueness. Meena [1] examines degeneracies through arrival-time areas; Chen et al. [2] study invariance transformations. Savastano et al. [3] already distinguish general two-dimensional nonuniqueness from inference under symmetry or other model assumptions. Choi et al. [4] establish distinguishable diffraction features in specified dressed and bare primordial-black-hole models. Our nonparametric statements do not contradict those calculations.

Two preceding manuscripts delimit the starting point. The finite-track manuscript [P1] constructs nonnegative smooth compact densities with identical external potentials, all-frequency data on any prescribed finite collection of lines, arbitrary prescribed finite source jets, and all geometric image jets. It also contains fixed-data Cantor families, fixed-resource packing lower bounds and bounded-window instability. The transverse-derivative manuscript [P2] works at a single fixed strength: under a bound of $m$ transverse sublevel intervals, normal derivatives through order $2m-1$ give a sharp identification threshold, and lower orders leave continuous exact fibers near a specified class of given baselines. All of these results are prior to the present continuation.

Here an additional acquisition variable changes the inverse problem. The same physical potential is multiplied by a known positive strength $a$. In fixed angular coordinates for one thin lens plane, source-distance factors can be placed in such a coefficient after a corresponding known frequency normalization. We assume that this normalization and the source coordinates are known. A set of strengths with a finite accumulation point supplies idealized exact information; we do not assume that an individual astronomical source can be moved to arbitrary redshifts. For the general fiber classification, we do not replace a derivative with two finite-strength samples. Section 8 uses a different extremal-coupling argument to establish a restricted but genuine two-positive-strength certification theorem for a specified radial baseline.

One new object analyzed here is the complete nonlinear data fiber at a prescribed potential. The exact line response does not merely constrain a linearized odd component: it determines an unordered pair of potential values at every mirror pair. This makes possible a full smooth-fiber description with nonnegative Poisson density and fixed exterior field. It also exposes a distinction between point-source and line-source fibers, and between uniqueness of one baseline's inverse image and local injectivity of the map on a neighborhood.

The mathematical mechanisms have close predecessors. The line kernel of the circular-mean transform is the space of reflection-odd functions. The finite-reflection-group criterion is described in Agranovsky–Quinto [5,6], with earlier attributions there; its geometry is not new. Histogram tomography relates spectral distributions and moments to transforms of powers [7]. Choosing smooth branches of two polynomial roots, and the role of infinitely flat contacts, is classical [8]. Area-preserving rearrangements and analytic continuation are also standard. The finite-strength argument additionally uses classical comonotone extremality [9] and convex-duality stability principles [10,11]. We prove the special statements needed here directly and do not assign separate originality to those tools. The novel claims are limited to the stated physical fiber classifications and the precise conversion of two lens-phase marginals into anchored uniqueness and error certificates.

### 2. Physical model and exact compact differences

Let $x,y\in\mathbb R^2$, $a>0$, and $w>0$. A physical reference potential satisfies
$$
 \Delta\psi=2\kappa,\qquad
 \psi(x)=\frac1\pi\int_{\mathbb R^2}\kappa(z)\log|x-z|\,dz+C,
 \tag{2.1}
$$
where $\kappa\in C_c^\infty(\mathbb R^2)$ is nonnegative. The additive constant is fixed in each comparison. The effective density at strength $a$ is $a\kappa$; the reference density and potential themselves are not independently changed as $a$ varies. Define
$$
 F_\psi(w,y;a)=\frac{w}{2\pi i}\operatorname{Os}\int_{\mathbb R^2}
 e^{iw(|x-y|^2/2-a\psi(x))}\,dx .
 \tag{2.2}
$$
The individual integral may be defined by a common Abel convention. Every inverse statement below uses only a compact response difference. If $h=\psi_1-\psi_2$ is compactly supported, then
$$
 D(a,w,y)=F_{\psi_1}(w,y;a)-F_{\psi_2}(w,y;a)
 =\frac{w}{2\pi i}\int e^{iw|x-y|^2/2}
 \big(e^{-iwa\psi_1(x)}-e^{-iwa\psi_2(x)}\big)\,dx .
 \tag{2.3}
$$
The integrand is zero outside a fixed compact set. On that set the potentials are bounded. Differentiation in $a,w,y$, as well as complexification on bounded parameter sets, is justified by uniform domination. In particular $D$ is entire in $a$. This statement does not require either individual oscillatory integral to be differentiated.

We will use the following standard compact-potential identity, proved in [P1, Lemma 3.1]:
$$
 \frac1{2\pi}\int\Delta f(z)\log|x-z|\,dz=f(x),
 \qquad \int\Delta f=0,\qquad f\in C_c^\infty(\mathbb R^2).
 \tag{2.4}
$$
It follows by two integrations by parts and $\Delta\log|x|=2\pi\delta_0$. Thus a compact smooth change in potential changes no total mass and no exterior potential. If its new Laplacian is nonnegative, the changed potential is a genuine physical lens with the same normalization.

A line observation window consists of a nonempty open frequency interval $W\subset(0,\infty)$ and a nonempty relatively open segment $J$ in a complete affine line $L$. A strength set $A\subset(0,\infty)$ will be called accumulating when it has a finite real accumulation point. An interval, or a sequence converging to a finite point including zero, qualifies. A finite list of redshifts does not.

### 3. A line response is exactly a two-value invariant

Let $R_L$ denote reflection in $L$. The unordered pairs below are multisets, so multiplicities are retained.

**Theorem 3.1 (two coefficient fields and the full nonlinear line fiber).**
Let $\psi_1,\psi_2$ be continuous real potentials with compact difference, and fix $L,W,J$ as above. The following statements are equivalent:

1. $D(a,w,y)=0$ for every $(a,w,y)\in A\times W\times J$, for an accumulating strength set $A$.
2. Both $\partial_aD(0,w,y)$ and $\partial_a^2D(0,w,y)$ vanish for every $(w,y)\in W\times J$.
3. At every $x\in\mathbb R^2$,
   $$
   \{\psi_1(x),\psi_1(R_Lx)\}
   =\{\psi_2(x),\psi_2(R_Lx)\}.
   \tag{3.1}
   $$
4. $D(a,w,y)=0$ for every real $a$, every $w>0$, and every $y\in L$.

Only two exact coefficient *fields* are needed. They are functions of frequency and tangential source position, not two scalar measurements. The equivalence itself says nothing about replacing them by responses at two distinct positive strengths. The separate theorem in Section 8 assumes a specified radial baseline with monotone phase profiles.

#### 3.1. The classical reflection kernel

**Lemma 3.2.** If $f$ is continuous and compactly supported, then
$$
 C_f(w,s)=\int_{\mathbb R^2} f(u,v)
 e^{iw((u-s)^2+v^2)/2}\,du\,dv
 \tag{3.2}
$$
vanishes on a product of nonempty open $w,s$ intervals with $w\ne0$ if and only if $f(u,-v)=-f(u,v)$ everywhere.

*Proof.* Fix $w\ne0$ in the frequency interval and remove the nonzero factor $e^{iws^2/2}$. The remaining function is entire in $s$, since the $u$ support is bounded. Its vanishing extends to all real $s$. Fourier uniqueness in $u$ gives
$$
 B(w,u)=\int f(u,v)e^{iwv^2/2}\,dv=0
 \tag{3.3}
$$
for almost every $u$, and continuity gives every $u$. For each fixed $u$, $B(\cdot,u)$ is entire in $w$; therefore it vanishes for all real $w$. It is the Fourier transform of the finite signed measure obtained by pushing $f(u,v)\,dv$ forward under $v\mapsto v^2/2$. That measure is zero. On $t>0$ its density is
$$
 \frac{f(u,\sqrt{2t})+f(u,-\sqrt{2t})}{\sqrt{2t}}.
 \tag{3.4}
$$
It is locally integrable at zero. Its vanishing and continuity away from zero give the asserted oddness for $v\ne0$, and then for $v=0$. Conversely the integrand in (3.2) is odd under $v\mapsto-v$, so the integral vanishes. $\square$

This is the known hyperplane kernel of circular-mean tomography [5,6]. The proof is included to specify the open-window and compact-support hypotheses exactly.

#### 3.2. Proof and sharpness of the two-coefficient equivalence

*Proof of Theorem 3.1.* At fixed $w,y$, (2.3) is entire in $a$. The identity theorem on an accumulating set gives $1\Rightarrow2$. Differentiating the compact integral yields
$$
 \partial_aD(0,w,y)=-\frac{w^2}{2\pi}
   \int e^{iw|x-y|^2/2}(\psi_1-\psi_2)(x)\,dx ,
 \tag{3.5}
$$
$$
 \partial_a^2D(0,w,y)=\frac{iw^3}{2\pi}
   \int e^{iw|x-y|^2/2}(\psi_1^2-\psi_2^2)(x)\,dx .
 \tag{3.6}
$$
The two power differences are continuous and compactly supported. Move $L$ to the horizontal axis by a Euclidean coordinate change and apply Lemma 3.2 twice. Their oddness means that the two mirror pairs have the same sum and sum of squares. If $b+c=d+e$ and $b^2+c^2=d^2+e^2$, then $bc=de$; the pairs are the roots with multiplicities of the same quadratic polynomial. This proves $2\Rightarrow3$, including repeated roots.

Under (3.1), the sum of $e^{-iwa\psi}$ on each mirror pair is identical for the two lenses for every real $a,w$. The geometric factor $e^{iw|x-y|^2/2}$ is reflection invariant for $y\in L$. Consequently the compact integrand difference is odd, its integral is zero, and $3\Rightarrow4$. Finally $4\Rightarrow1$ is immediate. $\square$

**Proposition 3.3 (one coefficient field is insufficient in the physical class).**
There are distinct smooth nonnegative compact-density lenses with the same mass and exterior potential for which the first coefficient fields agree on $L$, but the second do not.

*Proof.* Let $L=\{v=0\}$. Choose a radial smooth nonnegative density centered at $(0,c)$, $c\ne0$, equal to $\bar\kappa>0$ on a disk containing a small ball near $(0,r)$, $r>0$, and its reflection. In this core,
$$
 \psi_0(u,v)=\frac{\bar\kappa}{2}\big(u^2+(v-c)^2\big)+C.
 \tag{3.7}
$$
Let $\rho$ be a nonzero smooth bump in the upper ball and $f=\rho-\rho\circ R_L$. Set $\psi_\pm=\psi_0\pm\varepsilon f$. For small $\varepsilon>0$, their densities remain positive on the modified region; (2.4) fixes the mass and exterior field. The first difference $2\varepsilon f$ is odd. The second difference is $4\varepsilon\psi_0f$, whose mirror sum is
$$
 4\varepsilon f(x)\big(\psi_0(x)-\psi_0(R_Lx)\big)
 =-8\varepsilon\bar\kappa c\,v f(x).
 \tag{3.8}
$$
This is not identically zero. Lemma 3.2 implies a nonzero second coefficient field. The potentials can be made arbitrarily close in any prescribed finite $C^s$ norm. $\square$

### 4. The complete smooth physical fiber of a given lens

Fix $R=R_L$ and a smooth baseline $\psi$. Set
$$
 q=\psi-\psi\circ R,\qquad \Omega=\{x:q(x)\ne0\}.
 \tag{4.1}
$$
The open set $\Omega$ has at most countably many connected components. Reflection pairs these components. A branch choice is a union $U$ of components, with $R(U)=U$. Put
$$
 V=\Omega\setminus U,\qquad E=\overline U\cap\overline V,\qquad
 \phi_U=\psi-q\,\mathbf1_U .
 \tag{4.2}
$$
At $q=0$, the last expression is defined to be $\psi$.

**Theorem 4.1 (necessary and sufficient smooth branch conditions).**
The smooth potentials $\phi$ with compact difference from $\psi$ and identical strength-diverse line data are exactly the functions $\phi_U$ in (4.2) satisfying:

1. $U$ is a reflection-invariant union of components of $\Omega$;
2. $q$ is flat on $E$, meaning $\partial^\alpha q(z)=0$ for every multi-index $\alpha$ and every $z\in E$;
3. $\operatorname{supp}(q\mathbf1_U)$ is compact.

If $\psi$ has a smooth nonnegative compactly supported density, every such $\phi_U$ does also, with exactly the same total mass and exterior potential.

*Proof of necessity.* By Theorem 3.1, at each point $\phi(x)$ is either $\psi(x)$ or $\psi(Rx)$. On $\Omega$ the continuous quotient
$$
 \frac{\psi-\phi}{q}
 \tag{4.3}
$$
takes only the values zero and one. It is constant on each connected component. The unordered pair condition forces the same choice at $x$ and $Rx$, so $U$ is reflection invariant. Let $g=\phi-\psi$. On $U$, $g=-q$; on $V$, $g=0$. For $z\in E$, choose sequences in each of these open sets approaching $z$. For every $\alpha$, continuity of $\partial^\alpha g$ along the sequence in $V$ gives $\partial^\alpha g(z)=0$; along the sequence in $U$ it gives $\partial^\alpha q(z)=0$. Compactness of the difference is exactly condition 3.

*Proof of sufficiency and smoothness.* First, the unordered pair condition follows pointwise from $R(U)=U$. At a point outside $E$, some neighborhood misses $U$ or misses $V$. In the first case $\phi_U=\psi$. In the second, every point where $q\ne0$ uses the reflected branch and points where $q=0$ have equal branches, so $\phi_U=\psi\circ R$. Thus the candidate is smooth away from $E$.

At $E$, the two branches have identical jets of every order. More explicitly, $g=\phi_U-\psi$ is either $0$ or $-q$ off $E$ and zero on $E$. Define its order-$\alpha$ derivative field by the actual branch derivative off $E$ and zero on $E$. For a fixed $z\in E$, Taylor's estimate and flatness imply
$$
 |\partial^\alpha q(z+h)|=o(|h|^N)
 \quad\text{for every fixed }\alpha,N .
 \tag{4.4}
$$
The candidate derivative fields therefore extend continuously to $E$. Inductively, their difference quotients at $z$ tend to zero, so they are the actual derivatives there as well. This proves smoothness to all orders. Condition 3 now makes the difference a member of $C_c^\infty$, and Theorem 3.1 proves equal data.

For physicality, away from $E$ the new density is either $\kappa$ or $\kappa\circ R$, because the Laplacian is invariant under Euclidean reflection. At $E$ the Laplacians of the two branches coincide, and continuity gives the same nonnegative value. Its support is contained in $\operatorname{supp}\kappa\cup R(\operatorname{supp}\kappa)$, which is compact. Identity (2.4) gives the exact potential representation, mass and exterior claims. $\square$

The relevant interface is $E$, not the whole boundary of $U$. Choosing every component gives a global reflection, which is smooth even if $q$ has simple zeros. Imposing flatness on all of $\partial U$ would incorrectly exclude that case. The general smooth-root mechanism in this theorem is closely related to [8]; the theorem gives its complete form for this lens observable, including the exterior and Poisson constraints.

**Corollary 4.2 (regularity-specific version).**
For a $C^r$ baseline, $r\ge2$, the same classification in $C^r$ holds with vanishing of all derivatives through order $r$ on $E$, and compact difference. The nonnegative-density conclusion follows in the classical $C^{r-2}$ sense.

*Proof.* The necessity argument uses only the indicated derivatives. For sufficiency, Taylor's estimate at $z\in E$ for derivatives of order at most $r-1$ supplies the required first-order remainders, and the order-$r$ field is continuous because it vanishes on $E$. The same induction proves $C^r$. The Laplacian argument is unchanged. $\square$

**Corollary 4.3 (baseline uniqueness and branch rigidity).**

1. A baseline symmetric about $L$ has a singleton line data fiber.
2. If $q$ has no flat zero, every smooth same-data potential is either $\psi$ or $\psi\circ R$. The latter is allowed in the fixed-exterior class only if $\psi-\psi\circ R$ is compactly supported.
3. If $\Omega$ has exactly two connected components exchanged by reflection, the same two-candidate conclusion holds without the no-flat-zero assumption.
4. A nonzero smooth radial compact density centered off $L$, positive near its center, is uniquely determined in the compact-potential-difference class by strength-diverse line data.

*Proof.* Part 1 is immediate from the repeated pair $\{\psi(x),\psi(x)\}$. For part 2, the zero set of $q$ has empty interior, since an interior zero point would be flat. Hence $\overline\Omega=\mathbb R^2$, and $\overline U\cup\overline V=\mathbb R^2$. If both $U,V$ were nonempty, connectedness of the plane would force the two nonempty closed sets $\overline U,\overline V$ to intersect. Theorem 4.1 makes each intersection point a flat zero, a contradiction. Thus one choice is global. Part 3 follows because a reflection-invariant subset of the two exchanged components is empty or contains both.

For part 4, write the radial potential as $P(|x-c|)$. Its derivative is
$$
 P'(r)=\frac2r\int_0^r t\kappa(t)\,dt>0\quad(r>0),
 \tag{4.5}
$$
because the density is positive near its center. Thus $\psi(x)=\psi(Rx)$ exactly when $|x-c|=|Rx-c|$, which for $c\notin L$ is exactly $x\in L$. The two half-planes are the two components of $\Omega$, so part 3 applies. Outside the density support $P(r)=\mu\log r+C$ with $\mu>0$. Reflecting a center off $L$ changes this exterior function at arbitrarily distant points, so the global reflection has noncompact difference and is excluded. $\square$

**Theorem 4.4 (topology of line fibers).**
Every strength-diverse line data fiber is totally disconnected in pointwise convergence and in $C^0_{\mathrm{loc}}$ or stronger function topologies. In particular it contains no nonconstant continuous path.

*Proof.* At a fixed $x$, evaluation of any member of the fiber has values in the at-most-two-point set $\{\psi(x),\psi(Rx)\}$. Evaluation is continuous in each stated topology. Its image on a connected subset must be a singleton. Since this holds at every $x$, every member of that connected subset is the same function. $\square$

This is not a finite-cardinality or uniform-separation theorem. Smooth independent switches across flat interfaces can still produce Cantor fibers. Nor does a symmetric baseline's singleton fiber imply injectivity on every neighborhood: for a radial positive core, arbitrarily small nonzero mirror-odd perturbations $\psi_0\pm\varepsilon f$ are indistinguishable from each other but do not share the baseline's own data.

### 5. Finite track configurations: the classical geometry with a nonlinear physical converse

The next criterion is classical for the linear circular-mean operator [5,6]. We state its exact implication and converse in the physical nonlinear class rather than claiming a new geometric principle.

**Theorem 5.1.** Let $L_1,\ldots,L_m$ be a nonempty finite family of complete affine lines, with reflections generating $G$. If $G$ is infinite, any two continuous potentials with compact difference and equal strength-diverse data on nonempty open segments of every line are identical. If $G$ is finite, there exist distinct smooth nonnegative compact-density lenses with the same mass and exterior potential and identical response on all lines for every positive strength and frequency. For any prescribed $0\lt a_-\le a_+\lt \infty$, those examples also preserve every geometric image and its full local potential jet for all strengths in $[a_-,a_+]$.

The finite case occurs exactly when the distinct lines are concurrent and their angular differences are rational multiples of $\pi$, with a single distinct line included. Equivalently, the lines lie in a rigid motion of a finite equally spaced reflection cross. Thus two distinct parallel lines, two lines at an irrational multiple of $\pi$, or three nonconcurrent lines are injective in this exact acquisition regime.

*Proof of the geometric necessity.* The first coefficient argument in Theorem 3.1 shows that $h=\psi_1-\psi_2$ is odd across every observed line. Therefore
$$
 h(gx)=\det(Dg)\,h(x),\qquad g\in G.
 \tag{5.1}
$$
If $h(x_0)\ne0$, its orbit lies in the compact set $\operatorname{supp}h$. The closure $K$ of the orbit has a unique smallest enclosing ball. Existence follows from continuity and coercivity of $z\mapsto\max_{x\in K}|x-z|$. Uniqueness follows from
$$
 \left|x-\frac{c_1+c_2}{2}\right|^2
 =\frac{|x-c_1|^2+|x-c_2|^2}{2}-\frac{|c_1-c_2|^2}{4}.
 \tag{5.2}
$$
Two different minimizing centers would give a smaller radius at their midpoint. Every element of $G$ preserves $K$ and hence fixes its unique center $c$. All reflection lines pass through $c$.

After translating $c$ to zero, $G^+$, the rotation subgroup, has index at most two. If it is infinite, it is dense in $SO(2)$: an infinite subgroup has arbitrarily small positive angles, whose integer multiples approximate every angle. Equation (5.1) and continuity then make $h$ radial. A radial function cannot also be reflection odd unless it is zero. Thus a nonzero $h$ forces $G$ finite.

A finite planar rotation subgroup is cyclic; composing two generating reflections shows that their angular differences are integer multiples of $\pi/N$ for some integer $N$. Conversely a common denominator for finitely many rational angle differences puts all reflections in a finite dihedral group. This proves the claimed classification and uniqueness.

*Construction of the exact physical converse.* For finite $G$, choose a point $p$ on none of its reflection axes. A sufficiently small ball around $p$ has pairwise disjoint translated closures $gB$ and positive distance from all axes. For a nonzero smooth bump $\rho$ in this ball, set
$$
 f(x)=\sum_{g\in G}\det(Dg)\rho(g^{-1}x).
 \tag{5.3}
$$
Then $f(gx)=\det(Dg)f(x)$, and $f\ne0$. Let $K=\operatorname{supp}f$, and let $d>0$ be its minimum distance to the observed lines.

Choose a radial nonnegative smooth compact density about the common center $c$, equal to $\bar\kappa$ on a disk containing $K$, with
$$
 0\lt \bar\kappa\lt \frac1{2a_+}.
 \tag{5.4}
$$
Its potential $\psi_0$ is $G$-invariant, and $\nabla\psi_0=\bar\kappa(x-c)$ in that disk. Put $\psi_\pm=\psi_0\pm\varepsilon f$, where
$$
 \frac\varepsilon2\|\Delta f\|_\infty\lt \frac{\bar\kappa}{2},
 \qquad a_+\varepsilon\|\nabla f\|_\infty\lt \frac d4.
 \tag{5.5}
$$
The first inequality gives positive density on $K$; outside it the original density is unchanged. Equation (2.4) preserves the mass and exterior field. Each observed reflection interchanges $\psi_+$ and $\psi_-$, so the compact diffraction difference is odd and integrates to zero for every positive $a,w$.

For image preservation, the unperturbed lens map on $K$ is
$$
 Y_{a,0}(x)=x-a\nabla\psi_0(x)
 =c+(1-a\bar\kappa)(x-c).
 \tag{5.6}
$$
Its distance to every observed line exceeds $d/2$ for $a\in[a_-,a_+]$. The perturbation in this map has norm less than $d/4$. Therefore neither lens has any image of any observed source in $K$. Elsewhere the potentials agree on a neighborhood, so all images, delays and local jets coincide, including degenerate images. Finally $\varepsilon$ can be reduced to meet any prescribed finite $C^s$ proximity. $\square$

The complex response equality in this construction holds for all positive strengths. The image-preservation proof holds only on the prescribed compact strength interval. At $a=1/\bar\kappa$, the core map in (5.6) collapses and that exclusion argument fails. The exact irrational-angle distinction is also not a stable finite-precision observing prescription.

### 6. Point sources: circular histograms, radial uniqueness and continuous fibers

Fix a point $y_0$. In polar coordinates about it, define the angular value distribution
$$
 \nu_{\psi,r}=
  \big(\theta\mapsto\psi(y_0+r(\cos\theta,\sin\theta))\big)_*
  \left(\frac{d\theta}{2\pi}\right),\qquad r>0 .
 \tag{6.1}
$$
This is a probability measure on the real potential values.

**Theorem 6.1 (exact point-source fiber).**
For continuous real potentials with compact difference, $D(a,w,y_0)=0$ on the product of an accumulating strength set and an open positive frequency interval is equivalent to
$$
 \nu_{\psi_1,r}=\nu_{\psi_2,r}\quad\text{for every }r>0.
 \tag{6.2}
$$
It then gives equality for all positive strengths and frequencies.

*Proof.* Entire dependence on $a$ makes every coefficient vanish. For each integer $k\ge1$,
$$
 \int_0^\infty e^{iwr^2/2}
 \left[\int_0^{2\pi}(\psi_1^k-\psi_2^k)(r,\theta)\,d\theta\right]r\,dr=0.
 \tag{6.3}
$$
The bracket is continuous and compactly supported in $r$; powers are harmless because the two potentials agree outside a fixed disk. Continuing in $w$ and Fourier-inverting after $t=r^2/2$ show that the bracket is zero at every $r>0$. Each pair of distributions in (6.1) is supported in a common compact interval of potential values for that radius. Equality of all polynomial moments, including the automatic zeroth moment, implies equality of the distributions by uniform approximation of continuous functions by polynomials. Conversely (6.2) makes the angular integral of $e^{-iwa\psi_1}-e^{-iwa\psi_2}$ zero at every radius. Polar integration in the compact difference proves equal data. $\square$

The histogram and moment principles in this proof are established [7]. The exact invariant here is the radial family of potential-value distributions of the nonlinear thin-lens response.

**Corollary 6.2 (a radial baseline is uniquely certified by two coefficient fields at one point).**
Suppose $\psi_0$ is radial about $y_0$. If a continuous candidate with compact difference has the same first and second weak-strength coefficient fields at $y_0$ over an open frequency interval, then it equals $\psi_0$ everywhere.

*Proof.* The argument for $k=1,2$ in (6.3) gives, on each circle, mean $\psi_0(r)$ and square mean $\psi_0(r)^2$. Hence
$$
 \int_0^{2\pi}(\psi_1(r,\theta)-\psi_0(r))^2\,d\theta=0 .
 \tag{6.4}
$$
Continuity gives equality at every point of every positive-radius circle, then at the center. $\square$

**Theorem 6.3 (continuous physical fibers near specified nonradial baselines).**
Let $\psi$ be a smooth physical lens whose density satisfies $\kappa\ge c_0>0$ on a closed annulus about $y_0$. Suppose $\partial_\theta\psi\ne0$ at some point in its interior. There is a smaller fixed radial interval and a family of distinct lenses in the same point-source data fiber, parameterized injectively and continuously by all sufficiently small smooth radial twist functions supported there. They have smooth nonnegative compact densities, the same total mass and exterior potential, and can be made arbitrarily close to the baseline in any prescribed finite $C^s$ norm. In particular the fiber contains nonconstant continuous paths and an embedded small cube of every finite dimension.

*Proof.* For a smooth $h$ compactly supported in the smaller interval, set
$$
 T_h(r,\theta)=(r,\theta+h(r)),\qquad \psi_h=\psi\circ T_h.
 \tag{6.5}
$$
The map is a smooth plane diffeomorphism, identical near the center and outside the annulus. It preserves $r$ and the area element $r\,dr\,d\theta$. It therefore preserves each distribution (6.1), so Theorem 6.1 gives equality of the full point-source data.

The difference $\psi_h-\psi$ is smooth and supported in the fixed annulus. Composition on this compact annulus is continuous in $C^2$; for $\|h\|_{C^2}$ small, $\|\Delta(\psi_h-\psi)\|_\infty/2\lt c_0/2$. The new density stays positive there and is unchanged outside. Equation (2.4) gives the physical representation and exterior and mass claims. The same composition estimate in $C^s$ proves the proximity statement.

By continuity of the nonzero angular derivative, shrink the radial interval and choose a fixed angle $\theta_0$ and $\delta>0$ such that $\partial_\theta\psi(r,\theta_0+t)$ has a uniform nonzero sign for all these $r$ and $|t|\lt \delta$. If two small twists differ at $r$, strict monotonicity of this angular slice gives
$$
 \psi(r,\theta_0+h_1(r))\ne\psi(r,\theta_0+h_2(r)).
 \tag{6.6}
$$
Thus the parameterization is injective. Choose any finite number of linearly independent smooth radial bumps and restrict their coefficients to a sufficiently small compact cube. This gives a continuous injection from that cube into a Hausdorff function space, hence a topological embedding. $\square$

If, in addition, the baseline obeys
$$
 \min_{\substack{x\text{ in the fixed annulus}\\a\in[a_-,a_+]}}
 |x-y_0-a\nabla\psi(x)|>0,
 \tag{6.7}
$$
then sufficiently small twists preserve every image and full local image jet for that source throughout this strength interval. The minimum is positive by hypothesis, and a uniform small $C^1$ perturbation leaves no stationary point inside the annulus; outside it the lenses agree locally. These hypotheses are jointly nonempty: take a sufficiently weak radial uniform core, add a small smooth nonaxisymmetric compact perturbation inside it, and choose an annulus away from the source and a compact strength interval. The radial map has a positive gap there, the density retains a positive margin, and a nonzero angular derivative is provided by the perturbation.

Theorems 4.4 and 6.3 describe a change in the topology of exact fibers when a point source is replaced by a line segment with a continuum of frequencies and accumulating strengths. Neither statement claims that continuous baseline fibers at a fixed single strength are new; those already appear in [P2]. The acquisition conditions differ essentially.

### 7. One transverse field removes the remaining line ambiguity

Let $n$ be a unit normal to $L$. A derivative in the normal source direction is additional data; it is not supplied by moving only along $L$.

**Theorem 7.1.**
If $D$ and $\partial_n^yD$ both vanish on $A\times W\times J$, with the same hypotheses as Theorem 3.1, then $\psi_1=\psi_2$. In fact it suffices that $\partial_aD(0,w,y)$ and $\partial_n^y\partial_aD(0,w,y)$ vanish on $W\times J$.

*Proof.* Strength analyticity gives the weaker coefficient hypotheses from the full data. In coordinates $L=\{v=0\}$, put $h=\psi_1-\psi_2$. Equation (3.5) gives $C_h=0$. Differentiating the geometric factor in the source-normal coordinate at zero multiplies it by $-iwv$; hence the mixed coefficient gives $C_{vh}=0$. Lemma 3.2 makes both $h$ and $vh$ reflection odd. For $v\ne0$,
$$
 h(u,v)+h(u,-v)=0,\qquad
 v\big(h(u,v)-h(u,-v)\big)=0.
 \tag{7.1}
$$
Thus both values vanish. Continuity covers $v=0$. $\square$

Zero transverse order cannot suffice uniformly, by the one-line examples in Theorem 5.1. The order-one conclusion uses strength diversity and makes no interval-count assumption. By contrast [P2] fixes the strength and needs order $2m-1$ under its interval bound. This comparison does not assert that either acquisition scheme is easier to realize. The weighted circular-mean Cauchy mechanism itself is classical.

### 8. Two finite strengths: anchored uniqueness and sharp stability

This section uses two distinct positive strengths, not strength derivatives or an accumulating set. It addresses certification of a specified radial baseline among arbitrary two-dimensional candidates. It does not establish injectivity between every pair of nonradial lenses.

Fix a source $y_0$, a number $R_*>0$, and the disk
$$
 B=\{x:R(x)=|x-y_0|^2/2\le R_*\},\qquad
 d\mu=\frac{dx}{|B|}.
 \tag{8.1}
$$
The baseline is $\psi_0(x)=P(R(x))$ on $B$. The continuous candidate $\psi$ equals $\psi_0$ outside a compact subset of the interior of $B$. Thus all relative observables can be integrated on $B$, without truncating an individual infinite-area lens integral. Let
$$
 0\lt a_1\lt a_2,\quad d=a_2-a_1,\quad
 U_i=R-a_i\psi,\quad f_i(r)=r-a_iP(r).
 \tag{8.2}
$$
Write $\nu_i=(U_i)_\#\mu$ and $\nu_i^0=(f_i(R))_\#\mu$ for the normalized delay distributions.

#### 8.1. Two finite responses certify a radial baseline

**Theorem 8.1 (two-strength anchored uniqueness).**
Suppose $P$ is continuous on $[0,R_*]$ and both $f_1,f_2$ are strictly increasing. If, at each of the two strengths $a_i$, the calibrated complex response of $\psi$ equals that of $\psi_0$ at $y_0$ on a nonempty open frequency interval, then $\psi=\psi_0$. The candidate is not assumed radial, monotone or close to the baseline.

*Proof.* The entire compact relative Fourier transform is
$$
 G_i(w)=\int_B\big(e^{iwU_i}-e^{iwf_i(R)}\big)\,d\mu
       =\frac{2\pi i}{w|B|}D(a_i,w,y_0),\qquad w\ne0,
 \tag{8.3}
$$
with the removable value at zero understood. Its vanishing on an open interval implies vanishing for all real $w$. Fourier uniqueness for finite compactly supported measures therefore gives $\nu_i=\nu_i^0$. In particular $U_i\in I_i=f_i([0,R_*])$ almost everywhere.

Let $T=f_2\circ f_1^{-1}:I_1\to I_2$, which is continuous and strictly increasing. Choose an antiderivative $H$ with $H'=T$ on $I_1$, and extend $H$ by $+\infty$ outside that closed interval. Its convex conjugate is
$$
 H^*(v)=\sup_{u\in I_1}\{uv-H(u)\}.
 \tag{8.4}
$$
For $u\in I_1,v\in I_2$, the Fenchel gap $H(u)+H^*(v)-uv$ is nonnegative and is zero precisely when $v=T(u)$. This includes both endpoints: the maximum in (8.4) is unique, and the restriction $v\in I_2$ excludes additional endpoint subgradients.

The pointwise identity
$$
 a_2U_1-a_1U_2=dR
 \tag{8.5}
$$
implies
$$
 \int U_1U_2\,d\mu
 =\frac{a_2^2\int U_1^2\,d\mu+a_1^2\int U_2^2\,d\mu
              -d^2\int R^2\,d\mu}{2a_1a_2}.
 \tag{8.6}
$$
Thus the two marginal distributions determine the cross moment, because the distribution of $R$ is known. All three terms in the integrated Fenchel gap agree with those for the baseline pair $(f_1(R),f_2(R))$. The latter has gap zero pointwise, so the candidate gap is zero almost everywhere and $U_2=T(U_1)$.

Put $r'=f_1^{-1}(U_1)$. Then $U_i=f_i(r')$, and (8.5) gives
$$
 dR=a_2f_1(r')-a_1f_2(r')=dr'.
 \tag{8.7}
$$
Hence $r'=R$ and $\psi=P(R)$ almost everywhere. Continuity extends this equality to all of $B$; the two potentials already coincide outside. $\square$

The extremal-coupling principle is classical: fixed marginals with the maximal cross moment force the comonotone coupling [9]. The contribution here is the connection (8.5) between the two finite-strength lens phases and the known geometric variable, which supplies that extremality from measured marginals. The proof uses no claim of new optimal-transport theory.

The physical hypotheses are nonempty. For a smooth radial density bounded by $b>0$, the radial potential satisfies $0\le P'(R)\le b$. Therefore $a_2b\lt 1$ makes both $f_i$ strictly increasing on every finite disk. The theorem then certifies this radial lens among all continuous compact-difference candidates, including all admissible nonradial physical lenses.

#### 8.2. Why one strength does not suffice in this class

**Proposition 8.2 (single-strength physical families).**
Let a smooth radial physical baseline have strictly positive density on an annulus inside $B$. Fix $a>0$, and suppose $f_a(r)=r-aP(r)$ has nonzero derivative on some smaller radial interval in that annulus. There are nonconstant smooth families $\psi_t$, arbitrarily close to $\psi_0$ in any prescribed finite $C^s$ norm, with nonnegative compact density, the same mass and exterior potential, and exactly the same all-frequency response at $y_0$ at this strength.

*Proof.* Choose a compactly supported smooth Hamiltonian in the smaller annulus whose Hamiltonian vector field changes $R$ somewhere. Its small-time flow $S_t$ preserves area, equals the identity off the annulus, and satisfies $\left.\partial_t R(S_t x)\right|_{t=0}\ne0$ at some point. Define
$$
 \psi_t(x)=\frac{R(x)-f_a(R(S_t x))}{a}.
 \tag{8.8}
$$
Then $R-a\psi_t=f_a(R\circ S_t)$; the area-preserving change of variables gives identical delay distributions and hence identical exact responses. The potential change is smooth and compactly supported. Since $S_t\to\mathrm{id}$ smoothly, the Laplacian change tends uniformly to zero. The strictly positive density margin on the support keeps the new density nonnegative for small $t$, and (2.4) fixes mass and exterior field. The nonzero flow derivative and $f_a'\ne0$ make the family nonconstant. Smooth dependence also gives the stated $C^s$ proximity. $\square$

For a weak uniform core $P(R)=bR+c$, $b>0$, and $0\lt a_1\lt a_2\lt 1/b$, each single strength admits these counterexamples, whereas the pair uniquely certifies the baseline by Theorem 8.1. This is the precise one-versus-two boundary asserted here. It is not universal over critical baselines: at $a=1/b$ a uniform-core baseline has constant delay on $B$, and its single-strength delay distribution already forces uniqueness for perturbations supported there.

#### 8.3. A certificate from the two marginal distributions

**Theorem 8.3 (quantitative anchored certificate).**
In the disk setting, suppose $P\in C^2([0,R_*])$, $f_i'>0$, and
$$
 0\lt m\le T'(u)\le M,\qquad L_1=\max_{[0,R_*]}f_1'(r).
 \tag{8.9}
$$
For this quantitative statement require the candidate phases to lie in the corresponding ranges $U_i\in I_i$ almost everywhere. Define
$$
 A(u)=H(u)-\frac{a_2}{2a_1}u^2,\qquad
 C(v)=H^*(v)-\frac{a_1}{2a_2}v^2,
 \tag{8.10}
$$
$$
 {\cal E}=\int A\,d\nu_1+\int C\,d\nu_2+
              \frac{d^2}{2a_1a_2}\int R^2\,d\mu .
 \tag{8.11}
$$
Then ${\cal E}\ge0$, it is computable from the two delay marginals and the known baseline, and
$$
 \|\psi-\psi_0\|_{L^2(\mu)}^2
 \le \frac{2ML_1^2}{d^2}{\cal E}
 \le \frac{2ML_1^2R_*}{d}
 \left(\frac{W_1(\nu_1,\nu_1^0)}{a_1}
       +\frac{W_1(\nu_2,\nu_2^0)}{a_2}\right).
 \tag{8.12}
$$

*Proof.* Equation (8.6) identifies ${\cal E}$ with the integrated nonnegative Fenchel gap. On $I_2$, $H^*$ is $1/M$-strongly convex, with derivative $T^{-1}$. Consequently
$$
 H(u)+H^*(v)-uv\ge\frac{|v-T(u)|^2}{2M}.
 \tag{8.13}
$$
This remains true at interval endpoints by continuity. If $r'=f_1^{-1}(U_1)$, direct substitution in (8.5) gives
$$
 U_2-T(U_1)=-\frac d{a_1}(R-r'),\qquad
 \psi-P(R)=\frac{f_1(R)-f_1(r')}{a_1}.
 \tag{8.14}
$$
The mean value bound gives $|\psi-P(R)|\le(L_1/d)|U_2-T(U_1)|$, proving the first inequality of (8.12).

The baseline certificate is zero. Differentiating (8.10) gives
$$
 A'(f_1(r))=-\frac d{a_1}r,\qquad
 C'(f_2(r))=\frac d{a_2}r .
 \tag{8.15}
$$
Thus $A,C$ have Lipschitz constants at most $dR_*/a_1,dR_*/a_2$, respectively. Subtract the zero baseline certificate from (8.11) and use the dual Lipschitz bound for $W_1$. This proves the second inequality. $\square$

The additional range condition in Theorem 8.3 is automatic for exact same-data candidates in Theorem 8.1; it is an explicit restriction for approximate candidates. The stability metric is Wasserstein distance between delay distributions. Obtaining those distributions stably from a fixed bounded noisy frequency window is a separate inverse problem. Convex conjugacy and a quadratic gap yielding square-root Wasserstein stability have close precedents in optimal transport [10]; the special observable identity (8.11) and its lens interpretation are what is established here.

**Proposition 8.4 (the exponent $1/2$ is sharp in the physical class).**
For a uniform positive core $P(R)=bR+c$ with $a_2b\lt 1$, no exponent strictly larger than $1/2$ can replace the square-root dependence of the $L^2$ norm on the sum of the two $W_1$ distances in (8.12), uniformly over sufficiently small smooth physical perturbations supported in a fixed interior annulus.

*Proof.* Fix nonzero $\chi\in C_c^\infty((0,R_*))$, and use polar angle $\theta$ about $y_0$. Set
$$
 \psi_\varepsilon=\psi_0+\varepsilon\chi(R)\cos\theta,\qquad
 r_i=1-a_i b>0.
 \tag{8.16}
$$
This perturbation is smooth on the plane because its support avoids the origin. Its $L^2(\mu)$ norm is $c_\chi|\varepsilon|$, where
$$
 c_\chi^2=\frac1{2R_*}\int_0^{R_*}\chi(r)^2\,dr>0.
 \tag{8.17}
$$
Small $\varepsilon$ preserves density positivity on the support, and hence gives physical same-exterior lenses.

Translation by the known constant $-a_ic$ does not affect $W_1$. For each $\theta$, the shifted delay is $r_iR-a_i\varepsilon\chi(R)\cos\theta$. If $a_i|\varepsilon|\|\chi'\|_\infty\lt r_i$, it is strictly increasing in $R$ with unchanged endpoints. At $t\in[0,r_iR_*]$, let $s=t/r_i$, and let $R_\varepsilon(t,\theta)$ be its inverse. Then
$$
 R_\varepsilon-s=\frac{a_i}{r_i}\varepsilon
                     \chi(R_\varepsilon)\cos\theta .
 \tag{8.18}
$$
Subtract the first-order term with $\chi(s)$ and average over $\theta$. Its average is zero, and the Lipschitz bound on $\chi$ gives
$$
 \left|\mathbb E_\theta(R_\varepsilon-s)\right|
 \le \frac{a_i^2}{r_i^2}\varepsilon^2
                \|\chi'\|_\infty\|\chi\|_\infty .
 \tag{8.19}
$$
Under $\mu$, $R$ is uniform on $[0,R_*]$ independently of $\theta$. Thus the distribution-function difference at $t$ is the averaged inverse difference divided by $R_*$. Integrating its absolute value over $0\le t\le r_iR_*$ and using the one-dimensional distribution-function formula for $W_1$ yields
$$
 W_1(\nu_i^\varepsilon,\nu_i^0)
 \le \frac{a_i^2}{r_i}\varepsilon^2
                     \|\chi'\|_\infty\|\chi\|_\infty .
 \tag{8.20}
$$
These candidates also meet the range hypothesis in Theorem 8.3. If an exponent $\alpha>1/2$ held uniformly, (8.17) and (8.20) would give $c_\chi|\varepsilon|\le C|\varepsilon|^{2\alpha}$, a contradiction as $\varepsilon\to0$. $\square$

#### 8.4. An exact two-moment certificate in a uniform-density core

**Theorem 8.5 (relative moments equal the squared potential error).**
Suppose $\psi_0=bR+c$ on $B$, and $\psi-\psi_0$ is supported in its interior. For any two distinct positive $a_1\lt a_2$, set
$$
 \widetilde U_i=R-a_i(\psi-c),\qquad
 \Delta_i=\int_B\left[\widetilde U_i^2-(1-a_i b)^2R^2\right]\,d\mu .
 \tag{8.21}
$$
Then, without a monotonicity, range or smallness assumption on the candidate,
$$
 \boxed{\ \|\psi-\psi_0\|_{L^2(\mu)}^2
 =\frac{(1-a_1b)\Delta_2/a_2-(1-a_2b)\Delta_1/a_1}
             {a_2-a_1}\ }.
 \tag{8.22}
$$
In particular, vanishing of these two relative moments certifies the baseline among all continuous candidates in this support class.

*Proof.* Put $h=\psi-\psi_0$. Expansion gives
$$
 \Delta_i=-2a_i(1-a_i b)\int Rh\,d\mu+a_i^2\int h^2\,d\mu .
 \tag{8.23}
$$
The combination in (8.22) cancels the cross term; the remaining coefficient is
$$
 \frac{a_2(1-a_1b)-a_1(1-a_2b)}{a_2-a_1}=1.
 \tag{8.24}
$$
Nonnegativity of $\int h^2$ and continuity prove the certification claim. $\square$

These are relative second moments after the known phase shift by $a_ic$, not divergent moments of an entire infinite lens plane. They are $-\widetilde G_i''(0)$, where
$$
 \widetilde G_i(w)=\int_B
   \left(e^{iw\widetilde U_i}-e^{iw(1-a_i b)R}\right)d\mu
 =e^{iwa_ic}\frac{2\pi i}{w|B|}D(a_i,w,y_0).
 \tag{8.25}
$$
The identity is elementary polarization in this special physical geometry; it is not a new general moment theorem. Unlike Theorem 8.1, its algebra remains valid at critical strengths. A global smooth compact density with a uniform positive core realizes this setting exactly.

**Corollary 8.6 (finite low-frequency error certificate).**
In Theorem 8.5, suppose $|\widetilde U_i|,|(1-a_i b)R|\le T_i$ on $B$. At a chosen $w>0$, let measured normalized differences $\widetilde G_i^{\rm obs}(w)$ have absolute complex error at most $\eta_i$. Define
$$
 \widehat\Delta_i=-\frac{2\operatorname{Re}\widetilde G_i^{\rm obs}(w)}{w^2},
 \quad e_i=\frac{w^2T_i^4}{6}+\frac{2\eta_i}{w^2},
 \tag{8.26}
$$
and form $\widehat Q$ by replacing $\Delta_i$ with $\widehat\Delta_i$ in (8.22). Then
$$
 \left|\|\psi-\psi_0\|_{L^2(\mu)}^2-\widehat Q\right|
 \le
 \frac{|1-a_1b|e_2/a_2+|1-a_2b|e_1/a_1}{a_2-a_1}.
 \tag{8.27}
$$

*Proof.* The global Taylor bound for real $z$
$$
 |\cos z-1+z^2/2|\le |z|^4/24
 \tag{8.28}
$$
gives $|-2\operatorname{Re}\widetilde G_i(w)/w^2-\Delta_i|\le w^2T_i^4/6$. Measurement error contributes at most $2\eta_i/w^2$. Apply the triangle inequality to the exact linear combination (8.22). $\square$

This supplies a finite-frequency certificate with an explicit truncation bias, not exact uniqueness from two scalar frequency samples. If normalized noise bounds are $O(\eta)$ and frequencies tending to zero are accessible, $w$ of order $\eta^{1/4}$ makes the squared-error uncertainty $O(\eta^{1/2})$. Near a zero observed certificate this corresponds to a potential-norm certification scale $O(\eta^{1/4})$, with no optimality claim. It does not force the error of an arbitrary nonzero candidate to vanish. Noise in the raw response $D$ is amplified by $2\pi/(w|B|)$ in (8.25); an $\eta$-bound on raw response noise cannot be substituted for the normalized bound. Known exterior field, phase calibration, bounded delays and access to sufficiently low frequencies remain explicit assumptions.

### 9. General bounded-window instability persists

The open-window statements in Sections 3–7 use analytic continuation and exact Fourier uniqueness. They provide no noise tolerance for general pairs. The bounded-window obstruction of [P1] persists uniformly when strength also ranges over a compact positive interval. The anchored delay-distribution estimates and low-frequency moment certificates of Section 8 have different baselines, data norms and frequency assumptions, and do not contradict this obstruction.

**Proposition 9.1 (uniform bounded-strength no-Hölder obstruction).**
Let a smooth physical baseline have a positive-density patch. Fix an integer $s\ge3$, a strictly positive finite $C^s$ proximity budget $\eta>0$, and bounded positive frequency, source and strength windows with a nonempty open two-dimensional source window. Then there are pairs of physical lenses with the same mass and exterior potential, potential separation at least $c n^{-s}$, and density separation at least $c' n^{2-s}$, while their response difference on the whole observation window is $O(n^{-N})$ for every fixed $N$. Hence no uniform positive Hölder exponent controls either separation by that response norm.

*Proof.* Use the symmetric compact perturbations from [P1],
$$
 v_n=a_0n^{-s}\chi(x)\cos(nx_1),\qquad \psi_{n,\pm}=\psi_0\pm v_n,
 \tag{9.1}
$$
with a fixed nonzero cutoff $\chi$, equal to one on a smaller ball in the positive-density patch, and $a_0>0$ small. Derivative bounds give $\|v_n\|_{C^s}\le C a_0$ and $\|\Delta v_n\|_\infty\le C'a_0n^{2-s}$, preserving positivity. Points where $\chi=1$ and $\cos(nx_1)=1$ give the stated lower separations.

The exact difference integrand now contains
$$
 -2i\,e^{iw(|x-y|^2/2-a\psi_0(x))}
 \sin\big(wa\,a_0n^{-s}\chi(x)\cos(nx_1)\big).
 \tag{9.2}
$$
For fixed $N$, expand the sine to a finite odd degree with remainder $O(n^{-N})$. Every odd power of the cosine has only nonzero Fourier harmonics. Repeated integration by parts against these harmonics gives $O(n^{-N})$; derivatives of the compact amplitude are uniformly bounded when $a,w,y$ remain in the prescribed bounded sets. Symmetry eliminates the even-power zero harmonic. The common constants may depend on the fixed windows and on $N$, not on $n$.

The response norm is positive for each distinct pair: at any fixed positive $a,w$, vanishing on the open source window would imply equality by the compact Fourier uniqueness argument of [P1, Theorem 2.3], applied to $a\psi$. Comparing the polynomial separation with arbitrary inverse powers proves the no-Hölder claim. $\square$

This extension is included to prevent an incorrect practical interpretation; it is the same instability mechanism as [P1], not a separately claimed new inverse principle. No optimal logarithmic modulus, general finite-strength classification between arbitrary lenses, or detector sample complexity is proved.

### 10. Boundaries and retained prior results

The core new classification assumes calibrated complex data, known strength and frequency normalization, and compact potential differences. Unknown exterior fields, intensity-only measurements, multiple lens planes and unknown source positions are outside its scope. The positive-density results describe the scalar projected Poisson model, not dynamical stability of a galaxy.

Strength derivatives at zero are mathematical invariants of an entire relative response. The theorem does not claim that they can be estimated stably from two redshifts or from noisy measurements bounded away from zero. Likewise an irrational line angle is an exact arithmetic condition; finite precision does not certify irrationality.

The prior finite-track and transverse-jet manuscripts remain valid in their stated models and are not overwritten. Their single-strength results do not imply the present strength-diverse classification, and the present classification does not settle their finite-strength or resource-scaling questions. The scalar finite-group criterion, moments of histograms, smooth-root branch exchange, rearrangements, maximal-covariance rigidity and convex-duality stability are explicitly inherited tools. The scope of the contribution is their exact connection to the complete nonlinear physical lens fibers and to finite-strength anchored identification and error certification.

General point-source injectivity on the nonradial class is already false, even with all strengths, by Theorem 6.3. The following remain unresolved here: a complete description of the fibers at arbitrary nonradial baselines for a finite list of positive strengths; sharp recovery from fixed detector bands with raw waveform noise; removal of the known-exterior and phase-calibration assumptions; generic finite-redshift guarantees; unrestricted curved-track nonlinear fiber descriptions; and observationally realistic acquisition costs. Theorems 8.1–8.6 close the specified radial-baseline and uniform-core problems, and are not answers to these broader questions. No result in this manuscript is claimed to have been verified in Lean or externally peer reviewed.

### References

[1] A. K. Meena, *Which gravitational lensing degeneracies are broken in wave-optics?*, Physical Review D **110**, 103024 (2024). DOI: [10.1103/PhysRevD.110.103024](https://doi.org/10.1103/PhysRevD.110.103024).

[2] A. Chen, P. Cremonese, J. M. Ezquiaga and D. Keitel, *Invariance transformations in wave-optics lensing: Implications for gravitational-wave astrophysics and cosmology*, Physical Review D **110**, 123015 (2024). DOI: [10.1103/PhysRevD.110.123015](https://doi.org/10.1103/PhysRevD.110.123015).

[3] S. Savastano, G. Tambalo, H. Villarrubia-Rojo and M. Zumalacárregui, *Weakly lensed gravitational waves: Probing cosmic structures with wave-optics features*, Physical Review D **108**, 103532 (2023). DOI: [10.1103/PhysRevD.108.103532](https://doi.org/10.1103/PhysRevD.108.103532), particularly Section V.A.

[4] H. G. Choi, S. Jung, P. Lu and V. Takhistov, *Coexistence Test of Primordial Black Holes and Particle Dark Matter from Diffractive Lensing*, Physical Review Letters **133**, 101002 (2024). DOI: [10.1103/PhysRevLett.133.101002](https://doi.org/10.1103/PhysRevLett.133.101002). Author version: [arXiv:2311.17829v3](https://arxiv.org/html/2311.17829v3).

[5] M. L. Agranovsky and E. T. Quinto, *Injectivity Sets for the Radon Transform over Circles and Complete Systems of Radial Functions*, Journal of Functional Analysis **139**(2), 383–414 (1996). DOI: [10.1006/jfan.1996.0090](https://doi.org/10.1006/jfan.1996.0090).

[6] M. L. Agranovsky and E. T. Quinto, *Injectivity of the spherical mean operator and related problems*, author-hosted survey, Sections 3–4. [Author full text](https://bpb-us-e1.wpmucdn.com/sites.tufts.edu/dist/e/6333/files/2021/01/proc.pdf). The survey explicitly discusses reflection-odd kernels and finite Coxeter groups; this is the directly read source for those attributions.

[7] W. R. B. Lionheart, *Histogram Tomography*, Mathematics in Engineering **2**(1), 55–74 (2020). DOI: [10.3934/mine.2020004](https://doi.org/10.3934/mine.2020004). [arXiv:1809.10446v3](https://arxiv.org/abs/1809.10446v3).

[8] D. Alekseevsky, A. Kriegl, M. Losik and P. W. Michor, *Choosing roots of polynomials smoothly*, Israel Journal of Mathematics **105**, 203–233 (1998). DOI: [10.1007/BF02780330](https://doi.org/10.1007/BF02780330). [Author full text](https://www.mat.univie.ac.at/~michor/roots.pdf), particularly Sections 4.2 and 5.2. This is a one-parameter root-selection reference; the elementary two-branch gluing statement on the plane is proved above rather than inferred from a multiparameter extension.

[9] K. C. Cheung, *Characterizing a comonotonic random vector by the distribution of the sum of its components*, Insurance: Mathematics and Economics **47**(2), 130–136 (2010). DOI: [10.1016/j.insmatheco.2010.06.004](https://doi.org/10.1016/j.insmatheco.2010.06.004). Theorem 2 states the square-integrable maximal-second-moment characterization and attributes it to prior optimal-transport literature. The publisher-indexed theorem statement was checked; its full proof was not obtained.

[10] Q. Mérigot, A. Delalande and F. Chazal, *Quantitative stability of optimal transport maps and linearization of the 2-Wasserstein space*, Proceedings of AISTATS, PMLR **108**, 3186–3196 (2020). [Published paper and supplement](https://proceedings.mlr.press/v108/merigot20a.html), Theorem 2.2 and supplementary Lemma 5.2.

[11] W. Li and R. H. Nochetto, *Quantitative Stability and Error Estimates for Optimal Transport Plans*, IMA Journal of Numerical Analysis **41**(3), 1941–1965 (2021). DOI: [10.1093/imanum/draa045](https://doi.org/10.1093/imanum/draa045). [Author version](https://arxiv.org/abs/2004.05299), Proposition 3.1 on arbitrary feasible plans and cost excess.

[P1] *Exact nonuniqueness of wave-optics gravitational lenses on finitely many source tracks*, preceding manuscript, 28 November 2026. The unchanged source, exact hash and retained claims are identified in the accompanying prior-results register.

[P2] *A sharp transverse-derivative threshold for wave-optics lens reconstruction*, preceding contribution, 29 November 2026. The unchanged source, exact hash and retained claims are identified in the accompanying prior-results register.


# Appendix B. Finite straight-track nonuniqueness and fixed-resource fibers

## Abstract

We study identifiability in the scalar thin-lens diffraction model with calibrated complex amplification and a fixed source-distance normalization. For any finite collection of affine lines in the source plane, we construct distinct smooth, nonnegative, compactly supported surface-mass densities with identical exterior potentials and total masses. Their amplification factors agree at every positive frequency on every prescribed line, including any specified finite order of source-position derivatives; all geometric images and their complete local jets also agree. A fixed data fiber contains a Cantor family of such lenses. With the tracks fixed, the mass and support can be fixed while some data fibers contain exponentially large separated families under a uniform finite regularity budget. Conversely, an open two-dimensional source region at one nonzero frequency determines any compact potential difference uniquely. This exact uniqueness has no uniform Holder stability on bounded frequency and source windows, even in arbitrarily small finite-regularity neighborhoods of any smooth lens with a positive-density patch. The proofs use exact nonlinear switching, a positive-density phase realization, and a symmetric oscillatory perturbation that avoids a nonlinear zero-frequency remainder. Standard Fourier and switching tools are explicitly credited. The construction is existential, its resources may depend on the prescribed tracks, and its physical validity is restricted to the stated scalar thin-lens model.

## 1. Question, scope, and prior work

The frequency-dependent complex amplification of a lensed coherent signal contains more information than geometric image positions and relative magnifications. An increase in information, however, does not by itself establish injectivity of the full map from a two-dimensional mass distribution to an observed waveform. This paper asks whether all-frequency measurements, even augmented by the entire geometric image data, exclude all local modifications of a nonnegative finite-mass lens.

Meena [1] studies monopole, mass-sheet, and generalized mass-sheet degeneracies, using the distribution of arrival-time areas to calculate the diffraction integral. His conclusions suggest that local changes of the delay surface can generally be distinguished by wave optics. Our result concerns the scope of that general suggestion. It leaves his calculated monopole example intact. Chen et al. [2] investigate invariance transformations and their implications for parameter estimation and cosmology. Choi et al. [3] show how diffraction distinguishes dressed and bare primordial black holes in specified lens families. Our nonparametric counterexamples do not contradict those family-dependent comparisons.

Nonuniqueness from a single-source waveform is already recognized: Savastano et al. [4, Section V.A] explicitly distinguish the impossibility of general two-dimensional reconstruction from one source from reconstruction under symmetry and perturbative assumptions. We do not claim that single-source nonuniqueness is new. The strengthening proved here is the joint, exact nonlinear ambiguity on any prescribed finite collection of entire affine source tracks, with nonnegative compact density, identical exterior potential, and every geometric image preserved. The recent form-factor analysis of Choi, Jung, and Takhistov [5] relates a central diffractive contribution to projected-density Fourier modes in a linear-potential and stationary-phase regime. It explains valuable information in diffraction without asserting the unrestricted inverse uniqueness considered here.

The finite alternating-product identity used below is elementary and belongs to the established switching-component setting of discrete tomography [6, 7]. Independent switching choices and rapidly growing discrete solution families are also classical in that setting. Fourier analyticity, uniqueness of the Fourier transform, and the logarithmic Poisson kernel are standard. The proposed contribution is their joint realization by genuine, nonnegative, finite-mass gravitational lenses, while preserving the complete nonlinear complex response on arbitrarily prescribed finite collections of source lines and preserving every geometric image. In particular, an arbitrary complex phase mask would not be sufficient: its Laplacian need not be a nonnegative surface density. Sections 3 and 4 explicitly resolve that constraint; Section 6 quantifies the resulting ambiguity in a fixed physical class.

Open-set uniqueness and severe instability from bounded wave data are established phenomena. Maretzke [8, Theorems 2.3 and 2.5] treats uniqueness and severe ill-posedness for Fresnel propagation with finite detectors. Isaev and Novikov [9, Section 4] recall instability examples for reconstruction from a finite Fourier window under fixed support and regularity bounds. We do not claim either phenomenon or the high-frequency modulation method as new. Section 7 proves a constrained version for the exact nonlinear lens map, uniformly over a whole bounded frequency and source window, near any positive-density patch, with nonnegative density and unchanged mass and exterior field. Its symmetric perturbations cancel the even nonlinear zero harmonic. These physical and simultaneous-frequency constraints specify the claim; they are not a claim to have discovered analytic-continuation instability. Stochastic microlens reconstructions with explicit modeling assumptions [10] address a different inverse task.

There is one lens plane and one fixed source redshift and distance normalization. Source coordinates are known and are not relabeled between lenses. Both complex phase and amplitude are compared with the same normalization. The theorem is not about intensity-only data, multiple source redshifts, or the full Einstein-wave system. A finite collection of lines is not every one-dimensional source curve. We make no claim that every curved track is non-identifying.

## 2. Model and the main statements

Write $x,y\in\mathbb R^2$ for lens and source coordinates. Lebesgue measure on the lens plane is $dx$. A surface density, in units of the critical density, is denoted by $\kappa$. Its potential satisfies

$$
\Delta\psi=2\kappa,\qquad
\psi(x)=\frac1\pi\int_{\mathbb R^2}\kappa(z)\log|x-z|\,dz+C.
\tag{2.1}
$$

For a smooth compactly supported density the logarithmic convolution is smooth. The additive constant is fixed in each comparison. Define

$$
S_\psi(x)=\frac{|x|^2}{2}-\psi(x),\qquad
T_{\psi,y}(x)=S_\psi(x)-y\cdot x+\frac{|y|^2}{2}.
\tag{2.2}
$$

The scalar thin-lens amplification is

$$
F_\psi(w,y)=\frac{w}{2\pi i}
\operatorname{Os}\!\int_{\mathbb R^2}e^{iwT_{\psi,y}(x)}\,dx,
\qquad w>0.
\tag{2.3}
$$

One may use a common Abel regularization for the oscillatory integral. All equalities in the proof are established first for compactly supported differences. If $\psi_1-\psi_2$ is compactly supported, then

$$
F_{\psi_1}(w,y)-F_{\psi_2}(w,y)
=\frac{w}{2\pi i}e^{iw|y|^2/2}
\int e^{-iwy\cdot x}
\left(e^{iwS_{\psi_1}(x)}-e^{iwS_{\psi_2}(x)}\right)dx.
\tag{2.4}
$$

The right-hand side is an ordinary absolutely convergent integral. Consequently it is independent of any common regularization of the exterior phase. The individual integrals for smooth compactly supported densities have an Abel definition as well: outside a large disk the potential is logarithmic plus a decaying multipole remainder. For the switching examples the exterior is exactly radial logarithmic. Appendix A records both cases.

A geometric image of source $y$ means any solution of $\nabla S_\psi(x)=y$. This definition includes degenerate stationary points. Equality of all image jets means that at every such point the two potentials agree on a neighborhood; in particular, their derivatives of every finite order and their values agree. At a caustic we do not describe a formally infinite magnification as a finite measured quantity.

**Theorem 2.1 (finite straight-track nonuniqueness).** Let $m\ge1$, and let

$$
L_j=\{y\in\mathbb R^2:n_j\cdot y=\beta_j\},
\qquad |n_j|=1,\quad 1\le j\le m,
\tag{2.5}
$$

be any prescribed affine lines. Repetitions, intersections, and parallel lines are allowed. There exist distinct smooth potentials $\psi_+$ and $\psi_-$, generated by nonnegative smooth compactly supported densities $\kappa_+$ and $\kappa_-$, with the following properties:

1. The potentials agree outside a compact set. Their total masses and their complete exterior potential fields agree.
2. For all $w>0$ and all $y\in\bigcup_jL_j$, $F_{\psi_+}(w,y)=F_{\psi_-}(w,y)$ as complex numbers.
3. For every such $y$, the geometric image sets coincide, and the potentials agree near every image. All image positions, stationary delays, and local jets therefore agree.
4. The two lenses can be chosen arbitrarily close to one constructed common baseline in any prescribed finite $C^k$ norm, while remaining distinct.

The radius and mass of the constructed baseline may depend on the collection of lines. No common upper bound on those resources is asserted. The result gives pairs of indistinguishable lenses; variation of the construction parameter does not assert a fixed-data infinite-dimensional fiber.

**Corollary 2.2 (finitely many sources).** For every finite collection of prescribed source positions at the same distance normalization, there are distinct lenses satisfying all conclusions of Theorem 2.1 at every one of those positions.

**Theorem 2.3 (open-region uniqueness at one frequency).** Suppose $\psi_1,\psi_2$ are continuous real potentials and $\psi_1-\psi_2$ is compactly supported. Interpret their response difference by (2.4). Fix $w_0>0$. If that difference vanishes for all $y$ in a nonempty open subset of $\mathbb R^2$, then $\psi_1=\psi_2$ everywhere.

The exterior hypothesis and complex calibration are part of the theorem. Theorem 2.3 is not an assertion of stable inversion, and the two theorems do not classify all possible lower-dimensional source sets.

We now state the quantitative and fixed-data extensions. A *data fiber* is the collection of potentials that give exactly the same prescribed observations. The $C^s$ norm below is the maximum of the suprema of all partial derivatives of order at most $s$. It is applied to the compact potential perturbation, not to a logarithmically growing potential itself.

**Theorem 2.4 (a fixed-data Cantor family).** Fix a finite nonempty collection of source lines as in (2.5), an integer $q\ge0$, an integer $s\ge2$, and $\eta>0$. There are a smooth physical baseline $\psi_0$, a compact set $K$, a total mass $M_0$, and a family

$$
\{\psi_\sigma:\sigma\in\{0,1\}^{\mathbb N}\}
\tag{2.6}
$$

of pairwise distinct smooth lenses such that:

1. Every density is nonnegative and compactly supported in one common bounded set, has mass $M_0$, and has exactly the same exterior potential. Every $\psi_\sigma-\psi_0$ is supported in $K$ and has $C^s$ norm at most $\eta$.
2. All members give the same complex response $F(w,y)$ and the same source derivatives $\partial_y^\alpha F(w,y)$ for $|\alpha|\le q$, every $w>0$, and every $y$ on the prescribed lines. Here equality of derivatives means that the compact response difference has those derivatives equal to zero. This avoids an unnecessary individual-integral differentiation convention.
3. All members have the same geometric image sets and complete image jets on those lines.
4. The map $\sigma\mapsto\psi_\sigma-\psi_0$ is a continuous injection from the product Cantor space into $C^\infty_K$. Thus one fixed data fiber contains a copy of the Cantor set, in the smooth topology.

This is not a claim of positive topological dimension or a linear infinite-dimensional family. The mass and support are fixed throughout (2.6).

**Theorem 2.5 (packing in fixed-resource data fibers).** Fix the lines, integers $q\ge0$ and $s\ge3$, and $\eta>0$. The observed data consist of the complex response at every positive frequency on the lines, its source derivatives through order $q$ in the difference sense of Theorem 2.4, and the geometric image sets and complete image jets. There exist one baseline, common support and exterior field, one mass, and positive constants $a,c,\delta_0,d_\rho$, all independent of $0\lt \delta\lt \delta_0$, such that for each $\delta$ one data fiber contains at least

$$
2^{\lfloor c\delta^{-2}\rfloor}
\tag{2.7}
$$

smooth nonnegative lenses in the $C^s$ potential-perturbation ball of radius $\eta$. Every distinct pair in that finite family satisfies

$$
\|\psi-\widetilde\psi\|_\infty\ge a\delta^s,
\qquad
\|\kappa-\widetilde\kappa\|_\infty
\ge d_\rho a\delta^{s-2}.
\tag{2.8}
$$

All densities have a common $C^{s-2}$ bound. The common data at one value of $\delta$ may differ from that at another value; (2.7) is not an all-scale entropy claim for one fixed fiber. The packing exponents are lower bounds, not claimed optimal entropy laws.

**Theorem 2.6 (no Holder stability on a bounded observation window).** Let $\psi_0$ be any smooth lens with nonnegative smooth compactly supported density. Suppose $\kappa_0\ge c_0>0$ on a nonempty open ball. Fix an integer $s\ge3$, $\eta>0$, $W>0$, and $Y>0$. There are a compact $K$ inside that ball and pairs of smooth physical lenses $\psi_{n,+},\psi_{n,-}$, with the same total mass and exterior potential as $\psi_0$, satisfying

$$
\operatorname{supp}(\psi_{n,\pm}-\psi_0)\subset K,
\qquad \|\psi_{n,\pm}-\psi_0\|_{C^s}\le\eta,
\tag{2.9}
$$

and having a common $C^{s-2}$ bound on their densities. For positive constants $a_0,a_1$ independent of $n$,

$$
\|\psi_{n,+}-\psi_{n,-}\|_\infty\ge a_0 n^{-s},
\qquad
\|\kappa_{n,+}-\kappa_{n,-}\|_\infty\ge a_1 n^{2-s}.
\tag{2.10}
$$

Define the observed difference norm

$$
d_{W,Y}(\psi,\widetilde\psi)
=\sup_{0\lt w\le W,\ |y|\le Y}|F_\psi(w,y)-F_{\widetilde\psi}(w,y)|.
\tag{2.11}
$$

For every integer $N\ge1$ there is a finite $C_N$ such that

$$
0\lt d_{W,Y}(\psi_{n,+},\psi_{n,-})\le C_N n^{-N}
\quad\text{for all sufficiently large }n.
\tag{2.12}
$$

Consequently no estimate with a fixed positive Holder exponent and a uniform finite constant bounds either norm in (2.10) by a power of (2.11) on this local class. The observation window includes a two-dimensional open source region, so this instability persists in the exactly injective regime of Theorem 2.3. It is not a claimed sharp logarithmic modulus.

## 3. Physical realization of prescribed phase patches

We first state two elementary potential facts to prevent the phase construction from hiding a negative-mass or nonphysical-harmonic assumption.

**Lemma 3.1 (compact potential perturbations).** If $f\in C_c^\infty(\mathbb R^2)$, then

$$
\frac1{2\pi}\int\Delta f(z)\log|x-z|\,dz=f(x),
\qquad \int\Delta f(z)\,dz=0.
\tag{3.1}
$$

Thus adding $f$ to a lens potential adds $\Delta f/2$ to the density, changes no total mass, and changes no exterior potential outside $\operatorname{supp}f$.

*Proof.* The distributional identity $\Delta\log|x|=2\pi\delta_0$ gives the first equality by two integrations by parts, which are valid because $f$ is smooth and compactly supported. Alternatively, remove a disk of radius $\epsilon$ about $x$, perform the integrations by parts there, and let $\epsilon\downarrow0$; the small-circle boundary term is $2\pi f(x)$ and the remaining small-circle terms vanish. The second equality follows by integrating each second derivative over a large rectangle outside the support. These identities fix the potential itself, not only its Laplacian. $\square$

**Lemma 3.2 (radial uniform core).** Fix $B>0$ and $R>1$. There is a nonnegative radial density $\kappa_{d,R}\in C_c^\infty(\mathbb R^2)$, equal to $1-1/R$ on $|x|\le BR$, such that its logarithmic potential has

$$
S_{d,R}(x)=\frac{|x|^2}{2R}+C_R
\quad\text{for }|x|\le BR.
\tag{3.2}
$$

*Proof.* Choose a smooth radial cutoff equal to one on the disk of radius $BR$ and zero outside a larger disk, and multiply it by $1-1/R$. For a regular radial potential the radial Poisson equation gives

$$
\psi_{d,R}'(r)=\frac2r\int_0^r t\kappa_{d,R}(t)\,dt.
\tag{3.3}
$$

Inside the uniform core this is $(1-1/R)r$. Integration proves (3.2); radial mass outside the core contributes only its constant there. The density is nonnegative and has finite mass. $\square$

**Lemma 3.3 (affine patches in a positive finite-mass lens).** Let $z_1,\ldots,z_N$ be distinct points, let $D_1,\ldots,D_N\in\mathbb R$, and let $\ell\in\mathbb R^2$. Choose pairwise disjoint smooth cutoff supports, with each cutoff $\chi_a$ equal to one near $z_a$. Set

$$
Q(z)=\sum_{a=1}^N\chi_a(z)
\left[\ell\cdot(z-z_a)+D_a-\frac{|z|^2}{2}\right],
\qquad M=\|\Delta Q\|_\infty.
\tag{3.4}
$$

For sufficiently large $R$, there is a physical finite-mass lens with phase $S_0=S_{d,R}+RQ(x/R)$, density at least $1/2$ on the cutoff supports after scaling, and affine inner patches

$$
S_0(Rz_a+u)=C_R+RD_a+\ell\cdot u.
\tag{3.5}
$$

*Proof.* Take $B$ large enough that all cutoff supports lie strictly inside $B(0,B)$. Apply Lemma 3.2. On their scaled supports,

$$
\kappa_0(x)=1-\frac1R-\frac{\Delta Q(x/R)}{2R}
\ge 1-\frac{2+M}{2R}>\frac12
\tag{3.6}
$$

as soon as $R>2+M$. Outside the cutoff supports the density is $\kappa_{d,R}\ge0$. Lemma 3.1 shows that the addition $-RQ(x/R)$ to the potential is exactly the logarithmic potential of its compact density change, with zero added mass and unchanged exterior potential. On an inner patch only its own cutoff is nonzero and that cutoff equals one, so the quadratic terms cancel and (3.5) follows. Increasing $R$ makes each inner patch large enough to contain a translated unit disk. $\square$

The scaling in (3.6) is essential. An arbitrary fixed-size interpolation of prescribed affine phases could create negative density. Here the phase interpolation has size $R$, while its second derivatives have size $R^{-1}$, and the positive uniform core supplies a fixed density margin.

## 4. Exact cancellation and geometric-image preservation

For the lines in (2.5), choose positive lengths $\lambda_j$ with

$$
\lambda_j>\sum_{i\lt j}\lambda_i.
\tag{4.1}
$$

For example, $\lambda_j=3^{j-1}$ works. Define

$$
b_j=\lambda_j n_j,\quad d_j=\lambda_j\beta_j,\quad
z_A=\sum_{j\in A}b_j,\quad D_A=\sum_{j\in A}d_j
\tag{4.2}
$$

for every subset $A\subseteq\{1,\ldots,m\}$.

**Lemma 4.1 (separated subset centers).** All $2^m$ points $z_A$ are distinct.

*Proof.* If $A\ne A'$, let $k$ be the largest index in their symmetric difference. The difference $z_A-z_{A'}$ contains $b_k$ or $-b_k$ and a signed sum of earlier vectors. Its norm is at least $\lambda_k-\sum_{i\lt k}\lambda_i>0$. This proof does not require the normals to be distinct or linearly independent. $\square$

Choose $\ell$ outside the finite union of the source lines and put

$$
\delta=\min_j|n_j\cdot\ell-\beta_j|>0.
\tag{4.3}
$$

Such a vector exists because a finite union of proper affine lines cannot cover $\mathbb R^2$. Apply Lemma 3.3 to the centers and constants in (4.2), obtaining a common baseline. Write $X_A=Rz_A$ and $C_A=RD_A$.

Choose a nonzero real $h\in C_c^\infty(B(0,1))$. After enlarging $R$, all sets $X_A+\operatorname{supp}h$ lie inside distinct affine patches. Choose $\epsilon>0$ so small that

$$
\epsilon\|\nabla h\|_\infty\lt \delta/2,
\qquad \epsilon\|\Delta h\|_\infty\lt 1/2.
\tag{4.4}
$$

Define

$$
\begin{aligned}
S_+(x)&=S_0(x)+\epsilon\sum_{|A|\,\mathrm{even}}h(x-X_A),\\
S_-(x)&=S_0(x)+\epsilon\sum_{|A|\,\mathrm{odd}}h(x-X_A),\\
\psi_\pm(x)&=|x|^2/2-S_\pm(x).
\end{aligned}
\tag{4.5}
$$

**Lemma 4.2 (physicality and distinctness).** The potentials in (4.5) are generated by nonnegative smooth compactly supported densities. They are distinct, their densities are distinct, and their total masses and exterior potentials agree. In each modified patch their densities are strictly larger than $1/4$.

*Proof.* Disjointness ensures that at most one translated bump contributes at any point. The new density is $\kappa_0-\epsilon\Delta h(x-X_A)/2$ in an affected patch. Equations (3.6) and (4.4) give the lower bound. Outside the patches the original nonnegative density is unchanged. Lemma 3.1 proves the equality of exterior fields and total masses. The two potentials differ on a patch where $h\ne0$. Their densities cannot be equal: otherwise the nonzero compactly supported potential difference would be harmonic, contradicting the maximum principle. Equivalently, integration by parts would give zero integral of its squared gradient. $\square$

**Lemma 4.3 (no changed image).** For every $y\in\bigcup_jL_j$, no stationary point of either $T_{\psi_+,y}$ or $T_{\psi_-,y}$ lies in the closed union of the bump supports. Outside this union the two phases agree locally. Therefore the image sets, critical values, and all local jets agree.

*Proof.* If $y\in L_j$, a point in a bump support has $\nabla S_\pm=\ell$ or $\ell+\epsilon\nabla h(x-X_A)$. Hence

$$
|n_j\cdot(\nabla S_\pm-y)|
\ge |n_j\cdot\ell-\beta_j|-\epsilon\|\nabla h\|_\infty
>\delta/2.
\tag{4.6}
$$

It cannot be a stationary point. The support is closed, and outside it a neighborhood has zero perturbation. Both implications for the image set follow. A finite compact density gives a logarithmic potential at infinity, so $T_{\psi_\pm,y}$ is coercive for each fixed $y$. Its global minimum is attained at a stationary point. Those minima and their values consequently agree, so the conclusion also survives the convention of subtracting the minimum delay from both phases. $\square$

Define the compact template integral

$$
H(w,y)=\int_{\mathbb R^2} e^{iw(\ell-y)\cdot u}
\left(e^{iw\epsilon h(u)}-1\right)du.
\tag{4.7}
$$

**Lemma 4.4 (nonlinear switching identity).** The exact response difference for (4.5) is

$$
\begin{aligned}
F_{\psi_+}(w,y)-F_{\psi_-}(w,y)
={}&\frac{w}{2\pi i}e^{iw(C_R+|y|^2/2)}H(w,y)\\
&\times\prod_{j=1}^m
\left[1-e^{iwR\lambda_j(\beta_j-n_j\cdot y)}\right].
\end{aligned}
\tag{4.8}
$$

*Proof.* In an even patch the difference of the two phase exponentials is the baseline exponential times $e^{iw\epsilon h}-1$; an odd patch contributes its negative. Change variables $x=X_A+u$ in each patch and use (3.5). The common integral is (4.7); the remaining finite sum is

$$
\sum_A(-1)^{|A|}e^{iw(C_A-y\cdot X_A)}
=\prod_j\left(1-e^{iwR(d_j-y\cdot b_j)}\right).
\tag{4.9}
$$

This is the ordinary expansion of a finite product. Substituting (4.2) and the prefactors from (2.4) proves (4.8). All integrals in this calculation are compact integrals, so no interchange of conditionally convergent integrals is involved. $\square$

*Proof of Theorem 2.1.* On $L_j$ the $j$th factor in (4.8) vanishes exactly for every $w$. Lemmas 4.2 and 4.3 give the physical and geometric conclusions. For a fixed finite $k$, the perturbations in (4.5) have $C^k$ norm bounded by $\epsilon\|h\|_{C^k}$ because their supports are disjoint. Decreasing $\epsilon$ makes both lenses arbitrarily close to the same baseline while preserving nonzero difference and (4.4). $\square$

*Proof of Corollary 2.2.* Choose a line through each prescribed point and apply Theorem 2.1 to the resulting finite list. $\square$

**Example 4.5 (two crossing tracks).** For $L_1=\{y_1=0\}$ and $L_2=\{y_2=0\}$ take $b_1=(1,0)$, $b_2=(0,3)$ and $d_1=d_2=0$. The four patch centers are $R(0,0)$, $R(1,0)$, $R(0,3)$, and $R(1,3)$. The two even patches form one diagonal; the two odd patches form the other. With $\ell=(1,1)$, the exact difference is proportional to

$$
H(w,y)(1-e^{-iwRy_1})(1-e^{-3iwRy_2}).
\tag{4.10}
$$

Both entire crossing tracks are invisible to the difference at all frequencies. The lenses remain distinct. By Theorem 2.3, they cannot be identical in response on an open source region at a fixed nonzero frequency.

**Proposition 4.6 (finite source jets and off-track leakage).** For any prescribed integer $q\ge0$, repeat each original line $p=q+1$ times in the list used in (4.2), using distinct superincreasing lengths for all $mp$ entries. Then the difference in (4.8), and every source derivative of total order at most $q$, vanishes on every original line. If $0\lt w\le W$, then for each original line $L_j$ there is a finite constant $C$ such that

$$
|F_{\psi_+}(w,y)-F_{\psi_-}(w,y)|
\le C\operatorname{dist}(y,L_j)^{q+1}
\quad\text{for all }y\in\mathbb R^2.
\tag{4.11}
$$

*Proof.* Each of the $p$ factors belonging to $L_j$ vanishes on that line. Any derivative of total order less than $p$ leaves at least one of these factors undifferentiated in each Leibniz term. All factors and $H$ are smooth in $y$, since $H$ is a compact integral. This proves the derivative claim. Write $a_{j,l}=R\lambda_{j,l}n_j$ for the repeated spatial vectors. The elementary inequalities

$$
|1-e^{it}|\le\min(2,|t|),\qquad
|H(w,y)|\le w\epsilon\|h\|_1
\tag{4.12}
$$

give the valid choice

$$
C=\frac{\epsilon\|h\|_1}{2\pi}
2^{mp-p}W^{p+2}\prod_{l=1}^{p}|a_{j,l}|.
\tag{4.13}
$$

The constant depends on the construction; it is not uniform in the track count or requested jet order. $\square$

Finite source jets in Proposition 4.6 are distinct from the complete *lens-plane* jets at geometric image points in Theorem 2.1. The former are obtained to any preassigned finite order by changing the construction; the latter are preserved to every order for each fixed construction. Neither statement gives infinite-order source agreement for two different lenses on an open source region.

## 5. Uniqueness from an open source region

*Proof of Theorem 2.3.* Fix $w_0>0$ and define

$$
g(x)=e^{iw_0S_{\psi_1}(x)}-e^{iw_0S_{\psi_2}(x)}.
\tag{5.1}
$$

It is continuous and compactly supported. Its Fourier transform, in the convention

$$
\widehat g(k)=\int e^{-ik\cdot x}g(x)dx,
\tag{5.2}
$$

extends to an entire function of the two complex coordinates of $k$. This follows by differentiating under the integral; the support is compact and every exponential derivative is uniformly integrable on compact complex sets. Equation (2.4) says that $\widehat g(w_0y)$ vanishes on a nonempty real open region.

For completeness, choose a real rectangle contained in that region. Holding its second coordinate fixed, the one-variable identity theorem makes the entire function zero for every complex first coordinate. Holding any such first coordinate fixed, a second use of the identity theorem makes it zero for every complex second coordinate. Thus $\widehat g$ vanishes throughout $\mathbb R^2$. Fourier uniqueness for $L^1$ functions gives $g=0$ almost everywhere, and continuity gives $g=0$ everywhere.

Consequently

$$
w_0(\psi_1(x)-\psi_2(x))\in2\pi\mathbb Z
\quad\text{for every }x.
\tag{5.3}
$$

The difference is a continuous function on a connected plane with values in a discrete set, so it is constant. It is zero outside a compact set; hence the constant is zero. This proves equality of the potentials and, whenever the Poisson equation is available, equality of their densities. $\square$

## 6. Many lenses in one data fiber

This section removes the possibility that changing a template merely changes a pair's common waveform. We keep a collection of templates fixed and change only their allocation between the two patch parities. The common waveform then stays fixed.

Use the repeated-line construction for a fixed $q$, and retain its baseline, centers, and positive-density margin. Define

$$
A_0(w,y)=\sum_{|A|\,\mathrm{even}}e^{iw(C_A-y\cdot X_A)},
\qquad
A_1(w,y)=\sum_{|A|\,\mathrm{odd}}e^{iw(C_A-y\cdot X_A)}.
\tag{6.1}
$$

Their difference is the product in (4.9). In particular $A_0=A_1$ on every prescribed line, and their difference has zero source derivatives through order $q$ there.

**Lemma 6.1 (independent template allocation).** Let $h_1,\ldots,h_K$ be smooth real templates with pairwise disjoint supports contained in a fixed compact subset of $B(0,1)$. Suppose their first- and second-derivative norms are sufficiently small for (4.4), and define

$$
S_\sigma(x)=S_0(x)+
\sum_A\sum_{l:\,\sigma_l\equiv |A|\ (\mathrm{mod}\ 2)}h_l(x-X_A),
\qquad \sigma\in\{0,1\}^K.
\tag{6.2}
$$

All $2^K$ allocations have the same prescribed line data and geometric-image data. If every template is nonzero, these potentials are pairwise distinct.

*Proof.* Disjoint template supports give the exact identity

$$
e^{iw\sum_{l\in I}h_l(u)}-1
=\sum_{l\in I}(e^{iwh_l(u)}-1)
\tag{6.3}
$$

for every index subset $I$. At most one summand is nonzero at any point; no small-amplitude expansion is used. Put

$$
H_l(w,y)=\int e^{iw(\ell-y)\cdot u}(e^{iwh_l(u)}-1)du.
\tag{6.4}
$$

The contribution of all modified patches to the response is

$$
F_{\psi_\sigma}(w,y)-F_{\psi_0}(w,y)
=\frac{w}{2\pi i}e^{iw(C_R+|y|^2/2)}
\sum_{l=1}^K A_{\sigma_l}(w,y)H_l(w,y).
\tag{6.5}
$$

On the lines this is independent of every bit. For two allocations its difference is the product $A_0-A_1$ times a signed sum of the $H_l$, so the source-jet conclusion also follows. The small-gradient argument (4.6) and the positive-density argument apply separately to the disjoint templates. If two bit sequences first differ at $l$, evaluate their potentials on a translated support where $h_l\ne0$; all other templates vanish there. The potentials differ. Their densities differ by Lemma 3.1 and the compact harmonic uniqueness argument. $\square$

*Proof of Theorem 2.4.* Choose pairwise disjoint disks in $B(0,1)$ with centers $u_l=(2^{-l},0)$ and radii $\rho_l=2^{-l-4}$ for $l\ge1$. Their only accumulation point is the origin. Fix a nonzero smooth bump $\varphi$ supported in $B(0,1)$ and set

$$
h_l(u)=a\,2^{-l^2}\varphi((u-u_l)/\rho_l).
\tag{6.6}
$$

For every fixed derivative order $b$,

$$
\sum_{l\ge1}\|h_l\|_{C^b}
\le a C_b\sum_{l\ge1}2^{-l^2+b(l+4)}\lt \infty.
\tag{6.7}
$$

Consequently every subseries and all of its derivative series converge uniformly. The resulting functions are smooth, including at the accumulation point, and every derivative there is zero. Choose $a>0$ small enough that all possible allocations satisfy the gradient and Laplacian bounds of (4.4), and the desired $C^s$ bound $\eta$.

Define (6.2) with countably many templates. This is a finite sum over patches and a uniformly differentiable series within each patch. For each fixed $w$,

$$
\sum_l\|e^{iwh_l}-1\|_1\le |w|\sum_l\|h_l\|_1\lt \infty.
\tag{6.8}
$$

Thus (6.3)-(6.5) remain valid by absolute convergence. Derivatives in $y$ of any fixed order insert bounded powers of $u$ on the common compact support, so the same argument justifies the source-jet calculation. The common line data are independent of the entire sequence $\sigma$. Compact potential additions preserve the total mass and exterior field; positivity and image preservation follow as before.

If two bit sequences differ, a template on which they differ makes their potentials different, so the map is injective. Agreement of the first $L$ bits bounds the difference in any $C^b$ seminorm by the tail of (6.7), which tends to zero. The map is continuous from the product topology to the smooth topology. A continuous injection from compact Cantor space into the Hausdorff space $C^\infty_K$ is a homeomorphism onto its image. This proves the asserted Cantor subset in a single data fiber. $\square$

*Proof of Theorem 2.5.* Fix a nonnegative bump $\varphi\in C_c^\infty(B(0,1))$ with $\varphi(0)=1$ and $\|\varphi\|_\infty=1$. Its Laplacian is not identically zero; put $d_\rho=\|\Delta\varphi\|_\infty/2>0$. A square strictly inside $B(0,1)$ contains at least $\lfloor c\delta^{-2}\rfloor$ disjoint disks of radius $\delta$ for all sufficiently small $\delta$, by an elementary square-grid construction with spacing $3\delta$. Denote their centers by $u_l$ and put

$$
h_{l,\delta}(u)=a\delta^s\varphi((u-u_l)/\delta).
\tag{6.9}
$$

At every point at most one template is nonzero. Hence a sum over any subcollection has $C^s$ norm at most $a\|\varphi\|_{C^s}$ for $\delta\le1$. Its gradient and Laplacian are bounded respectively by $a\delta^{s-1}\|\nabla\varphi\|_\infty$ and $a\delta^{s-2}\|\Delta\varphi\|_\infty$. A single sufficiently small $a>0$, independent of $\delta$, ensures the $C^s$ radius $\eta$, density positivity, and image exclusion.

Apply Lemma 6.1. If two allocations differ at $l$, the potential difference on an even patch at $u_l$ has magnitude $a\delta^s$. On that same template, its density difference has supremum $a\delta^{s-2}\|\Delta\varphi\|_\infty/2$. Supports are disjoint, so there is no cancellation by other templates. This proves (2.8). Applying at most $s-2$ derivatives to the density change uses at most $s$ derivatives of the potential change, giving a uniform density $C^{s-2}$ bound. The common baseline, exterior field, total mass, and the union of the scaled unit patches are independent of $\delta$ and the number of templates. Only the common observed waveform of a fiber may change with $\delta$. $\square$

In the potential sup norm, (2.7)-(2.8) give a lower packing exponent $2/s$ after expressing the count in terms of the separation. For the density sup norm the corresponding exponent is $2/(s-2)$. These are *worst-fiber lower bounds at each scale*. No upper entropy estimate is proved, and no claim is made that one fixed Cantor fiber realizes those exponents at every scale.

## 7. Severe instability with finite frequency and source windows

The preceding fibers use specially realized affine patches. The next argument applies locally to any smooth physical baseline with a region of strictly positive density, and does not require the source observations to lie on finitely many lines.

**Lemma 7.1 (symmetric oscillatory perturbations).** Under the hypotheses of Theorem 2.6, choose $\chi\in C_c^\infty(K)$, with $0\le\chi\le1$ and $\chi=1$ on a nonempty smaller ball. For sufficiently small fixed $a>0$, let

$$
v_n(x)=a n^{-s}\chi(x)\cos(nx_1),\qquad
\psi_{n,\pm}=\psi_0\pm v_n.
\tag{7.1}
$$

Then (2.9)-(2.10), nonnegative density, equal mass, equal exterior field, and the uniform density regularity bound all hold for sufficiently large $n$.

*Proof.* Leibniz's rule gives $\|v_n\|_{C^s}\le a B_s$ with $B_s$ independent of $n\ge1$. Also $\|\Delta v_n\|_\infty\le a B_2 n^{2-s}$. Choose $a B_s\le\eta$ and $a B_2/2\lt c_0/2$. Then $\kappa_{n,\pm}=\kappa_0\pm\Delta v_n/2$ stays nonnegative, with positive margin on $K$; outside $K$ it is unchanged. Lemma 3.1 gives the equal mass and exterior field. The same derivative calculation gives a uniform $C^{s-2}$ density bound.

For every sufficiently large integer $n$, the smaller ball where $\chi=1$ contains a point with $\cos(nx_1)=1$. At that point, $|\psi_{n,+}-\psi_{n,-}|=2a n^{-s}$. Derivatives of $\chi$ vanish nearby, so $|\kappa_{n,+}-\kappa_{n,-}|=|\Delta v_n|=a n^{2-s}$. This proves the required lower bounds with $a_0=2a$ and $a_1=a$. $\square$

**Lemma 7.2 (absence of a zero-frequency nonlinear term).** For (7.1) and the fixed observation window in (2.11), the response difference is $O(n^{-N})$ for every fixed integer $N\ge1$, uniformly over that window.

*Proof.* The compact-integral representation (2.4) has integrand

$$
-2i\,e^{iwS_{\psi_0}(x)-iwy\cdot x}
\sin\!\left(wa n^{-s}\chi(x)\cos(nx_1)\right).
\tag{7.2}
$$

Fix $N$. Expand the sine to a finite odd Taylor polynomial of degree $2J+1$, with $J$ chosen so that $s(2J+3)\ge N$. Because the argument is uniformly $O(n^{-s})$, the $L^1$ norm of the Taylor remainder is bounded by $C_J n^{-s(2J+3)}$, uniformly for $0\lt w\le W$ and $|y|\le Y$.

For an odd degree $k$, the corresponding finite-polynomial term contains

$$
\chi(x)^k\cos^k(nx_1)
=2^{-k}\chi(x)^k
\sum_{j=0}^k\binom{k}{j}e^{i(k-2j)nx_1}.
\tag{7.3}
$$

Every integer $k-2j$ is nonzero. The amplitude

$$
B_{k,w,y}(x)=\chi(x)^k e^{iwS_{\psi_0}(x)-iwy\cdot x}
\tag{7.4}
$$

has compact support and all fixed-order derivatives uniformly bounded in $L^1$ over the observation window. Integrating a term of (7.3) by parts $N$ times in $x_1$ therefore bounds its integral by

$$
\frac{\|\partial_{x_1}^N B_{k,w,y}\|_1}
{|k-2j|^N n^N}\le C_{k,N}n^{-N}.
\tag{7.5}
$$

Only finitely many $k$ and $j$ occur. Their factors $(wa n^{-s})^k/k!$ are uniformly bounded, and the exterior prefactor in (2.4) has magnitude at most $W/(2\pi)$. Adding the polynomial and remainder estimates proves the result.

The symmetric pair in (7.1) is necessary for this argument. Comparing $\psi_0+v_n$ only to $\psi_0$ would include even powers of $\cos(nx_1)$ and hence a zero harmonic at second order; a superalgebraic estimate would not follow from the same reasoning. $\square$

*Proof of Theorem 2.6.* Lemmas 7.1 and 7.2 give the bounds and the physical class. The response norm is strictly positive: if it were zero, then at $w=W/2$ the responses would agree on the open ball $|y|\lt Y$, and Theorem 2.3 would force equal potentials, contrary to (2.10).

If for some $\alpha>0$ and $C\lt \infty$ there were a uniform bound

$$
\|\psi-\widetilde\psi\|_\infty\le C d_{W,Y}(\psi,\widetilde\psi)^\alpha,
\tag{7.6}
$$

apply it to the constructed pairs and choose an integer $N>s/\alpha$. Equations (2.10) and (2.12) would give $a_0n^{-s}\le C C_N^\alpha n^{-N\alpha}$ for arbitrarily large $n$, an impossibility. Replacing $s$ by $s-2$ in this final comparison proves the same assertion for density recovery. $\square$

**Corollary 7.3 (deterministic noise obstruction).** If observed complex data are known only up to a uniform error $\varepsilon_n=d_{W,Y}(\psi_{n,+},\psi_{n,-})/2$, the midpoint of the two exact data functions is compatible with either lens. Every estimator receiving this midpoint has worst-case potential error at least $a_0n^{-s}/2$ over the pair, and worst-case density error at least $a_1n^{2-s}/2$ when estimating the density. Thus the no-Holder statement is an estimation obstruction, not only a failure of one reconstruction formula.

*Proof.* The midpoint is at distance $\varepsilon_n$ from each exact datum. The triangle inequality forces any proposed estimate to be at distance at least half the pair separation from at least one of the two possible truths. $\square$

## 8. Interpretation and boundaries

Theorem 2.1 is stronger than a lack of uniqueness at finitely many sampled frequencies: all positive frequencies and entire straight source tracks are included. It also survives the addition of the full geometric image data, since the modified patches never contain an image of a prescribed source. The equality is exact in the nonlinear thin-lens integral, rather than a cancellation of its first variation.

The construction is local in the sense that the two lens potentials differ only on a compact set; it is not a mass-sheet rescaling. Their exterior potentials, masses, source coordinates, and frequency scales are identical. The density *difference* has both signs, as any nonzero zero-mass redistribution must, while each actual density is nonnegative. Those two statements are compatible.

The nonnegative class studied here is broad. The baseline is deliberately engineered and can become large as more tracks are prescribed. We do not establish generic ambiguity around every lens, ambiguity inside any specified spherical profile family, a fixed maximum lens radius, a fixed total-mass budget independent of the tracks, or equality when sources have different distance normalizations. A compact smooth projected density is physically admissible at the level of the lensing Poisson equation; this is not a claim that every constructed profile is a dynamically stable galaxy or a realizable cosmological population.

The positive uniqueness result assumes an open continuum of known source positions and exact calibrated complex data. Such data can be unrealistic for a particular gravitational-wave observation. Its role is mathematical: it shows that the negative result is a sampling obstruction, not a claim that the lensing map is everywhere non-injective with unlimited angular data. It does not establish a practical reconstruction algorithm or any noise tolerance.

## Appendix A. Exterior definition of the diffraction integral

For the switching constructions the potential outside a common disk is $\mu\log r+C$ with $\mu\ge0$, because the reference density is radial and every added potential is compactly supported. Their exterior phase is

$$
T(x)=|x|^2/2-\mu\log|x|-y\cdot x+C'.
\tag{A.1}
$$

For the arbitrary baseline allowed in Theorem 2.6, compact support of the density gives $\psi(x)=\mu\log r+C+E(x)$, with $\mu=\pi^{-1}\int\kappa$ and $\partial^\alpha E(x)=O(r^{-1-|\alpha|})$ for every multi-index $\alpha$. To see these bounds, take $r$ greater than twice the support radius, write $\log|x-z|=\log r+\log|x/r-z/r|$, and differentiate the second term under the integral. The variable $z$ remains in a fixed compact set separated from the exterior $x$; the first omitted multipole is $O(r^{-1})$, and each $x$ derivative supplies one more inverse power. Thus the general exterior phase is (A.1) minus $E(x)$ and obeys the same bounds used below.

For fixed $y$ and sufficiently large $|x|$, $|\nabla T(x)|\ge |x|/2$. Choose a smooth partition separating a compact region from this exterior. On the exterior use the integration-by-parts operator

$$
L=\frac{\nabla T\cdot\nabla}{iw|\nabla T|^2},\qquad
Le^{iwT}=e^{iwT}.
\tag{A.2}
$$

The vector coefficient is $O(r^{-1})$, and its derivatives of order $a$ are $O(r^{-1-a})$. Applying the formal adjoint twice to an exterior smooth cutoff gives an amplitude $O(r^{-4})$, with integrable tail in two dimensions. Insert the Abel factor $e^{-\eta|x|^2}$ with $\eta>0$ before integrating by parts. For every multi-index $\alpha$, its derivative is bounded by $C_\alpha r^{-|\alpha|}$ uniformly in $\eta>0$ on this exterior: each polynomial in $\sqrt\eta x$ is bounded after multiplication by a Gaussian, and powers of $\sqrt\eta$ can be rewritten using $r^{-1}$. Thus the twice-adjoint amplitude is bounded by a common integrable $Cr^{-4}$ and converges pointwise as $\eta\downarrow0$. Dominated convergence defines the Abel limit. The compact interior is an ordinary integral. The potentials being compared have the same exterior phase, so that exterior cancels before any limiting operation, yielding (2.4). No high-frequency asymptotic formula is used in the switching proof.

## References

[1] A. K. Meena, *Which gravitational lensing degeneracies are broken in wave-optics?*, Physical Review D **110**, 103024 (2024). DOI: [10.1103/PhysRevD.110.103024](https://doi.org/10.1103/PhysRevD.110.103024). Full text checked: [arXiv:2409.00145v2](https://arxiv.org/html/2409.00145v2), especially Sections 3-5.

[2] A. Chen, P. Cremonese, J. M. Ezquiaga, and D. Keitel, *Invariance transformations in wave-optics lensing: Implications for gravitational-wave astrophysics and cosmology*, Physical Review D **110**, 123015 (2024). DOI: [10.1103/PhysRevD.110.123015](https://doi.org/10.1103/PhysRevD.110.123015). [arXiv:2408.03856v2](https://arxiv.org/html/2408.03856v2).

[3] H. G. Choi, S. Jung, P. Lu, and V. Takhistov, *Coexistence Test of Primordial Black Holes and Particle Dark Matter from Diffractive Lensing*, Physical Review Letters **133**, 101002 (2024). DOI: [10.1103/PhysRevLett.133.101002](https://doi.org/10.1103/PhysRevLett.133.101002). Full text and Supplement I: [arXiv:2311.17829v3](https://arxiv.org/html/2311.17829v3).

[4] S. Savastano, G. Tambalo, H. Villarrubia-Rojo, and M. Zumalacarregui, *Weakly lensed gravitational waves: Probing cosmic structures with wave-optics features*, Physical Review D **108**, 103532 (2023). DOI: [10.1103/PhysRevD.108.103532](https://doi.org/10.1103/PhysRevD.108.103532). Publisher full text checked, especially Sections II and V.A.

[5] H. G. Choi, S. Jung, and V. Takhistov, *Gravitational Wave Diffractive Images Reveal the Structure of Astrophysical Objects*, [arXiv:2610.31441v1](https://arxiv.org/html/2610.31441v1) (2026). Sections 2.3, 2.5, and 8 checked. This reference is a preprint, not used as a formally published journal benchmark.

[6] R. J. Gardner and P. Gritzmann, *Discrete tomography: Determination of finite sets by X-rays*, Transactions of the American Mathematical Society **349**, 2271-2295 (1997). DOI: [10.1090/S0002-9947-97-01741-8](https://doi.org/10.1090/S0002-9947-97-01741-8). Cited for the established switching-component setting; the specific product identity needed here is proved in (4.9).

[7] L. Hajdu and R. Tijdeman, *Algebraic aspects of discrete tomography*, Journal für die reine und angewandte Mathematik **534**, 119-128 (2001). DOI: [10.1515/crll.2001.037](https://doi.org/10.1515/crll.2001.037). [Author-hosted full text](https://math.unideb.hu/sites/default/files/inline-files/disctom8.pdf), especially Section 2 and Theorem 1.

[8] S. Maretzke, *Locality estimates for Fresnel-wave-propagation and stability of X-ray phase contrast imaging with finite detectors*, Inverse Problems **34**, 124004 (2018). DOI: [10.1088/1361-6420/aae78f](https://doi.org/10.1088/1361-6420/aae78f). [arXiv:1805.06185v3](https://arxiv.org/html/1805.06185v3), especially Section 2.1 and Theorems 2.3-2.5.

[9] M. Isaev and R. G. Novikov, *Stability estimates for reconstruction from the Fourier transform on the ball*, Journal of Inverse and Ill-Posed Problems **29**, 421-433 (2021). DOI: [10.1515/jiip-2020-0106](https://doi.org/10.1515/jiip-2020-0106). [arXiv:2007.12013v1](https://arxiv.org/pdf/2007.12013), especially Section 4.

[10] M. Zumalacarregui and X. Shan, *Effective description of lensed gravitational waves diffracted by stellar fields*, Physical Review D **114**, 063038 (2026). DOI: [10.1103/d5fx-xgd2](https://doi.org/10.1103/d5fx-xgd2). The model, reconstruction assumptions, and concluding discussion were checked; its numerical forecasts were not independently reproduced.

This is a theoretical research manuscript. The stated proofs have not yet been checked by a proof assistant, and no external peer-review or publication status is claimed.


# Appendix C. The transverse-source-jet threshold

## Abstract

We study calibrated complex amplification in the scalar thin-lens model when source positions range along a straight line and a finite number of derivatives normal to that line are available. Suppose that every transverse sublevel set of the lens delay contains at most $m$ intervals and that compared potentials agree outside a compact set. We prove that normal derivatives of orders $0,\ldots,2m-1$ determine the potential uniquely. The highest required order $2m-1$ is sharp: below it, any baseline with a suitable regular band and a positive density margin on all its endpoint branches has exact local data fibers parameterized by $2m-p-1$ arbitrary smooth functions, where $p$ is the highest measured order. These deformations preserve nonnegative density, total mass, exterior potential, and every geometric image and local image jet for sources on the line. Positive Plummer sums establish that the global interval classes and the sharpness examples exist for every $m$. The proof identifies the measured derivatives with transverse sublevel moments and then applies the classical finite Markov moment mechanism. A single interval is recovered from its width and centroid; its zeroth-order ambiguity is the familiar level shear. Finally, indistinguishable jets imply a quantitative small-offset bound, and fixed pairs with jets through order $2m-2$ equal require $\Theta(|h|^{-(4m-2)})$ independent observations in a specified Gaussian mean-testing experiment as the normal offset $h$ vanishes. This last statement concerns fixed-pair testing, not a reconstruction minimax rate or a detector forecast.

## 1. Question and relation to previous work

Wave-optics lensing encodes a delay surface through an oscillatory integral. Its frequency dependence can distinguish lenses that have the same geometric images, but it does not automatically identify an unrestricted two-dimensional mass distribution. Here we ask a more specific question: how many derivatives with respect to source position, normal to an observed source line, are sufficient when a bound on the transverse complexity of the delay is known?

The structural parameter is the number of intervals in a transverse delay sublevel set. It counts possible connected regions on a line in the lens plane below a prescribed delay level. It is not the number of geometric images, the number of observed sources, or the number of mass components. Under an upper bound of $m$ intervals, we establish the exact threshold of $2m$ normal derivative fields, including the response itself. Each field is an exact function of frequency and tangential source position on an open set; these are not $2m$ scalar samples. Below that threshold we construct physical deformations in a fixed data fiber near any baseline satisfying an explicit regular-band condition. The result therefore relates a geometric prior to the order of additional source information that removes the ambiguity.

The diffraction model is standard [1]. Meena [2] examines several lensing degeneracies through delay-area distributions and gives examples in which wave optics distinguishes changes invisible to geometric data. Chen et al. [3] study invariance transformations and their implications for inference. Savastano et al. [7, Section V.A] already recognize that one source's frequency-dependent response cannot reconstruct a general two-dimensional lens and distinguish that limitation from reconstruction with symmetry and perturbative assumptions. Our statements neither claim this single-source limitation as new nor contradict the calculated examples in those papers. They give exact criteria for a particular acquisition geometry and a specified nonparametric class.

The finite-dimensional algebra used here is established. Gosse and Runborg [4] study finite Markov moment problems for sums of interval indicators, including the recovery of endpoints from finitely many moments. The interval-moment lemma below is a self-contained specialization of that mechanism, not a new moment-reconstruction principle. Likewise, translating both inverse branches at a fixed level is the classical shear freedom in Abel-type inverse problems; Asorey et al. [5] discuss that freedom and its relation to isoperiodic systems. Our single-interval calculation makes its role in source-line lens data explicit.

A companion manuscript [6] already constructs exact ambiguities on any finite collection of affine source tracks, including arbitrary prescribed finite source jets and all geometric image jets. It also constructs Cantor data fibers and proves open-source-region uniqueness and bounded-window instability. Those are prior results for the present paper. Here the new question is the sharp derivative threshold under a transverse interval bound, together with continuous exact fibers near a given regular physical baseline. The mathematical ingredients remain Fourier uniqueness, the finite Markov moment problem, the implicit-function theorem, and the logarithmic Poisson kernel. The contribution claimed is their precise connection to the lens observables and the physical realization of the resulting threshold and local fibers.

## 2. Model, acquisition geometry, and principal result

### 2.1. Potentials and compact response differences

Write $x=(u,v)$ for lens coordinates and $y=(s,r)$ for source coordinates. We choose coordinates so that the observed source line is $r=0$. One lens plane, one source-distance normalization, and one frequency normalization are fixed throughout. Source coordinates are known and are not relabeled between lenses.

A physical potential in this paper has a smooth nonnegative surface density $\kappa=\Delta\psi/2$ with finite total mass and finite logarithmic moment $\int\kappa(z)\log(2+|z|)\,dz\lt \infty$, and satisfies

$$
\psi(x)=\frac1\pi\int_{\mathbb R^2}\kappa(z)\log|x-z|\,dz+C.
\tag{2.1}
$$

The examples below have smooth densities, finite mass, and finite logarithmic moment. The additive constant and external field are fixed in each comparison. Define

$$
Q_\psi(u,v)=\frac12(u^2+v^2)-\psi(u,v),
\qquad
T_{\psi,(s,r)}(u,v)=Q_\psi(u,v)-su-rv+\frac12(s^2+r^2).
\tag{2.2}
$$

We assume that $Q_\psi$ is smooth and coercive: $Q_\psi(x)\to+\infty$ as $|x|\to\infty$. In particular, each transverse sublevel set is bounded. The scalar amplification is conventionally written

$$
F_\psi(w,s,r)=\frac{w}{2\pi i}
\operatorname{Os}\!\int_{\mathbb R^2}e^{iwT_{\psi,(s,r)}(u,v)}\,du\,dv,
\qquad w>0.
\tag{2.3}
$$

No proof below differentiates or changes variables in this unbounded oscillatory integral. We compare smooth potentials with

$$
f=\psi_1-\psi_0\in C_c^\infty(\mathbb R^2)
\tag{2.4}
$$

and use their ordinary, absolutely convergent response difference

$$
\begin{aligned}
D(w,s,r)
&=\int_{\mathbb R^2}e^{-iw(su+rv)}
  \left(e^{iwQ_1(u,v)}-e^{iwQ_0(u,v)}\right)\,du\,dv,\\
\Delta F(w,s,r)
&=\frac{w}{2\pi i}e^{iw(s^2+r^2)/2}D(w,s,r).
\end{aligned}
\tag{2.5}
$$

The integrand is supported in the fixed compact set $\operatorname{supp}f$. Equation (2.5) agrees with subtraction of the individual responses under a common regularization whenever those responses exist. It also defines the relative response directly, without requiring an existence theorem for every possible exterior phase. All assertions about equality of response derivatives mean that the corresponding derivative of (2.5) vanishes. Thus the inverse statements depend only on an unambiguous compact integral. The explicit physical examples have quadratic-minus-logarithmic exterior phase; Appendix A verifies their common Abel convention.

The normal jet through order $p\ge0$ consists of

$$
\left(\partial_r^k F(w,s,0)\right)_{k=0}^{p}.
\tag{2.6}
$$

Complex phase and amplitude are calibrated in a common convention across source positions. Multiplication by the common factor $e^{iw(s^2+r^2)/2}$ gives an invertible triangular transformation of every finite normal jet. Consequently, for $w>0$, vanishing of the jet of $\Delta F$ is equivalent to vanishing of the jet of $D$.

### 2.2. The interval class

For $u,t\in\mathbb R$ define

$$
A_\psi(u,t)=\{v\in\mathbb R:Q_\psi(u,v)\le t\},
\qquad
M_{\psi,k}(u,t)=\int_{A_\psi(u,t)}v^k\,dv.
\tag{2.7}
$$

We say that a lens has transverse interval bound $m$ if every $A_\psi(u,t)$ agrees up to a null set with a union of at most $m$ bounded intervals. Empty sets and zero-length intervals are allowed. Both compared lenses must satisfy the bound. The bound concerns all transverse positions and all delay levels, not merely one selected regular band.

**Theorem 2.1 (sharp normal-derivative threshold).** Fix $m\ge1$.

1. **Uniqueness.** Let $\psi_0,\psi_1$ be smooth potentials satisfying (2.4), with coercive phases and transverse interval bound $m$. If their calibrated normal jets through order $2m-1$ agree for every $w>0$ and $s\in\mathbb R$, then $\psi_1=\psi_0$. Equality on any product of nonempty open intervals in $w>0$ and $s$ already suffices.
2. **Sharpness in the physical class.** For every $0\le p\le2m-2$, there is a smooth baseline with strictly positive finite-mass density and transverse interval bound $m$ whose order-$p$ data fiber contains distinct arbitrarily small smooth physical perturbations. The perturbations have compact potential differences, the same total mass and exterior potential, and the same geometric images and complete local image jets for every source $(s,0)$. They remain in the class with transverse interval bound $m$.
3. **Local structure at a given baseline.** More generally, whenever a baseline has a compact regular band with exactly $m$ sublevel intervals and positive density on all $2m$ endpoint strips, the nearby, supported, branch-preserving order-$p$ data fiber is parameterized by $2m-p-1$ freely chosen smooth functions of $(u,t)$ for $0\le p\le2m-2$. The precise support and regularity assumptions are given in Theorem 5.1.

The highest derivative order in part 1 is $2m-1$; the number of derivative fields, counting order zero, is $2m$. Each field is known continuously on the stated open acquisition set. Part 2 makes this order minimal for this class and acquisition geometry. It does not assert a threshold for intensity data, arbitrary source curves, multiple source redshifts, or unknown exterior potentials. Sections 3 and 4 prove part 1. Section 5 proves part 3, and Section 6 supplies physical baselines that prove part 2.

## 3. Exact source jets are transverse sublevel moments

**Proposition 3.1 (observable equivalence).** Suppose $\psi_1-\psi_0$ is smooth and compactly supported and both phases are smooth and coercive. For any integer $p\ge0$, the following are equivalent:

1. $\partial_r^k\Delta F(w,s,0)=0$ for every $0\le k\le p$, every $w>0$, and every $s\in\mathbb R$.
2. The same equalities hold on a product $W\times S$, where $W\subset(0,\infty)$ and $S\subset\mathbb R$ are nonempty open intervals.
3. $M_{1,k}(u,t)=M_{0,k}(u,t)$ for every $u,t\in\mathbb R$ and every $0\le k\le p$.

There is no interval-count assumption in this proposition.

**Proof.** Choose $U,V>0$ so that the potential difference is supported inside $(-U,U)\times(-V,V)$. For fixed $u$ and $k$ let $\nu_{u,k}$ be the finite signed measure

$$
\nu_{u,k}
=(Q_1(u,\cdot))_*\bigl(v^k\mathbf1_{[-V,V]}\,dv\bigr)
 -(Q_0(u,\cdot))_*\bigl(v^k\mathbf1_{[-V,V]}\,dv\bigr).
\tag{3.1}
$$

Odd $k$ causes no difficulty: these are signed finite measures. Their difference is zero for $|u|\ge U$, and for $|u|\le U$ its delay support lies in one fixed compact interval, by continuity of $Q_0,Q_1$ on the rectangle. Its Fourier transform is

$$
B_k(w,u)=\int_{-V}^{V}v^k
  \left(e^{iwQ_1(u,v)}-e^{iwQ_0(u,v)}\right)\,dv.
\tag{3.2}
$$

For real $w$, this is a continuous compactly supported function of $u$. For fixed $u$ it is entire in $w$. Differentiation under the compact integral in (2.5) gives

$$
\partial_r^kD(w,s,0)
=(-iw)^k\int_{-U}^{U}e^{-iwsu}B_k(w,u)\,du.
\tag{3.3}
$$

Assume condition 2. The triangular jet observation after (2.6) shows that the left side of (3.3) is zero for all $k\le p$ on $W\times S$. Fix $w\in W$. The right side, as a function of complex $s$, is entire because the $u$ support is compact. The identity theorem extends its vanishing from $S$ to all real $s$. Since $w\ne0$, $ws$ ranges over all Fourier frequencies. Fourier uniqueness gives $B_k(w,u)=0$ almost everywhere in $u$; continuity upgrades this to every $u$.

For each fixed $u$, the entire function $B_k(\cdot,u)$ therefore vanishes on $W$ and hence everywhere. Fourier uniqueness for finite signed measures implies $\nu_{u,k}=0$. Taking its cumulative value on $(-\infty,t]$ yields

$$
0=\nu_{u,k}(( -\infty,t])=M_{1,k}(u,t)-M_{0,k}(u,t).
\tag{3.4}
$$

The last equality holds because the phases coincide outside $[-V,V]$, so those parts of the sublevel moments cancel. This proves $2\Rightarrow3$.

Conversely, condition 3 makes every cumulative signed measure in (3.4) zero. A finite signed measure is determined by these half-line values, so $\nu_{u,k}=0$. Equations (3.2) and (3.3) then give zero normal jets of $D$, and hence of $\Delta F$, for all positive frequencies and all $s$. Thus $3\Rightarrow1$, while $1\Rightarrow2$ is immediate. $\square$

The proposition separates two inversions. Tangential source variation resolves $u$ by Fourier uniqueness, and frequency variation resolves delay. Each normal derivative contributes the next power of the transverse coordinate $v$. The open-window statement uses analytic continuation of exact compact-support transforms; it is an injectivity statement and supplies no noise stability estimate.

## 4. Finite interval moments and uniqueness

**Lemma 4.1 (classical finite-interval moment uniqueness).** Let $A,B\subset\mathbb R$ be bounded sets, each agreeing up to a null set with a union of at most $m$ intervals. If

$$
\int_A v^k\,dv=\int_B v^k\,dv,
\qquad k=0,\ldots,2m-1,
\tag{4.1}
$$

then $A=B$ up to a null set.

**Proof.** Remove zero-length components and merge touching intervals. Write a nonempty set canonically as

$$
A=\bigcup_{j=1}^{n_A}[a_j,b_j],
\qquad a_1\lt b_1\lt a_2\lt \cdots\lt a_{n_A}\lt b_{n_A},
\qquad n_A\le m.
\tag{4.2}
$$

For real $z$ larger than all endpoints, direct integration and a convergent geometric series give

$$
\begin{aligned}
C_A(z)&=\int_A\frac{dv}{z-v}
       =\sum_{j=1}^{n_A}\log\frac{z-a_j}{z-b_j}
       =\sum_{k=0}^\infty\frac{\mu_k(A)}{z^{k+1}},\\
R_A(z)&=e^{C_A(z)}
       =\frac{P_A(z)}{H_A(z)}
       =\frac{\prod_{j=1}^{n_A}(z-a_j)}{\prod_{j=1}^{n_A}(z-b_j)}.
\end{aligned}
\tag{4.3}
$$

Use $R_A=1$ for the empty set. Equality (4.1) implies $C_A-C_B=O(z^{-2m-1})$, and hence $R_A-R_B=O(z^{-2m-1})$ as $z\to+\infty$. Multiplication by $H_AH_B$ gives the polynomial

$$
P_AH_B-P_BH_A=O(z^{n_A+n_B-2m-1})=O(z^{-1}).
\tag{4.4}
$$

A polynomial tending to zero at infinity is zero. Thus $R_A=R_B$. Each ratio in (4.3) is reduced because a left endpoint never equals a right endpoint in its canonical representation. Unique factorization of monic polynomials identifies its zeros and poles and therefore the ordered endpoints. This includes the empty case and proves the result. $\square$

This is the finite Markov moment mechanism discussed in [4]. The structural restriction matters: the lemma does not assert that $2m$ moments determine an arbitrary measurable set or an arbitrary function between zero and one.

**Proof of Theorem 2.1, part 1.** Proposition 3.1 identifies the sublevel moments of orders $0,\ldots,2m-1$ for every $u,t$. Lemma 4.1 therefore identifies the corresponding sublevel sets up to null sets. If $Q_1(u_0,v_0)\ne Q_0(u_0,v_0)$, choose $t$ strictly between these two values. Continuity in $v$ gives an interval of positive length on which one phase is below $t$ and the other above it. That contradicts equality of the sublevel sets up to null sets for $(u_0,t)$. Hence $Q_1=Q_0$, and therefore $\psi_1=\psi_0$. The open-window conclusion follows from the same proposition. $\square$

### 4.1. One interval: width and centroid

For a nonempty interval $[a,b]$, its first two moments are

$$
M_0=b-a=L,
\qquad
M_1=\frac{b^2-a^2}{2}=L c,
\qquad c=\frac{a+b}{2}.
\tag{4.5}
$$

Thus $a=M_1/M_0-M_0/2$ and $b=M_1/M_0+M_0/2$. The line response determines the width through Proposition 3.1. The first normal derivative supplies the centroid and fixes the two endpoints. Empty or zero-length levels require no endpoint recovery because they have no effect on the moment comparison.

If only $M_0$ is fixed on a regular two-branch band, all nearby endpoint pairs with the same width have the form

$$
a(u,t)\longmapsto a(u,t)+q(u,t),
\qquad
b(u,t)\longmapsto b(u,t)+q(u,t).
\tag{4.6}
$$

This is the level-shear freedom familiar from Abel-type inverse problems [5]. Section 5 shows exactly when arbitrary small compactly supported choices of $q$ give physical lens potentials while preserving all source-line image data. Positivity on both moved branches is required; positivity in one unrelated patch does not suffice.

## 5. Exact local fibers near a regular physical baseline

### 5.1. Regular-band assumptions and endpoint coordinates

Let $I_0,J_0$ be bounded open intervals. Suppose that, on a neighborhood of $\overline{I_0}\times\overline{J_0}$, every transverse sublevel set of a smooth coercive baseline phase $Q_0$ has exactly $m$ positive-length components with ordered endpoints

$$
e_1(u,t)\lt e_2(u,t)\lt \cdots\lt e_{2m}(u,t),
\qquad Q_0(u,e_j(u,t))=t,
\qquad Q_{0,v}(u,e_j(u,t))\ne0.
\tag{5.1}
$$

These endpoints enumerate the entire boundary of the sublevel set, not a selected subset of its branches. They are smooth by the implicit-function theorem. The left endpoints have $Q_{0,v}\lt 0$, and the right endpoints have $Q_{0,v}>0$. Define the disjoint endpoint strips

$$
\Omega_j=\{(u,e_j(u,t)):(u,t)\in I_0\times J_0\}.
\tag{5.2}
$$

Their closures are compact. We assume that the physical baseline density satisfies

$$
\kappa_0\ge c_0>0
\quad\text{on a neighborhood of }\bigcup_{j=1}^{2m}\overline{\Omega_j}.
\tag{5.3}
$$

Choose smaller open intervals $I,J$ with $\overline I\subset I_0$ and $\overline J\subset J_0$. All free deformations below have compact support in $I\times J$. This leaves a fixed neighborhood of each strip boundary unchanged.

**Theorem 5.1 (physical local fiber chart).** Under (5.1)--(5.3), fix $0\le p\le2m-2$ and put $d=2m-p-1$. For every sufficiently small

$$
h=(h_{p+2},\ldots,h_{2m})\in C_c^\infty(I\times J;\mathbb R^d)
\tag{5.4}
$$

there is a unique nearby endpoint vector $r=(r_1,\ldots,r_{2m})$ with $r_j=e_j+h_j$ for $j\ge p+2$ and

$$
G_p(r)=G_p(e),
\qquad
G_p(z)_k=\frac1{k+1}\sum_{j=1}^{2m}(-1)^j z_j^{k+1},
\quad 0\le k\le p.
\tag{5.5}
$$

These endpoints define a smooth physical potential $\psi_h$, equal to $\psi_0$ off the endpoint strips, with the following properties:

1. All calibrated source-line normal jets through order $p$ agree exactly with those of $\psi_0$ for all $w>0$ and $s\in\mathbb R$.
2. The density is nonnegative, has the same total mass, and gives the same complete exterior potential as the baseline. Different $h$ give different potentials and different densities.
3. Every source $(s,0)$ has exactly the same geometric image set, and the two potentials agree on neighborhoods of all those images.
4. If the baseline has a global transverse interval bound, every member has the same bound.
5. Conversely, consider sufficiently nearby perturbations supported strictly inside these strips, retaining their regular branch topology, and whose endpoint displacements are compactly supported in the same fixed smaller rectangle $I\times J$. Such a perturbation belongs to the order-$p$ data fiber exactly when its endpoints satisfy (5.5). In the displayed chart it is obtained uniquely by its last $d$ endpoint displacements.

Smallness may be imposed in a finite smooth norm strong enough to control the desired potential norm and the density. In particular, the family contains distinct members arbitrarily close to the baseline in every prescribed finite $C^\ell$ norm of the potential difference.

**Proof.** For ordered endpoints $z_1\lt \cdots\lt z_{2m}$, direct integration over the intervals gives the moments $G_p(z)_k$. The Jacobian of this map is

$$
\frac{\partial G_p(z)_k}{\partial z_j}=(-1)^j z_j^k.
\tag{5.6}
$$

Every square submatrix formed by $p+1$ distinct columns is a signed Vandermonde matrix. It is invertible. In particular, the first $p+1$ columns are invertible at every $e(u,t)$, with determinant bounded away from zero on the compact parameter rectangle. The parameter-dependent implicit-function theorem therefore solves (5.5) uniquely for $r_1,\ldots,r_{p+1}$ after the remaining endpoints are chosen. Compactness gives one uniform small neighborhood. On overlaps of local parameter charts, uniqueness identifies the solutions, so they form one smooth solution on the rectangle.

Let $a_j=r_j-e_j$. Wherever the free functions vanish, $r=e$ is a solution, so uniqueness gives $a_j=0$ for every $j$. Thus all solved shifts have compact support in $I\times J$. Smooth dependence in the finite-dimensional implicit equation gives control of their derivatives in each fixed finite norm. For sufficiently small choices they preserve endpoint order.

On $\Omega_j$ define

$$
\Phi(u,v)=\bigl(u,v+a_j(u,Q_0(u,v))\bigr),
\tag{5.7}
$$

and set $\Phi$ equal to the identity elsewhere. The shifts vanish near strip boundaries, so this is a global smooth map. Its Jacobian determinant on $\Omega_j$ is

$$
\det D\Phi=1+\partial_t a_j(u,Q_0(u,v))Q_{0,v}(u,v).
\tag{5.8}
$$

It is positive for sufficiently small $C^1$ shifts. For every fixed $u$, the second coordinate of $\Phi$ is therefore a strictly increasing map of the real line, equal to the identity outside a compact interval. It is onto and one-to-one. The inverse-function theorem gives a global smooth inverse, and each strip is mapped onto itself because its boundary neighborhoods are fixed. Define

$$
Q_h=Q_0\circ\Phi^{-1},
\qquad
\psi_h=\frac12(u^2+v^2)-Q_h.
\tag{5.9}
$$

The inverse branches of $Q_h$ in the band are precisely $r_j$, since $\Phi(u,e_j(u,t))=(u,r_j(u,t))$. Outside the parameter band, the sublevel sets are unchanged: on a moved strip the phase remains between the same two boundary levels, and the vertical map fixes both ends. Inside the band, (5.5) gives equality of moments through order $p$. Proposition 3.1 proves assertion 1.

The difference $f_h=\psi_h-\psi_0$ is smooth and supported compactly inside the union of strips. It tends to zero in each fixed finite $C^\ell$ norm when the free functions tend to zero in a sufficiently strong finite norm. Its density change is $\delta\kappa_h=\Delta f_h/2$. By decreasing the allowed perturbation size, we ensure

$$
\|\Delta f_h\|_\infty\lt 2c_0.
\tag{5.10}
$$

Together with (5.3) this gives nonnegative density; outside the strips the baseline is unchanged. Compact support and integration by parts give

$$
\int_{\mathbb R^2}\delta\kappa_h\,dx=0,
\qquad
\frac1{2\pi}\int_{\mathbb R^2}\Delta f_h(z)\log|x-z|\,dz=f_h(x).
\tag{5.11}
$$

For the second identity one uses $\Delta\log|x|=2\pi\delta_0$ in the distributional sense; compact support removes boundary terms. Hence $\psi_h$ is the actual logarithmic potential of its new density with the same constant in (2.1), not merely a phase with a prescribed local Laplacian. Equation (5.11) proves conservation of mass, and compact support of $f_h$ proves equality of the complete exterior potential. Distinct free functions give distinct endpoints, hence distinct phases. A nonzero compactly supported smooth function cannot be harmonic: multiplying $\Delta f=0$ by $f$ and integrating gives $\int|\nabla f|^2=0$. Thus distinct potentials here also have distinct densities. This proves assertion 2.

A geometric image of $(s,0)$ solves $Q_u=s$ and $Q_v=0$. The original phase has no transverse critical point in any endpoint strip. If $\Phi^{-1}(u,v)=(u,\eta(u,v))$, then

$$
\partial_vQ_h(u,v)=Q_{0,v}(u,\eta(u,v))\,\partial_v\eta(u,v),
\qquad \partial_v\eta>0.
\tag{5.12}
$$

There is therefore no new transverse critical point in a moved strip. Everywhere else, and in neighborhoods of its boundary, the phase is unchanged. All source-line images coincide, and the potential agrees on a neighborhood of each one. This proves assertion 3, including equality of values and derivatives of every order. At a degenerate image this is an equality of local phase jets, not a claim of finite geometric magnification.

For fixed $u$, the increasing homeomorphism $v\mapsto\Phi_2(u,v)$ maps each entire sublevel set of $Q_0$ onto that of $Q_h$. It preserves the number of connected components, proving assertion 4.

Finally, consider a sufficiently nearby supported perturbation of the stated kind. Its phase remains strictly monotone on each strip, so it has unique inverse branches $r_j$ there. These branches determine the phase on the strips, and their displacements are compactly supported in $I\times J$ by the converse hypothesis. All other sublevels are unchanged. Proposition 3.1 makes equality of the order-$p$ wave data equivalent to (5.5). Its last $d$ displacements therefore belong to exactly the function space (5.4). The same implicit-function chart solves its first $p+1$ endpoints uniquely from the last $d$, and (5.9) recovers the original nearby phase from those endpoints. This proves assertion 5. $\square$

The free quantities are functions of two variables, not merely finitely many scalar parameters. For example, any finite collection of independent smooth test functions supported in $I\times J$ supplies a corresponding finite-dimensional family inside the same data fiber. The statement is local to a regular branch stratum. It does not classify branch births, critical-level mergers, arbitrary exterior changes, or a baseline with only one positive-density patch unrelated to the other branches.

The nontrivial compact deformations in Theorem 5.1 are not mass-sheet transformations, even allowing an added affine potential. Indeed, a mass-sheet transformation would give $\kappa_h=\lambda\kappa_0+(1-\lambda)$. Equality of the densities outside a compact set would force $\kappa_0=1$ throughout that exterior if $\lambda\ne1$, contradicting finite mass. Thus $\lambda=1$, and an affine potential difference with compact support is zero.

At the last deficient order $p=2m-2$, the endpoint fiber has one free function. Its missing moment necessarily changes to first order along every nonzero endpoint tangent: appending the row $((-1)^j e_j^{2m-1})_j$ to (5.6) produces the full invertible $2m\times2m$ signed Vandermonde matrix. A nonzero tangent annihilated by the first $2m-1$ rows cannot be annihilated by the last row. Section 8 relates this missing moment to measurements slightly off the line.

## 6. Positive finite-mass examples for every interval bound

The regular-band assumptions and the global bound are jointly realizable for every $m$. The following construction uses smooth, strictly positive Plummer densities. Their density support is not compact. The perturbations of both density and potential are compactly supported, and the total mass is finite.

**Proposition 6.1 (physical nonemptiness).** For every $m\ge1$ there is a smooth strictly positive finite-mass lens whose phase has transverse interval bound $m$ globally and has a regular band with exactly $m$ positive-length sublevel intervals satisfying (5.1)--(5.3).

**Proof for $m\ge2$.** Put $n=m-1$, choose fixed distinct centers $c_1\lt \cdots\lt c_n$ and fixed positive coefficients $\mu_1,\ldots,\mu_n$, and let $a>0$. Define

$$
\begin{aligned}
\psi_a(u,v)&=\sum_{j=1}^{n}\frac{\mu_j}{2}
       \log\bigl(a^2+u^2+(v-c_j)^2\bigr),\\
\kappa_a(u,v)&=\sum_{j=1}^{n}
       \frac{\mu_j a^2}{\bigl(a^2+u^2+(v-c_j)^2\bigr)^2}.
\end{aligned}
\tag{6.1}
$$

Differentiation gives $\Delta\psi_a=2\kappa_a$. Each density is smooth and strictly positive, and radial integration about its center gives mass $\pi\mu_j$. It has finite logarithmic moment. To verify the physical potential explicitly for one component, radial Poisson integration gives

$$
\psi'(R)=\frac2R\int_0^R\frac{\mu a^2\rho}{(a^2+\rho^2)^2}\,d\rho
=\frac{\mu R}{a^2+R^2},
\tag{6.2}
$$

which integrates to $\mu\log(a^2+R^2)/2$ plus a constant. Equivalently, the logarithmic convolution in (2.1) has the same derivative and differs only by that constant. Summing translated components verifies (2.1) for (6.1). The total mass is $\pi\sum_j\mu_j$, independent of $a$, and $Q_a=(u^2+v^2)/2-\psi_a$ is coercive.

For fixed $u$,

$$
\partial_vQ_a(u,v)
=v-\sum_{j=1}^{n}\frac{\mu_j(v-c_j)}{a^2+u^2+(v-c_j)^2}.
\tag{6.3}
$$

Multiplying by the positive product of the $n$ denominators yields a polynomial of degree $2n+1=2m-1$ with leading coefficient one. Hence there are at most $2m-1$ distinct transverse critical points. A coercive smooth one-dimensional function with $k$ distinct nonempty sublevel components has at least $2k-1$ distinct critical points: it has a minimum in each component and a maximum in each intervening gap. For (6.3) there cannot be a flat interval because its numerator is a nonzero polynomial. The finitely many critical points also ensure that each sublevel set is a finite union of intervals and possibly isolated points. Thus every transverse sublevel set has at most $m$ components, for all $u,t$.

At $u=0$, take $a$ smaller than one quarter of every separation of adjacent centers. The terms from other centers remain bounded as $a\to0$, and

$$
\partial_vQ_a(0,c_j-a)=\frac{\mu_j}{2a}+O(1)>0,
\qquad
\partial_vQ_a(0,c_j+a)=-\frac{\mu_j}{2a}+O(1)\lt 0.
\tag{6.4}
$$

In the far left tail the derivative is negative, and in the far right tail it is positive. These signs alternate along $2n+2$ ordered test positions and force $2n+1$ distinct real critical points. They exhaust the degree of the polynomial in (6.3), so all these roots are simple and there are no additional roots at $u=0$.

Choose one fixed point in each of the $n+1=m$ intervals separated by the centers, including one on each outside flank. The values of $Q_a$ at these test points remain bounded as $a\to0$, whereas

$$
Q_a(0,c_j)\longrightarrow+\infty
\tag{6.5}
$$

because its own contribution is $-\mu_j\log a$. Choose a finite level larger than all test-point values for all sufficiently small $a$, and then fix $a$ sufficiently small that every center lies strictly above the level. There are at least $m$ sublevel components, separated by the centers, and the global bound shows that there are exactly $m$. The inequalities are strict, so the level may be adjusted slightly to avoid the finite set of critical values. There are then $2m$ regular endpoints. The implicit-function theorem, coercivity uniform for $u$ near zero, and the global component bound give a small rectangle in $(u,t)$ with exactly these $2m$ smooth regular endpoints. Strict positivity of $\kappa_a$ on the compact endpoint strips gives a uniform positive margin. This proves the claim for $m\ge2$.

**Proof for $m=1$.** Take one weak Plummer lens,

$$
\psi(u,v)=\frac\mu2\log(a^2+u^2+v^2),
\qquad 0\lt \mu\lt a^2.
\tag{6.6}
$$

Its density is $\mu a^2/(a^2+u^2+v^2)^2>0$, with total mass $\pi\mu$. Moreover,

$$
\psi_{vv}=\frac{\mu(a^2+u^2-v^2)}{(a^2+u^2+v^2)^2}
\le\frac\mu{a^2},
\qquad
Q_{vv}\ge1-\frac\mu{a^2}>0.
\tag{6.7}
$$

Every transverse phase is strictly convex and coercive, so each nonempty sublevel set is one interval. Choose any level strictly above its minimum at one fixed $u$. Its two endpoints are regular, and a small parameter rectangle has the required two branches and positive density margin. $\square$

**Proof of Theorem 2.1, part 2.** Choose the baseline in Proposition 6.1 and apply Theorem 5.1 for the desired $p\le2m-2$. At least one free function is available. Choose a nonzero smooth test function with compact support in the regular parameter rectangle and multiply it by an arbitrarily small scalar. The resulting potential is distinct, physical, and arbitrarily close to the baseline. Its response jets, image data, mass, and exterior potential have the stated equalities. The increasing transverse map preserves every sublevel component count, so it remains in the global interval class. $\square$

The perturbed lenses generally lie in a nonparametric smooth neighborhood of the Plummer baseline, not in the finite-dimensional family of Plummer sums itself. Proposition 6.1 is a nonemptiness witness for the stated interval class; it is not a nonidentifiability theorem for the parameters of a fixed finite Plummer mixture.

## 7. An exact two-interval check

The endpoint algebra can be checked without an implicit construction when $m=2$. For $|d|\lt 1$, set

$$
\ell_1=2+d,\qquad \ell_2=2-d,\qquad
D=2\sqrt{\frac{16-d^2}{4-d^2}},\qquad
c_1=-\frac{\ell_2D}{4},\qquad c_2=\frac{\ell_1D}{4}.
\tag{7.1}
$$

Let $A_d$ be the union of the two intervals with centers $c_j$ and lengths $\ell_j$. Both lengths are positive. Their center separation is $D\ge4$, whereas the sum of their half-lengths is two, so the intervals are disjoint. Direct integration gives

$$
\mu_0(A_d)=4,\qquad
\mu_1(A_d)=0,\qquad
\mu_2(A_d)=\frac{52}{3},\qquad
\mu_3(A_d)=6dD.
\tag{7.2}
$$

For completeness, $\ell_1c_1+\ell_2c_2=0$, and

$$
\begin{aligned}
\mu_2(A_d)
&=\sum_j\left(\ell_jc_j^2+\frac{\ell_j^3}{12}\right)
 =\frac{(4-d^2)D^2}{4}+\frac43+d^2
 =\frac{52}{3},\\
\mu_3(A_d)
&=\sum_j\left(\ell_jc_j^3+\frac{c_j\ell_j^3}{4}\right)
 =\frac{(4-d^2)dD(D^2-4)}8
 =6dD.
\end{aligned}
\tag{7.3}
$$

At $d=0$, the ordered endpoints are $(-3,-1,1,3)$. Their derivatives with respect to $d$ are $(1/2,3/2,3/2,1/2)$, while $\mu_3'(0)=24$. Thus the first three moments remain exactly fixed along a nonconstant curve and the fourth varies. This verifies the count at $p=2$ and $m=2$, including the nonzero next-moment tangent. It is an endpoint calculation; the physical realization of smooth parameter-dependent endpoint changes is supplied by Theorem 5.1, rather than inferred from four numbers alone.

## 8. Moving away from the source line

### 8.1. A uniform finite-offset bound

**Proposition 8.1 (small-offset response bound).** Suppose a compact set $K$ contains the support of $\psi_1-\psi_0$ and the normal jets through order $p$ agree on the full source line. For real $h$, $s\in\mathbb R$, and $w>0$,

$$
|\Delta F(w,s,h)|
\le
\frac{w^{p+2}|h|^{p+1}}{\pi(p+1)!}
\int_K|v|^{p+1}\,du\,dv.
\tag{8.1}
$$

**Proof.** In (2.5), expand $e^{-iwhv}$ through degree $p$. Every coefficient of the polynomial part integrates to zero by (3.3) and the equality of jets. For real $z$, the integral form of the Taylor remainder gives

$$
\left|e^{-iz}-\sum_{k=0}^{p}\frac{(-iz)^k}{k!}\right|
\le\frac{|z|^{p+1}}{(p+1)!}.
\tag{8.2}
$$

The remaining phase difference has modulus at most two. Multiplication by the absolute value $w/(2\pi)$ of the prefactor in (2.5) proves (8.1). The common quadratic source phase has unit modulus. $\square$

The bound is uniform in tangential source position. It uses only the compact support and the equality of lower jets; no interval bound is needed.

### 8.2. The first visible order for a fixed sharpness pair

**Proposition 8.2 (nonzero leading offset term).** Let $\psi_0,\psi_1$ be distinct members of the physical fiber in Theorem 5.1 at $p=2m-2$, with the baseline from Proposition 6.1. In any prescribed nonempty open product $W\times S\subset(0,\infty)\times\mathbb R$, there is a point $(w_*,s_*)$ and a nonzero complex number $c$ such that

$$
\Delta F(w_*,s_*,h)
=c\,h^{2m-1}+O(h^{2m})
\quad\text{as }h\to0.
\tag{8.3}
$$

**Proof.** The moments of orders $0,\ldots,2m-2$ agree everywhere. If the next moment also agreed everywhere, Lemma 4.1 and continuity would give $\psi_1=\psi_0$, a contradiction. If the next normal jet vanished throughout $W\times S$, the already vanishing lower jets and Proposition 3.1 would imply equality of all moments through order $2m-1$, giving the same contradiction. Hence some point in that window has $\partial_r^{2m-1}\Delta F(w_*,s_*,0)\ne0$. The compact integral (2.5), including its common source phase, is analytic in $r$ at fixed $w_*,s_*$. Taylor expansion gives (8.3) with

$$
c=\frac{\partial_r^{2m-1}\Delta F(w_*,s_*,0)}{(2m-1)!}\ne0.
\tag{8.4}
$$

$\square$

**Corollary 8.3 (fixed-pair Gaussian testing cost).** Fix the pair and point in Proposition 8.2. Suppose an observation at offset $h$ is the two-dimensional real vector consisting of the real and imaginary parts of $F(w_*,s_*,h)$, with additive centered Gaussian noise of covariance $\sigma^2 I_2$, where $\sigma>0$. Take $N$ independent observations with the same mean, and compare the two fixed lens hypotheses with equal prior probabilities. For a fixed target average error $\alpha\in(0,1/2)$, the minimum number of observations satisfies

$$
N_{\min}(h)
=\left\lceil
\frac{4\sigma^2[\Phi_{\rm G}^{-1}(1-\alpha)]^2}
{|\Delta F(w_*,s_*,h)|^2}
\right\rceil
=\Theta\bigl(|h|^{-(4m-2)}\bigr)
\quad(h\to0,\ h\ne0),
\tag{8.5}
$$

where $\Phi_{\rm G}$ is the standard normal cumulative distribution function.

**Proof.** Let $\mu_0,\mu_1\in\mathbb R^2$ be the two mean vectors and let $\delta=\mu_1-\mu_0$. Their Euclidean separation is $|\delta|=|\Delta F|$. The likelihood-ratio decision projects the sample mean onto $\delta$ and places the threshold at the midpoint of the two projected means. After standardization, the two projected distributions have variance one and means $\pm\sqrt N|\delta|/(2\sigma)$. Thus the optimal equal-prior error is exactly

$$
\Phi_{\rm G}\!\left(-\frac{\sqrt N\,|\delta|}{2\sigma}\right).
\tag{8.6}
$$

Solving the inequality that this error be at most $\alpha$ gives the ceiling in (8.5). Proposition 8.2 implies $|\delta|\sim|c||h|^{2m-1}$, which proves the exponent. $\square$

The constants in (8.5) depend on the chosen lens pair, the selected frequency and tangential position, the noise variance, and the target error. This is a simple two-hypothesis mean-testing result. It is not a uniform reconstruction bound, a minimax statement over the whole lens class, or an assertion that independent complex-response measurements with this covariance are supplied by a gravitational-wave detector. Its purpose is to express the observational order of the missing transverse moment in a completely specified experiment.

## 9. Scope of the threshold

The conclusion depends on three distinct kinds of information. The calibrated complex response supplies Fourier data. The common exterior potential makes its difference a compact integral and permits the open-window analytic continuation used in Proposition 3.1. The interval bound makes a finite number of transverse moments sufficient. Removing one of these assumptions changes the inverse problem, and no replacement threshold is claimed here.

Multiplication of both responses by the same smooth, nowhere-zero source-dependent factor preserves equality of every finite jet: the resulting transformation is triangular with nonzero diagonal. Thus a common smooth phase convention is harmless for the equality statements. The difficulty is a candidate-dependent or otherwise unmatched phase, such as separately resetting each candidate's minimum arrival time to zero at every source position. In that case the derivatives of the two phase factors need not agree, and equality of the transformed jets no longer gives the moment equalities in (2.7). A known phase convention can be corrected explicitly. Intensity-only measurements do not provide the complex equality assumed in the theorem. Similarly, derivatives of a moving-source signal are not automatically derivatives of the fixed lens response unless the unlensed source signal and the source-position calibration have been separated.

Exact open-window injectivity is compatible with severe instability. Proposition 3.1 uses analytic continuation, and no quantitative stability of that continuation is established. The endpoint Jacobian also becomes poorly conditioned as endpoints approach each other; the local chart requires a fixed regular band separated from such collisions. The interval prior must be available as an actual restriction on both competing models. It is not certified merely by observing finitely many images or by fitting a small parametric mass model.

The lower-threshold families preserve all source-line images because their support avoids every transverse critical point. They demonstrate that image information alone does not repair the missing normal moment in this setting. Conversely, for a single transverse well, one additional normal derivative does repair the width-preserving shear ambiguity, and for transverse sublevel sets containing at most $m$ intervals the exact number of required derivative fields is $2m$. The continuous local fiber description and the positive finite-mass realizations state precisely how those two conclusions coexist.

## Appendix A. Abel existence for the physical examples

**Lemma A.1.** For a finite sum of the Plummer potentials in (6.1), or (6.6), and any smooth compact potential perturbation, the integral in (2.3) exists with Gaussian Abel damping $e^{-\varepsilon|x|^2}$ as $\varepsilon\downarrow0$, at every fixed $w>0$ and source $y$. Subtraction of two examples with compact potential difference gives (2.5).

**Proof.** Write $x=\rho\theta$, $|\theta|=1$, and $\beta=\sum_j\mu_j$ for the Plummer sum. Outside a fixed disk, direct expansion of (6.1) gives, uniformly in $\theta$,

$$
\psi=\beta\log\rho+O(\rho^{-1}),\qquad
\psi_\rho=\frac\beta\rho+O(\rho^{-2}),\qquad
\psi_{\rho\rho}=-\frac\beta{\rho^2}+O(\rho^{-3}).
\tag{A.1}
$$

A compact perturbation leaves these estimates unchanged. For $T(\rho,\theta)=\rho^2/2-\rho\,y\cdot\theta-\psi(\rho\theta)+|y|^2/2$, choose $R$ sufficiently large that $T_\rho\ge\rho/2$ for $\rho\ge R$. Put

$$
b(\rho,\theta)=\frac\rho{iwT_\rho(\rho,\theta)},
\qquad b_\infty=\frac1{iw}.
\tag{A.2}
$$

Equation (A.1) gives $b-b_\infty=O(\rho^{-1})$ and $b_\rho=O(\rho^{-2})$, uniformly in angle. With

$$
I_\varepsilon(\theta)=\int_R^\infty
\rho\,e^{iwT(\rho,\theta)}e^{-\varepsilon\rho^2}\,d\rho,
\tag{A.3}
$$

ordinary integration by parts for $\varepsilon>0$ yields

$$
\begin{aligned}
(1-2\varepsilon b_\infty)I_\varepsilon(\theta)
={}&-b(R,\theta)e^{iwT(R,\theta)}e^{-\varepsilon R^2}\\
&-\int_R^\infty b_\rho\,e^{iwT}e^{-\varepsilon\rho^2}\,d\rho\\
&+2\varepsilon\int_R^\infty
\rho(b-b_\infty)e^{iwT}e^{-\varepsilon\rho^2}\,d\rho.
\end{aligned}
\tag{A.4}
$$

The second term converges by absolute domination because $b_\rho=O(\rho^{-2})$. The last term is bounded uniformly in angle by $C\varepsilon\int_R^\infty e^{-\varepsilon\rho^2}\,d\rho=O(\sqrt\varepsilon)$ and tends to zero. The factor on the left tends to one and has modulus at least one. Thus the radial Abel limit exists with a uniform angular bound. Dominated convergence then permits angular integration. The integral inside the disk converges directly. Finally, the difference of two damped integrands is compactly supported, so dominated convergence gives its undamped ordinary integral, exactly (2.5). $\square$

## References

[1] R. Takahashi and T. Nakamura, “Wave effects in gravitational lensing of gravitational waves from chirping binaries,” *The Astrophysical Journal* **595** (2003), 1039–1051. DOI: [10.1086/377430](https://doi.org/10.1086/377430). Preprint: [arXiv:astro-ph/0305055](https://arxiv.org/abs/astro-ph/0305055).

[2] A. K. Meena, “Which gravitational lensing degeneracies are broken in wave-optics?” *Physical Review D* **110** (2024), 103024. DOI: [10.1103/PhysRevD.110.103024](https://doi.org/10.1103/PhysRevD.110.103024). Preprint: [arXiv:2409.00145](https://arxiv.org/abs/2409.00145).

[3] A. Chen, P. Cremonese, J. M. Ezquiaga, and D. Keitel, “Invariance transformations in wave-optics lensing: Implications for gravitational-wave astrophysics and cosmology,” *Physical Review D* **110** (2024), 123015. DOI: [10.1103/PhysRevD.110.123015](https://doi.org/10.1103/PhysRevD.110.123015). Preprint: [arXiv:2408.03856](https://arxiv.org/abs/2408.03856).

[4] L. Gosse and O. Runborg, “Existence, uniqueness, and a constructive solution algorithm for a class of finite Markov moment problems,” *SIAM Journal on Applied Mathematics* **68**, no. 6 (2008), 1618–1640. DOI: [10.1137/070692510](https://doi.org/10.1137/070692510). Author manuscript: [moments.pdf](https://www.csc.kth.se/~olofr/Publications/moments.pdf). Preprint: [arXiv:0809.3714](https://arxiv.org/abs/0809.3714).

[5] M. Asorey, J. F. Cariñena, G. Marmo, and A. Perelomov, “Isoperiodic classical systems and their quantum counterparts,” *Annals of Physics* **322** (2007), 1444–1465. DOI: [10.1016/j.aop.2006.07.003](https://doi.org/10.1016/j.aop.2006.07.003). Preprint: [arXiv:0707.4465](https://arxiv.org/abs/0707.4465).

[6] “Exact nonuniqueness of wave-optics gravitational lenses on finitely many source tracks,” companion manuscript, 28 November 2026. Its finite-track ambiguity, finite-jet, Cantor-fiber, open-region uniqueness, and bounded-window instability results are treated as prior work here.

[7] S. Savastano, G. Tambalo, H. Villarrubia-Rojo, and M. Zumalacárregui, “Weakly lensed gravitational waves: Probing cosmic structures with wave-optics features,” *Physical Review D* **108** (2023), 103532. DOI: [10.1103/PhysRevD.108.103532](https://doi.org/10.1103/PhysRevD.108.103532). Preprint: [arXiv:2306.05282](https://arxiv.org/abs/2306.05282).
