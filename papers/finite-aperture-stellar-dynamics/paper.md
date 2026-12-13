# Finite-aperture stellar dynamics: exact moment ambiguity and constructive mass recovery from full velocity laws

Research manuscript, 4 December 2026. Mathematical statements, observation models, and limits are specified below. This manuscript has not undergone external peer review, and no complete Lean verification is asserted.

## Abstract

We study which information about a spherical gravitating mass profile survives a finite projected aperture. The tracer density is known globally and the velocity distribution is completely isotropic. We retain physical counterexamples with strictly positive stellar and dark distribution functions: even exact continuous second and fourth projected moments can coincide for different masses, whereas the Plummer second-data fiber has a distinct fourth-moment rigidity property. We then prove that complete conditional line-of-sight velocity laws on any nonempty central aperture determine the entire finite mass profile, without a prescribed exterior potential or an assumed total-mass value. The proof combines the observed escape support with an unbounded Abel-tail uniqueness argument; the exact theorem applies beyond the Plummer tracer to positive known tracers with a stated power-decay bound.

For a global Plummer tracer, finite total mass fixes the leading cumulative low-energy distribution-function coefficient. Consequently the high-velocity wing amplitude encodes local enclosed mass, in addition to the escape endpoint encoding potential. A scalar fractional radial mass moment bound makes this calibration uniform without specifying an exterior function. For a normalized total mass, fixed positive stellar fraction, and radial budget of order p in (0,1], we construct estimators from genuinely random projected radii and individual velocities. On every fixed positive-radius annulus, including its aperture boundary, the attainable noiseless potential and mass errors have orders (log n/n)^((1+p)/(7+3p)) and (log n/n)^(p/(7+3p)). With zero-mean Gaussian velocity errors whose standard-deviation function is known, uniformly bounded and may depend on radius, the corresponding orders are (loglog n/log n)^(1+p) and (loglog n/log n)^p. The physical conditions provide the required local first-derivative bounds; no additional uniform high-order smoothness ball is imposed. These are constructive upper bounds, not minimax rates or survey-performance claims. They separate information lost by a moment observation map from information retained by complete stellar velocities while explicitly retaining the tracer, equilibrium, isotropy, tail-budget and noise-calibration assumptions.

## 0. Main conclusions, hypotheses and reading route

### 0.1 Model and three distinct observation objects

We set the gravitational constant and the Plummer tracer scale to one. Write u=r^2, x=R^2, M(r)=r^3m(r^2), and psi(u)=Psi(sqrt(u)), where Psi is the relative potential vanishing at infinity. Thus psi'=-m/2. The tracer number density is nu(u)=(1+u)^(-5/2), with projected normalization Sigma(x)=4/[3(1+x)^2]. In the quantitative two-component class the total mass is one and the stellar mass density is eta[3/(4pi)]nu, for a fixed 0< eta<1. Both components have nonnegative, completely isotropic distribution functions in a common stationary Vlasov--Poisson equilibrium. The retained counterexamples satisfy the stronger strict positivity conditions proved in Part I.

Three observation objects are distinguished throughout:

1. Exact projected second and fourth mean profiles on a finite aperture, or finitely many linear observations of the fourth profile.
2. The complete conditional line-of-sight velocity probability laws, as an exact identification problem.
3. Finite iid pairs of projected radius and actual individual velocity, with the explicit noise and radial-selection conditions used in the estimator theorems.

Equality or instability in the first object does not imply equality or the same statistical risk in the other two. In particular, the sampling distribution of empirical low-order moments can depend on higher moments. None of our deterministic moment counterexamples is silently promoted to a likelihood lower bound for all estimators based on empirical moments.

### 0.2 Exact information results

**Moment obstructions and fiberwise rigidity.** Part I proves Theorems A, B, F, S1, S3 and G with all original physical realization conditions. A full fourth profile is injective on the Plummer second-data fiber. On another fiber there are strictly positive two-component physical pairs with identical complete second and fourth profiles and independently prescribed small differences of finitely many interior masses. That latter construction supplies a finite exterior matching radius and requires a sufficiently small positive stellar fraction; it is not asserted for every preassigned radius and stellar fraction. At the Plummer baseline, finitely many bounded linear fourth-moment sensors still leave local finite mass vectors undetermined. Exact fourth-profile recovery also has the proved geometric and aperture-boundary stability obstructions in the specified deterministic norms.

**Global identification from a finite central aperture.** Theorem E6 proves that complete LOS laws for almost every x in (0,A) determine the entire regular finite mass profile when the global tracer is fixed. No exterior matching function, radial-mass-moment budget, or a priori total-mass value is needed for this exact statement. Corollary E6a permits any globally known positive tracer with nu(u)=O(u^-gamma), gamma>1, under the stated regularity and isotropic realization conditions. Escape occupation follows from the positive tracer at arbitrarily large radii. Known independent additive velocity error does not destroy this exact identification, because each latent conditional law is compactly supported. This includes error kernels whose characteristic functions have zeros away from the origin; it is an identification fact, not a uniform noise-stability estimate.

The geometry matters. A complete central aperture (0,A) is used for global identification. Observations only on a positive-radius annulus do not identify the detailed mass distribution beneath its inner radius. Analytic continuation in the proof does not supply stable reconstruction of the unobserved exterior.

**Local mass in the escape-wing coefficient.** Theorems E4--E5 show that, for any finite total mass M_infinity,

    p_x(w) ~ [M_infinity^-5/(Sigma(x)sqrt(m(x)))]
                    [psi(x)-w^2/2]^5

as |w| approaches sqrt(2psi(x)). The calibrated amplitude provides local mass without differentiating an estimated radial potential. The factor M_infinity^-5 must be retained when the total mass is unknown. Complete-law global identification and the quantitatively normalized estimator have different assumptions.

With an exactly known low-energy DF, Theorem I4 additionally gives an exact single-radius high-velocity-wing inversion for a local segment of the potential. This sharper local tomography statement is not carried over unchanged when only an asymptotic low-energy calibration is available.

### 0.3 Uniform quantitative recovery without an exterior function

Fix 0< a< A, 0< eta<1, 0< p<=1 and 0< K< infinity. Impose the scalar prior

    integral_0^infinity r^p dM(r)<=K.

The model class still consists of unknown inner and outer functions, with no prescribed matching radius or exterior potential. The sharp calibration results C1--C3 show that its cumulative DF and projected escape wing have uniform relative remainders of orders E^p and Delta^p. The fixed tracer and nonnegative isotropic components supply

    eta(1+u)^(-3/2)<=m(u)<=u^(-3/2),
    -3m(u)/(2u)<=m'(u)<=0,

and the corresponding potential bounds. Thus the local constants on a fixed positive-radius annulus depend only on explicitly declared class parameters, rather than on an unrecorded high-derivative budget for a particular potential.

The actual sampling experiment keeps the projected radius X_i and individual velocity Z_i of each star. The aperture-selected Plummer design has density (1+A)/[A(1+x)^2] on [0,A]. The theorems also allow a design with an explicitly stated positive lower bound on the required intervals. The Gaussian experiment observes Y_i=Z_i+sigma(X_i)G_i, with known 0<=sigma(x)<=sbar and independent standard normal errors. Radius measurement errors and velocity-dependent selection are not included.

At fixed confidence, the proved attainable uniform rates are:

| Assumptions and data | Potential psi | Mass coefficient m, and enclosed mass on a fixed positive-radius annulus |
|---|---|---|
| Scalar p-th radial mass moment bound; exact individual velocities | (log n/n)^((1+p)/(7+3p)) | (log n/n)^(p/(7+3p)) |
| Same physical class; known bounded Gaussian velocity scales | (loglog n/log n)^(1+p) | (loglog n/log n)^p |
| p=1 specialization; exact individual velocities | (log n/n)^(1/5) | (log n/n)^(1/10) |
| p=1 specialization; known bounded Gaussian velocity scales | (loglog n/log n)^2 | loglog n/log n |

The potential and mass estimators are fully defined on every sample, including insufficient bin counts and negative corrected-moment estimates. The probability guarantees account for the actual random bin counts. The Gaussian proof supplies the sufficient sample inequality

    n>=C k^16 [(v_+^2+4k sbar^2)/v_-^2]^(4k)
                         log(2k/delta),

and explicit uniform log-error bounds before taking asymptotic orders. The powers of log n follow by choosing k proportional to log n/loglog n. The noiseless proof gives its corresponding bandwidth and count inequality. All bounds include x=A; none asserts uniformity as a tends to zero, p tends to zero, eta tends to zero, or K tends to infinity.

The scalar prior has content. Finite total mass does not imply a finite first radial mass moment or even any finite positive radial moment. Allowing p<1 accommodates slower tails than a first-moment condition, including the integrability behavior of an r^-4 mass density tail; this is not a claim that every such density can be paired with the fixed tracer and positive isotropic DFs. An explicit two-component scaled-potential family in the exterior-free chapter proves that the enlarged class contains physical models outside every exact original Plummer matching class.

### 0.4 What is added relative to established methods

The support of occupied escape velocities identifying a potential, projection of isotropic line profiles, high-order-moment endpoint estimation, Hermite noise correction and median-of-means concentration are established ingredients. The contributions here are their specific physical calibration, finite-aperture consequences and uniform quantifiers, together with the retained positive-model counterexamples. The following comparisons delimit these claims; complete source access and uncertainties are recorded in the separate literature record.

| Closest established work | Content relevant to this paper | Scope of the present result relative to that content |
|---|---|---|
| Dejonghe (1987), MNRAS 224, 13--39, DOI 10.1093/mnras/224.1.13, Appendix C | General isotropic LOS projection and the Plummer model's fifth-power velocity-edge density, including its amplitude | The Plummer exponent and its special-case coefficient are not new. We derive a calibrated coefficient for arbitrary regular finite-mass potentials with the same tracer, then obtain uniform physical-class recovery. |
| Gerhard (1993), MNRAS 265, 213--230, DOI 10.1093/mnras/265.1.213, introduction and section 5.1 | Escape support as potential information; localization of near-escape wings near the projected tangent point | We use these physical mechanisms. The additional exact result continues the mass outside a finite central aperture through its Abel tail; the quantitative result estimates mass from a calibrated amplitude. |
| Dejonghe and Merritt (1992), DOI 10.1086/171368; limited original-text access | Later original studies attribute fixed-potential DF uniqueness, with complete LOSVD over all radii, to this work | Our exact theorem uses an unknown potential and a finite central aperture under isotropy and a known tracer. The complete 1992 text was not obtained; this comparison does not exclude a narrower result within it. |
| Wilkinson et al. (2002), MNRAS 330, 778--791, DOI 10.1046/j.1365-8711.2002.05154.x | Fixed Plummer tracer, variable-potential/anisotropy models, individual LOS likelihoods with Gaussian error and binary effects | We do not introduce individual-velocity likelihoods or noise treatment. The guarantee here is over the stated infinite-dimensional isotropic physical class; it does not cover their anisotropy and binary scope. |
| Wang et al. (2005), ApJ 626, 145--158, DOI 10.1086/429792 | Nonparametric mass estimation from projected positions and radial velocities, using Jeans shape restrictions and smoothing | Nonparametric stellar mass inference is established. The present guarantee uses a calibrated edge to recover mass with an explicit uniform finite-aperture boundary theorem and a scalar tail budget; it is not an empirical performance improvement over their estimator. |
| Girard, Guillou and Stupfler (2012, 2014), DOI 10.1016/j.spl.2012.07.005 and 10.1051/ps/2013050 | High-moment and conditional-frontier estimation, including uniform results | The general estimation ideas are prior art. Our beta-normalized amplitude target and physical class conditions connect them to mass rather than only to a frontier. |
| Goldenshluger and Tsybakov (2004), DOI 10.1016/j.spl.2004.01.013; Meister (2006), DOI 10.1080/02331880600723101 | Endpoint/support recovery with additive noise and moment-based support estimation | No claim is made to invent Gaussian deconvolution or to beat their minimax results. Exact comparison of rates requires matching model classes and losses; some original full-text details remain outside our verified access scope. |
| Kalda and Green (2026), ApJL 1002, L47, DOI 10.3847/2041-8213/ae626c; GravSphere2 (2026), A&A 705, A212, DOI 10.1051/0004-6361/202557195 | Higher-moment dynamical inference and individual-star likelihoods in specified assumptions/model families | The physical moments in Part I and the full-law experiments here are kept separate. Our counterexamples do not invalidate a restricted model family's simulation claims or its additional escape constraints. |

The bounded-access comparison with Dejonghe and Merritt is supported by the discussion in [Gerhard et al. (1998), section 4, pp. 200--201](https://www.mpe.mpg.de/~saglia/journals_pdf/gerhard1998.pdf) and [Morganti and Gerhard (2012), section 3](https://academic.oup.com/mnras/article/422/2/1571/1038710). These later original studies clarify the cited all-radius, known-potential result; they do not replace a full audit of the 1992 article.

The field consequence is a precise recoverability distinction: exact low-order projected means can hide physical mass differences, while complete velocities admit uniform local mass estimation under the enlarged, explicitly constrained class. Exact exterior functions are not required for either the global identification theorem or the scalar-budget quantitative guarantee. This does not establish a matched resolution limit, remove isotropy, or show that available stellar samples populate the required high-velocity tails sufficiently for these conservative estimators.

### 0.5 Reading route and retained scope

Part I contains the complete retained moment results, including their physical constructions and proofs. Its section and reference numbering is preserved. Statements there about unresolved full-velocity questions refer to the scope of that retained part; the subsequent parts give the new answers under their stated hypotheses.

The subsequent chapters provide: exact velocity identification and wing inversion (I); physical uniformity, quantile recovery and a basic likelihood lower bound (ST); a Laplace-based recovery route and general tail-calibration transfer (N); known-Gaussian Hermite recovery (H); exterior-free qualitative calibration and global identification (E); sharp scalar-budget calibration and its statistical consequences (C); and the general quantile-remainder theorem (Q). Their equation labels are distinct. The notation is local where necessary: signed velocity and its squared kinetic energy are explicitly distinguished, and tau in Q denotes a remainder exponent rather than a projected radius.

The E chapter also retains a direct proof based on the primitive of the cumulative DF. The sharper C chapter uses the derivative of the augmented tracer density, which is controlled directly by the mass equation; it does not differentiate an asymptotic for the DF.

## Main limitations

Complete velocity isotropy is stronger than zero second-order anisotropy. The global tracer and its normalization are known inputs. Quantitative mass calibration fixes total mass one and a scalar radial-tail budget. The iid observation and measurement-error assumptions are explicit, and the center is excluded from uniform estimation. No matched minimax lower rate, density-derivative recovery, unknown-error calibration theorem, practical survey guarantee, or dynamical stability theorem is asserted. The basic Hellinger lower bound in ST is deliberately distinguished from the much slower constructive upper rates. No globally exhaustive priority claim is inferred from an incomplete literature search.

---

## Part I. Retained physical moment results

The complete mathematical body of the retained manuscript follows. Its local section and reference numbering is unchanged; the new chapters address the full-velocity and exterior-calibration questions beyond this part.

### 1. Observation model and scope

Set the gravitational constant, the baseline total mass, and the Plummer length scale equal to one. Write

\[
u=r^2,\qquad t=1+u,\qquad C=\frac{3}{4\pi}.
\]

The fixed number-density profile of the observable tracer is

\[
\nu(u)=(1+u)^{-5/2}.
\]

The baseline potential, enclosed mass, and total gravitating density are

\[
\psi_0(u)=(1+u)^{-1/2},\quad
m_0(u)=(1+u)^{-3/2},\quad
M_0(r)=r^3m_0(r^2),\quad
D_0(u)=C\nu(u).
\]

Relative potential is positive and vanishes at infinity; physical gravitational potential is \(\Phi=-\Psi\). We use \(\psi(u)=\Psi(\sqrt u)\). For a regular spherical model, write

\[
M(r)=r^3m(r^2),\qquad
\psi(u)=\frac12\int_u^\infty m(s)\,ds,\qquad
D_{\rm tot}(u)=\frac{3m(u)+2u m'(u)}{4\pi}.                 \tag{1}
\]

Thus \(\psi'=-m/2\), \(M'(r)=4\pi r^2D_{\rm tot}(r^2)\), and
\(\Delta\Psi=-4\pi D_{\rm tot}\). These expressions extend regularly through \(r=0\).

Fix a stellar mass fraction \(0<\eta<1\). In the positive-model construction, the stellar mass density is held fixed:

\[
D_\star(u)=\eta C\nu(u).
\]

The remaining density is dark matter. Fixing the light profile does not fix the total gravitating density; this distinction is essential.

**Complete isotropy** means that each distribution function is a function of relative binding energy alone,

\[
\mathcal E=\Psi(r)-|v|^2/2,\qquad f_j=f_j(\mathcal E).
\]

It is stronger than merely requiring the second-order anisotropy parameter to vanish. The latter alone does not close the fourth-order Jeans equation.

Let \(q_2(u)=\nu(u)\langle v_r^2\rangle\) and
\(q_4(u)=\nu(u)\langle v_r^4\rangle\) be tracer pressures. For complete isotropy,

\[
q_2'=-\frac12\nu m,\qquad
q_4'=-\frac32q_2m=\frac{3q_2q_2'}{\nu}.                  \tag{2}
\]

Both pressures vanish at infinity. Their Plummer values are

\[
q_{2,0}(u)=\frac1{6}(1+u)^{-3},\qquad
q_{4,0}(u)=\frac1{14}(1+u)^{-7/2}.                      \tag{3}
\]

Define the squared-radius Abel operator

\[
(\mathcal B q)(x)=\int_x^\infty \frac{q(u)}{\sqrt{u-x}}\,du,\qquad x=R^2.       \tag{4}
\]

It is the physical line-of-sight projection, because
\(2r\,dr=du\). At each spatial point, complete isotropy makes the local moments of every unit velocity component equal. Consequently the LOS, sky-radial proper-motion, and sky-tangential proper-motion second pressures all equal \(\mathcal Bq_2(R^2)\). The same observation applies to a single direction's fourth pressure. These are not three independent functions in this restricted isotropic class.

For reference,

\[
\Sigma_\nu(R)=\frac43(1+R^2)^{-2},\quad
\Pi_{2,0}(R)=\frac{\pi}{16}(1+R^2)^{-5/2},\quad
\Pi_{4,0}(R)=\frac8{105}(1+R^2)^{-3}.                   \tag{5}
\]

Thus the stellar mass surface density is
\(\Sigma_\star=\eta\pi^{-1}(1+R^2)^{-2}\), while the normalized projected moments are

\[
\langle v_{\rm los}^2\mid R\rangle=\frac{3\pi}{64}(1+R^2)^{-1/2},\qquad
\langle v_{\rm los}^4\mid R\rangle=\frac2{35}(1+R^2)^{-1}.                  \tag{6}
\]

Because the surface density is fixed, equality of normalized moments is equivalent to equality of projected pressures.

### 2. Retained foundational statements

#### Theorem A — physical second-moment ambiguity

Fix \(0< R_0< R_2<\infty\), \(0<\eta<1\), and any finite list
\(0< r_1<\cdots< r_k< R_0\). There is an open neighborhood \(U\) of zero in
\(\mathbb R^k\) and a family indexed by \(d=(d_1,\ldots,d_k)\in U\) of regular, spherical, completely isotropic two-component stationary Vlasov–Poisson models such that:

1. The stellar density is \(D_\star=\eta C\nu\) at every radius.
2. Both components have strictly positive distribution functions for every accessible bound energy \(0<\mathcal E\le\Psi_d(0)\), and zero distribution for unbound energies.
3. All three projected tracer second-moment profiles equal their Plummer baseline throughout \(0\le R< R_0\).
4. For every \(r\ge R_2\), the enclosed mass, potential, densities, and both components' entire phase-space distributions agree with the baseline.
5. The prescribed interior masses satisfy
   \[
   M_d(r_i)=M_0(r_i)+d_i,\qquad i=1,\ldots,k.
   \]

The total, stellar, and dark masses remain exactly \(1,\eta,1-\eta\). No uniform size of \(U\) over varying \(k\), radii, or aperture is asserted. The theorem does not allow arbitrary large changes, changing a central point mass, or choosing an arbitrary full mass curve.

#### Theorem B — rigidity of the Plummer second-and-fourth data fiber

Fix \(A>0\) and \(B>A\). Let \(m\in C^1([0,\infty))\) equal \(m_0\) for \(u\ge B\). Set

\[
q_2(u)=\frac12\int_u^\infty \nu(s)m(s)\,ds,\qquad
q_4(u)=\frac32\int_u^\infty q_2(s)m(s)\,ds.              \tag{7}
\]

If

\[
\mathcal Bq_2(x)=\mathcal Bq_{2,0}(x),\qquad
\mathcal Bq_4(x)=\mathcal Bq_{4,0}(x)
\quad\text{for every }0\le x< A,                         \tag{8}
\]

then \(m=m_0\) on all of \([0,\infty)\). In particular, any physical model in this class has the baseline mass, potential, and total density.

Here \(R_0=\sqrt A\) is the observed aperture and \(\sqrt B\) is an exterior matching radius. Only one velocity direction's fourth profile is required under complete isotropy. The theorem is nonperturbative: there is no smallness assumption on \(m-m_0\).

Theorem B establishes uniqueness of the preimage of the specified Plummer data. Theorem S1 below strengthens it to injectivity on the whole Plummer second-data fiber. Theorem S3 shows that joint injectivity nevertheless fails on the full model class; Theorems F and G separately address finite observations and unstable recovery.

### 3. Abel facts, including the analytic exterior-tail extension

For \(h\in C_c^1([0,\infty))\), the change of variable \(u=x+v\) shows that

\[
(\mathcal Bh)'(x)=\int_0^\infty h'(x+v)v^{-1/2}\,dv.
\]

Compact support and the integrable square-root singularity justify differentiation. Fubini and the beta integral give

\[
\mathcal B(\mathcal Bh)(u)
=\pi\int_u^\infty h(y)\,dy,                             \tag{9}
\]

since
\(\int_u^y[(x-u)(y-x)]^{-1/2}dx=\pi\).
Therefore, if \(F=\mathcal Bh\),

\[
h(u)=-\frac1\pi\int_u^\infty \frac{F'(y)}{\sqrt{y-u}}\,dy.                 \tag{10}
\]

Conversely, for \(f\in C_c^1((0,\infty))\), defining
\(h=-\pi^{-1}\mathcal Bf'\) gives \(\mathcal Bh=f\) by (9). These classical identities are the only inversion facts needed.

Suppose in addition that \(F\) is supported in \([A,B]\), with \(0< A< B\). For \(u< A\), integration by parts in (10) gives

\[
\widetilde h(u)=-\frac1{2\pi}\int_A^B F(y)(y-u)^{-3/2}\,dy.              \tag{11}
\]

The endpoints vanish by continuity and the support condition. This formula agrees with \(h\) for physical \(0\le u< A\), but also defines a real analytic function on the entire interval \((-\infty,A)\). On a compact subinterval, the integration kernel has a strictly positive gap from its singularities; its Taylor series and all required derivatives converge uniformly under the integral. Moreover,

\[
|\widetilde h(-L)|
\le \frac{\|F\|_{L^1}}{2\pi(L+A)^{3/2}}
\quad(L>0).                                           \tag{12}
\]

This analytic continuation is an auxiliary mathematical consequence of the exterior support. No physical system at negative squared radius is assumed.

We will also need a uniqueness consequence. If (11) vanishes on a nonempty open interval of \((-\infty,A)\), analyticity makes it vanish throughout that interval. For \(L>B\), expand

\[
(y+L)^{-3/2}=L^{-3/2}
\sum_{n=0}^{\infty}(-1)^n\frac{(3/2)_n}{n!}\frac{y^n}{L^n}.
\]

Uniform convergence on \([A,B]\) gives
\(\int_A^B y^nF(y)\,dy=0\) for every \(n\).
Approximate the continuous function \(F\) uniformly by polynomials. Its orthogonality to every polynomial then implies \(\int_A^B F^2=0\), so \(F=0\). Formula (10) yields \(h=0\) globally.

### 4. Constructing physical models with identical second moments

#### 4.1 Pressure, mass, and density perturbations

Choose a collar
\(R_0< a< b< R_2\), and let \(f\in C_c^\infty((a^2,b^2))\). Define

\[
H(u)=-\frac1\pi\int_0^\infty f'(u+v)v^{-1/2}\,dv,\quad
\mu(u)=-\frac{2H'(u)}{\nu(u)},\quad
\zeta(u)=\frac{3\mu(u)+2u\mu'(u)}{4\pi},\quad
J(u)=\frac12\int_u^\infty\mu(s)\,ds.                    \tag{13}
\]

For every \(j\ge0\),

\[
H^{(j)}(u)=-\frac1\pi\int_0^\infty f^{(j+1)}(u+v)v^{-1/2}\,dv,\qquad
\|H^{(j)}\|_{\infty,[0,\infty)}
\le \frac{2b}{\pi}\|f^{(j+1)}\|_\infty.                \tag{14}
\]

These functions vanish, with the derivatives needed here, for \(u\ge b^2\). They extend smoothly through \(u=0\), so composition with \(|x|^2\) is regular at the spatial origin.

For a real parameter \(\epsilon\), set

\[
q_{2,\epsilon}=q_{2,0}+\epsilon H,\quad
m_\epsilon=m_0+\epsilon\mu,\quad
\psi_\epsilon=\psi_0+\epsilon J,
\]

\[
D_{{\rm tot},\epsilon}=C\nu+\epsilon\zeta,\qquad
D_{{\rm DM},\epsilon}=(1-\eta)C\nu+\epsilon\zeta.         \tag{15}
\]

Equations (1) and the second-order equation in (2) hold identically. In particular,
\(M_\epsilon=r^3m_\epsilon(r^2)\), and the perturbation of mass is \(O(r^3)\) at the center.

By (9),

\[
\mathcal BH=f.                                         \tag{16}
\]

Thus the entire observed second-moment profile is unchanged inside the aperture.

For \(u< a^2\), integration by parts gives the useful signed formulas

\[
H(u)=-\frac1{2\pi}\int_{a^2}^{b^2}f(y)(y-u)^{-3/2}\,dy,
\]

\[
\delta M(r)=r^3\mu(r^2)
=\frac{3r^3}{2\pi\nu(r^2)}
 \int_{a^2}^{b^2}f(y)(y-r^2)^{-5/2}\,dy.               \tag{17}
\]

The mass response has a **positive** sign. A nonzero nonnegative exterior bump makes every positive interior mass increase for positive \(\epsilon\). Although the interior pressure decreases, its radial slope becomes more negative. Both effects are consistent with Jeans balance.

#### 4.2 A uniform sufficient positivity certificate

Put \(K=[0,b^2]\). For any density \(D(u)\), when \(m_\epsilon>0\), let
\(Q(\Psi)=D(U_\epsilon(\Psi))\), where \(U_\epsilon\) is the inverse of
\(\psi_\epsilon\). Then

\[
Q''(\Psi)=\frac{4\,[m_\epsilon D''-m_\epsilon'D']}{m_\epsilon^3}.          \tag{18}
\]

This calculation uses \(u\), not division by a radial derivative that vanishes at \(r=0\).

For the baseline tracer,

\[
m_0\nu''-m_0'\nu'=5(1+u)^{-6}.                        \tag{19}
\]

Define

\[
A_\star=\mu\nu''-\mu'\nu',
\]

\[
A_D=m_0\zeta''-m_0'\zeta'+(1-\eta)C A_\star,\qquad
B_D=\mu\zeta''-\mu'\zeta'.                             \tag{20}
\]

All norms in this subsection are suprema over \(K\). Set

\[
m_*=(1+b^2)^{-3/2},\quad
d_*=(1-\eta)C(1+b^2)^{-5/2},\quad
s_*=5(1+b^2)^{-6},\quad t_*=(1-\eta)Cs_*.
\]

One valid positive radius is

\[
\epsilon_0=\min\left\{
1,\frac{m_*}{2(1+\|\mu\|)},\frac{d_*}{2(1+\|\zeta\|)},
\frac{s_*}{2(1+\|A_\star\|)},
\frac{t_*}{2(1+\|A_D\|+\|B_D\|)}
\right\}.                                            \tag{21}
\]

For \(|\epsilon|<\epsilon_0\), the mass coefficient and dark density remain strictly positive. The tracer numerator in (18) is bounded below by \(s_*/2\). The dark numerator is exactly

\[
(1-\eta)C\,5(1+u)^{-6}+\epsilon A_D+\epsilon^2B_D,      \tag{22}
\]

and is bounded below by \(t_*/2\). Outside \(K\), all quantities equal the positive baseline. This is a sufficient criterion, not a characterization of every nonnegative distribution function.

#### 4.3 Eddington inversion and both endpoints

Let \(Q_{\star,\epsilon}\) and \(Q_{{\rm DM},\epsilon}\) be the two mass densities expressed as functions of \(\Psi\). The strict negativity of \(\psi_\epsilon'\) on \(K\) makes this change of variable regular through its central endpoint. In particular their second derivatives remain bounded at
\(\Psi_{\max,\epsilon}=\psi_\epsilon(0)\).

For \(0\le\Psi\le\Psi_b=(1+b^2)^{-1/2}\), the exterior is unchanged and

\[
Q_{\star,\epsilon}(\Psi)=\eta C\Psi^5,\qquad
Q_{{\rm DM},\epsilon}(\Psi)=(1-\eta)C\Psi^5.             \tag{23}
\]

Thus \(Q_j(0)=Q_j'(0)=0\). Define

\[
f_{j,\epsilon}(\mathcal E)=
\frac1{\sqrt8\,\pi^2}
\int_0^{\mathcal E}
\frac{Q_{j,\epsilon}''(s)}{\sqrt{\mathcal E-s}}\,ds,
\quad 0<\mathcal E\le\Psi_{\max,\epsilon}.              \tag{24}
\]

Set the distribution to zero for \(\mathcal E\le0\). Energies above the central maximum are inaccessible and may be assigned any regular continuation consistent with the endpoint value.

By (18)–(22), the integrand is strictly positive. The distribution is therefore strictly positive at every accessible bound energy. At the central energy endpoint, its integral is finite because \(Q_j''\) is bounded. At the escape endpoint, (23) gives exactly

\[
f_{j,\epsilon}(\mathcal E)=
c_j\frac{32\sqrt2}{7\pi^2}\mathcal E^{7/2},
\quad 0<\mathcal E\le\Psi_b,                            \tag{25}
\]

where \(c_\star=\eta C\) and \(c_{\rm DM}=(1-\eta)C\).
The argument does not rely on a positive lower bound for the baseline distribution as \(\mathcal E\downarrow0\).

For completeness, density recovery follows directly from Fubini:

\[
4\pi\sqrt2\int_0^\Psi f_j(\mathcal E)\sqrt{\Psi-\mathcal E}\,d\mathcal E
=\int_0^\Psi(\Psi-s)Q_j''(s)\,ds=Q_j(\Psi).             \tag{26}
\]

The inner beta integral equals \(\pi(\Psi-s)/2\), and the two zero boundary values in (23) give the last equality.

The radial pressure generated by \(f_j\) is

\[
P_j(\Psi)=\frac{8\pi\sqrt2}{3}
\int_0^\Psi f_j(\mathcal E)(\Psi-\mathcal E)^{3/2}\,d\mathcal E,
\quad \frac{dP_j}{d\Psi}=Q_j,\quad P_j(0)=0.            \tag{27}
\]

The constructed stellar pressure \(\eta Cq_{2,\epsilon}\) satisfies this same first-order equation and boundary condition, so it is the genuine pressure of the distribution function, not just a formal pressure assignment.

Since \(f_j\) depends only on the conserved relative energy, it satisfies the stationary collisionless equation. Equation (26) recovers densities whose sum obeys Poisson's equation by (1). This proves self-consistency of both components.

For \(r\ge b\), all accessible bound energies obey \(\mathcal E\le\Psi_b\). Equation (25) proves equality of the entire exterior phase-space distributions, not only their densities. The stellar mass is fixed, and the exterior enclosed mass tends to one, so the dark mass is also exactly fixed.

#### 4.4 Independent control of finitely many interior masses

Put \(u_i=r_i^2< a^2\). The functions

\[
K_i(y)=(y-u_i)^{-5/2},\qquad a^2< y< b^2
\]

are linearly independent. Indeed, a linear relation extends by real analyticity to \(y>\max u_i\). Expanding at infinity yields
\(\sum_i c_i u_i^n=0\) for \(n=0,\ldots,k-1\). The Vandermonde matrix at the distinct \(u_i\) is nonsingular.

Here is an explicit finite-dimensional construction. Choose a nonnegative smooth weight \(w\), compactly supported inside \((a^2,b^2)\), and positive on an open interval. Let

\[
\Gamma_{ij}=\int w(y)K_i(y)K_j(y)\,dy,\qquad
f_j(y)=w(y)K_j(y).
\]

Linear independence implies that \(\Gamma\) is positive definite. With
\(f_\theta=\sum_j\theta_j f_j\), the mass vector is

\[
\delta M(r_i)=
\frac{3r_i^3}{2\pi\nu(u_i)}
\sum_j\Gamma_{ij}\theta_j.                             \tag{28}
\]

Thus the matrix in (28) is invertible. Given a sufficiently small target vector \(d\), choose its exact inverse image \(\theta\). All quantities in the positivity certificate depend continuously on this finite vector, and the baseline inequalities have strict margins on \(K\). A sufficiently small open parameter ball therefore realizes both positive distribution functions. This proves Theorem A.

It follows, in particular, that no function of the specified second-moment data can return the exact mass vector on this entire physical model class. The claim is an exact identifiability obstruction, not a lower bound of an observationally significant size.

### 5. Fourth-moment rigidity

We now prove Theorem B.

#### 5.1 Compact differences and their continuations

Because \(m=m_0\) on \(u\ge B\), (7) gives equality of both pressures in the exterior. Let

\[
H=q_2-q_{2,0},\qquad K=q_4-q_{4,0}.
\]

They are \(C^1\) functions of compact support in the half-line \([0,\infty)\); support may include the center. Let
\(F=\mathcal BH\) and \(G=\mathcal BK\). They are \(C^1\), vanish beyond \(B\), and vanish on \([0,A)\) by the data hypothesis. Hence they are supported in \([A,B]\).

Section 3 supplies analytic extensions \(\widetilde H,\widetilde K\) to all real \(u< A\), both tending to zero as \(u\to-\infty\). Define

\[
h(t)=\widetilde H(t-1),\qquad
k(t)=\widetilde K(t-1),\qquad t<1+A.
\]

Both are real analytic on this entire connected interval, including \(t=0\).

#### 5.2 A real sign obstruction after squaring

On the physical interval \(1< t<1+A\), subtract the baseline fourth-moment equation from (2):

\[
k'(t)=\frac12t^{-3/2}
 \left[t h'(t)-3h(t)+6t^4h(t)h'(t)\right].             \tag{29}
\]

Set

\[
W(t)=t h'(t)-3h(t)+6t^4h(t)h'(t).
\]

Squaring (29) gives

\[
W(t)^2=4t^3 k'(t)^2.                                  \tag{30}
\]

Both sides of (30) are real analytic on the full interval \(t<1+A\).
The identity theorem extends (30) there from the physical open interval.
For \(t<0\), its left side is nonnegative and its right side is nonpositive. They can be equal only if

\[
k'(t)=W(t)=0.
\]

Analyticity then gives \(k'=0\) everywhere on \(t<1+A\).
No fractional power is evaluated at a negative argument: only the squared, polynomial-coefficient identity (30) is continued.

Equivalently, one could compare the even vanishing order of \(W^2\) with the odd order of \(t^3(k')^2\). The sign argument is shorter and retains the same assumptions.

#### 5.3 Removing the integration constant

On the physical interval, \(k'=0\) and (2) imply

\[
(q_{2,0}+H)^2-q_{2,0}^2=c
\]

for a constant \(c\). With \(q_{2,0}=1/(6t^3)\), this becomes

\[
\frac{h(t)}3+t^3h(t)^2=ct^3.                         \tag{31}
\]

This identity has only analytic functions and integer powers of \(t\), so it extends to all \(t<1+A\). For \(t<0\), divide by \(t^3\) and let \(t\to-\infty\). The decay of \(h\) yields \(c=0\). Hence

\[
h(t)\left(\frac13+t^3h(t)\right)=0.                   \tag{32}
\]

The second factor is nonzero near zero, where its value is \(1/3\). Consequently \(h=0\) there and, by analyticity, on the entire interval.

#### 5.4 Recovering the global profile

The tail uniqueness consequence following (12) now implies \(F=0\), and Abel inversion gives \(H=0\) on all physical \(u\ge0\). Equation (2), with \(\nu>0\), gives \(m=m_0\). The potential normalization and the exterior boundary conditions then give equality of the potential, density, and fourth pressure. Theorem B follows.

Theorem A and Theorem B apply to the same fixed-tracer physical subclass. Thus second data alone admit a locally full-dimensional set of any prescribed finite mass vector, while the specified additional continuous fourth profile makes the Plummer data fiber a singleton. The distinction is produced by a nonlinear moment constraint, not by counting measurement directions.

### 6. An explicit strict-positive witness and reproducible checks

#### 6.1 Rationally bounded witness

For a concrete nonzero witness, take \(R_0=1\), choose support radii \(2,3\), let \(\eta=1/2\), and define

\[
f(y)=
\begin{cases}
[4(y-4)(9-y)/25]^8,&4< y<9,\\
0,&\text{otherwise}.
\end{cases}                                         \tag{33}
\]

This function is \(C^7\), which is sufficient for (13)–(24); infinite differentiability was convenient rather than necessary. Its nonnegativity and (17) imply \(\delta M(r)>0\) for \(0< r<1\).

The following deliberately loose uniform bounds on \(0\le u\le9\) suffice:

| Quantity | Strict upper bound |
|---|---:|
| \(|H'|,|H''|,|H'''|,|H^{(4)}|\) | \(4\cdot10^8,\ 2\cdot10^9,\ 4\cdot10^9,\ 2\cdot10^{10}\) |
| \(|\mu|,|\mu'|,|\mu''|,|\mu'''|\) | \(3\cdot10^{11},\ 2\cdot10^{12},\ 4\cdot10^{12},\ 2\cdot10^{13}\) |
| \(|\zeta|,|\zeta'|,|\zeta''|\) | \(4\cdot10^{12},\ 7\cdot10^{12},\ 4\cdot10^{13}\) |
| \(|A_\star|,|A_D|,|B_D|\) | \(9\cdot10^{12},\ 6\cdot10^{13},\ 3\cdot10^{25}\) |

To verify them without sampling, put \(z=(y-4)/5\). Leibniz's rule bounds the \(j\)th derivative of \(4^8z^8(1-z)^8\) by
\(4^8\,16^j/5^j\). Formula (14), with \(b=3\) and \(\pi>3\), bounds \(H^{(j)}\) by twice this expression for derivative order \(j+1\).
For \(v(u)=(1+u)^{5/2}\), upper bounds on \(|v|,|v'|,|v''|,|v'''|\) are \(320,80,12,2\).
Use \(\mu=-2H'v\), then
\(\zeta^{(j)}=((3+2j)\mu^{(j)}+2u\mu^{(j+1)})/(4\pi)\).
Finally, use \(|\nu'|\le5/2\), \(|\nu''|<9\), \(|m_0|\le1\), \(|m_0'|\le3/2\), and \((1-\eta)C<1/8\) in (20).

The four baseline margins obey

\[
m_*>\frac1{32},\qquad d_*>\frac3{10240},\qquad
s_*=\frac1{200000},\qquad t_*>\frac3{6400000}.
\]

For \(\epsilon=10^{-21}\), the direct inequalities

\[
|\epsilon|\|\mu\|<\frac1{64},\quad
|\epsilon|\|\zeta\|<\frac3{20480},\quad
|\epsilon|\|A_\star\|<\frac1{400000},
\]

\[
|\epsilon|\|A_D\|+\epsilon^2\|B_D\|<\frac3{12800000}
\]

hold by integer cross multiplication. These direct checks use the quadratic term accurately and need not satisfy the more conservative one-line radius (21). They certify a nonzero example with both distribution functions strictly positive. The very small amplitude is only an explicit existence witness; it is not an astrophysical error estimate.

An exact-arithmetic check uses 18 rational comparisons in this bound propagation. It relies on the analytical estimates proved above; it is not a formal proof assistant.

#### 6.2 Floating-point diagnostic example

A separate diagnostic uses the same polynomial bump, \(R_0=1.5\), \(\eta=0.35\), and \(\epsilon=10^{-9}\). Deterministic Gauss–Legendre integration checks the signed interior mass kernel, the Abel round trip, a three-point Gram matrix, exterior equality, and changes in the fourth profile. The saved run passed 28 numerical checks. Nine Abel round-trip residuals were at most \(8.9\cdot10^{-16}\) per unit bump amplitude. A 241-point grid had a minimum dark Eddington-numerator ratio of approximately \(0.9073\) relative to baseline.

These are floating-point diagnostics, not global positivity certificates. An earlier run at \(\epsilon=10^{-6}\) failed the sufficient dark-curvature test; it is retained. Failure of that sufficient test alone does not prove a negative distribution function. Reducing the illustration amplitude is recorded, and the independent rational witness above establishes positivity without relying on a grid.

The fourth-profile differences in this illustration have both signs and are nonzero at the sampled radii. The uniqueness theorem is proved in Section 5, not inferred from those samples.

### 7. Exact finite-observation ambiguity at the Plummer baseline

#### Theorem F: arbitrary finite fourth-moment sensors

Fix \(0< A< B\), \(0<\eta<1\), distinct radii \(0< r_1<\cdots< r_k<\sqrt A\), and any finite collection of finite signed Borel measures \(\lambda_1,\ldots,\lambda_m\) on \([0,A]\). Define the fourth-moment observations by
\[
\mathcal O_j(m)=\int_{[0,A]}(\mathcal Bq_4)(x)\,d\lambda_j(x).
\]
There is an open neighborhood \(U\) of zero in \(\mathbb R^k\) and a smooth family, indexed by \(\delta\in U\), of two-component stationary Vlasov–Poisson models with all the properties of Theorem A, and additionally
\[
\mathcal O_j(m_\delta)=\mathcal O_j(m_0),\qquad
M_\delta(r_i)=M_0(r_i)+\delta_i.
\]
Thus the entire aperture second profile and every specified finite fourth observation are exactly the Plummer baseline data. Both distribution functions remain strictly positive at every accessible bound energy. The entire exterior phase spaces, potentials, masses and densities are exactly baseline beyond \(\sqrt B\). For any prescribed finite smoothness order, the family may be restricted to an arbitrarily small neighborhood of the baseline in the corresponding norms on compact radius intervals.

The neighborhood is allowed to depend on the sensors and radii. There is no sensor-independent or astrophysically significant lower bound on its size. Point observations correspond to Dirac measures. Radial bins and known bounded response functions are also covered. Normalized fourth moments are included by dividing the measure by the fixed, strictly positive tracer surface density. This is an observation model based on moments; it is not an equivalence of full individual-velocity likelihoods.

#### The exact quadratic response

Choose a collar \(A< c_-< c_+< B\) and let \(X=C_c^\infty((c_-,c_+))\). For \(F\in X\), set
\[
H=-\pi^{-1}\mathcal BF',\qquad \mu=-2H'/\nu,
\qquad q_2=q_{2,0}+H,\qquad m=m_0+\mu.
\]
Then \(\mathcal BH=F\), so all aperture second data are fixed. The fourth pressure difference has the exact decomposition
\[
q_4-q_{4,0}=\mathcal LH+\mathcal QH,
\]
where
\[
(\mathcal LH)(u)=\frac12(1+u)^{-1/2}H(u)
+\frac54\int_u^\infty(1+s)^{-3/2}H(s)\,ds,
\]
\[
(\mathcal QH)(u)=\frac32\frac{H(u)^2}{\nu(u)}
+\frac32\int_u^\infty H(s)^2\left(\frac1\nu\right)'(s)\,ds.
\]
Indeed, subtracting \(q_4'=3q_2q_2'/\nu\) gives the derivative of the displayed linear expression. Integrating the quadratic term by parts gives the displayed quadratic expression. Both vanish at infinity, fixing the constants. In particular this is a polynomial of degree two in \(F\), without an omitted remainder.

#### Exterior-to-aperture response kernel

Define
\[
I_x(y)=\int_0^1
\frac{1+x+6(y-x)t}{[1+x+(y-x)t]^{3/2}}
\frac{dt}{\sqrt{t(1-t)}},\qquad
T(x,y)=\frac1{2\pi}\partial_y I_x(y).
\]
For \(0\le x\le A\),
\[
(\mathcal B\mathcal LH)(x)=\int_{c_-}^{c_+}F(y)T(x,y)\,dy.\tag{F1}
\]
To verify the sign and coefficient, Fubini first yields
\[
(\mathcal B\mathcal LH)(x)=\frac12\int_x^\infty
\frac{(1+6u-5x)H(u)}{(1+u)^{3/2}\sqrt{u-x}}\,du.
\]
Substituting \(H=-\pi^{-1}\mathcal BF'\), interchanging the compact, absolutely integrable kernels, and setting \(u=x+(y-x)t\) in the inner integral gives
\(-\frac1{2\pi}\int F'(y)I_x(y)\,dy\). Integration by parts proves (F1).

The integral defining \(I_x\) extends real analytically to every \(y>-1\), because
\[
1+x+(y-x)t=(1-t)(1+x)+t(1+y)>0.
\]
On each compact subinterval of \((-1,\infty)\), the denominator has a uniform positive lower bound for \(x\in[0,A]\). The endpoint beta weight is integrable. Consequently differentiation and integration against any finite signed measure in \(x\) are justified, and
\[
T_\lambda(y)=\int_{[0,A]}T(x,y)\,d\lambda(x)
\]
is analytic for \(y>-1\).

#### An injective adjoint and its exceptional cubic coefficient

**Lemma F1.** If \(T_\lambda\) vanishes on a nonempty open interval in \((-1,\infty)\), then \(\lambda=0\).

By analyticity we may examine large \(y\). Put \(a=1+x\), \(b=1+y\), \(z=a/b\), and \(k=\sqrt{1-z}\), with \(b>1+A\). A trigonometric substitution gives
\[
I_x(y)=b^{-1/2}\{12K(k)-10E(k)\}.\tag{F2}
\]
For example, the beta integrals with powers \(-1/2\) and \(-3/2\) are respectively \(2K(k)/\sqrt b\) and \(2E(k)/(a\sqrt b)\); the numerator is six times the denominator's base minus \(5a\).

Let \(k_n=((1/2)_n/n!)^2\). The classical convergent complementary-parameter expansions of the complete elliptic integrals [R10] give
\[
12K(\sqrt{1-z})-10E(\sqrt{1-z})
=C(z)\log(1/\sqrt z)+D(z),\qquad
C(z)=\sum_{n\ge0}c_nz^n,
\]
with \(C,D\) analytic for \(|z|<1\) and
\[
c_n=\frac{4(n-3)}{2n-1}k_n.\tag{F3}
\]
The coefficient of the logarithm in \(K\) is \(k_n\); that in \(E\) is zero for \(n=0\), and \(2nk_n/(2n-1)\) for \(n\ge1\). Subtraction verifies (F3), including \(n=0\). The unique vanishing coefficient is \(n=3\).

The series and its \(b\)-derivative converge uniformly over \(x\in[0,A]\) when \(b>2(1+A)\). Since \(\log(1/\sqrt z)=(\log b-\log a)/2\), integration against \(\lambda\) gives
\[
T_\lambda(y)=b^{-3/2}\{P(1/b)\log b+Q(1/b)\},
\]
where \(P,Q\) are analytic near zero and
\[
[w^n]P(w)=-\frac{(n+1/2)c_n}{4\pi}
\int_{[0,A]}(1+x)^n\,d\lambda(x).\tag{F4}
\]
An identity between an analytic function times \(\log w\) and another analytic function near \(w=0^+\) forces both to vanish: divide by the lowest nonzero power in their Taylor series and compare the logarithmic behavior. Thus all moments in (F4) vanish except possibly the cubic. In particular all moments of orders \(n\ge4\) vanish. The signed measure \((1+x)^4d\lambda(x)\) therefore annihilates every polynomial. Polynomial density on a compact interval makes it zero. Since \((1+x)^4\ge1\), this proves \(\lambda=0\).

**Corollary F2.** The linearized fourth response maps \(X\) into a dense subspace of \(C([0,A])\) in the uniform norm. Otherwise Hahn–Banach and the Riesz representation theorem would provide a nonzero annihilating finite signed measure, contrary to Lemma F1. This is density of a linearized image, not a bounded inverse or nonlinear surjectivity in the infinite-dimensional space.

If the measures \(\lambda_1,\ldots,\lambda_m\) are linearly independent, Lemma F1 also implies that the map
\[
F\longmapsto
\left(\int F(y)T_{\lambda_j}(y)\,dy\right)_{j=1}^m
\]
is onto \(\mathbb R^m\). Dependent sensors may be replaced by a basis, since their observations have the same linear dependence even for the nonlinear model.

#### Joint freedom of the mass coordinates

Write \(u_i=r_i^2\). The exact mass-response kernels are
\[
V_i(y)=\frac{3r_i^3}{2\pi\nu(u_i)}(y-u_i)^{-5/2},\qquad
\delta M(r_i)=\int F(y)V_i(y)\,dy.
\]
The functions \(T_{\lambda_1},\ldots,T_{\lambda_m},V_1,\ldots,V_k\) are linearly independent on the collar. A relation analytically continues to \(y>u_k\). At \(u_k\), only \(V_k\) diverges; every sensor kernel remains analytic there. Its coefficient must vanish. Repeating down through the other positive nodes removes all mass kernels. The remaining relation among sensor kernels is excluded by Lemma F1 and independence of the measures.

Enumerate these \(m+k\) kernels as \(\beta_i\), choose a smooth nonnegative compact weight \(w\) that is positive on an open interval, and set
\[
\Gamma_{ij}=\int w(y)\beta_i(y)\beta_j(y)\,dy,
\qquad F_\ell(y)=w(y)\sum_j(\Gamma^{-1})_{j\ell}\beta_j(y).
\]
Analytic independence makes \(\Gamma\) positive definite. The resulting smooth compactly supported functions satisfy
\(\int\beta_iF_\ell=\delta_{i\ell}\). This is an explicit finite-dimensional right inverse for the joint linearized observation and mass map. Its condition number affects the size of the eventual neighborhood, not its existence.

#### Exact nonlinear compensation

For \(\theta=(a,\delta)\in\mathbb R^m\times\mathbb R^k\), let \(F_\theta=\sum_\ell\theta_\ell F_\ell\). The joint map is exactly
\[
(\hbox{fourth observation changes},\hbox{mass changes})
=(a+R(a,\delta),\delta),\tag{F5}
\]
where \(R\) is homogeneous quadratic. Its derivative at zero is the identity. The finite-dimensional inverse function theorem gives a smooth correction \(a(\delta)\) satisfying
\[
a(\delta)+R(a(\delta),\delta)=0,\qquad a(0)=0,
\qquad Da(0)=0.
\]
This fixes the exact baseline fourth readings while prescribing the exact mass vector.

A quantitative local existence argument uses only a contraction. Polarize \(R\) as a symmetric bilinear map \(B_R\) with \(\|B_R(v,w)\|\le C\|v\|\|w\|\), using the sum norm. If \(\|\delta\|\le r\) and \(Cr\le1/8\), the map \(a\mapsto-R(a,\delta)\) maps \(\|a\|\le2Cr^2\) into itself, because \(\|(a,\delta)\|\le5r/4\) and \(\|R\|\le25Cr^2/16\). Its Lipschitz constant is at most \((5/2)Cr\le5/16\). The case \(C=0\) is immediate.

Finally shrink \(r\) to enter the strict positivity neighborhood of the physical realization in Section 4. All perturbations lie in one fixed finite-dimensional space and are supported before \(c_+\). The mass coefficient, dark density and both Eddington curvature numerators therefore retain their positive margins. The unaltered low-energy branch proves equality of the entire exterior phase spaces and avoids an invalid uniform lower bound at escape energy. This completes Theorem F.

#### Consequences and precise statistical scope

No fixed finite collection of these fourth-moment sensors determines even one positive interior mass on the stated physical class, despite exact continuous second data and exact exterior information. A deterministic adaptive procedure that stops after finitely many bounded linear queries on the baseline transcript also fails: apply Theorem F to the finite sensors encountered on that transcript. The alternate models return the same answers, so induction gives the same query choices and stopping output. This argument does not cover arbitrary randomized protocols.

For a fixed sensor design, choose \(\delta,-\delta\in U\). Their finite sensor vectors coincide. In any observation model whose probability law depends on the physical model only through this vector, every estimator of the mass vector has worst-case squared Euclidean error at least \(\|\delta\|^2\) over this pair. Average the two squared losses under their identical probability law to obtain the bound. Repeated readings with model-independent additive noise are one example. The lower bound is design-dependent and is not a theorem about observing the full stellar velocity distribution.

Theorem F and the retained Theorem B refer to the same exact Plummer baseline and physical class. They distinguish finitely many exact fourth observations from an entire exact fourth profile without relying on parameter counting or on unphysical Jeans solutions.

### 8. Injective and noninjective stellar moment fibers

#### 8.1 Setting and statements

We retain the squared-radius variables \(u=r^2\), \(t=1+u\), the fixed Plummer tracer
\[
\nu(u)=(1+u)^{-5/2},\qquad C=\frac{3}{4\pi},
\]
and the conventions
\[
M(r)=r^3m(r^2),\qquad
\psi'(u)=-\frac12m(u),\qquad
D(u)=\frac{3m(u)+2u m'(u)}{4\pi}.
\]
The relative potential vanishes at infinity. The stellar mass density is \(\eta C\nu\), and the remaining density is dark matter. For a mass coefficient \(m\) with the stated tail, define the tracer pressures
\[
q(u)=\frac12\int_u^\infty \nu(s)m(s)\,ds,\qquad
v(u)=\frac32\int_u^\infty q(s)m(s)\,ds.
\]
Thus
\[
q'=-\frac12\nu m,\qquad v'=\frac{3qq'}{\nu}.
\]
The Abel operator is
\[
(\mathcal Bh)(x)=\int_x^\infty\frac{h(u)}{\sqrt{u-x}}\,du.
\]
Under complete velocity isotropy, \(\mathcal Bq\) and \(\mathcal Bv\) are the projected second and fourth pressures of any unit velocity-component direction. The common tracer surface density makes equality of projected pressures equivalent to equality of normalized projected moments.

The first result strengthens the original Plummer-data rigidity theorem from one fourth profile to the entire Plummer second-data fiber. The second result shows that this injectivity does not extend to all data fibers. Both conclusions use the same fixed global Plummer tracer and an exactly Plummer exterior. The noninjective construction supplies its own finite exterior matching radius and requires a sufficiently small positive stellar fraction; it does not assert these conclusions for every preassigned matching radius or stellar fraction.

##### Theorem S1. Injectivity on the Plummer second-data fiber

Fix \(0< A< B\). Let \(m_1,m_2\in C^1([0,\infty))\) equal
\[
m_0(u)=(1+u)^{-3/2}
\]
for \(u\ge B\). Let \(q_i,v_i\) be their moment-integral pressures, and put \(q_0(u)=\frac16(1+u)^{-3}\). If
\[
\mathcal Bq_1(x)=\mathcal Bq_2(x)=\mathcal Bq_0(x),
\qquad
\mathcal Bv_1(x)=\mathcal Bv_2(x)
\quad(0\le x< A),
\]
then \(m_1=m_2\) on \([0,\infty)\). No smallness assumption is required.

###### Proof

Put \(H_i=q_i-q_0\) and \(K=v_1-v_2\). These differences have compact support in \([0,B]\), and their Abel transforms vanish on \([0,A)\). The exterior-tail Abel identity
\[
\widetilde H(u)=-\frac1{2\pi}\int_A^B
(\mathcal BH)(y)(y-u)^{-3/2}\,dy,\qquad u< A,
\]
therefore gives real analytic continuations of the differences to all \(u< A\). These continuations tend to zero as \(u\to-\infty\).

Write
\[
h_i(t)=\widetilde H_i(t-1),\qquad
k(t)=\widetilde K(t-1),\qquad
d=h_1-h_2,\qquad s=h_1+h_2.
\]
All these functions are analytic for \(t<1+A\), including at \(t=0\). On the physical interval \(1< t<1+A\), subtracting the fourth-moment equations gives
\[
k'(t)=\frac12t^{-3/2}W(t),\qquad
W(t)=td'(t)-3d(t)+3t^4(s(t)d(t))'.
\]
Consequently
\[
W(t)^2=4t^3k'(t)^2.
\]
Both sides are real analytic across zero, so this identity holds throughout \(t<1+A\). For \(t<0\), its left side is nonnegative and its right side nonpositive. Hence \(k'=W=0\) there, and then everywhere on the analytic interval.

On the physical interval this implies \((q_1^2-q_2^2)'=0\). For a constant \(c\),
\[
d(t)\left(\frac13+t^3s(t)\right)=ct^3.
\]
This identity also continues to \(t<1+A\). Divide by \(t^3\) for negative \(t\) and let \(t\to-\infty\). The decay of \(d,s\) gives \(c=0\). The bracket is nonzero near zero because its value at zero is \(1/3\); thus \(d=0\) near zero and, by analyticity, throughout the interval.

The Abel-tail uniqueness lemma now yields \(H_1=H_2\) globally. Since \(\nu>0\) and \(q_i'=-\nu m_i/2\), it follows that \(m_1=m_2\). \(\square\)

This theorem permits arbitrary fourth data realized within the Plummer second-data fiber. Its conclusion remains a fiberwise statement.

#### 8.2 A joint Abel nullspace

Fix \(0< A< a< b\), choose \(F\in C_c^\infty((a,b))\), and set
\[
H(u)=-\frac1\pi\mathcal B(F')(u).
\]
Then \(H\) is smooth on the physical half-line, vanishes for \(u\ge b\), and \(\mathcal BH=F\). For \(u< a\),
\[
H(u)=-\frac1{2\pi}\int_a^bF(y)(y-u)^{-3/2}\,dy.
\]
The right side also defines the analytic auxiliary value
\[
H(-1)=-\frac1{2\pi}\int_a^bF(y)(1+y)^{-3/2}\,dy.
\]

##### Lemma S2. Weighted Abel nullspace

For \(0\le x< A\),
\[
\mathcal B\!\left(\frac{H(u)}{1+u}\right)(x)
=\frac{\pi H(-1)}{\sqrt{1+x}}.
\]
In particular, the single condition \(H(-1)=0\) makes both \(\mathcal BH\) and \(\mathcal B(H/(1+u))\) vanish throughout the aperture.

###### Proof

Put \(G=\mathcal B(H/(1+u))\). Interchanging the absolutely integrable triangular integrals gives
\[
F(x)=(1+x)G(x)+\frac12\int_x^\infty G(y)\,dy.
\]
Differentiation yields
\[
F'(x)=(1+x)G'(x)+\frac12G(x).
\]
Using \(G(b)=0\), solve this equation:
\[
G(x)=-(1+x)^{-1/2}\int_x^bF'(y)(1+y)^{-1/2}\,dy.
\]
For \(x< A\), integration by parts over the support of \(F\) gives
\[
G(x)=-\frac1{2\sqrt{1+x}}\int_a^bF(y)(1+y)^{-3/2}\,dy
=\frac{\pi H(-1)}{\sqrt{1+x}}.
\]
\(\square\)

#### 8.3 Exact reflected-pair cancellation

For this calculation allow \(\nu=t^{-p}\), where \(p>0\). Suppose a baseline has genuine second pressure
\[
\bar q(u)=c\nu(u)\qquad (0\le u\le b),\qquad c>0.
\]
This implies \(\bar m(u)=2pc/(1+u)\) on this interval. The mass relation alone does not fix the additive constant of the second pressure; the genuine pressure condition above is required. Let \(H\) be as in Lemma S2 and define
\[
q_\pm=\bar q\pm H,\qquad
m_\pm=\bar m\mp\frac{2H'}{\nu}.
\]
The models agree with the baseline outside the support of \(H\). Let \(v_\pm\) be the fourth pressures obtained from their defining integrals. Their difference \(K=v_+-v_-\) satisfies
\[
K'=\frac{6(\bar qH)'}{\nu}
=6c\left(H'-\frac{pH}{1+u}\right).
\]
The quadratic terms in \(H\) cancel exactly. The exterior boundary condition therefore gives
\[
K(u)=6cH(u)+6pc\int_u^b\frac{H(s)}{1+s}\,ds.
\]
Projection and Fubini imply
\[
(\mathcal BK)(x)
=6c\bigl[(1+2p)F(x)-2p(1+x)G(x)\bigr],
\qquad
G=\mathcal B\!\left(\frac{H}{1+u}\right).
\]
For example, the inner integral is simplified using
\[
\frac{\sqrt{u-x}}{1+u}
=\frac1{\sqrt{u-x}}
-\frac{1+x}{(1+u)\sqrt{u-x}}.
\]
If \(H(-1)=0\), then \(F=G=0\) on the aperture, and consequently
\[
\mathcal Bq_+=\mathcal Bq_-,
\qquad
\mathcal Bv_+=\mathcal Bv_-
\qquad(0\le x< A).
\]
These are equalities of the full nonlinear observations. The common fourth profile generally differs from the baseline fourth profile by a quadratic term.

#### 8.4 A positive finite-mass baseline with the required inner pressure

Return to \(p=5/2\) and \(\nu=t^{-5/2}\). The following construction makes the locally constant dispersion \(\bar q/\nu\) compatible with finite mass, positive distribution functions and an exactly Plummer exterior.

Fix the endpoint \(b\) used above. Choose a nonnegative nonzero smooth bump \(\beta\) supported in \((b+1,b+2)\). It is fixed independently of a large parameter \(R>\max(4,b+3)\).

##### 8.4.1 A controlled logarithmic-slope transition

Define
\[
\sigma(s)=
\begin{cases}
0,&s\le0,\\
35s^4-84s^5+70s^6-20s^7,&0< s<1,\\
1,&s\ge1.
\end{cases}
\]
This function is \(C^3\), and
\[
\sigma'(s)=140s^3(1-s)^3,\qquad
\sigma''(s)=420s^2(1-s)^2(1-2s),
\]
on the transition interval. It also satisfies
\[
\sigma(1-s)=1-\sigma(s),\qquad
\int_0^1\sigma(s)\,ds=\frac12.
\]
Let
\[
\theta_R(t)=1+\frac12\sigma\!\left(\frac{\log(t/R)}{16}\right),
\qquad
a_R=\frac{e^{-4}}{\sqrt R},
\]
\[
\widetilde m_R(t)=a_R\exp\!\left[-\int_1^t\frac{\theta_R(s)}s\,ds\right],
\qquad m_R(u)=\widetilde m_R(1+u).
\]
Here \(\theta_R=-d\log\widetilde m_R/d\log t\) is a logarithmic mass slope, not a pressure. Subsequent \(u\)-derivatives and pressure integrals use \(m_R(u)\); writing \(t=1+u\) does not change derivative values. Then
\[
\widetilde m_R(t)=\frac{a_R}{t}\quad(t\le R),\qquad
\widetilde m_R(t)=t^{-3/2}\quad(t\ge T_R:=Re^{16}).
\]
Indeed, the transition contributes \(4\) to the integral of \(\theta_R-1\) with respect to \(\log t\), and the specified \(a_R\) gives the exact exterior normalization. Everywhere \(m_R>0\) and \(m_R\le a_R/t\). The total mass is exactly one, and its exterior potential and density are exactly Plummer.

##### 8.4.2 Global density and Eddington-curvature margins

Let \(z=1-1/t\), and use a dot for differentiation with respect to \(\log t\). With \(\theta=\theta_R\),
\[
D_R=\frac{m_R}{4\pi}\bigl(3-2\theta z\bigr)>0.
\]
Direct differentiation gives the exact identity
\[
m_RD_R''-m_R'D_R'
=\frac{m_R^2}{4\pi t^2}E,
\tag{S4.1}
\]
\[
E=\theta\bigl[2\theta+7-4z(\theta+1)\bigr]
+\bigl[-7+z(4\theta+6)\bigr]\dot\theta
-2z\ddot\theta.
\]
In the inner region \(\theta=1\), this reduces to \(E=1+8/t>0\). In the exterior \(\theta=3/2\), it reduces to \(E=15/t>0\).

Throughout the transition, \(z\ge3/4\), \(\dot\theta\ge0\), and
\[
-7+z(4\theta+6)\ge\frac12.
\]
On its first half, \(\sigma\le1/2\), hence \(\theta\le5/4\), and
\[
\theta[2\theta+7-4z(\theta+1)]
\ge\theta(3-2\theta)\ge\frac12.
\]
The elementary bound \(|\sigma''|\le105/4\) gives
\[
\ddot\theta\le\frac{105}{2048}.
\]
Using \(0\le z<1\), we conclude
\[
E\ge\frac12-\frac{105}{1024}
=\frac{407}{1024}>0.
\]
On the second half, \(\ddot\theta\le0\), so all terms needed for positivity have the required signs and the first term is strictly positive for finite \(t\). Therefore
\[
D_R>0,\qquad m_RD_R''-m_R'D_R'>0
\]
globally. The tracer satisfies
\[
m_R\nu''-m_R'\nu'
=p(p+1-\theta_R)m_Rt^{-p-2}>0.
\]

The explicit step gives \(m_R\in C^4\) and \(D_R\in C^3\), sufficient for the Eddington construction and a \(C^1\) stationary phase-space distribution. A fully smooth version is available: take \(\sigma\) to be the normalized integral of a nonnegative symmetric \(C^\infty\) bump on \((0,1)\), increasing before its midpoint and decreasing after it. Then \(\sigma''\ge0\) on the first half and \(\sigma''\le0\) on the second. If
\[
M=\max_{0\le s\le1/2}\sigma''(s),
\]
choose a finite transition length \(L\) with \(M/L^2<1/4\), replace \(16\) by \(L\), and set \(a_R=e^{-L/4}/\sqrt R\), \(T_R=Re^L\). The same estimates imply \(E>0\), and symmetry preserves the exact exterior normalization.

##### 8.4.3 An outer correction restores the exact inner pressure

For \(u< R-1\), the uncorrected second pressure is
\[
q_{2,R}(u)=c_R\nu(u)-\Delta_R,\qquad c_R=\frac{a_R}{2p}=\frac{a_R}{5},
\]
where
\[
\Delta_R=\frac12\int_{R-1}^\infty
\nu(s)\left[\frac{a_R}{1+s}-m_R(s)\right]\,ds.
\]
Since \(m_R\le a_R/(1+s)\) and the two tails differ,
\[
0<\Delta_R\le\frac{a_R}{2p}R^{-p}.
\]
Define
\[
J_\beta=\frac12\int_0^\infty\nu(s)\beta(s)\,ds>0,\qquad
\tau_R=\frac{\Delta_R}{J_\beta},\qquad
\bar m=m_R+\tau_R\beta.
\]
For every \(u\le b\), the entire support of \(\beta\) lies to its right, and the pressure correction is exactly \(\tau_RJ_\beta=\Delta_R\). Thus the corrected, genuine pressure satisfies
\[
\bar q(u)=c_R\nu(u)\qquad(0\le u\le b).
\]
At the same time,
\[
\frac{\tau_R}{a_R}\le\frac{R^{-p}}{2pJ_\beta}\longrightarrow0.
\]
On the fixed support of \(\beta\), the normalized unperturbed mass coefficient \(m_R/a_R=1/t\) and its strict positivity margins do not depend on \(R\). Hence, for all sufficiently large finite \(R\), the correction preserves positivity of \(\bar m\), \(\bar D\), \(\bar m\bar D''-\bar m'\bar D'\), and \(\bar m\nu''-\bar m'\nu'\). Outside the support of \(\beta\) there is no change. In particular, the entire exterior \(t\ge T_R\) remains exactly Plummer.

This compact perturbation step can be made quantitative. Put
\[
P=\frac1t,\qquad
D_P=\frac{3P+2uP'}{4\pi},\qquad
D_\beta=\frac{3\beta+2u\beta'}{4\pi},\qquad
\lambda=\frac{\tau_R}{a_R}.
\]
On the fixed support,
\[
(P+\lambda\beta)(D_P+\lambda D_\beta)''
-(P'+\lambda\beta')(D_P'+\lambda D_\beta')
=C_0+\lambda C_1+\lambda^2C_2,
\]
where \(C_0=PD_P''-P'D_P'>0\), and \(C_1,C_2\) are the corresponding continuous cross and quadratic terms. It suffices to impose \(\lambda\le1\) and
\[
\lambda\bigl(\|C_1\|_\infty+\|C_2\|_\infty\bigr)
<\frac12\min C_0.
\]
Analogous linear bounds preserve \(\bar m\) and \(\bar D\). The explicit bound on \(\lambda\) provides a finite criterion on \(R\). The final model has finite mass; no infinite-mass limiting system is substituted for it.

##### 8.4.4 Strictly positive two-component equilibria

Let
\[
\bar D=\frac{3\bar m+2u\bar m'}{4\pi}.
\]
The two ratios
\[
\rho_*=\inf_{u\ge0}\frac{\bar D(u)}{C\nu(u)},\qquad
\rho_Q=\inf_{u\ge0}
\frac{\bar m\bar D''-\bar m'\bar D'}
{C(\bar m\nu''-\bar m'\nu')}
\]
are positive. On a compact interior they are continuous and strictly positive; in the exactly Plummer exterior both equal one. Fix
\[
0<\eta<\eta_0:=\frac12\min(1,\rho_*,\rho_Q).
\]
Then
\[
D_\star=\eta C\nu,\qquad D_{\rm DM}=\bar D-\eta C\nu
\]
are positive, and both have strictly positive Eddington curvature numerators.

Express each density as \(Q_j(\Psi)=D_j(U(\Psi))\), where \(U\) inverts the strictly decreasing relative potential. Then
\[
Q_j''(\Psi)
=\frac{4(\bar mD_j''-\bar m'D_j')}{\bar m^3}>0.
\]
In the low-potential exterior,
\[
Q_\star(\Psi)=\eta C\Psi^5,\qquad
Q_{\rm DM}(\Psi)=(1-\eta)C\Psi^5.
\]
Their values and first derivatives vanish at zero. The Eddington formula
\[
f_j(\mathcal E)=\frac1{\sqrt8\pi^2}
\int_0^{\mathcal E}
\frac{Q_j''(s)}{\sqrt{\mathcal E-s}}\,ds
\]
therefore defines finite strictly positive distribution functions at every accessible bound energy. It gives exactly the baseline distribution, proportional to \(\mathcal E^{7/2}\), at energies accessible in the exterior.

The inverse integral recovers the prescribed densities, whose sum is the Poisson density of \(\bar m\). Dependence on the conserved energy gives stationarity. The pressure integral is the genuine pressure of the stellar distribution. The total, stellar and dark masses are respectively \(1,\eta,1-\eta\). Beyond the matching radius, equality holds for the entire phase-space distributions as well as the density, potential and enclosed mass.

#### 8.5 Physical noninjectivity with independent interior mass coordinates

##### Theorem S3. Positive models with identical second and fourth projected data

For every finite squared aperture \(A>0\), there exist a finite \(B>A\), a number \(\eta_0>0\), and a regular spherical baseline mass profile \(\bar M\) with the following property. Fix \(0<\eta<\eta_0\) and any finite list
\[
0< r_1<\cdots< r_k<\sqrt A.
\]
There is an open neighborhood \(U\) of zero in \(\mathbb R^k\) such that, for every \(d=(d_1,\ldots,d_k)\in U\), two completely isotropic two-component stationary Vlasov–Poisson models satisfy:

1. The stellar density is \(\eta C(1+r^2)^{-5/2}\). Their total, stellar and dark masses are exactly \(1,\eta,1-\eta\).
2. Both components have strictly positive distribution functions at every accessible bound energy.
3. Both models coincide with the same Plummer mass, potential, densities and complete phase-space distributions for \(r\ge\sqrt B\).
4. Their second projected profiles agree with each other, and their fourth projected profiles agree with each other, at every \(0\le R<\sqrt A\). Under complete isotropy, this applies to every velocity-component direction.
5. Their enclosed masses satisfy
   \[
   M_+(r_i)=\bar M(r_i)+d_i,\qquad
   M_-(r_i)=\bar M(r_i)-d_i.
   \]
6. As \(d\to0\), both mass coefficients converge to the same baseline in every fixed \(C^s\) norm admitted by the chosen smooth construction. In particular, the observation map fails local injectivity at this baseline.

The common second profile does not depend on \(d\). The common fourth profile generally does depend on \(d\), and neither common profile is asserted to be the corresponding Plummer profile.

###### Proof

Choose the collar \((a,b)\) outside \(A\), then construct the baseline of Section 8.4 for this endpoint \(b\). Put \(u_i=r_i^2\), and define
\[
K_0(y)=(1+y)^{-3/2},\qquad
K_i(y)=(y-u_i)^{-5/2}\quad(1\le i\le k).
\]
These functions are linearly independent on \((a,b)\). A linear relation analytically extends to \(y>u_k\). As \(y\downarrow u_k\), only \(K_k\) diverges, so its coefficient is zero. Repeating at \(u_{k-1},\ldots,u_1\) eliminates the remaining \(K_i\), and then the coefficient of \(K_0\) also vanishes.

Choose a nonnegative smooth weight \(w\), compactly supported in \((a,b)\) and positive on an open interval. The Gram matrix
\[
\Gamma_{ij}=\int_a^b w(y)K_i(y)K_j(y)\,dy
\]
is positive definite. For each small \(d\), use its inverse to choose
\[
F_d(y)=w(y)\sum_{j=0}^k\theta_jK_j(y)
\]
with the exact constraints
\[
\int_a^bF_dK_0=0,\qquad
\int_a^bF_dK_i=
\frac{2\pi\nu(u_i)}{3r_i^3}\,d_i
\quad(1\le i\le k).
\]
Define \(H_d=-\pi^{-1}\mathcal BF_d'\). The first constraint gives \(H_d(-1)=0\). The interior derivative formula yields
\[
-\frac{2r_i^3H_d'(u_i)}{\nu(u_i)}
=\frac{3r_i^3}{2\pi\nu(u_i)}
\int_a^bF_d(y)(y-u_i)^{-5/2}\,dy
=d_i.
\]
Now take \(q_\pm=\bar q\pm H_d\) and \(m_\pm=\bar m\mp2H_d'/\nu\). All perturbations are linear in the fixed finite vector \(d\) and have compact support within \(b\). On this compact interval the baseline has strict positive margins for the mass coefficient, dark density and both Eddington curvature numerators. A sufficiently small symmetric neighborhood \(U\) preserves these margins for both signs. Outside the perturbation support the models are unchanged.

Section 8.3 proves exact agreement of both projected moment profiles, and the displayed derivative identity gives the specified masses. The positive distribution functions, Poisson self-consistency, endpoint behavior and exterior phase-space equality follow from Section 8.4.4 and the compact physical realization argument. Linear dependence on \(d\) gives convergence in the stated norms. \(\square\)

### 9. Geometric obstruction to stable fourth-moment mass recovery

#### Theorem G — geometric instability and the aperture boundary

Retain the Plummer tracer, two positive isotropic distribution functions, fixed stellar fraction, and exterior Plummer mass profile of Sections 1–5. Write the squared observed aperture as \(A>0\). Fix a squared-radius collar \([c,d]\) with \(A< c< d< B\), and a mass target \(u_*>0\) with \(u_*\le A\). Set

\[
\tau_m=\frac{c+d-2u_*}{d-c},\qquad
\tau_4=\frac{c+d+2}{d-c},\qquad
\rho_j=\tau_j+\sqrt{\tau_j^2-1},\qquad
\beta(c,d,u_*)=\frac{\log\rho_m}{\log\rho_4}.
\]

Then \(0<\beta<1\). For every fixed finite nonnegative integer \(s\), there are pairs of physical models \(m_n^+,m_n^-\) converging to the baseline in \(C^{\max\{s,4\}}([0,B])\), all having the exact baseline second projected profile on \([0,A]\), whose exterior phase spaces agree with the baseline, such that

\[
\lim_{n\to\infty}|M_n^+(\sqrt{u_*})-M_n^-(\sqrt{u_*})|^{1/n}=\rho_m^{-1},
\]

and, writing \(D_n\) for the uniform difference of the two projected fourth pressures on \([0,A]\),

\[
\limsup_{n\to\infty}D_n^{1/n}\le\rho_4^{-1}.
\]

Consequently there is no local estimate

\[
|M_1(\sqrt{u_*})-M_2(\sqrt{u_*})|\le C\|\Pi_{4,1}-\Pi_{4,2}\|_{L^\infty([0,A])}^{\alpha}
\]

on this class for any \(\alpha>\beta\). The same conclusion holds for normalized projected fourth moments, because the fixed tracer surface density is bounded above and away from zero on the finite aperture.

At the aperture boundary \(u_*=A\), allowing the collar to approach the aperture but keeping the exterior matching radius fixed rules out **every positive Hölder exponent** on every fixed finite-smoothness neighborhood of the baseline: \(\rho_m\to1\) as \(c\downarrow A\), whereas \(\rho_4>1\) stays bounded away from one when \(d>A\) is fixed. This is a statement about the boundary mass and hence also the uniform mass-profile norm on the full observed aperture. It is not a no-Hölder statement for every fixed strict interior radius under a fixed gap.

These conclusions are instability lower bounds. No matching upper modulus, exact minimax exponent, or optimal reconstruction algorithm is asserted.

#### 9.1. Exact quadratic structure

For a compact tail pressure datum \(F\), let \(H=-\pi^{-1}\mathcal B F'\) as in Sections 3–4; then \(\mathcal B H=F\) and \(\mu=-2H'/\nu\). For the model \(q_2=q_0+H\), \(q_0=\tfrac16(1+u)^{-3}\), the change in the local fourth pressure decomposes exactly as

\[
q_4-q_{4,0}=\mathcal L H+\mathcal Q H,
\]

\[
(\mathcal LH)(u)=\frac12(1+u)^{-1/2}H(u)+\frac54\int_u^\infty(1+v)^{-3/2}H(v)\,dv,
\]

\[
(\mathcal QH)(u)=\frac32(1+u)^{5/2}H(u)^2
+\frac{15}{4}\int_u^\infty(1+v)^{3/2}H(v)^2\,dv.
\]

Both formulas follow by differentiating and checking the zero boundary value at infinity. In particular \(\mathcal Q(-H)=\mathcal Q(H)\) exactly, not asymptotically. Thus the difference between the fourth observations of the symmetric models \(+aH\) and \(-aH\) is exactly \(2a\mathcal B\mathcal LH\); there is no quadratic remainder or uncontrolled higher-order term.

Projecting \(\mathcal LH\) and interchanging the triangular integral gives

\[
(\mathcal B\mathcal LH)(x)=\frac12\int_x^\infty
\frac{(1+6u-5x)H(u)}{(1+u)^{3/2}\sqrt{u-x}}\,du.
\]

Substitute \(H=-\pi^{-1}\mathcal B F'\), interchange absolutely integrable kernels, and integrate by parts over the collar. This gives

\[
(TF)(x):=(\mathcal B\mathcal LH)(x)=\int_c^d F(y)\,t_x(y)\,dy,
\quad t_x(y)=\frac1{2\pi}\partial_y I_x(y),
\]

\[
I_x(y)=\int_0^1
\frac{1+x+6(y-x)v}{[1+x+(y-x)v]^{3/2}}
\frac{dv}{\sqrt{v(1-v)}}.
\]

For real \(0\le x\le A\), \(I_x\) and \(t_x\) are holomorphic in \(y\) on the slit plane \(\mathbb C\setminus(-\infty,-1]\), with the branch chosen positive on the real positive axis. For \(y\) off the slit the segment \(1+x+(y-x)v\) avoids the nonpositive real axis. On compact subsets of this domain, it is bounded away from zero uniformly in \(x\in[0,A]\) and \(v\in[0,1]\); the beta weight is integrable. Differentiation and holomorphy under the integral are therefore justified uniformly. This yields the uniform analytic estimate used below.

#### 9.2. A compact Jacobi family and physical normalization

Put \(\ell=(d-c)/2\), \(b=(c+d)/2\), and \(z=(y-b)/\ell\). Let \(k=\max\{s,4\}\), choose an integer \(q\ge k+3\), and define on \([c,d]\)

\[
F_n(y)=(1-z^2)^q P_n^{(q,q)}(z),
\]

extended by zero outside. Since the endpoint factor has order \(q\), this extension is \(C^{q-1}\); this is enough for every derivative used below. We use the classical Jacobi normalization and Rodrigues identity [R14]:

\[
(1-z^2)^qP_n^{(q,q)}(z)
=\frac{(-1)^n}{2^n n!}\frac{d^n}{dz^n}(1-z^2)^{n+q}.
\]

We need only polynomial, not sharp, derivative bounds. The exact Jacobi norm [R14] is

\[
\int_{-1}^1(1-z^2)^q[P_n^{(q,q)}(z)]^2\,dz
=\frac{2^{2q+1}}{2n+2q+1}
\frac{\Gamma(n+q+1)^2}{n!\,\Gamma(n+2q+1)}\le C_q.
\]

For integer \(q\), the gamma ratio is a finite product bounded by one. Therefore the unweighted \(L^2\) norm of the polynomial \((1-z^2)^qP_n^{(q,q)}(z)\) is bounded as well, because \(0\le(1-z^2)^q\le1\). Expanding an arbitrary degree-\(N\) polynomial in the orthonormal Legendre basis and applying Cauchy–Schwarz gives

\[
\|p\|_\infty\le\frac{N+1}{\sqrt2}\|p\|_{L^2(-1,1)}.
\]

Here one uses the elementary Legendre bound \(|P_j(z)|\le1\) on \([-1,1]\) and sums \((2j+1)/2\). Markov's inequality, iterated a fixed number of times, then gives \(\|F_n\|_{C^r}\le C_r(n+2q)^{2r+1}\) for \(r\le q-1\), with constants depending on the fixed collar. These classical polynomial bounds may equivalently be obtained directly from Jacobi derivative identities.

The integral derivative estimate (14) in Section 4.1 gives

\[
\|H_n\|_{C^{k+1}([0,B])}\le C\|F_n\|_{C^{k+2}},
\qquad \|\mu_n\|_{C^k([0,B])}\le C\|F_n\|_{C^{k+2}}.
\]

Choose \(a_n=\epsilon_*(n+2q+1)^{-2k-7}\) with \(\epsilon_*>0\) fixed and sufficiently small. The exponent is deliberately loose. The resulting perturbations \(a_n\mu_n\) converge to zero in \(C^k\), and all first/second dark-density curvature expressions in the positivity test of Section 4.2 converge to baseline uniformly. Both physical distribution functions are strictly positive by that test. The potential, densities and entire exterior phase spaces remain exactly baseline for \(u\ge d\). If a prescribed arbitrarily small finite-smoothness neighborhood is given, decreasing \(\epsilon_*\) places every pair in it. The normalization has \(a_n^{1/n}\to1\), so it changes no exponential root limit.

#### 9.3. Exact exponential size of the mass signal

At \(u_*< c\), the mass response formula (17) in Section 4.1 gives a fixed nonzero constant times

\[
J_n=\int_c^d F_n(y)(y-u_*)^{-5/2}\,dy.
\]

Using Rodrigues and integrating by parts \(n\) times yields the exact sign-definite representation

\[
J_n=(-1)^n \ell^{-3/2}\frac{(5/2)_n}{2^n n!}
\int_{-1}^1(1-z^2)^{n+q}(\tau_m+z)^{-n-5/2}\,dz.
\]

All endpoint terms vanish: \((1-z^2)^{n+q}\) has zeros of order \(n+q\). This formula is nonzero for every \(n\) and the remaining integral is strictly positive.

The factors \(\ell^{-3/2}\) and \((5/2)_n/n!\) have root limit one. The continuous nonnegative function

\[
f(z)=\frac{1-z^2}{2(\tau_m+z)}
\]

has unique maximum at \(z_*=-\tau_m+\sqrt{\tau_m^2-1}\) in \((-1,0)\) and

\[
\max f=\tau_m-\sqrt{\tau_m^2-1}=\rho_m^{-1}.
\]

Absorb the factor \(2^{-n}\) into the integral, obtaining the normalized integral of \(f(z)^n(1-z^2)^q(\tau_m+z)^{-5/2}\). The elementary Laplace root lemma gives this normalized integral's \(n\)th-root limit equal to \(\max f\): the upper bound uses \((\max f)^n\) times the integral of the fixed positive weight; the lower bound integrates over any small interval about \(z_*\) on which that weight is positive and \(f\ge\max f-\epsilon\). The remaining prefactor \(\ell^{-3/2}(5/2)_n/n!\) has root limit one, so \(|J_n|^{1/n}\to\rho_m^{-1}\). Multiplying by \(2a_n\) and the nonzero mass-response constant gives the claimed root limit for the symmetric models.

#### 9.4. Exponential invisibility to the full fourth profile

For any \(1<\rho<\rho_4\), the Bernstein ellipse of parameter \(\rho\) for the interval \([c,d]\) lies strictly to the right of the singular cut endpoint \(y=-1\) in the sense required for holomorphy: its leftmost real point is greater than \(-1\). The uniform holomorphy above makes \(t_x\) uniformly bounded on this closed ellipse for all \(x\in[0,A]\).

The elementary Chebyshev contour estimate supplies for each \(x\) a polynomial \(p_{n-1,x}\) of degree at most \(n-1\) such that

\[
\sup_{0\le x\le A}\|t_x-p_{n-1,x}\|_{L^\infty([c,d])}\le C_\rho\rho^{-n}.
\]

For completeness, write \(y=b+\ell(w+w^{-1})/2\). Analyticity on the ellipse gives an analytic Laurent series in the annulus \(\rho^{-1}<|w|<\rho\), invariant under \(w\mapsto w^{-1}\). Cauchy's coefficient bound and summing the geometric tail give the displayed polynomial approximation, with uniform constants.

Jacobi orthogonality [R14] annihilates the polynomial term exactly:

\[
\int_c^dF_n(y)p_{n-1,x}(y)\,dy=0.
\]

Cauchy–Schwarz and the bounded Jacobi norm show \(\|F_n\|_1\le C_q\). Thus

\[
\|TF_n\|_\infty\le C_\rho\rho^{-n},\qquad
D_n=2a_n\|TF_n\|_\infty\le 2C_\rho a_n\rho^{-n}.
\]

Taking roots then \(\rho\uparrow\rho_4\) proves the required upper root bound.

The norm \(D_n\) is strictly positive. Indeed, if \(TF=0\) on the aperture, let \(K=\mathcal LH\). The same exterior Abel argument as for the rigidity theorem in Section 5 extends \(h(t)=H(t-1)\) and \(k(t)=K(t-1)\) analytically to \(t<1+A\). The linear differential relation gives \((th'-3h)^2=4t^3(k')^2\); its continuation to \(t<0\) forces \(k'=0\) and then \(th'-3h=0\). Analyticity through zero implies \(h=Ct^3\), and the negative-infinity decay forces \(C=0\). Exterior Abel uniqueness then gives \(F=0\). Each Jacobi datum is nonzero, so its uniform fourth-response norm cannot vanish. Thus the deterministic noise levels below are positive and tend to zero.

#### 9.5. Hölder contradiction and deterministic risk

Suppose an \(\alpha\)-Hölder mass estimate held locally. Choose \(\rho<\rho_4\) and \(r<\rho_m^{-1}\) close enough to their limits that \(r\rho^\alpha>1\), which is possible exactly when \(\alpha>\beta\). The mass root limit gives a lower bound \(c_1a_nr^n\) for large \(n\), while the fourth difference is at most \(c_2a_n\rho^{-n}\). Their ratio after raising the latter to \(\alpha\) is bounded below by a polynomial factor times \((r\rho^\alpha)^n\), and diverges. This contradicts any fixed Hölder constant.

For an estimator supplied with a fourth-profile observation having unknown deterministic uniform error at most \(\delta_n=D_n/2\), the midpoint of the two fourth profiles is compatible with both models. Hence its worst-case absolute mass error over the pair is at least half their mass separation. The second profile and exterior information are identical and provide no way to distinguish the pair. This yields a deterministic minimax lower bound along the explicitly constructed sequence of noise levels. It is not a claim of a statistically optimal rate over all noise levels or noise distributions.

**Scope of the conclusion.**

1. The observed interval is squared radius; converting to \(R\in[0,\sqrt A]\) preserves the uniform norm.
2. No anisotropy, tracer error, uncertain exterior mass or dynamical instability is used to create the obstruction.
3. The output concerns mass, not only a formal pressure function: every pair passes the positive two-component realization argument in Sections 4.2–4.3.
4. The geometry is fixed when \(n\) tends to infinity. To rule out every positive boundary Hölder exponent, first select a fixed collar sufficiently close to \(A\) for that exponent, and only then take \(n\) to infinity. There is no illicit exchange of these limits.
5. Root asymptotics and sign-definite integrals supply mathematical proofs. Any numerical plots are diagnostics only.

### 10. Verification and reproducibility

The following computations illustrate the proofs and provide checks on finite examples.

| Check group | Actual result | What the computation does not establish |
|---|---|---|
| Original physical witness | 18 exact and 28 floating checks passed | General quantifiers still rely on Sections 3–5 |
| Finite-observation identities and compensation | 69 exact and 12 floating checks passed | Finite numerical designs do not prove all-measure surjectivity |
| Structural physical construction | 26 exact symbolic/rational checks passed | General existence and small-neighborhood claims remain analytic |
| Independent symbolic recomputation | 83 exact checks passed | Finite symbolic checks; not a general proof or Lean certificate |
| Geometric fourth-response quadrature | 80-digit arithmetic with 128 quadrature nodes | Three sampled projected radii do not certify the uniform norm or root limit |

The finite-observation diagnostic solves an actual nonlinear one-sensor compensation problem and checks its original integral response. Its reported fourth-observation residual is approximately \(1.99\times10^{-25}\), for a target mass perturbation of approximately \(4.92\times10^{-14}\). This is a small existence diagnostic, not a useful astrophysical ambiguity amplitude. The geometric diagnostic illustrates cancellation beyond ordinary floating-point precision; the uniform bounds and asymptotics are supplied by Section 9.

The structure derivation originally omitted the factor \(z\) in the last term of the curvature formula (S4.1). Independent differentiation identified the required term \(-2z\ddot\theta\). The corrected identity is the one proved and used here; because \(0\le z<1\), the lower bound \(407/1024\) remains valid.

Check totals are implementation assertions, not numbers of independent theorems. No Lean code was compiled and no theorem is represented as kernel-verified.

### 11. Prior work and precise contribution boundaries

#### Established inversion and higher-moment methods

Abel pressure inversion and mass inversion through Jeans are established tools. Mamon and Boué [R1] derive inversion for specified velocity anisotropy and discuss dependence on radial extrapolation. Schödel, Merritt and Eckart [R2] distinguish complete radial proper-motion information from finite radial coverage and the latter's dependence on outer assumptions. Lazar and Bullock [R3] derive useful proper-motion mass estimators under explicit structural assumptions. The present nonparametric counterexamples do not contradict approximate estimators on additional prescribed model families.

Merrifield and Kent [R4] develop fourth-moment dynamical constraints and discuss broader uniqueness and conditioning questions for higher-moment information. Their discussion is not an exact prior statement of the finite-aperture Plummer problem proved here. Richardson and Fairbairn [R5] exhibit independent higher-order anisotropy freedom. Complete distribution-level isotropy, rather than merely zero second-order anisotropy, is essential to our fourth-order closure.

#### Closest stellar-identifiability comparisons

Kalda and Green [R6], Appendix C, give a general local isotropic conditional-second/fourth-moment uniqueness relation when their parameter \(\kappa\ne1\); Plummer, with \(\kappa=6/7\), is one example. Thus neither the slogan that fourth moments restore Plummer uniqueness nor local fourth-moment identifiability is claimed as new. Their input consists of intrinsic local conditional velocity moments, with density and potential initially unknown. Our input is instead an incomplete Abel projection, a fixed global tracer and an exactly specified exterior. Theorem S1 and the counterexample S3 isolate how the projected data fiber affects injectivity. The exception \(\kappa=1\) in [R6] is not an equivalence characterizing Gaussian distributions; we make no such assertion.

Finite noiseless stellar-moment ambiguity also has clear precedents. Magorrian [R8] studies black-hole-mass inference from finitely binned kinematic constraints using nonnegative distribution-function weights and gives noiseless examples with an allowed mass range. The present Theorem F is a different theorem with additional simultaneous quantifiers and physical constraints: arbitrary finitely many bounded linear fourth sensors, exact continuous baseline second data, locally independent finite interior masses, smooth strictly positive isotropic two-component models, and equality of the whole exterior phase space. The model classes differ, and no implication encompassing Magorrian's central-black-hole problem is asserted. Generic parameter counting and the mere possibility of finite-moment degeneracy are not new contributions.

GravSphere2 [R7] uses specified functional families, priors and individual-velocity likelihoods in higher-order stellar inference. Our sensor experiment is not its full observation model, and our results neither refute its mock-data findings nor determine its performance under its priors. Similarly, uniqueness from the complete stationary phase-space distribution in An et al. [R13] uses information beyond the second- and fourth-order projected moment profiles considered here.

#### Analytic continuation and instability

The geometric instability argument uses classical Jacobi orthogonality, Rodrigues identities, Bernstein-ellipse approximation and the growth rates of analytic kernels [R14]. Related geometric Hölder exponents for a different truncated integral operator appear in Alaifari, Defrise and Katsevich [R11]. Demanet and Townsend [R9] establish conditional analytic extrapolation rates with matching lower bounds, and Trefethen [R12] studies analytic-continuation conditioning. We do not claim a new general principle that analytic continuation is unstable.

Theorem G realizes a specific quantitative obstruction inside the same strictly positive physical stellar class as the exact rigidity theorem. Its critical ingredients are the precise fourth-response kernel, exact cancellation of its quadratic term between reflected models, different complex singularity locations for mass and fourth observations, and a finite-smoothness normalization preserving physical positivity. There is no matching upper estimate here, so the displayed exponent is an obstruction threshold, not an identified optimal rate.

#### Contribution and search limits

The candidate contribution is the proved combination of physical second-moment flexibility, injectivity on an entire specified second-data fiber, physical joint noninjectivity elsewhere in the same class, arbitrary finite-sensor baseline ambiguity, and a quantitative boundary to stable recovery. Each assertion has distinct quantifiers. None amounts to a necessary-and-sufficient classification of all data fibers or to a universal statement about real-galaxy inference.

The literature search did not locate an exact publicly posed open problem equivalent to all the present hypotheses; [R4] supplies a broader historical direction only. No worldwide priority certification or exhaustive literature/case search is asserted. Classical identities and methods retain their attribution.

### 12. Limits and next mathematical questions

The class in Part I assumes a globally exact Plummer tracer, full velocity isotropy, spherical regularity and a fixed continuous Plummer exterior. The negative results are genuine physical obstructions within this restrictive class and consequently rule out universal guarantees on any larger class containing it. They do not describe how typical these models are, whether a chosen prior excludes them, or whether their ambiguous mass changes are large at observationally relevant scales.

Theorem S1 concerns one entire second-data fiber; Theorem S3 concerns a different one. In S3, every neighborhood of the constructed baseline contains an indistinguishable pair, but the common fourth profile generally changes quadratically with the mass vector. It is not proved that the baseline's own complete second-and-fourth data preimage contains another model. Its matching radius is some finite radius supplied by the construction, and the stellar fraction must be sufficiently small. Neither condition may be replaced by an arbitrary preassigned value.

Theorem F gives a local neighborhood for each fixed finite sensor design, without a uniform lower bound on its size. Its deterministic adaptive extension is limited to finitely terminating bounded linear moment queries along the baseline transcript. Its risk statement applies to laws determined by that finite sensor vector, not to the full distribution of observed individual stellar velocities or to arbitrary randomized adaptive protocols.

Theorem G excludes exponents larger than its displayed geometric threshold at a fixed target and collar. The absence of every positive Hölder exponent is proved for the aperture-boundary mass, hence also for a uniform mass-profile norm reaching that boundary. It is not proved at every strictly interior target under a fixed geometric gap. Part I gives no matching upper modulus, sharp statistical rate, finite-star sample complexity or stable inversion algorithm for its fixed moment observation maps.

Strictly positive stationary distribution functions do not imply dynamical stability. Part I includes no empirical galaxy fit, instrument calibration, convolution/noise robustness theorem for individual stars, unknown-anisotropy analysis or tracer-error propagation. The later parts address full-velocity identification and local statistical recovery under explicit tail and observation assumptions. Uniform ambiguity amplitudes, a classification of all moment fibers, unknown anisotropy and tracer-error propagation remain unresolved.

### References and access record

- **[R1]** G. A. Mamon and G. Boué, *Kinematic deprojection and mass inversion of spherical systems of known velocity anisotropy*, MNRAS **401** (2010), 2433–2450. DOI: [10.1111/j.1365-2966.2009.15817.x](https://doi.org/10.1111/j.1365-2966.2009.15817.x). [Author manuscript](https://arxiv.org/pdf/0906.4971). See the sections on inversion and radial extrapolation.
- **[R2]** R. Schödel, D. Merritt and A. Eckart, *The nuclear star cluster of the Milky Way: proper motions and mass*, A&A **502** (2009), 91–111. DOI: [10.1051/0004-6361/200810922](https://doi.org/10.1051/0004-6361/200810922). [Author manuscript](https://arxiv.org/pdf/0902.3892). The complete author manuscript was accessible; relevant Sections 7.2–7.4 were read in the continuation. Journal-byte equivalence was not checked.
- **[R3]** A. Lazar and J. S. Bullock, *Accurate mass estimates from the proper motions of dispersion-supported galaxies*, MNRAS **493** (2020), 5825–5837. DOI: [10.1093/mnras/staa692](https://doi.org/10.1093/mnras/staa692). [Author manuscript](https://arxiv.org/pdf/1907.08841). Projection formulas and assumptions were read in the retained record.
- **[R4]** M. R. Merrifield and S. M. Kent, *Fourth moments and the dynamics of spherical systems*, AJ **99** (1990), 1548–1557. DOI: [10.1086/115438](https://doi.org/10.1086/115438). [Original journal scan](https://adsabs.harvard.edu/pdf/1990AJ.....99.1548M). Parsed full text through conclusions and references was read; not every OCR formula was visually verified. Section VI is a broad open direction, not the exact present proposition.
- **[R5]** T. Richardson and M. Fairbairn, *Analytical solutions to the mass-anisotropy degeneracy with higher order Jeans analysis: a general method*, MNRAS **432** (2013), 3361–3380. DOI: [10.1093/mnras/stt686](https://doi.org/10.1093/mnras/stt686). [Author manuscript](https://arxiv.org/pdf/1207.1709). Higher-order closure and anisotropy sections were read in the retained record.
- **[R6]** T. Kalda and G. M. Green, *Determining the Milky Way gravitational potential without selection functions*, ApJL **1002** (2026), L47. DOI: [10.3847/2041-8213/ae626c](https://doi.org/10.3847/2041-8213/ae626c). [Author version v2](https://arxiv.org/html/2512.02115v2). Appendix C and version metadata were read; the general local result, not only its Plummer example, is used in the comparison.
- **[R7]** A. Bañares-Hernández, J. I. Read and M. P. Júlio, *GravSphere2: A higher order Jeans method for mass modeling spherical stellar systems*, A&A **705** (2026), A212. DOI: [10.1051/0004-6361/202557195](https://doi.org/10.1051/0004-6361/202557195). [Author version v3](https://arxiv.org/html/2509.24103v3). Observation model, Sections 2.1–2.3, relevant tests and conclusions were read.
- **[R8]** J. Magorrian, *Constraining black hole masses from stellar kinematics by summing over all possible distribution functions*, MNRAS **373** (2006), 425–434. DOI: [10.1111/j.1365-2966.2006.11054.x](https://doi.org/10.1111/j.1365-2966.2006.11054.x). [Author manuscript](https://arxiv.org/html/astro-ph/0609238v1). Sections 1–4 and finite noiseless observation examples were read.
- **[R9]** L. Demanet and A. Townsend, *Stable extrapolation of analytic functions*, [author manuscript](https://math.mit.edu/sites/icg-old/papers/stable-extrapolation.pdf), [arXiv:1605.09601](https://arxiv.org/abs/1605.09601), 2016. Setup, Theorem 2 and Proposition 3 were read. This record cites the verified manuscript, not unverified journal-version metadata.
- **[R10]** NIST Digital Library of Mathematical Functions, [Section 19.12: Asymptotic Approximations](https://dlmf.nist.gov/19.12). Complementary-parameter expansions of the complete elliptic integrals were read and the logarithmic coefficients used in (F3) were checked independently.
- **[R11]** R. Alaifari, M. Defrise and A. Katsevich, *Stability estimates for the regularized inversion of the truncated Hilbert transform*, Inverse Problems **32** (2016), 065005. DOI: [10.1088/0266-5611/32/6/065005](https://doi.org/10.1088/0266-5611/32/6/065005). [Author version](https://arxiv.org/html/1507.01141v2). Operator setting and Section 3.1 were read; the operator is distinct from ours.
- **[R12]** L. N. Trefethen, *Quantifying the ill-conditioning of analytic continuation*, BIT Numerical Mathematics **60** (2020), 901–915. DOI: [10.1007/s10543-020-00802-7](https://doi.org/10.1007/s10543-020-00802-7). Publisher introduction and conditional-stability framework were read.
- **[R13]** J. An, A. P. Naik, N. W. Evans and C. Burrage, *Charting galactic accelerations: when and how to extract a unique potential from the distribution function*, MNRAS **506** (2021), 5721–5730. DOI: [10.1093/mnras/stab2049](https://doi.org/10.1093/mnras/stab2049). [Author manuscript](https://arxiv.org/abs/2106.05981). The full local-distribution uniqueness condition and relevant conclusion were read.
- **[R14]** NIST Digital Library of Mathematical Functions, [Section 18.3: Definitions](https://dlmf.nist.gov/18.3) and [Section 18.5: Explicit Representations](https://dlmf.nist.gov/18.5). Classical Jacobi normalization, orthogonality and Rodrigues formulas were checked.


---

## Part II. Complete velocity laws, exact wing inversion and moment certificates

### 1. Model and observed laws

Use squared radii \(u=r^2\), \(x=R^2\). Let
\[
 \nu(u)=(1+u)^{-5/2},\qquad
 \psi(u)=\frac12\int_u^\infty m(s)\,ds,\qquad
 m(u)>0.
\]
Assume \(m\in C^1([0,\infty))\), the integral is finite, and there is a common fixed \(B>A>0\) such that
\[
 m(u)=(1+u)^{-3/2}\quad(u\ge B).
\]
Thus \(\psi\) is strictly decreasing, finite, and agrees with the Plummer potential beyond \(B\). The enclosed mass is \(M(r)=r^3m(r^2)\).

Let \(f(E)\) denote the *number* distribution function of the tracer, not its stellar-mass normalization. The completely isotropic distribution \(f(\psi(u)-|v|^2/2)\) realizes \(\nu(u)\), is zero at nonpositive energy, and is positive at all sufficiently small positive energies. The baseline's stronger strict positivity at every accessible energy implies this assumption.

The unnormalized projected density of a single velocity component is
\[
 {\cal L}(x,w)
 =2\pi\int_x^\infty\frac{1}{\sqrt{u-x}}
       \int_0^{(\psi(u)-w^2/2)_+} f(E)\,dE\,du.                 \tag{I1}
\]
It integrates in \(w\) to
\[
 \Sigma(x)=({\cal B}\nu)(x)=\frac43(1+x)^{-2}.
\]
Hence the conditional LOS velocity density is \(p_x(w)={\cal L}(x,w)/\Sigma(x)\). The same formulas apply to any fixed unit velocity component under complete isotropy. Equal second and fourth projected moments do not imply equality of these densities.

The observation experiment used below consists of an observed squared projected radius \(X\), whose known density is positive almost everywhere on \((0,A)\), and one noisy velocity
\[
 Y=W+\varepsilon_X.
\]
Conditional on \(X=x\), \(W\) has law \(p_x\), and \(\varepsilon_x\) is independent of \(W\) with a known probability law \(K_x\). No moment or global nonvanishing-Fourier-transform assumption is imposed on \(K_x\). This is an identifiability statement about the complete joint law of \((X,Y)\), not a finite-sample estimation result.

### 2. Exact support and global identifiability

#### Proposition I1. Escape support

For every \(x\ge0\), the support of the true conditional velocity law is exactly
\[
 [-V(x),V(x)],\qquad V(x)=\sqrt{2\psi(x)}.                    \tag{I2}
\]

**Proof.** If \(|w|\ge V(x)\), monotonicity gives
\(\psi(u)-w^2/2\le0\) for all \(u\ge x\), so (I1) is zero. If \(|w|< V(x)\), continuity gives a nonempty interval \(x< u< x+h\) on which \(\psi(u)-w^2/2>e>0\). Positivity of \(f\) near zero gives a strictly positive inner integral throughout that interval. Its Abel weight is positive and integrable, so \({\cal L}(x,w)>0\). Every open subinterval inside the stated support has positive probability. The endpoints belong to the support by closure. \(\square\)

Only positivity arbitrarily near zero binding energy is needed. Without it, an energy cutoff can move the observed edge below the gravitational escape speed.

#### Lemma I2. Known additive noise preserves identification of compactly supported laws

Let \(P_1,P_2\) be compactly supported probability laws on the real line, and let \(K\) be any probability law. Then
\[
 P_1*K=P_2*K\quad\Longrightarrow\quad P_1=P_2.               \tag{I3}
\]

**Proof.** The characteristic function of \(K\) is continuous and equals one at zero; it is therefore nonzero on some open neighborhood of zero. Equality of the convolutions makes the characteristic functions of \(P_1,P_2\) agree on that neighborhood. Compact support extends both characteristic functions to entire functions of the complex Fourier argument: on any bounded complex set, the exponential series is uniformly dominated on the common compact support. The analytic identity theorem makes the two entire functions equal everywhere. Uniqueness of characteristic functions gives \(P_1=P_2\). \(\square\)

This lemma is not a stable-deconvolution theorem. A known error law can make recovery arbitrarily ill-conditioned even though exact identification survives.

#### Theorem I3. Finite-aperture complete velocity laws determine the global mass in the matched-exterior class

Let two models satisfy Section 1 with the same \(A,B,\nu\), exterior mass, radius-selection law, and known conditional velocity-error kernels. If their complete observed joint laws of \((X,Y)\) agree, then
\[
 m_1=m_2,\quad \psi_1=\psi_2,\quad M_1=M_2
\]
on their entire physical domains.

**Proof.**

1. Equality of the joint laws and the common radius-selection density give equality of the conditional convolved velocity laws for almost every \(x\in(0,A)\). Apply Lemma I2 separately at each such \(x\). Each true velocity law is compactly supported by Proposition I1. Thus the true conditional velocity laws agree for almost every such \(x\).

2. Their supports agree. Proposition I1 gives \(\psi_1(x)=\psi_2(x)\) almost everywhere on \((0,A)\). Both potentials are continuous, so equality holds everywhere on that interval. Differentiation yields \(m_1=m_2\) there.

3. Write the genuine second pressures as
\[
 q_i(u)=\frac12\int_u^\infty \nu(s)m_i(s)\,ds,\qquad
 H=q_1-q_2,\qquad F={\cal B}H.
\]
The common exterior makes \(H\) compactly supported in \([0,B]\). Equality of the true velocity laws gives equality of their finite second moments almost everywhere on the aperture. The common \(\Sigma\) therefore gives \(F=0\) almost everywhere there. Continuity of the Abel transform upgrades this to \(F=0\) on \([0,A)\).

4. On \((0,A)\), \(H'=-\nu(m_1-m_2)/2=0\), so \(H\) is constant. The baseline manuscript's Abel inversion, or its direct double-Abel proof, gives
\[
 \widetilde H(u)=-\frac1{2\pi}\int_A^B
                    F(y)(y-u)^{-3/2}\,dy,\qquad u< A.        \tag{I4}
\]
This agrees with \(H\) on the aperture, is real analytic for all \(u< A\), and tends to zero as \(u\to-\infty\). Since it is constant on the nonempty open interval \((0,A)\), real-analytic uniqueness makes it constant on \((-\infty,A)\). Its limit at negative infinity makes that constant zero.

5. To conclude globally, put \(u=-L\), expand the kernel for \(L>B\), and use uniform convergence:
\[
 0=\int_A^B F(y)(y+L)^{-3/2}\,dy
 \quad\Longrightarrow\quad
 \int_A^B y^nF(y)\,dy=0\quad(n=0,1,\ldots).
\]
Since \(F\) is continuous and polynomials approximate it uniformly on \([A,B]\), these identities imply \(\int F^2=0\), hence \(F=0\). Abel inversion gives \(H=0\) globally. Finally \(H'=-\nu(m_1-m_2)/2\) and \(\nu>0\) imply \(m_1=m_2\) globally. The potential and mass formulas finish the proof. \(\square\)

The proof uses only true second moments *after* recovery of the complete velocity law. It does not take moments of a noisy law whose errors may have infinite variance.

This theorem applies to the two positive equilibria of the baseline Theorem S3: whenever their masses differ, their complete LOS laws must differ, even though their continuous second and fourth projected profiles coincide. Their laws after any common known independent velocity noise must likewise differ. No quantitative separation lower bound is asserted here.

### 3. The common low-energy law

Set
\[
 E_B=\psi(B)=(1+B)^{-1/2},\qquad
 c=\frac{32\sqrt2}{7\pi^2}.
\]
Every isotropic number DF in Section 1 satisfies the following equality in the Lebesgue almost-everywhere sense on the low-energy interval.
\[
 f(E)=cE^{7/2}\qquad(\text{a.e. }0< E\le E_B).                           \tag{I5}
\]

Indeed, at potentials \(0<\psi\le E_B\), the exterior relations give
\[
 Q(\psi):=\nu(\psi^{-1}(\psi))=\psi^5.
\]
Here the notation means the spatial tracer density expressed as a function of potential; equivalently one may write \(Q(s)=\nu(U(s))\), where \(U\) is the inverse of \(u\mapsto\psi(u)\). The isotropic density formula is
\[
 Q(s)=4\pi\sqrt2\int_0^s f(E)\sqrt{s-E}\,dE.                \tag{I6}
\]
For \(f(E)=cE^{7/2}\), its right side is
\[
 4\pi\sqrt2\,c\,s^5 B(9/2,3/2)=s^5,
 \qquad B(9/2,3/2)=7\pi/256.
\]
Here is the uniqueness argument for measurable distribution functions. For each \(0<t<E_B\), (I6) at a larger potential makes the nonnegative \(f\) integrable on \((0,t)\). Write \(g(E)=f(E)-cE^{7/2}\). Multiply the zero difference in (I6) by \((t-s)^{-1/2}\) and integrate in \(s\) from zero to \(t\). The inner kernel integrates to \(B(3/2,1/2)(t-E)=(\pi/2)(t-E)\), so the same computation with \(|g|\) justifies Fubini. Thus \(\int_0^t(t-E)g(E)\,dE=0\) for every such \(t\). Differentiating twice gives \(g=0\) almost everywhere. Values on null sets, including the endpoint, are undetermined. We use the continuous representative on this interval whenever a pointwise formula is convenient. The stellar-mass DF has the additional factor \(\eta\,3/(4\pi)\); using that normalization in a number-conditional law without dividing it out would give a wrong coefficient.

### 4. A single projected velocity wing determines a local potential segment

Fix \(x\). Proposition I1 determines \(\psi(x)\) from the support. For
\[
 0< z<\min(E_B,\psi(x)),
\]
let \(y(z)\) be the unique solution of
\[
 \psi(x)-\psi(x+y(z))=z,\qquad v(z)=\sqrt{y(z)},
\]
and define the measured, unnormalized wing
\[
 T_x(z)={\cal L}\!\left(x,\sqrt{2(\psi(x)-z)}\right).
\]

#### Theorem I4. Exact wing inversion

One has
\[
 T_x(z)=4\pi c\int_0^z(z-s)^{7/2}v(s)\,ds,                 \tag{I7}
\]
and therefore
\[
 v(z)=\frac1{120\sqrt2}\frac{d}{dz}
            \int_0^z\frac{T_x^{(4)}(s)}{\sqrt{z-s}}\,ds.   \tag{I8}
\]
Consequently that single velocity wing determines \(y(z)\), the potential on the corresponding segment through
\[
 \psi(x+y(z))=\psi(x)-z,
\]
and its local mass coefficient through
\[
 m(x+y(z))=\frac2{y'(z)}.                                 \tag{I9}
\]

**Proof.** Put \(\zeta(y)=\psi(x)-\psi(x+y)\). In the wing under consideration, every energy in the integrand is at most \(z< E_B\), so (I5) gives the exact inner energy integral for every upper limit, independently of the representative. Formula (I1) is
\[
 2\pi\int_0^{y(z)}y^{-1/2}
       \int_0^{z-\zeta(y)}f(E)\,dE\,dy.
\]
Change from \(y\) to \(s=\zeta(y)\), using \(y^{-1/2}dy=2\,dv\). Integrating by parts, whose endpoint terms vanish at \(s=0,z\), gives
\[
 4\pi\int_0^z f(z-s)v(s)\,ds.
\]
This proves (I7). Four differentiations are justified by the integrable exponent \(-1/2\) reached after the fourth differentiation and by vanishing boundary terms at the preceding stages:
\[
 T_x^{(4)}(z)
 =4\pi c\,\frac{105}{16}
       \int_0^z(z-s)^{-1/2}v(s)\,ds.
\]
Compose once more with the forward Abel integral, use its beta integral \(\pi\), and differentiate. The resulting coefficient is
\[
 4\pi^2c\,105/16=120\sqrt2.
\]
This is (I8). Strict positivity of \(m\) makes \(y\) differentiable and \(\zeta'(y)=m(x+y)/2\), giving (I9). \(\square\)

This is exact local tomography from one projected line of sight under a *known low-energy distribution law*. It is not generic tomography under an unknown distribution function, and the differentiation in (I8) gives no noise-stability guarantee.

### 5. Uniform edge coefficient and mass without differentiating the support curve

Let \(I\subseteq[0,A]\) be a fixed compact target interval. Assume a class of models satisfies, with common constants,
\[
 0< v_-\le V(x)\le v_+,\qquad
 0< m_-\le m(u)\le m_+,\qquad |m'(u)|\le L                \tag{I10}
\]
for \(x\in I\) and \(u\in[x,x+h_0]\). The common Plummer exterior remains fixed. Write
\[
 \Sigma_+=\max_{x\in I}\Sigma(x).
\]
Choose a fixed
\[
 0<\delta\le \min\{E_B,m_-h_0/2,v_-^2/4\}.                \tag{I11}
\]

#### Theorem I5. Uniform wing remainder

For \(x\in I\) and
\[
 \Delta=\psi(x)-w^2/2\in(0,\delta],
\]
one has
\[
 p_x(w)=\frac{\Delta^5}{\Sigma(x)\sqrt{m(x)}}(1+e_x(\Delta)),
 \qquad
 |e_x(\Delta)|\le C\Delta,\qquad C=\frac{L}{4m_-^2}.       \tag{I12}
\]

**Proof.** Since \(\Delta\le E_B\), the local velocity integral is exactly
\[
 2\pi\int_0^{(\psi(u)-w^2/2)_+}f(E)\,dE
 =K_0(\psi(u)-w^2/2)_+^{9/2},
 \qquad K_0=\frac{128\sqrt2}{63\pi}.
\]
The support in \(u=x+y\) lies within \(0\le y\le h_0\), by (I11) and the lower mass bound. Put
\[
 \zeta=\psi(x)-\psi(x+y),\qquad
 \bar m_y=\frac1y\int_0^y m(x+s)\,ds=\frac{2\zeta}{y}.
\]
The transformed Abel kernel relative to the constant-\(m(x)\) kernel has ratio
\[
 r(\zeta)
 =\frac{2}{m(x+y)\sqrt y}
       \bigg/\left(\sqrt{\frac2{m(x)}}\zeta^{-1/2}\right)
 =\frac{\sqrt{m(x)\bar m_y}}{m(x+y)}.                     \tag{I13}
\]
The derivative bound gives
\[
 |m(x+y)-m(x)|\le Ly,\qquad
 |\bar m_y-m(x)|\le Ly/2.
\]
Also
\[
 |\sqrt{m(x)\bar m_y}-m(x)|
 =\frac{m(x)|\bar m_y-m(x)|}
        {\sqrt{m(x)\bar m_y}+m(x)}
 \le Ly/2.
\]
Therefore
\[
 |r(\zeta)-1|
 \le\frac{3Ly}{2m_-}
 \le\frac{3L\zeta}{m_-^2}.                              \tag{I14}
\]
The constant-kernel integral is
\[
 K_0\sqrt{\frac2{m(x)}}\Delta^5B(1/2,11/2)
 =\frac{\Delta^5}{\sqrt{m(x)}},
 \qquad B(1/2,11/2)=63\pi/256.
\]
Under its normalized beta weight, the mean of \(\zeta\) is \(\Delta/12\). Averaging (I14) thus bounds the relative remainder by
\(L\Delta/(4m_-^2)\). Divide by \(\Sigma(x)\). \(\square\)

In particular, at a single \(x\),
\[
 \lim_{|w|\uparrow V(x)}
 \frac{p_x(w)}{(\psi(x)-w^2/2)^5}
 =\frac1{\Sigma(x)\sqrt{m(x)}}.                           \tag{I15}
\]
Since \(V(x)\) identifies \(\psi(x)\), this coefficient identifies \(m(x)\) directly. It does not require numerical differentiation of \(x\mapsto V(x)\).

### 6. Explicit high-moment remainder

For integers \(k\ge0\), set
\[
 \mu_{2k}(x)=\int w^{2k}p_x(w)\,dw,\qquad
 c_k=\frac1{32}B(k+1/2,6)
 =\frac{120\Gamma(k+1/2)}{32\Gamma(k+13/2)}.              \tag{I16}
\]
Thus \(c_0=16/693\). Define
\[
 \rho=1-\frac{2\delta}{v_+^2}\in(0,1),\qquad
 D=\frac{\Sigma_+\sqrt{m_+}}{v_-^{11}}+c_0,
\]
and
\[
 \epsilon_k=\frac{3Cv_+^2}{k+13/2}
                   +\frac{D\rho^k}{c_k}.               \tag{I17}
\]

#### Theorem I6. Moment certificates

Uniformly for \(x\in I\),
\[
 \left|
 \frac{\mu_{2k}(x)}
      {c_k V(x)^{2k+11}/(\Sigma(x)\sqrt{m(x)})}
 -1\right|\le\epsilon_k.                                \tag{I18}
\]
In particular, \(\epsilon_k=O(k^{-1})\) as \(k\to\infty\).

**Proof.** Define a reference density, not assumed to have unit mass,
\[
 p_x^0(w)=
 \frac{(V(x)^2-w^2)_+^5}{32\Sigma(x)\sqrt{m(x)}}.
\]
A beta substitution \(s=w^2/V^2\) gives its exact moments
\[
 \mu^0_{2k}
 =c_k\frac{V^{2k+11}}{\Sigma\sqrt m}.                    \tag{I19}
\]
On the two edge regions with \(0\le\Delta\le\delta\), Theorem I5 bounds the integrated absolute difference by
\[
 C\int |w|^{2k}p_x^0(w)\Delta\,dw
 =\mu^0_{2k}\,
    \frac{3CV^2}{k+13/2}.                               \tag{I20}
\]
Here extending the nonnegative error majorant from the edge to the whole support only increases the bound, and the beta identity used is
\[
 \frac{\int w^{2k}(V^2-w^2)^6\,dw}
      {\int w^{2k}(V^2-w^2)^5\,dw}
 =\frac{6V^2}{k+13/2}.
\]
On the complementary central region,
\[
 |w|^{2k}\le (V^2-2\delta)^k.
\]
The true density has mass one, and the reference density has total mass
\(c_0V^{11}/(\Sigma\sqrt m)\). Consequently the central-region absolute difference is at most
\[
 (V^2-2\delta)^k
 \left(1+\frac{c_0V^{11}}{\Sigma\sqrt m}\right).
\]
Dividing by (I19), using (I10), and combining with (I20) proves (I18).

Finally \(1/c_k\) is a degree-six polynomial times \(32/120\), so
\(\rho^k/c_k=O(k^6\rho^k)=O(k^{-1})\). The first term in (I17) is already \(O(k^{-1})\). \(\square\)

The physical shape bounds in (I10) are essential for a *uniform* certificate and do not follow from the abstract condition \(m>0\) alone. They are, however, automatic on fixed annuli \(0< a< A\) in the original two-component physical class when the stellar fraction \(\eta>0\), total mass one, and both nonnegative isotropic distribution functions are retained: Lemma ST1 in Part III and Section N2 in Part IV derive uniform positive mass/potential bounds and a first-derivative bound from those assumptions. Thus (I10) imposes no additional smoothness ball in that original positive-radius scope. An interval reaching the center requires separately verified uniform center bounds.

### 7. Two high moments recover potential and mass with different deterministic errors

Define the exact beta-normalized moments
\[
 N_k(x)=\frac{\mu_{2k}(x)}{c_k}.
\]
For \(k\) large enough that \(\epsilon_k,\epsilon_{2k}<1\), put
\[
 r_j=-\log(1-\epsilon_j)\quad(j=k,2k),\qquad
 a_k=\frac{r_k+r_{2k}}{2k},\qquad
 b_k=2\big((2k+11)a_k+r_k\big).                          \tag{I21}
\]
From two exact even moments of orders \(2k\) and \(4k\), set
\[
 \widehat\theta_k(x)=\frac{\log N_{2k}(x)-\log N_k(x)}{2k},
 \qquad
 \widehat\psi_k(x)=\tfrac12\exp(2\widehat\theta_k(x)),
                                                                    \tag{I22}
\]
and
\[
 \widehat m_k(x)=
 \exp\left\{2\left((2k+11)\widehat\theta_k(x)
                     -\log\Sigma(x)-\log N_k(x)\right)\right\}.       \tag{I23}
\]

#### Theorem I7. Explicit reconstruction intervals and ambiguity contraction

For every model in the uniform class and every \(x\in I\),
\[
 |\widehat\theta_k-\log V|\le a_k,\qquad
 |\log(\widehat\psi_k/\psi)|\le2a_k,\qquad
 |\log(\widehat m_k/m)|\le b_k.                           \tag{I24}
\]
Thus the relative potential error is \(O(k^{-2})\), and the relative mass-coefficient error is \(O(k^{-1})\), uniformly on \(I\).

If two models have equal \(2k\)-th and \(4k\)-th projected conditional moments at \(x\), then
\[
 |\log(\psi_1(x)/\psi_2(x))|\le4a_k,\qquad
 |\log(m_1(x)/m_2(x))|\le2b_k.                           \tag{I25}
\]
For \(r=\sqrt x>0\), the same relative bound holds for \(M_1(r)/M_2(r)\).

**Proof.** From (I18),
\[
 \log N_j=(2j+11)\log V-\log\Sigma-\tfrac12\log m+e_j,
 \qquad |e_j|\le r_j.
\]
Subtract the \(j=k\) equation from the \(j=2k\) equation. This gives the first bound in (I24); the potential bound follows from \(\psi=V^2/2\). Substitute back into the \(j=k\) equation:
\[
 \log(\widehat m_k/m)
 =2\big((2k+11)(\widehat\theta_k-\log V)-e_k\big),
\]
which gives its bound. Since \(\epsilon_j=O(j^{-1})\), one has
\(a_k=O(k^{-2})\) and \(b_k=O(k^{-1})\).
Two models with the same two moments produce the same estimates, so the triangle inequality gives (I25). \(\square\)

These statements concern exact moments with increasing orders. They do not assert that every fixed finite moment list is injective, that the displayed orders are minimax optimal, or that empirical moments attain these deterministic errors at a comparable sample cost. In particular, they do not contradict the baseline's exact second/fourth ambiguities or its fourth-profile instability.

If the two high-order *profiles* agree throughout \(I\), the bounds hold uniformly throughout \(I\), including an aperture boundary contained in \(I\), provided the common local shape bounds extend to its right as stipulated in (I10). This is additional observation information, not an improvement of a fixed-fourth-moment inverse.

### 8. Mathematical checks and unresolved questions

For a locally constant mass coefficient \(m\), the wing is exactly \(T_x(z)=z^5/\sqrt m\) while the low-energy formula applies; substituting this into (I8) returns \(v(z)=\sqrt{2z/m}\), checking its coefficient.

A proof that second, fourth, and sixth profiles jointly identify every model in the full baseline class has not been obtained. It must not be inferred from Theorem I7 or from compact-support moment determinacy. Nor is noninjectivity for every finite continuous even-moment list proved here.

The following claims remain outside this section:

- a universal ambiguity amplitude without a specified uniform physical class;
- an optimal statistical rate or an optimal deterministic modulus;
- an unknown velocity-error distribution or unknown radius-selection function;
- unknown anisotropy, an uncertain tracer profile, or dynamical stability;
- a claim that the observed low-order moment counterexamples also have identical full LOS laws;

The complete-law injectivity and the quantitative high-moment information bounds are separate from the question of whether any practical stellar sample can estimate very high-order moments reliably.

---

## Part III. Physical uniformity, quantile recovery and a likelihood lower bound

### 1. Scope and notation

Fix \(0< a< A< B\) and \(0<\eta<1\). The endpoint \(a=A\) can instead be handled as a single target; the interval formulation below assumes \(a< A\).

We consider the original regular spherical, completely isotropic, two-component physical model class:

- The tracer number density is \(\nu(u)=(1+u)^{-5/2}\), where \(u=r^2\).
- The stellar mass density is \(\eta C\nu\), \(C=3/(4\pi)\).
- Stellar and dark distribution functions are nonnegative functions of binding energy, and are strictly positive on accessible bound energies in the inherited class.
- The total mass is one.
- Outside \(u\ge B\), the potential and tracer equal the Plummer exterior, so \(\psi(u)=(1+u)^{-1/2}\).
- \(\psi'=-m/2\), \(M(r)=r^3m(r^2)\), and both components form a stationary Vlasov–Poisson equilibrium.

Regularity sufficient for the inherited Eddington construction is assumed. No additional uniform \(C^2\) or higher norm bound on \(m\) is imposed in the theorem below.

Write
\[
 \Sigma(x)=\frac43(1+x)^{-2},\qquad x=R^2,\qquad W=V_{\rm los}^2/2.
\]
The observations are independent individual stars drawn with the fixed tracer selection \(X\le A\). Their exact projected squared radii and signed line-of-sight velocities are observed. The distribution of \(X\) is known and independent of the gravitational model:
\[
 w_A(x)=\frac{1+A}{A}(1+x)^{-2}\mathbf1_{[0,A]}(x).       \tag{ST1}
\]
Thus this is a genuine random \((X,V)\) experiment, rather than repeated noisy measurements of finitely many moments.

The assertion below is an achievable upper rate. It is not a matching physical minimax theorem. Section 9 gives a separate genuine physical lower bound, which is weaker and does not close that gap.

### 2. Physical positivity supplies the required uniform regularity

#### Lemma ST1

For every model in the class and every \(u>0\),
\[
 \eta(1+u)^{-3/2}\le m(u)\le u^{-3/2},\qquad
 -\frac{3m(u)}{2u}\le m'(u)\le0,                         \tag{ST2}
\]
and
\[
 \eta(1+u)^{-1/2}\le\psi(u)\le u^{-1/2}.                 \tag{ST3}
\]

**Proof.** Each isotropic component has density
\[
 D_j(\Psi)=4\pi\sqrt2\int_0^\Psi f_j(E)(\Psi-E)^{1/2}\,dE.
\]
For nonnegative \(f_j\) this is nondecreasing in \(\Psi\). Since \(\psi\) is decreasing with radius, the total density is nonincreasing with radius. Consequently the density at \(r\) does not exceed its average inside \(r\):
\[
 4\pi D_{\rm tot}(r^2)\le3M(r)/r^3=3m(r^2).
\]
The identity \(4\pi D=3m+2um'\) and \(D\ge0\) give both derivative inequalities in (ST2). The total mass bound gives \(M(r)\le1\) and hence \(m(u)\le u^{-3/2}\). The stellar density alone contributes \(\eta M_0(r)\), giving the lower bound for \(m\). Integrate
\(\Psi(r)=\int_r^\infty M(s)s^{-2}\,ds\) to obtain (ST3). \(\square\)

In particular on the enlarged interval \([a/2,A+1]\) we may fix
\[
 \mu=\eta(A+2)^{-3/2},\quad
 U=(a/2)^{-3/2},\quad L=3U/a,
\]
so that \(\mu\le m\le U\) and \(|m'|\le L\). On \(x\in[a/2,A]\),
\[
 \ell_\psi=\eta(1+A)^{-1/2}\le\psi(x)\le
 U_\psi=(a/2)^{-1/2}.
\]
All these bounds hold uniformly over the full physical class.

The use of both-component isotropy is material. It is not valid for arbitrary spherical densities with unconstrained anisotropic distribution functions.

### 3. A uniform sixth-order conditional tail

Set \(\psi_B=(1+B)^{-1/2}\). Exterior agreement and Eddington inversion fix the normalized tracer distribution at low energy:
\[
 f_\nu(E)=\frac{32\sqrt2}{7\pi^2}E^{7/2},
 \qquad0< E\le\psi_B.                                  \tag{ST4}
\]
This is the tracer DF whose spatial integral in velocity is \(\nu\), without the stellar multiplier \(\eta C\).

Let \(g_x(v)\) be the conditional density of \(V_{\rm los}\) at \(X=x\). Integrating the two transverse velocity coordinates gives
\[
 g_x(v)=\frac{128\sqrt2}{63\pi\Sigma(x)}
 \int_x^\infty
 \frac{[\psi(u)-v^2/2]_+^{9/2}}{\sqrt{u-x}}\,du          \tag{ST5}
\]
whenever \(s=\psi(x)-v^2/2\) satisfies \(0< s\le\psi_B\). Only energies at most \(s\) are then sampled, so (ST5) does not assume the high-energy DF is Plummer.

#### Lemma ST2

There exist \(s_0>0\) and \(K<\infty\) depending only on \(a,A,B,\eta\) such that, uniformly in all models, \(x\in[a/2,A]\), and \(0< s\le s_0\),
\[
 T_x(s):=\Pr(W>\psi(x)-s\mid X=x)
 =c_xs^6[1+\epsilon_x(s)],\qquad
 0\le\epsilon_x(s)\le Ks,                              \tag{ST6}
\]
where
\[
 c_x=\frac{1}{3\sqrt2\,\Sigma(x)\sqrt{m(x)\psi(x)}}.       \tag{ST7}
\]
Moreover \(c_x\) is bounded above and away from zero and is uniformly Lipschitz in \(x\).

**Proof.** Choose
\[
 s_0\le\min\{\psi_B,\mu/4,\ell_\psi/2\}.
\]
For \(z=\psi(x)-\psi(u)\le s_0\), write \(t=u-x\). Since \(m\ge\mu\) until \(u=x+1\), the inverse exists before \(x+1\) and satisfies \(t\le2z/\mu\).
Put
\[
 \bar m=\frac1t\int_x^{x+t}m(v)\,dv=\frac{2z}{t}.
\]
The Abel change-of-variable factor is
\[
 Q_x(z)=\frac{2}{m(x+t)\sqrt t}.
\]
Because \(m\) is decreasing,
\[
 1\le
 \frac{Q_x(z)}{\sqrt{2/m(x)}z^{-1/2}}
 =\frac{\sqrt{m(x)\bar m}}{m(x+t)}
 \le\frac{m(x)}{m(x+t)}
 \le1+\frac{2L}{\mu^2}z.                              \tag{ST8}
\]
Substitute into (ST5). The elementary beta integral
\[
 B(1/2,11/2)=63\pi/256
\]
makes the leading constant cancel exactly:
\[
 \frac{s^5}{\Sigma(x)\sqrt{m(x)}}
 \le g_x\!\left(\sqrt{2(\psi(x)-s)}\right)
 \le\frac{s^5}{\Sigma(x)\sqrt{m(x)}}(1+D s),
 \qquad D=2L/\mu^2.                                   \tag{ST9}
\]
The conditional density is even. Change variables from \(v\) to \(s\) to get
\[
 T_x(s)=\sqrt2\int_0^s
  \frac{g_x(\sqrt{2(\psi(x)-t)})}{\sqrt{\psi(x)-t}}\,dt.
\]
For \(t\le s\le s_0\le\ell_\psi/2\),
\[
 1\le \sqrt{\frac{\psi(x)}{\psi(x)-t}}
 \le1+2t/\ell_\psi.
\]
Integrating \(t^5\) gives (ST7) and a remainder bounded by
\[
 K=D+2/\ell_\psi+2D s_0/\ell_\psi.
\]
Uniform upper/lower bounds follow from (ST2)–(ST3) and the known \(\Sigma\). Finally
\[
 \frac{c_x'}{c_x}=
 -\frac{\Sigma'(x)}{\Sigma(x)}
 -\frac12\left(\frac{m'(x)}{m(x)}
                 +\frac{\psi'(x)}{\psi(x)}\right)
\]
is bounded on \([a/2,A]\) by the already fixed constants. \(\square\)

The conditional density has fifth-order vanishing, while the tail probability has sixth-order vanishing. Interchanging these exponents would give incorrect rates.

An immediate exact identification formula is
\[
 m(x)=\frac{1}{18\,\Sigma(x)^2\,\psi(x)\,c_x^2}.         \tag{ST10}
\]
The potential is the upper endpoint of \(W\) and \(c_x\) is its sixth-order tail coefficient. Formula (ST10) recovers acceleration/mass without differentiating a fitted potential.

**Prior-art boundary.** The fifth-order projected tail in the Plummer special case is classical: Dejonghe (1987), MNRAS 224, 13–39, §3.6 and Appendix C. The candidate extension here concerns arbitrary inner mass models in the same exterior-calibrated class, the direct mass coefficient, automatically uniform physical constants and the random-design recovery theorem. No originality is claimed for the Plummer exponent or elementary beta integration.

### 4. Two intermediate tail quantiles

Let \(q_x(p)\) be the \((1-p)\)-quantile of \(W\) conditional on \(X=x\). From (ST6), uniformly for small \(p\),
\[
 q_x(p)=\psi(x)-c_x^{-1/6}p^{1/6}+e_x(p),\qquad
 0\le e_x(p)\le K_qp^{1/3}.                            \tag{ST11}
\]
Indeed, if \(s\) solves \(T_x(s)=p\) and \(h_x=(p/c_x)^{1/6}\), then
\[
 h_x=s(1+\epsilon_x(s))^{1/6},\qquad
 0\le h_x-s\le (K/6)h_x^2.
\]
The uniform bounds for \(c_x\) provide \(K_q\).

Fix \(x_0\in[a,A]\) and a one-sided radial bin
\[
 I_{x_0,b}=[x_0-b,x_0],\qquad0< b\le a/2.
\]
Let \(q_I(p)\) be the conditional quantile given \(X\in I\). A mixture quantile lies between the infimum and supremum of its component quantiles. Since \(\psi\) and \(c^{-1/6}\) are uniformly Lipschitz,
\[
 q_I(p)=\psi(x_0)-c_{x_0}^{-1/6}p^{1/6}
                  +O(p^{1/3}+b),                    \tag{ST12}
\]
with uniform constants. All stars in the bin need not share the same potential.

Take \(p=h^6\). Since \((64p)^{1/6}=2h\),
\[
 q_I(p)=\psi_0-\alpha_0h+O(h^2+b),\quad
 q_I(64p)=\psi_0-2\alpha_0h+O(h^2+b),                  \tag{ST13}
\]
where \(\alpha_0=c_{x_0}^{-1/6}\). Two quantiles separate endpoint and amplitude:
\[
 \widetilde\psi=2q_I(p)-q_I(64p),\quad
 \widetilde c=
  \left[\frac{h}{q_I(p)-q_I(64p)}\right]^6.             \tag{ST14}
\]
For \(b=h^2\) and small \(h\), these have errors \(O(h^2)\) and \(O(h)\).

### 5. Finite-sample theorem for the actual random design

#### Theorem ST3: pointwise recovery

There are \(h_0,C_0,C_1>0\), depending only on \(a,A,B,\eta\), such that the following holds for every model in the class.

Let \(t\ge1\) and choose \(0< h\le h_0\) with \(nh^{10}\ge t\). The rate-optimal choice within this particular bound is \(h=(t/n)^{1/10}\), when that value is at most \(h_0\). Set
\[
 b=h^2,\qquad p=h^6.
\]
The class-dependent constant \(h_0\) is chosen small enough that \(h_0^2\le a/2\), \(128h_0^6<1\), all tail probabilities used below lie within the uniform range of (ST11), and the denominator and concentration bounds below hold. These are deterministic restrictions depending only on \(a,A,B,\eta\). Equivalently, the displayed rate choice requires \(n\ge C_0t\) for a sufficiently large class-dependent \(C_0\).
Select the \(K\) observations with \(X_i\in I_{x_0,b}\). Let \(\widehat q_p,\widehat q_{64p}\) be their empirical \((1-p)\)- and \((1-64p)\)-quantiles. Define
\[
 \widehat\psi^{\,0}=2\widehat q_p-\widehat q_{64p},
 \qquad
 \widehat c^{\,0}=
   \left[\frac{h}{\widehat q_p-\widehat q_{64p}}\right]^6,
\]
\[
 \widehat m^{\,0}
 =\frac{1}{18\Sigma(x_0)^2
                    \widehat\psi^{\,0}(\widehat c^{\,0})^2}. \tag{ST15}
\]
The estimator is defined on every sample as follows. If \(K=0\), first set both estimates to their Plummer values. Otherwise compute
\(\Delta_q=\widehat q_p-\widehat q_{64p}\) and
\(\widehat\psi^{\,0}=2\widehat q_p-\widehat q_{64p}\).
If \(\Delta_q\le0\) or \(\widehat\psi^{\,0}\le0\), again use the Plummer values. Only on the remaining branch compute \(\widehat c^{\,0}\) and \(\widehat m^{\,0}\) in (ST15). Finally project each estimate separately onto its known closed physical interval
\[
 [\eta(1+x_0)^{-1/2},\,x_0^{-1/2}]
 \quad\text{and}\quad
 [\eta(1+x_0)^{-3/2},\,x_0^{-3/2}],
\]
respectively. All fallback and clipping operations are thus fixed before observing the sample. Then, with probability at least \(1-5e^{-t}\),
\[
 |\widehat\psi-\psi(x_0)|\le C_1h^2,\qquad
 |\widehat m-m(x_0)|\le C_1h.                           \tag{ST16}
\]

**Proof.** The bin probability obeys
\[
 \pi_I\ge b/[A(1+A)].
\]
A binomial Chernoff bound gives \(K\ge n\pi_I/2\) except with probability \(\exp(-n\pi_I/8)\). For small enough \(h\), this is at most \(e^{-t}\), because \(nb\ge t h^{-8}\).

Conditional on \(K\), the selected \(W\)'s are independent with the conditional bin distribution. Multiplicative binomial bounds at true quantiles of tail probabilities \(r(1\pm\delta)\) give
\[
 q_I(r(1+\delta))\le\widehat q_r
       \le q_I(r(1-\delta))                            \tag{ST17}
\]
except with probability at most \(2\exp(-Kr\delta^2/3)\), for \(0<\delta\le1/2\). Continuity removes ties. The empirical quantile is defined by
\(\widehat q_r=\inf\{w:F_K(w)\ge1-r\}\); the binomial comparison also covers nonintegral \(Kr\).

Use \(\delta=(6t/(Kp))^{1/2}\) at both \(r=p\) and \(r=64p\). Since
\[
 Kp\ge c\,nbp=c\,nh^8\ge c\,t h^{-2},
\]
we have \(\delta\le Ch\le1/2\). Equations (ST12) and (ST17) give, for each quantile,
\[
 |\widehat q_r-[\psi_0-c_0^{-1/6}r^{1/6}]|
 \le C(h^2+b+h\delta)\le Ch^2.                         \tag{ST18}
\]
The joint quantile failure probability is at most \(4e^{-2t}\le4e^{-t}\).
Therefore the denominator in (ST15) is \(\alpha_0h+O(h^2)\), positive for small \(h\), and \(\alpha_0\) is uniformly bounded above and away from zero. The endpoint error is \(O(h^2)\), the relative \(c\) error is \(O(h)\), and (ST10) on the fixed compact positive parameter box gives the mass error \(O(h)\). Clipping cannot increase the errors. \(\square\)

At fixed confidence take \(t=\log(5/\delta)\). The orders are
\[
 |\widehat\psi-\psi|=O(n^{-1/5}),\qquad
 |\widehat M(\sqrt{x_0})-M(\sqrt{x_0})|=O(n^{-1/10}).
\]
These are sufficient rates. Faster procedures using more of the physical structure are not excluded.

#### Theorem ST4: uniform recovery through the aperture boundary

For \(0<\delta<1\), let
\[
 t=\log\!\left(\frac{12(A+2)(n+1)}{\delta}\right),\qquad
 h=(t/n)^{1/10}.
\]
Assume \(h\le h_0\), with \(h_0\) as fixed in ST3; for every fixed \(\delta\), this holds for all sufficiently large \(n\). Use exactly the controlled grid
\[
 J=\left\lceil\frac{A-a}{h^2}\right\rceil,\qquad
 x_j=a+\frac{j(A-a)}{J},\quad j=0,\ldots,J .
\]
Here \(J\ge1\), the mesh is at most \(h^2\), and its cardinality is at most \((A-a)h^{-2}+2\). At each of these \(J+1\) points apply (ST15), using its one-sided bin of width \(h^2\). For each \(x\in[a,A]\), use the estimate at its nearest grid point, choosing the smaller index in a tie. No extra grid points are included in this construction. Then
\[
 \Pr\left(
 \|\widehat\psi-\psi\|_{\infty,[a,A]}\le Ch^2,\
 \|\widehat m-m\|_{\infty,[a,A]}\le Ch
       \right)\ge1-\delta.                            \tag{ST19}
\]

**Proof.** By the displayed definition of \(J\), the grid has exactly \(J+1\le(A-a)h^{-2}+2\le(A+2)(n+1)\) points; the last inequality uses \(t\ge1\), hence \(h^{-2}=(n/t)^{1/5}\le n\). A union bound applies even though bins overlap. Five times the number of grid points times \(e^{-t}\) is at most \(5\delta/12\). Interpolation errors are at most \((U/2)h^2\) for \(\psi\) and \(Lh^2\) for \(m\), by ST1. Absorb these into the bounds. \(\square\)

For the enclosed mass on \([\sqrt a,\sqrt A]\), multiply the mass-coefficient bound by \(A^{3/2}\).

The full-velocity experiment therefore admits uniform algebraic recovery even at the aperture boundary, on the same physical class in which the inherited second-plus-fourth-profile experiment has no positive boundary Hölder modulus in arbitrary finite-smoothness neighborhoods. The experiments contain different information; there is no contradiction.

### 6. Bounded individual-velocity errors

Suppose the exact radius \(X_i\) is observed and \(Y_i=V_i+e_i\), where errors may be arbitrary and dependent but satisfy \(|e_i|\le\epsilon\). On the bins above,
\[
 |V_i|\le V_*=\sqrt{2U_\psi},\qquad
 |Y_i^2/2-V_i^2/2|\le\omega:=V_*\epsilon+\epsilon^2/2.   \tag{ST20}
\]
Every empirical quantile changes by at most \(\omega\).
Consequently (ST16) becomes
\[
 |\widehat\psi-\psi|\le C(h^2+\omega),\qquad
 |\widehat m-m|\le C(h+\omega/h),                       \tag{ST21}
\]
provided \(\omega\le c h\) for a sufficiently small fixed \(c\), so denominators remain positive. The uniform extension follows by the same union bound.

Choose
\[
 h=\max\{(t/n)^{1/10},\sqrt\omega\},
\]
and use \(b=h^2,p=h^6\). This gives potential error \(O(h^2)\) and mass error \(O(h)\), provided \(h\le h_0\). The statistical part still holds because \(nh^{10}\ge t\).

This is a robust upper guarantee, not an impossibility result for fixed error or known deconvolution kernels. Unbounded Gaussian errors require a separate estimator and argument.

### 7. Scope and limitations

1. Physical positivity, fixed stellar fraction, total mass and exact exterior provide the constants. No hidden uniform higher-derivative bound on \(m\) is used.
2. The central point \(x=0\) is excluded from the uniform domain. Constants may diverge as \(a\downarrow0\), \(\eta\downarrow0\), \(B\uparrow\infty\), or the exterior calibration is removed.
3. The selection law (ST1), tracer profile and individual-velocity measurement model are explicit parts of the experiment.
4. The estimator does not need exact second or fourth profiles.
5. These are achievable rates; optimality over the physical class remains open.
6. The two-quantile elimination and binomial concentration are standard statistical tools, not claimed inventions.
7. Statistical recovery is separate from dynamical stability of an equilibrium.

### 8. Conditional fixed-radius experiment: an auxiliary comparison

If an ideal experiment supplies \(n\) independent velocities at exactly \(X=x\), the same proof omits the bin-count factor. With \(p=h^6\) and \(h=(t/n)^{1/8}\),
\[
 |\widehat\psi-\psi(x)|\le C(t/n)^{1/4},\qquad
 |\widehat m-m(x)|\le C(t/n)^{1/8}.                     \tag{ST22}
\]
This experiment is not silently identified with observing a finite-width annulus. The random-design cost in ST3 is explicit.

The fixed-radius sample maximum alone has deficiency of order \(n^{-1/6}\), by (ST6). Intermediate quantiles can improve endpoint estimation here because the tail exponent is fixed and its next-order error is controlled, while also estimating the amplitude.

### 9. A genuine physical likelihood lower bound; the rate gap remains

This section gives a basic \(n^{-1/2}\) lower bound for absolute mass error. It does not match ST3.

Fix \(x_*\in[a,A]\). Choose a nonzero nonnegative smooth pressure datum \(F\) supported in \(c< u< d\), with \(A< c< d< B\). The inherited construction defines
\[
 H=-\pi^{-1}\mathcal B F',\quad
 \mu_F=-2H'/\nu,\quad
 J_F(u)=\frac12\int_u^\infty\mu_F(s)\,ds,
\]
and the physical family \(m_\theta=m_0+\theta\mu_F,\ \psi_\theta=\psi_0+\theta J_F\), for \(|\theta|\le\theta_0\). Decrease \(\theta_0\) to preserve both components' strict positivity.
The mass derivative is
\[
 b_*:=\frac{d}{d\theta}M_\theta(\sqrt{x_*})
 =\frac{3x_*^{3/2}}{2\pi\nu(x_*)}
   \int_c^dF(y)(y-x_*)^{-5/2}\,dy>0.                   \tag{ST23}
\]
The complete second projected profile remains fixed. No equality of full velocity likelihoods is asserted.

Let \(P_\theta\) be the distribution of the actual \((X,V_{\rm los})\) observation. There is \(C_H<\infty\) such that
\[
 H^2(P_\theta,P_{\theta'})\le C_H|\theta-\theta'|^2,
 \qquad|\theta|,|\theta'|\le\theta_0,                  \tag{ST24}
\]
where \(H^2(P,Q)=\int(\sqrt p-\sqrt q)^2\).

**Proof.** Work first with the full six-dimensional stellar phase-space probability density. All models agree outside \(u\le d\). Inside that ball the accessible velocities lie in one common compact ball.

The inverse \(U_\theta(\Psi)\) and Eddington density \(Q_\theta\) are smooth in \(\theta\) on compact positive-energy intervals. They can be extended slightly past the varying central energy by extending the smooth \(u\)-coordinate to a fixed small negative interval; this auxiliary regular extension changes no physical value. Eddington inversion yields bounded \(f_{\nu,\theta}\), \(\partial_\theta f_{\nu,\theta}\), and \(\partial_E f_{\nu,\theta}\) on compact energy intervals bounded away from zero. Strict positivity gives a uniform positive lower bound there after shrinking \(\theta_0\).

Near \(E=0\), every model has the exact common formula \(a_0E^{7/2}\), so
\[
 \sqrt{f_{\nu,\theta}(E)}=\sqrt{a_0}(E_+)^{7/4}
\]
has bounded first \(E\)-derivative, including across zero. Since \(\psi_\theta\) is affine in \(\theta\), the square root of
\[
 C f_{\nu,\theta}(\psi_\theta(|r|^2)-|v|^2/2)
\]
has a uniformly bounded \(\theta\)-derivative on the common compact phase-space region where models differ. The mean value theorem and finite volume give the squared \(L^2\) bound by \(C|\theta-\theta'|^2\).

Aperture selection has the same probability \(A/(1+A)\) for every model because the tracer is fixed. Conditioning costs only this fixed factor. Marginalizing to \((X,V_{\rm los})\) cannot increase Hellinger distance, by Cauchy–Schwarz on each fiber. This proves (ST24). \(\square\)

Take \(\theta_\pm=\pm c n^{-1/2}\), with \(c>0\) small enough that the product-experiment Hellinger distance, hence total variation distance, is at most \(1/2\). The mass separation is \(2b_*c n^{-1/2}\). The two-point testing inequality gives, for every mass estimator,
\[
 \sup_{\theta\in\{\theta_-,\theta_+\}}
 E_\theta|\widehat M-M_\theta(\sqrt{x_*})|
 \ge c'n^{-1/2},                                     \tag{ST25}
\]
and a squared-error lower bound \(c''/n\).

Both alternatives are positive, self-consistent two-component equilibria with the same tracer, second profile and exterior. The comparison uses their full velocity likelihoods.

A substantial gap remains between this physical lower bound and the universal achievable upper rate. A matching minimax claim would require harder physical alternatives or a sharper procedure.

### 10. Dependencies and verification

The new probability arguments use the inherited physical realization and low-energy Eddington identity; density monotonicity proved here; beta integration; multiplicative binomial bounds; quantile monotonicity; and the elementary two-point testing inequality.

One may check the exact leading beta cancellation and small-tail Plummer asymptotics. Finite numerical checks do not prove uniform statements or physical minimax optimality.

---

## Part IV. Calibrated Laplace recovery and a general-tail transfer

### N1. Physical class and an actual individual-star experiment

Fix squared radii 0< a< A< B, and a stellar mass fraction 0< eta<1. Every model is a regular spherical stationary two-component Vlasov--Poisson equilibrium, with completely isotropic nonnegative distribution functions and strictly positive stellar distribution at all accessible positive bound energies. Its total mass is one. Its stellar density is eta C nu(u), where C=3/(4 pi) and nu(u)=(1+u)^(-5/2). For u>=B its mass and potential are exactly Plummer. Write

    M(r)=r^3 m(r^2),       psi'(u)=-m(u)/2,
    Sigma(x)=4/[3(1+x)^2], V(x)=sqrt(2 psi(x)).

The observational experiment consists of n independent pairs (X_i,Y_i). X_i=R_i^2 is sampled from the projected tracer restricted to 0<=X_i<=A, so its known density is

    w_A(x)=(1+A)/[A(1+x)^2].                         (N1)

Conditional on X_i=x, the latent line-of-sight velocity Z_i has the actual normalized projected distribution generated by the equilibrium, denoted g_x. We observe

    Y_i=Z_i+epsilon_i,
    epsilon_i | X_i=x ~ N(0,sigma(x)^2),             (N2)

independently of Z_i and of the other stars. The error variance function is known, and 0<=sigma(x)<=sbar< infinity. Zero error is permitted. No selection on the observed velocity is included in this experiment. Known positive radial reweightings with uniform bounds could be treated in exactly the same sampling argument, but unknown selection is not silently admitted.

### N2. Uniform physical margins without an imposed smoothness ball

For a nonnegative isotropic distribution function f, its spatial density as a function of relative potential is

    Q(psi)=4 pi sqrt(2) integral_0^psi f(E)sqrt(psi-E) dE.

It is nondecreasing in psi. Both component densities, hence their sum D(u), are nonincreasing in u because psi decreases. For u>0 the mean density inside sqrt(u) is at least its boundary density. Differentiating M gives

    -3m(u)/(2u) <= m'(u) <= 0.                      (N3)

The left inequality uses D>=0; the right uses
4 pi D(u)<=3 M(sqrt(u))/u^(3/2)=3m(u).
The known stellar mass interior to r is eta r^3/(1+r^2)^(3/2). Total mass one therefore gives

    eta(1+u)^(-3/2) <= m(u) <= u^(-3/2),
    eta(1+u)^(-1/2) <= psi(u) <= u^(-1/2).          (N4)

The potential inequalities follow by integrating m/2 from u to infinity. These arguments require only the original isotropic physical assumptions and regularity already used to define the model. In particular, on any fixed annulus [a,A+1], m is uniformly bounded above and below and uniformly Lipschitz. The same holds for V and for Sigma; all constants can depend on a,A,eta. They do not depend on an unrecorded bound on high derivatives of a particular model. The central point u=0 is excluded from this uniform assertion.

The exterior equality fixes the low-energy number distribution function exactly. Dividing the stellar mass distribution function by eta C gives

    f_nu(E)=32 sqrt(2)/(7 pi^2) E^(7/2)
             for 0< E<=E_B=(1+B)^(-1/2).            (N5)

This is an inherited Eddington identity, not a new inversion formula. Uniform statistical bounds below require B and eta fixed; they are not uniform as B tends to infinity or eta tends to zero.

### N3. Uniform escape-edge density and its Laplace transform

**Lemma N1 (uniform edge).** There are d0>0 and K< infinity, depending only on a,A,B,eta, such that, for every model, every x in [a,A], and 0< d<=d0,

    g_x(sqrt(2(psi(x)-d)))
       = d^5/[Sigma(x)sqrt(m(x))] (1+r_x(d)),
    |r_x(d)|<=K d.                                 (N6)

The density is even, supported on [-V(x),V(x)], and positive in its interior.

*Proof.* Integrating over the two unobserved velocity components using (N5) gives the intrinsic one-component number density

    j(u,z)=128 sqrt(2)/(63 pi) (psi(u)-z^2/2)_+^(9/2)

whenever the positive energy margin is at most E_B. Its line-of-sight projection is the integral of j(u,z)/sqrt(u-x) over u>=x. Put

    q=psi(x)-psi(x+y)=1/2 integral_0^y m(x+s) ds.

For q<=d0, the bounds (N3)--(N4) keep y in [0,1]. Inverting this strictly increasing map gives

    dy/sqrt(y)=sqrt(2/m(x)) q^(-1/2)(1+O(q)) dq,    (N7)

uniformly over the class. To see the error without an implicit differentiability assumption, use
|m(x+y)-m(x)|<=L y and
|q-m(x)y/2|<=L y^2/4, together with m>=m_->0.
These yield y=2q/m(x)(1+O(q)) and
dy/dq=2/m(x+y)=2/m(x)(1+O(q)).
Choose d0<=E_B and also small enough for these uniform inversions. The projected integral equals

    [128 sqrt(2)/(63 pi)] sqrt(2/m(x))
       integral_0^d (d-q)^(9/2) q^(-1/2)(1+O(q)) dq.

The beta integral B(1/2,11/2)=63 pi/256 makes its leading coefficient exactly 1/sqrt(m(x)). Division by the known Sigma(x) gives (N6). Positivity and support follow directly from positive f_nu and strictly decreasing psi. This proof uses the actual velocity distribution, not a moment closure. QED.

Let

    L_x(t)=E[exp(t Z)|X=x],
    D_x=120 V(x)^5/[Sigma(x)sqrt(m(x))].              (N8)

**Lemma N2 (uniform calibrated Laplace tail).** For some t0,K0 depending only on a,A,B,eta and all t>=t0,

    L_x(t)=D_x t^(-6) exp(t V(x))(1+e_x(t)),
    |e_x(t)|<=K0/t.                                 (N9)

The constants D_x have uniform positive lower and upper bounds and are uniformly Lipschitz in x. Moreover

    L_x(2t)/L_x(t)^2 <= K0 t^6.                     (N10)

*Proof.* Set h=V-z. In a fixed uniform edge interval,
d=Vh-h^2/2, so (N6) becomes

    g_x(V-h)=V^5 h^5/[Sigma sqrt(m)] (1+O(h)).

Integration against exp(-th) gives the leading factor Gamma(6)t^(-6)=120t^(-6) and a relative O(1/t) remainder. The rest of the probability distribution is at least a fixed distance below V; its Laplace contribution is at most exp(t(V-h0)). Relative to the uniformly positive leading coefficient this is O(t^6 exp(-t h0)), hence O(1/t). No bound on the interior density is needed: its total probability is at most one. The physical bounds prove the assertions about D and the ratio (N10). QED.

These lemmas give direct mass recovery from a local tail amplitude. They do not require numerical differentiation of a reconstructed potential. A support endpoint by itself identifies psi(x); the calibrated edge amplitude also identifies m(x).

### N4. Radial binning preserves the two-transform identities

For t>=t0 partition [a,A] into J bins of equal length b=(A-a)/J, with J=ceil((A-a)t^2). After increasing t0, b is between (1/2)t^(-2) and t^(-2). Let x_j be the midpoint of bin I_j. The conditional latent transform within that bin is

    L_j(lambda)=E[exp(lambda Z)|X in I_j].

For lambda=t or 2t, uniform Lipschitz continuity of V and D, together with (N9), gives

    lambda^6 L_j(lambda)
        =D_(x_j) exp(lambda V(x_j))(1+O(1/t)).       (N11)

Indeed, |V(x)-V(x_j)|<=K b, so the exponential factor varies by at most exp(K lambda b)=1+O(1/t); D varies by O(b). This proof integrates the actual conditional radial design within a bin, not a fictitious sample at an exactly chosen radius. The bin-wise relative second-moment bound is also uniform:

    L_j(2lambda)/L_j(lambda)^2 <= K lambda^6
              for lambda=t or 2t.                  (N12)

For (N12), use (N9) at lambda and 2lambda and the same bounded variation of V on a bin. In particular it is legitimate to use the bound at 4t when lambda=2t.

### N5. A finite-sample estimator and its explicit resource inequality

For observations in I_j define the positive variables

    T_i(lambda)=exp(lambda Y_i
                       -lambda^2 sigma(X_i)^2/2).  (N13)

The Gaussian identity and independence give, without approximation,

    E[T_i(lambda)|I_j]=L_j(lambda),
    E[T_i(lambda)^2|I_j]
       <=exp(sbar^2 lambda^2)L_j(2lambda).          (N14)

Hence their relative variance is at most
K lambda^6 exp(sbar^2 lambda^2). There is no bounded-variable concentration assumption on exp(lambda Y); these variables can be unbounded.

Estimate each L_j(t) and L_j(2t) by a median of block means of the variables (N13). Set Kb to the smallest positive odd integer at least 16 log(8J/delta), where 0< delta<1/2. Thus Kb is bounded above as well as below by a fixed multiple of log(8J/delta). For each transform, a block size at least

    K1 t^8 exp(4 sbar^2 t^2)                       (N15)

is sufficient for its block mean to have relative error at most 1/t with failure probability at most 1/8, by Chebyshev and (N14). A binomial/Hoeffding bound on failed independent blocks makes the median fail with probability at most exp(-Kb/4). The same observations may be reused for the two transforms; a union bound does not require independence between these two estimates.

Bin probabilities are at least a fixed positive multiple of t^(-2) by (N1). A Chernoff bound on every bin count, followed by the preceding conditional argument, proves the following statement.

**Theorem N3 (uniform finite-sample recovery with known Gaussian errors).** There exist finite positive constants K2,K3,t0, depending only on a,A,B,eta, such that if t>=t0 and

    n >= K2 t^10 exp(4 sbar^2 t^2)
                   log((t+2)/delta),             (N16)

then estimates defined below satisfy, simultaneously on the entire closed annulus [a,A], with probability at least 1-delta,

    sup_x |psi_hat(x)-psi(x)| <= K3 t^(-2),
    sup_x |m_hat(x)-m(x)| <= K3 t^(-1).            (N17)

The constants do not depend on a model-specific high-derivative bound, and the supremum includes the aperture boundary x=A. The same statement holds for M_hat(r)=r^3 m_hat(r^2) on sqrt(a)<=r<=sqrt(A), after changing K3. No assertion is made here about estimating m' or the density D from these errors.

*Estimator and remaining proof.* Denote the two positive median-of-means estimates by Lhat_j(t),Lhat_j(2t). Set

    Zhat_j(lambda)=lambda^6 Lhat_j(lambda),
    Vtilde_j=[log Zhat_j(2t)-log Zhat_j(t)]/t,
    log Dtilde_j=2 log Zhat_j(t)-log Zhat_j(2t).     (N18)

Clip Vtilde and Dtilde to the known compact positive intervals supplied by the physical bounds for V and D, obtaining Vhat_j,Dhat_j. Set

    psihat_j=Vhat_j^2/2,
    mhat_j=[120 Vhat_j^5/(Sigma(x_j) Dhat_j)]^2.    (N19)

Use these values on the whole bin; endpoint assignments may be made consistently to either adjacent bin. On the high-probability event, each log transform differs from its population value by at most 2/t. Equations (N11) and (N18) then give |Vhat_j-V(x_j)|<=K/t^2 and |log Dhat_j-log D_(x_j)|<=K/t. Clipping cannot worsen distance to a target inside the clipping interval. The smooth formula (N19) on compact positive intervals proves the mass error O(1/t). Interpolating by piecewise constants adds only O(b)=O(1/t^2), by (N3)--(N4). This proves (N17).

For completeness, take q=ceil(K1 t^8 exp(4 sbar^2 t^2)) in (N15) and Kb as above. In each bin use the first qKb observations in original sample order and partition them into Kb successive blocks of size q; discard any excess. If fewer than qKb observations fall in a bin, set that bin's estimates to the known Plummer values at its midpoint. This defines the estimator on every sample. If (N16) holds with K2 large enough, every bin has expected count at least 2qKb. A Chernoff lower-tail bound and the uniform bin probability imply, by a union bound, that all bin counts reach qKb except with probability at most delta/2. Conditional on the complete vector of bin memberships, the observations within any bin are independent with the law conditioned on membership in that bin; no conditioning on their exact X values is used. Block concentration therefore applies. Take the block failure budget delta/(4J) for each of the two transforms and sum. This establishes the claimed total probability. QED.

#### Rate consequences and their qualifications

When sbar=0, choose t of order [n/log(n/delta)]^(1/10), with a sufficiently small class-dependent constant. The attainable uniform errors are

    psi: O([log(n/delta)/n]^(1/5)),
    m:   O([log(n/delta)/n]^(1/10)).                (N20)

For any fixed sbar>0 and fixed delta, t=sqrt(log n/(8sbar^2)) satisfies (N16) for all sufficiently large n: its exponential factor is n^(1/2) and the remaining factor is polylogarithmic. Consequently

    psi: O(1/log n),       m: O(1/sqrt(log n)).     (N21)

The constants and threshold sample size can be poor for small eta, a very large matching radius, or large noise. These are rigorously uniform consistency bounds under stipulated physical and observation assumptions, not a prediction of practical survey accuracy. The resource inequality (N16) is a sufficient condition for this specified estimator; it is not a necessary lower bound or an optimal frontier. A variance function known only up to an error, unknown velocity selection, anisotropic distribution functions, uncertain tracer profiles, and central-point recovery require separate results.

### N6. Reusable tail-calibration mechanism

The proof is not tied to the number 7/2. Suppose a spherical isotropic tracer has a known low-energy tail

    f_nu(E)=a0 E^beta (1+O(E)), beta>-1, a0>0,     (N22)

with uniform constants, a known projected tracer normalization Sigma bounded above and below and with a uniform Lipschitz bound on the target annulus and a fixed outer neighborhood, and the same local uniform mass/potential/Lipschitz margins. Assume the radial sampling density has a fixed positive lower bound on [a,A], and observations satisfy the independent known Gaussian error experiment (N2). These conditions make D below uniformly Lipschitz and ensure the same bin-count guarantee; bounds on Sigma alone would not suffice. Put alpha=beta+5/2 and

    K_beta=[2 pi a0 sqrt(2)/(beta+1)]
                     B(1/2,beta+2).

The proof of N1 gives the projected edge density

    g_x(V-h)=K_beta V^(alpha-1)
                 h^(alpha-1)/[Sigma sqrt(m)] (1+O(h)).

Thus (N9) becomes

    L_x(t)=D_x t^(-alpha) exp(tV)(1+O(1/t)),
    D_x=Gamma(alpha)K_beta V^(alpha-1)/[Sigma sqrt(m)].

Replace lambda^6 by lambda^alpha in (N18) and 120V^5 by Gamma(alpha)K_beta V^(alpha-1) in (N19). The same proof gives errors O(t^(-2)) and O(t^(-1)) under

    n >= K t^(alpha+4) exp(4sbar^2 t^2)
                      log((t+2)/delta).           (N23)

This is a conditional transfer theorem with its tail amplitude, exponent, uniform remainder, and physical margins stated explicitly. It does not assert that every arbitrary tracer profile supplies these known ingredients. In particular, unknown tail calibration is not treated as free information. The classical beta integral, Laplace asymptotics, Gaussian transform identity, and median-of-means inequalities are ingredients rather than independent novelty claims.

### N7. Relation to the inherited moment obstructions

The inherited Theorems S3 and G concern exact second/fourth projected means and deterministic errors in continuous moment profiles. The experiment (N1)--(N2) keeps individual velocities, whose escape-edge probabilities and transform values contain additional information. These are different statistical experiments. Theorems N1--N3 neither turn equality of two moments into equality of likelihoods nor prove a lower bound for every estimator formed from empirical second/fourth moments: the sampling distribution of such empirical moments may itself depend on higher moments. The precise new assertion is a uniform constructive recovery guarantee for the specified full individual-star experiment on the same physical class, including a known Gaussian measurement-error model and the finite-aperture boundary.

---

## Part V. Known Gaussian errors and actual random-radius Hermite estimation

### 1. Physical class and experiment

Fix a nondegenerate interval of squared projected radii
\[
 I=[a,A],\qquad 0\le a< A,\qquad d=A-a.
\]
Every model has the same Plummer tracer, the same Plummer exterior beyond a fixed squared radius \(B>A\), completely isotropic positive distribution functions, and the physical properties retained in the baseline manuscript. Impose the following explicit uniform class bounds:
\[
 0< v_-\le V(x)=\sqrt{2\psi(x)}\le v_+,
\]
and, for \(x\in I\), \(u\in[x,x+h_0]\),
\[
 0< m_-\le m(u)\le m_+,\qquad |m'(u)|\le L.               \tag{H1}
\]
The constants are known class parameters. For the abstract assumptions \(m>0\) alone they must be supplied. For the original two-component physical class with fixed \(0<\eta<1\), total mass one, and both nonnegative isotropic distribution functions, Lemma ST1 in Part III and Section N2 in Part IV derive them uniformly on every fixed annulus \(0< a< A\); no additional smoothness ball is required there. The endpoint \(a=0\) in this general formulation requires independently supplied uniform center bounds.

The unnormalized tracer surface density is
\[
 \Sigma(x)=\frac43(1+x)^{-2},\qquad
 \Sigma_+=\max_{x\in I}\Sigma(x).
\]
For an even integer \(q\), let
\[
 \mu_q(x)=\mathbb E[W^q\mid X=x]
\]
be the genuine conditional LOS moment. The true velocity satisfies \(|W|\le V(X)\).

We observe \(n\) independent copies of
\[
 (X,Y),\qquad Y=W+\sigma(X)G,                            \tag{H2}
\]
where \(G\) is a standard normal variable independent of \((X,W)\). The measurable error scale \(\sigma(x)\) is known at each observed radius and satisfies
\[
 0\le\sigma(x)\le\bar\sigma<\infty.
\]
The radius density \(g\) satisfies
\[
 g(x)\ge g_->0\quad\hbox{for almost every }x\in I.        \tag{H3}
\]
The exact function \(g\) need not be known or smooth. Observations outside \(I\) can be discarded. Bounds involving \(g_-\) are with respect to the original, unconditional sampling density.

There is no radius measurement error in this experiment. Binary contamination, unknown velocity errors, unknown anisotropy, and dependence between different observed stars are not covered.

### 2. Exact correction for known, possibly heteroscedastic Gaussian error

Define the scaled Hermite polynomial \(H_q(y;s)\) by
\[
 \exp(ty-s^2t^2/2)
   =\sum_{q=0}^{\infty}H_q(y;s)\frac{t^q}{q!}.
\]
Equivalently,
\[
 H_q(y;s)=
 q!\sum_{j=0}^{\lfloor q/2\rfloor}
       \frac{(-s^2/2)^j y^{q-2j}}{j!(q-2j)!}.            \tag{H4}
\]
The convention includes \(s=0\), when \(H_q(y;0)=y^q\).

#### Lemma H1. Unbiasedness and conditional second moment

For every real \(z\), every \(s\ge0\), and every integer \(q\ge0\),
\[
 \mathbb E H_q(z+sG;s)=z^q,                             \tag{H5}
\]
and
\[
 \mathbb E H_q(z+sG;s)^2
 =\sum_{j=0}^q {q\choose j}^2 j!s^{2j}z^{2q-2j}
 \le (z^2+qs^2)^q.                                     \tag{H6}
\]

**Proof.** The Gaussian exponential moment cancels the correcting factor in (H4), giving (H5) by coefficient comparison. For (H6), write
\[
 H_q(z+sG;s)=
 \sum_{j=0}^q {q\choose j}z^{q-j}s^j\operatorname{He}_j(G),
\]
where \(\operatorname{He}_j\) are the probabilists' Hermite polynomials. Their orthogonality gives
\(\mathbb E[\operatorname{He}_i(G)\operatorname{He}_j(G)]
 =j!\,\mathbf1_{\{i=j\}}\).
The resulting sum has only nonnegative terms. Finally
\[
 {q\choose j}^2j!
 ={q\choose j}(q)_j\le {q\choose j}q^j,
\]
where \((q)_j=q(q-1)\cdots(q-j+1)\). The binomial theorem proves the bound. \(\square\)

Apply (H5) conditionally on \(X,W\), using the *observed* \(\sigma(X)\). Then
\[
 U_q=H_q(Y;\sigma(X)),\qquad
 \mathbb E[U_q\mid X]=\mu_q(X).                           \tag{H7}
\]
Moreover, on \(X\in I\),
\[
 \mathbb E[U_q^2\mid X,W]
 \le (v_+^2+q\bar\sigma^2)^q.                            \tag{H8}
\]
No constant-within-bin approximation to the heteroscedastic error is made.

The correction and orthogonality in this lemma are classical. The argument below concerns their integration with the physical high-moment identities and a random-radius experiment.

### 3. A uniform lower bound on the two target moments

Put
\[
 c_\ell=\frac{120\Gamma(\ell+1/2)}
                   {32\Gamma(\ell+13/2)}.
\]
Theorem I6 gives explicit class-dependent numbers \(\epsilon_\ell\to0\) such that
\[
 \mu_{2\ell}(x)
 =c_\ell\frac{V(x)^{2\ell+11}}
                  {\Sigma(x)\sqrt{m(x)}}(1+e_\ell(x)),
 \qquad |e_\ell(x)|\le\epsilon_\ell.                     \tag{H9}
\]
For clarity, one usable bound from I6 is
\[
 \epsilon_\ell
 =\frac{3Cv_+^2}{\ell+13/2}+\frac{D\rho^\ell}{c_\ell},
\]
where \(C=L/(4m_-^2)\), \(0<\rho<1\), and \(D<\infty\) are the explicit constants obtained from a fixed low-energy wing interval. In particular \(\epsilon_\ell=O(\ell^{-1})\).

Choose an integer \(k\ge1\) for which
\[
 \epsilon_k\le\frac12,\qquad\epsilon_{2k}\le\frac12.       \tag{H10}
\]
All sufficiently large \(k\) satisfy this condition. Only the two moment orders
\[
 q\in\{2k,4k\}
\]
will be used.

For \(\ell=k\) or \(2k\),
\[
 c_\ell
 =\frac{120}{32\prod_{j=0}^{5}(\ell+1/2+j)}
 \ge \frac{16}{15^5}k^{-6},
\]
since every factor is at most \(15k/2\). Define
\[
 a_*=\frac{8v_-^{11}}{15^5\Sigma_+\sqrt{m_+}}>0,\qquad
 L_{q,k}=a_*k^{-6}v_-^q.                                 \tag{H11}
\]
Equations (H9)–(H10) imply the useful positive bounds
\[
 \mu_q(x)\ge L_{q,k},\qquad
 \mathbb E[U_q\mid X\in J]\ge L_{q,k}                     \tag{H12}
\]
for every subinterval \(J\subseteq I\) of positive radius probability.

Set
\[
 R_k=\frac{v_+^2+4k\bar\sigma^2}{v_-^2}\ge1.
\]
Combining (H8) with (H12) gives, for either target order and any such bin \(J\),
\[
 \frac{\operatorname{Var}(U_q\mid X\in J)}
      {(\mathbb E[U_q\mid X\in J])^2}
 \le a_*^{-2}k^{12}R_k^{4k}.                             \tag{H13}
\]
This bound is deliberately conservative. It controls signed, potentially very large Hermite observations without assuming that their empirical means remain positive.

### 4. Binning, actual counts, and a fully defined estimator

Fix a desired failure probability \(0<\delta<1\). Partition \(I\) into
\[
 J_k=\lceil d k^2\rceil
\]
bins of equal width \(h=d/J_k\), with centers \(x_j\). Then
\[
 \frac{d}{d+1}k^{-2}\le h\le k^{-2},
 \qquad J_k\le(d+1)k^2.                                  \tag{H14}
\]
A convention on shared bin endpoints is immaterial because \(X\) has a density.

Let \(b_k\) be the smallest positive odd integer satisfying
\[
 b_k\ge8\log(8J_k/\delta),
\]
and set the block size
\[
 s_k=\left\lceil128a_*^{-2}k^{14}R_k^{4k}\right\rceil.     \tag{H15}
\]
Let \(N_j\) be the actual number of observations in bin \(j\).

If \(N_j\ge b_ks_k\), retain the first \(b_ks_k\) observations in that bin, in their original sampling order, and divide them into \(b_k\) disjoint blocks of size \(s_k\). For each \(q=2k,4k\), compute the block means of \(U_q\) from (H7), and take their median, denoted \(Z_{j,q}\).

Hermite observations and even their medians can be negative on exceptional samples. Therefore define the moment used in the logarithms by the explicit projection
\[
 \widehat\mu_{j,q}
 =\operatorname{proj}_{[L_{q,k}/2,\,v_+^q]}(Z_{j,q}).      \tag{H16}
\]
The true bin mean belongs to this interval by (H12) and bounded true velocities. Projection cannot increase its absolute estimation error. The positive lower endpoint guarantees that subsequent logarithms always exist.

If \(N_j< b_ks_k\), declare a count failure in that bin and return a fixed pair of admissible values, for example the geometric midpoints of the allowed \(V\) and \(m\) intervals. Record the failure flag. The theorem below shows that no such fallback occurs on its simultaneous high-probability event.

For bins without a count failure define
\[
 T_{j,\ell}=\log(\widehat\mu_{j,2\ell}/c_\ell),
 \qquad \ell\in\{k,2k\},
\]
and
\[
 \theta^{\rm raw}_j=\frac{T_{j,2k}-T_{j,k}}{2k},\qquad
 \widehat\theta_j
 =\operatorname{proj}_{[\log v_-,\,\log v_+]}
       (\theta^{\rm raw}_j).                            \tag{H17}
\]
Use the projected \(\widehat\theta_j\) in
\[
 \beta^{\rm raw}_j
 =2\big((2k+11)\widehat\theta_j-\log\Sigma(x_j)-T_{j,k}\big),
\]
and let
\[
 \widehat\beta_j
 =\operatorname{proj}_{[\log m_-,\,\log m_+]}
       (\beta^{\rm raw}_j).                              \tag{H18}
\]
For every \(x\) in that bin, output
\[
 \widehat\psi(x)=\tfrac12e^{2\widehat\theta_j},\qquad
 \widehat m(x)=e^{\widehat\beta_j}.                        \tag{H19}
\]
For a physical radius \(r>0\), use
\[
 \widehat M(r)=r^3\widehat m(r^2).
\]
The factor is the actual query radius, not the center of its bin.

The projections in (H17)–(H18) make the output globally bounded even on the failure event. They cannot increase the log errors relative to the true center values, which belong to the projected intervals.

### 5. Probability guarantee with random bin counts

#### Lemma H2. Simultaneous relative moment estimation

Suppose
\[
 n\ge
 \max\left\{
   \frac{2b_ks_k}{g_-h},
   \frac{8\log(4J_k/\delta)}{g_-h}
      \right\}.                                         \tag{H20}
\]
With probability at least \(1-\delta\), every bin has enough observations and, simultaneously for all bins and both target orders,
\[
 \left|
 \frac{\widehat\mu_{j,q}}
      {\mathbb E[W^q\mid X\in J_j]}-1
 \right|\le\frac1{4k}.                                   \tag{H21}
\]

**Proof.** For each bin, \(N_j\) is binomial with success probability
\[
 p_j=\Pr(X\in J_j)\ge g_-h.
\]
The first part of (H20) gives \(np_j\ge2b_ks_k\). A binomial Chernoff bound therefore yields
\[
 \Pr(N_j< b_ks_k)
 \le\Pr(N_j< np_j/2)
 \le e^{-np_j/8}
 \le e^{-ng_-h/8}.
\]
The second part of (H20) makes the union probability of these count failures at most \(\delta/4\).

Condition on the bin-membership pattern of all observations and on successful counts. The observations retained within any one bin, in their original order, are independent with the conditional law given that bin. The variables \(U_q\) are identically distributed under this law even when \(\sigma(X)\) varies inside the bin, because the correction is made sample by sample.

Let \(M_{j,q}=\mathbb E[U_q\mid X\in J_j]\). From (H13), (H15), and Chebyshev's inequality, the probability that a block mean differs from \(M_{j,q}\) by more than \(M_{j,q}/(4k)\) is at most
\[
 \frac{a_*^{-2}k^{12}R_k^{4k}}
      {s_k/(16k^2)}\le\frac18.
\]
Different blocks are independent. If the median is outside this relative interval, at least half the blocks are bad. Hoeffding's Bernoulli bound gives
\[
 \Pr\left(|Z_{j,q}-M_{j,q}|>M_{j,q}/(4k)\right)
 \le \exp(-9b_k/32)
 \le\frac{\delta}{8J_k}.
\]
The chosen lower bound on \(b_k\) is stronger than needed for the last inequality. A union bound over the \(2J_k\) median estimates costs at most \(\delta/4\). Projection in (H16) cannot enlarge the error. Adding the two types of failures gives at most \(\delta/2\), in particular at most \(\delta\). \(\square\)

Conditioning here is only on bin membership, not on the exact radii. Conditioning on exact radii would destroy the identical-bin-mean statement; using the correct conditioning is essential to the proof.

### 6. Deterministic effect of binning

Write
\[
 \theta(x)=\log V(x),\quad
 L_\theta=\frac{m_+}{2v_-^2},\quad
 L_m=\frac{L}{m_-},\quad
 L_\Sigma=\frac{2}{1+a}.                                 \tag{H22}
\]
The physical equations and (H1) give
\[
 |\theta'(x)|\le L_\theta,\quad
 |(\log m)'(x)|\le L_m,\quad
 |(\log\Sigma)'(x)|\le L_\Sigma.
\]
For \(\ell\in\{k,2k\}\), put
\[
 D_\ell=(2\ell+11)L_\theta+L_\Sigma+\tfrac12L_m,\qquad
 r_\ell=-\log(1-\epsilon_\ell),\qquad
 \eta_k=-\log(1-1/(4k)).                                  \tag{H23}
\]
Define
\[
 \widetilde r_{\ell,k}=r_\ell+\tfrac12D_\ell h+\eta_k,
\]
\[
 A_k=\frac{\widetilde r_{k,k}+\widetilde r_{2k,k}}{2k},
 \qquad
 B_k=2\big((2k+11)A_k+\widetilde r_{k,k}\big).             \tag{H24}
\]

#### Lemma H3. The bin mean is close to the center's leading physical moment

On the event of Lemma H2, for every bin \(j\) and \(\ell=k,2k\),
\[
 \left|
 T_{j,\ell}
 -\left((2\ell+11)\theta(x_j)
             -\log\Sigma(x_j)-\tfrac12\log m(x_j)\right)
 \right|
 \le\widetilde r_{\ell,k}.                               \tag{H25}
\]

**Proof.** Equation (H9) and (H10) bound the log remainder of the pointwise moment by \(r_\ell\). The log of its leading factor changes by at most \(D_\ell h/2\) across the bin, by (H22). Hence every pointwise moment in the bin lies between
\[
 c_\ell e^{(2\ell+11)\theta(x_j)-\log\Sigma(x_j)
                 -\frac12\log m(x_j)}
      e^{\pm(r_\ell+D_\ell h/2)}.
\]
Averaging against any conditional radius density inside the bin preserves these upper and lower bounds. No regularity or upper bound on \(g\) is required. On the event (H21), taking the logarithm of the relative estimation error costs at most \(\eta_k\). Combining the bounds proves (H25). \(\square\)

The binning error has order \(\ell h=O(k^{-1})\) at the two moment orders. It would be incorrect to treat an \(O(h)\) radius difference as an \(O(h)\) relative change of a \(4k\)-th moment.

### 7. Uniform recovery theorem

#### Theorem H4. Finite-sample uniform bound

Use the smallest-odd choice of \(b_k\) in Section 4. Under (H1)–(H3), (H10), and the sample-size condition (H20), the estimator above satisfies, with probability at least \(1-\delta\),
\[
 \sup_{x\in I}
  |\log(\widehat\psi(x)/\psi(x))|
 \le 2A_k+L_\theta h,                                    \tag{H26}
\]
and
\[
 \sup_{x\in I}
  |\log(\widehat m(x)/m(x))|
 \le B_k+\tfrac12L_m h.                                  \tag{H27}
\]
The same log-relative mass bound applies to
\(\widehat M(r)/M(r)\) at all \(r>0\) with \(r^2\in I\).

Moreover, there is a finite constant \(C_{\rm cls}\), depending only on the declared physical and design class constants, such that
\[
 n\ge C_{\rm cls}\,
        k^{16}\left(
           \frac{v_+^2+4k\bar\sigma^2}{v_-^2}
               \right)^{4k}
        \log\left(\frac{2k}{\delta}\right)                \tag{H28}
\]
is sufficient for (H20) with that specified smallest-odd block count. For all sufficiently large \(k\), the right sides of (H26) and (H27) are respectively \(O(k^{-2})\) and \(O(k^{-1})\), uniformly over the entire declared physical class.

**Proof.** On the event of Lemma H2, subtract the two equations controlled in (H25). The common amplitude terms cancel, yielding
\[
 |\theta^{\rm raw}_j-\theta(x_j)|\le A_k.
\]
Projection in (H17) preserves this bound. Substituting the projected \(\widehat\theta_j\) back into the \(\ell=k\) relation gives
\[
 |\beta^{\rm raw}_j-\log m(x_j)|\le B_k.
\]
Projection in (H18) again does not increase the error. For any \(x\) in bin \(j\), add the Lipschitz changes of \(\log\psi=2\theta-\log2\) and \(\log m\) over a distance at most \(h/2\). This proves (H26)–(H27), including one-sided bins reaching an aperture endpoint.

For (H28), (H14) gives \(h^{-1}\le (d+1)k^2/d\), and
\(J_k\le(d+1)k^2\). Choose \(b_k\) as the smallest odd integer satisfying its displayed lower bound; then
\(b_k\le C_d\log(2k/\delta)\).
The ceiling in (H15) can be absorbed into a fixed constant times
\(k^{14}R_k^{4k}\), because \(k,R_k\ge1\).
The first term of (H20) is therefore bounded by the right side of (H28); so is its second term after enlarging the class constant.

Finally \(r_\ell=O(\ell^{-1})\), \(\eta_k=O(k^{-1})\), and
\(D_\ell h=O(k^{-1})\) for the two orders. Thus
\(\widetilde r_{\ell,k}=O(k^{-1})\),
\(A_k=O(k^{-2})\), and \(B_k=O(k^{-1})\).
The interpolation terms from \(h=O(k^{-2})\) have the stated or smaller orders. \(\square\)

The logarithmic bounds imply ordinary relative bounds by
\(|\widehat\psi/\psi-1|\le e^{E_\psi}-1\) and
\(|\widehat m/m-1|\le e^{E_m}-1\).
Physical bounds also give absolute uniform errors. The estimates use true random-radius data, not repeated observations at a radius of probability zero.

### 8. Consequence in terms of sample size

For fixed class constants, fixed confidence \(0<\delta<1\), and known Gaussian errors whose standard-deviation function is uniformly bounded,
\[
 R_k\le C_R k\quad(k\ge1).
\]
Choose any fixed \(0< c<1/4\) and, for sufficiently large \(n\), set
\[
 k_n=\left\lfloor c\frac{\log n}{\log\log n}\right\rfloor.
\]
Then (H10) eventually holds, and
\[
 \log\left(k_n^{16}R_{k_n}^{4k_n}
                     \log(2k_n/\delta)\right)
 \le (4c+o(1))\log n.
\]
Hence (H28) holds for all sufficiently large \(n\), and Theorem H4 gives the achievable uniform rates
\[
 \sup_{x\in I}|\widehat m(x)/m(x)-1|
 =O_{\Pr}\!\left(\frac{\log\log n}{\log n}\right),          \tag{H29}
\]
\[
 \sup_{x\in I}|\widehat\psi(x)/\psi(x)-1|
 =O_{\Pr}\!\left(\frac{\log\log n}{\log n}\right)^2.        \tag{H30}
\]
The probability statement is uniform over the physical class and all design densities satisfying the declared lower bound. For a precise fixed failure probability, use (H20) and (H26)–(H27) rather than only the rate notation.

These are upper bounds. A matching lower bound has not been proved. Their conservative constants and high-degree Hermite variance can make the sufficient sample sizes very large. They do not certify feasibility for a particular galaxy sample, floating-point implementation, unknown error calibration, or correlated stellar observations.

### 9. Estimator definitions and scope

- The Gaussian variance is corrected separately at each \(X_i\); replacing it by a bin-average variance without analysis is not justified.
- The statistic can be negative. The specified positive projection, physical output projection, and count-failure fallback make the estimator defined on every sample.
- Successful counts are proved using the random design and a union bound. The proof does not assume a fixed number of stars per radius.
- Conditional iid reasoning is applied after conditioning on bin membership, not on the exact \(X_i\)'s.
- Moment lower bounds use the physical common low-energy tail and explicit uniform class constants. Abstract positivity of \(m\) alone is not enough to produce them; fixed stellar fraction, total mass, and both-component isotropy do provide them on a fixed positive-radius annulus, by ST1/N2.
- The two moment orders grow with \(n\); this is not a claim that a fixed second/fourth or second/fourth/sixth profile is injective.
- Knowledge of the low-energy law is inherited from the exact common Plummer exterior. It is not supplied by arbitrary observational tails.
- The full infinite-dimensional interior physical class is retained subject to (H1). The proof does not replace it by a finite-dimensional Plummer family.
- The result does not contain a minimax optimality claim.

---

## Part VI. Exterior-free calibration and global identification

### E0. Class and notation

The globally fixed number-density tracer is
\[
 \nu(r^2)=(1+r^2)^{-5/2}.
\]
Let \(M(r)\) be a nondecreasing enclosed total mass with
\[
 M(0)=0,\qquad \lim_{r\to\infty}M(r)=M_\infty\in(0,\infty).
\]
Use gravitational constant one and relative potential
\[
 \Psi(r)=\int_r^\infty\frac{M(t)}{t^2}\,dt,\qquad
 \psi(u)=\Psi(\sqrt u),\qquad
 m(u)=\frac{M(\sqrt u)}{u^{3/2}}\quad(u>0).
\]
Assume the regularity of the inherited physical class; in particular the relevant pressures and derivatives below exist. The tracer is realized by a nonnegative completely isotropic number distribution function \(f(E)\), zero at nonpositive energy. Unlike the earlier modules, no radius beyond which the model equals Plummer is assumed.

Let \(r(s)\) be the inverse of \(\Psi\) for sufficiently small \(s>0\), and define
\[
 Q(s)=\nu(r(s)^2),\qquad
 {\cal F}(E)=\int_0^E f(t)\,dt.                           \tag{E1}
\]
The function \({\cal F}\) is the cumulative *energy distribution-function weight*, not a normalized probability distribution of stellar energies. It is nondecreasing. The isotropic density identity reads
\[
 Q(s)=4\pi\sqrt2\int_0^s (s-E)^{1/2}\,d{\cal F}(E).       \tag{E2}
\]
The unnormalized projected density of one velocity component is
\[
 {\cal L}(x,w)
 =2\pi\int_x^\infty
       \frac{{\cal F}((\psi(u)-w^2/2)_+)}
            {\sqrt{u-x}}\,du,\qquad
 p_x(w)=\frac{{\cal L}(x,w)}{\Sigma(x)},\quad
 \Sigma(x)=\frac43(1+x)^{-2}.                             \tag{E3}
\]

### E1. Finite total mass supplies the leading augmented-density tail

#### Lemma E1

For each model in E0,
\[
 r\Psi(r)\longrightarrow M_\infty
 \quad(r\to\infty),\qquad
 Q(s)\sim M_\infty^{-5}s^5\quad(s\downarrow0).             \tag{E4}
\]

**Proof.** Since \(M\) is nondecreasing and bounded by \(M_\infty\),
\[
 \frac{M(r)}r\le\Psi(r)\le\frac{M_\infty}r.
\]
Multiplying by \(r\) and taking limits proves the first statement. Hence \(s\,r(s)\to M_\infty\). Also
\[
 Q(s)=(1+r(s)^2)^{-5/2}\sim r(s)^{-5},
\]
which gives the second statement. \(\square\)

There is no quantitative remainder in (E4) from this argument. In particular, finite total mass alone is not replaced below by an unproved uniform \(O(s)\) statement.

### E2. An elementary cumulative Tauberian argument

#### Lemma E2. Exact Abel-primitive identity

For all sufficiently small \(E>0\),
\[
 \int_0^E\frac{Q(t)}{\sqrt{E-t}}\,dt
   =2\pi^2\sqrt2\int_0^E{\cal F}(s)\,ds.                 \tag{E5}
\]

**Proof.** Substitute (E2). Nonnegativity permits Tonelli's theorem. The inner beta integral is
\[
 \int_s^E(t-s)^{1/2}(E-t)^{-1/2}\,dt
   =(E-s)B(3/2,1/2)=\frac\pi2(E-s).
\]
Thus the left side of (E5) equals
\(2\pi^2\sqrt2\int_0^E(E-s)\,d{\cal F}(s)\).
A second application of Tonelli gives
\[
 \int_0^E(E-s)\,d{\cal F}(s)=\int_0^E{\cal F}(t)\,dt,
\]
proving the identity. \(\square\)

#### Lemma E3. Monotone primitive transfer

Let \(F\ge0\) be nondecreasing near zero and suppose
\[
 A(E):=\int_0^E F(t)\,dt\sim aE^p,\qquad a>0,\ p>0.
\]
Then
\[
 F(E)\sim apE^{p-1}.                                    \tag{E6}
\]

**Proof.** For any fixed \(0< h<1\), monotonicity gives
\[
 \frac{A(E)-A((1-h)E)}{hE}
 \le F(E)
 \le\frac{A((1+h)E)-A(E)}{hE}.
\]
After division by \(aE^{p-1}\), the limiting lower and upper bounds are
\[
 \frac{1-(1-h)^p}{h},\qquad
 \frac{(1+h)^p-1}{h}.
\]
Both tend to \(p\) as \(h\downarrow0\). \(\square\)

This lemma is applied to the cumulative \({\cal F}\), which is monotone because \(f\ge0\). No monotonicity or asymptotic differentiability of \(f\) is imposed.

#### Theorem E4. Universal cumulative low-energy coefficient

Every model in E0 satisfies
\[
 {\cal F}(E)\sim
       K_F M_\infty^{-5}E^{9/2},\qquad
 K_F=\frac{64\sqrt2}{63\pi^2}.                            \tag{E7}
\]

**Proof.** By (E4), rescaling \(t=Ez\) in the left side of (E5) gives
\[
 \int_0^E\frac{Q(t)}{\sqrt{E-t}}\,dt
 \sim M_\infty^{-5}E^{11/2}B(6,1/2).
\]
The asymptotic can be passed through the integral directly: for every sufficiently small \(E\), the relative error of \(Q(t)/(M_\infty^{-5}t^5)\) is uniformly small for all \(0< t\le E\), and the beta weight is integrable.

Since \(B(6,1/2)=512/693\), (E5) yields
\[
 \int_0^E{\cal F}(t)\,dt
 \sim \frac{B(6,1/2)}{2\pi^2\sqrt2}
              M_\infty^{-5}E^{11/2}.
\]
Apply Lemma E3 with \(p=11/2\). Its coefficient is
\[
 \frac{11}{2}\frac{512/693}{2\pi^2\sqrt2}
  =\frac{64\sqrt2}{63\pi^2}.
\]
This proves (E7). \(\square\)

The conclusion does **not** assert
\(f(E)\sim32\sqrt2\,M_\infty^{-5}E^{7/2}/(7\pi^2)\).
Differentiation of the asymptotic in (E7) would require extra assumptions. The cumulative conclusion is already sufficient for the projected velocity-wing results.

### E3. Escape-wing coefficient without an exterior function

For any fixed \(x\) with \(m(x)>0\), let
\[
 V(x)=\sqrt{2\psi(x)},\qquad \Delta=\psi(x)-w^2/2.
\]

#### Theorem E5. Exterior-free local mass coefficient

As \(|w|\uparrow V(x)\),
\[
 {\cal L}(x,w)\sim
       \frac{M_\infty^{-5}}{\sqrt{m(x)}}\Delta^5,
 \qquad
 p_x(w)\sim
       \frac{M_\infty^{-5}}
              {\Sigma(x)\sqrt{m(x)}}\Delta^5.            \tag{E8}
\]
In particular, when the total mass is known to be one, the leading coefficient determines \(m(x)\) without exact exterior matching.

**Proof.** Set
\[
 \zeta(y)=\psi(x)-\psi(x+y),\qquad
 \zeta'(0)=m(x)/2.
\]
For small \(\Delta>0\), the support in the projection integral is the interval \(0\le y\le y(\Delta)\), where \(\zeta(y(\Delta))=\Delta\). Change variables from \(y\) to \(\zeta\). The resulting kernel, divided by
\(\sqrt{2/m(x)}\,\zeta^{-1/2}\), tends uniformly to one for \(0<\zeta\le\Delta\), by continuity and positivity of \(m\).

Theorem E4 gives
\[
 {\cal F}(\Delta-\zeta)
 =K_FM_\infty^{-5}(\Delta-\zeta)^{9/2}(1+o(1)),
\]
with the relative \(o(1)\) uniform for \(0<\Delta-\zeta\le\Delta\). The endpoint of zero weight has no effect. Thus (E3) is asymptotic to
\[
 2\pi K_FM_\infty^{-5}\sqrt{\frac2{m(x)}}
 \Delta^5 B(1/2,11/2).
\]
Using \(B(1/2,11/2)=63\pi/256\), the prefactor equals
\(M_\infty^{-5}/\sqrt{m(x)}\). Divide by \(\Sigma(x)\). \(\square\)

The complete velocity law has support \([-V(x),V(x)]\). Here occupation of arbitrarily small positive energy follows from the global positive tracer: if \({\cal F}(e)=0\) for some small \(e>0\), then (E2) would give \(Q(s)=0\) for \(s\le e\), a contradiction. Thus the support argument does not require \(f\) to be pointwise positive at every small energy.

If
\[
 A_x=\lim_{|w|\uparrow V(x)}
          \frac{p_x(w)}{(\psi(x)-w^2/2)^5},
\]
then
\[
 m(x)=\frac{M_\infty^{-10}}{\Sigma(x)^2A_x^2}.            \tag{E9}
\]
For \(M_\infty=1\), this is precisely the earlier local mass formula. If the total mass is unknown, the leading amplitude alone carries the common calibration factor \(M_\infty^{-5}\); it must not be dropped. Formula (E9) is not a claim that the *entire* velocity law cannot identify the total mass.

### E4. Complete finite-aperture laws identify the global mass even without exterior matching

The exact global identifiability proof can also dispense with compact exterior support.

#### Theorem E6. Global exact identification under finite mass

Let two regular models satisfy E0 with the same global Plummer tracer. Their finite positive total masses need not be specified in advance or assumed equal. If their complete conditional LOS velocity laws agree for almost every \(x\in(0,A)\), then their entire mass functions and potentials agree.

The conclusion remains true when the data are the joint law of an observed projected radius with positive selection density on \((0,A)\) and a velocity corrupted by the same known independent additive error kernel at each radius.

**Proof.** Escape support gives equality of \(\psi_1,\psi_2\) on the aperture, first almost everywhere and then everywhere by continuity. Hence \(m_1=m_2\) there.

Set
\[
 q_i(u)=\frac12\int_u^\infty\nu(s)m_i(s)\,ds,\qquad
 H=q_1-q_2,\qquad T={\cal B}H.
\]
Here \({\cal B}h(x)=\int_x^\infty h(u)(u-x)^{-1/2}\,du\) is the Abel projection.
Because the total masses are finite,
\[
 m_i(u)=O(u^{-3/2}),\quad
 q_i(u)=O(u^{-3}),\quad
 q_i'(u)=O(u^{-4})\qquad(u\to\infty).
\]
Consequently
\[
 T(x)=O(x^{-5/2}),\qquad T'(x)=O(x^{-7/2})
\]
at infinity. All the Abel compositions and integrations by parts below are absolutely convergent away from zero.

Equality of the LOS laws gives \(T=0\) on \((0,A)\). Equality of the potentials gives \(H'=0\) there, so \(H\) is constant. Double-Abel inversion, followed by integration by parts using the displayed decay and \(T(A)=0\), gives
\[
 \widetilde H(u)
 =-\frac1{2\pi}\int_A^\infty T(y)(y-u)^{-3/2}\,dy,
 \qquad u< A.                                             \tag{E10}
\]
This agrees with \(H\) on the aperture. It is real analytic on \((-\infty,A)\): on a compact subinterval every differentiated kernel is dominated by an integrable multiple of \(|T(y)|\), and the local binomial series converges uniformly under the integral. It tends to zero at negative infinity, since \(T\in L^1([A,\infty))\). Therefore its constant value on \((0,A)\) extends analytically to the whole interval and is zero.

For completeness, uniqueness of this unbounded-support tail transform does not require unverified ordinary moments \(\int y^nT(y)\,dy\). Differentiate (E10) at \(u=-1\). For every integer \(n\ge0\),
\[
 \int_A^\infty T(y)(y+1)^{-3/2-n}\,dy=0.                 \tag{E11}
\]
Put \(z=(y+1)^{-1}\). These are the polynomial moment identities of the finite signed weight
\(T(y)(y+1)^{-3/2}dy\) on the compact \(z\)-interval
\([0,(A+1)^{-1}]\). More explicitly, the function
\[
 g(z)=T(z^{-1}-1)\quad(z>0),\qquad g(0)=0
\]
is continuous on that compact interval because \(T(y)\to0\). Approximate \(g\) uniformly by polynomials in \(z\) and use (E11). The limit gives
\[
 \int_A^\infty T(y)^2(y+1)^{-3/2}\,dy=0.
\]
Hence \(T=0\) on the tail as well. Abel inversion then gives \(H=0\) globally, and \(H'=-\nu(m_1-m_2)/2\) gives \(m_1=m_2\). The total mass limits and potentials therefore coincide.

For the known-error extension, each true conditional velocity law at a positive radius has compact support. The characteristic function of any known probability-error kernel is nonzero near zero; equality of convolved laws therefore gives equality of the true characteristic functions near zero. Their entire extensions and analytic uniqueness give equality of the true conditional laws. This is Lemma I2 in Part II, and the preceding argument applies. \(\square\)

This is exact infinite-information identification. Its analytic tail continuation is not a uniform stable recovery theorem for mass outside the observed aperture.

#### Corollary E6a. A general known-tracer Abel uniqueness theorem

The same exact conclusion holds for any globally known, locally regular tracer \(\nu(u)>0\) satisfying
\[
 \nu(u)=O(u^{-\gamma})\quad(u\to\infty),\qquad \gamma>1,
\]
provided each model has finite positive total mass and realizes this tracer by a nonnegative completely isotropic DF. Impose the same local regularity as Theorem E6. Complete conditional LOS laws are observed on the full aperture \((0,A)\), with all positive radii arbitrarily close to zero included. A first radial mass-moment budget and a prescribed exterior potential are not required.

**Proof.** Positivity of the tracer at arbitrarily large radii excludes a positive gap in the low-energy occupation: if \({\cal F}(e)=0\), the density at every radius with \(\Psi(r)\le e\) would be zero by the isotropic density integral. Since \(\Psi(r)\to0\), this is impossible. Hence at each positive projected radius the velocity support again reaches \(\sqrt{2\psi(x)}\), and equal laws give equal \(\psi\) and \(m\) on the aperture.

The tracer surface density and second projected moment are finite at positive radii. The isotropic Jeans identity gives the same pressure \(q_i\) as in Theorem E6. Its boundary value at infinity is zero, for example from the velocity bound and \(q_i(u)\le2\psi_i(u)\nu(u)/3\). Finite total mass and the assumed tracer tail give
\[
 q_i(u)=O(u^{-\gamma-1/2}),\qquad
 q_i'(u)=O(u^{-\gamma-3/2}),
\]
\[
 T(x)=O(x^{-\gamma}),\qquad
 T'(x)=O(x^{-\gamma-1}).
\]
In particular \(T\in L^1([A,\infty))\), \(T(x)\to0\), and all tail inversions in (E10) converge. Since \(\nu>0\) globally, \(H'=0\) on the aperture and \(H'=0\) globally after tail uniqueness are equivalent to the corresponding statements for \(m_1-m_2\). The analytic extension and compact-variable moment argument (E10)–(E11) therefore apply verbatim. The known-error extension also uses only bounded true velocities at each positive radius. \(\square\)

This corollary generalizes the exact identification mechanism only. The Plummer-specific low-energy coefficients and the quantitative rates in the remaining sections are not asserted for arbitrary tracers. If observations start at a positive inner radius, the same reasoning identifies the mass profile only at and beyond that radius; it does not resolve the unobserved interior distribution.

### E5. A scalar tail budget gives a uniform low-energy remainder

For the rest of this section fix total mass one and assume
\[
 \int_0^\infty r\,dM(r)\le K<\infty.                      \tag{E12}
\]
This is a scalar prior on the first radial moment of the total mass distribution. It does not specify the exterior density or potential function.

#### Lemma E7. Uniform potential and augmented-density tail control

Let
\[
 R_0=\max(1,K),\qquad E_0=\frac1{4R_0},\qquad
 C_Q=32(K+1).
\]
Then every model satisfying (E12) has, for \(0< s\le E_0\),
\[
 \left|\frac{Q(s)}{s^5}-1\right|\le C_Qs.                 \tag{E13}
\]

**Proof.** The mass budget gives
\[
 1-M(r)\le K/r.
\]
Hence
\[
 0\le\frac1r-\Psi(r)
 =\int_r^\infty\frac{1-M(t)}{t^2}\,dt
 \le\frac{K}{2r^2}.                                      \tag{E14}
\]
At \(r=R_0\ge K\), this implies
\(\Psi(R_0)\ge1/(2R_0)>E_0\), so \(r(s)\ge R_0\) whenever \(s\le E_0\). On this range,
\[
 \frac1{2r}\le\Psi(r)\le\frac1r,
\]
and therefore \(1/r(s)\le2s\). Multiplying (E14) by \(r(s)\) now yields
\[
 1-Ks\le sr(s)\le1,\qquad Ks\le1/4.
\]
Consequently
\[
 \frac{Q(s)}{s^5}
 =[sr(s)]^{-5}[1+r(s)^{-2}]^{-5/2}.
\]
The upper bound is
\[
 [1-Ks]^{-5}\le1+29Ks,
\]
by the mean-value bound \(5(4/3)^6<29\).
The lower bound is
\[
 [1+r(s)^{-2}]^{-5/2}
 \ge1-\tfrac52 r(s)^{-2}
 \ge1-10s^2.
\]
Since \(s\le1/4\), these imply (E13). \(\square\)

#### Theorem E8. Uniform cumulative remainder without differentiating \(f\)

Let
\[
 E_1=\min(E_0/2,1/4),\qquad
 C_F=10+3C_Q.
\]
Then, for every model in the budget class and \(0< E\le E_1\),
\[
 \left|\frac{{\cal F}(E)}{K_FE^{9/2}}-1\right|
 \le C_F\sqrt E,\qquad K_F=\frac{64\sqrt2}{63\pi^2}.       \tag{E15}
\]

**Proof.** Combining (E5) with (E13) gives
\[
 A(E):=\int_0^E{\cal F}(t)\,dt
 =aE^p(1+r(E)),\quad
 a=\frac{B(6,1/2)}{2\pi^2\sqrt2},\quad p=\frac{11}{2},
 \quad |r(E)|\le C_QE                                   \tag{E16}
\]
for \(E\le E_0\). The error bound follows by replacing \(t\) by \(E\) in the nonnegative beta-weighted error majorant.

In the monotone difference quotients of Lemma E3 choose \(h=\sqrt E\). Then \(h\le1/2\) and \((1+h)E\le E_0\), so both quotients use (E16). The upper quotient, divided by \(apE^{p-1}\), differs above one by at most
\[
 \frac{p-1}{2}(1+h)^{p-2}h
 +\frac{C_QE}{ph}\big((1+h)^{p+1}+1\big)
 \le (10+3C_Q)\sqrt E.
\]
Here \(p=11/2\), \(h\le1/2\), and the numerical bounds
\((p-1)(3/2)^{p-2}/2<10\) and
\(((3/2)^{p+1}+1)/p<3\) were used.
The lower quotient differs below one by at most
\[
 \frac{p-1}{2}h+\frac{2C_QE}{ph},
\]
which is smaller than the same bound. Since \(ap=K_F\), (E15) follows. \(\square\)

The square-root loss in (E15) is a proved upper remainder from a monotone-primitive argument. No optimality of that remainder is asserted.

The ordinary Plummer mass distribution has
\[
 \int_0^\infty r\,dM_0(r)
 =3\int_0^\infty r^3(1+r^2)^{-5/2}\,dr=2.
\]
Thus for every \(K\ge2\) the budget class contains the standard Plummer two-component model, with any fixed \(0<\eta<1\). This supplies a nonempty physical example, not an assertion that every nonnegative radial density admits the required isotropic distribution functions.

#### Explicit physical models with no exact Plummer exterior

The enlarged class also contains models outside every exact-exterior-matching subclass used earlier. Fix \(0<\eta<1\), and choose a scale \(b\) with
\[
 \max\{\eta,3/7\}< b^2<1.
\]
Set
\[
 \Psi_b(r)=(r^2+b^2)^{-1/2},\quad
 M_b(r)=\frac{r^3}{(r^2+b^2)^{3/2}},\quad
 D_b(r)=\frac{3b^2}{4\pi}(r^2+b^2)^{-5/2}.
\]
The total mass is one and its first radial mass moment is \(2b<2\). Keep the stellar density \(\eta\,3(1+r^2)^{-5/2}/(4\pi)\), and use the difference from \(D_b\) for the dark component. Their augmented densities at \(s=\Psi_b(r)\in(0,1/b]\) are built from
\[
 Q_b(s)=s^5[1+(1-b^2)s^2]^{-5/2},\qquad
 Q_b''(s)=5s^3\frac{4-3(1-b^2)s^2}{[1+(1-b^2)s^2]^{9/2}}.
\]
Since \(b^2>3/7\),
\[
 0< Q_b''(s)\le20s^3\quad(0< s\le1/b).
\]
The stellar augmented-density second derivative is therefore positive. The dark augmented density has second derivative
\[
 \frac3{4\pi}\bigl(20b^2s^3-\eta Q_b''(s)\bigr)
 \ge\frac3{4\pi}20(b^2-\eta)s^3>0.
\]
Both first derivatives vanish at zero. The Eddington Abel formula
\[
 f_D(E)=\frac1{\sqrt8\pi^2}
       \int_0^E\frac{D''(s)}{\sqrt{E-s}}\,ds
\]
therefore supplies nonnegative isotropic mass distribution functions realizing both components. The sum is self-consistent with \(\Psi_b\) by the displayed Poisson density. Because \(b\ne1\), this potential is unequal to \((1+r^2)^{-1/2}\) at every finite radius and hence never matches the prescribed Plummer exterior on a tail. Thus for every fixed \(\eta\in(0,1)\) and \(K\ge2\), the scalar-budget class includes explicit physical models outside the earlier exact-exterior class.

### E6. Uniform local physical constants require no exact exterior

Fix \(0< a< A\), \(0<\eta<1\), and let the stellar mass density be
\(\eta\,3\nu/(4\pi)\). Both stellar and dark components have nonnegative isotropic distribution functions; total mass is one.

For each component, its density is nondecreasing as a function of \(\Psi\), by the positive integral in (E2). Hence the total density decreases with radius. Its value at a radius is bounded by its average interior density. Using
\[
 4\pi D_{\rm tot}(u)=3m(u)+2um'(u)
\]
gives
\[
 -\frac{3m(u)}{2u}\le m'(u)\le0.
\]
The known stellar mass and total mass bounds also give
\[
 \eta(1+u)^{-3/2}\le m(u)\le u^{-3/2},\qquad
 \eta(1+u)^{-1/2}\le\psi(u)\le u^{-1/2}.                  \tag{E17}
\]
These are the same physical inequalities as Lemma ST1, but no exterior equality is used in their proof.

For \(x\in[a,A]\) and \(u\in[x,x+1]\), one may therefore take
\[
 m_-=\eta(A+2)^{-3/2},\quad m_+=a^{-3/2},\quad
 L=\frac3{2a^{5/2}},
\]
\[
 \psi_-=\eta(1+A)^{-1/2},\quad \psi_+=a^{-1/2},\quad
 v_-=\sqrt{2\psi_-},\quad v_+=\sqrt{2\psi_+}.              \tag{E18}
\]
They depend only on \(a,A,\eta\), not on a prescribed exterior radius or function.

#### Theorem E9. Uniform exterior-free projected-wing remainder

Under (E12) and the physical assumptions in this section, choose
\[
 0<\Delta_0\le\min\{E_1,m_-/2,\psi_-/2,1\},
\]
and put
\[
 C_m=\frac{L}{4m_-^2},\qquad
 C_{\rm edge}=C_m+C_F(1+C_m).
\]
For all models, \(x\in[a,A]\), and
\(\Delta=\psi(x)-w^2/2\in(0,\Delta_0]\),
\[
 p_x(w)=\frac{\Delta^5}{\Sigma(x)\sqrt{m(x)}}(1+e_x(\Delta)),
 \qquad
 |e_x(\Delta)|\le C_{\rm edge}\sqrt\Delta.                \tag{E19}
\]

**Proof.** The spatial change of variables in Theorem I5 gives the positive kernel ratio
\[
 r_m(\zeta)=\frac{\sqrt{m(x)\bar m_y}}{m(x+y)},\qquad
 |r_m(\zeta)-1|\le\frac{3L\zeta}{m_-^2}.
\]
The low-energy input is now the cumulative estimate (E15), rather than an exact power law:
\[
 {\cal F}(\Delta-\zeta)
 =K_F(\Delta-\zeta)^{9/2}(1+r_F(\Delta-\zeta)),
 \qquad |r_F(s)|\le C_F\sqrt s.
\]
Under the reference beta weight,
\(\mathbb E\zeta=\Delta/12\), so
\[
 |\mathbb E r_m-1|\le C_m\Delta.
\]
As \(r_m\ge0\),
\[
 |\mathbb E[r_m(1+r_F)]-1|
 \le C_m\Delta+C_F\sqrt\Delta(1+C_m\Delta)
 \le C_{\rm edge}\sqrt\Delta.
\]
The leading beta coefficient is again one. The cutoff \(\Delta_0\le m_-/2\) keeps the contributing spatial interval within \(x\le u\le x+1\). Divide by \(\Sigma(x)\). \(\square\)

### E7. High-moment interface for subsequent statistical theorems

The physical statements above supply an explicit input to either moment or quantile estimation. No new statistical optimality claim is made in this section.

Let
\[
 c_k=\frac1{32}B(k+1/2,6),\quad
 \rho=1-\frac{2\Delta_0}{v_+^2}\in(0,1),\quad
 D=\frac{\Sigma_+\sqrt{m_+}}{v_-^{11}}+c_0.
\]
Then the proof of Theorem I6, now using (E19), gives
\[
 \left|
 \frac{\mu_{2k}(x)}
 {c_kV(x)^{2k+11}/(\Sigma(x)\sqrt{m(x)})}
 -1\right|
 \le
 \epsilon_k^{\rm free}:=
 \frac{\sqrt3\,C_{\rm edge}v_+}{\sqrt{k+13/2}}
       +\frac{D\rho^k}{c_k}.                            \tag{E20}
\]
Indeed, under the exact reference moment weight,
\[
 \mathbb E\Delta=\frac{3V(x)^2}{k+13/2},
\]
and Jensen's inequality gives
\(\mathbb E\sqrt\Delta\le\sqrt{\mathbb E\Delta}\).
The central-region bound is unchanged. Thus
\(\epsilon_k^{\rm free}=O(k^{-1/2})\) uniformly over the class with parameters \(a,A,\eta,K\).

The same algebraic two-moment reconstruction as I7 now has deterministic log-potential error \(O(k^{-3/2})\) and log-mass error \(O(k^{-1/2})\). These orders follow from replacing \(r_k=O(k^{-1})\) by
\(r_k=-\log(1-\epsilon_k^{\rm free})=O(k^{-1/2})\) in the exact formulas for \(a_k,b_k\). They do not rely on differentiating empirical radial profiles.

For the kinetic-energy variable \(W_{\rm kin}=V_{\rm los}^2/2\), integrating (E19) also gives
\[
 \Pr(W_{\rm kin}>\psi(x)-s\mid X=x)
 =\frac{s^6}{3\Sigma(x)\sqrt{2m(x)\psi(x)}}
       (1+O(\sqrt s)),                                  \tag{E21}
\]
uniformly for small \(s\). The additional Jacobian
\([2(\psi(x)-\Delta)]^{-1/2}\) contributes only a relative \(O(s)\) term because \(\psi\ge\psi_->0\).

Both (E20) and (E21) have constants depending only on \(a,A,\eta,K\). There is no parameter \(B\) and no prescribed exterior profile.

### E8. Boundaries of the conclusion

1. Finite mass alone gives the leading cumulative asymptotic and exact identification. The uniform remainders use the stated scalar tail budget.
2. The budget is still a prior. It is materially weaker in form than exact knowledge of an exterior potential function, but is not a claim of assumption-free inference.
3. The transfer theorem controls the cumulative \({\cal F}\), not \(f\) pointwise.
4. If total mass is not known, the leading coefficient carries \(M_\infty^{-5}\); omitting it would give the wrong local mass calibration.
5. Exact global identification under finite-aperture laws is not stable recovery of the unobserved global exterior.
6. The single-radius *exact* fractional wing inversion of I4 used an exactly known low-energy DF. It is not imported unchanged into this exterior-free model, whose low-energy DF is known only asymptotically.
7. All uniform local recovery statements are on positive-radius annuli. No automatic center-uniform constants are asserted.
8. A minimax lower bound matching any statistical rate, or a proof that the \(O(\sqrt E)\) transfer is sharp, remains outside this section.

---

## Part VII. Uniform calibration with scalar fractional radial mass budgets

### Common physical class and notation

Fix
\[
 0< a< A,\qquad 0<\eta<1,\qquad 0< p\le1,\qquad 0< K<\infty.
\]
Consider the inherited regular spherical stationary two-component equilibria with nonnegative completely isotropic stellar and dark distribution functions, globally fixed stellar mass density
\[
 D_\star(r)=\eta\frac3{4\pi}(1+r^2)^{-5/2},
\]
known total mass one, and the single scalar tail budget
\[
 \int_0^\infty r^p\,dM(r)\le K.                         \tag{C01}
\]
No exterior density, potential, mass profile or matching radius is prescribed. Write
\[
 \Psi(r)=\int_r^\infty\frac{M(t)}{t^2}\,dt,\qquad
 \psi(u)=\Psi(\sqrt u),\qquad m(u)=\frac{M(\sqrt u)}{u^{3/2}},
\]
\[
 \nu(u)=(1+u)^{-5/2},\qquad \Sigma(x)=\frac43(1+x)^{-2}.
\]
The stellar number DF \(f\ge0\) realizes \(\nu\). Let
\[
 Q(s)=\nu(r(s)^2),\qquad r(s)=\Psi^{-1}(s),\qquad
 \mathcal F(E)=\int_0^E f(t)\,dt,
\]
for sufficiently small positive energies. The velocity law is denoted by \(p_x(z)\), to distinguish its density from the fixed budget exponent \(p\). Its support endpoint is
\(V(x)=\sqrt{2\psi(x)}\).

For nonempty examples, the unit Plummer model has
\[
 K_{\rm P}(p)=\int_0^\infty r^p\,dM_0(r)
 =\frac32 B\left(\frac{p+3}{2},\frac{2-p}{2}\right)<\infty.
                                                               \tag{C02}
\]
In particular \(K_{\rm P}(1)=2\). For \(K\ge K_{\rm P}(p)\), the physical family in Part VI with
\[
 \max\{\eta,3/7\}< b^2<1,\qquad
 \Psi_b(r)=(r^2+b^2)^{-1/2}
\]
also belongs to this class: its radial budget is \(b^pK_{\rm P}(p)\), both component DFs are nonnegative by the proved augmented-density second-derivative criterion, and its exterior never equals the original scale-one Plummer exterior. The theorems apply to any nonempty budget class; this example is a sufficient nonemptiness certificate, not a necessary threshold on \(K\).

### C1. A uniform derivative estimate for the augmented density

Set
\[
 R=\max\{1,(4K)^{1/p}\},\qquad E_0=\frac1{4R},\qquad
 C_{Q'}=29\,2^pK+14.                                    \tag{C03}
\]

#### Theorem C1

For almost every \(s\in(0,E_0]\),
\[
 Q'(s)=\frac{5r(s)^3}{M(r(s))(1+r(s)^2)^{7/2}},           \tag{C04}
\]
and, uniformly over the common physical class,
\[
 \left|\frac{Q'(s)}{5s^4}-1\right|\le C_{Q'}s^p.         \tag{C05}
\]
The derivative formula and estimate require no derivative of \(M\).

**Proof.** The budget gives
\[
 1-M(r)\le Kr^{-p}.
\]
Since \(R^p\ge4K\), \(M(r)\ge3/4\) for \(r\ge R\). In particular
\[
 \Psi(R)\ge\frac{M(R)}R\ge\frac3{4R}>E_0,
\]
so \(r(s)\ge R\) for \(s\le E_0\). On this range
\[
 \frac1{2r}\le\frac{M(r)}r\le\Psi(r)\le\frac1r,
 \qquad r(s)^{-1}\le2s.
\]
Put
\[
 t=2^pKs^p.
\]
Then \(t\le1/(4\,2^p)\le1/4\) and
\[
 1-t\le M(r(s))\le1,\qquad
 1-t\le sr(s)\le1.                                    \tag{C06}
\]

On every compact radial subinterval of \([R,\infty)\), the potential is absolutely continuous and its derivative is \(-M(r)/r^2\) almost everywhere, bounded away from zero in magnitude there. Its inverse is locally absolutely continuous; the ordinary absolutely-continuous chain rule gives (C04) almost everywhere. For the regular physical models this is also the usual classical derivative calculation. It does not differentiate \(M\).

Rearranging (C04),
\[
 \frac{Q'(s)}{5s^4}
 =[sr(s)]^{-4}M(r(s))^{-1}[1+r(s)^{-2}]^{-7/2}.          \tag{C07}
\]
The upper bound from (C06) is
\[
 \frac{Q'(s)}{5s^4}\le(1-t)^{-5}\le1+29t,
\]
because \(5(4/3)^6<29\). The first two factors in (C07) are at least one, so its lower bound is
\[
 \frac{Q'(s)}{5s^4}\ge[1+r(s)^{-2}]^{-7/2}
 \ge1-\frac72r(s)^{-2}\ge1-14s^2.
\]
Finally \(E_0\le1/4\) and \(0< p\le1\) imply \(s^2\le s^p\), proving (C05). \(\square\)

### C2. Exact cumulative Abel inversion and lossless remainder transfer

Define
\[
 K_F=\frac{64\sqrt2}{63\pi^2},\qquad C_F=C_{Q'}.
\]

#### Theorem C2

For every \(0< E\le E_0\),
\[
 \mathcal F(E)
 =\frac1{2\pi^2\sqrt2}
       \int_0^E\frac{Q'(s)}{\sqrt{E-s}}\,ds,             \tag{C08}
\]
where \(Q'\) is its almost-everywhere derivative. Consequently
\[
 \left|\frac{\mathcal F(E)}{K_FE^{9/2}}-1\right|
 \le C_F E^p.                                         \tag{C09}
\]
Neither a derivative of \(f\) nor a derivative of an asymptotic expansion is used.

**Proof.** The exact isotropic density identity is
\[
 Q(s)=4\pi\sqrt2\int_0^s f(t)(s-t)^{1/2}\,dt.
\]
The cumulative \(\mathcal F\) is finite on the energy interval under consideration. For example, for a slightly larger admissible energy \(s_+>E\), the positive density integral bounds \(\mathcal F(E)\) by \(Q(s_+)/[4\pi\sqrt{2(s_+-E)}]\). Such a larger energy exists even when \(E=E_0\), because \(\Psi(R)>E_0\).

Use the exact identity
\[
 (s-t)^{1/2}=\frac12\int_t^s(v-t)^{-1/2}\,dv.
\]
Nonnegativity permits Tonelli's theorem, giving
\[
 Q(s)=\int_0^s D(v)\,dv,\qquad
 D(v)=2\pi\sqrt2\int_0^v\frac{f(t)}{\sqrt{v-t}}\,dt.      \tag{C10}
\]
For every compact energy interval from zero, the integral of \(D\) is the finite value of \(Q\) at its endpoint. Thus \(Q\) is absolutely continuous there and \(Q'=D\) almost everywhere. This is an exact weak-derivative argument, not differentiation of a low-energy asymptotic.

Apply Tonelli once more:
\[
 \begin{aligned}
 \int_0^E\frac{Q'(s)}{\sqrt{E-s}}\,ds
 &=2\pi\sqrt2\int_0^E f(t)
       \left[\int_t^E\frac{ds}{\sqrt{(s-t)(E-s)}}\right]dt\\
 &=2\pi^2\sqrt2\int_0^E f(t)\,dt.
 \end{aligned}
\]
The inner beta integral is \(B(1/2,1/2)=\pi\), proving (C08) for every \(E\) in the interval.

Insert (C05) in the nonnegative Abel integral (C08). The leading coefficient is
\[
 \frac{5B(5,1/2)}{2\pi^2\sqrt2}
 =\frac{5(256/315)}{2\pi^2\sqrt2}=K_F.
\]
The relative remainder is bounded by
\[
 C_{Q'} E^p\frac{B(5+p,1/2)}{B(5,1/2)}\le C_FE^p,
\]
because the ratio is the expectation of a number in \([0,1]\) raised to \(p\) under a beta probability weight. This proves (C09). \(\square\)

The previously proved primitive identity \(\int Q/\sqrt{E-s}=2\pi^2\sqrt2\int\mathcal F\) remains correct. Applying monotonicity to that identity lost half the remainder exponent. Formula (C08) avoids that loss by using the available exact geometric first derivative of \(Q\). It still does not assert a pointwise asymptotic for \(f\).

### C3. Uniform wings, energy tails, and paired high moments

For a common set of constants covering both statistical experiments below, write \(a_0=a/2\). The physical inequalities in E17 give, on \(x\in[a_0,A]\) and \(u\in[x,x+1]\),
\[
 m_-\le m(u)\le m_+,\quad |m'(u)|\le L,
 \quad \psi_-\le\psi(x)\le\psi_+,
\]
with explicit choices
\[
 m_-=\eta(A+2)^{-3/2},\quad m_+=a_0^{-3/2},\quad
 L=\frac3{2a_0^{5/2}},
\]
\[
 \psi_-=\eta(1+A)^{-1/2},\quad \psi_+=a_0^{-1/2},\quad
 v_-=\sqrt{2\psi_-},\quad v_+=\sqrt{2\psi_+}.             \tag{C11}
\]
For clarity, these bounds follow from nonnegative isotropic component DFs: the total density decreases radially, hence
\(-3m/(2u)\le m'\le0\); the fixed stellar mass and total mass give
\(\eta(1+u)^{-3/2}\le m(u)\le u^{-3/2}\) and
\(\eta(1+u)^{-1/2}\le\psi(u)\le u^{-1/2}\).
No additional smoothness ball or exterior condition is needed on a positive annulus.

Set
\[
 C_m=\frac{L}{4m_-^2},\qquad
 C_{\rm edge}=C_m+C_F(1+C_m),
\]
and choose a fixed positive cutoff
\[
 \Delta_0\le\min\{E_0,m_-/2,\psi_-/2,1,
                         (2C_{\rm edge})^{-1/p}\}.     \tag{C12}
\]

#### Theorem C3

Uniformly over the common physical class, \(x\in[a_0,A]\), and
\(0<\Delta=\psi(x)-z^2/2\le\Delta_0\),
\[
 p_x(z)=\frac{\Delta^5}{\Sigma(x)\sqrt{m(x)}}
             [1+e_x(\Delta)],\qquad
 |e_x(\Delta)|\le C_{\rm edge}\Delta^p.                 \tag{C13}
\]
The conditional kinetic-energy tail therefore satisfies
\[
 \Pr(Z^2/2>\psi(x)-s\mid X=x)
 =c(x)s^6[1+e_x^{\rm kin}(s)],
\]
\[
 c(x)=\frac1{3\sqrt2\,\Sigma(x)\sqrt{m(x)\psi(x)}},
 \qquad |e_x^{\rm kin}(s)|\le C_{\rm kin}s^p             \tag{C14}
\]
for \(0< s\le\Delta_0\), with the valid uniform choice
\[
 C_{\rm kin}=C_{\rm edge}
                 +\frac2{\psi_-}(1+C_{\rm edge}).
\]

Let
\[
 c_k=\frac1{32}B(k+1/2,6),\quad
 \Sigma_+=\max_{[a_0,A]}\Sigma,
\]
\[
 \rho=1-\frac{2\Delta_0}{v_+^2}\in(0,1),\qquad
 D=\frac{\Sigma_+\sqrt{m_+}}{v_-^{11}}+c_0.
\]
Then the even conditional moments obey
\[
 \mu_{2k}(x)=c_k\frac{V(x)^{2k+11}}
                    {\Sigma(x)\sqrt{m(x)}}[1+e_k(x)],
\]
\[
 |e_k(x)|\le\epsilon_{k,p}:=
 C_{\rm edge}\left(\frac{3v_+^2}{k+13/2}\right)^p
                      +\frac{D\rho^k}{c_k}
 =O(k^{-p}).                                          \tag{C15}
\]
All constants and the starting index for these uniform asymptotics depend only on the stated fixed class parameters.

**Proof.** In the LOS integral
\[
 \mathcal L(x,z)=2\pi\int_0^\infty
       \frac{\mathcal F((\Delta-\zeta(y))_+)}{\sqrt y}\,dy,
 \qquad \zeta(y)=\psi(x)-\psi(x+y),
\]
change variables from \(y\) to \(\zeta\). The positive kernel ratio relative to its leading value is
\[
 r_m(\zeta)=\frac{\sqrt{m(x)\bar m_y}}{m(x+y)},\qquad
 |r_m(\zeta)-1|\le\frac{3L\zeta}{m_-^2}.
\]
The local spatial range is within \(y\le1\) by (C12). Under the reference beta weight \(\zeta^{-1/2}(\Delta-\zeta)^{9/2}\), its mean \(\zeta\) is \(\Delta/12\), so the averaged spatial error is at most \(C_m\Delta\). The cumulative error from (C09) is at most \(C_F\Delta^p\). Positivity of the kernel therefore bounds the product error by
\[
 C_m\Delta+C_F\Delta^p(1+C_m\Delta)
 \le C_{\rm edge}\Delta^p,
\]
using \(0<\Delta\le1\), \(p\le1\). The leading beta coefficient
\(2\pi K_F\sqrt2 B(1/2,11/2)=1\) proves (C13).

Integrating the two velocity wings gives (C14). The remaining Jacobian ratio is \((1-\Delta/\psi(x))^{-1/2}\). For \(\Delta\le\psi_-/2\), its deviation from one is bounded by \(2\Delta/\psi_-\); multiplying the two positive factors and using \(s\le1\) gives the stated \(C_{\rm kin}\).

For (C15), the exact reference velocity density is proportional to
\((\psi(x)-z^2/2)^5\) on \([-V(x),V(x)]\). Its \(2k\)-moment is
\(c_k V(x)^{2k+11}/[\Sigma(x)\sqrt{m(x)}]\). Under its normalized moment weight,
\[
 \mathbb E\Delta=\frac{3V(x)^2}{k+13/2}.
\]
The concavity of \(t\mapsto t^p\) gives
\(\mathbb E\Delta^p\le(\mathbb E\Delta)^p\), bounding the wing remainder. On the complement \(\Delta>\Delta_0\), bounded true velocities and the unit integral of the true density bound the true central contribution, and the full reference integral bounds its reference central contribution; their relative sum is at most \(D\rho^k/c_k\), exactly as in Theorem I6. Since \(c_k\) is of order \(k^{-6}\), the exponential term is smaller than the displayed power for all sufficiently large \(k\). \(\square\)

For completeness, the paired-moment reconstruction is algebraic. Put
\[
 N_\ell=\mu_{2\ell}/c_\ell,\qquad
 \theta_k=\frac{\log N_{2k}-\log N_k}{2k},
\]
\[
 \psi_k=\tfrac12 e^{2\theta_k},\qquad
 m_k=\exp\{2[(2k+11)\theta_k-\log\Sigma-\log N_k]\}.
                                                               \tag{C16}
\]
For \(\epsilon_{k,p},\epsilon_{2k,p}<1\), let
\[
 r_\ell=-\log(1-\epsilon_{\ell,p}),\quad
 A_k=\frac{r_k+r_{2k}}{2k},\quad
 B_k=2[(2k+11)A_k+r_k].
\]
Then
\[
 |\log(\psi_k/\psi)|\le2A_k=O(k^{-1-p}),\qquad
 |\log(m_k/m)|\le B_k=O(k^{-p}).                        \tag{C17}
\]
These are uniform approximation bounds. They do not assert exact injectivity from any fixed finite moment order.

### C4. Sharp-rate corollaries for the observed random-radius experiments

#### Theorem C4(a): exact individual velocities

Observe independent pairs \((X_i,Z_i)\), with exact squared projected radii and true LOS velocities. The unconditional design density obeys \(g(x)\ge g_->0\) almost everywhere on \([a/2,A]\). There are constants \(C_0,C,h_0>0\), depending only on \(a,A,\eta,p,K,g_-\), with the following property.

For \(0<\delta<1\), put
\[
 t=\log\frac{12(A+2)(n+1)}\delta,\qquad
 h=(C_0t/n)^{1/(7+3p)}.                                \tag{C18}
\]
Suppose \(h\le h_0\). Let
\[
 J=\lceil(A-a)/h^{1+p}\rceil,\qquad
 x_j=a+j(A-a)/J\quad(0\le j\le J).
\]
At each grid point use the actual observations in \([x_j-h^{1+p},x_j]\). For their kinetic energies \(Z_i^2/2\), compute the empirical upper-tail quantiles \(\widehat q_{h^6}\) and \(\widehat q_{64h^6}\), with the generalized-inverse convention in Q3–Q4. Define
\[
 \widetilde\psi=2\widehat q_{h^6}-\widehat q_{64h^6},
 \quad D_q=\widehat q_{h^6}-\widehat q_{64h^6},
\]
\[
 \widetilde c=(h/D_q)^6,\qquad
 \widetilde m=[18\Sigma(x_j)^2\widetilde\psi\widetilde c^2]^{-1}.
                                                               \tag{C19}
\]
If the bin is empty, \(D_q\le0\), or \(\widetilde\psi\le0\), return fixed admissible positive values instead. Project the final \(\psi\) and \(m\) outputs onto their known physical intervals and use the nearest grid output at other target radii, with the smaller index on ties.

With probability at least \(1-\delta\), simultaneously on the closed interval \([a,A]\),
\[
 \sup|\widehat\psi-\psi|\le C h^{1+p},\qquad
 \sup|\widehat m-m|\le C h^p.                           \tag{C20}
\]
In particular the attainable uniform orders are
\[
 \psi:\ O_{\Pr}\!\left((\log n/n)^{(1+p)/(7+3p)}\right),
 \qquad
 m:\ O_{\Pr}\!\left((\log n/n)^{p/(7+3p)}\right).       \tag{C21}
\]
Keeping \(t\) in (C18) gives the stated finite-confidence dependence. Enclosed mass \(M(r)=r^3m(r^2)\) has the same rate on \([\sqrt a,\sqrt A]\).

**Proof.** Formula (C14) is exactly the input Q1 with remainder exponent \(\tau=p\). Its coefficient is bounded above and below by positive class constants. It is uniformly Lipschitz, as are \(\psi,m,\Sigma\): for example
\[
 |(\log c)'|\le\frac2{1+a/2}+\frac{L}{2m_-}
                                      +\frac{m_+}{4\psi_-}.
\]
The inversion identity \(m=(18\Sigma^2\psi c^2)^{-1}\) is exact. Thus the physical hypotheses of Q1–Q2 hold without an additional exterior assumption.

To spell out the statistical exponents, the conditional upper quantile has expansion
\[
 q_x(r)=\psi(x)-c(x)^{-1/6}r^{1/6}
                            +O(r^{(1+p)/6}).
\]
The bin width \(h^{1+p}\) preserves this error at levels \(h^6\) and \(64h^6\). Actual bin counts are at least a constant times \(nh^{1+p}\) except on a Chernoff event. Conditional on bin membership, the observations have the correct bin mixture law. Relative quantile-probability accuracy \(O(h^p)\) follows from the binomial quantile bounds whenever
\[
 n h^{1+p}\,h^6\,h^{2p}\ge C_0t,
\]
which is (C18). The two quantiles then have errors \(O(h^{1+p})\); their difference has relative error \(O(h^p)\). The construction (C19), positivity on this event, and projection give (C20). The grid union bound and interpolation are precisely Theorem Q2. One-sided bins include the aperture boundary \(A\); their small-width condition keeps them above \(a/2\). \(\square\)

The bounded-error version Q4 also transfers with \(\tau=p\). If individual velocity errors have magnitude at most \(\varepsilon\), put \(\omega=v_+\varepsilon+\varepsilon^2/2\) and choose
\[
 h=\max\{(C_0t/n)^{1/(7+3p)},\ \omega^{1/(1+p)}\}.
\]
For \(h\le h_0\), the errors remain \(O(h^{1+p})\) and \(O(h^p)\). This is a separate bounded-perturbation statement, not a treatment of Gaussian errors by truncation.

#### Theorem C4(b): known heteroscedastic Gaussian errors with uniformly bounded standard deviations

Fix a confidence parameter \(0<\delta<1\), and let \(k\) be a positive integer satisfying the remainder conditions below.

Observe independent pairs
\[
 (X_i,Y_i),\qquad Y_i=Z_i+\sigma(X_i)G_i,               \tag{C22}
\]
where the \(G_i\) are independent standard normals, independent of the true radii and velocities; \(\sigma(x)\) is known at each observed radius, measurable, and bounded by a fixed \(\bar\sigma\). Radii are exact, and \(g(x)\ge g_->0\) almost everywhere on \([a,A]\). No smoothness or full knowledge of \(g\) is required.

Use the estimator in H4, H7, H14–H19, replacing its high-moment remainder by (C15). Its relevant definitions are retained explicitly here. Choose \(k\) large enough that \(\epsilon_{k,p},\epsilon_{2k,p}\le1/2\), and set
\[
 a_H=\frac{8v_-^{11}}{15^5\Sigma_+\sqrt{m_+}},\qquad
 R_k=\frac{v_+^2+4k\bar\sigma^2}{v_-^2},
\]
\[
 J_k=\lceil(A-a)k^2\rceil,\qquad h_k=(A-a)/J_k.
\]
Partition \([a,A]\) into these equal bins. Let \(b_k\) be the **smallest positive odd integer** at least \(8\log(8J_k/\delta)\), and let
\[
 s_k=\left\lceil128a_H^{-2}k^{14}R_k^{4k}\right\rceil.  \tag{C23}
\]
In each bin with at least \(b_ks_k\) actual observations, retain its first \(b_ks_k\) observations and use \(b_k\) disjoint blocks of size \(s_k\). For \(q=2k,4k\), take the median of block means of
\[
 U_{i,q}=H_q(Y_i;\sigma(X_i)),\qquad
 \exp(ty-s^2t^2/2)=\sum_{q\ge0}H_q(y;s)t^q/q!.
\]
Project this possibly signed median onto
\([a_H k^{-6}v_-^q/2,v_+^q]\). Use the two positive projected moments in (C16), projecting \(\log V\) first and \(\log m\) second onto their known physical intervals as in H17–H18; output the resulting constant pair throughout that bin. Insufficient-count bins have a recorded failure flag and fixed admissible fallback values. These conventions define the estimator for every sample, including negative Hermite medians.

There exist constants \(C_1,C_2,C_3\), depending only on the declared fixed class and design parameters, such that
\[
 n\ge C_1 k^{16}R_k^{4k}\log(2k/\delta)                 \tag{C24}
\]
implies, with probability at least \(1-\delta\),
\[
 \sup_{[a,A]}|\log(\widehat\psi/\psi)|\le C_2k^{-1-p},
 \qquad
 \sup_{[a,A]}|\log(\widehat m/m)|\le C_3k^{-p}.         \tag{C25}
\]
An explicit sufficient sample condition before collecting constants is
\[
 n\ge\max\left\{
 \frac{2b_ks_k}{g_-h_k},\quad
 \frac{8\log(4J_k/\delta)}{g_-h_k}
 \right\}.                                           \tag{C26}
\]

For fixed confidence, class parameters and \(\bar\sigma\), choose
\(k=\lfloor c\log n/\log\log n\rfloor\), with any fixed \(0< c<1/4\), for all sufficiently large \(n\). Then the achievable uniform orders are
\[
 \psi:\ O_{\Pr}\!\left((\log\log n/\log n)^{1+p}\right),
 \qquad
 m:\ O_{\Pr}\!\left((\log\log n/\log n)^p\right).      \tag{C27}
\]
The same relative mass bound applies to \(M(r)\) on the positive annulus.

**Proof.** The Hermite identities H5–H6 are exact at each observed noise variance:
\[
 \mathbb E[H_q(Z+\sigma G;\sigma)\mid X,Z]=Z^q,
 \qquad
 \mathbb E[H_q(Z+\sigma G;\sigma)^2\mid X,Z]
                    \le(Z^2+q\sigma^2)^q.
\]
Under (C15) with remainder at most one half, the same lower moment bound as H11–H12 holds:
\(\mu_q\ge a_H k^{-6}v_-^q\), for \(q=2k,4k\). Therefore the uniform relative variance is at most \(a_H^{-2}k^{12}R_k^{4k}\). The actual-count Chernoff bound and the median-of-means argument H20–H21 give simultaneous relative moment error at most \(1/(4k)\) under (C26). Conditional independence is used given bin membership, not given an imagined common exact radius. The projection onto a positive interval cannot enlarge error to the true bin mean. H28, with the smallest allowed odd \(b_k\), turns (C26) into (C24).

The logarithm of the leading moment profile has derivative bounded by
\[
 D_\ell=(2\ell+11)\frac{m_+}{2v_-^2}
                 +\frac2{1+a/2}+\frac{L}{2m_-}=O(\ell).
\]
The true high-moment remainder contributes
\(r_\ell=-\log(1-\epsilon_{\ell,p})=O(\ell^{-p})\).
For \(\ell=k,2k\), the log binning error is \(O(kh_k)=O(k^{-1})\), and the statistical log error is also \(O(k^{-1})\). Since \(0< p\le1\), both are bounded by the required \(O(k^{-p})\) remainder. Applying the exact paired-log algebra gives potential error \(O(k^{-1-p})\) and mass error \(O(k^{-p})\). Output projections preserve these bounds, and within-bin interpolation adds \(O(k^{-2})\), no larger than either stated error, including when \(p=1\). This proves (C25).

Finally \(R_k=O(k)\) for fixed noise bound, so the logarithm of the right side of (C24) is at most \(4c\log n+o(\log n)\) at the stated choice of \(k\). The condition \(c<1/4\) ensures the sample requirement for all sufficiently large \(n\), giving (C27). \(\square\)

### Consequence at a first radial moment and precise limits

At \(p=1\), a scalar first radial mass-moment budget restores the previously obtained matched-exterior upper rates:
\[
 \begin{array}{c|cc}
 &\psi&m\\ \hline
 \text{exact velocities}&(\log n/n)^{1/5}&(\log n/n)^{1/10}\\
 \text{known Gaussian error}&(\log\log n/\log n)^2&\log\log n/\log n.
 \end{array}
\]
These are constructive sufficient rates. Their constants and starting sample sizes are not claimed to be small, and no matching minimax lower bound has been proved. They are uniform on a fixed positive annulus, including its outer aperture boundary, but not automatically uniform at the center.

Known total mass one, the globally fixed tracer, completely isotropic equilibria, exact radii and the stated error model remain substantive inputs. In particular the total-mass factor in E8–E9 cannot be silently omitted when its value is unknown. Finite mass alone still gives qualitative tail asymptotics and exact identification, but no common quantitative remainder has been established for the union of all finite-mass models. Constants are not uniform as \(p\downarrow0\) or \(K\to\infty\).

This section strengthens cumulative and projected-tail calibration. It does not establish a pointwise asymptotic for \(f\), a stable global exterior reconstruction, or an exact finite-order moment injectivity theorem.

---

## Part VIII. Quantile recovery for a general calibrated remainder exponent

### Q1. Explicit assumptions and estimator

Fix 0< a< A and 0< tau<=1. On the enlarged interval [a/2,A], suppose that the conditional distribution of the nonnegative squared velocity W=Z^2/2 has upper endpoint psi(x), is continuous, and satisfies

    P(W>psi(x)-s | X=x)=c(x)s^6[1+e_x(s)],
    |e_x(s)|<=K s^tau,              0< s<=s0.             (Q1)

All constants here are uniform over the model class. Assume psi and c have known positive lower and upper bounds and known Lipschitz bounds. The known positive function Sigma also has such bounds. Assume the physical identity

    m(x)=[18 Sigma(x)^2 psi(x)c(x)^2]^-1               (Q2)

holds, with m uniformly Lipschitz and bounded in a known compact positive interval. The iid radius design has a density bounded below by a fixed g_->0 on [a/2,A]. This is a lower bound for the unconditional sampling density; observations outside this interval can be discarded.

All these hypotheses hold in the matched-exterior physical class with tau=1. The primitive argument in Part VI supplies tau=1/2 under a fixed first radial mass moment bound; the stronger calibration in Part VII supplies tau=p under a fixed p-th radial mass moment bound, including tau=1 when p=1. The present argument does not assume an exact exterior or a pointwise low-energy DF formula; its input is the actual conditional tail (Q1).

Fix a target x in [a,A]. For 0< h<=h0, use the one-sided bin

    I_x=[x-h^(1+tau),x],       p=h^6.                  (Q3)

The deterministic constant h0 is small enough that the bin lies in [a/2,A], all tail probabilities up to 128p lie within the uniform tail neighborhood, and the positivity conditions below hold. Let N_x be the number of actual observations in the bin. If N_x>0, form the empirical upper-tail quantiles qhat_p and qhat_(64p) of W from these observations, using inf{w:F_N(w)>=1-r} for tail level r. Set

    psitilde=2qhat_p-qhat_(64p),
    Deltaq=qhat_p-qhat_(64p),
    ctilde=(h/Deltaq)^6,
    mtilde=[18 Sigma(x)^2 psitilde ctilde^2]^-1.        (Q4)

The last two expressions are evaluated only when N_x>0, Deltaq>0 and psitilde>0. Otherwise return fixed values inside the known positive psi and m intervals. Finally project the two outputs separately onto those intervals. This makes the estimator defined on every possible sample.

### Q2. Pointwise high-probability bound

**Theorem Q1.** There are h0,C0,C1>0, depending only on the declared uniform constants and tau, such that, for t>=1, h<=h0 and

    n h^(7+3tau)>=C0 t,                               (Q5)

the estimator (Q3)--(Q4) satisfies

    |psihat-psi(x)|<=C1 h^(1+tau),
    |mhat-m(x)|<=C1 h^tau                             (Q6)

with probability at least 1-5e^-t, uniformly in the target x and the model.

*Proof.* Write q_x(r) for the population upper-tail quantile at radius x. Choose s0 smaller if necessary so that K s0^tau<=1/2. The inverse of (Q1) then gives, uniformly for small r,

    q_x(r)=psi(x)-c(x)^(-1/6)r^(1/6)
                         +O(r^((1+tau)/6)).           (Q7)

Indeed, if r=c(x)s^6[1+e_x(s)] and d=(r/c(x))^(1/6), then s and d are comparable and |d-s|<=C s^(1+tau). Continuity and strict increase near the endpoint, as supplied by the physical density, justify the equality inversion; more generally the same conclusion follows from the two enclosing tail bounds with generalized quantiles.

A quantile of a mixture lies between the infimum and supremum of the corresponding component quantiles. Because psi and c^(-1/6) are uniformly Lipschitz, the population bin quantile obeys

    q_I(r)=psi(x)-c(x)^(-1/6)r^(1/6)
                 +O(r^((1+tau)/6)+h^(1+tau))          (Q8)

for r=p or 64p and also for their sufficiently small relative perturbations. This argument uses the actual bin mixture and does not replace random radii by exact-radius samples.

The bin probability is at least g_- h^(1+tau). A Chernoff bound gives

    N_x>=n g_- h^(1+tau)/2

except with probability exp[-n g_- h^(1+tau)/8], at most e^-t after increasing C0 and decreasing h0. Conditional on bin membership, observations within the bin are independent with its conditional distribution. Multiplicative binomial comparison at population quantiles with tail probabilities r(1+epsilon) and r(1-epsilon) yields

    q_I(r(1+epsilon))<=qhat_r<=q_I(r(1-epsilon))        (Q9)

except with probability at most 2 exp(-N_x r epsilon^2/3), for 0< epsilon<=1/2. This comparison uses the specified empirical quantile and remains valid when N_x r is nonintegral.

On successful counts take epsilon=sqrt(6t/(N_x p)). From (Q5),

    N_x p>=c n h^(7+tau)>=c C0 t h^(-2tau),

so epsilon<=C h^tau<=1/2. At each r=p,64p the stochastic change in the leading term of (Q8) is at most C h epsilon=O(h^(1+tau)). The two quantile failure probabilities sum to at most 4e^-2t. Consequently,

    qhat_p=psi(x)-alpha(x)h+O(h^(1+tau)),
    qhat_(64p)=psi(x)-2alpha(x)h+O(h^(1+tau)),
    alpha(x)=c(x)^(-1/6).                             (Q10)

The coefficient alpha has uniform positive bounds. Thus Deltaq=alpha h[1+O(h^tau)]>0 and psitilde=psi+O(h^(1+tau))>0 for sufficiently small h0. Neither fallback is used on this event. The c estimate has relative error O(h^tau), so the smooth positive-parameter identity (Q2) gives the m bound in (Q6). Projection cannot enlarge error to the true target. Combining the count and quantile events proves the probability claim. QED.

### Q3. Uniform recovery, boundary, and the exterior-free specialization

**Theorem Q2.** For 0< delta<1, set

    t=log[12(A+2)(n+1)/delta],
    h=(C0 t/n)^(1/(7+3tau)),                          (Q11)

increasing C0 to at least one if necessary. Suppose h<=h0. Use exactly the grid

    J=ceil[(A-a)/h^(1+tau)],
    x_j=a+j(A-a)/J,             j=0,...,J.             (Q12)

At each grid point use (Q3)--(Q4); at every other target use the nearest grid point's output, with the smaller index on a tie. Then with probability at least 1-delta,

    sup_[a,A]|psihat-psi|<=C h^(1+tau),
    sup_[a,A]|mhat-m|<=C h^tau.                        (Q13)

*Proof.* There are at most (A-a)h^(-1-tau)+2 grid points. Since C0,t>=1 and (1+tau)/(7+3tau)<1, their number is at most (A+2)(n+1). A union bound with Theorem Q1 has failure probability at most 5delta/12. Overlapping bins do not require independence for this bound. Interpolation adds only O(h^(1+tau)) by the physical Lipschitz bounds, which is no larger than either displayed scale. The one-sided bin at A uses only observed radii, so the conclusion includes the aperture boundary. QED.

For tau=1 this recovers the established attainable rates psi: (log(n/delta)/n)^(1/5) and m: (log(n/delta)/n)^(1/10). For the exterior-free first-moment class, tau=1/2 gives

    psi: O([log(n/delta)/n]^(3/17)),
    m:   O([log(n/delta)/n]^(1/17)).                   (Q14)

Multiplying by the actual query factor r^3 gives the same order for enclosed mass M(r) on sqrt(a)<=r<=sqrt(A). No differentiating of an estimated potential is required. These are sufficient upper rates, not minimax rates or practical error predictions.

### Q4. Bounded perturbations of individual velocities

If observed velocities are Y_i=Z_i+e_i with arbitrary |e_i|<=epsilon and true |Z_i|<=V_* in the bins, then

    |Y_i^2/2-Z_i^2/2|<=omega=V_*epsilon+epsilon^2/2.

Every empirical quantile shifts by at most omega. The same good event therefore yields

    |psihat-psi|<=C(h^(1+tau)+omega),
    |mhat-m|<=C(h^tau+omega/h),                       (Q15)

provided omega<=c h so that the positive denominator branch remains valid. Choosing

    h=max{(C0t/n)^(1/(7+3tau)), omega^(1/(1+tau))}

and requiring h<=h0 gives errors O(h^(1+tau)) and O(h^tau); the sampling condition (Q5) remains true. For tau=1/2 this admits the deterministic mass error contribution O(omega^(1/3)). This does not treat unbounded Gaussian errors by pretending they are bounded; their separate Hermite argument is retained in its own theorem.

### Q5. Scope

The only additional work beyond the classical quantile and concentration tools is to connect their explicit tail assumptions to the physical model. Without a uniform tail remainder, (Q5) has no justified model-uniform constant. Finite total mass alone does not imply the rate hypothesis (Q1); the exterior-free physical specialization must supply its scalar first-moment bound. The theorem does not assert a statistical lower bound for every estimator using empirical second and fourth moments, nor does it change the inherited deterministic moment counterexamples.
